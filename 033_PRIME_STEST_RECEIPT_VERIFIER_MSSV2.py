#!/usr/bin/env python3
# FILE ID: 033
# CANONICAL FILENAME: 033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py
# TITLE: PRIME STEST Independent Receipt Verifier
# PURPOSE: Independently verify JSONL receipt structure, canonical body hashes, sealed hashes and uniqueness.
# FILE TYPE / FORMAT: Python 3 source
# VERSION: 1.0.0
# STATUS: TEST_ONLY / INDEPENDENT VERIFIER CANDIDATE; HASH INTEGRITY ONLY
# PROJECT: Axi0mPr1me
# OWNER: Ralph Craythorne
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner instruction
# GENERATOR / TOOL: Standard-library Python source authored separately from receipt producer
# PARENT FILE ID AND VERSION: 031_PRIME_STEST_SUITE_MSSV2.py v1.0.0 (producer contract, not imported)
# SOURCE / ORIGIN: Item 002 and Item 005 §§12–14; PRIME STEST receipt schema.
# INPUT FILES AND VERSIONS: A receipt JSONL file produced by 031 or by a compatible test-only producer.
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE until checked out on the owner's workstation; resolved from __file__ at runtime.
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
# GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
# GIT RELATIVE PATH: 033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py
# GIT COMMIT: Base inspected commit ba9c222408260618e626bd505e717427e04a34d3; publication commit is recorded in Item 006.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: Python 3.11+; standard library only.
# WHAT THIS FILE DOES: Reads a receipt stream, rejects malformed/duplicate entries, independently recomputes hashes.
# WHAT EACH PART DOES: Strict JSON decoder rejects duplicate keys; canonical serializer and digest code are local to
#                      this verifier; per-line validation checks required structure, hash formats and hash equality.
# FILES CREATED OR MODIFIED: None; stdout/stderr only.
# FILES READ: Explicit --receipts file only.
# FILES NEVER TOUCHED: Item 028; main branch; production ledger; signing keys; source project files.
# SIDE EFFECTS: None; read-only verification.
# SECURITY / CREDENTIAL RULES: No keys or credentials used. A valid digest is not a signature or proof of authorship.
# VALIDATION / TESTS: Invoked as a separate process by 031; can also run standalone.
# KNOWN LIMITATIONS: Does not authenticate signer, prove provenance, prove semantic support or protect against an
#                    attacker able to replace both receipts and the expected trust anchor. No signature verification.
# RELATED AUTHORITIES: Items 001, 002, 005 MSSV2 v2.0.0, 006, 007, 009.
# REVISION HISTORY: 1.0.0 — initial separately implemented receipt verifier; 1.0.1 — require receipt IDs and structurally validate top-level checks.
# -----------------------------------------------------------------------------
"""Independent, read-only hash verifier for PRIME STEST JSONL receipts.

This module intentionally imports no code from the receipt producer.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

_HASH = re.compile(r"^sha256:[0-9a-f]{64}$")
_ALLOWED_RESULTS = {
    "PASS", "FAIL", "NOT_TESTED", "UNKNOWN", "NOT_PROVED", "BLOCKED", "PARTIAL",
    "FLAKY", "TIMEOUT", "DEGRADED", "MISMATCH", "ABSTAINED", "INCONCLUSIVE",
    "ERROR", "SKIPPED", "SUSPECTED_REGRESSION", "QUARANTINED", "CAUGHT", "GOOD_CONTROL_PASSED",
}


def _no_duplicate_pairs(pairs):
    output = {}
    for key, value in pairs:
        if key in output:
            raise ValueError(f"duplicate JSON object key {key!r}")
        output[key] = value
    return output


def _load_line(raw: str):
    return json.loads(raw, object_pairs_hook=_no_duplicate_pairs,
                      parse_constant=lambda token: (_ for _ in ()).throw(ValueError(f"invalid constant {token}")))


def _canonical(value):
    # Independent implementation. Do not import the producer's canonical_bytes.
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def _digest(value):
    return "sha256:" + hashlib.sha256(_canonical(value)).hexdigest()


def _validate(receipt, line_no):
    problems = []
    if not isinstance(receipt, dict):
        return [f"line {line_no}: receipt must be an object"]
    for field in ("receipt_id", "receipt_version", "run_id", "timestamp_utc", "execution_profile", "checks", "body_hash", "sealed_hash"):
        if field not in receipt:
            problems.append(f"line {line_no}: missing required field {field}")
    if receipt.get("execution_profile") != "TEST_ONLY":
        problems.append(f"line {line_no}: execution_profile must be TEST_ONLY")
    if not isinstance(receipt.get("checks"), list):
        problems.append(f"line {line_no}: checks must be top-level list")
    else:
        for index, check in enumerate(receipt["checks"]):
            if not isinstance(check, dict):
                problems.append(f"line {line_no}: checks[{index}] must be an object")
                continue
            if not isinstance(check.get("check_id"), str) or not check.get("check_id"):
                problems.append(f"line {line_no}: checks[{index}] missing check_id")
            if check.get("status") not in _ALLOWED_RESULTS:
                problems.append(f"line {line_no}: checks[{index}] has unknown status")
    if receipt.get("result") not in _ALLOWED_RESULTS and receipt.get("status") not in _ALLOWED_RESULTS:
        problems.append(f"line {line_no}: missing/unknown result status")
    for key in ("body_hash", "sealed_hash"):
        value = receipt.get(key)
        if not isinstance(value, str) or not _HASH.fullmatch(value):
            problems.append(f"line {line_no}: {key} malformed")
    output_hash = receipt.get("output_hash")
    if output_hash is not None and (not isinstance(output_hash, str) or not _HASH.fullmatch(output_hash)):
        problems.append(f"line {line_no}: output_hash malformed")
    body = {k: v for k, v in receipt.items() if k not in {"body_hash", "sealed_hash"}}
    sealed_without_seal = {k: v for k, v in receipt.items() if k != "sealed_hash"}
    try:
        recomputed_body = _digest({k: v for k, v in body.items() if k != "body_hash"})
        if receipt.get("body_hash") != recomputed_body:
            problems.append(f"line {line_no}: body_hash mismatch")
        recomputed_sealed = _digest(sealed_without_seal)
        if receipt.get("sealed_hash") != recomputed_sealed:
            problems.append(f"line {line_no}: sealed_hash mismatch")
    except Exception as exc:
        problems.append(f"line {line_no}: canonical hash error: {type(exc).__name__}: {exc}")
    return problems


def verify(path: Path) -> dict:
    if not path.is_file():
        return {"status": "BLOCKED", "error": f"receipt file not found: {path}", "receipts": 0}
    problems = []
    seen = set()
    seen_receipt_ids = set()
    count = 0
    with path.open("r", encoding="utf-8", newline="") as stream:
        for line_no, raw in enumerate(stream, 1):
            if not raw.strip():
                problems.append(f"line {line_no}: blank JSONL record is forbidden")
                continue
            try:
                receipt = _load_line(raw)
            except Exception as exc:
                problems.append(f"line {line_no}: malformed JSON: {type(exc).__name__}: {exc}")
                continue
            count += 1
            key = (receipt.get("run_id"), receipt.get("test_id"), receipt.get("input_id"),
                   receipt.get("iteration"), receipt.get("control_id")) if isinstance(receipt, dict) else (line_no,)
            if key in seen:
                problems.append(f"line {line_no}: duplicate receipt identity {key!r}")
            seen.add(key)
            if isinstance(receipt, dict):
                receipt_id = receipt.get("receipt_id")
                if receipt_id in seen_receipt_ids:
                    problems.append(f"line {line_no}: duplicate receipt_id {receipt_id!r}")
                if receipt_id is not None:
                    seen_receipt_ids.add(receipt_id)
            problems.extend(_validate(receipt, line_no))
    status = "PASS" if count > 0 and not problems else "FAIL"
    return {"status": status, "receipt_count": count, "problem_count": len(problems),
            "problems": problems, "verification_scope": "canonical body/sealed hash integrity only",
            "authenticity": "NOT_PROVED — no signature or trusted external anchor is checked"}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Independent PRIME STEST receipt verifier")
    parser.add_argument("--receipts", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        result = verify(args.receipts)
    except Exception as exc:
        result = {"status": "ERROR", "error": f"{type(exc).__name__}: {exc}"}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else (2 if result["status"] == "BLOCKED" else 1)


if __name__ == "__main__":
    raise SystemExit(main())