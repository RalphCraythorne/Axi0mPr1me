#!/usr/bin/env python3
# SPECIFICATION AUTHORITY: Item 003.01 §§18–20 and controlled Item002 operating authority.
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0065,REQ-0068,REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: Item002 stage execution and repository control, not PRIME runtime logic.
# IMPLEMENTATION_SCOPE: GOVERNANCE_ONLY
# File identity: 002.26
# Owner: Item 002 — item/002-project-instructions
# Purpose: reusable historical-tree, final-tree and stage acceptance validator.
# Scope: read-only. Does not write repository files or alter refs.

from __future__ import annotations

import argparse
import csv
import fnmatch
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

RATIFIED_MSSV_BLOB = "8a8092832c03beede824cbdabad4cafe354cb560"
REQUIRED_BRANCHES = [
    "main",
    "item/000-project-foundation",
    "item/001-master-register",
    "item/002-project-instructions",
    "item/003-master-system-specification",
    "item/004-matrix-and-provenance",
    "item/005-change-and-review-control",
    "item/006-completion-and-capability",
    "item/007-prime-runtime-core",
    "item/008-arc-orchestrator",
    "item/009-semantic-tester",
    "item/010-evidence-trust-security",
    "item/011-data-memory-provenance",
    "item/012-input-reasoning-workbench",
    "item/013-controlled-artefacts",
    "item/014-source-integration-and-migration",
    "item/015-prime-menu-and-control",
    "item/016-action",
]
EXPECTED_FOLDERS = [
    "000_PROJECT_FOUNDATION",
    "001_MASTER_REGISTER",
    "002_PROJECT_INSTRUCTIONS",
    "003_MASTER_SYSTEM_SPECIFICATION",
    "004_MATRIX_AND_PROVENANCE",
    "005_CHANGE_AND_REVIEW_CONTROL",
    "006_COMPLETION_AND_CAPABILITY",
    "007_PRIME_RUNTIME_CORE",
    "008_ARC_ORCHESTRATOR",
    "009_SEMANTIC_TESTER",
    "010_EVIDENCE_TRUST_SECURITY",
    "011_DATA_MEMORY_PROVENANCE",
    "012_INPUT_REASONING_WORKBENCH",
    "013_CONTROLLED_ARTEFACTS",
    "014_SOURCE_INTEGRATION_AND_MIGRATION",
    "015_PRIME_MENU_AND_CONTROL",
    "016_ACTION",
]
FORBIDDEN_ROOTS = {
    "10-PRIME", "10-PRIME-39", "M2M", "PCO", "COG2", "DRME",
    "HISTORICAL_REFERENCE", "specification-history", "phase2-testonly",
    "_A_C_T_I_O_N_", "tRaXiOm",
}
ID_PREFIX = re.compile(r"^([0-9]{3})[.]([0-9]{2,3})(?:_|[.-])")
ID_SUFFIX = re.compile(r"(?:^|_)([0-9]{3})_([0-9]{2,3})(?:_|[.-]|$)")
STAGE_FILES = {
    "00": "002_PROJECT_INSTRUCTIONS/002.13_STAGE_00_ARCHIVE.ps1",
    "01": "002_PROJECT_INSTRUCTIONS/002.14_STAGE_01_HISTORY_AUDIT.ps1",
    "02": "002_PROJECT_INSTRUCTIONS/002.15_STAGE_02_FOUNDATION.ps1",
    "03": "002_PROJECT_INSTRUCTIONS/002.16_STAGE_03_PLATFORM.ps1",
    "04": "002_PROJECT_INSTRUCTIONS/002.17_STAGE_04_CONTROLLED_ARTEFACTS.ps1",
    "05": "002_PROJECT_INSTRUCTIONS/002.18_STAGE_05_RUNTIME_ARC.ps1",
    "06": "002_PROJECT_INSTRUCTIONS/002.19_STAGE_06_EVIDENCE_DATA.ps1",
    "07": "002_PROJECT_INSTRUCTIONS/002.20_STAGE_07_INTERFACES_MENU_ACTION.ps1",
    "08": "002_PROJECT_INSTRUCTIONS/002.21_STAGE_08_SEMANTIC_TESTER.ps1",
    "09": "002_PROJECT_INSTRUCTIONS/002.22_STAGE_09_SOURCE_MIGRATION.ps1",
    "10": "002_PROJECT_INSTRUCTIONS/002.23_STAGE_10_FINAL_VERIFY.ps1",
}

def run_git(root: Path, *args: str, check: bool = True) -> str:
    p = subprocess.run(
        ["git", *args], cwd=str(root), text=True, encoding="utf-8",
        errors="replace", stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if check and p.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed ({p.returncode}): {p.stderr.strip()}")
    return p.stdout.strip()

def run_git_bytes(root: Path, *args: str) -> bytes:
    p = subprocess.run(["git", *args], cwd=str(root), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError(
            f"git {' '.join(args)} failed ({p.returncode}): "
            + p.stderr.decode("utf-8", "replace").strip()
        )
    return p.stdout

def tree_entries(root: Path, commit: str) -> list[dict[str, str]]:
    raw = run_git_bytes(root, "ls-tree", "-r", "-z", "--full-tree", commit)
    entries: list[dict[str, str]] = []
    for record in raw.split(bytes([0])):
        if not record:
            continue
        meta, path_bytes = record.split(bytes([9]), 1)
        mode, kind, sha = meta.decode("ascii").split()
        path = path_bytes.decode("utf-8", "surrogateescape")
        if kind == "blob":
            entries.append({"path": path, "sha": sha, "mode": mode})
    return entries

def blob_text(root: Path, commit: str, path: str) -> str | None:
    p = subprocess.run(
        ["git", "show", f"{commit}:{path}"], cwd=str(root),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if p.returncode:
        return None
    return p.stdout.decode("utf-8", "replace")

def file_id_from_name(name: str) -> str | None:
    m = ID_PREFIX.match(name)
    if m:
        return f"{m.group(1)}.{m.group(2)}"
    m = ID_SUFFIX.search(name)
    if m:
        return f"{m.group(1)}.{m.group(2)}"
    return None

def load_register(root: Path, commit: str) -> tuple[dict[str, Any] | None, dict[str, str]]:
    text = blob_text(root, commit, "001_MASTER_REGISTER/001.02_MASTER_FILE_REGISTER.json")
    if not text:
        return None, {}
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return None, {}
    mappings: dict[str, str] = {}
    for row in data.get("current_tree_files", []):
        if isinstance(row, dict) and row.get("path") and row.get("file_id"):
            mappings[str(row["path"])] = str(row["file_id"])
    return data, mappings

def registered_fixed_paths(register: dict[str, Any] | None, mappings: dict[str, str]) -> dict[str, str]:
    result = {
        "README.md": "000.05",
        "AGENTS.md": "000.03",
        ".gitignore": "000.04",
    }
    if register:
        for entry in register.get("fixed_path_exceptions", []):
            if not isinstance(entry, dict):
                continue
            path = entry.get("path")
            file_id = entry.get("file_id")
            if path and file_id and "*" not in str(path):
                result[str(path)] = str(file_id)
    for path, file_id in mappings.items():
        if path in result or path.startswith(".github/workflows/") or path.endswith(".py"):
            result.setdefault(path, file_id)
    return result

def validate_tree(root: Path, commit: str, strict_final: bool = False) -> list[str]:
    entries = tree_entries(root, commit)
    paths = {e["path"] for e in entries}
    violations: list[str] = []
    register, mappings = load_register(root, commit)
    fixed = registered_fixed_paths(register, mappings)
    seen_ids: dict[str, str] = {}
    for entry in entries:
        path = entry["path"]
        leaf = PurePosixPath(path).name
        parts = PurePosixPath(path).parts

        if leaf == "__init__.py":
            violations.append("FORBIDDEN_INIT_PY:" + path)
        if leaf == "000_PROJECT_HISTORY.md":
            violations.append("FORBIDDEN_PROJECT_HISTORY_FILE:" + path)
        if any(part in FORBIDDEN_ROOTS for part in parts):
            violations.append("FORBIDDEN_LEGACY_FOLDER:" + path)

        file_id = file_id_from_name(leaf)
        if not file_id:
            file_id = mappings.get(path) or fixed.get(path)
        if not file_id:
            violations.append("FILENAME_MISSING_ITEM_FILE_ID:" + path)
            continue

        if file_id in seen_ids and seen_ids[file_id] != path:
            violations.append(
                "DUPLICATE_FILE_ID:" + file_id + ":" + seen_ids[file_id] + ":" + path
            )
        else:
            seen_ids[file_id] = path

        if not (ID_PREFIX.match(leaf) or ID_SUFFIX.search(leaf)):
            if path not in fixed and path not in mappings:
                violations.append("FIXED_PATH_NOT_REGISTERED:" + path)
        if file_id[:3].isdigit():
            expected_owner = file_id[:3]
            folder = next((p for p in parts if re.match(r"^[0-9]{3}_", p)), None)
            if folder and folder[:3] != expected_owner:
                violations.append(
                    "OWNER_FOLDER_MISMATCH:" + path + ":ID=" + file_id + ":FOLDER=" + folder
                )

    required_spec = "003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md"
    if required_spec not in paths:
        violations.append("RATIFIED_MSSV_003_01_MISSING")
    else:
        actual = run_git(root, "rev-parse", f"{commit}:{required_spec}")
        if actual != RATIFIED_MSSV_BLOB:
            violations.append("RATIFIED_MSSV_BLOB_MISMATCH:" + actual)

    candidate = "003_MASTER_SYSTEM_SPECIFICATION/003.02_MSSV_V2_1_0_CANDIDATE.md"
    if candidate not in paths:
        violations.append("UNRATIFIED_CANDIDATE_003_02_MISSING")
    else:
        body = blob_text(root, commit, candidate) or ""
        if "V2.1.0" not in body or "UNRATIFIED" not in body.upper() or "NOT OPERATIVE" not in body.upper():
            violations.append("CANDIDATE_NOT_MARKED_UNRATIFIED:" + candidate)

    requirements = "003_MASTER_SYSTEM_SPECIFICATION/003.03_REQUIREMENTS_REGISTER.csv"
    if requirements not in paths:
        violations.append("REQUIREMENTS_REGISTER_003_03_MISSING")

    if strict_final:
        for folder in EXPECTED_FOLDERS:
            if not any(p == folder or p.startswith(folder + "/") for p in paths):
                violations.append("REQUIRED_ITEM_FOLDER_MISSING:" + folder)
        if register is None:
            violations.append("MASTER_FILE_REGISTER_UNREADABLE")
        else:
            listed = set(mappings)
            actual_paths = set(paths)
            missing = sorted(listed - actual_paths)
            unlisted = sorted(actual_paths - listed)
            if missing:
                violations.append("REGISTER_PATH_MISSING:" + ",".join(missing[:10]))
            if unlisted:
                violations.append("FILE_NOT_IN_MASTER_REGISTER:" + ",".join(unlisted[:10]))
            ids = [row.get("file_id") for row in register.get("current_tree_files", []) if isinstance(row, dict)]
            if len(ids) != len(set(ids)):
                violations.append("MASTER_REGISTER_DUPLICATE_FILE_ID")
    return sorted(set(violations))

def remote_branches(root: Path) -> set[str]:
    raw = run_git(root, "ls-remote", "--heads", "origin")
    found = set()
    for line in raw.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[1].startswith("refs/heads/"):
            found.add(parts[1][len("refs/heads/"):])
    return found

def validate_final_refs(root: Path) -> list[str]:
    actual = remote_branches(root)
    expected = set(REQUIRED_BRANCHES)
    errors = []
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing:
        errors.append("MISSING_REQUIRED_BRANCHES:" + ",".join(missing))
    if extra:
        errors.append("UNEXPECTED_BRANCHES:" + ",".join(extra))
    return errors

def stage_checks(root: Path, stage: str) -> tuple[list[str], str]:
    paths = {e["path"] for e in tree_entries(root, run_git(root, "rev-parse", "HEAD"))}
    missing: list[str] = []
    if stage == "00":
        snap_path = "002_PROJECT_INSTRUCTIONS/002.08_ARCHIVE_REF_SNAPSHOT.json"
        text = blob_text(root, run_git(root, "rev-parse", "HEAD"), snap_path)
        if not text:
            missing.append(snap_path)
        else:
            data = json.loads(text)
            tags = data.get("refs", [])
            refs = remote_branches(root)
            if data.get("ref_count") != len(tags):
                missing.append("ARCHIVE_SNAPSHOT_COUNT_MISMATCH")
            if set(x.get("name") for x in tags) != refs:
                missing.append("ARCHIVE_SNAPSHOT_DOES_NOT_MATCH_CURRENT_REFS")
            for item in tags:
                tag = item.get("archive_tag")
                expected = item.get("commit_sha")
                actual = run_git(root, "rev-parse", f"refs/tags/{tag}^{{}}", check=False)
                if actual != expected:
                    missing.append("ARCHIVE_TAG_MISMATCH:" + str(tag))
    elif stage == "01":
        audit = audit_history(root)
        if audit.get("historical_invariant_result") != "PASS":
            return [], "FAIL"
    elif stage == "02":
        for i in range(7):
            folder = EXPECTED_FOLDERS[i]
            if not any(p.startswith(folder + "/") for p in paths):
                missing.append(folder)
        for p in [
            "003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md",
            "003_MASTER_SYSTEM_SPECIFICATION/003.02_MSSV_V2_1_0_CANDIDATE.md",
            "003_MASTER_SYSTEM_SPECIFICATION/003.03_REQUIREMENTS_REGISTER.csv",
        ]:
            if p not in paths:
                missing.append(p)
        if "003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md" in paths:
            sha = run_git(root, "rev-parse", "HEAD:003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md")
            if sha != RATIFIED_MSSV_BLOB:
                missing.append("MSSV_V2_0_0_BLOB_MISMATCH")
    elif stage == "03":
        for p in list(STAGE_FILES.values()) + [
            "002_PROJECT_INSTRUCTIONS/002.24_MAIN_RULESET.json",
            "002_PROJECT_INSTRUCTIONS/002.25_RULESET_OWNER_CONFIGURATION.md",
            "002_PROJECT_INSTRUCTIONS/002.26_REPOSITORY_HISTORY_VALIDATOR.py",
        ]:
            if p not in paths:
                missing.append(p)
        rules = blob_text(root, run_git(root, "rev-parse", "HEAD"), "002_PROJECT_INSTRUCTIONS/002.24_MAIN_RULESET.json")
        if rules:
            try:
                data = json.loads(rules)
                if data.get("target") != "branch" or data.get("enforcement") != "active":
                    missing.append("RULESET_TARGET_OR_ENFORCEMENT_INVALID")
            except Exception:
                missing.append("RULESET_JSON_INVALID")
    elif stage == "04":
        expected = [
            "013_CONTROLLED_ARTEFACTS/013.01_DOMAIN_ONTOLOGY.json",
            "013_CONTROLLED_ARTEFACTS/013.02_ACTIVATION_MATRIX.csv",
            "013_CONTROLLED_ARTEFACTS/013.03_CRITICALITY_TABLE.csv",
            "013_CONTROLLED_ARTEFACTS/013.04_ENGINE_BINDING_MANIFEST.json",
            "013_CONTROLLED_ARTEFACTS/013.12_AGGREGATION_RULES.json",
            "013_CONTROLLED_ARTEFACTS/013.13_MIGRATION_POLICY.json",
            "013_CONTROLLED_ARTEFACTS/013.14_ARTIFACT_MANIFEST.json",
            "013_CONTROLLED_ARTEFACTS/013.15_TEST_VECTORS.json",
        ]
        missing += [p for p in expected if p not in paths]
    elif stage == "05":
        expected = [
            "007_PRIME_RUNTIME_CORE/007.01_RECORD_MODEL.md",
            "007_PRIME_RUNTIME_CORE/007.02_RECORD_MODEL.py",
            "007_PRIME_RUNTIME_CORE/007.03_DISPATCHER.py",
            "008_ARC_ORCHESTRATOR/008.01_ARC_LIFECYCLE.md",
        ]
        missing += [p for p in expected if p not in paths]
    elif stage == "06":
        expected = [
            "010_EVIDENCE_TRUST_SECURITY/010.01_GATE_MODEL.md",
            "010_EVIDENCE_TRUST_SECURITY/010.02_RECEIPT_SCHEMA.json",
            "011_DATA_MEMORY_PROVENANCE/011.01_LEDGER_MODEL.md",
            "011_DATA_MEMORY_PROVENANCE/011.02_EVENT_CHAIN.py",
        ]
        missing += [p for p in expected if p not in paths]
    elif stage == "07":
        expected = [
            "012_INPUT_REASONING_WORKBENCH/012.01_INTERFACE_SPEC.md",
            "015_PRIME_MENU_AND_CONTROL/015.01_MENU_ROUTING_AND_DAGRE.md",
            "015_PRIME_MENU_AND_CONTROL/015.02_DAGRE_GRAPH_SCHEMA.json",
            "016_ACTION/016.01_ACTION_INDEX.md",
        ]
        missing += [p for p in expected if p not in paths]
    elif stage == "08":
        expected = [
            "009_SEMANTIC_TESTER/009.01_TEST_STRATEGY.md",
            "009_SEMANTIC_TESTER/009.02_REQUIREMENT_TRACEABILITY.csv",
            "009_SEMANTIC_TESTER/009.03_STEST_RUNNER.py",
        ]
        missing += [p for p in expected if p not in paths]
    elif stage == "09":
        expected = [
            "014_SOURCE_INTEGRATION_AND_MIGRATION/014.01_SOURCE_INVENTORY.csv",
            "014_SOURCE_INTEGRATION_AND_MIGRATION/014.02_SOURCE_RECONCILIATION.csv",
        ]
        missing += [p for p in expected if p not in paths]
    elif stage == "10":
        violations = validate_tree(root, run_git(root, "rev-parse", "HEAD"), strict_final=True)
        missing += violations
        missing += validate_final_refs(root)
    return missing, "PASS" if not missing else "NOT_TESTED"

def audit_history(root: Path) -> dict[str, Any]:
    ref = run_git(root, "rev-parse", "refs/remotes/origin/main", check=False) or run_git(root, "rev-parse", "main")
    commits = run_git(root, "rev-list", "--reverse", ref).splitlines()
    result: dict[str, Any] = {
        "schema": "axiompr1me-history-audit/1.0",
        "audit_time_utc": datetime.now(timezone.utc).isoformat(),
        "main_head": ref,
        "commits_examined": 0,
        "earliest_fault": None,
        "historical_invariant_result": "NOT_TESTED",
    }
    for position, commit in enumerate(commits, 1):
        violations = validate_tree(root, commit, strict_final=False)
        result["commits_examined"] = position
        if violations:
            result["earliest_fault"] = {
                "position": position,
                "commit": commit,
                "tree": run_git(root, "rev-parse", f"{commit}^{{tree}}"),
                "violations": violations,
            }
            result["historical_invariant_result"] = "FAIL"
            return result
    result["historical_invariant_result"] = "PASS"
    return result

def main() -> int:
    parser = argparse.ArgumentParser(description="Axi0mPr1me repository/history validator")
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--mode", choices=("history", "tree", "final", "stage"), required=True)
    parser.add_argument("--commit", default="HEAD")
    parser.add_argument("--stage", choices=tuple(f"{i:02d}" for i in range(11)))
    parser.add_argument("--receipt", default="")
    args = parser.parse_args()
    root = Path(args.repo_root).resolve()
    head = run_git(root, "rev-parse", args.commit)
    record: dict[str, Any] = {
        "schema": "axiompr1me-stage-receipt/1.0",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "run_id": os.environ.get("PRIME_STAGE_RUN_ID", "NOT_PROVIDED"),
        "actor": os.environ.get("USERNAME") or os.environ.get("USER") or "UNKNOWN",
        "execution_source": os.environ.get("PRIME_EXECUTION_SOURCE", "OWNER_OR_CI"),
        "operating_system": platform.platform(),
        "python_version": sys.version,
        "git_version": run_git(root, "--version"),
        "powershell_version": os.environ.get("PRIME_PWSH_VERSION", "NOT_PROVIDED"),
        "repository_root": str(root),
        "branch": run_git(root, "branch", "--show-current"),
        "commit": head,
        "mode": args.mode,
        "status": "NOT_TESTED",
        "checks": [],
        "limitations": [],
    }
    if args.mode == "history":
        details = audit_history(root)
        record.update(details)
        record["status"] = details["historical_invariant_result"]
    elif args.mode == "tree":
        violations = validate_tree(root, head, strict_final=False)
        record["status"] = "PASS" if not violations else "FAIL"
        record["checks"] = [{"name": "tree_invariants", "status": record["status"], "violations": violations}]
    elif args.mode == "final":
        violations = validate_tree(root, head, strict_final=True) + validate_final_refs(root)
        record["status"] = "PASS" if not violations else "FAIL"
        record["checks"] = [{"name": "final_repository_invariants", "status": record["status"], "violations": sorted(set(violations))}]
    else:
        if not args.stage:
            parser.error("--stage is required in stage mode")
        missing, outcome = stage_checks(root, args.stage)
        record["stage"] = args.stage
        record["status"] = outcome
        record["checks"] = [{"name": "stage_" + args.stage, "status": outcome, "missing_or_failed": missing}]
        if missing:
            record["limitations"].append("Required stage artifacts or checks are missing; this stage is NOT_TESTED.")
    if args.receipt:
        receipt = Path(args.receipt)
        receipt.parent.mkdir(parents=True, exist_ok=True)
        receipt.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        record["receipt_path"] = str(receipt)
    print(json.dumps(record, indent=2))
    # Historical audit is an inspection that may correctly discover FAIL.
    # Stage checks return non-zero when not tested or failed so the caller cannot mistake it for PASS.
    if args.mode == "stage" and record["status"] != "PASS":
        return 2
    if args.mode in ("tree", "final") and record["status"] != "PASS":
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
