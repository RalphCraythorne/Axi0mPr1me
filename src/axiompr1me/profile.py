# FILE: src/axiompr1me/profile.py
# WHAT THIS FILE DOES: PRODUCTION/TEST_ONLY profile values and a fail-closed isolation guard.
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module axiompr1me.profile; PRODUCTION/TEST_ONLY profile values and fail-closed data-directory isolation guard
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; hardening changes require new test execution; full Phase 1 exit gate NOT_QUALIFIED
import enum
import json
import os
import stat
from pathlib import Path

from axiompr1me.errors import ProfileError

MARKER_NAME = "PROFILE.marker.json"
MARKER_SCHEMA = 1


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
    """Read one regular, non-symlink marker; inspection errors reject access."""
    path = Path(directory) / MARKER_NAME
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    except OSError as exc:
        raise ProfileError("cannot inspect profile marker at %s: %s" % (path, exc)) from exc
    if not stat.S_ISREG(info.st_mode):
        raise ProfileError("profile marker must be a regular, non-symlink file: %s" % path)
    try:
        with open(path, "rb") as handle:
            data = json.loads(handle.read().decode("utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        raise ProfileError("cannot read valid profile marker at %s: %s" % (path, exc)) from exc
    if (
        not isinstance(data, dict)
        or set(data) != {"schema", "profile"}
        or data["schema"] != MARKER_SCHEMA
    ):
        raise ProfileError("malformed profile marker at %s" % path)
    return parse_profile(data["profile"])


def _is_directory(path):
    """Return False only for a missing path; inspection errors fail closed."""
    try:
        info = Path(path).stat()
    except FileNotFoundError:
        return False
    except OSError as exc:
        raise ProfileError("cannot inspect data directory %s: %s" % (path, exc)) from exc
    if not stat.S_ISDIR(info.st_mode):
        raise ProfileError("data directory path is not a directory: %s" % path)
    return True


def _descendant_dirs(root):
    """Enumerate every real descendant directory; never skip an inspection failure."""
    found = []
    stack = [Path(root)]
    while stack:
        current = stack.pop()
        try:
            with os.scandir(current) as entries:
                children = []
                for entry in entries:
                    try:
                        is_dir = entry.is_dir(follow_symlinks=False)
                    except OSError as exc:
                        raise ProfileError(
                            "cannot inspect child of profile directory %s: %s" % (current, exc)
                        ) from exc
                    if is_dir:
                        children.append(Path(entry.path))
        except ProfileError:
            raise
        except OSError as exc:
            raise ProfileError(
                "cannot inspect profile directory %s: %s" % (current, exc)
            ) from exc
        children.sort(key=lambda p: p.name)
        found.extend(children)
        stack.extend(children)
    return found


def check_isolation(profile, resolved):
    """Reject if the selected directory, an ancestor or any descendant has another profile."""
    resolved = Path(resolved)
    candidates = [resolved, *resolved.parents]
    if _is_directory(resolved):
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
        # The caller re-reads and validates the existing marker after this race.
        pass
    except OSError as exc:
        raise ProfileError("cannot create profile marker at %s: %s" % (path, exc)) from exc


def enforce_profile(profile, data_dir, *, create=False):
    """Apply the guard. Returns (resolved_path, state). Writes only when create=True."""
    if not isinstance(profile, Profile):
        raise ProfileError("profile must be a Profile value")
    if data_dir is None or str(data_dir) == "":
        raise ProfileError("a data directory is required")
    resolved = Path(data_dir).resolve()
    _is_directory(resolved)
    check_isolation(profile, resolved)
    if create:
        try:
            resolved.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            raise ProfileError("cannot create data directory %s: %s" % (resolved, exc)) from exc
        _write_marker(resolved, profile)
        check_isolation(profile, resolved)
    marker = read_marker(resolved) if _is_directory(resolved) else None
    state = "INITIALISED" if marker is profile else "NOT_INITIALISED"
    return resolved, state
