# 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001

## File header (Item 002 section 5)

~~~text
FILE ID: 026
CANONICAL FILENAME: 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md
TITLE: 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001
PURPOSE: Record component-level test evidence SCE-001 (assistant-environment run of axiom_hardened); not a qualification claim
FILE TYPE / FORMAT: Markdown
VERSION: 0.2
STATUS: OWNER ACCEPTED (2026-12-22; see Owner acceptance record below); component-level evidence only; merge state is recorded by Git and Item 006, not by this file
PROJECT: Axi0mPr1me
OWNER: RalphCraythorne
CREATED DATE: 2026-12-22
CREATED TIME: 22:21 (approximate; the first publishing transcript started 22:21:30; the exact creation time was not recorded)
TIME ZONE: SAST (UTC+02:00)
CREATED BY: Drafted by an AI assistant (identity NOT_VERIFIED); published by RalphCraythorne using the publishing blocks
GENERATOR / TOOL: Unnumbered paste-and-run PowerShell blocks (not saved; no script number, version or hash). Version 0.1: transcript Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e__SCE_PUBLISH_20261222_LOG_20261222T222130.txt. Version 0.2: run RUN-20261222T224145, transcript Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e__SCE_HEADER_FIX_20261222T224145_LOG.txt
PARENT FILE ID AND VERSION: NOT_AVAILABLE (the generator was not a numbered file)
SOURCE / ORIGIN: Figures read by the publishing block from assessment_records.json, produced by assess_axiom_hardened.py against axiom_hardened.py in the assistant execution environment; wording drafted by the AI assistant
INPUT FILES AND VERSIONS: assessment_records.json, assess_axiom_hardened.py, axiom_hardened.py and the original test_axiom_hardened.py; full SHA-256 values are in section 3 of the body
LOCAL ABSOLUTE PATH: Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e__SCE_PUBLISH_20261222\026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md (publishing workspace clone, not the original working folder)
GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me.git
GIT BRANCH: docs/axiomprime-sce-evidence-items-026-027-20261222
GIT RELATIVE PATH: 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md (intended path: repository root)
GIT COMMIT: Version 0.1: ef1eaeb84268609b19c90cd098d527aa43b4b8c7. Version 0.2: NOT_VERIFIED_IN_FILE (a file cannot contain the hash of the commit that contains it); see the pull request and Item 006 CHG-015
GIT PUBLICATION STATUS: Version 0.1: pushed and read back by Git blob ID. Version 0.2: see the pull request. This file does not record merge state.
DEPENDENCIES: None at runtime (documentation record)
WHAT THIS FILE DOES: Records the 330-execution, 25,770-assertion assessment results and their limitations; makes no qualification claim
WHAT EACH PART DOES: Section 1 scope; section 2 results; section 3 evidence files and hashes; section 4 runner-recorded environment; section 5 limitations
FILES CREATED OR MODIFIED: NOT_APPLICABLE (record, not a generator)
FILES READ: NOT_APPLICABLE (record, not a generator); the publishing blocks read the input files listed above
FILES NEVER TOUCHED: NOT_APPLICABLE (record, not a generator)
SIDE EFFECTS: NONE (document)
SECURITY / CREDENTIAL RULES: No credentials in this file; the remote URL is recorded without credentials
VALIDATION / TESTS: Totals cross-checked by the publishing block against assessment_records.json before writing; version 0.1 read back from the remote by Git blob ID (81ee625203a240b0325242922f455a6b0c0ddf81); version 0.2 read-back is reported in the correction transcript; no independent review
KNOWN LIMITATIONS: See the limitations section in the body. The publishing blocks were unnumbered paste-and-run blocks; the first wrote no run ID or run manifest and no Item 002 section 13 end report. See Item 006 CHG-015.
RELATED AUTHORITIES: Items 001, 002, 006, 009 (section 7 unchanged), 026, 027
REVISION HISTORY: 0.1 - initial publication, commit ef1eaeb84268609b19c90cd098d527aa43b4b8c7, 2026-12-22, no Item 002 header; 0.2 - title, header and status wording corrected, run RUN-20261222T224145, 2026-12-22
~~~

Document status: OWNER ACCEPTED (2026-12-22) AS COMPONENT-LEVEL EVIDENCE ONLY — merge state is recorded by Git and Item 006, not by this file
Owner acceptance: ACCEPTED as supplemental component-level evidence only (2026-12-22; see Owner acceptance record below)
Proposed evidence classification: LEVEL 3 TESTED — COMPONENT SCOPE ONLY (assigned by the assessment runner; this is not an update to Item 009)
Evidence status: FILE HASHES RECOMPUTED_ON_OWNER_MACHINE (OWNER-REPORTED)
Test execution: IN THE ASSISTANT'S EXECUTION ENVIRONMENT — NOT RERUN BY THE OWNER
Independent verification: NOT DONE
Project qualification: UNCHANGED
Item 009 §7: UNCHANGED

## 1. Scope
This record documents one assessment of the axiom_hardened reference implementation, which is outside the PRIME repository. It does not qualify PRIME, MSSV2, the repository, or the reference implementation as a complete system.
Assessment ID (recorded by the runner): ASSESS-AXIOM-HARDENED-20261222T165701Z
Source commit: NOT_AVAILABLE
Seeds: 1, 2, 3. One case is one test function run under one seed: 110 test functions across three seeds give 330 executions.

## 2. Results
Every figure below was read by the publisher from assessment_records.json after verifying that file's SHA-256 in section 3.
| Area | Cases | Passed | Failed | Skipped | Assertions | Runner level |
|---|---:|---:|---:|---:|---:|---|
| 10-field record validator | 42 | 42 | 0 | 0 | 2,001 | 3 |
| Storage and event integrity | 90 | 90 | 0 | 0 | 12,702 | 3 |
| ARC lifecycle validator (not an engine runtime) | 42 | 42 | 0 | 0 | 3,240 | 3 |
| Controlled-artefact schemas B-03/B-04 | 24 | 24 | 0 | 0 | 1,605 | 3 |
| Seven-gate promotion (HMAC stand-in, not signatures) | 39 | 39 | 0 | 0 | 1,239 | 3 |
| Security helpers (lint, bounded exec, atom registry) | 72 | 72 | 0 | 0 | 1,344 | 3 |
| Exact quantities | 21 | 21 | 0 | 0 | 3,639 | 3 |
| **Total** | **330** | **330** | **0** | **0** | **25,770** | - |
Test-case execution coverage: 330/330 = 100.00%. This is not requirement coverage. Raw-results cross-check: 330 result rows in the file; assertion sum agrees with the area subtotals.

## 3. Evidence files
| File | Bytes | SHA-256 |
|---|---:|---|
| assessment_records.json | 50,867 | 74792E94F5DEF48EEEBCCACDBA339CD93CB7842726AAD0CEE7F221FF86522B6A |
| assess_axiom_hardened.py | 4,742 | 9CE2B7E22E71A20D7755F26374BE7DDE0DC2DE5D28748EA247846F66EBFFC279 |
| axiom_hardened.py | 36,587 | 8E0512657E6FF0774B1B5E0066B621FC5710CFF6822530C0F9B03900622167AE |
| test_axiom_hardened.py (original) | 44,374 | 0E712EB34527C99287B466F58D2029832BB7281DBD10B368A7F333E065EE0D63 |
The owner reported recomputing these hashes on the owner's machine. The publishing script re-verified the first three files before writing this record. The original test file was not re-hashed by the publishing script; its hash is also recorded in Item 027.

## 4. Environment recorded by the runner
Platform: Linux-6.1.155-x86_64-with-glibc2.43
Python: 3.12.14 (main, Dec  2 2026, 01:01:49) [GCC 15.2.0]
SQLite: 3.46.1
The tests ran in the assistant's execution environment. The owner did not rerun them. Windows results for the same suite are recorded separately in Item 027.

## 5. Evidence limitations
- Owner acceptance of this record: ACCEPTED as component-level evidence only on 2026-12-22 (see Owner acceptance record below).
- The source commit is NOT_AVAILABLE.
- Assessment thresholds were declared after the tests were run (post hoc).
- The evaluator was not independent: the same party built and ran the tests.
- Requirement coverage reported by the runner: NOT_ENOUGH - no requirement catalogue was bound to these tests, so the applicable-requirement denominator is unknown. Execution coverage is not requirement coverage.
- Signature gates used an HMAC stand-in; Ed25519 was not tested.
- The live ARC dispatcher was not tested.
- Soak and mutation-check results reported during the work were not retained and are excluded from this record.
- The Level 3 classifications were assigned by the assessment runner. They do not update Item 009 and do not mean PRIME was assessed at Level 3.
- This evidence is component-level and does not establish PRIME or MSSV2 qualification.

## Owner acceptance record (appended 2026-12-22)

The owner accepted SCE-001 as supplemental, component-level evidence only, by instruction in the working session followed by the typed token ACCEPT-SCE001. This record supersedes any earlier PENDING acceptance status in this file. It does not approve or incorporate P-08 or P-10, does not close P-07 or P-09, does not change Item 009 section 7, and does not establish PRIME, MSSV2, repository or complete-reference-implementation qualification. SCE-001 was not independently verified by this record. See Item 006 section 2.3.
