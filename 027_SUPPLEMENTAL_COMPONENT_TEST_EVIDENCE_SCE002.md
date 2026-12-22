# 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002

## File header (Item 002 section 5)

~~~text
FILE ID: 027
CANONICAL FILENAME: 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md
TITLE: 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002
PURPOSE: Record component-level Windows test evidence SCE-002 (original and patched test runs); not a qualification claim
FILE TYPE / FORMAT: Markdown
VERSION: 0.2
STATUS: ACCEPTED AS COMPONENT-LEVEL EVIDENCE ONLY (owner confirmation 2026-12-22); merge state is recorded by Git and Item 006, not by this file
PROJECT: Axi0mPr1me
OWNER: RalphCraythorne
CREATED DATE: 2026-12-22
CREATED TIME: 22:21 (approximate; the first publishing transcript started 22:21:30; the exact creation time was not recorded)
TIME ZONE: SAST (UTC+02:00)
CREATED BY: Drafted by an AI assistant (identity NOT_VERIFIED); published by RalphCraythorne using the publishing blocks
GENERATOR / TOOL: Unnumbered paste-and-run PowerShell blocks (not saved; no script number, version or hash). Version 0.1: transcript Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e__SCE_PUBLISH_20261222_LOG_20261222T222130.txt. Version 0.2: run RUN-20261222T224145, transcript Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e__SCE_HEADER_FIX_20261222T224145_LOG.txt
PARENT FILE ID AND VERSION: NOT_AVAILABLE (the generator was not a numbered file)
SOURCE / ORIGIN: Owner-reported Windows runs and hash recomputations (build 10.0.22000, Python 3.11.9, SQLite 3.45.1); patched test reconstructed by the AI assistant; wording drafted by the AI assistant
INPUT FILES AND VERSIONS: axiom_hardened.py, assess_axiom_hardened.py, the original and patched test_axiom_hardened.py and six Windows evidence files; full SHA-256 values are in sections 1, 4 and 5 of the body
LOCAL ABSOLUTE PATH: Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e__SCE_PUBLISH_20261222\027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md (publishing workspace clone, not the original working folder)
GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me.git
GIT BRANCH: docs/axiomprime-sce-evidence-items-026-027-20261222
GIT RELATIVE PATH: 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md (intended path: repository root)
GIT COMMIT: Version 0.1: ef1eaeb84268609b19c90cd098d527aa43b4b8c7. Version 0.2: NOT_VERIFIED_IN_FILE (a file cannot contain the hash of the commit that contains it); see the pull request and Item 006 CHG-015
GIT PUBLICATION STATUS: Version 0.1: pushed and read back by Git blob ID. Version 0.2: see the pull request. This file does not record merge state.
DEPENDENCIES: None at runtime (documentation record)
WHAT THIS FILE DOES: Records original (Run A) and patched (Run B) Windows results, skipped tests, limitations, hashes and the reconstruction diff; makes no qualification claim
WHAT EACH PART DOES: Sections 1-2 scope and results; 3 skipped tests; 4 test-file preservation and diff; 5 evidence-file hashes; 6 limitations; 7 owner decisions and proposal status; 8 numbering and publication route; 9 final disposition
FILES CREATED OR MODIFIED: NOT_APPLICABLE (record, not a generator)
FILES READ: NOT_APPLICABLE (record, not a generator); the publishing blocks read the input files listed above
FILES NEVER TOUCHED: NOT_APPLICABLE (record, not a generator)
SIDE EFFECTS: NONE (document)
SECURITY / CREDENTIAL RULES: No credentials in this file; the remote URL is recorded without credentials
VALIDATION / TESTS: Owner-machine hash recomputation reported by the owner; patched-test reconstruction byte-identity check; version 0.1 read back from the remote by Git blob ID (b7eae5d03fdc141c81592b76a5f959727028c0cf); version 0.2 read-back is reported in the correction transcript; not independently verified
KNOWN LIMITATIONS: See the limitations section in the body. The publishing blocks were unnumbered paste-and-run blocks; the first wrote no run ID or run manifest and no Item 002 section 13 end report. See Item 006 CHG-015.
RELATED AUTHORITIES: Items 001, 002, 006, 009 (section 7 unchanged), 026, 027
REVISION HISTORY: 0.1 - initial publication, commit ef1eaeb84268609b19c90cd098d527aa43b4b8c7, 2026-12-22, no Item 002 header; 0.2 - title, header and status wording corrected, run RUN-20261222T224145, 2026-12-22
~~~

Document status: SUBMITTED FOR OWNER REVIEW — merge state is recorded by Git and Item 006, not by this file
Evidence acceptance: ACCEPTED — COMPONENT-LEVEL TEST EVIDENCE ONLY (owner confirmation, 22 December 2026)
Publication status: PULL REQUEST ROUTE ONLY — no direct push to main; merge requires owner approval; merge state is recorded by Git and Item 006
Evidence status: RECOMPUTED_ON_OWNER_MACHINE — NOT_INDEPENDENTLY_VERIFIED
Project qualification: UNCHANGED
Item 009 §7: UNCHANGED

## 1. Purpose and scope
This record documents two Windows test runs of the axiom_hardened reference implementation, which is outside the PRIME repository. It records the original test results separately from the results of a patched test-file copy. It does not qualify PRIME, MSSV2, the repository, or the reference implementation as a complete system.

Source commit: NOT_AVAILABLE
Environment as reported by the owner's runs:
- Python platform string: Windows-10-10.0.22000-SP0. Build 10.0.22000 is Windows 11 version 21H2; Python's platform module reports Windows 11 as "Windows-10".
- Python 3.11.9. SQLite 3.45.1.

Source files:
| File | SHA-256 |
|---|---|
| axiom_hardened.py | 8E0512657E6FF0774B1B5E0066B621FC5710CFF6822530C0F9B03900622167AE |
| assess_axiom_hardened.py | 9CE2B7E22E71A20D7755F26374BE7DDE0DC2DE5D28748EA247846F66EBFFC279 |
The test script checked both files against these expected values before copying them. They were byte-identical in both scratch folders.

## 2. Results
The assessment executed the 110-test suite across three seeds (330 executions). Skipped cases are not passes.
| Run | Total | Passed | Failed | Skipped | Executed pass rate | Coverage |
|---|---:|---:|---:|---:|---:|---:|
| Run A — original unit tests | 110 | 103 | 5 | 2 | 103/108 = 95.37% | 108/110 = 98.18% |
| Run B — patched unit tests | 110 | 108 | 0 | 2 | 108/108 = 100% | 108/110 = 98.18% |
| Assessment A — original | 330 | 309 | 15 | 6 | 309/324 = 95.37% | 324/330 = 98.18% |
| Assessment B — patched | 330 | 324 | 0 | 6 | 324/324 = 100% | 324/330 = 98.18% |
The two skipped unit tests were skipped once per seed, giving six skipped assessment executions per run.

### 2.1 Run A — original test file
Original test-file SHA-256: 0E712EB34527C99287B466F58D2029832BB7281DBD10B368A7F333E065EE0D63
All reported failures were in the atom-registry tests. Attributed cause: the fixture wrote files in text mode, giving CRLF on Windows, while the expected hash was computed from LF text.
Required qualification: Run A's failures are attributed to the fixture's line-ending mismatch. That attribution does not independently prove that all atom-registry code is correct.

### 2.2 Run B — patched test-file copy
Patched test-file SHA-256: 9C9867D36F77C8E2A81C4784EEF58135CFACFF9793071702BAFD1A2506CA1996
The patched file was used in a scratch folder only. It is not the canonical original test file.

## 3. Skipped tests and platform limitations
| Test | Reason | Limitation |
|---|---|---|
| test_symlink_escape_rejected | Skip condition is POSIX-only. | Windows symlink and junction escape behaviour was not tested. |
| test_memory_limit_posix | Uses the POSIX resource module. | CPU and memory limits are not enforced on Windows and were not tested. |
Skipped tests must not be reported as passed.

## 4. Original and patched test-file preservation
| File | Size | SHA-256 | Status |
|---|---:|---|---|
| Original test_axiom_hardened.py | 44,374 | 0E712EB34527C99287B466F58D2029832BB7281DBD10B368A7F333E065EE0D63 | Original; retained unchanged in Downloads |
| Patched test_axiom_hardened.py | 44,384 | 9C9867D36F77C8E2A81C4784EEF58135CFACFF9793071702BAFD1A2506CA1996 | Reconstructed copy; held in a scratch folder only |
The patched file is 10 bytes larger. Size alone does not establish what changed. The assistant applied the single replacement below to a copy of the original and obtained a file of 44,384 bytes with the same SHA-256 as the patched scratch copy. This establishes byte identity between the two, subject to the limits of hash comparison. It is not an independent review.

### 4.1 Reconstruction diff
~~~diff
--- a/test_axiom_hardened.py
+++ b/test_axiom_hardened.py
@@ -378,3 +378,3 @@
     def mkatom(self, rel, body="def run(): return 1\n"):
-        p = Path(self.root, rel); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(body)
+        p = Path(self.root, rel); p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(body.encode())
         return str(p), hashlib.sha256(body.encode()).hexdigest()
~~~
The original must remain unchanged in Downloads. The patched copy must not be represented as the canonical original test.

## 5. Windows evidence-file hashes
| Run | File | Bytes | SHA-256 |
|---|---|---:|---|
| A — original | assessment_records.json | 53,056 | 7A92E195BC2E4E174810313E7AFD46807E8ECDF67F5102DDACA210F8595BB3A1 |
| A — original | unittest_log.txt | 15,485 | 904211FDD63A555825DDFC18E8B3211F9100EC3454971199FB20A8C16EBB065D |
| A — original | assess_log.txt | 1,778 | BB402A570E66B882ED2F0E6C78CBF5FF9DB9030F1AF55728EB5244F0A486A1EE |
| B — patched | assessment_records.json | 53,055 | 0DB06894E95BFA12E36D9D9A633069AC4CA68426DE51532F1729F101727B8B89 |
| B — patched | unittest_log.txt | 11,207 | 41984DF772C50D599466F2C09D4FBFB6483F2ECE814B60C704F3FB9558387565 |
| B — patched | assess_log.txt | 1,777 | 10C05C1062B24C04E9BEAFC6A9BE101561897C8C33C9694879E39A46522A5B4A |
Verification limitation: all six files were hashed on the owner's machine. For the two assessment_records.json files, the values equal the hashes the runner printed. The four log hashes were first computed by this listing, so they have no earlier value to match. The log contents were not independently opened and reviewed. This is not independent verification.

## 6. Evidence limitations
- Source commit NOT_AVAILABLE.
- Assessment thresholds were declared after the tests (post hoc).
- The evaluator was not independent.
- Run A's fixture-related explanation is not independent proof that all atom-registry code is correct.
- The patched test is a separately identified reconstructed copy, not an independently verified canonical test.
- Not tested: Ed25519; the live ARC dispatcher; Windows symlink and junction escape; Windows CPU and memory limits.
- This evidence is component-level and does not establish PRIME or MSSV2 qualification.

## 7. Owner decisions and specification boundaries
Acceptance conditions: Run A and Run B stay recorded separately; the original test stays unchanged in Downloads; the patched test stays separately identified with its full SHA-256 and diff and is not treated as canonical; skipped tests and limitations stay visible; the post-hoc threshold and lack of evaluator independence stay disclosed; the source commit stays NOT_AVAILABLE; Item 009 §7 stays unchanged; no PRIME, MSSV2 or repository qualification claim may be derived from these results.

### 7.1 Status of the related specification proposals
Status vocabulary: OPEN, SCOPE_CONFIRMED, APPROVED, INCORPORATED (into Item 005). These proposals are separate from the acceptance of this record, and none is APPROVED or INCORPORATED.
| Proposal | Subject | Status | Confirmed scope |
|---|---|---|---|
| P-07 | Outcome vocabulary | OPEN | - |
| P-08 | Version-qualified IDs | SCOPE_CONFIRMED | Identity only. Compatibility between versions requires an explicit mapping, never inference from ordering, sorting or arithmetic. |
| P-09 | content_digest rule | OPEN | - |
| P-10 | Ed25519 dependency | SCOPE_CONFIRMED | The dependency decision only. Key custody, rotation and revocation remain under Item 005 V2.0.0 §22 B-06 (evidence and trust configuration). |

## 8. Numbering and publication status
Items 026 and 027 are allocated by the pull request that introduces them; the allocation takes effect only if that pull request is merged. Until then Item 001 on main lists 026 as the next available number.
| Item | Filename | Purpose | Status |
|---|---|---|---|
| 026 | 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md | Original component evidence (SCE-001) | In the same pull request; owner acceptance PENDING |
| 027 | 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md | Windows original and patched results (SCE-002) | This record; accepted as component-level evidence only |
| 028 | 028_AXIOM_HARDENED_REFERENCE_SOURCE_AND_EVIDENCE.zip | Proposed reference source and evidence package | Proposed; NOT approved; number NOT allocated |
SCE-001 is the earlier evidence record. SCE-002 supplements it. The ZIP is a separate proposed deliverable, not another evidence record. If produced, it must keep the original and patched test files as distinct versions with provenance, hashes and the diff, and must not overwrite the original test file.
Publication route: working branch and pull request only. This record does not authorise a merge, and no direct push to main is permitted. The owner's SCE-002 sign-off did not itself authorise publication. The earlier draft publishing script (claimed SHA-256 84836a61d0167effa090547213efe51cb35f9c3c47b18e95dd468be19ba7286c) was never audited or run, is superseded, and must not be run.

## 9. Final disposition
| Area | Final status |
|---|---|
| SCE-001 | Proposed Item 026; owner acceptance PENDING |
| SCE-002 | ACCEPTED — COMPONENT-LEVEL ONLY; proposed Item 027 |
| Run A | 103/108 unit tests passed; 5 failed; 2 skipped |
| Run B | 108/108 unit tests passed; 2 skipped |
| Assessment A | 309 passed; 15 failed; 6 skipped |
| Assessment B | 324 passed; 0 failed; 6 skipped |
| Owner-machine hash recomputation | RECOMPUTED |
| Independent verification | NOT DONE |
| Patched test provenance | Reconstruction-checked; NOT independently verified |
| Proposed ZIP (028) | NOT APPROVED |
| Item 009 §7 | UNCHANGED |
| P-07, P-09 | OPEN |
| P-08, P-10 | SCOPE_CONFIRMED; not approved; not incorporated |
| PRIME, MSSV2, repository qualification | NOT_PROVED |
| Publication | Pull-request route only; merge state is recorded by Git and Item 006 |

Final owner disposition: SCE-002 is accepted as supplemental component-level test evidence only. Its original and patched Windows results, skipped tests, limitations, hashes and reconstruction diff must remain separately recorded. This acceptance does not alter Item 009 §7 and does not qualify PRIME, MSSV2, the repository, or the reference implementation as a complete system.
