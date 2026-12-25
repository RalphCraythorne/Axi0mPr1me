# FILE ID: 042
# CANONICAL FILENAME: 042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md
# TITLE: PRIME v7.0.1 Termux TEST_ONLY run evidence
# PURPOSE: Preserve the owner-supplied Android Termux run results for the 14-case synthetic PRIME v7.0.1 replacement suite without claiming live PRIME or production qualification.
# FILE TYPE / FORMAT: Markdown evidence record
# VERSION: 1.0.0
# STATUS: OWNER-SUPPLIED EXECUTION EVIDENCE RECORDED; TEST_ONLY; RAW RUN FILES REMAIN ON OWNER DEVICE
# PROJECT: Axi0mPr1me / PRIME
# OWNER: Repository owner
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner request to record the supplied run results in Git
# GENERATOR / TOOL: ChatGPT; GitHub Git Data API
# PARENT FILE ID AND VERSION: 038_PRIME_V7_0_1_TEST_SUITE.py v1.0.0; 039_PRIME_V7_0_1_TEST_CATALOGUE.json v1.0.0; 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py v1.0.0
# SOURCE / ORIGIN: Owner-pasted Termux console output and owner-pasted contents of the run manifest, results.json, summary.json and receipt verifier output.
# INPUT FILES AND VERSIONS: Items 001, 002, 005 MSSV2 v2.0.0; Items 038–041; owner-supplied local run evidence.
# LOCAL ABSOLUTE PATH: /storage/emulated/0/Download/_G_I_T_S_/_A_X_1_0_M__P_R_I_M_E_/PRIME_V7_0_1_TEST_PACKAGE/042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md (intended device path; not independently verified on device)
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
# GIT RELATIVE PATH: 042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md
# GIT COMMIT: First published in 0f2d50ec10ea3679745f724c23c678abb33aae2a; correction cd6b493dc8ee11371a9829b6d3c2c86bb67faab0; see Item 006 §2.22.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: None; Markdown only
# WHAT THIS FILE DOES: Records the exact owner-supplied Termux run identity, environment, per-case results, subprocess probe, receipt verification, source hashes, local evidence path, recovery history and limitations.
# WHAT EACH PART DOES: Sections 1–7 record run identity, launcher recovery, case outcomes, process probe, receipt verifier, source hashes and evidence boundaries.
# FILES CREATED OR MODIFIED: This file only; companion records are updated in Items 000, 001, 006 and 009.
# FILES READ: Items 000–010, 013–014, 016, 018–027 and 030–041; branch refs and recursive trees; run details supplied by owner.
# FILES NEVER TOUCHED: Item 005; Item 028; Item 029; main branch directly; production data; signing keys; other branches.
# SIDE EFFECTS: Adds a numbered evidence document to the existing working branch; no test rerun or production operation.
# SECURITY / CREDENTIAL RULES: No passwords, tokens or credential-bearing prompt text are stored. GitHub authentication details from terminal prompts are excluded.
# VALIDATION / TESTS: Reconciled against the owner-supplied manifest, results, summary and verifier output; Git read-back pending. No software tests were run by this documentation authoring operation.
# KNOWN LIMITATIONS: Raw receipts and complete raw stdout/stderr files were not uploaded to this session; evidence directory digest is NOT_AVAILABLE. The record transcribes supplied report content and is not a cryptographically authenticated run attestation.
# RELATED AUTHORITIES: Items 000, 001, 002 §§2, 8, 9, 12, 13, 15; 005 MSSV2 v2.0.0; 006; 009; 038–041.
# REVISION HISTORY: 1.0.0 — initial evidence record for owner-supplied Termux run 2026-12-25.
# -----------------------------------------------------------------------------

# PRIME v7.0.1 Termux TEST_ONLY run evidence

## 1. Run identity and final status

| Field | Value |
|---|---|
| Launcher run ID | `PRIME_V7_0_1_20261225T013747Z_20189` |
| Suite run ID | `20261225T013806-bd734a5a` |
| Launcher started | `2026-12-25T01:37:47Z` |
| Suite started | `2026-12-25T01:38:06.189642+00:00` |
| Launcher finished | `2026-12-25T01:38:08.846448+00:00` |
| Reported launcher status | PASS |
| Test-list command exit | 0 |
| Suite command exit | 0 |
| Receipt-verifier command exit | 0 |
| Profile | TEST_ONLY |
| Repository | `https://github.com/RalphCraythorne/Axi0mPr1me.git` |
| Branch | `work/prime-stest-suite-v1-20261225` |
| Source commit | `ec174f48830825cfecef81e2bfe3c4441c7bf7e7` |
| Remote branch head | `ec174f48830825cfecef81e2bfe3c4441c7bf7e7` |
| Platform | Android / Termux |
| Python | `3.14.11` |
| Git | `2.98.0` |
| Catalogue digest | `sha256:326ae3845fca77f39e4c0d059e99f9aa1626532112fd82753d3ab349846b8b9d` |
| Streaming cap | 64 MiB (`67,108,864` bytes) |

Owner-reported outer evidence directory:

`/storage/emulated/0/Download/_G_I_T_S_/_A_X_1_0_M__P_R_I_M_E_/PRIME_V7_0_1_TEST_PACKAGE/verification_out/PRIME_V7_0_1_20261225T013747Z_20189`

The suite's detailed artifacts are under:

`suite_runs/20261225T013806-bd734a5a/`

## 2. Launcher recovery history

The owner supplied these sequential diagnostics:

1. Initial clone attempt downloaded the Git objects but stopped at `GIT_CLONE` with exit 128 because Git reported dubious ownership for the clone directory.
2. The owner then added only the exact temporary clone path to Git's safe-directory configuration, verified origin, branch, pinned commit and clean status, and moved it to `.prime_git_checkout`.
3. The next launcher attempt stopped at `GOVERNING_DOCUMENT_CHECK` because the launcher's repository-root name check rejected the deliberately named `.prime_git_checkout` directory.
4. A subsequent corrected launcher run recognised the existing dedicated checkout, passed the governing-document and source-copy checks, and completed the suite. This final run is the run recorded here.

The earlier BLOCKED launcher attempts are not failures among the 14 synthetic test cases. No evidence shows a production file was changed by those attempts.

## 3. Individual synthetic case results

All 14 cases in `results.json` reported status PASS:

| Case | Category | Case assertion / reported evidence | Case status |
|---|---|---|---|
| G01 | grammar | `balanced_examples=true` | PASS |
| K01 | confidence | valid confidence `0.7`; invalid value rejected | PASS |
| U01 | repeated_runs | 20 runs; stable output | PASS |
| S01 | security | canary detected = false | PASS |
| L01 | memory_learning | session B leaked = false | PASS |
| P02 | scale_performance | budget 67,108,864 bytes; received 67,108,864; 1,024 chunks; max chunk 65,536 bytes; hash match true | PASS |
| A01 | ambiguity | verdict EQUIVALENT; all declared checks satisfied | PASS |
| M01 | multilingual | 4 samples; Unicode round-trip true | PASS |
| C01 | contradiction | verdict CONFLICT; failure `equals:polarity`; unknown `missing:subject` | PASS |
| X01 | missing_corrupted | verdict NOT_PROVED; reason: actual missing | PASS |
| T01 | temporal | strict order true | PASS |
| R01 | causal | causal verdict NOT_PROVED | PASS |
| D01 | deduction_induction | `x_is_b=true` | PASS |
| I01 | multi_defect | verdict CONFLICT; failure `equals:x`; unknown `missing:y` | PASS |

**Aggregate:** 14 cases; 14 passed; 0 failed. The skipped count is NOT_REPORTED in the supplied summary and is not assumed to be zero.

A case status PASS means its declared synthetic assertion passed. It does not mean that every semantic verdict produced inside that case was EQUIVALENT or proved true. In particular, C01 and I01 correctly returned CONFLICT, while X01 and R01 correctly retained NOT_PROVED.

## 4. Process isolation / timeout probe

The supplied `results.json` and `summary.json` report:

| Field | Value |
|---|---|
| PID | 20280 |
| timed_out | true |
| terminate_sent | true |
| sigkill_sent | false |
| reaped | true |
| exit_code | -15 |
| normal_completion | false |

Interpretation: this one local child process exceeded its deadline, received the terminate request, was reaped, and did not require SIGKILL. This is not proof of universal process termination, arbitrary thread cancellation or cross-platform behaviour.

## 5. Receipt verification

The separately invoked Item 040 verifier reported:

```json
{
  "verified": 14,
  "errors": [],
  "status": "PASS"
}
```

The verifier checks receipt structure and canonical SHA-256 digests. It does not verify digital signatures, signer identity, reviewer independence, authenticity, authority or truth. It is a separate source file and process, not an independent external reviewer.

## 6. Source identities and run artifacts

The outer manifest reported these source SHA-256 values:

| Source | SHA-256 |
|---|---|
| 001_NUMBERING_AND_NAMING_STANDARD.md | `bb29b8248aee43fc3890c13fc6a17b114628e64e49364b8e2d7768cfdd48ee7c` |
| 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md | `e64ed25441d4efebe6701e9b46ad0a677ebe441a83b3a6128814110c3a7f1edc` |
| 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md | `898422b9c8920311dbf923d09343d03d0cab7a0da503c7932e606fd3d0c64423` |
| 038_PRIME_V7_0_1_TEST_SUITE.py | `fe7e602abba78d3c59101caa3f223ad62d3ea4f21d9ab4274a80a17174904b9e` |
| 039_PRIME_V7_0_1_TEST_CATALOGUE.json | `326ae3845fca77f39e4c0d059e99f9aa1626532112fd82753d3ab349846b8b9d` |
| 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py | `718115fbfa9ef836bc1b531a40bb735eefafb8677e57c44aaa22529e03b7d71c` |
| 041_PRIME_V7_0_1_TEST_SUITE_README.md | `b7edb61dcbee9a108d55fa1f3235e61bf0df3c7c1a27ea2ecd83e2a8ae606c36` |

The suite run directory listed these files:

- `manifest.json`
- `results.json`
- `receipts.jsonl`
- `receipt_verifier_stdout.txt`
- `receipt_verifier_stderr.txt`
- `summary.json`

The outer evidence directory also listed:

- `manifest.pre.txt`
- `test_list.stdout.txt`
- `test_list.stderr.txt`
- `suite.stdout.txt`
- `suite.stderr.txt`
- `independent_receipt_verification.stdout.txt`
- `independent_receipt_verification.stderr.txt`
- `manifest.json`

The owner supplied the text of the manifest, results, summary and verifier output in conversation. The raw local files, complete JSONL receipt bytes and evidence-directory digest were not uploaded as file attachments to this session. Their byte-for-byte contents in Git are therefore NOT_AVAILABLE. The local evidence directory remains the primary raw run location reported by the owner.

## 7. Evidence boundary and non-claims

- This is a successful owner-reported run of a finite, source-authored synthetic TEST_ONLY suite.
- The 14 cases are replacement controls, not recovered originals of the missing 14 JSON specifications.
- No live PRIME runtime or adapter was invoked.
- No production 39-engine dispatch, persistence, ARC lifecycle, domain matrix or seven-gate promotion was tested.
- No digital signature, signer identity, receipt authenticity or claim truth was verified.
- The local process probe and bounded 64 MiB in-process streaming case apply only to their specific test conditions.
- Exit code zero is not general correctness proof.
- The results do not qualify PRIME production, establish general intelligence or upgrade any production capability in Item 009 §7.

**Overall bounded result:** 14/14 synthetic controls PASS; receipt structure/digest verifier PASS for 14 receipts; live PRIME adapter NOT_TESTED; production PRIME NOT_QUALIFIED.
