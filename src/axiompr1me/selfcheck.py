# FILE: src/axiompr1me/selfcheck.py
# WHAT THIS FILE DOES: Machine-readable PASS/FAIL/NOT_TESTED self-check. Phase 1 scope only; never claims production qualification.
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module axiompr1me.selfcheck; Machine-readable PASS/FAIL/NOT_TESTED self-check. Phase 1 scope only; never claims production qualification
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; local test evidence only; full Phase 1 exit gate NOT_QUALIFIED
import sys

from axiompr1me import __version__
from axiompr1me.errors import ProfileError
from axiompr1me.profile import Profile, enforce_profile

SCOPE = "Phase 1 skeleton self-check only; not production qualification or independent review"


def run_self_check(config):
    checks = []

    def add(name, status, detail):
        checks.append({"detail": detail, "name": name, "status": status})

    ok = sys.version_info >= (3, 11)
    add("python_version", "PASS" if ok else "FAIL", "requires 3.11+; running %d.%d" % sys.version_info[:2])
    add("package_version", "PASS", __version__)
    state = None
    try:
        _resolved, state = enforce_profile(config.profile, config.data_dir)
        add("profile_guard", "PASS", "isolation rules satisfied for %s" % config.profile.value)
    except ProfileError as exc:
        add("profile_guard", "FAIL", str(exc))
    if state == "INITIALISED":
        add("data_dir", "PASS", "marker present for this profile")
    elif state == "NOT_INITIALISED":
        add("data_dir", "NOT_TESTED", "data directory not initialised; run init")
    if config.profile is Profile.PRODUCTION:
        add("production_qualification", "NOT_TESTED", "PRODUCTION runtime is NOT_QUALIFIED at Phase 1")
    statuses = {c["status"] for c in checks}
    overall = "FAIL" if "FAIL" in statuses else ("NOT_TESTED" if "NOT_TESTED" in statuses else "PASS")
    return {
        "checks": checks,
        "overall": overall,
        "package_version": __version__,
        "profile": config.profile.value,
        "report": "axiompr1me-self-check",
        "schema": 1,
        "scope": SCOPE,
    }
