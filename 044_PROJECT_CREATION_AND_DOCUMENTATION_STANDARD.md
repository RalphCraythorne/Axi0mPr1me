# 044_PROJECT_CREATION_AND_DOCUMENTATION_STANDARD

**Item:** 044  
**Canonical filename:** 044_PROJECT_CREATION_AND_DOCUMENTATION_STANDARD.md  
**Document type:** PROJECT_CREATION_AND_DOCUMENTATION_STANDARD  
**Version:** 1.0.0  
**Status:** PROPOSED FOR OWNER REVIEW — NOT ACTIVE UNTIL APPROVED AND MERGED TO MAIN  
**Created:** 2026-12-26  
**Project:** Axi0mPr1me / PRIME  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Owner:** Repository owner  
**Applies to:** Every project, mini-project, branch, document, instruction, source file, test, generated file and AI/code-generation workflow maintained in this repository.  
**Related authorities:** Items 001, 002, 005, 000 and 006; root AGENTS.md is a non-authoritative AI discovery entrypoint.

## 1. Purpose

This standard defines how projects are proposed, created, numbered, structured, documented and maintained. It establishes one consistent method for writing authoritative documents and instructions and for keeping each item in its proper place.

It also establishes a mandatory architecture-compliant development rule: project code MUST be produced using this standard together with Item 002 and the applicable owner-approved Master System Specification (MSSV). These authorities have different responsibilities and MUST be used together.

This standard does not define PRIME's technical architecture, replace the MSSV, replace Git/execution procedures, or create a second project registry.

## 2. Authority model

The following authorities have separate, non-interchangeable responsibilities:

| Authority | Sole responsibility |
|---|---|
| Item 001 — Numbering and Naming / Master Register | Permanent main identities, names, paths, statuses, project entries, branch entries and registry data. |
| Item 044 — this standard | Project creation, classification, document placement, instruction format, document structure and documentation governance. |
| Item 002 — Project Instructions and Git Rules | Code/script production, Git, branching operations, local execution, testing, validation, evidence, publication and read-back procedures. |
| Applicable MSSV | The system's technical architecture, normative behaviour, data structures, interfaces, invariants, constraints and acceptance requirements. |
| Item 000 | Append-only chronological project history. |
| Item 006 | Append-only change rationale, authority, affected files, tests, evidence and disposition. |
| Items 007–008 | Independent-review instructions, submissions, findings and owner decisions. |
| Item 009 | Evidence-bounded completion and capability assessment. |

The root AGENTS.md file is a platform discovery entrypoint only. It points AI agents to the authorities above. It is not a separate source of rules and cannot amend or override them.

A lower-level project document, README, code comment, prompt, branch note or generated file MUST NOT override an applicable higher-level authority. A conflict or missing authority is a stop condition; it is not permission to choose whichever wording is convenient.

## 3. Mandatory combined-authority development rule

**PCS-001 — Dual-authority code production is mandatory.**

No AI agent, developer, code generator, script generator or other implementation process may create, modify, refactor or approve project code without using all of the following together:

1. This Project Creation and Documentation Standard (Item 044).
2. The Engineering, Git and Execution authority (Item 002).
3. The applicable, owner-approved MSSV for the project and component being implemented.
4. The current Item 001 register entry identifying the project, its branch and its applicable MSSV.

Item 044 governs how the project and its files are structured and documented. Item 002 governs how the work is designed, written, tested, executed, evidenced and published. The MSSV governs what the code must implement and what it MUST NOT change.

Neither authority can replace the other. All are compulsory.

**PCS-002 — PRIME's operative specification version.**

For PRIME system/runtime implementation, Item 005 MSSV Version 2.0.0 is the last owner-ratified version and is the operative architecture authority until a later version is separately ratified. MSSV Version 2.1.0 is an owner-directed revision candidate and is NOT ratified. It MUST NOT be silently treated as operative, used to override V2.0.0, or represented as approved architecture.

For another managed project or mini-project, Item 001 MUST identify its applicable MSSV by exact document path or branch, version, status and source commit. If no applicable owner-approved MSSV can be identified and read, implementation MUST stop. An exploratory proposal may be discussed, but it MUST NOT be represented as architecture-compliant implementation.

**PCS-003 — Required pre-implementation sequence.**

Before writing or changing code, the responsible AI/developer MUST:

1. Read the current Item 001 register and identify the project, component, target branch and applicable MSSV.
2. Read this standard (Item 044).
3. Read Item 002, including its applicable creation, Git, script, execution and validation procedures.
4. Read the exact applicable MSSV source at the registered version and commit. Read relevant supporting architecture documents and interface contracts.
5. Record the repository, branch and commit from which each authority was read.
6. Extract the applicable normative requirements and stable requirement references.
7. Map each requirement to the component, interfaces, source files, tests and required evidence before implementation.
8. Resolve ambiguities and conflicts through the owner-controlled decision/specification process before implementing the affected behaviour.

A statement that an AI has "considered the architecture" is not sufficient. The sources, versions and traceability map MUST be identifiable.

**PCS-004 — MSSV-to-code traceability.**

Every code-producing change MUST establish and preserve this chain:

| Stage | Required trace |
|---|---|
| Architecture | Exact MSSV version, status, section and requirement reference. |
| Project design | Project/mini-project ID, component identity, responsibility and interfaces. |
| Implementation | Exact source paths and affected functions, classes, modules or workflow steps. |
| Testing | Test IDs or exact test commands mapped to the requirements. |
| Verification | Actual result, environment, commit, raw output and retained evidence reference. |
| Approval | Applicable owner/reviewer decision and release or merge authority. |

Every code file created or modified MUST identify in its header:
- applicable MSSV document/path and exact version;
- MSSV authority status (for example, OWNER-RATIFIED);
- relevant MSSV section/requirement references;
- the component/function it implements or tests;
- whether the file implements product behaviour, test-only behaviour or governance/support behaviour.

A code file MUST NOT merely claim "PRIME-compatible". It MUST state which part of the applicable architecture it implements or verifies.

For governance/support tooling that does not implement PRIME runtime behaviour, the header MUST still identify the applicable ratified MSSV and relevant governance/evidence/security boundary. It MUST explicitly state GOVERNANCE_ONLY or SUPPORT_ONLY and explain why no product/runtime behaviour is implemented. This declaration is subject to review; it is not a route for disguising product code as tooling.

**PCS-005 — Candidate requirements are not operative requirements.**

Code MUST NOT implement an unratified MSSV candidate as though it were approved. Candidate requirements may be recorded as proposed work and mapped to tests, but implementation MUST remain consistent with the currently ratified baseline unless the owner gives separate, explicit authority for a clearly isolated experiment. Such an experiment MUST be labelled non-normative and MUST NOT be merged or represented as architecture-compliant production implementation.

## 4. Project and branch classification

Every new main-level entry MUST be classified before allocation. The allowed main-level types include:

- authoritative document or standard;
- instruction document;
- project record or evidence record;
- permanent mini-project branch;
- other owner-approved managed item.

A branch is appropriate when a component or mini-project has its own meaningful scope, deliverables, dependencies, tests, lifecycle and integration boundary. A branch MUST NOT be created merely for a trivial edit, one small document, or every individual file.

A document, history entry, decision record, review submission or change record normally remains a main-level document/record. It does not automatically require a branch.

The PRIME MSSV may be maintained on a permanent mini-project branch if the owner authorises that arrangement. Until a controlled migration is approved and recorded, the currently registered Item 005 on main remains the operative MSSV source. Do not move it, create a competing copy or change its identity as part of an unrelated code task.

## 5. Main and branch numbering

**PCS-006 — One main-level sequence.**

The main repository has one global sequential three-digit sequence. Each new main-level entry receives exactly one next available identity in the order it is created, regardless of whether it is an authoritative document, instruction, standard, record or permanent mini-project branch.

Item 001 is the allocation authority and sole identity register. Existing identities are permanent unless the owner explicitly approves a recorded reallocation. Retired and reserved identities remain protected.

**PCS-007 — A mini-project branch retains its main identity.**

When a main-level entry is a mini-project branch:
- the branch retains the one three-digit main identity assigned to it;
- the branch name includes that same identity, for example component/NNN-short-name;
- the branch's managed contents use branch-local dotted identities such as NNN.1, NNN.2, NNN.3;
- those dotted identities are local to that branch and do not consume new main-level numbers;
- every child filename begins with the branch identity and its local dotted sequence, for example NNN.1_PURPOSE.py;
- the branch identity MUST NOT be allocated again as a separate main-level file identity.

Main-level documents and records use their own three-digit identities; they do not receive dotted child numbers. A branch's local sequence starts at .1 and increases without reuse within that branch.

Main remains a flat root-level sequence. Each mini-project branch should also keep its numbered items flat at the branch root. Nested folders require a documented technical reason and MUST NOT be used to create another numbered hierarchy.

This rule is prospective. It does not renumber or reinterpret existing legacy items. Any migration of existing files or branches requires its own owner-approved plan and companion records.

## 6. Required project creation process

A new project or mini-project MUST follow this order:

1. **Request and authority:** record the owner request, objective, intended outcome, restrictions and decision authority.
2. **Classification:** decide whether the deliverable is a main-level document/record or an independently maintained mini-project branch. State why.
3. **Repository preflight:** inspect current main, Item 001, Item 002, this standard, the full target tree, all remote branch names/tips/trees and relevant pull requests. Check for duplicate scope, number collisions, reserved identities and existing work.
4. **Architecture selection:** identify the applicable owner-approved MSSV. For PRIME runtime work, use the registered ratified version. If unavailable, ambiguous or conflicting, stop before implementation.
5. **Design:** define responsibilities, boundaries, interfaces, dependencies, inputs, outputs, failure states, security constraints, tests and evidence.
6. **Allocation:** allocate the next unused main-level number in Item 001. If creating a mini-project branch, the branch keeps that number and its children use the local dotted sequence.
7. **Registration:** add the project/branch, purpose, status, exact MSSV reference, owner, dependencies and branch lifecycle to Item 001 before treating it as established.
8. **Creation:** create the exact approved documents/code files using the applicable templates and headers.
9. **Traceability:** connect requirements to design, files, tests, evidence and approval.
10. **Validation:** validate document structure, names, references, headers, manifests, code, tests and architecture conformance within the authorised scope.
11. **Publication:** use a working branch and reviewed pull request. Never directly overwrite main; do not merge without owner approval.
12. **Read-back and closeout:** fetch the resulting remote branch, verify the commit and exact file contents, update required records and state remaining limitations.

No number, path, branch, specification version, interface, test result or approval may be guessed.

## 7. Where information belongs

Each requirement or fact has one authoritative home. Other documents link to it; they do not copy it and become competing authorities.

| Information | Authoritative location |
|---|---|
| Permanent identities, file list, project list, status, branch list, MSSV pointers and evidence locations | Item 001 |
| How projects and branches are created; document placement and writing rules; instruction format; document templates | Item 044 |
| How code/scripts are written, reviewed, executed, tested, validated and published through Git | Item 002 |
| PRIME system architecture and normative implementation requirements | Applicable MSSV; currently Item 005 V2.0.0 for PRIME |
| Chronological milestones and history | Item 000 |
| Why a change was made, what changed, tests, evidence and commit | Item 006 |
| Independent reviewer obligations | Item 007 |
| Independent review submissions, findings and owner decisions | Item 008 |
| Completion/capability assessment method and evidence-bounded status | Item 009 |
| Source inventories and migration status | Their registered inventory/migration artefacts, linked from Item 001 |
| Project-specific run instructions | The owning project's README/run guide; Item 001 records the canonical route |

Do not create a second project register, file register, branch register, or competing list of applicable MSSV versions.

## 8. Standard structure for authoritative documents

Every new authoritative document MUST use this common structure, omitting a section only when it is genuinely inapplicable and the reason is stated:

1. **Identity and control:** item ID, canonical filename, document type, version, status, date, owner and approval state.
2. **Purpose:** why the document exists.
3. **Authority and precedence:** what it controls, what it does not control and which higher authorities govern it.
4. **Scope:** projects, components, people, agents, files and activities to which it applies.
5. **Definitions:** precise meanings of important terms and abbreviations.
6. **Normative requirements:** atomic, uniquely identified requirements using MUST, MUST NOT, SHOULD, SHOULD NOT or MAY.
7. **Procedure:** ordered steps for carrying out requirements, when a procedure is needed.
8. **Records and evidence:** what must be recorded, where it is stored and how it is verified.
9. **Failure and stop conditions:** what happens when a requirement cannot be met.
10. **Exceptions and approvals:** who may authorise an exception, its scope, expiry and evidence.
11. **Dependencies and references:** exact paths, IDs and versions of related authorities.
12. **Revision history:** dated, attributable changes and approval state.

An authoritative document MUST state its boundaries. It MUST NOT quietly become a general dumping ground for unrelated instructions, project status or historical conversation.

## 9. Standard method for writing instructions

**PCS-008 — One instruction, one authoritative home.**

Every new instruction MUST:
- have a stable instruction/requirement ID;
- state the responsible actor;
- state the trigger or precondition;
- state one clear MUST/MUST NOT/SHOULD/SHOULD NOT/MAY rule;
- define the required action or prohibited action;
- identify its authority and scope;
- state the expected result;
- state failure/stop behaviour;
- identify how compliance is verified or enforced;
- identify any required evidence or record;
- identify any dependency or exception/approval route.

Instructions MUST be placed in the document whose defined responsibility owns the subject. Project creation and documentation instructions belong in Item 044. Code, Git, execution and test procedures belong in Item 002. Technical system requirements belong in the applicable MSSV. History, changes and reviews belong in their respective records.

Do not insert a new instruction into a document merely because it has space. Do not copy a rule into multiple authorities. Use a short cross-reference to the owning requirement ID and section.

Do not turn examples, assumptions, proposals, review comments, historical statements or AI suggestions into normative requirements without explicit owner approval and correct status labelling.

## 10. Standard code-file header and documentation

Every new or modified source-code file MUST use the format-specific header defined by Item 002 and include the following architecture fields:

- MSSV DOCUMENT / PATH
- MSSV REF / BRANCH / COMMIT
- MSSV VERSION
- MSSV STATUS
- MSSV REQUIREMENTS
- COMPONENT / RESPONSIBILITY
- IMPLEMENTATION SCOPE (IMPLEMENTATION, TEST_ONLY, GOVERNANCE_ONLY or SUPPORT_ONLY)

The rest of the header identifies file ID, canonical path, purpose, version, owner, creation/revision date, source/origin, parent generator where applicable, dependencies, inputs, outputs, side effects, security, validation/tests, limitations and related authorities.

A code file that implements or tests an MSSV requirement MUST identify the exact requirement reference(s), not merely the entire specification title. For a governance/support file, list the applicable MSSV boundary provisions and explicitly declare that it does not implement product/runtime behaviour.

For legacy files, do not perform a mass header-only rewrite as part of an unrelated task. When a legacy code file is next materially modified, bring its header into compliance in the same change.

## 11. Change manifest and automated enforcement

Every pull request/change campaign MUST include one active JSON change manifest under evidence/change_control/. The manifest MUST identify:
- exact project, change ID, branch, base commit and changed-path set;
- authority files and source versions read;
- the applicable MSSV document, exact version, ratification status and source commit;
- whether the change is IMPLEMENTATION, TEST_ONLY or GOVERNANCE_ONLY;
- requirement-to-component/file/test mapping;
- tests planned and actually run, their results and evidence references;
- companion-record impact, side effects, limitations and approval status.

For code changes, mssv_traceability is mandatory. Every changed code file MUST be covered by at least one requirement-map entry and its header MUST identify the same MSSV version and requirement reference. A governance-only declaration requires a reason and remains subject to human review.

The repository-change-control workflow MUST check manifest presence and structure, specification path/version/status, complete code-file coverage, required source headers, requirement/test mappings, exact PR changed-path equality and companion records.

Automated structural checks do not prove semantic compliance. A human/independent architecture review must compare the code with the actual MSSV requirements. A passing workflow or test does not by itself prove that the implementation is correct or production-qualified.

## 12. Stop conditions

Implementation MUST stop before the affected code is written or changed when:
- the applicable MSSV is missing, unreadable, stale, unratified or ambiguous;
- Item 001 does not identify the project's applicable MSSV or target branch;
- requirements conflict or are undefined;
- requested behaviour would add or alter a canonical record field, engine, firing position, mode, domain/family rule, data contract or other architectural invariant without approval;
- a dependency, interface, data source, permission or owner decision is missing;
- a branch, number, path or source state cannot be verified;
- required tests/evidence cannot be defined for a material requirement.

The responsible AI/developer MUST report the exact conflict, affected requirement, source references and decision needed. It MUST NOT invent architecture, silently weaken the architecture, substitute an unratified candidate, or change the MSSV to justify code already written.

## 13. Approval and exceptions

Only the repository owner or a person explicitly delegated for the relevant scope may approve a normative rule, architecture revision, exception, number reallocation, branch migration, merge or release.

An exception MUST be explicit, scoped, dated, attributable, justified, linked to affected requirements/files and accompanied by an expiry or review condition. Silence, a green CI result, a successful commit or an AI recommendation is not approval.

MSSV changes follow the MSSV's separate controlled versioning and ratification process. Code MUST NOT be used to manufacture specification approval.

## 14. Existing identities and transition

This standard does not rename, renumber, delete or move existing files or branches. Items 000–043 retain their identities and historical meaning. Reserved identities remain protected. Existing historical statements are preserved as statements made at their original dates; a current owner-approved rule supersedes them prospectively only when recorded in the applicable authority and change history.

The current PRIME architecture source remains Item 005 MSSV2 V2.0.0 OWNER-RATIFIED. V2.1.0 remains a revision candidate. A future move of MSSV to a dedicated permanent mini-project branch requires a separate owner-approved migration, registry update, branch creation and read-back; it is not performed by this document.

## 15. Requirement index

| Requirement ID | Mandatory control |
|---|---|
| PCS-001 | Use Item 044, Item 002, applicable MSSV and Item 001 together before code production. |
| PCS-002 | Use only the applicable owner-ratified MSSV as operative architecture. |
| PCS-003 | Complete the authority/source/requirement preflight before coding. |
| PCS-004 | Trace architecture through design, files, tests, evidence and approval. |
| PCS-005 | Do not treat candidate requirements as ratified. |
| PCS-006 | Use one sequential main-level identity sequence. |
| PCS-007 | Retain a branch's main identity and use its local dotted sequence for branch items. |
| PCS-008 | Write each instruction once, in its owning authoritative document, using the required format. |

**End of Item 044.**
