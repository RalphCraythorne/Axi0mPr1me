> **Current repository path:** `024_INDEPENDENT_REVIEW_S4_MSSV1.md`  
> **Historical content:** retained as source evidence; path references updated only.

# INDEPENDENT REVIEW S4 — MSSV1 SOURCE

**Document type:** Historical reviewer source — normative system architecture and conformance specification  
**Version:** MSSV1 (specification text version 1.0.1)  
**Revision baseline:** v1.0.0 (not approved; this revision corrects identified defects). A reviewer reports that the baseline is `10-PRIME-39_MASTER_SPECIFICATION.md` on `main` of `RalphCraythorne/10-PRIME-39` (Git blob `7329e993a70a1908f3bd1ead85110df785825c40335106cdb9c9c3568d46e957`). This revision has not independently verified that identity.  
**Revision line:** this file is the single v1.0.1 revision. It supersedes the earlier text of v1.0.1 whose SHA-256 was `d65608955d641bb941c23382b912bd51bd017e037ec63b6bd21c2edfe03654db` (80,883 bytes).  
**Status:** PROPOSED — awaiting approval. This document is NOT the final authority.  
**Implementation status:** NOT ASSESSED against v1.0.1. Findings about existing code are unverified and are not part of this specification.  
**Canonical architecture:** 10 record fields · 39 firing engines · 128 domains · 15 families · 2 modes · 1 master controller

**Authorisation boundary.** Issuing this document authorises no repository change, commit, rename, migration, file move or deletion. Section 19 states proposed rules only.

**Marking conventions used in this revision**

Every changed or new rule in this document is exactly one of the following. A `[CHANGED]` tag alone never implies approval.

- `[CHANGED v1.0.1 · proposed]` is informational. It marks text modified in this revision. The text is a proposed requirement. It is not approved.
- `[PROPOSED NORMATIVE]` marks a rule decided by the document owner. It becomes binding only when this document is approved.
- `[DRAFT — requires approval]` marks wording added to make a decision operable. It was not decided by the owner. It is not binding, even if the document is approved, until the owner approves that item or replaces it.
- `[BLOCKER B-nn]` marks a missing definition or registry, listed in section 22. Nothing marked as a blocker may be filled in by implementers or tools. The content must be supplied and approved.

Text carrying none of these tags is unchanged from v1.0.0 and is likewise not approved.

---

# 0. Purpose and authority

## 0.1 Purpose

Axi0mPr1me is a structured system for receiving, processing, recording, checking and retaining information.

It must distinguish:

- What was received.
- What was understood.
- What was calculated.
- What was inferred.
- What was observed.
- What was verified.
- What remains unknown.
- What was changed.
- What evidence supports a conclusion.

Axi0mPr1me must preserve the history of its decisions and provide evidence that its records and execution history have not been silently changed.

## 0.2 Scope

This document defines:

1. The ten-field record and its record types.
2. The 39 canonical firing engines.
3. The fixed 39-step execution order.
4. The 128 domains and 15 families, and the assignment of domains to claims.
5. The two record modes.
6. The seven-gate promotion process.
7. Evidence and provenance requirements.
8. Data integrity and security requirements.
9. ARC ORC execution and verification.
10. Execution preconditions and the blocker register.
11. Implementation and release acceptance requirements.
12. Project migration and naming rules (proposed only).

This document defines required behaviour. It does not claim that the required software already exists or works.

## 0.3 Normative words

- **MUST:** Required.
- **MUST NOT:** Prohibited.
- **SHOULD:** Recommended unless a documented reason justifies another approach.
- **SHOULD NOT:** Not recommended unless a documented reason justifies it.
- **MAY:** Optional.

## 0.4 Governing principles

1. Every accepted value must have a defined type.
2. Every operation must have a defined responsibility.
3. Every execution position must have a recorded outcome.
4. Unknown information must remain unknown.
5. Missing evidence must not be invented.
6. A hash proves data identity, not truth.
7. A successful test proves only the behaviour tested.
8. A failed mandatory check must prevent successful completion.
9. Historical records must not be silently rewritten.
10. A claim must not be described as verified without satisfying its evidence requirements.
11. `[CHANGED v1.0.1 · proposed]` A missing, unsigned or invalid required registry must prevent execution. It must never be replaced by a default, a guess or generated content.
12. `[CHANGED v1.0.1 · proposed]` A failure to close or seal a run must propagate. It must never be swallowed, downgraded or reported as success.

---

# 1. System architecture

Axi0mPr1me has six architectural elements.

| Element | Responsibility |
|---|---|
| Record | Stores one atomic information unit in ten fields |
| SPINES | Receive, register, convert, split, pack and log |
| SKILLS | Perform field-level operations |
| ORCS | Perform whole-record and knowledge operations |
| Domain system | Classifies information and selects permitted operations |
| ARC ORC | Controls and verifies complete execution runs |

## 1.1 Canonical counts

The architecture has:

- Exactly 10 record fields.
- Exactly 6 SPINES.
- Exactly 29 SKILLS.
- Exactly 4 ORCS.
- Exactly 39 firing engines.
- Exactly 39 execution positions.
- Exactly 128 approved domains.
- Exactly 15 domain families.
- Exactly 2 record modes.
- Exactly 1 ARC ORC master controller.

The ARC ORC controller is not a fortieth firing engine.

Supporting software, adapters, utilities and helper classes do not create additional canonical firing engines.

## 1.2 Separation of responsibilities

Each architectural element has one defined responsibility.

A supporting component may assist an engine. It must not silently take over another engine's responsibility or create another canonical execution position.

The canonical engine identity and execution position must remain independently identifiable.

## 1.3 Two separate identifiers `[CHANGED v1.0.1 · proposed]`

An engine ID identifies an engine. A step number identifies an execution position.

They are separate identifiers. They are equal for some engines (for example steps 01–04) and different for most others. No code, record, log or test may assume that a step number equals an engine ID, or may use one in place of the other.

---

# 2. Canonical ten-field record

Every committed Axi0mPr1me record MUST contain exactly ten fields.

The fields must appear in the following logical order.

| Position | Field | Required value |
|---:|---|---|
| 1 | SEQUENCE | Positive integer |
| 2 | LOCATION | One location value or identifier |
| 3 | MODE | Integer 0 or 1 |
| 4 | SOURCE | `[CHANGED v1.0.1 · proposed]` For a CLAIM record: the subject of the proposition |
| 5 | RELATION | `[CHANGED v1.0.1 · proposed]` For a CLAIM record: the predicate, one approved relation token |
| 6 | TARGET | `[CHANGED v1.0.1 · proposed]` For a CLAIM record: the object of the proposition |
| 7 | QUANTITY | One typed numeric value or approved sentinel |
| 8 | RESULT | One atomic claim or result |
| 9 | OBSERVATION | One observed value or the sentinel UNOBSERVED |
| 10 | CAUSE | NONE or an earlier SEQUENCE integer |

## 2.1 Exactly ten fields

A committed record MUST contain all ten fields.

It MUST NOT contain an eleventh field.

The following information belongs in external metadata:

- Timestamps.
- Hashes.
- Signatures.
- Engine identities.
- Evidence references and evidence provenance.
- Reviewer identities.
- Execution results.
- Policy versions.
- Units.
- Measurement uncertainty.
- Provenance details.
- Record type.
- Verdicts and lifecycle statuses.
- Merkle proofs.

External metadata must identify the record to which it belongs by SEQUENCE and content hash.

## 2.2 Field definitions

### SEQUENCE `[CHANGED v1.0.1 · proposed]`

SEQUENCE identifies the record's position in the append-only ledger.

Rules:

1. It MUST be a positive integer.
2. It MUST be unique within its ledger.
3. It MUST be strictly greater than the SEQUENCE of every record committed before it in that ledger.
4. It MUST NOT be reused.
5. It MUST NOT move backwards.
6. The ledger MUST allocate it atomically.
7. These rules apply to committed records in both modes.
8. Gap-free numbering is NOT required. A gap in SEQUENCE values is not by itself a violation, and a validator MUST NOT reject a record solely because a gap exists.
9. A hypothetical time or event order MUST NOT replace the ledger sequence.
10. `[DRAFT — requires approval]` Because gaps are permitted, the detection of missing committed records MUST rely on other integrity evidence (event chain, record counts, checkpoints), not on SEQUENCE contiguity.

### LOCATION

LOCATION identifies where the record applies or originated.

It may identify a physical location, digital location, jurisdiction, system, or other approved context.

Ambiguous locations must remain unresolved.

### MODE

MODE must be the integer `0` or `1`.

Booleans, strings, null values and other numbers are invalid.

### SOURCE `[CHANGED v1.0.1 · proposed]`

For a CLAIM record, SOURCE identifies the subject of the proposition.

SOURCE does NOT identify who asserted the claim, who observed it, what evidence supports it, or who reviewed it.

SOURCE MUST NOT be silently treated as the evidence source, author, observer or reviewer. The subject of a proposition and the provenance of the evidence for it are different things and MUST be recorded separately (section 2.6).

### RELATION `[CHANGED v1.0.1 · proposed]`

For a CLAIM record, RELATION identifies the predicate: the approved relationship between SOURCE (subject) and TARGET (object).

It must use a token from a versioned controlled vocabulary. `[BLOCKER B-04]`

Unknown relations must not be silently replaced with a different relation.

### TARGET `[CHANGED v1.0.1 · proposed]`

For a CLAIM record, TARGET identifies the object of the proposition: the entity, object, event, concept or proposition to which the predicate points.

A record must not hide multiple unrelated targets inside one field.

### QUANTITY `[CHANGED v1.0.1 · proposed]`

QUANTITY stores one typed numeric value or an approved sentinel.

Its permitted range depends on its quantity type, as defined in the signed quantity-type registry. `[BLOCKER B-02]`

Negative values are valid where the registered quantity type permits them.

Examples include:

- Negative temperatures.
- Elevation below sea level.
- Financial losses.
- Negative changes.
- Direction-dependent measurements.

Intrinsically non-negative quantity types (such as counts) must reject negative values.

A quantity whose type is not in the registry MUST NOT be accepted. It must produce an unresolved or held result.

The set of approved sentinels is not yet defined. `[BLOCKER B-06]`

### RESULT

RESULT stores the claim, calculation or conclusion.

RESULT does not prove that the claim is true.

### OBSERVATION `[CHANGED v1.0.1 · proposed]`

OBSERVATION stores what was actually observed or measured.

If no observation exists, the value MUST be the exact sentinel `UNOBSERVED`.

Zero is a valid observed value. It MUST NOT mean that no observation was made, and it MUST NOT be treated as equal to `UNOBSERVED`.

The two values are distinct and MUST remain distinguishable in storage, serialization, comparison and testing.

A record whose OBSERVATION is `UNOBSERVED` MUST NOT be compared with RESULT as if an observation existed.

### CAUSE

CAUSE identifies an asserted causal predecessor.

It must contain either:

- `NONE`; or
- A positive SEQUENCE value that already exists and is lower than the current record's SEQUENCE.

A source reference or ordinary dependency is not automatically a causal relationship.

## 2.3 Atomic values

Each field must contain one atomic value.

If an input contains several independent claims, the system must split it into separate records.

It must not conceal several independent facts inside one field.

## 2.4 Measurement metadata

Measurement details must be stored outside the ten-field record.

Where applicable, the metadata must identify:

- Quantity type (as registered).
- Unit.
- Measurement method.
- Instrument or source.
- Measurement time.
- Precision.
- Uncertainty.
- Calibration state.
- Applicable tolerance.
- Ruleset version.

The metadata must be bound to the record by its sequence and content hash.

## 2.5 Canonical serialization

Canonical record serialization MUST:

1. Use UTF-8.
2. Use the exact ten-field order.
3. Reject duplicate keys.
4. Reject missing fields.
5. Reject additional fields.
6. Reject non-finite numbers.
7. Use a defined decimal representation.
8. Avoid locale-dependent number conversion.
9. Preserve original input separately.
10. Record the applicable schema and ruleset versions.
11. `[CHANGED v1.0.1 · proposed]` Serialize numeric zero and the sentinel `UNOBSERVED` as distinct values.

Binary floating-point values must not be used as authoritative financial or measurement values where exact decimal or rational arithmetic is required.

Normalization must never destroy the original input.

## 2.6 Record types and evidence provenance `[CHANGED v1.0.1 · proposed]`

The record type of every committed record MUST be stored in external metadata, bound to the record's SEQUENCE and content hash. It is not an eleventh field.

**CLAIM record.** A CLAIM record states a proposition:

- SOURCE holds the subject.
- RELATION holds the predicate.
- TARGET holds the object.

**Evidence provenance.** Evidence provenance is recorded separately from the CLAIM record, as external metadata, and MUST be explicitly linked to the claim by an evidence link. `[PROPOSED NORMATIVE]`

**Evidence link.** An evidence link is an immutable metadata object. `[PROPOSED NORMATIVE]` It MUST contain:

- A link identity: unique, assigned once, never reused, never changed. Its format is not yet defined. `[BLOCKER B-07]`
- The claim: SEQUENCE and content hash.
- The receipt: receipt ID and receipt hash (section 13.1).
- The link kind. The permitted kinds are not yet defined. `[BLOCKER B-07]`
- The identity that created the link and its verified digital signature (section 13.4).
- The time the link was created.

**Binding and verification.** `[PROPOSED NORMATIVE]` A link is valid only if all of the following are verified:

1. The claim exists and its content hash matches the link.
2. The receipt exists, its hash matches the link, its signature verifies, and it is not expired or revoked.
3. The claim hash and SEQUENCE inside the receipt equal those in the link.
4. The link's signature verifies and its signing key is authorized for that purpose (section 13.5).
5. The link identity is unique and the link is unmodified.

A link MUST NOT be edited or deleted. A mistaken or superseded link is changed only by appending a new link or a signed revocation record that references it. Earlier links remain retrievable.

A claim MUST NOT be treated as supported, verified or rejected on the basis of its SOURCE field. Support, verification and rejection are established only through valid evidence links and the gates in section 9.

**Reports and statements.** A statement that "document D reports proposition P" is itself a CLAIM record in which D is the subject and P is the object. It does not verify P. Whether P is verified depends on separate evidence for P.

**Other record types.** Only CLAIM is defined in this revision. A record whose type is not defined in the approved record-type registry MUST be rejected with `RECORD_TYPE_UNKNOWN`. `[BLOCKER B-07]`

---

# 3. The 39 canonical firing engines

The system has exactly 39 canonical firing engines.

Their identities are permanent.

## 3.1 SPINES — 6 engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 001 | RECEIVE | Capture original input without loss |
| 002 | REGISTER | Assign input and run identities |
| 003 | CONVERT | Create a derived representation while preserving the original |
| 004 | SPLIT | Divide compound input into atomic parts |
| 014 | PACK | Build and validate the ten-field record |
| 038 | LOG | Append records and integrity evidence |

## 3.2 SKILLS — 29 engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 005 | CHANGE | Create a new version or change record |
| 006 | TRACE | Follow source and provenance lineage |
| 007 | LINK | Validate dependency and cause references |
| 008 | PROVE | Capture and assess evidence |
| 009 | READ | Read and parse input |
| 010 | PLACE | Resolve location and context |
| 011 | DEFINE | Resolve approved definitions |
| 012 | OPERATE | Apply an approved operator |
| 013 | WORD | Resolve vocabulary and terminology |
| 015 | NAME | Identify entities and items |
| 016 | SORT | Classify information |
| 020 | ORDER | Enforce sequence and ordering rules |
| 021 | GRID | Build matrix representations |
| 022 | MAP | Build graph representations |
| 023 | COMPARE | Compare values or records |
| 024 | DIFFER | Calculate or report differences |
| 025 | DEDUCE | Derive conclusions that follow from premises |
| 026 | INFER | Produce defeasible or likely conclusions |
| 027 | CALCULATE | Perform numerical calculations |
| 028 | PREDICT | Produce predictions |
| 029 | WHY | Evaluate causal explanations |
| 030 | CONCLUDE | Assemble supported conclusions |
| 031 | RULE | Apply declared rules |
| 032 | CHECK | Validate records, evidence and requirements |
| 033 | AGREE | Test consistency and agreement |
| 034 | CLASH | Detect and retain conflicts |
| 035 | SEE | Record observations |
| 036 | STATE | Track execution state |
| 037 | ACT | Perform authorized actions |

## 3.3 ORCS — 4 engines

| Engine ID | Name | Responsibility |
|---:|---|---|
| 017 | GROUP | Group related records |
| 018 | INDEX | Build deterministic indexes |
| 019 | ARRANGE | Arrange records into defined structures |
| 039 | KNOW | Store and retrieve versioned knowledge |

## 3.4 Count verification

- SPINES: 6.
- SKILLS: 29.
- ORCS: 4.
- Total: 39.

No additional implementation class may be counted as a canonical firing engine.

---

# 4. Fixed 39-step execution order

Engine IDs identify engines. Step numbers identify execution positions. They are separate identifiers (section 1.3).

The following order is fixed and mandatory. `[CHANGED v1.0.1 · proposed]` It MUST NOT be reordered, merged, renumbered or replaced by a caller-supplied plan.

| Step | Engine ID | Engine |
|---:|---:|---|
| 01 | 001 | RECEIVE |
| 02 | 002 | REGISTER |
| 03 | 003 | CONVERT |
| 04 | 004 | SPLIT |
| 05 | 009 | READ |
| 06 | 013 | WORD |
| 07 | 011 | DEFINE |
| 08 | 015 | NAME |
| 09 | 010 | PLACE |
| 10 | 014 | PACK |
| 11 | 020 | ORDER |
| 12 | 022 | MAP |
| 13 | 021 | GRID |
| 14 | 035 | SEE |
| 15 | 036 | STATE |
| 16 | 037 | ACT |
| 17 | 006 | TRACE |
| 18 | 007 | LINK |
| 19 | 005 | CHANGE |
| 20 | 016 | SORT |
| 21 | 023 | COMPARE |
| 22 | 024 | DIFFER |
| 23 | 012 | OPERATE |
| 24 | 027 | CALCULATE |
| 25 | 025 | DEDUCE |
| 26 | 026 | INFER |
| 27 | 028 | PREDICT |
| 28 | 029 | WHY |
| 29 | 030 | CONCLUDE |
| 30 | 008 | PROVE |
| 31 | 031 | RULE |
| 32 | 032 | CHECK |
| 33 | 033 | AGREE |
| 34 | 034 | CLASH |
| 35 | 038 | LOG |
| 36 | 017 | GROUP |
| 37 | 018 | INDEX |
| 38 | 019 | ARRANGE |
| 39 | 039 | KNOW |

Step number equals engine ID only for steps 01–04, 25, 26, 31–34 and 39. For every other step the two differ.

## 4.1 Eight execution blocks

| Block | Steps | Purpose |
|---|---:|---|
| A — Intake | 01–04 | Capture and split input |
| B — Understand | 05–09 | Read and identify meaning |
| C — Fill | 10 | Build the ten-field record |
| D — Field work | 11–20 | Apply field-level operations |
| E — Reason | 21–29 | Compare, calculate and reason |
| F — Verify | 30–34 | Assess evidence and conflicts |
| G — Record | 35 | Log the record and integrity evidence |
| H — Collect | 36–39 | Group, index, arrange and retain knowledge |

The block counts are 4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39.

## 4.2 Fixed positions and selectable operations `[CHANGED v1.0.1 · proposed]`

**All 39 position identities are fixed.** Steps 01–39, their numbers, their order and their engine bindings are present and unchanged in every run. `[PROPOSED NORMATIVE]`

Whether a given position must fire is a separate question. It is decided by the approved step criticality table, not by this section. `[PROPOSED NORMATIVE]` `[BLOCKER B-08]`

A position that does not fire still exists and still carries exactly one recorded outcome (section 4.4). A skip never removes or renumbers a position.

**Fixed head: steps 01–10; fixed tail: steps 35–39.** The domain activation matrix cannot override these positions (section 6.4). Whether each must fire is decided by the criticality table.

**Domain-controlled middle: steps 11–34.** The signed domain activation matrix determines which operations are applicable to each atomic claim, using the domain and family assigned under section 6.3. The matrix determines firing and skipping. It does not classify.

If an earlier mandatory failure prevents execution, remaining positions must be recorded as ABORTED. They must not disappear.

Which positions are mandatory is not yet defined. `[BLOCKER B-08]`

The way in which per-claim middle-position decisions are combined into one outcome per step for a run containing several claims is not yet defined. `[BLOCKER B-10]`

## 4.3 One engine, one responsibility

Each firing engine must:

1. Check its preconditions.
2. Read its declared input.
3. Perform its assigned operation.
4. Produce its declared output or skip result.
5. Record its execution status.
6. Record the relevant input and output hashes.
7. Record the engine version and execution evidence.

An engine must not silently perform another engine's responsibility.

Supporting operations must be attributed to the canonical engine or controller that invoked them.

## 4.4 Slot outcomes `[CHANGED v1.0.1 · proposed]`

Every execution position must have exactly one outcome:

- `FIRED`
- `SKIPPED_NOT_APPLICABLE`
- `SKIPPED_POLICY`
- `SKIPPED_NO_INPUT`
- `FAILED`
- `ABORTED`

Every skip MUST carry a reason code that exists in the approved, signed skip-reason registry. A skip whose reason code is absent from that registry, or is not permitted for that outcome and position, MUST fail with `SKIP_REASON_UNAPPROVED`.

The skip-reason registry is required and is not yet defined. `[BLOCKER B-03]`

A failure must never be changed into a skip after execution.

A mandatory failure prevents the run from being COMPLETE.

---

# 5. Field-to-engine mapping

The following mapping defines which SKILLS may operate on each field.

| Field | Applicable SKILLS |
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

A mapping establishes eligibility. It does not require an engine to fire on every record.

An engine fires only when:

1. The domain matrix permits it.
2. Its field scope applies.
3. Its preconditions pass.
4. The run has not been aborted.

All ten fields remain present even when a field is not applicable.

An approved sentinel must be used where necessary. `[BLOCKER B-06]`

**Note `[CHANGED v1.0.1 · proposed]`.** The SOURCE row (TRACE, PROVE, NAME, READ) was written before SOURCE was defined as the subject of the proposition. It is retained unchanged from v1.0.0 pending review. Evidence-related engines (TRACE, PROVE) operate on evidence provenance (section 2.6), not on SOURCE as such. `[BLOCKER B-09]`

---

# 6. Domains and families

Every atomic claim must be assigned to one approved domain and one family.

A compound input may contain several claims.

SPLIT must separate those claims where possible. Each child claim must receive its own domain classification.

## 6.1 The 128 approved domains

| Family | Domains | Count |
|---|---|---:|
| 01 Math & Logic | Arithmetic, Algebra, Geometry, Calculus, Statistics, Probability, Number Theory, Logic | 8 |
| 02 Physical Science | Physics, Chemistry, Astronomy, Astrophysics, Cosmology, Geology, Seismology, Meteorology, Oceanography, Climatology | 10 |
| 03 Life & Health | Biology, Medicine, Anatomy, Pharmacology, Genetics, Ecology, Veterinary, Botany, Zoology, Microbiology, Public Health, Epidemiology, Nutrition | 13 |
| 04 Measurement & Forensics | Metrology, Measurement Science, Forensics, Ballistics, Toxicology, Pathology | 6 |
| 05 Law & Order | Law, Contracts, Statute, Evidence Law, Criminology, Policing, Intelligence | 7 |
| 06 Money | Finance, Accounting, Economics, Markets, Insurance, Tax, Banking | 7 |
| 07 Engineering & Computing | Engineering, Civil, Mechanical, Electrical, Software, Computer Science, Data, Networking, Security, Robotics, Automation, Telecommunications | 12 |
| 08 Language & Arts | Linguistics, Grammar, Translation, Literature, Poetry, Music, Art, Film, Photography, Dance | 10 |
| 09 Time & Place | History, Archaeology, Palaeontology, Genealogy, Geography, Cartography, Demography | 7 |
| 10 Everyday & Body | Agriculture, Cooking, Sport, Coaching, Physical Training | 5 |
| 11 Mind & Society | Psychology, Psychiatry, Sociology, Anthropology, Education, Philosophy, Ethics, Religion | 8 |
| 12 Talk & Evidence | Gossip, Journalism, Rumour, Testimony, Hearsay, Interview, Social Media, Advertising | 8 |
| 13 Built & Moved | Warfare, Strategy, Logistics, Navigation, Surveying, Architecture, Construction, Manufacturing, Transport, Aviation, Maritime, Rail, Traffic | 13 |
| 14 Emergencies & Industry | Emergency Services, Disaster Response, Energy, Utilities, Mining, Forestry, Astronautics | 7 |
| 15 Checks & Standards | Survey Research, Polling, Audit, Compliance, Quality Control, Standards, Certification | 7 |
| **Total** | **128 domains** | **128** |

## 6.2 Classification rules

Domain classification must be deterministic under a pinned ontology and ruleset.

Classification must consider:

- Subject.
- Relation.
- Target.
- Context.
- Task type.

A keyword match alone is insufficient.

If a claim genuinely belongs to more than one domain, the system should split it into separate atomic claims where possible.

If the correct domain remains unclear, the result MUST be `UNRESOLVED_DOMAIN`.

The system must not invent a domain or choose one arbitrarily.

`[BLOCKER B-05]` The classifier's permitted inputs are not yet defined. See section 6.3 for what is already fixed.

## 6.3 Domain assignment `[CHANGED v1.0.1 · proposed]`

**Who classifies and what decides firing.** `[PROPOSED NORMATIVE]`

- ARC ORC assigns each atomic claim its domain and family, using the signed domain registry. The registry classifies.
- The signed domain activation matrix determines which positions fire or are skipped for the assigned domain. The matrix does not classify, and the registry does not decide firing.
- No other component may assign or change a domain or family.

**Timing.** `[PROPOSED NORMATIVE]` Assignment occurs after step 04 (SPLIT) completes and is complete before step 11 begins.

**Placement within that window.** `[DRAFT — requires approval]` Assignment occurs immediately after step 04 and before step 05 begins. This is the earliest point and follows the owner decision "immediately after SPLIT". Steps 05–10 (READ, WORD, DEFINE, NAME, PLACE, PACK) then run after assignment. If the owner decides that assignment must follow step 10 instead, sections 6.3, 15.1 and 15.3 must be revised together. That choice is part of B-05.

**Limit on the classifier.** `[PROPOSED NORMATIVE]` The classifier MUST NOT perform the work of READ, WORD, DEFINE, NAME, PLACE or PACK. It must not parse the claim into subject, relation and target, resolve vocabulary or definitions, identify entities, resolve locations, or build the ten-field record. Any information it uses must be a declared input, and its permitted inputs are not yet defined. `[BLOCKER B-05]`

`[DRAFT — requires approval]` SORT (step 20) classifies information and MUST NOT assign or change a domain or family.

**Outcomes, one per atomic claim:** `[PROPOSED NORMATIVE]`

- `ASSIGNED`: one domain and its family were assigned.
- `HELD_FOR_ADJUDICATION`: the domain is ambiguous or unresolved. The result is `UNRESOLVED_DOMAIN`. Ambiguous claims MUST NOT be guessed.

A held claim:

- MUST keep its identity and its link to the original input.
- MUST NOT enter the domain-controlled middle (steps 11–34).
- MUST remain held until adjudicated.
- MUST NOT be counted as successfully processed and MUST NOT produce VERIFIED1 (section 15.6).

The adjudication authority, the adjudication process, how a decision is recorded and signed, and the effect of a held claim on the run status are not yet defined. `[BLOCKER B-11]`

**Recording.** `[DRAFT — requires approval]` Each assignment is recorded as a controller event in the event chain, attributed to ARC ORC, between the step 04 event and the step 05 event. Controller events are not execution positions and do not change the 41 lifecycle positions in section 15.2. Each event binds:

- Claim identity and content hash.
- Outcome.
- Domain ID and family ID, if assigned.
- Domain registry version and digest.
- Matrix version and digest.
- Classifier identity and version.
- Reason code, if held. `[BLOCKER B-03]`

A missing, invalid or unsigned domain registry or matrix prevents assignment and prevents execution. `[PROPOSED NORMATIVE]`

## 6.4 Domain activation matrix

The machine-readable domain activation matrix is the execution authority. It MUST be signed.

It must contain exactly 128 domain entries.

Each entry must define:

1. Domain ID.
2. Domain name.
3. Family ID.
4. The 24 middle execution positions, steps 11–34.
5. FIRE or SKIP eligibility for each position.
6. Activation conditions.
7. Field scope.
8. Preconditions.
9. Approved skip reason codes, drawn from the approved skip-reason registry.
10. Applicable ruleset and evidence policy.
11. Applicable measurement policy.
12. Matrix version.
13. Canonical digest.
14. Approval identity.
15. Digital signature.

The matrix must not change the fixed execution order.

Steps 01–10 and 35–39 cannot be overridden by the domain matrix.

A missing, incomplete, invalid or unsigned matrix must prevent execution.

The domain list in this document is not a substitute for the signed machine-readable matrix. The matrix does not yet exist. `[BLOCKER B-01]`

---

# 7. Calculation, measurement and reasoning

## 7.1 OPERATE

OPERATE applies one explicitly approved operator.

The initial primitive operators are:

- Addition.
- Subtraction.
- Multiplication.
- Division.

Other operations require separately defined and versioned rules.

## 7.2 CALCULATE

CALCULATE evaluates the approved operation.

It must record:

- Operands.
- Operator.
- Arithmetic model.
- Precision.
- Rounding method.
- Unit metadata.
- Ruleset version.
- Result.

Division by zero, invalid dimensions, unsupported operations and non-finite results must fail closed.

## 7.3 Quantity rules `[CHANGED v1.0.1 · proposed]`

There is no universal non-negative rule for all quantities.

Quantity validation MUST depend on a signed quantity-type registry. The registry defines, for each quantity type: its permitted sign and range, its permitted units, its precision requirements, and its comparison rules.

Examples of the kind of distinction the registry must make:

- Counts are normally non-negative.
- Temperature may be negative.
- Elevation may be negative.
- Financial gains and losses may be signed.
- Probabilities have a defined range.
- Percentages and rates have their own rules.

These examples describe the kind of rule the registry holds. They are not registry content.

A quantity type that is not in the signed registry, a unit that is not approved for its type, or a missing, unsigned or invalid registry MUST produce an unresolved or held result and MUST NOT be accepted. The registry does not yet exist. `[BLOCKER B-02]`

## 7.4 RESULT and OBSERVATION comparison

A comparison method must be selected before the result is assessed.

Permitted methods include:

- Exact equality.
- Approved normalized equality.
- Declared tolerance comparison.
- Measurement interval comparison.
- Formal logical entailment or contradiction.

A tolerance must not be widened after a mismatch is observed.

A match establishes consistency under the selected method. It does not independently prove source authenticity or universal truth.

If OBSERVATION is `UNOBSERVED`, no comparison is made (section 2.2).

## 7.5 Reasoning rules

**DEDUCE** must produce only conclusions that follow from the declared premises and rules.

**INFER** may produce likely or defeasible conclusions. Its result remains MODE 0.

**PREDICT** must produce a MODE 0 prediction. The model, version, inputs, horizon and calibration status must be recorded.

**WHY** may test a declared causal model or intervention. A simulation does not prove real-world causation.

**CONCLUDE** may assemble only conclusions supported by upstream results. Uncertainty and conflict must remain visible.

---

# 8. MODE 0 and MODE 1

There are exactly two record modes.

## 8.1 MODE 0 — Thought

MODE 0 represents information that has not passed the applicable real-world verification process.

Examples include:

- Hypotheses.
- Plans.
- Opinions.
- Predictions.
- Simulations.
- Unverified claims.
- Formal derivations.
- Inferences.

A MODE 0 record is not automatically false.

It is not yet accepted as a verified real-world claim.

## 8.2 MODE 1 — Reality

MODE 1 represents a claim submitted to the applicable real-world evidence and observation process.

A MODE 1 record may be:

- Verified.
- Rejected.
- Unresolved.
- In conflict.

MODE 1 does not mean absolute certainty.

It means the claim has been assessed against real-world evidence under declared rules.

## 8.3 Mode is claim-specific

A domain does not automatically determine the mode.

Examples:

- A mathematical derivation may be PROVED0.
- The existence of a mathematical document may be verified as a real-world claim.
- A prediction remains MODE 0.
- The existence of a report can be verified without verifying the allegation inside it.
- A measured physical event may be MODE 1.
- An engineering proposal remains MODE 0 until separately tested.

## 8.4 No silent promotion

A MODE 0 record must never be edited into MODE 1.

Promotion must create a new record.

The new MODE 1 record must link to the original record where appropriate.

The original record must remain unchanged.

## 8.5 Verdicts `[CHANGED v1.0.1 · proposed]`

There are exactly eight verdicts. A verdict is external metadata bound to a record by SEQUENCE and content hash. It is not a record field and it is not a lifecycle status.

| Mode | Verdict | Meaning |
|---|---|---|
| MODE 0 | SIMULATED0 | Produced by a model or simulation |
| MODE 0 | CONSISTENT0 | Consistent with declared premises |
| MODE 0 | PROVED0 | Formally follows from declared axioms or premises |
| MODE 0 | CONTESTED0 | Has material contrary evidence or conflict |
| MODE 1 | VERIFIED1 | Passed all applicable verification requirements |
| MODE 1 | REJECTED1 | Evidence and rules reject the claim |
| Any | CONFLICT | Conflicts with another identified record |
| Any | UNRESOLVED | Evidence or information is insufficient |

No other string may be used as a verdict. A verdict outside this table MUST be rejected.

A verdict must be applicable to the record's mode as shown. A VERIFIED1 or REJECTED1 verdict MUST NOT be attached to a MODE 0 record. A SIMULATED0, CONSISTENT0, PROVED0 or CONTESTED0 verdict MUST NOT be attached to a MODE 1 record.

PROVED0 is not VERIFIED1. A verdict may change only by appending a new verdict to the metadata history. Earlier verdicts remain retrievable.

## 8.6 Lifecycle statuses `[CHANGED v1.0.1 · proposed]`

Lifecycle statuses are a separate vocabulary from verdicts. They describe the state of a record in its history. They are external metadata. They are not modes, not verdicts, and not record fields.

| Lifecycle status | Meaning |
|---|---|
| UNVERIFIED | `[DRAFT — requires approval]` No verification has been attempted or completed |
| LIKELY | `[DRAFT — requires approval]` A defeasible assessment of probable truth has been recorded; it is not a verdict |
| SUPERSEDED | `[DRAFT — requires approval]` A later record replaces this one for current use; this record is retained |
| WITHDRAWN | `[DRAFT — requires approval]` The originator withdrew the claim; the record is retained |
| REOPENED | `[DRAFT — requires approval]` A previously settled assessment has been reopened |

The names are fixed by v1.0.0. The meanings above are drafted in this revision and are not yet approved. `[BLOCKER B-12]`

A lifecycle status MUST NOT be used as a verdict, and a verdict MUST NOT be used as a lifecycle status.

---

# 9. Seven-gate promotion process

A MODE 0 claim may create a new MODE 1 record only after all seven gates pass.

The gates must be completed in this order.

| Gate | Requirement | Main engine |
|---:|---|---|
| 1 | Evidence exists and can be retrieved | PROVE |
| 2 | Evidence supports or rejects the exact claim | CHECK |
| 3 | Reviewer and source independence requirements pass | CHECK |
| 4 | Quantity, units and measurement requirements pass | CHECK |
| 5 | Cause and record references are valid | LINK |
| 6 | A separate MODE 1 record is created | PACK |
| 7 | The new record is securely committed and verified | LOG |

## 9.1 Gate requirements

### Gate 1 — Evidence

The system must preserve the source artifact.

It must record its source identity, acquisition details and hash.

The evidence MUST be linked to the claim through an evidence-provenance link (section 2.6). The claim's SOURCE field MUST NOT be used as the evidence source.

### Gate 2 — Match

The evidence must be assessed against the exact claim.

The comparison method must be declared before assessment.

### Gate 3 — Independence

The reviewer must be authenticated by a verified digital signature (section 13.3).

The reviewer must not be the original author or evidence producer under the applicable independence policy.

Source independence must be assessed separately from reviewer independence.

### Gate 4 — Amount

The quantity type, unit, sign, precision, uncertainty and range must satisfy the rules in the signed quantity-type registry and the domain rules.

### Gate 5 — Cause

The cause reference must be valid.

A causal claim requires evidence appropriate to that claim. A valid sequence reference alone does not prove causation.

### Gate 6 — New record

The system must create a separate MODE 1 candidate.

The MODE 0 record must remain unchanged.

### Gate 7 — Logged

The new record must be committed atomically.

Its record hash, event chain, receipts, Merkle proofs and required checkpoint must pass verification.

## 9.2 Gates and execution order

The seven gates are a promotion protocol.

They do not change the fixed 39-step firing order.

They may require multiple ARC ORC runs.

A gate receipt must be bound to the exact claim, evidence, candidate and ruleset.

The promotion run must revalidate all required receipts before committing the new record.

An expired, revoked, invalid, mismatched or unverifiable receipt blocks promotion.

A failed gate leaves the original claim in MODE 0.

`[CHANGED v1.0.1 · proposed]` A VERIFIED1 record MUST be created only by a run whose final status is COMPLETE (section 15.6).

---

# 10. Family guidance

The following table gives common examples. It does not automatically assign modes.

| Family | Common MODE 0 claims | Common MODE 1 claims |
|---|---|---|
| Math & Logic | Conjectures and proposed calculations | Existence or content of a proof artifact |
| Physical Science | Hypotheses and predictions | Measurements and observed events |
| Life & Health | Hypotheses and proposed interventions | Properly evidenced observations and tests |
| Measurement & Forensics | Interpretations and reconstructions | Measurements and examined artifacts |
| Law & Order | Allegations and legal theories | Existence and content of authenticated records |
| Money | Forecasts and estimates | Settled and reconciled transactions |
| Engineering & Computing | Designs and predicted behaviour | Results from identified builds and tests |
| Language & Arts | Opinions and interpretations | Exact wording and measurable artifact properties |
| Time & Place | Historical theories | Authenticated documents and physical findings |
| Everyday & Body | Plans and opinions | Directly observed or measured events |
| Mind & Society | Theories and hypotheses | Properly recorded research results |
| Talk & Evidence | Rumours and allegations | Existence of the report or statement itself |
| Built & Moved | Plans and simulations | Verified construction or operating records |
| Emergencies & Industry | Forecasts and scenarios | Authenticated incident records |
| Checks & Standards | Proposed controls | Actual audit, test or certification results |

The existence of a statement does not prove the truth of the statement.

---

# 11. Memory, learning and knowledge

Axi0mPr1me must distinguish four forms of memory.

| Memory type | Purpose | Main engine |
|---|---|---|
| Working memory | State required during the current run | STATE |
| Context memory | Relevant location and provenance context | PLACE, TRACE |
| Long-term memory | Retained, versioned records | LOG, KNOW |
| Derived memory | Indexes, groups and structured relationships | GROUP, INDEX, ARRANGE |

## 11.1 Learning

Learning must create a new version or record.

It must not silently overwrite an earlier record.

A correction must identify:

- The original record.
- The new record.
- The reason for the correction.
- The evidence supporting the change.
- The time and actor responsible.

## 11.2 Forgetting and retention

A retention policy may restrict retrieval or access.

It must not silently rewrite the audit history.

Any legally required deletion or cryptographic-erasure process must be separately authorized, documented and auditable.

## 11.3 Determinism

A deterministic operation must produce the same result when all relevant inputs are identical.

Those inputs include:

- Raw input bytes.
- Input identity.
- Ledger snapshot.
- Sequence allocation.
- Domain registry and matrix.
- Quantity-type registry.
- Engine versions.
- Ruleset.
- Policy.
- Evidence receipts.
- Configuration.
- Relevant clock inputs.
- Execution environment.

Unpinned external data, changing models, random identifiers and mutable state must be treated as explicit inputs.

A model-based operation must not be described as deterministic unless that property has been demonstrated.

---

# 12. Lossless intake and data integrity

## 12.1 Original input

RECEIVE must preserve the exact original bytes before parsing or conversion.

The original artifact must be immutable.

It must have:

- A unique input identity.
- An exact byte length.
- A raw-byte hash.
- An encoding declaration where known.
- An acquisition reference.

## 12.2 Conversion

CONVERT must create a separate derived representation.

It must record:

- Original artifact hash.
- Converted artifact hash.
- Converter identity.
- Converter version.
- Transformation details.
- Verification result.

The original must remain available.

## 12.3 Splitting

SPLIT must preserve the relationship between each child claim and its original input.

Where applicable, it must record:

- Parent artifact hash.
- Child artifact hash.
- Byte offsets.
- Character offsets.
- Split method.
- Splitter version.

A split must not lose or silently alter source content.

## 12.4 Character integrity

For valid Unicode text, the system must preserve the original character sequence.

It must not silently normalize the raw input.

The character-integrity chain must bind:

- Run ID.
- Input ID.
- Character position.
- Code point.
- Exact encoded bytes.
- Previous character hash.
- Current character hash.

Invalid UTF-8 must remain preserved as original bytes.

The system must not invent replacement characters and describe them as original content.

## 12.5 Event integrity

Every ARC event must be included in an ordered hash chain.

Each event must bind:

- Event type.
- Run ID.
- Step number, where applicable.
- Engine identity.
- Engine version.
- Outcome.
- Input and output hashes.
- Relevant log references.
- Policy and matrix versions.
- Previous event hash.

Changing, inserting, deleting or reordering events must cause verification to fail.

## 12.6 Merkle trees

Axi0mPr1me must maintain separate Merkle structures for:

1. Canonical records.
2. Execution events.
3. Source artifacts.
4. Evidence and review receipts.

The tree algorithm must be versioned and documented.

Leaf and internal-node hashes must use distinct prefixes.

The tree structure, child ordering and odd-node handling must be defined.

A Merkle proof establishes inclusion relative to a root.

It does not prove that a claim is true.

## 12.7 Signed checkpoints

A checkpoint must bind:

- Ledger identity.
- Schema and algorithm versions.
- Record sequence range.
- Event range.
- Previous checkpoint hash.
- Event-chain head.
- Character-chain heads.
- Merkle roots.
- ARC close hash.
- Signing key identity.
- Time metadata.

The checkpoint must be digitally signed.

It must be copied to an independently controlled trust anchor.

A hash without a trusted signature and independent anchor does not protect against a privileged attacker rewriting the entire history.

---

# 13. Evidence and reviewer identity

## 13.1 Evidence receipt

An evidence receipt must bind:

- Receipt ID.
- Source artifact hash.
- Claim hash.
- Claim SEQUENCE. `[CHANGED v1.0.1 · proposed]`
- Relevant source passage or data reference.
- Evidence source identity. `[CHANGED v1.0.1 · proposed]` (the origin of the evidence; never the claim's SOURCE field)
- Evidence source location.
- Acquisition method.
- Acquisition time.
- Publication or effective time, where relevant.
- Source authority classification.
- Source independence group.
- Assessment method.
- Assessment result.
- Issuing identity.
- Signing key ID.
- Digital signature.
- Revocation status.

## 13.2 Evidence assessment

The system must not claim general language understanding when it only supports exact text matching or structured-field checks.

Each evidence method must state what it can and cannot establish.

If the method cannot support the claim, the result must be:

- `INSUFFICIENT`; or
- `NEEDS_REVIEW`.

Model-assisted assessment is advisory unless separately qualified and authorized.

## 13.3 Reviewer authentication `[CHANGED v1.0.1 · proposed]`

A reviewer MUST be authenticated by a verified digital signature made with a key listed in the signed key registry. `[BLOCKER B-13]`

The system must check:

1. Identity validity.
2. Key validity.
3. Authorization.
4. Domain scope.
5. Review scope.
6. Separation from the author.
7. Separation from the evidence producer where required.
8. Signature validity.
9. Receipt binding.

A reviewer name, a text label, an identifier string or a hash is NOT authentication and MUST be rejected as such.

## 13.4 Signatures `[CHANGED v1.0.1 · proposed]`

A SHA-256 digest is not a digital signature.

The following MUST carry a verified digital signature. A hash alone is never sufficient:

- Evidence receipts.
- Review receipts.
- The domain registry and the domain activation matrix.
- The quantity-type registry.
- The skip-reason registry.
- The relation vocabulary.
- The key registry.
- The engine binding manifest.
- Checkpoints.
- Approvals required by this document.

The signature scheme must be approved and versioned. Ed25519 is proposed as the initial scheme. `[DRAFT — requires approval]` `[BLOCKER B-15]`

The system must maintain a trusted public-key registry.

It must support key rotation, revocation and historical verification.

## 13.5 Approval authority and key governance `[CHANGED v1.0.1 · proposed]`

This section defines rules and roles. It does not name any trusted identity, key or custodian. Those are owner decisions. `[BLOCKER B-13]` `[BLOCKER B-15]`

**Roles.** `[PROPOSED NORMATIVE]`

- **Approving authority:** approves a registry, manifest or binding for use.
- **Signing authority:** signs an approved artefact with a registered key.
- **Key custodian:** holds control of a private key and the procedure for its use.
- **Independent verifier:** verifies signatures and approvals and holds no signing role for the artefact under verification.

Each role assignment for each artefact class MUST be recorded in the signed key registry, with the identity, scope, start time and end time.

**Approval.** `[PROPOSED NORMATIVE]`

1. Every registry, manifest, binding and matrix required by section 21 needs a recorded approval by its approving authority before use.
2. An approval records: the artefact, version and digest; the approver; the time; and the scope.
3. The author of an artefact MUST NOT be its only approver.
4. An approval or signature granted by an AI assistant, tool or automated process without a registered human or organisational authority is invalid.

**Key custody.** `[PROPOSED NORMATIVE]`

1. A private key MUST NOT be stored in the repository, the ledger, logs, specifications, prompts or chat.
2. The key registry records custody metadata (custodian, class of storage, and purpose), never secret material.
3. A key is used only within its registered scope.

**Key states.** A key is in exactly one state at a time: `ACTIVE`, `ROTATED`, `REVOKED` or `EXPIRED`. State changes are appended to the key registry with an effective time and reason. `[PROPOSED NORMATIVE]`

**Rotation.** `[PROPOSED NORMATIVE]` A new key is registered by a signed registry update before the old key is retired. Signatures made under a rotated key remain verifiable under its historical state. The length of any overlap period is an owner decision. `[BLOCKER B-13]`

**Revocation.** `[PROPOSED NORMATIVE]`

1. A revocation is a signed, appended record with an effective time and a reason.
2. An artefact signed before the effective time remains historically verifiable as valid at its time of signing.
3. A signature made after the effective time fails verification.
4. Where a key is declared compromised, the affected artefacts MUST be flagged and re-approved before further use. How the start of a compromise window is determined is an owner decision. `[BLOCKER B-13]`

**Replacement.** `[PROPOSED NORMATIVE]` A registry, manifest or binding is replaced only by a new version that is approved and signed, that references the digest of the version it replaces, and that records the reason. Previous versions remain retrievable. A run is bound to the exact version digests it used.

**Historical verification.** `[PROPOSED NORMATIVE]` A verifier evaluates a signature against the key and approval state at the time of signing, established from a trusted time source or an anchored checkpoint. It does not rely only on current state.

**Root of trust.** `[PROPOSED NORMATIVE]` The first key registry cannot validate itself. Its root of trust MUST be established by an owner decision made outside the system, and the independent anchor mechanism MUST be approved. `[BLOCKER B-15]`

---

# 14. Security requirements

Axi0mPr1me must protect against:

- Accidental data corruption.
- Unauthorized record changes.
- Unauthorized promotion.
- Replay attacks.
- Invalid receipts.
- Partial writes.
- Duplicate sequence allocation.
- Forged execution results.
- Missing execution events.
- Silent history replacement.
- Unauthorized actions.
- Untrusted input.

Required controls:

1. Authentication for operators, reviewers and signing authorities.
2. Authorization based on least privilege.
3. Separation of duties.
4. Signed evidence and review receipts.
5. Replay prevention.
6. Append-only record history.
7. Hash-chain and Merkle verification.
8. Independent signed checkpoints.
9. Cross-platform locking and transactional writes.
10. Encryption in transit and at rest where required.
11. Safe input parsing and path confinement.
12. Auditable state-changing operations.
13. Verified backup and recovery.
14. Fail-closed handling of invalid evidence and integrity checks.

Axi0mPr1me must not claim absolute tamper-proof security.

Its security claims must identify the threat model, trust assumptions and residual risks.

---

# 15. ARC ORC — master execution controller

ARC ORC controls every canonical execution run.

It is not an additional firing engine.

It is responsible for enforcing the 39-step execution contract.

## 15.1 ARC ORC responsibilities `[CHANGED v1.0.1 · proposed]`

ARC ORC must:

1. Validate the run request.
2. Validate the input identity and hash.
3. Validate that every required registry and manifest in section 21 is present, signed, valid and matches its pinned digest.
4. Validate the canonical engine registry.
5. Validate the engine binding manifest.
6. Allocate a unique run ID.
7. Persist ARC_OPEN and read it back.
8. Dispatch steps 01–04 in order.
9. Assign a domain and family to each atomic claim after step 04 and before step 11, using the signed domain registry (section 6.3). The matrix then determines firing and skipping. Hold ambiguous claims for adjudication. The classifier must not perform the work of READ, WORD, DEFINE, NAME, PLACE or PACK.
10. Validate the record mode of each claim.
11. Dispatch steps 05–39 in order.
12. Record every step outcome.
13. Prevent unauthorized engine execution.
14. Stop execution after a mandatory failure.
15. Record remaining positions as ABORTED.
16. Verify all records, logs and receipts.
17. Re-read persisted data.
18. Perform close-integrity verification (section 15.7A) and then execution-outcome evaluation (section 15.7B), in that order.
19. Persist ARC_CLOSE_AND_VERIFY.
20. Read back and verify the close event.
21. Return a status derived from persisted evidence.
22. Propagate every failure (section 15.8).

ARC ORC must not accept an arbitrary caller-supplied plan as a replacement for the canonical execution order.

## 15.2 Required lifecycle

Every run must have exactly 41 top-level lifecycle positions:

- One `ARC_OPEN`.
- Thirty-nine ordered step positions.
- One `ARC_CLOSE_AND_VERIFY`.

The 39 step positions must contain steps 01 through 39 exactly once.

A skipped, failed or aborted step must still have its own event.

No step may be silently omitted.

Controller events, such as domain assignment (section 6.3), are not lifecycle positions. They are additional events in the event chain and do not change the count of 41.

## 15.3 ARC_OPEN `[CHANGED v1.0.1 · proposed]`

ARC_OPEN must bind:

- Run ID.
- Input ID.
- Raw input hash.
- Idempotency key.
- Matrix version and digest.
- Domain registry version and digest.
- Quantity-type registry version and digest.
- Skip-reason registry version and digest.
- Relation vocabulary version and digest.
- Key registry version and digest.
- Engine binding manifest version and digest.
- Schema version.
- Engine registry digest.
- Ruleset and policy versions.
- Sequence allocation context.
- Previous checkpoint reference.
- ARC controller version.

ARC_OPEN no longer binds a single domain or family, because domains are assigned per atomic claim after step 04.

The event must be persisted and read back before engine dispatch begins.

## 15.4 Step event

Every step event must bind:

- Step number.
- Engine ID.
- Engine name.
- Implementation identity.
- Implementation version.
- Activation decision.
- Outcome.
- Reason code, where required, from the approved skip-reason registry.
- Field scope.
- Input hash.
- Output hash.
- Before-state hash.
- After-state hash.
- Engine log references.
- Previous event hash.
- Current event hash.

Step number and engine ID MUST both be recorded and MUST NOT be conflated. For steps 11–34, how per-claim decisions appear in the step event is not yet defined. `[BLOCKER B-10]`

## 15.5 ARC_CLOSE_AND_VERIFY

The close event must bind:

- All 39 step outcomes.
- Fired count.
- Skipped count.
- Failed count.
- Aborted count.
- Held-claim count and identities.
- Final run status.
- Final state hash.
- Engine log references.
- Ledger head.
- Character-chain heads.
- Event-chain head.
- Merkle roots.
- Receipt verification results.
- Checkpoint signature.
- Independent anchor reference.
- Close-integrity result (section 15.7A).
- Execution-outcome evaluation result (section 15.7B).
- Final verification result.

The close status must be derived from persisted evidence.

An in-memory success flag is not sufficient.

## 15.6 Close integrity, outcome evaluation and run status `[CHANGED v1.0.1 · proposed]`

Run status is derived in two separate stages, in this order. They answer different questions. `[PROPOSED NORMATIVE]`

**Stage 1 — close-integrity verification (section 15.7A).** Question: can the persisted record of this run be trusted? The result is one of:

- `CLOSE_TRUSTWORTHY`: a close event exists, has been persisted and read back, and every integrity check passed.
- `CLOSE_UNTRUSTWORTHY`: a close event exists, but at least one integrity check failed.
- `CLOSE_ABSENT`: no close event exists, or it was not read back.

**Stage 2 — execution-outcome evaluation (section 15.7B).** Question: what happened in the run? It is performed only on a `CLOSE_TRUSTWORTHY` run. It evaluates step outcomes against the approved criticality table, and it evaluates held claims.

Statuses are derived from persisted evidence. They MUST NOT be taken from an in-memory flag or from the run's own claim about itself.

A trustworthy record of a failed run (FAILED) is different from a missing or untrustworthy close (UNSEALED). A failed integrity check is never reported as an ordinary execution failure.

| Status | Precise meaning |
|---|---|
| COMPLETE | Stage 1 result is `CLOSE_TRUSTWORTHY`, and in stage 2 all 39 positions have exactly one outcome in order, every outcome is FIRED or an approved SKIPPED_*, and no position is FAILED or ABORTED. The effect of held claims is not yet defined. `[BLOCKER B-11]` |
| PARTIAL | Stage 1 result is `CLOSE_TRUSTWORTHY`, and in stage 2 no mandatory position is FAILED or ABORTED and at least one non-mandatory position has outcome FAILED. Which positions are mandatory is decided only by the approved criticality table. `[BLOCKER B-08]` |
| FAILED | Stage 1 result is `CLOSE_TRUSTWORTHY`, and in stage 2 at least one mandatory position is FAILED or ABORTED. The close records the failure and its evidence. |
| UNSEALED | Stage 1 result is `CLOSE_UNTRUSTWORTHY` or `CLOSE_ABSENT`. This includes interruption and crash. The run's outcome is unknown. Its persisted events and the integrity-failure evidence are retained. It is never treated as success. |
| NO_MUTATION | `[DRAFT — requires approval]` See below. |

**Blocked derivation.** `[PROPOSED NORMATIVE]` While B-08 is open, PARTIAL and FAILED cannot be derived, because the set of mandatory positions does not exist. Execution is already blocked by section 21, so no status may be derived from a guessed criticality assignment.

**Held claims.** `[PROPOSED NORMATIVE]` A held claim:

- Is never counted as successfully processed.
- Cannot produce a VERIFIED1 record.
- Must be listed in the close event with its identity.

How a held claim changes the run status is not yet defined. `[BLOCKER B-11]` `[DRAFT — requires approval]` Interim fail-closed rule: until B-11 is approved, an implementation MUST NOT report COMPLETE for a run that contains a held claim.

**NO_MUTATION.** `[DRAFT — requires approval]` NO_MUTATION is a draft run status. Its lifecycle position, its relationship to the 39 step positions, and whether it counts as success are not decided. `[BLOCKER B-12]` Until approved: it MUST NOT be reported as COMPLETE or as a successful run, and it cannot create a VERIFIED1 record. Drafted meaning, subject to approval: the run was authorised as non-mutating and, as verified from persisted state, committed no records, verdicts, receipts or checkpoints. Its ARC events are still persisted.

**Rules.** `[PROPOSED NORMATIVE]`

1. Only a COMPLETE run may create a VERIFIED1 record.
2. A PARTIAL, FAILED, UNSEALED or NO_MUTATION run cannot create a VERIFIED1 record.
3. An UNSEALED run cannot be treated as successful.
4. A FAILED run must retain its failure evidence.
5. A status may be changed only by appending a new verified close or recovery record. Earlier evidence remains retrievable.

## 15.7 Close verification `[CHANGED v1.0.1 · proposed]`

Before writing a close event, ARC ORC performs 15.7A first and then 15.7B. `[PROPOSED NORMATIVE]`

### 15.7A Close-integrity verification

These checks determine whether the close, and the persisted record behind it, can be trusted. A failure here yields `CLOSE_UNTRUSTWORTHY`, or `CLOSE_ABSENT` if no close can be written.

1. ARC_OPEN was persisted and read back.
2. The exact 39 ordered step positions are present, each exactly once.
3. Engine identity and implementation bindings match the signed binding manifest.
4. Engine log ownership is correct.
5. Input and output hashes match.
6. Record integrity.
7. Character integrity.
8. Event-chain integrity.
9. Merkle proofs.
10. Evidence and receipt signatures verify.
11. A domain-assignment controller event exists for every atomic claim.
12. The signed checkpoint and external anchor verify.
13. The close event itself was persisted, read back and verified.

### 15.7B Execution-outcome evaluation

These checks determine what happened. They are evaluated only when stage 1 is `CLOSE_TRUSTWORTHY`.

1. Step outcomes against the approved criticality table. `[BLOCKER B-08]`
2. Skip reasons against the approved skip-reason registry. `[BLOCKER B-03]`
3. Held claims and their listing in the close event. `[BLOCKER B-11]`
4. Reviewer identity and authorization, and receipt expiry and revocation, where promotion gates were evaluated.
5. Final run-status derivation (section 15.6).

A close event with status COMPLETE or PARTIAL may be written only when 15.7A passes and 15.7B supports that status. A close event with status FAILED records the failing outcomes. When 15.7A fails, the run is UNSEALED and the integrity-failure evidence is retained.

## 15.8 Failure propagation `[CHANGED v1.0.1 · proposed]`

`[PROPOSED NORMATIVE]`

1. An error or exception raised while computing, persisting, reading back or verifying ARC_CLOSE_AND_VERIFY, or while sealing, MUST NOT be swallowed, ignored or converted to success.
2. If such a failure occurs, the run's status MUST NOT be COMPLETE or PARTIAL. If the close can still be persisted, read back and verified as trustworthy, the status is FAILED. Otherwise it is UNSEALED.
3. The failure MUST be recorded with an error code from section 16 and MUST be returned or raised to the caller in a form the caller cannot mistake for success.
4. The same rule applies to engine exceptions, log-write failures and integrity-check exceptions.
5. A handler that records a close or seal failure and then reports success is non-conformant.
6. `[DRAFT — requires approval]` If the failure itself cannot be recorded, the run is UNSEALED and the controller MUST fail loudly (a raised error and a non-zero exit status where the platform provides one).

---

# 16. Error and state model

Every engine must define:

- Engine identity.
- Engine version.
- Input schema.
- Output schema.
- Preconditions.
- Postconditions.
- Field scope.
- State transition.
- Side effects.
- Error codes.
- Determinism classification.
- Evidence requirements.

Unknown or undeclared side effects are prohibited.

An engine must not read unpinned mutable state without recording its identity or version.

## 16.1 Minimum error catalogue

| Error code | Meaning |
|---|---|
| INPUT_EMPTY | No input supplied |
| INPUT_ENCODING_INVALID | Input encoding is invalid |
| LOSSLESS_CHECK_FAILED | Original data integrity failed |
| DOMAIN_UNKNOWN | Domain is not recognized |
| DOMAIN_AMBIGUOUS | Domain cannot be resolved |
| FAMILY_MISMATCH | Domain and family conflict |
| MATRIX_MISSING | Required matrix is missing |
| MATRIX_INVALID | Matrix validation failed |
| MATRIX_SIGNATURE_INVALID | Matrix signature failed |
| ENGINE_BINDING_MISSING | Engine binding is missing |
| ENGINE_BINDING_DUPLICATE | Duplicate engine binding exists |
| ENGINE_ID_MISMATCH | Engine identity does not match |
| ENGINE_VERSION_UNPINNED | Implementation version is not pinned |
| STEP_OUT_OF_ORDER | Step order is invalid |
| STEP_DUPLICATE | Step is duplicated |
| STEP_MISSING | Required step is missing |
| STEP_PRECONDITION_FAILED | Step preconditions failed |
| FIELD_COUNT_INVALID | Record does not contain exactly ten fields |
| FIELD_VALUE_INVALID | Field value is invalid |
| RELATION_UNKNOWN | Relation is not approved |
| SEQUENCE_NOT_MONOTONIC | SEQUENCE is not strictly greater than every earlier committed SEQUENCE |
| CAUSE_NOT_EARLIER | Cause does not reference an earlier record |
| CAUSE_NOT_FOUND | Cause record does not exist |
| QUANTITY_TYPE_UNKNOWN | Quantity type is not in the signed registry |
| UNIT_MISMATCH | Units are incompatible |
| DIVISION_BY_ZERO | Division by zero attempted |
| CALCULATION_NON_FINITE | Calculation produced a non-finite result |
| MEASUREMENT_TOLERANCE_UNDECLARED | Required tolerance was not declared |
| EVIDENCE_MISSING | Required evidence is missing |
| EVIDENCE_HASH_MISMATCH | Evidence hash does not match |
| EVIDENCE_SIGNATURE_INVALID | Evidence signature is invalid |
| EVIDENCE_STALE | Evidence is outside its validity period |
| EVIDENCE_METHOD_UNSUPPORTED | Evidence method cannot support the claim |
| EVIDENCE_NOT_SUPPORTING | Evidence does not support the claim |
| REVIEWER_UNAUTHENTICATED | Reviewer identity is not authenticated |
| REVIEWER_NOT_INDEPENDENT | Reviewer independence requirements failed |
| REVIEWER_SCOPE_INVALID | Reviewer lacks the required scope |
| RECEIPT_REPLAYED | Receipt has been reused improperly |
| RECEIPT_REVOKED | Receipt has been revoked |
| LOG_MISSING | Required log is missing |
| LOG_HASH_MISMATCH | Log integrity failed |
| CHARACTER_CHAIN_MISMATCH | Character chain verification failed |
| EVENT_CHAIN_MISMATCH | Event chain verification failed |
| MERKLE_PROOF_INVALID | Merkle proof is invalid |
| CHECKPOINT_SIGNATURE_INVALID | Checkpoint signature is invalid |
| EXTERNAL_ANCHOR_MISSING | Required independent anchor is missing |
| ARC_CLOSE_MISMATCH | Close event does not match persisted execution |
| ARC_SEAL_READBACK_FAILED | Close event read-back failed |
| ARC_UNSEALED | Run has no valid close event |
| PROMOTION_GATE_FAILED | A promotion gate failed |
| IDEMPOTENCY_CONFLICT | Same idempotency key used with different input |

### Codes added in v1.0.1 `[DRAFT — requires approval]`

| Error code | Meaning |
|---|---|
| RECORD_TYPE_UNKNOWN | Record type is not in the approved registry |
| SKIP_REASON_UNAPPROVED | Skip reason is absent from, or not permitted by, the approved registry |
| REGISTRY_MISSING | A required registry or manifest is missing |
| REGISTRY_SIGNATURE_INVALID | A required registry or manifest signature failed |
| DOMAIN_HELD | Claim is held for adjudication (UNRESOLVED_DOMAIN) |
| EVIDENCE_LINK_MISSING | A claim has no evidence-provenance link where one is required |
| SOURCE_USED_AS_EVIDENCE | The claim's SOURCE field was used as evidence provenance |
| VERDICT_INVALID | Verdict is not in the eight-verdict vocabulary |
| VERDICT_MODE_MISMATCH | Verdict is not applicable to the record's mode |
| OBSERVATION_SENTINEL_INVALID | Observation sentinel or zero was misused or conflated |
| SIGNATURE_REQUIRED | A hash or name was supplied where a verified signature is required |
| STATUS_NOT_DERIVED | A run status was not derived from persisted evidence |
| EVIDENCE_LINK_INVALID | An evidence link failed verification (section 2.6) |
| EVIDENCE_LINK_BINDING_MISMATCH | Claim hash or SEQUENCE in the link does not match the claim or the receipt |
| CLOSE_INTEGRITY_FAILED | Close-integrity verification (section 15.7A) failed |
| CRITICALITY_TABLE_MISSING | The approved step criticality table is missing, so status cannot be derived |
| HELD_CLAIM_COUNTED_SUCCESS | A held claim was counted as successfully processed |
| APPROVAL_MISSING | A required approval record is missing or invalid (section 13.5) |
| KEY_REVOKED_OR_UNAUTHORIZED | A signature used a revoked, expired or unauthorized key |

The error catalogue must be versioned.

An unknown error code must fail closed as an engine contract violation.

---

# 17. Engine implementation binding

The canonical 39 engines must each have exactly one approved implementation binding.

The binding manifest is the authoritative link between canonical engine identities and software implementations. It MUST be signed. It does not yet exist. `[BLOCKER B-14]`

It must define:

- Canonical engine ID.
- Canonical engine name.
- Execution position.
- Whether the position is mandatory. `[BLOCKER B-08]`
- Implementation identity.
- Implementation version.
- Adapter identity, if used.
- Input contract.
- Output contract.
- Field scope.
- Preconditions.
- Postconditions.
- Required tests.
- Binding approval.
- Manifest version.
- Manifest digest.
- Digital signature.

## 17.1 Binding rules

1. Every canonical engine must have a valid binding.
2. No canonical engine may be missing.
3. No canonical ID may be duplicated.
4. No engine may execute under another engine's identity.
5. Supporting classes must not create additional firing positions.
6. A binding change requires a new signed manifest.
7. A changed binding requires regression testing.
8. A proposed binding is not a verified binding.
9. `[CHANGED v1.0.1 · proposed]` The binding records engine ID and execution position as separate values.

## 17.2 Qualification

A binding is not qualified merely because a class exists.

It must pass:

- Identity checks.
- Instantiation checks.
- Input contract tests.
- Output contract tests.
- Preconditions and postconditions.
- Failure tests.
- Integration tests.
- Actual ARC dispatch tests.
- Persistence and read-back tests.

The system must report untested bindings as `NOT_TESTED`.

It must not describe the 39 engines as connected until the full binding and dispatch tests pass.

---

# 18. Mandatory acceptance tests

The implementation is not release-ready until the following tests pass against the actual runtime and persistence layer.

Mocks may be used for unit tests.

Mocks alone cannot prove production integration.

Tests marked `[CHANGED v1.0.1 · proposed]` are new or changed in this revision.

## 18.1 Registry tests

1. Exactly 39 canonical engine identities exist.
2. Every identity has one approved implementation binding.
3. Every implementation resolves from the live registry.
4. No canonical ID is duplicated.
5. Missing or stale bindings fail closed.
6. Supporting classes do not execute as additional canonical steps.
7. ARC_OPEN records the validated registry digest.
8. `[CHANGED v1.0.1 · proposed]` A missing, unsigned or invalid domain registry, matrix, quantity-type registry, skip-reason registry, relation vocabulary, key registry or binding manifest prevents execution.
9. `[CHANGED v1.0.1 · proposed]` No component substitutes a default or generated registry when one is missing.
10. `[CHANGED v1.0.1 · proposed]` Engine ID and step number are stored and tested as separate values, and a test fails if code assumes they are equal.

## 18.2 Lifecycle tests

1. A normal run records ARC_OPEN.
2. It records exactly 39 ordered step positions.
3. It records ARC_CLOSE_AND_VERIFY.
4. Every step has one outcome.
5. The fixed head and tail remain in their assigned positions.
6. Domain skips retain their original positions.
7. A skipped step records an approved reason from the registry.
8. A mandatory failure produces FAILED.
9. Remaining positions become ABORTED.
10. Missing, duplicated, reordered or extra steps prevent sealing.
11. Foreign logs are rejected.
12. An in-memory success flag cannot override persisted failure.
13. Corrupt events prevent successful closure.
14. Crash recovery cannot create a phantom successful run.
15. `[CHANGED v1.0.1 · proposed]` An exception during close or seal is not swallowed and the run is not reported COMPLETE or PARTIAL.
16. `[CHANGED v1.0.1 · proposed]` A run with no valid close event is UNSEALED.
17. `[CHANGED v1.0.1 · proposed]` A skip with a code absent from the approved registry is rejected.
18. `[CHANGED v1.0.1 · proposed]` Domain assignment occurs after step 04 and before step 11, once per atomic claim, and is recorded as a controller event.
19. `[CHANGED v1.0.1 · proposed]` An ambiguous claim is held for adjudication, is not guessed, and does not enter steps 11–34.
20. `[CHANGED v1.0.1 · proposed]` No component other than ARC ORC assigns or changes a domain.
21. `[CHANGED v1.0.1 · proposed]` The domain classifier does not perform the work of READ, WORD, DEFINE, NAME, PLACE or PACK.
22. `[CHANGED v1.0.1 · proposed]` The domain registry classifies and the activation matrix decides firing. Neither performs the other's function.
23. `[CHANGED v1.0.1 · proposed]` All 39 position identities are present in every run, whether or not the position fires.
24. `[CHANGED v1.0.1 · proposed]` A close that fails an integrity check yields UNSEALED, not FAILED. A trustworthy close of a run with a mandatory failure yields FAILED.
25. `[CHANGED v1.0.1 · proposed]` Close-integrity verification runs before execution-outcome evaluation.
26. `[CHANGED v1.0.1 · proposed]` Without an approved criticality table, no PARTIAL or FAILED status is derived.
27. `[CHANGED v1.0.1 · proposed]` A held claim is never counted as successfully processed and never produces VERIFIED1. A run containing a held claim is not reported COMPLETE while B-11 is open.
28. `[CHANGED v1.0.1 · proposed]` NO_MUTATION is never reported as COMPLETE or as success.

## 18.3 Record and mode tests

1. Exactly ten fields are accepted.
2. Missing fields are rejected.
3. Additional fields are rejected.
4. Duplicate fields are rejected.
5. `[CHANGED v1.0.1 · proposed]` SEQUENCE values for committed records are unique and strictly increasing in both modes.
6. `[CHANGED v1.0.1 · proposed]` A gap in SEQUENCE is accepted. A repeated or non-increasing SEQUENCE is rejected.
7. CAUSE references only an earlier existing record or NONE.
8. MODE accepts only integer 0 or 1.
9. `[CHANGED v1.0.1 · proposed]` Numeric zero in OBSERVATION is accepted as an observed value and is distinct from UNOBSERVED.
10. `[CHANGED v1.0.1 · proposed]` Quantity validity is decided by the signed quantity-type registry. Signed values are accepted where the registered type permits them, and invalid negative values are rejected where it does not.
11. `[CHANGED v1.0.1 · proposed]` An unregistered quantity type is not accepted.
12. Unit mismatches are rejected.
13. Undefined tolerances are rejected.
14. Non-finite calculations are rejected.
15. Post-hoc tolerance changes are rejected.
16. MODE 0 records cannot be edited into MODE 1.
17. Promotion requires all seven gates.
18. Invalid or revoked receipts block promotion.
19. A report's existence is not treated as proof of its allegations.
20. PROVED0 is not automatically VERIFIED1.
21. `[CHANGED v1.0.1 · proposed]` In a CLAIM record SOURCE is the subject, RELATION the predicate and TARGET the object.
22. `[CHANGED v1.0.1 · proposed]` A claim's SOURCE is never accepted as its evidence source. Evidence enters only through an explicit evidence-provenance link.
23. `[CHANGED v1.0.1 · proposed]` A record whose type is not in the approved record-type registry is rejected.
24. `[CHANGED v1.0.1 · proposed]` Only the eight verdicts are accepted. Lifecycle statuses are rejected as verdicts. A verdict that does not match the record's mode is rejected.
25. `[CHANGED v1.0.1 · proposed]` A PARTIAL, FAILED, UNSEALED or NO_MUTATION run cannot create a VERIFIED1 record.
26. `[CHANGED v1.0.1 · proposed]` An evidence link has an immutable identity. Editing or deleting a link is rejected, and a replacement is an appended link or revocation.
27. `[CHANGED v1.0.1 · proposed]` A link whose claim hash, SEQUENCE or receipt hash does not match is rejected.
28. `[CHANGED v1.0.1 · proposed]` A link to an expired, revoked or unsigned receipt is rejected.

## 18.4 Integrity and security tests

1. Original input bytes survive intake.
2. Conversion preserves the original.
3. Byte corruption is detected.
4. Character insertion is detected.
5. Character deletion is detected.
6. Character substitution is detected.
7. Character reordering is detected.
8. Line-ending changes are detected.
9. Event insertion is detected.
10. Event deletion is detected.
11. Event reordering is detected.
12. Merkle inclusion proofs verify.
13. Forged hash-only receipts are rejected.
14. Invalid reviewer signatures are rejected.
15. Unauthorized reviewers are rejected.
16. Author self-approval is rejected.
17. Full-history replacement is detected against an independent signed checkpoint.
18. Concurrent writers cannot duplicate sequence numbers.
19. Partial writes cannot create successful records.
20. Key rotation and revocation are tested.
21. `[CHANGED v1.0.1 · proposed]` A reviewer identified only by a name or label is rejected.
22. `[CHANGED v1.0.1 · proposed]` An unsigned registry or manifest is rejected.
23. `[CHANGED v1.0.1 · proposed]` A signature or approval made by an AI assistant, tool or unregistered identity is rejected.
24. `[CHANGED v1.0.1 · proposed]` A signature made after its key's revocation time fails. A signature made before it verifies historically.
25. `[CHANGED v1.0.1 · proposed]` A replaced registry or manifest keeps its earlier version retrievable and runs remain bound to the digest they used.
26. `[CHANGED v1.0.1 · proposed]` No private key material appears in the repository, ledger or logs.

## 18.5 Platform tests

The supported operating systems must be declared.

For each supported operating system:

1. Interprocess locking must work.
2. Sequence allocation must be safe.
3. Concurrent writes must be serialized.
4. Durable writes must be verified.
5. Crash recovery must be tested.
6. Read-back verification must work.

If a platform cannot satisfy these requirements, it must be blocked from production use.

## 18.6 Acceptance evidence

Every acceptance run must retain:

- Source commit SHA.
- Build identity.
- Environment details.
- Registry digest.
- Matrix digest.
- Ruleset versions.
- Test names and outcomes.
- Raw test output.
- Failure details.
- Artifact hashes.
- Independent review result.

A test count is not sufficient evidence.

The implementation must demonstrate that the required behaviours were actually tested.

---

# 19. Project identity and migration (PROPOSED RULES ONLY)

**This section authorises nothing.** No repository change, commit, rename, file move, deletion or migration is authorised by this document or by its review. Each such action requires separate explicit approval.

## 19.1 Proposed sole identity

The proposed sole canonical project identity is:

**Axi0mPr1me**

Existing names, including repository and package names, remain unchanged until a rename is separately approved.

Historical project names may appear in migration evidence where necessary to identify an original source.

## 19.2 Migration principle

All existing project repositories and files are migration sources.

The existence of a file in a source repository does not automatically make it authoritative.

Each source item must be classified before migration.

## 19.3 Migration classifications

Every discovered file must receive one of these classifications:

- `CANONICAL`: approved current file.
- `MIGRATION_INPUT`: source material awaiting review.
- `HISTORICAL`: retained for provenance or recovery.
- `DUPLICATE`: identical content already represented elsewhere.
- `DIVERGENT`: similar purpose but different content.
- `OBSOLETE`: superseded and no longer required.
- `UNRESOLVED`: classification not established.

No file may be deleted or overwritten merely because another file has the same name.

A matching hash proves byte identity, not that a file is the correct canonical version.

## 19.3A Inventory scope and definitions `[CHANGED v1.0.1 · proposed]`

These definitions are proposed so that migration completeness can be checked objectively. The list of inventory roots and any exclusion rules are owner decisions and are not defined here. `[DRAFT — requires approval]`

- **Inventory root:** a directory, repository or storage location declared in the approved migration manifest. Nothing outside a declared root is inventoried or claimed complete.
- **Relevant file:** every file under an inventory root, unless it is excluded by an exclusion rule that is listed in the approved migration manifest and approved by the owner. No file is excluded by default and none is excluded by assumption. `[PROPOSED NORMATIVE]`
- **Active project file:** a relevant file whose classification is `CANONICAL`, `MIGRATION_INPUT` or `UNRESOLVED`. A file classified `HISTORICAL`, `DUPLICATE` or `OBSOLETE` is not active, and `DIVERGENT` is active until the divergence is resolved or explicitly retained. `[PROPOSED NORMATIVE]`
- **Inventory manifest:** a list, for every relevant file, of its path, size, SHA-256, classification, and, where under Git, its repository, branch and commit identity. `[PROPOSED NORMATIVE]`

## 19.4 Migration requirements

The migration process must:

1. Inventory all source repositories.
2. Record branch and commit identities.
3. Inventory tracked and untracked files.
4. Identify files outside Git.
5. Calculate file hashes.
6. Identify exact duplicates.
7. Identify divergent versions.
8. Identify missing references and dependencies.
9. Classify every file.
10. Establish the approved destination.
11. Preserve required historical evidence.
12. Verify copied file hashes.
13. Verify repository structure.
14. Verify that required files are under Git control.
15. Produce a migration report.

No destructive migration action may occur without explicit approval.

## 19.5 Proposed single canonical repository

The proposal is that Axi0mPr1me be the only permanent project repository. Its structure must be documented and controlled, and it must include the authoritative master specification and its version history.

## 19.6 Naming

New canonical files would use Axi0mPr1me naming once a rename is approved. Legacy names may be retained in historical records, migration manifests and compatibility references.

## 19.7 Migration completion `[CHANGED v1.0.1 · proposed]`

`[PROPOSED NORMATIVE]` Migration is complete only when all of the following are verified:

1. Every declared inventory root has been inventoried, and the inventory manifest lists every relevant file.
2. An independent re-enumeration of each root, by a different person or tool from the one that produced the manifest, yields the same set of relevant files. The count and a digest over the sorted list of paths and hashes match the manifest.
3. Every relevant file has exactly one classification, and none is `UNRESOLVED` unless that deferral is recorded and approved.
4. Every active project file is inside the approved repository structure with a matching SHA-256, or has a recorded and approved disposition.
5. Every branch and commit of every source repository is accounted for. Each branch tip is recorded, and an unmerged branch is retained as `HISTORICAL` and not deleted.
6. Every unreadable, denied or error path is listed, and none is silently skipped.
7. Symbolic links and reparse points are recorded and not silently followed.
8. Divergent versions are resolved or explicitly retained with a recorded reason.
9. Required historical evidence is preserved.
10. The resulting repository passes its acceptance checks.
11. The migration report is bound to the inventory manifest by digest.

An inventory that fails any item must be reported as `PARTIAL`, not complete.

---

# 20. Versioning and change control

The specification is versioned.

Changes to the following require formal review:

- Record fields and record types.
- Field types.
- Engine identities.
- Engine responsibilities.
- Firing order.
- Domain list.
- Family membership.
- Activation matrix.
- Modes, verdicts and lifecycle statuses.
- Promotion gates.
- Evidence methods.
- Security algorithms.
- ARC lifecycle and run statuses.
- Required registries.
- Migration rules.

## 20.1 Change requirements

Every approved change must record:

1. Change ID.
2. Previous version.
3. New version.
4. Reason.
5. Exact change.
6. Affected requirements.
7. Compatibility impact.
8. Migration impact.
9. Required tests.
10. Approval identity.

## 20.2 Historical preservation

A new specification version must not silently replace the historical version.

Previous approved versions must remain identifiable and retrievable.

A change must not make historical records appear to have been created under a newer specification.

## 20.3 Release status

The specification may be approved before the implementation is release-ready.

These are separate decisions.

Specification approval means the requirements have been accepted.

Implementation qualification means the software has demonstrated compliance.

One must not be reported as the other.

## 20.4 Approval path for this revision `[CHANGED v1.0.1 · proposed]`

v1.0.0 is the revision baseline. It is not an approved authority.

v1.0.1 corrects the defects identified in review. It remains PROPOSED until the document owner approves it. Items marked `[DRAFT — requires approval]` and every blocker in section 22 must be resolved or explicitly deferred before approval.

---

# 21. Execution preconditions `[CHANGED v1.0.1 · proposed]`

A run MUST NOT start unless every artefact marked "Blocks execution: YES" in Appendix B is present, readable, schema-valid, signed with a verified signature, and matches the digest pinned by the run.

If any is missing, unsigned, invalid or mismatched, the controller MUST refuse to start, record the refusal with the relevant error code (for example `REGISTRY_MISSING` or `MATRIX_MISSING`), and MUST NOT substitute a default, a guess, a generated stand-in or an earlier version.

No tool, engineer or AI assistant may create the content of a blocked registry on the owner's behalf and treat it as approved. A draft may be proposed for approval, and it remains a draft until approved and signed.

---

# 22. Blocker register `[CHANGED v1.0.1 · proposed]`

Every blocker is OPEN in this revision. Nothing below has been defined, approved or implemented.

| ID | Blocker | What is needed to close it |
|---|---|---|
| B-01 | Signed domain registry and signed 128 × 24 domain activation matrix | Content for all 128 domains and 24 middle positions, field scope, preconditions, signing key, approval |
| B-02 | Signed quantity-type registry | Quantity types with sign, range, units, precision and comparison rules; signing; approval |
| B-03 | Skip-reason registry | Reason codes, which outcome and position each is permitted for, signing, approval. Also needed for held-claim reasons |
| B-04 | Relation vocabulary | Versioned, signed list of approved predicate tokens |
| B-05 | Domain classifier definition | What inputs the classifier may use after step 04, how it avoids doing the work of READ, WORD, DEFINE, NAME, PLACE and PACK, and whether assignment occurs before step 05 (drafted) or after step 10. Section 6.3 fixes only that the registry classifies and the matrix decides firing |
| B-06 | Sentinel registry | Approved sentinels for QUANTITY and for non-applicable fields |
| B-07 | Record-type registry and evidence-link definition | Definitions beyond CLAIM; the permitted evidence-link kinds; the format of the link identity (section 2.6 fixes that one exists and is immutable) |
| B-08 | Step criticality table | Which of the 39 positions are mandatory and which are not. PARTIAL and FAILED cannot be derived without it (section 15.6) |
| B-09 | SOURCE follow-on review | Review of the SOURCE row in the field-to-engine mapping and of any document that describes SOURCE as who or what said it (for example 01_FIELDS and 04_MAPPING in the PRIME v2 docs) |
| B-10 | Per-claim aggregation | How per-claim decisions in steps 11–34 produce one outcome per step in a run with several claims |
| B-11 | Held-claim adjudication and status effect | Who adjudicates, the process, how decisions are signed and recorded, and the effect of a held claim on run status. Section 15.6 fixes only that a held claim is never counted as successfully processed and cannot produce VERIFIED1 |
| B-12 | Lifecycle status and NO_MUTATION meanings | Approval or replacement of the drafted lifecycle-status meanings in section 8.6, and a decision on NO_MUTATION's lifecycle position, relationship to the 39 positions and success semantics (section 15.6) |
| B-13 | Signed key registry and approval authority | Trusted identities and public keys, role assignments, custody records, the rotation overlap period and the compromise-window rule. Section 13.5 defines the governance rules but names no identities or keys |
| B-14 | Signed 39-engine binding manifest | One approved implementation binding per canonical engine, with signing and approval |
| B-15 | Signature scheme and trust anchor | Approved scheme (Ed25519 proposed), the owner-established root of trust, and the independently controlled anchor (section 13.5) |

---

# Appendix A — Canonical architecture counts

| Item | Required count |
|---|---:|
| Record fields | 10 |
| SPINES | 6 |
| SKILLS | 29 |
| ORCS | 4 |
| Firing engines | 39 |
| ARC ORC controllers | 1 |
| Execution positions | 39 |
| Domain families | 15 |
| Domains | 128 |
| Record modes | 2 |
| Verdicts | 8 |
| Domain-controlled middle positions | 24 |
| Fixed head positions | 10 |
| Fixed tail positions | 5 |
| ARC lifecycle positions | 41 |
| Execution blocks | 8 |

---

# Appendix B — Required machine-readable artefacts `[CHANGED v1.0.1 · proposed]`

"Blocks execution: YES" means section 21 applies. "Promotion" means the artefact is required before any MODE 0 to MODE 1 promotion. "Release" means required before release qualification. Rows marked `(draft)` were classified by this revision and need approval.

| Artefact | Purpose | Blocks execution | Related blocker |
|---|---|---|---|
| Canonical record schema | Defines the ten fields and their types | YES (draft) | — |
| Engine registry | Defines the 39 canonical engines | YES (draft) | — |
| Execution order manifest | Defines the 39 fixed positions and separates engine ID from step number | YES (draft) | B-08 |
| Engine binding manifest (signed) | Connects canonical engines to implementations | YES | B-14 |
| Domain registry (signed) | Defines 128 domains and 15 families | YES | B-01 |
| Domain activation matrix (signed) | Defines all 128 × 24 middle-step decisions | YES | B-01 |
| Relation vocabulary (signed) | Defines approved predicate tokens | YES | B-04 |
| Quantity-type registry (signed) | Defines quantity types and constraints | YES | B-02 |
| Skip-reason registry (signed) | Defines approved skip reason codes | YES | B-03 |
| Key registry (signed) | Defines trusted identities and keys | YES | B-13 |
| Sentinel registry | Defines approved sentinels | YES (draft) | B-06 |
| Record-type registry | Defines record types and evidence-link kinds | YES (draft) | B-07 |
| Step criticality table | Defines mandatory positions | YES (draft) | B-08 |
| Ruleset registry | Defines versioned processing rules | YES (draft) | — |
| Source trust registry | Defines trusted source policies | Promotion | — |
| Evidence receipt schema | Defines claim-bound evidence receipts | Promotion | — |
| ARC event schema | Defines the 41-position lifecycle and controller events | YES (draft) | — |
| Checkpoint schema | Defines signed integrity checkpoints | Release | B-15 |
| Acceptance test manifest | Defines required test coverage | Release | — |
| Migration manifest | Records source-to-canonical migration | Release | — |

An artefact is not complete merely because a filename exists.

It must pass its schema, integrity, signature and behaviour checks as applicable.

---

# Appendix C — Evidence status vocabulary

The system must use explicit evidence states.

| Status | Meaning |
|---|---|
| PASS | The specified test or requirement passed |
| FAIL | The specified test or requirement failed |
| NOT_TESTED | No test has been performed |
| NOT_PROVED | Available evidence does not establish the claim |
| UNKNOWN | The state cannot currently be determined |
| NOT_AVAILABLE | The required information or capability is unavailable |
| CONFLICT | Available evidence is inconsistent |
| PARTIAL | Some requirements passed, but completion is not established |
| UNRESOLVED | A required decision or fact remains unresolved |

These states must not be treated as interchangeable.

In particular:

- NOT_TESTED is not PASS.
- NOT_PROVED is not FAIL.
- UNKNOWN is not FALSE.
- PARTIAL is not COMPLETE.
- A hash match is not proof of truth.
- A test count is not proof of test coverage.

---

# Appendix D — Non-negotiable system rule

**Axi0mPr1me must preserve original information, process it through exactly 39 fixed execution positions, store each committed record in exactly ten fields, classify each atomic claim under one of 128 approved domains, distinguish MODE 0 from MODE 1, and permit promotion only through seven verified gates. Every execution must be opened, recorded, independently checked and closed using persisted evidence. No missing, failed, unknown or unverified condition may be silently represented as success.**

---

# Appendix E — Change log from v1.0.0

| # | Change | Sections | Basis |
|---|---|---|---|
| 1 | Status kept PROPOSED. v1.0.0 named the revision baseline, not an authority | Header, 20.4 | Owner decision |
| 2 | Engine ID and step number made separate identifiers; fixed order restated | 1.3, 4, 15.4, 17.1 | Owner decision |
| 3 | SOURCE, RELATION and TARGET defined for CLAIM records as subject, predicate and object. Evidence provenance recorded separately and linked | 2.2, 2.6, 9.1, 13.1 | Owner decision |
| 4 | Domain assignment moved to ARC ORC, per atomic claim, after SPLIT and before step 11. Ambiguous claims held, not guessed. ARC_OPEN no longer binds one domain | 6.3, 15.1, 15.3 | Owner decision |
| 5 | SEQUENCE: strictly increasing, unique, gaps permitted | 2.2, 18.3 | Owner decision |
| 6 | Eight verdicts established separately from lifecycle statuses | 8.5, 8.6 | Owner decision |
| 7 | UNOBSERVED sentinel; zero a valid observation, distinct from UNOBSERVED | 2.2, 2.5, 7.4 | Owner decision |
| 8 | COMPLETE, PARTIAL, FAILED, UNSEALED and NO_MUTATION defined precisely; PARTIAL cannot produce VERIFIED1 | 15.6, 9.2 | Owner decision |
| 9 | Quantity validation depends on a signed quantity-type registry | 2.2, 7.3 | Owner decision |
| 10 | Authenticated signatures required; hashes and reviewer names insufficient | 13.3, 13.4 | Owner decision |
| 11 | Close and seal failures must propagate | 0.4, 15.8 | Owner decision |
| 12 | Skip-reason registry required | 4.4, 6.4 | Owner decision |
| 13 | Execution blocked until the signed matrix, relation vocabulary, key registry and binding manifest (and the other registries marked YES) exist | 21, App. B | Owner decision |
| 14 | Section 19 restated as proposed rules only, authorising nothing | 19 | Owner decision |
| 15 | Blocker register added | 22 | Required by owner |
| 16 | New error codes, new acceptance tests, a lifecycle-status draft, record-type and sentinel registries, the controller-event recording of domain assignment, a SORT restriction and NO_MUTATION wording | 8.6, 16.1, 18, 6.3, 15.6 | Drafted by this revision; marked `[DRAFT — requires approval]` |
| 17 | Section 4.2 restated: all 39 position identities are fixed in every run; the criticality table decides whether each fires | 4.2 | Reviewer finding; owner-confirmed correction |
| 18 | Domain assignment: registry classifies, matrix decides firing; classifier must not do the work of READ, WORD, DEFINE, NAME, PLACE or PACK; timing wording reconciled between 6.3 and 15.1; placement within the window left as a draft choice under B-05 | 6.2, 6.3, 15.1 | Owner-confirmed correction |
| 19 | Close-integrity verification (15.7A) separated from execution-outcome evaluation (15.7B); trustworthy failed close (FAILED) distinguished from an untrustworthy or missing close (UNSEALED) | 15.1, 15.5, 15.6, 15.7, 15.8 | Owner-confirmed correction |
| 20 | Held claims never counted as successfully processed and cannot produce VERIFIED1; status effect left to B-11; interim fail-closed rule drafted | 6.3, 15.6 | Owner-confirmed correction; interim rule is a draft |
| 21 | NO_MUTATION kept explicitly draft; not success; folded into B-12 | 15.6, 22 | Owner-confirmed correction |
| 22 | Evidence link: immutable identity, claim-to-receipt binding and verification requirements | 2.6 | Owner-confirmed correction |
| 23 | Approval authority, key custody, rotation, revocation, replacement and historical-verification governance, naming no identities or keys | 13.5, 22 | Owner-confirmed correction |
| 24 | Objective definitions of relevant file and active project file; verifiable migration completeness criteria | 19.3A, 19.7 | Owner-confirmed correction; roots and exclusions left to the owner |
| 25 | Marking audit: every changed rule is tagged proposed normative or draft; the CHANGED tag is informational only | Header, 0 | Owner-confirmed correction |
| 26 | New error codes and acceptance tests for the above | 16.1, 18 | Drafted by this revision |

**Unchanged from v1.0.0:** the ten fields and their order, the 39 engines and their responsibilities, the 128 domains in 15 families and their counts, the two modes, the seven gates and their order, the security requirements, and the evidence status vocabulary.

**Not decided by this revision:** every item in section 22.

---

# Appendix F — Reconciliation items (not blockers)

These items are open work, not definitions. None is closed by this revision.

1. **Baseline identity.** A reviewer reports that the v1.0.0 baseline is `10-PRIME-39_MASTER_SPECIFICATION.md` on `main` of `RalphCraythorne/10-PRIME-39`, and that the same file exists in other repositories. This revision was built from the v1.0.0 text supplied in conversation and has not been compared with that file by this revision.
2. **Baseline material not carried here.** The reviewer reports that the baseline file contains implementation-crosswalk and readiness material. That material is not in this text. It must be reconciled explicitly and not silently discarded.
3. **Repository remediation.** Exposed credentials, branch reconciliation and repository reorganisation are separate work. They are outside this specification and are not authorised by it.
