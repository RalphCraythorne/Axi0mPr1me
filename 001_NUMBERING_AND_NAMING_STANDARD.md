# 001_NUMBERING_AND_NAMING_STANDARD

**Item:** 001  
**Purpose:** Sole authority for main-level identities, branch-local item identities, names, paths and the complete repository register.  
**Effective revision:** 2026-12-22

## 1. Main and branch-local numbering

The main repository has one global sequential three-digit sequence. Each new main-level entry receives one unique number in creation order, whether it is an authoritative document, instruction, standard, record or permanent mini-project branch. Number 000 is reserved for project history; ordinary main-level allocation starts at 001.

A permanent mini-project branch retains the one main-level number assigned to it. Its own managed items use a branch-local dotted sequence: text/reference IDs are NNN.1, NNN.2, NNN.3, and filenames use NNN.01_PURPOSE.EXT, NNN.02_PURPOSE.EXT, and so on. The branch-local 00 item is its own index/register, named NNN.00_PROJECT_REGISTER.json.

Branch-local dotted identities exist only inside their own permanent project branch. They do not consume main-level numbers and must never be allocated in main. A branch's local numbering does not change the main identity or create a second main-level registry. Main-level documents, standards, instructions and records retain their single three-digit identity.

Do not renumber existing identities. Retired and reserved identities remain unavailable unless the owner explicitly approves a recorded reallocation. The main register is the sole authority for main-level identities and permanent project branches; each branch-local NNN.00 register is only an index of that branch's own items.

## 2. Filename format

Main-level files use NNN_PURPOSE_ACRONYM.EXT. For a file tied to a master specification, use NNN_PURPOSE_MSSVn.EXT.

Items inside a permanent mini-project branch use NNN.NN_PURPOSE_ACRONYM.EXT. NNN is the branch's permanent main identity; NN is a two-digit branch-local item number. NNN.00 is reserved for that branch's project register. The displayed text/reference form may be NNN.1, NNN.2, etc.; the zero-padded filename form ensures stable lexical ordering (for example 050.10 sorts after 050.09).

Rules: use uppercase words separated by underscores; one underscore after the complete identity; clear purpose immediately after the identity; acronym/version after the purpose; correct extension. The filename, document title, header and applicable register must agree. Main-level documents and records do not use dotted identities.

Examples:
- 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md
- 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
- 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1
- 050.00_PROJECT_REGISTER.json
- 050.01_ENGINE_CATALOGUE.json
- 050.02_REASONING_ROUTER.py

## 3. Permanent identity
## 3. Permanent identity

A number identifies one managed item. Do not reuse retired numbers by default. An owner may explicitly authorise a structural reallocation. If so, record the former identity and reason in Items 000 and 006, update every reference, preserve former content in Git history or a registered historical file, and update this register in the same change.

The owner explicitly authorised the 2026-12-22 reallocation recorded in Items 000 and 006. This is not standing permission for future reuse.

## 4. Allocation

Before creating a main-level entry:
1. Read this register from the target main branch.
2. Read the actual main tree and enumerate all remote branches and relevant branch trees.
3. Identify the next available main-level number from this register; do not infer it from the highest filename alone.
4. Check retired, external and reserved identities and same-purpose candidates.
5. Record the main-level identity and purpose in this register.
6. If the entry is a permanent mini-project branch, create the branch with the same main-level number and record its canonical branch name here.
7. Update Items 000 and 006 and all affected references.
8. Validate names, paths, branch contents and register entries.
9. Commit to a working branch, push, then read back the remote commit, branch tree and files.

Before creating an item inside a permanent project branch:
1. Read the branch's NNN.00_PROJECT_REGISTER.json.
2. Read the complete branch tree and check its local item sequence and purpose collisions.
3. Allocate the next unused two-digit local item number; do not consume a main-level number.
4. Record the text ID (NNN.NN), canonical filename, original source path/blob where applicable, purpose, status and dependencies in NNN.00.
5. Validate exact file contents, update the local register and read back the remote branch.

Allocation is serial. If the register, source tree, required branch or Git state cannot be read, stop. Never guess. Do not renumber legacy items as part of this prospective scheme.

## 5. Header
## 5. Header

Every managed text/source file uses the header in Item 002. It must distinguish actual local path, actual Git path, intended path, source/origin, parent generator, child files, creation date and version. Use NOT_AVAILABLE or NOT_VERIFIED for unknown facts. Never invent a path or origin.

## 6. Main register — grouped by purpose

The following groups are an organised view of one main-level number sequence. They do not create separate numbering systems or separate registries.

### A. Governance spine

| No. | Identity | Purpose | Status |
|---:|---|---|---|
| 000 | 000_PROJECT_HISTORY.md | Append-only history | ACTIVE |
| 001 | 001_NUMBERING_AND_NAMING_STANDARD.md | Sole register and naming rules | ACTIVE |
| 002 | 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md | Operating authority — how projects and Git work | ACTIVE — NON-NEGOTIABLE |
| 005 | 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md | PRIME architecture authority — what the system must implement | V2.0.0 RATIFIED; V2.1.0 CANDIDATE |
| 006 | 006_CHANGE_AND_WHY_REGISTER.md | Change reasons and dispositions | ACTIVE |
| 007 | 007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS.md | Reviewer instructions | ACTIVE |
| 008 | 008_INDEPENDENT_REVIEW_REGISTER.md | Review submissions and decisions | ACTIVE |
| 009 | 009_SYSTEM_COMPLETION_AND_CAPABILITY_ASSESSMENT.md | Evidence-bounded assessment | ACTIVE |

### B. Specification lineage — historical

| No. | Identity | Status |
|---:|---|---|
| 018 | 018_MASTER_SYSTEM_SPECIFICATION_MSSV0.md | HISTORICAL |
| 019 | 019_MASTER_SYSTEM_SPECIFICATION_PREDECESSOR_MSSV1.md | HISTORICAL |
| 003 | 003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md | HISTORICAL — V1.0.1 |
| 004 | 004_FINDINGS_PROMPTING_MSSV2.md | HISTORICAL RATIONALE |
| 020 | 020_ARCHITECTURE_DRAFT_ORIGINAL.md | HISTORICAL |
| 021 | 021_ARCHITECTURE_DRAFT_CORRECTED.md | HISTORICAL |
| 022 | 022_GIT_CORRECTION_REVIEW_2026_12_20.md | HISTORICAL |
| 023 | 023_INDEPENDENT_REVIEW_S2_MSSV1.md | HISTORICAL |
| 024 | 024_INDEPENDENT_REVIEW_S4_MSSV1.md | HISTORICAL |

### C. Reference, provenance and review packages

| No. | Identity | Status |
|---:|---|---|
| 010 | 010_OTHER_PROJECTS_REVIEW.md | INFORMATIVE |
| 012 | External source image — field-to-engine matrix, held at evidence/item_012/012_MATRIX_IMAGE.png | IN GIT — OWNER OVERRIDE 2026-12-23; current tree read-back verified |
| 013 | 013_SOURCE_IMAGE_PROVENANCE.md | ACTIVE — current status reconciled; image PRESENT in main tree |
| 043 | 043_ARCHITECTURE_REQUIREMENTS_AND_EXTERNAL_AI_REVIEW_PROMPT.md | OWNER-DIRECTED REVIEW PACKAGE; V2.1.0 CANDIDATE ONLY; external review NOT_SENT; implementation NOT_TESTED |

### D. Controllers and component evidence

| No. | Identity | Status |
|---:|---|---|
| 025 | 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 | PRESENT — NOT QUALIFIED |
| 026 | 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md | COMPONENT-LEVEL EVIDENCE ONLY; NOT QUALIFIED |
| 027 | 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md | COMPONENT-LEVEL EVIDENCE ONLY; NOT QUALIFIED |

### E. PRIME-STEST — TEST_ONLY, two tracks

MSSV2-HARNESS:
- 030_PRIME_STEST_SUITE_BOOTSTRAP.ps1
- 031_PRIME_STEST_SUITE_MSSV2.py
- 032_PRIME_STEST_CATALOGUE_MSSV2.json
- 033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py
- 034_PRIME_STEST_SUITE_README_MSSV2.md
- 035_PRIME_STEST_UNIT_TESTS_MSSV2.py
- 036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py
- 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py

V7.0.1-SYNTHETIC:
- 038_PRIME_V7_0_1_TEST_SUITE.py
- 039_PRIME_V7_0_1_TEST_CATALOGUE.json
- 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py
- 041_PRIME_V7_0_1_TEST_SUITE_README.md
- 042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md

All 030–042 identities and filenames remain unchanged. Status remains TEST_ONLY; none is production-qualified.

### F. Retired and reserved identities — never reused without owner direction

| No. | Identity | Status |
|---:|---|---|
| 011 | Former integration package | RETIRED — RESERVED |
| 014 | 014_EXECUTION_AND_GIT_PROCEDURE.md (merged into Item 002) | RETIRED |
| 015 | Former tools container identity | RETIRED |
| 016 | 016_TOOLS_LOCATION_AND_PURPOSE.md (merged into Item 002) | RETIRED |
| 017 | Former history container identity | RETIRED |
| 028 | 028_SESSION_START_AND_STANDING_INSTRUCTIONS.md | RESERVED — NOT CREATED; owner statement 2026-12-23 |
| 029 | Provisional owner-authorised Script 029 identity; canonical filename NOT_RECONCILED | RESERVED — PROVISIONAL; NOT CREATED; retain pending owner disposition |

Fixed 029 register row:
| 029 | Provisional owner-authorised Script 029 identity (canonical filename NOT_RECONCILED) | Item 012 image work; exact purpose NOT_RECONCILED | RESERVED — PROVISIONAL; NOT CREATED; retain pending owner disposition |

### G. Permanent project branch slots

Each row below allocates one main-level project identity. Its canonical branch retains the same number. Files within the branch use branch-local dotted identities and are indexed by that branch's NNN.00 register.

| No. | Project | Canonical branch | Status |
|---:|---|---|---|
| 050 | 10-PRIME | project/10-prime | BRANCH CREATED; 4/4 source blobs read back; source-folder cleanup PR PENDING |
| 051 | 10-PRIME-39 | project/10-prime-39 | BRANCH CREATED; 4/4 source blobs read back; source-folder cleanup PR PENDING |
| 052 | ACTION | project/action | BRANCH CREATED; 5/5 source blobs read back; source-folder cleanup PR PENDING |
| 053 | M2M | project/m2m | BRANCH CREATED; 5/5 source blobs read back; source-folder cleanup PR PENDING |
| 054 | PCO Integrity Suite | project/pco-integrity-suite | BRANCH CREATED; 5/5 source blobs read back; source-folder cleanup PR PENDING |
| 055 | COG2 | project/cog2 | BRANCH CREATED; 4/4 source blobs read back; source-folder cleanup PR PENDING |
| 056 | DRME Workbench | project/drme-workbench | BRANCH CREATED; 7/7 source blobs read back; source-folder cleanup PR PENDING |
| 057–099 | Reserved for later project branches | — | RESERVED |

**Main-level allocation:** numbers 044–049 remain available for ordinary main-level documents, standards, instructions or records. Next available main-level number: **044**. Project slots 050–056 are allocated as shown; 057–099 remain reserved. No existing identity 000–043 has been changed.

**Branch-local filename rule:** branch text IDs use NNN.1, NNN.2, etc.; filenames use NNN.01_PURPOSE.EXT. NNN.00_PROJECT_REGISTER.json is the branch-local item index. These local identifiers never appear as main-level identities and do not consume the main sequence.

## 7. Flat repository

Keep main-level numbered documents and records at repository root so main sorts in numerical order. Each permanent mini-project branch is itself the main-level project identity; its numbered contents are kept flat at that branch root using branch-local NNN.NN filenames. Use nested folders only when a runtime or product architecture requires them and record the reason.

## 8. Register maintenance

Every register change must have a matching Item 000 history entry and Item 006 reason record in the same controlled change.

Branch-aware register check: before every allocation or identity change, inspect the target branch and every remote branch tip and recursive tree. Check branch-specific additions, removals, renames, reserved numbers and same-purpose candidates. A number or filename collision on any live or unresolved branch must be investigated before allocation. Record the branch and commit evidence and the disposition of relevant conflicts in Item 006. Do not treat an old branch's lower next-number value as current authority; the target branch's register governs allocation after branch conflicts are resolved. Never silently merge, cherry-pick, delete or discard branch content.


**End of Sections 1–8 (continued register follows).**


## 9. Allocation record — 2026-12-25

The base-commit records in Items 000 and 013 already refer to an owner-authorised but provisional Script 029 associated with Item 012 image work. No canonical filename for that script was present in Item 001 and no such file was present in the inspected base Git tree. To avoid overwriting or silently reallocating that unresolved identity, 029 is explicitly retained as RESERVED — PROVISIONAL; NOT CREATED. The PRIME STEST package therefore uses 030–037. This record does not create, search for, recover or modify Item 028, Item 012 or Item 013.

The 030–037 files are test-only harness and supporting artefacts. Their presence does not qualify the PRIME runtime. The allocation was checked against the inspected main tree at `ba9c222408260618e626bd505e717427e04a34d3`; the working branch is `work/prime-stest-suite-v1-20261225`.


## 10. Allocation record — 2026-12-25 — PRIME v7.0.1 replacement suite

Numbers 038–041 were allocated serially on the target branch after rechecking the complete tree and all three visible remote branch tips. All three branch tips were at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; the recursive tree was complete. Existing 030–037 files were preserved. The new files are a source-authored replacement suite, not recovered originals. The 039 catalogue contains 14 synthetic cases, not the missing original JSON specifications. Item 028 and provisional Item 029 remain untouched. The next available number is 042.


## 11. Allocation record — 2026-12-25 — PRIME v7.0.1 Termux run evidence

Item 042 is allocated to `042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md`. Before allocation, the complete target-branch tree at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7` was inspected (172 entries; recursive tree not truncated), and all visible remote branches were enumerated with pagination exhausted: `main` at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; `work/prime-stest-merge-record-20261225` at the same commit; and `work/prime-stest-suite-v1-20261225` at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`. All three recursive trees were complete. The merge-record branch is identical to main; the target branch is one commit ahead of main and has no commits behind it. No Item 042 path or same-purpose numbered collision was present in any inspected tree.

Item 042 records the owner-supplied Termux execution report for the 038–041 TEST_ONLY suite. It is an evidence record, not a new test engine or production artefact. The exact raw files remain in the owner's Android package evidence directory; only the result details supplied in conversation are transcribed into Git. Item 028 remains RESERVED — NOT CREATED. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED. Next available number: 043.


## 12. Master control index and register ownership

Item 001 is the single authoritative master register for managed files, projects, branches and evidence. Item 000, Item 006 and Item 008 remain specialised append-only history, change and independent-review records; they are not competing project inventories. No separate main-level project register is maintained. Each permanent project branch may have one NNN.00_PROJECT_REGISTER.json local index for its own branch items; it is subordinate to Item 001 and is not a competing main project registry.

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
| AI discovery entrypoint | AGENTS.md | Non-authoritative pointer to Item 001, Item 002 and the applicable ratified MSSV; not a separate rule source |

## 13. Managed software and project register — sole project register

Item 001 is the only authoritative main register for managed projects, components, tracks, main-level files, findings, run routes, automation backlog, permanent project branches and evidence. A permanent project branch's NNN.00 file is only the index of its branch-local items and must not duplicate or compete with the main register.

| Project ID | Component | Files/path | Status | Canonical branch |
|---|---|---|---|---|
| PRIME-SPEC | PRIME normative system | Item 005; specification-history/ | V2.0.0 ratified; V2.1.0 candidate unratified | main |
| PRIME-STEST | PRIME Semantic Test & Evidence System; one package with two separately scoped tracks | Items 030–042; details in §§13.1–13.5 | TEST_ONLY; hosted Windows/macOS/Linux CI PASS for recorded commits; Item 031 Termux NOT_TESTED; live PRIME adapter NOT_TESTED; production NOT_QUALIFIED | main |
| PRIME-PHASE2-TESTONLY | Phase 2 isolated record/SQLite implementation candidate | phase2-testonly/; docs/phase2/; docs/PHASE2_FOUNDATION_0_2_0_GIT_HANDOVER.md | v0.2.1 static correction candidate; r1/r2 documentation reconciled to Item 005 V2.0.0; 13 open decisions / 9 unavailable inputs; source archive NOT_AVAILABLE; regression tests NOT_RUN; Step B BLOCKED; hash framing not ratified; production NOT_QUALIFIED | main |
| PRIME-ARCH-REQ | Architecture requirements integration and independent review | Item 043; Item 005 V2.1.0 candidate amendments; Items 002, 007 and 009 | OWNER-DIRECTED; external review PREPARED / NOT_SENT; implementation NOT_TESTED; production status unchanged | main |
| GIT-SYNC-CONTROLLER | Two-way Git controller | Item 025 | PRESENT; NOT_QUALIFIED | main |
| PROJECT-050 | 10-PRIME source lineage | 050.00_PROJECT_REGISTER.json and 050.01–050.04 on project/10-prime | Source branch snapshot read back; original main folder retained pending separate cleanup PR | project/10-prime |
| PROJECT-051 | 10-PRIME-39 source lineage | 051.00_PROJECT_REGISTER.json and 051.01–051.04 on project/10-prime-39 | Source branch snapshot read back; original main folder retained pending separate cleanup PR | project/10-prime-39 |
| PROJECT-052 | ACTION source/input collection | 052.00_PROJECT_REGISTER.json and 052.01–052.05 on project/action | Source branch snapshot read back; original main folder retained pending separate cleanup PR | project/action |
| PROJECT-053 | M2M source lineage | 053.00_PROJECT_REGISTER.json and 053.01–053.05 on project/m2m | Source branch snapshot read back; original main folder retained pending separate cleanup PR | project/m2m |
| PROJECT-054 | PCO Integrity Suite source lineage | 054.00_PROJECT_REGISTER.json and 054.01–054.05 on project/pco-integrity-suite | Source branch snapshot read back; original main folder retained pending separate cleanup PR | project/pco-integrity-suite |
| PROJECT-055 | COG2 source lineage | 055.00_PROJECT_REGISTER.json and 055.01–055.04 on project/cog2 | Source branch snapshot read back; original main folder retained pending separate cleanup PR | project/cog2 |
| PROJECT-056 | DRME Workbench reconstruction source | 056.00_PROJECT_REGISTER.json and 056.01–056.07 on project/drme-workbench | Source branch snapshot read back; original main folder retained pending separate cleanup PR | project/drme-workbench |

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

**Superseded numbering history:** the former proposed PRIME-STEST.NNN project-local format was NOT_ADOPTED in the 2026-12-25 decision. On 2026-12-26 the owner authorised a different, branch-scoped model for the seven side-project lineages: one main-level project identity (050–056), with local NNN.NN items inside each corresponding permanent branch. This does not create another main-level sequence or change any existing Item 000–043 identity. The branch-local NNN.00 register is an index subordinate to this main register.

**Branch-work policy:** one canonical integration branch per managed project; a temporary working branch only for a materially distinct task; reviewed PR integration; source branches retained as read-only audit references; no force-push or deletion without owner authority; every branch disposition recorded in §14.

**Evidence references:** CI-STEST-51736476632; CHG-031; CHG-032; CHG-033; FND-001; Phase 2 CHG-028; ARCH-REQ-043; INTEGRATION-043. Their exact source paths and retention states are in §15 and Item 006.

**Future work carried forward:** run Item 031 on Android/Termux and retain the actual raw report; complete the Windows PowerShell bootstrap execution under its explicit controls; obtain an authorised TEST_ONLY PRIME adapter before live-SUT claims; implement automated finding/reference validation only after review; improve consolidated menu/report routing only after owner review. The former PRIME-STEST.NNN format remains NOT_ADOPTED; the later 2026-12-26 NNN.NN model applies only to the seven registered permanent side-project branches.

**Owner authority:** the owner may approve or amend project scope and operating rules. Until then, preserve legacy file identities, do not bulk-renumber and do not claim runtime or production qualification from documentation, source presence or CI for synthetic controls.

### 13.7 Imported source-project and migration register

The seven source folders listed below have been copied to their own permanent project branches. The branch snapshots contain source files, a branch-local NNN.00 register, a README and an AGENTS.md pointer. Each source file was mapped by original Git path and original Git blob SHA; the new branch file reuses that exact blob. The source MIGRATION_STATUS.md files are repository migration metadata, not one of the source project files counted in the original import. Their source paths and blob SHAs are recorded in each branch-local .00 register and their bytes remain in main history until the separate cleanup PR.

| Source lineage | Source files moved to project branch | Main project ID | Canonical branch | Branch tree read-back | Main source folder |
|---|---:|---:|---|---|---|
| 10-PRIME | 4 | 050 | project/10-prime | COMPLETE; 4/4 original source blob SHAs match; tree 7 entries; truncated=false | RETAINED; separate cleanup PR PENDING |
| 10-PRIME-39 | 4 | 051 | project/10-prime-39 | COMPLETE; 4/4 original source blob SHAs match; tree 7 entries; truncated=false | RETAINED; separate cleanup PR PENDING |
| ACTION | 5 | 052 | project/action | COMPLETE; 5/5 original source blob SHAs match; tree 8 entries; truncated=false | RETAINED; separate cleanup PR PENDING |
| M2M | 5 | 053 | project/m2m | COMPLETE; 5/5 original source blob SHAs match; tree 8 entries; truncated=false | RETAINED; separate cleanup PR PENDING |
| PCO Integrity Suite | 5 | 054 | project/pco-integrity-suite | COMPLETE; 5/5 original source blob SHAs match; tree 8 entries; truncated=false | RETAINED; separate cleanup PR PENDING |
| COG2 | 4 | 055 | project/cog2 | COMPLETE; 4/4 original source blob SHAs match; tree 7 entries; truncated=false | RETAINED; separate cleanup PR PENDING |
| DRME Workbench | 7 | 056 | project/drme-workbench | COMPLETE; 7/7 original source blob SHAs match; tree 10 entries; truncated=false | RETAINED; separate cleanup PR PENDING |

The 34 source items retain their original content blobs. New branch-local filenames follow the NNN.01, NNN.02 form. The original source path, blob SHA and size are preserved in each NNN.00_PROJECT_REGISTER.json. The source folders have NOT been removed from main. Each corresponding removal must be a separate commit and its own pull request, and may occur only after that project's branch tree and every numbered source file have been read back and verified.

The seven source lineages remain separate from the canonical PRIME 39-engine system unless separately mapped and approved. Their status and boundaries are:

| Source lineage | Observed source size | Architecture / qualification boundary |
|---|---:|---|
| 10-PRIME | 632 Git tree entries | Ten-primary plus 39-subordinate lineage (49 coordinated components); distinct from the PRIME 39-engine model. |
| 10-PRIME-39 | 259 Git tree entries | 39 canonical firing identities and a 68-class implementation pool; source candidate only. |
| ACTION | 1,090 Git tree entries | Thirty-workstream source/input collection; historical 10-parent/39-child model is not 49 PRIME firing positions. |
| M2M | 35 Git tree entries | Corpus-grounded truth/claim prototype; not a qualified Axi0mPr1me runtime. |
| PCO Integrity Suite | 32 Git tree entries | Experimental execution-restriction prototype; not proven secure sandbox and not approved for untrusted code. |
| COG2 | Source found under tRaXiOm/__P_R_O_J_E_C_T_S__/COG_ITEMS/ | Additional COG2 copies exist in PCO and CURN workbench; duplicate resolution remains pending. |
| DRME Workbench | Source found under tRaXiOm/__P_R_O_J_E_C_T_S__/PRECOG_DRME_V1.3/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/ | V1.3 reconstruction; provenance explicitly states that original source was not recovered and the reconstruction is not byte-identical to it. |

The following external source repositories remain outside this seven-branch migration and are not changed by it: tRaXiOm, CURN Workbench, curn-workbench, CURN, CURN Discovery Archive, _tRaXiOm, 0about1 and _AB0UT_. Their status remains as recorded below and in the historical source inventory. The original project repositories remain separate and unchanged.

| External source lineage | Observed source size | Current disposition |
|---|---:|---|
| tRaXiOm | 6,513 Git tree entries | NOT_MIGRATED; independent source repository |
| CURN Workbench | 24,455 Git tree entries | NOT_MIGRATED |
| curn-workbench | 6,044 Git tree entries | NOT_MIGRATED |
| CURN | 2,137 Git tree entries | NOT_MIGRATED |
| CURN Discovery Archive | 11,758 Git tree entries | NOT_MIGRATED |
| _tRaXiOm | 60 Git tree entries | NOT_MIGRATED |
| 0about1 | 40 Git tree entries | NOT_MIGRATED |
| _AB0UT_ | 43 Git tree entries | NOT_MIGRATED |

Full source-repository migration, duplicate resolution and original external Git-history preservation remain NOT_DONE. The seven project branches are source-lineage snapshots; their presence does not establish integration, runtime qualification or production readiness.

## 14. Permanent project and work-branch registry

**Registry rule:** PRIME itself retains main as its canonical integration branch. Each of the seven separately managed source lineages has one permanent canonical project branch, registered below. A materially distinct task may use a temporary working branch. Do not create overlapping active branches for the same deliverable. Existing work branches remain historical/audit sources unless their registry entry states otherwise. Do not force-push or delete any branch without explicit owner authority.

The current main snapshot was read on 2026-12-26. The live remote ref remains the authority for each branch's current HEAD. All seven permanent project branches below were created from main commit 508d371c808d37c90f77245de287e1f0b7c8fa3d; their trees were read back, were complete (truncated=false), and all 34 source-file blob SHAs match their source blobs.

| Branch | Purpose / disposition | Observed HEAD / base | Integration state | Retention |
|---|---|---|---|---|
| main | Default branch and canonical integration branch for PRIME | Current HEAD 508d371c808d37c90f77245de287e1f0b7c8fa3d | PR #22 merged; current main snapshot | Permanent |
| main (historical snapshot) | Prior canonical-main snapshot | 561ce415d91f062dfeb9498a6379b97a25e28d3 | Superseded by PR #22 merge commit 508d371c808d37c90f77245de287e1f0b7c8fa3d | Retain as Git history |
| project/10-prime | Permanent project branch 050 — 10-PRIME | b03ec609b4404d3931b407d9e85b11be454460ab | Branch tree read-back verified; 4/4 source blobs preserved; main folder removal pending separate PR | Permanent |
| project/10-prime-39 | Permanent project branch 051 — 10-PRIME-39 | 801cba44c894e6916b4eec664423b4adbbf1903f | Branch tree read-back verified; 4/4 source blobs preserved; main folder removal pending separate PR | Permanent |
| project/action | Permanent project branch 052 — ACTION | f2f29e8d7a481af2563e4ff540d4be98c99eaf96 | Branch tree read-back verified; 5/5 source blobs preserved; main folder removal pending separate PR | Permanent |
| project/m2m | Permanent project branch 053 — M2M | aba53e7b1caef79bdd80df6c0c15ececdca266a5 | Branch tree read-back verified; 5/5 source blobs preserved; main folder removal pending separate PR | Permanent |
| project/pco-integrity-suite | Permanent project branch 054 — PCO Integrity Suite | c1d70ad9951d08af9d2152ef5f40b4b4d4bba400 | Branch tree read-back verified; 5/5 source blobs preserved; main folder removal pending separate PR | Permanent |
| project/cog2 | Permanent project branch 055 — COG2 | 1d8abb1b4763f655643b89e9bcf761e99410904c | Branch tree read-back verified; 4/4 source blobs preserved; main folder removal pending separate PR | Permanent |
| project/drme-workbench | Permanent project branch 056 — DRME Workbench | ee1280117fe3a9bc1acb88324f34694dc4fa753e | Branch tree read-back verified; 7/7 source blobs preserved; main folder removal pending separate PR | Permanent |
| work/prime-stest-suite-v1-20261225 | PRIME-STEST and original Items 038–042 source | fd714e00351197486b73926b6ef4952f20c0d4ad | PR #20 merged as an ancestor of PR #21 | Retain as historical source |
| work/axiomprime/nine-architecture-requirements-investigation-20261225 | Architecture investigation from STEST head | fd714e00351197486b73926b6ef4952f20c0d4ad | Same HEAD as STEST branch; equivalent duplicate; no unique tree content | Retain as audit reference |
| work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2 | Phase 2 v0.2.1 static remediation candidate | 5267694c75195c4d0950580996af941c44b78ace | Integrated as a merge parent; tests NOT_RUN and Step B BLOCKED | Retain as historical source |
| work/axiomprime/phase2-canonical-serialization-remediation-20261225 | Earlier Phase 2 source revision | 8b42b16fd8ea340c86367cf5df9d87e7017158c8 | Superseded by r2 and retained as an earlier audit source | Retain as historical source |
| work/prime-stest-merge-record-20261225 | Historical merge-record branch | 5c80edbda3f2aba17c19a15b666d8fe54ceab33c | Identical to the earlier pre-consolidation main snapshot | Retain as historical reference |
| work/axiomprime/project-consolidation-item-043-20261225 | Consolidation and Item 043 source branch | 718c66481c4dc3f90fabc5ed890ebc7302ef5d63 | PR #21 merged to main by merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3 | Retain as historical source |
| work/axiomprime/item-043-merge-record-20261225 | Post-merge register/handover receipt branch | 333cbe449b409265392859ba4a6a6180c63fdfae | PR #22 merged to main by merge commit 508d371c808d37c90f77245de287e1f0b7c8fa3d | Retain as audit source |
| work/axiomprime/044-project-creation-standard-20261226 | Superseded draft from the earlier, incorrect standalone Item 044 interpretation | e9ff03ed1c501252e13073f2e164ace70dd0bd70 | No PR; not authorised for integration; do not merge. It contains an obsolete draft Item 044 and AI pointer. | Retain pending owner disposition; do not delete without authority |
| work/axiomprime/001-register-reorg-20261226 | Current owner-authorised register reorganisation and Item 002 v1.3.0 review branch | Based on main 508d371c808d37c90f77245de287e1f0b7c8fa3d; live ref is authoritative | Current change branch; final head and PR state recorded in GitHub metadata | Retain through review and final disposition |

**Mainline history:** PR #20 merged as an ancestor with merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043. PR #21 merged with merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3. PR #22 merged with merge commit 508d371c808d37c90f77245de287e1f0b7c8fa3d. The main snapshot at 561ce415 is retained as historical Git state, not the current main HEAD.

**Branch-protection state:** the repository API reports main protected=false. Enforcement through rulesets/classic protection remains NOT_VERIFIED; do not claim required CI is a mandatory merge gate.

### 14.1 Permanent branch lifecycle

1. Keep one canonical integration branch for PRIME and one permanent canonical branch for each registered independent side-project lineage.
2. Main-level project numbers identify the permanent project branches. Each project branch retains its main number and uses its own NNN.00 local register and NNN.01, NNN.02, etc. files.
3. The seven canonical project branch names and their ownership are recorded in this section. Do not create a second canonical branch for the same project.
4. Create temporary working branches only for material tasks. A working branch does not allocate another permanent project number.
5. Before creating a working branch, inspect every branch and pull request for overlapping scope, dependencies and prior work under Item 002 §15.1.
6. Each source-lineage folder must remain in main until its new permanent branch tree and every source blob have been read back and verified. Only then may that source folder be removed in its own commit and its own pull request.
7. Register every branch's purpose, base/head, affected items/files, manifest, target, PR and disposition here. The live Git ref remains authoritative for current HEAD.
8. Merge a main cleanup PR only after the exact head passes applicable checks and the owner authorises the merge. Do not directly alter main, force-push or delete retained source branches.


## 15. Durable evidence and manifest registry

| Evidence ID | Run/change | Repository path | External reference | Retention / status |
|---|---|---|---|---|
| CI-STEST-51736476632 | Cross-platform STEST CI | evidence/prime_stest_ci/51736476632/manifest.json and three OS job logs | Actions run 51736476632 | Logs/manifest in Git; ZIP artifacts 30 days |
| CHG-031 | Code-production governance | evidence/change_control/CHG-031-prime-stest-governance.json | PR #20; Item 006 | Historical manifest in Git |
| CHG-032 | Project package model and future-learning lifecycle | evidence/change_control/CHG-032-project-package-and-forward-learning.json | PR #20; Item 006 §2.24 | Historical manifest in Git; project-register proposal superseded by single-register owner decision |
| CHG-033 | Multi-manifest change-control workflow defect and correction | NOT_AVAILABLE — no CHG-033-specific manifest exists in the main tree; the correction is documented in Item 006 §§2.25–2.25.1 and .github/workflows/repository-change-control.yml; FND-001 is in Item 001 §13.2 | PR #20; Item 006 | Regression run 51779048537 SUCCESS; workflow source remains in main |
| CHG-036 | Owner-authorised register reorganisation and project branch snapshots | evidence/change_control/CHG-036-registered-project-lineage-reorganisation.json | work/axiomprime/001-register-reorg-20261226 | Proposal; no main merge; source-folder cleanup PRs pending |
| PROJECT-050 | 10-PRIME branch read-back | project/10-prime; 050.00_PROJECT_REGISTER.json | Commit b03ec609b4404d3931b407d9e85b11be454460ab | Tree 7 entries; truncated=false; 4/4 source blobs match |
| PROJECT-051 | 10-PRIME-39 branch read-back | project/10-prime-39; 051.00_PROJECT_REGISTER.json | Commit 801cba44c894e6916b4eec664423b4adbbf1903f | Tree 7 entries; truncated=false; 4/4 source blobs match |
| PROJECT-052 | ACTION branch read-back | project/action; 052.00_PROJECT_REGISTER.json | Commit f2f29e8d7a481af2563e4ff540d4be98c99eaf96 | Tree 8 entries; truncated=false; 5/5 source blobs match |
| PROJECT-053 | M2M branch read-back | project/m2m; 053.00_PROJECT_REGISTER.json | Commit aba53e7b1caef79bdd80df6c0c15ececdca266a5 | Tree 8 entries; truncated=false; 5/5 source blobs match |
| PROJECT-054 | PCO Integrity Suite branch read-back | project/pco-integrity-suite; 054.00_PROJECT_REGISTER.json | Commit c1d70ad9951d08af9d2152ef5f40b4b4d4bba400 | Tree 8 entries; truncated=false; 5/5 source blobs match |
| PROJECT-055 | COG2 branch read-back | project/cog2; 055.00_PROJECT_REGISTER.json | Commit 1d8abb1b4763f655643b89e9bcf761e99410904c | Tree 7 entries; truncated=false; 4/4 source blobs match |
| PROJECT-056 | DRME Workbench branch read-back | project/drme-workbench; 056.00_PROJECT_REGISTER.json | Commit ee1280117fe3a9bc1acb88324f34694dc4fa753e | Tree 10 entries; truncated=false; 7/7 source blobs match |
| ARCH-REQ-043 | Owner-supplied architecture requirements and external AI review package | Item 043 | main (PR #21 merged) | Review package published; external review NOT_SENT; implementation NOT_TESTED |
| CHG-034 | Consolidated branch/document/register change manifest | evidence/change_control/CHG-034-architecture-requirements-consolidation.json | PR #21 MERGED; Item 006 §2.27 | 37 declared paths matched PR #21 diff; final-head CI SUCCESS on 718c66481c4dc3f90fabc5ed890ebc7302ef5d63 |
| CHG-035 | Post-merge register and handover update | evidence/change_control/CHG-035-post-merge-register-update.json | PR #22 post-merge receipt; final state in GitHub PR metadata; Item 006 §2.28 | Records PR #20/#21 merge commits, canonical main branch and final source branch dispositions |
| PHASE2-CHG028 | Phase 2 v0.2.1 static source correction and publication | docs/phase2/; phase2-testonly/; Item 006 Phase 2 addenda | Phase 2 r2 history | Source read-back recorded; tests NOT_RUN; Step B BLOCKED |
| INTEGRATION-043 | Consolidation merge of STEST and Phase 2 branch histories | Git merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043; correction 35fb39517c76a21708fa73dd593d98c0d2d31c8d | PR #21 merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b | Merged to main; source branches retained |

Evidence may be unnumbered under evidence/<project>/<run-id>/; identity is its evidence ID, path, run ID, source commit, byte count and digest in its manifest. Record whether evidence is committed or time-limited externally. Scan logs for credentials/private data. Preserve failed and superseded runs. Hashes identify bytes only.

## 16. Owner decision — one master register and Item 043 allocation

On 2026-12-25 the owner explicitly directed that the next item is 043, that the related branch work be consolidated, and that there be one authoritative register. Item 043 is therefore allocated to 043_ARCHITECTURE_REQUIREMENTS_AND_EXTERNAL_AI_REVIEW_PROMPT.md. The next available main-level number is 044.

The earlier proposed two-level project-register model in §13.1 is NOT_ADOPTED and is superseded by this owner decision. The contents of projects/PRIME-STEST/PROJECT_REGISTER.json have been transferred into Item 001 §§13.1–13.5. The separate JSON project-register file is retired and must not remain as a second active register. Historical change manifests and prior Item 006 statements that refer to that file remain historical records of the earlier state; they are not current instructions.

**Historical decision (2026-12-25; superseded 2026-12-26):** No project-local dotted item numbering was adopted at that time. The owner decision below supersedes that rule prospectively. Main-level items still use one global three-digit sequence. Permanent project branches 050–056 use branch-local dotted item numbers NNN.NN, with filenames NNN.NN_PURPOSE.EXT and a local NNN.00_PROJECT_REGISTER.json index. Finding IDs such as FND-001 and evidence/change IDs remain typed record identifiers, not competing main-level file numbers.

### 16.1 Owner decision — project branches and branch-local items — 2026-12-26

**OWNER STATEMENT:** The owner authorised this restructure and stated that existing rules may be broken where required for this restructure. This is a one-time statement for this campaign, not blanket permission for future rule changes.

**OWNER DECISION:** Each of the seven side-project lineages receives one permanent canonical branch and one main-level project identity: 050 10-PRIME; 051 10-PRIME-39; 052 ACTION; 053 M2M; 054 PCO Integrity Suite; 055 COG2; 056 DRME Workbench. Each branch's items use its local NNN.NN numbering; filenames use NNN.NN_PURPOSE.EXT and NNN.00 is the branch-local register. These child identities do not consume main-level numbers.

Main remains the sole top-level register and retains ordinary numbers 044–049 for main-level documents, standards, instructions or records. Project slots 057–099 remain RESERVED. Existing identities 000–043, including reserved 028 and provisional 029, are unchanged.

The prior 2026-12-25 NOT_ADOPTED statement is retained above as history but is no longer the current numbering rule. The 34 source files have been copied to their project branches with the original Git blob SHAs preserved. The seven source folders remain in main until each has been read back and removed in its own separate cleanup commit and pull request. No source-folder removal is claimed in this change.

Item 000 remains the append-only project history; Item 006 remains the append-only change-and-why record; Item 008 remains the independent-review submission and owner-decision record. They record different events and do not replace or duplicate the master project/file/branch/evidence register in Item 001.

Item 028 remains RESERVED — NOT CREATED. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED. Neither identity is allocated or changed by this work.
