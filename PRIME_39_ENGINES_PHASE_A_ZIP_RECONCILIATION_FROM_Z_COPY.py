#!/usr/bin/env python3
"""PRIME 39 ENGINES — Phase A read-only Z: vs outer ZIP reconciliation.

Python: 3.11+
Standard library only. Does not extract archives or execute candidate code.
It reads every regular file, including hidden files, __pycache__, .pyc and .git
contents. It does not follow symlinks/reparse points. Empty directories are not
part of the file inventory.

Exit codes:
  0 = exact file-inventory match
  2 = completed comparison; differences found
  3 = blocked/error (partial evidence is written where possible)
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
import zipfile
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Iterable

SCRIPT_VERSION = "1.0.0"
CHUNK_SIZE = 1024 * 1024
CSV_FIELDS = [
    "status",
    "z_relpath",
    "zip_relpath",
    "z_size_bytes",
    "zip_size_bytes",
    "z_sha256",
    "zip_sha256",
    "detail",
]


class ReconciliationError(RuntimeError):
    pass


@dataclass(frozen=True)
class FileRecord:
    relpath: str
    size_bytes: int
    sha256: str


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            block = stream.read(CHUNK_SIZE)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def stable_file_hash(path: Path) -> tuple[int, str]:
    """Hash a file and reject obvious concurrent mutation while reading it."""
    before = path.stat(follow_symlinks=False)
    if not stat.S_ISREG(before.st_mode):
        raise ReconciliationError(f"Not a regular file: {path}")
    digest = hashlib.sha256()
    total = 0
    with path.open("rb") as stream:
        while True:
            block = stream.read(CHUNK_SIZE)
            if not block:
                break
            total += len(block)
            digest.update(block)
    after = path.stat(follow_symlinks=False)
    before_sig = (before.st_size, before.st_mtime_ns, before.st_ctime_ns)
    after_sig = (after.st_size, after.st_mtime_ns, after.st_ctime_ns)
    if before_sig != after_sig or total != after.st_size:
        raise ReconciliationError(f"File changed while being hashed: {path}")
    return total, digest.hexdigest()


def is_reparse_point(st: os.stat_result) -> bool:
    # FILE_ATTRIBUTE_REPARSE_POINT. This also catches Windows junctions.
    attrs = getattr(st, "st_file_attributes", 0)
    reparse_flag = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x0400)
    return bool(attrs & reparse_flag)


def relative_posix(path: Path, root: Path) -> str:
    return "/".join(path.relative_to(root).parts)


def scan_directory(root: Path, max_bytes: int) -> dict[str, FileRecord]:
    """Inventory all regular files; do not follow symlinks or reparse points."""
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ReconciliationError(f"Source root is not a directory: {root}")

    records: dict[str, FileRecord] = {}
    total_bytes = 0
    stack = [root]
    while stack:
        current = stack.pop()
        try:
            entries = sorted(os.scandir(current), key=lambda e: e.name.casefold(), reverse=True)
        except OSError as exc:
            raise ReconciliationError(f"Cannot enumerate directory {current}: {exc}") from exc

        for entry in entries:
            path = Path(entry.path)
            try:
                st = entry.stat(follow_symlinks=False)
            except OSError as exc:
                raise ReconciliationError(f"Cannot stat {path}: {exc}") from exc

            if entry.is_symlink() or is_reparse_point(st):
                raise ReconciliationError(
                    f"Symlink/reparse point encountered; not followed: {path}"
                )

            if stat.S_ISDIR(st.st_mode):
                stack.append(path)
                continue
            if not stat.S_ISREG(st.st_mode):
                raise ReconciliationError(f"Unsupported filesystem entry type: {path}")

            rel = relative_posix(path, root)
            key = rel.casefold()  # Windows case-insensitive comparison.
            if key in records:
                raise ReconciliationError(
                    f"Case-insensitive duplicate path in Z: tree: {records[key].relpath!r} and {rel!r}"
                )

            size, digest = stable_file_hash(path)
            total_bytes += size
            if total_bytes > max_bytes:
                raise ReconciliationError(
                    f"Z: tree uncompressed bytes exceed limit ({total_bytes} > {max_bytes})"
                )
            records[key] = FileRecord(rel, size, digest)

    return records


def normalize_prefix(prefix: str) -> str:
    value = prefix.replace("\\", "/").strip("/")
    if not value:
        return ""
    parts = value.split("/")
    if any(part in ("", ".", "..") for part in parts) or ":" in parts[0]:
        raise ReconciliationError(f"Unsafe --strip-zip-prefix value: {prefix!r}")
    return "/".join(parts)


def normalize_zip_member(name: str, strip_prefix: str) -> str | None:
    """Return normalized file path, or None for a directory entry."""
    raw = name.replace("\\", "/")
    if "\x00" in raw:
        raise ReconciliationError(f"NUL in ZIP member path: {name!r}")
    is_dir = raw.endswith("/")
    if raw.startswith("/") or raw.startswith("//") or re.match(r"^[A-Za-z]:", raw):
        raise ReconciliationError(f"Absolute/rooted ZIP member rejected: {name!r}")
    parts = raw.split("/")
    if is_dir:
        parts = parts[:-1]
    if not parts or any(part in ("", ".", "..") for part in parts):
        raise ReconciliationError(f"Unsafe or ambiguous ZIP member path: {name!r}")

    path = "/".join(parts)
    if strip_prefix:
        prefix = strip_prefix
        path_fold = path.casefold()
        prefix_fold = prefix.casefold()
        if path_fold == prefix_fold and is_dir:
            return None
        # Parent directory entries (for example outer/ when stripping
        # outer/bundle) are structural and contain no file data.
        if is_dir and prefix_fold.startswith(path_fold + "/"):
            return None
        marker = prefix + "/"
        if not path_fold.startswith(marker.casefold()):
            raise ReconciliationError(
                f"ZIP member does not begin with requested prefix {prefix!r}: {name!r}"
            )
        path = path[len(marker):]
        if not path:
            return None

    if is_dir:
        return None
    return path


def scan_zip(
    zip_path: Path,
    strip_prefix: str,
    max_entries: int,
    max_bytes: int,
) -> tuple[dict[str, FileRecord], int, int]:
    """Hash ZIP members in memory; reading to EOF also verifies their CRC."""
    records: dict[str, FileRecord] = {}
    total_bytes = 0
    file_count = 0

    try:
        with zipfile.ZipFile(zip_path, "r") as archive:
            infos = archive.infolist()
            if len(infos) > max_entries:
                raise ReconciliationError(
                    f"ZIP entry limit exceeded ({len(infos)} > {max_entries})"
                )

            for info in infos:
                rel = normalize_zip_member(info.filename, strip_prefix)
                if rel is None:
                    continue

                # Reject Unix symlink members; no extraction or interpretation.
                unix_mode = (info.external_attr >> 16) & 0xFFFF
                if stat.S_ISLNK(unix_mode):
                    raise ReconciliationError(
                        f"ZIP symlink member is unsupported: {info.filename!r}"
                    )
                if info.flag_bits & 0x1:
                    raise ReconciliationError(
                        f"Encrypted ZIP member is unsupported: {info.filename!r}"
                    )
                if info.file_size < 0:
                    raise ReconciliationError(f"Invalid ZIP member size: {info.filename!r}")

                key = rel.casefold()
                if key in records:
                    raise ReconciliationError(
                        f"Case-insensitive duplicate path in ZIP: {records[key].relpath!r} and {rel!r}"
                    )

                total_bytes += info.file_size
                if total_bytes > max_bytes:
                    raise ReconciliationError(
                        f"ZIP uncompressed bytes exceed limit ({total_bytes} > {max_bytes})"
                    )

                digest = hashlib.sha256()
                actual_size = 0
                with archive.open(info, "r") as member:
                    while True:
                        block = member.read(CHUNK_SIZE)
                        if not block:
                            break
                        actual_size += len(block)
                        digest.update(block)
                        if actual_size > max_bytes:
                            raise ReconciliationError(
                                f"ZIP member expanded beyond byte limit: {info.filename!r}"
                            )

                if actual_size != info.file_size:
                    raise ReconciliationError(
                        f"ZIP member size mismatch: {info.filename!r}; declared={info.file_size}, read={actual_size}"
                    )

                records[key] = FileRecord(rel, actual_size, digest.hexdigest())
                file_count += 1
    except zipfile.BadZipFile as exc:
        raise ReconciliationError(f"Invalid ZIP archive: {exc}") from exc
    except OSError as exc:
        raise ReconciliationError(f"Cannot read ZIP archive: {exc}") from exc

    return records, len(infos), file_count


def compare_inventories(
    z_records: dict[str, FileRecord], zip_records: dict[str, FileRecord]
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    common = set(z_records) & set(zip_records)
    z_unmatched: dict[str, FileRecord] = {}
    zip_unmatched: dict[str, FileRecord] = {}

    for key in sorted(common):
        z = z_records[key]
        zf = zip_records[key]
        same_spelling = z.relpath == zf.relpath
        same_hash = z.sha256 == zf.sha256
        if same_spelling and same_hash:
            status = "MATCHED"
            detail = "Relative path and SHA-256 match."
        elif not same_spelling and same_hash:
            status = "PATH_CASE_MISMATCH"
            detail = "Content matches; relative path spelling/case differs."
        elif same_spelling:
            status = "CHANGED_HASH"
            detail = "Same relative path; file content differs."
        else:
            status = "PATH_CASE_AND_HASH_MISMATCH"
            detail = "Path spelling/case and file content both differ."
        rows.append(make_row(status, z, zf, detail))

    # Build full-tree hash groups, excluding only exact same-path/same-hash
    # pairs. This also detects a rename where the old path has been reused
    # with different content on the other side.
    z_by_hash: dict[str, list[FileRecord]] = {}
    zip_by_hash: dict[str, list[FileRecord]] = {}
    exact_pairs = {
        key for key in common
        if z_records[key].sha256 == zip_records[key].sha256
    }
    for key, rec in z_records.items():
        if key not in exact_pairs:
            z_by_hash.setdefault(rec.sha256, []).append(rec)
    for key, rec in zip_records.items():
        if key not in exact_pairs:
            zip_by_hash.setdefault(rec.sha256, []).append(rec)

    all_hashes = set(z_by_hash) | set(zip_by_hash)
    for digest in sorted(all_hashes):
        zs = sorted(z_by_hash.get(digest, []), key=lambda r: r.relpath.casefold())
        zips = sorted(zip_by_hash.get(digest, []), key=lambda r: r.relpath.casefold())
        if len(zs) == 1 and len(zips) == 1:
            if zs[0].relpath.casefold() != zips[0].relpath.casefold():
                rows.append(make_row(
                    "MOVED_OR_RENAMED", zs[0], zips[0],
                    "Unique SHA-256 appears at a different relative path; a path at the old location may also have changed."
                ))
        elif zs and zips:
            z_paths = ";".join(r.relpath for r in zs)
            zip_paths = ";".join(r.relpath for r in zips)
            rows.append(make_row(
                "AMBIGUOUS_DUPLICATE_CONTENT", None, None,
                f"SHA-256 {digest} occurs at multiple unmatched paths; Z=[{z_paths}], ZIP=[{zip_paths}]. No move inferred.",
                z_relpath=z_paths,
                zip_relpath=zip_paths,
                z_size_bytes=";".join(str(r.size_bytes) for r in zs),
                zip_size_bytes=";".join(str(r.size_bytes) for r in zips),
                z_sha256=digest,
                zip_sha256=digest,
            ))
        elif zs:
            for rec in zs:
                if rec.relpath.casefold() not in zip_records:
                    rows.append(make_row(
                        "EXTRA_ON_Z", rec, None,
                        "File exists in Z: tree but not in ZIP at this path or any unique matching path."
                    ))
        else:
            for rec in zips:
                if rec.relpath.casefold() not in z_records:
                    rows.append(make_row(
                        "MISSING_ON_Z", None, rec,
                        "File exists in ZIP but not in Z: tree at this path or any unique matching path."
                    ))

    rows.sort(key=lambda row: (
        str(row["status"]),
        str(row["z_relpath"] or row["zip_relpath"]).casefold(),
    ))
    return rows


def make_row(
    status: str,
    z: FileRecord | None,
    zf: FileRecord | None,
    detail: str,
    **overrides: object,
) -> dict[str, object]:
    row: dict[str, object] = {
        "status": status,
        "z_relpath": z.relpath if z else "",
        "zip_relpath": zf.relpath if zf else "",
        "z_size_bytes": z.size_bytes if z else "",
        "zip_size_bytes": zf.size_bytes if zf else "",
        "z_sha256": z.sha256 if z else "",
        "zip_sha256": zf.sha256 if zf else "",
        "detail": detail,
    }
    row.update(overrides)
    return row


def write_csv(path: Path, rows: Iterable[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def is_within(child: Path, parent: Path) -> bool:
    try:
        child_resolved = child.resolve(strict=False)
        parent_resolved = parent.resolve(strict=False)
        return os.path.commonpath([str(child_resolved), str(parent_resolved)]).casefold() == str(parent_resolved).casefold()
    except (OSError, ValueError):
        return False


def default_desktop() -> Path:
    # Windows Shell known-folder lookup without a third-party package.
    if os.name == "nt":
        try:
            import ctypes
            from ctypes import wintypes
            class GUID(ctypes.Structure):
                _fields_ = [
                    ("Data1", wintypes.DWORD), ("Data2", wintypes.WORD),
                    ("Data3", wintypes.WORD), ("Data4", ctypes.c_ubyte * 8),
                ]
            guid = GUID(0xB4BFCC3A, 0xDB2C, 0x424C,
                        (ctypes.c_ubyte * 8)(0xB0, 0x29, 0x7F, 0xE9, 0x9A, 0x87, 0xC6, 0x41))
            shell32 = ctypes.WinDLL("shell32", use_last_error=True)
            ole32 = ctypes.WinDLL("ole32", use_last_error=True)
            shell32.SHGetKnownFolderPath.argtypes = [
                ctypes.POINTER(GUID), wintypes.DWORD, wintypes.HANDLE,
                ctypes.POINTER(ctypes.c_wchar_p),
            ]
            shell32.SHGetKnownFolderPath.restype = wintypes.HRESULT
            ole32.CoTaskMemFree.argtypes = [ctypes.c_void_p]
            ole32.CoTaskMemFree.restype = None
            pointer = ctypes.c_wchar_p()
            result = shell32.SHGetKnownFolderPath(
                ctypes.byref(guid), 0, None, ctypes.byref(pointer)
            )
            if result == 0 and pointer.value:
                resolved = pointer.value
                ole32.CoTaskMemFree(ctypes.cast(pointer, ctypes.c_void_p))
                path = Path(resolved)
                if path.is_dir():
                    return path
        except Exception:
            pass
    home = Path.home()
    desktop = home / "Desktop"
    if desktop.is_dir():
        return desktop
    raise ReconciliationError("Could not resolve the Windows Desktop folder. Supply --master-zip.")


def make_report_dir(report_root: Path | None, source_root: Path) -> Path:
    if report_root is None:
        local = os.environ.get("LOCALAPPDATA")
        if not local:
            raise ReconciliationError("LOCALAPPDATA is not set; supply --report-root.")
        base = Path(local) / "Axi0mPr1me" / "ValidationEvidence" / "39_ENGINES"
    else:
        base = report_root
    if is_within(base, source_root):
        raise ReconciliationError("Report directory must not be inside the source tree.")
    base.mkdir(parents=True, exist_ok=True)
    run_dir = base / f"PHASE_A_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
    run_dir.mkdir(parents=False, exist_ok=False)
    return run_dir


def run_self_test() -> int:
    """Synthetic tests for match, changed, moved, extra, missing and ambiguity."""
    with tempfile.TemporaryDirectory(prefix="prime39_phasea_selftest_") as temp:
        base = Path(temp)
        zroot = base / "Z"
        zroot.mkdir()
        (zroot / "same.txt").write_bytes(b"identical")
        (zroot / ".hidden").write_bytes(b"hidden")
        (zroot / "__pycache__").mkdir()
        (zroot / "__pycache__" / "sample.pyc").write_bytes(b"bytecode")
        (zroot / "old_name.txt").write_bytes(b"move-this")
        (zroot / "changed.txt").write_bytes(b"z-version")
        (zroot / "z_extra.txt").write_bytes(b"z-only")
        (zroot / "dup_a.bin").write_bytes(b"duplicate")
        (zroot / "dup_b.bin").write_bytes(b"duplicate")

        zip_path = base / "source.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for rel in ["same.txt", ".hidden", "__pycache__/sample.pyc", "new_name.txt", "changed.txt", "zip_extra.txt", "dup_x.bin", "dup_y.bin"]:
                if rel == "same.txt": data = b"identical"
                elif rel == ".hidden": data = b"hidden"
                elif rel == "__pycache__/sample.pyc": data = b"bytecode"
                elif rel == "new_name.txt": data = b"move-this"
                elif rel == "changed.txt": data = b"zip-version"
                elif rel == "zip_extra.txt": data = b"zip-only"
                else: data = b"duplicate"
                zf.writestr(rel, data)

        z_items = scan_directory(zroot, 10_000_000)
        zip_items, entry_count, file_count = scan_zip(zip_path, "", 100, 10_000_000)
        rows = compare_inventories(z_items, zip_items)
        statuses = {row["status"] for row in rows}
        expected = {
            "MATCHED", "MOVED_OR_RENAMED", "CHANGED_HASH", "EXTRA_ON_Z",
            "MISSING_ON_Z", "AMBIGUOUS_DUPLICATE_CONTENT",
        }
        assert expected.issubset(statuses), (expected, statuses)
        assert entry_count == 8 and file_count == 8, (entry_count, file_count)

        # Rename plus reuse of the old path: old_name still exists with new
        # bytes on ZIP, while the original bytes moved to new_name.
        rename_z = {"old.txt": FileRecord("old.txt", 3, hashlib.sha256(b"old").hexdigest())}
        rename_zip = {
            "old.txt": FileRecord("old.txt", 3, hashlib.sha256(b"new").hexdigest()),
            "new.txt": FileRecord("new.txt", 3, hashlib.sha256(b"old").hexdigest()),
        }
        rename_rows = compare_inventories(rename_z, rename_zip)
        rename_statuses = {row["status"] for row in rename_rows}
        assert {"CHANGED_HASH", "MOVED_OR_RENAMED"}.issubset(rename_statuses), rename_rows

        # Verify prefix stripping and traversal rejection.
        prefixed = base / "prefixed.zip"
        with zipfile.ZipFile(prefixed, "w") as zf:
            zf.writestr("bundle/a.txt", b"a")
        prefixed_items, _, _ = scan_zip(prefixed, "bundle", 10, 1000)
        assert "a.txt" in prefixed_items

        prefixed_nested = base / "prefixed_nested.zip"
        with zipfile.ZipFile(prefixed_nested, "w") as zf:
            zf.writestr("outer/", b"")
            zf.writestr("outer/bundle/", b"")
            zf.writestr("outer/bundle/a.txt", b"a")
        prefixed_nested_items, _, _ = scan_zip(prefixed_nested, "outer/bundle", 10, 1000)
        assert "a.txt" in prefixed_nested_items

        unsafe = base / "unsafe.zip"
        with zipfile.ZipFile(unsafe, "w") as zf:
            zf.writestr("../escape.txt", b"no")
        try:
            scan_zip(unsafe, "", 10, 1000)
        except ReconciliationError:
            pass
        else:
            raise AssertionError("ZIP traversal path was not rejected")

        # Verify deterministic case-insensitive duplicate path rejection.
        duplicate = base / "duplicate.zip"
        with zipfile.ZipFile(duplicate, "w") as zf:
            zf.writestr("A.txt", b"1")
            zf.writestr("a.TXT", b"2")
        try:
            scan_zip(duplicate, "", 10, 1000)
        except ReconciliationError:
            pass
        else:
            raise AssertionError("Case-insensitive duplicate ZIP paths were not rejected")

    print("SELF_TEST: PASS (inventory, matching, relocation, rename+reuse, duplicates, prefix, traversal)")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Read-only comparison of Z:\\39_ENGINES and its source ZIP. No extraction or code execution."
    )
    parser.add_argument("--source-root", default=r"Z:\39_ENGINES")
    parser.add_argument("--master-zip", default="")
    parser.add_argument(
        "--expected-sha256",
        default="672281AB56F0D57909331FBCF0F5C3E3A95D5F7A9C0D50DA601895A46200EE39",
    )
    parser.add_argument("--strip-zip-prefix", default="")
    parser.add_argument("--max-zip-entries", type=int, default=4096)
    parser.add_argument("--max-uncompressed-bytes", type=int, default=536870912)
    parser.add_argument("--report-root", default="")
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.self_test:
        return run_self_test()

    report_dir: Path | None = None
    z_records: dict[str, FileRecord] = {}
    zip_records: dict[str, FileRecord] = {}
    rows: list[dict[str, object]] = []
    summary: dict[str, object] = {
        "script": Path(__file__).name,
        "script_version": SCRIPT_VERSION,
        "started_utc": utc_now(),
        "status": "BLOCKED",
        "phase": "A_READ_ONLY_INVENTORY_COMPARISON",
        "candidate_code_executed": False,
        "archive_extracted": False,
        "source_tree_modified": False,
        "files_filtered": False,
        "inclusion_policy": "All regular files, including hidden files, .git contents, __pycache__ and .pyc; symlinks/reparse points are blocked; empty directories are not compared.",
        "errors": [],
    }

    try:
        if sys.version_info < (3, 11):
            raise ReconciliationError(f"Python 3.11+ required; found {sys.version.split()[0]}")
        if args.max_zip_entries <= 0 or args.max_uncompressed_bytes <= 0:
            raise ReconciliationError("ZIP entry and uncompressed-byte limits must be positive.")
        if not re.fullmatch(r"[A-Fa-f0-9]{64}", args.expected_sha256):
            raise ReconciliationError("--expected-sha256 must contain exactly 64 hexadecimal characters.")

        source_root = Path(args.source_root).resolve(strict=True)
        if not source_root.is_dir():
            raise ReconciliationError(f"Source root is not a directory: {source_root}")

        if args.master_zip:
            zip_path = Path(args.master_zip).resolve(strict=True)
        else:
            zip_path = (default_desktop() / "39_ENGINES_SOURCE_PACKAGE.zip").resolve(strict=True)
        if not zip_path.is_file():
            raise ReconciliationError(f"Master ZIP is not a file: {zip_path}")
        if is_within(zip_path, source_root):
            raise ReconciliationError("Master ZIP is inside SourceRoot; comparison would include the archive itself on the Z: side.")

        before_stat = zip_path.stat()
        actual_zip_sha = sha256_file(zip_path).upper()
        summary["source_root"] = str(source_root)
        summary["master_zip"] = str(zip_path)
        summary["expected_master_zip_sha256"] = args.expected_sha256.upper()
        summary["actual_master_zip_sha256"] = actual_zip_sha

        if actual_zip_sha != args.expected_sha256.upper():
            raise ReconciliationError(
                f"Master ZIP SHA-256 mismatch. Expected={args.expected_sha256.upper()} Actual={actual_zip_sha}"
            )

        prefix = normalize_prefix(args.strip_zip_prefix)
        summary["strip_zip_prefix"] = prefix
        report_root = Path(args.report_root).resolve(strict=False) if args.report_root else None
        report_dir = make_report_dir(report_root, source_root)
        summary["evidence_directory"] = str(report_dir)

        # Inventory both sides; no extraction and no candidate imports/execution.
        z_records = scan_directory(source_root, args.max_uncompressed_bytes)
        zip_records, zip_entry_count, zip_file_count = scan_zip(
            zip_path, prefix, args.max_zip_entries, args.max_uncompressed_bytes
        )
        rows = compare_inventories(z_records, zip_records)

        # Confirm the ZIP did not change during the inventory operation.
        after_stat = zip_path.stat()
        after_zip_sha = sha256_file(zip_path).upper()
        before_sig = (before_stat.st_size, before_stat.st_mtime_ns, before_stat.st_ctime_ns)
        after_sig = (after_stat.st_size, after_stat.st_mtime_ns, after_stat.st_ctime_ns)
        if before_sig != after_sig or after_zip_sha != actual_zip_sha:
            raise ReconciliationError("Master ZIP changed during reconciliation.")

        # Re-scan Z: to detect files added/removed/changed during the first pass.
        z_records_second = scan_directory(source_root, args.max_uncompressed_bytes)
        first_sig = {k: (v.relpath, v.size_bytes, v.sha256) for k, v in z_records.items()}
        second_sig = {k: (v.relpath, v.size_bytes, v.sha256) for k, v in z_records_second.items()}
        if first_sig != second_sig:
            raise ReconciliationError("Z: tree changed during reconciliation; run again when files are stable.")

        diff_rows = [row for row in rows if row["status"] != "MATCHED"]
        summary.update({
            "status": "MATCH" if not diff_rows else "DIFFERENCES_FOUND",
            "finished_utc": utc_now(),
            "z_file_count": len(z_records),
            "zip_entry_count_including_directories": zip_entry_count,
            "zip_file_count": zip_file_count,
            "matched_file_count": sum(1 for row in rows if row["status"] == "MATCHED"),
            "difference_row_count": len(diff_rows),
            "status_counts": {
                status: sum(1 for row in rows if row["status"] == status)
                for status in sorted({str(row["status"]) for row in rows})
            },
            "z_tree_rescan": "STABLE",
            "zip_rehash": "STABLE",
        })

    except Exception as exc:  # always try to preserve partial evidence
        summary["status"] = "BLOCKED"
        error_text = f"{type(exc).__name__}: {exc}"
        summary.setdefault("errors", []).append(error_text)
        rows.append(make_row("BLOCKED", None, None, error_text))
        summary["finished_utc"] = utc_now()

    if report_dir is None:
        # Use a safe default evidence location for preflight/ZIP-hash failures.
        try:
            source_hint = Path(args.source_root).resolve(strict=False)
            if args.report_root:
                base = Path(args.report_root).resolve(strict=False)
            else:
                local = os.environ.get("LOCALAPPDATA")
                if local:
                    base = Path(local) / "Axi0mPr1me" / "ValidationEvidence" / "39_ENGINES"
                else:
                    base = Path(tempfile.gettempdir()) / "Axi0mPr1me" / "ValidationEvidence" / "39_ENGINES"
            if is_within(base, source_hint):
                base = Path(tempfile.gettempdir()) / "Axi0mPr1me" / "ValidationEvidence" / "39_ENGINES"
            base.mkdir(parents=True, exist_ok=True)
            report_dir = base / f"PHASE_A_BLOCKED_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
            report_dir.mkdir(parents=False, exist_ok=False)
            summary["evidence_directory"] = str(report_dir)
        except Exception as evidence_exc:
            print(f"BLOCKED: {summary['errors']}; evidence directory unavailable: {evidence_exc}", file=sys.stderr)
            return 3

    # Always write headers and partial records, including on BLOCKED outcomes.
    try:
        inventory_rows = rows
        write_csv(report_dir / "Z_VS_ARCHIVE_INVENTORY.csv", inventory_rows)
        write_csv(report_dir / "Z_VS_ARCHIVE_DIFFERENCES.csv", [r for r in rows if r.get("status") != "MATCHED"])
        summary["z_inventory_records_captured"] = len(z_records)
        summary["zip_inventory_records_captured"] = len(zip_records)
        with (report_dir / "Z_VS_ARCHIVE_SUMMARY.json").open("w", encoding="utf-8", newline="\n") as stream:
            json.dump(summary, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
    except Exception as evidence_exc:
        print(f"BLOCKED: Could not write evidence: {evidence_exc}", file=sys.stderr)
        return 3

    print(f"PHASE_A_STATUS={summary['status']}")
    print(f"Z_FILES={len(z_records)} ZIP_FILES={len(zip_records)}")
    print(f"DIFFERENCE_ROWS={summary.get('difference_row_count', 'NOT_AVAILABLE')}")
    print(f"EVIDENCE={report_dir}")
    if summary["status"] == "MATCH":
        return 0
    if summary["status"] == "DIFFERENCES_FOUND":
        return 2
    print("ERRORS=" + " | ".join(summary.get("errors", [])), file=sys.stderr)
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
