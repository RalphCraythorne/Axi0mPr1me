# PRIME Engine 007 — LINK (LNK)
## Firing position 18 — complete contract proposal

**Status:** `PROPOSED_NOT_RATIFIED`  
**Normative authority:** Owner-ratified MSSV V2.0.0 only  
**Canonical engine ID:** `007`  
**Canonical name:** `LINK`  
**Canonical firing position:** `18`  
**Classification:** `SKILL`  
**Proposed implementation class:** `DependencyTracker`  
**Item 007 implementation path:** `007.27_POS18_LINK_LNK.py` (proposed; allocation/read-back not performed)  
**Item 009 contract path:** `LINK_POS18_CONTRACT_PROPOSAL.md` (this proposal copy; final Item 009 identifier not allocated)  
**Execution profile for any initial implementation:** `TEST_ONLY`

---

## 1. Authority, identity and place in PRIME

The canonical identity and execution position are separate immutable values. LINK is engine ID `007`; it fires at position `18`. It is one of the 29 SKILLS. It is not engine ID 018, the ORC INDEX, a SPINE, an ORC, or the ARC ORC controller.

MSSV V2.0.0 assigns LINK the responsibility **“bind a record to a valid dependency, evidence or cause reference.”** Its position transition is **“Record → validated dependency/evidence/cause link.”** Position 18 follows TRACE (ID `006`, position 17) and precedes CHANGE (ID `005`, position 19).

The binding manifest must resolve identity by the explicit `canonical_engine_id = 007` and position by the explicit `canonical_step_no = 18`. Neither may be derived from a filename, class name, row number, array index, directory, or sorted display order.

## 2. Purpose

LINK validates the integrity, identity, semantics, direction, authority and applicability of an explicitly supplied link between a PRIME record and another record, evidence receipt, source artifact, or declared dependency.

It establishes whether the reference is well-formed and resolvable under the exact ledger snapshot, link-kind registry, trust policy, schema version and domain/ruleset context pinned for the run. It emits a separately stored validation result/receipt that identifies exactly what was checked and what remains unresolved.

LINK does **not** conclude that the proposition is true merely because a reference exists, a digest matches, a graph edge is present, or a signature verifies. Integrity, authenticity, authority, support and truth are distinct checks.

## 3. Position and activation

| Property | Rule |
|---|---|
| Position | `18` — fixed and immutable |
| Engine ID | `007` — fixed and immutable |
| Predecessor | TRACE — ID `006`, position `17` |
| Successor | CHANGE — ID `005`, position `19` |
| Criticality | `CONDITIONAL` |
| Trigger | A cause, dependency, evidence, or record link is present or the task/policy requires a link check. |
| Trigger true | LINK MUST fire. A validation failure is `FAILED`; it MUST NOT be relabelled `SKIPPED`. |
| Trigger false | LINK receives `SKIPPED` with a valid registered skip-reason code. |
| Prior run-stopping failure | ARC assigns `ABORTED` for this slot; LINK does not run. |

Every run represents all 39 positions exactly once. LINK does not move, add, remove, repeat or reorder a position. It emits one run-level slot outcome: `FIRED`, `SKIPPED`, `FAILED` or `ABORTED`. Per-link results are sub-decisions within position 18, not extra engine positions.

## 4. Relationship classes — do not conflate them

LINK MUST preserve the distinction among the following relationships:

| Relationship | Meaning | Can populate `CAUSE`? |
|---|---|---:|
| Causal predecessor | An earlier record asserted to be a cause of the current record | Yes, subject to the strict CAUSE rule and supporting policy/evidence |
| Dependency | A declared prerequisite, dependency, derivation input or structural relation | No |
| Evidence link | A record/claim bound to an evidence receipt and source artifact | No |
| Provenance/source link | A lineage reference identifying where a record/artifact came from or how it was obtained | No |
| General record link | A typed relationship between records that is neither a causal assertion nor an evidence assertion | No |

`CAUSE` is not a generic graph-edge field. The canonical ten-field rule is exact: `CAUSE` is `NONE` or an existing positive `SEQUENCE` lower than the current record's `SEQUENCE`; it denotes an asserted causal predecessor only. A generic dependency, source, provenance or evidence relation MUST remain an external link object and MUST NOT be copied into `CAUSE`.

Chronological order, sequence order, co-occurrence, shared subject, common source, dependency or provenance alone does not prove causation. LINK MUST NOT infer causality from any of these.

## 5. Field scope and record boundary

LINK is primarily concerned with `CAUSE` and its referenced `SEQUENCE`, and with external links that bind a record to other records, evidence receipts or artifacts. It may inspect the complete ten-field record to verify the exact record hash and claim binding, but it does not rewrite any field.

The only canonical record schema remains the exact ten fields, in this order:

`SEQUENCE, LOCATION, MODE, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION, CAUSE`

No link ID, evidence receipt, dependency ID, URI, source publisher, timestamp, signature, hash, verifier, status, engine ID or other metadata may be inserted as an eleventh record field. Those values belong in separate immutable link objects, receipts, registries or event metadata bound to the record's `SEQUENCE` and canonical content hash.

The `SOURCE` field continues to identify the subject of the proposition. The publisher, author, witness, acquisition source and evidence provider are provenance metadata, not substitutes for the record's `SOURCE` value.

## 6. Normative immutable link object

MSSV V2.0.0 §2.6 requires every evidence/provenance link to be a separate immutable object containing at least:

1. Unique immutable `link_id`.
2. Source record `SEQUENCE` and canonical record hash.
3. Target evidence receipt ID and source artifact hash.
4. Link kind from a versioned controlled registry.
5. Direction and relationship semantics.
6. Creator principal, creation time and authenticated signature.
7. Schema and registry versions.
8. Verification status, verification evidence, and revocation/supersession state.

Both ends MUST be independently resolved and hash-checked. The receipt signature and claim binding MUST be checked. A link MUST NOT be accepted solely because its ID exists or its digest is internally consistent. An undefined, unversioned or unvalidated link kind cannot support MODE 1 promotion.

LINK validates the proposed/existing link object; it does not silently edit or overwrite it. A correction to a link is a new immutable link or supersession/revocation event, preserving the prior object and its history.

### 6.1 Proposed normalized link envelope

The following names are a **contract proposal** for Item 009 to freeze. They are not asserted to be a ratified global schema yet.

| Property | Required semantics |
|---|---|
| `link_id` | Globally unique immutable identifier |
| `ledger_id` | Exact source ledger identity |
| `source_record_sequence` | Positive source record sequence |
| `source_record_sha256` | Recomputed canonical hash of the exact source record |
| `target_kind` | Registered target category, e.g. `RECORD`, `EVIDENCE_RECEIPT`, `SOURCE_ARTIFACT`, or `DEPENDENCY` |
| `target_id` | Immutable identifier for the target |
| `target_sha256` | Hash of target canonical bytes/artifact bytes where hashable and applicable |
| `link_kind_id` | Stable entry ID from the pinned link-kind registry |
| `direction` | Explicit directed relationship; no implicit inversion |
| `relationship_semantics` | Typed semantics constrained by the selected registry entry |
| `creator_principal_id` | Authenticated creator identity |
| `created_at_utc` | Creation timestamp with declared canonical format |
| `schema_id`, `schema_version` | Exact link object schema |
| `registry_id`, `registry_version`, `registry_digest` | Exact controlled link-kind registry snapshot |
| `signature_envelope_ref` | Detached signature/key/algorithm reference; raw secret key material is never included |
| `verification_state` | Controlled lifecycle state, never a caller-selected assertion of success |
| `supersedes_link_id` | Optional immutable link reference for a correction/supersession |

This is a proposed normalized envelope, not a permission to omit or weaken any field required by MSSV §2.6. Item 009 must freeze the exact serialization, field set, type constraints, signature format, registry vocabulary and lifecycle states.

## 7. Inputs

The LINK contract must define an explicit immutable request. At minimum, it should contain:

| Input | Requirement |
|---|---|
| `arc_run_id` | Valid opened ARC run identity; TEST_ONLY fixtures use an isolated fixture identity, not a production ARC ID |
| `ledger_id` | Ledger containing the source and any referenced record |
| `source_record` | Exact ten-field record snapshot, in canonical field order |
| `source_record_canonical_bytes` | Exact canonical bytes for that record |
| `source_record_sha256` | Digest independently recomputed by LINK |
| `proposed_or_stored_link` | Exact immutable link envelope to validate |
| `target_snapshot` | Read-only, versioned snapshot containing the target record/receipt/artifact metadata; no ambient live reads |
| `link_kind_registry` | Exact registry identity, version, digest and entry set |
| `trust_registry_snapshot` | Trusted keys, principals, issuers, roles and revocation state pinned to the ARC run |
| `signature_verification_receipt` | Result from the approved signature-verification boundary, bound to exact link bytes, signer, key and signature |
| `evidence_verification_receipts` | Any receipts required for the target evidence and claim-binding checks |
| `domain_policy_snapshot` | Applicable link/causation policy and exact version/digest |
| `schema_versions` | Exact source record, link, receipt and target schemas |
| `execution_context` | Pinned implementation version, ruleset, matrix/criticality references and TEST_ONLY/PRODUCTION profile |
| `limits` | Bounded node/link/byte/depth/resource limits selected by the approved profile |

All externally supplied objects are untrusted until independently validated. A caller-supplied hash, signature-valid boolean, identity label or status string is not itself proof.

## 8. Preconditions

LINK MUST reject or hold the request unless:

1. Canonical engine identity and position resolve uniquely to ID `007`, position `18`, and the exact pinned implementation version.
2. The active ARC run is open, the current step is position 18, and prior mandatory/triggered-conditional positions permit continuation.
3. The source record has exactly the ten canonical fields, with no missing, duplicate or extra field, and canonical field order.
4. The source record bytes hash to the supplied hash and the ledger snapshot resolves the exact record identity.
5. The link object has the exact approved schema and a unique `link_id`.
6. The link-kind registry is pinned, approved for the selected profile, digest-checked, unrevoked and schema-valid.
7. The link kind exists by stable `entry_id`, is enabled, and defines its direction and relationship semantics.
8. Source and target endpoints resolve independently in the pinned snapshot and their recomputed hashes match the link.
9. The creator identity, signing key, signature, key validity/revocation and authorization scope validate under the pinned trust snapshot.
10. Any target evidence receipt is bound to the exact source claim and artifact hashes, registered method/ruleset, issuer and validity interval; receipt replay, expiry, revocation or claim mismatch fails closed.
11. The operation is within declared resource limits and the execution profile permits the requested validation.
12. The immutable target snapshot and policy versions are the same versions recorded in the ARC run envelope.

Missing, ambiguous, stale, untrusted, revoked or mismatched inputs do not become implicit success. Where the correct state is not yet determinable, emit an unresolved/held result and prevent any dependent promotion.

## 9. CAUSE validation — mandatory exact rules

When the source record's `CAUSE` is `NONE`, LINK must not invent a causal predecessor. If no other link requires validation, the slot may be skipped only when activation rules permit and a registered skip reason is supplied.

When `CAUSE` is an integer:

1. It MUST be a positive integer; booleans and numeric strings are invalid.
2. It MUST be strictly lower than the source record's `SEQUENCE`; otherwise `CAUSE_NOT_EARLIER`.
3. The referenced earlier sequence MUST exist in the same declared ledger snapshot; otherwise `CAUSE_NOT_FOUND`.
4. The referenced record's canonical ten-field bytes MUST be retrieved from the pinned snapshot and hashed independently.
5. The recomputed hash MUST match the exact target hash/reference; otherwise `RECORD_HASH_MISMATCH` or a typed link-integrity error.
6. The target MUST be the record identified by that exact earlier sequence and hash; a same-sequence substitute, changed record or another ledger is rejected.
7. LINK MUST classify the relationship as an asserted causal predecessor, not merely a dependency, shared provenance or chronology relation.
8. The claimed causal relation MUST satisfy the applicable domain's predeclared causal-support policy. The policy and evidence method must be pinned; LINK cannot invent a post-hoc threshold or infer cause from temporal order.
9. The validation receipt must bind the current source record sequence and hash, the earlier target sequence and hash, link kind, policy/ruleset version, ledger snapshot identity and verification results.

A valid earlier sequence establishes only that the referenced record exists earlier in the ledger. It does not, by itself, prove the asserted causal relationship. LINK may return `VALID_REFERENCE / CAUSAL_SUPPORT_UNRESOLVED` where the reference is intact but causal support is insufficient; that result cannot satisfy Gate 5 or enable MODE 1 promotion.

## 10. Dependency and evidence-link validation

### 10.1 Dependencies

A dependency link must resolve both endpoints and match a registered relation kind. LINK checks endpoint identity, direction, link-kind semantics, schema, hashes and applicable policy. It does not rewrite dependency graphs or infer that one node caused another. Cycle restrictions apply only where the specific versioned link-kind/policy explicitly declares them; no global acyclicity assumption is introduced by this proposal.

### 10.2 Evidence

An evidence link must bind the exact claim/record hash to the exact evidence receipt and source artifact hash. LINK validates the receipt reference, artifact hash, issuer/key/signature result, method and ruleset versions, issue/expiry/revocation state and claim binding. A valid artifact hash is byte-integrity evidence, not proof of source authenticity, evidential sufficiency or truth.

Evidence support/refutation assessment and the seven-gate match/independence/amount checks remain with their designated engines and policies. LINK performs the Gate 5 cause/reference work; it does not take over PROVE, CHECK or RULE.

### 10.3 Generic record links

A generic record link remains a typed external relationship. Its kind and direction must be registered. It may not be recast as CAUSE merely to satisfy a schema or simplify traversal.

## 11. Outputs

For each fired slot, LINK returns:

- One run-level slot outcome (`FIRED` on contract-valid completion, `FAILED` on required validation failure).
- A deterministic list of per-link sub-results, each identifying `link_id`, source and target IDs/hashes, link-kind registry ID/version/digest, direction, relationship class, checks performed, unresolved checks and final typed result.
- A validation receipt/reference that binds the source record sequence/hash, target sequence/hash or receipt/artifact hash, ledger snapshot, registry and trust-policy snapshots, implementation version, ruleset, time, verifier identity and verification results.
- A deterministic result digest over the canonical receipt bytes.
- Explicit non-claims: no truth verdict, no record mutation, no sequence allocation, no ledger commit, no promotion and no ARC lifecycle control.

The exact receipt schema, canonicalization profile, signature envelope and event-store linkage are Item 009 contract freeze items. The receipt must never be inserted into the ten-field record.

A per-link result vocabulary should distinguish at least: `VALID_REFERENCE`, `INVALID_REFERENCE`, `UNRESOLVED`, `REVOKED`, `EXPIRED`, `SIGNATURE_INVALID`, `HASH_MISMATCH`, `CLAIM_BINDING_MISMATCH`, `POLICY_UNSATISFIED` and `CAUSAL_SUPPORT_UNRESOLVED`. The final vocabulary must be taken from an approved versioned result registry; these labels are proposed examples until ratified.

## 12. State, mutation and side effects

LINK is read-only with respect to canonical records, source artifacts, evidence receipts, link objects, trust registries and ledger history. It may produce an external validation receipt and an ARC event through the approved adapter/store. It must not mutate either endpoint or silently repair an invalid object.

A corrected link is a new link object or append-only supersession/revocation event. The original object and its hash remain resolvable for historical verification. A link receipt that has been revoked or superseded remains part of the audit history and cannot be treated as current approval.

No ambient filesystem, database, network, trust-store or clock state may be read unless the exact snapshot/source/version is declared and pinned in the request/run envelope. External I/O is the responsibility of a declared adapter/controller and requires authentication, authorization, bounds, timeout, audit and read-back verification.

## 13. Determinism and replay

The result must be deterministic for identical:

- source record canonical bytes and hash;
- proposed link canonical bytes and hash;
- target/ledger snapshot identity and digest;
- link-kind registry version/digest;
- trust/key registry version/digest and revocation snapshot;
- evidence receipts and artifact hashes;
- domain/causal-support policy and ruleset versions;
- schema/canonicalization versions;
- implementation version/configuration and limits;
- declared time context, where validity/expiry checks make time relevant.

Idempotency/replay control belongs to the adapter/receipt/event-store boundary. A repeated idempotency key with identical canonical request bytes may return the original receipt; reuse of the same key with different request bytes must fail as `IDEMPOTENCY_CONFLICT`. LINK itself must not invent a mutable in-memory replay ledger and call that durable replay protection.

## 14. Error handling and fail-closed rules

The engine contract and error registry must include, at minimum, the relevant MSSV errors:

- `ENGINE_BINDING_MISSING`, `ENGINE_BINDING_DUPLICATE`, `ENGINE_ID_MISMATCH`, `ENGINE_VERSION_UNPINNED`, `ENGINE_CONTRACT_VIOLATION`;
- `STEP_PRECONDITION_FAILED`, `STEP_OUT_OF_ORDER`, `STEP_DUPLICATE`, `STEP_ABORTED`, `SKIP_REASON_INVALID`;
- `FIELD_COUNT_INVALID`, `FIELD_VALUE_INVALID`, `CAUSE_NOT_EARLIER`, `CAUSE_NOT_FOUND`, `RECORD_HASH_MISMATCH`;
- `EVIDENCE_MISSING`, `EVIDENCE_HASH_MISMATCH`, `EVIDENCE_SIGNATURE_INVALID`, `EVIDENCE_STALE`, `EVIDENCE_METHOD_UNSUPPORTED`, `EVIDENCE_NOT_SUPPORTING`;
- `RECEIPT_REPLAYED`, `RECEIPT_REVOKED`, `KEY_NOT_TRUSTED`, `KEY_REVOKED`, `AUTHORITY_UNRESOLVED`, `APPROVAL_MISSING`, `POLICY_VERSION_UNAPPROVED`;
- `IDEMPOTENCY_CONFLICT`, `ARC_OPEN_MISMATCH`, `ARC_CLOSE_MISMATCH`, `ARC_SEAL_READBACK_FAILED`.

Proposed LINK-specific codes for Item 009 to freeze include:

- `LINK_OBJECT_INVALID`
- `LINK_ID_DUPLICATE`
- `LINK_KIND_UNKNOWN`
- `LINK_KIND_REVOKED`
- `LINK_REGISTRY_UNPINNED`
- `LINK_ENDPOINT_NOT_FOUND`
- `LINK_DIRECTION_INVALID`
- `LINK_SEMANTICS_INVALID`
- `LINK_SIGNATURE_UNVERIFIED`
- `LINK_TARGET_HASH_MISMATCH`
- `LINK_CLAIM_BINDING_MISMATCH`
- `LINK_LEDGER_MISMATCH`
- `LINK_POLICY_UNRESOLVED`
- `CAUSE_SUPPORT_INSUFFICIENT`
- `LINK_RESOURCE_LIMIT_EXCEEDED`

Unknown error codes fail as `ENGINE_CONTRACT_VIOLATION`; they must not be silently treated as a skip or warning. A validation failure cannot be changed to `SKIPPED` after the fact.

## 15. Security requirements

LINK must enforce authentication and authorization at the declared adapter boundary, least privilege, separation of duties, explicit trust/key registries, signature and revocation validation, replay control, immutable history, exact target resolution, safe bounded parsing, resource limits, confidentiality, audit events and fail-closed recovery.

It must not accept a hash as a signature; a self-asserted `signature_valid=true` field; caller-supplied trust claims; unsigned or unapproved registries; unpinned policy; caller-controlled `PASS` without its bound receipt; a target fetched from an ambient mutable location; or an unverified replacement for an unavailable target.

## 16. TEST_ONLY, DRY_RUN and PRODUCTION

| Profile/mode | Allowed behaviour |
|---|---|
| `TEST_ONLY` | Synthetic isolated fixtures only. No production ledger, live evidence store, production key, canonical sequence allocation, MODE 1 promotion or production dispatch. |
| `DRY_RUN` | Execute validation without committing canonical link/evidence/record changes. A separate audit journal, if used, must be labelled non-canonical. |
| `PRODUCTION` | Only with approved signed registries/policies, authenticated principals and keys, trusted adapters, an opened production ARC run and separately authorized persistence. |

A TEST_ONLY run cannot be promoted to PRODUCTION in place. A production operation requires a new preflight and new ARC run bound to production artefact digests.

## 17. Conformance test requirements

Item 009 must create positive, negative, boundary, determinism, replay, security and integration tests, including:

1. Exact canonical engine ID 007 / position 18 / SKILL binding.
2. Position 17 TRACE and position 19 CHANGE remain separate; no index-based resolution.
3. Conditional trigger true requires FIRED; trigger false requires a registered SKIPPED reason; upstream stop requires ABORTED.
4. Exact ten-field source record; missing, extra, duplicate or misordered fields fail.
5. `CAUSE=NONE` is accepted as no asserted predecessor and is not replaced with an inferred cause.
6. Positive earlier existing sequence accepted as a reference only after exact record hash read-back.
7. CAUSE equal to current sequence or greater fails `CAUSE_NOT_EARLIER`.
8. Missing earlier sequence fails `CAUSE_NOT_FOUND`.
9. Sequence in a different ledger, record substituted under same sequence, changed bytes, or hash mismatch fails.
10. Generic dependency/provenance/evidence link never populates CAUSE.
11. Chronology, adjacency or common source alone does not pass causal-support assessment.
12. Causal support policy/ruleset absent, stale, unsigned or unapproved blocks Gate 5.
13. Unknown, disabled, revoked, duplicated or unversioned link kind fails closed.
14. Source and target endpoint identities/hashes are independently resolved.
15. Target evidence receipt binds exact claim and artifact hashes.
16. A recomputed digest without a trusted signature is rejected as authentication.
17. Forged, malformed, expired, revoked, replayed or wrong-claim receipts are rejected.
18. Creator identity, signer key, scope and revocation status are validated against pinned trust snapshot.
19. Direction reversal or relation-kind substitution is detected.
20. Valid generic dependency links do not imply causal support.
21. Evidence links do not independently award truth or replace CHECK.
22. Record/link source objects remain unchanged after validation.
23. Corrections append new link/supersession events and preserve historical links.
24. Same exact request and pinned snapshots produce same result digest.
25. Same idempotency key with different request bytes produces `IDEMPOTENCY_CONFLICT` at the durable adapter boundary.
26. Limits for nodes, edges, bytes, depth, parse time and target count are enforced.
27. Unknown errors fail as `ENGINE_CONTRACT_VIOLATION`.
28. ARC event records identify engine ID and step separately, with state/request/result hashes and log references.
29. TEST_ONLY cannot read/write production ledger, keys or evidence stores.
30. Independent read-back verifies persisted receipt and event if the production adapter is later integrated.
31. Gate 5 remains blocked when the reference is intact but causal support is unresolved.
32. Valid source and target hashes do not bypass authorization, signature, provenance or policy checks.

## 18. Contract freeze decisions required in Item 009

Before formal ratification, Item 009 must freeze:

1. Exact link-object schema, canonical serialization and versioning.
2. The controlled link-kind registry schema, all stable `entry_id` values and semantics.
3. Relationship direction/inversion rules and endpoint type matrix.
4. Whether any link classes have graph-cycle restrictions; these must be class-specific, not assumed globally.
5. Signature format, supported algorithm, trust registry format and verification adapter interface.
6. Revocation, expiry, supersession and historical-verification rules.
7. Exact record resolver interface and ledger snapshot consistency/read isolation model.
8. Target hash definition for records, evidence receipts, source artifacts and non-byte targets.
9. Exact cause-validation receipt schema and Gate 5 aggregation semantics.
10. Domain-specific causal-support policy inputs and permitted evidence methods.
11. Result and error code registries and mapping to FIRED/FAILED/HELD outcomes.
12. Idempotency, durable replay prevention and concurrent validation semantics.
13. Resource/size/time limits and supported storage adapters.
14. Event schema, persistence transaction boundary and independent read-back procedure.
15. Whether LINK may generate a proposed link envelope or is strictly a validator of a pre-authenticated link object. This proposal takes the conservative position: LINK validates; a separate authorized producer creates/signs.

## 19. Non-responsibilities

LINK does not:

- capture original input (RECEIVE);
- assign input/run identity or arrival metadata (REGISTER);
- convert or normalize source bytes (CONVERT);
- split compound input (SPLIT);
- parse or define terms (READ / WORD / DEFINE);
- identify entities or resolve location (NAME / PLACE);
- construct or allocate a ten-field record (PACK / ORDER);
- discover or reconstruct source history on its own (TRACE);
- author or capture evidence (PROVE / SEE);
- perform evidence-match, reviewer-independence or amount gates (CHECK);
- revise/supersede a record (CHANGE);
- determine truth, assign MODE, promote VERIFIED1, or conclude a claim (RULE / CHECK / CONCLUDE);
- append the canonical record (LOG);
- control ARC OPEN/CLOSE, firing order or aggregate run status (ARC ORC).

## 20. Proposed acceptance criteria

LINK is eligible for contract-level acceptance only when all of the following are demonstrated against the ratified spec and the frozen Item 009 contract:

- identity/position mapping is exact and stable;
- every input and link endpoint is schema-valid and hash-verified;
- all referenced entities resolve against the pinned snapshot;
- signatures, authority and revocation are independently verified;
- CAUSE strictly references an existing earlier record and any causal-support requirements are met;
- generic dependencies/evidence/provenance are not misclassified as CAUSE;
- immutable history and no-mutation behaviour are demonstrated;
- deterministic receipts and error mappings pass the complete conformance suite;
- conditional activation/outcome and failure propagation pass ARC integration tests;
- independent read-back proves persisted receipt/event where the adapter is enabled.

A code file, static class check, unit test run, hash, self-generated receipt or source manifest alone cannot establish all these criteria. Until the formal contract, live binding, ARC persistence and production trust boundaries pass their own checks, production qualification remains `NOT_QUALIFIED`.

---

## 21. Authority versus proposal register

| Rule | Source/status |
|---|---|
| Engine ID `007` is LINK; class SKILL | Normative MSSV V2.0.0 §3.2 |
| LINK binds a record to a valid dependency, evidence or cause reference | Normative MSSV V2.0.0 §3.2 |
| Position 18; after TRACE 17 and before CHANGE 19 | Normative MSSV V2.0.0 §4 |
| Conditional activation | Normative MSSV V2.0.0 §4.2 |
| `CAUSE=NONE` or existing positive earlier sequence; causal predecessor only | Normative MSSV V2.0.0 §2.2 |
| Separate immutable evidence/provenance link object with hashes, registry kind, direction, creator, signature and verification state | Normative MSSV V2.0.0 §2.6 |
| Both ends independently resolved and hash-checked; receipt signature and claim binding checked | Normative MSSV V2.0.0 §2.6 |
| Gate 5 assigns earlier-sequence existence/hash binding and cause/provenance classification to LINK | Normative MSSV V2.0.0 §9 |
| Exact proposed envelope field names, detailed result vocabulary, LINK error codes, adapter schemas and receipt layout | Proposal; Item 009 must freeze |
| Specific graph-cycle restrictions and causal-support method per domain | Policy/contract decision required; not assumed globally |
| Whether LINK creates or only validates the signed link object | Contract decision required; this proposal adopts validation-only |

**Final status:** `PROPOSED_NOT_RATIFIED`. No Item 009 allocation, implementation, runtime test, dispatcher binding, ARC persistence or production qualification is claimed by this document.
