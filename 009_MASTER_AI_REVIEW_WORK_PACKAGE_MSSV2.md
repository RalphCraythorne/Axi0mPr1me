# MASTER AI REVIEW WORK PACKAGE MSSV2

**Item:** 009  
**Status:** ACTIVE — COMPLETE AI REVIEW WORK PACKAGE  
**Purpose:** One self-contained assignment for AI review of repository governance, Item 014 operations and the complete Item 005 master system specification (MSSV2).  
**Canonical authorities:** Item 001 (naming), Item 005 (system specification), Item 014 (execution/Git).  
**Snapshot:** Embedded canonical source copies are reproduced below. The canonical files remain Items 005 and 014.

---

# PART A — REPOSITORY GOVERNANCE AND OPERATIONAL REVIEW

Act as a senior systems architect, repository-governance reviewer, automation engineer and security reviewer. First read Item 000, then Item 001, then Item 014. Inspect the actual repository tree. Challenge the rules and identify defects, contradictions, missing requirements and unsafe operations. Do not silently change an authority. Propose exact replacement text and identify owner decisions.

## A1. Questions about numbering, names and folders

1. Is 000 correctly reserved for the Y-file while the ordinary sequence begins at 001?
2. Is Item 001 the only numbering register?
3. Are all files and folders numbered consistently at every depth?
4. Are retired numbers permanently reserved?
5. Do names accurately describe each document's purpose?
6. Are the tools and historical-reference folders justified?
7. Does the repository sort in the intended numerical order?
8. Are links, paths, references and register entries accurate?
9. Does Item 000 distinguish documented facts from unknown historical reasons?
10. What exact structural changes are necessary without changing permanent identities?

## A2. Questions about Item 014 and local script execution

1. Can a developer create, name, document, run, test, maintain and retire a script using Item 014 alone?
2. Are headers, body order, comments, commentary, explanations and footers fully defined?
3. Are local execution, manifests, logs, errors, recovery and evidence complete?
4. Does a script generator pass the complete rules to its children and later descendants?
5. Are permanent child identities allocated and registered safely?
6. Is PowerShell 5.1 the consistent default?
7. Does every managed executable call the same controller before and after work?
8. Does the controller truly sync in both directions?
9. Does it protect local and remote changes during divergence and conflicts?
10. Are credentials, secrets, private files and broad staging controlled?
11. Are concurrency, offline use, interruption, retries and recovery covered?
12. Are tests sufficient to prove the controller's behaviour?

## A3. Required Part A output

Give an executive verdict; exact repository snapshot; naming/path defect table; Item 014 defect table; prioritised corrections; replacement wording; Item 025 test plan; owner decisions; and explicit inspection/test limitations.

---



### Mandatory filename-conformance review

Review every managed filename against Item 001. The required version-specific structure is `NNN_MEANINGFUL_DOCUMENT_PURPOSE_MSSVn.extension`; the version token is unbroken (`MSSV1`, `MSSV2`) and appears after the meaningful purpose immediately before the extension. Non-version-specific files use `NNN_MEANINGFUL_DOCUMENT_PURPOSE.extension`. Container folders are unnumbered. Check every registered path, heading/canonical-path field, internal link, manifest reference, generated filename and embedded snapshot. Report any exception, stale path, missing purpose, misplaced token, duplicate identity or non-conforming name as a finding. Item 001 controls; Item 014 must enforce it in all execution and generation workflows.
# PART B — MASTER SYSTEM SPECIFICATION REVIEW

Review the full Item 005 specification embedded below as the owner-ratified operative system authority. Ratification is not proof of implementation or qualification.

Review internal consistency, completeness, schemas, algorithms, state machines, engine identities, domain/family coverage, modes, gates, ARC/ORC, evidence provenance, claim binding, reviewer authority, causality, temporal reasoning, uncertainty, security, concurrency, persistence, versioning, testing, qualification, deployment, observability and recovery.

Answer these questions:

1. Is every normative requirement testable with an objective oracle?
2. Are terms, records, types, constraints and validation rules complete?
3. Are engine identities and orchestration boundaries unambiguous?
4. Are mode transitions and promotion gates explicit and safe?
5. Can evidence support only the claim and scope it actually establishes?
6. Are missing, conflicting, stale and inadmissible sources handled safely?
7. Is co-occurrence kept separate from causality?
8. Are uncertainty and insufficient evidence represented honestly?
9. Are failure, partial and rollback states defined?
10. Can independent teams implement interoperable systems from the specification?
11. Can independent reviewers reproduce the tests?
12. Are security assumptions explicit and realistic?
13. Which requirements are contradictory, impossible, underspecified or unnecessarily complex?
14. What minimum corrections are needed before implementation and qualification?
15. Which owner decisions must remain unchanged?
16. Does the specification separate architectural intent, implementation and qualification evidence?

Required output: technical verdict, traceability matrix, prioritised findings with exact sections, missing schemas/algorithms/state transitions, security analysis, test plan, proposed corrections, migration impact, owner decisions and separate conclusions for specification quality, implementation readiness and qualification readiness.

---

# PART C — COMPLETE EMBEDDED ITEM 005 MASTER SYSTEM SPECIFICATION

The following is the complete canonical Item 005 source, embedded verbatim as a review snapshot. Canonical authority remains `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md`. Refresh this section whenever Item 005 changes.

**Source blob SHA:** `015c1c61462ad20d5db241fcb09e9abe849c0b71`

# Axi0mPr1me — Master System Specification V2

**Repository item:** 005  
**Short reference:** `MSSV2`  
**Status:** OWNER-RATIFIED — OPERATIVE SYSTEM AUTHORITY — IMPLEMENTATION NOT QUALIFIED


**Specification version:** 2.0.0  
**Status:** OWNER-RATIFIED VERSION 2.0.0 — ENGINEERING RESOLUTIONS INCORPORATED; IMPLEMENTATION NOT QUALIFIED  
**Scope:** Complete Axi0mPr1me system: specification, runtime, records and storage, SPINES, SKILLS, ORCS, domains, ARC ORC, controlled artefacts, evidence, security, interfaces, observability, testing, qualification, deployment, backup, recovery and migration.  
**Architecture:** 10 record fields · 6 SPINES · 29 SKILLS · 4 ORCS · 39 canonical engines · 39 execution positions · 128 domains · 15 families · 2 modes · 7 promotion gates · 1 ARC ORC controller.  
**Source basis:** the owner-ratified v1.0.0 and v1.0.1 predecessor specifications; the Axi0mPr1me Library source set; the uploaded field-to-engine matrix; and recorded owner decisions in this rebuild. Version 2.0.0 was separately ratified by explicit owner direction on 2026-12-21 and is the operative system authority for current Axi0mPr1me work. It supersedes Version 1.0.1 as the governing specification for new development. Version 1.0.1 remains unchanged as historical predecessor evidence. Superseded drafts are retained only as historical evidence, not parallel authorities.  
**Implementation status:** NOT ASSESSED. This is the build specification, not proof that software has been implemented, tested or released.

---

**Document number:** 03 in the Version 2 document sequence  
**Document ID:** AXI0MPR1ME-MASTER-SPECIFICATION-V2  
**Effective date:** 2026-12-21 — owner ratification direction.  
**Canonical repository file:** `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md`

## Document control and interpretation

### Owner ratification record — Version 2.0.0

| Item | Recorded disposition |
|---|---|
| Document | Axi0mPr1me Master System Specification |
| Version | 2.0.0 |
| Approval authority | Axi0mPr1me repository owner |
| Ratification/effective date | 2026-12-21 |
| Approval evidence | Explicit owner direction in the ChatGPT conversation to treat Item 005, MSSV2, as the operative ratified authority for current Axi0mPr1me work. |
| Ratification scope | Version 2.0.0 is the governing system specification for current development and supersedes Version 1.0.1 as the current architecture/requirements authority. |
| Implementation authority | Development may proceed against this specification, subject to its normative requirements and phase gates. |
| Production/release authority | Not granted by this ratification. Runtime qualification, controlled artefacts, independent evidence and release gates remain mandatory. |
| Cryptographic approval receipt | NOT_AVAILABLE. This records the owner's written direction; it does not claim a detached digital signature or cryptographically signed approval receipt. |

This ratification establishes the authority of the specification. It does not establish that the software, controlled artefacts, tests, production environment or release have been implemented or qualified.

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

The preceding ratification record applies only to Version 1.0.1 and is retained as historical predecessor approval evidence. Version 2.0.0 has its own separate owner ratification recorded above and is now the operative system authority. Earlier working drafts and review reports remain historical evidence. The original source files are preserved in the repository archive and in the Library where available.

### Revision lineage

| Version | Status and relationship |
|---|---|
| `1.0.0` | Initial owner-ratified build baseline, published on 2026-12-20. Its exact published bytes are preserved at `HISTORICAL_REFERENCE/019_MASTER_SYSTEM_SPECIFICATION_PREDECESSOR_MSSV1.md`. |
| `1.0.1` | Owner-ratified predecessor baseline. It preserves the v1.0.0 architecture and adds explicit validation, audit-namespace, aggregation, schema-freeze and build-runner requirements. It is superseded as the current governing specification by owner-ratified Version 2.0.0. |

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

**Historical Version 1.0.1 build-start decision (predecessor text):** This instruction records the approval scope of Version 1.0.1 only. Current Version 2.0.0 development authority derives from the separate owner ratification recorded in this document. Qualification and release gates remain mandatory.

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

**Historical Version 1.0.1 build status:** OWNER-AUTHORISED TO START under the predecessor ratification only. Phases 1 and 2 were authorised against the v1.0.1 maintenance baseline. This historical approval is not the source of Version 2.0.0 implementation authority; that authority is recorded in the separate Version 2.0.0 ratification record. Production domain dispatch, trusted MODE 1 promotion, migration completion and release remained blocked by the real artefacts and operational inputs listed in §22 until they were populated, approved, signed and tested.

**Implementation status:** NOT ASSESSED. No software test or release claim is made by this specification.

## Appendix F — Source and evidence register

This register records the principal source material used to assemble this specification. Inclusion means the source was consulted for the stated purpose; it does not mean every claim within that source is independently verified or approved.

| Source | Use in this specification | Evidence boundary |
|---|---|---|
| RFC 2119, *Key words for use in RFCs to Indicate Requirement Levels* (March 1997) | Defines the normative meanings of MUST, MUST NOT, SHOULD, SHOULD NOT and MAY used by this draft | IETF Best Current Practice; apply together with RFC 8174 for interpretation of all-capital usage. [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) |\n| RFC 8174, *Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words* (May 2017) | Clarifies that the RFC 2119 meanings apply when the key words appear in all capitals | IETF Best Current Practice. [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) |
| `10-PRIME-39_MASTER_SPECIFICATION.md`, `RalphCraythorne/10-PRIME-39`, main, commit `8b194457e9c9490051bfd49d0d757320cb4fafb17c4865d039c5b3825e2076e9` | Canonical ten-field, 39-engine, firing-order, domain, mode and promotion baseline | Source identity was previously fetched and its Git blob identity matched. It is not proof of Axi0mPr1me implementation. |
| `AXI0MPR1ME_MASTER_SPECIFICATION_v1_0_1_CORRECTED.md` in the Library | Earlier corrected technical material and issue reconciliation | An unratified source draft that used the v1.0.1 label before this repository-published maintenance revision. It is not this v1.0.1 document and has no independent normative authority. |
| `HISTORICAL_REFERENCE/18_OLD_MASTER_SYSTEM_SPECIFICATION_V0_1_0.md` in the Library | Prior owner-directed full build baseline from which v1.0.0 was completed | Superseded first by v1.0.0 and then by the ratified v1.0.1 predecessor; retained as historical source evidence. |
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
**Status:** OWNER-RATIFIED — ENGINEERING RESOLUTIONS INCORPORATED; IMPLEMENTATION NOT QUALIFIED  
**Predecessor:** Axi0mPr1me Master Specification v1.0.1  
**Repository item:** Item 005 (MSSV2). This document supersedes the prior Version 2.0.0 status.  
**Change rationale:** See Item 004 (`MSSV1_FINDINGS_PROMPTING_MSSV2`), *Axi0mPr1me Master Specification — Findings Prompting Version 2*.

## V2.0.0 authority and precedence

This file preserves the complete v1.0.1 master text as its inherited baseline and appends the following successor amendments. The inherited clauses remain applicable unless this delta explicitly clarifies or supersedes them. Where an inherited clause conflicts with a Version 2.0.0 amendment, the Version 2.0.0 clause takes precedence for the current specification. The predecessor remains unchanged and historically identifiable.

This document is owner-ratified and is the operative system authority for current development. Ratification does not itself approve missing controlled artefacts, qualify implementation, authorise production dispatch or grant release approval. Those remain subject to their respective evidence and qualification gates.

## V2.1 Normative terms

The single normative vocabulary for this complete successor specification is **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY**. These terms are interpreted in accordance with RFC 2119 and RFC 8174 when used in all capitals. `REQUIRED`, `SHALL` and `SHALL NOT` are not normative keywords here and MUST NOT be used to express a requirement or recommendation. This rule applies to inherited text and successor amendments alike; the v2 amendment does not introduce a second vocabulary. A deviation from a MUST requires an explicitly approved, versioned exception and cannot silently alter canonical architecture. The inherited Version 1.0.1 decision recorded in Appendix E is retained as historical lineage and is also the vocabulary adopted by this successor draft.

## V2.2 Frozen architecture

Unless a later owner-approved version explicitly changes them, Version 2.0.0 preserves:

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

A Version 2.0.0 implementation is not conformant merely because it parses this document or passes synthetic self-tests. Qualification requires exact source revision, environment, pinned artefacts, test commands, raw outputs, independent review and explicit status for each requirement.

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

This Version 2.0.0 specification does not claim that:
- the current 128-domain taxonomy is complete;
- the production 3,072-cell matrix exists or is approved;
- the classifier has been independently validated;
- every domain has a complete definition and boundary test suite;
- the runtime implements these amendments;
- any new domain or family has been approved;
- the system is production-qualified or released.

Those claims require separate evidence and approval. This section is part of the successor master and MUST remain visible until each limitation is closed by a controlled revision.



# PART D — COMPLETE EMBEDDED ITEM 014 EXECUTION AND GIT AUTHORITY

The following is the complete canonical Item 014 source, embedded verbatim as a review snapshot. Canonical authority remains `014_EXECUTION_AND_GIT_PROCEDURE.md`. Refresh this section whenever Item 014 changes.

**Source blob SHA:** `a0cfa0dc39b9495e891190df0c8f3b8142bad509`

# 014_EXECUTION_AND_GIT_PROCEDURE

**Item number:** 014  
**Short reference:** `OPS-GIT-EXEC`  
**Version:** 2.0.0  
**Status:** OWNER-DIRECTED NON-NEGOTIABLE OPERATING PROCEDURE  
**Effective owner direction:** 2026-12-21  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Canonical repository path:** `014_EXECUTION_AND_GIT_PROCEDURE.md`  
**Scope:** All managed files, folders, scripts, executables, generated artefacts, migration operations and Git synchronisation workflows.

## 0. Authority and precedence — NON-NEGOTIABLE

1. The owner has ratified Item 005, `MSSV2`, as the operative system authority for current Axi0mPr1me work. Item 003 is historical only and MUST NOT govern new development.
2. Item 003, Version 1.0.1, is retained for historical provenance only. It is not the governing architecture for new work under this owner direction.
3. Item 005 governs system architecture and requirements. Item 001 governs numbering, naming and permanent file identity. This Item 014 governs execution, file handling, provenance, migration and Git operations. The execution manifest records what actually happened; it does not create competing rules.
5. Where these documents conflict, stop and record the conflict. Apply this precedence: owner-approved direction for the specific issue; Item 005 for system requirements; Item 001 for numbering and naming; Item 014 for execution mechanics. Do not silently reconcile a material conflict by guessing.
6. Item 002, the duplicate document map, is retired. Item 001 now contains the sole register, navigation index and status record. No separate document map or competing register may be recreated.
7. All requirements labelled NON-NEGOTIABLE in this document are mandatory. No agent, script, operator or workflow may waive them without explicit owner authorisation recorded in the execution record.

## 1. One shared execution and synchronisation controller

Every managed executable MUST invoke the same shared Git synchronisation controller:

- before managed work begins; and
- after managed work finishes, including handled failure and partial completion.

This applies to PowerShell, Python, Bash, shell, batch, CMD, JavaScript, compiled applications, EXE launchers, installers, build scripts, macros, scheduled tasks, services and CI/CD workflows.

When one executable starts another, the controlling execution chain MUST ensure that the child run is covered. Generated executable files MUST include the same integration. Passive libraries use the controller through the executable that runs them.

Do not duplicate divergent Git synchronisation implementations across scripts. A controller not yet implemented or qualified MUST be reported as BLOCKED/PENDING_IMPLEMENTATION. A script MUST NOT claim automatic synchronisation merely because it contains a placeholder call.

## 2. Controller responsibilities

The shared controller MUST:

1. Read the explanatory Item 000 Y-file where history/rationale matters, then read the authoritative Item 001 numbering register and repository mapping.
2. Verify repository identity, branch, configured remote, credentials availability and working-tree state without exposing secret values.
3. Fetch remote changes and compare local and remote states.
4. Recursively inspect all mapped paths within the declared scope.
5. Detect additions, edits, renames, deletions, case-only collisions, path collisions and untracked files.
6. Preserve divergent local and remote changes and report CONFLICT; never silently choose one.
7. Commit only explicitly authorised changes and use a normal non-force push.
8. Read back remote state and verify the resulting commit and file contents.
9. Record changed files, commits, repositories, branch names, commit IDs and pending work in a durable execution manifest.
10. Recover safely after interruption and prevent concurrent controllers from racing.
11. Report each repository independently and the overall result without concealing partial failure.

A successful process exit code alone is not proof of successful synchronisation. Completion requires read-back verification against the intended remote state.

## 3. Mandatory file identity and location record

Every managed file MUST have an unambiguous identity and location record. For each file created, copied, moved, renamed, modified, deleted or inspected as part of a managed operation, record where applicable:

- stable file-record ID and exact filename;
- extension, byte size and relevant timestamps;
- original absolute local path;
- final absolute local path;
- intended local destination, if not yet created;
- GitHub owner/repository and canonical repository URL;
- exact repository-relative path;
- branch/ref inspected or targeted;
- commit SHA and blob SHA when available;
- Git tracking/publication state;
- operation performed and execution timestamp;
- source and destination SHA-256 values when content comparison applies;
- verification method and result;
- errors, omissions, conflicts and recovery reference.

Local and Git locations are separate facts and MUST never be conflated.

Use explicit states, including:
- `NOT_IN_GIT`: deliberately local-only or not intended for Git;
- `NOT_TRACKED`: local file is not tracked by the inspected repository;
- `UNCOMMITTED`: tracked or staged local change is not committed;
- `COMMITTED_NOT_PUSHED`: commit exists locally but is not verified on the remote;
- `PUSHED_NOT_READBACK_VERIFIED`: push reported success but remote content has not been read back;
- `COMMITTED_AND_REMOTE_VERIFIED`: commit and remote file state were read back and matched;
- `NOT_AVAILABLE`, `UNKNOWN`, `CONFLICT` or `BLOCKED` where applicable.

An intended repository path MUST be labelled INTENDED, not presented as an actual committed location. Never invent a Git path, branch, commit or local path.

## 4. Execution manifest — NON-NEGOTIABLE

Every non-trivial managed run MUST create a durable execution manifest before mutation begins and update it throughout the run. The manifest is the authoritative record of that execution, not a second numbering or naming authority.

The manifest MUST include:

1. Manifest schema/version and unique execution ID.
2. Script/tool identity, version, exact executing path and SHA-256.
3. Operator/initiating authority, host identity, user context, runtime and runtime version.
4. Start/end timestamps with time zone and elapsed duration.
5. Declared scope, exact source roots, destinations and exclusions.
6. Repository identity, branch, starting commit and remote identity.
7. Pre-run inventory and pre-existing state.
8. Planned actions and approval decision before mutation.
9. Per-file original/final local paths and Git locations/status.
10. Per-operation result, timestamps, source/destination sizes and hashes where relevant.
11. Collision decisions, skipped items, errors and incomplete scans.
12. Verification results, final inventory and remaining differences.
13. Rollback/recovery instructions and references to preserved originals.
14. Final outcome and unresolved work.

The manifest MUST distinguish observed facts, intended actions, completed actions and unverified claims. A manifest is not proof that its recorded claims are true unless the underlying checks and evidence are retained.

Manifest identity and numbering MUST be allocated under Item 001. Do not reuse an existing number or create a second numbering register. If the proposed number is already occupied, stop and resolve the register before assigning it.

## 5. Reports and generated artefacts

Every generated report, log, manifest, backup, helper or other artefact MUST identify:

- the generating script/tool name, final sequence number if assigned, version and execution ID;
- creation timestamp and time zone;
- exact local output path;
- intended repository and repository-relative path, if applicable;
- actual branch, commit and remote verification state, if published;
- source inputs and scope;
- status and verification limits.

Reports MUST use unique, collision-safe names. Do not overwrite earlier run evidence. Keep machine-readable records where practical, alongside a concise human-readable summary. The manifest MUST index every output generated by the run.

## 6. Inventory, migration and file operations

All declared source roots MUST be recursively inventoried before migration. Do not silently omit files because of extension, size, age, origin or location.

The inventory MUST record:
- files and directories, exact paths, names, sizes and extensions;
- timestamps and attributes needed for the operation;
- access-denied and enumeration errors;
- reparse points, symlinks, junctions and skipped paths;
- nested Git repositories and worktrees;
- case collisions, reserved names, path-length risks and metadata Git cannot represent;
- duplicate candidates, with byte comparison before classifying identical content.

A scan is COMPLETE only if all declared roots were accessible and fully enumerated, except explicitly approved exclusions. Otherwise its status is PARTIAL or BLOCKED and the omitted scope is listed.

Before mutation, produce a preview/plan and require explicit approval. No destructive action may be inferred from a request to inspect or inventory.

For copy/move operations:
1. Never overwrite a different existing file.
2. If source and destination are byte-identical, record the duplicate and apply only the approved deduplication action.
3. If contents differ, preserve both using a deterministic collision-safe destination and record the mapping.
4. Copy first, verify destination size and SHA-256, and only then remove the source when removal is explicitly authorised.
5. Record each operation and its outcome immediately.
6. Preserve originals or a tested recovery path until final verification is complete.
7. Never delete a source directory merely because it is empty unless explicitly authorised.
8. Do not move, merge or alter a nested Git repository or worktree until its boundaries and consequences have been inspected and explicitly approved.

Git does not preserve every Windows filesystem property or act as a disk image. Any exclusion from ordinary Git MUST be explicit and covered by a separately verified backup. Exclusion from Git does not mean deletion or abandonment. Git does not track empty directories; use a documented placeholder only when required by the naming rules.

## 7. Numbering and naming — NON-NEGOTIABLE

Item 001 is the sole authority for numbering, naming, permanent identities and the complete register. Item 000 is explanatory history only and MUST NOT allocate numbers or create a competing register. Container folders are organisational paths and MUST NOT receive item numbers.

Every managed numbered FILE MUST use its registered permanent identity as exactly three leading digits, followed by exactly one underscore, followed immediately by a meaningful, purpose-specific description. The description is mandatory; a short reference or version token MUST NOT replace it.

For a document tied to a master-specification version, the exact filename structure is:

`NNN_MEANINGFUL_DOCUMENT_PURPOSE_MSSVn.extension`

Examples:
- `003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md`
- `004_FINDINGS_PROMPTING_MSSV2.md`
- `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md`

For other managed files, use:

`NNN_MEANINGFUL_DOCUMENT_PURPOSE.extension`

The version token MUST be written as one unbroken token: `MSSV1`, `MSSV2`, and so on. Never write `MSS_V1`, `MSS_V2`, or place the version token before the purpose. Where used, the version token MUST be the final filename component immediately before the extension. Do not put patch-level values such as `V1_0_1` into the filename.

This rule applies to every managed file type, including scripts, generated files, historical documents, evidence, reports and files inside unnumbered containers. A historical file is not exempt. File headings, canonical-path metadata, links, manifests, generated outputs and references MUST agree with the registered exact path.

Unpadded names, missing purpose descriptions, version tokens in the wrong position, `MSS_Vn` tokens, duplicate identities and mixed widths are NON-CONFORMING. The leading-zero format is mandatory because GitHub sorts names lexically.

Before any creation, rename, generation, migration or publication:
1. Read the current Item 001 naming rules and register from the target branch.
2. Determine whether the file is version-specific; if so, identify its MSSV token.
3. Write the meaningful purpose immediately after the numeric identity.
4. Append the MSSV token after the purpose only when applicable.
5. Check the exact final filename against Item 001 and the register.
6. Update all affected references and the register in the same controlled change.
7. Verify the final Git tree for uniqueness, naming conformance and stale paths.

If Item 001 does not explicitly cover a naming case, stop and obtain an owner decision; do not invent a competing pattern.

1. Permanent numeric identities MUST NOT change. Adding or changing zero-padding is a display-name change only and MUST preserve each item's identity.
2. The owner has authorised the current repository structural rename. Apply the exact three-digit names registered in Item 001. After this migration, preserve names unless a separate approved rename plan exists.
3. Allocate a new script's permanent sequence only after the other approved file operations and final inventory are complete, as required by the approved naming rule.
4. If the script must save itself into its destination, use a temporary staging name, verify the staged bytes, complete other approved operations, then allocate and apply its final sequence as the last managed file operation.
5. If the script cannot reliably identify its own source bytes or executing path, self-registration MUST be BLOCKED rather than guessed.
6. A sequence number is not proof of approval, correctness or successful execution.

## 8. Conflict handling, failures and recovery

- Never silently overwrite a different version.
- Preserve divergent versions and report CONFLICT.
- Never force-push.
- Never delete a source before destination verification.
- Never report PASS when a required operation, repository mapping, push or remote read-back failed.
- Keep a durable record of files changed, commits created, repositories synchronised and outstanding work.
- Retry only after rechecking current local and remote state.
- Recover interrupted runs from the manifest without losing local or remote data.
- For multiple repositories, record each result separately and report the overall run as PARTIAL if any required repository remains incomplete.

A rollback plan MUST identify the original path, destination path, preserved source, and reverse operation for each reversible change. If an action is not safely reversible, declare that before approval.

## 9. Required execution lifecycle

Every managed entry point MUST follow this lifecycle:

1. Read current authoritative Item 001, Item 005 and Item 014 from the selected repository branch.
2. Create the execution ID and initial manifest.
3. Verify host, runtime, source scope, destination scope, repository identity and starting state.
4. Inventory and record all declared roots and exclusions.
5. Produce a proposed change plan, collision report and recovery plan.
6. Obtain explicit approval before mutation.
7. Perform only approved operations, recording each result.
8. Verify every copy, move, rename or generated file.
9. Run post-execution reconciliation, including from a finalisation path after handled failure.
10. Read back and verify remote state when synchronisation is available and authorised.
11. Finalise reports and manifest, record remaining differences and calculate the overall result.

Operation result and synchronisation result MUST be reported separately. Overall PASS is permitted only when all required operations and required synchronisation pass. Use PARTIAL, BLOCKED, CONFLICT, FAILED, NOT_TESTED, NOT_PROVED or UNKNOWN as applicable.

## 10. Executable creation requirements

For reusable Windows PowerShell tools:

- Default to Windows PowerShell 5.1 compatibility unless another runtime is necessary and justified.
- Provide a complete, runnable script with explicit prerequisites and invocation instructions.
- Save the canonical local copy under the approved tools location and verify it before execution.
- Store the matching Git copy at the explicitly registered repository-relative path.
- Record both locations and their independent verification states.
- Include structured error handling, logs, exit-code capture and a final result report.
- Label functional code sections and explain each section's purpose and the operations it performs.
- Do not claim runtime success based only on parsing, static inspection or a zero exit code.

Other executable types use their appropriate runtimes but follow the same identity, provenance, execution and synchronisation requirements.

## 11. Current implementation status and fail-closed rule

This document defines mandatory behaviour; it does not prove that the shared controller, complete repository mapping or independent reconciliation safety net has been implemented.

Until those components are implemented and qualified:
- automatic synchronisation MUST be reported as BLOCKED/PENDING_IMPLEMENTATION;
- scripts may perform separately authorised local work only where their safety and recovery requirements are met;
- no script may claim that local and remote repositories are synchronised without remote read-back verification;
- no agent may claim compliance until the relevant code paths and failure handling have been inspected and tested.

## 12. AI assistant and coding-agent instructions

Before creating, changing, generating, building, packaging, installing, migrating or running a managed artefact, an AI assistant or coding agent MUST:

1. Read the current Item 001, Item 005 and complete Item 014 from the target branch.
2. Confirm repository, branch, exact file path and current commit before editing.
3. Check the Item 001 register and relevant dependent documents for conflicts.
4. Preserve the authority distinction and owner direction in §0.
5. Make related documentation changes together where a change affects shared rules.
6. Never claim a file was changed, tested, committed, pushed or verified unless that action actually occurred and evidence is available.
7. Report concise results, exact paths, branch, commit and remaining blockers.

A chat summary, remembered filename or stale local copy is not a substitute for reading the current authoritative documents.

## 13. Repository references

Repository: `RalphCraythorne/Axi0mPr1me`  
Repository URL: `https://github.com/RalphCraythorne/Axi0mPr1me`  
Numbering rule/register: `001_NUMBERING_AND_NAMING_STANDARD.md`  
Document map: `000_PROJECT_HISTORY.md` (history) and `001_NUMBERING_AND_NAMING_STANDARD.md` (sole register)  
Operative master specification by owner direction: `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md`  
Execution procedure: `014_EXECUTION_AND_GIT_PROCEDURE.md`


## 14. Complete script authoring and local execution standard — NON-NEGOTIABLE

This section governs the complete lifecycle of every managed script, not merely its Git publication. It applies to PowerShell, Python, Bash/sh, batch/CMD and other executable formats. Language-specific rules MUST be adapted to the runtime without weakening the common controls.

### 14.1 Before writing a script

The authoring agent/operator MUST:

1. Read current Items 000 (history where relevant), 001 (identity/naming), 005 (system requirements where applicable) and this complete Item 014 from the target branch.
2. Establish the actual operating system, shell/runtime and version. Do not assume PowerShell 7 when Windows PowerShell 5.1 compatibility is required.
3. Identify the script's purpose, inputs, outputs, side effects, privilege needs, execution roots, exclusions and dependencies.
4. Identify whether the script is a one-off, reusable tool, generator, migration utility, validator, synchronisation component or child process.
5. Define the failure states, recovery path, logging, verification method and exit-code contract before implementing mutation.
6. Check the Item 001 register before allocating the script's permanent identity. Do not invent or reuse a number.
7. Produce a complete runnable script and invocation example. Do not provide disconnected fragments where a complete executable is requested.

### 14.2 Script filename and path

Every managed script MUST:

- Follow the complete Item 001 filename structure: three-digit identity, underscore, full meaningful purpose, optional final `MSSVn` token only for a master-specification-version-specific file, then the correct language extension.
- Retain the correct language extension, such as `.ps1`, `.py`, `.sh` or `.cmd`.
- Use a name that describes its actual job, not a vague label such as `script`, `final`, `new` or `latest`.
- Be saved only to an approved, recorded local path and, when Git-managed, an explicitly recorded repository-relative path.
- Have one canonical maintained source. Copies in other locations MUST be identified as mirrors, deployment copies or generated instances; they must not become competing authorities.
- Never overwrite an existing different script merely because the filename matches. Preserve both and report CONFLICT.

Do not add an unapproved second sequence, category prefix or ad hoc version counter. If multiple versions must coexist, allocate distinct permanent identities or use a documented version field within the filename as permitted by Item 001.

### 14.3 Required script header

Every managed script MUST begin with a structured header, expressed in comments using the syntax of its language. At minimum it MUST state:

- Canonical script name and permanent item number.
- Purpose and scope.
- Version/revision.
- Status (for example, DRAFT, ACTIVE, DEPRECATED).
- Authoring/ownership attribution when known; otherwise UNKNOWN.
- Creation date and last substantive update date, where known.
- Supported operating system, shell/runtime and minimum version.
- Compatibility target (PowerShell 5.1 by default on Windows unless a justified exception is approved).
- Exact invocation examples and required parameters.
- Inputs, outputs and side effects.
- Required permissions and dependencies.
- Local canonical path and Git repository-relative path, with UNKNOWN/NOT_REGISTERED where not yet established.
- Applicable authority documents and their versions/commit references when available.
- Logging and manifest locations/policy.
- Synchronisation-controller integration point.
- Safety statement describing destructive or externally visible operations and approval requirements.

A header MUST describe the actual script. Do not claim compatibility, tests, approvals or capabilities that have not been verified.

### 14.4 Required body structure and explanatory comments

A managed script MUST be organised into clearly labelled functional sections appropriate to its language. A typical structure is:

1. Header and purpose.
2. Strict mode/runtime configuration and encoding.
3. Parameters and validated configuration.
4. Prerequisite and environment checks.
5. Authority, repository and path discovery.
6. Execution ID, logging and initial manifest.
7. Pre-run inventory and dry-run/preview.
8. Approval gate for mutation.
9. Core operations, divided into named functions.
10. Per-operation verification and evidence capture.
11. Error handling and recovery.
12. Final reconciliation and synchronisation.
13. Manifest/report finalisation.
14. Exit-code/result summary.

Each non-trivial function MUST have a comment-based explanation stating its purpose, inputs, outputs, side effects and important failure behaviour. Comments MUST explain why a non-obvious decision exists, not merely restate the next line of code.

Use meaningful variable and function names. Avoid unexplained magic values, hidden global state, opaque abbreviations, silent exception suppression and broad catch blocks that conceal failure. Keep configuration separate from operational logic. Validate untrusted paths and input data. Quote/escape paths and arguments correctly for the target runtime.

### 14.5 Runtime, safety and execution behaviour

Scripts MUST:

- Declare or enforce the expected runtime and fail early with a clear diagnostic when prerequisites are absent.
- Use deterministic input handling and explicit character encoding.
- Validate paths, permissions, free space where relevant, repository identity and expected starting state.
- Default to non-destructive preview/dry-run when an operation could overwrite, delete, move or publish user data.
- Require explicit approval for destructive or externally visible mutations unless a previously approved unattended policy explicitly covers the exact operation.
- Use structured error handling and preserve the original error details.
- Avoid writing secrets, tokens, credentials or sensitive values to console output, logs, manifests or Git.
- Use bounded retries only for transient failures and re-check state before retrying.
- Return documented exit codes that distinguish success, partial completion, validation failure, conflict, blocked prerequisites and execution failure.
- Run finalisation/reconciliation on success and on handled failure; do not let a cleanup error conceal the primary failure.
- Never convert an incomplete scan or failed verification into PASS.

### 14.6 Required footer and end-of-script contract

Every managed script MUST end with a clearly identified finalisation section. It MUST:

1. Capture the final status and preserve the primary failure if one occurred.
2. Close/flush logs and persist the final manifest.
3. Record generated files and their exact paths.
4. Record verification results and outstanding differences.
5. Attempt the authorised synchronisation/reconciliation step, or record why it was BLOCKED/NOT_AVAILABLE.
6. Print a concise human-readable result with execution ID, status, key output paths and unresolved work.
7. Return the documented process exit code.

A footer comment MUST identify the end of the canonical script and, where practical, repeat its permanent item number and version. The footer is not a substitute for executable finalisation logic. Do not place important cleanup or synchronisation only in a comment.

### 14.7 Commentary, explanations and operator-facing messages

Console commentary and generated documentation MUST be useful to an operator who did not write the script.

- Explain what stage is running and what it is checking or changing.
- Distinguish preview from mutation.
- State the scope and destination before consequential operations.
- Report counts and exact paths where available.
- Explain why an item was skipped, blocked or treated as a conflict.
- Identify whether a result is observed, intended or unverified.
- Do not print success messages before verification.
- Avoid vague messages such as "done" when only one phase completed.
- Do not flood the console with every low-level event; keep detailed diagnostics in logs and provide a concise summary.
- Use consistent status vocabulary: PASS, FAIL/FAILED, PARTIAL, BLOCKED, CONFLICT, NOT_TESTED, NOT_PROVED, UNKNOWN and NOT_AVAILABLE.
- Human-readable commentary MUST agree with the machine-readable manifest and exit code.

### 14.8 Logs, manifests and generated reports

Each non-trivial run MUST create a unique execution ID and durable manifest before mutation. Logs and reports MUST be collision-safe and MUST NOT overwrite prior evidence. They MUST identify the generating script, version, execution ID, timestamp/time zone, source scope, output path, repository mapping and verification status.

Use structured machine-readable output (for example JSON or CSV) when downstream processing is expected, and a readable summary for operators. Record errors and skipped items, not only successful operations. A generated report MUST not imply that a test, remote read-back or full scan occurred unless it did.

### 14.9 Generated scripts and chained automation — NON-NEGOTIABLE

A script that creates, modifies or emits another executable is a **generator** and MUST preserve the current operating contract in every generated child.

The generator MUST:

1. Read the current Item 001 naming register and Item 014 rules before generating.
2. Allocate or reserve each child's permanent identity through the controlled register process; never independently invent a sequence.
3. Emit the child's correct three-digit filename, extension, header, body structure, explanatory comments and footer.
4. Include runtime checks, input validation, logging, execution ID and manifest behaviour appropriate to the child's scope.
5. Include the shared synchronisation-controller integration at the required pre-run and post-run/finalisation points.
6. Include safe failure handling, conflict preservation and truthful status reporting.
7. Embed or reference the current approved template/version in a way that can be traced. A generated child MUST NOT silently use an obsolete template.
8. Record the parent generator identity/version and the template/authority version used to create the child.
9. Verify the generated file's name, content, parse/static validity where appropriate, and required integration markers before declaring generation complete.
10. Record generated-child paths and hashes in the parent's manifest.

Every generated child that itself generates another script MUST repeat this process. The rule is transitive through the entire generation chain: parent → child → grandchild. A generated script MUST carry the same current rules forward, not merely the first-generation script.

If the generator cannot read the current rules, allocate a valid identity, or include the shared controller, it MUST stop or emit a clearly marked non-executable draft. It MUST NOT emit an apparently production-ready script that bypasses mandatory controls.

A template update MUST be versioned and applied to future generated outputs. Existing generated scripts MUST be inventoried and assessed for migration; they are not silently assumed to have inherited later template changes.

### 14.10 Shared two-way Git synchronisation contract

The intended operating model is automatic two-way reconciliation between each registered local working repository and its configured Git remote. "Two-way" means both directions are handled:

- **Remote → local:** fetch and safely integrate remote commits/changes into the local repository.
- **Local → remote:** preserve approved local changes, commit them under the configured policy, push normally and verify the remote read-back.

The controller MUST NOT equate two-way synchronisation with blindly copying one directory over another.

For every run it MUST:

1. Confirm repository identity, local root, remote URL identity (without exposing credentials), branch, current HEAD and upstream tracking.
2. Inspect staged, unstaged, untracked and ignored state; do not discard or overwrite local uncommitted work.
3. Fetch remote refs and compare local HEAD, remote-tracking HEAD and merge base.
4. Identify local-only commits, remote-only commits, shared commits and divergent histories.
5. Integrate clean fast-forward or non-conflicting changes only under the approved integration policy.
6. Preserve and report conflicts. Same-path files with different content, case-only collisions and rename/add/delete conflicts MUST never be silently resolved by choosing a side.
7. Never use force push, hard reset, destructive clean, or implicit checkout that discards user work.
8. Stage and commit only changes within the declared and authorised scope. Do not automatically commit secrets, credentials, generated noise or unrelated working-tree changes.
9. Push using normal non-force semantics.
10. Read back the remote branch and affected file/tree state, then verify commit ancestry and content.
11. Report local-to-remote and remote-to-local results separately, including files/commits transferred, pending differences and conflicts.
12. Recover safely after interruption using the execution manifest and a fresh state inspection.
13. Use a repository-level lock or equivalent concurrency control to prevent two controllers racing.
14. Operate per repository independently; one successful repository MUST NOT hide another repository's failure.

A clean synchronised state may be reported only when local and remote references are reconciled under the approved policy, no unaccounted changes remain in the declared scope, and remote read-back verification succeeds. Uncommitted local changes may remain preserved, but then the repository is not fully synchronised and the result must say so.

### 14.11 Automatic invocation and coverage

Every managed executable MUST call the shared controller before its work and in finalisation after its work. The controller itself MUST avoid recursive self-invocation and MUST have a documented bootstrap path. Child processes MUST be covered by the controlling execution chain; independently launched child tools MUST invoke the controller themselves.

The design MUST include an independent reconciliation/safety-net mechanism for missed events or interrupted runs. Event-triggered sync alone is insufficient: a scheduled or next-launch reconciliation MUST detect changes missed while the device was offline or the process was terminated.

Do not create multiple inconsistent copies of the controller. Generated tools MUST use the same canonical controller interface/version. If it is unavailable, scripts MUST apply the fail-closed rule in §11 and record the sync as BLOCKED/PENDING_IMPLEMENTATION unless an explicitly approved offline mode applies.

### 14.12 Required synchronisation test matrix

The controller is NOT QUALIFIED until evidence exists for at least these scenarios on a disposable test repository:

| Scenario | Required safe result |
|---|---|
| Local clean; remote clean | Confirm reconciled state and read-back. |
| Local-only committed change | Push normally; verify remote commit and content. |
| Remote-only committed change | Fetch/integrate locally; verify local content. |
| Local and remote non-overlapping changes | Integrate both without loss; verify both directions. |
| Same file changed differently on both sides | Preserve both histories/working data; report CONFLICT; no silent overwrite. |
| Same filename, different byte content in file migration | Preserve both versions and report conflict. |
| Uncommitted local modification | Preserve it; do not reset or overwrite. |
| Untracked local file | Preserve it; stage only if explicitly in approved scope. |
| Local deletion versus remote modification | Preserve evidence and report conflict. |
| Network unavailable/offline device | Preserve local work; mark sync BLOCKED/PENDING and retry safely later. |
| Process interruption during fetch/merge/push | Recover from fresh state and manifest without data loss. |
| Two concurrent controller starts | Lock/serialize safely; no racing writes. |
| Authentication failure | No credential disclosure; preserve work; report BLOCKED. |
| Remote push accepted but read-back fails | PUSHED_NOT_READBACK_VERIFIED; never report full PASS. |
| Multiple repositories, one failing | Per-repository results; overall PARTIAL/BLOCKED as appropriate. |

Each test record MUST include the exact fixture setup, command, runtime, raw output, resulting local/remote commit IDs, content comparisons and outcome. Tests against a disposable fixture do not by themselves prove production deployment or all-host reliability.

### 14.13 Implementation state and authority to claim completion

The requirements in §§14.1–14.12 define the target operating contract. They do not prove that templates, generators, controller, hooks, scheduler or tests currently exist.

Until implementation is inspected and the test matrix is executed with retained evidence:

- script-template coverage: NOT_PROVED;
- generated-child propagation: NOT_PROVED;
- automatic two-way synchronisation: BLOCKED/PENDING_IMPLEMENTATION or NOT_PROVED;
- independent reconciliation safety net: NOT_PROVED;
- production-wide reliability: NOT_PROVED.

An implementation report MUST identify the exact source paths, versions, commits, test commands and raw outputs. Static inspection, a successful parse, a zero exit code, or a single happy-path run is not sufficient.

## 15. Required relationship with Item 000 and Item 001

1. Item 000 records why this procedure and its amendments exist. It does not replace operational rules.
2. Item 001 allocates permanent identities and controls the exact naming format. Item 014 MUST follow it and MUST NOT invent an alternative sequence.
3. Every material change to this procedure MUST be recorded in Item 000, including the reason, affected sections, authority and resulting commit.
4. Every newly generated managed script or document MUST be registered according to Item 001 and explained in Item 000 where it is a new numbered item.
5. Every generator MUST ensure its generated child follows the current Item 001 and Item 014 requirements.


---

**Non-negotiable summary:** every managed numbered file uses the Item 001 format: three-digit identity, meaningful purpose immediately after the number, optional final `MSSVn` token where applicable, and correct extension; organisational folders are unnumbered; Item 001 is the sole register; Item 000 explains history; every script has a documented identity, header, explanatory body, safe execution and finalisation footer; generated scripts propagate the current rules and controller integration transitively; local and remote Git states are reconciled in both directions without data loss; identify every file; record exact local and Git locations separately; inventory before mutation; obtain approval; preserve conflicts; verify before deleting; keep a durable manifest; never claim an unverified operation or synchronisation passed.


---

## 18. Complete script authoring and local execution standard — NON-NEGOTIABLE

Item 014 is the single operational rulebook for all maintained scripts and script-producing tools. It applies to PowerShell, Python, Bash/POSIX shell, batch/CMD and other executable formats.

### 18.1 Script identity and filename

Every managed script receives a permanent number from Item 001. Use the exact Item 001 structure: three digits, one underscore, a meaningful action-oriented purpose, an optional final `MSSVn` token only when the script is specifically tied to that master-specification version, and the correct runtime extension. Do not place version labels before the purpose or write `MSS_Vn`. Do not invent a number, reuse a retired number, overwrite a different file or create a second numbering sequence. An `MSSVn` suffix is used only when the file is specifically tied to a master-specification version; it comes after the purpose and immediately before the extension. For other version coexistence, use the versioning approach expressly registered in Item 001; do not improvise a suffix. Update Items 000 and 001 in the same controlled change that creates a new numbered script.

### 18.2 Mandatory header

Every maintained script must begin with a language-appropriate structured header containing: canonical filename and item number; title and purpose; version; owner/project/repository; repository-relative path; supported runtime and minimum version; dependencies; invocation examples; parameters and defaults; source and destination scope; exclusions; read/write/delete/network/Git side effects; required privileges; credential handling; child scripts and generated outputs; Item 025 controller integration; log and manifest destinations; exit-code meanings; recovery method; related authorities; and creation/revision date with timezone. Never place secret values in source comments, headers, logs or manifests.

### 18.3 Standard body order

Unless genuinely inapplicable, use this sequence: header; runtime and dependency checks; parameter validation; repository/path identity checks; pre-run sync; preflight inventory and manifest; main work in named functions/stages; output validation; post-run sync; human and machine-readable summaries; error handling/recovery; footer and exit behaviour. Destructive actions must not precede scope validation, required approval and recovery preparation.

### 18.4 Commentary, comments and explanations

File-level documentation explains what the script does, why it exists, what it changes, what it never changes and how to run it. Section comments explain stage purpose, inputs, outputs and failure behaviour. Function comments explain parameters, return values, side effects, exceptions and invariants. Inline comments explain non-obvious algorithms, compatibility workarounds and safety controls. Console commentary explains the current stage, affected scope, intended change and any decision required. Logs record observable events. Comments must not merely narrate obvious syntax, substitute for tests, or claim that unimplemented behaviour works. Remove stale comments when behaviour changes.

### 18.5 Functions, variables, paths and inputs

Use descriptive names, cohesive functions, explicit inputs and outputs, validated external input, explicit normalised paths and safe argument binding. Avoid hidden global state and shell command construction from untrusted strings. Quote paths correctly. Validate repository identity and branch before Git side effects.

### 18.6 Runtime compatibility

PowerShell 5.1 is the default. A PowerShell 7+ requirement must be justified and checked before side effects. Python scripts declare their minimum version and use the standard library first unless a dependency is justified. Shell scripts declare interpreter and platform assumptions.

### 18.7 Errors and exit codes

Catch errors at meaningful boundaries, log context and propagate failures. Never swallow an exception and report success. Exit 0 means no detected process error, not proof of correctness. Document stable non-zero codes. Report partial completion separately from success. A failed post-run sync must not conceal the primary task result; report both.

### 18.8 Footer

Every maintained script ends with a language-appropriate footer identifying its canonical filename/item number, version and end-of-file marker, plus finalisation/exit handling where needed. The footer must not claim success without runtime evidence.

### 18.9 Recursive generated-script inheritance

A script that creates another script, executable, workflow or tool must allocate the child's number through Item 001; use the correct filename and extension; write the complete mandatory header and body structure; include comments, usage explanation, error handling, footer and controller integration; record parent-child relationship and generation execution ID; update Items 000 and 001; validate generated bytes and syntax using the target runtime where available; retain generation inputs and output hash; and ensure the child applies the same rules to its own descendants. A child may add stricter controls but may not weaken or omit inherited rules. Conflicts must be escalated.

### 18.10 Generated reports and other outputs

Every generated report, data file, manifest, log, backup, helper and other artefact must record its generating script identity/version, execution ID, timestamp/timezone, output path, source inputs, intended repository path, publication state and verification limits. Managed outputs use registered identities under Item 001. Run-specific logs may use unique execution IDs only beneath a documented registered output location.

### 18.11 Local execution lifecycle

Before execution, verify script path/hash, runtime, parameters, repository root, branch, remote, scope, exclusions, permissions, disk space where relevant and recovery route. Create a manifest and pre-run inventory before mutation. During execution, report stages, record material actions, validate intermediate outputs and stop when invariants fail. Afterwards, independently verify outputs, record differences/errors, run post-execution sync and state remaining work. Never infer correctness from an exit code alone.

### 18.12 Mandatory automatic two-way Git synchronisation

Every managed executable invokes Item 025 before and after managed work. Local approved changes are committed and pushed; remote commits are fetched and integrated locally; the resulting remote branch head is read back and compared. No force-push, destructive reset, clean, silent overwrite or automatic discard is permitted. The controller must verify repository identity, branch, remote URL, upstream, fetch, local commit, merge, push and remote read-back. If histories conflict, preserve both histories, preserve local commits on a separate conflict branch, leave the target remote branch unchanged and report the conflict. Do not manufacture a merged result. A push response without read-back is incomplete.

### 18.13 Security

Never log secrets. Keep credentials, private keys, tokens, credential stores, private exports and local runtime data outside the repository. Do not automatically stage known secret material. Broad staging requires displaying the exact staged-file list before commit. A denylist cannot prove that all secrets have been found; review repository contents and ignore rules.

### 18.14 Required script tests

Test normal operation, invalid parameters, missing dependencies/paths, permission failure, partial failure, interruption, rerun/idempotency, pre-existing destinations, collisions, offline remote, remote-ahead, local-ahead, diverged histories, merge conflict, failed push, failed read-back and recovery. Retain exact commands and outputs. Do not describe unexecuted tests as passing.

## 19. AI review questionnaire for Item 014

An AI reviewer must answer each question with exact section references, evidence and proposed replacement wording:

1. Is Item 014 a complete and internally consistent authority for local execution and Git?
2. Are the boundaries between Items 000, 001, 005, 009 and 014 unambiguous?
3. Are script filename, identity and version rules complete?
4. Are header fields sufficient for safe operation by a new developer?
5. Is the body order complete, especially preflight and postflight?
6. Are comments, console commentary, documentation and logs distinguished?
7. Are function, variable, path, quoting and input-validation rules sufficient?
8. Are PowerShell 5.1, Python and shell compatibility rules implementable?
9. Are errors, partial completion, exit codes and recovery adequately defined?
10. Is the footer requirement useful and safe?
11. Is recursive child-script inheritance complete?
12. Are generated outputs registered and traceable?
13. Does the local execution lifecycle prevent unsafe mutation?
14. Does two-way sync handle local-ahead, remote-ahead and diverged histories?
15. Are conflicts preserved without force-push, reset or data loss?
16. Are secrets and accidental staging adequately protected?
17. Does the controller avoid committing unrelated or unsafe files?
18. Are concurrency, interruption, retry, offline operation and idempotency covered?
19. Are the required tests sufficient and objectively verifiable?
20. What is ambiguous, contradictory, missing or impossible to implement?
21. What must change before Item 025 can be treated as the standard controller?
22. Is a single-document operational authority coherent and maintainable?

The reviewer must distinguish specification defects from implementation defects and must not claim implementation merely because a requirement is written.



# PART E — INTEGRATED REVIEW REPORT

For each finding include: stable ID; exact source document and section; classification; severity; evidence; impact; exact proposed correction; required test and expected result; dependencies; confidence; and limitations.

Provide separate verdicts for repository governance, local execution, generated-script inheritance, two-way Git synchronisation, specification completeness, security/evidence integrity, implementation readiness and qualification readiness.

Do not invent sources, dates, hashes, approvals, test results or repository facts. Separate confirmed defects from hypotheses and owner decisions. Proposals remain unapproved until the owner adopts them. State exactly what you inspected and actually executed.
