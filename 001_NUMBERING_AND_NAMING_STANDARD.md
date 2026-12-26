# 001_NUMBERING_AND_NAMING_STANDARD

**Item:** 001  
**Purpose:** Sole authority for permanent file numbers, names, paths and the complete repository register.  
**Effective revision:** 2026-12-26

## 1. One global document sequence

The main repository has one global sequential three-digit document register. Every new permanent main-level document receives exactly the next available number in creation order, regardless of subject. Main-level entries are documents, specifications, registers, standards, plans, records and instructions. No main-level number is a component-branch identity.

**There is one PRIME system and one canonical integration branch: `main`.** Functional areas such as records, ledgers, reasoning, evidence, security, memory, provenance, ARC orchestration, interfaces and qualification are internal packages/modules of that one system. They are not separate permanent project identities or permanent component branches.

Implementation proceeds through the sequential phases defined in Item 005 §23. A phase receives a short-lived branch only when that phase is active and has a non-empty deliverable. The phase branch is named `phase/PP-short-purpose`. Its deliverables use a phase-local sequence `PP.1`, `PP.2`, `PP.3` and so on; for example, Phase 2 files may use `02.1_RECORD_CONTRACT.md`, `02.2_CANONICAL_SERIALIZATION.md` and `02.3_SQLITE_LEDGER.md`. These local phase identities do not consume the main-level document sequence. No permanent component branch or `NNN.00_PROJECT_REGISTER.json` is permitted.

Stable documentation, theory catalogues, source registers, migration plans, architecture records and project-wide instructions belong on `main` under the global three-digit sequence. When a phase deliverable is complete and reviewed, merge it into `main`; do not leave a second permanent implementation tree.

The only branch exceptions are:
- `spec/mssv-next`, a controlled branch for editing an unratified successor to Item 005; it cannot override the owner-ratified Item 005 on `main`.
- `archive/source-corpus`, a read-only source-preservation reference; it is not an implementation branch.
- Short-lived `work/*` branches for a materially distinct reviewable change. They are not permanent projects and must be closed/merged with a recorded disposition.

Existing main-level identities 000–043 remain unchanged. On 2026-12-26 the owner explicitly directed reallocation of the unused component-branch range 044–049: 044 is the Theory register; 045 is the source integration and phase delivery plan; 046 is next available. The former component scaffold files are moved to a registered superseded archive location and retained in Git history. Item 028 remains RESERVED — NOT CREATED. Item 029 remains separately RESERVED — PROVISIONAL; NOT CREATED.

Do not copy folder numbers from ACTION, CURN or another source repository into the Axi0mPr1me main-level document sequence. Do not renumber existing 000–043 items. Never guess a number.

## 2. Filename format

Main-level documents use `NNN_PURPOSE_ACRONYM.EXT`. Documents tied directly to the master specification use `NNN_PURPOSE_MSSVn.EXT`.

Deliverables created on a phase branch use the branch's local identity `PP.n_PURPOSE.EXT`, where `PP` is the two-digit phase number and `n` is the next integer within that phase. Example: `02.1_RECORD_CONTRACT.md`, `02.2_CANONICAL_SERIALIZATION.md`. Each phase branch records its exact deliverable list in the change manifest and phase status; it does not create a second permanent project register.

Use uppercase purpose words separated by underscores, one underscore after the complete identity, a clear purpose immediately after the identity and the correct extension. The file name, title, header and applicable register must agree. Main-level documents never use dotted identities. Phase-local dotted identities never consume or reserve main-level numbers.

Do not use `NNN.00_PROJECT_REGISTER.json` or `NNN.NN` permanent component-branch numbering. That model is superseded by the owner's 2026-12-26 direction.

## 3. Permanent identity

A number identifies one managed main-level document. Do not reuse retired numbers by default. The owner may explicitly authorise a recorded structural reallocation. If so, record the former allocation and reason in Items 000 and 006, update every reference, preserve superseded content in Git history or a registered archive location, and update this register in the same change.

**Owner-authorised reallocation, 2026-12-26:** former proposed component-branch identities 044–049 are withdrawn as branch identities. 044 is allocated to `044_THEORY_AND_FORMAL_FOUNDATIONS_REGISTER.md`; 045 is allocated to `045_SOURCE_INTEGRATION_AND_PHASE_DELIVERY_PLAN.md`; 046 is next available. The six former component scaffold branch refs remain preserved as read-only audit/source references. The root-level 047 scaffold files are moved to `archive/superseded-component-branch-scaffolds/`; they are not active main-level documents or components.

This is a specific owner-directed reallocation, not standing permission for future reuse. Item 028 remains RESERVED — NOT CREATED. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED.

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
| 044 | 044_THEORY_AND_FORMAL_FOUNDATIONS_REGISTER.md | Source catalogue for physical laws, principles, theses, equations, models, mathematical theorems, statistics and information theory; provenance and validation state | INVENTORIED; NOT SCIENTIFICALLY VALIDATED; NOT_IMPORTED |
| 045 | 045_SOURCE_INTEGRATION_AND_PHASE_DELIVERY_PLAN.md | One integrated PRIME codebase; phase branch sequence; source-lineage migration and security gates | ACTIVE PLAN; SOURCE IMPORT BLOCKED PENDING SECURITY REVIEW |
| 046–049 | NOT_ALLOCATED | No permanent component/project identities; capabilities are internal PRIME modules | NOT_ALLOCATED — OWNER DIRECTION 2026-12-26 |
| 047 | AXIOM evidence, trust and security | MODE 0/1; seven-gate promotion; claim-bound receipts; Ed25519; reviewer independence; threat controls and PCO interfaces | ALLOCATED; component branch NOT_CREATED; production trust NOT_PROVED |
| 048 | AXIOM data, memory and provenance | Ledger, append-only storage, function banks, KnowledgeStore, episodes, learning/forgetting, provenance, event/Merkle chains, checkpoints, replay/recovery | ALLOCATED; component branch NOT_CREATED; runtime qualification NOT_PROVED |
| 049 | AXIOM input, reasoning and workbench | Ingestion, conversion, perception/multimodal, reasoning/calibration, planning/action, candidate workbench, CLI/UI/API | ALLOCATED; component branch NOT_CREATED; runtime qualification NOT_PROVED |

**Next available number:** 046. Main-level numbers 000–043 remain unchanged. 044 and 045 are the only new allocations in this change. No permanent component/project branch range exists. Item 028 remains RESERVED — NOT CREATED; Item 029 remains RESERVED — PROVISIONAL; NOT CREATED.

## 7. One integrated application and flat document front matter

Keep the numbered governance, specification and planning documents at the repository root. The codebase is one integrated PRIME application. Functional responsibilities are placed in internal packages/modules and connected through explicit contracts inside that application; do not create a permanent Git branch or a second runtime for each capability.

All stable documents are merged into `main` through the sequential global document register. Only currently active implementation phases use `phase/*` branches. On phase completion, merge the deliverables and required evidence into `main`; then advance to the next phase. Do not create empty future phase branches.

Legacy source repositories and their branch snapshots remain preservation inputs until they have passed the source/security/provenance/licence review in Item 045. Accepted source code is integrated into the one PRIME codebase by phase-controlled PRs. Historical source branches may remain read-only for provenance; they are not separate active projects.

Do not copy ACTION collection-folder numbers into the Axi0mPr1me main-level document sequence.

## 8. Register maintenance

Every register change must have a matching Item 000 history entry and Item 006 reason record in the same controlled change.

Branch-aware register check: before every allocation or identity change, inspect the target branch and every remote branch tip and recursive tree. Check branch-specific additions, removals, renames, reserved numbers and same-purpose candidates. A number or filename collision on any live or unresolved branch must be investigated before allocation. Record the branch and commit evidence and the disposition of relevant conflicts in Item 006. Do not treat an old branch's lower next-number value as current authority; the target branch's register governs allocation after branch conflicts are resolved. Never silently merge, cherry-pick, delete or discard branch content.





## 9. Allocation record — 2026-12-25

The base-commit records in Items 000 and 013 already refer to an owner-authorised but provisional Script 029 associated with Item 012 image work. No canonical filename for that script was present in Item 001 and no such file was present in the inspected base Git tree. To avoid overwriting or silently reallocating that unresolved identity, 029 is explicitly retained as RESERVED — PROVISIONAL; NOT CREATED. The PRIME STEST package therefore uses 030–037. This record does not create, search for, recover or modify Item 028, Item 012 or Item 013.

The 030–037 files are test-only harness and supporting artefacts. Their presence does not qualify the PRIME runtime. The allocation was checked against the inspected main tree at `ba9c222408260618e626bd505e717427e04a34d3`; the working branch is `work/prime-stest-suite-v1-20261225`.


## 10. Allocation record — 2026-12-25 — PRIME v7.0.1 replacement suite

Numbers 038–041 were allocated serially on the target branch after rechecking the complete tree and all three visible remote branch tips. All three branch tips were at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; the recursive tree was complete. Existing 030–037 files were preserved. The new files are a source-authored replacement suite, not recovered originals. The 039 catalogue contains 14 synthetic cases, not the missing original JSON specifications. Item 028 and provisional Item 029 remain untouched. The next available number is 042.


## 11. Allocation record — 2026-12-25 — PRIME v7.0.1 Termux run evidence

Item 042 is allocated to `042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md`. Before allocation, the complete target-branch tree at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7` was inspected (172 entries; recursive tree not truncated), and all visible remote branches were enumerated with pagination exhausted: `main` at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; `work/prime-stest-merge-record-20261225` at the same commit; and `work/prime-stest-suite-v1-20261225` at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`. All three recursive trees were complete. The merge-record branch is identical to main; the target branch is one commit ahead of main and has no commits behind it. No Item 042 path or same-purpose numbered collision was present in any inspected tree.

Item 042 records the owner-supplied Termux execution report for the 038–041 TEST_ONLY suite. It is an evidence record, not a new test engine or production artefact. The exact raw files remain in the owner's Android package evidence directory; only the result details supplied in conversation are transcribed into Git. Item 028 remains RESERVED — NOT CREATED. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED. Next available number: 043.


## 12. Master control index and register ownership

Item 001 is the sole authoritative main-level register for files, permanent component/project identities, project status, branches, findings, run routes and evidence. A permanent component branch may contain one NNN.00_PROJECT_REGISTER.json index of only its NNN.NN items; this is subordinate to Item 001, not a second main register.

Item 002 is the single general operating authority for file creation, code development, execution, testing, evidence, Git and publication. Item 005 is the normative PRIME architecture specification. MSSV successor development takes place on a dedicated specification branch; main retains the last ratified specification until a successor is approved and merged.

| Register / authority | Location | Responsibility |
|---|---|---|
| Main-level identities and permanent branches | Item 001 §§6–16 | Sole main-level allocation and register |
| Branch-local index | NNN.00_PROJECT_REGISTER.json | Local NNN.NN index only |
| General operating instructions | Item 002 | One unified operating/code/Git/evidence rulebook |
| Normative architecture | Item 005 | PRIME requirements and acceptance criteria |
| Specification development | spec/mssv-next | Successor authoring only; not a second operative authority |
| History / changes / reviews | Items 000 / 006 / 007–008 | Specialised append-only records |
| Completion assessment | Item 009 | Evidence-bounded qualification status |
| Durable evidence | Item 001 §15 and declared paths | Provenance, retention and current status |

Do not create a second general instruction manual, duplicate master project register or independent capability inventory.

## 13. Managed software and project register — sole project register

Item 001 is the only authoritative register for managed projects, components, tracks, files, findings, run routes, automation backlog, branches and evidence. All project-level register information previously held in a separate project-register file is consolidated below. Do not create a second project register, project-local numbered item sequence or parallel project inventory.

| Project ID | Component | Files/path | Status | Canonical branch |
|---|---|---|---|---|
| PRIME-SPEC | PRIME normative system | Item 005; specification-history/ | V2.0.0 ratified; V2.1.0 candidate unratified | main |
| PRIME-STEST | PRIME Semantic Test & Evidence System; one package with two separately scoped tracks | Items 030–042; details in §§13.1–13.5 | TEST_ONLY; hosted Windows/macOS/Linux CI PASS for recorded commits; Item 031 Termux NOT_TESTED; live PRIME adapter NOT_TESTED; production NOT_QUALIFIED | main |
| PRIME-PHASE2-TESTONLY | Phase 2 isolated record/SQLite implementation candidate | phase2-testonly/; docs/phase2/; docs/PHASE2_FOUNDATION_0_2_0_GIT_HANDOVER.md | v0.2.1 static correction candidate; r1/r2 documentation reconciled to Item 005 V2.0.0; 13 open decisions / 9 unavailable inputs; source archive NOT_AVAILABLE; regression tests NOT_RUN; Step B BLOCKED; hash framing not ratified; production NOT_QUALIFIED | main |
| PRIME-ARCH-REQ | Architecture requirements integration and independent review | Item 043; Item 005 V2.1.0 candidate amendments; Items 002, 007 and 009 | OWNER-DIRECTED; external review PREPARED / NOT_SENT; implementation NOT_TESTED; production status unchanged | main |
| GIT-SYNC-CONTROLLER | Two-way Git controller | Item 025 | PRESENT; NOT_QUALIFIED | main |
| AXIOM-IMPLEMENTATION | One Axi0mPr1me system implementation, split into component branches 044–049 | Item 005 §§0–23 and appendices; full map in §13.8 | V2.0.0 RATIFIED; integrated implementation and production qualification NOT_PROVED/BLOCKED as specified | main integration; component branches 044–049 |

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
| CURN | 2,137 Git tree entries (historical inventory snapshot) | 79 Theory CSV rows indexed in Item 044; source code/data not migrated | PARTIAL / SECURITY_REVIEW_BLOCKED | CURN remains a source lineage; 289 Gitleaks findings remain untriaged. |
| CURN Discovery Archive | 11,758 Git tree entries | Not migrated | NOT_DONE | Historical archive, not canonical runtime. |
| _tRaXiOm | 60 Git tree entries | Not migrated | NOT_DONE | Additional source repository. |
| 0about1 | 40 Git tree entries | Not migrated | NOT_DONE | Additional source repository. |
| _AB0UT_ | 43 Git tree entries | Not migrated | NOT_DONE | Additional source repository. |
| MISC / UNSORTED | 1 entry each | No substantive project tree identified | NOT_DONE / NOT_APPLICABLE | No substantive project tree established. |
| Empty source repositories | Empty trees observed | None | NOT_FOUND_IN_THAT_REPOSITORY | An empty repository does not prove the project is absent from nested source locations. |

The source inventory records 34 imported files from seven project sources and seven representative source/destination content-equality checks. Those seven checks do not prove complete migration. The inventory also records 25 additional repositories requiring tree inspection; their status must remain NOT_REVIEWED until inspected.

**File-type consolidation:** the source tRaXiOm/_F_I_L_E_S_/ tree contains archive, checksum, JSONL and JSON collections. Full migration and duplicate resolution into the destination _F_I_L_E_S_/ buckets remain PARTIAL / NOT_DONE. JSONL belongs in the JSON file-type bucket. Do not claim all files or source histories have been migrated.

**Source authority:** SOURCE_INVENTORY.md and CONSOLIDATION_STATUS.md are inventory/status evidence. Their prior working-branch label consolidation/github-project-collapse-20261221 is a historical document value, not proof that the branch currently exists. The live branch list is authoritative. No external source repository was changed by this Item 043 consolidation.

**Theory source lineage added 2026-12-26:** CURN main commit `00230b807aa5a0120fa5c522d75b031f7db8ecba` contains five pinned Theory CSVs indexed as Item 044: 79 raw data rows / 78 distinct names before reviewed deduplication. No source rows are imported or scientifically validated. The Gitleaks 289-finding security gate remains blocking.

### 13.8 One integrated PRIME application, internal module map and MSSV coverage

Item 005 V2.0.0 is the owner-ratified architecture authority. The target is one PRIME runtime and one canonical source tree. The module map below describes internal responsibilities within that application; it does not create project identities, permanent branches or separate runtimes.

| Internal package responsibility | PRIME placement | Main purpose and boundaries | Primary MSSV coverage |
|---|---|---|---|
| Record and canonical data model | Internal record/schema package | Ten-field record, strict field types, sentinels, canonical serialization, record/metadata identity | §§2–3 |
| Engine registry and dispatch contracts | Internal engine package | Exactly 39 canonical firing identities/positions; SPINES/SKILLS/ORCS; mapping and support-class boundaries | §§3–5, 17 |
| Domains and formal knowledge | Internal domain/knowledge package | 128 domains, 15 families, formal theory data, source-linked claims and applicability rules | §§6–7, 10–11 |
| Input and perception | Internal intake/perception packages | Lossless source intake, conversion, splitting, text/image/audio/video perception and source reconstruction | §§1, 5–6, 12 |
| Reasoning and calibration | Internal reasoning package | Logic, deduction, induction/abduction, probability, causal/temporal reasoning and uncertainty | §§7, 11 |
| Evidence, trust and security | Internal trust/security package | MODE 0/1 boundaries, claim-bound receipts, seven-gate promotion, Ed25519 trust, reviewer independence and permissions | §§8–9, 13–14, 21–22 |
| Storage, ledger, memory and provenance | Internal persistence package | Append-only storage, record/event ledgers, KnowledgeStore, memory, provenance, event/Merkle chains, checkpoints, replay and recovery | §§2, 11–13, 16 |
| ARC ORC lifecycle | Internal orchestration package | 41 lifecycle slots, exact 39-position dispatch, run/claim aggregation, error/state model, close/seal/recovery | §§1.3, 4, 8–9, 15–16, 21 |
| Planning and action control | Internal planning/action package | Candidate plans, authority checks, preconditions, action gates, observed outcomes and audit linkage | §§7–9, 15, 21 |
| Operator workbench and interfaces | Internal application/interface package | CLI, operator UI, API, task routing, reports, case/workflow tools; not a separate reasoning runtime | §§1, 15, 17 |
| Qualification and adversarial testing | Internal test/qualification package | Requirement-linked test oracles, conformance, regression, adversarial controls and independent release qualification | §§18–20, 23 Phase 9 |

CURN, M2M, AB0UT, 10-PRIME, 10-PRIME-39, ACTION, COG2, DRME and PCO contribute candidate ideas, knowledge, adapters or code. They do not become parallel PRIME runtimes or new canonical engines. Their migration disposition is controlled by Item 045. The final package paths are determined by reviewed implementation design; `src/axiompr1me/` is a proposed consolidation destination, not a claim that the complete runtime already exists there.

**Complete MSSV coverage checklist**

| MSSV area | Internal PRIME package responsibility | Required acceptance evidence / stop condition |
|---|---|---|
| Ten-field record, types, sentinels, canonical serialization, immutability, metadata (§2) | Record + persistence | Strict schemas; canonical round-trip; reject missing/extra/duplicate fields; sequence and immutability tests |
| Exactly 39 canonical firing identities and SPINES/SKILLS/ORCS (§3) | Engine registry | 39-ID registry and source-backed mapping; do not substitute 10+39 lineage or 68 classes |
| Fixed 39-position order, skip/trigger/criticality, slot outcomes (§4) | Engine registry + ARC | 39 unique identities and positions; order and all slot outcomes proven |
| Field-to-engine mapping (§5) | Engine registry | Source-backed mapping; ambiguous/unmapped eligibility UNKNOWN/BLOCKED |
| 128 domains, 15 families and ontology (§6) | Domain/knowledge | Domain definitions and boundary tests; complete applicability decisions; no invented mappings |
| Calculation, logic, measurement, RESULT/OBSERVATION, CAUSE (§7) | Reasoning + domain/knowledge | Typed arithmetic/logic; zero/unobserved distinction; no co-occurrence-as-causality |
| MODE 0/MODE 1 and claim lifecycle (§8) | Trust/security, enforced by ARC | Claim-specific mode; protected-state bypass negatives; no silent promotion |
| Seven-gate promotion and replay prevention (§9) | Trust/security + ARC | Claim-bound signed receipts; gate vectors; replay/expiry/revocation tests |
| Fifteen-family mode-entry policy (§10) | Domain/knowledge + trust/security | Versioned family policy and applicability tests |
| Intelligence, determinism, learning and forgetting (§11) | Reasoning + persistence | Determinism where required; candidate learning separate from verified knowledge |
| Lossless intake, event chains, Merkle, checkpoints, durability (§12) | Intake + persistence | Byte-exact reconstruction, chain/Merkle/checkpoint verification, atomic writes, crash/reopen tests |
| Evidence, provenance and independent reviewer (§13) | Trust/security + persistence | Source/derivation lineage, independence groups, signatures and reviewer verification |
| Security/threat model (§14) | Trust/security + qualification | Threat-control-test map, key lifecycle, privilege and isolation tests |
| ARC ORC 41 lifecycle and dispatch (§15) | ARC | All 41 events; exact 39 dispatch positions; persisted close read-back and aggregation vectors |
| Deterministic event/state/error model (§16) | ARC + persistence | Closed status vocabulary, deterministic transitions, idempotency and recovery tests |
| Canonical engine-to-implementation binding (§17) | Engine registry + qualification | 39 unique ID/position bindings; additional classes classified as support/adapter/extension/retired/unresolved |
| Acceptance, regression and adversarial qualification (§18) | Qualification | Requirement/domain/matrix/engine/lifecycle/evidence/storage/platform/adversarial test coverage |
| Migration, source preservation and implementation evidence (§19) | Source integration + provenance | Source hashes, byte identity, history and disposition for every imported source |
| Versioning, change control and release gate (§20) | Document governance + qualification | Exact MSSV ref/blob, change manifest, reviewed PR and no release on stale evidence |
| Execution preconditions and separation of duties (§21) | ARC + trust/security | Fail-closed pre-run checks; no unsupported dispatch/signing/verification/promotion |
| Production inputs and blockers B-01–B-09 (§22) | All affected packages | Inputs remain NOT_AVAILABLE/BLOCKED until supplied, produced, signed and independently verified |
| Implementation sequence (§23) | Phase branches | Each phase has exit evidence; later phases cannot assume prior phases passed |
| Appendices A–F and candidate amendments | Relevant internal packages | Full traceability retained; unratified V2.1.0 remains a candidate |

**Authoritative build sequence — Item 005 §23**

1. Phase 1 — application skeleton.
2. Phase 2 — record/ledger.
3. Phase 3 — Controlled Artefacts and integrity.
4. Phase 4 — engine contracts/bindings.
5. Phase 5 — ARC ORC lifecycle.
6. Phase 6 — evidence/provenance and seven-gate promotion.
7. Phase 7 — ORCS knowledge operations, domain-aware processing, UI/API and operator reports.
8. Phase 8 — security hardening, backup/restore, deployment and migration.
9. Phase 9 — independent qualification of one exact release candidate.

Only the currently active phase receives a development branch. Do not create all nine branches in advance. Phase 0 mobilisation is project-start control, not an MSSV implementation phase.

**Phase status at 2026-12-26**

| Phase | Status | Evidence and boundary |
|---|---|---|
| 01 — application skeleton | NOT_QUALIFIED | Empty placeholder branch exists at current main. Historical note says 13 tests passed and a wheel installed in an earlier scaffold environment, but a Windows rerun is required. Local update report says P1 NOT_QUALIFIED. No approved Phase 1 completion evidence is present in this review. |
| 02 — record/ledger | PARTIAL / TEST_ONLY | Current `phase2-testonly/` package passed 17/17 tests on Windows Server 2022 and Ubuntu 24.04 in hardened run 51999390697. It demonstrates ten-field record persistence and row-level read-back integrity only. It does not implement the durable ARC event/hash chain required by Item 005 §23.1; hash framing remains unratified. |
| 03–09 | NOT_STARTED | No phase exit evidence is recorded. Create each phase branch only when its prerequisites and a concrete deliverable exist. |

The Phase 2 hosted test run is not production qualification. Item 028 remains RESERVED — NOT CREATED; the local Step B gate remains BLOCKED under Item 002 §14.3. Owner-supplied local `axiom_evidence` bytes remain NOT_IMPORTED / NOT_HASHED / NOT_REVIEWED. The prior local update report marks P1 and Item 025 NOT_QUALIFIED and publication PENDING OWNER CONFIRMATION; those local results are not silently converted into GitHub validation.

**Source-lineage boundaries**

10-PRIME (10 primary + 39 subordinate = 49 positions in that lineage), 10-PRIME-39 (39 canonical firing identities and a 68-class implementation pool), ACTION (30 workstreams), CURN, M2M, AB0UT, COG2, DRME and PCO are different source lineages. Reconcile their useful capabilities into the one PRIME module architecture, but never conflate their counting systems or promote code merely because a source branch exists. Preserve origin, source commit, byte digest, licensing, secret-scan status, tests and acceptance disposition. No source import is allowed while the 289 Gitleaks findings from the 2026-12-26 unified source scan remain untriaged.

**Local evidence boundary**

Owner-supplied Phase 2 evidence paths under `Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e_\axiom_evidence\` are Phase 2 record/ledger evidence. Their bytes have NOT been accessed, imported, hashed or re-executed by this governance change. Preserve originals; do not claim imported or validated.

**Repository security stop**

The owner reports Gitleaks 8.30.1 scanned approximately 1.15 GB from `Z:\_UNIFIED_OUT\UNIFIED_20261226_140423`, returned 289 findings and exit code 1. The report contents have not been inspected in this review. Treat all related source payloads as SECURITY_REVIEW_BLOCKED until each finding is classified, active credentials are rotated/revoked where needed, and the full pushed Git history is scanned.

## 14. Phase-only branch registry and Git state

`main` is the sole canonical integration branch and the sole home for permanent numbered documents. There are no permanent component/project branches. Functional capabilities are internal packages/modules in the one PRIME application. Only the currently active phase receives a development branch.

**Verified main head at change preparation:** `dcff4cea284f018d1bb856d5b3dffdcb5e14b845`. All branches read in the current audit were unprotected. GitHub branch protection/rulesets are not providing a merge barrier.

| Branch/ref | Purpose | Observed head | Current disposition |
|---|---|---|---|
| `main` | Sole canonical integration and numbered document register | `dcff4cea284f018d1bb856d5b3dffdcb5e14b845` | ACTIVE |
| `phase/01-application-skeleton` | Phase 1 deliverables only | Same as main | EMPTY PLACEHOLDER; NOT_QUALIFIED; no phase-local deliverables |
| `phase/02-record-ledger` | Phase 2 record/ledger deliverables only | Same as main after PR #28 merge | ACTIVE PHASE TARGET; PARTIAL / TEST_ONLY; ARC event-chain gap remains |
| `phase/03-controlled-artefacts-integrity` through `phase/09-independent-qualification` | Future phase deliverables | NOT_CREATED | Create only when active and non-empty; do not pre-create |
| `spec/mssv-next` | Successor Item 005 authoring only | `e8d162b2b29a004c86616d4176e54c9268a7d933` | PARKED; cannot override ratified main specification |
| `archive/source-corpus` | Source-preservation baseline | `e8d162b2b29a004c86616d4176e54c9268a7d933` | READ-ONLY REFERENCE |
| `work/axiomprime/044-theory-one-register-phase-only-20261226` | This governance change | Base `dcff4cea284f018d1bb856d5b3dffdcb5e14b845` | SHORT-LIVED REVIEW BRANCH |
| Former `project/*` component branches | Proposed components 044–049 | Existing Git refs preserved | SUPERSEDED SCAFFOLDS; no implementation; no further development |
| Former `project/10-prime`, `project/10-prime-39`, `project/action`, `project/m2m`, `project/pco-integrity-suite`, `project/cog2`, `project/drme-workbench` | Source-lineage snapshots | Existing Git refs preserved | SOURCE/AUDIT REFERENCES; not active PRIME runtimes |
| `integration-20261226` and prior `work/*` refs | Earlier draft restructuring/migration | Existing Git refs preserved | HISTORICAL; associated superseded PRs to be closed after this change is accepted |

The local `Z:\_GITHUB_BRANCHES\` directories are local branch/materialisation folders, not document numbers or independent project roots. Names ending `.INCOMPLETE` or containing run suffixes are incomplete/failed local materialisations unless Git proves otherwise; they are not extra remote branches. Do not delete them as part of this Git change.

**Branch rules**

1. `main` is the only canonical integration branch.
2. Create only the currently active `phase/PP-purpose` branch for an actual phase deliverable.
3. Phase deliverables use local IDs `PP.1`, `PP.2`, etc.; no permanent `NNN.00` project register.
4. Merge a completed phase's reviewed deliverables into main before moving to the next phase.
5. Use `spec/mssv-next` only for successor Item 005 authoring and `archive/source-corpus` only for read-only preservation.
6. Use short-lived `work/*` branches only for material, reviewable changes.
7. Preserve old `project/*` and historical `work/*` refs as audit/source references until a separate owner-approved retention review. Do not keep developing on them.
8. Do not delete source repositories, source branches, local folders or source files under this change. Do not force-push or rewrite history.
9. Every branch transition requires a manifest, exact base/head SHAs, diff inspection, PR and remote read-back. Record every disposition here and in Item 006.

### 14.1 Phase branch lifecycle

1. Keep `main` as the sole canonical integration branch.
2. Start only the next applicable MSSV phase after its prerequisite exit evidence is available.
3. Create a short-lived `phase/PP-purpose` branch from the current approved main head when a non-empty deliverable is ready.
4. Allocate phase-local file identities `PP.1`, `PP.2`, `PP.3` serially within that phase branch; stable governance documents remain globally numbered on main.
5. Each phase deliverable maps Item 005 requirements to an internal PRIME package, implementation file, test ID, actual evidence and owner decision.
6. Merge through a reviewed PR after code, docs, manifests and evidence pass required gates.
7. Record phase exit result in Item 001, Item 006 and Item 009. A phase branch is not evidence of phase completion.
8. Advance to the next phase only after the previous phase's exit criteria are met. Do not create empty future phase branches.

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

## 16. Owner decision — one PRIME system, one document register and phase-only development

On 2026-12-26 the owner directed the following structure, superseding the earlier permanent component-branch model:

1. One PRIME application and one canonical Git integration branch: `main`.
2. One global sequential main-level document register. All stable project documents, Theory, source inventories, architecture, design, migration plans, findings, standards and evidence indexes receive the next three-digit number.
3. Functional areas are internal PRIME modules/packages. They are not permanent project identities, separate active Git branches or parallel runtimes.
4. Development uses only the currently active phase branch, following Item 005 §23. Each phase branch uses local dotted identities `PP.1`, `PP.2`, etc. On phase completion, reviewed work is merged into main.
5. Reallocate former proposed permanent component identities 044–049: 044 = Theory register; 045 = source integration/phase delivery plan; 046 = next available main-level document number. No special component range is reserved.
6. Move the three root-level 047 component scaffold files to `archive/superseded-component-branch-scaffolds/`. Preserve their contents and original branch refs. They are scaffold-only and explicitly report source reconciliation not done, implementation not started and tests not run.
7. Preserve former component branches and source-lineage snapshot branches as historical/source references. Do not develop new systems on them and do not delete them under this change.
8. Theory source material is indexed from `RalphCraythorne/CURN` in Item 044 with exact source commit/blob hashes and row counts. Do not copy the CSV contents into Axi0mPr1me until Gitleaks findings, source provenance and licences have been reviewed.
9. The owner-reported Gitleaks run found 289 findings in the 2026-12-26 unified source bundle. Until each finding is classified and active credentials are rotated/revoked where necessary, related source payloads are SECURITY_REVIEW_BLOCKED. A full Git-history scan remains required.
10. Item 005 V2.0.0 remains the operative owner-ratified specification. `spec/mssv-next` is isolated for successor authoring only. Item 028 remains RESERVED — NOT CREATED; Item 029 remains RESERVED — PROVISIONAL; NOT CREATED.
11. Phase 1 is NOT_QUALIFIED in current Git: `phase/01-application-skeleton` is an empty placeholder at main head. A prior report of 13 tests/wheel installation lacks the required current Windows rerun.
12. Phase 2 is PARTIAL / TEST_ONLY: the current package passed 17/17 hosted tests on Windows and Ubuntu, but lacks the durable ARC event/hash chain and remaining Item 005 §23.1 acceptance. Local owner evidence remains NOT_IMPORTED / NOT_HASHED / NOT_REVIEWED.
13. No runtime source, production data, local Z: file, credential, key or external repository is modified by this governance restructure.

The next main-level identity after 045 is 046 by ordinary sequence only. No permanent component/project branch identity remains allocated.

**End of Item 001.**
