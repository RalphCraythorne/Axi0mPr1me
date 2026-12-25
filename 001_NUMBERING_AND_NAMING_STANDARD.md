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
| 030 | 030_PRIME_STEST_SUITE_BOOTSTRAP.ps1 | PowerShell 5.1 preflight, self-test, target-run and evidence bootstrap | MAIN v1.0.1; TEST_ONLY |
| 031 | 031_PRIME_STEST_SUITE_MSSV2.py | Python STEST catalogue validator, architecture checks, adapter runner and bounded assurance tests | MAIN v1.1.0; TEST_ONLY |
| 032 | 032_PRIME_STEST_CATALOGUE_MSSV2.json | Source-derived reasoning test catalogue | MAIN v1.0.0; unchanged on PR #20; TEST_ONLY |
| 033 | 033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py | Separately implemented receipt structure and hash verifier | MAIN v1.0.1; unchanged on PR #20; hash integrity only |
| 034 | 034_PRIME_STEST_SUITE_README_MSSV2.md | Installation, execution, evidence and limitation documentation | MAIN v1.4.0; TEST_ONLY |
| 035 | 035_PRIME_STEST_UNIT_TESTS_MSSV2.py | Standard-library unit and contract tests | MAIN v1.1.0; TEST_ONLY |
| 036 | 036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py | Deliberately simple positive and negative TEST_ONLY adapters | MAIN v1.0.0; unchanged on PR #20; TEST_ONLY |
| 037 | 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py | Opt-in HTTP adapter template; no live endpoint assumed | MAIN v1.0.0; unchanged on PR #20; TEST_ONLY |
| 038 | 038_PRIME_V7_0_1_TEST_SUITE.py | Self-contained source-authored v7.0.1 synthetic TEST_ONLY runner | MAIN; MERGED via PR #21; TEST_ONLY; not production-qualified |
| 039 | 039_PRIME_V7_0_1_TEST_CATALOGUE.json | Fourteen finite synthetic replacement test cases | MAIN; MERGED via PR #21; TEST_ONLY; not production-qualified |
| 040 | 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py | Separate read-only JSONL receipt structure/digest verifier | MAIN; MERGED via PR #21; TEST_ONLY; not production-qualified |
| 041 | 041_PRIME_V7_0_1_TEST_SUITE_README.md | Git instructions, run commands, provenance and non-claims | MAIN; MERGED via PR #21; TEST_ONLY; not production-qualified |
| 042 | 042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md | Owner-supplied Android Termux run evidence for 14 synthetic PRIME v7.0.1 TEST_ONLY controls | MAIN; owner-supplied TEST_ONLY run evidence; not production qualification |
| 043 | 043_ARCHITECTURE_REQUIREMENTS_AND_EXTERNAL_AI_REVIEW_PROMPT.md | Nine owner-supplied architecture requirements, integration map and external AI review prompt | OWNER-DIRECTED REVIEW PACKAGE; V2.1.0 candidate only; external review NOT_SENT; implementation NOT_TESTED |

**Next available number:** 044. Item 028 remains reserved and not created. Item 029 remains a separate provisional owner-authorised identity; it has not been reused or reconstructed. Recheck the register and complete Git tree before every allocation.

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


## 12. Master control index and register ownership

Item 001 is the single authoritative master register for managed files, projects, branches and evidence. Item 000, Item 006 and Item 008 remain specialised append-only history, change and independent-review records; they are not competing project inventories. No separate project-register file or project-local dotted item-number sequence is maintained.

| Register | Authority | Responsibility |
|---|---|---|
| File manifest | Item 001 §§6–11 | File identities and statuses |
| Software/project register | Item 001 §13 | Components, files and canonical branches |
| Permanent branch registry | Item 001 §14 | Branch purpose, base/head, PR, merge state and retention |
| Evidence/manifest registry | Item 001 §15 | Run/change manifests, raw logs and evidence |
| Code-production authority | Item 002 | Mandatory human/AI code workflow |
| History | Item 000 | Append-only milestones |
| Change register | Item 006 | Change IDs, rationale, files, tests and read-back |
| Independent reviews | Items 007–008 | Reviewer remit, submissions and decisions |
| Completion assessment | Item 009 | Evidence-bounded status |
| PRIME specification | Item 005 | Normative architecture and acceptance requirements |

## 13. Managed software and project register — sole project register

Item 001 is the only authoritative register for managed projects, components, tracks, files, findings, run routes, automation backlog, branches and evidence. All project-level register information previously held in a separate project-register file is consolidated below. Do not create a second project register, project-local numbered item sequence or parallel project inventory.

| Project ID | Component | Files/path | Status | Canonical branch |
|---|---|---|---|---|
| PRIME-SPEC | PRIME normative system | Item 005; specification-history/ | V2.0.0 ratified; V2.1.0 candidate unratified | main |
| PRIME-STEST | PRIME Semantic Test & Evidence System; one package with two separately scoped tracks | Items 030–042; details in §§13.1–13.5 | TEST_ONLY; hosted Windows/macOS/Linux CI PASS for recorded commits; Item 031 Termux NOT_TESTED; live PRIME adapter NOT_TESTED; production NOT_QUALIFIED | main |
| PRIME-PHASE2-TESTONLY | Phase 2 isolated record/SQLite implementation candidate | phase2-testonly/; docs/phase2/; docs/PHASE2_FOUNDATION_0_2_0_GIT_HANDOVER.md | v0.2.1 static correction candidate; r1/r2 documentation reconciled to Item 005 V2.0.0; 13 open decisions / 9 unavailable inputs; source archive NOT_AVAILABLE; regression tests NOT_RUN; Step B BLOCKED; hash framing not ratified; production NOT_QUALIFIED | main |
| PRIME-ARCH-REQ | Architecture requirements integration and independent review | Item 043; Item 005 V2.1.0 candidate amendments; Items 002, 007 and 009 | OWNER-DIRECTED; external review PREPARED / NOT_SENT; implementation NOT_TESTED; production status unchanged | main |
| GIT-SYNC-CONTROLLER | Two-way Git controller | Item 025 | PRESENT; NOT_QUALIFIED | main |

### 13.1 PRIME-STEST package and track register

**Qualified name:** PRIME Semantic Test & Evidence System.  
**Repository:** RalphCraythorne/Axi0mPr1me.  
**Branch policy:** one canonical integration branch is recorded in §14. Source branches remain as historical audit references after their content is integrated.  
**Status:** TEST_ONLY. Harness validation and hosted CI results apply only to the exact source commits, environments and finite controls recorded in Item 009 and Item 006. They do not qualify the live PRIME runtime.

| Track ID | Scope | Existing identities | Status |
|---|---|---|---|
| MSSV2-HARNESS | Source-derived reasoning test harness, catalogue, verifier, tests, fixture adapters and optional HTTP adapter | 030–037 | 57 source-derived specifications, 163 inputs and 390 checks catalogued; hosted CI evidence exists; live PRIME adapter NOT_TESTED |
| V7.0.1-SYNTHETIC | Source-authored synthetic replacement runner, 14-case catalogue, receipt verifier, instructions and owner Termux report | 038–042 | 14 synthetic controls; owner-reported Termux run recorded; not the Item 031 Termux run and not production qualification |

Legacy file identities 030–042 remain unchanged. No dotted project-local file/item IDs are adopted. Findings use stable finding IDs such as FND-001 and are recorded in this master register.

### 13.2 Finding record — FND-001

| Field | Value |
|---|---|
| Type | DEFECT / CHANGE-CONTROL AUTOMATION |
| Date opened / updated | 2026-12-25 |
| Affected component | Repository change-control workflow |
| Affected source | .github/workflows/repository-change-control.yml |
| Reproduction | A pull request contains two or more JSON change manifests under evidence/change_control/. |
| Expected | Select exactly one manifest explicitly marked pr_manifest=true as the complete pull-request manifest; retain other manifests as historical records. |
| Actual | Earlier workflow required exactly one changed JSON manifest and rejected a valid multi-manifest pull request. |
| Root cause | The workflow confused the number of historical manifests with the number of active pull-request manifests. |
| Correction | Require exactly one pr_manifest=true record; validate its branch, base, exact changed-path set and companion-record matrix; retain historical manifests. |
| Evidence | Failed run 51778816072; regression run 51779048537 SUCCESS; cross-platform rerun 51779048524 SUCCESS on Ubuntu, Windows and macOS. |
| Permanent fix commit | 50d2fbbec19780f274dbeb7214dae40678d39f49 |
| Remaining risk | Workflow is not a mandatory merge barrier unless GitHub branch protection/rulesets require it. Protection enforcement remains NOT_VERIFIED. |
| Status | RESOLVED; retain as a permanent engineering lesson. |

### 13.3 Finding types and minimum finding fields

Finding types: DEFECT, ROOT_CAUSE, TROUBLESHOOTING, ENHANCEMENT, COMPATIBILITY, SECURITY, DEPENDENCY, TEST_GAP, DECISION, LESSON and FUTURE_WORK.

Every finding records: finding ID; type; date opened; last updated; affected track/component; affected file/version/commit; environment/platform; reproduction steps; expected result; actual result; evidence references; impact/severity; confidence/status; root cause or UNKNOWN; workaround/mitigation; permanent fix commit; regression test; remaining risk; next action; and owner.

A finding is not closed merely because code was changed. Closure requires evidence for the correction and its regression test, or a recorded reason why a test does not apply. Failed approaches and unresolved risks remain visible.

### 13.4 Ordered platform run routes

Minimum runtime: Python 3.11+ for the STEST harness. Confirm the actual operating system and Python version before execution.

| Platform | Clone and launch |
|---|---|
| Windows | git clone --single-branch --branch main https://github.com/RalphCraythorne/Axi0mPr1me.git; Set-Location .\Axi0mPr1me; py -3.11 .\031_PRIME_STEST_SUITE_MSSV2.py |
| macOS / Linux | git clone --single-branch --branch main https://github.com/RalphCraythorne/Axi0mPr1me.git; cd Axi0mPr1me; python3 ./031_PRIME_STEST_SUITE_MSSV2.py |
| Android / Termux | pkg update and install git/python only if absent; clone the same branch; cd Axi0mPr1me; python ./031_PRIME_STEST_SUITE_MSSV2.py |

Ordered safe checks: confirm Python and actual OS; run preflight and unit/contract tests; run bounded harness self-test; verify receipts with the separate verifier; review report and manifest; invoke a real adapter only after explicit authorisation and service-risk review.

Limitations: Item 031 on Android/Termux NOT_TESTED; live PRIME adapter NOT_TESTED; production NOT_QUALIFIED. Item 042's owner-supplied Termux report is for the separate synthetic v7.0.1 package and must not be represented as an Item 031 Termux run.

### 13.5 Automation backlog and future work

| ID | Task | Status |
|---|---|---|
| AUTO-001 | Single project launcher with OS/runtime detection and confirmation | PARTIALLY_PRESENT in Item 031; verify against exact source |
| AUTO-002 | One-click ordered safe checks and consolidated report | PARTIAL; inspect current menu before claiming complete |
| AUTO-003 | Master-register finding prompts and completeness validation | PROPOSED |
| AUTO-004 | CI validates finding links, exact change manifest and companion records | Change-manifest workflow PRESENT; finding validation FUTURE_WORK |
| AUTO-005 | Project menu routes to project-specific menu without a giant flat command list | PROPOSED |
| AUTO-006 | Validate multiple historical change manifests while requiring exactly one explicit complete-PR manifest | IMPLEMENTED_CANDIDATE; regression evidence 51779048537 SUCCESS |

Future work: run Item 031 on Android/Termux and retain the raw report; execute Item 030 end-to-end on an owner Windows machine; provide an authorised TEST_ONLY PRIME adapter; implement finding/reference validation only after review; preserve the distinction between harness evidence and live-system qualification.

### 13.6 Migrated project-register policy, backlog and provenance

The former PRIME-STEST machine-readable project register used schema prime-project-register/1.0. Its complete useful content is represented in this master register: project identity/status in §13; tracks and legacy file map in §13.1; finding types/schema and FND-001 in §§13.2–13.3; platform routes in §13.4; automation backlog and future work in §13.5; branch policy in §14; and evidence references in §15. The old file is retired after these sections are read back.

**Numbering-model disposition:** the former proposed project-local format PRIME-STEST.NNN was NOT_ADOPTED. The owner has directed one global three-digit file sequence and one master register. Finding IDs and evidence/change IDs remain typed identifiers; they do not create a second file-number sequence.

**Branch-work policy:** one canonical integration branch per managed project; a temporary working branch only for a materially distinct task; reviewed PR integration; source branches retained as read-only audit references; no force-push or deletion without owner authority; every branch disposition recorded in §14.

**Evidence references:** CI-STEST-51736476632; CHG-031; CHG-032; CHG-033; FND-001; Phase 2 CHG-028; ARCH-REQ-043; INTEGRATION-043. Their exact source paths and retention states are in §15 and Item 006.

**Future work carried forward:** run Item 031 on Android/Termux and retain the actual raw report; complete the Windows PowerShell bootstrap execution under its explicit controls; obtain an authorised TEST_ONLY PRIME adapter before live-SUT claims; implement automated finding/reference validation only after review; improve consolidated menu/report routing only after owner review. The former proposal to create dotted project-local IDs or a second detailed project register is closed as NOT_ADOPTED.

**Owner authority:** the owner may approve or amend project scope and operating rules. Until then, preserve legacy file identities, do not bulk-renumber and do not claim runtime or production qualification from documentation, source presence or CI for synthetic controls.

### 13.7 Imported source-project and migration register

The following source lineages are part of the repository inventory. They are recorded here so that partial imports are not mistaken for completed consolidation. Their original repositories remain separate and unchanged. They are not automatically canonical PRIME engines, runtime modules or qualified components.

| Source lineage | Observed source size | Imported into this repository | Migration status | Architecture / qualification boundary |
|---|---:|---:|---|---|
| 10-PRIME | 632 Git tree entries | 4 files under _10__P_R_I_M_E_/ | PARTIAL / NOT_DONE | Source architecture describes 10 primary + 39 subordinate = 49 coordinated components. This is a separate lineage, not the canonical Axi0mPr1me 39-engine model. |
| 10-PRIME-39 | 259 Git tree entries | 4 files under _10__P_R_I_M_E__39_/ | PARTIAL / NOT_DONE | Defines 39 canonical firing identities and a 68-class implementation pool. Candidate source only; no automatic code or engine promotion. |
| ACTION | 1,090 Git tree entries | 5 files under _A_C_T_I_O_N_/ | PARTIAL / NOT_DONE | Thirty-workstream source/input collection. Historical 10-parent/39-child governance proposal is not adopted as 49 Axi0mPr1me firing positions. |
| M2M | 35 Git tree entries | 5 files under _M_2_M_/ | PARTIAL / NOT_DONE | Corpus-grounded truth/claim prototype. Asserted, unverified, unknown and disputed distinctions are design lineage; not a qualified Axi0mPr1me runtime. |
| PCO Integrity Suite | 32 Git tree entries | 5 files under _P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_/ | PARTIAL / NOT_DONE | Experimental Python execution-restriction prototype; not proven as a secure sandbox and not approved for untrusted code. |
| COG2 | Source located under tRaXiOm/__P_R_O_J_E_C_T_S__/COG_ITEMS/ | 4 files under _C_O_G_2_/ | PARTIAL / NOT_DONE | Additional source copies exist in PCO and CURN workbench repositories; duplicate resolution remains pending. |
| DRME Workbench | Source located under tRaXiOm/__P_R_O_J_E_C_T_S__/PRECOG_DRME_V1.3/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/ | 7 files under _D_R_M_E__W_O_R_K_B_E_N_C_H_/ | PARTIAL / NOT_DONE | Reconstruction source; full nested-folder migration and history preservation remain incomplete. |
| tRaXiOm | 6,513 Git tree entries | Nested source locations and selected project material | PARTIAL / NOT_DONE | Contains nested ACTION, FILES, project knowledge, COG_ITEMS and PRECOG_DRME sources. Full tree migration is not complete. |
| CURN Workbench | 24,455 Git tree entries | Not migrated | NOT_DONE | Large independent source repository; not an Axi0mPr1me runtime. |
| curn-workbench | 6,044 Git tree entries | Not migrated | NOT_DONE | Additional CURN/workbench source. |
| CURN | 2,137 Git tree entries | Not migrated | NOT_DONE | Separate source lineage. |
| CURN Discovery Archive | 11,758 Git tree entries | Not migrated | NOT_DONE | Historical archive, not canonical runtime. |
| _tRaXiOm | 60 Git tree entries | Not migrated | NOT_DONE | Additional source repository. |
| 0about1 | 40 Git tree entries | Not migrated | NOT_DONE | Additional source repository. |
| _AB0UT_ | 43 Git tree entries | Not migrated | NOT_DONE | Additional source repository. |
| MISC / UNSORTED | 1 entry each | No substantive project tree identified | NOT_DONE / NOT_APPLICABLE | No substantive project tree established. |
| Empty source repositories | Empty trees observed | None | NOT_FOUND_IN_THAT_REPOSITORY | An empty repository does not prove the project is absent from nested source locations. |

The source inventory records 34 imported files from seven project sources and seven representative source/destination content-equality checks. Those seven checks do not prove complete migration. The inventory also records 25 additional repositories requiring tree inspection; their status must remain NOT_REVIEWED until inspected.

**File-type consolidation:** the source tRaXiOm/_F_I_L_E_S_/ tree contains archive, checksum, JSONL and JSON collections. Full migration and duplicate resolution into the destination _F_I_L_E_S_/ buckets remain PARTIAL / NOT_DONE. JSONL belongs in the JSON file-type bucket. Do not claim all files or source histories have been migrated.

**Source authority:** SOURCE_INVENTORY.md and CONSOLIDATION_STATUS.md are inventory/status evidence. Their prior working-branch label consolidation/github-project-collapse-20261221 is a historical document value, not proof that the branch currently exists. The live branch list is authoritative. No external source repository was changed by this Item 043 consolidation.

## 14. Permanent project and work-branch registry

**Registry rule:** one canonical integration branch per managed project. A materially distinct task may use one working branch. Overlapping branches for the same scope must be reconciled into the canonical integration branch before further parallel work. Source branches are retained as read-only historical/audit references after integration; they are not competing active project authorities. Do not delete or force-push them without explicit owner authority.

The current branch inventory is based on the GitHub branch refs and recursive trees inspected on 2026-12-25. Every inspected tree returned truncated=false. The live Git ref remains authoritative for a branch's current HEAD; hashes below identify the observed snapshot used for this consolidation.

| Branch | Purpose / disposition | Observed HEAD | Integration state | Retention |
|---|---|---|---|---|
| main | Default and canonical integration branch | 561ce415d91f062dfeb9498a6379b97a25e28d3b | PR #21 merged; contains the consolidated STEST and Phase 2 histories | Permanent |
| work/prime-stest-suite-v1-20261225 | PRIME-STEST and Items 038–042 | fd714e00351197486b73926b6ef4952f20c0d4ad | PR #20 merged through consolidation ancestry; merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043 | Retain as historical source |
| work/axiomprime/nine-architecture-requirements-investigation-20261225 | Investigation branch created from the STEST head | fd714e00351197486b73926b6ef4952f20c0d4ad | Exact same head as STEST; equivalent duplicate, no unique tree content | Retain as audit reference |
| work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2 | Current Phase 2 v0.2.1 static remediation candidate | 5267694c75195c4d0950580996af941c44b78ace | Integrated as a merge parent; Phase 2 paths carried into consolidation | Retain as historical source |
| work/axiomprime/phase2-canonical-serialization-remediation-20261225 | Earlier Phase 2 source revision | 8b42b16fd8ea340c86367cf5df9d87e7017158c8 | Integrated as a merge parent; r2 contains the later source/header state; earlier branch retained for audit | Retain as superseded audit branch |
| work/prime-stest-merge-record-20261225 | Historical merge-record branch | 5c80edbda3f2aba17c19a15b666d8fe54ceab33c | Identical to main; no unique tree content | Retain as historical reference |
| work/axiomprime/project-consolidation-item-043-20261225 | Consolidation and Item 043 source branch | Final tested head 718c66481c4dc3f90fabc5ed890ebc7302ef5d63 | PR #21 merged to main by merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b | Retain as historical source |

| work/axiomprime/item-043-merge-record-20261225 | Post-merge register/handover receipt branch | Base main commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; live ref authoritative | PR #22 post-merge receipt; final state and merge commit tracked in GitHub PR metadata; CHG-035 declares 21 paths | Retain as audit source |

**Merge ancestry:** merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043 has the STEST, Phase 2 r2 and earlier Phase 2 branch commits as parents. Corrective commit 35fb39517c76a21708fa73dd593d98c0d2d31c8d restored the newer STEST versions of shared files after the Phase 2 tree overlay. Item 043 was added by commit 047b20b02369bad53dddd387fc6e61e497763efb. The consolidation branch is retained as a source/audit reference after PR #21 merged. Main is now the canonical integration branch; its live ref is authoritative.

**Pull request state:** PR #21 is MERGED into main with merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b. PR #20 is also MERGED as an ancestor of the consolidation merge, with merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043. PR #21 final tested head was 718c66481c4dc3f90fabc5ed890ebc7302ef5d63; repository change-control run 51833297045 and PRIME STEST cross-platform run 51833297112 both SUCCESS on that exact head. The 37-path CHG-034 manifest matched the PR diff. Main now contains the consolidated tree. Branch-protection/ruleset enforcement remains NOT_VERIFIED.

**Protection state:** GitHub branch API reported main protected=false. Classic protection/ruleset enforcement could not be verified through the connected API; required-check enforcement remains NOT_VERIFIED.

### 14.1 Permanent branch lifecycle

1. Keep one canonical integration branch per managed project.
2. Create a working branch only for a materially distinct task or campaign; do not create empty investigation branches or duplicate branches for the same scope.
3. Before work, inspect every branch and pull request for overlap, dependencies and prior work.
4. Integrate related branch work into the canonical integration branch; retain source branches as historical/audit references after read-back.
5. Register purpose, base/head, affected items/files, manifest, target and PR here.
6. Use one coherent deliverable per working branch; do not create one branch per trivial edit.
7. Merge to main through one reviewed pull request after the exact head passes applicable checks and the owner authorises the merge.
8. Record the merge commit and verify the target branch. Do not delete or rewrite source branches without explicit authority.

## 15. Durable evidence and manifest registry

| Evidence ID | Run/change | Repository path | External reference | Retention / status |
|---|---|---|---|---|
| CI-STEST-51736476632 | Cross-platform STEST CI | evidence/prime_stest_ci/51736476632/manifest.json and three OS job logs | Actions run 51736476632 | Logs/manifest in Git; ZIP artifacts 30 days |
| CHG-031 | Code-production governance | evidence/change_control/CHG-031-prime-stest-governance.json | PR #20; Item 006 | Historical manifest in Git |
| CHG-032 | Project package model and future-learning lifecycle | evidence/change_control/CHG-032-project-package-and-forward-learning.json | PR #20; Item 006 §2.24 | Historical manifest in Git; project-register proposal superseded by single-register owner decision |
| CHG-033 | Multi-manifest change-control workflow defect and correction | evidence/change_control/CHG-032-project-package-and-forward-learning.json; FND-001 in Item 001 §13.2 | PR #20; Item 006 §2.25 | Regression run 51779048537 SUCCESS |
| ARCH-REQ-043 | Owner-supplied architecture requirements and external AI review package | Item 043 | main (PR #21 merged) | Review package published; external review NOT_SENT; implementation NOT_TESTED |
| CHG-034 | Consolidated branch/document/register change manifest | evidence/change_control/CHG-034-architecture-requirements-consolidation.json | PR #21 MERGED; Item 006 §2.27 | 37 declared paths matched PR #21 diff; final-head CI SUCCESS on 718c66481c4dc3f90fabc5ed890ebc7302ef5d63 |
| CHG-035 | Post-merge register and handover update | evidence/change_control/CHG-035-post-merge-register-update.json | PR #22 post-merge receipt; final state in GitHub PR metadata; Item 006 §2.28 | Records PR #20/#21 merge commits, canonical main branch and final source branch dispositions |
| PHASE2-CHG028 | Phase 2 v0.2.1 static source correction and publication | docs/phase2/; phase2-testonly/; Item 006 Phase 2 addenda | Phase 2 r2 history | Source read-back recorded; tests NOT_RUN; Step B BLOCKED |
| INTEGRATION-043 | Consolidation merge of STEST and Phase 2 branch histories | Git merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043; correction 35fb39517c76a21708fa73dd593d98c0d2d31c8d | PR #21 merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b | Merged to main; source branches retained |

Evidence may be unnumbered under evidence/<project>/<run-id>/; identity is its evidence ID, path, run ID, source commit, byte count and digest in its manifest. Record whether evidence is committed or time-limited externally. Scan logs for credentials/private data. Preserve failed and superseded runs. Hashes identify bytes only.

## 16. Owner decision — one master register and Item 043 allocation

On 2026-12-25 the owner explicitly directed that the next item is 043, that the related branch work be consolidated, and that there be one authoritative register. Item 043 is therefore allocated to 043_ARCHITECTURE_REQUIREMENTS_AND_EXTERNAL_AI_REVIEW_PROMPT.md. The next available number is 044.

The earlier proposed two-level project-register model in §13.1 is NOT_ADOPTED and is superseded by this owner decision. The contents of projects/PRIME-STEST/PROJECT_REGISTER.json have been transferred into Item 001 §§13.1–13.5. The separate JSON project-register file is retired and must not remain as a second active register. Historical change manifests and prior Item 006 statements that refer to that file remain historical records of the earlier state; they are not current instructions.

No project-local dotted item numbering is adopted. All managed file identities use the one global three-digit sequence. Finding IDs such as FND-001 and evidence/change IDs remain typed record identifiers, not competing file-number sequences.

Item 000 remains the append-only project history; Item 006 remains the append-only change-and-why record; Item 008 remains the independent-review submission and owner-decision record. They record different events and do not replace or duplicate the master project/file/branch/evidence register in Item 001.

Item 028 remains RESERVED — NOT CREATED. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED. Neither identity is allocated or changed by this work.
