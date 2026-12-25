# FILE ID: 041
# CANONICAL FILENAME: 041_PRIME_V7_0_1_TEST_SUITE_README.md
# TITLE: PRIME v7.0.1 replacement suite instructions
# PURPOSE: Document installation, commands, output evidence, source provenance, Git workflow and non-claims.
# FILE TYPE / FORMAT: Markdown document
# VERSION: 1.0.0
# STATUS: TEST_ONLY; source-authored replacement for missing PRIME v7.0.1 chat-export modules
# PROJECT: Axi0mPr1me / PRIME
# OWNER: Repository owner
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner authorisation
# GENERATOR / TOOL: ChatGPT; GitHub Git Data API
# PARENT FILE ID AND VERSION: 038_PRIME_V7_0_1_TEST_SUITE.py v1.0.0 (suite root)
# SOURCE / ORIGIN: Owner-supplied PRIME v7.0.1 package excerpts; missing modules explicitly authored as replacements.
# INPUT FILES AND VERSIONS: Items 001, 002, 005 MSSV2 v2.0.0; owner-supplied v7.0.1 snippets.
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE; repository-only authoring
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
# GIT RELATIVE PATH: 041_PRIME_V7_0_1_TEST_SUITE_README.md
# GIT COMMIT: First published in ec174f48830825cfecef81e2bfe3c4441c7bf7e7; see Item 006 §2.22.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: Python 3.10+; standard library only
# WHAT THIS FILE DOES: Document installation, commands, output evidence, source provenance, Git workflow and non-claims.
# WHAT EACH PART DOES: See module documentation and README 041.
# FILES CREATED OR MODIFIED: 041_PRIME_V7_0_1_TEST_SUITE_README.md
# FILES READ: 038 suite; 039 catalogue; 040 verifier
# FILES NEVER TOUCHED: main branch directly; Item 028; Item 029; production data; credentials; local worktrees
# SIDE EFFECTS: TEST_ONLY outputs under verification_out; no production dispatch or network calls.
# SECURITY / CREDENTIAL RULES: No secrets; no network; temporary subprocess only.
# VALIDATION / TESTS: Python compile and suite self-check are owner-run; publication checks only Git object/read-back.
# KNOWN LIMITATIONS: Not a PRIME implementation or live SUT qualification.
# RELATED AUTHORITIES: Items 001, 002, 005, 006.
# REVISION HISTORY: 1.0.0 — initial source-authored replacement package.
# -----------------------------------------------------------------------------
# PRIME v7.0.1 TEST_ONLY replacement suite

## Purpose and provenance

This is a **self-contained, source-authored replacement** for the owner-supplied v7.0.1 package. The owner supplied excerpts for the runner, worker isolation, streaming, semantic evaluator, and documentation. Several modules were references to earlier chat responses rather than actual source. The original 14 JSON test specifications were not recoverable as exact source. Files 038–040 therefore implement replacement finite controls; they are not represented as recovered originals.

This package is a test harness. It is not PRIME, does not dispatch the 39 production engines, does not write production records, and does not qualify a live PRIME adapter.

## Git instructions before files are used

1. Confirm the repository is `RalphCraythorne/Axi0mPr1me`.
2. Confirm the intended branch and current commit before editing.
3. Read Item 001 (numbering), Item 002 (operating/Git rules), and Item 005 (ratified architecture).
4. Preserve Item 028 as RESERVED / NOT CREATED. Do not search for, recreate, or substitute it. Do not reuse provisional Item 029.
5. Keep changes on a working branch. Do not push directly to `main`; use a pull request if main inclusion is wanted.
6. Stage only the exact approved files. Never use broad staging, force-push, reset, clean, or destructive overwrite.
7. After push, read back the branch, commit and each changed file. Git storage verification is not software qualification.

## Requirements

- Python 3.10 or later.
- Standard library only.
- No network calls, third-party packages, API credentials, or live endpoint.

## Run

From the repository root:

```bash
python 038_PRIME_V7_0_1_TEST_SUITE.py --list
python 038_PRIME_V7_0_1_TEST_SUITE.py
python 038_PRIME_V7_0_1_TEST_SUITE.py --max-stream-mb 64
python 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py --receipts verification_out/<run-id>/receipts.jsonl
```

The default run executes 14 finite synthetic controls and a disposable subprocess timeout probe. Streaming is bounded to 64 MiB. Outputs are created beneath `verification_out/<run-id>/`: manifest, results, JSONL receipts, independent verifier stdout/stderr and summary.

## Status interpretation

- `PASS`: the finite synthetic check met its declared assertion.
- `FAIL`: the check did not meet its assertion.
- `NOT_PROVED`: evidence was insufficient for the declared contract.
- A process exit code of zero is not proof of correctness.
- SHA-256 establishes byte integrity only; it does not establish authenticity, authorship, or truth.

## Important limitations

- All 14 cases are synthetic harness controls, not the original recovered 14 JSON specs.
- No real PRIME runtime or external AI adapter is invoked.
- Semantic tests cover finite structured contracts, not arbitrary paraphrase or translation.
- The process probe is one local child-process observation, not universal OS termination proof.
- Streaming is in-process generation/receipt, not network transport.
- Receipt verification checks JSON structure and digest only. Signatures, reviewer identity and authenticity are NOT_PROVED.
- A self-test is not independent general proof. The verifier is separate source, but common-mode schema defects remain possible.
- The 14 categories do not prove defect taxonomy exhaustiveness.
- No baseline comparison, production activation, or seven-gate promotion is implemented.

## Release report template

| Section | Result | Evidence path | Notes |
|---|---|---|---|
| Source compile | NOT_TESTED | | |
| 14 synthetic controls | NOT_TESTED | | |
| Process timeout probe | NOT_TESTED | | |
| Receipt verifier | NOT_TESTED | | |
| Live PRIME adapter | NOT_TESTED | | |

**Overall:** NOT_TESTED until the owner runs the commands and supplies the output. Even a fully passing synthetic run does not qualify PRIME production.
