# PROPOSED ITEM 026 — SCE-001 SUPPLEMENTAL COMPONENT TEST EVIDENCE (ASSISTANT-ENVIRONMENT RUN)

Document status: PROPOSED IN PULL REQUEST — NOT MERGED
Owner acceptance: PENDING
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
- Owner acceptance of this record is PENDING.
- The source commit is NOT_AVAILABLE.
- Assessment thresholds were declared after the tests were run (post hoc).
- The evaluator was not independent: the same party built and ran the tests.
- Requirement coverage reported by the runner: NOT_ENOUGH - no requirement catalogue was bound to these tests, so the applicable-requirement denominator is unknown. Execution coverage is not requirement coverage.
- Signature gates used an HMAC stand-in; Ed25519 was not tested.
- The live ARC dispatcher was not tested.
- Soak and mutation-check results reported during the work were not retained and are excluded from this record.
- The Level 3 classifications were assigned by the assessment runner. They do not update Item 009 and do not mean PRIME was assessed at Level 3.
- This evidence is component-level and does not establish PRIME or MSSV2 qualification.
