# Axi0mPr1me — Complete Master Document Package — Version 2.0.0 DRAFT

**Package status:** DRAFT — NOT RATIFIED — NOT IMPLEMENTATION-QUALIFIED  
**Purpose:** A single, logically separated package containing the complete Version 2 draft, the complete ratified Version 1.0.1 predecessor, all numbered findings/review documents, supporting README records, the mandatory Markdown report template with the complete Version 2 draft embedded in Appendix Z and the owner's authorship/ownership and limited-use notice, and the local-machine execution procedure.  
**Authority rule:** Section 2 contains the proposed normative Version 2 specification. Section 3 reproduces the historical Version 1.0.1 predecessor. All other sections are informative, historical, navigation or submission-support material. Standalone source documents remain preserved in the repository.

## Contents — package sections 1–12

1. Package README.
2. Document 3 — Version 2.0.0 DRAFT master specification.
3. Document 1 — Version 1.0.1 predecessor specification (complete historical source).
4. Document 2 — findings prompting Version 2.
5. Document 4 — Version 2 domain/family and ontology findings.
6. Document 5 — comprehensive engineering, specification and assurance review findings.
7. Document 6 — external independent AI review brief and prompts.
8. Specification history README.
9. Archive README records: archive index, superseded archive index and source-evidence index.
10. Package control and status.
11. Mandatory independent reviewer report template and complete source package — unified UTF-8 Markdown format with the complete Version 2.0.0 DRAFT embedded in Appendix Z and owner-declared IP/limited-use notice.
12. Local-machine execution procedures — standing PowerShell script delivery and safe-execution workflow.

**Numbering clarification:** Technical document numbers are 1–6. Package section numbers 1–12 are positions in this consolidated reading file. Documents 1–6 are reproduced in full; Sections 8–12 are supporting package material, not additional normative specifications.
---

# 1. PACKAGE README

**Source file:** `README.md`

# Axi0mPr1me

## Current specification set

The current successor candidate is [Axi0mPr1me Master System Specification v2.0.0 DRAFT](Axi0mPr1me_MASTER_SPECIFICATION.md).

**Status: DRAFT — NOT RATIFIED — NOT IMPLEMENTATION-QUALIFIED.** Version 2.0.0 DRAFT is published for review and controlled development. It is not an approved replacement for the predecessor build baseline.

The last ratified build baseline is Version 1.0.1, preserved byte-for-byte at [archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md](archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md). Until Version 2.0.0 DRAFT is formally ratified, Version 1.0.1 remains the last ratified specification.

## Consolidated master document

For the complete, logically separated package, see [Axi0mPr1me_MASTER_DOCUMENT_V2.0.0_DRAFT.md](Axi0mPr1me_MASTER_DOCUMENT_V2.0.0_DRAFT.md). It reproduces Documents 1–6 in full, then provides the supporting indexes, package status, mandatory reviewer report template and the local-machine execution procedure. The execution procedure is an operational workflow document, not part of the normative product specification. Only the standalone Version 2 master specification is the proposed normative authority; Version 1.0.1 is included as the historical ratified predecessor.

## Numbered technical document sequence

1. **Document 1 — Version 1.0.1 predecessor specification:** [archived predecessor](archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md), last ratified baseline.
2. **Document 2 — Findings prompting Version 2:** [promotion findings](specification-history/02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md).
3. **Document 3 — Version 2.0.0 DRAFT master specification:** [canonical draft](Axi0mPr1me_MASTER_SPECIFICATION.md), primary review target.
4. **Document 4 — Version 2 findings:** [domain and ontology findings](specification-history/04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md).
5. **Document 5 — Comprehensive engineering, specification and assurance findings:** [comprehensive review](specification-history/05_Axi0mPr1me_MASTER_SPECIFICATION_v2_COMPREHENSIVE_REVIEW_FINDINGS.md).
6. **Document 6 — External independent AI review brief and prompts:** [review protocol](specification-history/06_Axi0mPr1me_V2_EXTERNAL_INDEPENDENT_AI_REVIEW_BRIEF.md); prepared but not yet submitted.

## Supporting package artefacts

8. [Specification history README](specification-history/README.md).
9. Archive README records: [archive index](archive/README.md), [superseded archive index](archive/superseded/README.md) and [source-evidence index](archive/source-evidence/README.md).
10. Package control and status — recorded in Section 10 of the consolidated master document.
11. [Mandatory reviewer report template and complete source package](Axi0mPr1me_V2_DRAFT_REVIEW_REPORT_TEMPLATE.md) — required Markdown format, owner-declared IP/limited-use notice, and complete Version 2.0.0 DRAFT specification embedded verbatim in Appendix Z.
12. [Execution Procedures](file_git_execution_procedures/README.md) — mandatory execution and Git synchronisation conventions for all managed executable and automation artefacts, including mandatory shared two-way Git synchronisation after every managed executable or automation run; see [File Git Execution Procedures](file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md).
13. [Repository Tools](tools/README.md) — managed PowerShell tools stored under `tools/\` and mirrored to local `Z:\tools\`.

The consolidated master document reproduces Documents 1–6 in full and includes supporting package sections 8–12, including the local laptop PowerShell creation rules. Package numbering is distinct from technical Document numbering.

## Required external-review deliverables

- Reviewer A: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_A.md`
- Reviewer B: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_B.md`
- Later cross-review: `Axi0mPr1me_V2_DRAFT_CROSS_REVIEW_ADJUDICATION.md`

All three must be complete UTF-8 Markdown files using the mandatory report template. The template is the sole canonical report outline and is now a self-contained review package: Appendix Z contains the complete Version 2.0.0 DRAFT specification, with its source Git blob SHA recorded. The owner-declared authorship, ownership and limited-use notice applies. Reviewers must not reproduce Appendix Z in their submitted report. Document 6 supplies the review mission and finding-record details, not a competing outline. Reviewers may add relevant analysis, tables, diagrams and appendices; the common format does not restrict investigative creativity or scope. A chat-only answer is not a complete submission.

## Implementation and release status

Publication of these documents does not certify implementation, tests, independent qualification, production dispatch, MODE 1 promotion, migration completion or production release. Those statuses require separate current evidence and the gates in the applicable ratified specification.


## Final pre-submission quality-control status

The latest editorial pass reconciles the five-keyword normative vocabulary, makes the standalone Markdown report template the single report-outline authority, and records the disposition of the earlier normative-language finding. These are textual/document-control corrections only. They do not establish implementation correctness, independent review, production qualification or ratification.

# 2. NORMATIVE MASTER SYSTEM SPECIFICATION — VERSION 2.0.0 DRAFT

**Source file:** `Axi0mPr1me_MASTER_SPECIFICATION.md`

# Axi0mPr1me — Master System Specification — Version 2.0.0 DRAFT

**Specification version:** 2.0.0  
**Status:** DRAFT SUCCESSOR — ENGINEERING RESOLUTIONS INCORPORATED; NOT RATIFIED; NOT IMPLEMENTATION-QUALIFIED  
**Scope:** Complete Axi0mPr1me system: specification, runtime, records and storage, SPINES, SKILLS, ORCS, domains, ARC ORC, controlled artefacts, evidence, security, interfaces, observability, testing, qualification, deployment, backup, recovery and migration.  
**Architecture:** 10 record fields · 6 SPINES · 29 SKILLS · 4 ORCS · 39 canonical engines · 39 execution positions · 128 domains · 15 families · 2 modes · 7 promotion gates · 1 ARC ORC controller.  
**Source basis:** the owner-ratified v1.0.0 and v1.0.1 predecessor specifications; the Axi0mPr1me Library source set; the uploaded field-to-engine matrix; and recorded owner decisions in this rebuild. The predecessor approval is not approval of this successor draft. This is the proposed Version 2 successor. It is not ratified and does not supersede the Version 1.0.1 ratified baseline until separately approved. Superseded drafts are retained as historical evidence, not parallel authorities.  
**Implementation status:** NOT ASSESSED. This is the build specification, not proof that software has been implemented, tested or released.

---

**Document number:** 03 in the Version 2 document sequence  
**Document ID:** AXI0MPR1ME-MASTER-SPECIFICATION-V2  
**Proposed effective date:** NOT SET — pending owner ratification.  
**Canonical repository file:** `Axi0mPr1me_MASTER_SPECIFICATION.md`

## Document control and interpretation

### Predecessor ratification record — Version 1.0.1 (historical; not Version 2 approval)

| Item | Recorded disposition |
|---|---|
| Document | Axi0mPr1me Master System Specification |
| Version | 1.0.1 (maintenance revision; supersedes v1.0.0) |
| Approval authority | Axi0mPr1me repository owner |
| Ratification date | 2026-12-20 |
| Approval evidence | Explicit owner instruction in this session to apply the listed maintenance corrections and publish the revised master specification to Git. |
| Ratification scope | The complete system architecture and requirements inherited from v1.0.0, plus the v1.0.1 corrections to identifier-keyed binding validation, pre-open diagnostic namespaces, deterministic held-claim/run-status aggregation, historical test evidence boundaries, early schema freezing and the Phase 1–3 build sequence. |
| Build authority | Granted. Foundational implementation may begin against this specification, subject to the phase gates and fail-closed restrictions in §§15, 22 and 23. |
| Production/release authority | Not granted by this ratification. Missing or unsigned production controlled artefacts, runtime qualification and independent release evidence remain blockers. |
| Cryptographic approval receipt | NOT_AVAILABLE. This ratification records the owner's written approval; it does not claim a detached digital signature, trusted-key identity or cryptographically signed approval receipt. |

The preceding ratification record applies only to Version 1.0.1. It is historical predecessor approval evidence, not ratification of this Version 2.0.0 DRAFT. Until Version 2.0.0 DRAFT is separately ratified, this draft does not displace the last ratified Version 1.0.1 baseline. Earlier working drafts and review reports remain historical evidence. The original source files are preserved in the repository archive and in the Library where available.

### Revision lineage

| Version | Status and relationship |
|---|---|
| `1.0.0` | Initial owner-ratified build baseline, published on 2026-12-20. Its exact published bytes are preserved at `archive/superseded/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_0.md`. |
| `1.0.1` | Owner-ratified predecessor and last ratified build baseline as of this draft. It preserves the v1.0.0 architecture and adds explicit validation, audit-namespace, aggregation, schema-freeze and build-runner requirements. This draft does not supersede it until Version 2.0.0 DRAFT is ratified. |

The earlier Library source file named `AXI0MPR1ME_MASTER_SPECIFICATION_v1_0_1_CORRECTED.md` was an unratified technical draft used as source material. It is not the repository-published v1.0.1 document and has no separate normative authority.

### Status labels

| Label | Meaning |
|---|---|
| `PROPOSED` | Present in this draft; not yet approved as authoritative. |
| `DRAFT — REQUIRES APPROVAL` | A specific rule, algorithm, schema, policy or sequence remains a proposal and must not be treated as an approved execution authority. |
| `APPROVED` | Approved for a stated scope by the designated authority, with the approval evidence recorded. A cryptographic signature remains separately required wherever a controlled artefact or workflow requires one. Approval of this specification does not approve absent or unsigned controlled artefacts. |
| `OPEN` | An unresolved blocker or decision. |
| `PASS` | The named requirement was tested and passed with retained evidence. |
| `FAIL` | The named requirement was tested and failed. |
| `NOT_TESTED` | No test was performed. It is not a pass. |
| `NOT_PROVED` | Available evidence does not establish the claim. |
| `UNKNOWN` | The relevant state cannot currently be determined. |
| `CONFLICT` | Two or more relevant items disagree and the conflict is retained. |
| `NOT_AVAILABLE` | The required resource, authority, artifact or capability is unavailable. |
| `PARTIAL` | Some defined work succeeded, but the complete requirement did not. |

### Normative language

Exactly five normative keywords are permitted throughout this specification: **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY**. They have the meanings assigned by RFC 2119 and RFC 8174 when, and only when, they appear in all capitals. The terms **REQUIRED**, **SHALL**, and **SHALL NOT** are not normative keywords in this specification and MUST NOT be used as substitutes. Ordinary-language uses, quotations and historical source text do not create additional normative keywords; where they could be mistaken for a requirement, they MUST be clearly identified as quoted or historical.

### Governing principles

1. No unknown, ambiguous, missing, unsupported, unauthenticated or unmeasured value is silently guessed.
2. A hash proves byte identity relative to the hashed bytes; it does not prove truth, authorship, authority, independence or semantic support.
3. A parser pass proves that input was syntactically parseable under that parser; it does not prove runtime behaviour.
4. An exit code of zero proves only that the process returned zero; it does not prove the required work occurred.
5. A test proves only the behaviours it actually exercised, in the environment in which it ran.
6. An implementation class is not automatically a canonical engine. A canonical engine identity and a firing position are separate concepts.
7. A skipped position is still represented. A represented position is not necessarily executed.
8. MODE 0 and MODE 1 are distinct immutable record modes. Promotion creates a new record; it never edits the original.
9. Integrity, provenance, evidential support, reviewer independence, authority and truth are separate properties.
10. Every real implementation input remains visible. No missing artefact or untested rule may be treated as complete.

## 0. Scope and governing invariants

Axi0mPr1me is a fixed-order, domain-aware information-processing and knowledge system. It takes raw inputs, preserves them, splits compound material into atomic claims, structures those claims as ten-field records, processes them through 39 canonical engines, classifies them into one of 128 domains, assesses evidence, preserves conflicts and history, and stores qualified knowledge.

The complete rebuild includes the following workstreams:

1. Canonical specification and product requirements.
2. Runtime and the 39-engine execution system.
3. Ten-field record model, database and append-only event/record storage.
4. ARC ORC orchestration, execution lifecycle and recovery.
5. Domain ontology, classifier, activation matrix, criticality and controlled artefacts.
6. Evidence ingestion, provenance, verification and seven-gate promotion.
7. Identity, access control, cryptographic trust, key custody and audit.
8. User interface, command interface and external APIs/adapters.
9. Diagnostics, observability, operator reporting and audit exports.
10. Automated testing, independent verification and qualification.
11. Packaging, installation, configuration and deployment.
12. Backup, restore, disaster recovery and operational continuity.
13. Source inventory, migration, repository governance and historical preservation.

The governing invariants are:

1. A record has exactly ten fields in the fixed order in §2.
2. The system has exactly 39 canonical firing-engine identities and 39 fixed execution positions.
3. Engine IDs identify engines; step numbers identify positions. They are never interchangeable.
4. SPINES, SKILLS and ORCS are the six/29/four engine classes. ARC ORC is the controller above them, not a fortieth engine.
5. Each atomic claim has one domain and one family, or is explicitly held as unresolved.
6. The 128 × 24 activation matrix controls applicability of steps 11–34. A separate 39-position criticality table controls mandatory/conditional/optional treatment and failure consequences.
7. A normal ARC run represents all 39 positions exactly once, in order, and has OPEN and CLOSE-AND-VERIFY controller events: 41 top-level lifecycle positions.
8. MODE 0 and MODE 1 are distinct. Promotion creates a new record; it never edits the original.
9. The eight verdicts, run status, workflow state and evidence status are separate vocabularies.
10. A hash proves identity of specified bytes, not truth, independence or authority. A signature authenticates a signing key under a trust arrangement; it does not prove a claim true.
11. A validly recorded execution failure is FAILED. A missing or untrustworthy close is UNSEALED.
12. Unknown, ambiguous, missing or unsupported values are held or rejected; they are never silently guessed.
13. No production dispatch or MODE 1 promotion occurs without the applicable signed controlled artefacts.
14. Historical records and source bytes are never overwritten. Corrections create new records or versions.
15. Test results apply only to the behaviour and environment actually tested. NOT_TESTED is never PASS.

## 1. System identity and architecture layers

Axi0mPr1me has seven architectural elements. The Controlled Artefacts element has explicit ownership because execution depends on versioned policies and registries; it is not an informal folder of configuration files.

| Element | Responsibility | Count / content |
|---|---|---|
| PRIME record | Stores one atomic claim in the canonical record structure | 10 fields |
| SPINES | Universal intake, registration, conversion, splitting, packing and logging | 6 engines |
| SKILLS | Performs specialised field- and claim-level operations | 29 engines |
| ORCS | Organises records and maintains knowledge structures | 4 engines |
| Domain system | Classifies atomic claims and selects domain-specific processing | 128 domains / 15 families |
| ARC ORC | Controls run opening, ordered dispatch, verification, closure and recovery | 1 controller above the 39 |
| Controlled Artefacts | Owns signed registries, manifests, matrices, policies, schemas and versioned execution rules | One governed artefact system |

The canonical firing-engine count is `6 + 29 + 4 = 39`. ARC ORC and supporting components do not increase that count.

### 1.1 Canonical model versus implementation lineage

The canonical model is not defined by the number of directories, classes, packages, agents, tools or helpers in any repository. Supporting classes and historical engines may exist without changing the canonical count.

The documented 10-PRIME lineage has described a separate ten-primary plus 39-subordinate coordinated-engine structure (49 coordinated components). The 10-PRIME-39 implementation lineage has reported 68 registered implementation classes. Those counts describe implementation structures and are not interchangeable with Axi0mPr1me's 39 canonical firing identities.

For any implementation registry:

- exactly 39 canonical engine identities MUST be bound to the 39 canonical positions;
- a supporting class, adapter, helper, compatibility component or historical engine MUST NOT create an extra canonical identity or position;
- unbound classes MUST be classified as support, compatibility, extension, retired or unresolved;
- the binding manifest MUST identify the exact implementation and version used for each canonical identity;
- a crosswalk is a design mapping until the live dispatcher and persistence layer prove that it is enforced.

### 1.2 Controlled Artefacts

Controlled Artefacts include at least the domain ontology, 128 × 24 activation matrix, 39-position criticality table, canonical engine binding manifest, record/schema definitions, relation and quantity vocabularies, sentinel and skip-reason registries, evidence-method and link-kind registries, authority/key registry, ARC event schema, aggregation rules and migration policy.

Every controlled artefact has a stable ID, version, canonical serialization, digest, owner, approval state, effective date, signature where required, revocation/supersession state and test vectors. A file's mere presence does not make it valid. ARC OPEN binds the exact artefact versions and digests used by a run.

**Common registry-envelope contract:** each machine-readable controlled registry MUST expose `schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `entries`, and `content_digest`. Each entry MUST have a stable `entry_id`; consumers MUST resolve entries by stable identifiers and MUST NOT infer identity from array position or display order. Lexicon/vocabulary registries MUST additionally expose `lexicon_version` as a distinct, immutable version identifier. `registry_version` identifies the complete registry artefact; `lexicon_version` identifies the term/alias set and its semantics. Both are pinned in adapter and run metadata where a lexicon is used. Version values are opaque identifiers; consumers MUST NOT infer compatibility by sorting or arithmetic comparison.

### 1.3 End-to-end operating model

`RAW INPUT → RECEIVE → REGISTER → CONVERT → SPLIT → READ/WORD/DEFINE/NAME/PLACE → PACK → DOMAIN ASSIGNMENT → DOMAIN-CONTROLLED STEPS 11–34 → LOG → ORCS KNOWLEDGE OPERATIONS → ARC CLOSE/VERIFY`.

Evidence and provenance are attached to the claim as external linked records throughout the flow. ARC ORC controls the run; Controlled Artefacts supplies the exact registries and policies; MODE 0/1 and the seven gates govern the epistemic status of claims. The user-facing product presents the records, processing results, conflicts, evidence, status and audit trail.

## 2. Canonical ten-field record

A committed record contains exactly these ten fields, in this order:

| # | Field | Type / allowed value | Meaning |
|---:|---|---|---|
| 1 | `SEQUENCE` | Positive integer | Unique monotonically increasing position in the append-only record ledger. |
| 2 | `LOCATION` | One canonical location identifier/value or approved unresolved sentinel | Where the record applies or originated. |
| 3 | `MODE` | Integer `0` or `1` | Thought or Reality. |
| 4 | `SOURCE` | One subject identifier/value | Subject of the proposition (the thing being described). |
| 5 | `RELATION` | One approved relation/predicate token | The predicate connecting SOURCE to TARGET. |
| 6 | `TARGET` | One target/object identifier/value | Object or endpoint of the proposition. |
| 7 | `QUANTITY` | One typed numeric value or approved sentinel | Magnitude, amount, count or measurement. |
| 8 | `RESULT` | One atomic claim/result value | What is asserted, derived or calculated. |
| 9 | `OBSERVATION` | One observed value or exact sentinel `UNOBSERVED` | What was actually observed or measured. |
| 10 | `CAUSE` | `NONE` or an existing earlier SEQUENCE integer | Asserted causal predecessor, not generic provenance or dependency. |

### 2.1 Exactly ten means exactly ten

A record MUST contain all ten keys and MUST NOT contain an eleventh key. Aliases, duplicate fields, verdicts, timestamps, hashes, engine identifiers, evidence arrays, reviewer identities or execution metadata MUST NOT be embedded as extra record fields.

Each field holds one typed value. A list or object containing multiple independent facts is not an atomic value and MUST be rejected or split into separate records. A stable reference token is permitted only where the relevant registry defines its syntax and semantics.

Field metadata is stored outside the record and bound to the record by SEQUENCE and canonical content hash.

### 2.2 Field-specific rules

- `SEQUENCE` is assigned by an atomic ledger allocator. It is strictly increasing across MODE 0 and MODE 1. It is never reset, reused or made to run backwards.
- `LOCATION` is one canonical token or value. Ambiguous location is unresolved, not guessed.
- `MODE` is exactly integer `0` or `1`. Booleans, strings, nulls and other values are invalid.
- `SOURCE` identifies the subject of the proposition, not the publisher, author, witness or evidence provider. Example: “Paris is the capital of France” has SOURCE=`Paris`, RELATION=`is-capital-of`, TARGET=`France`. The origin of the statement and the evidence provider are recorded in separate provenance metadata.
- `RELATION` is the predicate connecting SOURCE to TARGET and is one token from a versioned controlled vocabulary. An unknown relation remains unresolved; normalization MUST preserve the raw value and its transformation record.
- `TARGET` identifies the object or endpoint of the proposition. Multiple independent targets require splitting into separate atomic claims or a separately defined compound type.
- `QUANTITY` is constrained by its declared quantity kind and domain rule. There is no global non-negative rule. Negative temperature, elevation, signed change, financial loss and direction-sensitive measurements may be valid. Counts and intrinsically non-negative quantities may be constrained to non-negative values.
- `RESULT` stores the claim/result; it does not prove the claim true.
- `OBSERVATION` stores an observed value or exact sentinel `UNOBSERVED`. Numeric zero is a valid observation and MUST NOT mean “not measured”.
- `CAUSE` is `NONE` or an existing positive SEQUENCE lower than the current record's SEQUENCE. It represents asserted causal predecessor only. Generic dependency or source links are not CAUSE.

### 2.3 Quantity and observation metadata

Measurement metadata MUST bind to the record sequence and specify, where applicable: quantity kind, unit identifier, measurement method, instrument/source identity, measurement time, precision, uncertainty, calibration state, tolerance rule and policy version.

A missing observation MUST NOT be fabricated as zero, false, an empty string or a measured null. `UNOBSERVED` is a distinct sentinel.

### 2.4 Canonical serialization

Canonical record serialization MUST be deterministic:

- UTF-8 encoding;
- Unicode NFC for canonical stored text values, while preserving original bytes and original code-point sequence separately;
- fixed field order exactly as §2;
- no duplicate keys or non-finite numeric values;
- canonical decimal/rational representation for authoritative quantities; binary floating-point is not an authoritative stored quantity;
- no implicit unit conversion, rounding, locale parsing, case folding or whitespace rewriting during storage;
- schema, vocabulary and ruleset versions in the external envelope, not in the ten-field record.

Conversion creates a derived representation and records the transformation. It never overwrites the raw input.

### 2.5 Record identity and immutability

Record identity is the combination of ledger identity, SEQUENCE and canonical content hash. A correction creates a new record and a supersession/relation event. A prior record is never modified in place. A record hash establishes identity of the canonical bytes under the declared serialization; it does not establish truth or authority.

### 2.6 Evidence and provenance links

Every evidence/provenance link MUST be a separate immutable object with at least:

- unique immutable `link_id`;
- source record SEQUENCE and canonical record hash;
- target evidence receipt ID and source artifact hash;
- link kind from a versioned controlled registry;
- direction and relationship semantics;
- creator principal, creation time and authenticated signature;
- schema and registry versions;
- verification status, verification evidence and revocation/supersession state.

Both ends of the link MUST be independently resolved and hash-checked. Receipt signature and claim binding MUST be checked. A link MUST NOT be accepted solely because its identifier exists or its digest is internally consistent. The link-kind and record-type registry is a controlled artefact. Until a link kind is defined, versioned and validated, it cannot support MODE 1 promotion.

## 3. The 39 canonical firing engines

IDs are permanent canonical identities. SPINES apply to the universal record path. SKILLS perform their assigned field-scoped operations. ORCS operate over records, collections and knowledge structures.

### 3.1 SPINES — six engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 001 | RECEIVE | Capture raw input without loss. |
| 002 | REGISTER | Assign input/run identity and arrival metadata. |
| 003 | CONVERT | Create a derived representation while preserving the original. |
| 004 | SPLIT | Decompose compound input into ordered atomic claim units. |
| 014 | PACK | Build and validate the exact ten-field record candidate. |
| 038 | LOG | Append the committed record and associated integrity evidence. |

### 3.2 SKILLS — twenty-nine engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 005 | CHANGE | Produce a new version/change representation; never edit history. |
| 006 | TRACE | Follow source and provenance lineage. |
| 007 | LINK | Bind a record to a valid dependency, evidence or cause reference. |
| 008 | PROVE | Capture and assess evidence against an exact claim. |
| 009 | READ | Parse input into understood tokens under a pinned parser. |
| 010 | PLACE | Resolve location and context. |
| 011 | DEFINE | Resolve an approved versioned definition. |
| 012 | OPERATE | Apply an explicitly permitted operator. |
| 013 | WORD | Resolve vocabulary and term matching. |
| 015 | NAME | Identify the entity or item. |
| 016 | SORT | Classify into an approved class. |
| 020 | ORDER | Establish and enforce ledger/order constraints. |
| 021 | GRID | Build a matrix representation. |
| 022 | MAP | Build a graph representation. |
| 023 | COMPARE | Compare two typed values or records. |
| 024 | DIFFER | Compute and report a difference. |
| 025 | DEDUCE | Derive a conclusion that follows from explicit premises and rules. |
| 026 | INFER | Derive a defeasible or likely conclusion. |
| 027 | CALCULATE | Compute a numerical result. |
| 028 | PREDICT | Produce a future-value prediction. |
| 029 | WHY | Evaluate a causal explanation or model. |
| 030 | CONCLUDE | Assemble a conclusion from qualified parts. |
| 031 | RULE | Select and apply a declared truth or policy rule. |
| 032 | CHECK | Validate values, evidence gates and rule compliance. |
| 033 | AGREE | Test consistency or agreement. |
| 034 | CLASH | Detect and retain conflicts. |
| 035 | SEE | Record an observation. |
| 036 | STATE | Hold the active state of the run. |
| 037 | ACT | Execute an explicitly authorized action. |

### 3.3 ORCS — four engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 017 | GROUP | Gather like records. |
| 018 | INDEX | Build a deterministic lookup/index. |
| 019 | ARRANGE | Arrange records into a declared structure. |
| 039 | KNOW | Store and retrieve versioned knowledge. |

### 3.4 Count invariant

`6 + 29 + 4 = 39`. No support class, adapter, helper or controller may create a 40th canonical firing identity.

## 4. Immutable 39-position firing order

Engine IDs identify engines; step numbers identify positions. The order is fixed and is not ascending engine-ID order.

| Step | Engine ID | Engine | State transition |
|---:|---:|---|---|
| 01 | 001 | RECEIVE | Nothing → raw input captured. |
| 02 | 002 | REGISTER | Raw input → registered input identity and arrival metadata. |
| 03 | 003 | CONVERT | Raw representation → clean derived representation; raw preserved. |
| 04 | 004 | SPLIT | Compound input → ordered atomic parts. |
| 05 | 009 | READ | Parts → understood tokens. |
| 06 | 013 | WORD | Tokens → approved/matched terms. |
| 07 | 011 | DEFINE | Terms → versioned meanings. |
| 08 | 015 | NAME | Items → identified entities. |
| 09 | 010 | PLACE | Entities → contextualized items. |
| 10 | 014 | PACK | Parts → ten-field record candidate. |
| 11 | 020 | ORDER | Candidate/records → sequence-checked ordering. |
| 12 | 022 | MAP | Records → graph representation. |
| 13 | 021 | GRID | Records → matrix representation. |
| 14 | 035 | SEE | Input/evidence → observation record. |
| 15 | 036 | STATE | Record/run → explicit state. |
| 16 | 037 | ACT | Authorized request → action/result state. |
| 17 | 006 | TRACE | Record → provenance chain. |
| 18 | 007 | LINK | Record → validated dependency/evidence/cause link. |
| 19 | 005 | CHANGE | Current representation → new version candidate. |
| 20 | 016 | SORT | Record → defined class. |
| 21 | 023 | COMPARE | Two records/values → comparison result. |
| 22 | 024 | DIFFER | Two records/values → explicit difference. |
| 23 | 012 | OPERATE | Permitted operator and operands → operation application. |
| 24 | 027 | CALCULATE | Operands/operation → deterministic numeric result. |
| 25 | 025 | DEDUCE | Premises/rules → must-follow conclusion. |
| 26 | 026 | INFER | Evidence/defeasible rules → likely conclusion. |
| 27 | 028 | PREDICT | Versioned model/inputs → future-value prediction. |
| 28 | 029 | WHY | Declared effect/model → causal test or simulation. |
| 29 | 030 | CONCLUDE | Qualified parts → assembled conclusion. |
| 30 | 008 | PROVE | Claim → evidence/proof assessment. |
| 31 | 031 | RULE | Record → declared truth/policy rule applied. |
| 32 | 032 | CHECK | Record/evidence → pass, fail, hold or unresolved. |
| 33 | 033 | AGREE | Record versus record → consistency result. |
| 34 | 034 | CLASH | Record versus record → conflict result. |
| 35 | 038 | LOG | Approved record/event → append-only ledger row. |
| 36 | 017 | GROUP | Rows → deterministic groups. |
| 37 | 018 | INDEX | Rows → deterministic index. |
| 38 | 019 | ARRANGE | Rows → organized structure. |
| 39 | 039 | KNOW | Organized, qualified data → knowledge-base version. |

### 4.1 Eight immutable blocks

| Block | Steps | Count | Transition |
|---|---:|---:|---|
| A — Intake | 01–04 | 4 | Raw input → parts. |
| B — Understand | 05–09 | 5 | Parts → interpreted meaning. |
| C — Fill | 10 | 1 | Meaning → ten-field candidate. |
| D — Field work | 11–20 | 10 | Candidate → structured record state. |
| E — Reason | 21–29 | 9 | Records → reasoned result. |
| F — Verify | 30–34 | 5 | Result → evidence/rule/conflict assessment. |
| G — Record | 35 | 1 | Eligible data → durable ledger row. |
| H — Collect | 36–39 | 4 | Rows → organized knowledge. |

Total: `4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39`.

### 4.2 Fixed slots, activation and criticality

The 39 positions are immutable. No position may be removed, moved, renumbered, merged, duplicated or compacted. Every run manifest represents all positions 01–39 exactly once.

- **Fixed position** means the slot always exists at its canonical location.
- **Activation** means a domain-specific decision that an operation applies. The 128 × 24 matrix covers only steps 11–34.
- **Criticality** means the consequence of requiring, conditionally requiring or allowing an operation. It is determined by the separate 39-position criticality table.
- **FIRED**, **SKIPPED**, **FAILED** and **ABORTED** are execution outcomes, not activation or criticality values.

The v1.0.0 baseline criticality assignments are:

| Step | Engine | Criticality | Rule |
|---:|---|---|---|
| 01 | RECEIVE | MANDATORY | Capture the original input. |
| 02 | REGISTER | MANDATORY | Assign input and run identity. |
| 03 | CONVERT | MANDATORY | Preserve the raw input and produce the declared representation; a no-conversion case is a valid no-op. |
| 04 | SPLIT | MANDATORY | Establish one or more atomic claim units; an already atomic input passes through as one unit. |
| 05 | READ | MANDATORY | Parse the input under the pinned parser. |
| 06 | WORD | MANDATORY | Resolve terms or explicitly retain them as unknown. |
| 07 | DEFINE | MANDATORY | Resolve definitions or explicitly retain them as unresolved. |
| 08 | NAME | MANDATORY | Identify the subject/object entities or preserve unresolved identifiers. |
| 09 | PLACE | MANDATORY | Establish context/location or an approved unresolved value. |
| 10 | PACK | MANDATORY | Build and validate the ten-field candidate. |
| 11 | ORDER | MANDATORY | Enforce ledger ordering and sequence allocation. |
| 12 | MAP | OPTIONAL | Build graph structure when requested or needed. |
| 13 | GRID | OPTIONAL | Build matrix structure when requested or needed. |
| 14 | SEE | CONDITIONAL | Fire when an observation is available or the task requires observation. |
| 15 | STATE | MANDATORY | Persist the declared run/claim state transition. |
| 16 | ACT | OPTIONAL | Fire only for an explicitly authorised action. |
| 17 | TRACE | CONDITIONAL | Fire when source/provenance lineage is present or required by the task. |
| 18 | LINK | CONDITIONAL | Fire when a cause, dependency, evidence or record link must be checked. |
| 19 | CHANGE | OPTIONAL | Fire for an explicit correction, revision or supersession operation. |
| 20 | SORT | CONDITIONAL | Fire when a registered classification is required. |
| 21 | COMPARE | CONDITIONAL | Fire when two or more comparable values/records exist. |
| 22 | DIFFER | CONDITIONAL | Fire when a difference analysis is requested or required. |
| 23 | OPERATE | CONDITIONAL | Fire when a declared permitted operator is present. |
| 24 | CALCULATE | CONDITIONAL | Fire when a numeric calculation is present. |
| 25 | DEDUCE | CONDITIONAL | Fire when an explicit-premise derivation is applicable. |
| 26 | INFER | OPTIONAL | Fire when an explicitly permitted defeasible inference is requested. |
| 27 | PREDICT | OPTIONAL | Fire for a forecast/prediction task; output remains MODE 0. |
| 28 | WHY | OPTIONAL | Fire for an explicitly requested causal model or simulation. |
| 29 | CONCLUDE | CONDITIONAL | Fire when the run requires an assembled conclusion. |
| 30 | PROVE | CONDITIONAL | Fire when formal proof or evidence assessment is required, including promotion. |
| 31 | RULE | MANDATORY | Apply the governing record, mode and policy rules. |
| 32 | CHECK | MANDATORY | Validate the candidate and all applicable gates/checks. |
| 33 | AGREE | CONDITIONAL | Fire when consistency with other records is assessed. |
| 34 | CLASH | CONDITIONAL | Fire when conflict detection is required by the task or policy. |
| 35 | LOG | MANDATORY | Persist and verify the run/record event outcome. |
| 36 | GROUP | OPTIONAL | Build groups when requested or needed. |
| 37 | INDEX | OPTIONAL | Update/rebuild indexes when requested or needed. |
| 38 | ARRANGE | OPTIONAL | Arrange records when requested or needed. |
| 39 | KNOW | CONDITIONAL | Fire when a completed record is eligible for knowledge-store inclusion or retrieval. |

**Failure behaviour:** a MANDATORY failure produces FAILED. A CONDITIONAL operation MUST fire when its declared trigger is true; failure then produces FAILED. When its trigger is false, it receives a reasoned SKIPPED outcome. An OPTIONAL operation may be skipped; if explicitly requested and it fails while integrity remains trustworthy, the run is PARTIAL. Any storage, integrity, authentication or security failure that invalidates trust produces FAILED or UNSEALED as defined in §15.

The criticality table is separate from the activation matrix. For every domain, matrix positions 11 (ORDER), 15 (STATE), 31 (RULE) and 32 (CHECK) MUST be FIRE because they are MANDATORY. A matrix entry MUST NOT override a MANDATORY position or a triggered CONDITIONAL position. A CONDITIONAL position may be SKIP only when its trigger is false and the skip reason is recorded. Inconsistency between the signed table and matrix blocks dispatch. The table above is the v1.0.0 baseline; its machine-readable copy must be versioned and signed before production execution.

### 4.3 One slot, one canonical engine, one run-level outcome

Each position MUST resolve to exactly one canonical identity and one implementation binding for that run. It records exactly one run-level slot outcome. Where an engine works on several claims or fields, it may emit multiple ordered per-claim/per-field sub-decisions, but those are not extra firing positions.

A firing step MUST:

1. resolve its canonical engine identity and pinned implementation version;
2. check preconditions, criticality and activation decisions;
3. read only its declared inputs;
4. perform its assigned responsibility;
5. emit its declared result or valid no-op;
6. record before/after state hashes, request/result hashes, log references and outcome.

A step MUST NOT silently perform another engine's responsibility. Helper calls are sub-operations attributed to the canonical engine or controller event.

### 4.4 Slot outcomes and skip reasons

Every slot receives exactly one run-level outcome:

- `FIRED` — the canonical engine executed and produced a contract-valid transition;
- `SKIPPED` — the applicable criticality/activation rule did not require execution; a registered reason is mandatory;
- `FAILED` — an invoked engine failed its contract, validation or required side effect;
- `ABORTED` — execution did not proceed because an earlier failure or controller stop condition applied.

The slot event records the applicable reason code and, for multi-claim slots, the per-claim reasons. A skip MUST use a versioned code from the skip-reason registry. Free text may explain a code but cannot replace it. A failure MUST NOT be converted into a skip after the fact.

### 4.5 Controller events versus firing positions

ARC ORC OPEN and ARC ORC CLOSE-AND-VERIFY are controller lifecycle events, not canonical firing positions. Domain assignment, activation decisions, per-claim decisions, receipts and other controller operations may create auxiliary event-chain records. They MUST be identified as controller/claim events and MUST NOT be counted as additional canonical step positions.

## 5. Field-to-engine mapping

The six SPINES apply to the common record path. The table defines SKILL eligibility, not guaranteed invocation.

| Field | Applicable skill engines |
|---|---|
| SEQUENCE | ORDER, MAP, TRACE |
| LOCATION | PLACE, NAME, SEE, STATE, MAP |
| MODE | RULE, CHECK, AGREE, CLASH, INFER, PREDICT |
| SOURCE | TRACE, PROVE, NAME, READ |
| RELATION | WORD, DEFINE, READ, OPERATE |
| TARGET | NAME, READ, PLACE, SORT |
| QUANTITY | OPERATE, CALCULATE, GRID, SEE, CHANGE |
| RESULT | CALCULATE, DEDUCE, INFER, PREDICT, CONCLUDE, ACT |
| OBSERVATION | SEE, PROVE, CHECK, COMPARE, DIFFER, STATE |
| CAUSE | WHY, LINK, MAP, DEDUCE, CONCLUDE |

An engine fires only when its approved domain profile enables the position, the field/claim is applicable and the declared preconditions pass. Otherwise it receives an explicit skip outcome. Field mappings do not authorize a new engine or step.

All ten fields remain present. An inapplicable field uses an approved typed sentinel; it is not deleted. `OBSERVATION` uses `UNOBSERVED` when not measured.

### 5.1 Reconciled legacy field-to-engine matrix

The owner-supplied `field_engine_matrix.png` uses legacy engine labels. Those labels have been mapped to the permanent canonical engine identities below. The matrix columns are in canonical engine-ID order, not firing-position order. `PRIME` in the image means the canonical `PACK` SPINE (engine ID `014`); it is not an additional engine. The six SPINES are the common record path and therefore appear for all ten fields. The four ORCS remain whole-record/collection operations and are not field-scoped SKILLS.

The field-mapping validator MUST key every column/mapping by `canonical_engine_id`, not by column index, row index or array position. `canonical_engine_id` is the permanent identity key; `canonical_step_no` is a separate property resolved from the canonical position registry in §4. Validation MUST establish a bijection of exactly 39 unique engine IDs to exactly 39 unique firing positions, verify the ID/name/class tuple against §3, and verify the ID/step tuple against §4. Reordering the serialized rows or columns MUST NOT change the resolved engine identity or firing position.

| Legacy image label | Canonical engine ID | Canonical engine | Class |
|---|---:|---|---|
| INPUT | 001 | RECEIVE | SPINE |
| INGESTION | 002 | REGISTER | SPINE |
| LOSSLESS_CONV | 003 | CONVERT | SPINE |
| DECOMPOSITION | 004 | SPLIT | SPINE |
| TRANSFORMATION | 005 | CHANGE | SKILL |
| PROVENANCE | 006 | TRACE | SKILL |
| DEPENDENCY | 007 | LINK | SKILL |
| EVIDENCE | 008 | PROVE | SKILL |
| INTERPRETER | 009 | READ | SKILL |
| CONTEXT | 010 | PLACE | SKILL |
| DEFINITION | 011 | DEFINE | SKILL |
| OPERATOR | 012 | OPERATE | SKILL |
| LEXICON | 013 | WORD | SKILL |
| PRIME | 014 | PACK | SPINE |
| IDENTIFICATION | 015 | NAME | SKILL |
| CLASSIFIER | 016 | SORT | SKILL |
| GROUPER | 017 | GROUP | ORC |
| INDEXER | 018 | INDEX | ORC |
| ORGANISATION | 019 | ARRANGE | ORC |
| SEQUENCER | 020 | ORDER | SKILL |
| MATRIX | 021 | GRID | SKILL |
| GRAPH | 022 | MAP | SKILL |
| COMPARISON | 023 | COMPARE | SKILL |
| DIFFERENCE | 024 | DIFFER | SKILL |
| DEDUCER | 025 | DEDUCE | SKILL |
| INFERER | 026 | INFER | SKILL |
| CALCULATOR | 027 | CALCULATE | SKILL |
| PREDICTOR | 028 | PREDICT | SKILL |
| CAUSAL | 029 | WHY | SKILL |
| CONCLUSION | 030 | CONCLUDE | SKILL |
| TRUTH_TABLE | 031 | RULE | SKILL |
| VERIFICATION | 032 | CHECK | SKILL |
| CONSISTENCY | 033 | AGREE | SKILL |
| CONFLICT | 034 | CLASH | SKILL |
| OBSERVATION | 035 | SEE | SKILL |
| STATE | 036 | STATE | SKILL |
| ACTION | 037 | ACT | SKILL |
| LEDGER | 038 | LOG | SPINE |
| KNOWLEDGE | 039 | KNOW | ORC |

**Source inspection and comparison:** the uploaded image is 2048 × 716 pixels, 191,825 bytes, SHA-256 `aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2`. Its 39 columns and ten field rows were inspected and compared with §5 after canonicalising the legacy labels. Result: **10/10 field rows match; zero missing and zero extra field-scoped SKILL mappings; 39/39 column labels reconciled**. The first four SPINES, `PACK` and `LOG` appear on every field row, as required by the common record path. This is design-reference reconciliation only. The image is not an executable adapter contract, signed policy artefact, domain activation matrix or runtime qualification result.

## 6. Domains and families

Every atomic claim MUST be assigned exactly one approved domain and one family before domain-dependent middle-slot dispatch. A compound input may contain multiple claims; SPLIT creates atomic claim units with parent/child provenance links. A mixed envelope is not forced into one arbitrary domain.

### 6.1 Canonical 128-domain catalogue

The 128 domain names and 15 family counts below are the owner-ratified v1.0.0 catalogue. Stable identifiers are assigned deterministically in listed order: families `FAM-01` through `FAM-15`; domains `DOM-001` through `DOM-128`. Domain numbering continues across family boundaries and never restarts. Definitions, aliases, classifier precedence and changes are maintained in the signed ontology registry. The catalogue itself is the baseline; the machine-readable registry is a controlled artefact.

| Family | Domains | Count |
|---|---|---:|
| 01 Math & logic | Arithmetic; Algebra; Geometry; Calculus; Statistics; Probability; Number theory; Logic | 8 |
| 02 Physical science | Physics; Chemistry; Astronomy; Astrophysics; Cosmology; Geology; Seismology; Meteorology; Oceanography; Climatology | 10 |
| 03 Life & health | Biology; Medicine; Anatomy; Pharmacology; Genetics; Ecology; Veterinary; Botany; Zoology; Microbiology; Public health; Epidemiology; Nutrition | 13 |
| 04 Measurement & forensics | Metrology; Measurement science; Forensics; Ballistics; Toxicology; Pathology | 6 |
| 05 Law & order | Law; Contracts; Statute; Evidence law; Criminology; Policing; Intelligence | 7 |
| 06 Money | Finance; Accounting; Economics; Markets; Insurance; Tax; Banking | 7 |
| 07 Engineering & computing | Engineering; Civil; Mechanical; Electrical; Software; Computer science; Data; Networking; Security; Robotics; Automation; Telecommunications | 12 |
| 08 Language & arts | Linguistics; Grammar; Translation; Literature; Poetry; Music; Art; Film; Photography; Dance | 10 |
| 09 Time & place | History; Archaeology; Palaeontology; Genealogy; Geography; Cartography; Demography | 7 |
| 10 Everyday & body | Agriculture; Cooking; Sport; Coaching; Physical training | 5 |
| 11 Mind & society | Psychology; Psychiatry; Sociology; Anthropology; Education; Philosophy; Ethics; Religion | 8 |
| 12 Talk & evidence | Gossip; Journalism; Rumour; Testimony; Hearsay; Interview; Social media; Advertising | 8 |
| 13 Built & moved | Warfare; Strategy; Logistics; Navigation; Surveying; Architecture; Construction; Manufacturing; Transport; Aviation; Maritime; Rail; Traffic | 13 |
| 14 Emergencies & industry | Emergency services; Disaster response; Energy; Utilities; Mining; Forestry; Astronautics | 7 |
| 15 Checks & standards | Survey research; Polling; Audit; Compliance; Quality control; Standards; Certification | 7 |
| **Total** | **128 domains across 15 families** | **128** |

#### Stable domain identifiers

The following ID assignment is part of the ratified v1.0.0 baseline and is generated from the catalogue order above.

| Family ID | Family | Domain ID | Domain |
|---|---|---|---|
| FAM-01 | Math & logic | DOM-001 | Arithmetic |
| FAM-01 | Math & logic | DOM-002 | Algebra |
| FAM-01 | Math & logic | DOM-003 | Geometry |
| FAM-01 | Math & logic | DOM-004 | Calculus |
| FAM-01 | Math & logic | DOM-005 | Statistics |
| FAM-01 | Math & logic | DOM-006 | Probability |
| FAM-01 | Math & logic | DOM-007 | Number theory |
| FAM-01 | Math & logic | DOM-008 | Logic |
| FAM-02 | Physical science | DOM-009 | Physics |
| FAM-02 | Physical science | DOM-010 | Chemistry |
| FAM-02 | Physical science | DOM-011 | Astronomy |
| FAM-02 | Physical science | DOM-012 | Astrophysics |
| FAM-02 | Physical science | DOM-013 | Cosmology |
| FAM-02 | Physical science | DOM-014 | Geology |
| FAM-02 | Physical science | DOM-015 | Seismology |
| FAM-02 | Physical science | DOM-016 | Meteorology |
| FAM-02 | Physical science | DOM-017 | Oceanography |
| FAM-02 | Physical science | DOM-018 | Climatology |
| FAM-03 | Life & health | DOM-019 | Biology |
| FAM-03 | Life & health | DOM-020 | Medicine |
| FAM-03 | Life & health | DOM-021 | Anatomy |
| FAM-03 | Life & health | DOM-022 | Pharmacology |
| FAM-03 | Life & health | DOM-023 | Genetics |
| FAM-03 | Life & health | DOM-024 | Ecology |
| FAM-03 | Life & health | DOM-025 | Veterinary |
| FAM-03 | Life & health | DOM-026 | Botany |
| FAM-03 | Life & health | DOM-027 | Zoology |
| FAM-03 | Life & health | DOM-028 | Microbiology |
| FAM-03 | Life & health | DOM-029 | Public health |
| FAM-03 | Life & health | DOM-030 | Epidemiology |
| FAM-03 | Life & health | DOM-031 | Nutrition |
| FAM-04 | Measurement & forensics | DOM-032 | Metrology |
| FAM-04 | Measurement & forensics | DOM-033 | Measurement science |
| FAM-04 | Measurement & forensics | DOM-034 | Forensics |
| FAM-04 | Measurement & forensics | DOM-035 | Ballistics |
| FAM-04 | Measurement & forensics | DOM-036 | Toxicology |
| FAM-04 | Measurement & forensics | DOM-037 | Pathology |
| FAM-05 | Law & order | DOM-038 | Law |
| FAM-05 | Law & order | DOM-039 | Contracts |
| FAM-05 | Law & order | DOM-040 | Statute |
| FAM-05 | Law & order | DOM-041 | Evidence law |
| FAM-05 | Law & order | DOM-042 | Criminology |
| FAM-05 | Law & order | DOM-043 | Policing |
| FAM-05 | Law & order | DOM-044 | Intelligence |
| FAM-06 | Money | DOM-045 | Finance |
| FAM-06 | Money | DOM-046 | Accounting |
| FAM-06 | Money | DOM-047 | Economics |
| FAM-06 | Money | DOM-048 | Markets |
| FAM-06 | Money | DOM-049 | Insurance |
| FAM-06 | Money | DOM-050 | Tax |
| FAM-06 | Money | DOM-051 | Banking |
| FAM-07 | Engineering & computing | DOM-052 | Engineering |
| FAM-07 | Engineering & computing | DOM-053 | Civil |
| FAM-07 | Engineering & computing | DOM-054 | Mechanical |
| FAM-07 | Engineering & computing | DOM-055 | Electrical |
| FAM-07 | Engineering & computing | DOM-056 | Software |
| FAM-07 | Engineering & computing | DOM-057 | Computer science |
| FAM-07 | Engineering & computing | DOM-058 | Data |
| FAM-07 | Engineering & computing | DOM-059 | Networking |
| FAM-07 | Engineering & computing | DOM-060 | Security |
| FAM-07 | Engineering & computing | DOM-061 | Robotics |
| FAM-07 | Engineering & computing | DOM-062 | Automation |
| FAM-07 | Engineering & computing | DOM-063 | Telecommunications |
| FAM-08 | Language & arts | DOM-064 | Linguistics |
| FAM-08 | Language & arts | DOM-065 | Grammar |
| FAM-08 | Language & arts | DOM-066 | Translation |
| FAM-08 | Language & arts | DOM-067 | Literature |
| FAM-08 | Language & arts | DOM-068 | Poetry |
| FAM-08 | Language & arts | DOM-069 | Music |
| FAM-08 | Language & arts | DOM-070 | Art |
| FAM-08 | Language & arts | DOM-071 | Film |
| FAM-08 | Language & arts | DOM-072 | Photography |
| FAM-08 | Language & arts | DOM-073 | Dance |
| FAM-09 | Time & place | DOM-074 | History |
| FAM-09 | Time & place | DOM-075 | Archaeology |
| FAM-09 | Time & place | DOM-076 | Palaeontology |
| FAM-09 | Time & place | DOM-077 | Genealogy |
| FAM-09 | Time & place | DOM-078 | Geography |
| FAM-09 | Time & place | DOM-079 | Cartography |
| FAM-09 | Time & place | DOM-080 | Demography |
| FAM-10 | Everyday & body | DOM-081 | Agriculture |
| FAM-10 | Everyday & body | DOM-082 | Cooking |
| FAM-10 | Everyday & body | DOM-083 | Sport |
| FAM-10 | Everyday & body | DOM-084 | Coaching |
| FAM-10 | Everyday & body | DOM-085 | Physical training |
| FAM-11 | Mind & society | DOM-086 | Psychology |
| FAM-11 | Mind & society | DOM-087 | Psychiatry |
| FAM-11 | Mind & society | DOM-088 | Sociology |
| FAM-11 | Mind & society | DOM-089 | Anthropology |
| FAM-11 | Mind & society | DOM-090 | Education |
| FAM-11 | Mind & society | DOM-091 | Philosophy |
| FAM-11 | Mind & society | DOM-092 | Ethics |
| FAM-11 | Mind & society | DOM-093 | Religion |
| FAM-12 | Talk & evidence | DOM-094 | Gossip |
| FAM-12 | Talk & evidence | DOM-095 | Journalism |
| FAM-12 | Talk & evidence | DOM-096 | Rumour |
| FAM-12 | Talk & evidence | DOM-097 | Testimony |
| FAM-12 | Talk & evidence | DOM-098 | Hearsay |
| FAM-12 | Talk & evidence | DOM-099 | Interview |
| FAM-12 | Talk & evidence | DOM-100 | Social media |
| FAM-12 | Talk & evidence | DOM-101 | Advertising |
| FAM-13 | Built & moved | DOM-102 | Warfare |
| FAM-13 | Built & moved | DOM-103 | Strategy |
| FAM-13 | Built & moved | DOM-104 | Logistics |
| FAM-13 | Built & moved | DOM-105 | Navigation |
| FAM-13 | Built & moved | DOM-106 | Surveying |
| FAM-13 | Built & moved | DOM-107 | Architecture |
| FAM-13 | Built & moved | DOM-108 | Construction |
| FAM-13 | Built & moved | DOM-109 | Manufacturing |
| FAM-13 | Built & moved | DOM-110 | Transport |
| FAM-13 | Built & moved | DOM-111 | Aviation |
| FAM-13 | Built & moved | DOM-112 | Maritime |
| FAM-13 | Built & moved | DOM-113 | Rail |
| FAM-13 | Built & moved | DOM-114 | Traffic |
| FAM-14 | Emergencies & industry | DOM-115 | Emergency services |
| FAM-14 | Emergencies & industry | DOM-116 | Disaster response |
| FAM-14 | Emergencies & industry | DOM-117 | Energy |
| FAM-14 | Emergencies & industry | DOM-118 | Utilities |
| FAM-14 | Emergencies & industry | DOM-119 | Mining |
| FAM-14 | Emergencies & industry | DOM-120 | Forestry |
| FAM-14 | Emergencies & industry | DOM-121 | Astronautics |
| FAM-15 | Checks & standards | DOM-122 | Survey research |
| FAM-15 | Checks & standards | DOM-123 | Polling |
| FAM-15 | Checks & standards | DOM-124 | Audit |
| FAM-15 | Checks & standards | DOM-125 | Compliance |
| FAM-15 | Checks & standards | DOM-126 | Quality control |
| FAM-15 | Checks & standards | DOM-127 | Standards |
| FAM-15 | Checks & standards | DOM-128 | Certification |

### 6.2 Domain and family classification

Classification MUST be deterministic under pinned ontology and classifier versions. It MUST consider the atomic claim's subject, relation, target, context and declared task type. It MUST NOT rely only on a keyword hit, and MUST NOT use the activation matrix to decide the domain.

If multiple domains materially apply, SPLIT the input into atomic claims where possible. If a claim remains genuinely ambiguous, mark it `UNRESOLVED_DOMAIN` and hold it. Do not select an arbitrary domain, assign multiple families to one atomic claim, or let a language model invent an activation profile.

### 6.3 Domain assignment — after PACK, before step 11

ARC ORC assigns each atomic claim its domain and family **after step 10 (PACK) and before step 11 (ORDER)**. This resolves the earlier timing conflict: PACK supplies the structured subject–predicate–object candidate and claim fields needed for classification. The classification operation is an ARC ORC controller checkpoint, not a 40th engine and not an additional firing position.

For Axi0mPr1me v1.0.0, this subject–predicate–object definition supersedes earlier draft wording that used SOURCE for the supplier/origin of a claim. Supplier, author, publisher and evidence-source information remains in external provenance metadata.

The classifier is pinned to a versioned ontology and classifier/ruleset. Its permitted inputs are:

1. the original raw input and exact source span for the claim;
2. the lossless derived representation created by CONVERT;
3. the parsed and resolved outputs of steps 05–10, including the ten-field candidate;
4. declared task type and supplied claim context;
5. the pinned domain ontology and classifier version.

The classifier MUST NOT use the 128 × 24 activation matrix to decide the domain, and MUST NOT use results from steps 11–34 to classify retroactively. It emits one domain/family decision, confidence/ambiguity data, classifier and ontology digests, and reason codes as an auxiliary controller event.

If the evidence supports more than one materially distinct claim, SPLIT must separate them where possible. If one atomic claim remains ambiguous, it receives `UNRESOLVED_DOMAIN` and is held. The system MUST NOT guess or assign multiple domains to one atomic claim.

A held claim does not receive a fabricated domain or matrix row. Its domain-dependent per-claim work is held with reason `CLAIM_HELD_UNRESOLVED_DOMAIN` until an authorised adjudication event and a new ARC run. The four universal mandatory middle-slot controls—ORDER (11), STATE (15), RULE (31) and CHECK (32)—still execute at run level using domain-independent contracts. They may record the held claim's ordering/hold state and structural/policy checks, but MUST NOT imply that the claim has been domain-classified or that domain-specific validation passed. ORDER MUST NOT allocate a committed-record SEQUENCE to a held claim. For other middle positions, held claims receive a per-claim `HELD` sub-result rather than a false domain-based SKIPPED decision. The run-level slot outcome is aggregated across claims; independent classified claims continue. LOG records each hold.

This decision replaces the earlier post-SPLIT/pre-READ proposal.

### 6.4 Family-to-engine activation matrix

The machine-readable activation matrix is a separate controlled artefact with 128 rows and 24 ordered middle-position columns (steps 11–34), giving 3,072 domain/position decisions. For every domain it MUST contain:

- permanent domain ID/name and exactly one family ID;
- exactly 24 ordered middle positions 11–34;
- a `FIRE`/`SKIP` eligibility decision for every middle position;
- the activation condition and field/claim scope;
- activation conditions, preconditions and approved skip reason codes; criticality is read from the separate 39-position table and is not set by the matrix;
- mode/claim-type, measurement, evidence and policy references;
- ruleset/ontology/matrix versions and content digest;
- approver identity, signature, approval date and revocation state.

The activation matrix is applied only after domain assignment. It cannot classify the domain. The 24 middle positions are never compacted or reordered. Steps 01–10 and 35–39 retain their fixed identities and positions; whether a particular position must fire is determined by the approved criticality table, not by an ad hoc matrix override.

A missing, incomplete, stale, unsigned, revoked or invalid matrix MUST block production domain-dependent dispatch and prevent a successful close. The 3,072 FIRE/SKIP values are not present in the source specification and are not invented here. Build and tests may use clearly labelled synthetic fixtures; production runs remain blocked until the complete matrix is populated, tested, approved and signed. The criticality table is separate and takes precedence where a matrix entry conflicts with mandatory or triggered conditional execution.

## 7. Calculation, logic, measurement and checks

### 7.1 OPERATE and CALCULATE

`OPERATE` applies one explicitly named operator. `CALCULATE` evaluates it using the declared arithmetic model. The primitive operators are `+`, `-`, `*` and `/`. Exponentiation, modulo, unit conversion, aggregation and domain-specific operations require separately declared, versioned rules.

- Use exact decimal/rational arithmetic where possible.
- Binary floating point is not authoritative for financial, measurement or evidential quantities.
- Division by zero, overflow, invalid dimensions, missing operands, unsupported operators and non-finite results fail closed.
- Rounding mode and precision MUST be declared before calculation and recorded in external metadata.
- Unit conversion requires a pinned conversion table and compatible dimensions.
- Operator, operands, units, ruleset version and result hash are external metadata.

### 7.2 Truth and reasoning

- MODE 0 uses the declared formal two-valued logic `{TRUE, FALSE}` for classical proof rules.
- MODE 1 uses `{TRUE, FALSE, UNKNOWN}` where evidence may be incomplete. `UNKNOWN` MUST NOT be coerced to TRUE or FALSE.
- DEDUCE returns only conclusions that follow from declared premises and sound rules.
- INFER is defeasible/likely reasoning; its result remains MODE 0.
- PREDICT creates MODE 0 output. Model, version, inputs, horizon, seed and calibration state are external metadata.
- WHY may test a declared causal model or intervention. Simulation is not proof of real-world causation.
- CONCLUDE assembles only supported upstream conclusions and retains uncertainty and conflict.

### 7.3 Quantity constraints

There is no global rule that MODE 1 quantities must be non-negative. CHECK applies the declared quantity kind's constraint. Counts and event totals are generally non-negative; temperature scales, elevation, signed changes, gains/losses and direction-dependent measurements may be negative. Ratios, probabilities, rates and percentages have their own bounded ranges.

Unknown quantity kinds, unapproved units or undefined constraints result in `UNRESOLVED`/hold, not an invented restriction.

### 7.4 RESULT versus OBSERVATION

The comparison method MUST be declared before measurement and bound to the domain, quantity type, method and ruleset. Permitted methods may include exact equality, explicitly permitted normalization, predeclared tolerance, interval/uncertainty comparison, or a versioned logical entailment/contradiction rule.

Tolerance MUST NOT be widened after a mismatch is observed. Overlapping uncertainty intervals do not automatically prove a claim. A match establishes consistency under the selected method; it does not by itself establish source authenticity, method validity or universal truth.

## 8. MODE 0 and MODE 1 — epistemic contract

### 8.1 Mode meanings

| Mode | Name | Definition |
|---|---|---|
| MODE 0 | Thought | Claim, model, hypothesis, plan, opinion, prediction, simulation or derivation not accepted as an empirically verified real-world claim under the applicable protocol. |
| MODE 1 | Reality | Claim submitted to and checked against real-world evidence/observation under the applicable domain rules; it may be verified, rejected or unresolved. |

MODE is immutable. MODE 1 means that the record entered the reality-verification protocol; it does not mean infallible certainty.

### 8.2 Claim-specific mode

A family is not a verdict. The atomic claim's epistemic type controls its initial mode.

- A mathematical derivation may be `PROVED0` under declared axioms without being a world observation.
- The existence and content of a report may be a MODE 1 claim if directly evidenced; the allegation inside it remains a separate claim.
- A song duration, document wording or artifact property may be checked as MODE 1 even when its broad family is language or art.
- A plan, forecast, hypothesis or opinion remains MODE 0 until a distinct record passes the reality protocol.
- A claim in a measurement-heavy family is not automatically MODE 1.

### 8.3 No silent promotion

A MODE 0 record is immutable. A verified outcome is a new MODE 1 record, linked to the earlier MODE 0 claim where applicable. A prediction that later matches an observation remains a prediction record; the observation/outcome is a separate record.

### 8.4 Verdict vocabulary

Verdicts are external metadata bound to record sequence and content hash.

| Mode | Verdict | Meaning |
|---|---|---|
| MODE 0 | SIMULATED0 | Model/simulation/guess not checked against reality. |
| MODE 0 | CONSISTENT0 | Internally consistent with declared premises/other thought records. |
| MODE 0 | PROVED0 | Formally follows from declared axioms/premises; not thereby a world observation. |
| MODE 1 | VERIFIED1 | Passed every applicable approved evidence, provenance, independence, quantity, cause and logging gate. |
| MODE 1 | REJECTED1 | Checked and rejected under the applicable evidence/rules. |
| Any | CONFLICT | Inconsistent with another identified record; conflict is retained, not deleted. |
| Any | UNRESOLVED | Information is insufficient, ambiguous, unavailable or untrusted. |
| MODE 0 | CONTESTED0 | Material contrary evidence or unresolved conflict affects a thought claim. |

`UNVERIFIED`, `SUPERSEDED`, `WITHDRAWN`, `REOPENED`, `HELD` and `REVOKED` are workflow/record/receipt states where defined. They are not additional modes or verdicts.

### 8.5 Promotion restriction

Only a new MODE 1 record can receive `VERIFIED1`, and only after all seven approved promotion gates pass. A MODE 0 record cannot be relabelled in place. A held claim is never a successfully processed claim and MUST NOT produce `VERIFIED1`.

### 8.6 Claim and evidence lifecycle

Lifecycle state is separate from mode, verdict and run status.

- Claim workflow: `RECEIVED` → `PROCESSING` → (`HELD` or `ASSESSED`) → `CLOSED`.
- Record lifecycle: `CURRENT` → `SUPERSEDED` or `WITHDRAWN`. A historical record is never edited in place.
- Evidence receipt lifecycle: `PENDING` → `VALID`, `REJECTED`, `EXPIRED` or `REVOKED`.
- A held claim can move to `ASSESSED` only through an authorised, signed adjudication event. The original hold event remains in history.
- Reopening a closed claim creates a new workflow instance linked to the prior one; it does not rewrite the prior result.

Every transition is append-only, includes actor/authority, timestamp, reason, previous state and policy version, and is validated against the lifecycle transition table. `LIKELY` may be used in explanatory text, but it is not a controlled verdict or lifecycle state.

## 9. Seven-gate MODE 0 → MODE 1 promotion protocol

The gates are sequential at the protocol level and may be fulfilled across multiple ARC runs. They do not reorder the canonical 39 positions.

| Gate | Requirement | Canonical engine | Required receipt/evidence |
|---:|---|---|---|
| 1 — Evidence | A real retrievable observation/artifact exists. | PROVE (008) | Source bytes, source identity, acquisition metadata, source hash and integrity proof. |
| 2 — Match | Evidence supports/refutes the exact claim under a predeclared comparison method. | CHECK (032) | Claim-bound assessment, method, result and evidence references. |
| 3 — Independence | Checker/reviewer and source group satisfy the approved independence policy. | CHECK (032) | Signed reviewer identity, key ID, scope and source-independence assessment. |
| 4 — Amount | Quantity type, sign/range, units, precision and uncertainty satisfy domain rules. | CHECK (032) | Quantity validation receipt and ruleset version. |
| 5 — Cause | CAUSE is NONE or a valid earlier record; asserted causal relation is appropriately supported. | LINK (007) | Earlier sequence existence/hash binding and causal/provenance classification. |
| 6 — New record | A separate MODE 1 ten-field candidate is packed and linked to the original. | PACK (014) | Candidate hash, parent claim reference and promotion manifest. |
| 7 — Logged | Candidate is atomically committed; logs, roots and checkpoint are verified. | LOG (038) | Ledger receipt, event/character chain heads, Merkle inclusion and signed checkpoint. |

### 9.1 Coexistence with the fixed firing order

The seven gates are a cross-run state machine. Evidence capture uses PROVE at position 30 and CHECK at 32; cause validation uses LINK at 18; candidate packing uses PACK at 10; final durable commit uses LOG at 35. Other positions retain their canonical positions and have explicit outcomes. A later receipt cannot retroactively justify an earlier commit.

### 9.2 Receipt binding and replay prevention

Every receipt MUST bind at least: unique receipt ID, original claim hash, candidate hash where applicable, sequence references, source artifact hash, method/ruleset version, issuer principal, key ID, issue/expiry time, revocation status, reviewer independence declaration where relevant and signature. A receipt cannot be transferred to a different claim, changed evidence, changed ruleset or candidate. A plain SHA-256 digest is not an authenticated signature.

### 9.3 Promotion failure

Any failed, expired, revoked, mismatched, replayed or unverifiable receipt blocks promotion. The source MODE 0 record remains unchanged. A failure/hold reason is recorded as external metadata. No `VERIFIED1` is allowed on the basis of missing evidence, an untrusted reviewer, unresolved domain, unresolved cause or unresolved link registry.

## 10. Fifteen-family mode-entry guidance

These are intake examples, not family-level mode assignments.

| Family | Common MODE 0 cases | Common MODE 1 cases | Evidence direction |
|---|---|---|---|
| Math & logic | Conjectures, calculations, formal derivations | Existence/content of proof artifacts; real measured inputs | Formal proof for PROVED0; empirical receipts for real inputs/outputs. |
| Physical science | Hypotheses, models, predictions | Measurements and observed events | Traceable method, calibration and uncertainty. |
| Life & health | Hypotheses, possibilities, proposed interventions | Direct observations/tests and documented events | Appropriate independent source/test and recency policy. |
| Measurement & forensics | Interpretations and reconstructions | Measurements, artifacts and examination results | Preserved artifact, acquisition chain, method and calibration. |
| Law & order | Allegations, interpretations, theories | Existence/content of court or official records | Primary evidence, authority, jurisdiction and effective dates. |
| Money | Forecasts, estimates, proposed transactions | Settled transaction/reconciled account event | Transaction identifiers, source ledger and reconciliation. |
| Engineering & computing | Designs, hypotheses, predicted behaviour | Test result on identified build/configuration | Build hash, test environment, repeatable independent result. |
| Language & arts | Interpretation, opinion, critique | Exact wording, duration, documented artifact properties | Exact artifact evidence; interpretation remains opinion. |
| Time & place | Historical theories and interpretations | Dated primary document or physical find | Provenance, dating method, custody and corroboration. |
| Everyday & body | Plans, estimates, opinions | Direct observed/measured events | Direct observation, source and conditions. |
| Mind & society | Theories, hypotheses, recommendations | Properly recorded survey/observation results | Sampling, method, consent and independent checking. |
| Talk & evidence | Rumour and unverified allegation | Existence of report/interview/post itself | Verify the artifact, not the story it contains. |
| Built & moved | Plans, simulations, forecasts | As-built/as-operated records and observed movement | As-built artifact, event log, inspection evidence. |
| Emergencies & industry | Forecasts and hypothetical scenarios | Actual logged event/measurement | Contemporaneous log, source, timestamp and corroboration. |
| Checks & standards | Assumptions and proposed controls | Actual test/audit/certification result | Versioned criteria, complete result and competent authority. |

## 11. Intelligence layer — no extra fields or engines

| Function | Fields | Canonical engines | Rule |
|---|---|---|---|
| Long-term memory | All ten | LOG (038), KNOW (039) | Append-only records; prior versions retained; hash/Merkle anchored. |
| Working memory | All ten | STATE (036) | Bounded to one active ARC run; closed at run end; digest retained where policy requires. |
| Context memory | LOCATION, SOURCE | PLACE (010), TRACE (006) | Explicitly linked context; inferred context is not treated as fact. |
| Learning | RESULT, OBSERVATION | CHANGE (005), KNOW (039) | Append corrected/new version; never overwrite. |
| Opinion | RESULT | INFER (026) | MODE 0 with uncertainty label; no silent promotion. |
| Self-evaluation | RESULT, OBSERVATION | CHECK (032), AGREE (033), CLASH (034) | Check applicable ledger scope; retain and surface conflicts. |
| Reasoning | All ten | COMPARE, DIFFER, CALCULATE, DEDUCE, INFER, WHY | Apply versioned rules; preserve premises and derivation links. |
| Prediction | RESULT | PREDICT (028) | Always MODE 0 until a separate outcome observation exists. |
| Context awareness | LOCATION, SOURCE, MODE | PLACE (010) | Read context before any state-changing action. |

### 11.1 Determinism

Given identical raw input bytes, canonical input identity/idempotency key, ledger snapshot, sequence allocation, arrival metadata, domain/matrix versions, engine implementations/configuration, ruleset, receipts, policy, environment and clock inputs, Axi0mPr1me is intended to produce the same canonical outputs and event decisions.

Wall-clock time, random identifiers, unpinned models, mutable external sources and changing ledger state are explicit inputs, not magically deterministic. Repeating the same idempotency key and input hash returns the existing result rather than creating a duplicate. Reusing the key with different bytes is rejected.

### 11.2 Learning and forgetting

Learning is versioned append-only correction. Supersession records identify the new record, old record and reason. Retrieval may be restricted under an approved retention policy, but audit events are not silently deleted or rewritten. Legal retention/deletion exceptions require a separate approved, auditable process and MUST NOT be misrepresented as ordinary append-only retention.

## 12. Lossless intake, character integrity, event chains and Merkle proofs

“Tamper-proof” is not an absolute claim. This specification requires tamper evidence and independent verification under a protected key/replica/anchor model. An attacker controlling every key, machine, replica and trust anchor may defeat that model; this residual risk must be disclosed.

### 12.1 Raw input preservation

RECEIVE preserves exact original bytes before parsing, normalization or whitespace change. The raw artifact is immutable and identified by a content hash. CONVERT creates a derived representation, records converter/version and input/output hashes, and proves the required round-trip relation. SPLIT records exact byte spans and, for valid Unicode, character spans for each child, linked to the parent artifact hash.

Invalid UTF-8 is preserved as original bytes. A diagnostic decoded view may be produced but is not the original. No lossy replacement character may be substituted into the preserved source.

### 12.2 Raw-byte hash and character chain

For each raw artifact:

- compute `RAW_BYTES_HASH = SHA256(exact_raw_bytes)`;
- record byte length and declared media/encoding metadata;
- for valid Unicode text, emit a character-chain entry for each Unicode scalar value in original order;
- preserve line endings and do not normalize the raw stream;
- bind run ID, input ID, zero-based index, code point, exact UTF-8 bytes, previous hash and current hash;
- calculate the chain with domain separation, for example `H("AXI0MPR1ME-CHAR-v1\0" || run_id || input_id || index || codepoint || utf8_bytes || previous_hash)`.

Insertion, deletion, substitution, reordering, line-ending change and truncation MUST cause verification failure. Byte integrity and character integrity are checked independently. For non-text bytes, the byte-level integrity chain is authoritative; no character sequence is invented.

### 12.3 Event hash chain

Each ARC event is canonicalized and hashed with domain separation. Its payload binds event type, run ID, step number when applicable, engine identity, implementation version, field scope, outcome, activation decision, input/output state hashes, request/result hashes, referenced log IDs, ruleset/matrix IDs, timestamp metadata and previous-event hash.

`EVENT_HASH = SHA256("AXI0MPR1ME-EVENT-v1\0" || PREVIOUS_EVENT_HASH || CANONICAL_EVENT_BYTES)`.

The event chain covers ARC_OPEN, all 39 step positions, auxiliary controller/per-claim events and ARC_CLOSE in the declared canonical order. Step position is part of the payload. Reordering or deleting a required event breaks verification.

### 12.4 Merkle trees

Maintain separate domain-separated Merkle trees for:

1. canonical ten-field record leaves;
2. ARC/engine event leaves;
3. source/raw-artifact leaves and character-stream roots;
4. evidence, review and promotion receipt leaves.

The algorithm MUST specify leaf/internal-node prefixes, canonical ordering, odd-node/tree-shape rule, sequence range, version and inclusion-proof verification. An RFC 6962-style tree hash or equivalently documented construction may be used. Implementations MUST NOT improvise tree-shape or duplicate-last rules between releases.

A Merkle proof establishes inclusion relative to a root. It does not establish semantic truth or source authenticity.

### 12.5 Signed checkpoints and external anchoring

A checkpoint binds ledger ID, schema/algorithm versions, sequence/event ranges, previous checkpoint hash, event-chain head, character-chain heads, record/artifact/receipt Merkle roots, ARC close hash, time metadata and signing key ID.

The checkpoint MUST be digitally signed by a protected signing key and copied to an independently controlled append-only/WORM or equivalent trust anchor. The public-key registry, rotation, revocation and historical key status must be retained. Without a trusted signature and external anchor, the system may claim hash-chain/Merkle tamper evidence only, not resistance to privileged full-history rewrite.

### 12.6 Concurrency, durability and portability

Sequence allocation, event append, engine-log append and canonical record commit MUST be transactionally serialized. A cross-platform lock/transaction primitive with documented crash behaviour is required. The implementation MUST NOT silently omit interprocess locking on Windows. Every durable append is flushed and read back; recovery distinguishes incomplete writes from committed rows and cannot create a phantom success.

## 13. Evidence, provenance, reviewer identity and trust

### 13.1 Evidence receipt

An evidence receipt binds:

- unique evidence/receipt ID and source artifact hash;
- content/character-chain reference and artifact Merkle proof;
- exact claim hash and relevant quote/span/field reference;
- source identity, canonical locator and acquisition method;
- authority classification and trusted registry version;
- acquisition time, publication/effective time and maximum-age rule where applicable;
- independence group and origin lineage;
- registered method such as `EXACT_SPAN`, `STRUCTURED_FIELD`, `HUMAN_REVIEW` or another approved method;
- semantic result: `SUPPORTS`, `REFUTES`, `INSUFFICIENT`, `CONFLICT` or `UNRESOLVED`;
- issuer principal, signing key ID, signature, receipt hash and revocation state.

A digest or caller-supplied `intact=true` is not proof. Evidence bytes must be read, hashed, claim-bound and checked against trusted method/metadata rules.

### 13.2 Evidence-method limits

The system MUST NOT claim general natural-language entailment when it only has exact-span or narrow structured-field methods. Unsupported methods return `INSUFFICIENT`/`NEEDS_REVIEW`. Model-assisted assessment is advisory and cannot independently issue VERIFIED1. Human review binds to exact claim/source digests, method and reviewer signature.

Publisher, authority, independence group and date metadata are not self-authenticating. They require a trusted registry, authenticated acquisition, trusted attestation or other declared verification. Different URLs or organization names do not automatically establish independent sources.

### 13.3 Independent reviewer

A reviewer is independent only if authenticated by a trusted cryptographic identity, authorized for the domain/review, not the claim author/evidence producer under the approved identity policy, not using the same signing principal/key as the author, and separately evaluated for source-origin independence. The signed review binds exact candidate, claim and evidence digests.

A reviewer label or non-empty string is not authentication. A hash of a review receipt is not a digital signature.

### 13.4 Provenance versus CAUSE

Source lineage, evidence links, data dependencies, derivation references and causal assertions are separate relationship types. Only a declared causal predecessor may populate CAUSE. An evidence source, citation or workflow dependency MUST NOT be inserted into CAUSE merely because it is linked to the claim.

## 14. Security model and threat controls

The system is designed to detect accidental corruption, untrusted input, replay, partial writes, unauthorized promotion, silent record mutation and post-checkpoint tampering. It cannot guarantee security when all privileged identities, keys, hosts, replicas and anchors are compromised.

Required controls:

1. **Authentication:** authenticated operator, reviewer, engine and release-signing principals.
2. **Authorization:** least-privilege scopes for intake, evidence, approval, promotion, actions, key management and audit.
3. **Separation of duties:** the claim author cannot approve their own MODE 0→MODE 1 promotion.
4. **Signed receipts:** source, review and promotion receipts use trusted signatures, not self-hashes alone.
5. **Replay prevention:** unique receipt/run IDs, input idempotency keys, sequence reservation and expiry/revocation checks.
6. **Append-only history:** correction uses new record/version and supersession event.
7. **Integrity:** raw-byte digest, character chain, per-engine logs, global event chain and Merkle roots.
8. **External anchor:** signed checkpoints outside the writable ledger's trust boundary.
9. **Concurrency:** cross-platform transactional locking and durable atomic writes.
10. **Confidentiality:** encryption in transit/at rest; secrets and private keys never appear in record fields, logs or source files.
11. **Input safety:** path confinement, safe parsing, no execution of inspected input, bounded parsing and resource limits.
12. **Audit:** every state-changing/security-relevant action records actor, policy, request and result.
13. **Recovery:** backups, signed checkpoints, restore verification and documented key-compromise response.
14. **Fail closed:** missing keys, invalid signatures, stale/revoked receipts, bad hashes, missing chain entries or mismatched registries block success/promotion.

Cryptographic algorithms are versioned. Algorithm migration creates new signed checkpoints and preserves old proof material; it does not rewrite old record content.
## 15. ARC ORC — canonical dispatcher and lifecycle

ARC ORC is the sole controller authorized to open, dispatch, verify and close a canonical run. It MUST derive the result from persisted evidence, not an in-memory flag or arbitrary caller-supplied plan.

### 15.1 Responsibilities and sequencing

ARC ORC MUST apply a two-stage validation sequence. Static request and artefact checks occur before ARC_OPEN. Claim-specific domain assignment occurs only after PACK at step 10 and before ORDER at step 11.

Every request MUST declare an execution profile: `PRODUCTION` or `TEST_ONLY`. This profile is an authority-controlled environment boundary, not a caller-selectable way to bypass production checks. `PRODUCTION` requires the complete signed, current and trusted controlled-artefact set. `TEST_ONLY` may use explicitly marked synthetic fixtures and test doubles only inside an isolated test namespace/store. A TEST_ONLY run MUST identify every fixture in its envelope and events, MUST NOT write to the canonical production ledger, MUST NOT allocate a production SEQUENCE, MUST NOT create a production MODE 1 record, and MUST NOT produce `VERIFIED1`. A test fixture, test key, simulated signature or synthetic matrix MUST never be accepted as a production artefact.

**Pre-open validation — no run exists yet.** Before allocating a run ID or persisting ARC_OPEN, ARC ORC MUST:

1. validate request syntax, request schema, execution mode, caller identity, authorisation, idempotency key and input-envelope boundaries;
2. validate the exact record/schema versions and the canonical 39-engine identity/position registry;
3. validate the complete one-to-one 39-entry engine binding manifest and adapter contracts for the declared profile; a TEST_ONLY manifest may bind only isolated fixture engines and MUST be rejected in PRODUCTION;
4. for PRODUCTION, verify that the signed 128-domain/15-family ontology and classifier artefacts are present, current, structurally valid and trusted; for TEST_ONLY, verify a schema-valid synthetic ontology/fixture set marked non-production;
5. for PRODUCTION, verify the complete signed 39-position criticality artefact and 128 × 24 activation matrix, including signer authority, effective dates, schema versions, digests and non-revoked/current status; for TEST_ONLY, accept only isolated synthetic fixtures that cannot be promoted or used by production dispatch;
6. verify every other controlled artefact required by the request, including applicable vocabularies, evidence policies and authority/key configuration, under the declared profile; and
7. reject the request before opening a run if any mandatory check for that profile fails.

A pre-open rejection MUST produce a typed system-level diagnostic with `phase=PRE_OPEN`, `arc_open=false` and `canonical_mutation=false`. It is not an ARC run, has no 41-slot lifecycle, receives no ARC run status, and MUST NOT allocate a permanent record SEQUENCE. The diagnostic may be retained in the separately governed operational audit journal. The absence of that journal MUST NOT convert rejection into success.

Every such diagnostic MUST be written, when journalling is available, under the separate operational namespace `OPS/PREOPEN` with `event_type=PRE_OPEN_REJECTED` and a unique `diagnostic_id` beginning `PREOPEN-`. It MUST NOT contain or allocate an `arc_run_id`. Every opened ARC run MUST use an `arc_run_id` beginning `ARC-`. The prefixes and namespaces are disjoint; validators MUST reject prefix crossover, identifier collision or an attempt to represent a `PREOPEN-` diagnostic as `ARC_OPEN`, an ARC run, or an UNSEALED run.

**Post-preflight run opening and execution.** Only after preflight succeeds may ARC ORC:

1. allocate a unique run ID and bind the raw-input hash, ledger snapshot, idempotency key, schema/ruleset versions and exact controlled-artefact IDs/digests;
2. persist ARC_OPEN and read it back;
3. re-verify the exact pinned artefact bytes and trust state before step 01, preventing a time-of-check/time-of-use substitution;
4. dispatch only positions 01–39 in canonical order, representing each position exactly once in the expected lifecycle manifest;
5. resolve every FIRED position to the exact approved implementation identity/version and enforce its input, field-scope, precondition and state-transition contract;
6. bind logs, input/output hashes, receipts and per-claim decisions to the current ARC ID, claim and slot;
7. after step 10 PACK has completed and before step 11 ORDER begins, classify each atomic claim, bind its verified domain/family and selected matrix row, or place it in `HELD` when classification is unresolved; and
8. verify the complete persisted lifecycle, chains, proofs, receipts and close evidence, persist/read back ARC_CLOSE_AND_VERIFY, and return only the independently derived persisted outcome.

A controlled-artefact or trust failure discovered after ARC_OPEN is a run-level fail-closed condition: ARC ORC MUST stop further execution, record remaining positions as ABORTED where persistence remains trustworthy, and attempt a verifiable failure close. If that close cannot be persisted and independently verified, the run is UNSEALED. Domain assignment remains after PACK and before ORDER; it MUST NOT be performed during pre-open validation or moved to an earlier firing position.

### 15.2 Required lifecycle positions and event structure

Every opened ARC run has an expected 41-position top-level lifecycle layout:

- one `ARC_OPEN`;
- 39 step positions, exactly `01` through `39` in order;
- one `ARC_CLOSE_AND_VERIFY`.

The count 41 refers to the expected top-level lifecycle layout, not the total number of event-chain records. Auxiliary controller events, domain decisions, per-claim results, evidence receipts, per-field sub-invocations and security events may add event-chain records. They MUST be typed, linked to the run/claim/slot, and MUST NOT be counted as extra canonical lifecycle positions.

A validly sealed run MUST contain exactly 41 persisted and independently verified top-level lifecycle positions: ARC_OPEN, all 39 canonical positions, and ARC_CLOSE_AND_VERIFY. The 41-position layout is an expectation for every opened run, not a claim that every attempted run closes successfully. An UNSEALED run has an incomplete or invalid lifecycle and MUST NOT be reported as having 41 valid lifecycle events. A missing, corrupt, incomplete or untrusted close attempt does not satisfy ARC_CLOSE_AND_VERIFY and MUST NOT be counted as the valid 41st event. Any bytes from an invalid close attempt MUST be retained as separate auxiliary recovery evidence, not represented as a valid close event. A validly persisted FAILED or PARTIAL run still has all 41 verified lifecycle positions.

`ARC_OPEN` binds run ID, input identity/hash, idempotency key, mode, claim references, domain/family status, classifier and matrix versions/digests, schema version, engine registry digest, ruleset/policy versions, sequence reservation, prior checkpoint/root references and controller version.

The bound run ID MUST be stored as `arc_run_id` and MUST use the `ARC-` namespace defined in §15.1. It is distinct from any operational diagnostic ID.

Each step record binds step number, canonical engine ID/name, implementation binding/version, activation and criticality decision, one slot outcome, approved skip/failure reason, ordered field/per-claim sub-decisions, before/after state hashes, input/output hashes, log IDs/hashes and event-chain references.

`ARC_CLOSE_AND_VERIFY` binds the 39 outcomes, fired/skipped/failed/aborted counts, final status, final state hash, log references, ledger head, character-chain heads, event-chain head, Merkle roots/proofs, receipt references, checkpoint signature/key ID and verification result.

### 15.3 Dispatch algorithm

```text
PREFLIGHT_VERIFY_REQUEST_IDENTITY_AUTHORIZATION_SCHEMA_AND_EXECUTION_PROFILE()
if execution_profile == PRODUCTION:
    PREFLIGHT_VERIFY_SIGNED_ONTOLOGY_39_BINDINGS_CRITICALITY_MATRIX_AND_TRUST()
else if execution_profile == TEST_ONLY:
    PREFLIGHT_VERIFY_ISOLATED_SYNTHETIC_FIXTURES_AND_TEST_DOUBLES()
    ASSERT_NO_ACCESS_TO_PRODUCTION_LEDGER_OR_PROMOTION()
else:
    REJECT_UNKNOWN_EXECUTION_PROFILE()
if preflight_failed:
    WRITE_PRE_OPEN_DIAGNOSTIC(namespace="OPS/PREOPEN", event_type="PRE_OPEN_REJECTED", diagnostic_id="PREOPEN-<opaque-unique-token>", arc_run_id=null)
    RETURN_REJECTED_WITHOUT_ARC_OPEN_OR_CANONICAL_MUTATION()

arc_run_id := ALLOCATE_ARC_RUN_ID(prefix="ARC-")
run_envelope := BIND_ARC_RUN_ENVELOPE(arc_run_id, INPUT_LEDGER_SNAPSHOT, IDEMPOTENCY_KEY, EXECUTION_PROFILE, EXACT_ARTEFACT_DIGESTS)
OPEN_AND_PERSIST(run_envelope)
VERIFY_READBACK(ARC_OPEN)
REVERIFY_EXACT_PINNED_ARTEFACT_BYTES_AND_TRUST_STATE()
if pinned_artefact_reverification_failed:
    STOP_AND_ATTEMPT_VERIFIABLE_FAILURE_CLOSE()
    RETURN_PERSISTED_FAILED_OR_UNSEALED_OUTCOME()

state := initial_state_hash
mandatory_failure := false

for step in 01..39:
    if step == 11:
        assert step_10_PACK_is_persisted_and_verified
        for atomic_claim in run_claims:
            CLASSIFY_DOMAIN_AFTER_PACK_BEFORE_STEP_11(atomic_claim)
            if classification is unresolved or ambiguous:
                mark atomic_claim HELD with CLAIM_HELD_UNRESOLVED_DOMAIN
                do not look up or invent a domain-matrix row
            else:
                bind the approved domain and family
                bind and validate the exact signed 24-position profile for that domain
                if the required signed row is absent, invalid or inconsistent:
                    trigger a run-level fail-closed controller condition

    binding := CANONICAL_BINDING[step]
    criticality := SIGNED_CRITICALITY_TABLE[step]
    per_claim_results := []

    if mandatory_failure or controller_stop_condition:
        run_level_outcome := ABORTED
    else:
        for atomic_claim in run_claims:
            if atomic_claim is HELD and step not in {11, 15, 31, 32}:
                per_claim_results.append(HELD(CLAIM_HELD_UNRESOLVED_DOMAIN))
                continue
            if atomic_claim is HELD and step in {11, 15, 31, 32}:
                evaluate only the domain-independent control contract
                retain the claim-level HELD state
                continue
            activation := SIGNED_DOMAIN_PROFILE[atomic_claim.domain][step]
            evaluate trigger, activation and preconditions
            execute or record a reasoned per-claim skip
            append the per-claim result

        run_level_outcome := AGGREGATE_SLOT(step, criticality, per_claim_results)
        if a mandatory/triggered-conditional failure occurred:
            mandatory_failure := true

    APPEND_AND_VERIFY_SLOT_EVENT(step, run_level_outcome, per_claim_results,
                                 state, output_state, logs)
    state := output_state

VERIFY_ALL_39_POSITIONS_AND_AUXILIARY_EVENT_REFERENCES()
VERIFY_CLAIM_RESULTS_AND_APPLY_AGGREGATION_RULES()
VERIFY_CLOSE_INTEGRITY_AND_SEAL()
DERIVE_EXECUTION_OUTCOME_FROM_PERSISTED_EVIDENCE()
PERSIST_AND_READBACK_ARC_CLOSE_AND_VERIFY()
RETURN_PERSISTED_OUTCOME()
```

A caller-supplied plan MUST NOT replace the canonical list. A sub-plan may provide inputs or ordered field/claim work only when validated against the fixed binding table, approved matrix and policy. The domain-classification operation in this algorithm is an auxiliary controller event between the completed step 10 slot and the step 11 slot; it is not a 40th engine or a firing position.

### 15.4 Per-claim decisions and run-level aggregation

A run may contain one or more atomic claims. Each claim has a stable claim ID, source span, parent/child links, domain decision, ten-field candidate/record reference, per-claim slot results, evidence links, verdict/workflow state and reason codes. `HELD` is a per-claim workflow/sub-result, not a fifth run-level slot outcome. These are sub-decisions, not extra firing positions.

Each canonical step still has exactly one run-level slot outcome. The aggregation rule is deterministic:

1. Evaluate applicability and outcome for each claim independently.
2. If any claim fails a MANDATORY or triggered CONDITIONAL operation, the slot outcome is `FAILED` and ARC ORC begins run-stopping failure handling.
3. If all affected claims are aborted because an earlier run-stopping failure occurred, the slot outcome is `ABORTED`.
4. If any claim fails an OPTIONAL operation, the slot outcome is `FAILED`; the run becomes PARTIAL if integrity remains trustworthy and no mandatory control is compromised.
5. Otherwise, if at least one eligible claim fired the engine successfully, the slot outcome is `FIRED`; claim-level skipped and held results remain attached to the slot event.
6. Otherwise, if no claim was eligible to fire and all per-claim results are skipped or held, the slot outcome is `SKIPPED`, with the complete per-claim reason list. The aggregate reason distinguishes `ALL_CLAIMS_SKIPPED` from `ALL_CLAIMS_HELD_OR_NOT_APPLICABLE`.

A held claim is not a run-stopping failure. Its domain-dependent per-claim operations remain `HELD`; the four universal mandatory controls at positions 11, 15, 31 and 32 still execute at run level and preserve its hold/structural state. Independent classified claims may continue. A mandatory/conditional failure is run-stopping: remaining run-level slots are ABORTED in canonical order. An OPTIONAL failure does not stop unrelated processing unless it compromises integrity, security or a mandatory control.

A claim may end with a terminal verdict of `VERIFIED1`, `REJECTED1`, `PROVED0`, `CONSISTENT0`, `SIMULATED0`, `CONTESTED0`, `CONFLICT` or `UNRESOLVED`. A terminal `UNRESOLVED` verdict means the assessment is finished but inconclusive; it does not by itself make the run PARTIAL. A claim in `HELD` has not reached a terminal assessment and therefore satisfies the single run-level PARTIAL predicate defined in §15.6; it does not create an additional status transition.

This algorithm is the ratified v1.0.1 aggregation baseline and is to be implemented with explicit test vectors for mixed claims, mixed skips, optional failure, mandatory failure, held claims, duplicate claims and empty/inapplicable claim sets.

### 15.5 Close-record integrity and seal verification

Before a close is trusted, ARC ORC MUST re-read persisted data and independently recompute:

- ARC_OPEN hash and input binding;
- all 39 unique, ordered position identities;
- exact step/engine mapping and implementation versions;
- no missing, duplicate, reordered or extra canonical step positions;
- correct slot outcome and valid skip/failure/abort reason;
- every fired engine log's ownership by this ARC/claim/slot;
- field/claim sub-decision linkage and state hashes;
- raw-byte, character and event chains;
- record/artifact/evidence/receipt Merkle proofs;
- receipt signatures, claim binding, reviewer identity, expiry and revocation;
- signed domain profile, criticality table and binding manifest;
- final status derivation from persisted outcomes;
- checkpoint signature and external anchor acknowledgement where required.

A close is trusted only after its complete payload is persisted, read back and verified. A caller-supplied seal hash is not accepted as proof.

### 15.6 Execution outcomes

| Status | Meaning | Derivation |
|---|---|---|
| `COMPLETE` | The run finished under the approved execution rules. | All 39 slots represented and verified; all mandatory and triggered conditional work succeeded; no claims remain HELD; required integrity and policy checks pass. A terminal UNRESOLVED or REJECTED verdict does not prevent COMPLETE. |
| `PARTIAL` | The run closed reliably but some work remains incomplete or non-critical. | At least one claim is HELD, or an OPTIONAL operation failed, or an expressly permitted non-critical omission occurred; close integrity passes. |
| `FAILED` | Execution failed under a mandatory/triggered conditional requirement, or a safety/security/integrity control failed, and a trustworthy failure close was persisted. | Failure reason and all remaining ABORTED slots are persisted; close payload and its integrity checks pass. |
| `UNSEALED` | No trustworthy 41-position lifecycle and close can be established. | A required lifecycle position is missing/invalid, or the close is missing, unreadable, corrupt, incomplete, signature-invalid or fails independent read-back verification. The run has no valid 41-event seal. |

A valid persisted failure close with all 41 lifecycle positions independently verified is FAILED, not UNSEALED. A validly sealed incomplete outcome is PARTIAL. A missing, invalid or untrustworthy lifecycle/close is UNSEALED, not FAILED or COMPLETE; an invalid close attempt is preserved only as separate recovery evidence and does not count as a valid close event. `PARTIAL`, `FAILED` and `UNSEALED` cannot create VERIFIED1. A run with a held claim is PARTIAL; the held claim cannot be promoted. Independent claims in the same run may continue. A mandatory or triggered conditional failure stops subsequent run-level execution and marks remaining slots ABORTED.

Run status MUST be derived exactly once after close-integrity evaluation, using this precedence:

1. `UNSEALED` if the required lifecycle or close cannot be independently verified.
2. `FAILED` if the lifecycle is validly sealed and a MANDATORY/triggered-CONDITIONAL failure or a trust-invalidating run-level failure is recorded.
3. `PARTIAL` if the lifecycle is validly sealed, no FAILED condition applies, and at least one claim is `HELD`, an OPTIONAL operation failed, or an approved non-critical omission remains.
4. `COMPLETE` otherwise, only when all required work and integrity checks pass and no claim remains `HELD`.

The `HELD` predicate is Boolean: one or more held claims yield one PARTIAL run status. The number of held claims or held per-claim slot results MUST NOT cause repeated status transitions or additive PARTIAL counts. An OPTIONAL slot may have slot outcome `FAILED` while the validly sealed run status is `PARTIAL`; slot outcome and run status are distinct fields.

### 15.7 Close-integrity verification versus execution-outcome evaluation

These are separate decisions. Close-integrity verification determines whether the persisted close and referenced evidence can be trusted. Execution-outcome evaluation derives COMPLETE, PARTIAL or FAILED from verified slot results, criticality, activation, claim aggregation and hold status. A close-integrity failure yields UNSEALED; a validly sealed required execution failure yields FAILED; an allowed incomplete result yields PARTIAL.

### 15.8 Failure propagation and recovery

When a MANDATORY or triggered CONDITIONAL failure occurs, ARC ORC stops run-level engine execution and records ABORTED for every remaining slot in the original order. It retains all failure evidence and attempts to persist a failure close. An OPTIONAL failure is recorded and processing may continue if no mandatory safety, security or integrity control is compromised. A held claim is isolated: that claim's remaining domain-dependent per-claim work remains `HELD`, not falsely labelled `SKIPPED`, while independent classified claims may continue. If the failure close itself cannot be persisted/read back/verified, the run is UNSEALED. No failure may be reclassified as a skip after the fact.

Crash recovery MUST reconstruct from persisted evidence. Missing or partial writes are not promoted to success. Recovery may append a new recovery event but does not rewrite history. A run with unresolved chain gaps remains UNSEALED until a separately approved recovery policy permits a verifiable closure.

### 15.9 Execution mode: COMMIT or DRY_RUN

`COMMIT` and `DRY_RUN` are request execution modes, not run statuses. They are separate from the `PRODUCTION` / `TEST_ONLY` execution profile.

- `COMMIT` may write canonical records and promotion results only in a PRODUCTION profile and only subject to all required artefacts and gates. A TEST_ONLY commit is restricted to its isolated fixture store and is never a canonical production commit.
- `DRY_RUN` executes and reports the same validation plan without committing canonical records, assigning a permanent record sequence or promoting MODE 0 to MODE 1. A separately governed audit journal may retain the run evidence; it must be clearly distinguished from the canonical record ledger.
- A TEST_ONLY profile cannot be upgraded to PRODUCTION within a run. A new request must pass production preflight and open a new ARC run with production artefact digests.

Both modes derive one of COMPLETE, PARTIAL, FAILED or UNSEALED. A DRY_RUN result is never a committed record and can never produce VERIFIED1.

## 16. Deterministic event, state and error model

Every engine contract defines canonical ID/name, implementation version, input/output schemas, preconditions, postconditions, allowed state transition, side effects, error codes, determinism class, field scope and evidence requirements.

No engine may read ambient mutable state without binding its snapshot/version into the run envelope. Network requests, filesystem writes and external actions require explicit authorization, bounds and audit events. A model/heuristic/prediction adapter is non-deterministic unless all model, version, parameters, context, seed and runtime inputs are pinned and output determinism has been demonstrated.

### 16.1 Minimum error catalogue

The exact error catalogue is versioned. It MUST include at least:

- Intake: `INPUT_EMPTY`, `INPUT_ENCODING_INVALID`, `LOSSLESS_CHECK_FAILED`, `INPUT_TOO_LARGE`, `INPUT_MEDIA_UNSUPPORTED`.
- Domain: `DOMAIN_UNKNOWN`, `DOMAIN_AMBIGUOUS`, `FAMILY_MISMATCH`, `CLASSIFIER_UNAVAILABLE`, `MATRIX_MISSING`, `MATRIX_INVALID`, `MATRIX_SIGNATURE_INVALID`, `CRITICALITY_POLICY_MISSING`.
- Binding: `ENGINE_BINDING_MISSING`, `ENGINE_BINDING_DUPLICATE`, `ENGINE_ID_MISMATCH`, `ENGINE_VERSION_UNPINNED`, `ENGINE_CONTRACT_VIOLATION`.
- Lifecycle: `STEP_OUT_OF_ORDER`, `STEP_DUPLICATE`, `STEP_MISSING`, `STEP_EXTRA`, `STEP_PRECONDITION_FAILED`, `STEP_ABORTED`, `SKIP_REASON_INVALID`.
- Record: `FIELD_COUNT_INVALID`, `FIELD_VALUE_INVALID`, `RELATION_UNKNOWN`, `SEQUENCE_NOT_MONOTONIC`, `CAUSE_NOT_EARLIER`, `CAUSE_NOT_FOUND`, `RECORD_HASH_MISMATCH`.
- Quantity: `QUANTITY_TYPE_UNKNOWN`, `UNIT_MISMATCH`, `DIVISION_BY_ZERO`, `CALCULATION_NON_FINITE`, `MEASUREMENT_TOLERANCE_UNDECLARED`.
- Evidence: `EVIDENCE_MISSING`, `EVIDENCE_HASH_MISMATCH`, `EVIDENCE_SIGNATURE_INVALID`, `EVIDENCE_STALE`, `EVIDENCE_METHOD_UNSUPPORTED`, `EVIDENCE_NOT_SUPPORTING`.
- Review: `REVIEWER_UNAUTHENTICATED`, `REVIEWER_NOT_INDEPENDENT`, `REVIEWER_SCOPE_INVALID`, `RECEIPT_REPLAYED`, `RECEIPT_REVOKED`.
- Integrity: `LOG_MISSING`, `LOG_HASH_MISMATCH`, `CHARACTER_CHAIN_MISMATCH`, `EVENT_CHAIN_MISMATCH`, `MERKLE_PROOF_INVALID`, `CHECKPOINT_SIGNATURE_INVALID`, `EXTERNAL_ANCHOR_MISSING`.
- ARC: `ARC_OPEN_MISMATCH`, `ARC_CLOSE_MISMATCH`, `ARC_SEAL_READBACK_FAILED`, `ARC_UNSEALED`, `PROMOTION_GATE_FAILED`, `IDEMPOTENCY_CONFLICT`.
- Pre-open/audit namespace: `PRE_OPEN_REJECTED`, `PRE_OPEN_AUDIT_WRITE_FAILED`, `AUDIT_NAMESPACE_INVALID`, `DIAGNOSTIC_ID_INVALID`, `ARC_RUN_ID_NAMESPACE_INVALID`, `DIAGNOSTIC_ID_COLLISION`.
- Governance: `APPROVAL_MISSING`, `AUTHORITY_UNRESOLVED`, `KEY_NOT_TRUSTED`, `KEY_REVOKED`, `POLICY_VERSION_UNAPPROVED`, `CLAIM_AGGREGATION_UNDEFINED`, `HELD_CLAIM_UNRESOLVED`.

The namespace validator MUST require every `PRE_OPEN_REJECTED` operational diagnostic to use `OPS/PREOPEN`, a `PREOPEN-` `diagnostic_id`, and no `arc_run_id`; every opened run MUST use an `ARC-` `arc_run_id`. It MUST reject prefix crossover and diagnostic/run-ID collisions. A failed operational-journal write returns `PRE_OPEN_AUDIT_WRITE_FAILED` and MUST NOT open an ARC run. An unknown error code is treated as `ENGINE_CONTRACT_VIOLATION` and fails closed. New codes require a versioned registry revision and tests.

### 16.2 Status vocabulary is not an outcome shortcut

`PASS`, `FAIL`, `NOT_TESTED`, `NOT_PROVED`, `UNKNOWN`, `CONFLICT`, `NOT_AVAILABLE` and `PARTIAL` describe evidence/test status. They do not replace ARC execution statuses or record verdicts. A report MUST NOT map NOT_TESTED to PASS or omit it from a summary.

## 17. Canonical engine-to-implementation binding

The implementation binding is a controlled manifest, not an inference from names or directory structure. A proposed 10-PRIME-39 crosswalk is preserved below for compatibility analysis. It is not evidence that the present live dispatcher enforces it.

The binding manifest MUST represent each canonical engine as an object keyed by the explicit `canonical_engine_id`, with the corresponding `canonical_step_no` stored as a separate required field. The validator MUST build lookup maps from these explicit keys, reject duplicate/missing/extra IDs and positions, and compare the resulting one-to-one pairs with §§3–4. It MUST NOT treat the manifest's row number, array index, display order or sorted position as either engine identity or firing order. A valid binding check therefore proves a 39-entry identity/position bijection, not merely 39 rows.

| Step | Canonical ID | Engine | Proposed implementation class | Required adapter contract |
|---:|---:|---|---|---|
| 01 | 001 | RECEIVE | `InputIntake` | Preserve exact bytes before normalization; expose raw hash/capture reference. |
| 02 | 002 | REGISTER | `ExternalHarvest` | Assign input ID/arrival metadata; output starts UNVERIFIED. |
| 03 | 003 | CONVERT | `LosslessConversion` | Prove byte/text round-trip; retain original. |
| 04 | 004 | SPLIT | `Decomposition` | Ordered atomic parts with parent hash and exact source spans. |
| 05 | 009 | READ | `IngestParser` | Deterministic parser/grammar version. |
| 06 | 013 | WORD | `LexiconResolver` | Versioned vocabulary; ambiguity remains unresolved. |
| 07 | 011 | DEFINE | `DefinitionRegistry` | Versioned definitions; no silent rewrite. |
| 08 | 015 | NAME | `EntityIdentifier` | Stable identity; ambiguous text alone is insufficient. |
| 09 | 010 | PLACE | `LocationResolver` | Deterministic location/context; unresolved values held. |
| 10 | 014 | PACK | `RowBuilder` | Exactly ten fields, fixed order/types, validated candidate. |
| 11 | 020 | ORDER | `SequenceEnforcer` | Monotonic sequence; allocator owns assignment. |
| 12 | 022 | MAP | `GraphOps` | Deterministic graph operations. |
| 13 | 021 | GRID | `MatrixOps` | Deterministic matrix operations. |
| 14 | 035 | SEE | `ObservationLog` | Observation with external evidence; zero distinct from unobserved. |
| 15 | 036 | STATE | `StateTracker` | Bounded run state; hash every transition. |
| 16 | 037 | ACT | `ActionEngine` | Pre-authorized, scoped, idempotent actions; dry-run/rollback as applicable. |
| 17 | 006 | TRACE | `ProvenanceRecorder` | Exact source-log references and hashes. |
| 18 | 007 | LINK | `DependencyTracker` | Validate dependency and CAUSE rules. |
| 19 | 005 | CHANGE | `RevisionController` | New version/supersession event; never edit old record. |
| 20 | 016 | SORT | `ClassificationEngine` | Versioned classification; domain conflicts held. |
| 21 | 023 | COMPARE | `RowComparator` | Typed comparison with predeclared policy. |
| 22 | 024 | DIFFER | `StructuralDiff` | Lossless deterministic difference. |
| 23 | 012 | OPERATE | `RestrictedArithmetic` | Declared operators and validated operands. |
| 24 | 027 | CALCULATE | `AggregationCalc` | Exact/declared arithmetic and deterministic rounding. |
| 25 | 025 | DEDUCE | `SoundDeduction` | Sound derivation from explicit premises/rules. |
| 26 | 026 | INFER | `DefeasibleInference` | Defeasible output remains MODE 0. |
| 27 | 028 | PREDICT | `Predictor` | MODE 0 forecast; uncalibrated model cannot be labelled calibrated. |
| 28 | 029 | WHY | `CausalSim` | Declared model/intervention; simulation is not proof. |
| 29 | 030 | CONCLUDE | `ConclusionRegistry` | Assemble supported results; retain uncertainty/conflict. |
| 30 | 008 | PROVE | `EvidenceAttestor` | Upgrade from self-hash to signed, source-aware attestation. |
| 31 | 031 | RULE | `TruthTable` | Pin rule version and mode semantics. |
| 32 | 032 | CHECK | `PrimeValidator` | Structural/value/gate checks plus signed receipt/reviewer verification. |
| 33 | 033 | AGREE | `KnowledgeConsistency` | Compare records; never discard contradiction. |
| 34 | 034 | CLASH | `ConflictDetector` | Append conflict finding with record references. |
| 35 | 038 | LOG | `AppendLedger` | Atomic append-only commit with cross-platform locking, chains, Merkle and checkpoint write-through. |
| 36 | 017 | GROUP | `GroupingStore` | Deterministic grouping; retain membership provenance. |
| 37 | 018 | INDEX | `DerivedIndex` | Rebuildable, hash-verified index. |
| 38 | 019 | ARRANGE | `Hierarchy` | Deterministic acyclic arrangement; preserve parent links. |
| 39 | 039 | KNOW | `KnowledgeStore` | Append-only versions/supersession; never mutate historical values. |

### 17.1 Support components

Support components may include orchestration, context, indexing, memory, evidence routing, verification authority, hashing, export, portability, parsing and transformation helpers. Their existence does not create additional canonical identities. The exact support-class inventory is registry-version-specific and MUST be captured in the binding manifest; stale lists MUST NOT be treated as current evidence.

### 17.2 Binding qualification requirements

A mapping is design-level only until all of the following pass against the actual dispatcher and persistent storage:

- every canonical identity resolves to exactly one approved adapter/version;
- no support class is dispatched as an extra canonical step;
- each adapter passes its input/output and side-effect contract;
- the dispatcher enforces canonical position order and exactly-one slot event;
- skip, failure and abort paths are persisted correctly;
- all slot logs/events bind to the owning ARC and claim;
- close verification derives status from persisted evidence;
- a signed registry/binding digest is recorded in ARC_OPEN.

The historical 10-PRIME-39 implementation review identified gaps in arbitrary plan dispatch, ARC sealing from caller-supplied log IDs, textual reviewer labels, self-hashed receipts, POSIX-only locking, mutable knowledge writes and evidence-source authentication. These are historical observations, not a current code review of every later revision. They remain release risks until re-tested against the exact release candidate.

## 18. Mandatory acceptance and regression suite

Acceptance tests MUST run against the real registered implementations, dispatcher, ARC persistence layer, ledger and supported operating systems. Mock-only tests are insufficient for live runtime claims. Each test records test ID, environment, input, expected result, actual result, artifact hash, run ID, source commit, policy/registry digests and evidence location.

### 18.1 Registry and binding tests

1. Registry contains the exact 39 canonical identities/names and no duplicate canonical ID.
2. Each canonical binding resolves to an approved implementation class/version.
3. Every mapped class instantiates and satisfies its declared input/output contract.
4. Supporting classes are not dispatched as independent canonical slots.
5. Missing, duplicate, renamed, stale-version or unexpected mappings fail closed.
6. ARC_OPEN binds the exact registry and binding-manifest digests.
7. Implementation/version changes invalidate the prior binding approval until requalified.

### 18.2 Lifecycle tests

1. A normal run persists ARC_OPEN before any engine dispatch.
2. A normal run represents exactly 39 ordered step positions.
3. A normal run persists ARC_CLOSE_AND_VERIFY after the final position.
4. Every position has exactly one run-level outcome.
5. Fixed head and fixed tail positions remain in their assigned positions.
6. Domain-controlled skips retain their original canonical positions.
7. Every skip records an approved reason from the signed registry.
8. A mandatory failure produces the approved failure outcome and does not produce COMPLETE.
9. Remaining positions after a mandatory failure become ABORTED in original order.
10. The event manifest rejects a missing position.
11. The event manifest rejects a duplicate position.
12. The event manifest rejects reordered positions.
13. The event manifest rejects an extra canonical position.
14. Engine identity must match the canonical identity assigned to the position.
15. Implementation binding/version must match the signed run manifest.
16. A skipped position has no false FIRED engine log.
17. A FIRED position has exactly the required log/result references.
18. A skip reason not present in the approved registry is rejected.
19. A caller-supplied arbitrary plan cannot override the canonical order.
20. A sub-plan cannot add, remove, reorder or rename canonical positions.
21. A domain decision cannot be derived from the activation matrix itself.
22. An unsigned, stale, incomplete or revoked matrix blocks dispatch.
23. A domain profile has exactly 24 middle-position decisions in order.
24. All 39 position records persist even when one or more positions are skipped.
25. All 39 position records persist when execution aborts.
26. A failure cannot be converted into a skip after execution.
27. A log borrowed from another ARC is rejected.
28. A log bound to the wrong engine or step is rejected.
29. A log bound to the wrong claim/record is rejected.
30. A forged in-memory outcome cannot override persisted status.
31. ARC_CLOSE status is re-derived from persisted slot records.
32. ARC_OPEN corruption prevents trusted closure.
33. Step-event corruption prevents trusted closure.
34. Event-chain corruption prevents trusted closure.
35. A close-payload read-back mismatch produces UNSEALED.
36. A crash before close cannot produce COMPLETE.
37. Recovery from interrupted writes distinguishes incomplete from committed records.
38. A valid failure close is FAILED, not UNSEALED.
39. A corrupt or missing close is UNSEALED, not FAILED or COMPLETE.
40. An unresolved-domain claim does not receive a fabricated matrix row or domain decision.
41. Universal mandatory controls at positions 11, 15, 31 and 32 still execute at run level for held claims.

### 18.3 Data and mode tests

1. Exactly ten unique keys are accepted; missing/extra/duplicate keys are rejected.
2. SEQUENCE strictly increases in MODE 0 and MODE 1.
3. SEQUENCE is never reused after failed/aborted runs where a reservation was committed.
4. CAUSE accepts only NONE or an existing earlier sequence.
5. MODE accepts only integer 0 or 1; booleans and strings fail.
6. OBSERVATION=0 is a measured zero; UNOBSERVED is distinct.
7. Signed quantities pass only where quantity/domain rules permit them.
8. Counts/intrinsically non-negative quantities reject forbidden negative values.
9. Unit mismatch, undefined tolerance and unpinned rounding fail closed.
10. Non-finite arithmetic results fail closed.
11. RESULT/OBSERVATION use a predeclared comparison method.
12. A post-hoc tolerance change is rejected.
13. MODE 0 records cannot be mutated or promoted in place.
14. Promotion creates a separate MODE 1 record after all seven gates pass.
15. Invalid/replayed/expired/revoked/untrusted/wrong-claim receipts block promotion.
16. A source/report existence claim is separated from the allegation within it.
17. PROVED0 does not become VERIFIED1 without a separate reality-evidence process.
18. Unknown relations and unknown sentinels fail closed.
19. Unicode canonicalization preserves a separately verifiable original byte stream.
20. The canonical JSON decoder rejects duplicate object property names before constructing a language-level mapping.
21. Binary floating-point values are rejected for fields/quantity kinds whose canonical representation requires exact decimal or rational values.
20. Compound inputs split into atomic claims with exact parent/source spans.

### 18.4 Evidence, trust and governance tests

1. Evidence bytes are read and hashed rather than accepted from a caller-supplied digest alone.
2. Receipt binds the exact claim hash and artifact hash.
3. Receipt signature is verified against a trusted key registry.
4. Recomputed SHA-256 without a trusted signature is rejected as authentication.
5. Reviewer identity is cryptographically authenticated.
6. Reviewer authorization scope is checked.
7. Author/reviewer separation is enforced.
8. Source-origin independence is evaluated separately from reviewer identity.
9. Revoked keys are rejected for new approvals while historical verification follows the approved policy.
10. Expired/revoked/replayed receipts block promotion.
11. Unregistered evidence methods return INSUFFICIENT/NEEDS_REVIEW.
12. Evidence that does not support the exact claim cannot pass the match gate.
13. Unknown link kinds are rejected.
14. An unresolved held claim cannot receive VERIFIED1.
15. A held claim makes the run PARTIAL and can never be reported as successfully processed.
16. Unsigned or unapproved registries/policies cannot authorize execution.
17. Approval authority and delegation are verified against the signed authority register.
18. Key custody, rotation, revocation and historical verification are tested.

### 18.5 Cryptographic and storage tests

1. Exact raw-byte hash survives intake/conversion/split and round-trips.
2. Single-character insertion fails character-chain verification.
3. Single-character deletion fails character-chain verification.
4. Single-character substitution fails character-chain verification.
5. Character reordering fails character-chain verification.
6. Line-ending changes fail raw/character integrity verification.
7. Single-byte corruption fails raw artifact hash verification.
8. Event insertion/deletion/reordering/substitution fails event-chain or Merkle verification.
9. Record, evidence, review and event inclusion proofs verify against signed roots.
10. A forged receipt with a recomputed digest but no trusted signature is rejected.
11. Altered history with a different root is rejected against an independent signed checkpoint.
12. Concurrent writers cannot duplicate sequence numbers, log IDs or event indices.
13. Power-loss/partial-write simulation cannot create a committed row without valid ledger/checkpoint transition.
14. Windows and POSIX locking/durability tests pass or unsupported platforms are explicitly blocked.
15. Key rotation/revocation preserves historical verification and rejects revoked keys for new approvals.
16. External anchor unavailability prevents any status requiring an anchor from being represented as anchored.
17. Restore from backup verifies against an independently held checkpoint.
18. The Merkle odd-node/tree-shape rule is tested with even and odd leaf counts.
19. Algorithm-version changes preserve old proof material and create new signed checkpoints.
20. Secret material is absent from records, logs, repository-tracked configuration and exported evidence.

### 18.6 Per-claim and outcome tests

1. Every atomic claim receives a unique claim identifier within its run.
2. Every claim retains its source span and parent/child provenance.
3. Each claim receives a separately recorded domain decision.
4. Per-claim engine sub-decisions are linked to their canonical slot and do not create extra positions.
5. One slot with multiple claim outcomes still has exactly one run-level outcome.
6. Mixed claim outcomes follow the signed aggregation policy.
7. A held claim never counts as successfully processed.
8. A held claim never produces VERIFIED1.
9. A held claim makes the run PARTIAL and prevents COMPLETE; universal run-level controls still execute.
10. No aggregate COMPLETE is permitted without an approved claim aggregation rule policy.
11. Aggregation policy changes are versioned and invalidate prior approvals where required.
12. Duplicate, missing or conflicting claim IDs are rejected or held under the approved policy.
13. An unresolved-domain claim remains HELD while independent classified claims continue.
14. A held claim receives no committed-record SEQUENCE before adjudication.
15. A run containing only held claims still represents all 39 slots and executes universal mandatory controls.
16. A held claim cannot be silently changed to SKIPPED, ASSESSED or COMPLETE without the required adjudication event.
17. One held claim and multiple held claims both yield exactly one run-level PARTIAL status after a valid close; no repeated status transition is emitted.
18. A validly sealed OPTIONAL slot failure yields run status PARTIAL when no mandatory/trust-invalidating failure exists.
19. A validly sealed MANDATORY/triggered-CONDITIONAL failure yields FAILED; an invalid/missing close yields UNSEALED regardless of slot results.
20. A terminal UNRESOLVED verdict without HELD workflow state does not by itself yield PARTIAL.
21. Pre-open diagnostics use `OPS/PREOPEN` / `PREOPEN-` and never acquire an `arc_run_id`; ARC run IDs use `ARC-`.
22. Binding validators resolve identities by `canonical_engine_id` and positions by `canonical_step_no`, independent of row/array ordering.

### 18.7 Acceptance criterion

No “fully connected”, “39 engines verified”, “complete lifecycle verified”, “production-ready” or equivalent claim is permitted until all applicable suites pass on the same release candidate with raw machine-readable test results, environment details, registry/matrix/criticality digests, source commit SHA, manifest hashes and independent QA sign-off. A test count alone does not prove coverage. Any NOT_TESTED, NOT_PROVED, UNKNOWN, CONFLICT or NOT_AVAILABLE result remains visible and blocks the claims that depend on it.

For this v1.0.1 maintenance revision, each qualification run MUST produce a machine-readable test manifest tied to one exact source commit and controlled-artefact set. The manifest MUST record test IDs, test paths, collection and execution commands, runner/dependency versions, environment, commit SHA, artefact digests, collected/passed/failed/skipped counts, skip reasons, and raw result locations. Counts from different commits or test inventories MUST NOT be combined into one result.

## 19. Repository, migration and implementation evidence

### 19.1 Evidence boundary

Repository inventory, branch comparison, file count, parser check, unit-test count and successful CI are different evidence types. None alone proves that all source has been reviewed, that all branches are reconciled, that a runtime is connected, or that Axi0mPr1me conforms to this document.

Historical source evidence from 10-PRIME and 10-PRIME-39 describes separate implementation lineages. The historical 10-PRIME-39 baseline reported 68 implementation classes and a 2026-12-17 build report of 188 tests executed, 187 passed, zero failures, zero errors and one skipped, overall PARTIAL. That historical report is not a test result for this v1.0.1 maintenance revision or the acceptance tests in §18.

Separate historical development runs have also been reported with 193 and 199 collected tests. Those counts are retained as distinct historical run claims; the corresponding exact commits and machine-readable test inventories have not been reconciled here. They MUST NOT replace, be added to, or be presented as a correction to the 188/187/1 report above. A fresh manifest MUST be generated for each exact release candidate after the new repository layout and test inventory are established.

Historical review notes identified areas requiring live re-verification: arbitrary plan dispatch; ARC sealing from caller-supplied logs; text labels in place of cryptographic reviewer identity; self-hashed receipts; POSIX-only interprocess locking; mutable knowledge-store writes; incomplete source authentication; and absence of an approved signed 128-domain activation matrix. A later implementation may have changed; the exact candidate must be inspected and tested before any current claim is made.

### 19.2 Migration scope and classifications

The migration inventory is a full-system inventory, not merely a scan of the current default branch. The final inventory manifest must enumerate its roots and exclusions before migration can be declared complete. It must state whether it includes all relevant local working copies, tracked and untracked files, branches, tags, submodules, LFS objects, releases, Actions artefacts, backups and external project folders. Nothing is deleted or overwritten by this specification.

Every discovered item is assigned one classification:

- `CANONICAL` — authoritative source to be retained in the target system;
- `ACTIVE_DEPENDENCY` — code, data, configuration, schema, asset or tool required to build, test, deploy or operate the product;
- `HISTORICAL_REFERENCE` — retained for provenance, comparison or recovery but not active at runtime;
- `DUPLICATE` — byte-identical to another identified item, with both identities recorded;
- `CONFLICT` — same-purpose items disagree and need a deliberate resolution;
- `UNRESOLVED` — relevance, ownership, purpose or destination is unknown;
- `EXCLUDED` — outside the declared migration scope under an explicit recorded exclusion.

Only CANONICAL and ACTIVE_DEPENDENCY items must be present in the target build repository. HISTORICAL_REFERENCE items remain preserved in the designated archive/source repositories and do not have to be copied into the runtime repository. A DUPLICATE may be deduplicated only after byte identity and references are verified. CONFLICT and UNRESOLVED items prevent migration completion while they affect required product content.

Each inventory item records source repository/ref/path, object type, size, SHA-256 where available, classification, target path or disposition, dependency/reference evidence and recovery location. The inventory includes errors, inaccessible paths, symlinks/reparse points and exclusions; they are not silently omitted.

### 19.3 Migration completion evidence

A migration report MUST include totals for discovered, classified, retained, copied/moved, duplicate-verified, conflicted, excluded and unresolved items; source and destination hashes; repository/ref/path; dependency/reference results; and recovery instructions. Inventory MUST be independently re-enumerated after migration and reconciled against the first inventory. Same-name files are never assumed identical.

Migration is complete only when all declared roots were scanned, scan errors are accounted for, all CANONICAL and ACTIVE_DEPENDENCY items are present and hash-verified at their destinations, required dependencies resolve, conflicts are dispositioned, and a second enumeration agrees with the manifest. No deletion or source cleanup occurs without a separate explicit authorization.

### 19.4 Implementation status

The implementation status of this specification is **NOT ASSESSED**. Historical implementation observations do not constitute a current conformance assessment. A release assessment must identify exact commit(s), repository/ref, source hashes, environment, registry/matrix/policy versions, test evidence and independent reviewer.

## 20. Versioning, change control and release gate

A change to schema, field type, relation vocabulary, domain/family registry, classifier, activation matrix, criticality, engine binding, step behaviour, evidence method, receipt schema, signature algorithm, Merkle algorithm, lifecycle outcome or migration policy is version-controlled.

- Existing field names, engine IDs, step numbers and firing order MUST NOT be silently changed.
- New behaviour requires versioned specification/ruleset, migration note, compatibility decision and tests.
- Corrections create new records/events; old records/checkpoints remain verifiable.
- Binding changes require a signed binding-manifest revision and registry/lifecycle retest.
- The 39-position order cannot be altered by runtime settings or a domain profile.
- No schema extension may add a record field; metadata remains external.
- Each approved version records approver, signature, effective date, superseded version and revocation status.
- Draft text is not an approval and a change annotation is not an approval marker.

### 20.1 Change control

Every change to the record schema, domain catalogue, classifier, activation matrix, criticality table, engine binding, execution order, verdict/status vocabulary, evidence method, signature policy, integrity algorithm, lifecycle rule or migration contract is versioned and tested. Existing field names, engine IDs, step numbers and firing order MUST NOT be silently changed. A correction creates a new document/artefact version and preserves prior records, events and checkpoints.

The label `[CHANGED]` may be used for reviewer convenience only. It has no approval meaning. An artefact is authoritative for production only when its required approval, signature, digest, effective date and revocation checks pass.

### 20.2 Build and release status

| Area | Ratified baseline status |
|---|---|
| Product/system scope | Whole-system rebuild; owner-confirmed |
| Seven architectural elements | Defined |
| Ten-field record and semantics | Defined; implementation not assessed |
| 39 engine identities and 39 positions | Defined; implementation binding not assessed |
| 128 domains and 15 families | Catalogue and stable IDs defined; signed ontology artefact still to be produced |
| Domain assignment | Fixed after PACK / before step 11 |
| 128 × 24 activation matrix | Schema defined; 3,072 production decisions not populated |
| 39-position criticality | Baseline defined; signed machine-readable artefact still to be produced |
| Claim aggregation and held-claim behaviour | Rules defined; implementation and test vectors pending |
| Seven promotion gates and eight verdicts | Defined; trusted production identities/receipts not established |
| ARC 41-position lifecycle | Defined; runtime implementation not assessed |
| Integrity, signatures and external checkpoints | Requirements defined; implementation not assessed |
| Migration | Classification and completion rules defined; inventory roots not yet enumerated |
| Overall release | NOT RELEASED / NOT QUALIFIED |

This specification is ready to guide the first implementation milestone. It does not claim that the system is implemented, production-authorised or release-ready.

## 21. Execution preconditions and operating rules

This section defines the intended gate before an execution may be represented as conformant. Every applicable condition must be supported by approved artifacts and testable evidence.

### 21.1 Pre-run prerequisites

Before dispatch, ARC ORC must verify:

1. the request is within the approved product and operator scope;
2. raw input can be captured without loss and its limits are known;
3. atomic claim boundaries are established or the run is held;
4. the ten-field schema and required value registries are available and version-pinned;
5. domain classifier and domain registry are available, valid and approved;
6. post-PACK domain classifier is installed, version-pinned and tested;
7. the signed 128-domain activation matrix is complete and current;
8. the mandatory/conditional/optional criticality table and skip registry are signed;
9. engine registry and one-to-one binding manifest are signed and current;
10. evidence, review, link and receipt registries required by the claim are available;
11. approval authority and signing keys are trusted, valid and not revoked;
12. sequence allocation, event store, ledger and external anchor are available;
13. supported platform's locking, transaction and durability guarantees are active;
14. the per-claim aggregation and held-claim rules are implemented and covered by tests;
15. no unresolved conflict blocks the requested action or promotion.

A missing or invalid prerequisite MUST fail closed. It may produce a recorded hold/refusal outcome if the applicable lifecycle policy is approved; it MUST NOT be converted into a successful run.

### 21.2 Operational separation of duties

The following responsibilities must be separated under the approved authority policy:

- claim author or submitter;
- evidence producer/acquirer;
- independent reviewer;
- domain/policy registry approver;
- engine/binding release approver;
- key custodian;
- operator/controller administrator;
- independent auditor.

One person or principal may hold multiple roles only where an approved separation-of-duties rule expressly permits it and compensating controls are recorded. The same principal/key cannot author and approve its own reality promotion.

### 21.3 Prohibited success claims

The system and its operators MUST NOT claim any of the following without the corresponding verified evidence:

- a hash proves truth or provenance;
- a parser pass proves runtime correctness;
- a zero exit code proves task completion;
- all 39 engines are connected because 39 names/classes exist;
- all 39 positions executed because 39 records were counted;
- a skip is equivalent to execution;
- a passing self-test proves independent verification;
- a mocked test proves live storage/dispatcher behaviour;
- an unsigned matrix or prose domain list authorizes dispatch;
- a reviewer label proves reviewer identity or independence;
- an evidence receipt hash proves source authenticity;
- a successful CI run proves production readiness;
- a branch inventory proves content review or branch reconciliation;
- an empty directory/repository proves the wider migration universe is empty.

### 21.4 Stop and hold conditions

ARC ORC MUST hold the affected claim when it encounters an unresolved domain, unsupported relation/quantity or claim-specific evidence problem. A hold MUST NOT stop unrelated claims. ARC ORC MUST stop the run for a mandatory/triggered-conditional failure or a security, authentication, integrity, binding or controller condition that invalidates the run as a whole. An invalid matrix, absent criticality policy, missing engine binding, invalid signature, corrupt chain, missing required checkpoint or unsupported storage guarantee blocks the affected execution. The terminal status is derived from §15; no undocumented fallback status may be invented.

## 22. Remaining implementation inputs and production blockers

The architecture, record contract, canonical identities/order, field-to-engine eligibility, operating modes, promotion gates, ARC lifecycle/aggregation rules and implementation sequence are final for this build baseline. The owner has authorised the rebuild to begin. The items below are real controlled artefacts or operational facts that are not present in the Library or repository sources. They are not reasons to reopen settled architecture, but they remain hard gates for the capabilities stated.

| ID | Input / artefact still required | What must be supplied or produced | Build may proceed? | Capability blocked until valid |
|---|---|---|---|---|
| B-01 | Signed domain ontology registry | Machine-readable 128-domain/15-family registry with definitions, aliases, family membership, classifier precedence, canonical serialization, version, owner, approval and required signature. The names, IDs and family counts are fixed in §6; the missing work is the controlled registry and classification policy. | Yes: build schema and fixture classifier. | Production claim classification and domain dispatch. |
| B-02 | Signed 128 × 24 activation matrix | All 3,072 domain/position FIRE/SKIP values for steps 11–34, with field/claim scopes, conditions, reason codes, policy references, version, digest, approver, signature and revocation state. No source file inspected contains the production values. | Yes: build schema, validator and synthetic fixtures clearly labelled TEST-ONLY. | Production domain-dependent dispatch. |
| B-03 | Machine-readable criticality artefact | Freeze during Phase 2 the canonical serialized schema for the 39-row §4.2 baseline. Each row MUST carry explicit `canonical_step_no` and `canonical_engine_id` keys, criticality, trigger and failure consequence; the 39 unique pairs MUST reconcile to §§3–4. Add schema/version IDs, canonicalization rules and test vectors. The actual signed production artefact remains pending. | Yes: schema and validator are locked in Phase 2; signature and production binding follow when authority/key infrastructure is available. | Production dispatch until artefact is signed, current and bound. |
| B-04 | Controlled vocabularies and lexicon schemas | Freeze during Phase 2 the common registry-envelope schema (`schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `entries`, `content_digest`) and the lexicon-specific `lexicon_version` field. Define stable `entry_id` keys, registry-to-lexicon version binding, canonical serialization and validation rules. Populate and evolve approved entries as versioned artefacts; do not invent adapter-specific shapes. | Yes: schema contracts and TEST_ONLY fixtures are locked in Phase 2; production entries/approval/signatures remain separately gated. | Affected record validation, valid skip processing and MODE 1 promotion. |
| B-05 | Canonical engine binding manifest | Bind each of the 39 canonical IDs/positions to one exact implementation, version, input/output schema, field scope, pre/postcondition, deterministic contract and event behaviour. Existing 10-PRIME-39 classes are candidates only; static mappings do not prove runtime conformance. | Yes: implement the binding format and adapter harness. | Claim that the live 39-engine runtime is connected or qualified; production dispatch. |
| B-06 | Evidence and trust configuration | Evidence-method/source-independence policy; approver/reviewer principal identities; trusted public keys; scopes, validity, delegation, custody, rotation/revocation rules; independent checkpoint anchor and durable retention arrangement. | Yes: build verification interfaces with ephemeral test keys only. | Authenticated approvals, trusted MODE 1 promotion and VERIFIED1. |
| B-07 | Deployment and durability profile | Owner-approved supported OS/Python matrix, storage durability and locking guarantees, packaging/install profile, backup/restore targets, operational retention and recovery objectives. The baseline selects Python 3.11+ and local-first SQLite; production support claims still require explicit platform qualification. | Yes: implement the local-first foundation and test harness. | Production deployment/continuity claims and cross-platform qualification. |
| B-08 | Migration inventory roots and exclusions | Exact local, repository and external roots to scan; access boundary; exclusion list; duplicate/source precedence; item disposition policy; signed inventory manifest. | Yes: build a read-only inventory engine and reporting format. | Claim that migration is complete or that all source material has been reconciled. |
| B-09 | Independent qualification evidence | One exact release-candidate commit and artefact set, test outputs, environment, hashes, supported platforms and independent reviewer report. | Yes: tests are developed alongside each phase. | Production/release-readiness claim. |

**What is genuinely not answerable from the current source set:** the 3,072 production matrix decisions and their domain-specific conditions; the operational identities/public keys and custody of the approving authorities; source-independence policy where it depends on actual organisations/principals; the external checkpoint/retention service; the complete migration roots/exclusions; and which operating systems are formally supported. None is derivable from the field-engine image, the prose specifications, the synthetic test fixtures or the existing code manifests. They must come from owner-approved policy sources or be authored and approved as new controlled artefacts.

**Historical Version 1.0.1 build-start decision (predecessor text):** This instruction records the approval scope of Version 1.0.1 only. It is not approval to begin a Version 2.0.0 DRAFT implementation. Any Version 2 implementation must be governed by the explicit Version 2 draft status, owner ratification, and qualification/release gates.

**Early schema-freeze rule:** B-03 and B-04 are not deferred until production signatures are available. Their serialized schema contracts MUST be frozen and tested during Phase 2. Phase 3 and later adapters MUST consume those shared schemas. Only production population, approval, signing and binding remain gated by the relevant blockers.


## 23. Implementation sequence

Build in this order. Each phase delivers executable software and its tests; do not start a later phase by assuming an earlier one passed.

| Phase | Deliverable | Exit evidence |
|---:|---|---|
| 1 | Python 3.11+ application skeleton using `pyproject.toml` and a `src/axiompr1me/` package layout; configuration, CLI, logging, `PRODUCTION`/`TEST_ONLY` profile guard and repeatable pytest runner | Clean install; CLI self-check; deterministic configuration dump; tests prove TEST_ONLY isolation and reject profile bypass; standard runner `python -W error::ResourceWarning -m pytest` completes without ResourceWarning. |
| 2 | Exact ten-field record types and validators; duplicate-aware JSON decoder; canonical serialization; monotonic atomic sequence allocator; append-only local SQLite store; Phase 2 freeze of B-03 criticality and B-04 registry/lexicon schema contracts | Reject missing, extra and duplicate keys; reject binary floats where canonical decimal/rational quantities are required; prove `UNOBSERVED` differs from numeric zero; enforce strictly increasing SEQUENCE across modes; verify atomic append/read-back, concurrency, crash/reopen recovery; validate the frozen 39-row criticality and common registry/`lexicon_version` schemas with positive and negative vectors. |
| 3 | Controlled Artefacts service consuming the Phase 2 frozen schemas: ontology, vocabularies/lexicons, skip reasons, serialized criticality artefact, activation-matrix schema, registry version management and signature verification | Shared-schema conformance; version/digest pinning; positive and negative signature tests; incomplete, stale, revoked, mismatched and schema-drift artefacts rejected; TEST_ONLY synthetic fixtures kept separate from production artefacts. |
| 4 | 39 canonical engine contracts, ID-keyed binding manifest, adapter registry and fixed 39-position dispatcher | Exactly 39 unique `canonical_engine_id` keys and 39 unique `canonical_step_no` values form the §3–§4 bijection; shuffled manifest rows produce identical lookup/dispatch; position order is enforced independently; all slot outcomes tested. |
| 5 | ARC ORC: 41-position lifecycle, event chain, close read-back, recovery and claim aggregation | Lifecycle tests, mandatory failure tests, crash recovery and aggregation vectors |
| 6 | Evidence/provenance store and seven-gate MODE 0 → MODE 1 promotion | Claim-bound signed receipt tests, replay/expiry/revocation/independence failures, no silent promotion |
| 7 | ORCS knowledge operations, domain-aware processing, UI/API and operator reports | End-to-end use cases and persistence/readback evidence |
| 8 | Security hardening, backup/restore, deployment and migration | Threat tests, restore verification, inventory reconciliation, platform tests |
| 9 | Independent qualification of one exact release candidate | Full acceptance suite, environment details, hashes, signed independent report |

**Initial implementation platform:** Python 3.11 or later; a local-first SQLite persistence adapter for the first working runtime; a storage interface that permits a later server database without changing the record/engine contracts; CLI first, then UI/API. The first development environment may use the owner’s current Windows workstation, but exact OS/build versions and support claims must be recorded in qualification evidence. Cryptographic baseline: SHA-256 for declared digests and Ed25519 signatures, with trust anchored outside the database. Platform-specific durability and locking must be demonstrated rather than assumed.

### 23.1 First build milestone

The first milestone is not all 39 engines. It is a runnable foundation that can:

1. capture and preserve raw bytes;
2. create and validate one exact ten-field record;
3. assign an increasing SEQUENCE safely;
4. append the record and event to persistent storage;
5. read it back and verify the hash/chain;
6. produce a machine-readable PASS/FAIL/NOT_TESTED report.

Once this milestone passes, add the 39-engine dispatcher and ARC ORC. Do not claim domain-based production execution until the signed matrix exists.

# Appendices

## Appendix A — Canonical counts and invariants

| Item | Canonical value |
|---|---:|
| Record fields | 10 |
| SPINES | 6 |
| SKILLS | 29 |
| ORCS | 4 |
| Canonical firing-engine identities | 39 |
| Immutable firing positions | 39 |
| ARC ORC controllers above the 39 | 1 |
| Fixed head positions | 10 |
| Domain-controlled middle positions | 24 |
| Fixed tail positions | 5 |
| Execution blocks | 8 |
| Block counts | 4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39 |
| Domains | 128 |
| Families | 15 |
| Record modes | 2 |
| Expected top-level ARC lifecycle positions | 41 |

The expected 41-position layout is OPEN + 39 canonical positions + CLOSE-AND-VERIFY. A validly sealed run has exactly 41 persisted and independently verified top-level lifecycle positions. An UNSEALED run is an incomplete/invalid lifecycle and MUST NOT be represented as 41 valid events. Auxiliary and per-claim event-chain records do not increase that top-level lifecycle count.

### A.1 Machine-check requirements

A conformance validator MUST independently check:

- exactly ten canonical record fields and their fixed order;
- exactly 39 engine identities and the mapping in §3;
- exactly 39 positions and the mapping in §4;
- `6 + 29 + 4 = 39`;
- `4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39`;
- exactly 128 unique domain IDs assigned to exactly 15 families in the approved registry;
- exactly 24 middle-position activation decisions per domain;
- an expected 41-position lifecycle for each opened ARC run, with exactly 41 valid persisted positions required before a sealed outcome can be asserted;
- no auxiliary event counted as an extra firing position;
- no missing implementation input represented as complete.

A machine-check pass establishes only the properties that the validator actually checks. It is not a substitute for runtime, signature, storage or independent review tests.

## Appendix B — Controlled artefact register

| Artefact | Content | Runtime effect until valid |
|---|---|---|
| Record schema | Ten fields, types, sentinels, serialization and test vectors | Blocks record commit if absent or invalid |
| Domain ontology | 15 family IDs and 128 domain IDs/names/definitions | Blocks domain classification if absent or invalid |
| Domain activation matrix | 128 rows × 24 positions, 3,072 signed decisions | Blocks production domain-dependent dispatch |
| Criticality table | 39 positions, criticality class, trigger and failure consequence | Blocks production dispatch |
| Engine binding manifest | 39 identity/position/implementation/version contracts | Blocks engine dispatch if binding is missing or inconsistent |
| Relation/quantity/sentinel registries | Approved relations, units, quantity kinds and sentinel meanings | Blocks affected record validation |
| Skip-reason registry | Allowed reasons, scope and required support | Blocks all skips without a valid code |
| Record-type/link registry | Record classes and immutable typed links | Blocks unsupported evidence/provenance links |
| Evidence-method registry | Methods, limits, support/refute criteria and freshness | Blocks affected MODE 1 promotion |
| Authority/key registry | Roles, keys, scopes, validity, revocation and delegation | Blocks signature-dependent approval and promotion |
| ARC and claim schemas | OPEN, slot, auxiliary, per-claim and CLOSE payloads; aggregation rules | Blocks run closure if schema/aggregation invalid |
| Error/status registry | Stable errors and state transitions | Unknown codes fail closed |
| Migration manifest | Scan roots, exclusions, item classifications and dispositions | Blocks migration completion claim |
| Qualification package | Test results, environment, commit and artefact digests, independent review | Blocks release-readiness claim |

All execution-blocking artefacts are versioned, canonically serialized, hashed, signed by the configured authority where required, verified as current/unrevoked and bound into ARC_OPEN. A file's presence alone is insufficient.

## Appendix C — Evidence and conformance vocabulary

| Term | Definition |
|---|---|
| Raw artifact | Exact original bytes captured at intake. |
| Derived representation | A transformed/normalized view linked to raw bytes and its transformation. |
| Atomic claim | One claim unit processed and tracked independently. |
| Canonical record | Exactly ten fields in the prescribed order. |
| Engine identity | Permanent canonical engine ID/name. |
| Firing position | One of the 39 fixed ordered slots. |
| Slot outcome | The single run-level result for a firing position. |
| Per-claim decision | Claim-specific sub-result linked to one or more canonical slots. |
| Auxiliary event | Event-chain record that is not an extra canonical firing position. |
| Domain | One approved category assigned to an atomic claim. |
| Family | One of the 15 groupings of domains. |
| Activation matrix | Signed domain-to-middle-position FIRE/SKIP policy. |
| Criticality table | Signed mandatory/conditional/optional designation and consequences for positions. |
| Receipt | Claim/source/method-bound evidence or approval record. |
| Signature | Cryptographic authentication under a trusted key; not a digest. |
| Hash | Deterministic digest of specified bytes; does not prove truth. |
| Merkle proof | Proof that a leaf is included under a declared root. |
| Checkpoint | Signed statement binding ledger/event/character roots and sequence ranges. |
| External anchor | Separately controlled location or service retaining signed checkpoint evidence. |
| COMPLETE | Complete run outcome derived from verified persisted evidence. |
| PARTIAL | Validly sealed incomplete outcome. |
| FAILED | Persisted, verifiable close recording execution failure. |
| UNSEALED | No trustworthy complete lifecycle/close seal can be established. |
| VERIFIED1 | MODE 1 verdict after all applicable approved gates pass. |
| PROVED0 | Formal derivation under declared premises; not empirical verification. |
| NOT_TESTED | Test not performed. It is not PASS. |
| NOT_PROVED | Evidence does not establish the proposition. |
| CONFLICT | Relevant evidence or records disagree; conflict is retained. |

## Appendix D — Non-negotiable operating rule

**Thought remains thought until a separate MODE 1 record passes the approved evidence, exact-claim match, source/reviewer independence, quantity, cause, new-record and durable-logging gates. Every ARC run represents all 39 fixed positions in order, records every skip/failure/abort explicitly, and may be considered COMPLETE only after the persisted close is independently verified under approved domain, criticality, claim-aggregation, held-claim, trust and integrity policies. A hash is not truth, a digest is not a signature, and an untested requirement is not PASS.**

## Appendix E — inherited Version 1.0.1 ratified maintenance-revision decisions (historical predecessor record)

The following decisions were incorporated into the ratified Version 1.0.1 predecessor baseline. They are reproduced here as historical predecessor material:

1. Controlled Artefacts is the seventh architectural element.
2. A signed 39-position criticality table is separate from the 128 × 24 domain activation matrix.
3. Specification version is `1.0.1`; this owner-ratified maintenance revision supersedes the v1.0.0 baseline without changing the ten-field model, 39 identities/positions, 128-domain catalogue, two modes or seven promotion gates.
4. The only normative keywords are MUST, MUST NOT, SHOULD, SHOULD NOT and MAY.
5. `SOURCE` means the proposition subject; `RELATION` is the predicate; `TARGET` is the object. Evidence origin and publisher are external provenance metadata.
6. Domain assignment occurs after PACK at step 10 and before ORDER at step 11.
7. Multi-claim aggregation is deterministic and yields one run-level outcome per canonical slot.
8. A held claim makes the run PARTIAL, never VERIFIED1; adjudication requires a signed event and a new ARC run.
9. DRY_RUN is an execution-mode flag, not a fifth run status. The only run statuses are COMPLETE, PARTIAL, FAILED and UNSEALED.
10. The entire Axi0mPr1me system is in rebuild scope; this specification is the first work product.
11. The owner-supplied legacy field-to-engine matrix is reconciled 10/10 to §5 and its 39 legacy labels are crosswalked to the permanent canonical engine IDs in §5.1; `PRIME` denotes `PACK`/ID 014.
12. Static artefact/trust preflight precedes ARC_OPEN; claim-specific domain assignment occurs after the completed PACK slot (step 10) and before ORDER (step 11).
13. Forty-one is the expected ARC lifecycle layout. Only a fully verified OPEN + 39 slots + CLOSE is a valid 41-position sealed run; an invalid/missing close remains UNSEALED and does not count as a valid close event.
14. Owner ratification authorises the specification and build baseline, not the missing production matrix, trust identities, signatures, runtime qualification or release approval.
15. Field/engine and implementation-binding validators key by explicit `canonical_engine_id` and resolve `canonical_step_no` separately; list/array position is never an identity or firing-order key.
16. Pre-open diagnostics are isolated in `OPS/PREOPEN` with `PREOPEN-` IDs; ARC run IDs use the separate `ARC-` namespace.
17. Run-level status is derived once using the precedence `UNSEALED`, `FAILED`, `PARTIAL`, `COMPLETE`; one or more held claims satisfy one Boolean PARTIAL condition.
18. B-03 criticality and B-04 registry/lexicon schemas are frozen and tested during Phase 2, before production signatures or matrix values are available.
19. Phase 1 uses the Python 3.11+ `src/axiompr1me/` layout, isolated execution profiles, deterministic configuration output and `python -W error::ResourceWarning -m pytest` as the standard test command.

**Historical Version 1.0.1 build status:** OWNER-AUTHORISED TO START under the predecessor ratification only. Phases 1 and 2 were authorised against the v1.0.1 maintenance baseline. This historical approval is not a Version 2.0.0 DRAFT implementation authorisation. Production domain dispatch, trusted MODE 1 promotion, migration completion and release remained blocked by the real artefacts and operational inputs listed in §22 until they were populated, approved, signed and tested.

**Implementation status:** NOT ASSESSED. No software test or release claim is made by this specification.

## Appendix F — Source and evidence register

This register records the principal source material used to assemble this specification. Inclusion means the source was consulted for the stated purpose; it does not mean every claim within that source is independently verified or approved.

| Source | Use in this specification | Evidence boundary |
|---|---|---|
| RFC 2119, *Key words for use in RFCs to Indicate Requirement Levels* (March 1997) | Defines the normative meanings of MUST, MUST NOT, SHOULD, SHOULD NOT and MAY used by this draft | IETF Best Current Practice; apply together with RFC 8174 for interpretation of all-capital usage. [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) |\n| RFC 8174, *Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words* (May 2017) | Clarifies that the RFC 2119 meanings apply when the key words appear in all capitals | IETF Best Current Practice. [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) |
| `10-PRIME-39_MASTER_SPECIFICATION.md`, `RalphCraythorne/10-PRIME-39`, main, commit `8b194457e9c9490051bfd49d0d757320cb4fafb17c4865d039c5b3825e2076e9` | Canonical ten-field, 39-engine, firing-order, domain, mode and promotion baseline | Source identity was previously fetched and its Git blob identity matched. It is not proof of Axi0mPr1me implementation. |
| `AXI0MPR1ME_MASTER_SPECIFICATION_v1_0_1_CORRECTED.md` in the Library | Earlier corrected technical material and issue reconciliation | An unratified source draft that used the v1.0.1 label before this repository-published maintenance revision. It is not this v1.0.1 document and has no independent normative authority. |
| `Axi0mPr1me_MASTER_SPECIFICATION_v0_1_0.md` in the Library | Prior owner-directed full build baseline from which v1.0.0 was completed | Superseded first by v1.0.0 and then by the ratified v1.0.1 predecessor; retained as historical source evidence. |
| `PRIME39_PHASE2_DESIGN_20261219.zip` and `PRIME39_PHASE2_CONTRACT_DESIGN_DRAFT.zip` | Architecture gap register, draft schemas, contract tests and implementation blockers | Draft/static design. Schema fixture test results do not qualify the live runtime or production policies. |
| `PRIME_V2_CANONICAL_REFERENCE_20261219.zip` and its apply report | Reference implementation patterns and adversarial test design | Reported test results use fixture engines, synthetic policy/matrix, ephemeral keys and an in-memory store; not production qualification. |
| `PRIME39_ENGINE_BINDING_MANIFEST(4/5).json` and crosswalks | Candidate 39-to-implementation mapping against a 68-class pool | Static candidates only; 9 CONFLICT and 30 PARTIAL were reported. Runtime import, instantiation, adapter execution, dispatch and determinism remain NOT_TESTED. |
| Uploaded `field_engine_matrix.png` | Reconciled legacy field-to-engine labels against §5 and permanent engine IDs in §5.1 | Image SHA-256 `aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2`; 10/10 field-row mapping comparison. Design evidence only, not a runtime contract or domain matrix. |
| `02_AUTHENTICATED_EVIDENCE_AND_RECEIPTS.py` | Reviewed as a separate evidence-attestation candidate | Not counted as one of the 39 canonical engines and not integrated or runtime-qualified by this specification. |
| TPR001 formal-research documents in the Library | Inventory context only | Separate workstream. Not silently merged into Axi0mPr1me requirements. |

The repository archive retains previous working drafts byte-for-byte where those files were present in the repository. This register does not claim that a missing reviewer source was recovered in its original bytes. Any later recovered source must be added by a controlled appendix revision with its own identity and provenance record.


---

# VERSION 2.0.0 SUCCESSOR AMENDMENTS — NORMATIVE DELTA

**Version:** 2.0.0  
**Status:** DRAFT — ENGINEERING RESOLUTIONS INCORPORATED; NOT RATIFIED; NOT IMPLEMENTATION-QUALIFIED  
**Predecessor:** Axi0mPr1me Master Specification v1.0.1  
**Document sequence:** Document 3 of 6  
**Change rationale:** See Document 2, *Axi0mPr1me Master Specification — Findings Prompting Version 2*.

## V2.0.0 authority and precedence

This file preserves the complete v1.0.1 master text as its inherited baseline and appends the following successor amendments. The inherited clauses remain applicable unless this delta explicitly clarifies or supersedes them. Where an inherited clause conflicts with a v2.0.0 DRAFT amendment, the v2.0.0 DRAFT amendment takes precedence for this draft. The predecessor remains unchanged and historically identifiable.

This document is a draft. It does not become the ratified production authority until the owner approves the complete version, all controlled artefacts required for the relevant scope are approved, and the required qualification gates pass.

## V2.1 Normative terms

The single normative vocabulary for this complete successor specification is **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY**. These terms are interpreted in accordance with RFC 2119 and RFC 8174 when used in all capitals. `REQUIRED`, `SHALL` and `SHALL NOT` are not normative keywords here and MUST NOT be used to express a requirement or recommendation. This rule applies to inherited text and successor amendments alike; the v2 amendment does not introduce a second vocabulary. A deviation from a MUST requires an explicitly approved, versioned exception and cannot silently alter canonical architecture. The inherited Version 1.0.1 decision recorded in Appendix E is retained as historical lineage and is also the vocabulary adopted by this successor draft.

## V2.2 Frozen architecture

Unless a later owner-approved version explicitly changes them, v2.0.0 DRAFT preserves:

- exactly ten canonical record fields and their fixed order;
- exactly 39 canonical engine identities and 39 firing positions;
- six SPINES, 29 SKILLS and four ORCS;
- eight firing blocks and the fixed 01–39 order;
- two modes, MODE 0 and MODE 1;
- one ARC ORC controller above the 39 engines;
- seven promotion gates;
- the existing canonical domain/family catalogue as a baseline pending the ontology review.

No domain taxonomy change may silently add an engine, firing position, record field, mode or promotion gate.

## V2.3 Run-level and claim-level outcomes

A run may contain one or more atomic claims. Each claim MUST retain its own identity, source-span provenance, domain decision or unresolved state, per-position sub-results, evidence state, verdict, workflow state and promotion eligibility.

Each firing position MUST record:
1. one run-level slot outcome; and
2. a per-claim sub-result for every claim in the run.

These are different data dimensions and MUST NOT be conflated. A run-level outcome is an aggregation for orchestration and lifecycle purposes; it is not a replacement for the claim-level evidence.

The implementation MUST define a closed, versioned vocabulary for run-level slot outcomes and claim-level sub-results. At minimum, the model MUST distinguish executed successfully, executed unsuccessfully, legitimately skipped, held, blocked, not executed because an earlier gate failed, and outcome unknown. The exact serialized enum names and compatibility mapping MUST be frozen in the lifecycle schema before implementation qualification. An unknown outcome MUST NOT be mapped to PASS or SKIP.

Aggregation MUST be deterministic and loss-preserving. It MUST retain the set of claim-level outcomes and the reason for any aggregate PARTIAL, BLOCKED, FAILED, HELD or UNSEALED state. Aggregation MUST NOT convert an individual claim failure or hold into success.

## V2.4 Empty claim set

A normal claim-processing ARC run MUST contain at least one atomic claim. If the input yields no atomic claims, the request MUST be rejected before ARC_OPEN with the stable error `CLAIM_SET_EMPTY`. No normal 41-position ARC lifecycle may be represented as successfully completed for that request.

If a future operational workflow genuinely requires a zero-claim run, it MUST be specified as a separate run type with its own lifecycle and tests. It MUST NOT weaken this rule by implication.

## V2.5 Held claims and partial runs

A claim held for unresolved domain, insufficient evidence, invalid structure, missing prerequisite or another blocking condition MUST remain individually held with a stable reason code and provenance.

Independent claims MAY continue where doing so cannot contaminate the held claim or bypass a shared prerequisite. The run-level result MUST reflect the held claim and MUST NOT be reported as wholly successful.

A held claim MUST NOT be promoted to MODE 1. A claim processed in a run whose aggregate result is PARTIAL MAY only be considered for promotion if its own complete qualifying evidence path is independently verified and the promotion authority explicitly permits claim-isolated promotion. The safer default is to require a separate complete qualifying ARC run for the claim. No partial-run rule may waive any of the seven promotion gates.

## V2.6 Skip eligibility and trigger semantics

The domain activation matrix determines domain-specific applicability; the criticality table determines mandatory, conditional and optional status. Neither may override the other.

A position MAY be skipped only if:
- it is OPTIONAL and the applicable contract permits omission; or
- it is CONDITIONAL and its trigger has been evaluated under the pinned trigger rule and is demonstrably false.

A missing, malformed, unavailable, ambiguous or uncomputed trigger is UNKNOWN, not false. An UNKNOWN trigger MUST NOT authorise a skip. A mandatory position MUST execute at its required scope. A matrix entry cannot downgrade a mandatory position or suppress a triggered conditional position.

Every SKIP MUST carry a permitted reason code, the rule/version that authorised it, the evaluated trigger where applicable, and sufficient evidence to reproduce the decision.

## V2.7 Domain-classification checkpoint and held-domain semantics

The authoritative classification checkpoint occurs after step 10 PACK and before step 11 ORDER. It is an ARC ORC controller operation, not a 40th engine and not an additional firing position.

The classifier MUST use only declared, version-pinned inputs: original source and source span; lossless converted representation; outputs from the relevant preceding steps; ten-field candidate; declared task/claim context; approved ontology registry; and approved classifier/ruleset.

The classifier MUST NOT use the activation matrix to choose a domain. It MUST NOT use results from steps 11–34 to retroactively determine the domain. It MUST emit the domain and family IDs, classifier and ontology versions/digests, decision rationale codes, confidence/ambiguity data, and any hold reason as a controller event.

Each atomic claim receives exactly one approved domain and one family, or an explicit unresolved/held state. If the claim contains materially distinct assertions, SPLIT MUST separate them where possible. A claim MUST NOT be assigned multiple primary domains merely to avoid resolving ambiguity.

An unresolved claim receives no fabricated domain, no fabricated family and no domain activation row. Its domain-dependent per-claim work is HELD. Run-level structural controls may execute under domain-independent contracts, but their execution MUST NOT be represented as domain classification or domain-specific validation.

## V2.8 Domain ontology: catalogue, registry and activation matrix

The domain system consists of three separate controlled artefacts:

1. **Canonical catalogue:** permanent family/domain IDs, canonical names, family membership and lifecycle state.
2. **Ontology registry:** definitions, scope, inclusion/exclusion rules, aliases, hierarchy, relations, overlap rules, classification precedence and examples.
3. **Activation matrix:** 128 domain rows × 24 ordered middle positions (11–34), with 3,072 explicit applicability decisions for the applicable catalogue version.

The catalogue does not itself define every boundary. The ontology registry does not itself decide which engines fire. The activation matrix does not classify claims. These artefacts MUST be version-bound and cross-referenced by immutable IDs and digests.

### V2.8.1 Baseline preservation

The existing 15 families, 128 domain names, FAM-01–FAM-15 IDs and DOM-001–DOM-128 IDs are retained as the v1.0.1 baseline pending formal audit. Their count and stable identifiers MUST NOT be changed merely to make the taxonomy appear more comprehensive.

Any proposed new domain, retirement, split, merge, rename or family reassignment requires:
- a documented coverage gap or demonstrated ambiguity;
- impact analysis against existing IDs, records, aliases, classifier rules and matrix entries;
- a backward-compatibility and migration decision;
- positive, negative, ambiguous and boundary test cases;
- owner approval and a signed registry revision.

Existing IDs MUST NOT be silently reused. Retired IDs remain reserved and resolvable for historical records.

### V2.8.2 Required domain entry schema

Every active domain entry MUST contain, at minimum:

- `domain_id`, `canonical_name`, `family_id`, `status`;
- `definition`;
- `scope_inclusions`;
- `scope_exclusions`;
- `parent_domain_ids` and `child_domain_ids`, where applicable;
- `aliases` and `deprecated_terms`;
- `related_domain_ids`;
- `overlap_rules`;
- `classification_features` and `classification_constraints`;
- `precedence_rules` or an explicit declaration that no precedence applies;
- positive examples;
- negative examples;
- ambiguous examples and expected hold/split behaviour;
- version, effective date, change rationale and predecessor reference;
- content digest, approver identity, signature and revocation state.

No field may be silently omitted because a domain appears obvious. Where a property is not applicable, record an explicit typed NOT_APPLICABLE value and rationale.

### V2.8.3 Family entry schema

Every family MUST have a permanent family ID, canonical name, definition, organising principle, inclusion criteria, exclusion criteria, member-domain IDs, and rationale for membership. A family is a taxonomy grouping; it is not automatically an engine profile or a claim-level multi-domain assignment.

Each active domain MUST have exactly one primary family. Cross-disciplinary relations belong in ontology relations and must not be represented by duplicating the domain into multiple primary families.

### V2.8.4 Completeness review

The ontology review MUST test:
- coverage of broad knowledge areas and practical activity areas;
- coverage of specialist and interdisciplinary areas;
- duplicated or overlapping domain concepts;
- category-level consistency (discipline, profession, activity, evidence type, legal instrument, sector, and method are not interchangeable);
- whether parent/child relationships are appropriate;
- whether each domain has usable and distinguishable boundaries;
- whether out-of-catalogue inputs can be safely held or routed for controlled ontology change.

A coverage gap is not automatically a reason to add a domain. First determine whether it is correctly covered by an existing domain, alias, child concept, related-domain relation or task type. Add a domain only where a distinct stable subject area cannot be represented adequately without damaging classification precision.

The review MUST record its scope, reference taxonomy sources, reviewers, decision criteria, candidate gaps, disposition of each candidate, and unresolved limitations. “128 entries exist” and “family counts sum to 128” are integrity checks, not completeness evidence.

## V2.9 Activation matrix requirements

For every active domain, the matrix MUST contain exactly 24 ordered entries corresponding to steps 11–34. Each entry MUST specify:
- canonical step number and engine ID;
- FIRE or SKIP decision;
- activation condition;
- claim/field scope;
- prerequisites and preconditions;
- trigger evaluation semantics;
- approved skip reason where SKIP is permitted;
- measurement, evidence, mode and policy references;
- domain/ontology/matrix/ruleset versions;
- approver, signature, digest, effective date and revocation state.

The production matrix MUST contain 128 × 24 = 3,072 validated decisions for the exact approved catalogue version. A changed domain catalogue invalidates the affected matrix version and requires impact analysis and requalification.

Missing, incomplete, duplicate, stale, unsigned, revoked or invalid matrix content MUST block production domain-dependent dispatch and prevent a successful conformant close. Synthetic matrices are permitted only in TEST_ONLY fixtures and MUST be visibly labelled as synthetic.

## V2.10 Domain and matrix test programme

The conformance suite MUST use stable unique test identifiers and trace each test to requirements, ontology entries, matrix cells, engine contracts and result evidence.

Minimum test layers:
1. Catalogue uniqueness and referential integrity.
2. Exactly one primary family per active domain.
3. Family member counts and membership reconciliation.
4. Domain definition completeness.
5. Inclusion/exclusion boundary tests.
6. Alias and deprecated-term resolution.
7. Parent/child and related-domain integrity.
8. Overlap and precedence tests.
9. Positive classification tests for every active domain.
10. Negative classification tests for every active domain.
11. Ambiguous and boundary tests for every domain pair or documented overlap class.
12. Unknown/out-of-catalogue input tests.
13. Compound-claim split tests.
14. Insufficient-information and unresolved-domain hold tests.
15. Determinism and pinned-version replay tests.
16. Full 3,072-cell matrix schema and semantic validation.
17. FIRE precondition and execution tests for every FIRE cell.
18. SKIP trigger and reason-code tests for every SKIP cell.
19. Criticality conflict tests proving mandatory/triggered conditional positions cannot be suppressed.
20. Missing, stale, revoked and invalid-signature artefact tests.
21. Migration and backward-compatibility tests for registry changes.
22. Regression tests for every previously approved classification vector.

Coverage accounting MUST report both test count and distinct requirement/domain/matrix-cell coverage. A test that merely loads a row does not prove its semantic correctness. A synthetic fixture does not qualify a production artefact.

## V2.11 Determinism and execution identity

Every behaviour-affecting input MUST be pinned or captured: specification version, record schema, engine binding manifest, ontology registry, classifier/ruleset, activation matrix, criticality table, policy sets, evidence methods, runtime/library versions, configuration and any model/version used.

A deterministic operation MUST produce the same result for the same canonical inputs and pinned versions. Nondeterministic operations MUST be declared, their input/output and environment retained, and their results MUST NOT silently become MODE 1 facts. Any permitted use of model-generated suggestions must remain distinguishable from verified evidence and pass the ordinary promotion gates.

## V2.12 ARC close and sealing

ARC close MUST distinguish proposed status from sealed status.

1. Calculate the proposed run status from all required slot and claim outcomes.
2. Construct the close event with lifecycle sequence, claim summary, slot summary, artefact versions and integrity references.
3. Persist the event using the approved atomic storage procedure.
4. Read the persisted event back from the authoritative store.
5. Independently verify the event content, lifecycle ordering, claim/slot summaries, signatures and integrity links.
6. Mark the run SEALED only after all required verification succeeds.

If persistence, read-back or verification fails or is indeterminate, the run MUST remain UNSEALED or an explicitly defined uncertain state. A successful function return or process exit code alone is not proof of durable closure.

## V2.13 Capability and qualification claims

Capability names MUST be accompanied by operational definitions, test protocols, benchmark datasets, adversarial cases, environment identity, independent review requirements and acceptance thresholds.

The system MUST distinguish architecture, implemented functionality, demonstrated task performance and independently qualified capability. No capability score, benchmark result or component name may be represented as proof of general intelligence, consciousness or human-equivalent understanding without a separately defined and defensible evaluation standard.

## V2.14 Conformance and release gate

A v2.0.0 DRAFT implementation is not conformant merely because it parses this document or passes synthetic self-tests. Qualification requires exact source revision, environment, pinned artefacts, test commands, raw outputs, independent review and explicit status for each requirement.

The following remain NOT QUALIFIED until separately evidenced:
- the complete production ontology registry;
- all production classifier rules and precedence;
- the signed 128 × 24 activation matrix;
- all 39 engine contracts and bindings;
- ARC run/claim aggregation and close sealing;
- the seven-gate MODE 0 → MODE 1 promotion path;
- security, durability, recovery and independent qualification.

## V2.15 Change log

| Change ID | Area | Version 2 treatment |
|---|---|---|
| V2-001 | Run/claim outcomes | Separate dimensions and loss-preserving aggregation |
| V2-002 | Empty claims | Reject before ARC_OPEN |
| V2-003 | Held/partial claims | Explicit claim isolation and promotion restriction |
| V2-004 | Skip logic | Unknown trigger cannot authorise skip |
| V2-005 | Domain timing | One authoritative post-PACK controller checkpoint |
| V2-006 | Domain ontology | Separate catalogue, registry and matrix |
| V2-007 | Taxonomy completeness | Formal coverage review; no arbitrary domain inflation |
| V2-008 | Matrix | Explicit 3,072-cell population and semantic tests |
| V2-009 | Determinism | Pin all behaviour-affecting versions |
| V2-010 | ARC close | Persist, read back, independently verify, then seal |
| V2-011 | Capability claims | Operational definitions and evidence-based qualification |

## V2.16 Explicit limitations

This v2.0.0 DRAFT does not claim that:
- the current 128-domain taxonomy is complete;
- the production 3,072-cell matrix exists or is approved;
- the classifier has been independently validated;
- every domain has a complete definition and boundary test suite;
- the runtime implements these amendments;
- any new domain or family has been approved;
- the system is production-qualified or released.

Those claims require separate evidence and approval. This section is part of the successor master and MUST remain visible until each limitation is closed by a controlled revision.


# 3. DOCUMENT 1 — VERSION 1.0.1 PREDECESSOR SPECIFICATION (LAST RATIFIED BASELINE)

**Source file:** `archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md`

# Axi0mPr1me — Master System Specification

**Specification version:** 1.0.1  
**Status:** OWNER-RATIFIED MAINTENANCE REVISION 1.0.1 — FINAL BUILD BASELINE; PRODUCTION AND RELEASE REMAIN GATED BY §22  
**Scope:** Complete Axi0mPr1me system: specification, runtime, records and storage, SPINES, SKILLS, ORCS, domains, ARC ORC, controlled artefacts, evidence, security, interfaces, observability, testing, qualification, deployment, backup, recovery and migration.  
**Architecture:** 10 record fields · 6 SPINES · 29 SKILLS · 4 ORCS · 39 canonical engines · 39 execution positions · 128 domains · 15 families · 2 modes · 7 promotion gates · 1 ARC ORC controller.  
**Source basis:** the owner-ratified v1.0.0 specification; the earlier unratified corrected technical draft labelled v1.0.1; the Axi0mPr1me Library source set; the uploaded field-to-engine matrix; and the recorded owner decisions in this rebuild. This version is the single ratified Axi0mPr1me build authority. Superseded drafts are retained as historical evidence, not parallel authorities.  
**Implementation status:** NOT ASSESSED. This is the build specification, not proof that software has been implemented, tested or released.

---

**Document ID:** AXI0MPR1ME-MASTER-SPECIFICATION  
**Effective date:** 2026-12-20  
**Canonical repository file:** `Axi0mPr1me_MASTER_SPECIFICATION.md`

## Document control and interpretation

### Ratification record

| Item | Recorded disposition |
|---|---|
| Document | Axi0mPr1me Master System Specification |
| Version | 1.0.1 (maintenance revision; supersedes v1.0.0) |
| Approval authority | Axi0mPr1me repository owner |
| Ratification date | 2026-12-20 |
| Approval evidence | Explicit owner instruction in this session to apply the listed maintenance corrections and publish the revised master specification to Git. |
| Ratification scope | The complete system architecture and requirements inherited from v1.0.0, plus the v1.0.1 corrections to identifier-keyed binding validation, pre-open diagnostic namespaces, deterministic held-claim/run-status aggregation, historical test evidence boundaries, early schema freezing and the Phase 1–3 build sequence. |
| Build authority | Granted. Foundational implementation may begin against this specification, subject to the phase gates and fail-closed restrictions in §§15, 22 and 23. |
| Production/release authority | Not granted by this ratification. Missing or unsigned production controlled artefacts, runtime qualification and independent release evidence remain blockers. |
| Cryptographic approval receipt | NOT_AVAILABLE. This ratification records the owner's written approval; it does not claim a detached digital signature, trusted-key identity or cryptographically signed approval receipt. |

This is the single normative Axi0mPr1me specification for the rebuild. Earlier working drafts and review reports are superseded. Their content may be consulted for historical provenance, but they do not override this document. The original source files are preserved under `archive/superseded/` in the repository and in the Library where available.

### Revision lineage

| Version | Status and relationship |
|---|---|
| `1.0.0` | Initial owner-ratified build baseline, published on 2026-12-20. Its exact published bytes are preserved at `archive/superseded/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_0.md`. |
| `1.0.1` | Current owner-ratified maintenance revision. It preserves the v1.0.0 architecture and adds the explicit validation, audit-namespace, aggregation, schema-freeze and build-runner requirements recorded in this revision. |

The earlier Library source file named `AXI0MPR1ME_MASTER_SPECIFICATION_v1_0_1_CORRECTED.md` was an unratified technical draft used as source material. It is not the repository-published v1.0.1 document and has no separate normative authority.

### Status labels

| Label | Meaning |
|---|---|
| `PROPOSED` | Present in this draft; not yet approved as authoritative. |
| `DRAFT — REQUIRES APPROVAL` | A specific rule, algorithm, schema, policy or sequence remains a proposal and must not be treated as an approved execution authority. |
| `APPROVED` | Approved for a stated scope by the designated authority, with the approval evidence recorded. A cryptographic signature remains separately required wherever a controlled artefact or workflow requires one. Approval of this specification does not approve absent or unsigned controlled artefacts. |
| `OPEN` | An unresolved blocker or decision. |
| `PASS` | The named requirement was tested and passed with retained evidence. |
| `FAIL` | The named requirement was tested and failed. |
| `NOT_TESTED` | No test was performed. It is not a pass. |
| `NOT_PROVED` | Available evidence does not establish the claim. |
| `UNKNOWN` | The relevant state cannot currently be determined. |
| `CONFLICT` | Two or more relevant items disagree and the conflict is retained. |
| `NOT_AVAILABLE` | The required resource, authority, artifact or capability is unavailable. |
| `PARTIAL` | Some defined work succeeded, but the complete requirement did not. |

### Normative language

Only five normative words are used: **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY**. They have their ordinary standards meanings. No other word is a defined normative keyword in this specification.

### Governing principles

1. No unknown, ambiguous, missing, unsupported, unauthenticated or unmeasured value is silently guessed.
2. A hash proves byte identity relative to the hashed bytes; it does not prove truth, authorship, authority, independence or semantic support.
3. A parser pass proves that input was syntactically parseable under that parser; it does not prove runtime behaviour.
4. An exit code of zero proves only that the process returned zero; it does not prove the required work occurred.
5. A test proves only the behaviours it actually exercised, in the environment in which it ran.
6. An implementation class is not automatically a canonical engine. A canonical engine identity and a firing position are separate concepts.
7. A skipped position is still represented. A represented position is not necessarily executed.
8. MODE 0 and MODE 1 are distinct immutable record modes. Promotion creates a new record; it never edits the original.
9. Integrity, provenance, evidential support, reviewer independence, authority and truth are separate properties.
10. Every real implementation input remains visible. No missing artefact or untested rule may be treated as complete.

## 0. Scope and governing invariants

Axi0mPr1me is a fixed-order, domain-aware information-processing and knowledge system. It takes raw inputs, preserves them, splits compound material into atomic claims, structures those claims as ten-field records, processes them through 39 canonical engines, classifies them into one of 128 domains, assesses evidence, preserves conflicts and history, and stores qualified knowledge.

The complete rebuild includes the following workstreams:

1. Canonical specification and product requirements.
2. Runtime and the 39-engine execution system.
3. Ten-field record model, database and append-only event/record storage.
4. ARC ORC orchestration, execution lifecycle and recovery.
5. Domain ontology, classifier, activation matrix, criticality and controlled artefacts.
6. Evidence ingestion, provenance, verification and seven-gate promotion.
7. Identity, access control, cryptographic trust, key custody and audit.
8. User interface, command interface and external APIs/adapters.
9. Diagnostics, observability, operator reporting and audit exports.
10. Automated testing, independent verification and qualification.
11. Packaging, installation, configuration and deployment.
12. Backup, restore, disaster recovery and operational continuity.
13. Source inventory, migration, repository governance and historical preservation.

The governing invariants are:

1. A record has exactly ten fields in the fixed order in §2.
2. The system has exactly 39 canonical firing-engine identities and 39 fixed execution positions.
3. Engine IDs identify engines; step numbers identify positions. They are never interchangeable.
4. SPINES, SKILLS and ORCS are the six/29/four engine classes. ARC ORC is the controller above them, not a fortieth engine.
5. Each atomic claim has one domain and one family, or is explicitly held as unresolved.
6. The 128 × 24 activation matrix controls applicability of steps 11–34. A separate 39-position criticality table controls mandatory/conditional/optional treatment and failure consequences.
7. A normal ARC run represents all 39 positions exactly once, in order, and has OPEN and CLOSE-AND-VERIFY controller events: 41 top-level lifecycle positions.
8. MODE 0 and MODE 1 are distinct. Promotion creates a new record; it never edits the original.
9. The eight verdicts, run status, workflow state and evidence status are separate vocabularies.
10. A hash proves identity of specified bytes, not truth, independence or authority. A signature authenticates a signing key under a trust arrangement; it does not prove a claim true.
11. A validly recorded execution failure is FAILED. A missing or untrustworthy close is UNSEALED.
12. Unknown, ambiguous, missing or unsupported values are held or rejected; they are never silently guessed.
13. No production dispatch or MODE 1 promotion occurs without the applicable signed controlled artefacts.
14. Historical records and source bytes are never overwritten. Corrections create new records or versions.
15. Test results apply only to the behaviour and environment actually tested. NOT_TESTED is never PASS.

## 1. System identity and architecture layers

Axi0mPr1me has seven architectural elements. The Controlled Artefacts element has explicit ownership because execution depends on versioned policies and registries; it is not an informal folder of configuration files.

| Element | Responsibility | Count / content |
|---|---|---|
| PRIME record | Stores one atomic claim in the canonical record structure | 10 fields |
| SPINES | Universal intake, registration, conversion, splitting, packing and logging | 6 engines |
| SKILLS | Performs specialised field- and claim-level operations | 29 engines |
| ORCS | Organises records and maintains knowledge structures | 4 engines |
| Domain system | Classifies atomic claims and selects domain-specific processing | 128 domains / 15 families |
| ARC ORC | Controls run opening, ordered dispatch, verification, closure and recovery | 1 controller above the 39 |
| Controlled Artefacts | Owns signed registries, manifests, matrices, policies, schemas and versioned execution rules | One governed artefact system |

The canonical firing-engine count is `6 + 29 + 4 = 39`. ARC ORC and supporting components do not increase that count.

### 1.1 Canonical model versus implementation lineage

The canonical model is not defined by the number of directories, classes, packages, agents, tools or helpers in any repository. Supporting classes and historical engines may exist without changing the canonical count.

The documented 10-PRIME lineage has described a separate ten-primary plus 39-subordinate coordinated-engine structure (49 coordinated components). The 10-PRIME-39 implementation lineage has reported 68 registered implementation classes. Those counts describe implementation structures and are not interchangeable with Axi0mPr1me's 39 canonical firing identities.

For any implementation registry:

- exactly 39 canonical engine identities MUST be bound to the 39 canonical positions;
- a supporting class, adapter, helper, compatibility component or historical engine MUST NOT create an extra canonical identity or position;
- unbound classes MUST be classified as support, compatibility, extension, retired or unresolved;
- the binding manifest MUST identify the exact implementation and version used for each canonical identity;
- a crosswalk is a design mapping until the live dispatcher and persistence layer prove that it is enforced.

### 1.2 Controlled Artefacts

Controlled Artefacts include at least the domain ontology, 128 × 24 activation matrix, 39-position criticality table, canonical engine binding manifest, record/schema definitions, relation and quantity vocabularies, sentinel and skip-reason registries, evidence-method and link-kind registries, authority/key registry, ARC event schema, aggregation rules and migration policy.

Every controlled artefact has a stable ID, version, canonical serialization, digest, owner, approval state, effective date, signature where required, revocation/supersession state and test vectors. A file's mere presence does not make it valid. ARC OPEN binds the exact artefact versions and digests used by a run.

**Common registry-envelope contract:** each machine-readable controlled registry MUST expose `schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `entries`, and `content_digest`. Each entry MUST have a stable `entry_id`; consumers MUST resolve entries by stable identifiers and MUST NOT infer identity from array position or display order. Lexicon/vocabulary registries MUST additionally expose `lexicon_version` as a distinct, immutable version identifier. `registry_version` identifies the complete registry artefact; `lexicon_version` identifies the term/alias set and its semantics. Both are pinned in adapter and run metadata where a lexicon is used. Version values are opaque identifiers; consumers MUST NOT infer compatibility by sorting or arithmetic comparison.

### 1.3 End-to-end operating model

`RAW INPUT → RECEIVE → REGISTER → CONVERT → SPLIT → READ/WORD/DEFINE/NAME/PLACE → PACK → DOMAIN ASSIGNMENT → DOMAIN-CONTROLLED STEPS 11–34 → LOG → ORCS KNOWLEDGE OPERATIONS → ARC CLOSE/VERIFY`.

Evidence and provenance are attached to the claim as external linked records throughout the flow. ARC ORC controls the run; Controlled Artefacts supplies the exact registries and policies; MODE 0/1 and the seven gates govern the epistemic status of claims. The user-facing product presents the records, processing results, conflicts, evidence, status and audit trail.

## 2. Canonical ten-field record

A committed record contains exactly these ten fields, in this order:

| # | Field | Type / allowed value | Meaning |
|---:|---|---|---|
| 1 | `SEQUENCE` | Positive integer | Unique monotonically increasing position in the append-only record ledger. |
| 2 | `LOCATION` | One canonical location identifier/value or approved unresolved sentinel | Where the record applies or originated. |
| 3 | `MODE` | Integer `0` or `1` | Thought or Reality. |
| 4 | `SOURCE` | One subject identifier/value | Subject of the proposition (the thing being described). |
| 5 | `RELATION` | One approved relation/predicate token | The predicate connecting SOURCE to TARGET. |
| 6 | `TARGET` | One target/object identifier/value | Object or endpoint of the proposition. |
| 7 | `QUANTITY` | One typed numeric value or approved sentinel | Magnitude, amount, count or measurement. |
| 8 | `RESULT` | One atomic claim/result value | What is asserted, derived or calculated. |
| 9 | `OBSERVATION` | One observed value or exact sentinel `UNOBSERVED` | What was actually observed or measured. |
| 10 | `CAUSE` | `NONE` or an existing earlier SEQUENCE integer | Asserted causal predecessor, not generic provenance or dependency. |

### 2.1 Exactly ten means exactly ten

A record MUST contain all ten keys and MUST NOT contain an eleventh key. Aliases, duplicate fields, verdicts, timestamps, hashes, engine identifiers, evidence arrays, reviewer identities or execution metadata MUST NOT be embedded as extra record fields.

Each field holds one typed value. A list or object containing multiple independent facts is not an atomic value and MUST be rejected or split into separate records. A stable reference token is permitted only where the relevant registry defines its syntax and semantics.

Field metadata is stored outside the record and bound to the record by SEQUENCE and canonical content hash.

### 2.2 Field-specific rules

- `SEQUENCE` is assigned by an atomic ledger allocator. It is strictly increasing across MODE 0 and MODE 1. It is never reset, reused or made to run backwards.
- `LOCATION` is one canonical token or value. Ambiguous location is unresolved, not guessed.
- `MODE` is exactly integer `0` or `1`. Booleans, strings, nulls and other values are invalid.
- `SOURCE` identifies the subject of the proposition, not the publisher, author, witness or evidence provider. Example: “Paris is the capital of France” has SOURCE=`Paris`, RELATION=`is-capital-of`, TARGET=`France`. The origin of the statement and the evidence provider are recorded in separate provenance metadata.
- `RELATION` is the predicate connecting SOURCE to TARGET and is one token from a versioned controlled vocabulary. An unknown relation remains unresolved; normalization MUST preserve the raw value and its transformation record.
- `TARGET` identifies the object or endpoint of the proposition. Multiple independent targets require splitting into separate atomic claims or a separately defined compound type.
- `QUANTITY` is constrained by its declared quantity kind and domain rule. There is no global non-negative rule. Negative temperature, elevation, signed change, financial loss and direction-sensitive measurements may be valid. Counts and intrinsically non-negative quantities may be constrained to non-negative values.
- `RESULT` stores the claim/result; it does not prove the claim true.
- `OBSERVATION` stores an observed value or exact sentinel `UNOBSERVED`. Numeric zero is a valid observation and MUST NOT mean “not measured”.
- `CAUSE` is `NONE` or an existing positive SEQUENCE lower than the current record's SEQUENCE. It represents asserted causal predecessor only. Generic dependency or source links are not CAUSE.

### 2.3 Quantity and observation metadata

Measurement metadata MUST bind to the record sequence and specify, where applicable: quantity kind, unit identifier, measurement method, instrument/source identity, measurement time, precision, uncertainty, calibration state, tolerance rule and policy version.

A missing observation MUST NOT be fabricated as zero, false, an empty string or a measured null. `UNOBSERVED` is a distinct sentinel.

### 2.4 Canonical serialization

Canonical record serialization MUST be deterministic:

- UTF-8 encoding;
- Unicode NFC for canonical stored text values, while preserving original bytes and original code-point sequence separately;
- fixed field order exactly as §2;
- no duplicate keys or non-finite numeric values;
- canonical decimal/rational representation for authoritative quantities; binary floating-point is not an authoritative stored quantity;
- no implicit unit conversion, rounding, locale parsing, case folding or whitespace rewriting during storage;
- schema, vocabulary and ruleset versions in the external envelope, not in the ten-field record.

Conversion creates a derived representation and records the transformation. It never overwrites the raw input.

### 2.5 Record identity and immutability

Record identity is the combination of ledger identity, SEQUENCE and canonical content hash. A correction creates a new record and a supersession/relation event. A prior record is never modified in place. A record hash establishes identity of the canonical bytes under the declared serialization; it does not establish truth or authority.

### 2.6 Evidence and provenance links

Every evidence/provenance link MUST be a separate immutable object with at least:

- unique immutable `link_id`;
- source record SEQUENCE and canonical record hash;
- target evidence receipt ID and source artifact hash;
- link kind from a versioned controlled registry;
- direction and relationship semantics;
- creator principal, creation time and authenticated signature;
- schema and registry versions;
- verification status, verification evidence and revocation/supersession state.

Both ends of the link MUST be independently resolved and hash-checked. Receipt signature and claim binding MUST be checked. A link MUST NOT be accepted solely because its identifier exists or its digest is internally consistent. The link-kind and record-type registry is a controlled artefact. Until a link kind is defined, versioned and validated, it cannot support MODE 1 promotion.

## 3. The 39 canonical firing engines

IDs are permanent canonical identities. SPINES apply to the universal record path. SKILLS perform their assigned field-scoped operations. ORCS operate over records, collections and knowledge structures.

### 3.1 SPINES — six engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 001 | RECEIVE | Capture raw input without loss. |
| 002 | REGISTER | Assign input/run identity and arrival metadata. |
| 003 | CONVERT | Create a derived representation while preserving the original. |
| 004 | SPLIT | Decompose compound input into ordered atomic claim units. |
| 014 | PACK | Build and validate the exact ten-field record candidate. |
| 038 | LOG | Append the committed record and associated integrity evidence. |

### 3.2 SKILLS — twenty-nine engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 005 | CHANGE | Produce a new version/change representation; never edit history. |
| 006 | TRACE | Follow source and provenance lineage. |
| 007 | LINK | Bind a record to a valid dependency, evidence or cause reference. |
| 008 | PROVE | Capture and assess evidence against an exact claim. |
| 009 | READ | Parse input into understood tokens under a pinned parser. |
| 010 | PLACE | Resolve location and context. |
| 011 | DEFINE | Resolve an approved versioned definition. |
| 012 | OPERATE | Apply an explicitly permitted operator. |
| 013 | WORD | Resolve vocabulary and term matching. |
| 015 | NAME | Identify the entity or item. |
| 016 | SORT | Classify into an approved class. |
| 020 | ORDER | Establish and enforce ledger/order constraints. |
| 021 | GRID | Build a matrix representation. |
| 022 | MAP | Build a graph representation. |
| 023 | COMPARE | Compare two typed values or records. |
| 024 | DIFFER | Compute and report a difference. |
| 025 | DEDUCE | Derive a conclusion that follows from explicit premises and rules. |
| 026 | INFER | Derive a defeasible or likely conclusion. |
| 027 | CALCULATE | Compute a numerical result. |
| 028 | PREDICT | Produce a future-value prediction. |
| 029 | WHY | Evaluate a causal explanation or model. |
| 030 | CONCLUDE | Assemble a conclusion from qualified parts. |
| 031 | RULE | Select and apply a declared truth or policy rule. |
| 032 | CHECK | Validate values, evidence gates and rule compliance. |
| 033 | AGREE | Test consistency or agreement. |
| 034 | CLASH | Detect and retain conflicts. |
| 035 | SEE | Record an observation. |
| 036 | STATE | Hold the active state of the run. |
| 037 | ACT | Execute an explicitly authorized action. |

### 3.3 ORCS — four engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 017 | GROUP | Gather like records. |
| 018 | INDEX | Build a deterministic lookup/index. |
| 019 | ARRANGE | Arrange records into a declared structure. |
| 039 | KNOW | Store and retrieve versioned knowledge. |

### 3.4 Count invariant

`6 + 29 + 4 = 39`. No support class, adapter, helper or controller may create a 40th canonical firing identity.

## 4. Immutable 39-position firing order

Engine IDs identify engines; step numbers identify positions. The order is fixed and is not ascending engine-ID order.

| Step | Engine ID | Engine | State transition |
|---:|---:|---|---|
| 01 | 001 | RECEIVE | Nothing → raw input captured. |
| 02 | 002 | REGISTER | Raw input → registered input identity and arrival metadata. |
| 03 | 003 | CONVERT | Raw representation → clean derived representation; raw preserved. |
| 04 | 004 | SPLIT | Compound input → ordered atomic parts. |
| 05 | 009 | READ | Parts → understood tokens. |
| 06 | 013 | WORD | Tokens → approved/matched terms. |
| 07 | 011 | DEFINE | Terms → versioned meanings. |
| 08 | 015 | NAME | Items → identified entities. |
| 09 | 010 | PLACE | Entities → contextualized items. |
| 10 | 014 | PACK | Parts → ten-field record candidate. |
| 11 | 020 | ORDER | Candidate/records → sequence-checked ordering. |
| 12 | 022 | MAP | Records → graph representation. |
| 13 | 021 | GRID | Records → matrix representation. |
| 14 | 035 | SEE | Input/evidence → observation record. |
| 15 | 036 | STATE | Record/run → explicit state. |
| 16 | 037 | ACT | Authorized request → action/result state. |
| 17 | 006 | TRACE | Record → provenance chain. |
| 18 | 007 | LINK | Record → validated dependency/evidence/cause link. |
| 19 | 005 | CHANGE | Current representation → new version candidate. |
| 20 | 016 | SORT | Record → defined class. |
| 21 | 023 | COMPARE | Two records/values → comparison result. |
| 22 | 024 | DIFFER | Two records/values → explicit difference. |
| 23 | 012 | OPERATE | Permitted operator and operands → operation application. |
| 24 | 027 | CALCULATE | Operands/operation → deterministic numeric result. |
| 25 | 025 | DEDUCE | Premises/rules → must-follow conclusion. |
| 26 | 026 | INFER | Evidence/defeasible rules → likely conclusion. |
| 27 | 028 | PREDICT | Versioned model/inputs → future-value prediction. |
| 28 | 029 | WHY | Declared effect/model → causal test or simulation. |
| 29 | 030 | CONCLUDE | Qualified parts → assembled conclusion. |
| 30 | 008 | PROVE | Claim → evidence/proof assessment. |
| 31 | 031 | RULE | Record → declared truth/policy rule applied. |
| 32 | 032 | CHECK | Record/evidence → pass, fail, hold or unresolved. |
| 33 | 033 | AGREE | Record versus record → consistency result. |
| 34 | 034 | CLASH | Record versus record → conflict result. |
| 35 | 038 | LOG | Approved record/event → append-only ledger row. |
| 36 | 017 | GROUP | Rows → deterministic groups. |
| 37 | 018 | INDEX | Rows → deterministic index. |
| 38 | 019 | ARRANGE | Rows → organized structure. |
| 39 | 039 | KNOW | Organized, qualified data → knowledge-base version. |

### 4.1 Eight immutable blocks

| Block | Steps | Count | Transition |
|---|---:|---:|---|
| A — Intake | 01–04 | 4 | Raw input → parts. |
| B — Understand | 05–09 | 5 | Parts → interpreted meaning. |
| C — Fill | 10 | 1 | Meaning → ten-field candidate. |
| D — Field work | 11–20 | 10 | Candidate → structured record state. |
| E — Reason | 21–29 | 9 | Records → reasoned result. |
| F — Verify | 30–34 | 5 | Result → evidence/rule/conflict assessment. |
| G — Record | 35 | 1 | Eligible data → durable ledger row. |
| H — Collect | 36–39 | 4 | Rows → organized knowledge. |

Total: `4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39`.

### 4.2 Fixed slots, activation and criticality

The 39 positions are immutable. No position may be removed, moved, renumbered, merged, duplicated or compacted. Every run manifest represents all positions 01–39 exactly once.

- **Fixed position** means the slot always exists at its canonical location.
- **Activation** means a domain-specific decision that an operation applies. The 128 × 24 matrix covers only steps 11–34.
- **Criticality** means the consequence of requiring, conditionally requiring or allowing an operation. It is determined by the separate 39-position criticality table.
- **FIRED**, **SKIPPED**, **FAILED** and **ABORTED** are execution outcomes, not activation or criticality values.

The v1.0.0 baseline criticality assignments are:

| Step | Engine | Criticality | Rule |
|---:|---|---|---|
| 01 | RECEIVE | MANDATORY | Capture the original input. |
| 02 | REGISTER | MANDATORY | Assign input and run identity. |
| 03 | CONVERT | MANDATORY | Preserve the raw input and produce the declared representation; a no-conversion case is a valid no-op. |
| 04 | SPLIT | MANDATORY | Establish one or more atomic claim units; an already atomic input passes through as one unit. |
| 05 | READ | MANDATORY | Parse the input under the pinned parser. |
| 06 | WORD | MANDATORY | Resolve terms or explicitly retain them as unknown. |
| 07 | DEFINE | MANDATORY | Resolve definitions or explicitly retain them as unresolved. |
| 08 | NAME | MANDATORY | Identify the subject/object entities or preserve unresolved identifiers. |
| 09 | PLACE | MANDATORY | Establish context/location or an approved unresolved value. |
| 10 | PACK | MANDATORY | Build and validate the ten-field candidate. |
| 11 | ORDER | MANDATORY | Enforce ledger ordering and sequence allocation. |
| 12 | MAP | OPTIONAL | Build graph structure when requested or needed. |
| 13 | GRID | OPTIONAL | Build matrix structure when requested or needed. |
| 14 | SEE | CONDITIONAL | Fire when an observation is available or the task requires observation. |
| 15 | STATE | MANDATORY | Persist the declared run/claim state transition. |
| 16 | ACT | OPTIONAL | Fire only for an explicitly authorised action. |
| 17 | TRACE | CONDITIONAL | Fire when source/provenance lineage is present or required by the task. |
| 18 | LINK | CONDITIONAL | Fire when a cause, dependency, evidence or record link must be checked. |
| 19 | CHANGE | OPTIONAL | Fire for an explicit correction, revision or supersession operation. |
| 20 | SORT | CONDITIONAL | Fire when a registered classification is required. |
| 21 | COMPARE | CONDITIONAL | Fire when two or more comparable values/records exist. |
| 22 | DIFFER | CONDITIONAL | Fire when a difference analysis is requested or required. |
| 23 | OPERATE | CONDITIONAL | Fire when a declared permitted operator is present. |
| 24 | CALCULATE | CONDITIONAL | Fire when a numeric calculation is present. |
| 25 | DEDUCE | CONDITIONAL | Fire when an explicit-premise derivation is applicable. |
| 26 | INFER | OPTIONAL | Fire when an explicitly permitted defeasible inference is requested. |
| 27 | PREDICT | OPTIONAL | Fire for a forecast/prediction task; output remains MODE 0. |
| 28 | WHY | OPTIONAL | Fire for an explicitly requested causal model or simulation. |
| 29 | CONCLUDE | CONDITIONAL | Fire when the run requires an assembled conclusion. |
| 30 | PROVE | CONDITIONAL | Fire when formal proof or evidence assessment is required, including promotion. |
| 31 | RULE | MANDATORY | Apply the governing record, mode and policy rules. |
| 32 | CHECK | MANDATORY | Validate the candidate and all applicable gates/checks. |
| 33 | AGREE | CONDITIONAL | Fire when consistency with other records is assessed. |
| 34 | CLASH | CONDITIONAL | Fire when conflict detection is required by the task or policy. |
| 35 | LOG | MANDATORY | Persist and verify the run/record event outcome. |
| 36 | GROUP | OPTIONAL | Build groups when requested or needed. |
| 37 | INDEX | OPTIONAL | Update/rebuild indexes when requested or needed. |
| 38 | ARRANGE | OPTIONAL | Arrange records when requested or needed. |
| 39 | KNOW | CONDITIONAL | Fire when a completed record is eligible for knowledge-store inclusion or retrieval. |

**Failure behaviour:** a MANDATORY failure produces FAILED. A CONDITIONAL operation MUST fire when its declared trigger is true; failure then produces FAILED. When its trigger is false, it receives a reasoned SKIPPED outcome. An OPTIONAL operation may be skipped; if explicitly requested and it fails while integrity remains trustworthy, the run is PARTIAL. Any storage, integrity, authentication or security failure that invalidates trust produces FAILED or UNSEALED as defined in §15.

The criticality table is separate from the activation matrix. For every domain, matrix positions 11 (ORDER), 15 (STATE), 31 (RULE) and 32 (CHECK) MUST be FIRE because they are MANDATORY. A matrix entry MUST NOT override a MANDATORY position or a triggered CONDITIONAL position. A CONDITIONAL position may be SKIP only when its trigger is false and the skip reason is recorded. Inconsistency between the signed table and matrix blocks dispatch. The table above is the v1.0.0 baseline; its machine-readable copy must be versioned and signed before production execution.

### 4.3 One slot, one canonical engine, one run-level outcome

Each position MUST resolve to exactly one canonical identity and one implementation binding for that run. It records exactly one run-level slot outcome. Where an engine works on several claims or fields, it may emit multiple ordered per-claim/per-field sub-decisions, but those are not extra firing positions.

A firing step MUST:

1. resolve its canonical engine identity and pinned implementation version;
2. check preconditions, criticality and activation decisions;
3. read only its declared inputs;
4. perform its assigned responsibility;
5. emit its declared result or valid no-op;
6. record before/after state hashes, request/result hashes, log references and outcome.

A step MUST NOT silently perform another engine's responsibility. Helper calls are sub-operations attributed to the canonical engine or controller event.

### 4.4 Slot outcomes and skip reasons

Every slot receives exactly one run-level outcome:

- `FIRED` — the canonical engine executed and produced a contract-valid transition;
- `SKIPPED` — the applicable criticality/activation rule did not require execution; a registered reason is mandatory;
- `FAILED` — an invoked engine failed its contract, validation or required side effect;
- `ABORTED` — execution did not proceed because an earlier failure or controller stop condition applied.

The slot event records the applicable reason code and, for multi-claim slots, the per-claim reasons. A skip MUST use a versioned code from the skip-reason registry. Free text may explain a code but cannot replace it. A failure MUST NOT be converted into a skip after the fact.

### 4.5 Controller events versus firing positions

ARC ORC OPEN and ARC ORC CLOSE-AND-VERIFY are controller lifecycle events, not canonical firing positions. Domain assignment, activation decisions, per-claim decisions, receipts and other controller operations may create auxiliary event-chain records. They MUST be identified as controller/claim events and MUST NOT be counted as additional canonical step positions.

## 5. Field-to-engine mapping

The six SPINES apply to the common record path. The table defines SKILL eligibility, not guaranteed invocation.

| Field | Applicable skill engines |
|---|---|
| SEQUENCE | ORDER, MAP, TRACE |
| LOCATION | PLACE, NAME, SEE, STATE, MAP |
| MODE | RULE, CHECK, AGREE, CLASH, INFER, PREDICT |
| SOURCE | TRACE, PROVE, NAME, READ |
| RELATION | WORD, DEFINE, READ, OPERATE |
| TARGET | NAME, READ, PLACE, SORT |
| QUANTITY | OPERATE, CALCULATE, GRID, SEE, CHANGE |
| RESULT | CALCULATE, DEDUCE, INFER, PREDICT, CONCLUDE, ACT |
| OBSERVATION | SEE, PROVE, CHECK, COMPARE, DIFFER, STATE |
| CAUSE | WHY, LINK, MAP, DEDUCE, CONCLUDE |

An engine fires only when its approved domain profile enables the position, the field/claim is applicable and the declared preconditions pass. Otherwise it receives an explicit skip outcome. Field mappings do not authorize a new engine or step.

All ten fields remain present. An inapplicable field uses an approved typed sentinel; it is not deleted. `OBSERVATION` uses `UNOBSERVED` when not measured.

### 5.1 Reconciled legacy field-to-engine matrix

The owner-supplied `field_engine_matrix.png` uses legacy engine labels. Those labels have been mapped to the permanent canonical engine identities below. The matrix columns are in canonical engine-ID order, not firing-position order. `PRIME` in the image means the canonical `PACK` SPINE (engine ID `014`); it is not an additional engine. The six SPINES are the common record path and therefore appear for all ten fields. The four ORCS remain whole-record/collection operations and are not field-scoped SKILLS.

The field-mapping validator MUST key every column/mapping by `canonical_engine_id`, not by column index, row index or array position. `canonical_engine_id` is the permanent identity key; `canonical_step_no` is a separate property resolved from the canonical position registry in §4. Validation MUST establish a bijection of exactly 39 unique engine IDs to exactly 39 unique firing positions, verify the ID/name/class tuple against §3, and verify the ID/step tuple against §4. Reordering the serialized rows or columns MUST NOT change the resolved engine identity or firing position.

| Legacy image label | Canonical engine ID | Canonical engine | Class |
|---|---:|---|---|
| INPUT | 001 | RECEIVE | SPINE |
| INGESTION | 002 | REGISTER | SPINE |
| LOSSLESS_CONV | 003 | CONVERT | SPINE |
| DECOMPOSITION | 004 | SPLIT | SPINE |
| TRANSFORMATION | 005 | CHANGE | SKILL |
| PROVENANCE | 006 | TRACE | SKILL |
| DEPENDENCY | 007 | LINK | SKILL |
| EVIDENCE | 008 | PROVE | SKILL |
| INTERPRETER | 009 | READ | SKILL |
| CONTEXT | 010 | PLACE | SKILL |
| DEFINITION | 011 | DEFINE | SKILL |
| OPERATOR | 012 | OPERATE | SKILL |
| LEXICON | 013 | WORD | SKILL |
| PRIME | 014 | PACK | SPINE |
| IDENTIFICATION | 015 | NAME | SKILL |
| CLASSIFIER | 016 | SORT | SKILL |
| GROUPER | 017 | GROUP | ORC |
| INDEXER | 018 | INDEX | ORC |
| ORGANISATION | 019 | ARRANGE | ORC |
| SEQUENCER | 020 | ORDER | SKILL |
| MATRIX | 021 | GRID | SKILL |
| GRAPH | 022 | MAP | SKILL |
| COMPARISON | 023 | COMPARE | SKILL |
| DIFFERENCE | 024 | DIFFER | SKILL |
| DEDUCER | 025 | DEDUCE | SKILL |
| INFERER | 026 | INFER | SKILL |
| CALCULATOR | 027 | CALCULATE | SKILL |
| PREDICTOR | 028 | PREDICT | SKILL |
| CAUSAL | 029 | WHY | SKILL |
| CONCLUSION | 030 | CONCLUDE | SKILL |
| TRUTH_TABLE | 031 | RULE | SKILL |
| VERIFICATION | 032 | CHECK | SKILL |
| CONSISTENCY | 033 | AGREE | SKILL |
| CONFLICT | 034 | CLASH | SKILL |
| OBSERVATION | 035 | SEE | SKILL |
| STATE | 036 | STATE | SKILL |
| ACTION | 037 | ACT | SKILL |
| LEDGER | 038 | LOG | SPINE |
| KNOWLEDGE | 039 | KNOW | ORC |

**Source inspection and comparison:** the uploaded image is 2048 × 716 pixels, 191,825 bytes, SHA-256 `aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2`. Its 39 columns and ten field rows were inspected and compared with §5 after canonicalising the legacy labels. Result: **10/10 field rows match; zero missing and zero extra field-scoped SKILL mappings; 39/39 column labels reconciled**. The first four SPINES, `PACK` and `LOG` appear on every field row, as required by the common record path. This is design-reference reconciliation only. The image is not an executable adapter contract, signed policy artefact, domain activation matrix or runtime qualification result.

## 6. Domains and families

Every atomic claim MUST be assigned exactly one approved domain and one family before domain-dependent middle-slot dispatch. A compound input may contain multiple claims; SPLIT creates atomic claim units with parent/child provenance links. A mixed envelope is not forced into one arbitrary domain.

### 6.1 Canonical 128-domain catalogue

The 128 domain names and 15 family counts below are the owner-ratified v1.0.0 catalogue. Stable identifiers are assigned deterministically in listed order: families `FAM-01` through `FAM-15`; domains `DOM-001` through `DOM-128`. Domain numbering continues across family boundaries and never restarts. Definitions, aliases, classifier precedence and changes are maintained in the signed ontology registry. The catalogue itself is the baseline; the machine-readable registry is a controlled artefact.

| Family | Domains | Count |
|---|---|---:|
| 01 Math & logic | Arithmetic; Algebra; Geometry; Calculus; Statistics; Probability; Number theory; Logic | 8 |
| 02 Physical science | Physics; Chemistry; Astronomy; Astrophysics; Cosmology; Geology; Seismology; Meteorology; Oceanography; Climatology | 10 |
| 03 Life & health | Biology; Medicine; Anatomy; Pharmacology; Genetics; Ecology; Veterinary; Botany; Zoology; Microbiology; Public health; Epidemiology; Nutrition | 13 |
| 04 Measurement & forensics | Metrology; Measurement science; Forensics; Ballistics; Toxicology; Pathology | 6 |
| 05 Law & order | Law; Contracts; Statute; Evidence law; Criminology; Policing; Intelligence | 7 |
| 06 Money | Finance; Accounting; Economics; Markets; Insurance; Tax; Banking | 7 |
| 07 Engineering & computing | Engineering; Civil; Mechanical; Electrical; Software; Computer science; Data; Networking; Security; Robotics; Automation; Telecommunications | 12 |
| 08 Language & arts | Linguistics; Grammar; Translation; Literature; Poetry; Music; Art; Film; Photography; Dance | 10 |
| 09 Time & place | History; Archaeology; Palaeontology; Genealogy; Geography; Cartography; Demography | 7 |
| 10 Everyday & body | Agriculture; Cooking; Sport; Coaching; Physical training | 5 |
| 11 Mind & society | Psychology; Psychiatry; Sociology; Anthropology; Education; Philosophy; Ethics; Religion | 8 |
| 12 Talk & evidence | Gossip; Journalism; Rumour; Testimony; Hearsay; Interview; Social media; Advertising | 8 |
| 13 Built & moved | Warfare; Strategy; Logistics; Navigation; Surveying; Architecture; Construction; Manufacturing; Transport; Aviation; Maritime; Rail; Traffic | 13 |
| 14 Emergencies & industry | Emergency services; Disaster response; Energy; Utilities; Mining; Forestry; Astronautics | 7 |
| 15 Checks & standards | Survey research; Polling; Audit; Compliance; Quality control; Standards; Certification | 7 |
| **Total** | **128 domains across 15 families** | **128** |

#### Stable domain identifiers

The following ID assignment is part of the ratified v1.0.0 baseline and is generated from the catalogue order above.

| Family ID | Family | Domain ID | Domain |
|---|---|---|---|
| FAM-01 | Math & logic | DOM-001 | Arithmetic |
| FAM-01 | Math & logic | DOM-002 | Algebra |
| FAM-01 | Math & logic | DOM-003 | Geometry |
| FAM-01 | Math & logic | DOM-004 | Calculus |
| FAM-01 | Math & logic | DOM-005 | Statistics |
| FAM-01 | Math & logic | DOM-006 | Probability |
| FAM-01 | Math & logic | DOM-007 | Number theory |
| FAM-01 | Math & logic | DOM-008 | Logic |
| FAM-02 | Physical science | DOM-009 | Physics |
| FAM-02 | Physical science | DOM-010 | Chemistry |
| FAM-02 | Physical science | DOM-011 | Astronomy |
| FAM-02 | Physical science | DOM-012 | Astrophysics |
| FAM-02 | Physical science | DOM-013 | Cosmology |
| FAM-02 | Physical science | DOM-014 | Geology |
| FAM-02 | Physical science | DOM-015 | Seismology |
| FAM-02 | Physical science | DOM-016 | Meteorology |
| FAM-02 | Physical science | DOM-017 | Oceanography |
| FAM-02 | Physical science | DOM-018 | Climatology |
| FAM-03 | Life & health | DOM-019 | Biology |
| FAM-03 | Life & health | DOM-020 | Medicine |
| FAM-03 | Life & health | DOM-021 | Anatomy |
| FAM-03 | Life & health | DOM-022 | Pharmacology |
| FAM-03 | Life & health | DOM-023 | Genetics |
| FAM-03 | Life & health | DOM-024 | Ecology |
| FAM-03 | Life & health | DOM-025 | Veterinary |
| FAM-03 | Life & health | DOM-026 | Botany |
| FAM-03 | Life & health | DOM-027 | Zoology |
| FAM-03 | Life & health | DOM-028 | Microbiology |
| FAM-03 | Life & health | DOM-029 | Public health |
| FAM-03 | Life & health | DOM-030 | Epidemiology |
| FAM-03 | Life & health | DOM-031 | Nutrition |
| FAM-04 | Measurement & forensics | DOM-032 | Metrology |
| FAM-04 | Measurement & forensics | DOM-033 | Measurement science |
| FAM-04 | Measurement & forensics | DOM-034 | Forensics |
| FAM-04 | Measurement & forensics | DOM-035 | Ballistics |
| FAM-04 | Measurement & forensics | DOM-036 | Toxicology |
| FAM-04 | Measurement & forensics | DOM-037 | Pathology |
| FAM-05 | Law & order | DOM-038 | Law |
| FAM-05 | Law & order | DOM-039 | Contracts |
| FAM-05 | Law & order | DOM-040 | Statute |
| FAM-05 | Law & order | DOM-041 | Evidence law |
| FAM-05 | Law & order | DOM-042 | Criminology |
| FAM-05 | Law & order | DOM-043 | Policing |
| FAM-05 | Law & order | DOM-044 | Intelligence |
| FAM-06 | Money | DOM-045 | Finance |
| FAM-06 | Money | DOM-046 | Accounting |
| FAM-06 | Money | DOM-047 | Economics |
| FAM-06 | Money | DOM-048 | Markets |
| FAM-06 | Money | DOM-049 | Insurance |
| FAM-06 | Money | DOM-050 | Tax |
| FAM-06 | Money | DOM-051 | Banking |
| FAM-07 | Engineering & computing | DOM-052 | Engineering |
| FAM-07 | Engineering & computing | DOM-053 | Civil |
| FAM-07 | Engineering & computing | DOM-054 | Mechanical |
| FAM-07 | Engineering & computing | DOM-055 | Electrical |
| FAM-07 | Engineering & computing | DOM-056 | Software |
| FAM-07 | Engineering & computing | DOM-057 | Computer science |
| FAM-07 | Engineering & computing | DOM-058 | Data |
| FAM-07 | Engineering & computing | DOM-059 | Networking |
| FAM-07 | Engineering & computing | DOM-060 | Security |
| FAM-07 | Engineering & computing | DOM-061 | Robotics |
| FAM-07 | Engineering & computing | DOM-062 | Automation |
| FAM-07 | Engineering & computing | DOM-063 | Telecommunications |
| FAM-08 | Language & arts | DOM-064 | Linguistics |
| FAM-08 | Language & arts | DOM-065 | Grammar |
| FAM-08 | Language & arts | DOM-066 | Translation |
| FAM-08 | Language & arts | DOM-067 | Literature |
| FAM-08 | Language & arts | DOM-068 | Poetry |
| FAM-08 | Language & arts | DOM-069 | Music |
| FAM-08 | Language & arts | DOM-070 | Art |
| FAM-08 | Language & arts | DOM-071 | Film |
| FAM-08 | Language & arts | DOM-072 | Photography |
| FAM-08 | Language & arts | DOM-073 | Dance |
| FAM-09 | Time & place | DOM-074 | History |
| FAM-09 | Time & place | DOM-075 | Archaeology |
| FAM-09 | Time & place | DOM-076 | Palaeontology |
| FAM-09 | Time & place | DOM-077 | Genealogy |
| FAM-09 | Time & place | DOM-078 | Geography |
| FAM-09 | Time & place | DOM-079 | Cartography |
| FAM-09 | Time & place | DOM-080 | Demography |
| FAM-10 | Everyday & body | DOM-081 | Agriculture |
| FAM-10 | Everyday & body | DOM-082 | Cooking |
| FAM-10 | Everyday & body | DOM-083 | Sport |
| FAM-10 | Everyday & body | DOM-084 | Coaching |
| FAM-10 | Everyday & body | DOM-085 | Physical training |
| FAM-11 | Mind & society | DOM-086 | Psychology |
| FAM-11 | Mind & society | DOM-087 | Psychiatry |
| FAM-11 | Mind & society | DOM-088 | Sociology |
| FAM-11 | Mind & society | DOM-089 | Anthropology |
| FAM-11 | Mind & society | DOM-090 | Education |
| FAM-11 | Mind & society | DOM-091 | Philosophy |
| FAM-11 | Mind & society | DOM-092 | Ethics |
| FAM-11 | Mind & society | DOM-093 | Religion |
| FAM-12 | Talk & evidence | DOM-094 | Gossip |
| FAM-12 | Talk & evidence | DOM-095 | Journalism |
| FAM-12 | Talk & evidence | DOM-096 | Rumour |
| FAM-12 | Talk & evidence | DOM-097 | Testimony |
| FAM-12 | Talk & evidence | DOM-098 | Hearsay |
| FAM-12 | Talk & evidence | DOM-099 | Interview |
| FAM-12 | Talk & evidence | DOM-100 | Social media |
| FAM-12 | Talk & evidence | DOM-101 | Advertising |
| FAM-13 | Built & moved | DOM-102 | Warfare |
| FAM-13 | Built & moved | DOM-103 | Strategy |
| FAM-13 | Built & moved | DOM-104 | Logistics |
| FAM-13 | Built & moved | DOM-105 | Navigation |
| FAM-13 | Built & moved | DOM-106 | Surveying |
| FAM-13 | Built & moved | DOM-107 | Architecture |
| FAM-13 | Built & moved | DOM-108 | Construction |
| FAM-13 | Built & moved | DOM-109 | Manufacturing |
| FAM-13 | Built & moved | DOM-110 | Transport |
| FAM-13 | Built & moved | DOM-111 | Aviation |
| FAM-13 | Built & moved | DOM-112 | Maritime |
| FAM-13 | Built & moved | DOM-113 | Rail |
| FAM-13 | Built & moved | DOM-114 | Traffic |
| FAM-14 | Emergencies & industry | DOM-115 | Emergency services |
| FAM-14 | Emergencies & industry | DOM-116 | Disaster response |
| FAM-14 | Emergencies & industry | DOM-117 | Energy |
| FAM-14 | Emergencies & industry | DOM-118 | Utilities |
| FAM-14 | Emergencies & industry | DOM-119 | Mining |
| FAM-14 | Emergencies & industry | DOM-120 | Forestry |
| FAM-14 | Emergencies & industry | DOM-121 | Astronautics |
| FAM-15 | Checks & standards | DOM-122 | Survey research |
| FAM-15 | Checks & standards | DOM-123 | Polling |
| FAM-15 | Checks & standards | DOM-124 | Audit |
| FAM-15 | Checks & standards | DOM-125 | Compliance |
| FAM-15 | Checks & standards | DOM-126 | Quality control |
| FAM-15 | Checks & standards | DOM-127 | Standards |
| FAM-15 | Checks & standards | DOM-128 | Certification |

### 6.2 Domain and family classification

Classification MUST be deterministic under pinned ontology and classifier versions. It MUST consider the atomic claim's subject, relation, target, context and declared task type. It MUST NOT rely only on a keyword hit, and MUST NOT use the activation matrix to decide the domain.

If multiple domains materially apply, SPLIT the input into atomic claims where possible. If a claim remains genuinely ambiguous, mark it `UNRESOLVED_DOMAIN` and hold it. Do not select an arbitrary domain, assign multiple families to one atomic claim, or let a language model invent an activation profile.

### 6.3 Domain assignment — after PACK, before step 11

ARC ORC assigns each atomic claim its domain and family **after step 10 (PACK) and before step 11 (ORDER)**. This resolves the earlier timing conflict: PACK supplies the structured subject–predicate–object candidate and claim fields needed for classification. The classification operation is an ARC ORC controller checkpoint, not a 40th engine and not an additional firing position.

For Axi0mPr1me v1.0.0, this subject–predicate–object definition supersedes earlier draft wording that used SOURCE for the supplier/origin of a claim. Supplier, author, publisher and evidence-source information remains in external provenance metadata.

The classifier is pinned to a versioned ontology and classifier/ruleset. Its permitted inputs are:

1. the original raw input and exact source span for the claim;
2. the lossless derived representation created by CONVERT;
3. the parsed and resolved outputs of steps 05–10, including the ten-field candidate;
4. declared task type and supplied claim context;
5. the pinned domain ontology and classifier version.

The classifier MUST NOT use the 128 × 24 activation matrix to decide the domain, and MUST NOT use results from steps 11–34 to classify retroactively. It emits one domain/family decision, confidence/ambiguity data, classifier and ontology digests, and reason codes as an auxiliary controller event.

If the evidence supports more than one materially distinct claim, SPLIT must separate them where possible. If one atomic claim remains ambiguous, it receives `UNRESOLVED_DOMAIN` and is held. The system MUST NOT guess or assign multiple domains to one atomic claim.

A held claim does not receive a fabricated domain or matrix row. Its domain-dependent per-claim work is held with reason `CLAIM_HELD_UNRESOLVED_DOMAIN` until an authorised adjudication event and a new ARC run. The four universal mandatory middle-slot controls—ORDER (11), STATE (15), RULE (31) and CHECK (32)—still execute at run level using domain-independent contracts. They may record the held claim's ordering/hold state and structural/policy checks, but MUST NOT imply that the claim has been domain-classified or that domain-specific validation passed. ORDER MUST NOT allocate a committed-record SEQUENCE to a held claim. For other middle positions, held claims receive a per-claim `HELD` sub-result rather than a false domain-based SKIPPED decision. The run-level slot outcome is aggregated across claims; independent classified claims continue. LOG records each hold.

This decision replaces the earlier post-SPLIT/pre-READ proposal.

### 6.4 Family-to-engine activation matrix

The machine-readable activation matrix is a separate controlled artefact with 128 rows and 24 ordered middle-position columns (steps 11–34), giving 3,072 domain/position decisions. For every domain it MUST contain:

- permanent domain ID/name and exactly one family ID;
- exactly 24 ordered middle positions 11–34;
- a `FIRE`/`SKIP` eligibility decision for every middle position;
- the activation condition and field/claim scope;
- activation conditions, preconditions and approved skip reason codes; criticality is read from the separate 39-position table and is not set by the matrix;
- mode/claim-type, measurement, evidence and policy references;
- ruleset/ontology/matrix versions and content digest;
- approver identity, signature, approval date and revocation state.

The activation matrix is applied only after domain assignment. It cannot classify the domain. The 24 middle positions are never compacted or reordered. Steps 01–10 and 35–39 retain their fixed identities and positions; whether a particular position must fire is determined by the approved criticality table, not by an ad hoc matrix override.

A missing, incomplete, stale, unsigned, revoked or invalid matrix MUST block production domain-dependent dispatch and prevent a successful close. The 3,072 FIRE/SKIP values are not present in the source specification and are not invented here. Build and tests may use clearly labelled synthetic fixtures; production runs remain blocked until the complete matrix is populated, tested, approved and signed. The criticality table is separate and takes precedence where a matrix entry conflicts with mandatory or triggered conditional execution.

## 7. Calculation, logic, measurement and checks

### 7.1 OPERATE and CALCULATE

`OPERATE` applies one explicitly named operator. `CALCULATE` evaluates it using the declared arithmetic model. The primitive operators are `+`, `-`, `*` and `/`. Exponentiation, modulo, unit conversion, aggregation and domain-specific operations require separately declared, versioned rules.

- Use exact decimal/rational arithmetic where possible.
- Binary floating point is not authoritative for financial, measurement or evidential quantities.
- Division by zero, overflow, invalid dimensions, missing operands, unsupported operators and non-finite results fail closed.
- Rounding mode and precision MUST be declared before calculation and recorded in external metadata.
- Unit conversion requires a pinned conversion table and compatible dimensions.
- Operator, operands, units, ruleset version and result hash are external metadata.

### 7.2 Truth and reasoning

- MODE 0 uses the declared formal two-valued logic `{TRUE, FALSE}` for classical proof rules.
- MODE 1 uses `{TRUE, FALSE, UNKNOWN}` where evidence may be incomplete. `UNKNOWN` MUST NOT be coerced to TRUE or FALSE.
- DEDUCE returns only conclusions that follow from declared premises and sound rules.
- INFER is defeasible/likely reasoning; its result remains MODE 0.
- PREDICT creates MODE 0 output. Model, version, inputs, horizon, seed and calibration state are external metadata.
- WHY may test a declared causal model or intervention. Simulation is not proof of real-world causation.
- CONCLUDE assembles only supported upstream conclusions and retains uncertainty and conflict.

### 7.3 Quantity constraints

There is no global rule that MODE 1 quantities must be non-negative. CHECK applies the declared quantity kind's constraint. Counts and event totals are generally non-negative; temperature scales, elevation, signed changes, gains/losses and direction-dependent measurements may be negative. Ratios, probabilities, rates and percentages have their own bounded ranges.

Unknown quantity kinds, unapproved units or undefined constraints result in `UNRESOLVED`/hold, not an invented restriction.

### 7.4 RESULT versus OBSERVATION

The comparison method MUST be declared before measurement and bound to the domain, quantity type, method and ruleset. Permitted methods may include exact equality, explicitly permitted normalization, predeclared tolerance, interval/uncertainty comparison, or a versioned logical entailment/contradiction rule.

Tolerance MUST NOT be widened after a mismatch is observed. Overlapping uncertainty intervals do not automatically prove a claim. A match establishes consistency under the selected method; it does not by itself establish source authenticity, method validity or universal truth.

## 8. MODE 0 and MODE 1 — epistemic contract

### 8.1 Mode meanings

| Mode | Name | Definition |
|---|---|---|
| MODE 0 | Thought | Claim, model, hypothesis, plan, opinion, prediction, simulation or derivation not accepted as an empirically verified real-world claim under the applicable protocol. |
| MODE 1 | Reality | Claim submitted to and checked against real-world evidence/observation under the applicable domain rules; it may be verified, rejected or unresolved. |

MODE is immutable. MODE 1 means that the record entered the reality-verification protocol; it does not mean infallible certainty.

### 8.2 Claim-specific mode

A family is not a verdict. The atomic claim's epistemic type controls its initial mode.

- A mathematical derivation may be `PROVED0` under declared axioms without being a world observation.
- The existence and content of a report may be a MODE 1 claim if directly evidenced; the allegation inside it remains a separate claim.
- A song duration, document wording or artifact property may be checked as MODE 1 even when its broad family is language or art.
- A plan, forecast, hypothesis or opinion remains MODE 0 until a distinct record passes the reality protocol.
- A claim in a measurement-heavy family is not automatically MODE 1.

### 8.3 No silent promotion

A MODE 0 record is immutable. A verified outcome is a new MODE 1 record, linked to the earlier MODE 0 claim where applicable. A prediction that later matches an observation remains a prediction record; the observation/outcome is a separate record.

### 8.4 Verdict vocabulary

Verdicts are external metadata bound to record sequence and content hash.

| Mode | Verdict | Meaning |
|---|---|---|
| MODE 0 | SIMULATED0 | Model/simulation/guess not checked against reality. |
| MODE 0 | CONSISTENT0 | Internally consistent with declared premises/other thought records. |
| MODE 0 | PROVED0 | Formally follows from declared axioms/premises; not thereby a world observation. |
| MODE 1 | VERIFIED1 | Passed every applicable approved evidence, provenance, independence, quantity, cause and logging gate. |
| MODE 1 | REJECTED1 | Checked and rejected under the applicable evidence/rules. |
| Any | CONFLICT | Inconsistent with another identified record; conflict is retained, not deleted. |
| Any | UNRESOLVED | Information is insufficient, ambiguous, unavailable or untrusted. |
| MODE 0 | CONTESTED0 | Material contrary evidence or unresolved conflict affects a thought claim. |

`UNVERIFIED`, `SUPERSEDED`, `WITHDRAWN`, `REOPENED`, `HELD` and `REVOKED` are workflow/record/receipt states where defined. They are not additional modes or verdicts.

### 8.5 Promotion restriction

Only a new MODE 1 record can receive `VERIFIED1`, and only after all seven approved promotion gates pass. A MODE 0 record cannot be relabelled in place. A held claim is never a successfully processed claim and MUST NOT produce `VERIFIED1`.

### 8.6 Claim and evidence lifecycle

Lifecycle state is separate from mode, verdict and run status.

- Claim workflow: `RECEIVED` → `PROCESSING` → (`HELD` or `ASSESSED`) → `CLOSED`.
- Record lifecycle: `CURRENT` → `SUPERSEDED` or `WITHDRAWN`. A historical record is never edited in place.
- Evidence receipt lifecycle: `PENDING` → `VALID`, `REJECTED`, `EXPIRED` or `REVOKED`.
- A held claim can move to `ASSESSED` only through an authorised, signed adjudication event. The original hold event remains in history.
- Reopening a closed claim creates a new workflow instance linked to the prior one; it does not rewrite the prior result.

Every transition is append-only, includes actor/authority, timestamp, reason, previous state and policy version, and is validated against the lifecycle transition table. `LIKELY` may be used in explanatory text, but it is not a controlled verdict or lifecycle state.

## 9. Seven-gate MODE 0 → MODE 1 promotion protocol

The gates are sequential at the protocol level and may be fulfilled across multiple ARC runs. They do not reorder the canonical 39 positions.

| Gate | Requirement | Canonical engine | Required receipt/evidence |
|---:|---|---|---|
| 1 — Evidence | A real retrievable observation/artifact exists. | PROVE (008) | Source bytes, source identity, acquisition metadata, source hash and integrity proof. |
| 2 — Match | Evidence supports/refutes the exact claim under a predeclared comparison method. | CHECK (032) | Claim-bound assessment, method, result and evidence references. |
| 3 — Independence | Checker/reviewer and source group satisfy the approved independence policy. | CHECK (032) | Signed reviewer identity, key ID, scope and source-independence assessment. |
| 4 — Amount | Quantity type, sign/range, units, precision and uncertainty satisfy domain rules. | CHECK (032) | Quantity validation receipt and ruleset version. |
| 5 — Cause | CAUSE is NONE or a valid earlier record; asserted causal relation is appropriately supported. | LINK (007) | Earlier sequence existence/hash binding and causal/provenance classification. |
| 6 — New record | A separate MODE 1 ten-field candidate is packed and linked to the original. | PACK (014) | Candidate hash, parent claim reference and promotion manifest. |
| 7 — Logged | Candidate is atomically committed; logs, roots and checkpoint are verified. | LOG (038) | Ledger receipt, event/character chain heads, Merkle inclusion and signed checkpoint. |

### 9.1 Coexistence with the fixed firing order

The seven gates are a cross-run state machine. Evidence capture uses PROVE at position 30 and CHECK at 32; cause validation uses LINK at 18; candidate packing uses PACK at 10; final durable commit uses LOG at 35. Other positions retain their canonical positions and have explicit outcomes. A later receipt cannot retroactively justify an earlier commit.

### 9.2 Receipt binding and replay prevention

Every receipt MUST bind at least: unique receipt ID, original claim hash, candidate hash where applicable, sequence references, source artifact hash, method/ruleset version, issuer principal, key ID, issue/expiry time, revocation status, reviewer independence declaration where relevant and signature. A receipt cannot be transferred to a different claim, changed evidence, changed ruleset or candidate. A plain SHA-256 digest is not an authenticated signature.

### 9.3 Promotion failure

Any failed, expired, revoked, mismatched, replayed or unverifiable receipt blocks promotion. The source MODE 0 record remains unchanged. A failure/hold reason is recorded as external metadata. No `VERIFIED1` is allowed on the basis of missing evidence, an untrusted reviewer, unresolved domain, unresolved cause or unresolved link registry.

## 10. Fifteen-family mode-entry guidance

These are intake examples, not family-level mode assignments.

| Family | Common MODE 0 cases | Common MODE 1 cases | Evidence direction |
|---|---|---|---|
| Math & logic | Conjectures, calculations, formal derivations | Existence/content of proof artifacts; real measured inputs | Formal proof for PROVED0; empirical receipts for real inputs/outputs. |
| Physical science | Hypotheses, models, predictions | Measurements and observed events | Traceable method, calibration and uncertainty. |
| Life & health | Hypotheses, possibilities, proposed interventions | Direct observations/tests and documented events | Appropriate independent source/test and recency policy. |
| Measurement & forensics | Interpretations and reconstructions | Measurements, artifacts and examination results | Preserved artifact, acquisition chain, method and calibration. |
| Law & order | Allegations, interpretations, theories | Existence/content of court or official records | Primary evidence, authority, jurisdiction and effective dates. |
| Money | Forecasts, estimates, proposed transactions | Settled transaction/reconciled account event | Transaction identifiers, source ledger and reconciliation. |
| Engineering & computing | Designs, hypotheses, predicted behaviour | Test result on identified build/configuration | Build hash, test environment, repeatable independent result. |
| Language & arts | Interpretation, opinion, critique | Exact wording, duration, documented artifact properties | Exact artifact evidence; interpretation remains opinion. |
| Time & place | Historical theories and interpretations | Dated primary document or physical find | Provenance, dating method, custody and corroboration. |
| Everyday & body | Plans, estimates, opinions | Direct observed/measured events | Direct observation, source and conditions. |
| Mind & society | Theories, hypotheses, recommendations | Properly recorded survey/observation results | Sampling, method, consent and independent checking. |
| Talk & evidence | Rumour and unverified allegation | Existence of report/interview/post itself | Verify the artifact, not the story it contains. |
| Built & moved | Plans, simulations, forecasts | As-built/as-operated records and observed movement | As-built artifact, event log, inspection evidence. |
| Emergencies & industry | Forecasts and hypothetical scenarios | Actual logged event/measurement | Contemporaneous log, source, timestamp and corroboration. |
| Checks & standards | Assumptions and proposed controls | Actual test/audit/certification result | Versioned criteria, complete result and competent authority. |

## 11. Intelligence layer — no extra fields or engines

| Function | Fields | Canonical engines | Rule |
|---|---|---|---|
| Long-term memory | All ten | LOG (038), KNOW (039) | Append-only records; prior versions retained; hash/Merkle anchored. |
| Working memory | All ten | STATE (036) | Bounded to one active ARC run; closed at run end; digest retained where policy requires. |
| Context memory | LOCATION, SOURCE | PLACE (010), TRACE (006) | Explicitly linked context; inferred context is not treated as fact. |
| Learning | RESULT, OBSERVATION | CHANGE (005), KNOW (039) | Append corrected/new version; never overwrite. |
| Opinion | RESULT | INFER (026) | MODE 0 with uncertainty label; no silent promotion. |
| Self-evaluation | RESULT, OBSERVATION | CHECK (032), AGREE (033), CLASH (034) | Check applicable ledger scope; retain and surface conflicts. |
| Reasoning | All ten | COMPARE, DIFFER, CALCULATE, DEDUCE, INFER, WHY | Apply versioned rules; preserve premises and derivation links. |
| Prediction | RESULT | PREDICT (028) | Always MODE 0 until a separate outcome observation exists. |
| Context awareness | LOCATION, SOURCE, MODE | PLACE (010) | Read context before any state-changing action. |

### 11.1 Determinism

Given identical raw input bytes, canonical input identity/idempotency key, ledger snapshot, sequence allocation, arrival metadata, domain/matrix versions, engine implementations/configuration, ruleset, receipts, policy, environment and clock inputs, Axi0mPr1me is intended to produce the same canonical outputs and event decisions.

Wall-clock time, random identifiers, unpinned models, mutable external sources and changing ledger state are explicit inputs, not magically deterministic. Repeating the same idempotency key and input hash returns the existing result rather than creating a duplicate. Reusing the key with different bytes is rejected.

### 11.2 Learning and forgetting

Learning is versioned append-only correction. Supersession records identify the new record, old record and reason. Retrieval may be restricted under an approved retention policy, but audit events are not silently deleted or rewritten. Legal retention/deletion exceptions require a separate approved, auditable process and MUST NOT be misrepresented as ordinary append-only retention.

## 12. Lossless intake, character integrity, event chains and Merkle proofs

“Tamper-proof” is not an absolute claim. This specification requires tamper evidence and independent verification under a protected key/replica/anchor model. An attacker controlling every key, machine, replica and trust anchor may defeat that model; this residual risk must be disclosed.

### 12.1 Raw input preservation

RECEIVE preserves exact original bytes before parsing, normalization or whitespace change. The raw artifact is immutable and identified by a content hash. CONVERT creates a derived representation, records converter/version and input/output hashes, and proves the required round-trip relation. SPLIT records exact byte spans and, for valid Unicode, character spans for each child, linked to the parent artifact hash.

Invalid UTF-8 is preserved as original bytes. A diagnostic decoded view may be produced but is not the original. No lossy replacement character may be substituted into the preserved source.

### 12.2 Raw-byte hash and character chain

For each raw artifact:

- compute `RAW_BYTES_HASH = SHA256(exact_raw_bytes)`;
- record byte length and declared media/encoding metadata;
- for valid Unicode text, emit a character-chain entry for each Unicode scalar value in original order;
- preserve line endings and do not normalize the raw stream;
- bind run ID, input ID, zero-based index, code point, exact UTF-8 bytes, previous hash and current hash;
- calculate the chain with domain separation, for example `H("AXI0MPR1ME-CHAR-v1\0" || run_id || input_id || index || codepoint || utf8_bytes || previous_hash)`.

Insertion, deletion, substitution, reordering, line-ending change and truncation MUST cause verification failure. Byte integrity and character integrity are checked independently. For non-text bytes, the byte-level integrity chain is authoritative; no character sequence is invented.

### 12.3 Event hash chain

Each ARC event is canonicalized and hashed with domain separation. Its payload binds event type, run ID, step number when applicable, engine identity, implementation version, field scope, outcome, activation decision, input/output state hashes, request/result hashes, referenced log IDs, ruleset/matrix IDs, timestamp metadata and previous-event hash.

`EVENT_HASH = SHA256("AXI0MPR1ME-EVENT-v1\0" || PREVIOUS_EVENT_HASH || CANONICAL_EVENT_BYTES)`.

The event chain covers ARC_OPEN, all 39 step positions, auxiliary controller/per-claim events and ARC_CLOSE in the declared canonical order. Step position is part of the payload. Reordering or deleting a required event breaks verification.

### 12.4 Merkle trees

Maintain separate domain-separated Merkle trees for:

1. canonical ten-field record leaves;
2. ARC/engine event leaves;
3. source/raw-artifact leaves and character-stream roots;
4. evidence, review and promotion receipt leaves.

The algorithm MUST specify leaf/internal-node prefixes, canonical ordering, odd-node/tree-shape rule, sequence range, version and inclusion-proof verification. An RFC 6962-style tree hash or equivalently documented construction may be used. Implementations MUST NOT improvise tree-shape or duplicate-last rules between releases.

A Merkle proof establishes inclusion relative to a root. It does not establish semantic truth or source authenticity.

### 12.5 Signed checkpoints and external anchoring

A checkpoint binds ledger ID, schema/algorithm versions, sequence/event ranges, previous checkpoint hash, event-chain head, character-chain heads, record/artifact/receipt Merkle roots, ARC close hash, time metadata and signing key ID.

The checkpoint MUST be digitally signed by a protected signing key and copied to an independently controlled append-only/WORM or equivalent trust anchor. The public-key registry, rotation, revocation and historical key status must be retained. Without a trusted signature and external anchor, the system may claim hash-chain/Merkle tamper evidence only, not resistance to privileged full-history rewrite.

### 12.6 Concurrency, durability and portability

Sequence allocation, event append, engine-log append and canonical record commit MUST be transactionally serialized. A cross-platform lock/transaction primitive with documented crash behaviour is required. The implementation MUST NOT silently omit interprocess locking on Windows. Every durable append is flushed and read back; recovery distinguishes incomplete writes from committed rows and cannot create a phantom success.

## 13. Evidence, provenance, reviewer identity and trust

### 13.1 Evidence receipt

An evidence receipt binds:

- unique evidence/receipt ID and source artifact hash;
- content/character-chain reference and artifact Merkle proof;
- exact claim hash and relevant quote/span/field reference;
- source identity, canonical locator and acquisition method;
- authority classification and trusted registry version;
- acquisition time, publication/effective time and maximum-age rule where applicable;
- independence group and origin lineage;
- registered method such as `EXACT_SPAN`, `STRUCTURED_FIELD`, `HUMAN_REVIEW` or another approved method;
- semantic result: `SUPPORTS`, `REFUTES`, `INSUFFICIENT`, `CONFLICT` or `UNRESOLVED`;
- issuer principal, signing key ID, signature, receipt hash and revocation state.

A digest or caller-supplied `intact=true` is not proof. Evidence bytes must be read, hashed, claim-bound and checked against trusted method/metadata rules.

### 13.2 Evidence-method limits

The system MUST NOT claim general natural-language entailment when it only has exact-span or narrow structured-field methods. Unsupported methods return `INSUFFICIENT`/`NEEDS_REVIEW`. Model-assisted assessment is advisory and cannot independently issue VERIFIED1. Human review binds to exact claim/source digests, method and reviewer signature.

Publisher, authority, independence group and date metadata are not self-authenticating. They require a trusted registry, authenticated acquisition, trusted attestation or other declared verification. Different URLs or organization names do not automatically establish independent sources.

### 13.3 Independent reviewer

A reviewer is independent only if authenticated by a trusted cryptographic identity, authorized for the domain/review, not the claim author/evidence producer under the approved identity policy, not using the same signing principal/key as the author, and separately evaluated for source-origin independence. The signed review binds exact candidate, claim and evidence digests.

A reviewer label or non-empty string is not authentication. A hash of a review receipt is not a digital signature.

### 13.4 Provenance versus CAUSE

Source lineage, evidence links, data dependencies, derivation references and causal assertions are separate relationship types. Only a declared causal predecessor may populate CAUSE. An evidence source, citation or workflow dependency MUST NOT be inserted into CAUSE merely because it is linked to the claim.

## 14. Security model and threat controls

The system is designed to detect accidental corruption, untrusted input, replay, partial writes, unauthorized promotion, silent record mutation and post-checkpoint tampering. It cannot guarantee security when all privileged identities, keys, hosts, replicas and anchors are compromised.

Required controls:

1. **Authentication:** authenticated operator, reviewer, engine and release-signing principals.
2. **Authorization:** least-privilege scopes for intake, evidence, approval, promotion, actions, key management and audit.
3. **Separation of duties:** the claim author cannot approve their own MODE 0→MODE 1 promotion.
4. **Signed receipts:** source, review and promotion receipts use trusted signatures, not self-hashes alone.
5. **Replay prevention:** unique receipt/run IDs, input idempotency keys, sequence reservation and expiry/revocation checks.
6. **Append-only history:** correction uses new record/version and supersession event.
7. **Integrity:** raw-byte digest, character chain, per-engine logs, global event chain and Merkle roots.
8. **External anchor:** signed checkpoints outside the writable ledger's trust boundary.
9. **Concurrency:** cross-platform transactional locking and durable atomic writes.
10. **Confidentiality:** encryption in transit/at rest; secrets and private keys never appear in record fields, logs or source files.
11. **Input safety:** path confinement, safe parsing, no execution of inspected input, bounded parsing and resource limits.
12. **Audit:** every state-changing/security-relevant action records actor, policy, request and result.
13. **Recovery:** backups, signed checkpoints, restore verification and documented key-compromise response.
14. **Fail closed:** missing keys, invalid signatures, stale/revoked receipts, bad hashes, missing chain entries or mismatched registries block success/promotion.

Cryptographic algorithms are versioned. Algorithm migration creates new signed checkpoints and preserves old proof material; it does not rewrite old record content.
## 15. ARC ORC — canonical dispatcher and lifecycle

ARC ORC is the sole controller authorized to open, dispatch, verify and close a canonical run. It MUST derive the result from persisted evidence, not an in-memory flag or arbitrary caller-supplied plan.

### 15.1 Responsibilities and sequencing

ARC ORC MUST apply a two-stage validation sequence. Static request and artefact checks occur before ARC_OPEN. Claim-specific domain assignment occurs only after PACK at step 10 and before ORDER at step 11.

Every request MUST declare an execution profile: `PRODUCTION` or `TEST_ONLY`. This profile is an authority-controlled environment boundary, not a caller-selectable way to bypass production checks. `PRODUCTION` requires the complete signed, current and trusted controlled-artefact set. `TEST_ONLY` may use explicitly marked synthetic fixtures and test doubles only inside an isolated test namespace/store. A TEST_ONLY run MUST identify every fixture in its envelope and events, MUST NOT write to the canonical production ledger, MUST NOT allocate a production SEQUENCE, MUST NOT create a production MODE 1 record, and MUST NOT produce `VERIFIED1`. A test fixture, test key, simulated signature or synthetic matrix MUST never be accepted as a production artefact.

**Pre-open validation — no run exists yet.** Before allocating a run ID or persisting ARC_OPEN, ARC ORC MUST:

1. validate request syntax, request schema, execution mode, caller identity, authorisation, idempotency key and input-envelope boundaries;
2. validate the exact record/schema versions and the canonical 39-engine identity/position registry;
3. validate the complete one-to-one 39-entry engine binding manifest and adapter contracts for the declared profile; a TEST_ONLY manifest may bind only isolated fixture engines and MUST be rejected in PRODUCTION;
4. for PRODUCTION, verify that the signed 128-domain/15-family ontology and classifier artefacts are present, current, structurally valid and trusted; for TEST_ONLY, verify a schema-valid synthetic ontology/fixture set marked non-production;
5. for PRODUCTION, verify the complete signed 39-position criticality artefact and 128 × 24 activation matrix, including signer authority, effective dates, schema versions, digests and non-revoked/current status; for TEST_ONLY, accept only isolated synthetic fixtures that cannot be promoted or used by production dispatch;
6. verify every other controlled artefact required by the request, including applicable vocabularies, evidence policies and authority/key configuration, under the declared profile; and
7. reject the request before opening a run if any mandatory check for that profile fails.

A pre-open rejection MUST produce a typed system-level diagnostic with `phase=PRE_OPEN`, `arc_open=false` and `canonical_mutation=false`. It is not an ARC run, has no 41-slot lifecycle, receives no ARC run status, and MUST NOT allocate a permanent record SEQUENCE. The diagnostic may be retained in the separately governed operational audit journal. The absence of that journal MUST NOT convert rejection into success.

Every such diagnostic MUST be written, when journalling is available, under the separate operational namespace `OPS/PREOPEN` with `event_type=PRE_OPEN_REJECTED` and a unique `diagnostic_id` beginning `PREOPEN-`. It MUST NOT contain or allocate an `arc_run_id`. Every opened ARC run MUST use an `arc_run_id` beginning `ARC-`. The prefixes and namespaces are disjoint; validators MUST reject prefix crossover, identifier collision or an attempt to represent a `PREOPEN-` diagnostic as `ARC_OPEN`, an ARC run, or an UNSEALED run.

**Post-preflight run opening and execution.** Only after preflight succeeds may ARC ORC:

1. allocate a unique run ID and bind the raw-input hash, ledger snapshot, idempotency key, schema/ruleset versions and exact controlled-artefact IDs/digests;
2. persist ARC_OPEN and read it back;
3. re-verify the exact pinned artefact bytes and trust state before step 01, preventing a time-of-check/time-of-use substitution;
4. dispatch only positions 01–39 in canonical order, representing each position exactly once in the expected lifecycle manifest;
5. resolve every FIRED position to the exact approved implementation identity/version and enforce its input, field-scope, precondition and state-transition contract;
6. bind logs, input/output hashes, receipts and per-claim decisions to the current ARC ID, claim and slot;
7. after step 10 PACK has completed and before step 11 ORDER begins, classify each atomic claim, bind its verified domain/family and selected matrix row, or place it in `HELD` when classification is unresolved; and
8. verify the complete persisted lifecycle, chains, proofs, receipts and close evidence, persist/read back ARC_CLOSE_AND_VERIFY, and return only the independently derived persisted outcome.

A controlled-artefact or trust failure discovered after ARC_OPEN is a run-level fail-closed condition: ARC ORC MUST stop further execution, record remaining positions as ABORTED where persistence remains trustworthy, and attempt a verifiable failure close. If that close cannot be persisted and independently verified, the run is UNSEALED. Domain assignment remains after PACK and before ORDER; it MUST NOT be performed during pre-open validation or moved to an earlier firing position.

### 15.2 Required lifecycle positions and event structure

Every opened ARC run has an expected 41-position top-level lifecycle layout:

- one `ARC_OPEN`;
- 39 step positions, exactly `01` through `39` in order;
- one `ARC_CLOSE_AND_VERIFY`.

The count 41 refers to the expected top-level lifecycle layout, not the total number of event-chain records. Auxiliary controller events, domain decisions, per-claim results, evidence receipts, per-field sub-invocations and security events may add event-chain records. They MUST be typed, linked to the run/claim/slot, and MUST NOT be counted as extra canonical lifecycle positions.

A validly sealed run MUST contain exactly 41 persisted and independently verified top-level lifecycle positions: ARC_OPEN, all 39 canonical positions, and ARC_CLOSE_AND_VERIFY. The 41-position layout is an expectation for every opened run, not a claim that every attempted run closes successfully. An UNSEALED run has an incomplete or invalid lifecycle and MUST NOT be reported as having 41 valid lifecycle events. A missing, corrupt, incomplete or untrusted close attempt does not satisfy ARC_CLOSE_AND_VERIFY and MUST NOT be counted as the valid 41st event. Any bytes from an invalid close attempt MUST be retained as separate auxiliary recovery evidence, not represented as a valid close event. A validly persisted FAILED or PARTIAL run still has all 41 verified lifecycle positions.

`ARC_OPEN` binds run ID, input identity/hash, idempotency key, mode, claim references, domain/family status, classifier and matrix versions/digests, schema version, engine registry digest, ruleset/policy versions, sequence reservation, prior checkpoint/root references and controller version.

The bound run ID MUST be stored as `arc_run_id` and MUST use the `ARC-` namespace defined in §15.1. It is distinct from any operational diagnostic ID.

Each step record binds step number, canonical engine ID/name, implementation binding/version, activation and criticality decision, one slot outcome, approved skip/failure reason, ordered field/per-claim sub-decisions, before/after state hashes, input/output hashes, log IDs/hashes and event-chain references.

`ARC_CLOSE_AND_VERIFY` binds the 39 outcomes, fired/skipped/failed/aborted counts, final status, final state hash, log references, ledger head, character-chain heads, event-chain head, Merkle roots/proofs, receipt references, checkpoint signature/key ID and verification result.

### 15.3 Dispatch algorithm

```text
PREFLIGHT_VERIFY_REQUEST_IDENTITY_AUTHORIZATION_SCHEMA_AND_EXECUTION_PROFILE()
if execution_profile == PRODUCTION:
    PREFLIGHT_VERIFY_SIGNED_ONTOLOGY_39_BINDINGS_CRITICALITY_MATRIX_AND_TRUST()
else if execution_profile == TEST_ONLY:
    PREFLIGHT_VERIFY_ISOLATED_SYNTHETIC_FIXTURES_AND_TEST_DOUBLES()
    ASSERT_NO_ACCESS_TO_PRODUCTION_LEDGER_OR_PROMOTION()
else:
    REJECT_UNKNOWN_EXECUTION_PROFILE()
if preflight_failed:
    WRITE_PRE_OPEN_DIAGNOSTIC(namespace="OPS/PREOPEN", event_type="PRE_OPEN_REJECTED", diagnostic_id="PREOPEN-<opaque-unique-token>", arc_run_id=null)
    RETURN_REJECTED_WITHOUT_ARC_OPEN_OR_CANONICAL_MUTATION()

arc_run_id := ALLOCATE_ARC_RUN_ID(prefix="ARC-")
run_envelope := BIND_ARC_RUN_ENVELOPE(arc_run_id, INPUT_LEDGER_SNAPSHOT, IDEMPOTENCY_KEY, EXECUTION_PROFILE, EXACT_ARTEFACT_DIGESTS)
OPEN_AND_PERSIST(run_envelope)
VERIFY_READBACK(ARC_OPEN)
REVERIFY_EXACT_PINNED_ARTEFACT_BYTES_AND_TRUST_STATE()
if pinned_artefact_reverification_failed:
    STOP_AND_ATTEMPT_VERIFIABLE_FAILURE_CLOSE()
    RETURN_PERSISTED_FAILED_OR_UNSEALED_OUTCOME()

state := initial_state_hash
mandatory_failure := false

for step in 01..39:
    if step == 11:
        assert step_10_PACK_is_persisted_and_verified
        for atomic_claim in run_claims:
            CLASSIFY_DOMAIN_AFTER_PACK_BEFORE_STEP_11(atomic_claim)
            if classification is unresolved or ambiguous:
                mark atomic_claim HELD with CLAIM_HELD_UNRESOLVED_DOMAIN
                do not look up or invent a domain-matrix row
            else:
                bind the approved domain and family
                bind and validate the exact signed 24-position profile for that domain
                if the required signed row is absent, invalid or inconsistent:
                    trigger a run-level fail-closed controller condition

    binding := CANONICAL_BINDING[step]
    criticality := SIGNED_CRITICALITY_TABLE[step]
    per_claim_results := []

    if mandatory_failure or controller_stop_condition:
        run_level_outcome := ABORTED
    else:
        for atomic_claim in run_claims:
            if atomic_claim is HELD and step not in {11, 15, 31, 32}:
                per_claim_results.append(HELD(CLAIM_HELD_UNRESOLVED_DOMAIN))
                continue
            if atomic_claim is HELD and step in {11, 15, 31, 32}:
                evaluate only the domain-independent control contract
                retain the claim-level HELD state
                continue
            activation := SIGNED_DOMAIN_PROFILE[atomic_claim.domain][step]
            evaluate trigger, activation and preconditions
            execute or record a reasoned per-claim skip
            append the per-claim result

        run_level_outcome := AGGREGATE_SLOT(step, criticality, per_claim_results)
        if a mandatory/triggered-conditional failure occurred:
            mandatory_failure := true

    APPEND_AND_VERIFY_SLOT_EVENT(step, run_level_outcome, per_claim_results,
                                 state, output_state, logs)
    state := output_state

VERIFY_ALL_39_POSITIONS_AND_AUXILIARY_EVENT_REFERENCES()
VERIFY_CLAIM_RESULTS_AND_APPLY_AGGREGATION_RULES()
VERIFY_CLOSE_INTEGRITY_AND_SEAL()
DERIVE_EXECUTION_OUTCOME_FROM_PERSISTED_EVIDENCE()
PERSIST_AND_READBACK_ARC_CLOSE_AND_VERIFY()
RETURN_PERSISTED_OUTCOME()
```

A caller-supplied plan MUST NOT replace the canonical list. A sub-plan may provide inputs or ordered field/claim work only when validated against the fixed binding table, approved matrix and policy. The domain-classification operation in this algorithm is an auxiliary controller event between the completed step 10 slot and the step 11 slot; it is not a 40th engine or a firing position.

### 15.4 Per-claim decisions and run-level aggregation

A run may contain one or more atomic claims. Each claim has a stable claim ID, source span, parent/child links, domain decision, ten-field candidate/record reference, per-claim slot results, evidence links, verdict/workflow state and reason codes. `HELD` is a per-claim workflow/sub-result, not a fifth run-level slot outcome. These are sub-decisions, not extra firing positions.

Each canonical step still has exactly one run-level slot outcome. The aggregation rule is deterministic:

1. Evaluate applicability and outcome for each claim independently.
2. If any claim fails a MANDATORY or triggered CONDITIONAL operation, the slot outcome is `FAILED` and ARC ORC begins run-stopping failure handling.
3. If all affected claims are aborted because an earlier run-stopping failure occurred, the slot outcome is `ABORTED`.
4. If any claim fails an OPTIONAL operation, the slot outcome is `FAILED`; the run becomes PARTIAL if integrity remains trustworthy and no mandatory control is compromised.
5. Otherwise, if at least one eligible claim fired the engine successfully, the slot outcome is `FIRED`; claim-level skipped and held results remain attached to the slot event.
6. Otherwise, if no claim was eligible to fire and all per-claim results are skipped or held, the slot outcome is `SKIPPED`, with the complete per-claim reason list. The aggregate reason distinguishes `ALL_CLAIMS_SKIPPED` from `ALL_CLAIMS_HELD_OR_NOT_APPLICABLE`.

A held claim is not a run-stopping failure. Its domain-dependent per-claim operations remain `HELD`; the four universal mandatory controls at positions 11, 15, 31 and 32 still execute at run level and preserve its hold/structural state. Independent classified claims may continue. A mandatory/conditional failure is run-stopping: remaining run-level slots are ABORTED in canonical order. An OPTIONAL failure does not stop unrelated processing unless it compromises integrity, security or a mandatory control.

A claim may end with a terminal verdict of `VERIFIED1`, `REJECTED1`, `PROVED0`, `CONSISTENT0`, `SIMULATED0`, `CONTESTED0`, `CONFLICT` or `UNRESOLVED`. A terminal `UNRESOLVED` verdict means the assessment is finished but inconclusive; it does not by itself make the run PARTIAL. A claim in `HELD` has not reached a terminal assessment and therefore satisfies the single run-level PARTIAL predicate defined in §15.6; it does not create an additional status transition.

This algorithm is the ratified v1.0.1 aggregation baseline and is to be implemented with explicit test vectors for mixed claims, mixed skips, optional failure, mandatory failure, held claims, duplicate claims and empty/inapplicable claim sets.

### 15.5 Close-record integrity and seal verification

Before a close is trusted, ARC ORC MUST re-read persisted data and independently recompute:

- ARC_OPEN hash and input binding;
- all 39 unique, ordered position identities;
- exact step/engine mapping and implementation versions;
- no missing, duplicate, reordered or extra canonical step positions;
- correct slot outcome and valid skip/failure/abort reason;
- every fired engine log's ownership by this ARC/claim/slot;
- field/claim sub-decision linkage and state hashes;
- raw-byte, character and event chains;
- record/artifact/evidence/receipt Merkle proofs;
- receipt signatures, claim binding, reviewer identity, expiry and revocation;
- signed domain profile, criticality table and binding manifest;
- final status derivation from persisted outcomes;
- checkpoint signature and external anchor acknowledgement where required.

A close is trusted only after its complete payload is persisted, read back and verified. A caller-supplied seal hash is not accepted as proof.

### 15.6 Execution outcomes

| Status | Meaning | Derivation |
|---|---|---|
| `COMPLETE` | The run finished under the approved execution rules. | All 39 slots represented and verified; all mandatory and triggered conditional work succeeded; no claims remain HELD; required integrity and policy checks pass. A terminal UNRESOLVED or REJECTED verdict does not prevent COMPLETE. |
| `PARTIAL` | The run closed reliably but some work remains incomplete or non-critical. | At least one claim is HELD, or an OPTIONAL operation failed, or an expressly permitted non-critical omission occurred; close integrity passes. |
| `FAILED` | Execution failed under a mandatory/triggered conditional requirement, or a safety/security/integrity control failed, and a trustworthy failure close was persisted. | Failure reason and all remaining ABORTED slots are persisted; close payload and its integrity checks pass. |
| `UNSEALED` | No trustworthy 41-position lifecycle and close can be established. | A required lifecycle position is missing/invalid, or the close is missing, unreadable, corrupt, incomplete, signature-invalid or fails independent read-back verification. The run has no valid 41-event seal. |

A valid persisted failure close with all 41 lifecycle positions independently verified is FAILED, not UNSEALED. A validly sealed incomplete outcome is PARTIAL. A missing, invalid or untrustworthy lifecycle/close is UNSEALED, not FAILED or COMPLETE; an invalid close attempt is preserved only as separate recovery evidence and does not count as a valid close event. `PARTIAL`, `FAILED` and `UNSEALED` cannot create VERIFIED1. A run with a held claim is PARTIAL; the held claim cannot be promoted. Independent claims in the same run may continue. A mandatory or triggered conditional failure stops subsequent run-level execution and marks remaining slots ABORTED.

Run status MUST be derived exactly once after close-integrity evaluation, using this precedence:

1. `UNSEALED` if the required lifecycle or close cannot be independently verified.
2. `FAILED` if the lifecycle is validly sealed and a MANDATORY/triggered-CONDITIONAL failure or a trust-invalidating run-level failure is recorded.
3. `PARTIAL` if the lifecycle is validly sealed, no FAILED condition applies, and at least one claim is `HELD`, an OPTIONAL operation failed, or an approved non-critical omission remains.
4. `COMPLETE` otherwise, only when all required work and integrity checks pass and no claim remains `HELD`.

The `HELD` predicate is Boolean: one or more held claims yield one PARTIAL run status. The number of held claims or held per-claim slot results MUST NOT cause repeated status transitions or additive PARTIAL counts. An OPTIONAL slot may have slot outcome `FAILED` while the validly sealed run status is `PARTIAL`; slot outcome and run status are distinct fields.

### 15.7 Close-integrity verification versus execution-outcome evaluation

These are separate decisions. Close-integrity verification determines whether the persisted close and referenced evidence can be trusted. Execution-outcome evaluation derives COMPLETE, PARTIAL or FAILED from verified slot results, criticality, activation, claim aggregation and hold status. A close-integrity failure yields UNSEALED; a validly sealed required execution failure yields FAILED; an allowed incomplete result yields PARTIAL.

### 15.8 Failure propagation and recovery

When a MANDATORY or triggered CONDITIONAL failure occurs, ARC ORC stops run-level engine execution and records ABORTED for every remaining slot in the original order. It retains all failure evidence and attempts to persist a failure close. An OPTIONAL failure is recorded and processing may continue if no mandatory safety, security or integrity control is compromised. A held claim is isolated: that claim's remaining domain-dependent per-claim work remains `HELD`, not falsely labelled `SKIPPED`, while independent classified claims may continue. If the failure close itself cannot be persisted/read back/verified, the run is UNSEALED. No failure may be reclassified as a skip after the fact.

Crash recovery MUST reconstruct from persisted evidence. Missing or partial writes are not promoted to success. Recovery may append a new recovery event but does not rewrite history. A run with unresolved chain gaps remains UNSEALED until a separately approved recovery policy permits a verifiable closure.

### 15.9 Execution mode: COMMIT or DRY_RUN

`COMMIT` and `DRY_RUN` are request execution modes, not run statuses. They are separate from the `PRODUCTION` / `TEST_ONLY` execution profile.

- `COMMIT` may write canonical records and promotion results only in a PRODUCTION profile and only subject to all required artefacts and gates. A TEST_ONLY commit is restricted to its isolated fixture store and is never a canonical production commit.
- `DRY_RUN` executes and reports the same validation plan without committing canonical records, assigning a permanent record sequence or promoting MODE 0 to MODE 1. A separately governed audit journal may retain the run evidence; it must be clearly distinguished from the canonical record ledger.
- A TEST_ONLY profile cannot be upgraded to PRODUCTION within a run. A new request must pass production preflight and open a new ARC run with production artefact digests.

Both modes derive one of COMPLETE, PARTIAL, FAILED or UNSEALED. A DRY_RUN result is never a committed record and can never produce VERIFIED1.

## 16. Deterministic event, state and error model

Every engine contract defines canonical ID/name, implementation version, input/output schemas, preconditions, postconditions, allowed state transition, side effects, error codes, determinism class, field scope and evidence requirements.

No engine may read ambient mutable state without binding its snapshot/version into the run envelope. Network requests, filesystem writes and external actions require explicit authorization, bounds and audit events. A model/heuristic/prediction adapter is non-deterministic unless all model, version, parameters, context, seed and runtime inputs are pinned and output determinism has been demonstrated.

### 16.1 Minimum error catalogue

The exact error catalogue is versioned. It MUST include at least:

- Intake: `INPUT_EMPTY`, `INPUT_ENCODING_INVALID`, `LOSSLESS_CHECK_FAILED`, `INPUT_TOO_LARGE`, `INPUT_MEDIA_UNSUPPORTED`.
- Domain: `DOMAIN_UNKNOWN`, `DOMAIN_AMBIGUOUS`, `FAMILY_MISMATCH`, `CLASSIFIER_UNAVAILABLE`, `MATRIX_MISSING`, `MATRIX_INVALID`, `MATRIX_SIGNATURE_INVALID`, `CRITICALITY_POLICY_MISSING`.
- Binding: `ENGINE_BINDING_MISSING`, `ENGINE_BINDING_DUPLICATE`, `ENGINE_ID_MISMATCH`, `ENGINE_VERSION_UNPINNED`, `ENGINE_CONTRACT_VIOLATION`.
- Lifecycle: `STEP_OUT_OF_ORDER`, `STEP_DUPLICATE`, `STEP_MISSING`, `STEP_EXTRA`, `STEP_PRECONDITION_FAILED`, `STEP_ABORTED`, `SKIP_REASON_INVALID`.
- Record: `FIELD_COUNT_INVALID`, `FIELD_VALUE_INVALID`, `RELATION_UNKNOWN`, `SEQUENCE_NOT_MONOTONIC`, `CAUSE_NOT_EARLIER`, `CAUSE_NOT_FOUND`, `RECORD_HASH_MISMATCH`.
- Quantity: `QUANTITY_TYPE_UNKNOWN`, `UNIT_MISMATCH`, `DIVISION_BY_ZERO`, `CALCULATION_NON_FINITE`, `MEASUREMENT_TOLERANCE_UNDECLARED`.
- Evidence: `EVIDENCE_MISSING`, `EVIDENCE_HASH_MISMATCH`, `EVIDENCE_SIGNATURE_INVALID`, `EVIDENCE_STALE`, `EVIDENCE_METHOD_UNSUPPORTED`, `EVIDENCE_NOT_SUPPORTING`.
- Review: `REVIEWER_UNAUTHENTICATED`, `REVIEWER_NOT_INDEPENDENT`, `REVIEWER_SCOPE_INVALID`, `RECEIPT_REPLAYED`, `RECEIPT_REVOKED`.
- Integrity: `LOG_MISSING`, `LOG_HASH_MISMATCH`, `CHARACTER_CHAIN_MISMATCH`, `EVENT_CHAIN_MISMATCH`, `MERKLE_PROOF_INVALID`, `CHECKPOINT_SIGNATURE_INVALID`, `EXTERNAL_ANCHOR_MISSING`.
- ARC: `ARC_OPEN_MISMATCH`, `ARC_CLOSE_MISMATCH`, `ARC_SEAL_READBACK_FAILED`, `ARC_UNSEALED`, `PROMOTION_GATE_FAILED`, `IDEMPOTENCY_CONFLICT`.
- Pre-open/audit namespace: `PRE_OPEN_REJECTED`, `PRE_OPEN_AUDIT_WRITE_FAILED`, `AUDIT_NAMESPACE_INVALID`, `DIAGNOSTIC_ID_INVALID`, `ARC_RUN_ID_NAMESPACE_INVALID`, `DIAGNOSTIC_ID_COLLISION`.
- Governance: `APPROVAL_MISSING`, `AUTHORITY_UNRESOLVED`, `KEY_NOT_TRUSTED`, `KEY_REVOKED`, `POLICY_VERSION_UNAPPROVED`, `CLAIM_AGGREGATION_UNDEFINED`, `HELD_CLAIM_UNRESOLVED`.

The namespace validator MUST require every `PRE_OPEN_REJECTED` operational diagnostic to use `OPS/PREOPEN`, a `PREOPEN-` `diagnostic_id`, and no `arc_run_id`; every opened run MUST use an `ARC-` `arc_run_id`. It MUST reject prefix crossover and diagnostic/run-ID collisions. A failed operational-journal write returns `PRE_OPEN_AUDIT_WRITE_FAILED` and MUST NOT open an ARC run. An unknown error code is treated as `ENGINE_CONTRACT_VIOLATION` and fails closed. New codes require a versioned registry revision and tests.

### 16.2 Status vocabulary is not an outcome shortcut

`PASS`, `FAIL`, `NOT_TESTED`, `NOT_PROVED`, `UNKNOWN`, `CONFLICT`, `NOT_AVAILABLE` and `PARTIAL` describe evidence/test status. They do not replace ARC execution statuses or record verdicts. A report MUST NOT map NOT_TESTED to PASS or omit it from a summary.

## 17. Canonical engine-to-implementation binding

The implementation binding is a controlled manifest, not an inference from names or directory structure. A proposed 10-PRIME-39 crosswalk is preserved below for compatibility analysis. It is not evidence that the present live dispatcher enforces it.

The binding manifest MUST represent each canonical engine as an object keyed by the explicit `canonical_engine_id`, with the corresponding `canonical_step_no` stored as a separate required field. The validator MUST build lookup maps from these explicit keys, reject duplicate/missing/extra IDs and positions, and compare the resulting one-to-one pairs with §§3–4. It MUST NOT treat the manifest's row number, array index, display order or sorted position as either engine identity or firing order. A valid binding check therefore proves a 39-entry identity/position bijection, not merely 39 rows.

| Step | Canonical ID | Engine | Proposed implementation class | Required adapter contract |
|---:|---:|---|---|---|
| 01 | 001 | RECEIVE | `InputIntake` | Preserve exact bytes before normalization; expose raw hash/capture reference. |
| 02 | 002 | REGISTER | `ExternalHarvest` | Assign input ID/arrival metadata; output starts UNVERIFIED. |
| 03 | 003 | CONVERT | `LosslessConversion` | Prove byte/text round-trip; retain original. |
| 04 | 004 | SPLIT | `Decomposition` | Ordered atomic parts with parent hash and exact source spans. |
| 05 | 009 | READ | `IngestParser` | Deterministic parser/grammar version. |
| 06 | 013 | WORD | `LexiconResolver` | Versioned vocabulary; ambiguity remains unresolved. |
| 07 | 011 | DEFINE | `DefinitionRegistry` | Versioned definitions; no silent rewrite. |
| 08 | 015 | NAME | `EntityIdentifier` | Stable identity; ambiguous text alone is insufficient. |
| 09 | 010 | PLACE | `LocationResolver` | Deterministic location/context; unresolved values held. |
| 10 | 014 | PACK | `RowBuilder` | Exactly ten fields, fixed order/types, validated candidate. |
| 11 | 020 | ORDER | `SequenceEnforcer` | Monotonic sequence; allocator owns assignment. |
| 12 | 022 | MAP | `GraphOps` | Deterministic graph operations. |
| 13 | 021 | GRID | `MatrixOps` | Deterministic matrix operations. |
| 14 | 035 | SEE | `ObservationLog` | Observation with external evidence; zero distinct from unobserved. |
| 15 | 036 | STATE | `StateTracker` | Bounded run state; hash every transition. |
| 16 | 037 | ACT | `ActionEngine` | Pre-authorized, scoped, idempotent actions; dry-run/rollback as applicable. |
| 17 | 006 | TRACE | `ProvenanceRecorder` | Exact source-log references and hashes. |
| 18 | 007 | LINK | `DependencyTracker` | Validate dependency and CAUSE rules. |
| 19 | 005 | CHANGE | `RevisionController` | New version/supersession event; never edit old record. |
| 20 | 016 | SORT | `ClassificationEngine` | Versioned classification; domain conflicts held. |
| 21 | 023 | COMPARE | `RowComparator` | Typed comparison with predeclared policy. |
| 22 | 024 | DIFFER | `StructuralDiff` | Lossless deterministic difference. |
| 23 | 012 | OPERATE | `RestrictedArithmetic` | Declared operators and validated operands. |
| 24 | 027 | CALCULATE | `AggregationCalc` | Exact/declared arithmetic and deterministic rounding. |
| 25 | 025 | DEDUCE | `SoundDeduction` | Sound derivation from explicit premises/rules. |
| 26 | 026 | INFER | `DefeasibleInference` | Defeasible output remains MODE 0. |
| 27 | 028 | PREDICT | `Predictor` | MODE 0 forecast; uncalibrated model cannot be labelled calibrated. |
| 28 | 029 | WHY | `CausalSim` | Declared model/intervention; simulation is not proof. |
| 29 | 030 | CONCLUDE | `ConclusionRegistry` | Assemble supported results; retain uncertainty/conflict. |
| 30 | 008 | PROVE | `EvidenceAttestor` | Upgrade from self-hash to signed, source-aware attestation. |
| 31 | 031 | RULE | `TruthTable` | Pin rule version and mode semantics. |
| 32 | 032 | CHECK | `PrimeValidator` | Structural/value/gate checks plus signed receipt/reviewer verification. |
| 33 | 033 | AGREE | `KnowledgeConsistency` | Compare records; never discard contradiction. |
| 34 | 034 | CLASH | `ConflictDetector` | Append conflict finding with record references. |
| 35 | 038 | LOG | `AppendLedger` | Atomic append-only commit with cross-platform locking, chains, Merkle and checkpoint write-through. |
| 36 | 017 | GROUP | `GroupingStore` | Deterministic grouping; retain membership provenance. |
| 37 | 018 | INDEX | `DerivedIndex` | Rebuildable, hash-verified index. |
| 38 | 019 | ARRANGE | `Hierarchy` | Deterministic acyclic arrangement; preserve parent links. |
| 39 | 039 | KNOW | `KnowledgeStore` | Append-only versions/supersession; never mutate historical values. |

### 17.1 Support components

Support components may include orchestration, context, indexing, memory, evidence routing, verification authority, hashing, export, portability, parsing and transformation helpers. Their existence does not create additional canonical identities. The exact support-class inventory is registry-version-specific and MUST be captured in the binding manifest; stale lists MUST NOT be treated as current evidence.

### 17.2 Binding qualification requirements

A mapping is design-level only until all of the following pass against the actual dispatcher and persistent storage:

- every canonical identity resolves to exactly one approved adapter/version;
- no support class is dispatched as an extra canonical step;
- each adapter passes its input/output and side-effect contract;
- the dispatcher enforces canonical position order and exactly-one slot event;
- skip, failure and abort paths are persisted correctly;
- all slot logs/events bind to the owning ARC and claim;
- close verification derives status from persisted evidence;
- a signed registry/binding digest is recorded in ARC_OPEN.

The historical 10-PRIME-39 implementation review identified gaps in arbitrary plan dispatch, ARC sealing from caller-supplied log IDs, textual reviewer labels, self-hashed receipts, POSIX-only locking, mutable knowledge writes and evidence-source authentication. These are historical observations, not a current code review of every later revision. They remain release risks until re-tested against the exact release candidate.

## 18. Mandatory acceptance and regression suite

Acceptance tests MUST run against the real registered implementations, dispatcher, ARC persistence layer, ledger and supported operating systems. Mock-only tests are insufficient for live runtime claims. Each test records test ID, environment, input, expected result, actual result, artifact hash, run ID, source commit, policy/registry digests and evidence location.

### 18.1 Registry and binding tests

1. Registry contains the exact 39 canonical identities/names and no duplicate canonical ID.
2. Each canonical binding resolves to an approved implementation class/version.
3. Every mapped class instantiates and satisfies its declared input/output contract.
4. Supporting classes are not dispatched as independent canonical slots.
5. Missing, duplicate, renamed, stale-version or unexpected mappings fail closed.
6. ARC_OPEN binds the exact registry and binding-manifest digests.
7. Implementation/version changes invalidate the prior binding approval until requalified.

### 18.2 Lifecycle tests

1. A normal run persists ARC_OPEN before any engine dispatch.
2. A normal run represents exactly 39 ordered step positions.
3. A normal run persists ARC_CLOSE_AND_VERIFY after the final position.
4. Every position has exactly one run-level outcome.
5. Fixed head and fixed tail positions remain in their assigned positions.
6. Domain-controlled skips retain their original canonical positions.
7. Every skip records an approved reason from the signed registry.
8. A mandatory failure produces the approved failure outcome and does not produce COMPLETE.
9. Remaining positions after a mandatory failure become ABORTED in original order.
10. The event manifest rejects a missing position.
11. The event manifest rejects a duplicate position.
12. The event manifest rejects reordered positions.
13. The event manifest rejects an extra canonical position.
14. Engine identity must match the canonical identity assigned to the position.
15. Implementation binding/version must match the signed run manifest.
16. A skipped position has no false FIRED engine log.
17. A FIRED position has exactly the required log/result references.
18. A skip reason not present in the approved registry is rejected.
19. A caller-supplied arbitrary plan cannot override the canonical order.
20. A sub-plan cannot add, remove, reorder or rename canonical positions.
21. A domain decision cannot be derived from the activation matrix itself.
22. An unsigned, stale, incomplete or revoked matrix blocks dispatch.
23. A domain profile has exactly 24 middle-position decisions in order.
24. All 39 position records persist even when one or more positions are skipped.
25. All 39 position records persist when execution aborts.
26. A failure cannot be converted into a skip after execution.
27. A log borrowed from another ARC is rejected.
28. A log bound to the wrong engine or step is rejected.
29. A log bound to the wrong claim/record is rejected.
30. A forged in-memory outcome cannot override persisted status.
31. ARC_CLOSE status is re-derived from persisted slot records.
32. ARC_OPEN corruption prevents trusted closure.
33. Step-event corruption prevents trusted closure.
34. Event-chain corruption prevents trusted closure.
35. A close-payload read-back mismatch produces UNSEALED.
36. A crash before close cannot produce COMPLETE.
37. Recovery from interrupted writes distinguishes incomplete from committed records.
38. A valid failure close is FAILED, not UNSEALED.
39. A corrupt or missing close is UNSEALED, not FAILED or COMPLETE.
40. An unresolved-domain claim does not receive a fabricated matrix row or domain decision.
41. Universal mandatory controls at positions 11, 15, 31 and 32 still execute at run level for held claims.

### 18.3 Data and mode tests

1. Exactly ten unique keys are accepted; missing/extra/duplicate keys are rejected.
2. SEQUENCE strictly increases in MODE 0 and MODE 1.
3. SEQUENCE is never reused after failed/aborted runs where a reservation was committed.
4. CAUSE accepts only NONE or an existing earlier sequence.
5. MODE accepts only integer 0 or 1; booleans and strings fail.
6. OBSERVATION=0 is a measured zero; UNOBSERVED is distinct.
7. Signed quantities pass only where quantity/domain rules permit them.
8. Counts/intrinsically non-negative quantities reject forbidden negative values.
9. Unit mismatch, undefined tolerance and unpinned rounding fail closed.
10. Non-finite arithmetic results fail closed.
11. RESULT/OBSERVATION use a predeclared comparison method.
12. A post-hoc tolerance change is rejected.
13. MODE 0 records cannot be mutated or promoted in place.
14. Promotion creates a separate MODE 1 record after all seven gates pass.
15. Invalid/replayed/expired/revoked/untrusted/wrong-claim receipts block promotion.
16. A source/report existence claim is separated from the allegation within it.
17. PROVED0 does not become VERIFIED1 without a separate reality-evidence process.
18. Unknown relations and unknown sentinels fail closed.
19. Unicode canonicalization preserves a separately verifiable original byte stream.
20. The canonical JSON decoder rejects duplicate object property names before constructing a language-level mapping.
21. Binary floating-point values are rejected for fields/quantity kinds whose canonical representation requires exact decimal or rational values.
20. Compound inputs split into atomic claims with exact parent/source spans.

### 18.4 Evidence, trust and governance tests

1. Evidence bytes are read and hashed rather than accepted from a caller-supplied digest alone.
2. Receipt binds the exact claim hash and artifact hash.
3. Receipt signature is verified against a trusted key registry.
4. Recomputed SHA-256 without a trusted signature is rejected as authentication.
5. Reviewer identity is cryptographically authenticated.
6. Reviewer authorization scope is checked.
7. Author/reviewer separation is enforced.
8. Source-origin independence is evaluated separately from reviewer identity.
9. Revoked keys are rejected for new approvals while historical verification follows the approved policy.
10. Expired/revoked/replayed receipts block promotion.
11. Unregistered evidence methods return INSUFFICIENT/NEEDS_REVIEW.
12. Evidence that does not support the exact claim cannot pass the match gate.
13. Unknown link kinds are rejected.
14. An unresolved held claim cannot receive VERIFIED1.
15. A held claim makes the run PARTIAL and can never be reported as successfully processed.
16. Unsigned or unapproved registries/policies cannot authorize execution.
17. Approval authority and delegation are verified against the signed authority register.
18. Key custody, rotation, revocation and historical verification are tested.

### 18.5 Cryptographic and storage tests

1. Exact raw-byte hash survives intake/conversion/split and round-trips.
2. Single-character insertion fails character-chain verification.
3. Single-character deletion fails character-chain verification.
4. Single-character substitution fails character-chain verification.
5. Character reordering fails character-chain verification.
6. Line-ending changes fail raw/character integrity verification.
7. Single-byte corruption fails raw artifact hash verification.
8. Event insertion/deletion/reordering/substitution fails event-chain or Merkle verification.
9. Record, evidence, review and event inclusion proofs verify against signed roots.
10. A forged receipt with a recomputed digest but no trusted signature is rejected.
11. Altered history with a different root is rejected against an independent signed checkpoint.
12. Concurrent writers cannot duplicate sequence numbers, log IDs or event indices.
13. Power-loss/partial-write simulation cannot create a committed row without valid ledger/checkpoint transition.
14. Windows and POSIX locking/durability tests pass or unsupported platforms are explicitly blocked.
15. Key rotation/revocation preserves historical verification and rejects revoked keys for new approvals.
16. External anchor unavailability prevents any status requiring an anchor from being represented as anchored.
17. Restore from backup verifies against an independently held checkpoint.
18. The Merkle odd-node/tree-shape rule is tested with even and odd leaf counts.
19. Algorithm-version changes preserve old proof material and create new signed checkpoints.
20. Secret material is absent from records, logs, repository-tracked configuration and exported evidence.

### 18.6 Per-claim and outcome tests

1. Every atomic claim receives a unique claim identifier within its run.
2. Every claim retains its source span and parent/child provenance.
3. Each claim receives a separately recorded domain decision.
4. Per-claim engine sub-decisions are linked to their canonical slot and do not create extra positions.
5. One slot with multiple claim outcomes still has exactly one run-level outcome.
6. Mixed claim outcomes follow the signed aggregation policy.
7. A held claim never counts as successfully processed.
8. A held claim never produces VERIFIED1.
9. A held claim makes the run PARTIAL and prevents COMPLETE; universal run-level controls still execute.
10. No aggregate COMPLETE is permitted without an approved claim aggregation rule policy.
11. Aggregation policy changes are versioned and invalidate prior approvals where required.
12. Duplicate, missing or conflicting claim IDs are rejected or held under the approved policy.
13. An unresolved-domain claim remains HELD while independent classified claims continue.
14. A held claim receives no committed-record SEQUENCE before adjudication.
15. A run containing only held claims still represents all 39 slots and executes universal mandatory controls.
16. A held claim cannot be silently changed to SKIPPED, ASSESSED or COMPLETE without the required adjudication event.
17. One held claim and multiple held claims both yield exactly one run-level PARTIAL status after a valid close; no repeated status transition is emitted.
18. A validly sealed OPTIONAL slot failure yields run status PARTIAL when no mandatory/trust-invalidating failure exists.
19. A validly sealed MANDATORY/triggered-CONDITIONAL failure yields FAILED; an invalid/missing close yields UNSEALED regardless of slot results.
20. A terminal UNRESOLVED verdict without HELD workflow state does not by itself yield PARTIAL.
21. Pre-open diagnostics use `OPS/PREOPEN` / `PREOPEN-` and never acquire an `arc_run_id`; ARC run IDs use `ARC-`.
22. Binding validators resolve identities by `canonical_engine_id` and positions by `canonical_step_no`, independent of row/array ordering.

### 18.7 Acceptance criterion

No “fully connected”, “39 engines verified”, “complete lifecycle verified”, “production-ready” or equivalent claim is permitted until all applicable suites pass on the same release candidate with raw machine-readable test results, environment details, registry/matrix/criticality digests, source commit SHA, manifest hashes and independent QA sign-off. A test count alone does not prove coverage. Any NOT_TESTED, NOT_PROVED, UNKNOWN, CONFLICT or NOT_AVAILABLE result remains visible and blocks the claims that depend on it.

For this v1.0.1 maintenance revision, each qualification run MUST produce a machine-readable test manifest tied to one exact source commit and controlled-artefact set. The manifest MUST record test IDs, test paths, collection and execution commands, runner/dependency versions, environment, commit SHA, artefact digests, collected/passed/failed/skipped counts, skip reasons, and raw result locations. Counts from different commits or test inventories MUST NOT be combined into one result.

## 19. Repository, migration and implementation evidence

### 19.1 Evidence boundary

Repository inventory, branch comparison, file count, parser check, unit-test count and successful CI are different evidence types. None alone proves that all source has been reviewed, that all branches are reconciled, that a runtime is connected, or that Axi0mPr1me conforms to this document.

Historical source evidence from 10-PRIME and 10-PRIME-39 describes separate implementation lineages. The historical 10-PRIME-39 baseline reported 68 implementation classes and a 2026-12-17 build report of 188 tests executed, 187 passed, zero failures, zero errors and one skipped, overall PARTIAL. That historical report is not a test result for this v1.0.1 maintenance revision or the acceptance tests in §18.

Separate historical development runs have also been reported with 193 and 199 collected tests. Those counts are retained as distinct historical run claims; the corresponding exact commits and machine-readable test inventories have not been reconciled here. They MUST NOT replace, be added to, or be presented as a correction to the 188/187/1 report above. A fresh manifest MUST be generated for each exact release candidate after the new repository layout and test inventory are established.

Historical review notes identified areas requiring live re-verification: arbitrary plan dispatch; ARC sealing from caller-supplied logs; text labels in place of cryptographic reviewer identity; self-hashed receipts; POSIX-only interprocess locking; mutable knowledge-store writes; incomplete source authentication; and absence of an approved signed 128-domain activation matrix. A later implementation may have changed; the exact candidate must be inspected and tested before any current claim is made.

### 19.2 Migration scope and classifications

The migration inventory is a full-system inventory, not merely a scan of the current default branch. The final inventory manifest must enumerate its roots and exclusions before migration can be declared complete. It must state whether it includes all relevant local working copies, tracked and untracked files, branches, tags, submodules, LFS objects, releases, Actions artefacts, backups and external project folders. Nothing is deleted or overwritten by this specification.

Every discovered item is assigned one classification:

- `CANONICAL` — authoritative source to be retained in the target system;
- `ACTIVE_DEPENDENCY` — code, data, configuration, schema, asset or tool required to build, test, deploy or operate the product;
- `HISTORICAL_REFERENCE` — retained for provenance, comparison or recovery but not active at runtime;
- `DUPLICATE` — byte-identical to another identified item, with both identities recorded;
- `CONFLICT` — same-purpose items disagree and need a deliberate resolution;
- `UNRESOLVED` — relevance, ownership, purpose or destination is unknown;
- `EXCLUDED` — outside the declared migration scope under an explicit recorded exclusion.

Only CANONICAL and ACTIVE_DEPENDENCY items must be present in the target build repository. HISTORICAL_REFERENCE items remain preserved in the designated archive/source repositories and do not have to be copied into the runtime repository. A DUPLICATE may be deduplicated only after byte identity and references are verified. CONFLICT and UNRESOLVED items prevent migration completion while they affect required product content.

Each inventory item records source repository/ref/path, object type, size, SHA-256 where available, classification, target path or disposition, dependency/reference evidence and recovery location. The inventory includes errors, inaccessible paths, symlinks/reparse points and exclusions; they are not silently omitted.

### 19.3 Migration completion evidence

A migration report MUST include totals for discovered, classified, retained, copied/moved, duplicate-verified, conflicted, excluded and unresolved items; source and destination hashes; repository/ref/path; dependency/reference results; and recovery instructions. Inventory MUST be independently re-enumerated after migration and reconciled against the first inventory. Same-name files are never assumed identical.

Migration is complete only when all declared roots were scanned, scan errors are accounted for, all CANONICAL and ACTIVE_DEPENDENCY items are present and hash-verified at their destinations, required dependencies resolve, conflicts are dispositioned, and a second enumeration agrees with the manifest. No deletion or source cleanup occurs without a separate explicit authorization.

### 19.4 Implementation status

The implementation status of this specification is **NOT ASSESSED**. Historical implementation observations do not constitute a current conformance assessment. A release assessment must identify exact commit(s), repository/ref, source hashes, environment, registry/matrix/policy versions, test evidence and independent reviewer.

## 20. Versioning, change control and release gate

A change to schema, field type, relation vocabulary, domain/family registry, classifier, activation matrix, criticality, engine binding, step behaviour, evidence method, receipt schema, signature algorithm, Merkle algorithm, lifecycle outcome or migration policy is version-controlled.

- Existing field names, engine IDs, step numbers and firing order MUST NOT be silently changed.
- New behaviour requires versioned specification/ruleset, migration note, compatibility decision and tests.
- Corrections create new records/events; old records/checkpoints remain verifiable.
- Binding changes require a signed binding-manifest revision and registry/lifecycle retest.
- The 39-position order cannot be altered by runtime settings or a domain profile.
- No schema extension may add a record field; metadata remains external.
- Each approved version records approver, signature, effective date, superseded version and revocation status.
- Draft text is not an approval and a change annotation is not an approval marker.

### 20.1 Change control

Every change to the record schema, domain catalogue, classifier, activation matrix, criticality table, engine binding, execution order, verdict/status vocabulary, evidence method, signature policy, integrity algorithm, lifecycle rule or migration contract is versioned and tested. Existing field names, engine IDs, step numbers and firing order MUST NOT be silently changed. A correction creates a new document/artefact version and preserves prior records, events and checkpoints.

The label `[CHANGED]` may be used for reviewer convenience only. It has no approval meaning. An artefact is authoritative for production only when its required approval, signature, digest, effective date and revocation checks pass.

### 20.2 Build and release status

| Area | Ratified baseline status |
|---|---|
| Product/system scope | Whole-system rebuild; owner-confirmed |
| Seven architectural elements | Defined |
| Ten-field record and semantics | Defined; implementation not assessed |
| 39 engine identities and 39 positions | Defined; implementation binding not assessed |
| 128 domains and 15 families | Catalogue and stable IDs defined; signed ontology artefact still to be produced |
| Domain assignment | Fixed after PACK / before step 11 |
| 128 × 24 activation matrix | Schema defined; 3,072 production decisions not populated |
| 39-position criticality | Baseline defined; signed machine-readable artefact still to be produced |
| Claim aggregation and held-claim behaviour | Rules defined; implementation and test vectors pending |
| Seven promotion gates and eight verdicts | Defined; trusted production identities/receipts not established |
| ARC 41-position lifecycle | Defined; runtime implementation not assessed |
| Integrity, signatures and external checkpoints | Requirements defined; implementation not assessed |
| Migration | Classification and completion rules defined; inventory roots not yet enumerated |
| Overall release | NOT RELEASED / NOT QUALIFIED |

This specification is ready to guide the first implementation milestone. It does not claim that the system is implemented, production-authorised or release-ready.

## 21. Execution preconditions and operating rules

This section defines the intended gate before an execution may be represented as conformant. Every applicable condition must be supported by approved artifacts and testable evidence.

### 21.1 Pre-run prerequisites

Before dispatch, ARC ORC must verify:

1. the request is within the approved product and operator scope;
2. raw input can be captured without loss and its limits are known;
3. atomic claim boundaries are established or the run is held;
4. the ten-field schema and required value registries are available and version-pinned;
5. domain classifier and domain registry are available, valid and approved;
6. post-PACK domain classifier is installed, version-pinned and tested;
7. the signed 128-domain activation matrix is complete and current;
8. the mandatory/conditional/optional criticality table and skip registry are signed;
9. engine registry and one-to-one binding manifest are signed and current;
10. evidence, review, link and receipt registries required by the claim are available;
11. approval authority and signing keys are trusted, valid and not revoked;
12. sequence allocation, event store, ledger and external anchor are available;
13. supported platform's locking, transaction and durability guarantees are active;
14. the per-claim aggregation and held-claim rules are implemented and covered by tests;
15. no unresolved conflict blocks the requested action or promotion.

A missing or invalid prerequisite MUST fail closed. It may produce a recorded hold/refusal outcome if the applicable lifecycle policy is approved; it MUST NOT be converted into a successful run.

### 21.2 Operational separation of duties

The following responsibilities must be separated under the approved authority policy:

- claim author or submitter;
- evidence producer/acquirer;
- independent reviewer;
- domain/policy registry approver;
- engine/binding release approver;
- key custodian;
- operator/controller administrator;
- independent auditor.

One person or principal may hold multiple roles only where an approved separation-of-duties rule expressly permits it and compensating controls are recorded. The same principal/key cannot author and approve its own reality promotion.

### 21.3 Prohibited success claims

The system and its operators MUST NOT claim any of the following without the corresponding verified evidence:

- a hash proves truth or provenance;
- a parser pass proves runtime correctness;
- a zero exit code proves task completion;
- all 39 engines are connected because 39 names/classes exist;
- all 39 positions executed because 39 records were counted;
- a skip is equivalent to execution;
- a passing self-test proves independent verification;
- a mocked test proves live storage/dispatcher behaviour;
- an unsigned matrix or prose domain list authorizes dispatch;
- a reviewer label proves reviewer identity or independence;
- an evidence receipt hash proves source authenticity;
- a successful CI run proves production readiness;
- a branch inventory proves content review or branch reconciliation;
- an empty directory/repository proves the wider migration universe is empty.

### 21.4 Stop and hold conditions

ARC ORC MUST hold the affected claim when it encounters an unresolved domain, unsupported relation/quantity or claim-specific evidence problem. A hold MUST NOT stop unrelated claims. ARC ORC MUST stop the run for a mandatory/triggered-conditional failure or a security, authentication, integrity, binding or controller condition that invalidates the run as a whole. An invalid matrix, absent criticality policy, missing engine binding, invalid signature, corrupt chain, missing required checkpoint or unsupported storage guarantee blocks the affected execution. The terminal status is derived from §15; no undocumented fallback status may be invented.

## 22. Remaining implementation inputs and production blockers

The architecture, record contract, canonical identities/order, field-to-engine eligibility, operating modes, promotion gates, ARC lifecycle/aggregation rules and implementation sequence are final for this build baseline. The owner has authorised the rebuild to begin. The items below are real controlled artefacts or operational facts that are not present in the Library or repository sources. They are not reasons to reopen settled architecture, but they remain hard gates for the capabilities stated.

| ID | Input / artefact still required | What must be supplied or produced | Build may proceed? | Capability blocked until valid |
|---|---|---|---|---|
| B-01 | Signed domain ontology registry | Machine-readable 128-domain/15-family registry with definitions, aliases, family membership, classifier precedence, canonical serialization, version, owner, approval and required signature. The names, IDs and family counts are fixed in §6; the missing work is the controlled registry and classification policy. | Yes: build schema and fixture classifier. | Production claim classification and domain dispatch. |
| B-02 | Signed 128 × 24 activation matrix | All 3,072 domain/position FIRE/SKIP values for steps 11–34, with field/claim scopes, conditions, reason codes, policy references, version, digest, approver, signature and revocation state. No source file inspected contains the production values. | Yes: build schema, validator and synthetic fixtures clearly labelled TEST-ONLY. | Production domain-dependent dispatch. |
| B-03 | Machine-readable criticality artefact | Freeze during Phase 2 the canonical serialized schema for the 39-row §4.2 baseline. Each row MUST carry explicit `canonical_step_no` and `canonical_engine_id` keys, criticality, trigger and failure consequence; the 39 unique pairs MUST reconcile to §§3–4. Add schema/version IDs, canonicalization rules and test vectors. The actual signed production artefact remains pending. | Yes: schema and validator are locked in Phase 2; signature and production binding follow when authority/key infrastructure is available. | Production dispatch until artefact is signed, current and bound. |
| B-04 | Controlled vocabularies and lexicon schemas | Freeze during Phase 2 the common registry-envelope schema (`schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `entries`, `content_digest`) and the lexicon-specific `lexicon_version` field. Define stable `entry_id` keys, registry-to-lexicon version binding, canonical serialization and validation rules. Populate and evolve approved entries as versioned artefacts; do not invent adapter-specific shapes. | Yes: schema contracts and TEST_ONLY fixtures are locked in Phase 2; production entries/approval/signatures remain separately gated. | Affected record validation, valid skip processing and MODE 1 promotion. |
| B-05 | Canonical engine binding manifest | Bind each of the 39 canonical IDs/positions to one exact implementation, version, input/output schema, field scope, pre/postcondition, deterministic contract and event behaviour. Existing 10-PRIME-39 classes are candidates only; static mappings do not prove runtime conformance. | Yes: implement the binding format and adapter harness. | Claim that the live 39-engine runtime is connected or qualified; production dispatch. |
| B-06 | Evidence and trust configuration | Evidence-method/source-independence policy; approver/reviewer principal identities; trusted public keys; scopes, validity, delegation, custody, rotation/revocation rules; independent checkpoint anchor and durable retention arrangement. | Yes: build verification interfaces with ephemeral test keys only. | Authenticated approvals, trusted MODE 1 promotion and VERIFIED1. |
| B-07 | Deployment and durability profile | Owner-approved supported OS/Python matrix, storage durability and locking guarantees, packaging/install profile, backup/restore targets, operational retention and recovery objectives. The baseline selects Python 3.11+ and local-first SQLite; production support claims still require explicit platform qualification. | Yes: implement the local-first foundation and test harness. | Production deployment/continuity claims and cross-platform qualification. |
| B-08 | Migration inventory roots and exclusions | Exact local, repository and external roots to scan; access boundary; exclusion list; duplicate/source precedence; item disposition policy; signed inventory manifest. | Yes: build a read-only inventory engine and reporting format. | Claim that migration is complete or that all source material has been reconciled. |
| B-09 | Independent qualification evidence | One exact release-candidate commit and artefact set, test outputs, environment, hashes, supported platforms and independent reviewer report. | Yes: tests are developed alongside each phase. | Production/release-readiness claim. |

**What is genuinely not answerable from the current source set:** the 3,072 production matrix decisions and their domain-specific conditions; the operational identities/public keys and custody of the approving authorities; source-independence policy where it depends on actual organisations/principals; the external checkpoint/retention service; the complete migration roots/exclusions; and which operating systems are formally supported. None is derivable from the field-engine image, the prose specifications, the synthetic test fixtures or the existing code manifests. They must come from owner-approved policy sources or be authored and approved as new controlled artefacts.

**Build start decision:** Phase 1 and Phase 2 in §23 may start immediately against this v1.0.1 maintenance revision. Phase 3 may proceed using the ratified §6 domain catalogue, §4.2 criticality baseline and test-only fixtures while the signed artefacts are prepared. The 39-engine dispatcher and ARC ORC can be built against the canonical contracts and test doubles, but must fail closed for absent production bindings/matrix/trust artefacts. No production domain execution or VERIFIED1 promotion is permitted until its dependencies in this table are satisfied.

**Early schema-freeze rule:** B-03 and B-04 are not deferred until production signatures are available. Their serialized schema contracts MUST be frozen and tested during Phase 2. Phase 3 and later adapters MUST consume those shared schemas. Only production population, approval, signing and binding remain gated by the relevant blockers.


## 23. Implementation sequence

Build in this order. Each phase delivers executable software and its tests; do not start a later phase by assuming an earlier one passed.

| Phase | Deliverable | Exit evidence |
|---:|---|---|
| 1 | Python 3.11+ application skeleton using `pyproject.toml` and a `src/axiompr1me/` package layout; configuration, CLI, logging, `PRODUCTION`/`TEST_ONLY` profile guard and repeatable pytest runner | Clean install; CLI self-check; deterministic configuration dump; tests prove TEST_ONLY isolation and reject profile bypass; standard runner `python -W error::ResourceWarning -m pytest` completes without ResourceWarning. |
| 2 | Exact ten-field record types and validators; duplicate-aware JSON decoder; canonical serialization; monotonic atomic sequence allocator; append-only local SQLite store; Phase 2 freeze of B-03 criticality and B-04 registry/lexicon schema contracts | Reject missing, extra and duplicate keys; reject binary floats where canonical decimal/rational quantities are required; prove `UNOBSERVED` differs from numeric zero; enforce strictly increasing SEQUENCE across modes; verify atomic append/read-back, concurrency, crash/reopen recovery; validate the frozen 39-row criticality and common registry/`lexicon_version` schemas with positive and negative vectors. |
| 3 | Controlled Artefacts service consuming the Phase 2 frozen schemas: ontology, vocabularies/lexicons, skip reasons, serialized criticality artefact, activation-matrix schema, registry version management and signature verification | Shared-schema conformance; version/digest pinning; positive and negative signature tests; incomplete, stale, revoked, mismatched and schema-drift artefacts rejected; TEST_ONLY synthetic fixtures kept separate from production artefacts. |
| 4 | 39 canonical engine contracts, ID-keyed binding manifest, adapter registry and fixed 39-position dispatcher | Exactly 39 unique `canonical_engine_id` keys and 39 unique `canonical_step_no` values form the §3–§4 bijection; shuffled manifest rows produce identical lookup/dispatch; position order is enforced independently; all slot outcomes tested. |
| 5 | ARC ORC: 41-position lifecycle, event chain, close read-back, recovery and claim aggregation | Lifecycle tests, mandatory failure tests, crash recovery and aggregation vectors |
| 6 | Evidence/provenance store and seven-gate MODE 0 → MODE 1 promotion | Claim-bound signed receipt tests, replay/expiry/revocation/independence failures, no silent promotion |
| 7 | ORCS knowledge operations, domain-aware processing, UI/API and operator reports | End-to-end use cases and persistence/readback evidence |
| 8 | Security hardening, backup/restore, deployment and migration | Threat tests, restore verification, inventory reconciliation, platform tests |
| 9 | Independent qualification of one exact release candidate | Full acceptance suite, environment details, hashes, signed independent report |

**Initial implementation platform:** Python 3.11 or later; a local-first SQLite persistence adapter for the first working runtime; a storage interface that permits a later server database without changing the record/engine contracts; CLI first, then UI/API. The first development environment may use the owner’s current Windows workstation, but exact OS/build versions and support claims must be recorded in qualification evidence. Cryptographic baseline: SHA-256 for declared digests and Ed25519 signatures, with trust anchored outside the database. Platform-specific durability and locking must be demonstrated rather than assumed.

### 23.1 First build milestone

The first milestone is not all 39 engines. It is a runnable foundation that can:

1. capture and preserve raw bytes;
2. create and validate one exact ten-field record;
3. assign an increasing SEQUENCE safely;
4. append the record and event to persistent storage;
5. read it back and verify the hash/chain;
6. produce a machine-readable PASS/FAIL/NOT_TESTED report.

Once this milestone passes, add the 39-engine dispatcher and ARC ORC. Do not claim domain-based production execution until the signed matrix exists.

# Appendices

## Appendix A — Canonical counts and invariants

| Item | Canonical value |
|---|---:|
| Record fields | 10 |
| SPINES | 6 |
| SKILLS | 29 |
| ORCS | 4 |
| Canonical firing-engine identities | 39 |
| Immutable firing positions | 39 |
| ARC ORC controllers above the 39 | 1 |
| Fixed head positions | 10 |
| Domain-controlled middle positions | 24 |
| Fixed tail positions | 5 |
| Execution blocks | 8 |
| Block counts | 4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39 |
| Domains | 128 |
| Families | 15 |
| Record modes | 2 |
| Expected top-level ARC lifecycle positions | 41 |

The expected 41-position layout is OPEN + 39 canonical positions + CLOSE-AND-VERIFY. A validly sealed run has exactly 41 persisted and independently verified top-level lifecycle positions. An UNSEALED run is an incomplete/invalid lifecycle and MUST NOT be represented as 41 valid events. Auxiliary and per-claim event-chain records do not increase that top-level lifecycle count.

### A.1 Machine-check requirements

A conformance validator MUST independently check:

- exactly ten canonical record fields and their fixed order;
- exactly 39 engine identities and the mapping in §3;
- exactly 39 positions and the mapping in §4;
- `6 + 29 + 4 = 39`;
- `4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39`;
- exactly 128 unique domain IDs assigned to exactly 15 families in the approved registry;
- exactly 24 middle-position activation decisions per domain;
- an expected 41-position lifecycle for each opened ARC run, with exactly 41 valid persisted positions required before a sealed outcome can be asserted;
- no auxiliary event counted as an extra firing position;
- no missing implementation input represented as complete.

A machine-check pass establishes only the properties that the validator actually checks. It is not a substitute for runtime, signature, storage or independent review tests.

## Appendix B — Controlled artefact register

| Artefact | Content | Runtime effect until valid |
|---|---|---|
| Record schema | Ten fields, types, sentinels, serialization and test vectors | Blocks record commit if absent or invalid |
| Domain ontology | 15 family IDs and 128 domain IDs/names/definitions | Blocks domain classification if absent or invalid |
| Domain activation matrix | 128 rows × 24 positions, 3,072 signed decisions | Blocks production domain-dependent dispatch |
| Criticality table | 39 positions, criticality class, trigger and failure consequence | Blocks production dispatch |
| Engine binding manifest | 39 identity/position/implementation/version contracts | Blocks engine dispatch if binding is missing or inconsistent |
| Relation/quantity/sentinel registries | Approved relations, units, quantity kinds and sentinel meanings | Blocks affected record validation |
| Skip-reason registry | Allowed reasons, scope and required support | Blocks all skips without a valid code |
| Record-type/link registry | Record classes and immutable typed links | Blocks unsupported evidence/provenance links |
| Evidence-method registry | Methods, limits, support/refute criteria and freshness | Blocks affected MODE 1 promotion |
| Authority/key registry | Roles, keys, scopes, validity, revocation and delegation | Blocks signature-dependent approval and promotion |
| ARC and claim schemas | OPEN, slot, auxiliary, per-claim and CLOSE payloads; aggregation rules | Blocks run closure if schema/aggregation invalid |
| Error/status registry | Stable errors and state transitions | Unknown codes fail closed |
| Migration manifest | Scan roots, exclusions, item classifications and dispositions | Blocks migration completion claim |
| Qualification package | Test results, environment, commit and artefact digests, independent review | Blocks release-readiness claim |

All execution-blocking artefacts are versioned, canonically serialized, hashed, signed by the configured authority where required, verified as current/unrevoked and bound into ARC_OPEN. A file's presence alone is insufficient.

## Appendix C — Evidence and conformance vocabulary

| Term | Definition |
|---|---|
| Raw artifact | Exact original bytes captured at intake. |
| Derived representation | A transformed/normalized view linked to raw bytes and its transformation. |
| Atomic claim | One claim unit processed and tracked independently. |
| Canonical record | Exactly ten fields in the prescribed order. |
| Engine identity | Permanent canonical engine ID/name. |
| Firing position | One of the 39 fixed ordered slots. |
| Slot outcome | The single run-level result for a firing position. |
| Per-claim decision | Claim-specific sub-result linked to one or more canonical slots. |
| Auxiliary event | Event-chain record that is not an extra canonical firing position. |
| Domain | One approved category assigned to an atomic claim. |
| Family | One of the 15 groupings of domains. |
| Activation matrix | Signed domain-to-middle-position FIRE/SKIP policy. |
| Criticality table | Signed mandatory/conditional/optional designation and consequences for positions. |
| Receipt | Claim/source/method-bound evidence or approval record. |
| Signature | Cryptographic authentication under a trusted key; not a digest. |
| Hash | Deterministic digest of specified bytes; does not prove truth. |
| Merkle proof | Proof that a leaf is included under a declared root. |
| Checkpoint | Signed statement binding ledger/event/character roots and sequence ranges. |
| External anchor | Separately controlled location or service retaining signed checkpoint evidence. |
| COMPLETE | Complete run outcome derived from verified persisted evidence. |
| PARTIAL | Validly sealed incomplete outcome. |
| FAILED | Persisted, verifiable close recording execution failure. |
| UNSEALED | No trustworthy complete lifecycle/close seal can be established. |
| VERIFIED1 | MODE 1 verdict after all applicable approved gates pass. |
| PROVED0 | Formal derivation under declared premises; not empirical verification. |
| NOT_TESTED | Test not performed. It is not PASS. |
| NOT_PROVED | Evidence does not establish the proposition. |
| CONFLICT | Relevant evidence or records disagree; conflict is retained. |

## Appendix D — Non-negotiable operating rule

**Thought remains thought until a separate MODE 1 record passes the approved evidence, exact-claim match, source/reviewer independence, quantity, cause, new-record and durable-logging gates. Every ARC run represents all 39 fixed positions in order, records every skip/failure/abort explicitly, and may be considered COMPLETE only after the persisted close is independently verified under approved domain, criticality, claim-aggregation, held-claim, trust and integrity policies. A hash is not truth, a digest is not a signature, and an untested requirement is not PASS.**

## Appendix E — v1.0.1 ratified maintenance-revision decisions

The following decisions are incorporated into this ratified build baseline:

1. Controlled Artefacts is the seventh architectural element.
2. A signed 39-position criticality table is separate from the 128 × 24 domain activation matrix.
3. Specification version is `1.0.1`; this owner-ratified maintenance revision supersedes the v1.0.0 baseline without changing the ten-field model, 39 identities/positions, 128-domain catalogue, two modes or seven promotion gates.
4. The only normative keywords are MUST, MUST NOT, SHOULD, SHOULD NOT and MAY.
5. `SOURCE` means the proposition subject; `RELATION` is the predicate; `TARGET` is the object. Evidence origin and publisher are external provenance metadata.
6. Domain assignment occurs after PACK at step 10 and before ORDER at step 11.
7. Multi-claim aggregation is deterministic and yields one run-level outcome per canonical slot.
8. A held claim makes the run PARTIAL, never VERIFIED1; adjudication requires a signed event and a new ARC run.
9. DRY_RUN is an execution-mode flag, not a fifth run status. The only run statuses are COMPLETE, PARTIAL, FAILED and UNSEALED.
10. The entire Axi0mPr1me system is in rebuild scope; this specification is the first work product.
11. The owner-supplied legacy field-to-engine matrix is reconciled 10/10 to §5 and its 39 legacy labels are crosswalked to the permanent canonical engine IDs in §5.1; `PRIME` denotes `PACK`/ID 014.
12. Static artefact/trust preflight precedes ARC_OPEN; claim-specific domain assignment occurs after the completed PACK slot (step 10) and before ORDER (step 11).
13. Forty-one is the expected ARC lifecycle layout. Only a fully verified OPEN + 39 slots + CLOSE is a valid 41-position sealed run; an invalid/missing close remains UNSEALED and does not count as a valid close event.
14. Owner ratification authorises the specification and build baseline, not the missing production matrix, trust identities, signatures, runtime qualification or release approval.
15. Field/engine and implementation-binding validators key by explicit `canonical_engine_id` and resolve `canonical_step_no` separately; list/array position is never an identity or firing-order key.
16. Pre-open diagnostics are isolated in `OPS/PREOPEN` with `PREOPEN-` IDs; ARC run IDs use the separate `ARC-` namespace.
17. Run-level status is derived once using the precedence `UNSEALED`, `FAILED`, `PARTIAL`, `COMPLETE`; one or more held claims satisfy one Boolean PARTIAL condition.
18. B-03 criticality and B-04 registry/lexicon schemas are frozen and tested during Phase 2, before production signatures or matrix values are available.
19. Phase 1 uses the Python 3.11+ `src/axiompr1me/` layout, isolated execution profiles, deterministic configuration output and `python -W error::ResourceWarning -m pytest` as the standard test command.

**Build status:** OWNER-AUTHORISED TO START. Phases 1 and 2 may begin immediately against this v1.0.1 maintenance baseline. Production domain dispatch, trusted MODE 1 promotion, migration completion and release remain blocked by the real artefacts and operational inputs listed in §22 until they are populated, approved, signed and tested.

**Implementation status:** NOT ASSESSED. No software test or release claim is made by this specification.

## Appendix F — Source and evidence register

This register records the principal source material used to assemble this specification. Inclusion means the source was consulted for the stated purpose; it does not mean every claim within that source is independently verified or approved.

| Source | Use in this specification | Evidence boundary |
|---|---|---|
| `10-PRIME-39_MASTER_SPECIFICATION.md`, `RalphCraythorne/10-PRIME-39`, main, commit `8b194457e9c9490051bfd49d0d757320cb4fafb17c4865d039c5b3825e2076e9` | Canonical ten-field, 39-engine, firing-order, domain, mode and promotion baseline | Source identity was previously fetched and its Git blob identity matched. It is not proof of Axi0mPr1me implementation. |
| `AXI0MPR1ME_MASTER_SPECIFICATION_v1_0_1_CORRECTED.md` in the Library | Earlier corrected technical material and issue reconciliation | An unratified source draft that used the v1.0.1 label before this repository-published maintenance revision. It is not this v1.0.1 document and has no independent normative authority. |
| `Axi0mPr1me_MASTER_SPECIFICATION_v0_1_0.md` in the Library | Prior owner-directed full build baseline from which v1.0.0 was completed | Superseded first by v1.0.0 and now by this v1.0.1 maintenance revision; retained as historical source evidence. |
| `PRIME39_PHASE2_DESIGN_20261219.zip` and `PRIME39_PHASE2_CONTRACT_DESIGN_DRAFT.zip` | Architecture gap register, draft schemas, contract tests and implementation blockers | Draft/static design. Schema fixture test results do not qualify the live runtime or production policies. |
| `PRIME_V2_CANONICAL_REFERENCE_20261219.zip` and its apply report | Reference implementation patterns and adversarial test design | Reported test results use fixture engines, synthetic policy/matrix, ephemeral keys and an in-memory store; not production qualification. |
| `PRIME39_ENGINE_BINDING_MANIFEST(4/5).json` and crosswalks | Candidate 39-to-implementation mapping against a 68-class pool | Static candidates only; 9 CONFLICT and 30 PARTIAL were reported. Runtime import, instantiation, adapter execution, dispatch and determinism remain NOT_TESTED. |
| Uploaded `field_engine_matrix.png` | Reconciled legacy field-to-engine labels against §5 and permanent engine IDs in §5.1 | Image SHA-256 `aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2`; 10/10 field-row mapping comparison. Design evidence only, not a runtime contract or domain matrix. |
| `02_AUTHENTICATED_EVIDENCE_AND_RECEIPTS.py` | Reviewed as a separate evidence-attestation candidate | Not counted as one of the 39 canonical engines and not integrated or runtime-qualified by this specification. |
| TPR001 formal-research documents in the Library | Inventory context only | Separate workstream. Not silently merged into Axi0mPr1me requirements. |

The repository archive retains previous working drafts byte-for-byte where those files were present in the repository. This register does not claim that a missing reviewer source was recovered in its original bytes. Any later recovered source must be added by a controlled appendix revision with its own identity and provenance record.

---

# 4. DOCUMENT 2 — FINDINGS PROMOTING TO VERSION 2.0.0 DRAFT

**Source file:** `specification-history/02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md`

# Axi0mPr1me — Master Specification Findings Prompting Version 2

**Document number:** 02  
**Document name:** Axi0mPr1me Master Specification — Findings Prompting Version 2  
**Related master document:** ../archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md  
**Source version:** 1.0.1  
**Target version:** 2.0.0  
**Status:** ENGINEERING FINDINGS — VERSION 2 PROMOTION BASIS  
**Evidence cut-off:** 2026-12-21

---

## 1. Purpose

This document records why the existing Axi0mPr1me Master Specification v1.0.1 requires a successor version. It is a findings and change-rationale document, not a replacement specification. It preserves the distinction between:

- requirements explicitly stated in v1.0.1;
- gaps or ambiguities found during review;
- engineering resolutions proposed for v2.0.0 DRAFT;
- items that remain unqualified and require implementation or independent testing.

The source master is retained unchanged as Document 1. The successor master is Document 3 in the version sequence, and this findings document is placed between them to make the promotion rationale auditable.

## 2. Principal finding

Version 1.0.1 is a substantial build baseline, but it leaves several system behaviours dependent on interpretation or on controlled artefacts that are not yet populated and approved. A successor is needed to make the operational contract more deterministic and to prevent an implementation from silently filling gaps with assumptions.

The promotion is not evidence that the software is implemented, qualified, production-authorised, or generally intelligent.

## 3. Findings prompting the successor

### F1 — Run-level and claim-level outcomes need separate definitions

A run processes one or more atomic claims. A single run-level slot outcome cannot safely stand in for every claim's result when claims differ in domain, evidence, eligibility, or hold status.

**Version 2 resolution:** Define run-level slot outcomes separately from per-claim sub-results. Preserve each claim's individual FIRE, SKIP, HELD, PASS, FAIL, or other permitted outcome and define deterministic aggregation. Do not let aggregation erase a held or failed claim.

### F2 — Empty claim-set behaviour needs an explicit rule

A run with no atomic claims must not proceed through a normal claim-processing lifecycle and later appear successful.

**Version 2 resolution:** Reject an empty claim set before ARC_OPEN with a stable error such as `CLAIM_SET_EMPTY`; create no normal ARC run and no successful close record. Any future non-claim operational run type must be separately specified.

### F3 — Partial runs and held claims need precise promotion boundaries

A held claim may coexist with independently processable claims. A run-level PARTIAL result must not be interpreted as proof that all claims passed.

**Version 2 resolution:** Permit independent claim work to continue where safe, but prohibit promotion of a held or otherwise unqualified claim. A claim promoted from a partial run must have its own complete qualifying evidence path and independently verified ARC result. The promotion rule must not allow a partial aggregate to bypass any of the seven gates.

### F4 — ARC close needs a verifiable persistence sequence

A computed close status is not proof that the close event was durably stored or that the stored record is intact.

**Version 2 resolution:** Compute a proposed close status; persist the close event; read it back; independently verify the stored event, lifecycle sequence and integrity links; only then mark the run sealed. If the verification step fails or its result is unknown, use an explicit unsealed/uncertain outcome and prohibit successful completion claims.

### F5 — Skip decisions need to respect criticality

A domain matrix cannot override mandatory or triggered conditional firing requirements.

**Version 2 resolution:** Only an OPTIONAL position, or a CONDITIONAL position whose trigger is demonstrably false, may be skipped. A missing or unknown trigger is not equivalent to false. The 39-position criticality table remains separate from the 128 × 24 domain activation matrix.

### F6 — Domain classification timing and unresolved handling require a single executable rule

The source material contains historical alternative proposals for classification timing. The maintained master fixes classification after PACK and before step 11, but this requires explicit controller-event semantics and held-claim behaviour.

**Version 2 resolution:** Treat domain assignment as an ARC ORC controller checkpoint after PACK and before ORDER. It is not a 40th engine or a new firing slot. An unresolved claim receives no fabricated domain or activation row and is held from domain-dependent per-claim processing. Run-level structural controls may still execute without implying domain validation.

### F7 — Domain catalogue completeness is not established by arithmetic

The 15 family counts reconcile to 128, and the master lists 128 names and stable IDs. This proves the internal count and mapping baseline, not that the taxonomy covers all relevant knowledge areas or that every domain has a sufficiently precise boundary.

**Version 2 resolution:** Preserve the 15-family/128-domain catalogue and stable IDs as the ratified baseline pending a formal ontology audit. Add definitions, inclusions, exclusions, aliases, parent/child relations, overlap rules, classifier precedence, positive/negative/boundary examples and a controlled change process. Do not add domains merely to increase the count. Add or restructure only where a documented coverage gap or ambiguity justifies it.

### F8 — The production activation matrix is specified structurally but not populated

A 128-row × 24-position matrix contains 3,072 domain/position decisions. The master defines the required shape and governance fields, but the production decisions are not populated and signed.

**Version 2 resolution:** Treat the matrix as a separate controlled artefact. Require one validated decision for every domain and every middle position 11–34, including conditions, field scope, preconditions, skip reasons, policy references, versions, digest, approver, signature and revocation status. Synthetic test matrices must be unmistakably marked TEST_ONLY and must never qualify production execution.

### F9 — Catalogue, ontology registry and activation matrix are distinct artefacts

A prose list of domains cannot substitute for machine-readable definitions or for engine activation decisions.

**Version 2 resolution:** Define three separately versioned artefacts: (1) canonical domain/family catalogue; (2) domain ontology registry and classifier rules; (3) domain-to-engine activation matrix. Each has its own schema, digest, approval, version and validation suite. Cross-bind them by immutable IDs and version references.

### F10 — Test identifiers and test coverage need to be unambiguous

Duplicated display numbering or tests that cover only family summaries can hide missing cases.

**Version 2 resolution:** Assign unique stable test IDs. Maintain traceability from requirement → ontology entry → matrix cell → engine contract → test vector → result evidence. Every domain and all 3,072 matrix decisions must be covered by validation, with positive, negative, ambiguous, boundary, missing-data, stale-version and invalid-signature cases.

### F11 — Determinism requires pinned operational inputs

A statement that classification is deterministic is incomplete if ontology, classifier, rules, model, runtime or external inputs can silently change.

**Version 2 resolution:** Pin and record all behaviour-affecting versions and digests. Declare nondeterministic operations and retain their outputs as non-authoritative/Thought evidence unless a separate controlled procedure establishes their admissibility. Same declared inputs and pinned versions must yield the same deterministic decision.

### F12 — Capability claims need measurable acceptance criteria

Names such as reasoning, learning, planning, memory, self-checking or intelligence do not themselves demonstrate those capabilities.

**Version 2 resolution:** Define each claimed capability operationally, specify benchmark tasks and adversarial cases, record environment and test provenance, and report only the level supported by reproducible evidence. Do not infer general intelligence, consciousness or human-equivalent understanding from architecture or component names.

## 4. Required version 2 additions

Version 2 is to add or consolidate:

1. Normative run-level and claim-level outcome semantics.
2. Empty-claim-set rejection.
3. Partial-run and held-claim promotion boundaries.
4. Persist/read-back/verify ARC close semantics.
5. Explicit skip eligibility and unknown-trigger behaviour.
6. One authoritative domain-classification checkpoint.
7. A formal ontology completeness and qualification process.
8. Separate catalogue, ontology and activation-matrix artefacts.
9. Complete 3,072-cell matrix population and validation requirements.
10. Stable test identifiers and traceability.
11. Pinned deterministic execution inputs.
12. Operational capability definitions and evidence-based qualification.

## 5. What this findings document does not claim

- It does not prove any implementation defect has been fixed.
- It does not prove the 128 domains are comprehensive.
- It does not supply the production 3,072-cell matrix.
- It does not approve new domains or family changes.
- It does not qualify the 39 engines or ARC runtime.
- It does not authorise production use or release.
- It does not replace the ten-field record, the 39 canonical engine identities, the 39 firing positions, the two modes, or the seven promotion gates.

## 6. Promotion decision

**Decision:** Prepare Master Specification Version 2.0.0 DRAFT as a successor engineering baseline, preserving Version 1.0.1 as an immutable historical source.

**Version 2 status:** DRAFT — ENGINEERING RESOLUTIONS INCORPORATED; NOT RATIFIED; NOT IMPLEMENTATION-QUALIFIED.

The Version 2 master must explicitly identify which clauses are inherited unchanged, which clauses are clarified, and which clauses are superseded. No silent change is permitted.

## 7. Document sequence

1. Document 1 — Axi0mPr1me Master Specification v1.0.1.
2. Document 2 — Findings prompting promotion from v1.0.1 to v2.0.0 DRAFT.
3. Document 3 — Axi0mPr1me Master Specification v2.0.0 DRAFT.
4. Document 4 — Findings arising from the v2.0.0 DRAFT domain/family completeness review.

This file is Document 2 in that sequence.

---

# 5. DOCUMENT 4 — VERSION 2.0.0 DRAFT FINDINGS

**Source file:** `specification-history/04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md`

# Axi0mPr1me — Master Specification Version 2 Findings

**Document number:** 04  
**Document name:** Axi0mPr1me Master Specification v2 — Findings  
**Related master document:** ../Axi0mPr1me_MASTER_SPECIFICATION.md  
**Review subject:** Domain and family completeness, ontology definition, activation-matrix readiness  
**Status:** FINDINGS — OPEN ITEMS; NO PRODUCTION QUALIFICATION  
**Evidence cut-off:** 2026-12-21

---

## 1. Purpose and scope

This document records the domain/family findings that prompted and follow the v2.0.0 DRAFT successor work. It is intentionally separate from the master specification. It does not silently modify the catalogue, create new domains, or approve a production ontology.

The review inspected the v1.0.1 master catalogue and its stable-ID table, including §6. The catalogue explicitly labels the 128 names and 15 family counts as the owner-ratified v1.0.0 baseline. IDs are assigned in listed order as FAM-01–FAM-15 and DOM-001–DOM-128. The source itself states that definitions, aliases, classifier precedence and changes belong in a signed ontology registry.

## 2. What is established

| Property | Finding | Evidence status |
|---|---|---|
| Family count | 15 | SPECIFIED |
| Domain count | 128 | SPECIFIED |
| Family counts total | 128 | ARITHMETICALLY RECONCILED |
| Family IDs | FAM-01–FAM-15 | SPECIFIED |
| Domain IDs | DOM-001–DOM-128 | SPECIFIED |
| Catalogue order | Stable sequential assignment | SPECIFIED |
| One primary family per domain | Normative requirement | SPECIFIED |
| Domain definitions and aliases | Delegated to signed ontology registry | REQUIRED; NOT PRESENT IN CATALOGUE |
| Classifier precedence | Delegated to signed ontology registry | REQUIRED; NOT PROVED COMPLETE |
| Signed production ontology | Required but not established in the inspected master | NOT AVAILABLE |
| Production activation matrix | 128 × 24 shape required; decisions not populated | NOT AVAILABLE |
| Comprehensive coverage of knowledge | No independent completeness proof | NOT PROVED |

The arithmetic result establishes only that the family counts reconcile with the declared total. It does not establish taxonomy completeness, conceptual consistency, correct boundaries or successful classification.

## 3. Baseline catalogue and family counts

The existing family counts are:

| Family ID | Family | Count |
|---|---|---:|
| FAM-01 | Math & logic | 8 |
| FAM-02 | Physical science | 10 |
| FAM-03 | Life & health | 13 |
| FAM-04 | Measurement & forensics | 6 |
| FAM-05 | Law & order | 7 |
| FAM-06 | Money | 7 |
| FAM-07 | Engineering & computing | 12 |
| FAM-08 | Language & arts | 10 |
| FAM-09 | Time & place | 7 |
| FAM-10 | Everyday & body | 5 |
| FAM-11 | Mind & society | 8 |
| FAM-12 | Talk & evidence | 8 |
| FAM-13 | Built & moved | 13 |
| FAM-14 | Emergencies & industry | 7 |
| FAM-15 | Checks & standards | 7 |
| **Total** | **15 families** | **128** |

The exact 128 canonical names and their stable IDs remain in Document 1 and are inherited unchanged in Document 3. This findings document does not reproduce or reassign those IDs.

## 4. Taxonomy design risks requiring investigation

The following are candidate boundary/consistency issues. They are review hypotheses, not confirmed defects and not approved taxonomy changes.

| Existing catalogue entries | Question to resolve |
|---|---|
| Astronomy / Astrophysics / Cosmology | Define their subject boundaries and overlap. |
| Biology / Medicine / Anatomy / Pharmacology | Clarify discipline, application and specialisation boundaries. |
| Metrology / Measurement science | Establish whether these are distinct scopes or overlapping labels. |
| Forensics / Ballistics / Toxicology / Pathology | Define forensic application versus underlying scientific discipline. |
| Law / Contracts / Statute / Evidence law | Distinguish broad discipline, legal subject, instrument and procedural/evidential area. |
| Engineering / Civil / Mechanical / Electrical | Clarify parent discipline versus specialisation and naming conventions. |
| Software / Computer science / Data / Networking / Security | Define distinct scopes and cross-domain relations. |
| Gossip / Journalism / Rumour / Testimony / Hearsay | Distinguish communication activity, publication practice, information status and evidential category. |
| Warfare / Strategy / Logistics | Distinguish domain, planning method and operational function. |
| Surveying / Survey research | Resolve lexical collision and ensure aliases do not collapse distinct meanings. |
| Emergency services / Disaster response / Energy / Utilities | Review whether the family has a coherent organising principle. |
| Audit / Compliance / Quality control / Standards / Certification | Define each activity and its relationship to the others. |

## 5. Coverage areas to audit

The audit should examine, without presuming that each item requires a new domain:

- political science, public administration and governance;
- environmental science, conservation and sustainability;
- computer science subfields, information systems and human-computer interaction;
- materials science and specialist engineering fields;
- earth-system and atmospheric sciences;
- social science subfields and interdisciplinary research;
- linguistics subfields and communication studies;
- medical specialities, allied health and public-health practice;
- business, management, organisational studies and operations;
- education subfields and learning sciences;
- information science, archives, libraries and knowledge organisation;
- ethics, philosophy subfields and formal methods;
- agriculture, food systems and veterinary specialities;
- energy systems, industrial processes and infrastructure;
- emergency management, safety and risk;
- design, architecture, media and creative practice.

For each candidate, the audit must decide whether it is already covered by an existing domain, should be an alias or child concept, should be a related-domain relation, belongs as a task type rather than a domain, or warrants a new domain.

## 6. Required audit method

### 6.1 Establish a reference basis

Select and record authoritative, versioned reference taxonomies and classification systems appropriate to the breadth of the product. The audit must not assume that any single external taxonomy is complete or directly compatible. Record source, edition, scope, licence/usage constraints and mapping limitations.

### 6.2 Build a coverage crosswalk

For every reference category considered relevant, map it to:
- one existing PRIME domain;
- multiple related domains with an explicit split rule;
- an alias or child concept;
- a task type or non-domain classification;
- a documented out-of-scope category; or
- an unresolved gap.

Every mapping requires rationale and reviewer disposition.

### 6.3 Define every domain

Complete the v2 domain-entry schema for all 128 existing domains before asserting that the catalogue is operationally defined. Each definition must contain inclusion and exclusion criteria, aliases, relations, examples, overlap rules and classification constraints.

### 6.4 Challenge boundaries

For every domain, construct:
- at least one unambiguous positive case;
- at least one near-neighbour negative case;
- at least one boundary case;
- at least one ambiguous case with the expected split or hold behaviour;
- relevant alias and paraphrase cases.

A test count alone is not sufficient. Test vectors must be reviewed for validity and must distinguish the target domain from adjacent domains.

### 6.5 Test classifier behaviour

Run the pinned classifier against the approved test corpus. Report per-domain precision/recall or other justified measures, confusion pairs, unresolved rate, false assignment rate, calibration where confidence is emitted, deterministic replay and version sensitivity. Thresholds must be declared before evaluating the qualification corpus. Test data used to tune the classifier must be separated from the held-out qualification set.

### 6.6 Build and qualify the activation matrix

Create exactly 24 ordered entries for each active domain, steps 11–34. Validate all 3,072 cells structurally and semantically. For each FIRE cell test preconditions and execution; for each SKIP cell test the trigger and reason code. Test interactions with the separate criticality table. A synthetic matrix is only a test fixture and is not a production artefact.

## 7. Required deliverables

1. Signed family registry.
2. Signed 128-domain baseline ontology registry, with complete definitions.
3. Reference-taxonomy crosswalk and coverage-gap report.
4. Alias and deprecated-term register.
5. Domain hierarchy and relation graph.
6. Classifier precedence and ambiguity policy.
7. Domain classification test corpus with stable IDs.
8. Classifier evaluation report, including confusion analysis.
9. Signed 128 × 24 activation matrix with 3,072 decisions.
10. Matrix semantic test report.
11. Change-impact and migration report for any approved additions or restructuring.
12. Independent review and approval evidence.

## 8. Acceptance gates

The ontology must not be marked complete until:
- all active family and domain IDs are unique and valid;
- every active domain has exactly one primary family;
- all required definition fields are populated or explicitly NOT_APPLICABLE with rationale;
- all candidate coverage gaps have a recorded disposition;
- all overlaps have explicit rules or an explicit unresolved hold;
- every active domain has positive, negative, boundary and ambiguity test vectors;
- classifier evaluation meets predeclared thresholds on held-out data;
- deterministic replay and pinned-version tests pass;
- all 3,072 matrix cells are present, valid, approved and signed;
- criticality precedence tests pass;
- independent review is recorded.

If a gate is not met, report the exact failed, blocked, unavailable or untested item. Do not report taxonomy completeness by inference.

## 9. Current conclusion

**The 15-family / 128-domain catalogue is an explicit owner-ratified baseline. It is not merely inferred from earlier discussion. However, its comprehensiveness and operational completeness are NOT PROVED.**

The specification's own structure distinguishes the prose catalogue from the signed ontology registry and the 128 × 24 activation matrix. The latter artefacts are required; their existence and approval have not been established by the inspected master.

Therefore:
- retain the 15/128 baseline and IDs for compatibility;
- do not claim it covers all knowledge;
- do not increase the count without evidence;
- complete the ontology definitions and crosswalk;
- resolve overlap and missing-coverage candidates;
- populate and qualify all 3,072 activation decisions;
- block production domain-dependent execution until the required artefacts are approved and valid.

## 10. Relationship to the master specification

This findings document is Document 4 and follows the v2.0.0 DRAFT master. It informs a later controlled revision if the ontology audit produces approved changes. It does not itself change the v2.0.0 DRAFT catalogue or authorize any production matrix entry.

---

# 6. DOCUMENT 5 — VERSION 2.0.0 DRAFT COMPREHENSIVE REVIEW FINDINGS

**Source file:** `specification-history/05_Axi0mPr1me_MASTER_SPECIFICATION_v2_COMPREHENSIVE_REVIEW_FINDINGS.md`

# Axi0mPr1me — Version 2.0.0 DRAFT Comprehensive Engineering, Specification and Assurance Review

**Document number:** 05  
**Document type:** Internal comprehensive review findings  
**Review subject:** Axi0mPr1me Master System Specification v2.0.0 DRAFT  
**Specification reviewed:** `Axi0mPr1me_MASTER_SPECIFICATION.md` on `main`  
**Specification blob at review start:** `b04a854fbc58d8fb5a659bdf5d49e8f238134ea0`  
**Related documents:** Documents 1–4; especially Document 2 (promotion findings) and Document 4 (domain/ontology findings)  
**Status:** REVIEW FINDINGS — NOT NORMATIVE; NOT OWNER-RATIFIED; NO IMPLEMENTATION QUALIFICATION  
**Review date / evidence cut-off:** 2026-12-21

---

## 1. Purpose

This document consolidates the recoverable engineering commentary from the earlier review of Document 2, adds a broader static review of the current Version 2.0.0 DRAFT master, and records further work required before ratification or implementation qualification.

It is a review artefact, not a replacement specification. It does not amend the 10-field record, 39 canonical engines, 39 firing positions, 128-domain baseline, 15 families, two modes, seven promotion gates or ARC lifecycle.

The earlier Document 2 and Document 4 remain unchanged. This document is deliberately placed after them in the history sequence.

## 2. Evidence boundary and method

The review inspected the live `main` branch versions of:

- `Axi0mPr1me_MASTER_SPECIFICATION.md` (Version 2.0.0 DRAFT);
- `specification-history/02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md`;
- `specification-history/04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md`;
- `archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md`;
- repository README and specification-history index.

The Version 2 master was read as a complete document in sectioned retrieval, including its inherited v1.0.1 body, appended v2.0.0 DRAFT successor amendments, appendices and source/evidence register. Findings below distinguish:

- **CONFIRMED TEXTUAL ISSUE** — directly visible in the current specification text;
- **SPECIFICATION GAP** — the document requires a control but does not yet define enough detail to implement or test it unambiguously;
- **DESIGN RISK** — a plausible failure mode requiring a threat analysis or test;
- **OPEN DECISION** — requires owner, policy authority, domain expert or other accountable decision;
- **EXTERNAL VALIDATION REQUIRED** — requires independent review or evidence beyond this document review.

**No software was executed as part of this document review.** No runtime, repository test suite, signature, cryptographic receipt, ARC lifecycle, database, classifier, production matrix or engine binding was independently tested in this review. Accordingly, no software test is reported as PASS. The findings concern specification text and the adequacy of the requirements as written.

## 3. Overall assessment

Version 2 is materially more explicit than the predecessor about claim-level outcomes, empty claim sets, held claims, ARC closure, skip rules, domain classification, ontology artefacts, activation matrices, deterministic inputs and qualification boundaries.

The strongest improvements are:

1. It separates claim-level decisions from run-level slot outcomes.
2. It rejects empty claim sets before a normal ARC run.
3. It prevents a held claim from being treated as successfully assessed or promoted.
4. It distinguishes a validly sealed FAILED/PARTIAL run from an UNSEALED lifecycle.
5. It prevents a domain matrix from suppressing mandatory or triggered conditional positions.
6. It fixes the domain-classification checkpoint after PACK and before ORDER.
7. It distinguishes the catalogue, ontology registry and activation matrix.
8. It explicitly states that the 3,072 production matrix decisions are not present.
9. It requires pinned execution inputs and separates specification publication from implementation qualification.

However, Version 2 is **not yet ready for ratification or implementation qualification**. The most important immediate defect is a confirmed conflict in normative-language rules between the inherited body and the v2 amendment. Several other rules remain insufficiently operationalized: closed status enums and their aggregation, classifier confidence/ambiguity policy, source/reviewer independence, receipt trust, exact causal/evidence semantics, deterministic replay under concurrency and time, and the complete threat model.

The current status remains: **DRAFT — NOT RATIFIED — NOT IMPLEMENTATION-QUALIFIED.** This assessment is a dated review snapshot; later controlled revisions may resolve individual findings without changing the historical record of what was found.

## 4. Consolidated findings

### F05-01 — Conflicting normative keyword sets

**Severity:** HIGH  
**Category:** Normative consistency / specification governance  
**Status at original review:** CONFIRMED TEXTUAL ISSUE  
**Current disposition (2026-12-21):** RESOLVED IN THE CURRENT DRAFT REVISION; see §11.1. The finding remains in this document as historical evidence.
**Locations:** Document control, “Normative language”; Appendix E; §V2.1.

The inherited master says only five normative words are used: MUST, MUST NOT, SHOULD, SHOULD NOT and MAY. The inherited Appendix E records the same five-word rule as a predecessor decision. The v2 amendment §V2.1 then declares eight normative terms by adding REQUIRED, SHALL and SHALL NOT.

The v2 amendment has precedence over inherited clauses where it explicitly conflicts, but the specification simultaneously presents the five-word rule as an unqualified document-control statement. A reader must infer which language applies and whether REQUIRED/SHALL are semantically identical to MUST. This is avoidable ambiguity in a normative contract.

**Required resolution:**
1. Choose one normative vocabulary for the entire v2 document.
2. Prefer one canonical set and remove synonyms unless there is a compelling compatibility reason.
3. Define exact interpretation, precedence and exception handling once.
4. Update the document-control statement, §V2.1 and historical Appendix E labels so the predecessor decision is clearly historical and not a current v2 rule.
5. Add a machine-checkable scan that rejects unapproved normative synonyms.

**Acceptance tests:** A text linter scans the entire document and controlled artefacts; each normative term is either in the approved set or explicitly quoted as historical/source text. A reviewer can identify one unambiguous normative vocabulary without relying on precedence inference.

### F05-02 — The v2 delta does not yet freeze every new outcome enum

**Severity:** HIGH  
**Category:** State model / implementability  
**Status:** SPECIFICATION GAP  
**Locations:** §§4.3–4.4, 15.4–15.7, 16.2, V2.3, V2.5 and V2.14.

The v2 delta requires a closed, versioned vocabulary and says it must distinguish successful execution, unsuccessful execution, legitimate skip, hold, blocked, not-executed-after-earlier-failure and unknown. It also says the exact serialized enum names and compatibility mapping must be frozen before implementation qualification. That is a valid requirement, but the specification does not itself provide the complete authoritative enum tables and transition model.

The inherited run-level status vocabulary is COMPLETE, PARTIAL, FAILED and UNSEALED. The delta also discusses BLOCKED and HELD in the context of aggregate outcomes. Without a complete typed model, implementers may treat a claim workflow state, slot outcome, run status, execution mode, verdict and test status as interchangeable.

**Required resolution:**
1. Publish separate closed enumerations for run status, slot outcome, per-claim sub-result, claim verdict, workflow state, evidence/receipt state, controller state and test/evidence status.
2. Define every legal transition, terminal state, prohibited transition and transition actor.
3. Define whether BLOCKED is a slot outcome, a claim state, a pre-open diagnostic result or a run status. Do not leave the same word with several meanings.
4. Define whether HELD is only a per-claim workflow/sub-result and specify its exact representation at every slot.
5. Define the mapping from every claim-level result to each slot outcome and from all slot/claim outcomes to the single run status.
6. Define schema-version migration and unknown-enum handling.

**Acceptance tests:** Exhaustive transition-table tests; invalid transitions rejected; unknown enum values fail closed; mixed claims and mixed slot outcomes produce the one declared deterministic result; serialization round-trips without state loss.

### F05-03 — Aggregation precedence needs a single executable truth table

**Severity:** HIGH  
**Category:** ARC lifecycle / state aggregation  
**Status:** SPECIFICATION GAP  
**Locations:** §§15.4, 15.6, 15.7; V2.3 and V2.5.

The inherited status precedence is UNSEALED, FAILED, PARTIAL, COMPLETE. The v2 text clarifies that one or more held claims yield one PARTIAL condition, that an optional slot failure can coexist with a PARTIAL run, and that a mandatory/triggered-conditional failure is FAILED if the close is valid. The concepts are sensible, but a complete truth table covering combinations of execution failure, integrity failure, held claims, optional failures, aborted slots, terminal UNRESOLVED claims, rejected claims and close verification is not presented as one canonical normative table.

**Required resolution:** Publish a machine-readable aggregation truth table with precedence, inputs, output, explanation and test vector for every reachable combination. Define the point at which each input becomes final and prohibit post-close mutation of the result.

**Acceptance tests:** Exhaustive truth-table evaluation and property-based tests; no outcome combination maps to more than one run status; close-integrity failure always yields UNSEALED; validly sealed mandatory/triggered-conditional failure yields FAILED; held claim yields PARTIAL absent a higher-precedence condition; terminal UNRESOLVED alone does not imply PARTIAL.

### F05-04 — Partial-run claim promotion remains a policy choice

**Severity:** HIGH  
**Category:** Evidence governance / promotion  
**Status:** OPEN DECISION  
**Locations:** §9, §15.4; V2.5.

The v2 text says a held claim cannot be promoted. It then permits consideration of a non-held claim from a PARTIAL run if its own qualifying evidence path is independently verified and the promotion authority explicitly permits claim-isolated promotion. It describes a separate complete ARC run as the safer default.

This leaves a production-critical choice unresolved: is claim-isolated promotion permitted, prohibited, or permitted only under a named policy? “Safer default” is not a fully specified state transition.

**Required resolution:** Select one default. If claim-isolated promotion is allowed, specify the authority, evidence isolation, run linkage, slot completeness, shared-prerequisite checks, close status, replay handling and test cases. If it is prohibited, require a new complete ARC run and remove the discretionary ambiguity.

**Acceptance tests:** A held claim never promotes; a non-held claim from a PARTIAL run follows exactly the approved rule; no shared failed prerequisite can be bypassed; promotion always creates a separate MODE 1 record and a new audit trail.

### F05-05 — Version 2 authority and inherited predecessor text need a complete residual scan

**Severity:** MEDIUM  
**Category:** Governance / revision control  
**Status:** PARTLY RESOLVED; RESIDUAL REVIEW REQUIRED  
**Locations:** Header, predecessor ratification record, §§20–23, Appendix E, V2.0 authority and precedence.

The current header correctly says Version 2 is draft, not ratified and not implementation-qualified. The predecessor ratification record is explicitly labelled historical. Appendix E is also now explicitly labelled inherited Version 1.0.1 historical material, and its build-start decision is labelled historical rather than v2 authority. These corrections are important.

However, the inherited main body still contains language such as “final for this build baseline”, “ready to guide the first implementation milestone”, and “build in this order”. The v2 authority paragraph explains that the complete successor is not authoritative until approved, but an implementer reading isolated sections may mistake inherited implementation sequence text for current v2 authorisation.

**Required resolution:**
1. Add a prominent, concise status banner immediately before the inherited body and before the implementation sequence.
2. Label every inherited ratification/build-start statement as v1.0.1-only.
3. State whether v2 implementation work is permitted for non-production prototypes before ratification, and under what TEST_ONLY restrictions.
4. Clarify whether any v2 schema or design work may begin before ratification.
5. Run a complete authority-language scan over the entire document, not only the known phrases.

**Acceptance tests:** A reader can determine from any implementation-authorising passage whether it is historical v1.0.1 text or a proposed v2 requirement. No unapproved v2 build or production authority can be inferred from inherited wording.

### F05-06 — Classifier confidence and ambiguity lack a decision policy

**Severity:** HIGH  
**Category:** Ontology / classification / determinism  
**Status:** SPECIFICATION GAP  
**Locations:** §§6.2–6.3; V2.7, V2.8 and V2.10.

The classifier must emit confidence/ambiguity data and must hold unresolved claims. The specification does not define how confidence is calculated, calibrated, compared, or used; what threshold applies; whether the classifier is rule-based, statistical or hybrid; how ties are handled; or how confidence values are interpreted across classifier versions.

A confidence score is not automatically a probability that the classification is correct. If a confidence score is not calibrated or governed, it can create false precision.

**Required resolution:**
1. Define the allowed classifier classes and permitted nondeterministic components.
2. Define whether confidence is mandatory, optional or prohibited for some classifier types.
3. If emitted, define its semantics, scale, calibration method, version and threshold policy.
4. Define deterministic tie-breaking or mandatory hold on ties.
5. Define out-of-distribution detection and unknown-domain behaviour.
6. Separate classification confidence from evidential confidence and claim truth.
7. Define when human adjudication is permitted, by whom, with what evidence, and how a new ARC run is created.

**Acceptance tests:** Calibrated held-out evaluation where probabilities are claimed; deterministic tie and ambiguity tests; out-of-catalogue cases; adversarial paraphrase and keyword-spoofing tests; no low-confidence result silently becomes an approved domain.

### F05-07 — The 15-family / 128-domain baseline is not a completed ontology

**Severity:** HIGH  
**Category:** Ontology / data governance  
**Status:** SPECIFICATION GAP; ALREADY RECOGNISED IN DOCUMENT 4  
**Locations:** §6; V2.8 and V2.10; Document 4 §§2–9.

The specification correctly distinguishes the catalogue, ontology registry and activation matrix. The 15-family counts reconcile arithmetically to 128, and the stable IDs are specified. Neither arithmetic nor the existence of 128 labels establishes comprehensive knowledge coverage, non-overlapping concepts, useful boundaries or reliable classification.

Document 4 already identifies candidate overlaps and coverage areas. These remain hypotheses until checked against authoritative, scope-appropriate taxonomies and domain experts.

**Required resolution:**
1. Retain the 15/128 IDs as a compatibility baseline until an approved audit justifies change.
2. Complete all 128 domain definitions and all 15 family definitions.
3. Create a crosswalk to multiple authoritative reference classifications, selected by subject area and use case.
4. Record source edition, jurisdiction, scope, licence, hierarchy, mapping rationale and known limitations.
5. Distinguish a discipline, profession, activity, sector, method, evidence type, legal instrument and task type.
6. Define polyhierarchy and related-domain links without violating the one-primary-family rule.
7. Require expert review for high-impact specialist domains.
8. Publish a controlled coverage-gap register, including out-of-scope categories.

**Potential reference sources include:** UNESCO fields-of-education classifications; OECD Frascati Manual/FORD research-field classifications; ACM Computing Classification System; WHO ICD-11 and ICF for their health-specific scope; W3C SKOS for knowledge-organisation modelling; and other recognised sectoral taxonomies. None should be treated as a universal ontology for PRIME.

**Acceptance tests:** Stable-ID and hierarchy checks; crosswalk coverage and disposition; domain-by-domain positive, negative, boundary and ambiguous vectors; held-out classification evaluation; documented expert approval; no claim of exhaustive coverage without a defensible scope definition.

### F05-08 — The production 3,072-cell activation matrix remains a hard blocker

**Severity:** CRITICAL for production dispatch  
**Category:** Runtime policy / controlled artefacts  
**Status:** NOT_AVAILABLE BY SPECIFICATION  
**Locations:** §6.4; §§20–22; V2.8–V2.10; Appendix B.

The specification explicitly states that the 128 × 24 production decisions are not present and must not be invented. This is correct. The matrix is not a documentation detail: it determines domain-dependent applicability for steps 11–34.

**Required resolution:**
1. Do not populate production cells by AI guesswork or by copying family-level assumptions.
2. Define the approval owner and domain-expert review process for each cell.
3. Define FIRE/SKIP semantics, trigger evaluation, field/claim scope, preconditions, failure consequence and skip-reason evidence.
4. Bind every cell to the exact ontology, criticality, engine contract and policy versions.
5. Define matrix change impact, revocation, effective date and rollback/supersession.
6. Keep synthetic fixtures physically and logically separate from production artefacts.

**Acceptance tests:** Exactly 3,072 unique domain/position decisions for the exact 128-domain version; schema and semantic validation; signed approval; no missing/duplicate cells; mandatory/triggered conditional precedence; invalid/stale/revoked matrix blocks production dispatch.

### F05-09 — Matrix and criticality interaction needs exhaustive semantics

**Severity:** HIGH  
**Category:** Dispatch / policy precedence  
**Status:** SPECIFICATION GAP  
**Locations:** §4.2; §6.4; V2.6 and V2.9.

The specification says the criticality table and activation matrix are separate and neither may override the other. It also states that mandatory positions must FIRE and a conditional position can SKIP only if its trigger is demonstrably false. The exact decision algorithm for every combination of criticality, matrix value, trigger value, task request, missing artefact and domain hold is not presented as one exhaustive table.

**Required resolution:** Define one decision function with explicit inputs and a truth table. In particular, specify what happens when a matrix says SKIP but a conditional trigger is true; when the matrix says FIRE but a conditional trigger is false; when a position is OPTIONAL but the matrix says FIRE; and when a domain is unresolved but a universal run-level control must still fire.

**Acceptance tests:** Exhaustive combination tests; no policy combination can suppress a mandatory position or triggered conditional position; all SKIPs have valid registry reasons and reproducible trigger evidence.

### F05-10 — Single-domain assignment may over-constrain genuinely interdisciplinary claims

**Severity:** MEDIUM  
**Category:** Ontology / claim model  
**Status:** OPEN DESIGN QUESTION  
**Locations:** §6.2; V2.7–V2.8.

A claim is assigned exactly one primary domain/family or held. This prevents arbitrary multi-label assignment, but a single proposition may genuinely require multiple disciplines for correct processing. Splitting a compound claim is not always equivalent to assigning multiple relevant domains: the cross-disciplinary relation may itself be part of the proposition.

**Required resolution:** Preserve the one-primary-domain invariant if required for dispatch, but define related-domain annotations or a governed multi-domain processing plan that does not create multiple primary domains. Specify how the system handles claims that cannot be safely split without semantic loss.

**Acceptance tests:** Interdisciplinary examples; split-preservation tests; cross-domain references; no duplicate claim identity; no hidden domain-specific processing outside the signed matrix.

### F05-11 — Exact-claim evidence matching and source independence need operational definitions

**Severity:** CRITICAL for VERIFIED1  
**Category:** Evidence integrity / epistemic assurance  
**Status:** SPECIFICATION GAP  
**Locations:** §§8–9 and 13; V2.13–V2.14.

The specification correctly requires evidence to support or refute the exact claim, requires reviewer/source independence, and prohibits promotion when evidence or trust is missing. It does not yet fully define how claim semantics are compared: scope, subject identity, relation, object, time interval, location, modality, quantifier, negation, population, conditions, uncertainty and provenance. It also does not define how source independence is measured where several sources repeat the same upstream report or share ownership, funding, data, instruments or incentives.

**Required resolution:**
1. Define a claim representation and semantic comparison protocol.
2. Define support, refutation, partial support, contradiction and non-responsive evidence.
3. Define source lineage and common-origin detection.
4. Define reviewer independence, conflicts of interest, organisational relationships and source-group rules.
5. Define evidence freshness, jurisdiction, scope, method limitations and admissibility.
6. Require a reasoned decision for every evidence-to-claim match.
7. Do not use an LLM similarity score alone as proof of semantic entailment.

**Acceptance tests:** Exact-match, near-match, wrong-subject, wrong-time, wrong-location, wrong-population, negation, quantifier, paraphrase, stale evidence, copied-source and correlated-source tests. The existing Camera-2/Box-7 fixture should remain NOT_ENOUGH for unsupported location/fall claims.

### F05-12 — Receipt and signature architecture needs a complete trust profile

**Severity:** CRITICAL for VERIFIED1 and controlled artefacts  
**Category:** Cryptographic security / governance  
**Status:** SPECIFICATION GAP  
**Locations:** §§1.2, 9.2, 12.5, 13, 14, 20–22 and §23.

The specification distinguishes hashes from signatures, identifies Ed25519 as a baseline and requires a trust anchor outside the database. It also requires issuer, key ID, scope, issue/expiry, revocation and receipt binding. Those are good foundations, but a deployable trust profile needs more exact rules.

**Required resolution:**
1. Define canonical signed payload serialization and domain separation.
2. Define exactly which fields are signed and how detached signatures are encoded.
3. Define trust-root creation, custody, backup, rotation, compromise, revocation and recovery.
4. Define key validity at signing time and verification time.
5. Define trusted timestamp requirements and clock rollback/uncertainty behaviour.
6. Define signature algorithm identifiers, key sizes/encodings and algorithm migration.
7. Define whether signing keys are human-held, hardware-backed, service-managed or delegated.
8. Define independent verification implementation and key-registry audit.
9. Define historical verification after key expiry or revocation.
10. Define how to prevent receipt substitution, replay, cross-run reuse and claim-hash confusion.

**Acceptance tests:** Wrong-key, wrong-scope, expired, revoked, compromised, malformed, reserialized, replayed, substituted-claim, substituted-evidence, clock rollback, key rotation and trust-root compromise scenarios.

### F05-13 — Deterministic replay needs stronger treatment of time, concurrency and external state

**Severity:** HIGH  
**Category:** Determinism / distributed systems  
**Status:** SPECIFICATION GAP  
**Locations:** §§11.1, 12.6, 15, 16; V2.11.

The specification lists many pinned inputs and acknowledges that wall-clock time, random IDs, mutable sources and changing ledger state are inputs. However, it needs an executable rule for the capture and ordering of those inputs, especially when two requests race, a process crashes after reserving a sequence, a retry occurs after a partial commit, or an external evidence source changes.

**Required resolution:**
1. Define the linearization point for sequence allocation and append.
2. Define transaction boundaries and idempotency-key scope.
3. Define sequence reservation recovery and gaps.
4. Define clock source, monotonic versus wall clock, timestamp authority, precision and timezone.
5. Define the snapshot boundary for ledger and registry versions.
6. Define external-source capture, content negotiation, redirects, retrieval time, response bytes and authentication.
7. Define replay equivalence: byte-identical output, semantically identical decision, or both.
8. Define deterministic handling of nondeterministic model outputs.

**Acceptance tests:** Concurrent writers, retry after timeout, crash at every persistence boundary, clock skew/rollback, stale registry, changed external evidence, repeated idempotency key, same key/different bytes and replay on a second supported platform.

### F05-14 — ARC close requirements need storage-specific atomicity and recovery contracts

**Severity:** HIGH  
**Category:** Persistence / lifecycle integrity  
**Status:** SPECIFICATION GAP  
**Locations:** §§12.6, 15.5, 15.8; V2.12.

The persist/read-back/independently-verify close sequence is a major improvement. The specification still needs to define the storage guarantees that make this sequence meaningful. “Atomic storage procedure” and “independent read-back” are not enough unless the authority of the store, durability boundary, transaction model, write ordering and recovery behaviour are defined for each supported backend.

**Required resolution:**
1. Define database transaction and durability requirements.
2. Define write-ahead log/checkpoint/fsync requirements where applicable.
3. Define crash-consistency and partial-write recovery.
4. Define what constitutes an independent verifier and whether it uses a separate code path/process/store.
5. Define how external checkpoints are acknowledged and reconciled.
6. Define fork detection and rollback/restore detection.
7. Define whether a close can be sealed when an external anchor is unavailable, and under what explicit policy.
8. Define backup/restore tests and the exact evidence retained.

**Acceptance tests:** Power loss, torn writes, process termination, disk-full, filesystem error, corrupted database pages, stale backup restore, checkpoint rollback, duplicate close, missing event, altered event and verifier disagreement.

### F05-15 — The ten-field record is precise in count but not yet a complete interchange schema

**Severity:** HIGH  
**Category:** Data model / interoperability  
**Status:** SPECIFICATION GAP  
**Locations:** §2, §§2.1–2.6 and V2.2.

The ten-field model and field semantics are clearly stated. External metadata is deliberately separated from the ten fields. However, implementers still need an exact machine-readable schema for each field, sentinels, canonical identifiers, Unicode, decimal/rational representation, error handling and external metadata envelope. The meaning of LOCATION is particularly broad, while SOURCE/TARGET identity resolution depends on registries and provenance.

**Required resolution:**
1. Publish JSON Schema or an equivalent normative schema plus canonical serialization test vectors.
2. Define identifier namespaces and resolution rules.
3. Define whether LOCATION means claim location, source location, event location or the location where the proposition applies; if multiple meanings exist, represent them in separate metadata.
4. Define metadata envelope schemas and exact linkage to record SEQUENCE/content hash.
5. Define maximum sizes, encoding limits, invalid Unicode handling and canonical decimal/rational grammar.
6. Define schema evolution and unknown-field handling without weakening the exactly-ten-field contract.
7. Define typed sentinels as values that cannot collide with user data.

**Acceptance tests:** Duplicate keys, reordered fields, Unicode normalization, invalid encodings, numeric overflow, negative/zero values, decimal/rational equivalence, sentinel collision, missing registry, unknown ID and schema migration.

### F05-16 — Time, location, units and measurement traceability need explicit standards alignment

**Severity:** MEDIUM  
**Category:** Data semantics / measurement  
**Status:** SPECIFICATION GAP  
**Locations:** §§2.2–2.3, 6–7 and 9.

The specification requires unit, precision, uncertainty, method, instrument and calibration metadata where applicable. It does not identify the authoritative unit vocabulary, quantity-kind model, time representation, coordinate reference system, geospatial precision, interval semantics or calibration traceability rules.

**Required resolution:** Identify applicable metrology and geospatial/time standards for the product's intended scope. Define typed quantity values, dimensions, conversions, uncertainty propagation, time zones, temporal intervals, coordinate reference systems and calibration evidence. Preserve source measurements and conversions separately.

**Acceptance tests:** Dimensional-analysis errors; incompatible units; conversion rounding; uncertainty propagation; time-zone ambiguity; daylight-saving transitions; coordinate reference mismatch; invalid calibration and stale instrument certification.

### F05-17 — CAUSE must not collapse causation, dependency and chronology

**Severity:** HIGH  
**Category:** Causal reasoning / epistemic safety  
**Status:** SPECIFICATION GAP  
**Locations:** §2.2 CAUSE; §§7–9; §13.4.

The specification correctly defines CAUSE as an asserted causal predecessor and separates it from generic provenance/dependency links. It should go further: an earlier sequence number proves only ledger ordering, not causal direction. A causal link needs an explicit causal model or evidence basis, and co-occurrence or temporal precedence alone must not be promoted as causation.

**Required resolution:**
1. Define causal-link types and evidence requirements.
2. Distinguish asserted cause, observed mechanism, statistical association, counterfactual inference and proven causal relation.
3. Define temporal constraints and cycles across linked records.
4. Define confounder, intervention and alternative-explanation handling where relevant.
5. Ensure the CAUSE field is only populated under an approved causal assertion policy; generic dependencies remain external links.

**Acceptance tests:** Reverse chronology, common-cause, confounding, correlation-only, intervention, multiple candidate causes, missing causal evidence and causal-cycle cases.

### F05-18 — Security section needs an explicit threat model and AI-specific attack coverage

**Severity:** CRITICAL for deployment  
**Category:** Security / adversarial assurance  
**Status:** SPECIFICATION GAP  
**Locations:** §14; §§12–13; §§17–18; V2.13–V2.14.

The document identifies important trust controls, but a complete security model should begin with assets, adversaries, trust boundaries, attack surfaces, security objectives and abuse cases. AI-specific threats are not exhausted by signature validation and generic security hardening.

**Required resolution:** Add a threat model covering at least:
- malicious or malformed input and parser exploitation;
- prompt injection and instruction/data confusion;
- poisoned, manipulated or fabricated evidence;
- retrieval and source substitution;
- model/tool/plugin compromise and excessive agency;
- credential theft, key compromise and privilege escalation;
- supply-chain dependency and build provenance;
- malicious registry/matrix updates;
- replay, rollback, equivocation and ledger forks;
- denial of service and resource exhaustion;
- privacy leakage and sensitive-data inference;
- unsafe external actions and authorization bypass;
- insider threat, reviewer collusion and authority impersonation;
- backup theft, restore attacks and audit-log deletion.

Map each threat to prevention, detection, response, recovery, owner, residual risk and reproducible test. Use recognised threat taxonomies as references, not as a substitute for a PRIME-specific threat model.

**Acceptance tests:** Threat-to-control traceability; attack simulation; red-team findings; remediation retest; residual-risk acceptance; no claim of security qualification from a document checklist alone.

### F05-19 — Test requirements are broad but need a measurable coverage and oracle strategy

**Severity:** HIGH  
**Category:** Verification / validation  
**Status:** SPECIFICATION GAP  
**Locations:** §§18–20; V2.10, V2.13 and V2.14.

The specification calls for positive, negative, ambiguous, boundary, stale-version and invalid-signature tests, as well as all 3,072 matrix cells. It does not fully define the test-oracle authority, acceptance thresholds, sampling rules for combinations, independent test-data ownership, mutation testing, fuzzing/property-based strategy, or what evidence proves a semantic test is correct.

A large test count does not establish coverage or correctness. A classifier test corpus can be circular if the same person or model writes the taxonomy, classifier and expected labels.

**Required resolution:**
1. Build a requirement-to-test traceability matrix.
2. Define test levels: unit, component, integration, system, acceptance, security, resilience, usability and independent qualification.
3. Define test oracle source and reviewer independence.
4. Predeclare metrics and thresholds before held-out evaluation.
5. Separate training/tuning data from qualification data.
6. Include property-based, metamorphic, fuzz, mutation and adversarial tests where suitable.
7. Require reproducible raw output, environment, commit, artefact digests and exact commands.
8. Define test waiver/exception governance and prohibit silent skips.

**Acceptance tests:** Every normative requirement has a test or an explicit rationale for non-testability; every critical risk has a test; thresholds predate evaluation; held-out data remains controlled; all failures and skipped tests remain visible.

### F05-20 — Requirements traceability and change impact need one authoritative graph

**Severity:** MEDIUM  
**Category:** Lifecycle engineering / change control  
**Status:** SPECIFICATION GAP  
**Locations:** §§17–20, V2.10 and Appendix B.

The document asks for traceability from requirement to ontology entry, matrix cell, engine contract, test vector and evidence. It does not yet prescribe the complete graph model or how a change invalidates downstream approvals and qualification.

**Required resolution:** Define stable IDs for requirements, risks, artefacts, engines, domains, matrix cells, tests, defects, approvals and releases. Define graph edges, version binding, impact traversal, orphan detection and approval invalidation.

**Acceptance tests:** Every production behaviour traces to approved requirement/policy/test evidence; every changed artefact identifies affected claims, cells, tests and releases; orphaned or stale references block qualification.

### F05-21 — Learning, memory and forgetting need stronger governance

**Severity:** MEDIUM  
**Category:** Learning / data governance / privacy  
**Status:** SPECIFICATION GAP  
**Locations:** §11.2 and §§12–14.

The specification describes learning as versioned append-only correction and allows retrieval restrictions under retention policy. That is a useful starting point but does not define whether learning is symbolic, statistical, model-based or human-authored; what data can influence future outputs; how errors propagate; how data is deleted or retained lawfully; or how model updates are validated.

**Required resolution:** Define learning mechanisms separately, with provenance, dataset/model versions, access controls, privacy basis, retention/deletion, correction, rollback, contamination controls and independent evaluation. Distinguish a knowledge-store update from a model-weight update and from a user preference.

**Acceptance tests:** Poisoning, correction propagation, deletion/retention exception, model rollback, stale memory, source revocation and reproducibility of prior decisions.

### F05-22 — Capability claims need task-specific operational thresholds

**Severity:** HIGH  
**Category:** Capability evaluation / product claims  
**Status:** SPECIFICATION GAP  
**Locations:** §§11, 18–20; V2.13.

The specification correctly rejects claims of general intelligence or consciousness based on architecture or component names. It still needs a capability taxonomy with operational tasks, datasets, baselines, thresholds, failure costs, adversarial cases and confidence intervals. A system may perform well on one benchmark and fail badly on a different distribution.

**Required resolution:** For each capability claim, specify the task, population/domain, data provenance, benchmark version, baseline, metric, threshold, uncertainty, adversarial suite, independent replication and prohibited extrapolations. Keep perception, reasoning, memory, learning, planning, self-checking and causal inference separate.

**Acceptance tests:** Held-out and out-of-distribution evaluation; baseline comparison; independent replication; calibration; failure analysis; no generalisation beyond measured scope.

### F05-23 — Legal, regulatory and sector-specific obligations require a jurisdiction map

**Severity:** MEDIUM  
**Category:** Governance / compliance  
**Status:** OPEN DECISION  
**Locations:** §§0, 13–14, 19–22.

The document covers security, evidence, migration and responsible operation but does not define target jurisdictions, deployment sectors, data classes, legal roles or applicable obligations. A general specification cannot assume that one standard or one jurisdiction covers every deployment.

**Required resolution:** Define intended users, markets, sectors, data sensitivity and deployment contexts. Build a compliance applicability register covering privacy, cybersecurity, records retention, consumer protection, product safety, sector-specific evidence and AI governance obligations. Identify which requirements are mandatory law, contractual obligations, voluntary standards or internal policy.

**Acceptance tests:** Jurisdiction-specific compliance review; data-flow and retention mapping; documented applicability decisions; accountable legal/policy approval.

### F05-24 — External standards and reference citations need a controlled evidence register

**Severity:** MEDIUM  
**Category:** Research quality / traceability  
**Status:** SPECIFICATION GAP  
**Locations:** §6, §§13–14, §§18–20, Appendix F.

The source register identifies consulted project inputs but does not provide a full external standards crosswalk. The ontology audit itself requires reference taxonomies, and the security, testing, lifecycle and AI-risk requirements should be compared against authoritative current sources.

**Required resolution:** Create a standards/reference register with title, publisher, identifier, edition, publication date, status, scope, jurisdiction, licence/access, exact clauses used, relevance, mapping rationale, gaps and last-checked date. Distinguish normative standards, voluntary frameworks, guidance, research papers and threat catalogues. Do not imply compliance merely because a standard is cited.

### F05-25 — SQLite, platform and cryptographic choices need profile-specific qualification

**Severity:** MEDIUM  
**Category:** Implementation architecture / portability  
**Status:** SPECIFICATION GAP  
**Locations:** §§12.6, 14, 22–23.

Python 3.11+ and local-first SQLite are reasonable starting choices, and the specification correctly says platform durability and locking must be demonstrated. The support profile is not yet defined. SQLite guarantees depend on filesystem, journal mode, synchronization settings, process model, backup method and platform behaviour. Ed25519 is a signature algorithm, not a complete key-management system.

**Required resolution:** Define supported operating systems, filesystem assumptions, database configuration, locking, durability, backup/restore, package supply chain, cryptographic library/provider, key custody and operational monitoring. Keep prototype support separate from production support.

**Acceptance tests:** Each supported platform receives concurrency, crash, restore, corruption and signature tests using the actual configuration.

### F05-26 — Migration completion needs a source-of-truth and completeness boundary

**Severity:** MEDIUM  
**Category:** Migration / repository governance  
**Status:** SPECIFICATION GAP  
**Locations:** §19 and B-08 in §22.

The migration section correctly requires declared roots, exclusions, hashes, conflict disposition and a second enumeration. The unresolved issue is the authoritative scope: local working copies, Git refs, untracked files, LFS objects, releases, Actions artefacts, archives, phone exports, cloud libraries and external project directories may overlap.

**Required resolution:** Obtain owner-approved roots and exclusions, define source precedence and custody, record access failures, preserve unresolved conflicts and establish an independently repeatable inventory. Do not claim “all source material” was reconciled until the scope is explicit and complete.

**Acceptance tests:** Independent rescan; no unexplained missing items; hash-verified copies; duplicate groups reconciled; excluded roots listed with reasons; all conflicts retained.

## 5. Earlier Document 2 commentary — consolidated record

The following items preserve the earlier evaluation commentary in a durable form:

1. **Outcome layers:** claim-level results and run-level status must be separate, with deterministic aggregation.
2. **Empty claims:** reject before ARC_OPEN; no empty normal run can appear complete.
3. **Held claims:** a held claim makes a validly sealed run PARTIAL; it cannot receive VERIFIED1; adjudication requires an authorised event and a new qualifying run.
4. **ARC close:** persist, read back and independently verify the close before sealing; failed or unknown verification means UNSEALED.
5. **Skip eligibility:** only OPTIONAL or demonstrably false CONDITIONAL work may be skipped; unknown triggers fail closed; mandatory work cannot be suppressed.
6. **Domain checkpoint:** assignment is a controller event after PACK and before ORDER, not an engine or firing position.
7. **Domain completeness:** 15 families and 128 IDs reconcile arithmetically but are not proof of exhaustive coverage or sound boundaries.
8. **Production matrix:** 128 × 24 = 3,072 decisions are required; production values are absent and block production domain-dependent dispatch.
9. **Artefact separation:** catalogue, ontology registry, activation matrix, criticality table, engine manifest, trust registry and evidence receipts are separate controlled artefacts.
10. **Test coverage:** all domains and all matrix cells require semantic tests; family summaries and row-presence checks are insufficient.
11. **Determinism:** pin all behaviour-affecting inputs, policy versions, runtime and time sources; define replay equivalence and concurrency.
12. **Capability qualification:** architecture and names do not prove reasoning, learning, planning, memory or intelligence.
13. **Normative keywords:** inherited five-keyword rule conflicts with v2.1's eight-keyword rule; resolve before ratification.
14. **Authority language:** distinguish historical v1.0.1 build approval from v2 draft status everywhere.
15. **Inheritance and precedence:** the v2 master is inherited v1.0.1 text plus a successor delta; all conflicts must be explicit and traceable.
16. **Criticality:** the 39-position criticality table must remain separate from the 3,072-cell matrix and must not be overridden by it.
17. **Security/trust:** signatures, source independence, key lifecycle, revocation and receipt replay require operational policies and adversarial tests.
18. **Evidence semantics:** exact-claim support, provenance, causality and observation must not be conflated.
19. **68-to-39 mapping:** implementation classes must map to canonical engine identities; static mapping does not prove runtime dispatch.
20. **Source quality:** source images, manifests, synthetic fixtures and earlier test reports are design evidence only unless the exact live implementation and environment are independently tested.

## 6. Recommended order of work

The following order is recommended to reduce rework. It is not an implementation authorisation.

| Priority | Work item | Why it comes first | Exit evidence |
|---|---|---|---|
| P0 | Resolve normative vocabulary and authority/precedence wording | Prevents conflicting interpretation of every later requirement | Approved single normative-language rule and clean whole-document scan |
| P0 | Freeze state/enum schemas and aggregation truth table | ARC, claims, logs and tests depend on this | Machine-readable schemas, transition table and exhaustive vectors |
| P0 | Define evidence, source independence and cryptographic trust profile | VERIFIED1 depends on these controls | Signed policy, key lifecycle, evidence-method registry and adversarial tests |
| P0 | Define storage/durability and ARC close/recovery contract | A sealed result is only as trustworthy as persistence and verification | Backend-specific contract and crash/concurrency/restore evidence |
| P1 | Complete ontology definitions and external taxonomy crosswalk | Domain dispatch cannot be responsibly populated without clear boundaries | 15 family definitions, 128 domain entries, crosswalk and held-out tests |
| P1 | Author and approve the 3,072-cell matrix and criticality artefact | Production domain dispatch is blocked until these exist | Signed artefacts, semantic tests and version binding |
| P1 | Complete threat model and AI red-team programme | Security assurance must be designed before production integration | Threat/control register, attack tests, remediation and residual-risk record |
| P1 | Build requirements-to-test traceability and independent qualification plan | Prevents untestable requirements and circular test evidence | Traceability graph, test oracles, thresholds and independent test plan |
| P2 | Complete measurement/time/location and causal semantics | Prevents silent semantic drift in record interpretation | Typed vocabularies, standards mapping and test vectors |
| P2 | Define learning, retention, privacy and deployment profiles | Required before operational use and capability claims | Data governance, platform qualification and capability protocols |

## 7. Standards and authoritative reference starting set

The sources below are a research starting set for the external reviewers. They are not a declaration that Axi0mPr1me complies with any of them. Reviewers must verify current editions, status, scope and exact clauses before making a normative mapping.

### AI risk, governance and evaluation

1. **NIST AI Risk Management Framework 1.0 (NIST AI 100-1, 2023).** Voluntary, cross-sector AI risk framework. [Official NIST publication](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10).
2. **NIST Generative AI Profile (NIST AI 600-1, 2024).** Companion profile for generative-AI risks. [Official NIST publication](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence).
3. **NIST SI Risk Management Framework 2.0 Initial Public Draft (9 December 2026).** A current draft successor to AI RMF 1.0; it is open for public comment until 8 February 2027 and is not a final standard. Reviewers should examine it as a current consultation, not treat it as binding. [NIST announcement](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks) · [Draft PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf).
4. **ISO/IEC 42001:2023.** AI management-system requirements. [ISO catalogue entry](https://www.iso.org/standard/42001).
5. **ISO/IEC 23894:2023.** AI risk-management guidance. [ISO catalogue entry](https://www.iso.org/standard/77304.html).
6. **IEEE 7000-2021.** Process model for addressing ethical concerns during system design. [IEEE Standards Association](https://standards.ieee.org/ieee/7000/6781/).

### Systems and software engineering, testing and quality

7. **ISO/IEC/IEEE 15288:2023.** System life-cycle processes. [ISO catalogue entry](https://www.iso.org/standard/81702.html).
8. **ISO/IEC/IEEE 29119-1:2022.** General concepts for software testing. [ISO catalogue entry](https://www.iso.org/standard/81291.html).
9. **ISO/IEC 25010:2023.** Software and ICT product quality model. [ISO catalogue entry](https://www.iso.org/standard/78176.html).
10. **NIST SP 800-218 SSDF 1.1.** Secure software development practices. [NIST publication](https://csrc.nist.gov/Pubs/sp/800/218/Final).
11. **NIST Cybersecurity Framework 2.0 (2024).** Cybersecurity risk outcomes and governance. [NIST publication](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20).

### Adversarial AI and security testing

12. **NIST AI 100-2e2025.** Adversarial machine-learning taxonomy and terminology. [NIST publication](https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0).
13. **MITRE ATLAS.** Living knowledge base of adversary tactics and techniques for AI systems, grounded in observed attacks and red-team demonstrations. [MITRE ATLAS](https://atlas.mitre.org/).
14. **OWASP GenAI Red Teaming Manual v1.0 (20 October 2026).** Practical eight-phase red-team methodology for generative-AI systems, applications, multimodal interfaces and agents. [OWASP resource](https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/).
15. **OWASP GenAI Red Teaming Guide (22 January 2025).** Model, implementation, infrastructure and runtime evaluation. [OWASP resource](https://genai.owasp.org/resource/genai-red-teaming-guide/).

### Ontology, classification, metadata and provenance

16. **W3C SKOS Reference.** A data model for sharing and linking knowledge-organisation systems, taxonomies and classification schemes. [W3C Recommendation](https://www.w3.org/TR/skos-reference/).
17. **W3C PROV-O.** A provenance ontology for representing and exchanging provenance information. [W3C Recommendation](https://www.w3.org/TR/prov-o/).
18. **ISO/IEC 11179-1:2023.** Metadata registry framework. [ISO catalogue entry](https://www.iso.org/standard/78914.html).
19. **OECD Frascati Manual 2015 / FORD.** Research-field classification and R&D definitions; useful for one slice of the domain crosswalk, not a universal taxonomy. [OECD publication](https://www.oecd.org/en/publications/frascati-manual-2015_9789264239012-en.html) · [UN Statistics classification record](https://unstats.un.org/unsd/classifications/Family/Detail/1039).
20. **WHO ICD-11.** Health classification with governed terminology and coding resources; relevant only to the health scope. [WHO ICD-11](https://icd.who.int/en/).

Reviewers should add other primary sources where relevant, including UNESCO education classifications, ACM computing taxonomy, recognised metrology standards, geospatial/time standards, cryptographic standards, privacy frameworks and jurisdiction-specific legislation. They must verify each source rather than cite it by name alone.

## 8. Decisions still required

The following cannot be settled by this document review alone:

- Which normative keyword set the owner adopts.
- Whether a claim isolated from a PARTIAL run may be promoted.
- Which external taxonomies are appropriate for each domain family.
- Which domain experts approve the ontology and 3,072 matrix.
- Who holds signing authority and how trust roots are governed.
- What jurisdictions and deployment sectors are in scope.
- Which operating systems and storage profiles are supported.
- What measurable acceptance thresholds define each capability.
- Which security risks are acceptable after independent red-team testing.

## 9. Conclusion

At the time this review was prepared, Version 2 contained the normative-text conflict recorded in F05-01 and multiple material specification gaps. The current draft revision records a proposed resolution to F05-01; reviewers must verify that resolution in the exact reviewed commit. The production ontology, production activation matrix, trust configuration, runtime implementation and independent qualification remain unproved or unavailable.

The correct next step is independent adversarial review by two reviewers who receive the complete v2 master, the predecessor, the earlier findings and this consolidated review. They must perform their own analysis and research, challenge this document as well as the specification, and return evidence-backed findings. Their agreement is not itself proof; conflicts must be adjudicated and material findings converted into controlled specification changes and tests.

**No external AI review has yet been submitted or completed.** Document 6 provides the review protocol and prompts.

---

## 11. Current disposition ledger — 2026-12-21

This ledger supplements the historical findings above. It does not erase or rewrite what was observed at the original review date.

### 11.1 F05-01 — normative keyword conflict

**Current disposition:** RESOLVED IN CURRENT DRAFT TEXT; NOT YET INDEPENDENTLY VALIDATED.

The current `Axi0mPr1me_MASTER_SPECIFICATION.md` adopts one five-keyword vocabulary throughout: MUST, MUST NOT, SHOULD, SHOULD NOT and MAY. Its V2.1 amendment explicitly rejects REQUIRED, SHALL and SHALL NOT as additional normative keywords and applies the same rule to inherited text and successor amendments. This is a textual correction only. A whole-document automated scan and independent reviewer confirmation remain required before the issue can be considered fully closed for ratification.

### 11.2 Findings that remain open

F05-02 through F05-26 remain findings for independent verification. No status is upgraded merely because this package was edited. In particular, the enum/aggregation model, partial-run promotion policy, classifier ambiguity, ontology completeness, 3,072-cell production matrix, source independence, cryptographic trust profile, replay/concurrency, persistence/recovery, record interchange schema, security threat model, test oracles, traceability, learning/data governance, capability thresholds, jurisdictional applicability, platform qualification and migration completeness remain open unless separately evidenced and formally dispositioned.

## 10. Document sequence

1. Document 1 — Version 1.0.1 predecessor specification (archived).
2. Document 2 — Findings prompting Version 2.
3. Document 3 — Version 2.0.0 DRAFT master specification (current draft).
4. Document 4 — Version 2 domain/family findings.
5. **Document 5 — this comprehensive engineering, specification and assurance review.**
6. Document 6 — external independent AI review brief and prompts.

This document records findings only. It does not ratify Version 2, authorise production execution or certify implementation.


# 7. DOCUMENT 6 — VERSION 2.0.0 DRAFT EXTERNAL INDEPENDENT AI REVIEW BRIEF

**Source file:** `specification-history/06_Axi0mPr1me_V2_EXTERNAL_INDEPENDENT_AI_REVIEW_BRIEF.md`

# Axi0mPr1me — Version 2.0.0 DRAFT External Independent AI Review Brief and Prompts

**Owner-declared authorship and permitted-use notice:** I, Ralph Craythorne, declare that I created and own the original Axi0mPr1me material authored by me, including the Version 2.0.0 DRAFT specification. Third-party materials remain subject to their respective rights and licences. The material is provided only for the requested independent technical review. No permission is granted for AI/ML training, pre-training, fine-tuning, model improvement, unrelated model-evaluation or benchmark datasets, scraping, crawling, indexing, harvesting, text-and-data mining, bulk extraction, dataset/corpus creation, republication, redistribution or unrelated commercial reuse. Check each AI service's current terms and settings before upload; this notice cannot technically control service-side retention or override provider terms or applicable law. Do not upload where prohibited training or reuse cannot be ruled out; declare any uncertainty in the review report.

**Document number:** 06  
**Document type:** External review protocol, evidence instructions and copy-ready prompts  
**Review target:** Axi0mPr1me Master System Specification v2.0.0 DRAFT  
**Review status:** REVIEW REQUEST PREPARED — NOT YET SENT; NO EXTERNAL REVIEW COMPLETED  
**Prepared:** 2026-12-21  
**Related documents:** Documents 1–5 in this repository sequence

---

## 1. Purpose

This document prepares two independent AI reviewers to conduct a rigorous, evidence-backed review of Axi0mPr1me Version 2.0.0 DRAFT.

The goal is not to obtain agreement, praise or a superficial summary. The goal is to discover defects, contradictions, unsafe assumptions, missing requirements, implementation barriers, security weaknesses, untestable claims and taxonomy problems before Version 2 is considered for ratification or implementation qualification.

Both reviewers must independently examine the full Version 2 specification and conduct their own research. Document 5 is a useful list of earlier observations, not an answer key and not a limit on the review. Reviewers must challenge Document 5 where they disagree and must report important issues that it missed.

**The prompts in this document have not been submitted to any external AI. No external review has been completed.**

## 2. Exact review materials

Provide each reviewer with the same source set:

| Sequence | Document | Purpose |
|---|---|---|
| 1 | [Document 1 — Version 1.0.1 predecessor](../archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md) | Last ratified predecessor baseline and inherited requirements |
| 2 | [Document 2 — Findings prompting Version 2](02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md) | Original reasons for the successor |
| 3 | [Document 3 — Version 2.0.0 DRAFT master specification](../Axi0mPr1me_MASTER_SPECIFICATION.md) | Primary review target; complete draft specification |
| 4 | [Document 4 — Version 2 domain/family findings](04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md) | Earlier ontology and coverage findings |
| 5 | [Document 5 — Comprehensive review findings](05_Axi0mPr1me_MASTER_SPECIFICATION_v2_COMPREHENSIVE_REVIEW_FINDINGS.md) | Recoverable earlier commentary and expanded internal review |

**Primary target:** Document 3.  
**Context only:** Documents 1, 2, 4 and 5.  
**Submission-format and self-contained source package:** `Axi0mPr1me_V2_DRAFT_REVIEW_REPORT_TEMPLATE.md` is mandatory for report structure and contains the complete Version 2.0.0 DRAFT specification as Appendix Z, copied from `Axi0mPr1me_MASTER_SPECIFICATION.md`. Provide the same complete file to both reviewers. Appendix Z is supplied source material, not report content; do not reproduce it in the returned report. The embedded copy is identified by its source Git blob SHA. The canonical specification file remains authoritative if a discrepancy is found. The template is not itself a source of system requirements and MUST NOT be treated as normative system content.  
**Rule:** Do not assume that an issue is real merely because Document 5 says so. Verify it in the master and sources. Do not assume that an issue is absent merely because Document 5 does not mention it.

The complete Version 2 specification is also embedded in Appendix Z of the mandatory report-template file. Reviewers must inspect all sections, appendices, inherited text and v2 successor amendments in that complete source. The canonical repository file remains the source of truth; compare the embedded copy with its recorded source blob SHA. If the AI platform cannot reliably process the entire file, the reviewer must say so, identify what was not read, and request or process the missing portions. It must not claim an exhaustive review of material it did not inspect.

## 3. Independence rules

Each reviewer must:

1. Receive the same source files and the same base prompt.
2. Work independently and not see the other reviewer's report before submitting its own.
3. Conduct its own line-by-line analysis of Version 2.
4. Conduct its own research using primary and authoritative sources.
5. Verify every issue against the exact text and section reference.
6. Challenge the earlier findings rather than simply repeat them.
7. Identify additional findings that are absent from Document 5.
8. Distinguish a confirmed defect from a risk, hypothesis, recommendation or unresolved question.
9. Not invent tests, standards, clauses, quotations, source links, publication dates or implementation facts.
10. Not claim that code or runtime tests were executed unless it actually executed them and can provide the exact command, environment, inputs and raw output.
11. Not infer that a specification requirement has been implemented because it is described in the specification.
12. Not infer that a test passes because a test is specified, a test count is reported, or a process exits with code zero.
13. Avoid changing the canonical 10-field record, 39 engines, 39 positions, 128-domain/15-family baseline, two modes, seven gates or ARC architecture merely to make the design more conventional. Challenge these invariants where justified, but provide evidence and migration consequences before proposing a change.
14. Avoid wholesale rewriting as the first response. First provide an auditable defect report. A proposed successor draft may be supplied separately after findings are complete.

## 4. Required research standard

Use the highest-quality sources available. Prefer primary sources and standards bodies over summaries, blogs or vendor marketing.

### 4.1 Source hierarchy

Use sources in this order where relevant:

1. International standards bodies and official standards catalogues: ISO, IEC, IEEE, ITU and other recognised standards organisations.
2. Government technical authorities and laboratories: NIST, CISA, ENISA, national cybersecurity centres, national metrology institutes, data-protection regulators and relevant public authorities.
3. Official standards and technical specifications from W3C, IETF, IANA, Unicode Consortium, OASIS and similar bodies.
4. Official security and adversarial-testing resources: OWASP, MITRE ATT&CK/ATLAS, FIRST, CERT/CC and recognised red-team guidance.
5. Official domain classification authorities: UNESCO, OECD, WHO, ACM, national statistical agencies and specialist scientific bodies.
6. Peer-reviewed research, conference proceedings, technical reports and reputable academic institutions.
7. Practitioner material and community discussions only as supplementary evidence, clearly labelled as such.

Do not use a search-result snippet as the sole support for a material technical claim. Open and inspect the source. Where the source is paywalled, use the official abstract/catalogue and say that the full text was not available. Do not invent clause-level claims from an abstract.

### 4.2 Standards and reference areas to investigate

The following are a starting set, not a closed list. Verify their current edition/status and applicability at the time of review.

**AI governance, risk and assurance**
- NIST AI Risk Management Framework 1.0 (NIST AI 100-1).
- NIST Generative AI Profile (NIST AI 600-1).
- NIST SI Risk Management Framework 2.0 initial public draft, dated 9 December 2026. It is a draft open for public comment until 8 February 2027, not a final standard.
- ISO/IEC 42001:2023 — AI management systems.
- ISO/IEC 23894:2023 — AI risk management.
- IEEE 7000-2021 — ethical concerns during system design.
- Applicable AI laws and regulations in the proposed deployment jurisdictions. Distinguish binding law from voluntary frameworks.

**Systems and software engineering**
- ISO/IEC/IEEE 15288 — system life-cycle processes.
- ISO/IEC/IEEE 29119 series — software testing.
- ISO/IEC 25010:2023 — product quality model.
- ISO/IEC 12207 where software life-cycle processes are relevant.
- NIST SP 800-218 SSDF — secure software development.
- NIST Cybersecurity Framework 2.0.
- Relevant secure coding, supply-chain, configuration-management and operational-resilience guidance.

**AI security and adversarial testing**
- NIST adversarial machine-learning taxonomy, including NIST AI 100-2e2025.
- MITRE ATLAS.
- OWASP GenAI Red Teaming Guide and GenAI Red Teaming Manual v1.0 (2026).
- OWASP Top 10 for LLM Applications, checking the latest edition.
- CISA Secure by Design and secure software guidance.
- Relevant threat modelling, vulnerability disclosure and incident-response practices.

**Ontology, domains, data quality and provenance**
- W3C SKOS and relevant OWL/RDF recommendations.
- W3C PROV data model and PROV-O.
- ISO/IEC 11179 metadata registries.
- OECD Frascati Manual / Fields of Research and Development classification.
- UNESCO Fields of Education and Training classification.
- ACM Computing Classification System.
- WHO ICD-11 and ICF, within health-specific scope.
- Relevant scientific, engineering, legal, financial, geospatial, metrology and statistical classification systems.

**Evidence, cryptography and records**
- Current authoritative cryptographic standards and algorithm guidance.
- Key management, digital signature, trusted timestamp and certificate/trust framework standards.
- Evidence provenance, audit logging, tamper-evidence, transparency logs, secure backup and retention guidance.
- Applicable privacy, data-protection, records-management and electronic-signature laws.

### 4.3 Citation rules

For each important finding or recommendation:

- cite the issuing organisation, full title, identifier, edition/version, date and status;
- provide an official URL or DOI;
- cite the exact clause, section, page or numbered recommendation where available;
- explain what the source actually says and how it applies to Axi0mPr1me;
- distinguish a mandatory requirement from guidance, voluntary framework, draft proposal or research recommendation;
- state access limitations and uncertainty;
- do not claim that citing a standard means the specification conforms to it.

A citation must support the statement immediately next to it. Do not add decorative citations or cite a standard simply because its name sounds relevant.

## 5. Scope of the technical review

Review every major element, including but not limited to:

### 5.1 Normative coherence and document control
- Single normative keyword set and definitions.
- Inherited v1.0.1 text versus v2 delta.
- Precedence, supersession and conflict resolution.
- Historical approval statements versus v2 draft authority.
- Defined terms, abbreviations, references and cross-links.
- Internal consistency of all numbers, counts, tables and appendices.
- Whether every normative statement has an identifiable subject, condition, action and outcome.

### 5.2 Requirements quality and formal specification
- Completeness, consistency, necessity, feasibility, verifiability and traceability.
- Ambiguous terms such as “independent”, “complete”, “valid”, “real”, “deterministic”, “atomic”, “verified” and “authorised”.
- Preconditions, postconditions, invariants and failure behaviour.
- State machines, transition tables, temporal ordering and concurrency.
- Whether requirements can be translated into schemas, algorithms and tests without guesswork.
- Formal methods opportunities: state-transition systems, invariants, temporal logic, model checking, property-based testing and proof obligations.

### 5.3 Canonical architecture and engine execution
- Ten-field record contract.
- Six SPINES, 29 SKILLS, four ORCS and 39 canonical identities.
- Fixed 39-position order and eight execution blocks.
- ARC ORC as controller rather than an extra engine.
- 68 implementation classes versus 39 canonical engine bindings.
- Engine contracts, interfaces, preconditions, postconditions, side effects and error semantics.
- Controller events versus canonical firing positions.
- Whether the field-to-engine mapping is precise, consistent and executable.

### 5.4 Domains, families and ontology
- Whether the 15-family/128-domain baseline is coherent and fit for purpose.
- Family organising principles and category consistency.
- Definitions, inclusion/exclusion rules, aliases, hierarchy, relations and overlap.
- Single-primary-domain policy and interdisciplinary claims.
- Unknown, ambiguous, compound and out-of-catalogue input handling.
- Classifier design, confidence, calibration, thresholds and deterministic replay.
- Crosswalk to appropriate external taxonomies without treating one taxonomy as universal.
- Whether the proposed 128 × 24 matrix is correctly defined and governable.
- Whether all 3,072 decisions can be authored, tested, signed and maintained.

### 5.5 Records, semantics and measurement
- SEQUENCE allocation, uniqueness, concurrency and recovery.
- LOCATION, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION and CAUSE semantics.
- Atomic claim splitting and preservation of meaning.
- Identifier namespaces, controlled vocabularies and sentinels.
- Units, dimensional analysis, precision, uncertainty, calibration and traceability.
- Time zones, time intervals, temporal ordering and geospatial reference systems.
- Causal assertions versus correlation, chronology, provenance and dependency.
- Canonical serialization, Unicode, decimal/rational representation and schema evolution.

### 5.6 Modes, evidence and promotion
- MODE 0 versus MODE 1 separation.
- The seven promotion gates.
- Exact-claim support/refutation and semantic matching.
- Evidence quality, source authenticity, freshness, admissibility and method limitations.
- Reviewer identity, independence, conflicts of interest and common-source/correlation risks.
- Receipt binding, signatures, expiry, revocation and replay prevention.
- Separate MODE 1 record creation, sequence allocation and atomic commit.
- Whether PROVED0, VERIFIED1, REJECTED1, UNRESOLVED and other verdicts are correctly scoped.

### 5.7 ARC lifecycle and state model
- ARC_OPEN, all 39 positions and ARC_CLOSE_AND_VERIFY.
- Expected 41 top-level lifecycle positions.
- Slot outcomes, per-claim sub-results, run statuses, verdicts, workflow states and test states.
- Empty claim sets, held claims, skipped positions, aborted positions, optional failures and mandatory failures.
- Aggregation precedence and truth table.
- Persist/read-back/verify semantics.
- Crash recovery, partial writes, idempotency and replay.
- COMPLETE, PARTIAL, FAILED and UNSEALED semantics.
- Whether any status can be misreported as success.

### 5.8 Security and threat modelling
- Assets, adversaries, trust boundaries and attack surfaces.
- Authentication, authorisation, least privilege and separation of duties.
- Key custody, signing, verification, revocation, rotation and recovery.
- Supply-chain and dependency security.
- Prompt injection, tool abuse, malicious documents, data poisoning and retrieval/source substitution.
- Insider threat, reviewer collusion, source manipulation and authority impersonation.
- Rollback, replay, equivocation, fork and log tampering.
- Privacy, retention, deletion, data minimisation and leakage.
- Denial of service, resource limits and safe failure.
- Incident response, backup, restore and disaster recovery.
- Red-team and blue-team test design.

### 5.9 Testing, qualification and capability claims
- Requirement-to-test traceability.
- Test oracle independence and test-data leakage.
- Unit, integration, system, acceptance, security, resilience and independent qualification.
- Positive, negative, boundary, ambiguous, metamorphic, fuzz, mutation and adversarial testing.
- Matrix-cell and domain coverage.
- Predeclared metrics and thresholds.
- Held-out datasets and independent replication.
- Distinction between static inspection, schema validation, self-test, runtime test and independent qualification.
- Whether claimed intelligence/reasoning/learning/planning/memory capabilities have operational definitions and defensible metrics.

### 5.10 Operations, migration and governance
- Deployment profiles and supported platforms.
- SQLite/storage durability and concurrency assumptions.
- Installation, configuration, observability and operator controls.
- Backup, restore, migration and source inventory completeness.
- Release gates and change management.
- Regulatory applicability and sector-specific constraints.
- Lifecycle ownership, approvals, exceptions and auditability.

## 6. Required adversarial test scenarios

Do not limit the review to these scenarios. Add further cases based on the specification and research.

1. Empty input; whitespace-only input; malformed encoding; duplicate JSON keys.
2. Compound input with two claims requiring different domains.
3. One claim with two independent propositions that cannot be split without loss of meaning.
4. Ambiguous domain; out-of-catalogue domain; adversarial keyword bait; misleading alias.
5. Matrix missing one cell; duplicate cell; stale version; invalid signature; revoked signer.
6. Matrix says SKIP while a conditional trigger is true.
7. Mandatory slot is marked SKIP.
8. Conditional trigger is unknown or unavailable.
9. A held claim exists alongside an independently processable claim.
10. A PARTIAL run contains a claim whose evidence otherwise appears sufficient for promotion.
11. A mandatory engine fails after several positions have executed.
12. Optional engine fails while the store remains trustworthy.
13. Process crashes before ARC_OPEN; after OPEN; after a slot; during close persistence; after close write but before read-back.
14. Persisted close differs from proposed close.
15. Close event exists but a referenced event, receipt, Merkle proof or checkpoint is missing.
16. Two concurrent requests reserve the same sequence or use the same idempotency key.
17. Retry uses the same idempotency key with different input bytes.
18. Clock rollback, clock skew, daylight-saving transition and timestamp ambiguity.
19. Receipt is expired, revoked, replayed, signed by an untrusted key or bound to another claim.
20. Two apparently independent sources derive from the same upstream report.
21. Evidence matches wording but not time, location, population, quantifier, scope or negation.
22. A source reports an allegation; the system must not treat the allegation as a verified fact merely because the report exists.
23. Correlation or temporal precedence is presented as causation.
24. Measurement uses incompatible units or an invalid calibration record.
25. Model output changes across runs despite an unchanged declared request.
26. Prompt injection appears inside a source document, evidence artifact or retrieved webpage.
27. Malicious registry update attempts to downgrade policy or replace an approver.
28. Attacker restores an old database and old valid signature chain.
29. A user attempts to bypass TEST_ONLY isolation or execute an unapproved external action.
30. Migration scan omits an untracked file, LFS object, branch, local copy or inaccessible root.

For each scenario, state the expected safe result and the exact requirement that enforces it. If the specification does not define the result, report a gap rather than inventing a behaviour.

## Mandatory reviewer submission format — Markdown report

Each reviewer must observe the owner-declared authorship, ownership and limited-use notice at the beginning of this brief and in the embedded report-template package. Use the materials solely to conduct the requested review and prepare the report. Do not use them for model training, fine-tuning, unrelated datasets, scraping, crawling, indexing, harvesting, mining, redistribution or other unrelated purposes. Before processing, check and disclose the AI service's current no-training, retention and confidentiality terms/settings. If these cannot be verified, disclose that limitation and do not describe the service as providing a no-training guarantee.

Each reviewer MUST submit one complete, standalone UTF-8 Markdown file (`.md`) as the primary deliverable. A chat response alone is not an acceptable final submission. Other formats may be supplementary but do not replace the Markdown report.

**Required filenames**
- Reviewer A: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_A.md`
- Reviewer B: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_B.md`
- Cross-review adjudication: `Axi0mPr1me_V2_DRAFT_CROSS_REVIEW_ADJUDICATION.md`

**Required structure:** use every numbered section in [the mandatory report template](../Axi0mPr1me_V2_DRAFT_REVIEW_REPORT_TEMPLATE.md), in order. Preserve all 15 numbered sections and the appendices heading. Do not substitute any summary outline; the standalone template is the single source of truth for report structure. Retain a non-applicable section and explain why; do not delete it.

**Freedom to investigate:** this is a common reporting contract, not a restriction on methods, depth, creativity, length or discovery. Add any extra sections, subsections, diagrams, formal models, test catalogues, threat models, taxonomies, code, comparisons and appendices needed. Do not omit mandatory sections or finding fields.

**Evidence discipline:** identify the exact reviewed commit/blob SHA; cite exact specification locations and external sources; separate fact from inference; distinguish static analysis from executed tests; never invent a test result, citation or source. Preserve original reviewer reports unchanged. A proposed revised specification must be a separate, clearly labelled unapproved proposal.

## 7. Required report format

The sole canonical report outline is the standalone [Mandatory Independent Review Report Template](../Axi0mPr1me_V2_DRAFT_REVIEW_REPORT_TEMPLATE.md). Reviewers MUST preserve its 15 numbered sections, their order, the appendices heading and the required finding fields. This avoids maintaining two subtly different outlines. Section 7.1 below adds the minimum finding-record schema; it does not create a competing report outline.

The template is a submission-format control, not a source of system requirements. If the template and this brief differ on report structure, the standalone template controls. If either differs from the master specification on system behaviour, the master specification is the review target and the reviewer must report the discrepancy rather than silently choosing one.

### 7.1 Finding record schema

For every finding, use this structure:

| Field | Required content |
|---|---|
| Finding ID | Stable unique identifier, e.g. REV-A-F001 |
| Title | Short, specific statement |
| Severity | Critical / High / Medium / Low / Informational |
| Category | Normative / architecture / data / ontology / evidence / security / testing / operations / governance / other |
| Status | Confirmed defect / gap / risk / hypothesis / open decision |
| Exact location | Version, section, subsection, table, appendix and line/page if available |
| Evidence | Short quotation or precise paraphrase with citation |
| Reasoning | Why it is a defect, gap or risk |
| Impact | What can fail or be misunderstood |
| Reproducibility | Exact steps or conditions, if applicable |
| Proposed correction | Precise text, schema, algorithm or policy change |
| Required tests | Concrete test cases and expected outcomes |
| External references | Exact authoritative citations |
| Confidence | High / Medium / Low, with explanation |

Severity definitions:
- **Critical:** can enable false VERIFIED1/COMPLETE claims, unsafe execution, material security compromise, irrecoverable integrity loss or invalid authority.
- **High:** blocks reliable implementation, qualification, or a major required capability.
- **Medium:** material ambiguity, maintainability, interoperability or operational risk with a viable workaround.
- **Low:** local clarity, usability or documentation improvement.
- **Informational:** useful observation without a demonstrated defect.

## 8. Independent testing and validation rules

The reviewer must not confuse the following:

- Static text inspection is not runtime testing.
- A syntax/schema pass is not semantic correctness.
- A unit test is not an integration test.
- A synthetic fixture is not a production controlled artefact.
- A self-test is not independent qualification.
- A hash is not proof of truth, authorship or authority.
- A signature is not proof that a claim is true.
- A test count is not coverage.
- A passing test is not proof of untested behaviours.
- A specification requirement is not evidence of implementation.

If the reviewer can execute code, it must identify the exact repository commit, environment, command, input, expected result, actual result and raw output. If it cannot execute code, it must say **NOT EXECUTED** and provide a proposed test plan without implying that the test passed.

Reviewers must not create fake results to fill gaps. Use evidence labels such as PASS, FAIL, NOT_TESTED, NOT_PROVED, UNKNOWN, NOT_AVAILABLE, CONFLICT, BLOCKED and PARTIAL only with their stated meanings.

## 9. Citation and domain-taxonomy deliverables

In addition to ordinary citations, each reviewer must produce:

### 9.1 Standards applicability matrix

| Standard/framework | Edition/status | Scope | Relevant v2 sections | Applicable requirements/practices | Gap | Mandatory or voluntary | Source |
|---|---|---|---|---|---|---|---|

Do not state “compliant” unless a formal conformity assessment was actually performed against the applicable requirements and scope.

### 9.2 Domain reference crosswalk

| External taxonomy | Edition/version | Domain scope | PRIME family/domain mapping | Unmapped categories | Overlap/limitations | Recommended action |
|---|---|---|---|---|---|---|

Use multiple taxonomies because no single classification scheme covers every subject area and practical activity. Explain why each taxonomy is appropriate for its particular slice. Do not blindly import another organisation's hierarchy or IDs.

### 9.3 Threat/control/test matrix

| Threat ID | Asset | Adversary/capability | Attack path | Impact | Existing v2 control | Gap | Mitigation | Test ID | Residual risk |
|---|---|---|---|---|---|---|---|---|---|

### 9.4 Requirement/test traceability

| Requirement ID / exact section | Test ID | Test level | Test oracle | Expected result | Evidence required | Status |
|---|---|---|---|---|---|---|

## 10. What the reviewers may propose

Each reviewer may propose:

- precise replacement wording for a defective clause;
- a new state table, schema, algorithm or controlled artefact;
- additional domain definitions or a taxonomy crosswalk;
- additional security controls and threat tests;
- a revised test/qualification programme;
- a new successor specification (for example, a proposed Version 2.0.1 or 3.0.0) using the existing structure where appropriate.

Any proposed new master must:
1. identify every change from the supplied Version 2;
2. preserve unchanged requirements accurately;
3. identify conflicts and precedence;
4. retain the distinction between draft and ratified authority;
5. not silently alter canonical IDs or architecture;
6. include a change log and migration impact;
7. include citations for externally derived requirements;
8. state all unresolved decisions and unqualified claims.

A rewrite is a proposal only. It must not be represented as approved or implementation-qualified.

## 11. Copy-ready prompt for Reviewer A

Submit the complete source set in §2 and paste the following prompt.

---

**ROLE**

Act as an independent senior systems architect, formal-specification engineer, AI assurance researcher, ontology/classification reviewer and verification/validation lead. You are reviewing a proposed system specification, not validating an already implemented product.

**MISSION**

Conduct an exhaustive, independent and adversarial review of Axi0mPr1me Master System Specification Version 2.0.0 DRAFT. The complete v2 master is the primary target. Read all of it, including inherited predecessor clauses, appendices and the successor amendment. Also read the v1.0.1 predecessor, Documents 2 and 4, and Document 5.

Document 5 contains earlier review findings. Treat it only as context. Do not simply repeat it, agree with it, or limit your review to its list. Independently challenge every material statement in it. Find additional defects it missed.

**MANDATORY INDEPENDENCE AND EVIDENCE RULES**

- Do not assume the architecture is correct because it is detailed.
- Do not assume a rule is implementable because it uses MUST.
- Do not assume a requirement is testable because it mentions tests.
- Do not infer runtime implementation or successful tests from the specification.
- Do not claim to have run tests unless you actually ran them and can provide exact commands and raw results.
- Do not invent citations, standards clauses, quotes, dates, test results or repository facts.
- Cite exact sections and authoritative sources for material findings.
- Distinguish confirmed textual defects from gaps, risks, hypotheses and open decisions.
- If you cannot inspect the entire specification, including the full copy in Appendix Z of the report-template package, state exactly what you did not inspect and do not call the review exhaustive.
- Observe the owner's limited-use notice: no training, fine-tuning, unrelated AI evaluation datasets, scraping, crawling, harvesting, indexing, mining, corpus creation or unrelated reuse is authorised. Use the material only to conduct this review and prepare the report. Check and disclose the AI service's relevant terms and settings.
- Do not rewrite the specification before completing the findings report.

**RESEARCH**

Research current authoritative sources relevant to AI governance and risk, system/software engineering, formal specification, testing, secure development, cybersecurity, AI red teaming, cryptography, evidence provenance, ontology engineering, classification systems, measurement, causal inference, data quality and records management.

Start with the sources listed in Document 6 §4, but independently identify additional sources. Prefer official standards bodies, government technical authorities, recognised public authorities, W3C/IETF, OWASP, MITRE, domain classification custodians and peer-reviewed research. Verify edition, publication date, status and scope. Cite exact clauses/pages where accessible. Distinguish mandatory law, published standards, voluntary frameworks, draft standards and research guidance.

Pay particular attention to the NIST SI RMF 2.0 initial public draft dated 9 December 2026. It is a draft open for comment until 8 February 2027; do not represent it as a final or binding standard.

**REVIEW THE WHOLE SYSTEM**

Review document control, normative language, inheritance and precedence, requirements quality, all 10 record fields, 39 engine identities, 39 firing positions, 68-to-39 implementation mapping, ARC ORC, all state vocabularies, claim/run aggregation, two modes, seven promotion gates, evidence receipts, source/reviewer independence, cryptographic trust, the 128-domain/15-family ontology, the 3,072-cell activation matrix, criticality, deterministic replay, storage, concurrency, recovery, migration, testing, capability claims, security and operational governance.

Challenge whether the one-primary-domain rule, exact claim model, causal field, record schema, firing order and promotion model are coherent and fit for purpose. Do not change them casually; explain the evidence, trade-offs and migration consequences if you recommend change.

**INDEPENDENT ADVERSARIAL TEST DESIGN**

Create concrete test cases for empty/ambiguous/compound claims; unknown domains; matrix/criticality conflicts; invalid or revoked artefacts; held claims; partial-run promotion; mandatory and optional failures; ARC crash/close corruption; concurrent sequence allocation; idempotency replay; clock rollback; evidence substitution; correlated sources; false causality; unit/time/location ambiguity; prompt injection; poisoned evidence; key compromise; ledger rollback/fork; TEST_ONLY bypass; migration omissions.

For every test, state:
- stable test ID;
- requirement/section;
- setup and inputs;
- action;
- expected result;
- evidence to retain;
- whether you actually executed it.

**REQUIRED OUTPUT**

Return one complete UTF-8 Markdown report named `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_A.md` (Reviewer A) or `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_B.md` (Reviewer B). Use every numbered section in the mandatory report template linked in §7. This common format does not limit investigative methods, creativity, scope or additional analysis. Add sections and appendices as needed, but do not omit required sections; mark non-applicable items with a reason. A chat-only response is not a complete submission.

Use the standalone mandatory report template as the only report outline. Section 7.1 of this brief supplies the required finding-record fields. Provide a top 10 blocker list. For each finding include exact section, severity, status, evidence, reasoning, impact, correction, tests, citations and confidence. Provide a standards applicability matrix, domain-taxonomy crosswalk, threat/control/test matrix and requirement/test traceability matrix.

Give a direct conclusion on:
1. internal consistency;
2. implementability;
3. testability;
4. security and evidence integrity;
5. ontology adequacy;
6. ratification readiness;
7. what must be fixed before any implementation is treated as conformant.

If helpful, provide a separate proposed corrected specification after the findings report. Mark it clearly as an unapproved proposal and include a complete change log.

Do not give generic praise. Be specific, critical and evidence-led.

---

## 12. Copy-ready prompt for Reviewer B

Reviewer B must receive the same source set and the same base prompt above. To reduce shared blind spots, append this additional instruction:

**ADDITIONAL REVIEWER-B EMPHASIS**

Conduct a second, independent full review with particular emphasis on adversarial security, evidence integrity, epistemic failure, trust boundaries, malicious inputs, insider threat, cryptographic design, red-team/blue-team practice, attack simulation, abuse cases, operational resilience and false-success prevention.

Do not restrict your review to security. You must still review the complete specification and return every material systems, ontology, data-model, normative, implementation and testing finding.

Assume an intelligent and well-resourced adversary may control one or more input sources, documents, external tools, model adapters, user accounts, reviewer identities, signing keys, dependencies, storage layers or backup paths. Identify what happens if the adversary compromises each boundary separately and in combination.

Explicitly test the possibility that the system could:
- produce a valid-looking signature for a semantically false claim;
- accept multiple copied sources as independent evidence;
- promote a claim using evidence that matches wording but not scope;
- treat correlation or sequence order as causation;
- hide a held claim inside a successful aggregate;
- close an ARC run using incomplete or attacker-controlled persisted data;
- replay an old approval or restore an older valid ledger;
- accept a malicious ontology, classifier or matrix update;
- confuse test fixtures with production artefacts;
- report a capability beyond its demonstrated test distribution.

For each attack path, state preconditions, attacker capability, steps at a safe conceptual level, impact, existing control, missing control, detection, recovery, test ID and residual risk. Do not provide exploit instructions for attacking third-party systems.

Provide an explicit red-team test plan and a blue-team control/remediation plan. Identify which findings are specification defects and which require live implementation testing.

---

## 13. Second-stage comparison prompt

After both reports are received, keep them separate initially. Then provide both reports and the original source set to a third review pass (which may be performed by the owner or another reviewer) using this prompt:

**CROSS-REVIEW AND ADJUDICATION**

Submit the adjudication as `Axi0mPr1me_V2_DRAFT_CROSS_REVIEW_ADJUDICATION.md`, using the same mandatory template and retaining every required section. Add comparison-specific sections as needed.

Compare Reviewer A and Reviewer B findings against the complete Version 2 master and primary sources. Do not decide by majority vote. For each finding:
1. identify whether both reviewers found it;
2. verify the exact section and source evidence;
3. classify it as confirmed, partially confirmed, disputed, unsupported or not reproducible;
4. identify contradictions between reviewer recommendations;
5. determine whether the difference is a normative defect, implementation choice, risk appetite decision or owner decision;
6. propose the smallest safe correction;
7. identify required tests and affected requirements/artefacts;
8. assign severity and priority;
9. record unresolved decisions for the owner.

Also identify important defects missed by both reviewers. Produce a consolidated adjudication report and a proposed change list. Do not silently edit the master.

## 14. Handling proposed successor documents

If either reviewer supplies a revised master specification:

- preserve the original reviewer output unchanged;
- identify the exact input version and source hashes;
- compare it line by line against the current v2 master;
- identify additions, deletions, changed normative strength and altered architecture;
- verify every external citation;
- reject unsupported or untraceable requirements;
- check whether the proposed document accidentally changes the 10/39/128/15/2/7/41 architecture;
- verify all state models, matrices, schemas and appendices are internally consistent;
- maintain a separate proposal branch or file until owner review;
- do not replace the canonical Version 2 master without explicit approval.

A reviewer-produced document is an input to engineering review, not an authority.

## 15. Submission and confidentiality

The owner may submit the review materials to the selected AI services only after checking the service-specific data-use, model-training, retention, privacy and confidentiality terms. The owner's notice grants permission only for the requested review and report preparation. It does not grant permission for training, fine-tuning, unrelated evaluation or benchmark datasets, scraping, crawling, indexing, harvesting, mining, bulk extraction, dataset/corpus construction, republication, redistribution or unrelated commercial reuse.

Before processing, each reviewer must identify the AI service/provider and, where available, the product/model, account tier, no-training setting, retention setting and applicable contractual or published terms. State what was actually verified; use `UNKNOWN` or `NOT_VERIFIED` where appropriate. If prohibited use cannot be ruled out, do not claim that the provider's processing is compliant; report the limitation and do not submit further material to that service without the owner's express direction.

Do not send credentials, private keys, access tokens, personal information or unrelated repository secrets. Do not republish or share the materials beyond the commissioned review. The five numbered technical documents and the embedded specification are proprietary review materials; verify that the package contains no secrets before submission.

The assistant has prepared the prompts and the repository documents but has not sent them to external AI services.

## 16. Source links for reviewer orientation

The following official sources were verified as useful starting points during preparation. Reviewers must independently re-check current versions and exact applicability.

- [NIST AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10)
- [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [NIST SI RMF 2.0 draft announcement](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks)
- [NIST SI RMF 2.0 initial public draft PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf)
- [ISO/IEC 42001:2023](https://www.iso.org/standard/42001)
- [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html)
- [ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html)
- [ISO/IEC/IEEE 29119-1:2022](https://www.iso.org/standard/81291.html)
- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html)
- [IEEE 7000-2021](https://standards.ieee.org/ieee/7000/6781/)
- [NIST SP 800-218 SSDF](https://csrc.nist.gov/Pubs/sp/800/218/Final)
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20)
- [NIST Adversarial ML Taxonomy 2025](https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [OWASP GenAI Red Teaming Manual v1.0](https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/)
- [OWASP GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)
- [W3C SKOS Reference](https://www.w3.org/TR/skos-reference/)
- [W3C PROV-O](https://www.w3.org/TR/prov-o/)
- [ISO/IEC 11179-1:2023](https://www.iso.org/standard/78914.html)
- [OECD Frascati Manual 2015](https://www.oecd.org/en/publications/frascati-manual-2015_9789264239012-en.html)
- [UN Statistics — FORD classification record](https://unstats.un.org/unsd/classifications/Family/Detail/1039)
- [WHO ICD-11](https://icd.who.int/en/)

## 17. Document sequence

1. Document 1 — Version 1.0.1 predecessor specification (archived).
2. Document 2 — Findings prompting Version 2.
3. Document 3 — Version 2.0.0 DRAFT master specification (primary review target).
4. Document 4 — Version 2 domain/family findings.
5. Document 5 — Comprehensive engineering, specification and assurance review findings.
6. **Document 6 — this external independent AI review brief and prompts.**

Supporting artefacts (not extra numbered technical documents): specification-history README; archive README records; package-control note; and the mandatory Markdown reviewer-report template. The template controls report structure and embeds the full Version 2 draft as Appendix Z for reviewer convenience; it does not amend the specification or create system requirements.

**Review status:** PREPARED — NOT SENT — NOT COMPLETED.  
**Version 2 status:** DRAFT — NOT RATIFIED — NOT IMPLEMENTATION-QUALIFIED.

# 8. SPECIFICATION HISTORY README

**Source file:** `specification-history/README.md`

# Axi0mPr1me specification history

This directory contains supporting findings and the independent-review protocol for the Version 2.0.0 DRAFT successor sequence. The canonical Version 2.0.0 DRAFT master is at the repository root: [Axi0mPr1me_MASTER_SPECIFICATION.md](../Axi0mPr1me_MASTER_SPECIFICATION.md).

## Numbered technical document sequence

1. [Document 1 — Version 1.0.1 predecessor specification](../archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md) — last ratified predecessor baseline; reproduced in full in Section 3 of the consolidated master document.
2. [Document 2 — Findings prompting Version 2](02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md) — predecessor review and promotion rationale.
3. [Document 3 — Version 2.0.0 DRAFT master specification](../Axi0mPr1me_MASTER_SPECIFICATION.md) — canonical draft successor and primary review target.
4. [Document 4 — Version 2 findings](04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md) — domain/family completeness, ontology and activation-matrix findings.
5. [Document 5 — Version 2 comprehensive review findings](05_Axi0mPr1me_MASTER_SPECIFICATION_v2_COMPREHENSIVE_REVIEW_FINDINGS.md) — consolidated earlier commentary and expanded engineering/assurance review.
6. [Document 6 — External independent AI review brief and prompts](06_Axi0mPr1me_V2_EXTERNAL_INDEPENDENT_AI_REVIEW_BRIEF.md) — protocol and copy-ready prompts for two independent reviewers; prepared but not yet submitted.

## Supporting submission artefact

- [Mandatory independent review report template and complete source package](../Axi0mPr1me_V2_DRAFT_REVIEW_REPORT_TEMPLATE.md) — unified Markdown (`.md`) report structure for Reviewer A, Reviewer B and the later adjudication report; it embeds the complete Version 2.0.0 DRAFT specification in Appendix Z, records the source Git blob SHA, and carries the owner's authorship/ownership and limited-use notice. Appendix Z is review input, not part of the returned report.

The root [README](../README.md) and consolidated [master document](../Axi0mPr1me_MASTER_DOCUMENT_V2.0.0_DRAFT.md) index the complete package. Archive indexes are supporting navigation records, not additional numbered technical documents.


## Current document-control note — 2026-12-21

The current Version 2.0.0 DRAFT master adopts one five-keyword normative vocabulary. The former conflict between the inherited five-keyword rule and the v2 amendment's eight-term list is recorded historically in Document 5 and marked as textually resolved in its disposition ledger, pending independent verification. The standalone Markdown report template is the sole canonical outline for external reviewer submissions and now embeds the complete Version 2.0.0 DRAFT specification in Appendix Z. Document 6 points to this self-contained review package rather than defining a competing outline.

# 9. ARCHIVE README RECORDS

**Source file:** `archive README records`

**Source files:** `archive/README.md`, `archive/superseded/README.md`, `archive/source-evidence/README.md`

### 9.1 Archive README — `archive/README.md`

# Archive index

The archive preserves predecessor specifications and historical source material. It is not a deletion area.

- [predecessors/](predecessors/) contains Version 1.0.1, the last ratified predecessor build baseline. It remains the last ratified baseline until Version 2.0.0 DRAFT is separately ratified.
- [superseded/](superseded/) contains Version 1.0.0 and earlier drafts/review material superseded by the Version 1.0.1 ratified baseline.
- [source-evidence/](source-evidence/) contains provenance notes for the owner-provided field-to-engine source image. The source image itself is recorded as retained in the ChatGPT Library.

The current Version 2.0.0 DRAFT successor candidate is the repository-root [Axi0mPr1me_MASTER_SPECIFICATION.md](../Axi0mPr1me_MASTER_SPECIFICATION.md). It is a draft, not ratified or implementation-qualified.

### 9.2 Superseded archive README — `archive/superseded/README.md`

# Superseded specification material

This directory preserves prior working specifications and review records for provenance. They are **not normative**. Version 1.0.1 remains the last ratified build baseline until the Version 2.0.0 DRAFT successor draft is separately ratified; its exact predecessor file is preserved at [../predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md](../predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md).

- `Axi0mPr1me_MASTER_SPECIFICATION_v1_0_0.md` is the exact byte-for-byte copy of the previously published owner-ratified v1.0.0 root specification. It is superseded by v1.0.1.
- The corrected technical draft labelled v1.0.1 remains historical source material only; it is not the repository-published v1.0.1 maintenance revision.
- The original reviewer S3 source was not recovered as an exact-byte artifact and is not included here.
- The prior v0.1.0 owner-directed build baseline and earlier draft/review files remain preserved in this directory. They are historical evidence, not parallel authorities.

The Version 2.0.0 DRAFT document at the repository root is a draft successor, not a ratified authority.

### 9.3 Source-evidence archive README — `archive/source-evidence/README.md`

# Field-to-engine source evidence

The owner-provided original `field_engine_matrix.png` is preserved in the ChatGPT Library at:

`/Axi0mPr1me/archive/source-evidence/field_engine_matrix.png`

- Dimensions: 2048 × 716 pixels
- Size: 191,825 bytes
- SHA-256: `aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2`
- Reconciliation: 10/10 field rows match §5; 39/39 legacy engine labels are crosswalked in §5.1.
- Evidence boundary: this is a field-to-engine eligibility design reference, not the 128 × 24 domain activation matrix and not runtime qualification.

---

---

# 10. PACKAGE CONTROL AND STATUS

**Source file:** `package-control/status`

This consolidated file is a convenience and review package. The standalone canonical specification at the repository root remains the normative Version 2 master. If this package and a standalone source document differ, the standalone source document controls until an explicitly approved revision establishes otherwise.

**Version 2.0.0 DRAFT remains NOT RATIFIED and NOT IMPLEMENTATION-QUALIFIED.** The external review protocol has been prepared but not submitted. No independent AI report has yet been received. No runtime qualification is claimed.

---

**Final editorial review record (2026-12-21):** The normative vocabulary is unified to five terms (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY); the independent reviewer report template is the sole canonical report outline; Document 5 records the textual disposition of the earlier normative-language finding. The outer report-template instructions are a format control, not system requirements. Appendix Z within that template contains a complete copy of Document 3 (the Version 2.0.0 DRAFT specification) and is supplied as primary review material. The template carries the owner's authorship/ownership declaration and limited-use restrictions. These edits do not establish runtime implementation, independent qualification or ratification.

# 11. MANDATORY INDEPENDENT REVIEW REPORT TEMPLATE

**Source file:** `Axi0mPr1me_V2_DRAFT_REVIEW_REPORT_TEMPLATE.md`

# Axi0mPr1me Version 2.0.0 DRAFT — Independent Review Report Template and Complete Source Package

## Owner-declared authorship, ownership, provenance and permitted use

**Creator and owner — owner declaration:** I, **Ralph Craythorne**, declare that I created the Axi0mPr1me project and that I own the original Axi0mPr1me material authored by me, including this Version 2.0.0 DRAFT specification, its original architecture, design, documentation and project-specific content.

This declaration concerns the original material created by me. Third-party works, standards, quotations, cited sources, open-source components, trademarks and other pre-existing material remain subject to their respective rights holders, licences and applicable terms. Their inclusion or citation does not transfer ownership of those materials to me.

**Limited permission:** The materials are supplied solely for the purpose of the independent technical review requested by the owner and the preparation of the resulting review report. No broader licence or permission is granted.

**No-training / no-scraping restriction:** No permission is granted to use these materials, in whole or in part, for AI or machine-learning pre-training, training, fine-tuning, reinforcement learning, model improvement, model-training corpora, unrelated model evaluation datasets, benchmark or research datasets, dataset construction, corpus building, scraping, crawling, harvesting, indexing, text-and-data mining, bulk extraction, republication, redistribution, sale or unrelated commercial reuse. The materials are not supplied for learning, training, scraping or data-harvesting purposes.

**Service-provider limitation:** This notice records the owner's authorship, ownership declaration and permitted-use restrictions. It does not technically disable a third-party AI service's logging, retention, security review or other processing, and it cannot by itself override that service's terms or applicable law. Before submitting the materials to an AI service, the reviewer or operator must check the service's current data-use, training, retention and confidentiality terms and settings. Do not submit the materials to a service where prohibited training or unrelated reuse cannot be ruled out or where the applicable terms are unknown; disclose any uncertainty in the report.

**Required file type:** Markdown (`.md`)  
**Reviewer:** [Reviewer A / Reviewer B / Adjudicator]  
**Report ID:** [stable identifier]  
**Review date:** [YYYY-MM-DD]  
**Specification version:** Axi0mPr1me Master System Specification Version 2.0.0 DRAFT  
**Canonical specification file:** `Axi0mPr1me_MASTER_SPECIFICATION.md`  
**Canonical source Git blob SHA at embedding:** `c9f210a4b1b2a76f8d2df3b9fa3dcde470db722d`  
**Repository:** https://github.com/RalphCraythorne/Axi0mPr1me  
**Reviewed commit / blob SHA:** [exact immutable identifier]  
**Report status:** [DRAFT / COMPLETE / PARTIAL]  
**Confidentiality / disclosure note:** [if applicable]

## Instructions for completing this report

1. Submit the complete report as a standalone UTF-8 Markdown file. Do not submit only a chat response. PDF, DOCX, spreadsheets, slide decks or other formats may be supplementary, but the `.md` report is the primary required deliverable.
2. Preserve every numbered report heading below, in the same order. If a heading does not apply, retain it and write `NOT APPLICABLE` with a reason. If evidence is unavailable, write `NOT AVAILABLE`; do not silently omit the section. Appendix Z is the complete supplied Version 2.0.0 DRAFT source for inspection; it is reference material and must not be copied into the returned report.
3. Use Markdown tables where supplied. Long technical material may be placed in clearly numbered subsections, fenced code blocks or appendices.
4. This is a unified reporting structure, not a limit on investigation. Add any extra headings, analyses, diagrams (Mermaid is acceptable), test cases, threat models, taxonomies, citations, code excerpts or appendices needed. Preserve mandatory sections and finding fields.
5. Review independently. Do not treat prior findings as an answer key or a ceiling on discovery. Challenge the specification, prior findings and your own conclusions.
6. Distinguish facts, source-backed findings, assumptions, hypotheses, recommendations and owner decisions. Cite exact specification locations and reliable external sources. Never invent sources, clauses, test results, quotations, hashes, dates or repository facts.
7. Proposed corrections are not adopted merely because they appear in this report. Do not silently overwrite the supplied specification. Clearly label proposed replacement text and identify consequences.
8. Do not state that tests passed unless executed. If not executed, use `NOT EXECUTED` and provide a proposed test plan. Distinguish static inspection, model-based analysis, synthetic tests, implementation tests and independent qualification.
9. Use evidence statuses consistently: `PASS`, `FAIL`, `NOT_TESTED`, `NOT_PROVED`, `UNKNOWN`, `NOT_AVAILABLE`, `CONFLICT`, `BLOCKED`, `NOT_ENOUGH` and `PARTIAL`. Explain statuses where ambiguity is possible.
10. The report may be as long and technically detailed as necessary. Completeness, traceability and evidence quality take priority over brevity.

## 1. Executive decision

### 1.1 Overall conclusion
[State whether the specification is coherent, implementable, testable, secure enough for its intended stage, and ready for ratification. Do not collapse these into one score.]

### 1.2 Decision summary

| Dimension | Decision | Confidence | Main reason |
|---|---|---|---|
| Internal consistency | [ ] | [ ] | [ ] |
| Requirements completeness | [ ] | [ ] | [ ] |
| Implementability | [ ] | [ ] | [ ] |
| Testability | [ ] | [ ] | [ ] |
| Security and evidence integrity | [ ] | [ ] | [ ] |
| Ontology/domain adequacy | [ ] | [ ] | [ ] |
| Operational readiness | [ ] | [ ] | [ ] |
| Ratification readiness | [ ] | [ ] | [ ] |

### 1.3 Critical decision and conditions
[Direct recommendation and conditions before the next lifecycle stage.]

## 2. Scope actually inspected

| Item | Exact identifier / version / path | Inspected? | Depth / sections | Limitation |
|---|---|---|---|---|
| Version 2.0.0 DRAFT master | [ ] | [ ] | [ ] | [ ] |
| Version 1.0.1 predecessor | [ ] | [ ] | [ ] | [ ] |
| Document 2 findings | [ ] | [ ] | [ ] | [ ] |
| Document 4 findings | [ ] | [ ] | [ ] | [ ] |
| Document 5 review findings | [ ] | [ ] | [ ] | [ ] |
| Document 6 review protocol | [ ] | [ ] | [ ] | [ ] |
| Report-template instructions (format control only; Appendix Z contains the embedded specification source) | [ ] | [ ] | [ ] | [ ] |
| Other artefacts / source materials | [ ] | [ ] | [ ] | [ ] |

State exact repository refs, blob/commit hashes, attachments, tools, source cut-off and any material not inspected. Appendix Z below contains the complete canonical Version 2.0.0 DRAFT specification copied from `Axi0mPr1me_MASTER_SPECIFICATION.md`; verify its source SHA above and report any discrepancy. Do not call the review exhaustive if the full target was not inspected.

## 3. Top 10 blockers

Rank by severity and practical blocking effect. If fewer than ten are supported, do not invent the balance.

| Rank | Finding ID | Blocker | Severity | Why it blocks | Minimum resolution |
|---:|---|---|---|---|---|
| 1 | [ ] | [ ] | [ ] | [ ] | [ ] |

## 4. Confirmed defects and detailed findings

Provide one complete finding record per issue.

### Finding [ID] — [short specific title]

| Field | Required content |
|---|---|
| Finding ID | Stable unique ID, e.g. REV-A-F001 |
| Title | Short, specific statement |
| Severity | Critical / High / Medium / Low / Informational |
| Category | Normative / architecture / data / ontology / evidence / security / testing / operations / governance / other |
| Status | Confirmed defect / gap / risk / hypothesis / open decision / not reproduced |
| Exact location | Version, section, subsection, table, appendix and line/page if available |
| Evidence | Short quotation or precise paraphrase with exact citation |
| Reasoning | Why it is a defect, gap or risk |
| Impact | What can fail or be misunderstood |
| Reproducibility | Exact steps or conditions, if applicable |
| Proposed correction | Precise text, schema, algorithm or policy change |
| Required tests | Concrete test cases and expected outcomes |
| External references | Exact authoritative citations |
| Confidence | High / Medium / Low, with explanation |

Repeat for every finding. Distinguish confirmed defects from potential risks and unresolved policy choices.

## 5. Specification gaps and unresolved requirements

[Identify missing schemas, algorithms, state transitions, policies, thresholds, trust rules, test oracles, operational definitions, lifecycle rules and authority decisions.]

| Gap ID | Exact location | Missing element | Consequence | Proposed resolution | Owner / authority |
|---|---|---|---|---|---|

## 6. Security and adversarial / red-team findings

[Include threat model, assets, trust boundaries, attacker capabilities, abuse cases, mitigations, detection, recovery and residual risk.]

| Threat ID | Asset | Adversary / capability | Attack path | Impact | Existing control | Gap | Mitigation | Test ID | Residual risk |
|---|---|---|---|---|---|---|---|---|---|

## 7. Ontology, domain and classification findings

[Include reference taxonomies, edition/version, coverage, crosswalk, boundary analysis, ambiguity, overlap, missing categories, classifier behaviour and recommended disposition.]

| External taxonomy | Edition/version | Domain scope | Axi0mPr1me family/domain mapping | Unmapped categories | Overlap / limitations | Recommended action | Source |
|---|---|---|---|---|---|---|---|

## 8. Architecture, engine, record and data-model findings

[Review the ten record fields, 39 canonical engines, 39 firing positions, 68-to-39 implementation mapping, ARC lifecycle, serialization, state, concurrency, persistence and integrity.]

## 9. Evidence, provenance, epistemic and promotion findings

[Review claim/evidence matching, admissibility, reviewer/source independence, receipt binding, signatures, causality, uncertainty, MODE 0/MODE 1 separation, seven gates and promotion failure semantics.]

## 10. Verification and validation plan

Give reproducible tests with stable identifiers. Include setup, inputs, actions, expected outcomes, evidence retention and execution status.

| Test ID | Requirement / section | Setup and inputs | Action | Expected result | Actual result | Evidence retained | Execution status |
|---|---|---|---|---|---|---|---|

Include boundary, negative, adversarial, property-based, state-machine, concurrency, recovery, migration, regression and interoperability tests as applicable. State coverage limits and oracle quality.

## 11. Standards and authoritative-source register

| Source / standard | Edition and status | Exact clause / page | Relevant requirement | Applicability rationale | Mandatory / voluntary / guidance | Verified URL |
|---|---|---|---|---|---|---|

Distinguish legislation, binding regulation, published standards, draft standards, voluntary frameworks and research. Do not claim conformity without an applicable conformity assessment.

## 12. Recommended corrections and change priorities

Separate minimal corrections from substantial redesign. Explain rationale, trade-offs, dependencies, migration impact and affected artefacts.

| Priority | Change ID | Proposed change | Rationale | Affected sections / artefacts | Risk / dependency |
|---|---|---|---|---|---|

## 13. Proposed revised specification (optional)

[If useful, provide a separate file or clearly separated proposal. Mark it UNAPPROVED PROPOSAL. Preserve the supplied source. Include a complete change log and traceability to findings.]

## 14. Unresolved questions and owner decisions

| Decision ID | Question | Options | Evidence / trade-off | Required decision authority | Blocking? |
|---|---|---|---|---|---|

## 15. Limitations, confidence and declaration

State what could not be inspected, researched, tested or verified; tool and access limits; assumptions; conflicts; and confidence by major conclusion.

Declare explicitly whether the full specification in Appendix Z was read, external research performed, code executed, tests actually run, proposed corrections independently checked, the owner-declared limited-use notice observed, the AI service's data-use terms checked, and whether the review is complete or partial. Identify the AI service and state what you could verify about training, retention and confidentiality.

## Appendices

Add as many appendices as needed. Suggested appendices:

- A. Full requirements-to-findings traceability matrix
- B. Requirement-to-test traceability matrix
- C. Detailed domain and taxonomy crosswalk
- D. Full threat model and attack tree
- E. Test case catalogue and raw outputs
- F. Glossary and terminology conflicts
- G. Proposed normative replacement clauses
- H. Additional research, diagrams and source extracts

**End of report-template body. Appendix Z below is the complete source specification supplied for review. Do not reproduce Appendix Z in your returned review report.**

---

## Appendix Z — Complete Axi0mPr1me Version 2.0.0 DRAFT master specification (source copy)

**Purpose:** This appendix makes the primary review target available inside the report-template file. It is a complete copy of the canonical specification file, not an excerpt or summary.

**Canonical source path:** `Axi0mPr1me_MASTER_SPECIFICATION.md`  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Branch at retrieval:** `main`  
**Source Git blob SHA at retrieval:** `c9f210a4b1b2a76f8d2df3b9fa3dcde470db722d`  
**Source specification version:** Axi0mPr1me Master System Specification Version 2.0.0 DRAFT  
**Copy method:** The source file's UTF-8 text is embedded below without intentionally changing its specification wording. The canonical repository file remains the source of truth if any difference is discovered.

<!-- BEGIN VERBATIM COPY OF Axi0mPr1me_MASTER_SPECIFICATION.md -->

# Axi0mPr1me — Master System Specification — Version 2.0.0 DRAFT

**Specification version:** 2.0.0  
**Status:** DRAFT SUCCESSOR — ENGINEERING RESOLUTIONS INCORPORATED; NOT RATIFIED; NOT IMPLEMENTATION-QUALIFIED  
**Scope:** Complete Axi0mPr1me system: specification, runtime, records and storage, SPINES, SKILLS, ORCS, domains, ARC ORC, controlled artefacts, evidence, security, interfaces, observability, testing, qualification, deployment, backup, recovery and migration.  
**Architecture:** 10 record fields · 6 SPINES · 29 SKILLS · 4 ORCS · 39 canonical engines · 39 execution positions · 128 domains · 15 families · 2 modes · 7 promotion gates · 1 ARC ORC controller.  
**Source basis:** the owner-ratified v1.0.0 and v1.0.1 predecessor specifications; the Axi0mPr1me Library source set; the uploaded field-to-engine matrix; and recorded owner decisions in this rebuild. The predecessor approval is not approval of this successor draft. This is the proposed Version 2 successor. It is not ratified and does not supersede the Version 1.0.1 ratified baseline until separately approved. Superseded drafts are retained as historical evidence, not parallel authorities.  
**Implementation status:** NOT ASSESSED. This is the build specification, not proof that software has been implemented, tested or released.

---

**Document number:** 03 in the Version 2 document sequence  
**Document ID:** AXI0MPR1ME-MASTER-SPECIFICATION-V2  
**Proposed effective date:** NOT SET — pending owner ratification.  
**Canonical repository file:** `Axi0mPr1me_MASTER_SPECIFICATION.md`

## Document control and interpretation

### Predecessor ratification record — Version 1.0.1 (historical; not Version 2 approval)

| Item | Recorded disposition |
|---|---|
| Document | Axi0mPr1me Master System Specification |
| Version | 1.0.1 (maintenance revision; supersedes v1.0.0) |
| Approval authority | Axi0mPr1me repository owner |
| Ratification date | 2026-12-20 |
| Approval evidence | Explicit owner instruction in this session to apply the listed maintenance corrections and publish the revised master specification to Git. |
| Ratification scope | The complete system architecture and requirements inherited from v1.0.0, plus the v1.0.1 corrections to identifier-keyed binding validation, pre-open diagnostic namespaces, deterministic held-claim/run-status aggregation, historical test evidence boundaries, early schema freezing and the Phase 1–3 build sequence. |
| Build authority | Granted. Foundational implementation may begin against this specification, subject to the phase gates and fail-closed restrictions in §§15, 22 and 23. |
| Production/release authority | Not granted by this ratification. Missing or unsigned production controlled artefacts, runtime qualification and independent release evidence remain blockers. |
| Cryptographic approval receipt | NOT_AVAILABLE. This ratification records the owner's written approval; it does not claim a detached digital signature, trusted-key identity or cryptographically signed approval receipt. |

The preceding ratification record applies only to Version 1.0.1. It is historical predecessor approval evidence, not ratification of this Version 2.0.0 DRAFT. Until Version 2.0.0 DRAFT is separately ratified, this draft does not displace the last ratified Version 1.0.1 baseline. Earlier working drafts and review reports remain historical evidence. The original source files are preserved in the repository archive and in the Library where available.

### Revision lineage

| Version | Status and relationship |
|---|---|
| `1.0.0` | Initial owner-ratified build baseline, published on 2026-12-20. Its exact published bytes are preserved at `archive/superseded/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_0.md`. |
| `1.0.1` | Owner-ratified predecessor and last ratified build baseline as of this draft. It preserves the v1.0.0 architecture and adds explicit validation, audit-namespace, aggregation, schema-freeze and build-runner requirements. This draft does not supersede it until Version 2.0.0 DRAFT is ratified. |

The earlier Library source file named `AXI0MPR1ME_MASTER_SPECIFICATION_v1_0_1_CORRECTED.md` was an unratified technical draft used as source material. It is not the repository-published v1.0.1 document and has no separate normative authority.

### Status labels

| Label | Meaning |
|---|---|
| `PROPOSED` | Present in this draft; not yet approved as authoritative. |
| `DRAFT — REQUIRES APPROVAL` | A specific rule, algorithm, schema, policy or sequence remains a proposal and must not be treated as an approved execution authority. |
| `APPROVED` | Approved for a stated scope by the designated authority, with the approval evidence recorded. A cryptographic signature remains separately required wherever a controlled artefact or workflow requires one. Approval of this specification does not approve absent or unsigned controlled artefacts. |
| `OPEN` | An unresolved blocker or decision. |
| `PASS` | The named requirement was tested and passed with retained evidence. |
| `FAIL` | The named requirement was tested and failed. |
| `NOT_TESTED` | No test was performed. It is not a pass. |
| `NOT_PROVED` | Available evidence does not establish the claim. |
| `UNKNOWN` | The relevant state cannot currently be determined. |
| `CONFLICT` | Two or more relevant items disagree and the conflict is retained. |
| `NOT_AVAILABLE` | The required resource, authority, artifact or capability is unavailable. |
| `PARTIAL` | Some defined work succeeded, but the complete requirement did not. |

### Normative language

Exactly five normative keywords are permitted throughout this specification: **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY**. They have the meanings assigned by RFC 2119 and RFC 8174 when, and only when, they appear in all capitals. The terms **REQUIRED**, **SHALL**, and **SHALL NOT** are not normative keywords in this specification and MUST NOT be used as substitutes. Ordinary-language uses, quotations and historical source text do not create additional normative keywords; where they could be mistaken for a requirement, they MUST be clearly identified as quoted or historical.

### Governing principles

1. No unknown, ambiguous, missing, unsupported, unauthenticated or unmeasured value is silently guessed.
2. A hash proves byte identity relative to the hashed bytes; it does not prove truth, authorship, authority, independence or semantic support.
3. A parser pass proves that input was syntactically parseable under that parser; it does not prove runtime behaviour.
4. An exit code of zero proves only that the process returned zero; it does not prove the required work occurred.
5. A test proves only the behaviours it actually exercised, in the environment in which it ran.
6. An implementation class is not automatically a canonical engine. A canonical engine identity and a firing position are separate concepts.
7. A skipped position is still represented. A represented position is not necessarily executed.
8. MODE 0 and MODE 1 are distinct immutable record modes. Promotion creates a new record; it never edits the original.
9. Integrity, provenance, evidential support, reviewer independence, authority and truth are separate properties.
10. Every real implementation input remains visible. No missing artefact or untested rule may be treated as complete.

## 0. Scope and governing invariants

Axi0mPr1me is a fixed-order, domain-aware information-processing and knowledge system. It takes raw inputs, preserves them, splits compound material into atomic claims, structures those claims as ten-field records, processes them through 39 canonical engines, classifies them into one of 128 domains, assesses evidence, preserves conflicts and history, and stores qualified knowledge.

The complete rebuild includes the following workstreams:

1. Canonical specification and product requirements.
2. Runtime and the 39-engine execution system.
3. Ten-field record model, database and append-only event/record storage.
4. ARC ORC orchestration, execution lifecycle and recovery.
5. Domain ontology, classifier, activation matrix, criticality and controlled artefacts.
6. Evidence ingestion, provenance, verification and seven-gate promotion.
7. Identity, access control, cryptographic trust, key custody and audit.
8. User interface, command interface and external APIs/adapters.
9. Diagnostics, observability, operator reporting and audit exports.
10. Automated testing, independent verification and qualification.
11. Packaging, installation, configuration and deployment.
12. Backup, restore, disaster recovery and operational continuity.
13. Source inventory, migration, repository governance and historical preservation.

The governing invariants are:

1. A record has exactly ten fields in the fixed order in §2.
2. The system has exactly 39 canonical firing-engine identities and 39 fixed execution positions.
3. Engine IDs identify engines; step numbers identify positions. They are never interchangeable.
4. SPINES, SKILLS and ORCS are the six/29/four engine classes. ARC ORC is the controller above them, not a fortieth engine.
5. Each atomic claim has one domain and one family, or is explicitly held as unresolved.
6. The 128 × 24 activation matrix controls applicability of steps 11–34. A separate 39-position criticality table controls mandatory/conditional/optional treatment and failure consequences.
7. A normal ARC run represents all 39 positions exactly once, in order, and has OPEN and CLOSE-AND-VERIFY controller events: 41 top-level lifecycle positions.
8. MODE 0 and MODE 1 are distinct. Promotion creates a new record; it never edits the original.
9. The eight verdicts, run status, workflow state and evidence status are separate vocabularies.
10. A hash proves identity of specified bytes, not truth, independence or authority. A signature authenticates a signing key under a trust arrangement; it does not prove a claim true.
11. A validly recorded execution failure is FAILED. A missing or untrustworthy close is UNSEALED.
12. Unknown, ambiguous, missing or unsupported values are held or rejected; they are never silently guessed.
13. No production dispatch or MODE 1 promotion occurs without the applicable signed controlled artefacts.
14. Historical records and source bytes are never overwritten. Corrections create new records or versions.
15. Test results apply only to the behaviour and environment actually tested. NOT_TESTED is never PASS.

## 1. System identity and architecture layers

Axi0mPr1me has seven architectural elements. The Controlled Artefacts element has explicit ownership because execution depends on versioned policies and registries; it is not an informal folder of configuration files.

| Element | Responsibility | Count / content |
|---|---|---|
| PRIME record | Stores one atomic claim in the canonical record structure | 10 fields |
| SPINES | Universal intake, registration, conversion, splitting, packing and logging | 6 engines |
| SKILLS | Performs specialised field- and claim-level operations | 29 engines |
| ORCS | Organises records and maintains knowledge structures | 4 engines |
| Domain system | Classifies atomic claims and selects domain-specific processing | 128 domains / 15 families |
| ARC ORC | Controls run opening, ordered dispatch, verification, closure and recovery | 1 controller above the 39 |
| Controlled Artefacts | Owns signed registries, manifests, matrices, policies, schemas and versioned execution rules | One governed artefact system |

The canonical firing-engine count is `6 + 29 + 4 = 39`. ARC ORC and supporting components do not increase that count.

### 1.1 Canonical model versus implementation lineage

The canonical model is not defined by the number of directories, classes, packages, agents, tools or helpers in any repository. Supporting classes and historical engines may exist without changing the canonical count.

The documented 10-PRIME lineage has described a separate ten-primary plus 39-subordinate coordinated-engine structure (49 coordinated components). The 10-PRIME-39 implementation lineage has reported 68 registered implementation classes. Those counts describe implementation structures and are not interchangeable with Axi0mPr1me's 39 canonical firing identities.

For any implementation registry:

- exactly 39 canonical engine identities MUST be bound to the 39 canonical positions;
- a supporting class, adapter, helper, compatibility component or historical engine MUST NOT create an extra canonical identity or position;
- unbound classes MUST be classified as support, compatibility, extension, retired or unresolved;
- the binding manifest MUST identify the exact implementation and version used for each canonical identity;
- a crosswalk is a design mapping until the live dispatcher and persistence layer prove that it is enforced.

### 1.2 Controlled Artefacts

Controlled Artefacts include at least the domain ontology, 128 × 24 activation matrix, 39-position criticality table, canonical engine binding manifest, record/schema definitions, relation and quantity vocabularies, sentinel and skip-reason registries, evidence-method and link-kind registries, authority/key registry, ARC event schema, aggregation rules and migration policy.

Every controlled artefact has a stable ID, version, canonical serialization, digest, owner, approval state, effective date, signature where required, revocation/supersession state and test vectors. A file's mere presence does not make it valid. ARC OPEN binds the exact artefact versions and digests used by a run.

**Common registry-envelope contract:** each machine-readable controlled registry MUST expose `schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `entries`, and `content_digest`. Each entry MUST have a stable `entry_id`; consumers MUST resolve entries by stable identifiers and MUST NOT infer identity from array position or display order. Lexicon/vocabulary registries MUST additionally expose `lexicon_version` as a distinct, immutable version identifier. `registry_version` identifies the complete registry artefact; `lexicon_version` identifies the term/alias set and its semantics. Both are pinned in adapter and run metadata where a lexicon is used. Version values are opaque identifiers; consumers MUST NOT infer compatibility by sorting or arithmetic comparison.

### 1.3 End-to-end operating model

`RAW INPUT → RECEIVE → REGISTER → CONVERT → SPLIT → READ/WORD/DEFINE/NAME/PLACE → PACK → DOMAIN ASSIGNMENT → DOMAIN-CONTROLLED STEPS 11–34 → LOG → ORCS KNOWLEDGE OPERATIONS → ARC CLOSE/VERIFY`.

Evidence and provenance are attached to the claim as external linked records throughout the flow. ARC ORC controls the run; Controlled Artefacts supplies the exact registries and policies; MODE 0/1 and the seven gates govern the epistemic status of claims. The user-facing product presents the records, processing results, conflicts, evidence, status and audit trail.

## 2. Canonical ten-field record

A committed record contains exactly these ten fields, in this order:

| # | Field | Type / allowed value | Meaning |
|---:|---|---|---|
| 1 | `SEQUENCE` | Positive integer | Unique monotonically increasing position in the append-only record ledger. |
| 2 | `LOCATION` | One canonical location identifier/value or approved unresolved sentinel | Where the record applies or originated. |
| 3 | `MODE` | Integer `0` or `1` | Thought or Reality. |
| 4 | `SOURCE` | One subject identifier/value | Subject of the proposition (the thing being described). |
| 5 | `RELATION` | One approved relation/predicate token | The predicate connecting SOURCE to TARGET. |
| 6 | `TARGET` | One target/object identifier/value | Object or endpoint of the proposition. |
| 7 | `QUANTITY` | One typed numeric value or approved sentinel | Magnitude, amount, count or measurement. |
| 8 | `RESULT` | One atomic claim/result value | What is asserted, derived or calculated. |
| 9 | `OBSERVATION` | One observed value or exact sentinel `UNOBSERVED` | What was actually observed or measured. |
| 10 | `CAUSE` | `NONE` or an existing earlier SEQUENCE integer | Asserted causal predecessor, not generic provenance or dependency. |

### 2.1 Exactly ten means exactly ten

A record MUST contain all ten keys and MUST NOT contain an eleventh key. Aliases, duplicate fields, verdicts, timestamps, hashes, engine identifiers, evidence arrays, reviewer identities or execution metadata MUST NOT be embedded as extra record fields.

Each field holds one typed value. A list or object containing multiple independent facts is not an atomic value and MUST be rejected or split into separate records. A stable reference token is permitted only where the relevant registry defines its syntax and semantics.

Field metadata is stored outside the record and bound to the record by SEQUENCE and canonical content hash.

### 2.2 Field-specific rules

- `SEQUENCE` is assigned by an atomic ledger allocator. It is strictly increasing across MODE 0 and MODE 1. It is never reset, reused or made to run backwards.
- `LOCATION` is one canonical token or value. Ambiguous location is unresolved, not guessed.
- `MODE` is exactly integer `0` or `1`. Booleans, strings, nulls and other values are invalid.
- `SOURCE` identifies the subject of the proposition, not the publisher, author, witness or evidence provider. Example: “Paris is the capital of France” has SOURCE=`Paris`, RELATION=`is-capital-of`, TARGET=`France`. The origin of the statement and the evidence provider are recorded in separate provenance metadata.
- `RELATION` is the predicate connecting SOURCE to TARGET and is one token from a versioned controlled vocabulary. An unknown relation remains unresolved; normalization MUST preserve the raw value and its transformation record.
- `TARGET` identifies the object or endpoint of the proposition. Multiple independent targets require splitting into separate atomic claims or a separately defined compound type.
- `QUANTITY` is constrained by its declared quantity kind and domain rule. There is no global non-negative rule. Negative temperature, elevation, signed change, financial loss and direction-sensitive measurements may be valid. Counts and intrinsically non-negative quantities may be constrained to non-negative values.
- `RESULT` stores the claim/result; it does not prove the claim true.
- `OBSERVATION` stores an observed value or exact sentinel `UNOBSERVED`. Numeric zero is a valid observation and MUST NOT mean “not measured”.
- `CAUSE` is `NONE` or an existing positive SEQUENCE lower than the current record's SEQUENCE. It represents asserted causal predecessor only. Generic dependency or source links are not CAUSE.

### 2.3 Quantity and observation metadata

Measurement metadata MUST bind to the record sequence and specify, where applicable: quantity kind, unit identifier, measurement method, instrument/source identity, measurement time, precision, uncertainty, calibration state, tolerance rule and policy version.

A missing observation MUST NOT be fabricated as zero, false, an empty string or a measured null. `UNOBSERVED` is a distinct sentinel.

### 2.4 Canonical serialization

Canonical record serialization MUST be deterministic:

- UTF-8 encoding;
- Unicode NFC for canonical stored text values, while preserving original bytes and original code-point sequence separately;
- fixed field order exactly as §2;
- no duplicate keys or non-finite numeric values;
- canonical decimal/rational representation for authoritative quantities; binary floating-point is not an authoritative stored quantity;
- no implicit unit conversion, rounding, locale parsing, case folding or whitespace rewriting during storage;
- schema, vocabulary and ruleset versions in the external envelope, not in the ten-field record.

Conversion creates a derived representation and records the transformation. It never overwrites the raw input.

### 2.5 Record identity and immutability

Record identity is the combination of ledger identity, SEQUENCE and canonical content hash. A correction creates a new record and a supersession/relation event. A prior record is never modified in place. A record hash establishes identity of the canonical bytes under the declared serialization; it does not establish truth or authority.

### 2.6 Evidence and provenance links

Every evidence/provenance link MUST be a separate immutable object with at least:

- unique immutable `link_id`;
- source record SEQUENCE and canonical record hash;
- target evidence receipt ID and source artifact hash;
- link kind from a versioned controlled registry;
- direction and relationship semantics;
- creator principal, creation time and authenticated signature;
- schema and registry versions;
- verification status, verification evidence and revocation/supersession state.

Both ends of the link MUST be independently resolved and hash-checked. Receipt signature and claim binding MUST be checked. A link MUST NOT be accepted solely because its identifier exists or its digest is internally consistent. The link-kind and record-type registry is a controlled artefact. Until a link kind is defined, versioned and validated, it cannot support MODE 1 promotion.

## 3. The 39 canonical firing engines

IDs are permanent canonical identities. SPINES apply to the universal record path. SKILLS perform their assigned field-scoped operations. ORCS operate over records, collections and knowledge structures.

### 3.1 SPINES — six engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 001 | RECEIVE | Capture raw input without loss. |
| 002 | REGISTER | Assign input/run identity and arrival metadata. |
| 003 | CONVERT | Create a derived representation while preserving the original. |
| 004 | SPLIT | Decompose compound input into ordered atomic claim units. |
| 014 | PACK | Build and validate the exact ten-field record candidate. |
| 038 | LOG | Append the committed record and associated integrity evidence. |

### 3.2 SKILLS — twenty-nine engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 005 | CHANGE | Produce a new version/change representation; never edit history. |
| 006 | TRACE | Follow source and provenance lineage. |
| 007 | LINK | Bind a record to a valid dependency, evidence or cause reference. |
| 008 | PROVE | Capture and assess evidence against an exact claim. |
| 009 | READ | Parse input into understood tokens under a pinned parser. |
| 010 | PLACE | Resolve location and context. |
| 011 | DEFINE | Resolve an approved versioned definition. |
| 012 | OPERATE | Apply an explicitly permitted operator. |
| 013 | WORD | Resolve vocabulary and term matching. |
| 015 | NAME | Identify the entity or item. |
| 016 | SORT | Classify into an approved class. |
| 020 | ORDER | Establish and enforce ledger/order constraints. |
| 021 | GRID | Build a matrix representation. |
| 022 | MAP | Build a graph representation. |
| 023 | COMPARE | Compare two typed values or records. |
| 024 | DIFFER | Compute and report a difference. |
| 025 | DEDUCE | Derive a conclusion that follows from explicit premises and rules. |
| 026 | INFER | Derive a defeasible or likely conclusion. |
| 027 | CALCULATE | Compute a numerical result. |
| 028 | PREDICT | Produce a future-value prediction. |
| 029 | WHY | Evaluate a causal explanation or model. |
| 030 | CONCLUDE | Assemble a conclusion from qualified parts. |
| 031 | RULE | Select and apply a declared truth or policy rule. |
| 032 | CHECK | Validate values, evidence gates and rule compliance. |
| 033 | AGREE | Test consistency or agreement. |
| 034 | CLASH | Detect and retain conflicts. |
| 035 | SEE | Record an observation. |
| 036 | STATE | Hold the active state of the run. |
| 037 | ACT | Execute an explicitly authorized action. |

### 3.3 ORCS — four engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 017 | GROUP | Gather like records. |
| 018 | INDEX | Build a deterministic lookup/index. |
| 019 | ARRANGE | Arrange records into a declared structure. |
| 039 | KNOW | Store and retrieve versioned knowledge. |

### 3.4 Count invariant

`6 + 29 + 4 = 39`. No support class, adapter, helper or controller may create a 40th canonical firing identity.

## 4. Immutable 39-position firing order

Engine IDs identify engines; step numbers identify positions. The order is fixed and is not ascending engine-ID order.

| Step | Engine ID | Engine | State transition |
|---:|---:|---|---|
| 01 | 001 | RECEIVE | Nothing → raw input captured. |
| 02 | 002 | REGISTER | Raw input → registered input identity and arrival metadata. |
| 03 | 003 | CONVERT | Raw representation → clean derived representation; raw preserved. |
| 04 | 004 | SPLIT | Compound input → ordered atomic parts. |
| 05 | 009 | READ | Parts → understood tokens. |
| 06 | 013 | WORD | Tokens → approved/matched terms. |
| 07 | 011 | DEFINE | Terms → versioned meanings. |
| 08 | 015 | NAME | Items → identified entities. |
| 09 | 010 | PLACE | Entities → contextualized items. |
| 10 | 014 | PACK | Parts → ten-field record candidate. |
| 11 | 020 | ORDER | Candidate/records → sequence-checked ordering. |
| 12 | 022 | MAP | Records → graph representation. |
| 13 | 021 | GRID | Records → matrix representation. |
| 14 | 035 | SEE | Input/evidence → observation record. |
| 15 | 036 | STATE | Record/run → explicit state. |
| 16 | 037 | ACT | Authorized request → action/result state. |
| 17 | 006 | TRACE | Record → provenance chain. |
| 18 | 007 | LINK | Record → validated dependency/evidence/cause link. |
| 19 | 005 | CHANGE | Current representation → new version candidate. |
| 20 | 016 | SORT | Record → defined class. |
| 21 | 023 | COMPARE | Two records/values → comparison result. |
| 22 | 024 | DIFFER | Two records/values → explicit difference. |
| 23 | 012 | OPERATE | Permitted operator and operands → operation application. |
| 24 | 027 | CALCULATE | Operands/operation → deterministic numeric result. |
| 25 | 025 | DEDUCE | Premises/rules → must-follow conclusion. |
| 26 | 026 | INFER | Evidence/defeasible rules → likely conclusion. |
| 27 | 028 | PREDICT | Versioned model/inputs → future-value prediction. |
| 28 | 029 | WHY | Declared effect/model → causal test or simulation. |
| 29 | 030 | CONCLUDE | Qualified parts → assembled conclusion. |
| 30 | 008 | PROVE | Claim → evidence/proof assessment. |
| 31 | 031 | RULE | Record → declared truth/policy rule applied. |
| 32 | 032 | CHECK | Record/evidence → pass, fail, hold or unresolved. |
| 33 | 033 | AGREE | Record versus record → consistency result. |
| 34 | 034 | CLASH | Record versus record → conflict result. |
| 35 | 038 | LOG | Approved record/event → append-only ledger row. |
| 36 | 017 | GROUP | Rows → deterministic groups. |
| 37 | 018 | INDEX | Rows → deterministic index. |
| 38 | 019 | ARRANGE | Rows → organized structure. |
| 39 | 039 | KNOW | Organized, qualified data → knowledge-base version. |

### 4.1 Eight immutable blocks

| Block | Steps | Count | Transition |
|---|---:|---:|---|
| A — Intake | 01–04 | 4 | Raw input → parts. |
| B — Understand | 05–09 | 5 | Parts → interpreted meaning. |
| C — Fill | 10 | 1 | Meaning → ten-field candidate. |
| D — Field work | 11–20 | 10 | Candidate → structured record state. |
| E — Reason | 21–29 | 9 | Records → reasoned result. |
| F — Verify | 30–34 | 5 | Result → evidence/rule/conflict assessment. |
| G — Record | 35 | 1 | Eligible data → durable ledger row. |
| H — Collect | 36–39 | 4 | Rows → organized knowledge. |

Total: `4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39`.

### 4.2 Fixed slots, activation and criticality

The 39 positions are immutable. No position may be removed, moved, renumbered, merged, duplicated or compacted. Every run manifest represents all positions 01–39 exactly once.

- **Fixed position** means the slot always exists at its canonical location.
- **Activation** means a domain-specific decision that an operation applies. The 128 × 24 matrix covers only steps 11–34.
- **Criticality** means the consequence of requiring, conditionally requiring or allowing an operation. It is determined by the separate 39-position criticality table.
- **FIRED**, **SKIPPED**, **FAILED** and **ABORTED** are execution outcomes, not activation or criticality values.

The v1.0.0 baseline criticality assignments are:

| Step | Engine | Criticality | Rule |
|---:|---|---|---|
| 01 | RECEIVE | MANDATORY | Capture the original input. |
| 02 | REGISTER | MANDATORY | Assign input and run identity. |
| 03 | CONVERT | MANDATORY | Preserve the raw input and produce the declared representation; a no-conversion case is a valid no-op. |
| 04 | SPLIT | MANDATORY | Establish one or more atomic claim units; an already atomic input passes through as one unit. |
| 05 | READ | MANDATORY | Parse the input under the pinned parser. |
| 06 | WORD | MANDATORY | Resolve terms or explicitly retain them as unknown. |
| 07 | DEFINE | MANDATORY | Resolve definitions or explicitly retain them as unresolved. |
| 08 | NAME | MANDATORY | Identify the subject/object entities or preserve unresolved identifiers. |
| 09 | PLACE | MANDATORY | Establish context/location or an approved unresolved value. |
| 10 | PACK | MANDATORY | Build and validate the ten-field candidate. |
| 11 | ORDER | MANDATORY | Enforce ledger ordering and sequence allocation. |
| 12 | MAP | OPTIONAL | Build graph structure when requested or needed. |
| 13 | GRID | OPTIONAL | Build matrix structure when requested or needed. |
| 14 | SEE | CONDITIONAL | Fire when an observation is available or the task requires observation. |
| 15 | STATE | MANDATORY | Persist the declared run/claim state transition. |
| 16 | ACT | OPTIONAL | Fire only for an explicitly authorised action. |
| 17 | TRACE | CONDITIONAL | Fire when source/provenance lineage is present or required by the task. |
| 18 | LINK | CONDITIONAL | Fire when a cause, dependency, evidence or record link must be checked. |
| 19 | CHANGE | OPTIONAL | Fire for an explicit correction, revision or supersession operation. |
| 20 | SORT | CONDITIONAL | Fire when a registered classification is required. |
| 21 | COMPARE | CONDITIONAL | Fire when two or more comparable values/records exist. |
| 22 | DIFFER | CONDITIONAL | Fire when a difference analysis is requested or required. |
| 23 | OPERATE | CONDITIONAL | Fire when a declared permitted operator is present. |
| 24 | CALCULATE | CONDITIONAL | Fire when a numeric calculation is present. |
| 25 | DEDUCE | CONDITIONAL | Fire when an explicit-premise derivation is applicable. |
| 26 | INFER | OPTIONAL | Fire when an explicitly permitted defeasible inference is requested. |
| 27 | PREDICT | OPTIONAL | Fire for a forecast/prediction task; output remains MODE 0. |
| 28 | WHY | OPTIONAL | Fire for an explicitly requested causal model or simulation. |
| 29 | CONCLUDE | CONDITIONAL | Fire when the run requires an assembled conclusion. |
| 30 | PROVE | CONDITIONAL | Fire when formal proof or evidence assessment is required, including promotion. |
| 31 | RULE | MANDATORY | Apply the governing record, mode and policy rules. |
| 32 | CHECK | MANDATORY | Validate the candidate and all applicable gates/checks. |
| 33 | AGREE | CONDITIONAL | Fire when consistency with other records is assessed. |
| 34 | CLASH | CONDITIONAL | Fire when conflict detection is required by the task or policy. |
| 35 | LOG | MANDATORY | Persist and verify the run/record event outcome. |
| 36 | GROUP | OPTIONAL | Build groups when requested or needed. |
| 37 | INDEX | OPTIONAL | Update/rebuild indexes when requested or needed. |
| 38 | ARRANGE | OPTIONAL | Arrange records when requested or needed. |
| 39 | KNOW | CONDITIONAL | Fire when a completed record is eligible for knowledge-store inclusion or retrieval. |

**Failure behaviour:** a MANDATORY failure produces FAILED. A CONDITIONAL operation MUST fire when its declared trigger is true; failure then produces FAILED. When its trigger is false, it receives a reasoned SKIPPED outcome. An OPTIONAL operation may be skipped; if explicitly requested and it fails while integrity remains trustworthy, the run is PARTIAL. Any storage, integrity, authentication or security failure that invalidates trust produces FAILED or UNSEALED as defined in §15.

The criticality table is separate from the activation matrix. For every domain, matrix positions 11 (ORDER), 15 (STATE), 31 (RULE) and 32 (CHECK) MUST be FIRE because they are MANDATORY. A matrix entry MUST NOT override a MANDATORY position or a triggered CONDITIONAL position. A CONDITIONAL position may be SKIP only when its trigger is false and the skip reason is recorded. Inconsistency between the signed table and matrix blocks dispatch. The table above is the v1.0.0 baseline; its machine-readable copy must be versioned and signed before production execution.

### 4.3 One slot, one canonical engine, one run-level outcome

Each position MUST resolve to exactly one canonical identity and one implementation binding for that run. It records exactly one run-level slot outcome. Where an engine works on several claims or fields, it may emit multiple ordered per-claim/per-field sub-decisions, but those are not extra firing positions.

A firing step MUST:

1. resolve its canonical engine identity and pinned implementation version;
2. check preconditions, criticality and activation decisions;
3. read only its declared inputs;
4. perform its assigned responsibility;
5. emit its declared result or valid no-op;
6. record before/after state hashes, request/result hashes, log references and outcome.

A step MUST NOT silently perform another engine's responsibility. Helper calls are sub-operations attributed to the canonical engine or controller event.

### 4.4 Slot outcomes and skip reasons

Every slot receives exactly one run-level outcome:

- `FIRED` — the canonical engine executed and produced a contract-valid transition;
- `SKIPPED` — the applicable criticality/activation rule did not require execution; a registered reason is mandatory;
- `FAILED` — an invoked engine failed its contract, validation or required side effect;
- `ABORTED` — execution did not proceed because an earlier failure or controller stop condition applied.

The slot event records the applicable reason code and, for multi-claim slots, the per-claim reasons. A skip MUST use a versioned code from the skip-reason registry. Free text may explain a code but cannot replace it. A failure MUST NOT be converted into a skip after the fact.

### 4.5 Controller events versus firing positions

ARC ORC OPEN and ARC ORC CLOSE-AND-VERIFY are controller lifecycle events, not canonical firing positions. Domain assignment, activation decisions, per-claim decisions, receipts and other controller operations may create auxiliary event-chain records. They MUST be identified as controller/claim events and MUST NOT be counted as additional canonical step positions.

## 5. Field-to-engine mapping

The six SPINES apply to the common record path. The table defines SKILL eligibility, not guaranteed invocation.

| Field | Applicable skill engines |
|---|---|
| SEQUENCE | ORDER, MAP, TRACE |
| LOCATION | PLACE, NAME, SEE, STATE, MAP |
| MODE | RULE, CHECK, AGREE, CLASH, INFER, PREDICT |
| SOURCE | TRACE, PROVE, NAME, READ |
| RELATION | WORD, DEFINE, READ, OPERATE |
| TARGET | NAME, READ, PLACE, SORT |
| QUANTITY | OPERATE, CALCULATE, GRID, SEE, CHANGE |
| RESULT | CALCULATE, DEDUCE, INFER, PREDICT, CONCLUDE, ACT |
| OBSERVATION | SEE, PROVE, CHECK, COMPARE, DIFFER, STATE |
| CAUSE | WHY, LINK, MAP, DEDUCE, CONCLUDE |

An engine fires only when its approved domain profile enables the position, the field/claim is applicable and the declared preconditions pass. Otherwise it receives an explicit skip outcome. Field mappings do not authorize a new engine or step.

All ten fields remain present. An inapplicable field uses an approved typed sentinel; it is not deleted. `OBSERVATION` uses `UNOBSERVED` when not measured.

### 5.1 Reconciled legacy field-to-engine matrix

The owner-supplied `field_engine_matrix.png` uses legacy engine labels. Those labels have been mapped to the permanent canonical engine identities below. The matrix columns are in canonical engine-ID order, not firing-position order. `PRIME` in the image means the canonical `PACK` SPINE (engine ID `014`); it is not an additional engine. The six SPINES are the common record path and therefore appear for all ten fields. The four ORCS remain whole-record/collection operations and are not field-scoped SKILLS.

The field-mapping validator MUST key every column/mapping by `canonical_engine_id`, not by column index, row index or array position. `canonical_engine_id` is the permanent identity key; `canonical_step_no` is a separate property resolved from the canonical position registry in §4. Validation MUST establish a bijection of exactly 39 unique engine IDs to exactly 39 unique firing positions, verify the ID/name/class tuple against §3, and verify the ID/step tuple against §4. Reordering the serialized rows or columns MUST NOT change the resolved engine identity or firing position.

| Legacy image label | Canonical engine ID | Canonical engine | Class |
|---|---:|---|---|
| INPUT | 001 | RECEIVE | SPINE |
| INGESTION | 002 | REGISTER | SPINE |
| LOSSLESS_CONV | 003 | CONVERT | SPINE |
| DECOMPOSITION | 004 | SPLIT | SPINE |
| TRANSFORMATION | 005 | CHANGE | SKILL |
| PROVENANCE | 006 | TRACE | SKILL |
| DEPENDENCY | 007 | LINK | SKILL |
| EVIDENCE | 008 | PROVE | SKILL |
| INTERPRETER | 009 | READ | SKILL |
| CONTEXT | 010 | PLACE | SKILL |
| DEFINITION | 011 | DEFINE | SKILL |
| OPERATOR | 012 | OPERATE | SKILL |
| LEXICON | 013 | WORD | SKILL |
| PRIME | 014 | PACK | SPINE |
| IDENTIFICATION | 015 | NAME | SKILL |
| CLASSIFIER | 016 | SORT | SKILL |
| GROUPER | 017 | GROUP | ORC |
| INDEXER | 018 | INDEX | ORC |
| ORGANISATION | 019 | ARRANGE | ORC |
| SEQUENCER | 020 | ORDER | SKILL |
| MATRIX | 021 | GRID | SKILL |
| GRAPH | 022 | MAP | SKILL |
| COMPARISON | 023 | COMPARE | SKILL |
| DIFFERENCE | 024 | DIFFER | SKILL |
| DEDUCER | 025 | DEDUCE | SKILL |
| INFERER | 026 | INFER | SKILL |
| CALCULATOR | 027 | CALCULATE | SKILL |
| PREDICTOR | 028 | PREDICT | SKILL |
| CAUSAL | 029 | WHY | SKILL |
| CONCLUSION | 030 | CONCLUDE | SKILL |
| TRUTH_TABLE | 031 | RULE | SKILL |
| VERIFICATION | 032 | CHECK | SKILL |
| CONSISTENCY | 033 | AGREE | SKILL |
| CONFLICT | 034 | CLASH | SKILL |
| OBSERVATION | 035 | SEE | SKILL |
| STATE | 036 | STATE | SKILL |
| ACTION | 037 | ACT | SKILL |
| LEDGER | 038 | LOG | SPINE |
| KNOWLEDGE | 039 | KNOW | ORC |

**Source inspection and comparison:** the uploaded image is 2048 × 716 pixels, 191,825 bytes, SHA-256 `aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2`. Its 39 columns and ten field rows were inspected and compared with §5 after canonicalising the legacy labels. Result: **10/10 field rows match; zero missing and zero extra field-scoped SKILL mappings; 39/39 column labels reconciled**. The first four SPINES, `PACK` and `LOG` appear on every field row, as required by the common record path. This is design-reference reconciliation only. The image is not an executable adapter contract, signed policy artefact, domain activation matrix or runtime qualification result.

## 6. Domains and families

Every atomic claim MUST be assigned exactly one approved domain and one family before domain-dependent middle-slot dispatch. A compound input may contain multiple claims; SPLIT creates atomic claim units with parent/child provenance links. A mixed envelope is not forced into one arbitrary domain.

### 6.1 Canonical 128-domain catalogue

The 128 domain names and 15 family counts below are the owner-ratified v1.0.0 catalogue. Stable identifiers are assigned deterministically in listed order: families `FAM-01` through `FAM-15`; domains `DOM-001` through `DOM-128`. Domain numbering continues across family boundaries and never restarts. Definitions, aliases, classifier precedence and changes are maintained in the signed ontology registry. The catalogue itself is the baseline; the machine-readable registry is a controlled artefact.

| Family | Domains | Count |
|---|---|---:|
| 01 Math & logic | Arithmetic; Algebra; Geometry; Calculus; Statistics; Probability; Number theory; Logic | 8 |
| 02 Physical science | Physics; Chemistry; Astronomy; Astrophysics; Cosmology; Geology; Seismology; Meteorology; Oceanography; Climatology | 10 |
| 03 Life & health | Biology; Medicine; Anatomy; Pharmacology; Genetics; Ecology; Veterinary; Botany; Zoology; Microbiology; Public health; Epidemiology; Nutrition | 13 |
| 04 Measurement & forensics | Metrology; Measurement science; Forensics; Ballistics; Toxicology; Pathology | 6 |
| 05 Law & order | Law; Contracts; Statute; Evidence law; Criminology; Policing; Intelligence | 7 |
| 06 Money | Finance; Accounting; Economics; Markets; Insurance; Tax; Banking | 7 |
| 07 Engineering & computing | Engineering; Civil; Mechanical; Electrical; Software; Computer science; Data; Networking; Security; Robotics; Automation; Telecommunications | 12 |
| 08 Language & arts | Linguistics; Grammar; Translation; Literature; Poetry; Music; Art; Film; Photography; Dance | 10 |
| 09 Time & place | History; Archaeology; Palaeontology; Genealogy; Geography; Cartography; Demography | 7 |
| 10 Everyday & body | Agriculture; Cooking; Sport; Coaching; Physical training | 5 |
| 11 Mind & society | Psychology; Psychiatry; Sociology; Anthropology; Education; Philosophy; Ethics; Religion | 8 |
| 12 Talk & evidence | Gossip; Journalism; Rumour; Testimony; Hearsay; Interview; Social media; Advertising | 8 |
| 13 Built & moved | Warfare; Strategy; Logistics; Navigation; Surveying; Architecture; Construction; Manufacturing; Transport; Aviation; Maritime; Rail; Traffic | 13 |
| 14 Emergencies & industry | Emergency services; Disaster response; Energy; Utilities; Mining; Forestry; Astronautics | 7 |
| 15 Checks & standards | Survey research; Polling; Audit; Compliance; Quality control; Standards; Certification | 7 |
| **Total** | **128 domains across 15 families** | **128** |

#### Stable domain identifiers

The following ID assignment is part of the ratified v1.0.0 baseline and is generated from the catalogue order above.

| Family ID | Family | Domain ID | Domain |
|---|---|---|---|
| FAM-01 | Math & logic | DOM-001 | Arithmetic |
| FAM-01 | Math & logic | DOM-002 | Algebra |
| FAM-01 | Math & logic | DOM-003 | Geometry |
| FAM-01 | Math & logic | DOM-004 | Calculus |
| FAM-01 | Math & logic | DOM-005 | Statistics |
| FAM-01 | Math & logic | DOM-006 | Probability |
| FAM-01 | Math & logic | DOM-007 | Number theory |
| FAM-01 | Math & logic | DOM-008 | Logic |
| FAM-02 | Physical science | DOM-009 | Physics |
| FAM-02 | Physical science | DOM-010 | Chemistry |
| FAM-02 | Physical science | DOM-011 | Astronomy |
| FAM-02 | Physical science | DOM-012 | Astrophysics |
| FAM-02 | Physical science | DOM-013 | Cosmology |
| FAM-02 | Physical science | DOM-014 | Geology |
| FAM-02 | Physical science | DOM-015 | Seismology |
| FAM-02 | Physical science | DOM-016 | Meteorology |
| FAM-02 | Physical science | DOM-017 | Oceanography |
| FAM-02 | Physical science | DOM-018 | Climatology |
| FAM-03 | Life & health | DOM-019 | Biology |
| FAM-03 | Life & health | DOM-020 | Medicine |
| FAM-03 | Life & health | DOM-021 | Anatomy |
| FAM-03 | Life & health | DOM-022 | Pharmacology |
| FAM-03 | Life & health | DOM-023 | Genetics |
| FAM-03 | Life & health | DOM-024 | Ecology |
| FAM-03 | Life & health | DOM-025 | Veterinary |
| FAM-03 | Life & health | DOM-026 | Botany |
| FAM-03 | Life & health | DOM-027 | Zoology |
| FAM-03 | Life & health | DOM-028 | Microbiology |
| FAM-03 | Life & health | DOM-029 | Public health |
| FAM-03 | Life & health | DOM-030 | Epidemiology |
| FAM-03 | Life & health | DOM-031 | Nutrition |
| FAM-04 | Measurement & forensics | DOM-032 | Metrology |
| FAM-04 | Measurement & forensics | DOM-033 | Measurement science |
| FAM-04 | Measurement & forensics | DOM-034 | Forensics |
| FAM-04 | Measurement & forensics | DOM-035 | Ballistics |
| FAM-04 | Measurement & forensics | DOM-036 | Toxicology |
| FAM-04 | Measurement & forensics | DOM-037 | Pathology |
| FAM-05 | Law & order | DOM-038 | Law |
| FAM-05 | Law & order | DOM-039 | Contracts |
| FAM-05 | Law & order | DOM-040 | Statute |
| FAM-05 | Law & order | DOM-041 | Evidence law |
| FAM-05 | Law & order | DOM-042 | Criminology |
| FAM-05 | Law & order | DOM-043 | Policing |
| FAM-05 | Law & order | DOM-044 | Intelligence |
| FAM-06 | Money | DOM-045 | Finance |
| FAM-06 | Money | DOM-046 | Accounting |
| FAM-06 | Money | DOM-047 | Economics |
| FAM-06 | Money | DOM-048 | Markets |
| FAM-06 | Money | DOM-049 | Insurance |
| FAM-06 | Money | DOM-050 | Tax |
| FAM-06 | Money | DOM-051 | Banking |
| FAM-07 | Engineering & computing | DOM-052 | Engineering |
| FAM-07 | Engineering & computing | DOM-053 | Civil |
| FAM-07 | Engineering & computing | DOM-054 | Mechanical |
| FAM-07 | Engineering & computing | DOM-055 | Electrical |
| FAM-07 | Engineering & computing | DOM-056 | Software |
| FAM-07 | Engineering & computing | DOM-057 | Computer science |
| FAM-07 | Engineering & computing | DOM-058 | Data |
| FAM-07 | Engineering & computing | DOM-059 | Networking |
| FAM-07 | Engineering & computing | DOM-060 | Security |
| FAM-07 | Engineering & computing | DOM-061 | Robotics |
| FAM-07 | Engineering & computing | DOM-062 | Automation |
| FAM-07 | Engineering & computing | DOM-063 | Telecommunications |
| FAM-08 | Language & arts | DOM-064 | Linguistics |
| FAM-08 | Language & arts | DOM-065 | Grammar |
| FAM-08 | Language & arts | DOM-066 | Translation |
| FAM-08 | Language & arts | DOM-067 | Literature |
| FAM-08 | Language & arts | DOM-068 | Poetry |
| FAM-08 | Language & arts | DOM-069 | Music |
| FAM-08 | Language & arts | DOM-070 | Art |
| FAM-08 | Language & arts | DOM-071 | Film |
| FAM-08 | Language & arts | DOM-072 | Photography |
| FAM-08 | Language & arts | DOM-073 | Dance |
| FAM-09 | Time & place | DOM-074 | History |
| FAM-09 | Time & place | DOM-075 | Archaeology |
| FAM-09 | Time & place | DOM-076 | Palaeontology |
| FAM-09 | Time & place | DOM-077 | Genealogy |
| FAM-09 | Time & place | DOM-078 | Geography |
| FAM-09 | Time & place | DOM-079 | Cartography |
| FAM-09 | Time & place | DOM-080 | Demography |
| FAM-10 | Everyday & body | DOM-081 | Agriculture |
| FAM-10 | Everyday & body | DOM-082 | Cooking |
| FAM-10 | Everyday & body | DOM-083 | Sport |
| FAM-10 | Everyday & body | DOM-084 | Coaching |
| FAM-10 | Everyday & body | DOM-085 | Physical training |
| FAM-11 | Mind & society | DOM-086 | Psychology |
| FAM-11 | Mind & society | DOM-087 | Psychiatry |
| FAM-11 | Mind & society | DOM-088 | Sociology |
| FAM-11 | Mind & society | DOM-089 | Anthropology |
| FAM-11 | Mind & society | DOM-090 | Education |
| FAM-11 | Mind & society | DOM-091 | Philosophy |
| FAM-11 | Mind & society | DOM-092 | Ethics |
| FAM-11 | Mind & society | DOM-093 | Religion |
| FAM-12 | Talk & evidence | DOM-094 | Gossip |
| FAM-12 | Talk & evidence | DOM-095 | Journalism |
| FAM-12 | Talk & evidence | DOM-096 | Rumour |
| FAM-12 | Talk & evidence | DOM-097 | Testimony |
| FAM-12 | Talk & evidence | DOM-098 | Hearsay |
| FAM-12 | Talk & evidence | DOM-099 | Interview |
| FAM-12 | Talk & evidence | DOM-100 | Social media |
| FAM-12 | Talk & evidence | DOM-101 | Advertising |
| FAM-13 | Built & moved | DOM-102 | Warfare |
| FAM-13 | Built & moved | DOM-103 | Strategy |
| FAM-13 | Built & moved | DOM-104 | Logistics |
| FAM-13 | Built & moved | DOM-105 | Navigation |
| FAM-13 | Built & moved | DOM-106 | Surveying |
| FAM-13 | Built & moved | DOM-107 | Architecture |
| FAM-13 | Built & moved | DOM-108 | Construction |
| FAM-13 | Built & moved | DOM-109 | Manufacturing |
| FAM-13 | Built & moved | DOM-110 | Transport |
| FAM-13 | Built & moved | DOM-111 | Aviation |
| FAM-13 | Built & moved | DOM-112 | Maritime |
| FAM-13 | Built & moved | DOM-113 | Rail |
| FAM-13 | Built & moved | DOM-114 | Traffic |
| FAM-14 | Emergencies & industry | DOM-115 | Emergency services |
| FAM-14 | Emergencies & industry | DOM-116 | Disaster response |
| FAM-14 | Emergencies & industry | DOM-117 | Energy |
| FAM-14 | Emergencies & industry | DOM-118 | Utilities |
| FAM-14 | Emergencies & industry | DOM-119 | Mining |
| FAM-14 | Emergencies & industry | DOM-120 | Forestry |
| FAM-14 | Emergencies & industry | DOM-121 | Astronautics |
| FAM-15 | Checks & standards | DOM-122 | Survey research |
| FAM-15 | Checks & standards | DOM-123 | Polling |
| FAM-15 | Checks & standards | DOM-124 | Audit |
| FAM-15 | Checks & standards | DOM-125 | Compliance |
| FAM-15 | Checks & standards | DOM-126 | Quality control |
| FAM-15 | Checks & standards | DOM-127 | Standards |
| FAM-15 | Checks & standards | DOM-128 | Certification |

### 6.2 Domain and family classification

Classification MUST be deterministic under pinned ontology and classifier versions. It MUST consider the atomic claim's subject, relation, target, context and declared task type. It MUST NOT rely only on a keyword hit, and MUST NOT use the activation matrix to decide the domain.

If multiple domains materially apply, SPLIT the input into atomic claims where possible. If a claim remains genuinely ambiguous, mark it `UNRESOLVED_DOMAIN` and hold it. Do not select an arbitrary domain, assign multiple families to one atomic claim, or let a language model invent an activation profile.

### 6.3 Domain assignment — after PACK, before step 11

ARC ORC assigns each atomic claim its domain and family **after step 10 (PACK) and before step 11 (ORDER)**. This resolves the earlier timing conflict: PACK supplies the structured subject–predicate–object candidate and claim fields needed for classification. The classification operation is an ARC ORC controller checkpoint, not a 40th engine and not an additional firing position.

For Axi0mPr1me v1.0.0, this subject–predicate–object definition supersedes earlier draft wording that used SOURCE for the supplier/origin of a claim. Supplier, author, publisher and evidence-source information remains in external provenance metadata.

The classifier is pinned to a versioned ontology and classifier/ruleset. Its permitted inputs are:

1. the original raw input and exact source span for the claim;
2. the lossless derived representation created by CONVERT;
3. the parsed and resolved outputs of steps 05–10, including the ten-field candidate;
4. declared task type and supplied claim context;
5. the pinned domain ontology and classifier version.

The classifier MUST NOT use the 128 × 24 activation matrix to decide the domain, and MUST NOT use results from steps 11–34 to classify retroactively. It emits one domain/family decision, confidence/ambiguity data, classifier and ontology digests, and reason codes as an auxiliary controller event.

If the evidence supports more than one materially distinct claim, SPLIT must separate them where possible. If one atomic claim remains ambiguous, it receives `UNRESOLVED_DOMAIN` and is held. The system MUST NOT guess or assign multiple domains to one atomic claim.

A held claim does not receive a fabricated domain or matrix row. Its domain-dependent per-claim work is held with reason `CLAIM_HELD_UNRESOLVED_DOMAIN` until an authorised adjudication event and a new ARC run. The four universal mandatory middle-slot controls—ORDER (11), STATE (15), RULE (31) and CHECK (32)—still execute at run level using domain-independent contracts. They may record the held claim's ordering/hold state and structural/policy checks, but MUST NOT imply that the claim has been domain-classified or that domain-specific validation passed. ORDER MUST NOT allocate a committed-record SEQUENCE to a held claim. For other middle positions, held claims receive a per-claim `HELD` sub-result rather than a false domain-based SKIPPED decision. The run-level slot outcome is aggregated across claims; independent classified claims continue. LOG records each hold.

This decision replaces the earlier post-SPLIT/pre-READ proposal.

### 6.4 Family-to-engine activation matrix

The machine-readable activation matrix is a separate controlled artefact with 128 rows and 24 ordered middle-position columns (steps 11–34), giving 3,072 domain/position decisions. For every domain it MUST contain:

- permanent domain ID/name and exactly one family ID;
- exactly 24 ordered middle positions 11–34;
- a `FIRE`/`SKIP` eligibility decision for every middle position;
- the activation condition and field/claim scope;
- activation conditions, preconditions and approved skip reason codes; criticality is read from the separate 39-position table and is not set by the matrix;
- mode/claim-type, measurement, evidence and policy references;
- ruleset/ontology/matrix versions and content digest;
- approver identity, signature, approval date and revocation state.

The activation matrix is applied only after domain assignment. It cannot classify the domain. The 24 middle positions are never compacted or reordered. Steps 01–10 and 35–39 retain their fixed identities and positions; whether a particular position must fire is determined by the approved criticality table, not by an ad hoc matrix override.

A missing, incomplete, stale, unsigned, revoked or invalid matrix MUST block production domain-dependent dispatch and prevent a successful close. The 3,072 FIRE/SKIP values are not present in the source specification and are not invented here. Build and tests may use clearly labelled synthetic fixtures; production runs remain blocked until the complete matrix is populated, tested, approved and signed. The criticality table is separate and takes precedence where a matrix entry conflicts with mandatory or triggered conditional execution.

## 7. Calculation, logic, measurement and checks

### 7.1 OPERATE and CALCULATE

`OPERATE` applies one explicitly named operator. `CALCULATE` evaluates it using the declared arithmetic model. The primitive operators are `+`, `-`, `*` and `/`. Exponentiation, modulo, unit conversion, aggregation and domain-specific operations require separately declared, versioned rules.

- Use exact decimal/rational arithmetic where possible.
- Binary floating point is not authoritative for financial, measurement or evidential quantities.
- Division by zero, overflow, invalid dimensions, missing operands, unsupported operators and non-finite results fail closed.
- Rounding mode and precision MUST be declared before calculation and recorded in external metadata.
- Unit conversion requires a pinned conversion table and compatible dimensions.
- Operator, operands, units, ruleset version and result hash are external metadata.

### 7.2 Truth and reasoning

- MODE 0 uses the declared formal two-valued logic `{TRUE, FALSE}` for classical proof rules.
- MODE 1 uses `{TRUE, FALSE, UNKNOWN}` where evidence may be incomplete. `UNKNOWN` MUST NOT be coerced to TRUE or FALSE.
- DEDUCE returns only conclusions that follow from declared premises and sound rules.
- INFER is defeasible/likely reasoning; its result remains MODE 0.
- PREDICT creates MODE 0 output. Model, version, inputs, horizon, seed and calibration state are external metadata.
- WHY may test a declared causal model or intervention. Simulation is not proof of real-world causation.
- CONCLUDE assembles only supported upstream conclusions and retains uncertainty and conflict.

### 7.3 Quantity constraints

There is no global rule that MODE 1 quantities must be non-negative. CHECK applies the declared quantity kind's constraint. Counts and event totals are generally non-negative; temperature scales, elevation, signed changes, gains/losses and direction-dependent measurements may be negative. Ratios, probabilities, rates and percentages have their own bounded ranges.

Unknown quantity kinds, unapproved units or undefined constraints result in `UNRESOLVED`/hold, not an invented restriction.

### 7.4 RESULT versus OBSERVATION

The comparison method MUST be declared before measurement and bound to the domain, quantity type, method and ruleset. Permitted methods may include exact equality, explicitly permitted normalization, predeclared tolerance, interval/uncertainty comparison, or a versioned logical entailment/contradiction rule.

Tolerance MUST NOT be widened after a mismatch is observed. Overlapping uncertainty intervals do not automatically prove a claim. A match establishes consistency under the selected method; it does not by itself establish source authenticity, method validity or universal truth.

## 8. MODE 0 and MODE 1 — epistemic contract

### 8.1 Mode meanings

| Mode | Name | Definition |
|---|---|---|
| MODE 0 | Thought | Claim, model, hypothesis, plan, opinion, prediction, simulation or derivation not accepted as an empirically verified real-world claim under the applicable protocol. |
| MODE 1 | Reality | Claim submitted to and checked against real-world evidence/observation under the applicable domain rules; it may be verified, rejected or unresolved. |

MODE is immutable. MODE 1 means that the record entered the reality-verification protocol; it does not mean infallible certainty.

### 8.2 Claim-specific mode

A family is not a verdict. The atomic claim's epistemic type controls its initial mode.

- A mathematical derivation may be `PROVED0` under declared axioms without being a world observation.
- The existence and content of a report may be a MODE 1 claim if directly evidenced; the allegation inside it remains a separate claim.
- A song duration, document wording or artifact property may be checked as MODE 1 even when its broad family is language or art.
- A plan, forecast, hypothesis or opinion remains MODE 0 until a distinct record passes the reality protocol.
- A claim in a measurement-heavy family is not automatically MODE 1.

### 8.3 No silent promotion

A MODE 0 record is immutable. A verified outcome is a new MODE 1 record, linked to the earlier MODE 0 claim where applicable. A prediction that later matches an observation remains a prediction record; the observation/outcome is a separate record.

### 8.4 Verdict vocabulary

Verdicts are external metadata bound to record sequence and content hash.

| Mode | Verdict | Meaning |
|---|---|---|
| MODE 0 | SIMULATED0 | Model/simulation/guess not checked against reality. |
| MODE 0 | CONSISTENT0 | Internally consistent with declared premises/other thought records. |
| MODE 0 | PROVED0 | Formally follows from declared axioms/premises; not thereby a world observation. |
| MODE 1 | VERIFIED1 | Passed every applicable approved evidence, provenance, independence, quantity, cause and logging gate. |
| MODE 1 | REJECTED1 | Checked and rejected under the applicable evidence/rules. |
| Any | CONFLICT | Inconsistent with another identified record; conflict is retained, not deleted. |
| Any | UNRESOLVED | Information is insufficient, ambiguous, unavailable or untrusted. |
| MODE 0 | CONTESTED0 | Material contrary evidence or unresolved conflict affects a thought claim. |

`UNVERIFIED`, `SUPERSEDED`, `WITHDRAWN`, `REOPENED`, `HELD` and `REVOKED` are workflow/record/receipt states where defined. They are not additional modes or verdicts.

### 8.5 Promotion restriction

Only a new MODE 1 record can receive `VERIFIED1`, and only after all seven approved promotion gates pass. A MODE 0 record cannot be relabelled in place. A held claim is never a successfully processed claim and MUST NOT produce `VERIFIED1`.

### 8.6 Claim and evidence lifecycle

Lifecycle state is separate from mode, verdict and run status.

- Claim workflow: `RECEIVED` → `PROCESSING` → (`HELD` or `ASSESSED`) → `CLOSED`.
- Record lifecycle: `CURRENT` → `SUPERSEDED` or `WITHDRAWN`. A historical record is never edited in place.
- Evidence receipt lifecycle: `PENDING` → `VALID`, `REJECTED`, `EXPIRED` or `REVOKED`.
- A held claim can move to `ASSESSED` only through an authorised, signed adjudication event. The original hold event remains in history.
- Reopening a closed claim creates a new workflow instance linked to the prior one; it does not rewrite the prior result.

Every transition is append-only, includes actor/authority, timestamp, reason, previous state and policy version, and is validated against the lifecycle transition table. `LIKELY` may be used in explanatory text, but it is not a controlled verdict or lifecycle state.

## 9. Seven-gate MODE 0 → MODE 1 promotion protocol

The gates are sequential at the protocol level and may be fulfilled across multiple ARC runs. They do not reorder the canonical 39 positions.

| Gate | Requirement | Canonical engine | Required receipt/evidence |
|---:|---|---|---|
| 1 — Evidence | A real retrievable observation/artifact exists. | PROVE (008) | Source bytes, source identity, acquisition metadata, source hash and integrity proof. |
| 2 — Match | Evidence supports/refutes the exact claim under a predeclared comparison method. | CHECK (032) | Claim-bound assessment, method, result and evidence references. |
| 3 — Independence | Checker/reviewer and source group satisfy the approved independence policy. | CHECK (032) | Signed reviewer identity, key ID, scope and source-independence assessment. |
| 4 — Amount | Quantity type, sign/range, units, precision and uncertainty satisfy domain rules. | CHECK (032) | Quantity validation receipt and ruleset version. |
| 5 — Cause | CAUSE is NONE or a valid earlier record; asserted causal relation is appropriately supported. | LINK (007) | Earlier sequence existence/hash binding and causal/provenance classification. |
| 6 — New record | A separate MODE 1 ten-field candidate is packed and linked to the original. | PACK (014) | Candidate hash, parent claim reference and promotion manifest. |
| 7 — Logged | Candidate is atomically committed; logs, roots and checkpoint are verified. | LOG (038) | Ledger receipt, event/character chain heads, Merkle inclusion and signed checkpoint. |

### 9.1 Coexistence with the fixed firing order

The seven gates are a cross-run state machine. Evidence capture uses PROVE at position 30 and CHECK at 32; cause validation uses LINK at 18; candidate packing uses PACK at 10; final durable commit uses LOG at 35. Other positions retain their canonical positions and have explicit outcomes. A later receipt cannot retroactively justify an earlier commit.

### 9.2 Receipt binding and replay prevention

Every receipt MUST bind at least: unique receipt ID, original claim hash, candidate hash where applicable, sequence references, source artifact hash, method/ruleset version, issuer principal, key ID, issue/expiry time, revocation status, reviewer independence declaration where relevant and signature. A receipt cannot be transferred to a different claim, changed evidence, changed ruleset or candidate. A plain SHA-256 digest is not an authenticated signature.

### 9.3 Promotion failure

Any failed, expired, revoked, mismatched, replayed or unverifiable receipt blocks promotion. The source MODE 0 record remains unchanged. A failure/hold reason is recorded as external metadata. No `VERIFIED1` is allowed on the basis of missing evidence, an untrusted reviewer, unresolved domain, unresolved cause or unresolved link registry.

## 10. Fifteen-family mode-entry guidance

These are intake examples, not family-level mode assignments.

| Family | Common MODE 0 cases | Common MODE 1 cases | Evidence direction |
|---|---|---|---|
| Math & logic | Conjectures, calculations, formal derivations | Existence/content of proof artifacts; real measured inputs | Formal proof for PROVED0; empirical receipts for real inputs/outputs. |
| Physical science | Hypotheses, models, predictions | Measurements and observed events | Traceable method, calibration and uncertainty. |
| Life & health | Hypotheses, possibilities, proposed interventions | Direct observations/tests and documented events | Appropriate independent source/test and recency policy. |
| Measurement & forensics | Interpretations and reconstructions | Measurements, artifacts and examination results | Preserved artifact, acquisition chain, method and calibration. |
| Law & order | Allegations, interpretations, theories | Existence/content of court or official records | Primary evidence, authority, jurisdiction and effective dates. |
| Money | Forecasts, estimates, proposed transactions | Settled transaction/reconciled account event | Transaction identifiers, source ledger and reconciliation. |
| Engineering & computing | Designs, hypotheses, predicted behaviour | Test result on identified build/configuration | Build hash, test environment, repeatable independent result. |
| Language & arts | Interpretation, opinion, critique | Exact wording, duration, documented artifact properties | Exact artifact evidence; interpretation remains opinion. |
| Time & place | Historical theories and interpretations | Dated primary document or physical find | Provenance, dating method, custody and corroboration. |
| Everyday & body | Plans, estimates, opinions | Direct observed/measured events | Direct observation, source and conditions. |
| Mind & society | Theories, hypotheses, recommendations | Properly recorded survey/observation results | Sampling, method, consent and independent checking. |
| Talk & evidence | Rumour and unverified allegation | Existence of report/interview/post itself | Verify the artifact, not the story it contains. |
| Built & moved | Plans, simulations, forecasts | As-built/as-operated records and observed movement | As-built artifact, event log, inspection evidence. |
| Emergencies & industry | Forecasts and hypothetical scenarios | Actual logged event/measurement | Contemporaneous log, source, timestamp and corroboration. |
| Checks & standards | Assumptions and proposed controls | Actual test/audit/certification result | Versioned criteria, complete result and competent authority. |

## 11. Intelligence layer — no extra fields or engines

| Function | Fields | Canonical engines | Rule |
|---|---|---|---|
| Long-term memory | All ten | LOG (038), KNOW (039) | Append-only records; prior versions retained; hash/Merkle anchored. |
| Working memory | All ten | STATE (036) | Bounded to one active ARC run; closed at run end; digest retained where policy requires. |
| Context memory | LOCATION, SOURCE | PLACE (010), TRACE (006) | Explicitly linked context; inferred context is not treated as fact. |
| Learning | RESULT, OBSERVATION | CHANGE (005), KNOW (039) | Append corrected/new version; never overwrite. |
| Opinion | RESULT | INFER (026) | MODE 0 with uncertainty label; no silent promotion. |
| Self-evaluation | RESULT, OBSERVATION | CHECK (032), AGREE (033), CLASH (034) | Check applicable ledger scope; retain and surface conflicts. |
| Reasoning | All ten | COMPARE, DIFFER, CALCULATE, DEDUCE, INFER, WHY | Apply versioned rules; preserve premises and derivation links. |
| Prediction | RESULT | PREDICT (028) | Always MODE 0 until a separate outcome observation exists. |
| Context awareness | LOCATION, SOURCE, MODE | PLACE (010) | Read context before any state-changing action. |

### 11.1 Determinism

Given identical raw input bytes, canonical input identity/idempotency key, ledger snapshot, sequence allocation, arrival metadata, domain/matrix versions, engine implementations/configuration, ruleset, receipts, policy, environment and clock inputs, Axi0mPr1me is intended to produce the same canonical outputs and event decisions.

Wall-clock time, random identifiers, unpinned models, mutable external sources and changing ledger state are explicit inputs, not magically deterministic. Repeating the same idempotency key and input hash returns the existing result rather than creating a duplicate. Reusing the key with different bytes is rejected.

### 11.2 Learning and forgetting

Learning is versioned append-only correction. Supersession records identify the new record, old record and reason. Retrieval may be restricted under an approved retention policy, but audit events are not silently deleted or rewritten. Legal retention/deletion exceptions require a separate approved, auditable process and MUST NOT be misrepresented as ordinary append-only retention.

## 12. Lossless intake, character integrity, event chains and Merkle proofs

“Tamper-proof” is not an absolute claim. This specification requires tamper evidence and independent verification under a protected key/replica/anchor model. An attacker controlling every key, machine, replica and trust anchor may defeat that model; this residual risk must be disclosed.

### 12.1 Raw input preservation

RECEIVE preserves exact original bytes before parsing, normalization or whitespace change. The raw artifact is immutable and identified by a content hash. CONVERT creates a derived representation, records converter/version and input/output hashes, and proves the required round-trip relation. SPLIT records exact byte spans and, for valid Unicode, character spans for each child, linked to the parent artifact hash.

Invalid UTF-8 is preserved as original bytes. A diagnostic decoded view may be produced but is not the original. No lossy replacement character may be substituted into the preserved source.

### 12.2 Raw-byte hash and character chain

For each raw artifact:

- compute `RAW_BYTES_HASH = SHA256(exact_raw_bytes)`;
- record byte length and declared media/encoding metadata;
- for valid Unicode text, emit a character-chain entry for each Unicode scalar value in original order;
- preserve line endings and do not normalize the raw stream;
- bind run ID, input ID, zero-based index, code point, exact UTF-8 bytes, previous hash and current hash;
- calculate the chain with domain separation, for example `H("AXI0MPR1ME-CHAR-v1\0" || run_id || input_id || index || codepoint || utf8_bytes || previous_hash)`.

Insertion, deletion, substitution, reordering, line-ending change and truncation MUST cause verification failure. Byte integrity and character integrity are checked independently. For non-text bytes, the byte-level integrity chain is authoritative; no character sequence is invented.

### 12.3 Event hash chain

Each ARC event is canonicalized and hashed with domain separation. Its payload binds event type, run ID, step number when applicable, engine identity, implementation version, field scope, outcome, activation decision, input/output state hashes, request/result hashes, referenced log IDs, ruleset/matrix IDs, timestamp metadata and previous-event hash.

`EVENT_HASH = SHA256("AXI0MPR1ME-EVENT-v1\0" || PREVIOUS_EVENT_HASH || CANONICAL_EVENT_BYTES)`.

The event chain covers ARC_OPEN, all 39 step positions, auxiliary controller/per-claim events and ARC_CLOSE in the declared canonical order. Step position is part of the payload. Reordering or deleting a required event breaks verification.

### 12.4 Merkle trees

Maintain separate domain-separated Merkle trees for:

1. canonical ten-field record leaves;
2. ARC/engine event leaves;
3. source/raw-artifact leaves and character-stream roots;
4. evidence, review and promotion receipt leaves.

The algorithm MUST specify leaf/internal-node prefixes, canonical ordering, odd-node/tree-shape rule, sequence range, version and inclusion-proof verification. An RFC 6962-style tree hash or equivalently documented construction may be used. Implementations MUST NOT improvise tree-shape or duplicate-last rules between releases.

A Merkle proof establishes inclusion relative to a root. It does not establish semantic truth or source authenticity.

### 12.5 Signed checkpoints and external anchoring

A checkpoint binds ledger ID, schema/algorithm versions, sequence/event ranges, previous checkpoint hash, event-chain head, character-chain heads, record/artifact/receipt Merkle roots, ARC close hash, time metadata and signing key ID.

The checkpoint MUST be digitally signed by a protected signing key and copied to an independently controlled append-only/WORM or equivalent trust anchor. The public-key registry, rotation, revocation and historical key status must be retained. Without a trusted signature and external anchor, the system may claim hash-chain/Merkle tamper evidence only, not resistance to privileged full-history rewrite.

### 12.6 Concurrency, durability and portability

Sequence allocation, event append, engine-log append and canonical record commit MUST be transactionally serialized. A cross-platform lock/transaction primitive with documented crash behaviour is required. The implementation MUST NOT silently omit interprocess locking on Windows. Every durable append is flushed and read back; recovery distinguishes incomplete writes from committed rows and cannot create a phantom success.

## 13. Evidence, provenance, reviewer identity and trust

### 13.1 Evidence receipt

An evidence receipt binds:

- unique evidence/receipt ID and source artifact hash;
- content/character-chain reference and artifact Merkle proof;
- exact claim hash and relevant quote/span/field reference;
- source identity, canonical locator and acquisition method;
- authority classification and trusted registry version;
- acquisition time, publication/effective time and maximum-age rule where applicable;
- independence group and origin lineage;
- registered method such as `EXACT_SPAN`, `STRUCTURED_FIELD`, `HUMAN_REVIEW` or another approved method;
- semantic result: `SUPPORTS`, `REFUTES`, `INSUFFICIENT`, `CONFLICT` or `UNRESOLVED`;
- issuer principal, signing key ID, signature, receipt hash and revocation state.

A digest or caller-supplied `intact=true` is not proof. Evidence bytes must be read, hashed, claim-bound and checked against trusted method/metadata rules.

### 13.2 Evidence-method limits

The system MUST NOT claim general natural-language entailment when it only has exact-span or narrow structured-field methods. Unsupported methods return `INSUFFICIENT`/`NEEDS_REVIEW`. Model-assisted assessment is advisory and cannot independently issue VERIFIED1. Human review binds to exact claim/source digests, method and reviewer signature.

Publisher, authority, independence group and date metadata are not self-authenticating. They require a trusted registry, authenticated acquisition, trusted attestation or other declared verification. Different URLs or organization names do not automatically establish independent sources.

### 13.3 Independent reviewer

A reviewer is independent only if authenticated by a trusted cryptographic identity, authorized for the domain/review, not the claim author/evidence producer under the approved identity policy, not using the same signing principal/key as the author, and separately evaluated for source-origin independence. The signed review binds exact candidate, claim and evidence digests.

A reviewer label or non-empty string is not authentication. A hash of a review receipt is not a digital signature.

### 13.4 Provenance versus CAUSE

Source lineage, evidence links, data dependencies, derivation references and causal assertions are separate relationship types. Only a declared causal predecessor may populate CAUSE. An evidence source, citation or workflow dependency MUST NOT be inserted into CAUSE merely because it is linked to the claim.

## 14. Security model and threat controls

The system is designed to detect accidental corruption, untrusted input, replay, partial writes, unauthorized promotion, silent record mutation and post-checkpoint tampering. It cannot guarantee security when all privileged identities, keys, hosts, replicas and anchors are compromised.

Required controls:

1. **Authentication:** authenticated operator, reviewer, engine and release-signing principals.
2. **Authorization:** least-privilege scopes for intake, evidence, approval, promotion, actions, key management and audit.
3. **Separation of duties:** the claim author cannot approve their own MODE 0→MODE 1 promotion.
4. **Signed receipts:** source, review and promotion receipts use trusted signatures, not self-hashes alone.
5. **Replay prevention:** unique receipt/run IDs, input idempotency keys, sequence reservation and expiry/revocation checks.
6. **Append-only history:** correction uses new record/version and supersession event.
7. **Integrity:** raw-byte digest, character chain, per-engine logs, global event chain and Merkle roots.
8. **External anchor:** signed checkpoints outside the writable ledger's trust boundary.
9. **Concurrency:** cross-platform transactional locking and durable atomic writes.
10. **Confidentiality:** encryption in transit/at rest; secrets and private keys never appear in record fields, logs or source files.
11. **Input safety:** path confinement, safe parsing, no execution of inspected input, bounded parsing and resource limits.
12. **Audit:** every state-changing/security-relevant action records actor, policy, request and result.
13. **Recovery:** backups, signed checkpoints, restore verification and documented key-compromise response.
14. **Fail closed:** missing keys, invalid signatures, stale/revoked receipts, bad hashes, missing chain entries or mismatched registries block success/promotion.

Cryptographic algorithms are versioned. Algorithm migration creates new signed checkpoints and preserves old proof material; it does not rewrite old record content.
## 15. ARC ORC — canonical dispatcher and lifecycle

ARC ORC is the sole controller authorized to open, dispatch, verify and close a canonical run. It MUST derive the result from persisted evidence, not an in-memory flag or arbitrary caller-supplied plan.

### 15.1 Responsibilities and sequencing

ARC ORC MUST apply a two-stage validation sequence. Static request and artefact checks occur before ARC_OPEN. Claim-specific domain assignment occurs only after PACK at step 10 and before ORDER at step 11.

Every request MUST declare an execution profile: `PRODUCTION` or `TEST_ONLY`. This profile is an authority-controlled environment boundary, not a caller-selectable way to bypass production checks. `PRODUCTION` requires the complete signed, current and trusted controlled-artefact set. `TEST_ONLY` may use explicitly marked synthetic fixtures and test doubles only inside an isolated test namespace/store. A TEST_ONLY run MUST identify every fixture in its envelope and events, MUST NOT write to the canonical production ledger, MUST NOT allocate a production SEQUENCE, MUST NOT create a production MODE 1 record, and MUST NOT produce `VERIFIED1`. A test fixture, test key, simulated signature or synthetic matrix MUST never be accepted as a production artefact.

**Pre-open validation — no run exists yet.** Before allocating a run ID or persisting ARC_OPEN, ARC ORC MUST:

1. validate request syntax, request schema, execution mode, caller identity, authorisation, idempotency key and input-envelope boundaries;
2. validate the exact record/schema versions and the canonical 39-engine identity/position registry;
3. validate the complete one-to-one 39-entry engine binding manifest and adapter contracts for the declared profile; a TEST_ONLY manifest may bind only isolated fixture engines and MUST be rejected in PRODUCTION;
4. for PRODUCTION, verify that the signed 128-domain/15-family ontology and classifier artefacts are present, current, structurally valid and trusted; for TEST_ONLY, verify a schema-valid synthetic ontology/fixture set marked non-production;
5. for PRODUCTION, verify the complete signed 39-position criticality artefact and 128 × 24 activation matrix, including signer authority, effective dates, schema versions, digests and non-revoked/current status; for TEST_ONLY, accept only isolated synthetic fixtures that cannot be promoted or used by production dispatch;
6. verify every other controlled artefact required by the request, including applicable vocabularies, evidence policies and authority/key configuration, under the declared profile; and
7. reject the request before opening a run if any mandatory check for that profile fails.

A pre-open rejection MUST produce a typed system-level diagnostic with `phase=PRE_OPEN`, `arc_open=false` and `canonical_mutation=false`. It is not an ARC run, has no 41-slot lifecycle, receives no ARC run status, and MUST NOT allocate a permanent record SEQUENCE. The diagnostic may be retained in the separately governed operational audit journal. The absence of that journal MUST NOT convert rejection into success.

Every such diagnostic MUST be written, when journalling is available, under the separate operational namespace `OPS/PREOPEN` with `event_type=PRE_OPEN_REJECTED` and a unique `diagnostic_id` beginning `PREOPEN-`. It MUST NOT contain or allocate an `arc_run_id`. Every opened ARC run MUST use an `arc_run_id` beginning `ARC-`. The prefixes and namespaces are disjoint; validators MUST reject prefix crossover, identifier collision or an attempt to represent a `PREOPEN-` diagnostic as `ARC_OPEN`, an ARC run, or an UNSEALED run.

**Post-preflight run opening and execution.** Only after preflight succeeds may ARC ORC:

1. allocate a unique run ID and bind the raw-input hash, ledger snapshot, idempotency key, schema/ruleset versions and exact controlled-artefact IDs/digests;
2. persist ARC_OPEN and read it back;
3. re-verify the exact pinned artefact bytes and trust state before step 01, preventing a time-of-check/time-of-use substitution;
4. dispatch only positions 01–39 in canonical order, representing each position exactly once in the expected lifecycle manifest;
5. resolve every FIRED position to the exact approved implementation identity/version and enforce its input, field-scope, precondition and state-transition contract;
6. bind logs, input/output hashes, receipts and per-claim decisions to the current ARC ID, claim and slot;
7. after step 10 PACK has completed and before step 11 ORDER begins, classify each atomic claim, bind its verified domain/family and selected matrix row, or place it in `HELD` when classification is unresolved; and
8. verify the complete persisted lifecycle, chains, proofs, receipts and close evidence, persist/read back ARC_CLOSE_AND_VERIFY, and return only the independently derived persisted outcome.

A controlled-artefact or trust failure discovered after ARC_OPEN is a run-level fail-closed condition: ARC ORC MUST stop further execution, record remaining positions as ABORTED where persistence remains trustworthy, and attempt a verifiable failure close. If that close cannot be persisted and independently verified, the run is UNSEALED. Domain assignment remains after PACK and before ORDER; it MUST NOT be performed during pre-open validation or moved to an earlier firing position.

### 15.2 Required lifecycle positions and event structure

Every opened ARC run has an expected 41-position top-level lifecycle layout:

- one `ARC_OPEN`;
- 39 step positions, exactly `01` through `39` in order;
- one `ARC_CLOSE_AND_VERIFY`.

The count 41 refers to the expected top-level lifecycle layout, not the total number of event-chain records. Auxiliary controller events, domain decisions, per-claim results, evidence receipts, per-field sub-invocations and security events may add event-chain records. They MUST be typed, linked to the run/claim/slot, and MUST NOT be counted as extra canonical lifecycle positions.

A validly sealed run MUST contain exactly 41 persisted and independently verified top-level lifecycle positions: ARC_OPEN, all 39 canonical positions, and ARC_CLOSE_AND_VERIFY. The 41-position layout is an expectation for every opened run, not a claim that every attempted run closes successfully. An UNSEALED run has an incomplete or invalid lifecycle and MUST NOT be reported as having 41 valid lifecycle events. A missing, corrupt, incomplete or untrusted close attempt does not satisfy ARC_CLOSE_AND_VERIFY and MUST NOT be counted as the valid 41st event. Any bytes from an invalid close attempt MUST be retained as separate auxiliary recovery evidence, not represented as a valid close event. A validly persisted FAILED or PARTIAL run still has all 41 verified lifecycle positions.

`ARC_OPEN` binds run ID, input identity/hash, idempotency key, mode, claim references, domain/family status, classifier and matrix versions/digests, schema version, engine registry digest, ruleset/policy versions, sequence reservation, prior checkpoint/root references and controller version.

The bound run ID MUST be stored as `arc_run_id` and MUST use the `ARC-` namespace defined in §15.1. It is distinct from any operational diagnostic ID.

Each step record binds step number, canonical engine ID/name, implementation binding/version, activation and criticality decision, one slot outcome, approved skip/failure reason, ordered field/per-claim sub-decisions, before/after state hashes, input/output hashes, log IDs/hashes and event-chain references.

`ARC_CLOSE_AND_VERIFY` binds the 39 outcomes, fired/skipped/failed/aborted counts, final status, final state hash, log references, ledger head, character-chain heads, event-chain head, Merkle roots/proofs, receipt references, checkpoint signature/key ID and verification result.

### 15.3 Dispatch algorithm

```text
PREFLIGHT_VERIFY_REQUEST_IDENTITY_AUTHORIZATION_SCHEMA_AND_EXECUTION_PROFILE()
if execution_profile == PRODUCTION:
    PREFLIGHT_VERIFY_SIGNED_ONTOLOGY_39_BINDINGS_CRITICALITY_MATRIX_AND_TRUST()
else if execution_profile == TEST_ONLY:
    PREFLIGHT_VERIFY_ISOLATED_SYNTHETIC_FIXTURES_AND_TEST_DOUBLES()
    ASSERT_NO_ACCESS_TO_PRODUCTION_LEDGER_OR_PROMOTION()
else:
    REJECT_UNKNOWN_EXECUTION_PROFILE()
if preflight_failed:
    WRITE_PRE_OPEN_DIAGNOSTIC(namespace="OPS/PREOPEN", event_type="PRE_OPEN_REJECTED", diagnostic_id="PREOPEN-<opaque-unique-token>", arc_run_id=null)
    RETURN_REJECTED_WITHOUT_ARC_OPEN_OR_CANONICAL_MUTATION()

arc_run_id := ALLOCATE_ARC_RUN_ID(prefix="ARC-")
run_envelope := BIND_ARC_RUN_ENVELOPE(arc_run_id, INPUT_LEDGER_SNAPSHOT, IDEMPOTENCY_KEY, EXECUTION_PROFILE, EXACT_ARTEFACT_DIGESTS)
OPEN_AND_PERSIST(run_envelope)
VERIFY_READBACK(ARC_OPEN)
REVERIFY_EXACT_PINNED_ARTEFACT_BYTES_AND_TRUST_STATE()
if pinned_artefact_reverification_failed:
    STOP_AND_ATTEMPT_VERIFIABLE_FAILURE_CLOSE()
    RETURN_PERSISTED_FAILED_OR_UNSEALED_OUTCOME()

state := initial_state_hash
mandatory_failure := false

for step in 01..39:
    if step == 11:
        assert step_10_PACK_is_persisted_and_verified
        for atomic_claim in run_claims:
            CLASSIFY_DOMAIN_AFTER_PACK_BEFORE_STEP_11(atomic_claim)
            if classification is unresolved or ambiguous:
                mark atomic_claim HELD with CLAIM_HELD_UNRESOLVED_DOMAIN
                do not look up or invent a domain-matrix row
            else:
                bind the approved domain and family
                bind and validate the exact signed 24-position profile for that domain
                if the required signed row is absent, invalid or inconsistent:
                    trigger a run-level fail-closed controller condition

    binding := CANONICAL_BINDING[step]
    criticality := SIGNED_CRITICALITY_TABLE[step]
    per_claim_results := []

    if mandatory_failure or controller_stop_condition:
        run_level_outcome := ABORTED
    else:
        for atomic_claim in run_claims:
            if atomic_claim is HELD and step not in {11, 15, 31, 32}:
                per_claim_results.append(HELD(CLAIM_HELD_UNRESOLVED_DOMAIN))
                continue
            if atomic_claim is HELD and step in {11, 15, 31, 32}:
                evaluate only the domain-independent control contract
                retain the claim-level HELD state
                continue
            activation := SIGNED_DOMAIN_PROFILE[atomic_claim.domain][step]
            evaluate trigger, activation and preconditions
            execute or record a reasoned per-claim skip
            append the per-claim result

        run_level_outcome := AGGREGATE_SLOT(step, criticality, per_claim_results)
        if a mandatory/triggered-conditional failure occurred:
            mandatory_failure := true

    APPEND_AND_VERIFY_SLOT_EVENT(step, run_level_outcome, per_claim_results,
                                 state, output_state, logs)
    state := output_state

VERIFY_ALL_39_POSITIONS_AND_AUXILIARY_EVENT_REFERENCES()
VERIFY_CLAIM_RESULTS_AND_APPLY_AGGREGATION_RULES()
VERIFY_CLOSE_INTEGRITY_AND_SEAL()
DERIVE_EXECUTION_OUTCOME_FROM_PERSISTED_EVIDENCE()
PERSIST_AND_READBACK_ARC_CLOSE_AND_VERIFY()
RETURN_PERSISTED_OUTCOME()
```

A caller-supplied plan MUST NOT replace the canonical list. A sub-plan may provide inputs or ordered field/claim work only when validated against the fixed binding table, approved matrix and policy. The domain-classification operation in this algorithm is an auxiliary controller event between the completed step 10 slot and the step 11 slot; it is not a 40th engine or a firing position.

### 15.4 Per-claim decisions and run-level aggregation

A run may contain one or more atomic claims. Each claim has a stable claim ID, source span, parent/child links, domain decision, ten-field candidate/record reference, per-claim slot results, evidence links, verdict/workflow state and reason codes. `HELD` is a per-claim workflow/sub-result, not a fifth run-level slot outcome. These are sub-decisions, not extra firing positions.

Each canonical step still has exactly one run-level slot outcome. The aggregation rule is deterministic:

1. Evaluate applicability and outcome for each claim independently.
2. If any claim fails a MANDATORY or triggered CONDITIONAL operation, the slot outcome is `FAILED` and ARC ORC begins run-stopping failure handling.
3. If all affected claims are aborted because an earlier run-stopping failure occurred, the slot outcome is `ABORTED`.
4. If any claim fails an OPTIONAL operation, the slot outcome is `FAILED`; the run becomes PARTIAL if integrity remains trustworthy and no mandatory control is compromised.
5. Otherwise, if at least one eligible claim fired the engine successfully, the slot outcome is `FIRED`; claim-level skipped and held results remain attached to the slot event.
6. Otherwise, if no claim was eligible to fire and all per-claim results are skipped or held, the slot outcome is `SKIPPED`, with the complete per-claim reason list. The aggregate reason distinguishes `ALL_CLAIMS_SKIPPED` from `ALL_CLAIMS_HELD_OR_NOT_APPLICABLE`.

A held claim is not a run-stopping failure. Its domain-dependent per-claim operations remain `HELD`; the four universal mandatory controls at positions 11, 15, 31 and 32 still execute at run level and preserve its hold/structural state. Independent classified claims may continue. A mandatory/conditional failure is run-stopping: remaining run-level slots are ABORTED in canonical order. An OPTIONAL failure does not stop unrelated processing unless it compromises integrity, security or a mandatory control.

A claim may end with a terminal verdict of `VERIFIED1`, `REJECTED1`, `PROVED0`, `CONSISTENT0`, `SIMULATED0`, `CONTESTED0`, `CONFLICT` or `UNRESOLVED`. A terminal `UNRESOLVED` verdict means the assessment is finished but inconclusive; it does not by itself make the run PARTIAL. A claim in `HELD` has not reached a terminal assessment and therefore satisfies the single run-level PARTIAL predicate defined in §15.6; it does not create an additional status transition.

This algorithm is the ratified v1.0.1 aggregation baseline and is to be implemented with explicit test vectors for mixed claims, mixed skips, optional failure, mandatory failure, held claims, duplicate claims and empty/inapplicable claim sets.

### 15.5 Close-record integrity and seal verification

Before a close is trusted, ARC ORC MUST re-read persisted data and independently recompute:

- ARC_OPEN hash and input binding;
- all 39 unique, ordered position identities;
- exact step/engine mapping and implementation versions;
- no missing, duplicate, reordered or extra canonical step positions;
- correct slot outcome and valid skip/failure/abort reason;
- every fired engine log's ownership by this ARC/claim/slot;
- field/claim sub-decision linkage and state hashes;
- raw-byte, character and event chains;
- record/artifact/evidence/receipt Merkle proofs;
- receipt signatures, claim binding, reviewer identity, expiry and revocation;
- signed domain profile, criticality table and binding manifest;
- final status derivation from persisted outcomes;
- checkpoint signature and external anchor acknowledgement where required.

A close is trusted only after its complete payload is persisted, read back and verified. A caller-supplied seal hash is not accepted as proof.

### 15.6 Execution outcomes

| Status | Meaning | Derivation |
|---|---|---|
| `COMPLETE` | The run finished under the approved execution rules. | All 39 slots represented and verified; all mandatory and triggered conditional work succeeded; no claims remain HELD; required integrity and policy checks pass. A terminal UNRESOLVED or REJECTED verdict does not prevent COMPLETE. |
| `PARTIAL` | The run closed reliably but some work remains incomplete or non-critical. | At least one claim is HELD, or an OPTIONAL operation failed, or an expressly permitted non-critical omission occurred; close integrity passes. |
| `FAILED` | Execution failed under a mandatory/triggered conditional requirement, or a safety/security/integrity control failed, and a trustworthy failure close was persisted. | Failure reason and all remaining ABORTED slots are persisted; close payload and its integrity checks pass. |
| `UNSEALED` | No trustworthy 41-position lifecycle and close can be established. | A required lifecycle position is missing/invalid, or the close is missing, unreadable, corrupt, incomplete, signature-invalid or fails independent read-back verification. The run has no valid 41-event seal. |

A valid persisted failure close with all 41 lifecycle positions independently verified is FAILED, not UNSEALED. A validly sealed incomplete outcome is PARTIAL. A missing, invalid or untrustworthy lifecycle/close is UNSEALED, not FAILED or COMPLETE; an invalid close attempt is preserved only as separate recovery evidence and does not count as a valid close event. `PARTIAL`, `FAILED` and `UNSEALED` cannot create VERIFIED1. A run with a held claim is PARTIAL; the held claim cannot be promoted. Independent claims in the same run may continue. A mandatory or triggered conditional failure stops subsequent run-level execution and marks remaining slots ABORTED.

Run status MUST be derived exactly once after close-integrity evaluation, using this precedence:

1. `UNSEALED` if the required lifecycle or close cannot be independently verified.
2. `FAILED` if the lifecycle is validly sealed and a MANDATORY/triggered-CONDITIONAL failure or a trust-invalidating run-level failure is recorded.
3. `PARTIAL` if the lifecycle is validly sealed, no FAILED condition applies, and at least one claim is `HELD`, an OPTIONAL operation failed, or an approved non-critical omission remains.
4. `COMPLETE` otherwise, only when all required work and integrity checks pass and no claim remains `HELD`.

The `HELD` predicate is Boolean: one or more held claims yield one PARTIAL run status. The number of held claims or held per-claim slot results MUST NOT cause repeated status transitions or additive PARTIAL counts. An OPTIONAL slot may have slot outcome `FAILED` while the validly sealed run status is `PARTIAL`; slot outcome and run status are distinct fields.

### 15.7 Close-integrity verification versus execution-outcome evaluation

These are separate decisions. Close-integrity verification determines whether the persisted close and referenced evidence can be trusted. Execution-outcome evaluation derives COMPLETE, PARTIAL or FAILED from verified slot results, criticality, activation, claim aggregation and hold status. A close-integrity failure yields UNSEALED; a validly sealed required execution failure yields FAILED; an allowed incomplete result yields PARTIAL.

### 15.8 Failure propagation and recovery

When a MANDATORY or triggered CONDITIONAL failure occurs, ARC ORC stops run-level engine execution and records ABORTED for every remaining slot in the original order. It retains all failure evidence and attempts to persist a failure close. An OPTIONAL failure is recorded and processing may continue if no mandatory safety, security or integrity control is compromised. A held claim is isolated: that claim's remaining domain-dependent per-claim work remains `HELD`, not falsely labelled `SKIPPED`, while independent classified claims may continue. If the failure close itself cannot be persisted/read back/verified, the run is UNSEALED. No failure may be reclassified as a skip after the fact.

Crash recovery MUST reconstruct from persisted evidence. Missing or partial writes are not promoted to success. Recovery may append a new recovery event but does not rewrite history. A run with unresolved chain gaps remains UNSEALED until a separately approved recovery policy permits a verifiable closure.

### 15.9 Execution mode: COMMIT or DRY_RUN

`COMMIT` and `DRY_RUN` are request execution modes, not run statuses. They are separate from the `PRODUCTION` / `TEST_ONLY` execution profile.

- `COMMIT` may write canonical records and promotion results only in a PRODUCTION profile and only subject to all required artefacts and gates. A TEST_ONLY commit is restricted to its isolated fixture store and is never a canonical production commit.
- `DRY_RUN` executes and reports the same validation plan without committing canonical records, assigning a permanent record sequence or promoting MODE 0 to MODE 1. A separately governed audit journal may retain the run evidence; it must be clearly distinguished from the canonical record ledger.
- A TEST_ONLY profile cannot be upgraded to PRODUCTION within a run. A new request must pass production preflight and open a new ARC run with production artefact digests.

Both modes derive one of COMPLETE, PARTIAL, FAILED or UNSEALED. A DRY_RUN result is never a committed record and can never produce VERIFIED1.

## 16. Deterministic event, state and error model

Every engine contract defines canonical ID/name, implementation version, input/output schemas, preconditions, postconditions, allowed state transition, side effects, error codes, determinism class, field scope and evidence requirements.

No engine may read ambient mutable state without binding its snapshot/version into the run envelope. Network requests, filesystem writes and external actions require explicit authorization, bounds and audit events. A model/heuristic/prediction adapter is non-deterministic unless all model, version, parameters, context, seed and runtime inputs are pinned and output determinism has been demonstrated.

### 16.1 Minimum error catalogue

The exact error catalogue is versioned. It MUST include at least:

- Intake: `INPUT_EMPTY`, `INPUT_ENCODING_INVALID`, `LOSSLESS_CHECK_FAILED`, `INPUT_TOO_LARGE`, `INPUT_MEDIA_UNSUPPORTED`.
- Domain: `DOMAIN_UNKNOWN`, `DOMAIN_AMBIGUOUS`, `FAMILY_MISMATCH`, `CLASSIFIER_UNAVAILABLE`, `MATRIX_MISSING`, `MATRIX_INVALID`, `MATRIX_SIGNATURE_INVALID`, `CRITICALITY_POLICY_MISSING`.
- Binding: `ENGINE_BINDING_MISSING`, `ENGINE_BINDING_DUPLICATE`, `ENGINE_ID_MISMATCH`, `ENGINE_VERSION_UNPINNED`, `ENGINE_CONTRACT_VIOLATION`.
- Lifecycle: `STEP_OUT_OF_ORDER`, `STEP_DUPLICATE`, `STEP_MISSING`, `STEP_EXTRA`, `STEP_PRECONDITION_FAILED`, `STEP_ABORTED`, `SKIP_REASON_INVALID`.
- Record: `FIELD_COUNT_INVALID`, `FIELD_VALUE_INVALID`, `RELATION_UNKNOWN`, `SEQUENCE_NOT_MONOTONIC`, `CAUSE_NOT_EARLIER`, `CAUSE_NOT_FOUND`, `RECORD_HASH_MISMATCH`.
- Quantity: `QUANTITY_TYPE_UNKNOWN`, `UNIT_MISMATCH`, `DIVISION_BY_ZERO`, `CALCULATION_NON_FINITE`, `MEASUREMENT_TOLERANCE_UNDECLARED`.
- Evidence: `EVIDENCE_MISSING`, `EVIDENCE_HASH_MISMATCH`, `EVIDENCE_SIGNATURE_INVALID`, `EVIDENCE_STALE`, `EVIDENCE_METHOD_UNSUPPORTED`, `EVIDENCE_NOT_SUPPORTING`.
- Review: `REVIEWER_UNAUTHENTICATED`, `REVIEWER_NOT_INDEPENDENT`, `REVIEWER_SCOPE_INVALID`, `RECEIPT_REPLAYED`, `RECEIPT_REVOKED`.
- Integrity: `LOG_MISSING`, `LOG_HASH_MISMATCH`, `CHARACTER_CHAIN_MISMATCH`, `EVENT_CHAIN_MISMATCH`, `MERKLE_PROOF_INVALID`, `CHECKPOINT_SIGNATURE_INVALID`, `EXTERNAL_ANCHOR_MISSING`.
- ARC: `ARC_OPEN_MISMATCH`, `ARC_CLOSE_MISMATCH`, `ARC_SEAL_READBACK_FAILED`, `ARC_UNSEALED`, `PROMOTION_GATE_FAILED`, `IDEMPOTENCY_CONFLICT`.
- Pre-open/audit namespace: `PRE_OPEN_REJECTED`, `PRE_OPEN_AUDIT_WRITE_FAILED`, `AUDIT_NAMESPACE_INVALID`, `DIAGNOSTIC_ID_INVALID`, `ARC_RUN_ID_NAMESPACE_INVALID`, `DIAGNOSTIC_ID_COLLISION`.
- Governance: `APPROVAL_MISSING`, `AUTHORITY_UNRESOLVED`, `KEY_NOT_TRUSTED`, `KEY_REVOKED`, `POLICY_VERSION_UNAPPROVED`, `CLAIM_AGGREGATION_UNDEFINED`, `HELD_CLAIM_UNRESOLVED`.

The namespace validator MUST require every `PRE_OPEN_REJECTED` operational diagnostic to use `OPS/PREOPEN`, a `PREOPEN-` `diagnostic_id`, and no `arc_run_id`; every opened run MUST use an `ARC-` `arc_run_id`. It MUST reject prefix crossover and diagnostic/run-ID collisions. A failed operational-journal write returns `PRE_OPEN_AUDIT_WRITE_FAILED` and MUST NOT open an ARC run. An unknown error code is treated as `ENGINE_CONTRACT_VIOLATION` and fails closed. New codes require a versioned registry revision and tests.

### 16.2 Status vocabulary is not an outcome shortcut

`PASS`, `FAIL`, `NOT_TESTED`, `NOT_PROVED`, `UNKNOWN`, `CONFLICT`, `NOT_AVAILABLE` and `PARTIAL` describe evidence/test status. They do not replace ARC execution statuses or record verdicts. A report MUST NOT map NOT_TESTED to PASS or omit it from a summary.

## 17. Canonical engine-to-implementation binding

The implementation binding is a controlled manifest, not an inference from names or directory structure. A proposed 10-PRIME-39 crosswalk is preserved below for compatibility analysis. It is not evidence that the present live dispatcher enforces it.

The binding manifest MUST represent each canonical engine as an object keyed by the explicit `canonical_engine_id`, with the corresponding `canonical_step_no` stored as a separate required field. The validator MUST build lookup maps from these explicit keys, reject duplicate/missing/extra IDs and positions, and compare the resulting one-to-one pairs with §§3–4. It MUST NOT treat the manifest's row number, array index, display order or sorted position as either engine identity or firing order. A valid binding check therefore proves a 39-entry identity/position bijection, not merely 39 rows.

| Step | Canonical ID | Engine | Proposed implementation class | Required adapter contract |
|---:|---:|---|---|---|
| 01 | 001 | RECEIVE | `InputIntake` | Preserve exact bytes before normalization; expose raw hash/capture reference. |
| 02 | 002 | REGISTER | `ExternalHarvest` | Assign input ID/arrival metadata; output starts UNVERIFIED. |
| 03 | 003 | CONVERT | `LosslessConversion` | Prove byte/text round-trip; retain original. |
| 04 | 004 | SPLIT | `Decomposition` | Ordered atomic parts with parent hash and exact source spans. |
| 05 | 009 | READ | `IngestParser` | Deterministic parser/grammar version. |
| 06 | 013 | WORD | `LexiconResolver` | Versioned vocabulary; ambiguity remains unresolved. |
| 07 | 011 | DEFINE | `DefinitionRegistry` | Versioned definitions; no silent rewrite. |
| 08 | 015 | NAME | `EntityIdentifier` | Stable identity; ambiguous text alone is insufficient. |
| 09 | 010 | PLACE | `LocationResolver` | Deterministic location/context; unresolved values held. |
| 10 | 014 | PACK | `RowBuilder` | Exactly ten fields, fixed order/types, validated candidate. |
| 11 | 020 | ORDER | `SequenceEnforcer` | Monotonic sequence; allocator owns assignment. |
| 12 | 022 | MAP | `GraphOps` | Deterministic graph operations. |
| 13 | 021 | GRID | `MatrixOps` | Deterministic matrix operations. |
| 14 | 035 | SEE | `ObservationLog` | Observation with external evidence; zero distinct from unobserved. |
| 15 | 036 | STATE | `StateTracker` | Bounded run state; hash every transition. |
| 16 | 037 | ACT | `ActionEngine` | Pre-authorized, scoped, idempotent actions; dry-run/rollback as applicable. |
| 17 | 006 | TRACE | `ProvenanceRecorder` | Exact source-log references and hashes. |
| 18 | 007 | LINK | `DependencyTracker` | Validate dependency and CAUSE rules. |
| 19 | 005 | CHANGE | `RevisionController` | New version/supersession event; never edit old record. |
| 20 | 016 | SORT | `ClassificationEngine` | Versioned classification; domain conflicts held. |
| 21 | 023 | COMPARE | `RowComparator` | Typed comparison with predeclared policy. |
| 22 | 024 | DIFFER | `StructuralDiff` | Lossless deterministic difference. |
| 23 | 012 | OPERATE | `RestrictedArithmetic` | Declared operators and validated operands. |
| 24 | 027 | CALCULATE | `AggregationCalc` | Exact/declared arithmetic and deterministic rounding. |
| 25 | 025 | DEDUCE | `SoundDeduction` | Sound derivation from explicit premises/rules. |
| 26 | 026 | INFER | `DefeasibleInference` | Defeasible output remains MODE 0. |
| 27 | 028 | PREDICT | `Predictor` | MODE 0 forecast; uncalibrated model cannot be labelled calibrated. |
| 28 | 029 | WHY | `CausalSim` | Declared model/intervention; simulation is not proof. |
| 29 | 030 | CONCLUDE | `ConclusionRegistry` | Assemble supported results; retain uncertainty/conflict. |
| 30 | 008 | PROVE | `EvidenceAttestor` | Upgrade from self-hash to signed, source-aware attestation. |
| 31 | 031 | RULE | `TruthTable` | Pin rule version and mode semantics. |
| 32 | 032 | CHECK | `PrimeValidator` | Structural/value/gate checks plus signed receipt/reviewer verification. |
| 33 | 033 | AGREE | `KnowledgeConsistency` | Compare records; never discard contradiction. |
| 34 | 034 | CLASH | `ConflictDetector` | Append conflict finding with record references. |
| 35 | 038 | LOG | `AppendLedger` | Atomic append-only commit with cross-platform locking, chains, Merkle and checkpoint write-through. |
| 36 | 017 | GROUP | `GroupingStore` | Deterministic grouping; retain membership provenance. |
| 37 | 018 | INDEX | `DerivedIndex` | Rebuildable, hash-verified index. |
| 38 | 019 | ARRANGE | `Hierarchy` | Deterministic acyclic arrangement; preserve parent links. |
| 39 | 039 | KNOW | `KnowledgeStore` | Append-only versions/supersession; never mutate historical values. |

### 17.1 Support components

Support components may include orchestration, context, indexing, memory, evidence routing, verification authority, hashing, export, portability, parsing and transformation helpers. Their existence does not create additional canonical identities. The exact support-class inventory is registry-version-specific and MUST be captured in the binding manifest; stale lists MUST NOT be treated as current evidence.

### 17.2 Binding qualification requirements

A mapping is design-level only until all of the following pass against the actual dispatcher and persistent storage:

- every canonical identity resolves to exactly one approved adapter/version;
- no support class is dispatched as an extra canonical step;
- each adapter passes its input/output and side-effect contract;
- the dispatcher enforces canonical position order and exactly-one slot event;
- skip, failure and abort paths are persisted correctly;
- all slot logs/events bind to the owning ARC and claim;
- close verification derives status from persisted evidence;
- a signed registry/binding digest is recorded in ARC_OPEN.

The historical 10-PRIME-39 implementation review identified gaps in arbitrary plan dispatch, ARC sealing from caller-supplied log IDs, textual reviewer labels, self-hashed receipts, POSIX-only locking, mutable knowledge writes and evidence-source authentication. These are historical observations, not a current code review of every later revision. They remain release risks until re-tested against the exact release candidate.

## 18. Mandatory acceptance and regression suite

Acceptance tests MUST run against the real registered implementations, dispatcher, ARC persistence layer, ledger and supported operating systems. Mock-only tests are insufficient for live runtime claims. Each test records test ID, environment, input, expected result, actual result, artifact hash, run ID, source commit, policy/registry digests and evidence location.

### 18.1 Registry and binding tests

1. Registry contains the exact 39 canonical identities/names and no duplicate canonical ID.
2. Each canonical binding resolves to an approved implementation class/version.
3. Every mapped class instantiates and satisfies its declared input/output contract.
4. Supporting classes are not dispatched as independent canonical slots.
5. Missing, duplicate, renamed, stale-version or unexpected mappings fail closed.
6. ARC_OPEN binds the exact registry and binding-manifest digests.
7. Implementation/version changes invalidate the prior binding approval until requalified.

### 18.2 Lifecycle tests

1. A normal run persists ARC_OPEN before any engine dispatch.
2. A normal run represents exactly 39 ordered step positions.
3. A normal run persists ARC_CLOSE_AND_VERIFY after the final position.
4. Every position has exactly one run-level outcome.
5. Fixed head and fixed tail positions remain in their assigned positions.
6. Domain-controlled skips retain their original canonical positions.
7. Every skip records an approved reason from the signed registry.
8. A mandatory failure produces the approved failure outcome and does not produce COMPLETE.
9. Remaining positions after a mandatory failure become ABORTED in original order.
10. The event manifest rejects a missing position.
11. The event manifest rejects a duplicate position.
12. The event manifest rejects reordered positions.
13. The event manifest rejects an extra canonical position.
14. Engine identity must match the canonical identity assigned to the position.
15. Implementation binding/version must match the signed run manifest.
16. A skipped position has no false FIRED engine log.
17. A FIRED position has exactly the required log/result references.
18. A skip reason not present in the approved registry is rejected.
19. A caller-supplied arbitrary plan cannot override the canonical order.
20. A sub-plan cannot add, remove, reorder or rename canonical positions.
21. A domain decision cannot be derived from the activation matrix itself.
22. An unsigned, stale, incomplete or revoked matrix blocks dispatch.
23. A domain profile has exactly 24 middle-position decisions in order.
24. All 39 position records persist even when one or more positions are skipped.
25. All 39 position records persist when execution aborts.
26. A failure cannot be converted into a skip after execution.
27. A log borrowed from another ARC is rejected.
28. A log bound to the wrong engine or step is rejected.
29. A log bound to the wrong claim/record is rejected.
30. A forged in-memory outcome cannot override persisted status.
31. ARC_CLOSE status is re-derived from persisted slot records.
32. ARC_OPEN corruption prevents trusted closure.
33. Step-event corruption prevents trusted closure.
34. Event-chain corruption prevents trusted closure.
35. A close-payload read-back mismatch produces UNSEALED.
36. A crash before close cannot produce COMPLETE.
37. Recovery from interrupted writes distinguishes incomplete from committed records.
38. A valid failure close is FAILED, not UNSEALED.
39. A corrupt or missing close is UNSEALED, not FAILED or COMPLETE.
40. An unresolved-domain claim does not receive a fabricated matrix row or domain decision.
41. Universal mandatory controls at positions 11, 15, 31 and 32 still execute at run level for held claims.

### 18.3 Data and mode tests

1. Exactly ten unique keys are accepted; missing/extra/duplicate keys are rejected.
2. SEQUENCE strictly increases in MODE 0 and MODE 1.
3. SEQUENCE is never reused after failed/aborted runs where a reservation was committed.
4. CAUSE accepts only NONE or an existing earlier sequence.
5. MODE accepts only integer 0 or 1; booleans and strings fail.
6. OBSERVATION=0 is a measured zero; UNOBSERVED is distinct.
7. Signed quantities pass only where quantity/domain rules permit them.
8. Counts/intrinsically non-negative quantities reject forbidden negative values.
9. Unit mismatch, undefined tolerance and unpinned rounding fail closed.
10. Non-finite arithmetic results fail closed.
11. RESULT/OBSERVATION use a predeclared comparison method.
12. A post-hoc tolerance change is rejected.
13. MODE 0 records cannot be mutated or promoted in place.
14. Promotion creates a separate MODE 1 record after all seven gates pass.
15. Invalid/replayed/expired/revoked/untrusted/wrong-claim receipts block promotion.
16. A source/report existence claim is separated from the allegation within it.
17. PROVED0 does not become VERIFIED1 without a separate reality-evidence process.
18. Unknown relations and unknown sentinels fail closed.
19. Unicode canonicalization preserves a separately verifiable original byte stream.
20. The canonical JSON decoder rejects duplicate object property names before constructing a language-level mapping.
21. Binary floating-point values are rejected for fields/quantity kinds whose canonical representation requires exact decimal or rational values.
20. Compound inputs split into atomic claims with exact parent/source spans.

### 18.4 Evidence, trust and governance tests

1. Evidence bytes are read and hashed rather than accepted from a caller-supplied digest alone.
2. Receipt binds the exact claim hash and artifact hash.
3. Receipt signature is verified against a trusted key registry.
4. Recomputed SHA-256 without a trusted signature is rejected as authentication.
5. Reviewer identity is cryptographically authenticated.
6. Reviewer authorization scope is checked.
7. Author/reviewer separation is enforced.
8. Source-origin independence is evaluated separately from reviewer identity.
9. Revoked keys are rejected for new approvals while historical verification follows the approved policy.
10. Expired/revoked/replayed receipts block promotion.
11. Unregistered evidence methods return INSUFFICIENT/NEEDS_REVIEW.
12. Evidence that does not support the exact claim cannot pass the match gate.
13. Unknown link kinds are rejected.
14. An unresolved held claim cannot receive VERIFIED1.
15. A held claim makes the run PARTIAL and can never be reported as successfully processed.
16. Unsigned or unapproved registries/policies cannot authorize execution.
17. Approval authority and delegation are verified against the signed authority register.
18. Key custody, rotation, revocation and historical verification are tested.

### 18.5 Cryptographic and storage tests

1. Exact raw-byte hash survives intake/conversion/split and round-trips.
2. Single-character insertion fails character-chain verification.
3. Single-character deletion fails character-chain verification.
4. Single-character substitution fails character-chain verification.
5. Character reordering fails character-chain verification.
6. Line-ending changes fail raw/character integrity verification.
7. Single-byte corruption fails raw artifact hash verification.
8. Event insertion/deletion/reordering/substitution fails event-chain or Merkle verification.
9. Record, evidence, review and event inclusion proofs verify against signed roots.
10. A forged receipt with a recomputed digest but no trusted signature is rejected.
11. Altered history with a different root is rejected against an independent signed checkpoint.
12. Concurrent writers cannot duplicate sequence numbers, log IDs or event indices.
13. Power-loss/partial-write simulation cannot create a committed row without valid ledger/checkpoint transition.
14. Windows and POSIX locking/durability tests pass or unsupported platforms are explicitly blocked.
15. Key rotation/revocation preserves historical verification and rejects revoked keys for new approvals.
16. External anchor unavailability prevents any status requiring an anchor from being represented as anchored.
17. Restore from backup verifies against an independently held checkpoint.
18. The Merkle odd-node/tree-shape rule is tested with even and odd leaf counts.
19. Algorithm-version changes preserve old proof material and create new signed checkpoints.
20. Secret material is absent from records, logs, repository-tracked configuration and exported evidence.

### 18.6 Per-claim and outcome tests

1. Every atomic claim receives a unique claim identifier within its run.
2. Every claim retains its source span and parent/child provenance.
3. Each claim receives a separately recorded domain decision.
4. Per-claim engine sub-decisions are linked to their canonical slot and do not create extra positions.
5. One slot with multiple claim outcomes still has exactly one run-level outcome.
6. Mixed claim outcomes follow the signed aggregation policy.
7. A held claim never counts as successfully processed.
8. A held claim never produces VERIFIED1.
9. A held claim makes the run PARTIAL and prevents COMPLETE; universal run-level controls still execute.
10. No aggregate COMPLETE is permitted without an approved claim aggregation rule policy.
11. Aggregation policy changes are versioned and invalidate prior approvals where required.
12. Duplicate, missing or conflicting claim IDs are rejected or held under the approved policy.
13. An unresolved-domain claim remains HELD while independent classified claims continue.
14. A held claim receives no committed-record SEQUENCE before adjudication.
15. A run containing only held claims still represents all 39 slots and executes universal mandatory controls.
16. A held claim cannot be silently changed to SKIPPED, ASSESSED or COMPLETE without the required adjudication event.
17. One held claim and multiple held claims both yield exactly one run-level PARTIAL status after a valid close; no repeated status transition is emitted.
18. A validly sealed OPTIONAL slot failure yields run status PARTIAL when no mandatory/trust-invalidating failure exists.
19. A validly sealed MANDATORY/triggered-CONDITIONAL failure yields FAILED; an invalid/missing close yields UNSEALED regardless of slot results.
20. A terminal UNRESOLVED verdict without HELD workflow state does not by itself yield PARTIAL.
21. Pre-open diagnostics use `OPS/PREOPEN` / `PREOPEN-` and never acquire an `arc_run_id`; ARC run IDs use `ARC-`.
22. Binding validators resolve identities by `canonical_engine_id` and positions by `canonical_step_no`, independent of row/array ordering.

### 18.7 Acceptance criterion

No “fully connected”, “39 engines verified”, “complete lifecycle verified”, “production-ready” or equivalent claim is permitted until all applicable suites pass on the same release candidate with raw machine-readable test results, environment details, registry/matrix/criticality digests, source commit SHA, manifest hashes and independent QA sign-off. A test count alone does not prove coverage. Any NOT_TESTED, NOT_PROVED, UNKNOWN, CONFLICT or NOT_AVAILABLE result remains visible and blocks the claims that depend on it.

For this v1.0.1 maintenance revision, each qualification run MUST produce a machine-readable test manifest tied to one exact source commit and controlled-artefact set. The manifest MUST record test IDs, test paths, collection and execution commands, runner/dependency versions, environment, commit SHA, artefact digests, collected/passed/failed/skipped counts, skip reasons, and raw result locations. Counts from different commits or test inventories MUST NOT be combined into one result.

## 19. Repository, migration and implementation evidence

### 19.1 Evidence boundary

Repository inventory, branch comparison, file count, parser check, unit-test count and successful CI are different evidence types. None alone proves that all source has been reviewed, that all branches are reconciled, that a runtime is connected, or that Axi0mPr1me conforms to this document.

Historical source evidence from 10-PRIME and 10-PRIME-39 describes separate implementation lineages. The historical 10-PRIME-39 baseline reported 68 implementation classes and a 2026-12-17 build report of 188 tests executed, 187 passed, zero failures, zero errors and one skipped, overall PARTIAL. That historical report is not a test result for this v1.0.1 maintenance revision or the acceptance tests in §18.

Separate historical development runs have also been reported with 193 and 199 collected tests. Those counts are retained as distinct historical run claims; the corresponding exact commits and machine-readable test inventories have not been reconciled here. They MUST NOT replace, be added to, or be presented as a correction to the 188/187/1 report above. A fresh manifest MUST be generated for each exact release candidate after the new repository layout and test inventory are established.

Historical review notes identified areas requiring live re-verification: arbitrary plan dispatch; ARC sealing from caller-supplied logs; text labels in place of cryptographic reviewer identity; self-hashed receipts; POSIX-only interprocess locking; mutable knowledge-store writes; incomplete source authentication; and absence of an approved signed 128-domain activation matrix. A later implementation may have changed; the exact candidate must be inspected and tested before any current claim is made.

### 19.2 Migration scope and classifications

The migration inventory is a full-system inventory, not merely a scan of the current default branch. The final inventory manifest must enumerate its roots and exclusions before migration can be declared complete. It must state whether it includes all relevant local working copies, tracked and untracked files, branches, tags, submodules, LFS objects, releases, Actions artefacts, backups and external project folders. Nothing is deleted or overwritten by this specification.

Every discovered item is assigned one classification:

- `CANONICAL` — authoritative source to be retained in the target system;
- `ACTIVE_DEPENDENCY` — code, data, configuration, schema, asset or tool required to build, test, deploy or operate the product;
- `HISTORICAL_REFERENCE` — retained for provenance, comparison or recovery but not active at runtime;
- `DUPLICATE` — byte-identical to another identified item, with both identities recorded;
- `CONFLICT` — same-purpose items disagree and need a deliberate resolution;
- `UNRESOLVED` — relevance, ownership, purpose or destination is unknown;
- `EXCLUDED` — outside the declared migration scope under an explicit recorded exclusion.

Only CANONICAL and ACTIVE_DEPENDENCY items must be present in the target build repository. HISTORICAL_REFERENCE items remain preserved in the designated archive/source repositories and do not have to be copied into the runtime repository. A DUPLICATE may be deduplicated only after byte identity and references are verified. CONFLICT and UNRESOLVED items prevent migration completion while they affect required product content.

Each inventory item records source repository/ref/path, object type, size, SHA-256 where available, classification, target path or disposition, dependency/reference evidence and recovery location. The inventory includes errors, inaccessible paths, symlinks/reparse points and exclusions; they are not silently omitted.

### 19.3 Migration completion evidence

A migration report MUST include totals for discovered, classified, retained, copied/moved, duplicate-verified, conflicted, excluded and unresolved items; source and destination hashes; repository/ref/path; dependency/reference results; and recovery instructions. Inventory MUST be independently re-enumerated after migration and reconciled against the first inventory. Same-name files are never assumed identical.

Migration is complete only when all declared roots were scanned, scan errors are accounted for, all CANONICAL and ACTIVE_DEPENDENCY items are present and hash-verified at their destinations, required dependencies resolve, conflicts are dispositioned, and a second enumeration agrees with the manifest. No deletion or source cleanup occurs without a separate explicit authorization.

### 19.4 Implementation status

The implementation status of this specification is **NOT ASSESSED**. Historical implementation observations do not constitute a current conformance assessment. A release assessment must identify exact commit(s), repository/ref, source hashes, environment, registry/matrix/policy versions, test evidence and independent reviewer.

## 20. Versioning, change control and release gate

A change to schema, field type, relation vocabulary, domain/family registry, classifier, activation matrix, criticality, engine binding, step behaviour, evidence method, receipt schema, signature algorithm, Merkle algorithm, lifecycle outcome or migration policy is version-controlled.

- Existing field names, engine IDs, step numbers and firing order MUST NOT be silently changed.
- New behaviour requires versioned specification/ruleset, migration note, compatibility decision and tests.
- Corrections create new records/events; old records/checkpoints remain verifiable.
- Binding changes require a signed binding-manifest revision and registry/lifecycle retest.
- The 39-position order cannot be altered by runtime settings or a domain profile.
- No schema extension may add a record field; metadata remains external.
- Each approved version records approver, signature, effective date, superseded version and revocation status.
- Draft text is not an approval and a change annotation is not an approval marker.

### 20.1 Change control

Every change to the record schema, domain catalogue, classifier, activation matrix, criticality table, engine binding, execution order, verdict/status vocabulary, evidence method, signature policy, integrity algorithm, lifecycle rule or migration contract is versioned and tested. Existing field names, engine IDs, step numbers and firing order MUST NOT be silently changed. A correction creates a new document/artefact version and preserves prior records, events and checkpoints.

The label `[CHANGED]` may be used for reviewer convenience only. It has no approval meaning. An artefact is authoritative for production only when its required approval, signature, digest, effective date and revocation checks pass.

### 20.2 Build and release status

| Area | Ratified baseline status |
|---|---|
| Product/system scope | Whole-system rebuild; owner-confirmed |
| Seven architectural elements | Defined |
| Ten-field record and semantics | Defined; implementation not assessed |
| 39 engine identities and 39 positions | Defined; implementation binding not assessed |
| 128 domains and 15 families | Catalogue and stable IDs defined; signed ontology artefact still to be produced |
| Domain assignment | Fixed after PACK / before step 11 |
| 128 × 24 activation matrix | Schema defined; 3,072 production decisions not populated |
| 39-position criticality | Baseline defined; signed machine-readable artefact still to be produced |
| Claim aggregation and held-claim behaviour | Rules defined; implementation and test vectors pending |
| Seven promotion gates and eight verdicts | Defined; trusted production identities/receipts not established |
| ARC 41-position lifecycle | Defined; runtime implementation not assessed |
| Integrity, signatures and external checkpoints | Requirements defined; implementation not assessed |
| Migration | Classification and completion rules defined; inventory roots not yet enumerated |
| Overall release | NOT RELEASED / NOT QUALIFIED |

This specification is ready to guide the first implementation milestone. It does not claim that the system is implemented, production-authorised or release-ready.

## 21. Execution preconditions and operating rules

This section defines the intended gate before an execution may be represented as conformant. Every applicable condition must be supported by approved artifacts and testable evidence.

### 21.1 Pre-run prerequisites

Before dispatch, ARC ORC must verify:

1. the request is within the approved product and operator scope;
2. raw input can be captured without loss and its limits are known;
3. atomic claim boundaries are established or the run is held;
4. the ten-field schema and required value registries are available and version-pinned;
5. domain classifier and domain registry are available, valid and approved;
6. post-PACK domain classifier is installed, version-pinned and tested;
7. the signed 128-domain activation matrix is complete and current;
8. the mandatory/conditional/optional criticality table and skip registry are signed;
9. engine registry and one-to-one binding manifest are signed and current;
10. evidence, review, link and receipt registries required by the claim are available;
11. approval authority and signing keys are trusted, valid and not revoked;
12. sequence allocation, event store, ledger and external anchor are available;
13. supported platform's locking, transaction and durability guarantees are active;
14. the per-claim aggregation and held-claim rules are implemented and covered by tests;
15. no unresolved conflict blocks the requested action or promotion.

A missing or invalid prerequisite MUST fail closed. It may produce a recorded hold/refusal outcome if the applicable lifecycle policy is approved; it MUST NOT be converted into a successful run.

### 21.2 Operational separation of duties

The following responsibilities must be separated under the approved authority policy:

- claim author or submitter;
- evidence producer/acquirer;
- independent reviewer;
- domain/policy registry approver;
- engine/binding release approver;
- key custodian;
- operator/controller administrator;
- independent auditor.

One person or principal may hold multiple roles only where an approved separation-of-duties rule expressly permits it and compensating controls are recorded. The same principal/key cannot author and approve its own reality promotion.

### 21.3 Prohibited success claims

The system and its operators MUST NOT claim any of the following without the corresponding verified evidence:

- a hash proves truth or provenance;
- a parser pass proves runtime correctness;
- a zero exit code proves task completion;
- all 39 engines are connected because 39 names/classes exist;
- all 39 positions executed because 39 records were counted;
- a skip is equivalent to execution;
- a passing self-test proves independent verification;
- a mocked test proves live storage/dispatcher behaviour;
- an unsigned matrix or prose domain list authorizes dispatch;
- a reviewer label proves reviewer identity or independence;
- an evidence receipt hash proves source authenticity;
- a successful CI run proves production readiness;
- a branch inventory proves content review or branch reconciliation;
- an empty directory/repository proves the wider migration universe is empty.

### 21.4 Stop and hold conditions

ARC ORC MUST hold the affected claim when it encounters an unresolved domain, unsupported relation/quantity or claim-specific evidence problem. A hold MUST NOT stop unrelated claims. ARC ORC MUST stop the run for a mandatory/triggered-conditional failure or a security, authentication, integrity, binding or controller condition that invalidates the run as a whole. An invalid matrix, absent criticality policy, missing engine binding, invalid signature, corrupt chain, missing required checkpoint or unsupported storage guarantee blocks the affected execution. The terminal status is derived from §15; no undocumented fallback status may be invented.

## 22. Remaining implementation inputs and production blockers

The architecture, record contract, canonical identities/order, field-to-engine eligibility, operating modes, promotion gates, ARC lifecycle/aggregation rules and implementation sequence are final for this build baseline. The owner has authorised the rebuild to begin. The items below are real controlled artefacts or operational facts that are not present in the Library or repository sources. They are not reasons to reopen settled architecture, but they remain hard gates for the capabilities stated.

| ID | Input / artefact still required | What must be supplied or produced | Build may proceed? | Capability blocked until valid |
|---|---|---|---|---|
| B-01 | Signed domain ontology registry | Machine-readable 128-domain/15-family registry with definitions, aliases, family membership, classifier precedence, canonical serialization, version, owner, approval and required signature. The names, IDs and family counts are fixed in §6; the missing work is the controlled registry and classification policy. | Yes: build schema and fixture classifier. | Production claim classification and domain dispatch. |
| B-02 | Signed 128 × 24 activation matrix | All 3,072 domain/position FIRE/SKIP values for steps 11–34, with field/claim scopes, conditions, reason codes, policy references, version, digest, approver, signature and revocation state. No source file inspected contains the production values. | Yes: build schema, validator and synthetic fixtures clearly labelled TEST-ONLY. | Production domain-dependent dispatch. |
| B-03 | Machine-readable criticality artefact | Freeze during Phase 2 the canonical serialized schema for the 39-row §4.2 baseline. Each row MUST carry explicit `canonical_step_no` and `canonical_engine_id` keys, criticality, trigger and failure consequence; the 39 unique pairs MUST reconcile to §§3–4. Add schema/version IDs, canonicalization rules and test vectors. The actual signed production artefact remains pending. | Yes: schema and validator are locked in Phase 2; signature and production binding follow when authority/key infrastructure is available. | Production dispatch until artefact is signed, current and bound. |
| B-04 | Controlled vocabularies and lexicon schemas | Freeze during Phase 2 the common registry-envelope schema (`schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `entries`, `content_digest`) and the lexicon-specific `lexicon_version` field. Define stable `entry_id` keys, registry-to-lexicon version binding, canonical serialization and validation rules. Populate and evolve approved entries as versioned artefacts; do not invent adapter-specific shapes. | Yes: schema contracts and TEST_ONLY fixtures are locked in Phase 2; production entries/approval/signatures remain separately gated. | Affected record validation, valid skip processing and MODE 1 promotion. |
| B-05 | Canonical engine binding manifest | Bind each of the 39 canonical IDs/positions to one exact implementation, version, input/output schema, field scope, pre/postcondition, deterministic contract and event behaviour. Existing 10-PRIME-39 classes are candidates only; static mappings do not prove runtime conformance. | Yes: implement the binding format and adapter harness. | Claim that the live 39-engine runtime is connected or qualified; production dispatch. |
| B-06 | Evidence and trust configuration | Evidence-method/source-independence policy; approver/reviewer principal identities; trusted public keys; scopes, validity, delegation, custody, rotation/revocation rules; independent checkpoint anchor and durable retention arrangement. | Yes: build verification interfaces with ephemeral test keys only. | Authenticated approvals, trusted MODE 1 promotion and VERIFIED1. |
| B-07 | Deployment and durability profile | Owner-approved supported OS/Python matrix, storage durability and locking guarantees, packaging/install profile, backup/restore targets, operational retention and recovery objectives. The baseline selects Python 3.11+ and local-first SQLite; production support claims still require explicit platform qualification. | Yes: implement the local-first foundation and test harness. | Production deployment/continuity claims and cross-platform qualification. |
| B-08 | Migration inventory roots and exclusions | Exact local, repository and external roots to scan; access boundary; exclusion list; duplicate/source precedence; item disposition policy; signed inventory manifest. | Yes: build a read-only inventory engine and reporting format. | Claim that migration is complete or that all source material has been reconciled. |
| B-09 | Independent qualification evidence | One exact release-candidate commit and artefact set, test outputs, environment, hashes, supported platforms and independent reviewer report. | Yes: tests are developed alongside each phase. | Production/release-readiness claim. |

**What is genuinely not answerable from the current source set:** the 3,072 production matrix decisions and their domain-specific conditions; the operational identities/public keys and custody of the approving authorities; source-independence policy where it depends on actual organisations/principals; the external checkpoint/retention service; the complete migration roots/exclusions; and which operating systems are formally supported. None is derivable from the field-engine image, the prose specifications, the synthetic test fixtures or the existing code manifests. They must come from owner-approved policy sources or be authored and approved as new controlled artefacts.

**Historical Version 1.0.1 build-start decision (predecessor text):** This instruction records the approval scope of Version 1.0.1 only. It is not approval to begin a Version 2.0.0 DRAFT implementation. Any Version 2 implementation must be governed by the explicit Version 2 draft status, owner ratification, and qualification/release gates.

**Early schema-freeze rule:** B-03 and B-04 are not deferred until production signatures are available. Their serialized schema contracts MUST be frozen and tested during Phase 2. Phase 3 and later adapters MUST consume those shared schemas. Only production population, approval, signing and binding remain gated by the relevant blockers.


## 23. Implementation sequence

Build in this order. Each phase delivers executable software and its tests; do not start a later phase by assuming an earlier one passed.

| Phase | Deliverable | Exit evidence |
|---:|---|---|
| 1 | Python 3.11+ application skeleton using `pyproject.toml` and a `src/axiompr1me/` package layout; configuration, CLI, logging, `PRODUCTION`/`TEST_ONLY` profile guard and repeatable pytest runner | Clean install; CLI self-check; deterministic configuration dump; tests prove TEST_ONLY isolation and reject profile bypass; standard runner `python -W error::ResourceWarning -m pytest` completes without ResourceWarning. |
| 2 | Exact ten-field record types and validators; duplicate-aware JSON decoder; canonical serialization; monotonic atomic sequence allocator; append-only local SQLite store; Phase 2 freeze of B-03 criticality and B-04 registry/lexicon schema contracts | Reject missing, extra and duplicate keys; reject binary floats where canonical decimal/rational quantities are required; prove `UNOBSERVED` differs from numeric zero; enforce strictly increasing SEQUENCE across modes; verify atomic append/read-back, concurrency, crash/reopen recovery; validate the frozen 39-row criticality and common registry/`lexicon_version` schemas with positive and negative vectors. |
| 3 | Controlled Artefacts service consuming the Phase 2 frozen schemas: ontology, vocabularies/lexicons, skip reasons, serialized criticality artefact, activation-matrix schema, registry version management and signature verification | Shared-schema conformance; version/digest pinning; positive and negative signature tests; incomplete, stale, revoked, mismatched and schema-drift artefacts rejected; TEST_ONLY synthetic fixtures kept separate from production artefacts. |
| 4 | 39 canonical engine contracts, ID-keyed binding manifest, adapter registry and fixed 39-position dispatcher | Exactly 39 unique `canonical_engine_id` keys and 39 unique `canonical_step_no` values form the §3–§4 bijection; shuffled manifest rows produce identical lookup/dispatch; position order is enforced independently; all slot outcomes tested. |
| 5 | ARC ORC: 41-position lifecycle, event chain, close read-back, recovery and claim aggregation | Lifecycle tests, mandatory failure tests, crash recovery and aggregation vectors |
| 6 | Evidence/provenance store and seven-gate MODE 0 → MODE 1 promotion | Claim-bound signed receipt tests, replay/expiry/revocation/independence failures, no silent promotion |
| 7 | ORCS knowledge operations, domain-aware processing, UI/API and operator reports | End-to-end use cases and persistence/readback evidence |
| 8 | Security hardening, backup/restore, deployment and migration | Threat tests, restore verification, inventory reconciliation, platform tests |
| 9 | Independent qualification of one exact release candidate | Full acceptance suite, environment details, hashes, signed independent report |

**Initial implementation platform:** Python 3.11 or later; a local-first SQLite persistence adapter for the first working runtime; a storage interface that permits a later server database without changing the record/engine contracts; CLI first, then UI/API. The first development environment may use the owner’s current Windows workstation, but exact OS/build versions and support claims must be recorded in qualification evidence. Cryptographic baseline: SHA-256 for declared digests and Ed25519 signatures, with trust anchored outside the database. Platform-specific durability and locking must be demonstrated rather than assumed.

### 23.1 First build milestone

The first milestone is not all 39 engines. It is a runnable foundation that can:

1. capture and preserve raw bytes;
2. create and validate one exact ten-field record;
3. assign an increasing SEQUENCE safely;
4. append the record and event to persistent storage;
5. read it back and verify the hash/chain;
6. produce a machine-readable PASS/FAIL/NOT_TESTED report.

Once this milestone passes, add the 39-engine dispatcher and ARC ORC. Do not claim domain-based production execution until the signed matrix exists.

# Appendices

## Appendix A — Canonical counts and invariants

| Item | Canonical value |
|---|---:|
| Record fields | 10 |
| SPINES | 6 |
| SKILLS | 29 |
| ORCS | 4 |
| Canonical firing-engine identities | 39 |
| Immutable firing positions | 39 |
| ARC ORC controllers above the 39 | 1 |
| Fixed head positions | 10 |
| Domain-controlled middle positions | 24 |
| Fixed tail positions | 5 |
| Execution blocks | 8 |
| Block counts | 4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39 |
| Domains | 128 |
| Families | 15 |
| Record modes | 2 |
| Expected top-level ARC lifecycle positions | 41 |

The expected 41-position layout is OPEN + 39 canonical positions + CLOSE-AND-VERIFY. A validly sealed run has exactly 41 persisted and independently verified top-level lifecycle positions. An UNSEALED run is an incomplete/invalid lifecycle and MUST NOT be represented as 41 valid events. Auxiliary and per-claim event-chain records do not increase that top-level lifecycle count.

### A.1 Machine-check requirements

A conformance validator MUST independently check:

- exactly ten canonical record fields and their fixed order;
- exactly 39 engine identities and the mapping in §3;
- exactly 39 positions and the mapping in §4;
- `6 + 29 + 4 = 39`;
- `4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39`;
- exactly 128 unique domain IDs assigned to exactly 15 families in the approved registry;
- exactly 24 middle-position activation decisions per domain;
- an expected 41-position lifecycle for each opened ARC run, with exactly 41 valid persisted positions required before a sealed outcome can be asserted;
- no auxiliary event counted as an extra firing position;
- no missing implementation input represented as complete.

A machine-check pass establishes only the properties that the validator actually checks. It is not a substitute for runtime, signature, storage or independent review tests.

## Appendix B — Controlled artefact register

| Artefact | Content | Runtime effect until valid |
|---|---|---|
| Record schema | Ten fields, types, sentinels, serialization and test vectors | Blocks record commit if absent or invalid |
| Domain ontology | 15 family IDs and 128 domain IDs/names/definitions | Blocks domain classification if absent or invalid |
| Domain activation matrix | 128 rows × 24 positions, 3,072 signed decisions | Blocks production domain-dependent dispatch |
| Criticality table | 39 positions, criticality class, trigger and failure consequence | Blocks production dispatch |
| Engine binding manifest | 39 identity/position/implementation/version contracts | Blocks engine dispatch if binding is missing or inconsistent |
| Relation/quantity/sentinel registries | Approved relations, units, quantity kinds and sentinel meanings | Blocks affected record validation |
| Skip-reason registry | Allowed reasons, scope and required support | Blocks all skips without a valid code |
| Record-type/link registry | Record classes and immutable typed links | Blocks unsupported evidence/provenance links |
| Evidence-method registry | Methods, limits, support/refute criteria and freshness | Blocks affected MODE 1 promotion |
| Authority/key registry | Roles, keys, scopes, validity, revocation and delegation | Blocks signature-dependent approval and promotion |
| ARC and claim schemas | OPEN, slot, auxiliary, per-claim and CLOSE payloads; aggregation rules | Blocks run closure if schema/aggregation invalid |
| Error/status registry | Stable errors and state transitions | Unknown codes fail closed |
| Migration manifest | Scan roots, exclusions, item classifications and dispositions | Blocks migration completion claim |
| Qualification package | Test results, environment, commit and artefact digests, independent review | Blocks release-readiness claim |

All execution-blocking artefacts are versioned, canonically serialized, hashed, signed by the configured authority where required, verified as current/unrevoked and bound into ARC_OPEN. A file's presence alone is insufficient.

## Appendix C — Evidence and conformance vocabulary

| Term | Definition |
|---|---|
| Raw artifact | Exact original bytes captured at intake. |
| Derived representation | A transformed/normalized view linked to raw bytes and its transformation. |
| Atomic claim | One claim unit processed and tracked independently. |
| Canonical record | Exactly ten fields in the prescribed order. |
| Engine identity | Permanent canonical engine ID/name. |
| Firing position | One of the 39 fixed ordered slots. |
| Slot outcome | The single run-level result for a firing position. |
| Per-claim decision | Claim-specific sub-result linked to one or more canonical slots. |
| Auxiliary event | Event-chain record that is not an extra canonical firing position. |
| Domain | One approved category assigned to an atomic claim. |
| Family | One of the 15 groupings of domains. |
| Activation matrix | Signed domain-to-middle-position FIRE/SKIP policy. |
| Criticality table | Signed mandatory/conditional/optional designation and consequences for positions. |
| Receipt | Claim/source/method-bound evidence or approval record. |
| Signature | Cryptographic authentication under a trusted key; not a digest. |
| Hash | Deterministic digest of specified bytes; does not prove truth. |
| Merkle proof | Proof that a leaf is included under a declared root. |
| Checkpoint | Signed statement binding ledger/event/character roots and sequence ranges. |
| External anchor | Separately controlled location or service retaining signed checkpoint evidence. |
| COMPLETE | Complete run outcome derived from verified persisted evidence. |
| PARTIAL | Validly sealed incomplete outcome. |
| FAILED | Persisted, verifiable close recording execution failure. |
| UNSEALED | No trustworthy complete lifecycle/close seal can be established. |
| VERIFIED1 | MODE 1 verdict after all applicable approved gates pass. |
| PROVED0 | Formal derivation under declared premises; not empirical verification. |
| NOT_TESTED | Test not performed. It is not PASS. |
| NOT_PROVED | Evidence does not establish the proposition. |
| CONFLICT | Relevant evidence or records disagree; conflict is retained. |

## Appendix D — Non-negotiable operating rule

**Thought remains thought until a separate MODE 1 record passes the approved evidence, exact-claim match, source/reviewer independence, quantity, cause, new-record and durable-logging gates. Every ARC run represents all 39 fixed positions in order, records every skip/failure/abort explicitly, and may be considered COMPLETE only after the persisted close is independently verified under approved domain, criticality, claim-aggregation, held-claim, trust and integrity policies. A hash is not truth, a digest is not a signature, and an untested requirement is not PASS.**

## Appendix E — inherited Version 1.0.1 ratified maintenance-revision decisions (historical predecessor record)

The following decisions were incorporated into the ratified Version 1.0.1 predecessor baseline. They are reproduced here as historical predecessor material:

1. Controlled Artefacts is the seventh architectural element.
2. A signed 39-position criticality table is separate from the 128 × 24 domain activation matrix.
3. Specification version is `1.0.1`; this owner-ratified maintenance revision supersedes the v1.0.0 baseline without changing the ten-field model, 39 identities/positions, 128-domain catalogue, two modes or seven promotion gates.
4. The only normative keywords are MUST, MUST NOT, SHOULD, SHOULD NOT and MAY.
5. `SOURCE` means the proposition subject; `RELATION` is the predicate; `TARGET` is the object. Evidence origin and publisher are external provenance metadata.
6. Domain assignment occurs after PACK at step 10 and before ORDER at step 11.
7. Multi-claim aggregation is deterministic and yields one run-level outcome per canonical slot.
8. A held claim makes the run PARTIAL, never VERIFIED1; adjudication requires a signed event and a new ARC run.
9. DRY_RUN is an execution-mode flag, not a fifth run status. The only run statuses are COMPLETE, PARTIAL, FAILED and UNSEALED.
10. The entire Axi0mPr1me system is in rebuild scope; this specification is the first work product.
11. The owner-supplied legacy field-to-engine matrix is reconciled 10/10 to §5 and its 39 legacy labels are crosswalked to the permanent canonical engine IDs in §5.1; `PRIME` denotes `PACK`/ID 014.
12. Static artefact/trust preflight precedes ARC_OPEN; claim-specific domain assignment occurs after the completed PACK slot (step 10) and before ORDER (step 11).
13. Forty-one is the expected ARC lifecycle layout. Only a fully verified OPEN + 39 slots + CLOSE is a valid 41-position sealed run; an invalid/missing close remains UNSEALED and does not count as a valid close event.
14. Owner ratification authorises the specification and build baseline, not the missing production matrix, trust identities, signatures, runtime qualification or release approval.
15. Field/engine and implementation-binding validators key by explicit `canonical_engine_id` and resolve `canonical_step_no` separately; list/array position is never an identity or firing-order key.
16. Pre-open diagnostics are isolated in `OPS/PREOPEN` with `PREOPEN-` IDs; ARC run IDs use the separate `ARC-` namespace.
17. Run-level status is derived once using the precedence `UNSEALED`, `FAILED`, `PARTIAL`, `COMPLETE`; one or more held claims satisfy one Boolean PARTIAL condition.
18. B-03 criticality and B-04 registry/lexicon schemas are frozen and tested during Phase 2, before production signatures or matrix values are available.
19. Phase 1 uses the Python 3.11+ `src/axiompr1me/` layout, isolated execution profiles, deterministic configuration output and `python -W error::ResourceWarning -m pytest` as the standard test command.

**Historical Version 1.0.1 build status:** OWNER-AUTHORISED TO START under the predecessor ratification only. Phases 1 and 2 were authorised against the v1.0.1 maintenance baseline. This historical approval is not a Version 2.0.0 DRAFT implementation authorisation. Production domain dispatch, trusted MODE 1 promotion, migration completion and release remained blocked by the real artefacts and operational inputs listed in §22 until they were populated, approved, signed and tested.

**Implementation status:** NOT ASSESSED. No software test or release claim is made by this specification.

## Appendix F — Source and evidence register

This register records the principal source material used to assemble this specification. Inclusion means the source was consulted for the stated purpose; it does not mean every claim within that source is independently verified or approved.

| Source | Use in this specification | Evidence boundary |
|---|---|---|
| RFC 2119, *Key words for use in RFCs to Indicate Requirement Levels* (March 1997) | Defines the normative meanings of MUST, MUST NOT, SHOULD, SHOULD NOT and MAY used by this draft | IETF Best Current Practice; apply together with RFC 8174 for interpretation of all-capital usage. [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) |\n| RFC 8174, *Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words* (May 2017) | Clarifies that the RFC 2119 meanings apply when the key words appear in all capitals | IETF Best Current Practice. [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) |
| `10-PRIME-39_MASTER_SPECIFICATION.md`, `RalphCraythorne/10-PRIME-39`, main, commit `8b194457e9c9490051bfd49d0d757320cb4fafb17c4865d039c5b3825e2076e9` | Canonical ten-field, 39-engine, firing-order, domain, mode and promotion baseline | Source identity was previously fetched and its Git blob identity matched. It is not proof of Axi0mPr1me implementation. |
| `AXI0MPR1ME_MASTER_SPECIFICATION_v1_0_1_CORRECTED.md` in the Library | Earlier corrected technical material and issue reconciliation | An unratified source draft that used the v1.0.1 label before this repository-published maintenance revision. It is not this v1.0.1 document and has no independent normative authority. |
| `Axi0mPr1me_MASTER_SPECIFICATION_v0_1_0.md` in the Library | Prior owner-directed full build baseline from which v1.0.0 was completed | Superseded first by v1.0.0 and then by the ratified v1.0.1 predecessor; retained as historical source evidence. |
| `PRIME39_PHASE2_DESIGN_20261219.zip` and `PRIME39_PHASE2_CONTRACT_DESIGN_DRAFT.zip` | Architecture gap register, draft schemas, contract tests and implementation blockers | Draft/static design. Schema fixture test results do not qualify the live runtime or production policies. |
| `PRIME_V2_CANONICAL_REFERENCE_20261219.zip` and its apply report | Reference implementation patterns and adversarial test design | Reported test results use fixture engines, synthetic policy/matrix, ephemeral keys and an in-memory store; not production qualification. |
| `PRIME39_ENGINE_BINDING_MANIFEST(4/5).json` and crosswalks | Candidate 39-to-implementation mapping against a 68-class pool | Static candidates only; 9 CONFLICT and 30 PARTIAL were reported. Runtime import, instantiation, adapter execution, dispatch and determinism remain NOT_TESTED. |
| Uploaded `field_engine_matrix.png` | Reconciled legacy field-to-engine labels against §5 and permanent engine IDs in §5.1 | Image SHA-256 `aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2`; 10/10 field-row mapping comparison. Design evidence only, not a runtime contract or domain matrix. |
| `02_AUTHENTICATED_EVIDENCE_AND_RECEIPTS.py` | Reviewed as a separate evidence-attestation candidate | Not counted as one of the 39 canonical engines and not integrated or runtime-qualified by this specification. |
| TPR001 formal-research documents in the Library | Inventory context only | Separate workstream. Not silently merged into Axi0mPr1me requirements. |

The repository archive retains previous working drafts byte-for-byte where those files were present in the repository. This register does not claim that a missing reviewer source was recovered in its original bytes. Any later recovered source must be added by a controlled appendix revision with its own identity and provenance record.


---

# VERSION 2.0.0 SUCCESSOR AMENDMENTS — NORMATIVE DELTA

**Version:** 2.0.0  
**Status:** DRAFT — ENGINEERING RESOLUTIONS INCORPORATED; NOT RATIFIED; NOT IMPLEMENTATION-QUALIFIED  
**Predecessor:** Axi0mPr1me Master Specification v1.0.1  
**Document sequence:** Document 3 of 6  
**Change rationale:** See Document 2, *Axi0mPr1me Master Specification — Findings Prompting Version 2*.

## V2.0.0 authority and precedence

This file preserves the complete v1.0.1 master text as its inherited baseline and appends the following successor amendments. The inherited clauses remain applicable unless this delta explicitly clarifies or supersedes them. Where an inherited clause conflicts with a v2.0.0 DRAFT amendment, the v2.0.0 DRAFT amendment takes precedence for this draft. The predecessor remains unchanged and historically identifiable.

This document is a draft. It does not become the ratified production authority until the owner approves the complete version, all controlled artefacts required for the relevant scope are approved, and the required qualification gates pass.

## V2.1 Normative terms

The single normative vocabulary for this complete successor specification is **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY**. These terms are interpreted in accordance with RFC 2119 and RFC 8174 when used in all capitals. `REQUIRED`, `SHALL` and `SHALL NOT` are not normative keywords here and MUST NOT be used to express a requirement or recommendation. This rule applies to inherited text and successor amendments alike; the v2 amendment does not introduce a second vocabulary. A deviation from a MUST requires an explicitly approved, versioned exception and cannot silently alter canonical architecture. The inherited Version 1.0.1 decision recorded in Appendix E is retained as historical lineage and is also the vocabulary adopted by this successor draft.

## V2.2 Frozen architecture

Unless a later owner-approved version explicitly changes them, v2.0.0 DRAFT preserves:

- exactly ten canonical record fields and their fixed order;
- exactly 39 canonical engine identities and 39 firing positions;
- six SPINES, 29 SKILLS and four ORCS;
- eight firing blocks and the fixed 01–39 order;
- two modes, MODE 0 and MODE 1;
- one ARC ORC controller above the 39 engines;
- seven promotion gates;
- the existing canonical domain/family catalogue as a baseline pending the ontology review.

No domain taxonomy change may silently add an engine, firing position, record field, mode or promotion gate.

## V2.3 Run-level and claim-level outcomes

A run may contain one or more atomic claims. Each claim MUST retain its own identity, source-span provenance, domain decision or unresolved state, per-position sub-results, evidence state, verdict, workflow state and promotion eligibility.

Each firing position MUST record:
1. one run-level slot outcome; and
2. a per-claim sub-result for every claim in the run.

These are different data dimensions and MUST NOT be conflated. A run-level outcome is an aggregation for orchestration and lifecycle purposes; it is not a replacement for the claim-level evidence.

The implementation MUST define a closed, versioned vocabulary for run-level slot outcomes and claim-level sub-results. At minimum, the model MUST distinguish executed successfully, executed unsuccessfully, legitimately skipped, held, blocked, not executed because an earlier gate failed, and outcome unknown. The exact serialized enum names and compatibility mapping MUST be frozen in the lifecycle schema before implementation qualification. An unknown outcome MUST NOT be mapped to PASS or SKIP.

Aggregation MUST be deterministic and loss-preserving. It MUST retain the set of claim-level outcomes and the reason for any aggregate PARTIAL, BLOCKED, FAILED, HELD or UNSEALED state. Aggregation MUST NOT convert an individual claim failure or hold into success.

## V2.4 Empty claim set

A normal claim-processing ARC run MUST contain at least one atomic claim. If the input yields no atomic claims, the request MUST be rejected before ARC_OPEN with the stable error `CLAIM_SET_EMPTY`. No normal 41-position ARC lifecycle may be represented as successfully completed for that request.

If a future operational workflow genuinely requires a zero-claim run, it MUST be specified as a separate run type with its own lifecycle and tests. It MUST NOT weaken this rule by implication.

## V2.5 Held claims and partial runs

A claim held for unresolved domain, insufficient evidence, invalid structure, missing prerequisite or another blocking condition MUST remain individually held with a stable reason code and provenance.

Independent claims MAY continue where doing so cannot contaminate the held claim or bypass a shared prerequisite. The run-level result MUST reflect the held claim and MUST NOT be reported as wholly successful.

A held claim MUST NOT be promoted to MODE 1. A claim processed in a run whose aggregate result is PARTIAL MAY only be considered for promotion if its own complete qualifying evidence path is independently verified and the promotion authority explicitly permits claim-isolated promotion. The safer default is to require a separate complete qualifying ARC run for the claim. No partial-run rule may waive any of the seven promotion gates.

## V2.6 Skip eligibility and trigger semantics

The domain activation matrix determines domain-specific applicability; the criticality table determines mandatory, conditional and optional status. Neither may override the other.

A position MAY be skipped only if:
- it is OPTIONAL and the applicable contract permits omission; or
- it is CONDITIONAL and its trigger has been evaluated under the pinned trigger rule and is demonstrably false.

A missing, malformed, unavailable, ambiguous or uncomputed trigger is UNKNOWN, not false. An UNKNOWN trigger MUST NOT authorise a skip. A mandatory position MUST execute at its required scope. A matrix entry cannot downgrade a mandatory position or suppress a triggered conditional position.

Every SKIP MUST carry a permitted reason code, the rule/version that authorised it, the evaluated trigger where applicable, and sufficient evidence to reproduce the decision.

## V2.7 Domain-classification checkpoint and held-domain semantics

The authoritative classification checkpoint occurs after step 10 PACK and before step 11 ORDER. It is an ARC ORC controller operation, not a 40th engine and not an additional firing position.

The classifier MUST use only declared, version-pinned inputs: original source and source span; lossless converted representation; outputs from the relevant preceding steps; ten-field candidate; declared task/claim context; approved ontology registry; and approved classifier/ruleset.

The classifier MUST NOT use the activation matrix to choose a domain. It MUST NOT use results from steps 11–34 to retroactively determine the domain. It MUST emit the domain and family IDs, classifier and ontology versions/digests, decision rationale codes, confidence/ambiguity data, and any hold reason as a controller event.

Each atomic claim receives exactly one approved domain and one family, or an explicit unresolved/held state. If the claim contains materially distinct assertions, SPLIT MUST separate them where possible. A claim MUST NOT be assigned multiple primary domains merely to avoid resolving ambiguity.

An unresolved claim receives no fabricated domain, no fabricated family and no domain activation row. Its domain-dependent per-claim work is HELD. Run-level structural controls may execute under domain-independent contracts, but their execution MUST NOT be represented as domain classification or domain-specific validation.

## V2.8 Domain ontology: catalogue, registry and activation matrix

The domain system consists of three separate controlled artefacts:

1. **Canonical catalogue:** permanent family/domain IDs, canonical names, family membership and lifecycle state.
2. **Ontology registry:** definitions, scope, inclusion/exclusion rules, aliases, hierarchy, relations, overlap rules, classification precedence and examples.
3. **Activation matrix:** 128 domain rows × 24 ordered middle positions (11–34), with 3,072 explicit applicability decisions for the applicable catalogue version.

The catalogue does not itself define every boundary. The ontology registry does not itself decide which engines fire. The activation matrix does not classify claims. These artefacts MUST be version-bound and cross-referenced by immutable IDs and digests.

### V2.8.1 Baseline preservation

The existing 15 families, 128 domain names, FAM-01–FAM-15 IDs and DOM-001–DOM-128 IDs are retained as the v1.0.1 baseline pending formal audit. Their count and stable identifiers MUST NOT be changed merely to make the taxonomy appear more comprehensive.

Any proposed new domain, retirement, split, merge, rename or family reassignment requires:
- a documented coverage gap or demonstrated ambiguity;
- impact analysis against existing IDs, records, aliases, classifier rules and matrix entries;
- a backward-compatibility and migration decision;
- positive, negative, ambiguous and boundary test cases;
- owner approval and a signed registry revision.

Existing IDs MUST NOT be silently reused. Retired IDs remain reserved and resolvable for historical records.

### V2.8.2 Required domain entry schema

Every active domain entry MUST contain, at minimum:

- `domain_id`, `canonical_name`, `family_id`, `status`;
- `definition`;
- `scope_inclusions`;
- `scope_exclusions`;
- `parent_domain_ids` and `child_domain_ids`, where applicable;
- `aliases` and `deprecated_terms`;
- `related_domain_ids`;
- `overlap_rules`;
- `classification_features` and `classification_constraints`;
- `precedence_rules` or an explicit declaration that no precedence applies;
- positive examples;
- negative examples;
- ambiguous examples and expected hold/split behaviour;
- version, effective date, change rationale and predecessor reference;
- content digest, approver identity, signature and revocation state.

No field may be silently omitted because a domain appears obvious. Where a property is not applicable, record an explicit typed NOT_APPLICABLE value and rationale.

### V2.8.3 Family entry schema

Every family MUST have a permanent family ID, canonical name, definition, organising principle, inclusion criteria, exclusion criteria, member-domain IDs, and rationale for membership. A family is a taxonomy grouping; it is not automatically an engine profile or a claim-level multi-domain assignment.

Each active domain MUST have exactly one primary family. Cross-disciplinary relations belong in ontology relations and must not be represented by duplicating the domain into multiple primary families.

### V2.8.4 Completeness review

The ontology review MUST test:
- coverage of broad knowledge areas and practical activity areas;
- coverage of specialist and interdisciplinary areas;
- duplicated or overlapping domain concepts;
- category-level consistency (discipline, profession, activity, evidence type, legal instrument, sector, and method are not interchangeable);
- whether parent/child relationships are appropriate;
- whether each domain has usable and distinguishable boundaries;
- whether out-of-catalogue inputs can be safely held or routed for controlled ontology change.

A coverage gap is not automatically a reason to add a domain. First determine whether it is correctly covered by an existing domain, alias, child concept, related-domain relation or task type. Add a domain only where a distinct stable subject area cannot be represented adequately without damaging classification precision.

The review MUST record its scope, reference taxonomy sources, reviewers, decision criteria, candidate gaps, disposition of each candidate, and unresolved limitations. “128 entries exist” and “family counts sum to 128” are integrity checks, not completeness evidence.

## V2.9 Activation matrix requirements

For every active domain, the matrix MUST contain exactly 24 ordered entries corresponding to steps 11–34. Each entry MUST specify:
- canonical step number and engine ID;
- FIRE or SKIP decision;
- activation condition;
- claim/field scope;
- prerequisites and preconditions;
- trigger evaluation semantics;
- approved skip reason where SKIP is permitted;
- measurement, evidence, mode and policy references;
- domain/ontology/matrix/ruleset versions;
- approver, signature, digest, effective date and revocation state.

The production matrix MUST contain 128 × 24 = 3,072 validated decisions for the exact approved catalogue version. A changed domain catalogue invalidates the affected matrix version and requires impact analysis and requalification.

Missing, incomplete, duplicate, stale, unsigned, revoked or invalid matrix content MUST block production domain-dependent dispatch and prevent a successful conformant close. Synthetic matrices are permitted only in TEST_ONLY fixtures and MUST be visibly labelled as synthetic.

## V2.10 Domain and matrix test programme

The conformance suite MUST use stable unique test identifiers and trace each test to requirements, ontology entries, matrix cells, engine contracts and result evidence.

Minimum test layers:
1. Catalogue uniqueness and referential integrity.
2. Exactly one primary family per active domain.
3. Family member counts and membership reconciliation.
4. Domain definition completeness.
5. Inclusion/exclusion boundary tests.
6. Alias and deprecated-term resolution.
7. Parent/child and related-domain integrity.
8. Overlap and precedence tests.
9. Positive classification tests for every active domain.
10. Negative classification tests for every active domain.
11. Ambiguous and boundary tests for every domain pair or documented overlap class.
12. Unknown/out-of-catalogue input tests.
13. Compound-claim split tests.
14. Insufficient-information and unresolved-domain hold tests.
15. Determinism and pinned-version replay tests.
16. Full 3,072-cell matrix schema and semantic validation.
17. FIRE precondition and execution tests for every FIRE cell.
18. SKIP trigger and reason-code tests for every SKIP cell.
19. Criticality conflict tests proving mandatory/triggered conditional positions cannot be suppressed.
20. Missing, stale, revoked and invalid-signature artefact tests.
21. Migration and backward-compatibility tests for registry changes.
22. Regression tests for every previously approved classification vector.

Coverage accounting MUST report both test count and distinct requirement/domain/matrix-cell coverage. A test that merely loads a row does not prove its semantic correctness. A synthetic fixture does not qualify a production artefact.

## V2.11 Determinism and execution identity

Every behaviour-affecting input MUST be pinned or captured: specification version, record schema, engine binding manifest, ontology registry, classifier/ruleset, activation matrix, criticality table, policy sets, evidence methods, runtime/library versions, configuration and any model/version used.

A deterministic operation MUST produce the same result for the same canonical inputs and pinned versions. Nondeterministic operations MUST be declared, their input/output and environment retained, and their results MUST NOT silently become MODE 1 facts. Any permitted use of model-generated suggestions must remain distinguishable from verified evidence and pass the ordinary promotion gates.

## V2.12 ARC close and sealing

ARC close MUST distinguish proposed status from sealed status.

1. Calculate the proposed run status from all required slot and claim outcomes.
2. Construct the close event with lifecycle sequence, claim summary, slot summary, artefact versions and integrity references.
3. Persist the event using the approved atomic storage procedure.
4. Read the persisted event back from the authoritative store.
5. Independently verify the event content, lifecycle ordering, claim/slot summaries, signatures and integrity links.
6. Mark the run SEALED only after all required verification succeeds.

If persistence, read-back or verification fails or is indeterminate, the run MUST remain UNSEALED or an explicitly defined uncertain state. A successful function return or process exit code alone is not proof of durable closure.

## V2.13 Capability and qualification claims

Capability names MUST be accompanied by operational definitions, test protocols, benchmark datasets, adversarial cases, environment identity, independent review requirements and acceptance thresholds.

The system MUST distinguish architecture, implemented functionality, demonstrated task performance and independently qualified capability. No capability score, benchmark result or component name may be represented as proof of general intelligence, consciousness or human-equivalent understanding without a separately defined and defensible evaluation standard.

## V2.14 Conformance and release gate

A v2.0.0 DRAFT implementation is not conformant merely because it parses this document or passes synthetic self-tests. Qualification requires exact source revision, environment, pinned artefacts, test commands, raw outputs, independent review and explicit status for each requirement.

The following remain NOT QUALIFIED until separately evidenced:
- the complete production ontology registry;
- all production classifier rules and precedence;
- the signed 128 × 24 activation matrix;
- all 39 engine contracts and bindings;
- ARC run/claim aggregation and close sealing;
- the seven-gate MODE 0 → MODE 1 promotion path;
- security, durability, recovery and independent qualification.

## V2.15 Change log

| Change ID | Area | Version 2 treatment |
|---|---|---|
| V2-001 | Run/claim outcomes | Separate dimensions and loss-preserving aggregation |
| V2-002 | Empty claims | Reject before ARC_OPEN |
| V2-003 | Held/partial claims | Explicit claim isolation and promotion restriction |
| V2-004 | Skip logic | Unknown trigger cannot authorise skip |
| V2-005 | Domain timing | One authoritative post-PACK controller checkpoint |
| V2-006 | Domain ontology | Separate catalogue, registry and matrix |
| V2-007 | Taxonomy completeness | Formal coverage review; no arbitrary domain inflation |
| V2-008 | Matrix | Explicit 3,072-cell population and semantic tests |
| V2-009 | Determinism | Pin all behaviour-affecting versions |
| V2-010 | ARC close | Persist, read back, independently verify, then seal |
| V2-011 | Capability claims | Operational definitions and evidence-based qualification |

## V2.16 Explicit limitations

This v2.0.0 DRAFT does not claim that:
- the current 128-domain taxonomy is complete;
- the production 3,072-cell matrix exists or is approved;
- the classifier has been independently validated;
- every domain has a complete definition and boundary test suite;
- the runtime implements these amendments;
- any new domain or family has been approved;
- the system is production-qualified or released.

Those claims require separate evidence and approval. This section is part of the successor master and MUST remain visible until each limitation is closed by a controlled revision.

<!-- END VERBATIM COPY OF Axi0mPr1me_MASTER_SPECIFICATION.md -->

**End of embedded source copy.** The source specification remains DRAFT, NOT RATIFIED and NOT IMPLEMENTATION-QUALIFIED.

# 12. LAPTOP POWERSHELL CREATION RULES AND REPOSITORY TOOLS

**Procedure folder:** `file_git_execution_procedures/`  
**Canonical procedure:** `file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md`  
**Tools folder:** `tools/`  
**Local mirrored tools folder:** `Z:\tools\`  
**Status:** ACTIVE OWNER WORKFLOW INSTRUCTION — NOT PART OF THE NORMATIVE PRIME PRODUCT SPECIFICATION

This section records the owner's standing workflow for laptop PowerShell scripts and the matching repository tool store. The procedure does not change the Axi0mPr1me normative architecture.

## 12.1 File Git Execution Procedures folder index

**Source file:** `file_git_execution_procedures/README.md`

# File Git Execution Procedures

This folder contains the standing operating rules for creating, generating, running, packaging and synchronising owner-managed executable and automation artefacts.

## Canonical procedure

- [File Git Execution Procedures](FILE_GIT_EXECUTION_PROCEDURES.md) — mandatory two-way Git synchronisation for every managed executable entry point and orchestration runner, including shell scripts, batch files, PowerShell, Python, compiled programs, launchers, installers, macros, build/package hooks, scheduled jobs, services and CI/CD workflows.

The procedure is an operational workflow instruction. It does not amend the normative Axi0mPr1me product specification.

## Core completion rule

Every managed execution performs a pre-execution reconciliation check and invokes the shared two-way synchronisation controller after its work completes, including handled failure. Compiled or third-party executables use an integrated source-level hook or a verified launcher. Unresolved conflicts, unavailable credentials or missing repository mappings are reported as BLOCKED, PARTIAL or CONFLICT; they are never presented as successful synchronisation.


## Mandatory AI/agent instruction

Any AI assistant or coding agent working in Axi0mPr1me MUST first fetch and read the complete canonical procedure from the main branch:

- Repository: RalphCraythorne/Axi0mPr1me
- Path: file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md

This applies before creating, generating, modifying, compiling, packaging, installing, launching or executing managed executable or automation artefacts. A chat summary or cached copy is not a substitute for the current Git document. If it cannot be read, or if the sync controller/repository mapping is unavailable, report BLOCKED/PENDING_SYNC and do not claim automatic synchronisation.


## 12.2 File Git Execution Procedures

**Source file:** `file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md`

# File Git Execution Procedures

**Document ID:** AXI0MPR1ME-OPS-FILE-GIT-EXECUTION  
**Document type:** Standing executable creation, execution, automation and Git synchronisation procedure  
**Folder:** `file_git_execution_procedures/`  
**Canonical filename:** `FILE_GIT_EXECUTION_PROCEDURES.md`  
**Status:** ACTIVE OWNER WORKFLOW INSTRUCTION — NOT PART OF THE NORMATIVE PRIME PRODUCT SPECIFICATION  
**Default runtime:** Windows PowerShell 5.1 for PowerShell tools; use the approved runtime for each other executable type  
**Local tool root:** `Z:\tools\`  
**Repository tool root:** `tools/\` at the root of the local Axi0mPr1me Git checkout  
**Git publication target:** `main` — direct commit/push; no feature branch unless the owner explicitly changes this rule

---

## 1. Purpose and scope

This document defines the standing rules for creating, saving, running, publishing and synchronising every owner-managed executable or automation entry point used on the owner's machines and within the managed operating structure. It covers interpreted scripts, shell and command files, compiled programs, launchers, installers, macros, build and package hooks, scheduled jobs, services and CI/CD workflows. The execution-completion synchronisation rule applies to the actual entry point or orchestrator that controls each run, not merely to files stored under Z:\tools\.

The short rule is:

> Every owner-managed executable or automation entry point must explicitly invoke the approved shared two-way Git synchronisation controller when its work finishes, including handled failure paths. This applies to scripts, shell and batch files, compiled programs, launchers, installers, macros, build/package hooks, scheduled tasks, services and CI/CD workflows. The PowerShell-specific copy/paste launcher and mirrored-tool rules below remain the delivery standard for reusable laptop PowerShell tools.

The local and repository tool folders are intended to be two-way mirrors. Neither side may silently overwrite a different version on the other side.

This is an operational workflow instruction. It does not modify the Axi0mPr1me product specification, canonical record, engine count, firing order, modes, ARC lifecycle, evidence rules or release authority.

## 2. Canonical locations and path mirroring

There are two corresponding roots:

| Purpose | Canonical location |
|---|---|
| Local Windows tools | `Z:\tools\` |
| Axi0mPr1me repository tools | `<Axi0mPr1me repository root>\tools\` |
| This procedure document | `file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md` |

For every managed tool, its relative path below each root MUST be identical.

Example:

| Local copy | Git repository copy |
|---|---|
| `Z:\tools\SYNC_GIT_REPOSITORIES.ps1` | `tools/SYNC_GIT_REPOSITORIES.ps1` |
| `Z:\tools\PRIME\VALIDATE_PRIME_RECORDS.ps1` | `tools/PRIME/VALIDATE_PRIME_RECORDS.ps1` |
| `Z:\tools\GIT\RECONCILE_REPOSITORIES.ps1` | `tools/GIT/RECONCILE_REPOSITORIES.ps1` |

The script MUST preserve subfolders and filenames. It MUST NOT flatten folder structures or create duplicate copies under guessed names.

### 2.1 Repository discovery

Do not guess the local Axi0mPr1me checkout path. The launcher or tool MUST:

1. Detect whether its current directory is inside the Axi0mPr1me Git worktree and use `git rev-parse --show-toplevel` only after verifying the repository origin.
2. Otherwise check an explicitly configured `AXIOMPRIME_REPO_ROOT` environment variable, if present, and verify it.
3. Otherwise present a menu to browse for or enter the actual local repository root.
4. Verify the repository origin is `RalphCraythorne/Axi0mPr1me` before writing to it.
5. Verify that the target branch is `main` before committing or pushing.

A same-named folder is not proof that it is the correct repository. If origin, branch or repository identity is uncertain, stop without writing.

### 2.2 Exact folder reuse

Before creating any target folder, inspect the selected target and its parents. Reuse the exact existing folder when it is the intended destination. Do not create alternate spellings, case variants, duplicate numbered folders or near-identical directory names.

For a selected project folder, show its full path and repository-relative path. If no unambiguous match exists, ask the user to select the correct location from a numbered menu. Never infer the destination from a partial folder name.

## 3. Mandatory response format: one paste-ready launcher

When the owner asks for a PowerShell script, the response MUST provide one complete PowerShell code block that can be pasted directly into a PowerShell terminal.

The launcher MUST do all preparation automatically. The owner MUST NOT need to open an editor, manually create a file, combine code fragments or guess a save location.

The launcher MUST:

1. Set safe error handling.
2. Check that `Z:\` is available. If it is unavailable, stop; do not silently use another drive.
3. Create `Z:\tools\` if it does not exist.
4. Identify and verify the local Axi0mPr1me repository when the script is a managed repository tool.
5. Create the repository `tools\` folder if it does not exist.
6. Check whether the exact target filename and folder already exist in either location.
7. Avoid overwriting a different existing file without an explicit replacement path, backup and confirmation.
8. Write the complete script source to the local tools root.
9. Write the same script bytes to the corresponding repository tools path.
10. Calculate SHA-256 for both copies and require an exact match.
11. Verify that both files exist, are non-empty and are byte-identical.
12. Commit and push the repository copy directly to `main` when the change is authorised and all Git checks pass.
13. Execute the saved local script, not an unsaved or separately copied version.
14. Report the saved paths, hashes, commit and push result, execution result, output paths and any blockers.

If the operation is intentionally a one-time disposable snippet rather than a reusable tool, the response MUST say so. The script still saves to `Z:\tools\`; it need not be published to the repository unless the owner has requested it or it has reusable value. The default classification is a managed tool and therefore both copies are required.

## 4. Tool naming and atomicity

Every tool name MUST describe one clear action and target.

Preferred pattern:

`VERB_OBJECT[_SCOPE].ps1`

Examples:

- `AUDIT_GIT_REPOSITORIES.ps1`
- `SYNC_AXIOMPRIME_TOOLS.ps1`
- `VALIDATE_PRIME_RECORDS.ps1`
- `BACKUP_PROJECT_FOLDER.ps1`

Naming rules:

1. Use uppercase words separated by underscores.
2. Start with a precise verb such as `AUDIT`, `SYNC`, `VALIDATE`, `BACKUP`, `EXPORT`, `COMPARE` or `RESTORE`.
3. Name the object being acted on.
4. Add a scope suffix only when it disambiguates the tool.
5. One tool should perform one coherent responsibility. Do not combine unrelated maintenance operations into a single script.
6. Before choosing a name, inspect the repository `tools/` folder and local `Z:\tools\` for an existing exact or equivalent tool.
7. Reuse or extend the existing tool where appropriate. Do not create near-duplicates.
8. Prefer a reusable generic tool when the same operation applies to multiple project folders. Add a specialised variant only when it requires genuinely different rules, permissions, interfaces or validation.

## 5. Mandatory interactive menu

The saved `.ps1` MUST provide a numbered interactive menu by default.

The menu MUST be task-specific and MUST:

- show the tool name and purpose;
- list only real supported actions;
- identify which actions are read-only, preview-only or mutating;
- validate numeric input;
- include an Exit option;
- show the selected target in full before a mutation;
- return to the menu after an operation when useful;
- give a clear `PASS`, `FAIL`, `PARTIAL` or `BLOCKED` result.

For tools that operate on project folders, the menu SHOULD provide:

1. List and inspect available project folders.
2. Select a project folder by number.
3. Enter or browse to a different folder.
4. Audit or preview the operation.
5. Execute the selected operation.
6. View the report or log.
7. Exit.

Do not silently pick the first folder. Show full paths and make the selected target visible before execution.

For tools that modify data, provide an audit or dry-run option where practical. A dry-run MUST NOT be reported as an executed operation.

## 6. PowerShell version and code quality

Windows PowerShell 5.1 is the default target.

If PowerShell 7 or later is genuinely necessary:

- explain why before the launcher is run;
- detect the installed version;
- stop with a precise requirement if unavailable;
- do not silently change the user's execution environment.

Scripts MUST use explicit error handling, check external-command exit codes, quote paths safely, support spaces and non-ASCII path names where practical, and avoid reliance on the current working directory unless explicitly set.

Use functions for meaningful operations, validate inputs, and include comments for non-obvious behaviour. Avoid external modules when built-in PowerShell/.NET functionality is sufficient. If a dependency is required, check for it and explain installation requirements.

## 7. Two-way synchronisation rules for the tool folders

The managed tool set under `Z:\tools\` and repository `tools/\` MUST remain mirrored by relative path and content.

Synchronisation is two-way. It is not a one-directional copy from Git to the laptop or from the laptop to Git.

### 7.1 Required per-file reconciliation

A synchroniser SHOULD retain the last-common SHA-256 for each managed relative path in a local sync-state manifest, for example:

`Z:\tools\.axiomprime-sync\manifest.json`

For each relative tool path, compare:

- last-common hash;
- current local hash;
- current repository hash.

Apply these rules:

| Local state | Repository state | Required action |
|---|---|---|
| Both match last-common hash | Both unchanged | No action |
| Local changed; repository still matches last-common | Local is the only changed side | Copy local to repository; verify; commit/push |
| Repository changed; local still matches last-common | Repository is the only changed side | Copy repository to local; verify |
| Both changed to identical bytes | Same resulting content | Update manifest; no conflict |
| Both changed to different bytes | Concurrent divergent edits | Preserve both; mark `CONFLICT`; stop for user resolution |
| No manifest entry; only one side exists | Single initial copy | Copy to missing side after verification |
| No manifest entry; both exist and are identical | Same initial content | Establish common baseline |
| No manifest entry; both exist but differ | Unknown history | Preserve both; stop for user choice |

File timestamps alone MUST NOT decide which side wins. A newer timestamp is not proof that a file is the intended version.

The manifest MUST be updated only after successful copy, hash verification and any required Git commit/push. Back up the previous manifest before replacing it.

### 7.2 Folder structure

Preserve matching relative directory structures. Create a missing corresponding directory only when a managed tool needs it. Do not create or mirror unrelated user folders.

A tool may create task-specific subfolders inside `Z:\tools\` and repository `tools/\`, but the relative paths MUST match exactly.

### 7.3 Conflict behaviour

When both sides changed differently, or the last-common hash is missing and contents differ:

- do not overwrite either copy;
- preserve both versions;
- report both full paths and hashes;
- identify the last-common hash if available;
- stop synchronisation for that file;
- ask the owner to select, merge or retain both versions under distinct unambiguous names.

Never use `git reset --hard`, `git clean`, force-push or an automatic "take local" / "take remote" policy to resolve a tool conflict.

## 8. Direct publication to GitHub main

The owner's requested publication target for managed tools is the repository's `main` branch. Do not create a feature branch by default.

Before committing a tool, the launcher or synchronisation tool MUST:

1. Verify repository origin and root.
2. Verify the current branch is `main`.
3. Fetch `origin/main`.
4. Confirm the worktree and index state are understood.
5. Check whether the target path already exists and whether it is the same tool.
6. Back up the existing local/repository tool before replacement.
7. Review staged changes and file sizes.
8. Run available secret scanning. A heuristic scan alone is not proof that no secrets exist.
9. Run syntax/static checks where appropriate.
10. Verify the staged tool file is exactly the same as the local copy.
11. Commit only the intended tool files and required manifest/index updates.
12. Push normally to `origin main`.
13. Fetch/read back the remote commit and verify the resulting blob hash.

Use a normal non-force push only. If the branch is protected, credentials are unavailable, GitHub rejects the push or history has diverged, stop and report the exact reason. Do not silently fall back to another branch.

Direct-to-main publication is the default requested workflow, but it does not override repository branch protection, access controls, required checks or GitHub policy.

## 9. Execution order

For a new or updated managed tool, the normal order is:

1. Determine the exact operation and target scope.
2. Inspect existing tools and target folders.
3. Select or confirm the atomic filename and relative path.
4. Generate the complete PowerShell 5.1 script.
5. Save it under `Z:\tools\<relative path>`.
6. Save identical bytes under repository `tools/<relative path>`.
7. Verify both copies and SHA-256 equality.
8. Review secrets, dependencies, size and unintended content.
9. Commit and push to `main` using normal Git operations.
10. Fetch/read back and verify the remote file identity.
11. Execute the saved local script.
12. Retain logs/reports in the task's output directory.
13. Report Git publication and execution outcomes separately.

If the requested script is itself responsible for synchronising tool folders, it MUST explain whether it is synchronising the version currently running or a newly generated version. It MUST NOT replace the running executable while it is in use if the platform or script behaviour makes that unsafe; use a staged replacement and restart where necessary.

## 10. Target-folder selection for project operations

When a tool operates on project directories, it MUST provide a menu to select among the requested or discovered target folders.

The script MUST:

- use only the directories in the requested scope or a clearly displayed discovery root;
- show each candidate's full path;
- distinguish repositories from ordinary folders;
- check that the selected path is the intended target;
- reuse the exact existing folder instead of creating a near-duplicate;
- ask before creating a missing target folder;
- never recurse into unrelated large repositories or archives merely because they are nearby;
- provide a preview of affected files before mutation.

Where a specific project folder is supplied in the prompt, that folder is the default target. The menu may allow the owner to change it.

## 11. Output, logs and evidence

Keep executable tools separate from the data they process.

- Tool source belongs in `Z:\tools\` and the corresponding repository `tools/` path.
- Reports, exports, backups and task outputs belong in the task's specified output directory.
- Temporary files belong in a clearly identified temporary directory and SHOULD be cleaned only when their ownership and safety are clear.

For material operations, retain a timestamped report containing:

- tool name and version;
- execution date/time and PowerShell version;
- selected menu item and target path;
- source and destination paths;
- actions attempted and completed;
- commands and exit codes for significant external operations;
- per-item outcomes and error diagnostics;
- local and repository file hashes where mirroring is involved;
- Git branch, commit SHA and push/read-back result;
- backup and report paths;
- final status for each requested operation.

Never log secrets, passwords, access tokens or private keys.

## 12. Error handling and truthful status

Use status labels accurately:

- `PASS` — the named operation was executed and its acceptance checks passed.
- `FAIL` — the operation was executed and failed.
- `PARTIAL` — some work completed but the full requested operation did not.
- `BLOCKED` — a prerequisite, permission, conflict or safety rule prevented execution.
- `NOT_TESTED` — no test was performed.
- `NOT_PROVED` — available evidence does not establish the claim.
- `UNKNOWN` — state could not be determined.
- `NOT_AVAILABLE` — a required resource or capability was unavailable.
- `CONFLICT` — local and repository changes disagree and require resolution.

A zero exit code alone is not proof of success. A successful local save is not proof of Git publication. A successful push is not proof that the local and remote copies are identical. Read-back, hashes and task-specific acceptance checks are required.

When an operation fails, retain the exact diagnostics and do not report it as complete.

## 13. Standard response to the owner

When providing a laptop PowerShell script, the response MUST contain:

1. One complete copy/paste/run-ready PowerShell launcher.
2. The exact path where the script will be saved under `Z:\tools\`.
3. The exact matching path under the repository `tools/\`.
4. The numbered menu options and default safe behaviour.
5. The target folders or a menu to select them.
6. Any required permissions, dependencies or PowerShell version.
7. The expected report/backup locations.
8. A concise account of whether saving, Git commit, push, read-back and execution were actually completed.

Do not give multiple fragments that the owner must assemble. Do not say a script was saved or pushed unless the operation actually happened and the result was verified.

## 14. Change control and precedence

These are standing owner workflow instructions for future laptop PowerShell script requests.

A task-specific explicit instruction may refine the procedure. It does not authorise unrelated destructive actions or bypass safety checks.

This document is not a ratified Axi0mPr1me product requirement and must remain separate from the normative Version 2 specification. Changes to this procedure must be version-controlled and reflected in the folder README and consolidated documentation.


## 15. Mandatory two-way synchronisation after every executable run

This section is a standing requirement for every owner-managed executable entry point and automation runner used to perform work in the managed operating structure. It applies regardless of operating system, file extension, programming language, project folder, packaging format or whether the executable was created by the owner, generated by another tool or built from source.

### 15.1 Non-optional execution-completion rule

Every executable entry point MUST explicitly invoke the approved shared two-way synchronisation controller when its operation finishes.

The invocation MUST be part of the script's own source and control flow. It is not sufficient to rely on the owner remembering to sync, a separate manual instruction, a scheduled background job, a Git hook, or an undocumented side effect.

The requirement applies after:

- successful execution;
- handled execution failure;
- partial completion;
- cancellation or interruption when the script still has an opportunity to run its cleanup/finalisation path;
- a dry-run or read-only run (the controller may perform a no-change reconciliation and report that no repository changes were required).

The synchronisation call MUST occur after the script has finished creating, changing, deleting or generating its intended outputs, reports and logs. It is normally placed in a finally/finalisation path so that an ordinary exception does not bypass it.

The operation and synchronisation outcomes MUST be reported separately. A task failure MUST NOT be hidden by a successful sync. A sync failure MUST NOT be hidden by a successful task. The final status is PASS only when the task's acceptance checks pass and required synchronisation is verified; otherwise report FAIL, PARTIAL, BLOCKED or CONFLICT as appropriate.

### 15.2 Shared controller; explicit call in every executable

Use one centrally maintained synchronisation controller and one authoritative repository-mapping configuration. Do not embed a different hand-written Git implementation in every project script.

Every managed executable entry point or automation runner MUST contain an explicit call, hook or finalisation step that invokes that controller:

- PowerShell, Python, Bash/POSIX shell, Zsh, Fish, Windows batch/CMD and other interpreted or command-script runtimes MUST invoke the controller through their documented process/API interface and check its returned exit code/result.
- Compiled applications MUST implement the controller call in their source-level top-level completion/shutdown path and rebuild the executable. If the compiled executable cannot be modified, it MUST only be run through a managed launcher that waits for it to finish, records its exit result and invokes the controller in its own finalisation path.
- Build, package, installer, macro, scheduled-task, service and CI/CD orchestration definitions MUST include a finalisation step that invokes the controller after the managed work, including on handled failure. The finalisation must use the platform's reliable always/finally mechanism.
- All runtimes MUST pass enough context to identify the originating executable, operation, affected paths and intended repository scope. No runtime may implement a separate, inconsistent Git sync algorithm.
- Repository selection MUST come from the approved mapping configuration. An executable MUST NOT guess a repository from a partial folder name or silently create a new repository.
- Until a local path has an approved repository mapping, the controller MUST report BLOCKED for publication of that path. It may still record the local operation and its unsynchronised status.

The actual controller path and repository map are deployment configuration. They MUST be discovered or configured explicitly and verified before use; no script may assume that an unverified path or repository is correct.

A helper module that is only imported by another program is not a separate executable entry point. Every file or configuration that can be launched directly, starts a process, installs/runs code, or orchestrates a managed execution is an executable entry point or automation runner and MUST perform its own completion call. A parent process may therefore cause more than one idempotent sync invocation when it launches child executables; the controller MUST make repeated no-change invocations safe.

### 15.3 Required control-flow pattern

PowerShell executables MUST place the sync call in a finally-equivalent finalisation path. They MUST capture the operation's result, invoke the controller, capture its result, and return a non-success status if the operation or sync failed.

Python executables MUST use try/finally or an equivalent top-level execution wrapper to invoke the controller after the operation. They MUST capture and report the controller result without accidentally suppressing the original exception or replacing the original task failure with a misleading success.

Illustrative PowerShell structure:

~~~powershell
$operationStatus = 'PASS'
try {
    Invoke-MainOperation
}
catch {
    $operationStatus = 'FAIL'
    # Retain and report the original exception and diagnostics.
}
finally {
    # Explicitly invoke the approved shared sync controller here.
    # Check its exit code/result and report SYNC_PASS, SYNC_PARTIAL,
    # SYNC_BLOCKED or SYNC_CONFLICT. Do not silently ignore failure.
}
# Exit non-zero unless both the operation and required sync passed.
~~~

Illustrative Python structure:

~~~python
operation_error = None
sync_result = None
try:
    main()
except Exception as exc:
    operation_error = exc
    raise
finally:
    try:
        # Explicitly invoke the same approved controller using subprocess.
        # Check and record its return code and diagnostic output.
        sync_result = run_shared_sync_controller()
    except Exception as sync_error:
        record_sync_failure(sync_error)
        # Preserve any original operation exception; never report sync success.
~~~

These are control-flow examples, not drop-in implementations of the controller. Actual scripts MUST use the verified controller interface and preserve the original process exit status while also making a sync failure visible. In particular, an implementation MUST NOT use a bare finally block that can mask an earlier exception with an unrelated sync exception.

### 15.4 What the controller must do

For every repository affected by the operation, the shared controller MUST:

1. Identify the repository using the authoritative path-to-repository map.
2. Verify the repository root, origin, branch and working-tree identity.
3. Fetch the current remote branch before deciding what to publish or retrieve.
4. Inspect tracked changes, deletions, untracked files and remote commits within the approved repository scope.
5. Apply the repository's explicit include/exclude policy; do not silently omit a file merely because it is inconvenient or large.
6. Preserve all non-conflicting local and remote work. Reconcile remote-only changes into the local worktree and prepare local-only authorised changes for publication.
7. Resolve non-overlapping changes using normal Git operations where safe.
8. Stop on divergent/conflicting changes without overwriting either version. Report CONFLICT, preserve both sides and provide the paths and relevant commit/hash information.
9. Stage and commit only intended, authorised repository content. Never stage secrets, credentials, private keys or excluded transient/system data.
10. Push using a normal non-force push. Never use force-push, reset --hard or git clean as a routine synchronisation shortcut.
11. Fetch/read back the remote result and verify the relevant commit and file state.
12. Write a durable run report or journal recording the operation, repositories, paths, commit identifiers, excluded paths, errors and final sync result.

The controller MUST be idempotent: running it repeatedly with no new changes MUST not create pointless commits or alter file contents. It MUST include a re-entry guard so that invoking the controller does not recursively invoke itself. The controller's own source changes are synchronised by its controlled publication routine, not by recursively launching another copy of itself.

### 15.5 Inclusion, exclusions and files Git cannot represent

The goal is complete synchronisation of intended project content, recursively through all subfolders. Git's normal behaviour and explicit repository policy still apply:

- Git tracks files, not empty directories. A meaningful empty directory MUST contain an explicit placeholder such as .gitkeep or a documented equivalent.
- Every .gitignore rule and other exclusion MUST be deliberate, reviewed and scoped. Do not use broad patterns that accidentally hide real source, specifications, evidence or project data.
- Python bytecode (*.pyc, __pycache__), package/download caches, temporary working files and volatile operating-system indexes (including Windows Search database and crawl-log files) SHOULD normally be excluded from source repositories.
- Excluded data MUST be identified in the repository's exclusion policy or inventory. Exclusion from Git is not proof that the data has been backed up; important excluded data requires a separately specified backup/archive path.
- Do not blanket-exclude all logs, archives, ZIP files, JSON files or files named temp. Some may be deliberate evidence, source inputs or release artefacts and must be assessed by purpose and location.
- Large or binary project artefacts MUST receive an explicit storage decision (ordinary Git, Git LFS, a separately verified archive or an approved external store). Do not silently omit them or commit volatile caches.
- The controller MUST report excluded or untracked items that may represent user work. It MUST NOT silently claim that the complete drive has been synchronised when exclusions or unmapped paths remain.

### 15.6 Failures, interruptions and recovery

A script MUST attempt its final sync after an ordinary task error and after a handled cancellation. If the sync controller is unavailable, authentication fails, the network is unavailable, a repository is unmapped, GitHub rejects a push, a repository is divergent or a conflict exists, the script MUST report the exact condition and leave the work intact.

The script MUST NOT report full completion while required changes remain unsynchronised. Record a pending-sync marker or durable local journal entry so that the next controller run can discover and retry the outstanding work.

No software can guarantee execution of a finally block after power loss, process termination, operating-system failure, forced shutdown or physical disconnection. Therefore, the controller MUST also perform startup/recovery reconciliation when invoked again and MUST inspect any pending-sync journal before declaring the repository current.

A failure to sync MUST NOT cause the script to delete, reset, discard or overwrite the work it just produced. Preserve local outputs and diagnostics until synchronisation is verified or the owner resolves the blocker.

### 15.7 Generated scripts and quality gates

Any tool that generates, compiles, packages or templates an executable, launcher, installer, macro, workflow or automation definition MUST include the explicit shared-controller invocation and the required failure/finalisation handling in every generated executable entry point or orchestration runner.

Before a generated executable is accepted as complete, its creator MUST:

- inspect the generated source and confirm the sync call is present in the actual final file;
- verify that the controller path/interface and repository-map configuration are valid for the target machine;
- perform syntax/static validation appropriate to the language;
- run a controlled test proving that the controller is invoked on success and on a handled failure;
- verify that the task's status and sync status are both reported accurately.

A search showing that a call string exists is not, by itself, proof that the call executes on every relevant path. Runtime evidence is required for a PASS claim.

### 15.8 Completion definition

For an executable operation, report these as separate facts:

- OPERATION_STATUS: result of the requested work and its acceptance checks;
- SYNC_STATUS: result of the required two-way reconciliation and remote verification;
- PENDING_SYNC: whether any local or remote change remains unresolved or unpublished;
- REPOSITORIES: every repository affected, including any unmapped or blocked path;
- EXCLUSIONS: files or folders deliberately excluded and the policy reason.

The operation is fully complete only when the task itself passes, all required affected repositories have been reconciled, the relevant remote state has been read back and verified, and no unresolved pending sync remains. Otherwise the overall result MUST be PARTIAL, BLOCKED, FAIL or CONFLICT, never PASS.



## 16. Executable and automation artefact coverage

The word "executable" in this procedure is functional, not extension-only. It includes any file, binary, package, project manifest or configuration that can directly start code, trigger an action, install or update software, schedule execution, or orchestrate a chain of other executable steps.

The following classes are explicitly covered. The list is illustrative, not exhaustive:

| Class | Examples | Required synchronisation integration |
|---|---|---|
| PowerShell | .ps1, executable PowerShell entry points | Explicit shared-controller call in finalisation |
| Windows command scripts | .bat, .cmd | Explicit controller call after commands; preserve prior exit status |
| Unix/Linux/macOS shells | .sh, .bash, .zsh, .ksh, .fish, .command, extensionless shebang scripts | Explicit controller call in trap/finalisation path |
| Python and other interpreted languages | .py, .pyw, .pyz, Ruby, Perl, PHP CLI, Lua, R scripts, Node.js/Deno/Bun scripts | Explicit controller call in the top-level completion path |
| Windows Script Host and automation | .vbs, .vbe, .js, .jse, .wsf, .wsh, HTA and similar runnable host files | Explicit finalisation call or managed wrapper |
| Compiled/native applications | .exe, .com, native Linux/macOS binaries, Go/Rust/C/C++ applications | Controller call compiled into the application, or mandatory managed wrapper |
| Managed runtimes and archives | Java .jar/main classes, .NET executable .dll/.exe, WebAssembly modules when run as programs | Top-level runtime finalisation hook or managed wrapper |
| Installers and packages | .msi, .msix, setup/install/uninstall executables, self-extracting archives, application bundles | Installer/launcher completion action or managed wrapper; record install result |
| Build and package machinery | Makefile, CMake scripts, Gradle/Maven files, package.json lifecycle scripts, pyproject.toml build/entry-point configuration, setup scripts, task-runner files | Final task after build/package/install, including failure paths |
| Workflow and orchestration | GitHub Actions, GitLab CI, Azure Pipelines, Jenkinsfiles, other CI/CD workflow definitions | Final always-run step that invokes controller and records sync result |
| Scheduled/background execution | cron entries, Windows Task Scheduler definitions, systemd/service definitions, daemon launchers and job files | Sync at each job completion and controlled service shutdown; startup recovery for interrupted runs |
| Office and application macros | VBA projects, macro-enabled Office files, add-ins, application automation macros | Macro/job completion hook or managed host wrapper |
| Database and infrastructure execution | SQL migration/procedure runners, deployment scripts, infrastructure-as-code provisioners and configuration-management playbooks | Runner/orchestrator performs final sync and records the execution result |

### 16.1 Executable entry point versus passive dependency

The sync call belongs at the boundary that owns the execution lifecycle.

- A directly runnable script or executable MUST call the controller.
- A parent script that launches child processes MUST wait for the managed child processes to finish, collect their exit results, and call the controller in its own finalisation path.
- A child executable launched as its own process MUST also call the controller. Repeated no-change calls MUST be safe and idempotent.
- A passive library/module that is only imported or linked and does not own a separate process lifecycle does not need to launch a second synchronisation operation for every function call. The actual top-level executable that hosts it MUST perform the completion call.
- A module that runs actions during import/load, exposes a directly runnable CLI, or starts background work has executable behaviour and MUST be covered by the corresponding top-level lifecycle or a managed wrapper.
- A workflow, manifest or project file that triggers execution is covered even if its syntax is declarative rather than a conventional programming language.

### 16.2 Compiled executables and immutable third-party programs

A compiled .exe cannot be made compliant by appending PowerShell, Python or shell text to the binary. The requirement MUST be implemented correctly:

1. When source code is available, integrate the controller invocation into the program's normal top-level finalisation/shutdown path, rebuild the executable, and test success and failure paths.
2. When source code is not available or the binary cannot safely be changed, create a managed launcher that invokes the binary, waits for process completion, records its exit code and diagnostics, then invokes the shared controller in its own finalisation path.
3. The launcher MUST preserve the target program's exit status and separately report the sync status.
4. A managed third-party executable MUST not be launched directly around the wrapper. If direct execution cannot be prevented or reliably observed, mark that execution path as NOT_INTEGRATED or BLOCKED until a compliant wrapper/host is in place.

The same rule applies to installers, self-extracting archives and other opaque executable packages.

### 16.3 Chain-reaction and nested process handling

When one executable launches another, the following lifecycle applies:

1. The parent performs a pre-execution sync/reconciliation check before it starts work, so it does not knowingly execute against stale or conflicted repository state.
2. Each directly launched managed child performs its own final sync when its process ends.
3. The parent waits for children it owns, records their exit statuses and output locations, and performs its own final sync after all child work and parent-generated reports are complete.
4. The shared controller MUST be safe when called repeatedly and MUST avoid recursive self-invocation.
5. If a child is detached, daemonised or scheduled for later execution, that child/job's own managed entry point is responsible for its later completion sync.

The controller MUST not report full completion while any child process started by the operation is still running or while its outputs are still being written.

### 16.4 Long-running services, scheduled jobs and macros

For a scheduled job, synchronise after every completed run, including handled failure. For a long-running service or daemon, synchronise at the completion of each discrete managed job where practical and at controlled shutdown; do not launch a Git sync for every internal event or callback. On next startup, reconcile any pending-sync journal left by an unclean shutdown.

Macros and automation embedded in documents or applications MUST invoke the controller after the macro/job finishes, or be run through a managed host wrapper that can reliably detect completion.

### 16.5 Workflow and CI/CD finalisers

CI/CD and deployment workflow definitions MUST include a final sync step using the platform's documented always-run/finalisation mechanism, so that a prior task failure does not silently skip reporting or synchronisation. The step MUST check out or otherwise identify the correct repository and branch, use authorised credentials without exposing secrets, and preserve the workflow's original success/failure result separately from the sync result.

If the execution environment has no safe repository credentials, no network access, or no approved repository mapping, it MUST report BLOCKED/PENDING_SYNC rather than claim that the remote has been synchronised. A CI workflow MUST NOT use broad write permissions or force-push merely to make the final step succeed.

### 16.6 Pre-execution and post-execution reconciliation

A managed operation MUST perform a pre-execution reconciliation check before consequential work and a post-execution reconciliation after outputs and logs are complete.

- Pre-execution: fetch remote changes, reconcile safe non-conflicting changes, verify repository identity and branch, and stop before running if an unresolved conflict or unsafe state exists.
- Post-execution: reconcile local outputs and remote changes, publish authorised changes using normal Git operations, read back/verify the remote result, and record the final status.
- If the pre-execution controller cannot establish a safe starting state, the executable MUST NOT proceed with a consequential mutation unless the owner has explicitly authorised a documented offline mode.
- Offline mode MUST retain a pending-sync record and MUST NOT be reported as fully synchronised.

### 16.7 Coverage and compliance gate

Before an executable or automation artefact is accepted, classify it as one of:

- MANAGED_ENTRY_POINT — directly runs and must contain the controller call;
- MANAGED_ORCHESTRATOR — starts or coordinates other work and must contain a finaliser;
- MANAGED_COMPILED_PROGRAM — embeds the sync hook in source and build output;
- MANAGED_WRAPPER_REQUIRED — opaque/third-party executable controlled by a wrapper;
- PASSIVE_LIBRARY — no independent process lifecycle; covered by its host entry point;
- NOT_INTEGRATED — executable work exists without a verified sync call or wrapper;
- BLOCKED — integration cannot proceed because required controller, mapping, permissions or credentials are unavailable.

No owner-managed executable or automation artefact may be described as fully integrated merely because a sync-related string appears in its source or configuration. The actual finalisation path, return-code handling, conflict behaviour and runtime invocation MUST be inspected and tested. Until the shared controller has been implemented and tested in the target environment, this document defines the required design; it does not prove that existing programs already comply.



## 17. Mandatory AI/agent discovery and operating instruction

Every AI assistant, coding agent, automation agent or human operator performing managed work in the Axi0mPr1me repository MUST locate and read the current canonical procedure before creating, generating, editing, compiling, packaging, installing, launching or executing an owner-managed executable or automation artefact.

The canonical repository location is:

- Repository: RalphCraythorne/Axi0mPr1me
- Branch: main
- Folder: file_git_execution_procedures/
- Canonical document: FILE_GIT_EXECUTION_PROCEDURES.md
- Full repository path: file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md

The agent MUST:

1. Fetch and read the current document from the repository's main branch, rather than relying only on a previous chat summary, remembered instructions, cached copy or partial excerpt.
2. Apply the current procedure to all executable and automation artefacts within the requested task scope, including generated child scripts and chain-reaction processes.
3. Confirm that the shared controller and authoritative repository mapping are actually available and verified before claiming that automatic synchronisation is operational.
4. Include the required pre-execution reconciliation and post-execution synchronisation call/hook in every managed executable entry point or orchestrator it creates or changes.
5. Preserve the task's original result and the separate synchronisation result; never hide one with the other.
6. If the canonical document cannot be fetched/read, the controller is unavailable, a path is unmapped or a permission/credential is missing, stop the affected managed execution or explicitly request an authorised offline exception. Record BLOCKED/PENDING_SYNC; do not silently proceed and claim compliance.
7. Report which revision/document SHA was read, what files were changed, which executable entry points received sync integration, and whether the sync controller's invocation was actually tested.

The owner may give an instruction such as "Read the File Git Execution Procedures in Axi0mPr1me before doing this work." That instruction identifies this canonical path. It does not replace the requirement for the agent to retrieve and follow the current document from GitHub.

This section is an operating instruction for AI agents and human operators. It is not a claim that all existing repository code has already been updated or that the shared synchronisation controller has already been implemented.


---

**End of procedure.**


## 12.3 Repository Tools folder index

**Source file:** `tools/README.md`

# Axi0mPr1me Tools

This is the repository-side root for managed local Windows PowerShell tools.

## Mirrored location

| Side | Root |
|---|---|
| Local Windows tools | `Z:\tools\` |
| Repository tools | `tools/\` |

Managed tool files preserve the same relative paths and identical bytes on both sides. Two-way reconciliation uses a last-common hash manifest. Divergent changes are preserved and reported as conflicts; they are never silently overwritten.

## Tool conventions

- Use atomic, unambiguous filenames, normally `VERB_OBJECT[_SCOPE].ps1`.
- Each tool has one coherent responsibility.
- Interactive numbered menus are the default.
- Windows PowerShell 5.1 is the default runtime.
- Tools intended for general reuse belong here and in the matching local `Z:\tools\` path.
- Commit and push authorised tool changes directly to `main`, using a normal non-force push.
- Never commit secrets or private keys.

See [File Git Execution Procedures](../file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md) for the complete creation, execution, mirroring and Git publication procedure.

This folder README makes the directory version-controllable; it is not an executable tool.


