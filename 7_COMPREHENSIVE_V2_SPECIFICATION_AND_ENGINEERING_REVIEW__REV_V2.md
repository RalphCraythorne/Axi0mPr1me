# Axi0mPr1me — Version 2.0.0 DRAFT Comprehensive Engineering, Specification and Assurance Review

**Repository item:** 7  
**Short reference:** `REV-V2`  
**Status:** Comprehensive review findings; open items remain


**Document number:** 05  
**Document type:** Internal comprehensive review findings  
**Review subject:** Axi0mPr1me Master System Specification v2.0.0 DRAFT  
**Specification reviewed:** `5_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md` on `main`  
**Specification blob at review start:** `b04a854fbc58d8fb5a659bdf5d49e8f238134ea0`  
**Related documents:** Documents 1–4; especially Item 4 (FND-V1.0.1) (promotion findings) and Item 6 (FND-V2-DOMAIN) (domain/ontology findings)  
**Status:** REVIEW FINDINGS — NOT NORMATIVE; NOT OWNER-RATIFIED; NO IMPLEMENTATION QUALIFICATION  
**Review date / evidence cut-off:** 2026-12-21

---

## 1. Purpose

This document consolidates the recoverable engineering commentary from the earlier review of Item 4 (FND-V1.0.1), adds a broader static review of the current Version 2.0.0 DRAFT master, and records further work required before ratification or implementation qualification.

It is a review artefact, not a replacement specification. It does not amend the 10-field record, 39 canonical engines, 39 firing positions, 128-domain baseline, 15 families, two modes, seven promotion gates or ARC lifecycle.

The earlier Item 4 (FND-V1.0.1) and Item 6 (FND-V2-DOMAIN) remain unchanged. This document is deliberately placed after them in the history sequence.

## 2. Evidence boundary and method

The review inspected the live `main` branch versions of:

- `5_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md` (Version 2.0.0 DRAFT);
- `4_FINDINGS_ON_MASTER_SYSTEM_SPECIFICATION_V1_0_1__FND_V1_0_1.md`;
- `6_V2_DOMAIN_FAMILY_AND_ACTIVATION_MATRIX_FINDINGS__FND_V2_DOMAIN.md`;
- `3_OLD_MASTER_SYSTEM_SPECIFICATION_V1_0_1_LAST_APPROVED_BUILD_BASELINE__MSS_V1_0_1.md`;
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
**Status:** SPECIFICATION GAP; ALREADY RECOGNISED IN Item 6 (FND-V2-DOMAIN)  
**Locations:** §6; V2.8 and V2.10; Item 6 (FND-V2-DOMAIN) §§2–9.

The specification correctly distinguishes the catalogue, ontology registry and activation matrix. The 15-family counts reconcile arithmetically to 128, and the stable IDs are specified. Neither arithmetic nor the existence of 128 labels establishes comprehensive knowledge coverage, non-overlapping concepts, useful boundaries or reliable classification.

Item 6 (FND-V2-DOMAIN) already identifies candidate overlaps and coverage areas. These remain hypotheses until checked against authoritative, scope-appropriate taxonomies and domain experts.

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

## 5. Earlier Item 4 (FND-V1.0.1) commentary — consolidated record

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

**No external AI review has yet been submitted or completed.** Item 8 (EIR-V2) provides the review protocol and prompts.

---

## 11. Current disposition ledger — 2026-12-21

This ledger supplements the historical findings above. It does not erase or rewrite what was observed at the original review date.

### 11.1 F05-01 — normative keyword conflict

**Current disposition:** RESOLVED IN CURRENT DRAFT TEXT; NOT YET INDEPENDENTLY VALIDATED.

The current `5_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md` adopts one five-keyword vocabulary throughout: MUST, MUST NOT, SHOULD, SHOULD NOT and MAY. Its V2.1 amendment explicitly rejects REQUIRED, SHALL and SHALL NOT as additional normative keywords and applies the same rule to inherited text and successor amendments. This is a textual correction only. A whole-document automated scan and independent reviewer confirmation remain required before the issue can be considered fully closed for ratification.

### 11.2 Findings that remain open

F05-02 through F05-26 remain findings for independent verification. No status is upgraded merely because this package was edited. In particular, the enum/aggregation model, partial-run promotion policy, classifier ambiguity, ontology completeness, 3,072-cell production matrix, source independence, cryptographic trust profile, replay/concurrency, persistence/recovery, record interchange schema, security threat model, test oracles, traceability, learning/data governance, capability thresholds, jurisdictional applicability, platform qualification and migration completeness remain open unless separately evidenced and formally dispositioned.

## 10. Document sequence

1. Item 3 (MSS-V1.0.1) — Version 1.0.1 predecessor specification (archived).
2. Item 4 (FND-V1.0.1) — Findings prompting Version 2.
3. Item 5 (MSS-V2.0.0-DRAFT) — Version 2.0.0 DRAFT master specification (current draft).
4. Item 6 (FND-V2-DOMAIN) — Version 2 domain/family findings.
5. **Item 7 (REV-V2) — this comprehensive engineering, specification and assurance review.**
6. Item 8 (EIR-V2) — external independent AI review brief and prompts.

This document records findings only. It does not ratify Version 2, authorise production execution or certify implementation.
