# 001_NUMBERING_AND_NAMING_STANDARD

**Item:** 001  
**Purpose:** Sole authority for permanent file numbers, names, paths and the complete repository register.  
**Effective revision:** 2026-12-22

## 1. One sequence

Every managed file has one three-digit number. Numbered files live at repository root unless a technical need is recorded here. Container folders do not receive numbers. Number 000 is reserved for project history; ordinary allocation starts at 001.

## 2. Filename format

Use NNN_PURPOSE_ACRONYM.EXT. For a file tied to a master specification, use NNN_PURPOSE_MSSVn.EXT.

Rules: exactly three digits; one underscore; clear purpose immediately after the number; uppercase words separated by underscores; acronym/version after the purpose; correct extension. The filename, document title, header and register must agree.

Examples:
- 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md
- 004_FINDINGS_PROMPTING_MSSV2.md
- 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
- 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1

## 3. Permanent identity

A number identifies one managed item. Do not reuse retired numbers by default. An owner may explicitly authorise a structural reallocation. If so, record the former identity and reason in Items 000 and 006, update every reference, preserve former content in Git history or a registered historical file, and update this register in the same change.

The owner explicitly authorised the 2026-12-22 reallocation recorded in Items 000 and 006. This is not standing permission for future reuse.

## 4. Allocation

Before creating a file:
1. Read this register from the target branch.
2. Read the actual Git tree.
3. Identify the next unallocated number.
4. Check retired, external and reserved identities.
5. Reserve the number.
6. Create the file with its complete header.
7. Update Items 000 and 006.
8. Update all references.
9. Validate names, paths and content.
10. Commit to a working branch, push and read back the remote commit and files.

Allocation is serial. If the register or Git state cannot be read, stop. Never guess.

## 5. Header

Every managed text/source file uses the header in Item 002. It must distinguish actual local path, actual Git path, intended path, source/origin, parent generator, child files, creation date and version. Use NOT_AVAILABLE or NOT_VERIFIED for unknown facts. Never invent a path or origin.

## 6. Complete register

| No. | Canonical filename / identity | Purpose | Status |
|---:|---|---|---|
| 000 | 000_PROJECT_HISTORY.md | History and reasons | ACTIVE |
| 001 | 001_NUMBERING_AND_NAMING_STANDARD.md | Sole register and naming rules | ACTIVE |
| 002 | 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md | Project file/script/local/Git rules | ACTIVE — NON-NEGOTIABLE |
| 003 | 003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md | V1.0.1 predecessor | HISTORICAL |
| 004 | 004_FINDINGS_PROMPTING_MSSV2.md | Findings that prompted V2 | HISTORICAL RATIONALE |
| 005 | 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md | V2 system specification | V2.0.0 RATIFIED; V2.1.0 CANDIDATE |
| 006 | 006_CHANGE_AND_WHY_REGISTER.md | Change reasons and dispositions | ACTIVE |
| 007 | 007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS.md | Reviewer instructions | ACTIVE |
| 008 | 008_INDEPENDENT_REVIEW_REGISTER.md | Review submissions and decisions | ACTIVE |
| 009 | 009_SYSTEM_COMPLETION_AND_CAPABILITY_ASSESSMENT.md | Deterministic assessment | ACTIVE |
| 010 | 010_OTHER_PROJECTS_REVIEW.md | Other-project research | INFORMATIVE |
| 011 | Retired | Former integration package | RETIRED — RESERVED |
| 012 | External source image | Field-to-engine matrix source | IN GIT — owner override 2026-12-23 (see evidence/item_012/) |
| 013 | 013_SOURCE_IMAGE_PROVENANCE.md | Item 012 provenance | ACTIVE |
| 014 | 014_EXECUTION_AND_GIT_PROCEDURE.md | Former operating procedure, merged into 002 | RETIRED |
| 015 | Retired | Former tools container identity | RETIRED |
| 016 | 016_TOOLS_LOCATION_AND_PURPOSE.md | Former tools guide, merged into 002 | RETIRED |
| 017 | Retired | Former history container identity | RETIRED |
| 018 | 018_MASTER_SYSTEM_SPECIFICATION_MSSV0.md | Historical V0 master | HISTORICAL |
| 019 | 019_MASTER_SYSTEM_SPECIFICATION_PREDECESSOR_MSSV1.md | Historical V1.0.0 master | HISTORICAL |
| 020 | 020_ARCHITECTURE_DRAFT_ORIGINAL.md | Original architecture draft | HISTORICAL |
| 021 | 021_ARCHITECTURE_DRAFT_CORRECTED.md | Corrected architecture draft | HISTORICAL |
| 022 | 022_GIT_CORRECTION_REVIEW_2026_12_20.md | Historical Git review | HISTORICAL |
| 023 | 023_INDEPENDENT_REVIEW_S2_MSSV1.md | Historical S2 source | HISTORICAL |
| 024 | 024_INDEPENDENT_REVIEW_S4_MSSV1.md | Historical S4 source | HISTORICAL |
| 025 | 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 | Shared Git controller | PRESENT — NOT QUALIFIED |
| 026 | 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md | Supplemental component test evidence SCE-001 | PRESENT — OWNER ACCEPTED AS COMPONENT-LEVEL EVIDENCE ONLY (2026-12-22); NOT QUALIFIED |
| 027 | 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md | Supplemental component test evidence SCE-002 | PRESENT — COMPONENT-LEVEL EVIDENCE ONLY; NOT QUALIFIED |
| 028 | 028_SESSION_START_AND_STANDING_INSTRUCTIONS.md | Standing-instructions document | RESERVED — NOT CREATED; NO APPROVED FILE EXISTS (OWNER STATEMENT, 2026-12-23) |
| 029 | Provisional owner-authorised Script 029 identity for Item 012 image work; canonical filename and exact purpose NOT_RECONCILED | RESERVED — PROVISIONAL; NOT CREATED; retain pending owner disposition |
| 030 | 030_PRIME_STEST_SUITE_BOOTSTRAP.ps1 | PowerShell 5.1 preflight, self-test, target-run and evidence bootstrap | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 031 | 031_PRIME_STEST_SUITE_MSSV2.py | Python STEST catalogue validator, architecture checks, adapter runner and bounded assurance tests | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 032 | 032_PRIME_STEST_CATALOGUE_MSSV2.json | Source-derived reasoning test catalogue | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 033 | 033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py | Separately implemented receipt structure and hash verifier | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 034 | 034_PRIME_STEST_SUITE_README_MSSV2.md | Installation, execution, evidence and limitation documentation | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 035 | 035_PRIME_STEST_UNIT_TESTS_MSSV2.py | Standard-library unit and contract tests | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 036 | 036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py | Deliberately simple positive and negative TEST_ONLY adapters | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 037 | 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py | Opt-in HTTP adapter template; no live endpoint assumed | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 038 | 038_PRIME_V7_0_1_TEST_SUITE.py | Self-contained source-authored v7.0.1 synthetic TEST_ONLY runner | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 039 | 039_PRIME_V7_0_1_TEST_CATALOGUE.json | Fourteen finite synthetic replacement test cases | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 040 | 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py | Separate read-only JSONL receipt structure/digest verifier | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 041 | 041_PRIME_V7_0_1_TEST_SUITE_README.md | Git instructions, run commands, provenance and non-claims | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY |
| 042 | 042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md | Owner-supplied Android Termux run evidence for 14 synthetic PRIME v7.0.1 TEST_ONLY controls | ADDED ON work/prime-stest-suite-v1-20261225; TEST_ONLY; run evidence; not production qualification |

**Next available number:** 043. Item 028 remains reserved and not created. Item 029 remains a separate provisional owner-authorised identity; it has not been reused or reconstructed. Recheck the register and complete Git tree before every allocation.

## 7. Flat repository

Keep numbered files at repository root so the repository sorts in numerical order. Use a folder only when a runtime or product architecture requires it and record the reason.

## 8. Register maintenance

Every register change must have a matching Item 000 history entry and Item 006 reason record in the same controlled change.

Branch-aware register check: before every allocation or identity change, inspect the target branch and every remote branch tip and recursive tree. Check branch-specific additions, removals, renames, reserved numbers and same-purpose candidates. A number or filename collision on any live or unresolved branch must be investigated before allocation. Record the branch and commit evidence and the disposition of relevant conflicts in Item 006. Do not treat an old branch's lower next-number value as current authority; the target branch's register governs allocation after branch conflicts are resolved. Never silently merge, cherry-pick, delete or discard branch content.


**End of Item 001.**


## 9. Allocation record — 2026-12-25

The base-commit records in Items 000 and 013 already refer to an owner-authorised but provisional Script 029 associated with Item 012 image work. No canonical filename for that script was present in Item 001 and no such file was present in the inspected base Git tree. To avoid overwriting or silently reallocating that unresolved identity, 029 is explicitly retained as RESERVED — PROVISIONAL; NOT CREATED. The PRIME STEST package therefore uses 030–037. This record does not create, search for, recover or modify Item 028, Item 012 or Item 013.

The 030–037 files are test-only harness and supporting artefacts. Their presence does not qualify the PRIME runtime. The allocation was checked against the inspected main tree at `ba9c222408260618e626bd505e717427e04a34d3`; the working branch is `work/prime-stest-suite-v1-20261225`.


## 10. Allocation record — 2026-12-25 — PRIME v7.0.1 replacement suite

Numbers 038–041 were allocated serially on the target branch after rechecking the complete tree and all three visible remote branch tips. All three branch tips were at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; the recursive tree was complete. Existing 030–037 files were preserved. The new files are a source-authored replacement suite, not recovered originals. The 039 catalogue contains 14 synthetic cases, not the missing original JSON specifications. Item 028 and provisional Item 029 remain untouched. The next available number is 042.


## 11. Allocation record — 2026-12-25 — PRIME v7.0.1 Termux run evidence

Item 042 is allocated to `042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md`. Before allocation, the complete target-branch tree at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7` was inspected (172 entries; recursive tree not truncated), and all visible remote branches were enumerated with pagination exhausted: `main` at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; `work/prime-stest-merge-record-20261225` at the same commit; and `work/prime-stest-suite-v1-20261225` at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`. All three recursive trees were complete. The merge-record branch is identical to main; the target branch is one commit ahead of main and has no commits behind it. No Item 042 path or same-purpose numbered collision was present in any inspected tree.

Item 042 records the owner-supplied Termux execution report for the 038–041 TEST_ONLY suite. It is an evidence record, not a new test engine or production artefact. The exact raw files remain in the owner's Android package evidence directory; only the result details supplied in conversation are transcribed into Git. Item 028 remains RESERVED — NOT CREATED. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED. Next available number: 043.
