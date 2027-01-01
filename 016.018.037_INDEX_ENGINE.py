"""PRIME Engine 018 — INDEX (TEST_ONLY candidate).

File label: 016.018.037_INDEX_ENGINE.py
Canonical identity: engine_id=018, engine_name=INDEX, firing_position=037.
Class: ORC. Implementation binding name: DerivedIndex.

This candidate builds a deterministic, hash-verified read projection from a
strict JSONL event-log profile. The event log remains authoritative and is
never modified. It is deliberately TEST_ONLY and is not a production binding.

The JSONL input profile in this package is candidate-local pending confirmation
against the actual LOG/GROUP event envelope. See the accompanying contract
proposal and traceability record.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
import time
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

ENGINE_ID = "018"
ENGINE_NAME = "INDEX"
FIRING_POSITION = "037"
ENGINE_CLASS = "ORC"
IMPLEMENTATION_CLASS = "DerivedIndex"
PROFILE = "TEST_ONLY"
SCHEMA_ID = "PRIME_INDEX_018"
SCHEMA_VERSION = "1.0.0"
LOCK_TIMEOUT_SECONDS = 10.0
MAX_SOURCE_BYTES = 256 * 1024 * 1024
MAX_EVENTS = 2_000_000
GENESIS = "0" * 64

# Canonical (firing position, engine ID, engine name) map. IDs and positions
# are separate properties; this map is used only to validate an optional
# canonical_step_no supplied by an event.
_CANONICAL_STEPS: tuple[tuple[int, str, str], ...] = (
    (1, "001", "RECEIVE"), (2, "002", "REGISTER"),
    (3, "003", "CONVERT"), (4, "004", "SPLIT"),
    (5, "009", "READ"), (6, "013", "WORD"),
    (7, "011", "DEFINE"), (8, "015", "NAME"),
    (9, "010", "PLACE"), (10, "014", "PACK"),
    (11, "020", "ORDER"), (12, "022", "MAP"),
    (13, "021", "GRID"), (14, "035", "SEE"),
    (15, "036", "STATE"), (16, "037", "ACT"),
    (17, "006", "TRACE"), (18, "007", "LINK"),
    (19, "005", "CHANGE"), (20, "016", "SORT"),
    (21, "023", "COMPARE"), (22, "024", "DIFFER"),
    (23, "012", "OPERATE"), (24, "027", "CALCULATE"),
    (25, "025", "DEDUCE"), (26, "026", "INFER"),
    (27, "028", "PREDICT"), (28, "029", "WHY"),
    (29, "030", "CONCLUDE"), (30, "008", "PROVE"),
    (31, "031", "RULE"), (32, "032", "CHECK"),
    (33, "033", "AGREE"), (34, "034", "CLASH"),
    (35, "038", "LOG"), (36, "017", "GROUP"),
    (37, "018", "INDEX"), (38, "019", "ARRANGE"),
    (39, "039", "KNOW"),
)
_STEP_BY_ID = {engine_id: step for step, engine_id, _ in _CANONICAL_STEPS}
_NAME_BY_ID = {engine_id: name for _, engine_id, name in _CANONICAL_STEPS}

# These optional string fields receive deterministic postings when present.
_INDEX_FIELDS = (
    "run_id", "arc_run_id", "record_id", "group_id", "source_ref",
    "target_ref", "cause_ref", "relation", "domain_id", "field_name",
)


class IndexErrorBase(Exception):
    """Base class for INDEX candidate errors."""


class InvalidEvent(IndexErrorBase):
    """Input event log does not satisfy the candidate-local schema."""


class StaleSnapshot(IndexErrorBase):
    """Source snapshot changed or no longer matches the derived index."""


class IndexIntegrityError(IndexErrorBase):
    """Index document, digest, event reference or Merkle proof is invalid."""


class LockTimeout(IndexErrorBase):
    """Could not obtain the cross-process publication lock in time."""


@dataclass(frozen=True)
class IndexResult:
    status: str
    index_path: str
    source_sha256: str
    index_sha256: str
    merkle_root: str
    event_count: int
    generation: str


def _reject_duplicate_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise InvalidEvent(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_float_constants(value: str) -> None:
    raise InvalidEvent(f"non-integer numeric constant is not permitted: {value}")


def canonical_json(value: Any) -> bytes:
    """Serialize supported JSON deterministically; floats are rejected."""
    def inspect(item: Any) -> None:
        if isinstance(item, float):
            raise InvalidEvent("floating-point values are not supported by this profile")
        if isinstance(item, dict):
            for key, child in item.items():
                if not isinstance(key, str):
                    raise InvalidEvent("JSON object keys must be strings")
                inspect(child)
        elif isinstance(item, list):
            for child in item:
                inspect(child)

    inspect(value)
    try:
        return json.dumps(
            value, ensure_ascii=False, sort_keys=True,
            separators=(",", ":"), allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError) as exc:
        raise InvalidEvent(str(exc)) from exc


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _merkle_parent(left: bytes, right: bytes) -> bytes:
    # Domain-separated internal nodes; leaves are SHA-256(canonical event).
    return hashlib.sha256(b"\x01" + left + right).digest()


def merkle_root(leaf_hashes: list[str]) -> str:
    """Return a deterministic Merkle root; odd nodes duplicate their sibling."""
    if not leaf_hashes:
        return sha256_hex(b"")
    try:
        level = [bytes.fromhex(value) for value in leaf_hashes]
    except ValueError as exc:
        raise IndexIntegrityError("invalid Merkle leaf hex") from exc
    if any(len(value) != 32 for value in level):
        raise IndexIntegrityError("Merkle leaves must be SHA-256 digests")
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [
            _merkle_parent(level[i], level[i + 1])
            for i in range(0, len(level), 2)
        ]
    return level[0].hex()


def _normalise_engine_id(value: Any, line_number: int) -> str:
    if not isinstance(value, str) or len(value) != 3 or not value.isdigit():
        raise InvalidEvent(f"line {line_number}: engine_id must be a three-digit string")
    if value not in _NAME_BY_ID:
        raise InvalidEvent(f"line {line_number}: unknown canonical engine_id {value}")
    return value


def _validate_event(event: Any, line_number: int, previous_sequence: int | None,
                    seen_ids: set[str]) -> tuple[dict[str, Any], int]:
    if not isinstance(event, dict):
        raise InvalidEvent(f"line {line_number}: event must be a JSON object")
    required = ("event_id", "sequence", "engine_id", "event_type")
    missing = [key for key in required if key not in event]
    if missing:
        raise InvalidEvent(f"line {line_number}: missing required fields {missing}")

    event_id = event["event_id"]
    sequence = event["sequence"]
    event_type = event["event_type"]
    if not isinstance(event_id, str) or not event_id.strip():
        raise InvalidEvent(f"line {line_number}: event_id must be a non-empty string")
    if event_id in seen_ids:
        raise InvalidEvent(f"line {line_number}: duplicate event_id {event_id!r}")
    if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence < 0:
        raise InvalidEvent(f"line {line_number}: sequence must be a non-negative integer")
    if previous_sequence is not None and sequence <= previous_sequence:
        raise InvalidEvent(f"line {line_number}: sequence must be strictly increasing")
    if not isinstance(event_type, str) or not event_type.strip():
        raise InvalidEvent(f"line {line_number}: event_type must be a non-empty string")

    engine_id = _normalise_engine_id(event["engine_id"], line_number)
    checked = dict(event)
    checked["engine_id"] = engine_id

    if "canonical_step_no" in checked:
        step = checked["canonical_step_no"]
        if isinstance(step, bool):
            raise InvalidEvent(f"line {line_number}: canonical_step_no cannot be boolean")
        if isinstance(step, str) and step.isdigit():
            step = int(step)
        if not isinstance(step, int) or _STEP_BY_ID[engine_id] != step:
            raise InvalidEvent(
                f"line {line_number}: engine_id {engine_id} does not map to canonical_step_no {step!r}"
            )
        checked["canonical_step_no"] = step

    if "canonical_name" in checked:
        if checked["canonical_name"] != _NAME_BY_ID[engine_id]:
            raise InvalidEvent(f"line {line_number}: canonical_name disagrees with engine_id")

    for key in _INDEX_FIELDS:
        if key in checked and checked[key] is not None:
            if not isinstance(checked[key], str):
                raise InvalidEvent(f"line {line_number}: indexed field {key} must be a string or null")

    canonical_json(checked)
    seen_ids.add(event_id)
    return checked, sequence


def read_event_log(path: str | Path) -> tuple[list[dict[str, Any]], bytes, list[dict[str, int | str]]]:
    """Read a bounded JSONL snapshot and retain source line/byte coordinates."""
    source = Path(path)
    if source.is_symlink() or not source.is_file():
        raise InvalidEvent("source log must be an existing regular non-symlink file")
    raw = source.read_bytes()
    if len(raw) > MAX_SOURCE_BYTES:
        raise InvalidEvent(f"source exceeds {MAX_SOURCE_BYTES} byte limit")
    if raw and not raw.endswith(b"\n"):
        raise InvalidEvent("JSONL source must end with a newline")

    events: list[dict[str, Any]] = []
    locations: list[dict[str, int | str]] = []
    previous_sequence: int | None = None
    seen_ids: set[str] = set()
    offset = 0

    for line_number, line in enumerate(raw.splitlines(keepends=True), 1):
        content = line[:-1]
        if content.endswith(b"\r"):
            content = content[:-1]
        if not content.strip():
            raise InvalidEvent(f"line {line_number}: blank lines are not allowed")
        try:
            parsed = json.loads(
                content.decode("utf-8", errors="strict"),
                object_pairs_hook=_reject_duplicate_pairs,
                parse_float=_reject_float_constants,
                parse_constant=_reject_float_constants,
            )
        except (UnicodeError, json.JSONDecodeError) as exc:
            raise InvalidEvent(f"line {line_number}: invalid UTF-8 JSON: {exc}") from exc
        event, previous_sequence = _validate_event(
            parsed, line_number, previous_sequence, seen_ids
        )
        event_digest = sha256_hex(canonical_json(event))
        events.append(event)
        locations.append({
            "line_number": line_number,
            "byte_offset": offset,
            "byte_length": len(line),
            "event_sha256": event_digest,
            "event_id": event["event_id"],
            "sequence": event["sequence"],
        })
        offset += len(line)
        if len(events) > MAX_EVENTS:
            raise InvalidEvent(f"event count exceeds {MAX_EVENTS} limit")

    return events, raw, locations


@contextmanager
def _publication_lock(lock_path: Path, timeout: float = LOCK_TIMEOUT_SECONDS) -> Iterator[None]:
    """Cross-process advisory lock using only Python's standard library."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    handle = lock_path.open("a+b")
    try:
        handle.seek(0, os.SEEK_END)
        if handle.tell() == 0:
            handle.write(b"\0")
            handle.flush()
        start = time.monotonic()
        acquired = False
        while not acquired:
            try:
                if os.name == "nt":
                    import msvcrt
                    handle.seek(0)
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                acquired = True
            except (OSError, BlockingIOError):
                if time.monotonic() - start >= timeout:
                    raise LockTimeout(f"timed out acquiring {lock_path}")
                time.sleep(0.05)
        try:
            yield
        finally:
            if os.name == "nt":
                import msvcrt
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
    finally:
        handle.close()


def _build_projection(events: list[dict[str, Any]], locations: list[dict[str, Any]]) -> dict[str, Any]:
    postings: dict[str, dict[str, list[dict[str, Any]]]] = {
        "engine_id": {}, "event_type": {}, "event_id": {},
    }
    for key in _INDEX_FIELDS:
        postings[key] = {}

    for event, location in zip(events, locations, strict=True):
        ref = {
            "event_id": event["event_id"],
            "sequence": event["sequence"],
            "line_number": location["line_number"],
            "byte_offset": location["byte_offset"],
            "byte_length": location["byte_length"],
            "event_sha256": location["event_sha256"],
        }
        for key in ("engine_id", "event_type", "event_id"):
            value = event[key]
            postings[key].setdefault(value, []).append(ref)
        for key in _INDEX_FIELDS:
            value = event.get(key)
            if value is not None:
                postings[key].setdefault(value, []).append(ref)

    for category, values in postings.items():
        for value in values:
            values[value].sort(key=lambda row: (row["sequence"], row["event_id"]))
        postings[category] = dict(sorted(values.items(), key=lambda item: item[0]))

    return postings


def _make_document(source: Path, raw: bytes, events: list[dict[str, Any]],
                   locations: list[dict[str, Any]]) -> dict[str, Any]:
    source_hash = sha256_hex(raw)
    leaf_hashes = [str(item["event_sha256"]) for item in locations]
    root = merkle_root(leaf_hashes)
    generation_material = canonical_json({
        "schema_id": SCHEMA_ID,
        "schema_version": SCHEMA_VERSION,
        "source_sha256": source_hash,
        "event_count": len(events),
        "merkle_root": root,
    })
    return {
        "schema_id": SCHEMA_ID,
        "schema_version": SCHEMA_VERSION,
        "canonical_engine_id": ENGINE_ID,
        "canonical_engine_name": ENGINE_NAME,
        "canonical_step_no": int(FIRING_POSITION),
        "canonical_group": ENGINE_CLASS,
        "implementation_class": IMPLEMENTATION_CLASS,
        "profile": PROFILE,
        "source_snapshot": {
            "basename": source.name,
            "sha256": source_hash,
            "size_bytes": len(raw),
            "event_count": len(events),
        },
        "generation": sha256_hex(generation_material),
        "merkle": {
            "algorithm": "SHA256_DOMAIN_SEPARATED_BINARY_TREE_V1",
            "leaf_count": len(leaf_hashes),
            "leaf_hashes": leaf_hashes,
            "root": root,
        },
        "source_locations": locations,
        "postings": _build_projection(events, locations),
    }


class DerivedIndex:
    """Deterministic, rebuildable index over an immutable source-log snapshot."""

    canonical_engine_id = ENGINE_ID
    canonical_engine_name = ENGINE_NAME
    canonical_step_no = int(FIRING_POSITION)
    canonical_group = ENGINE_CLASS
    profile = PROFILE

    def __init__(self, source_log: str | Path, index_path: str | Path,
                 lock_timeout: float = LOCK_TIMEOUT_SECONDS) -> None:
        self.source_log = Path(source_log).expanduser().resolve()
        self.index_path = Path(index_path).expanduser().resolve()
        self.lock_timeout = float(lock_timeout)
        if self.source_log == self.index_path:
            raise ValueError("source_log and index_path must be different paths")
        if self.index_path.exists() and self.index_path.is_symlink():
            raise ValueError("index_path cannot be a symlink")
        if self.source_log == self.index_path.with_suffix(self.index_path.suffix + ".lock"):
            raise ValueError("source log cannot be the publication lock path")

    @property
    def lock_path(self) -> Path:
        return self.index_path.with_name(self.index_path.name + ".lock")

    def rebuild(self) -> IndexResult:
        if not self.source_log.is_file() or self.source_log.is_symlink():
            raise FileNotFoundError(f"source log is not a regular file: {self.source_log}")
        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        with _publication_lock(self.lock_path, self.lock_timeout):
            before_stat = self.source_log.stat()
            events, raw, locations = read_event_log(self.source_log)
            document = _make_document(self.source_log, raw, events, locations)
            document_bytes = canonical_json(document)
            document_hash = sha256_hex(document_bytes)
            envelope = {
                "document": document,
                "document_sha256": document_hash,
            }
            output = canonical_json(envelope) + b"\n"

            # Detect concurrent source replacement or append before publication.
            current_stat = self.source_log.stat()
            current_raw = self.source_log.read_bytes()
            if (before_stat.st_size != current_stat.st_size or
                    before_stat.st_mtime_ns != current_stat.st_mtime_ns or
                    sha256_hex(current_raw) != document["source_snapshot"]["sha256"]):
                raise StaleSnapshot("source changed while index was being built")

            temp_name: str | None = None
            try:
                with tempfile.NamedTemporaryFile(
                    mode="wb", prefix=f".{self.index_path.name}.", suffix=".tmp",
                    dir=self.index_path.parent, delete=False,
                ) as temp:
                    temp_name = temp.name
                    temp.write(output)
                    temp.flush()
                    os.fsync(temp.fileno())
                temp_path = Path(temp_name)
                if temp_path.read_bytes() != output:
                    raise IndexIntegrityError("temporary index read-back mismatch")

                # Final source snapshot check immediately before atomic replacement.
                if sha256_hex(self.source_log.read_bytes()) != document["source_snapshot"]["sha256"]:
                    raise StaleSnapshot("source changed immediately before publication")
                os.replace(temp_path, self.index_path)
                temp_name = None
                published = self.index_path.read_bytes()
                if published != output:
                    raise IndexIntegrityError("published index read-back mismatch")
                if sha256_hex(self.source_log.read_bytes()) != document["source_snapshot"]["sha256"]:
                    raise StaleSnapshot("source changed immediately after publication")
            finally:
                if temp_name is not None:
                    try:
                        Path(temp_name).unlink(missing_ok=True)
                    except OSError:
                        pass

            return IndexResult(
                status="BUILT_TEST_ONLY",
                index_path=str(self.index_path),
                source_sha256=document["source_snapshot"]["sha256"],
                index_sha256=sha256_hex(output),
                merkle_root=document["merkle"]["root"],
                event_count=len(events),
                generation=document["generation"],
            )

    def _read_envelope(self) -> tuple[dict[str, Any], str]:
        if not self.index_path.is_file() or self.index_path.is_symlink():
            raise FileNotFoundError(f"index is not a regular file: {self.index_path}")
        try:
            envelope = json.loads(
                self.index_path.read_text(encoding="utf-8"),
                object_pairs_hook=_reject_duplicate_pairs,
                parse_float=_reject_float_constants,
                parse_constant=_reject_float_constants,
            )
        except (UnicodeError, json.JSONDecodeError) as exc:
            raise IndexIntegrityError(f"invalid index JSON: {exc}") from exc
        if not isinstance(envelope, dict) or set(envelope) != {"document", "document_sha256"}:
            raise IndexIntegrityError("invalid index envelope")
        document = envelope["document"]
        if not isinstance(document, dict):
            raise IndexIntegrityError("index document must be an object")
        calculated = sha256_hex(canonical_json(document))
        if envelope["document_sha256"] != calculated:
            raise IndexIntegrityError("index document SHA-256 mismatch")
        return document, calculated

    def verify(self) -> dict[str, Any]:
        document, document_hash = self._read_envelope()
        if document.get("schema_id") != SCHEMA_ID or document.get("schema_version") != SCHEMA_VERSION:
            raise IndexIntegrityError("unsupported INDEX schema")
        if (document.get("canonical_engine_id") != ENGINE_ID or
                document.get("canonical_engine_name") != ENGINE_NAME or
                document.get("canonical_step_no") != int(FIRING_POSITION) or
                document.get("canonical_group") != ENGINE_CLASS or
                document.get("profile") != PROFILE):
            raise IndexIntegrityError("canonical INDEX identity mismatch")

        events, raw, locations = read_event_log(self.source_log)
        expected = _make_document(self.source_log, raw, events, locations)
        if document != expected:
            if document.get("source_snapshot", {}).get("sha256") != sha256_hex(raw):
                raise StaleSnapshot("index refers to a different source snapshot")
            raise IndexIntegrityError("derived projection or proof differs from source rebuild")
        if merkle_root(document["merkle"]["leaf_hashes"]) != document["merkle"]["root"]:
            raise IndexIntegrityError("Merkle root mismatch")
        return {
            "status": "VERIFIED_TEST_ONLY",
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": FIRING_POSITION,
            "source_sha256": sha256_hex(raw),
            "index_document_sha256": document_hash,
            "merkle_root": document["merkle"]["root"],
            "event_count": len(events),
            "generation": document["generation"],
        }

    def lookup(self, category: str, value: str) -> list[dict[str, Any]]:
        if not isinstance(category, str) or not isinstance(value, str):
            raise TypeError("category and value must be strings")
        allowed = {"engine_id", "event_type", "event_id", *_INDEX_FIELDS}
        if category not in allowed:
            raise ValueError(f"unsupported index category: {category}")
        self.verify()
        document, _ = self._read_envelope()
        return list(document["postings"].get(category, {}).get(value, []))


def _main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="PRIME 018 INDEX — TEST_ONLY")
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("build", "verify", "lookup"):
        item = sub.add_parser(command)
        item.add_argument("--source", required=True)
        item.add_argument("--index", required=True)
        if command == "lookup":
            item.add_argument("--category", required=True)
            item.add_argument("--value", required=True)
    args = parser.parse_args(argv)
    engine = DerivedIndex(args.source, args.index)
    if args.command == "build":
        result = engine.rebuild()
        payload = result.__dict__
    elif args.command == "verify":
        payload = engine.verify()
    else:
        payload = {"status": "VERIFIED_TEST_ONLY", "results": engine.lookup(args.category, args.value)}
    print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(_main())
    except (IndexErrorBase, OSError, ValueError) as exc:
        print(f"INDEX_ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
