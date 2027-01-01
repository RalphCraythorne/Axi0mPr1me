# PRIME Engine 029 WHY (CAU) — TEST_ONLY build specification

**Canonical identity:** Engine `029` / `WHY`. **Firing position:** `28`. **Class:** `SKILL`.
**Implementation class proposal:** `CausalSim`. **Version:** `0.1.0-test-only`.
**Governing baseline:** owner-ratified Item 005 MSSV V2.0.0. **Qualification:** NOT_QUALIFIED.
**Implementation filename proposal:** `007.029.001_WHY_CAU.py`. The three-part prefix is the owner's requested candidate form; formal Item 007 registration is NOT_VERIFIED.

## Responsibility

Evaluate a declared causal model or intervention without claiming causal discovery.

## Boundaries

This is an isolated, standard-library-only TEST_ONLY reference implementation. It must not be dispatched as a registered engine, write to a production ledger, change any ten-field record, change MODE, satisfy a promotion gate, issue VERIFIED1, or imply that caller-supplied inputs are real-world facts. Any local digest is an integrity identifier, not a signature or authority proof.

## Companion files

- `007.029.001_WHY_CAU.py` — source candidate.
- `TEST_029_WHY_CAU.py` — package-local regression tests; not an Item 009 allocation.
- `CONTRACT_PROPOSAL_029_WHY.md` — proposal for Item 009 review, not ratified.
- `TRACEABILITY_029_WHY.md` — requirement-to-implementation coverage.
- `README_029_WHY.md` — setup, interface and limits.
- `PACKAGE_STATUS.json`, `TEST_RECEIPT.json`, `TEST_OUTPUT.txt`, `SYNTAX_OUTPUT.txt`, `SHA256SUMS.txt` — build evidence and integrity metadata.
- `RUN_TESTS.ps1` — Windows PowerShell 7 runner, not yet tested on Windows.
