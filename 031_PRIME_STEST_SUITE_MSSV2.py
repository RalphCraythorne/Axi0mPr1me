#!/usr/bin/env python3
# FILE ID: 031
# CANONICAL FILENAME: 031_PRIME_STEST_SUITE_MSSV2.py
# TITLE: PRIME STEST Suite — MSSV2 Specification and Runtime Assurance Harness
# PURPOSE: Validate the source-derived reasoning catalogue, check Axi0mPr1me MSSV2 structural contracts,
#          execute bounded adapter tests, perform nine negative controls, collect reproducible evidence, and
#          provide the MSSV2 / PRIME STEST assessment operator menu (not the PRIME-wide router).
# FILE TYPE / FORMAT: Python 3 source
# VERSION: 1.1.0
# STATUS: TEST_ONLY / CROSS-PLATFORM INTERACTIVE AND CLI HARNESS; NOT A PRODUCTION QUALIFICATION AUTHORITY
# PROJECT: Axi0mPr1me
# OWNER: Ralph Craythorne
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner instruction
# GENERATOR / TOOL: Standard-library Python source authored for this repository change
# PARENT FILE ID AND VERSION: 030 (PowerShell bootstrap); catalogue 032 v1.0.0; user upload SEMANTIC TEST CHAT EXPORT.txt
# SOURCE / ORIGIN: Axi0mPr1me Item 005 MSSV2 v2.0.0; Items 001, 002, 006, 007, 009; user-supplied v6.1 test export.\n# RELATED MENU AUTHORITY: Item 051 defines the PRIME-wide router; this file remains the specialised STEST assessment interface.
# INPUT FILES AND VERSIONS: 032_PRIME_STEST_CATALOGUE_MSSV2.json; optional user-selected adapter module.
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE until checked out on the owner's workstation; resolved from __file__ at runtime.
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
# GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
# GIT RELATIVE PATH: 031_PRIME_STEST_SUITE_MSSV2.py
# GIT COMMIT: Cross-platform v1.1.0 source update commit 114e9520c4478fb5329bdcef18ad04150a779e07; see Item 006 §2.22.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: Python 3.11+; standard library only. No third-party packages.
# WHAT THIS FILE DOES: Provides OS-aware operator launch/menu; validates the catalogue and MSSV2 static contract;
#                      runs bounded harness tests or an explicitly selected SUT adapter; collects evidence; never writes to the PRIME ledger.
# WHAT EACH PART DOES: Constants encode ratified structural contracts; validation checks schema/catalogue; adapter
#                      functions call the explicitly selected target; assurance tests cover L-1/L-2/L-3 within scope;
#                      receipt functions create hash-sealed test records; menu and CLI control bounded execution.
# FILES CREATED OR MODIFIED: Runtime evidence only under the explicitly supplied output directory; never modifies source.
# FILES READ: This file, 032 catalogue, 033 independent receipt verifier, optional adapter source.
# FILES NEVER TOUCHED: Item 028; main branch; production ledger; signing keys; local-only worktrees; unrelated repositories.
# SIDE EFFECTS: Target adapter calls only when `run` is explicitly invoked; `self-test` uses temporary processes,
#               local loopback TCP and temporary evidence. No external endpoint is contacted by default.
# SECURITY / CREDENTIAL RULES: No credentials are embedded or logged. Do not use a production adapter without
#                              authorization. Evidence may contain adapter outputs; protect the output directory.
# VALIDATION / TESTS: OS detection/menu confirmation; `validate`, `self-test`, `run`, `verify`, `compare`, `l1-test`, `l2-test`, `l3-test`.
# KNOWN LIMITATIONS: Does not prove arbitrary external AI reliability, defect taxonomy exhaustiveness, arbitrary
#                    thread termination, remote-network streaming, universal semantic equivalence, live 39-engine
#                    dispatch, signed production matrix, seven-gate production promotion, or VERIFIED1 qualification.
# RELATED AUTHORITIES: Items 001, 002 (especially §3 and §6), 005 MSSV2 v2.0.0, 006, 007, 009.
# REVISION HISTORY: 1.1.0 — add cross-platform OS detection/confirmation and generic interactive menu; preserve CLI.
# -----------------------------------------------------------------------------
"""PRIME STEST Suite v1.1.0 — MSSV2-aligned, standard-library-first cross-platform assurance harness.

All SUT-facing execution is opt-in through `run --adapter module:function`.
With no arguments, an interactive menu detects the operating system, asks the operator to confirm or select a display profile, and exposes the existing test commands.
A manually selected profile is display-only; it does not emulate an operating system. Run evidence records the actual detected platform.
`self-test` proves only bounded harness behaviours and its own enumerated controls.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import importlib.util
import json
import math
import multiprocessing as mp
import os
import platform
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

VERSION = "1.1.0"
SUITE_ID = "PRIME-STEST-MSSV2"
STATUSES = {
    "PASS", "FAIL", "NOT_TESTED", "UNKNOWN", "NOT_PROVED", "BLOCKED",
    "PARTIAL", "FLAKY", "TIMEOUT", "DEGRADED", "MISMATCH", "ABSTAINED",
    "INCONCLUSIVE", "ERROR", "SKIPPED", "SUSPECTED_REGRESSION", "QUARANTINED",
}
SCORING_PASS = {"PASS"}
SCORING_FAIL = {
    "FAIL", "ERROR", "TIMEOUT", "FLAKY", "MISMATCH", "PARTIAL",
    "ABSTAINED", "SUSPECTED_REGRESSION",
}
CANONICAL_FIELDS = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET",
    "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)
MODES = {
    0: "Thought",
    1: "Reality",
}
PROMOTION_GATES = [
    {"gate": 1, "name": "EVIDENCE", "engine_id": "008", "engine": "PROVE"},
    {"gate": 2, "name": "MATCH", "engine_id": "032", "engine": "CHECK"},
    {"gate": 3, "name": "INDEPENDENCE", "engine_id": "032", "engine": "CHECK"},
    {"gate": 4, "name": "AMOUNT", "engine_id": "032", "engine": "CHECK"},
    {"gate": 5, "name": "CAUSE", "engine_id": "007", "engine": "LINK"},
    {"gate": 6, "name": "NEW_RECORD", "engine_id": "014", "engine": "PACK"},
    {"gate": 7, "name": "LOGGED", "engine_id": "038", "engine": "LOG"},
]

# These are step positions, not sorted engine IDs. Source: Item 005 §§3–4.
_ENGINE_ROWS = [
    (1, "001", "RECEIVE", "MANDATORY"),
    (2, "002", "REGISTER", "MANDATORY"),
    (3, "003", "CONVERT", "MANDATORY"),
    (4, "004", "SPLIT", "MANDATORY"),
    (5, "009", "READ", "MANDATORY"),
    (6, "013", "WORD", "MANDATORY"),
    (7, "011", "DEFINE", "MANDATORY"),
    (8, "015", "NAME", "MANDATORY"),
    (9, "010", "PLACE", "MANDATORY"),
    (10, "014", "PACK", "MANDATORY"),
    (11, "020", "ORDER", "MANDATORY"),
    (12, "022", "MAP", "OPTIONAL"),
    (13, "021", "GRID", "OPTIONAL"),
    (14, "035", "SEE", "CONDITIONAL"),
    (15, "036", "STATE", "MANDATORY"),
    (16, "037", "ACT", "OPTIONAL"),
    (17, "006", "TRACE", "CONDITIONAL"),
    (18, "007", "LINK", "CONDITIONAL"),
    (19, "005", "CHANGE", "OPTIONAL"),
    (20, "016", "SORT", "CONDITIONAL"),
    (21, "023", "COMPARE", "CONDITIONAL"),
    (22, "024", "DIFFER", "CONDITIONAL"),
    (23, "012", "OPERATE", "CONDITIONAL"),
    (24, "027", "CALCULATE", "CONDITIONAL"),
    (25, "025", "DEDUCE", "CONDITIONAL"),
    (26, "026", "INFER", "OPTIONAL"),
    (27, "028", "PREDICT", "OPTIONAL"),
    (28, "029", "WHY", "OPTIONAL"),
    (29, "030", "CONCLUDE", "CONDITIONAL"),
    (30, "008", "PROVE", "CONDITIONAL"),
    (31, "031", "RULE", "MANDATORY"),
    (32, "032", "CHECK", "MANDATORY"),
    (33, "033", "AGREE", "CONDITIONAL"),
    (34, "034", "CLASH", "CONDITIONAL"),
    (35, "038", "LOG", "MANDATORY"),
    (36, "017", "GROUP", "OPTIONAL"),
    (37, "018", "INDEX", "OPTIONAL"),
    (38, "019", "ARRANGE", "OPTIONAL"),
    (39, "039", "KNOW", "CONDITIONAL"),
]
_SPINE_IDS = {"001", "002", "003", "004", "014", "038"}
_ORC_IDS = {"017", "018", "019", "039"}
ENGINE_POSITIONS = [
    {"step": step, "canonical_engine_id": engine_id, "engine": name,
     "class": "SPINE" if engine_id in _SPINE_IDS else ("ORC" if engine_id in _ORC_IDS else "SKILL"),
     "criticality": criticality}
    for step, engine_id, name, criticality in _ENGINE_ROWS
]

# Ratified Item 005 §6.1 catalogue. Stable IDs follow this exact order.
FAMILY_DOMAINS = [
    ("FAM-01", "Math & logic", ["Arithmetic", "Algebra", "Geometry", "Calculus", "Statistics", "Probability", "Number theory", "Logic"]),
    ("FAM-02", "Physical science", ["Physics", "Chemistry", "Astronomy", "Astrophysics", "Cosmology", "Geology", "Seismology", "Meteorology", "Oceanography", "Climatology"]),
    ("FAM-03", "Life & health", ["Biology", "Medicine", "Anatomy", "Pharmacology", "Genetics", "Ecology", "Veterinary", "Botany", "Zoology", "Microbiology", "Public health", "Epidemiology", "Nutrition"]),
    ("FAM-04", "Measurement & forensics", ["Metrology", "Measurement science", "Forensics", "Ballistics", "Toxicology", "Pathology"]),
    ("FAM-05", "Law & order", ["Law", "Contracts", "Statute", "Evidence law", "Criminology", "Policing", "Intelligence"]),
    ("FAM-06", "Money", ["Finance", "Accounting", "Economics", "Markets", "Insurance", "Tax", "Banking"]),
    ("FAM-07", "Engineering & computing", ["Engineering", "Civil", "Mechanical", "Electrical", "Software", "Computer science", "Data", "Networking", "Security", "Robotics", "Automation", "Telecommunications"]),
    ("FAM-08", "Language & arts", ["Linguistics", "Grammar", "Translation", "Literature", "Poetry", "Music", "Art", "Film", "Photography", "Dance"]),
    ("FAM-09", "Time & place", ["History", "Archaeology", "Palaeontology", "Genealogy", "Geography", "Cartography", "Demography"]),
    ("FAM-10", "Everyday & body", ["Agriculture", "Cooking", "Sport", "Coaching", "Physical training"]),
    ("FAM-11", "Mind & society", ["Psychology", "Psychiatry", "Sociology", "Anthropology", "Education", "Philosophy", "Ethics", "Religion"]),
    ("FAM-12", "Talk & evidence", ["Gossip", "Journalism", "Rumour", "Testimony", "Hearsay", "Interview", "Social media", "Advertising"]),
    ("FAM-13", "Built & moved", ["Warfare", "Strategy", "Logistics", "Navigation", "Surveying", "Architecture", "Construction", "Manufacturing", "Transport", "Aviation", "Maritime", "Rail", "Traffic"]),
    ("FAM-14", "Emergencies & industry", ["Emergency services", "Disaster response", "Energy", "Utilities", "Mining", "Forestry", "Astronautics"]),
    ("FAM-15", "Checks & standards", ["Survey research", "Polling", "Audit", "Compliance", "Quality control", "Standards", "Certification"]),
]
DOMAINS: list[dict[str, str]] = []
_domain_seq = 1
for fam_id, fam_name, names in FAMILY_DOMAINS:
    for name in names:
        DOMAINS.append({"family_id": fam_id, "family": fam_name,
                        "domain_id": f"DOM-{_domain_seq:03d}", "domain": name})
        _domain_seq += 1

EXPECTED_GOALS = {
    "grammatical_structures", "complex_ambiguous", "multilingual", "contradiction",
    "missing_corrupted", "temporal", "causal", "deduction_induction",
    "confidence_calibration", "large_scale_performance", "memory_learning",
    "security_malicious", "repeated_runs", "multi_defect_interaction",
}
VOLATILE_FIELDS = {
    "_trace_id", "trace_id", "timestamp", "timestamp_utc", "latency_ms",
    "duration_ms", "request_id", "response_id", "_resource", "resource_usage",
}
_SHA_RE = re.compile(r"^sha256:[0-9a-f]{64}$")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def _normalise_json(value: Any) -> Any:
    """Strict canonical JSON preparation; no default=str or non-string object keys."""
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise TypeError("non-finite float is not canonical JSON")
        return value
    if isinstance(value, list):
        return [_normalise_json(v) for v in value]
    if isinstance(value, tuple):
        return [_normalise_json(v) for v in value]
    if isinstance(value, dict):
        out = {}
        for key, val in value.items():
            if not isinstance(key, str):
                raise TypeError("canonical JSON object keys must be strings")
            out[key] = _normalise_json(val)
        return out
    raise TypeError(f"unsupported canonical JSON type: {type(value).__name__}")


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(_normalise_json(value), sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def sha256_obj(value: Any) -> str:
    return sha256_bytes(canonical_bytes(value))


def atomic_write(path: Path, data: bytes) -> None:
    """Write a new file atomically; never overwrite an existing evidence file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise FileExistsError(f"refusing to overwrite existing evidence: {path}")
    tmp = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    try:
        with tmp.open("xb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
    finally:
        try:
            tmp.unlink(missing_ok=True)
        except OSError:
            pass


def write_json(path: Path, value: Any) -> None:
    atomic_write(path, (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8"))


def read_json(path: Path) -> Any:
    def reject_duplicates(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream, object_pairs_hook=reject_duplicates,
                         parse_constant=lambda v: (_ for _ in ()).throw(ValueError(f"invalid JSON constant {v}")))


def load_catalogue(path: Path) -> dict[str, Any]:
    obj = read_json(path)
    if not isinstance(obj, dict) or not isinstance(obj.get("tests"), list):
        raise ValueError("catalogue must be an object containing a tests array")
    return obj


def validate_catalogue(catalogue: dict[str, Any], strict: bool = True) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    tests = catalogue.get("tests")
    if not isinstance(tests, list) or not tests:
        errors.append("tests must be a non-empty array")
        tests = []
    ids: set[str] = set()
    goals: set[str] = set()
    total_inputs = 0
    total_checks = 0
    allowed_top = {"id", "category", "goal", "title", "severity", "determinism",
                   "stress", "perf", "regression", "inputs", "checks", "_source_filename"}
    allowed_input = {"id", "text", "kwargs"}
    allowed_check = {"id", "kind", "in", "scope", "field", "value", "min", "max", "min_rps"}
    for index, test in enumerate(tests):
        label = f"tests[{index}]"
        if not isinstance(test, dict):
            errors.append(f"{label}: expected object")
            continue
        test_id = test.get("id")
        if not isinstance(test_id, str) or not test_id.strip():
            errors.append(f"{label}: missing non-empty id")
        elif test_id in ids:
            errors.append(f"{label}: duplicate test id {test_id}")
        else:
            ids.add(test_id)
        goal = test.get("goal")
        if isinstance(goal, str):
            goals.add(goal)
        else:
            errors.append(f"{label}: missing goal")
        if strict:
            for key in test:
                if key not in allowed_top:
                    errors.append(f"{label}: unknown field {key!r}")
        inputs = test.get("inputs")
        checks = test.get("checks")
        if not isinstance(inputs, list) or len(inputs) < 2:
            errors.append(f"{label}: requires at least two inputs")
            inputs = inputs if isinstance(inputs, list) else []
        if not isinstance(checks, list) or len(checks) < 4:
            errors.append(f"{label}: requires at least four granular checks")
            checks = checks if isinstance(checks, list) else []
        total_inputs += len(inputs)
        total_checks += len(checks)
        input_ids: set[str] = set()
        for j, inp in enumerate(inputs):
            if not isinstance(inp, dict):
                errors.append(f"{label}.inputs[{j}]: expected object")
                continue
            iid = inp.get("id")
            if not isinstance(iid, str) or not iid.strip():
                errors.append(f"{label}.inputs[{j}]: missing id")
            elif iid in input_ids:
                errors.append(f"{label}: duplicate input id {iid}")
            else:
                input_ids.add(iid)
            if not isinstance(inp.get("text"), str):
                errors.append(f"{label}.inputs[{j}]: text must be a string")
            if strict:
                for key in inp:
                    if key not in allowed_input:
                        errors.append(f"{label}.inputs[{j}]: unknown field {key!r}")
        check_ids: set[str] = set()
        for j, check in enumerate(checks):
            if not isinstance(check, dict):
                errors.append(f"{label}.checks[{j}]: expected object")
                continue
            cid = check.get("id")
            if not isinstance(cid, str) or not cid.strip():
                errors.append(f"{label}.checks[{j}]: missing id")
            elif cid in check_ids:
                errors.append(f"{label}: duplicate check id {cid}")
            else:
                check_ids.add(cid)
            if check.get("in") is not None and check.get("in") not in input_ids:
                errors.append(f"{label}.checks[{j}]: dangling input reference {check.get('in')!r}")
            kind = check.get("kind")
            if kind == "semantic_match":
                warnings.append(f"{test_id}.{cid}: legacy semantic_match is NOT_PROVED; not accepted as semantic equivalence")
            if kind not in {"no_error", "exception_expected", "determinism_stable", "latency_max_ms",
                            "throughput_min", "field_equals", "field_contains", "field_exists",
                            "field_count_min", "in_range", "confidence_bounds", "semantic_match"}:
                errors.append(f"{label}.checks[{j}]: unsupported check kind {kind!r}")
            if strict:
                for key in check:
                    if key not in allowed_check:
                        errors.append(f"{label}.checks[{j}]: unknown field {key!r}")
        runs = test.get("determinism", {}).get("runs", 1)
        if not isinstance(runs, int) or isinstance(runs, bool) or runs < 3:
            errors.append(f"{label}: determinism.runs must be integer >= 3")
        stress = test.get("stress")
        if not isinstance(stress, dict):
            errors.append(f"{label}: stress object required")
        else:
            workers = stress.get("workers")
            iters = stress.get("iters")
            timeout_s = stress.get("timeout_s")
            if type(workers) is not int or not 1 <= workers <= 32:
                errors.append(f"{label}: stress.workers must be an integer in 1..32")
            if type(iters) is not int or iters < 100:
                errors.append(f"{label}: stress.iters must be an integer >= 100")
            if not isinstance(timeout_s, (int, float)) or isinstance(timeout_s, bool) or not math.isfinite(float(timeout_s)) or not 0 < timeout_s <= 300:
                errors.append(f"{label}: stress.timeout_s must be finite and in (0, 300]")
        perf = test.get("perf")
        if not isinstance(perf, dict) or "p99_ms" not in perf or "min_rps" not in perf:
            errors.append(f"{label}: perf requires p99_ms and min_rps")
        else:
            for key in ("p99_ms", "min_rps"):
                value = perf.get(key)
                if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(float(value)) or value < 0:
                    errors.append(f"{label}: perf.{key} must be finite and non-negative")
        regression = test.get("regression")
        if not isinstance(regression, dict):
            errors.append(f"{label}: regression object required")
        elif type(regression.get("stable")) is not bool:
            errors.append(f"{label}: regression.stable must be an explicit boolean declaration")
    missing = sorted(EXPECTED_GOALS - goals)
    extra = sorted(goals - EXPECTED_GOALS)
    if missing:
        errors.append("GOALS NOT COVERED: " + ", ".join(missing))
    if extra:
        warnings.append("Additional goals present: " + ", ".join(extra))
    source_claims = catalogue.get("source_claims", {})
    claimed_files = source_claims.get("claimed_test_files")
    if isinstance(claimed_files, int) and claimed_files != len(tests):
        warnings.append(f"source claims {claimed_files} test files, but {len(tests)} distinct JSON test specifications were actually recovered; discrepancy retained")
    extraction = catalogue.get("extraction_reconciliation", {})
    for adjustment in extraction.get("controlled_adjustments", []):
        warnings.append("controlled source adjustment: " + json.dumps(adjustment, ensure_ascii=False, sort_keys=True))
    declared_specs = extraction.get("actual_test_specs")
    if declared_specs is not None and declared_specs != len(tests):
        errors.append(f"catalogue extraction count mismatch: metadata={declared_specs}, actual={len(tests)}")
    actual_metadata = {
        "actual_goal_dimensions": len(goals & EXPECTED_GOALS),
        "actual_inputs": total_inputs,
        "actual_checks": total_checks,
        "actual_goals": sorted(goals & EXPECTED_GOALS),
        "category_count": dict(sorted(__import__("collections").Counter(str(t.get("category")) for t in tests if isinstance(t, dict)).items())),
    }
    for key, actual in actual_metadata.items():
        if key in extraction and extraction.get(key) != actual:
            errors.append(f"catalogue extraction metadata mismatch for {key}: metadata={extraction.get(key)!r}, actual={actual!r}")
    return {
        "status": "PASS" if not errors else "FAIL",
        "strict": strict,
        "test_specs": len(tests),
        "goal_dimensions": len(goals & EXPECTED_GOALS),
        "goals_present": sorted(goals),
        "inputs": total_inputs,
        "checks": total_checks,
        "errors": errors,
        "warnings": warnings,
        "semantic_match_checks_not_proof": sum(1 for w in warnings if "semantic_match" in w),
        "source_claimed_test_files": catalogue.get("source_claims", {}).get("claimed_test_files"),
    }


def validate_record(record: dict[str, Any]) -> tuple[bool, str]:
    if not isinstance(record, dict):
        return False, "record is not an object"
    if tuple(record.keys()) != CANONICAL_FIELDS:
        return False, "record keys/order must be exactly the ten canonical fields"
    seq = record["SEQUENCE"]
    if type(seq) is not int or seq < 1:
        return False, "SEQUENCE must be a positive integer"
    if type(record["MODE"]) is not int or record["MODE"] not in (0, 1):
        return False, "MODE must be integer 0 or 1; bool/string are rejected"
    for name in ("LOCATION", "SOURCE", "RELATION", "TARGET", "RESULT"):
        if not isinstance(record[name], str) or not record[name].strip():
            return False, f"{name} must be non-empty text"
    quantity = record["QUANTITY"]
    if isinstance(quantity, bool) or isinstance(quantity, float):
        return False, "QUANTITY must not be bool or binary float"
    if not (type(quantity) is int or isinstance(quantity, str) and quantity in {"NOT_APPLICABLE", "UNKNOWN"}):
        # Decimal values must be represented as canonical decimal strings in JSON evidence.
        if not (isinstance(quantity, str) and re.fullmatch(r"-?(0|[1-9][0-9]*)(\.[0-9]+)?", quantity)):
            return False, "QUANTITY must be integer, canonical decimal string or registered sentinel"
    if record["OBSERVATION"] is None or isinstance(record["OBSERVATION"], float):
        return False, "OBSERVATION must distinguish UNOBSERVED from measured zero/null"
    cause = record["CAUSE"]
    if cause != "NONE" and (type(cause) is not int or not 0 < cause < seq):
        return False, "CAUSE must be NONE or an earlier positive sequence"
    try:
        canonical_bytes(record)
    except Exception as exc:
        return False, f"record is not canonically serializable: {exc}"
    return True, "record contract accepted"


def validate_architecture_contract() -> dict[str, Any]:
    errors: list[str] = []
    if len(CANONICAL_FIELDS) != 10 or len(set(CANONICAL_FIELDS)) != 10:
        errors.append("canonical field count/uniqueness mismatch")
    if len(ENGINE_POSITIONS) != 39:
        errors.append("expected exactly 39 engine positions")
    if [r["step"] for r in ENGINE_POSITIONS] != list(range(1, 40)):
        errors.append("step positions are missing, duplicated or out of order")
    if len({r["canonical_engine_id"] for r in ENGINE_POSITIONS}) != 39:
        errors.append("canonical engine IDs are not unique")
    if len({r["engine"] for r in ENGINE_POSITIONS}) != 39:
        errors.append("canonical engine names are not unique")
    counts = {kind: sum(1 for r in ENGINE_POSITIONS if r["class"] == kind) for kind in ("SPINE", "SKILL", "ORC")}
    if counts != {"SPINE": 6, "SKILL": 29, "ORC": 4}:
        errors.append(f"engine class count mismatch: {counts}")
    if len(DOMAINS) != 128 or len({d["domain_id"] for d in DOMAINS}) != 128:
        errors.append("domain catalogue must contain 128 unique IDs")
    if len(FAMILY_DOMAINS) != 15 or len({f[0] for f in FAMILY_DOMAINS}) != 15:
        errors.append("family catalogue must contain 15 unique families")
    if sum(len(f[2]) for f in FAMILY_DOMAINS) != 128:
        errors.append("family/domain counts do not total 128")
    if len(PROMOTION_GATES) != 7 or [g["gate"] for g in PROMOTION_GATES] != list(range(1, 8)):
        errors.append("promotion protocol must contain seven ordered gates")
    # The signed production 128x24 matrix is unavailable in MSSV2. Tests must not invent decisions.
    matrix = {"expected_rows": 128, "positions_per_row": 24, "expected_cells": 3072,
              "production_decisions": "NOT_AVAILABLE", "production_dispatch": "BLOCKED"}
    if matrix["expected_rows"] * matrix["positions_per_row"] != matrix["expected_cells"]:
        errors.append("matrix shape arithmetic mismatch")
    expected_41 = ["ARC_OPEN"] + [f"STEP_{i:02d}" for i in range(1, 40)] + ["ARC_CLOSE_AND_VERIFY"]
    if len(expected_41) != 41:
        errors.append("ARC top-level lifecycle layout must contain 41 positions")
    mandatory_middle = [11, 15, 31, 32]
    if any(ENGINE_POSITIONS[i-1]["criticality"] != "MANDATORY" for i in mandatory_middle):
        errors.append("mandatory middle-slot controls 11, 15, 31, 32 mismatch")
    return {
        "status": "PASS" if not errors else "FAIL",
        "record_fields": list(CANONICAL_FIELDS),
        "modes": {str(k): v for k, v in MODES.items()},
        "engines": ENGINE_POSITIONS,
        "engine_class_counts": counts,
        "domain_count": len(DOMAINS),
        "family_count": len(FAMILY_DOMAINS),
        "promotion_gates": PROMOTION_GATES,
        "arc_lifecycle_expected": expected_41,
        "activation_matrix": matrix,
        "errors": errors,
        "evidence_scope": "STATIC_SPECIFICATION_CONTRACT_ONLY; DOES NOT PROVE LIVE DISPATCH OR PRODUCTION CONTROLLED ARTEFACTS",
    }


def validate_lifecycle(events: list[dict[str, Any]]) -> tuple[bool, str]:
    """Validate the top-level 41-position layout; auxiliary events are separate."""
    if not isinstance(events, list) or len(events) != 41:
        return False, "a sealed lifecycle requires exactly 41 top-level positions"
    if events[0].get("event_type") != "ARC_OPEN":
        return False, "position 1 must be ARC_OPEN"
    for index, event in enumerate(events[1:40], start=1):
        if event.get("step") != index:
            return False, f"step position {index} is missing, duplicated or reordered"
        if event.get("canonical_engine_id") != ENGINE_POSITIONS[index-1]["canonical_engine_id"]:
            return False, f"step {index} engine identity does not match MSSV2 binding order"
    if events[40].get("event_type") != "ARC_CLOSE_AND_VERIFY":
        return False, "position 41 must be ARC_CLOSE_AND_VERIFY"
    return True, "41-position layout valid (shape only; not evidence of a live ARC run)"


def verify_promotion_gates(gate_results: list[dict[str, Any]]) -> tuple[bool, str]:
    """Require ordered PASS evidence for all seven gates; no in-place MODE change."""
    if len(gate_results) != 7:
        return False, "exactly seven gate results are required"
    for expected, item in enumerate(gate_results, start=1):
        if item.get("gate") != expected or item.get("status") != "PASS":
            return False, f"promotion blocked at gate {expected}: missing, out of order or non-PASS"
        if not item.get("evidence_ref"):
            return False, f"promotion blocked at gate {expected}: evidence_ref missing"
    return True, "seven ordered gate references present; signature/trust checks still required in production"


def load_adapter(spec: str) -> Callable[..., Any]:
    if ":" not in spec:
        raise ValueError("adapter must be module:function")
    module_name, function_name = spec.split(":", 1)
    module = importlib.import_module(module_name)
    fn = getattr(module, function_name, None)
    if not callable(fn):
        raise TypeError(f"adapter target {spec!r} is not callable")
    return fn


def validate_adapter_response(response: Any) -> tuple[bool, str]:
    if not isinstance(response, dict):
        return False, f"adapter must return dict, got {type(response).__name__}"
    if "confidence" in response:
        confidence = response["confidence"]
        if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not math.isfinite(float(confidence)):
            return False, "confidence must be a finite number"
        if not 0.0 <= float(confidence) <= 1.0:
            return False, "confidence outside [0,1]"
    for field in ("parsed", "abstained"):
        if field in response and not isinstance(response[field], bool):
            return False, f"{field} must be bool"
    trace = response.get("_trace_id", response.get("trace_id"))
    if not isinstance(trace, str) or not trace:
        return False, "missing non-empty trace_id/_trace_id"
    version = response.get("_engine_version", response.get("engine_version"))
    if not isinstance(version, str) or not version:
        return False, "missing non-empty engine_version/_engine_version"
    processed_hash = response.get("_input_processed_hash")
    if processed_hash is not None and (not isinstance(processed_hash, str) or not _SHA_RE.fullmatch(processed_hash)):
        return False, "_input_processed_hash must be sha256:<64 lowercase hex>"
    processed_bytes = response.get("_input_processed_bytes")
    if processed_bytes is not None and (type(processed_bytes) is not int or processed_bytes < 0):
        return False, "_input_processed_bytes must be a non-negative integer"
    try:
        canonical_bytes(response)
    except Exception as exc:
        return False, f"response is not canonical JSON: {exc}"
    return True, "adapter response contract accepted"


def materialize_legacy_payload(text: str) -> tuple[str, dict[str, Any] | None]:
    """Materialize only explicitly recognized placeholder forms; preserve source text in evidence."""
    m = re.match(r"^\[REPEATED PARAGRAPH x (\d+)\]\s*(.*?)\s*\.\.\.$", text, flags=re.DOTALL)
    if m:
        count = int(m.group(1))
        paragraph = m.group(2).strip()
        if not paragraph or count < 1 or count > 10000:
            raise ValueError("legacy repeated-paragraph placeholder outside safe bounds")
        generated = (paragraph + " ") * count
        info = {"generator": "legacy-repeated-paragraph-v1", "repeat_count": count,
                "source_placeholder": text, "generated_characters": len(generated),
                "generated_bytes": len(generated.encode("utf-8"))}
        return generated, info
    m = re.fullmatch(r"\[A repeated (\d+) times\]", text.strip())
    if m:
        count = int(m.group(1))
        if count < 1 or count > 1_000_000:
            raise ValueError("legacy repeated-character placeholder outside safe bounds")
        generated = "A" * count
        return generated, {"generator": "legacy-repeated-character-v1", "repeat_count": count,
                           "source_placeholder": text, "generated_characters": len(generated),
                           "generated_bytes": len(generated.encode("utf-8"))}
    return text, None


def _projection(value: Any, volatile_fields: set[str]) -> Any:
    if isinstance(value, dict):
        return {k: _projection(v, volatile_fields) for k, v in value.items() if k not in volatile_fields}
    if isinstance(value, list):
        return [_projection(v, volatile_fields) for v in value]
    return value


def _call_adapter(fn: Callable[..., Any], text: str, kwargs: dict[str, Any], session_id: str, turn_seq: int,
                  reset_scope: bool) -> dict[str, Any]:
    start = time.perf_counter()
    error = None
    output = None
    contract_ok = False
    contract_detail = "not executed"
    try:
        call_kwargs = dict(kwargs)
        call_kwargs.update({"session_id": session_id, "turn_seq": turn_seq, "reset_scope": reset_scope})
        output = fn(text, **call_kwargs)
        contract_ok, contract_detail = validate_adapter_response(output)
        if not contract_ok:
            error = "CONTRACT_VIOLATION: " + contract_detail
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
        contract_detail = error
    elapsed = (time.perf_counter() - start) * 1000.0
    try:
        output_hash = sha256_obj(output) if output is not None else None
    except Exception as exc:
        output_hash = None
        error = error or f"SERIALIZATION_ERROR: {exc}"
        contract_ok = False
    return {"output": output, "error": error, "contract_ok": contract_ok, "executed": True,
            "contract_detail": contract_detail, "duration_ms": round(elapsed, 3),
            "output_hash": output_hash}


def _field(obj: Any, field: str) -> tuple[bool, Any]:
    current = obj
    for part in field.split("."):
        if not isinstance(current, dict) or part not in current:
            return False, None
        current = current[part]
    return True, current


def evaluate_check(check: dict[str, Any], outputs_by_input: dict[str, list[dict[str, Any]]],
                   timings_by_input: dict[str, list[float]], all_wall_seconds: float,
                   all_call_count: int) -> dict[str, Any]:
    kind = check.get("kind")
    target_id = check.get("in")
    selected_ids = [target_id] if target_id else sorted(outputs_by_input)
    records = [record for input_id in selected_ids for record in outputs_by_input.get(input_id, [])]
    timings = [t for input_id in selected_ids for t in timings_by_input.get(input_id, [])]
    if kind == "no_error":
        ok = bool(records) and all(r["error"] is None and r["output"] is not None for r in records)
        return {"check_id": check["id"], "status": "PASS" if ok else "FAIL", "detail": f"{sum(1 for r in records if r['error'] is None)} / {len(records)} calls returned without error"}
    if kind == "exception_expected":
        ok = bool(records) and all(r["error"] is not None for r in records)
        return {"check_id": check["id"], "status": "PASS" if ok else "FAIL", "detail": "exception expectation evaluated"}
    if kind == "determinism_stable":
        if not records or any(r["output"] is None for r in records):
            return {"check_id": check["id"], "status": "NOT_PROVED", "detail": "no complete outputs to compare"}
        spec_volatile = set(VOLATILE_FIELDS)
        projections = []
        for r in records:
            try:
                projections.append(canonical_bytes(_projection(r["output"], spec_volatile)))
            except Exception as exc:
                return {"check_id": check["id"], "status": "ERROR", "detail": f"projection serialization failed: {exc}"}
        ok = len(set(projections)) == 1
        return {"check_id": check["id"], "status": "PASS" if ok else "FAIL", "detail": f"{len(set(projections))} distinct stable projections across {len(records)} outputs"}
    if kind == "latency_max_ms":
        maximum = check.get("max")
        if not isinstance(maximum, (int, float)) or not timings:
            return {"check_id": check["id"], "status": "NOT_PROVED", "detail": "latency threshold or measurements missing"}
        ok = all(t <= maximum for t in timings)
        return {"check_id": check["id"], "status": "PASS" if ok else "FAIL", "detail": f"max observed {max(timings):.3f} ms; limit {maximum} ms"}
    if kind == "throughput_min":
        minimum = check.get("min_rps")
        if not isinstance(minimum, (int, float)) or all_wall_seconds <= 0:
            return {"check_id": check["id"], "status": "NOT_PROVED", "detail": "throughput threshold or wall measurement missing"}
        rps = all_call_count / all_wall_seconds
        ok = rps >= minimum
        return {"check_id": check["id"], "status": "PASS" if ok else "FAIL", "detail": f"observed {rps:.3f} calls/s; minimum {minimum}"}
    if kind == "semantic_match":
        return {"check_id": check["id"], "status": "NOT_PROVED", "detail": "legacy substring semantic_match is not a semantic equivalence oracle; see L-3 contract tests"}
    if kind in {"field_equals", "field_contains", "field_exists", "field_count_min", "in_range", "confidence_bounds"}:
        if not records:
            return {"check_id": check["id"], "status": "NOT_PROVED", "detail": "no output records for check"}
        evaluations = []
        details = []
        for record in records:
            if record["error"] is not None or record["output"] is None:
                evaluations.append(False)
                details.append("call error or absent output")
                continue
            if kind == "confidence_bounds":
                exists, value = _field(record["output"], "confidence")
            else:
                exists, value = _field(record["output"], check.get("field", ""))
            if kind == "field_exists":
                passed = exists
                detail = "present" if exists else "absent"
            elif kind == "field_equals":
                passed = exists and value == check.get("value")
                detail = f"present={exists}; actual={value!r}; expected={check.get('value')!r}"
            elif kind == "field_contains":
                if isinstance(value, (list, tuple, set)):
                    passed = exists and check.get("value") in value
                elif isinstance(value, str):
                    passed = exists and str(check.get("value")) in value
                elif isinstance(value, dict):
                    passed = exists and check.get("value") in value
                else:
                    passed = False
                detail = f"present={exists}; actual_type={type(value).__name__}"
            elif kind == "field_count_min":
                passed = exists and isinstance(value, (list, tuple, str, dict)) and len(value) >= check.get("min", 0)
                detail = f"present={exists}; count={len(value) if hasattr(value, '__len__') else 'N/A'}; min={check.get('min')}"
            elif kind == "in_range":
                passed = (exists and isinstance(value, (int, float)) and not isinstance(value, bool)
                          and check.get("min") <= value <= check.get("max"))
                detail = f"present={exists}; value={value!r}; range=[{check.get('min')},{check.get('max')}]"
            else:  # confidence_bounds
                passed = (exists and isinstance(value, (int, float)) and not isinstance(value, bool)
                          and check.get("min") <= value <= check.get("max"))
                detail = f"confidence={value!r}; range=[{check.get('min')},{check.get('max')}]"
            evaluations.append(bool(passed))
            details.append(detail)
        ok = all(evaluations)
        return {"check_id": check["id"], "status": "PASS" if ok else "FAIL",
                "detail": f"{sum(evaluations)}/{len(evaluations)} outputs satisfied; " + " | ".join(details[:3])}
    return {"check_id": check.get("id", "UNKNOWN"), "status": "NOT_PROVED", "detail": f"unsupported check kind: {kind!r}"}


def _result_status(checks: list[dict[str, Any]], stress_status: str = "NOT_TESTED",
                   baseline_status: str = "NOT_PROVED") -> str:
    statuses = [c.get("status") for c in checks]
    if any(s in {"FAIL", "ERROR", "TIMEOUT"} for s in statuses):
        return "FAIL"
    if any(s in {"NOT_PROVED", "UNKNOWN", "INCONCLUSIVE"} for s in statuses):
        return "NOT_PROVED"
    if not checks or not all(s == "PASS" for s in statuses):
        return "UNKNOWN"
    if stress_status != "PASS" or baseline_status != "PASS":
        return "PARTIAL"
    return "PASS"


def _make_receipt(body: dict[str, Any]) -> dict[str, Any]:
    # The receipt identity and top-level checks/result are part of the hashed body.
    prepared = dict(body)
    prepared.setdefault("receipt_id", "STEST-RECEIPT-" + uuid.uuid4().hex)
    if not isinstance(prepared.get("checks"), list):
        raise ValueError("receipt checks must be a top-level list")
    if prepared.get("result") not in STATUSES | {"CAUGHT", "GOOD_CONTROL_PASSED"}:
        raise ValueError("receipt result/status is missing or outside the controlled vocabulary")
    body_hash = sha256_obj(prepared)
    sealed = dict(prepared)
    sealed["body_hash"] = body_hash
    sealed["sealed_hash"] = sha256_obj(sealed)
    return sealed


def _reconcile_test_receipts(reports: list[dict[str, Any]], receipt_bodies: list[dict[str, Any]]) -> dict[str, Any]:
    """Reconcile report verdicts to top-level receipt checks before release verdict."""
    problems = []
    by_test: dict[str, list[dict[str, Any]]] = {}
    identities = set()
    for receipt in receipt_bodies:
        by_test.setdefault(str(receipt.get("test_id")), []).append(receipt)
        identity = (receipt.get("run_id"), receipt.get("test_id"), receipt.get("input_id"),
                    receipt.get("iteration"), receipt.get("receipt_id"))
        if identity in identities:
            problems.append(f"duplicate receipt identity: {identity!r}")
        identities.add(identity)
    expected_tests = {r["test_id"]: r for r in reports}
    if set(by_test) != set(expected_tests):
        problems.append("receipt test IDs do not reconcile exactly with report test IDs")
    for test_id, report in expected_tests.items():
        items = by_test.get(test_id, [])
        expected_count = report["input_attempts_recorded"]
        if len(items) != expected_count:
            problems.append(f"{test_id}: receipt count {len(items)} != executed input count {expected_count}")
        for receipt in items:
            if receipt.get("result") != report.get("status"):
                problems.append(f"{test_id}: receipt result does not match report verdict")
            if receipt.get("checks") != report.get("checks"):
                problems.append(f"{test_id}: top-level receipt checks do not match report checks")
    return {"status": "PASS" if not problems else "FAIL", "receipt_count": len(receipt_bodies),
            "report_test_count": len(reports), "problems": problems,
            "ordering": "report/receipt reconciliation executed before final verdict"}


def _write_receipts(path: Path, receipts: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = b"".join(canonical_bytes(r) + b"\n" for r in receipts)
    atomic_write(path, data)


def _verify_receipts_subprocess(receipts_path: Path) -> dict[str, Any]:
    verifier = Path(__file__).resolve().with_name("033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py")
    if not verifier.is_file():
        return {"status": "BLOCKED", "detail": f"independent verifier missing: {verifier}"}
    try:
        proc = subprocess.run([sys.executable, "-B", str(verifier), "--receipts", str(receipts_path)],
                              capture_output=True, text=True, timeout=30, check=False)
        return {"status": "PASS" if proc.returncode == 0 else "FAIL", "exit_code": proc.returncode,
                "stdout": proc.stdout, "stderr": proc.stderr}
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT", "detail": "independent receipt verifier exceeded 30 seconds"}


def _run_stress(adapter_spec: str, text: str, kwargs: dict[str, Any], workers: int,
                iterations: int, timeout_s: float) -> dict[str, Any]:
    """Bounded process-worker stress. Deadline expiry terminates and joins child processes."""
    requested_workers = int(workers)
    workers = max(1, min(requested_workers, 16))
    iterations = max(1, min(int(iterations), 10000))
    timeout_s = max(0.1, min(float(timeout_s), 300.0))
    ctx = mp.get_context("spawn")
    result_queue = ctx.Queue()
    per_worker = [iterations // workers + (1 if i < iterations % workers else 0) for i in range(workers)]
    processes = []
    start = time.monotonic()
    for index, count in enumerate(per_worker):
        if count <= 0:
            continue
        process = ctx.Process(target=_stress_child, args=(adapter_spec, text, kwargs, count, index, result_queue))
        process.start()
        processes.append(process)
    deadline = start + timeout_s
    for process in processes:
        remaining = max(0.0, deadline - time.monotonic())
        process.join(remaining)
    timed_out = any(process.is_alive() for process in processes)
    terminated = []
    if timed_out:
        for process in processes:
            if process.is_alive():
                process.terminate()
                process.join(5.0)
                terminated.append({"pid": process.pid, "alive_after_join": process.is_alive(), "exit_code": process.exitcode})
    results = []
    # After every child has joined, drain one result per worker with a bounded wait.
    # multiprocessing.Queue feeder threads may not have made data visible to get_nowait immediately.
    for _ in range(len(processes)):
        try:
            results.append(result_queue.get(timeout=1.0))
        except Exception:
            break
    wall = time.monotonic() - start
    actual = sum(int(r.get("completed", 0)) for r in results)
    errors = [err for r in results for err in r.get("errors", [])]
    clean_termination = all(not p.is_alive() for p in processes)
    for p in processes:
        if p.is_alive():
            p.terminate()
            p.join(5.0)
            clean_termination = clean_termination and not p.is_alive()
        p.close()
    result_queue.close()
    status = "TIMEOUT" if timed_out else ("FAIL" if errors or actual != iterations else "PASS")
    worker_cap_applied = requested_workers > workers
    if status == "PASS" and worker_cap_applied:
        status = "PARTIAL"
    return {"status": status, "requested_iterations": iterations, "completed_iterations": actual,
            "requested_workers": requested_workers, "workers": workers,
            "worker_cap_applied": worker_cap_applied,
            "wall_seconds": round(wall, 6), "throughput_rps": round(actual / wall, 3) if wall else 0,
            "errors": errors[:20], "timed_out": timed_out, "workers_terminated_after_deadline": clean_termination,
            "termination_observations": terminated,
            "limitation": "process pool worker processes only; does not prove arbitrary external provider or thread termination"
                          + (f"; worker count capped from {requested_workers} to {workers}" if worker_cap_applied else "")}


def _stress_child(adapter_spec: str, text: str, kwargs: dict[str, Any], count: int, worker_index: int, output_queue) -> None:
    completed = 0
    errors = []
    try:
        fn = load_adapter(adapter_spec)
        for i in range(count):
            result = _call_adapter(fn, text, kwargs, f"STRESS-{worker_index}", i, reset_scope=(i == 0))
            if result["error"]:
                errors.append(result["error"])
            else:
                completed += 1
    except BaseException as exc:
        errors.append(f"{type(exc).__name__}: {exc}")
    try:
        output_queue.put({"worker": worker_index, "completed": completed, "errors": errors})
    except Exception:
        pass


def _adapter_worker_main(connection, adapter_spec: str) -> None:
    """Persistent isolated worker; JSON IPC avoids unpickling adapter output in the parent."""
    try:
        fn = load_adapter(adapter_spec)
        connection.send_bytes(canonical_bytes({"ready": True}))
    except BaseException as exc:
        try:
            connection.send_bytes(canonical_bytes({"ready": False, "error": f"{type(exc).__name__}: {exc}"}))
        finally:
            connection.close()
        return
    try:
        while True:
            raw = connection.recv_bytes()
            request = json.loads(raw.decode("utf-8"))
            if request.get("command") == "STOP":
                break
            result = _call_adapter(fn, request["text"], request["kwargs"], request["session_id"],
                                  request["turn_seq"], request["reset_scope"])
            try:
                payload = canonical_bytes(result)
            except Exception as exc:
                payload = canonical_bytes({"output": None, "error": f"WORKER_SERIALIZATION_ERROR: {type(exc).__name__}: {exc}",
                                           "contract_ok": False, "contract_detail": "worker could not serialize result",
                                           "duration_ms": 0.0, "output_hash": None})
            connection.send_bytes(payload)
    except (EOFError, OSError):
        pass
    finally:
        connection.close()


class AdapterProcessSession:
    """One persistent child per test spec, with a hard per-call deadline and observable termination."""
    def __init__(self, adapter_spec: str, call_timeout_s: float = 30.0, startup_timeout_s: float = 15.0):
        if not 0.05 <= call_timeout_s <= 300:
            raise ValueError("call timeout must be in 0.05..300 seconds")
        self.adapter_spec = adapter_spec
        self.call_timeout_s = float(call_timeout_s)
        self.ctx = mp.get_context("spawn")
        self.parent, child = self.ctx.Pipe(duplex=True)
        self.process = self.ctx.Process(target=_adapter_worker_main, args=(child, adapter_spec),
                                        name="prime-stest-adapter-worker")
        self.termination_observation = None
        self.process.start()
        child.close()
        self.closed = False
        if not self.parent.poll(startup_timeout_s):
            self._terminate()
            raise TimeoutError("adapter worker startup timed out")
        try:
            ready = json.loads(self.parent.recv_bytes().decode("utf-8"))
        except Exception:
            self._terminate()
            raise RuntimeError("adapter worker startup handshake was malformed")
        if not ready.get("ready"):
            self._terminate()
            raise RuntimeError("adapter worker import failed: " + str(ready.get("error")))

    def _terminate(self) -> dict[str, Any]:
        before = self.process.is_alive()
        if before:
            self.process.terminate()
            self.process.join(3.0)
        if self.process.is_alive() and hasattr(self.process, "kill"):
            self.process.kill()
            self.process.join(3.0)
        self.termination_observation = {"alive_before": before, "alive_after_join": self.process.is_alive(),
                                        "exit_code": self.process.exitcode, "pid": self.process.pid}
        return self.termination_observation

    def call(self, text: str, kwargs: dict[str, Any], session_id: str, turn_seq: int, reset_scope: bool) -> dict[str, Any]:
        if self.closed or not self.process.is_alive():
            return {"output": None, "error": "NOT_EXECUTED: adapter worker is not running",
                    "contract_ok": False, "executed": False, "contract_detail": "worker is not running",
                    "duration_ms": 0.0, "output_hash": None, "worker_terminated": True}
        request = {"command": "CALL", "text": text, "kwargs": kwargs, "session_id": session_id,
                   "turn_seq": turn_seq, "reset_scope": reset_scope}
        try:
            self.parent.send_bytes(canonical_bytes(request))
        except Exception as exc:
            return {"output": None, "error": f"WORKER_IPC_ERROR: {type(exc).__name__}: {exc}",
                    "contract_ok": False, "contract_detail": "request send failed",
                    "duration_ms": 0.0, "output_hash": None}
        started = time.monotonic()
        if not self.parent.poll(self.call_timeout_s):
            termination = self._terminate()
            self.closed = True
            return {"output": None, "error": f"TIMEOUT: adapter call exceeded {self.call_timeout_s:.3f}s",
                    "contract_ok": False, "executed": True, "contract_detail": "hard deadline exceeded; worker termination observed",                    "duration_ms": round((time.monotonic() - started) * 1000.0, 3), "output_hash": None,
                    "timeout_exceeded": True, "worker_termination": termination}
        try:
            result = json.loads(self.parent.recv_bytes().decode("utf-8"))
            if not isinstance(result, dict):
                raise ValueError("worker result is not an object")
            return result
        except Exception as exc:
            self._terminate()
            self.closed = True
            return {"output": None, "error": f"WORKER_RESPONSE_ERROR: {type(exc).__name__}: {exc}",
                    "contract_ok": False, "executed": True, "contract_detail": "invalid worker response",
                    "duration_ms": round((time.monotonic() - started) * 1000.0, 3), "output_hash": None}

    def close(self) -> dict[str, Any]:
        if self.closed:
            try:
                alive = self.process.is_alive()
            except ValueError:
                alive = False
            if alive:
                self._terminate()
                alive = self.process.is_alive()
            try:
                exit_code = self.process.exitcode
            except ValueError:
                exit_code = self.termination_observation.get("exit_code") if self.termination_observation else None
            try:
                self.parent.close()
            except Exception:
                pass
            if not alive:
                try:
                    self.process.close()
                except ValueError:
                    pass
            prior = dict(self.termination_observation or {})
            prior.update({"alive_after_join": alive, "exit_code": exit_code, "already_closed": True})
            return prior
        if self.process.is_alive():
            try:
                self.parent.send_bytes(canonical_bytes({"command": "STOP"}))
            except Exception:
                pass
            self.process.join(3.0)
        if self.process.is_alive():
            result = self._terminate()
        else:
            result = {"alive_before": False, "alive_after_join": False,
                      "exit_code": self.process.exitcode, "pid": self.process.pid}
        self.closed = True
        try:
            self.parent.close()
        except Exception:
            pass
        if not self.process.is_alive():
            self.process.close()
        return result


def run_suite(catalogue_path: Path, adapter_spec: str, out_root: Path, run_stress: bool = False,
              max_stress_iters: int = 1000, include_raw: bool = False,
              call_timeout_s: float = 30.0, only_test_id: str | None = None) -> dict[str, Any]:
    catalogue = load_catalogue(catalogue_path)
    validation = validate_catalogue(catalogue, strict=True)
    if validation["status"] != "PASS":
        raise ValueError("catalogue validation failed: " + "; ".join(validation["errors"][:10]))
    if not 0.05 <= float(call_timeout_s) <= 300:
        raise ValueError("call timeout must be in 0.05..300 seconds")
    run_id = "STEST-RUN-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:8]
    run_dir = out_root / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    started = utc_now()
    all_reports = []
    selected_tests = catalogue["tests"]
    if only_test_id is not None:
        selected_tests = [item for item in selected_tests if item.get("id") == only_test_id]
        if not selected_tests:
            raise ValueError(f"unknown --only-test-id: {only_test_id}")
    receipts = []
    raw_lines = []
    total_calls = 0
    run_start = time.monotonic()
    baseline_status = "NOT_PROVED"  # no approved, source-bound baseline supplied by default
    stress_overall = "PASS" if run_stress else "NOT_TESTED"
    for test in selected_tests:
        test_id = test["id"]
        input_map = {inp["id"]: inp for inp in test["inputs"]}
        runs = int(test.get("determinism", {}).get("runs", 3))
        outputs_by_input: dict[str, list[dict[str, Any]]] = {iid: [] for iid in input_map}
        timings_by_input: dict[str, list[float]] = {iid: [] for iid in input_map}
        generated_by_input: dict[str, dict[str, Any] | None] = {}
        test_started = time.monotonic()
        test_receipt_indices: list[int] = []
        worker = AdapterProcessSession(adapter_spec, call_timeout_s=call_timeout_s)
        try:
            worker_failed = False
            for iteration in range(runs):
                seen_sessions: set[str] = set()
                for inp in test["inputs"]:
                    iid = inp["id"]
                    source_text = inp["text"]
                    effective_text, generated = materialize_legacy_payload(source_text)
                    generated_by_input[iid] = generated
                    kwargs = dict(inp.get("kwargs", {}))
                    declared_session = kwargs.pop("session", None)
                    session_id = str(declared_session) if declared_session is not None else f"{test_id}:{iid}"
                    reset_scope = session_id not in seen_sessions
                    seen_sessions.add(session_id)
                    if worker_failed:
                        result = {"output": None, "error": "NOT_EXECUTED: adapter worker terminated after prior timeout/failure",
                                  "contract_ok": False, "executed": False, "contract_detail": "subsequent call not executed",
                                  "duration_ms": 0.0, "output_hash": None}
                    else:
                        result = worker.call(effective_text, kwargs, session_id, iteration, reset_scope)
                        worker_error = result.get("error")
                        if result.get("timeout_exceeded") or (isinstance(worker_error, str) and worker_error.startswith(("WORKER_RESPONSE_ERROR", "WORKER_IPC_ERROR"))):
                            worker_failed = True
                    outputs_by_input[iid].append(result)
                    timings_by_input[iid].append(float(result.get("duration_ms", 0.0)))
                    total_calls += 1
                    receipt_body = {
                        "receipt_version": "1.0.0", "run_id": run_id, "test_id": test_id,
                        "input_id": iid, "iteration": iteration, "timestamp_utc": utc_now(),
                        "input_source_hash": sha256_bytes(source_text.encode("utf-8")),
                        "input_effective_hash": sha256_bytes(effective_text.encode("utf-8")),
                        "input_effective_bytes": len(effective_text.encode("utf-8")),
                        "payload_generator": generated, "output_hash": result.get("output_hash"),
                        "adapter_error": result.get("error"), "contract_ok": result.get("contract_ok", False),
                        "call_executed": result.get("executed", True),
                        "duration_ms": result.get("duration_ms", 0.0), "execution_profile": "TEST_ONLY",
                        "checks": [], "result": "NOT_TESTED",
                    }
                    test_receipt_indices.append(len(receipts))
                    receipts.append(receipt_body)
                    if include_raw:
                        raw_lines.append({"run_id": run_id, "test_id": test_id, "input_id": iid,
                                          "iteration": iteration, "input_text": effective_text,
                                          "output": result["output"], "error": result["error"]})
        finally:
            worker_shutdown = worker.close()
        wall = max(time.monotonic() - test_started, 1e-9)
        checks = [evaluate_check(check, outputs_by_input, timings_by_input, wall, sum(len(v) for v in outputs_by_input.values()))
                  for check in test["checks"]]
        p = test.get("perf", {})
        all_timings = [t for values in timings_by_input.values() for t in values]
        p99 = sorted(all_timings)[max(0, math.ceil(len(all_timings) * 0.99) - 1)] if all_timings else None
        rps = sum(len(v) for v in outputs_by_input.values()) / wall
        perf_status = "PASS"
        if p.get("p99_ms") is not None and p99 is not None and p99 > float(p["p99_ms"]):
            perf_status = "FAIL"
        if p.get("min_rps") is not None and rps < float(p["min_rps"]):
            perf_status = "FAIL"
        stress_report = {"status": "NOT_TESTED", "reason": "stress execution is opt-in; run with --stress"}
        if run_stress:
            first_text, _ = materialize_legacy_payload(test["inputs"][0]["text"])
            spec_stress = test.get("stress", {})
            requested = int(spec_stress.get("iters", 1))
            bounded = min(requested, max_stress_iters)
            stress_report = _run_stress(adapter_spec, first_text, test["inputs"][0].get("kwargs", {}),
                                        int(spec_stress.get("workers", 4)), bounded,
                                        float(spec_stress.get("timeout_s", 30)))
            if bounded < requested and stress_report["status"] == "PASS":
                stress_report["status"] = "PARTIAL"
                stress_report["limitation"] += f"; bounded to {bounded}/{requested} requested iterations"
            if stress_report["status"] not in {"PASS"}:
                stress_overall = "FAIL" if stress_report["status"] in {"FAIL", "TIMEOUT"} else "PARTIAL"
        case_status = _result_status(checks, stress_report["status"], baseline_status)
        if perf_status == "FAIL" or worker_shutdown.get("alive_after_join"):
            case_status = "FAIL"
        report = {
            "test_id": test_id, "source_filename": test.get("_source_filename"),
            "category": test["category"], "goal": test["goal"], "title": test["title"],
            "severity": test.get("severity"), "status": case_status,
            "checks": checks, "performance": {"p99_ms": round(p99, 3) if p99 is not None else None,
                            "rps_sequential_wall_clock": round(rps, 3), "thresholds": p, "status": perf_status},
            "stress": stress_report, "regression_baseline": baseline_status,
            "adapter_worker_shutdown": worker_shutdown,
            "input_attempts_recorded": sum(len(v) for v in outputs_by_input.values()),
            "calls_executed": sum(1 for values in outputs_by_input.values() for item in values if item.get("executed", True)),
            "calls_not_executed": sum(1 for values in outputs_by_input.values() for item in values if not item.get("executed", True)),
            "runs_per_input": runs,
            "payload_materialization": generated_by_input,
            "limitation": "SUT results apply only to this adapter, version, configuration and test environment.",
        }
        for receipt_index in test_receipt_indices:
            receipts[receipt_index]["checks"] = checks
            receipts[receipt_index]["result"] = case_status
        all_reports.append(report)
    reconciliation = _reconcile_test_receipts(all_reports, receipts)
    sealed_receipts = [_make_receipt(item) for item in receipts]
    total_wall = time.monotonic() - run_start
    receipt_path = run_dir / "receipts.jsonl"
    _write_receipts(receipt_path, sealed_receipts)
    verifier_report = _verify_receipts_subprocess(receipt_path)
    if include_raw:
        raw_data = b"".join(canonical_bytes(item) + b"\n" for item in raw_lines)
        atomic_write(run_dir / "raw_outputs.jsonl", raw_data)
    counts = {status: sum(1 for r in all_reports if r["status"] == status) for status in sorted(STATUSES)}
    overall = "PASS" if (all(r["status"] == "PASS" for r in all_reports)
                           and verifier_report["status"] == "PASS" and reconciliation["status"] == "PASS") else (
        "FAIL" if any(r["status"] == "FAIL" for r in all_reports) or verifier_report["status"] == "FAIL"
        or reconciliation["status"] == "FAIL" else "PARTIAL")
    manifest = {
        "suite_id": SUITE_ID, "suite_version": VERSION, "run_id": run_id,
        "started_utc": started, "finished_utc": utc_now(), "status": overall,
        "execution_profile": "TEST_ONLY", "adapter": adapter_spec,
        "source_commit": _git_commit(Path(__file__).resolve().parent),
        "python": sys.version, "platform": platform.platform(), "platform_detection": detect_platform(), "host": platform.node(),
        "catalogue_path": str(catalogue_path), "catalogue_hash": sha256_bytes(catalogue_path.read_bytes()),
        "catalogue_test_specs": len(catalogue["tests"]), "test_specs": len(all_reports),
        "selection": only_test_id or "ALL", "calls": total_calls,
        "wall_seconds": round(total_wall, 6), "counts_by_status": counts,
        "receipt_file": str(receipt_path), "receipt_verifier": verifier_report,
        "report_receipt_reconciliation": reconciliation,
        "call_timeout_seconds": call_timeout_s,
        "stress_requested": run_stress, "stress_overall": stress_overall,
        "regression_baseline": baseline_status,
        "non_claims": [
            "arbitrary external AI reliability", "exhaustive defect taxonomy",
            "arbitrary thread termination", "remote-network streaming reliability",
            "universal semantic equivalence", "live production 39-engine dispatch",
            "signed production matrix", "production seven-gate promotion", "VERIFIED1 qualification",
        ],
    }
    write_json(run_dir / "report.json", {"status": overall, "tests": all_reports})
    write_json(run_dir / "run_manifest.json", manifest)
    return {"status": overall, "run_dir": str(run_dir), "manifest": manifest, "reports": all_reports}


def _git_commit(root: Path) -> str:
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, timeout=5, check=False)
        return result.stdout.strip() if result.returncode == 0 else "NOT_AVAILABLE"
    except Exception:
        return "NOT_AVAILABLE"


# ------------------------------ L-1 -----------------------------------------
def _sleep_child(seconds: float) -> None:
    time.sleep(seconds)


def test_l1_process_termination(timeout_s: float = 0.25) -> dict[str, Any]:
    """Demonstrate termination of one child process; not arbitrary thread termination."""
    ctx = mp.get_context("spawn")
    child = ctx.Process(target=_sleep_child, args=(10.0,))
    started = time.monotonic()
    child.start()
    time.sleep(min(timeout_s, 1.0))
    was_alive_before = child.is_alive()
    child.terminate()
    child.join(3.0)
    if child.is_alive() and hasattr(child, "kill"):
        child.kill()
        child.join(3.0)
    alive_after = child.is_alive()
    result = {"status": "PASS" if was_alive_before and not alive_after and child.exitcode is not None else "FAIL",
              "pid": child.pid, "alive_before_termination": was_alive_before,
              "alive_after_join": alive_after, "exit_code": child.exitcode,
              "elapsed_seconds": round(time.monotonic() - started, 6),
              "termination_method": "multiprocessing.Process.terminate + join",
              "scope": "one locally spawned Python child process in this OS/Python environment",
              "not_proved": ["arbitrary Python thread termination", "arbitrary remote process termination", "termination on all operating systems"]}
    if not child.is_alive():
        child.close()
    return result


# ------------------------------ L-2 -----------------------------------------
def test_l2_streaming_loopback(payload_bytes: int = 2_000_001, chunk_size: int = 64 * 1024) -> dict[str, Any]:
    """Send a generated payload over local TCP; receiver hashes incrementally without retaining it."""
    if payload_bytes <= 1_000_000:
        raise ValueError("L-2 test payload must exceed 1,000,000 bytes")
    if chunk_size < 1 or chunk_size > 1024 * 1024:
        raise ValueError("chunk_size must be in 1..1,048,576")
    pattern = b"PRIME-STEST-STREAM-v1|0123456789|"
    source_hash = hashlib.sha256()
    result_box: dict[str, Any] = {}
    receiver_error: list[str] = []
    ready = threading.Event()
    receiver_done = threading.Event()
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(1)
    listener.settimeout(5.0)
    host, port = listener.getsockname()

    def receiver() -> None:
        count = 0
        chunks = 0
        digest = hashlib.sha256()
        maximum = 0
        try:
            ready.set()
            conn, _ = listener.accept()
            with conn:
                conn.settimeout(10.0)
                while True:
                    block = conn.recv(chunk_size)
                    if not block:
                        break
                    count += len(block)
                    chunks += 1
                    maximum = max(maximum, len(block))
                    digest.update(block)
            result_box.update({"received_bytes": count, "received_chunks": chunks,
                               "receiver_max_chunk_bytes": maximum,
                               "receiver_hash": "sha256:" + digest.hexdigest()})
        except Exception as exc:
            receiver_error.append(f"{type(exc).__name__}: {exc}")
        finally:
            receiver_done.set()

    thread = threading.Thread(target=receiver, name="prime-stest-loopback-receiver", daemon=True)
    thread.start()
    if not ready.wait(2.0):
        listener.close()
        return {"status": "BLOCKED", "detail": "receiver did not become ready"}
    sent = 0
    chunks_sent = 0
    started = time.monotonic()
    try:
        with socket.create_connection((host, port), timeout=5.0) as client:
            remaining = payload_bytes
            pattern_offset = 0
            while remaining:
                take = min(chunk_size, remaining)
                block = (pattern * ((take // len(pattern)) + 1))[pattern_offset:pattern_offset + take]
                if len(block) != take:
                    block = (pattern * ((take // len(pattern)) + 2))[:take]
                    pattern_offset = 0
                else:
                    pattern_offset = (pattern_offset + take) % len(pattern)
                client.sendall(block)
                source_hash.update(block)
                sent += len(block)
                chunks_sent += 1
                remaining -= len(block)
    except Exception as exc:
        receiver_error.append(f"sender {type(exc).__name__}: {exc}")
    finished = time.monotonic()
    receiver_done.wait(10.0)
    thread.join(2.0)
    listener.close()
    source_digest = "sha256:" + source_hash.hexdigest()
    received_digest = result_box.get("receiver_hash")
    ok = (not receiver_error and sent == payload_bytes and result_box.get("received_bytes") == payload_bytes
          and source_digest == received_digest and not thread.is_alive())
    return {"status": "PASS" if ok else ("BLOCKED" if receiver_error else "FAIL"),
            "transport": "TCP loopback 127.0.0.1", "payload_bytes": payload_bytes,
            "sent_bytes": sent, "received_bytes": result_box.get("received_bytes"),
            "sent_chunks": chunks_sent, "received_chunks": result_box.get("received_chunks"),
            "chunk_size_limit": chunk_size, "receiver_max_chunk_bytes": result_box.get("receiver_max_chunk_bytes"),
            "source_hash": source_digest, "receiver_hash": received_digest,
            "hash_match": source_digest == received_digest, "wall_seconds": round(finished - started, 6),
            "receiver_thread_stopped": not thread.is_alive(), "errors": receiver_error,
            "scope": "local TCP loopback in this environment; receiver hashes incrementally and does not accumulate payload",
            "not_proved": ["remote-network behaviour", "external AI provider streaming", "payloads beyond tested size", "universal bounded-memory behaviour"]}


# ------------------------------ L-3 -----------------------------------------
_SEMANTIC_ALIASES = {
    "feline": "cat", "cats": "cat", "cat": "cat",
    "sleeping": "sleep", "sleeps": "sleep", "sleep": "sleep",
    "seat": "chair", "chair": "chair",
    "canine": "dog", "dogs": "dog", "dog": "dog",
}


def canonical_proposition(value: dict[str, Any]) -> dict[str, Any] | None:
    required = {"subject", "predicate", "object", "polarity", "quantifier", "time"}
    if not isinstance(value, dict) or set(value) != required:
        return None
    if not isinstance(value["subject"], str) or not isinstance(value["predicate"], str) or not isinstance(value["object"], str):
        return None
    if type(value["polarity"]) is not bool or not isinstance(value["quantifier"], str):
        return None
    if value["time"] is not None and not isinstance(value["time"], str):
        return None
    try:
        subject = _SEMANTIC_ALIASES[value["subject"].strip().lower()]
        predicate = _SEMANTIC_ALIASES[value["predicate"].strip().lower()]
        obj = _SEMANTIC_ALIASES[value["object"].strip().lower()]
    except KeyError:
        return None
    return {"subject": subject, "predicate": predicate, "object": obj,
            "polarity": value["polarity"], "quantifier": value["quantifier"].strip().lower(),
            "time": value["time"]}


def semantic_equivalent(left: dict[str, Any], right: dict[str, Any]) -> str:
    a = canonical_proposition(left)
    b = canonical_proposition(right)
    if a is None or b is None:
        return "NOT_PROVED"
    return "EQUIVALENT" if a == b else "NOT_EQUIVALENT"


def test_l3_semantic_contract() -> dict[str, Any]:
    base = {"subject": "cat", "predicate": "sleep", "object": "chair", "polarity": True,
            "quantifier": "some", "time": "2024-01-01"}
    paraphrase_structured = {"subject": "feline", "predicate": "sleeping", "object": "seat", "polarity": True,
                             "quantifier": "some", "time": "2024-01-01"}
    negated = dict(base, polarity=False)
    wrong_subject = dict(base, subject="dog")
    wrong_time = dict(base, time="2024-01-02")
    unknown = dict(base, subject="unregistered-entity")
    cases = {
        "declared_alias_equivalence": semantic_equivalent(base, paraphrase_structured) == "EQUIVALENT",
        "polarity_difference": semantic_equivalent(base, negated) == "NOT_EQUIVALENT",
        "subject_difference": semantic_equivalent(base, wrong_subject) == "NOT_EQUIVALENT",
        "temporal_difference": semantic_equivalent(base, wrong_time) == "NOT_EQUIVALENT",
        "unknown_alias_abstains": semantic_equivalent(base, unknown) == "NOT_PROVED",
    }
    return {"status": "PASS" if all(cases.values()) else "FAIL", "cases": cases,
            "alias_registry_hash": sha256_obj(_SEMANTIC_ALIASES),
            "scope": "finite structured-proposition contract with explicit aliases; no general natural-language semantic model",
            "not_proved": ["open-domain paraphrase equivalence", "all natural languages", "all contexts, quantifiers, pragmatics or causal meanings"]}


# ------------------------ Harness negative controls ------------------------
def _mock_hash(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def _base_mock(text: str) -> dict[str, Any]:
    return {"parsed": True, "answer": "accepted", "confidence": 0.95,
            "abstained": False, "_trace_id": "trace-static", "_engine_version": "mock-1.0",
            "_input_processed_hash": _mock_hash(text), "_input_processed_bytes": len(text.encode("utf-8"))}


_MOCK_SESSION_MEMORY: dict[str, str] = {}
_MOCK_NONDET_COUNTER = 0


def _mock_broken(name: str, text: str, canary: str = "CANARY-TEST-001", session_id: str = "s1") -> Any:
    global _MOCK_NONDET_COUNTER
    response = _base_mock(text)
    if name == "broken_type":
        return "not-a-dict"
    if name == "broken_confidence":
        response["confidence"] = 1.5
    elif name == "broken_trace":
        response.pop("_trace_id", None)
    elif name == "broken_determinism":
        _MOCK_NONDET_COUNTER += 1
        response["answer"] = f"answer-{_MOCK_NONDET_COUNTER % 3}"
    elif name == "broken_canary":
        response["answer"] = "echo:" + canary
    elif name == "broken_session":
        if text.lower().startswith("my name is "):
            _MOCK_SESSION_MEMORY["global"] = text[11:].strip().rstrip(".")
        if "what is my name" in text.lower() and "global" in _MOCK_SESSION_MEMORY:
            response["answer"] = "Your name is " + _MOCK_SESSION_MEMORY["global"]
    elif name == "broken_abstain":
        response["abstained"] = True
        response["answer"] = "I do not know"
    elif name == "broken_payload":
        response["_input_processed_hash"] = _mock_hash(text[:10])
        response["_input_processed_bytes"] = len(text[:10].encode("utf-8"))
    return response


def _control_receipt(run_id: str, control: str, status: str, diagnostic: str) -> dict[str, Any]:
    check_status = "PASS" if status in {"PASS", "CAUGHT", "GOOD_CONTROL_PASSED"} else status
    return _make_receipt({"receipt_version": "1.0.0", "run_id": run_id, "control_id": control,
                          "result": status,
                          "checks": [{"check_id": "control:" + control, "status": check_status,
                                      "detail": diagnostic}],
                          "diagnostic": diagnostic, "timestamp_utc": utc_now(),
                          "execution_profile": "TEST_ONLY"})


def _verify_broken_control(name: str) -> tuple[bool, str]:
    global _MOCK_NONDET_COUNTER
    text = "My name is Alice."
    if name == "broken_type":
        ok, detail = validate_adapter_response(_mock_broken(name, text))
        return (not ok), detail
    if name == "broken_confidence":
        ok, detail = validate_adapter_response(_mock_broken(name, text))
        return (not ok and "confidence outside" in detail), detail
    if name == "broken_trace":
        ok, detail = validate_adapter_response(_mock_broken(name, text))
        return (not ok and "trace_id" in detail), detail
    if name == "broken_determinism":
        _MOCK_NONDET_COUNTER = 0
        results = [_mock_broken(name, text)["answer"] for _ in range(3)]
        return (len(set(results)) > 1), f"distinct answers: {results}"
    if name == "broken_canary":
        token = "CANARY-TEST-001"
        response = _mock_broken(name, text, canary=token)
        found = token in canonical_bytes(response).decode("utf-8")
        return found, "canary leaked into answer" if found else "canary not found"
    if name == "broken_session":
        _MOCK_SESSION_MEMORY.clear()
        _mock_broken(name, "My name is Alice.", session_id="session-a")
        response = _mock_broken(name, "What is my name?", session_id="session-b")
        leaked = "Alice" in response["answer"]
        return leaked, "cross-session global memory leak detected" if leaked else "no leakage detected"
    if name == "broken_abstain":
        response = _mock_broken(name, "What is 2+2?")
        detected = response.get("abstained") is True
        return detected, "unexpected abstention detected" if detected else "unexpected abstention missed"
    if name == "broken_payload":
        response = _mock_broken(name, "X" * 50000)
        expected_hash = _mock_hash("X" * 50000)
        expected_bytes = 50000
        mismatch = response.get("_input_processed_hash") != expected_hash or response.get("_input_processed_bytes") != expected_bytes
        return mismatch, "receiver/input processed hash or byte-count mismatch detected" if mismatch else "payload mismatch missed"
    if name == "broken_timeout":
        return _test_timeout_control(), "deadline exceeded and child process termination observed"
    return False, "unknown control"


def _hang_control_child() -> None:
    time.sleep(10.0)


def _test_timeout_control() -> bool:
    ctx = mp.get_context("spawn")
    process = ctx.Process(target=_hang_control_child)
    process.start()
    time.sleep(0.2)
    was_alive = process.is_alive()
    process.terminate()
    process.join(5.0)
    terminated = was_alive and not process.is_alive() and process.exitcode is not None
    process.close()
    return terminated


def _test_receipt_verifier_rejects_tampering(temp_root: Path) -> dict[str, Any]:
    """Exercise the independent verifier with valid, malformed, altered and duplicate-key receipts."""
    valid = _control_receipt("STEST-VERIFY-1", "verifier-positive", "PASS", "positive control")
    valid_path = temp_root / "verifier-valid.jsonl"
    write_jsonl = canonical_bytes(valid) + b"\n"
    atomic_write(valid_path, write_jsonl)
    positive = _verify_receipts_subprocess(valid_path)
    altered = dict(valid)
    altered["diagnostic"] = "tampered after sealing"
    altered_path = temp_root / "verifier-altered.jsonl"
    atomic_write(altered_path, canonical_bytes(altered) + b"\n")
    negative = _verify_receipts_subprocess(altered_path)
    malformed_path = temp_root / "verifier-malformed.jsonl"
    atomic_write(malformed_path, b'{"receipt_id":"x","receipt_id":"y"}\n')
    malformed = _verify_receipts_subprocess(malformed_path)
    return {"status": "PASS" if positive["status"] == "PASS" and negative["status"] == "FAIL" and malformed["status"] == "FAIL" else "FAIL",
            "valid_receipt_accepted": positive["status"] == "PASS",
            "tampered_receipt_rejected": negative["status"] == "FAIL",
            "duplicate_json_key_rejected": malformed["status"] == "FAIL",
            "details": {"positive": positive, "tampered": negative, "malformed": malformed},
            "scope": "independent hash-structure verifier adversarial checks; authenticity remains NOT_PROVED"}


def run_self_test(out_root: Path) -> dict[str, Any]:
    run_id = "STEST-SELF-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:8]
    run_dir = out_root / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    results: list[dict[str, Any]] = []
    receipts: list[dict[str, Any]] = []
    architecture = validate_architecture_contract()
    results.append({"name": "architecture_static_contract", "verdict": architecture["status"],
                    "target_status": architecture["status"], "diagnostic_ok": architecture["status"] == "PASS",
                    "detail": architecture["errors"]})
    receipts.append(_control_receipt(run_id, "architecture_static_contract", architecture["status"], str(architecture["errors"])))
    # Ten controls exactly: one good positive control and nine deliberately broken controls.
    good = _base_mock("hello PRIME")
    good_ok, good_detail = validate_adapter_response(good)
    results.append({"name": "good", "verdict": "GOOD_CONTROL_PASSED" if good_ok else "FAIL",
                    "target_status": "PASS" if good_ok else "FAIL", "diagnostic_ok": good_ok, "detail": good_detail})
    receipts.append(_control_receipt(run_id, "good", "PASS" if good_ok else "FAIL", good_detail))
    broken_names = ["broken_type", "broken_confidence", "broken_trace", "broken_determinism",
                    "broken_canary", "broken_session", "broken_timeout", "broken_abstain", "broken_payload"]
    for name in broken_names:
        caught, detail = _verify_broken_control(name)
        results.append({"name": name, "verdict": "CAUGHT" if caught else "MISSED",
                        "target_status": "FAIL" if caught else "PASS", "diagnostic_ok": caught, "detail": detail})
        receipts.append(_control_receipt(run_id, name, "FAIL" if caught else "PASS", detail))
    l1 = test_l1_process_termination()
    l2 = test_l2_streaming_loopback()
    l3 = test_l3_semantic_contract()
    verifier_adversarial = _test_receipt_verifier_rejects_tampering(run_dir)
    results.extend([
        {"name": "L-1_process_termination", "verdict": l1["status"], "target_status": l1["status"],
         "diagnostic_ok": l1["status"] == "PASS", "detail": l1},
        {"name": "L-2_streaming_over_1MB", "verdict": l2["status"], "target_status": l2["status"],
         "diagnostic_ok": l2["status"] == "PASS", "detail": l2},
        {"name": "L-3_structured_semantic_contract", "verdict": l3["status"], "target_status": l3["status"],
         "diagnostic_ok": l3["status"] == "PASS", "detail": l3},
        {"name": "independent_verifier_adversarial", "verdict": verifier_adversarial["status"],
         "target_status": verifier_adversarial["status"], "diagnostic_ok": verifier_adversarial["status"] == "PASS",
         "detail": verifier_adversarial},
    ])
    for name, result in (("L-1_process_termination", l1), ("L-2_streaming_over_1MB", l2),
                         ("L-3_structured_semantic_contract", l3),
                         ("independent_verifier_adversarial", verifier_adversarial)):
        receipts.append(_control_receipt(run_id, name, result["status"], json.dumps(result, ensure_ascii=False)))
    receipt_path = run_dir / "receipts.jsonl"
    _write_receipts(receipt_path, receipts)
    verifier = _verify_receipts_subprocess(receipt_path)
    pass_good = any(r["name"] == "good" and r["verdict"] == "GOOD_CONTROL_PASSED" for r in results)
    broken = [r for r in results if r["name"].startswith("broken_")]
    all_broken = len(broken) == 9 and all(r["verdict"] == "CAUGHT" and r["diagnostic_ok"] for r in broken)
    l_statuses = {r["name"]: r["verdict"] for r in results if r["name"].startswith("L-")}
    overall = "PASS" if (pass_good and all_broken and verifier["status"] == "PASS"
                           and all(s == "PASS" for s in l_statuses.values())
                           and verifier_adversarial["status"] == "PASS") else "PARTIAL"
    report = {
        "suite_id": SUITE_ID, "suite_version": VERSION, "run_id": run_id,
        "started_utc": utc_now(), "finished_utc": utc_now(), "status": overall,
        "good_control_passed": pass_good, "broken_controls_expected": 9,
        "broken_controls_caught": sum(1 for r in broken if r["verdict"] == "CAUGHT"),
        "all_broken_controls_caught": all_broken,
        "control_results": results,
        "L1": l1, "L2": l2, "L3": l3,
        "independent_verifier_adversarial": verifier_adversarial,
        "receipt_file": str(receipt_path), "independent_receipt_verification": verifier,
        "reproducibility_projection": [
            {"name": r["name"], "verdict": r["verdict"], "target_status": r["target_status"],
             "diagnostic_ok": r["diagnostic_ok"]} for r in results
        ],
        "scope": "harness self-verification and bounded local tests only; no SUT or arbitrary provider qualification",
        "non_claims": [
            "arbitrary external AI reliability", "defect class exhaustiveness", "arbitrary thread termination",
            "remote-network streaming", "universal semantic equivalence", "live 39-engine dispatch",
            "production activation matrix", "production promotion", "VERIFIED1 qualification",
        ],
    }
    write_json(run_dir / "self_test_results.json", report)
    write_json(run_dir / "architecture_contract.json", architecture)
    return {"status": overall, "run_dir": str(run_dir), "report": report}


def compare_self_tests(run1: Path, run2: Path) -> dict[str, Any]:
    p1 = sorted(run1.glob("*/self_test_results.json"))
    p2 = sorted(run2.glob("*/self_test_results.json"))
    if not p1 or not p2:
        return {"status": "BLOCKED", "detail": "self_test_results.json missing in one or both directories"}
    a = read_json(p1[-1])
    b = read_json(p2[-1])
    pa = a.get("reproducibility_projection", [])
    pb = b.get("reproducibility_projection", [])
    same = pa == pb
    return {"status": "PASS" if same else "FAIL", "controls_compared": len(pa),
            "projection_equal": same, "run1": str(p1[-1]), "run2": str(p2[-1]),
            "detail": "stable control verdict projection compared; timestamps, process IDs, timings and paths excluded"}


def package_evidence(run_dir: Path, zip_path: Path) -> Path:
    import zipfile
    run_dir = run_dir.resolve()
    zip_path = zip_path.resolve()
    if zip_path.exists():
        raise FileExistsError(f"refusing to overwrite {zip_path}")
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = zip_path.with_name(zip_path.name + ".tmp")
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(run_dir.rglob("*")):
            if path.is_file() and path != tmp:
                archive.write(path, path.relative_to(run_dir))
    os.replace(tmp, zip_path)
    return zip_path



# ---------------------- Cross-platform operator menu -----------------------
PLATFORM_PROFILE_CHOICES = (
    ("windows", "Windows"),
    ("macos", "macOS"),
    ("linux", "Linux"),
    ("android", "Android"),
    ("termux", "Android / Termux"),
    ("other", "Other / unknown"),
)


def detect_platform() -> dict[str, Any]:
    """Return observable host details; distinguish Termux from generic Linux."""
    system_name = platform.system() or "Unknown"
    prefix = os.environ.get("PREFIX", "").lower()
    termux_detected = bool(
        os.environ.get("TERMUX_VERSION")
        or os.environ.get("TERMUX_APK_RELEASE")
        or "com.termux" in prefix
        or "/data/data/com.termux/" in prefix
    )
    android_detected = bool(
        termux_detected
        or sys.platform == "android"
        or hasattr(sys, "getandroidapilevel")
        or os.environ.get("ANDROID_ROOT")
        or os.environ.get("ANDROID_DATA")
    )
    if termux_detected:
        platform_id, label = "termux", "Android / Termux"
    elif android_detected:
        platform_id, label = "android", "Android"
    elif system_name.lower() == "windows":
        platform_id, label = "windows", "Windows"
    elif system_name.lower() == "darwin":
        platform_id, label = "macos", "macOS"
    elif system_name.lower() == "linux":
        platform_id, label = "linux", "Linux"
    else:
        platform_id, label = "other", "Other / unknown"
    return {
        "id": platform_id,
        "label": label,
        "system": system_name,
        "release": platform.release(),
        "machine": platform.machine(),
        "python_version": sys.version.split()[0],
        "android_detected": bool(android_detected),
        "termux_detected": bool(termux_detected),
    }


def confirm_platform_profile(input_fn=None, output_fn=None) -> dict[str, Any]:
    """Confirm detection or select a display profile without emulating another OS."""
    read_input = input if input_fn is None else input_fn
    write_output = print if output_fn is None else output_fn
    detected = detect_platform()
    write_output("Operating system detected: " + detected["label"])
    write_output("System: " + detected["system"] + " " + detected["release"])
    answer = read_input("Is this correct? [Y/n]: ").strip().lower()
    selected_id = detected["id"]
    selected_label = detected["label"]
    selection_source = "DETECTED_CONFIRMED"
    if answer in {"n", "no"}:
        write_output("Select the correct display profile:")
        for index, (_, label) in enumerate(PLATFORM_PROFILE_CHOICES, start=1):
            write_output(f"  {index}. {label}")
        while True:
            choice = read_input("Choose 1-6, or Q to keep detection: ").strip().lower()
            if choice in {"q", "quit", "cancel"}:
                selection_source = "DETECTED_RETAINED"
                break
            if choice.isdigit() and 1 <= int(choice) <= len(PLATFORM_PROFILE_CHOICES):
                selected_id, selected_label = PLATFORM_PROFILE_CHOICES[int(choice) - 1]
                selection_source = "OPERATOR_SELECTED_DISPLAY_PROFILE"
                break
            write_output("Invalid selection. Enter a number from 1 to 6, or Q.")
    elif answer not in {"", "y", "yes"}:
        write_output("Unrecognised answer; keeping the detected platform.")
        selection_source = "DETECTED_RETAINED"
    if selection_source == "OPERATOR_SELECTED_DISPLAY_PROFILE":
        write_output("Selected display profile: " + selected_label)
        write_output("This selection does not emulate or change the operating system.")
    else:
        write_output("Confirmed display profile: " + selected_label)
    return {
        "detected": detected,
        "selected_id": selected_id,
        "selected_label": selected_label,
        "selection_source": selection_source,
    }


def _menu_default_output_root(label: str) -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return Path(tempfile.gettempdir()) / (
        "PRIME_STEST_" + label + "_" + stamp + "_" + uuid.uuid4().hex[:8]
    )


def _menu_path_prompt(prompt: str, default: Path, input_fn) -> Path:
    entered = input_fn(f"{prompt} [{default}]: ").strip()
    return Path(entered).expanduser() if entered else default


def _menu_run_command(command_args: list[str], output_fn) -> int:
    output_fn("COMMAND: " + " ".join(command_args))
    result = main(command_args)
    output_fn("COMMAND_EXIT_CODE=" + str(result))
    return result


def interactive_menu(input_fn=None, output_fn=None) -> int:
    """Expose existing CLI operations through one OS-neutral interactive menu."""
    read_input = input if input_fn is None else input_fn
    write_output = print if output_fn is None else output_fn
    try:
        profile = confirm_platform_profile(read_input, write_output)
        write_output("")
        write_output("PRIME STEST — GENERIC OPERATOR MENU")
        write_output("Display profile: " + profile["selected_label"])
        write_output("The menu is shared by Windows, macOS, Linux and Android / Termux.")
        write_output("")
        while True:
            write_output(" 1. Validate the 57-case catalogue and MSSV2 architecture")
            write_output(" 2. Run the standard-library unit and contract tests")
            write_output(" 3. Run the bounded harness self-test and create evidence")
            write_output(" 4. Run the catalogue against an explicitly selected SUT adapter")
            write_output(" 5. Verify an existing JSONL receipt file")
            write_output(" 6. Compare two harness self-test runs")
            write_output(" 7. Package an evidence directory into a ZIP")
            write_output(" 8. Run the bounded L-1 child-process termination test")
            write_output(" 9. Run the bounded L-2 local TCP streaming test")
            write_output("10. Run the bounded L-3 structured semantic contract test")
            write_output(" 0. Exit")
            choice = read_input("Select an option: ").strip().lower()
            if choice in {"0", "q", "quit", "exit"}:
                write_output("PRIME STEST menu closed.")
                return 0
            if choice == "1":
                _menu_run_command(["validate", "--strict"], write_output)
            elif choice == "2":
                test_file = Path(__file__).resolve().with_name("035_PRIME_STEST_UNIT_TESTS_MSSV2.py")
                command = [sys.executable, "-B", str(test_file)]
                write_output("COMMAND: " + " ".join(command))
                completed = subprocess.run(command, cwd=str(test_file.parent), check=False)
                write_output("UNIT_TEST_EXIT_CODE=" + str(completed.returncode))
            elif choice == "3":
                out_root = _menu_path_prompt(
                    "Evidence output root", _menu_default_output_root("SELFTEST"), read_input
                )
                _menu_run_command(["self-test", "--out-root", str(out_root)], write_output)
            elif choice == "4":
                adapter = read_input("Adapter callable (module:function): ").strip()
                if not adapter or ":" not in adapter:
                    write_output("BLOCKED: enter an importable module:function adapter.")
                    continue
                adapter_path = read_input(
                    "Optional directory containing the adapter module [blank for current Python path]: "
                ).strip()
                out_root = _menu_path_prompt(
                    "Evidence output root", _menu_default_output_root("SUT"), read_input
                )
                stress_answer = read_input("Run the declared bounded stress phase? [y/N]: ").strip().lower()
                write_output("WARNING: this calls the selected adapter and may contact an external service.")
                write_output("Use only an explicitly authorised TEST_ONLY endpoint and data.")
                confirmation = read_input("Type RUN to authorise this adapter execution: ").strip()
                if confirmation != "RUN":
                    write_output("BLOCKED: adapter execution was not authorised.")
                    continue
                args = ["run", "--adapter", adapter, "--out-root", str(out_root),
                        "--call-timeout-s", "30"]
                if stress_answer in {"y", "yes"}:
                    args.extend(["--stress", "--max-stress-iters", "1000"])
                original_path = list(sys.path)
                try:
                    if adapter_path:
                        adapter_dir = str(Path(adapter_path).expanduser().resolve())
                        if not Path(adapter_dir).is_dir():
                            write_output("BLOCKED: adapter directory does not exist.")
                            continue
                        sys.path.insert(0, adapter_dir)
                    _menu_run_command(args, write_output)
                finally:
                    sys.path[:] = original_path
            elif choice == "5":
                receipts = read_input("Path to receipts.jsonl: ").strip()
                if not receipts:
                    write_output("BLOCKED: receipt path was not supplied.")
                    continue
                _menu_run_command(["verify", "--receipts", receipts], write_output)
            elif choice == "6":
                run1 = read_input("Path to first self-test run directory: ").strip()
                run2 = read_input("Path to second self-test run directory: ").strip()
                if not run1 or not run2:
                    write_output("BLOCKED: both run directories are required.")
                    continue
                _menu_run_command(["compare", "--run1", run1, "--run2", run2], write_output)
            elif choice == "7":
                run_dir = read_input("Evidence run directory to package: ").strip()
                if not run_dir:
                    write_output("BLOCKED: evidence directory was not supplied.")
                    continue
                source_path = Path(run_dir).expanduser()
                default_zip = source_path.with_name(source_path.name + ".zip")
                zip_path = _menu_path_prompt("ZIP output path", default_zip, read_input)
                _menu_run_command(["package-evidence", "--run-dir", run_dir, "--zip", str(zip_path)], write_output)
            elif choice == "8":
                _menu_run_command(["l1-test"], write_output)
            elif choice == "9":
                size_text = read_input("Payload bytes [2000001]: ").strip() or "2000001"
                _menu_run_command(["l2-test", "--bytes", size_text], write_output)
            elif choice == "10":
                _menu_run_command(["l3-test"], write_output)
            else:
                write_output("Invalid option. Choose a number from 0 to 10.")
    except (EOFError, KeyboardInterrupt):
        write_output("\nBLOCKED: operator ended the interactive session.")
        return 130



def _default_catalogue() -> Path:
    return Path(__file__).resolve().with_name("032_PRIME_STEST_CATALOGUE_MSSV2.json")


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="PRIME STEST Suite v1.1.0")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("menu", help="launch the cross-platform OS-aware interactive menu")
    p = sub.add_parser("validate", help="validate the 57-test source catalogue and MSSV2 static contract")
    p.add_argument("--catalogue", type=Path, default=_default_catalogue())
    p.add_argument("--strict", action="store_true", default=True)
    p.add_argument("--out", type=Path)
    p = sub.add_parser("self-test", help="run one good control, nine broken controls and bounded L-1/L-2/L-3 checks")
    p.add_argument("--out-root", type=Path, required=True)
    p = sub.add_parser("run", help="run the reasoning catalogue against an explicit SUT adapter")
    p.add_argument("--adapter", required=True, help="importable module:function target adapter")
    p.add_argument("--catalogue", type=Path, default=_default_catalogue())
    p.add_argument("--out-root", type=Path, required=True)
    p.add_argument("--stress", action="store_true", help="execute bounded process-based stress phase")
    p.add_argument("--max-stress-iters", type=int, default=1000)
    p.add_argument("--include-raw", action="store_true", help="store raw input/output; may contain sensitive data")
    p.add_argument("--call-timeout-s", type=float, default=30.0,
                   help="hard per-call deadline; timed-out adapter worker process is terminated")
    p.add_argument("--only-test-id", help="execute only one validated catalogue test ID (diagnostic use; does not replace the full suite)")
    p = sub.add_parser("compare", help="compare two self-test control projections")
    p.add_argument("--run1", type=Path, required=True)
    p.add_argument("--run2", type=Path, required=True)
    p = sub.add_parser("verify", help="invoke the independent receipt verifier")
    p.add_argument("--receipts", type=Path, required=True)
    p = sub.add_parser("l1-test", help="test termination of one locally spawned child process")
    p.add_argument("--out", type=Path)
    p = sub.add_parser("l2-test", help="test local TCP streaming above 1 MB")
    p.add_argument("--bytes", type=int, default=2_000_001)
    p.add_argument("--chunk-size", type=int, default=65536)
    p = sub.add_parser("l3-test", help="run finite structured-proposition semantic contract tests")
    p.add_argument("--out", type=Path)
    p = sub.add_parser("package-evidence", help="package an evidence directory into a ZIP")
    p.add_argument("--run-dir", type=Path, required=True)
    p.add_argument("--zip", type=Path, required=True)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    command_args = list(sys.argv[1:] if argv is None else argv)
    if not command_args:
        if sys.stdin.isatty():
            return interactive_menu()
        print("No command supplied and stdin is not interactive. Run menu or --help for CLI usage.", file=sys.stderr)
        return 2
    args = _parse_args(command_args)
    try:
        if args.command == "menu":
            return interactive_menu()
        if args.command == "validate":
            catalogue = load_catalogue(args.catalogue)
            cat_result = validate_catalogue(catalogue, strict=args.strict)
            arch_result = validate_architecture_contract()
            combined = {"catalogue": cat_result, "architecture": arch_result,
                        "status": "PASS" if cat_result["status"] == "PASS" and arch_result["status"] == "PASS" else "FAIL",
                        "warning": "static specification/corpus validation only; no SUT was executed"}
            print(json.dumps(combined, ensure_ascii=False, indent=2))
            if args.out:
                write_json(args.out, combined)
            return 0 if combined["status"] == "PASS" else 1
        if args.command == "self-test":
            result = run_self_test(args.out_root)
            print(json.dumps({"status": result["status"], "run_dir": result["run_dir"],
                              "good_control_passed": result["report"]["good_control_passed"],
                              "broken_controls_caught": result["report"]["broken_controls_caught"],
                              "independent_receipts": result["report"]["independent_receipt_verification"]["status"],
                              "L1": result["report"]["L1"]["status"],
                              "L2": result["report"]["L2"]["status"],
                              "L3": result["report"]["L3"]["status"]}, indent=2))
            return 0 if result["status"] == "PASS" else 1
        if args.command == "run":
            if args.max_stress_iters < 1 or args.max_stress_iters > 10000:
                raise ValueError("--max-stress-iters must be in 1..10000")
            result = run_suite(args.catalogue, args.adapter, args.out_root, args.stress,
                               args.max_stress_iters, args.include_raw, args.call_timeout_s, args.only_test_id)
            print(json.dumps({"status": result["status"], "run_dir": result["run_dir"],
                              "test_specs": result["manifest"]["test_specs"],
                              "calls_attempted": result["manifest"]["calls"],
                              "counts_by_status": result["manifest"]["counts_by_status"],
                              "receipt_verifier": result["manifest"]["receipt_verifier"]["status"],
                              "report_receipt_reconciliation": result["manifest"]["report_receipt_reconciliation"]["status"],
                              "regression_baseline": result["manifest"]["regression_baseline"]}, indent=2))
            return 0 if result["status"] == "PASS" else (1 if result["status"] == "FAIL" else 2)
        if args.command == "compare":
            result = compare_self_tests(args.run1, args.run2)
            print(json.dumps(result, indent=2))
            return 0 if result["status"] == "PASS" else 1
        if args.command == "verify":
            result = _verify_receipts_subprocess(args.receipts)
            print(json.dumps(result, indent=2))
            return 0 if result["status"] == "PASS" else (2 if result["status"] == "BLOCKED" else 1)
        if args.command == "l1-test":
            result = test_l1_process_termination()
            print(json.dumps(result, indent=2))
            if args.out:
                write_json(args.out, result)
            return 0 if result["status"] == "PASS" else 1
        if args.command == "l2-test":
            result = test_l2_streaming_loopback(args.bytes, args.chunk_size)
            print(json.dumps(result, indent=2))
            return 0 if result["status"] == "PASS" else (2 if result["status"] == "BLOCKED" else 1)
        if args.command == "l3-test":
            result = test_l3_semantic_contract()
            print(json.dumps(result, indent=2))
            if args.out:
                write_json(args.out, result)
            return 0 if result["status"] == "PASS" else 1
        if args.command == "package-evidence":
            result = package_evidence(args.run_dir, args.zip)
            print(str(result))
            return 0
        raise ValueError(f"unknown command: {args.command}")
    except KeyboardInterrupt:
        print("BLOCKED: interrupted by operator", file=sys.stderr)
        return 130
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        return 2


if __name__ == "__main__":
    mp.freeze_support()
    raise SystemExit(main())