# 001_NUMBERING_AND_NAMING_STANDARD

**Item:** 001  
**Purpose:** Sole authority for permanent file numbers, names, paths and the complete repository register.  
**Effective revision:** 2026-12-22

## 1. One global sequence

The main repository has one global sequential three-digit sequence. Each new main-level entry receives exactly one next available identity in creation order. Main-level entries may be documents, authorities, records, standards, instructions or permanent component/project branches. There are no category-specific ranges.

A permanent component branch retains its main-level NNN identity. Its items use branch-local text IDs NNN.1, NNN.2, etc., filenames NNN.01_PURPOSE.EXT, NNN.02_PURPOSE.EXT, etc., and one subordinate NNN.00_PROJECT_REGISTER.json index. Branch-local identities do not consume main-level numbers and must never be allocated in main.

Existing main-level identities 000–051 remain unchanged. The next allocation is 052. Recheck the live branch trees and register before every subsequent allocation. Do not copy folder numbers from ACTION or another source repository into the Axi0mPr1me main-level sequence.

Item 001 is the sole main-level register. Item 002 is the one general operating/instruction authority. Item 005 is the normative PRIME architecture specification. Component implementation belongs on registered component branches. MSSV successor work belongs on a separate specification-development branch; main retains the last ratified specification until a successor is approved and merged.

Do not renumber existing identities unless the owner explicitly directs a recorded reallocation. Never guess a number.

## 2. Filename format

Main-level files use NNN_PURPOSE_ACRONYM.EXT. Files tied to a master specification use NNN_PURPOSE_MSSVn.EXT.

Items inside a permanent component branch use NNN.NN_PURPOSE_ACRONYM.EXT. NNN is the branch's main-level identity; NN is a two-digit local item number. NNN.00_PROJECT_REGISTER.json is the branch-local index.

Use uppercase purpose words separated by underscores, one underscore after the complete identity, clear purpose immediately after the identity and the correct extension. The file, title, header and applicable register must agree. Main-level documents never use dotted identities.

Examples: 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md; 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md; 044.00_PROJECT_REGISTER.json; 044.01_ENGINE_BINDING_MANIFEST.json.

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
| 044 | AXIOM PRIME runtime core | Ten-field record; 39 canonical identities/positions; field-engine mapping; domains/families; controlled artefact interfaces | BRANCH CREATED; 3 starter documents; implementation NOT_STARTED; tests NOT_RUN; NOT_QUALIFIED |
| 045 | AXIOM ARC ORC orchestrator | Fixed dispatch; 41 lifecycle slots; event/state/error; run aggregation; close/seal/recovery | BRANCH CREATED; 3 starter documents; implementation NOT_STARTED; tests NOT_RUN; NOT_QUALIFIED |
| 046 | AXIOM semantic tester and qualification | PRIME STEST; requirement/test oracles; conformance, regression, adversarial and independent qualification harnesses | BRANCH CREATED; 3 starter documents; test-only workspace; source audit NOT_DONE; tests NOT_RUN; NOT_QUALIFIED |
| 047 | AXIOM evidence, trust and security | MODE 0/1; seven-gate promotion; claim-bound receipts; Ed25519; reviewer independence; threat controls and PCO interfaces | BRANCH CREATED; 3 starter documents; implementation NOT_STARTED; trusted production promotion NOT_PROVED |
| 048 | AXIOM data, memory and provenance | Ledger, append-only storage, function banks, KnowledgeStore, episodes, learning/forgetting, provenance, event/Merkle chains, checkpoints, replay/recovery | BRANCH CREATED; 3 starter documents; Phase 2 candidate TEST_ONLY/PARTIAL; additional implementation NOT_STARTED |
| 049 | AXIOM input, reasoning and workbench | Ingestion, conversion, perception/multimodal, reasoning/calibration, planning/action, candidate workbench, CLI/UI/API | BRANCH CREATED; 3 starter documents; implementation NOT_STARTED; integrated behaviour NOT_PROVED |
| 050 | 050_AXIOMPRIME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN.md | Cross-repository source inventory, candidate classification, component mapping and staged migration plan | MAIN; GOVERNANCE_ONLY; SOURCE INVENTORY PARTIAL; CODE IMPORT NOT_STARTED; TESTS NOT_RUN; NOT_QUALIFIED |
| 051 | 051_PRIME_MENU_ARCHITECTURE_AND_ROUTING_STANDARD.md | Sole PRIME-wide menu architecture, query routing, project-menu boundaries and menu-to-MSSV2 mapping | MAIN; MERGED via PR #32 at 191633dfdaa705c33cd285b2fdadc2d0205986e7; governance standard; router implementation NOT_PROVED |

**Next available number:** 052, following Item 051's normal sequential allocation after 050. No special 050–056 side-project range or 057–099 reserved block exists. Item 028 remains reserved and not created. Item 029 remains a separate provisional owner-authorised identity; it has not been reused or reconstructed. Recheck the register and complete Git tree before every allocation.

## 7. Flat repository

Keep the numbered governance/specification front matter at the repository root. Permanent implementation work is developed on the component branches registered in §§13–14, using each branch's NNN identity and local NNN.NN sequence. Do not copy ACTION collection-folder numbers into the AXIOM main-level number sequence.

## 8. Register maintenance

Every register change must have a matching Item 000 history entry and Item 006 reason record in the same controlled change.

Branch-aware register check: before every allocation or identity change, inspect the target branch and every remote branch tip and recursive tree. Check branch-specific additions, removals, renames, reserved numbers and same-purpose candidates. A number or filename collision on any live or unresolved branch must be investigated before allocation. Record the branch and commit evidence and the disposition of relevant conflicts in Item 006. Do not treat an old branch's lower next-number value as current authority; the target branch's register governs allocation after branch conflicts are resolved. Never silently merge, cherry-pick, delete or discard branch content.





## 9. Allocation record — 2026-12-25

The base-commit records in Items 000 and 013 already refer to an owner-authorised but provisional Script 029 associated with Item 012 image work. No canonical filename for that script was present in Item 001 and no such file was present in the inspected base Git tree. To avoid overwriting or silently reallocating that unresolved identity, 029 is explicitly retained as RESERVED — PROVISIONAL; NOT CREATED. The PRIME STEST package therefore uses 030–037. This record does not create, search for, recover or modify Item 028, Item 012 or Item 013.

The 030–037 files are test-only harness and supporting artefacts. Their presence does not qualify the PRIME runtime. The allocation was checked against the inspected main tree at `ba9c222408260618e626bd505e717427e04a34d3`; the working branch is `work/prime-stest-suite-v1-20261225`.

**2026-12-27 — CHG-041 allocation/branch record:** Item 051 is allocated as the next normal main-level identity after Item 050. The exact filename was absent from all 32 inspected remote branch trees (main plus 31 non-main tips; all recursive trees complete and non-truncated). Working branch: `work/axiomprime/051-prime-menu-standard-20261227`; base main commit: `2b9f9ecdfe31c43b29eac4d4de1c981d4a54f604`. No existing identity was reused. Item 051 is a governance/menu standard, not a runtime component or canonical engine. The next available main-level number is 052. The working branch is subject to review and merge; live branch state takes precedence over this historical base reference.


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
| AUTO-001 | PRIME-wide query router and single main menu; project-specific menus and shared validated handlers | SPECIFIED in Item 051; IMPLEMENTATION NOT_PROVED; Item 031 remains the STEST assessment menu |
| AUTO-002 | Ordered safe checks, adaptive operation gates and consolidated reports | PARTIAL; route architecture is in Item 051; execution/verification coverage NOT_PROVED |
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

### 13.8 AXIOM implementation architecture, phase plan and MSSV coverage

Item 005 is the complete normative architecture baseline. Every requirement must map to a responsible component, implementation contract, tests and evidence. An unmapped requirement is NOT_TRACED and blocks the affected completion claim. This map does not add canonical engines or qualify any implementation.

**Specification authority:** Item 005 V2.0.0 is the last owner-ratified and operative baseline on main. The embedded V2.1.0 amendments -01 through -35 are an owner-directed candidate, NOT RATIFIED. Successor work is isolated on spec/mssv-next, created from main baseline 508d371c808d37c90f77245de287e1f0b7c8fa3d. No successor MSSV commit has been made yet. It cannot override main until reviewed, ratified and merged.

| Main ID | Component branch | Responsibility | MSSV coverage | Starting status |
|---:|---|---|---|---|
| 044 | project/prime-runtime-core | Ten-field record; canonical engine registry; 39 identities/positions; field-engine mapping; 128 domains/15 families and controlled artefact interfaces | §§0–7, 10–11, 17; Appendices A–B; related V2.1 candidate deltas | BRANCH CREATED; 3 starter documents; source reconciliation NOT_STARTED; implementation NOT_STARTED; tests NOT_RUN; NOT_QUALIFIED |
| 045 | project/arc-orchestrator | ARC ORC dispatch; 41-event lifecycle; run/claim aggregation; event/state/error; close, seal and recovery | §§1.3, 4.3–4.5, 8.6, 9.1, 15–16, 21 | BRANCH CREATED; 3 starter documents; implementation NOT_STARTED; tests NOT_RUN; runtime NOT_PROVED |
| 046 | project/semantic-tester | PRIME STEST; requirement oracles; conformance, negative/adversarial tests, regression, benchmark and qualification harnesses | §§18–20, §23 Phase 9, Appendices C–F | BRANCH CREATED; 3 starter documents; test-only workspace; source audit NOT_DONE; tests NOT_RUN |
| 047 | project/evidence-trust-security | MODE authority, seven-gate promotion, claim-bound receipts, Ed25519 trust, reviewer separation, permissions, threat and sandbox policy | §§8–9, 13–14, 21–22, §23 Phase 6 | BRANCH CREATED; 3 starter documents; implementation NOT_STARTED; trusted production promotion NOT_PROVED |
| 048 | project/data-memory-provenance | Ledger, append-only storage, function banks, KnowledgeStore, episodes, memory/learning/forgetting, raw-byte integrity, provenance, event/per-bank chains, Merkle, checkpoints, replay/recovery | §§2, 11–13, 16, 19, §23 Phases 2–3 and applicable Phase 8 | BRANCH CREATED; 3 starter documents; Phase 2 candidate TEST_ONLY/PARTIAL; additional implementation NOT_STARTED |
| 049 | project/input-reasoning-workbench | Intake, conversion, splitting, perception/multimodal, reasoning, probability/calibration, planning/action, candidate workbench, CLI/UI/API | §§1.3, 5–7, 10–11, 17, §23 Phases 1, 4, 7 | BRANCH CREATED; 3 starter documents; implementation NOT_STARTED; integrated behaviour NOT_PROVED |

A branch's NNN.00_PROJECT_REGISTER.json indexes only its own NNN.NN items. It does not duplicate Item 001. Helpers, adapters, services, menus, tests and implementation classes do not become canonical engines merely because they have code or a branch.

**Complete MSSV coverage checklist**
| MSSV area | Destination | Required acceptance evidence / stop condition |
|---|---|---|
| Ten-field record, types, sentinels, canonical serialisation, immutability, metadata (§2) | 044, 048 | Strict schemas/validators; canonical round-trip; reject missing/extra/duplicate keys; sequence/immutability tests |
| Exactly 39 canonical firing identities and SPINES/SKILLS/ORCS (§3) | 044 | 39-ID registry and source-backed mapping; do not substitute 10+39 lineage or 68 classes |
| Fixed 39-position order, skip/trigger/criticality, slot outcomes (§4) | 044, 045 | 39 unique identities and positions; order and all slot outcomes proven |
| Field-to-engine mapping (§5) | 044 | Source-backed mapping; ambiguous/unmapped eligibility UNKNOWN/BLOCKED |
| 128 domains, 15 families, ontology and 128×24 matrix (§6) | 044, 047 | Domain definitions/boundary tests; 3,072 explicit signed production decisions; synthetic fixtures TEST_ONLY |
| Calculation, logic, measurement, RESULT/OBSERVATION, CAUSE (§7) | 044, 049 | Typed arithmetic/logic contracts; zero/unobserved distinction; no co-occurrence-as-causality |
| MODE 0/MODE 1 semantics and claim lifecycle (§8) | 047, enforced by 045 | Claim-specific mode; protected-state bypass negatives; no silent promotion |
| Seven-gate promotion and replay prevention (§9) | 047, 045 | Claim-bound signed receipts; all gate vectors; replay/expiry/revocation tests |
| Fifteen-family mode-entry policy (§10) | 044, 047 | Versioned family policy and complete applicability tests |
| Intelligence, determinism, learning, forgetting (§11) | 044, 048 | Determinism where required; candidate learning separate from verified knowledge; retention/forgetting tests |
| Lossless intake, character integrity, event chains, Merkle, checkpoints, concurrency, durability (§12) | 048, 045 | Byte-exact reconstruction, chain/Merkle/checkpoint verification, atomic writes, crash/reopen/platform tests |
| Evidence, provenance, independent reviewer and claim matching (§13) | 047, 048 | Source/derivation lineage, independence groups, signatures and reviewer verification |
| Security/threat model (§14) | 047, 046 | Threat-control-test map, key lifecycle, privilege and isolation tests |
| ARC ORC 41 lifecycle, dispatch, aggregation, close/seal/recovery (§15) | 045 | All 41 events, exact 39 dispatch positions, persisted close readback and aggregation vectors |
| Deterministic event/state/error model (§16) | 045, 048 | Closed status vocabulary, deterministic transitions, idempotency, recovery tests |
| Canonical engine-to-implementation binding/support class boundaries (§17) | 044, 046 | 39 unique ID/position bindings; all additional classes classified as adapter/support/extension/retired/unresolved |
| Acceptance, regression and adversarial qualification (§18) | 046 | Requirement, domain, matrix, engine, lifecycle, evidence, storage, platform, adversarial and independent test coverage |
| Migration, source preservation and implementation evidence (§19) | 048, archive branch | Roots/exclusions, source hashes, byte identity, history and disposition of all sources |
| Versioning, change control, release gate (§20) | 001, 002, 046 | Exact MSSV ref/blob, change manifest, reviewed PR and no release on stale evidence |
| Execution preconditions/separation of duties (§21) | 045, 047, Item 002 | Fail-closed pre-run checks; no unsupported dispatch/signing/verification/promotion |
| Production inputs and blockers B-01–B-09 (§22) | 044–048 | Inputs remain NOT_AVAILABLE/BLOCKED until supplied, produced, signed and independently verified |
| Implementation sequence (§23) | Phase branches | Each phase has exit evidence; later phases cannot assume prior phases passed |
| Appendices A–F and V2.1.0 candidate amendments -01 through -35 | All applicable branches; test evidence in 046; history in archive | Appendix/candidate traceability retained; candidate remains unratified |

**Authoritative MSSV build sequence — Item 005 §23:**
1. Phase 1 — application skeleton.
2. Phase 2 — record/ledger.
3. Phase 3 — Controlled Artefacts and integrity.
4. Phase 4 — engine contracts/bindings.
5. Phase 5 — ARC ORC lifecycle.
6. Phase 6 — evidence/provenance and seven-gate promotion.
7. Phase 7 — ORCS knowledge operations, domain-aware processing, UI/API and operator reports.
8. Phase 8 — security hardening, backup/restore, deployment and migration.
9. Phase 9 — independent qualification of one exact release candidate.

The older programme's mobilisation, ingestion/preservation, forensic-audit and research steps are historical programme planning, not replacements for MSSV Phases 1–9. Phase 0 mobilisation is project-start control, not an MSSV implementation phase. Phase branches are short-lived and created only when active with a real deliverable; do not create nine empty branches.

**Phase 2 local evidence disposition:** the owner supplied paths under Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e_\axiom_evidence\ covering cross-process init results, stress scripts, process-round records, baseline/concurrent-writer outputs, pytest/logger diagnostics, patches/diffs and patched/pristine source snapshots. This is Phase 2 record/ledger evidence, not generic evidence. Its bytes have NOT been accessed, imported, hashed or re-executed by this review. Preserve originals; do not claim imported or validated. Existing phase2-testonly/ and docs/phase2/ remain the current Git record; Phase 2 v0.2.1 tests remain NOT_RUN and Step B remains BLOCKED.

**Source-lineage map:** 10-PRIME and 10-PRIME-39 remain distinct. The historical 10-primary + 39-subordinate model, 39 current canonical PRIME positions and 68 implementation classes must be reconciled, not conflated. ACTION is a 30-workstream collection, not an AXIOM numbering scheme: Folder 01 maps to authority/mode; Folder 04 to engine registry; Folders 06/09 to orchestration/logging; Folder 08/13 to testing/reasoning; Folders 14–24 distribute across runtime, data, reasoning, evidence, security and workbench; Folder 25 is archive/source discovery. Confirmed ACTION Folder 22 sources include 0reconstruct1.py, 0selfheal1.py and curn_universal_importer.py; these remain recovery candidates until inspected and tested. ACTION EXPERIMENT contains TPR-001 and global branch-reading research; candidate only. CURN, M2M, DRME, KLETOS, COG2 and PCO remain source lineages, not automatic canonical engines. No repository named exactly Awesome Pi was identified in the connected owner repository inventory.

**Archive branch:** archive/source-corpus is created from the main baseline as a preservation anchor for source inventories, archive manifests, source provenance and superseded source versions. The archive inventory is still incomplete; do not describe the branch as a fully verified archive yet. It has no new main-level component identity. No external repository or existing source branch is to be deleted or cleaned up by this decision.



### 13.9 Item 050 — cross-repository source integration and migration register

Item 050 is the normal sequential main-level document `050_AXIOMPR1ME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN.md`. It is a governance and source-inventory document, not a permanent runtime component, canonical engine identity or additional ARC position.

The recorded census covers 13 substantive source repositories and 100 visible branch refs. The 13 selected default/main trees were read to completion and reported `truncated=false`; all 100 branch refs were enumerated. Branch-specific review of all 100 heads was not exhaustive. Item 050 records the observed refs/heads, selected source files and blob anchors, nested collections, candidate dispositions and migration limitations.

The source set includes tRaXiOm and its embedded 30-workstream ACTION collection, the separate ACTION repository, 10-PRIME, 10-PRIME-39, CURN, M2M, DRME/Precog, GPRE, COG2/COG_ITEMS, PCO, semantic-reasoner sources, opinion/reflection workflow and operator menus. The embedded tRaXiOm ACTION tree and standalone ACTION repository are different inventories. Axi0mPr1me's own imported folders are partial source records, not complete source migrations.

Candidate implementation routes to existing components 044–049. The canonical 39 engines/positions, 10 record fields, 41 ARC lifecycle events, 128 domains and 15 families remain unchanged. PRIME39's 68 implementation classes are a classification pool, not extra canonical engines.

No source runtime was imported or run by Item 050. No installer or model was executed; source-runtime tests were NOT_RUN; independent review was NOT_SENT; production qualification is NOT_PROVED. Source branches and repositories remain preserved. See Item 050 for the pinned source inventory, exact candidates and detailed limitations.

### 13.10 Item 051 — PRIME menu architecture and routing standard

Item 051 is the sole main-level menu architecture authority. It defines the PRIME-wide router, top-level menu destinations, query-routing contract, project-menu boundaries, menu-operation definition, adaptive gates, menu-to-MSSV2 assessment mapping, verification, evidence and reporting. It does not replace Item 002 operating controls, Item 005 normative MSSV2 requirements, Item 031's specialised STEST assessment interface or project-specific technical specifications. Menu implementation belongs on the relevant component branch, principally component 049 for the PRIME operator workbench. The current router and project-menu implementation status remains NOT_PROVED.

## 14. Permanent project and work-branch registry

Main is the canonical Axi0mPr1me integration branch. Component branches 044–049 are the permanent functional workstreams of the Axi0mPr1me system. Specification, phase-delivery and archive branches have distinct purposes and are not interchangeable. Do not create empty branches: a branch must have a scoped, non-empty deliverable and its own README/local index where applicable.

Main HEAD observed at the start of the 2026-12-27 reconciliation: 314efc1220c2dda1dd6bd011b1415c181263177b. Live remote refs determine current branch heads; the component branch heads below were independently read back on 2026-12-27.

| Main ID | Branch | Purpose | Observed HEAD / base | State |
|---:|---|---|---|---|
| — | main | Canonical integration; retains ratified Item 005 V2.0.0 | 2b9f9ecdfe31c43b29eac4d4de1c981d4a54f604 | CURRENT; live head read-back verified 2026-12-27 |
| — | spec/mssv-next | Sole MSSV successor-authoring branch; amend Item 005 only, not a duplicate document | 508d371c808d37c90f77245de287e1f0b7c8fa3d | CREATED from ratified main baseline; no successor edit committed yet |
| 044 | project/prime-runtime-core | Record contract, 39 canonical identities/positions, bindings, fields/domains and artefact interfaces | d9c5b4607749761f9a97b6816421f552c2b4288e | CREATED; 3 starter files; implementation NOT_STARTED; tests NOT_RUN |
| 045 | project/arc-orchestrator | ARC ORC dispatch, 41-event lifecycle, aggregation, state/error, close/seal/recovery | 7c65c8a37b7805d88f3a84bb7225d269fabeb736 | CREATED; 3 starter files; implementation NOT_STARTED; tests NOT_RUN |
| 046 | project/semantic-tester | STEST, conformance, test oracles, regression, benchmark and qualification | c144948b94992fe1237c3314ac428d944131b957 | CREATED; 3 starter files; test-only; tests NOT_RUN |
| 047 | project/evidence-trust-security | MODE, seven gates, receipts, cryptographic trust, reviewer independence, security/PCO | 8dea04ba11635ae0bc4dd11ca256ac3bb9460f17 | CREATED; 3 starter files; production trust NOT_PROVED |
| 048 | project/data-memory-provenance | Ledger, memory/knowledge, provenance, lossless conversion, events/Merkle, checkpoints, replay/recovery | 7fbdedf6afaf40c2e74b2b68cddab1fd9c7daa7e | CREATED; 3 starter files; Phase 2 candidate TEST_ONLY/PARTIAL |
| 049 | project/input-reasoning-workbench | Input/perception, reasoning, calibration, planning/action, candidate workbench, CLI/UI/API | 96261364faaffd8606ca4801f7ece0012c299d42 | CREATED; 3 starter files; implementation NOT_STARTED; tests NOT_RUN |
| — | phase/01-application-skeleton | Phase 1 application skeleton delivery, component 049 | PR #31 head c0db4d72a3d7916b6e5d93666fd826a1acfe3421 | MERGED into main via 023b466fcc62334ba76d40814bdcfae43c89065f; repository change-control PASS; four targeted guard checks PASS; full updated pytest suite NOT_RUN; Phase 1 NOT_QUALIFIED |
| — | phase/03 through phase/09-independent-qualification | Short-lived sequential phase-delivery branches following Item 005 §23; create only when active and non-empty | From current approved integration point | DESIGNATED; NOT_CREATED |
| — | phase/02-record-ledger | Active sequential Phase 2 delivery: record/ledger code, schema, tests and owner-supplied ledger evidence | afebfb27fe6141ac3e648b19956e7d66c46c2f95 | ACTIVE; hardened workflow run 51999390697 PASS: 17/17 on Windows and Ubuntu; immutable Actions pins; checkout credentials disabled; event-chain work and local evidence remain outstanding |
| — | archive/source-corpus | Preservation baseline for source corpus, manifests, provenance, superseded specs and imported evidence | 508d371c808d37c90f77245de287e1f0b7c8fa3d | CREATED as baseline snapshot; archive inventory still INCOMPLETE |
| — | project/10-prime | Preserved separate 10-PRIME source snapshot; no AXIOM main identity | b03ec609b4404d3931b407d9e85b11be454460ab | 4/4 source blobs read back; original source folder still on main |
| — | project/10-prime-39 | Preserved 10-PRIME-39 snapshot; 39 identities/68 classes remain distinct | 801cba44c894e6916b4eec664423b4adbbf1903f | 4/4 source blobs read back; original source folder still on main |
| — | project/action | Preserved ACTION 30-workstream collection snapshot | f2f29e8d7a481af2563e4ff540d4be98c99eaf96 | 5/5 source blobs read back; source folder still on main |
| — | project/m2m | Preserved M2M source snapshot | aba53e7b1caef79bdd80df6c0c15ececdca266a5 | 5/5 source blobs read back |
| — | project/pco-integrity-suite | Preserved PCO source snapshot | c1d70ad9951d08af9d2152ef5f40b4b4d4bba400 | 5/5 source blobs read back |
| — | project/cog2 | Preserved COG2 source snapshot | 1d8abb1b4763f655643b89e9bcf761e99410904c | 4/4 source blobs read back |
| — | project/drme-workbench | Preserved DRME Workbench source snapshot | ee1280117fe3a9bc1acb88324f34694dc4fa753e | 7/7 source blobs read back |
| — | work/axiomprime/nine-architecture-requirements-investigation-20261225 | Historical architecture investigation; same head as STEST source branch | fd714e00351197486b73926b6ef4952f20c0d4ad | Duplicate head; retained for audit |
| — | work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2 | Phase 2 v0.2.1 static remediation candidate | 5267694c75195c4d0950580996af941c44b78ace | Source preserved; tests NOT_RUN; Step B BLOCKED |
| — | work/axiomprime/phase2-canonical-serialization-remediation-20261225 | Earlier Phase 2 candidate | 8b42b16fd8ea340c86367cf5df9d87e7017158c8 | Superseded by r2; preserved |
| — | work/prime-stest-merge-record-20261225 | Historical STEST merge-record branch | 5c80edbda3f2aba17c19a15b666d8fe54ceab33c | Retained for audit |
| — | work/prime-stest-suite-v1-20261225 | PRIME-STEST source branch | fd714e00351197486b73926b6ef4952f20c0d4ad | PR #20 merged as ancestor of PR #21 |
| — | work/axiomprime/project-consolidation-item-043-20261225 | Consolidation and Item 043 source branch | 718c66481c4dc3f90fabc5ed890ebc7302ef5d63 | PR #21 merged via 561ce415d91f062dfeb9498a6379b97a25e28d3 |
| — | work/axiomprime/item-043-merge-record-20261225 | Post-merge register/handover branch | 333cbe449b409265392859ba4a6a6180c63fdfae | PR #22 merged via 508d371c808d37c90f77245de287e1f0b7c8fa3d |
| — | work/axiomprime/001-register-reorg-20261226 | Superseded incorrect assistant draft assigning 050–056 to unrelated source lineages | 61df77b3cedc8047d70ff8c0d995021e1cd3426f | Do not merge; retain as audit |
| — | work/axiomprime/044-project-creation-standard-20261226 | Superseded standalone Item 044 interpretation | e9ff03ed1c501252e13073f2e164ace70dd0bd70 | No PR; do not merge; retain as audit |
| — | work/axiomprime/architecture-restructure-20261226 | Historical source of CHG-036 component architecture and branch starter set | 64d5ddfb986dbe5869c3d98da0e5d930b638d9e4 | PR #23 closed without merge; useful architecture reconciled separately; branch retained for audit |
| — | work/axiomprime/051-prime-menu-standard-20261227 | Item 051 PRIME menu architecture and routing standard; documentation consolidation | PR #32 MERGED 2026-12-27 via 191633dfdaa705c33cd285b2fdadc2d0205986e7; branch retained as historical merge ref | documentation-only; runtime tests NOT_RUN |

No reserved 050–056 project range is created. The earlier seven project/* source snapshots remain separate and unchanged; their earlier labels do not become Axi0mPr1me main-level project identities. The next identity after 051 is 052 by normal sequence.

Only Item 005 is changed on spec/mssv-next. V2.0.0 remains operative on main until a successor is owner-ratified and merged. V2.1.0 cannot qualify implementation while unratified.

Phase names and order follow Item 005 §23. Create only the currently active phase branch when it has a non-empty deliverable. Phase 2's owner-supplied local evidence remains NOT_IMPORTED/NOT_HASHED pending access.

Do not clean up source folders, delete branches, force-push or rewrite history without explicit owner authority.

### 14.1 Permanent branch lifecycle

1. Keep main as canonical integration and one permanent component branch for each registered identity 044–049.
2. Each component branch uses its NNN main identity, NNN.NN local files and one subordinate NNN.00_PROJECT_REGISTER.json.
3. Use spec/mssv-next for Item 005 successor work only; never let a candidate override the ratified main baseline.
4. Use sequential, short-lived phase/* delivery branches only when active and non-empty.
5. Maintain archive/source-corpus as read-only source preservation.
6. Inspect refs, trees, commits, pull requests and overlapping work before creating any branch.
7. Register branch purpose, base/head, files, manifest, PR and disposition here.
8. Merge only through reviewed PR after exact-head checks and required owner approval.
9. Do not delete source folders/branches or rewrite history without explicit owner authority.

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

## 16. Owner decision — one master register, AXIOM component branches and MSSV authority

On 2026-12-26 the owner directed a coherent Axi0mPr1me component and phase architecture based on the complete applicable MSSV.

1. Existing main-level identities 000–043 remain unchanged. Item 028 is RESERVED — NOT CREATED. Item 029 is RESERVED — PROVISIONAL; NOT CREATED.
2. The main-level sequence is one global ascending three-digit sequence. Identities 044–049 are allocated in order to the six Axi0mPr1me component branches registered in §§6, 13.8 and 14. There is no category-specific block.
3. Branch-local NNN.NN item identities and one NNN.00_PROJECT_REGISTER.json local index apply only inside those permanent component branches. The local index is subordinate to Item 001.
4. Item 002 remains the single general operating/instruction authority. Item 005 remains the normative architecture. Do not create another general instruction manual or duplicate MSSV.
5. MSSV successor work is designated for spec/mssv-next. Item 005 V2.0.0 remains the operative owner-ratified baseline on main; V2.1.0 remains unratified.
6. Build in Item 005 §23 Phases 1–9. Phase branches are short-lived and sequential; create each only when prerequisites are ready and there is a scoped, non-empty deliverable.
7. archive/source-corpus is designated as a read-only preservation branch when a verified archive package is ready.
8. Preserve the seven earlier project/* source snapshot branches for 10-PRIME, 10-PRIME-39, ACTION, M2M, PCO, COG2 and DRME. Their prior 050–056 labels were an incorrect assistant allocation and are not Axi0mPr1me main-level identities. Do not delete, merge or clean up those branches or source folders in this change.
9. The owner-supplied axiom_evidence collection is classified as Phase 2 record/ledger evidence, not generic evidence. Its bytes remain NOT_IMPORTED/NOT_HASHED until accessible for inspection.
10. No source runtime code, Item 005 architecture content, local Z: files, external repositories or production environment is modified by this governance restructure.

This supersedes only the conflicting 2026-12-26 assistant draft allocation of 050–056 and its proposed special ranges. It does not delete the branches or change their contents. The wrong working branch and wrong standalone Item 044 draft remain retained as audit evidence and are not approved for merge.

The next main-level identity after 049 is 050 by ordinary sequence only; no special project range is reserved.

**End of Item 001.**


## 17. Allocation record — 2026-12-27 — Item 050

Item 050 was allocated as the next normal main-level identity after 049. The canonical file is `050_AXIOMPRIME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN.md`. It is a governance and source-inventory document, not a permanent component branch or canonical engine. The document records a partial census of 13 source repositories and 100 visible branch refs, selected source review, candidate routing to existing components 044–049, and the staged migration controls. No source code was imported or run. Runtime tests, migration tests, independent review and production qualification remain NOT_DONE / NOT_PROVED as stated in Item 050. The next available main-level identity is 051. No special number range is reserved.


## 17.1 Component branch read-back — 2026-12-27

The six component refs 044–049 were read from GitHub. Each branch has a complete, non-truncated recursive tree and exactly three branch-local files: its `NNN.00_PROJECT_REGISTER.json`, `NNN.01_README.md` and `NNN.02_STATUS_AND_NEXT_ACTION.md`. Exact heads are recorded in §14. This supersedes the earlier `ALLOCATED; NOT_CREATED` status text for those six refs. The three files are starter/governance documents only: no source/runtime implementation was imported or tested, and no component is qualified. PR #23's mainline governance and source mappings have been reconciled; its stale earlier next-number state was not copied over Item 050.


**2026-12-27 — CHG-039 register-maintenance note:** this publication-reconciliation change appends the CHG-020-A and CHG-021-A records without changing main-level allocations. The exact working branch is `work/axiomprime/020-021-publication-reconciliation-20261226`; its reconciled base is `d40bf78c33ef9cee3f3202dee0749bb42f3f389f`. Item 050 already exists on main, so the next available main-level number is 051.


## 17.3 Phase 1 delivery branch — 2026-12-27

`phase/01-application-skeleton` delivered the Phase 1 application skeleton for component 049 and was merged into `main` by PR #31, merge commit `023b466fcc62334ba76d40814bdcfae43c89065f`. The final reviewed PR head was `c0db4d72a3d7916b6e5d93666fd826a1acfe3421`; the reconciled base was `b863035daeeca75bc87d10b401f6cd5fb0b8572d`. CHG-040 is the active change manifest. The earlier CHG-038 Phase 1 manifest is retained only as a superseded audit record; CHG-038 is already assigned to Item 050 and CHG-039 to publication reconciliation. The pre-hardening local pytest run (40/40) is historical evidence; the profile-guard hardening has four targeted checks PASS, while the complete updated suite remains NOT_RUN. Phase 1 exit gate NOT_QUALIFIED.


**PR #31 post-reconciliation receipt — 2026-12-27:** the Phase 1 branch was reconciled onto current main `b863035daeeca75bc87d10b401f6cd5fb0b8572d`. Pre-receipt branch head: `b315c80cac17fe050fdabeb4a36e80724817cb74`. The active manifest is CHG-040; PR #31 now targets the current main base. Repository change-control run `52116812778` on final PR head `c0db4d72a3d7916b6e5d93666fd826a1acfe3421` completed SUCCESS.


**PR #31 merge receipt — 2026-12-27:** PR #31 merged to main. Merge commit: `023b466fcc62334ba76d40814bdcfae43c89065f`. Repository change-control run `52116812778` completed SUCCESS for the exact 18-path PR diff. The full updated pytest suite remains NOT_RUN; Phase 1 remains NOT_QUALIFIED and production NOT_AUTHORISED.


## 18. Workflow concurrency maintenance — 2026-12-27

CHG-042 records the dedicated working branch `work/axiomprime/042-workflow-concurrency-20261227`, based on main commit `191633dfdaa705c33cd285b2fdadc2d0205986e7`. The change adds workflow-level concurrency to `.github/workflows/repository-change-control.yml`, grouping by workflow name and Git ref and cancelling an older in-progress run when a newer run enters the same group. This is a workflow-maintenance branch, not a main-level numbered document or component-branch identity. The global main-level next number remains 052. The branch and PR disposition are to be reconciled after final-head validation.


## 19. Post-merge and audit reconciliation — 2026-12-27

PR #32 merged Item 051 into main via `191633dfdaa705c33cd285b2fdadc2d0205986e7`. PR #33 merged workflow concurrency via `a37065e75a3ee146248be4021495d88af8c4a8fb`. The earlier PR #32 OPEN / NOT MERGED and Item 051 WORKING BRANCH statements above are historical states and are superseded by the current register and this receipt. PR #29 was closed without merging; its proposed one-register/phase-only model was not adopted. Its branch `work/axiomprime/044-theory-one-register-phase-only-20261226` remains preserved as an audit ref and is not an approved integration candidate. The six permanent component branches 044–049 exist, each with three starter/governance files only; no runtime implementation or qualification is implied.

The GitHub branches endpoint reported `main.protected=false` at the audit point. The branch-protection API returned 403 to the connected integration, so required-check/ruleset configuration could not be inspected or changed. Treat enforcement as UNCONFIGURED / NOT_VERIFIED until an administrator applies and verifies it. The main branch is not to be labelled protected based only on passing CI.

- | — | work/axiomprime/043-audit-register-reconciliation-20261227 | CHG-043 register and historical-status reconciliation | a37065e75a3ee146248be4021495d88af8c4a8fb | Working PR branch; documentation-only; final-head change-control validation pending |


- | — | work/axiomprime/044-folder-removal-governance-record-20261227 | CHG-044 retrospective folder-removal governance record; no new numbered main-level document | 193ac4b5f0c74d31cc0027120cc04d859213cb51 | Follow-up governance-only PR; records merged PR #36 and the original missing-manifest check failure; no source/runtime change |


- | — | work/axiomprime/051-acc-menu-consolidation-20261227 | CHG-045 ACC control-plane and menu specification amendment to existing Item 051 | d2e1a8eec28e50d6cb8eae6b4d3d1e583f22609a | Documentation-only proposal branch; no new main-level document number; runtime implementation and qualification NOT_PROVED |
