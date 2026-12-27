# 051 — PRIME menu architecture and routing standard

**FILE ID:** 051  
**CANONICAL FILENAME:** 051_PRIME_MENU_ARCHITECTURE_AND_ROUTING_STANDARD.md  
**TITLE:** PRIME menu architecture, query routing and operational mapping standard  
**PURPOSE:** Define the single authoritative PRIME-wide menu and routing architecture, including project-menu boundaries, MSSV2 assessment routing, operation controls, verification, evidence and reporting.  
**VERSION:** 1.0.0  
**STATUS:** GOVERNANCE STANDARD — INITIAL OWNER-DIRECTED ISSUE; IMPLEMENTATION NOT ESTABLISHED  
**PROJECT:** Axi0mPr1me / PRIME  
**OWNER:** Repository owner  
**REPOSITORY:** RalphCraythorne/Axi0mPr1me  
**TARGET BRANCH:** main  
**SPECIFICATION AUTHORITY:** Item 005, MSSV V2.0.0, OWNER-RATIFIED  
**RELATED AUTHORITIES:** Items 001, 002, 005, 006, 031–037, 046 and 049  
**CREATED:** 2026-12-27  
**SOURCE / ORIGIN:** Owner-directed consolidation of PRIME menu architecture, query routing, project-menu responsibilities, MSSV2 mapping and existing menu-related records.  
**IMPLEMENTATION STATUS:** PRIME-WIDE ROUTER NOT_PROVED; PROJECT MENUS NOT_PROVED; ITEM 031 STEST MENU EXISTS.  
**TEST STATUS:** Governance specification; implementation tests NOT_RUN.

## 1. Purpose and authority

This document is the single authoritative home for PRIME-wide menu architecture and routing. It consolidates menu-specific design decisions and operational mappings previously repeated or scattered across repository records.

Item 051 defines the operator-facing menu and routing contract. It does not replace or amend the normative reasoning/system architecture in Item 005, the general operating rules in Item 002, the master register in Item 001, or any project-specific technical specification.

The governing responsibility chain is:

    USER QUERY → PRIME ROUTER → PROJECT / FUNCTION ROUTE → MSSV2 ASSESSMENT
        → ENGINE / COMPONENT → VERIFICATION → EVIDENCE → REPORT

The execution sequence for a particular operation is adaptive. The router must load applicable requirements and gates; it must not force every operation through an identical checklist.

## 2. Non-negotiable responsibility boundaries

1. **PRIME router:** understands the request, identifies its target, selects a route, checks missing information and authority, and hands the operation to the correct handler.
2. **Project menus:** handle project-specific work and expose only the operations belonging to their registered project/component.
3. **MSSV2:** assesses whether an operation, implementation or claimed capability meets applicable normative requirements. MSSV2 is not another menu and does not perform the work.
4. **Engines and components:** perform the actual reasoning, data, repository, file, test, security or other operation through defined interfaces.
5. **Verification:** independently checks whether the claimed result is supported by the produced state and evidence.
6. **Evidence:** records what actually happened, including source, identity, time, environment, command, inputs, outputs, test results and limitations.
7. **Reports:** explain the outcome, what the evidence proves, what it does not prove, unresolved issues and the next permitted action.
8. **ARC ORC:** remains the execution controller defined by Item 005 §15. The PRIME user-interface router must not become a second ARC controller or a new canonical reasoning engine.
9. **Item 031:** remains the MSSV2 / PRIME STEST assessment operator interface. Do not expand it into the PRIME-wide menu or create a second STEST menu.
10. Menu labels, selections, successful process exit codes, hashes and producer self-tests are not by themselves proof that an operation achieved its intended result.

## 3. PRIME main menu

The PRIME main menu is a router, not a catalogue of every command. It presents these top-level destinations:

    PRIME MAIN MENU
    |
    |-- 00. START / ASK PRIME
    |   |-- Ask a question
    |   |-- Describe a problem
    |   |-- Find the correct project
    |   |-- Find the correct operation
    |   |-- Show recommended next action
    |   |-- Help / capabilities and limits
    |
    |-- 01. SYSTEM
    |   |-- System status
    |   |-- Configuration
    |   |-- Dependencies
    |   |-- Environment
    |   |-- System diagnostics
    |
    |-- 02. PROJECTS
    |   |-- List / open / create a project
    |   |-- Project status and requirements
    |   |-- Project handover
    |
    |-- 03. REPOSITORIES / GIT
    |   |-- Repository status
    |   |-- Branches / commits / differences
    |   |-- Pull requests
    |   |-- Publish / merge readiness
    |   |-- Repository recovery
    |
    |-- 04. FILES / DOCUMENTS
    |   |-- Find / read / compare files
    |   |-- Check document authority
    |   |-- Create / update documents
    |   |-- Document register
    |
    |-- 05. REASONING / ANALYSIS
    |   |-- Understand query / define terms
    |   |-- Identify entities / map relationships
    |   |-- Event and temporal analysis
    |   |-- Check evidence / test logic
    |   |-- Cause analysis / conclusions
    |   |-- Find information gaps
    |
    |-- 06. TESTING / MSSV2
    |   |-- Validate catalogue
    |   |-- Run unit tests / full assessment
    |   |-- Run an authorised adapter
    |   |-- Verify receipts
    |   |-- Compare runs / package evidence
    |
    |-- 07. SECURITY / CONTROL
    |   |-- Permissions / safe execution
    |   |-- Change approval
    |   |-- Integrity / security assessment
    |   |-- Incident investigation
    |
    |-- 08. EVIDENCE / AUDIT
    |   |-- Find / verify evidence
    |   |-- Check provenance / timestamps
    |   |-- Verify reviewer / attestor
    |   |-- Build audit record
    |
    |-- 09. REPORTS / HANDOVERS
    |   |-- Status / forensic / test reports
    |   |-- Defect / decision reports
    |   |-- Forensic handover
    |
    |-- 10. ADMINISTRATION
        |-- Menu configuration
        |-- Register maintenance
        |-- Help
        |-- Exit

Each destination opens a smaller functional menu or transfers to a registered project menu. Project-specific operations must not be copied into the PRIME-wide menu as a second implementation.

## 4. Query routing contract

Users may submit ordinary language rather than internal engine names or menu identifiers. The router must derive:

- requested outcome and operation type;
- project, repository, file, record, claim or other target object;
- relevant context and constraints;
- required inputs and expected output;
- whether the request is read-only, modifying, networked, destructive or externally consequential;
- applicable authority, prerequisites, MSSV2 requirements and checks;
- required execution handler, verification method and evidence record.

The router must follow this sequence:

1. Parse the request and preserve the user's stated constraints.
2. Resolve the target project and object from registered sources.
3. Select one primary route and any required supporting routes.
4. Load the applicable governing documents and MSSV2 requirements.
5. Validate inputs, completeness, permissions and prerequisites.
6. Ask one direct clarification if two materially different routes remain possible.
7. Preview consequential changes and obtain required approval.
8. Invoke the existing validated handler; do not create a weaker menu-only execution path.
9. Verify the resulting state independently of the command's exit code.
10. Preserve evidence and report the result, limits and next action.

If required information or authority is missing, return a justified BLOCKED, NOT_ENOUGH or UNKNOWN result. Do not silently choose a target, substitute an authority, or execute a consequential operation.

## 5. Canonical main-menu route map

The table maps the top-level menu destinations to responsibilities and relevant authorities. These are assessment routes, not fabricated MSSV2 check IDs.

| Menu | Operation family | Governing records / MSSV2 focus | Primary destination |
|---|---|---|---|
| 00 Start / Ask PRIME | Query interpretation, project and operation routing, recommendations | Item 001 project register; Item 002; Item 005 §§1–2, 15–16, 21–22 | PRIME router; then selected project/function |
| 01 System | Status, configuration, dependencies, environment, diagnostics | Item 002; Item 005 §§1, 12, 14–17, 20–22 | System/runtime support |
| 02 Projects | Project discovery, creation, requirements, status and handover | Item 001 §§6, 13–14; Item 002; exact project authority | Registered project menu |
| 03 Repositories / Git | Status, refs, commits, diffs, PRs, publication and recovery | Item 001 §§6, 8, 13–14; Item 002 §§9, 15, 18 | Repository/Git handlers |
| 04 Files / Documents | Retrieval, reading, comparison, authority, editing and registers | Item 001; Item 002 §§4–7, 11, 15, 18 | File/document handlers |
| 05 Reasoning / Analysis | Interpretation, definitions, entities, relations, events, logic, causality and conclusions | Item 005 §§2–11, 15–18 | Component 049 and canonical engines |
| 06 Testing / MSSV2 | Catalogue, unit/contract tests, assessment, adapters, receipts and run comparison | Item 005 §§17–20, 23 Phase 9; Items 030–037 | Component 046; Item 031 |
| 07 Security / Control | Permissions, safety, approvals, integrity, incidents | Item 002; Item 005 §§8–9, 14, 20–22 | Component 047 |
| 08 Evidence / Audit | Evidence retrieval, provenance, timestamps, reviewer/attestor and audit | Item 005 §§12–16, 18.4–18.6, 21; Item 002 | Components 047–048; Item 033 where receipt verification applies |
| 09 Reports / Handovers | Status, defects, forensic findings, decisions and handovers | Item 001; Item 002; Item 005 §§13, 15–16, 18–23 | Reporting/evidence services |
| 10 Administration | Menu configuration, register maintenance, help and exit | Item 001; Item 002; Item 005 §20 where specification/change control applies | PRIME administration |

### 5.1 Functional route detail

| User request | Menu route | Required operation |
|---|---|---|
| What can PRIME do? | 00 → Help / capabilities | Report implemented, partial, proposed and unproved capabilities separately. |
| What am I asking? | 00 → Understand query | Extract intent, entities, requested result and constraints. |
| Which project is this? | 00 → Find project / 02 | Resolve against Item 001; expose ambiguity. |
| What does this term mean? | 05 → Define terms | Retrieve governing definition and its source/version. |
| What things are involved? | 05 → Identify entities | Identify entities and preserve source identity. |
| How are they connected? | 05 → Map relationships | Return supported direction, relation and evidence. |
| What happened? | 05 → Event analysis | Build an event sequence from records; distinguish event time from record time. |
| Why did it happen? | 05 → Cause analysis | Separate observations, hypotheses and supported causal conclusions. |
| Is this claim true? | 05 → Check claim / 08 | Identify claim, evidence required, supporting and contradictory evidence. |
| Does this conclusion follow? | 05 → Test reasoning | Expose premises, inference steps and unsupported jumps. |
| What is missing? | 05 → Information gaps | Identify missing inputs/evidence; use NOT_ENOUGH where justified. |
| What should happen next? | 00 → Recommended action | Check prerequisites, authority and allowed next operation. |
| Where is the file? | 04 → Find file | Search approved/registered locations and return exact references. |
| Which document governs? | 04 → Authority check | Resolve controlling document, version and conflicts. |
| What changed? | 03 / 04 → Compare | Compare exact commits or document versions. |
| Is the repository clean? | 03 → Repository status | Inspect working tree, branch and remote state. |
| Can this be published? | 03 → Publish readiness | Check branch, review, tests, manifest and approvals before publication. |
| Does the code work? | 06 → Run tests | Execute the applicable test set and preserve raw results. |
| Did the tests prove it? | 06 → Assess evidence | Separate pass, fail, skip, blocked and untested; assess claim scope. |
| Is this safe to run? | 07 → Safe execution | Inspect command, scope, permissions, resources and side effects. |
| Who approved this? | 08 → Verify approval | Resolve approval record, authority and authenticated identity. |
| Can I trust this receipt? | 08 → Verify receipt | Check structure, integrity, claim binding and signer/attestor as applicable. |
| What failed? | 06 → Failure investigation | Preserve error, affected check, logs and reproduction details. |
| What was fixed? | 09 → Change report | Link defect, cause, change, test and resulting evidence. |
| What is the current position? | 09 → Status report | Summarise verified state and unresolved items. |
| Hand this to another operator | 09 → Forensic handover | Record context, actions, findings, paths, evidence and next steps. |

## 6. Project-menu ownership and boundaries

Project menus are subordinate to the PRIME router. The router selects a registered project; that project's menu owns its detailed operations. Component ownership follows Item 001 §§13.8 and 14.

| Component | Project-menu responsibility | Item 005 assessment scope |
|---|---|---|
| 044 — Runtime Core | Canonical records, fields, engines, domains and bindings | §§0–7, 10–11, 17 |
| 045 — ARC Orchestrator | Dispatch, lifecycle, execution, aggregation and recovery | §§1, 4, 8–9, 15–16, 21 |
| 046 — Semantic Tester | Testing, qualification, regression and benchmarks | §§17–20; §23 Phase 9 |
| 047 — Evidence, Trust and Security | Modes, promotion, receipts, reviewer trust, security and authority | §§8–9, 13–14, 21–22 |
| 048 — Data, Memory and Provenance | Ledger, memory, knowledge, provenance, storage and integrity | §§2, 11–13, 16, 19 |
| 049 — Input, Reasoning and Workbench | Input, perception, reasoning, planning, CLI/UI/API and operator workbench | §§1, 5–7, 10–11, 17 |

A component menu is an interface to its component's validated handlers. It must not create new engines, alter canonical engine identities, bypass ARC, change permissions, or make an unverified component appear implemented.

## 7. MSSV2 assessment integration

MSSV2 is normative for the architecture and operations to which its requirements apply. The router must resolve exact applicable sections and numbered acceptance conditions from the ratified Item 005 V2.0.0. It must not invent requirement IDs or copy MSSV2 requirements into a competing menu checklist.

### 7.1 Governing assessment areas

| Item 005 section | Assessment area | Common menu destinations |
|---|---|---|
| §§0–1 | Scope, invariants and architecture | 00, 01, all routes |
| §§2–6 | Record, engines, firing order, field mapping, domains/families | 05, 06 |
| §7 | Logic, calculation and causality | 05 |
| §§8–10 | Modes, promotion gates and family-specific entry | 05, 07, 08 |
| §11 | Intelligence and learning | 05, 06 |
| §12 | Intake, integrity and storage | 01, 04, 08 |
| §13 | Evidence, provenance, reviewer identity and trust | 08, 09 |
| §14 | Security model and threat controls | 07, 08 |
| §15 | ARC ORC dispatch and lifecycle | 00, 05, 06 |
| §16 | Events, states and errors | 01, 05, 06, 09 |
| §17 | Engine-to-implementation binding | 01, 05, 06 |
| §18 | Mandatory acceptance and regression | 06, 08 |
| §§19–20 | Repository/migration evidence, versioning and release | 02, 03, 04, 06, 09, 10 |
| §§21–22 | Execution preconditions and production blockers | 07, 08, 10 |
| §23 | Implementation sequence | 02, 06, 09 |

The exact numbered acceptance conditions within Item 005 §18.1–§18.6 must be attached to the relevant implementation/test mapping. A menu route to a section does not itself satisfy any acceptance condition.

### 7.2 Existing Item 032 test catalogue

Item 032 is a source-derived reasoning test catalogue, not the complete normative MSSV2 requirement catalogue. Its current reconciled counts are 57 test specifications, 14 goal dimensions, 163 input cases and 390 individual checks. The legacy substring semantic-equivalence checks remain NOT_PROVED.

| Catalogue IDs | Test area | Menu routes |
|---|---|---|
| G01–G06 | Grammatical structures | 05 |
| A01–A04 | Ambiguity | 05 |
| M01–M05 | Multilingual reasoning | 05 |
| C01–C04 | Contradictions | 05, 08 |
| X01–X04 | Missing/corrupted evidence | 04, 05, 08 |
| T01–T04 | Temporal reasoning | 05 |
| R01–R04 | Causal reasoning | 05 |
| D01–D04 | Deduction, induction and abduction | 05 |
| K01–K04 | Confidence and abstention | 05, 06 |
| P01–P03 | Performance and scale | 01, 06 |
| L01–L03 | Memory and learning | 02, 05 |
| S01–S06 | Security and malicious inputs | 07 |
| U01–U03 | Repeated runs and consistency | 06 |
| I01–I03 | Interacting defects | 05, 06, 07 |

Catalogue test IDs and their local check IDs are not global MSSV2 requirement IDs. Coverage must be explicitly mapped; untested requirements remain NOT_TESTED or NOT_PROVED.

## 8. Existing MSSV2 operator interface — Items 030–037

Item 031 is the existing MSSV2 / PRIME STEST operator interface. Preserve it as a specialised assessment menu. The PRIME router may invoke its existing CLI/menu handlers for assessment work; it must not duplicate those functions or turn Item 031 into the PRIME-wide main menu.

| Item | Existing responsibility |
|---|---|
| 030 | PowerShell bootstrap and evidence orchestration |
| 031 | Cross-platform MSSV2 harness, CLI and STEST operator menu |
| 032 | Source-derived reasoning test catalogue |
| 033 | Separate receipt hash/structure verifier |
| 034 | STEST operator instructions |
| 035 | Harness unit and contract tests |
| 036 | Synthetic TEST_ONLY fixture adapters |
| 037 | Opt-in HTTP adapter template |

Important limits:

- Item 031's menu routes to its existing assessment commands. It does not establish the PRIME-wide router or project menus.
- Item 032 is not a complete machine-readable list of normative MSSV2 requirements.
- Item 033 verifies receipt structure and hash integrity; its current contract does not authenticate signer identity or establish truth.
- Item 036 contains synthetic fixtures, not live PRIME reasoning engines.
- Item 037 is a template; a configured endpoint and authorised TEST_ONLY execution are required before claiming a live adapter test.
- A menu selection or successful process exit code is not evidence that the intended result was achieved.

## 9. Standard menu-operation definition

Every executable menu option must have a machine-readable or equivalently structured definition. The following is the minimum schema; exact field types and permitted values must be validated by the implementation.

    menu_item:
      id: "PROJECT.GIT.BRANCH.DELETE"
      title: "Delete a branch"
      purpose: "Remove an authorised Git branch"
      accepts:
        - repository
        - branch_name
        - owner_authorisation
      reads:
        - repository_state
        - branch_reference
        - pull_request_state
        - branch_protection_state
      writes:
        - remote_branch_reference
      network_access: true
      operation_type: "DESTRUCTIVE"
      mssv2:
        specification: "Item 005 V2.0.0"
        sections: ["Applicable requirements resolved from Item 005"]
        acceptance_conditions: "Exact numbered conditions; never invented"
      prerequisites:
        - repository_identified
        - branch_identified
        - deletion_authorised
        - impact_reviewed
      approval:
        required: true
        preview_required: true
      verification:
        - confirm_branch_absent
        - record_repository_and_branch
        - record_timestamp
        - record_operator
        - record_result
      evidence:
        - before_state
        - approval_reference
        - operation_log
        - after_state
      outcomes:
        - PASS
        - FAIL
        - BLOCKED
        - UNKNOWN
        - NOT_PROVED

Each real menu item must additionally declare the responsible project/component, handler identity/version, timeout/resource limits, rollback or recovery procedure where applicable, and the next route for every non-success outcome.

## 10. Adaptive operation gates

Every operation passes through a common decision model, but only the applicable checks are required:

    USER QUERY
        |
    IDENTIFY REQUEST AND TARGET
        |
    SELECT MENU / PROJECT ROUTE
        |
    LOAD GOVERNING AUTHORITY AND MSSV2 REQUIREMENTS
        |
    CHECK INPUTS, PERMISSIONS AND PREREQUISITES
        |
        +-- Missing information? ------> ASK / BLOCK
        |
        +-- Authority missing? --------> BLOCK / REQUEST APPROVAL
        |
        +-- Unsafe or out of scope? ----> BLOCK
        |
    PREVIEW CONSEQUENTIAL ACTION
        |
    OBTAIN REQUIRED USER APPROVAL
        |
    EXECUTE THROUGH VALIDATED HANDLER
        |
    VERIFY RESULT INDEPENDENTLY
        |
    PRESERVE EVIDENCE
        |
    REPORT OUTCOME, LIMITS AND NEXT ACTION

A read-only document search does not require the same permissions as deleting a branch, publishing a release or invoking a production endpoint. The gate must be selected from the operation definition and governing authority, not displayed as a fixed ceremonial checklist.

### 10.1 Operation classes

- READ_ONLY: inspect without changing source state.
- LOCAL_WRITE: create or update a local, bounded artifact.
- REPOSITORY_WRITE: modify a branch or repository file.
- NETWORK_READ: retrieve remote information.
- NETWORK_WRITE: change remote state or publish.
- DESTRUCTIVE: delete, overwrite, reset or otherwise remove/replace state.
- PRODUCTION: affect production data, credentials, runtime or external users.

Higher-risk classes require explicit preview, authority and approval. PRODUCTION operations require separate explicit owner authority and all applicable Item 005 gates; a menu route is not that authority.

## 11. Verification, evidence and outcomes

Verification must test the intended postcondition, not merely repeat the producer's claim. Evidence must be bound to the operation, source version, inputs and result.

Minimum evidence fields, where applicable:

- unique operation/run ID;
- menu item and route;
- project, repository and exact branch/commit or file version;
- governing authority and MSSV2 version/sections/acceptance conditions;
- operator and authenticated principal where required;
- timestamp and clock/source context;
- environment, interpreter and dependency versions;
- exact command/handler and parameters;
- inputs and input provenance;
- before-state and after-state;
- raw stdout/stderr, structured result and test outcomes;
- verification procedure and verifier identity;
- hashes/digests and their limited meaning;
- approvals and receipt references;
- limitations, skipped checks and unresolved conflicts.

Use the repository's established result vocabulary. At minimum distinguish PASS, FAIL, NOT_TESTED, UNKNOWN, NOT_AVAILABLE, NOT_PROVED, CONFLICT, BLOCKED and NOT_ENOUGH. Never convert a skipped or unexecuted check into PASS. Hash equality proves byte identity only; it does not authenticate an author, reviewer or claim.

## 12. Menu types and required behaviour

| Menu type | Suitable work | Required behaviour |
|---|---|---|
| Question | Questions, explanations and definitions | Interpret request; identify sources and missing information. |
| Search | Files, projects, records and evidence | Search approved locations; return exact references and provenance. |
| Analysis | Logic, relationships, causes and comparisons | Expose supported reasoning; distinguish fact, inference and assumption. |
| Decision | Recommended next action and permission | Check authority, prerequisites, risks and evidence before recommending. |
| Execution | Code, tests, scripts and repository operations | Preview, enforce permissions, execute only through validated handlers. |
| Verification | Correctness, completeness and authenticity | Independently compare actual state with acceptance criteria. |
| Evidence | Receipts, logs, hashes, approvals and provenance | Preserve raw evidence and state exactly what it proves. |
| Reporting | Status, defect, audit and handover | Produce traceable results, limits and next actions. |
| Administration | Configuration, registers and menu maintenance | Control changes, version menu definitions and preserve audit trail. |

## 13. Candidate menu/launcher source inventory

The following source candidates were identified in Item 050. They are source references, not approved or integrated implementations:

1. **S0039 operator menu:** tRaXiOm path __P_R_O_J_E_C_T_S__/tRaXiOm/S0039_R0001_UNIFIED_STANDALONE_MACHINE_CANDIDATE/S0039_OPERATOR_MENU.py, blob e934e9662c5a2e67c89c1c5e62ef3a50bbcb4ed2. It dispatches menu choices to command handlers using argument arrays. Candidate for component 049 after source/dependency/safety review.
2. **PYTHON_FILES/menu.py:** imports Pydantic and auditforge.*; not a self-contained standard-library launcher. Not approved for direct integration.
3. **DRME workbench/cli.py, KLETOS 0kletos1.py, COG2 dispatcher and ACTION front/menu utilities:** separate launchers with differing path and dependency assumptions. They must be assessed as source candidates, not combined by filename or copied wholesale.
4. **Item 031:** already integrated on main as the STEST assessment interface; it is not a candidate for replacement by a generic launcher.

Preserve original repositories and branches. Record exact source repository, branch, commit, path, blob, licence/ownership, dependencies, tests and disposition before importing any candidate. Do not claim candidate compatibility or implementation from source inspection alone.

## 14. Cross-platform and command equivalence

The platform-specific rules in Item 002 §17.16 remain mandatory. The PRIME menu architecture must also satisfy:

- one product interface with project-specific submenus;
- one validated handler path shared by menu, direct CLI and any eventual API;
- actual host OS detection kept distinct from a user-selected display profile;
- actual runtime/platform data recorded in the run manifest;
- no automatic package installation or silent interpreter substitution;
- argument-array subprocess execution with shell disabled unless a justified exception is approved;
- tests on each claimed OS; Termux support requires an actual Termux run;
- network, destructive, publishing and production actions separately authorised.

A graphical interface, terminal menu and API may be added later, but they must dispatch to the same validated operation definitions and handlers. They must not create competing policy or execution logic.

## 15. Change control and conformance

1. Item 051 is the single menu architecture authority. Other records may retain concise purpose-specific descriptions and must point here for menu architecture.
2. Item 002 remains the general operating authority; its cross-platform controls remain operative and refer to this standard for menu structure/routing.
3. Item 005 remains the normative MSSV2 specification. Item 051 cannot amend it.
4. Item 031 remains the specialised STEST operator menu. Do not add PRIME-wide menus to Item 031.
5. Project-specific menu implementation belongs on the relevant registered component branch, principally 049 for the PRIME operator workbench, with handlers owned by the component responsible for the operation.
6. Changes to menu definitions, route maps, handler contracts, permissions or evidence schemas require the applicable Item 001/002/006 records and change manifest.
7. Do not allocate another numbered menu document or create a second menu specification. Amend Item 051 when the menu architecture changes.
8. Do not report implementation complete until source paths, interfaces, tests, independent verification and evidence establish the result.

## 16. Current implementation status and acceptance criteria

At initial issue:

| Capability | Status |
|---|---|
| Item 031 MSSV2 / STEST menu | EXISTING; source present on main |
| PRIME-wide router | NOT_PROVED |
| Eleven-section PRIME main menu | PROPOSED; defined here |
| Project-specific menu routing | NOT_PROVED |
| Unified validated menu/CLI/API handler contracts | NOT_PROVED |
| Complete menu-to-normative-MSSV2 acceptance mapping | DEFINED AT SECTION/ACCEPTANCE-AREA LEVEL; implementation linkage NOT_PROVED |
| Operation-specific adaptive gates | SPECIFIED; implementation NOT_PROVED |
| Independent verification for every route | NOT_PROVED |
| Evidence record for every route | SPECIFIED; implementation NOT_PROVED |
| Candidate S0039 menu integration | NOT_STARTED |
| Runtime/menu tests | NOT_RUN |

The PRIME menu system may be marked implemented only when:

- every user-requestable operation has a registered route or a deliberate unsupported/blocked response;
- each route resolves its governing authority and applicable MSSV2 acceptance conditions;
- each menu item has a complete operation definition;
- menu, CLI and API use the same validated handlers;
- operation-specific permissions, previews and approvals are enforced;
- negative, ambiguous, missing-input, conflict, failure and recovery paths are tested;
- the result is independently verified against its postcondition;
- raw evidence is retained and bound to the operation;
- reports preserve all skipped, failed, blocked and untested states;
- cross-platform claims are supported by actual runs on the claimed platforms;
- an independent review confirms the implementation against this standard and Item 005.

**Initial disposition:** Item 051 consolidates the architecture and routing specification. It does not assert that the PRIME-wide menu system has been implemented, tested or qualified.
