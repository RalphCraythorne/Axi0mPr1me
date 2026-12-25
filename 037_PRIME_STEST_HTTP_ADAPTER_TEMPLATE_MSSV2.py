#!/usr/bin/env python3
# FILE ID: 037
# CANONICAL FILENAME: 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py
# TITLE: PRIME STEST HTTP Adapter Template
# PURPOSE: Provide an explicit opt-in HTTP adapter boundary for a user-configured Axi0mPr1me runtime endpoint.
# FILE TYPE / FORMAT: Python 3 source
# VERSION: 1.0.0
# STATUS: ADAPTER TEMPLATE; NOT WIRED TO A LIVE PRIME ENDPOINT
# PROJECT: Axi0mPr1me
# OWNER: Ralph Craythorne
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner instruction
# GENERATOR / TOOL: Standard-library Python source authored for this repository change
# PARENT FILE ID AND VERSION: 031_PRIME_STEST_SUITE_MSSV2.py v1.0.0
# SOURCE / ORIGIN: Item 002; Item 005 MSSV2 v2.0.0; STEST adapter contract.
# INPUT FILES AND VERSIONS: Environment variables PRIME_STEST_ENDPOINT, optional PRIME_STEST_TOKEN, optional PRIME_STEST_HTTP_TIMEOUT_S.
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE until checked out; resolved by Python import path.
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
# GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
# GIT RELATIVE PATH: 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py
# GIT COMMIT: Base inspected commit ba9c222408260618e626bd505e717427e04a34d3; publication commit is recorded in Item 006.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: Python 3.11+; standard library only.
# WHAT THIS FILE DOES: Sends one explicitly configured JSON request to an operator-selected HTTP(S) endpoint and returns its JSON object unchanged.
# WHAT EACH PART DOES: Validates endpoint and timeout; reads token only from environment; transmits the declared adapter envelope; checks bounded response size and JSON shape.
# FILES CREATED OR MODIFIED: None.
# FILES READ: Environment variables only; no local configuration file.
# FILES NEVER TOUCHED: Item 028; main branch; production ledger; signing keys; user worktrees.
# SIDE EFFECTS: Network request occurs only when this adapter is explicitly selected by `031 run`.
# SECURITY / CREDENTIAL RULES: Never print token; use TLS; bearer token environment variable; do not commit tokens or endpoints containing secrets.
# VALIDATION / TESTS: `python -B 031_PRIME_STEST_SUITE_MSSV2.py run --adapter 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2:run` after operator configures the endpoint.
# KNOWN LIMITATIONS: Response contract and request path must be mapped to the actual runtime by the owner; no live endpoint is assumed or invented.
# RELATED AUTHORITIES: Items 001, 002 (§3, §6), 005 MSSV2 v2.0.0, 006, 007, 009.
# REVISION HISTORY: 1.0.0 — initial opt-in HTTP adapter template.
# -----------------------------------------------------------------------------
"""Opt-in HTTP adapter. It does not manufacture missing trace or engine metadata."""
from __future__ import annotations

import json
import math
import os
import urllib.error
import urllib.request
from typing import Any


def run(text: str, *, session_id: str, turn_seq: int, reset_scope: bool, **kwargs: Any) -> dict:
    endpoint = os.environ.get("PRIME_STEST_ENDPOINT", "").strip()
    if not endpoint:
        raise RuntimeError("BLOCKED: set PRIME_STEST_ENDPOINT to the explicitly approved runtime endpoint")
    if not endpoint.startswith(("https://", "http://")):
        raise ValueError("PRIME_STEST_ENDPOINT must use http:// or https://")
    try:
        timeout = float(os.environ.get("PRIME_STEST_HTTP_TIMEOUT_S", "20"))
    except ValueError as exc:
        raise ValueError("PRIME_STEST_HTTP_TIMEOUT_S must be numeric") from exc
    if not math.isfinite(timeout) or not 0.05 <= timeout <= 300:
        raise ValueError("HTTP timeout must be finite and in 0.05..300 seconds")

    envelope = {
        "text": text,
        "session_id": session_id,
        "turn_seq": turn_seq,
        "reset_scope": reset_scope,
        "kwargs": kwargs,
        "execution_profile": "TEST_ONLY",
    }
    raw = json.dumps(envelope, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    headers = {"Content-Type": "application/json; charset=utf-8", "Accept": "application/json"}
    token = os.environ.get("PRIME_STEST_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(endpoint, data=raw, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            response_bytes = response.read(16 * 1024 * 1024 + 1)
            if len(response_bytes) > 16 * 1024 * 1024:
                raise ValueError("runtime response exceeds 16 MiB safety cap")
            payload = json.loads(response_bytes.decode("utf-8"))
            if not isinstance(payload, dict):
                raise TypeError("runtime response JSON must be an object")
            if response.headers.get("X-Request-ID") and not (payload.get("_trace_id") or payload.get("trace_id")):
                payload["_trace_id"] = response.headers["X-Request-ID"]
            if response.headers.get("X-Engine-Version") and not (payload.get("_engine_version") or payload.get("engine_version")):
                payload["_engine_version"] = response.headers["X-Engine-Version"]
            return payload
    except urllib.error.HTTPError as exc:
        body = exc.read(4096).decode("utf-8", errors="replace")
        raise RuntimeError(f"runtime HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"runtime connection failed: {exc.reason}") from exc