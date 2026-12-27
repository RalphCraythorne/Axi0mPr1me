# FILE: src/axiompr1me/profile.py
# WHAT THIS FILE DOES: PRODUCTION/TEST_ONLY profile values and the isolation guard (marker files; no bypass switch).
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module axiompr1me.profile; PRODUCTION/TEST_ONLY profile values and the isolation guard (marker files; no bypass switch)
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; local test evidence only; full Phase 1 exit gate NOT_QUALIFIED
import enum
import json
import os
from pathlib import Path

from axiompr1me.errors import ProfileError

MARKER_NAME = "PROFILE.marker.json"
MARKER_SCHEMA = 1
DESCENDANT_SCAN_DEPTH = 3


class Profile(enum.Enum):
    PRODUCTION = "PRODUCTION"
    TEST_ONLY = "TEST_ONLY"


def parse_profile(value):
    """Exact, case-sensitive match only. No trimming, aliases or defaults."""
    if not isinstance(value, str) or value not in Profile.__members__:
        raise ProfileError(
            "invalid profile %r; allowed exactly: PRODUCTION, TEST_ONLY" % (value,)
        )
    return Profile[value]


def read_marker(directory):
    """Return the Profile recorded in directory, or None if there is no marker."""
    path = Path(directory) / MARKER_NAME
    if not path.is_file():
        return None
    try:
        with open(path, "rb") as handle:
            data = json.loads(handle.read().decode("utf-8"))
    except (OSError, ValueError) as exc:
        raise ProfileError("corrupt profile marker at %s: %s" % (path, exc)) from exc
    if (
        not isinstance(data, dict)
        or set(data) != {"schema", "profile"}
        or data["schema"] != MARKER_SCHEMA
    ):
        raise ProfileError("malformed profile marker at %s" % path)
    return parse_profile(data["profile"])


def _descendant_dirs(root):
    found = []
    stack = [(root, 0)]
    while stack:
        current, depth = stack.pop()
        if depth >= DESCENDANT_SCAN_DEPTH:
            continue
        try:
            with os.scandir(current) as entries:
                children = sorted(
                    (Path(e.path) for e in entries if e.is_dir(follow_symlinks=False)),
                    key=lambda p: p.name,
                )
        except OSError:
            continue
        for child in children:
            found.append(child)
            stack.append((child, depth + 1))
    return found


def check_isolation(profile, resolved):
    """Reject if this directory, an ancestor or a descendant carries another profile."""
    candidates = [resolved, *resolved.parents]
    if resolved.is_dir():
        candidates.extend(_descendant_dirs(resolved))
    for candidate in candidates:
        marker = read_marker(candidate)
        if marker is not None and marker is not profile:
            raise ProfileError(
                "profile isolation violated: %s requested but %s is marked %s"
                % (profile.value, candidate, marker.value)
            )


def _write_marker(directory, profile):
    path = Path(directory) / MARKER_NAME
    payload = json.dumps({"profile": profile.value, "schema": MARKER_SCHEMA}, sort_keys=True)
    try:
        with open(path, "x", encoding="utf-8", newline="\n") as handle:
            handle.write(payload + "\n")
    except FileExistsError:
        pass


def enforce_profile(profile, data_dir, *, create=False):
    """Apply the guard. Returns (resolved_path, state). Writes only when create=True."""
    if not isinstance(profile, Profile):
        raise ProfileError("profile must be a Profile value")
    if data_dir is None or str(data_dir) == "":
        raise ProfileError("a data directory is required")
    resolved = Path(data_dir).resolve()
    if resolved.exists() and not resolved.is_dir():
        raise ProfileError("data directory path is not a directory: %s" % resolved)
    check_isolation(profile, resolved)
    if create:
        resolved.mkdir(parents=True, exist_ok=True)
        _write_marker(resolved, profile)
        check_isolation(profile, resolved)
    marker = read_marker(resolved) if resolved.is_dir() else None
    state = "INITIALISED" if marker is profile else "NOT_INITIALISED"
    return resolved, state
