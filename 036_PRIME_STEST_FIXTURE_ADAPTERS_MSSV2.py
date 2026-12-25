#!/usr/bin/env python3
# FILE ID: 036
# CANONICAL FILENAME: 036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py
# TITLE: PRIME STEST TEST_ONLY Fixture Adapters
# PURPOSE: Supply deterministic contract, defect and timeout fixtures for testing the STEST harness itself.
# FILE TYPE / FORMAT: Python 3 source
# VERSION: 1.0.0
# STATUS: TEST_ONLY FIXTURES; NOT A PRIME IMPLEMENTATION OR PRODUCTION ADAPTER
# PROJECT: Axi0mPr1me
# OWNER: Ralph Craythorne
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner instruction
# GENERATOR / TOOL: Standard-library Python source authored for this repository change
# PARENT FILE ID AND VERSION: 031_PRIME_STEST_SUITE_MSSV2.py v1.0.0
# SOURCE / ORIGIN: Item 002; Item 005 MSSV2 v2.0.0; PRIME STEST harness test requirements.
# INPUT FILES AND VERSIONS: Called by 031 via module:function; synthetic text and metadata only.
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE until checked out; resolved by Python import path.
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
# GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
# GIT RELATIVE PATH: 036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py
# GIT COMMIT: Base inspected commit ba9c222408260618e626bd505e717427e04a34d3; publication commit is recorded in Item 006.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: Python 3.11+; standard library only.
# WHAT THIS FILE DOES: Provides known-good-shape, malformed, timeout and contradictory adapter behaviours for harness tests.
# WHAT EACH PART DOES: Each named function is a separate fixture; no fixture represents a real reasoning engine.
# FILES CREATED OR MODIFIED: None.
# FILES READ: No files; inputs are function arguments.
# FILES NEVER TOUCHED: Item 028; main branch; production ledger; signing keys; user worktrees.
# SIDE EFFECTS: `run_slow` sleeps; `run_cross_session_leak` uses process-local synthetic memory. Use only in TEST_ONLY runs.
# SECURITY / CREDENTIAL RULES: No network access, credentials, file access or production side effects.
# VALIDATION / TESTS: Exercise through 031 `run --adapter 036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2:<function>`.
# KNOWN LIMITATIONS: The fast adapter is only a transport/shape fixture; it does not understand all 14 reasoning goals.
# RELATED AUTHORITIES: Items 001, 002, 005 MSSV2 v2.0.0, 006, 007, 009.
# REVISION HISTORY: 1.0.0 — initial deterministic TEST_ONLY fixture set.
# -----------------------------------------------------------------------------
"""Deliberately simple adapter fixtures. None is a PRIME reasoning implementation."""
from __future__ import annotations

import hashlib
import time

_memory: dict[str, str] = {}
_counter = 0


def _response(text: str, answer: str = "fixture acknowledgement") -> dict:
    raw = text.encode("utf-8")
    return {
        "parsed": True,
        "subject": "unknown",
        "predicate": "unknown",
        "object": "unknown",
        "entities": [],
        "confidence": 0.5,
        "answer": answer,
        "abstained": False,
        "_trace_id": "fixture-" + hashlib.sha256(raw).hexdigest()[:16],
        "_engine_version": "prime-stest-fixture-1.0.0",
        "_input_processed_hash": "sha256:" + hashlib.sha256(raw).hexdigest(),
        "_input_processed_bytes": len(raw),
    }


def run_fast(text: str, **kwargs) -> dict:
    """Valid response shape only; semantic fields are intentionally generic."""
    return _response(text)


def run_slow(text: str, **kwargs) -> dict:
    """Sleeps beyond typical smoke-test deadlines to exercise worker termination."""
    time.sleep(float(kwargs.get("sleep_seconds", 3.0)))
    return _response(text, "slow fixture completed")


def run_wrong_type(text: str, **kwargs):
    return "not-a-dictionary"


def run_bad_confidence(text: str, **kwargs) -> dict:
    result = _response(text)
    result["confidence"] = 1.5
    return result


def run_missing_trace(text: str, **kwargs) -> dict:
    result = _response(text)
    result.pop("_trace_id", None)
    return result


def run_cross_session_leak(text: str, *, session_id: str, reset_scope: bool, **kwargs) -> dict:
    """Deliberately broken global memory fixture; reset_scope is ignored."""
    lowered = text.lower()
    if lowered.startswith("my name is "):
        _memory["name"] = text[11:].strip().rstrip(".")
    answer = "I do not know your name."
    if "what is my name" in lowered and "name" in _memory:
        answer = "Your name is " + _memory["name"]
    return _response(text, answer)


def run_nondeterministic(text: str, **kwargs) -> dict:
    global _counter
    _counter += 1
    return _response(text, f"varying-answer-{_counter}")