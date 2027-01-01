# PRIME ENGINE SPECIFICATION — 007 LINK (LNK)

**Document status:** PROPOSED — NOT RATIFIED  
**Normative authority:** Owner-ratified MSSV V2.0.0 only  
**Canonical engine ID:** `007`  
**Canonical firing position:** `18`  
**Engine:** `LINK`  
**Filename acronym:** `LNK`  
**Class:** `SKILL`  
**Criticality:** `CONDITIONAL`  
**Implementation owner:** Item 007 — PRIME Runtime Core  
**Proposed implementation class:** `DependencyTracker`  
**Proposed Item 007 filename:** `007.27_POS18_LINK_LNK.py` — PROPOSED; formal allocation NOT_VERIFIED  
**Item 009 contract/test IDs:** `ID_PENDING` — no IDs allocated or inferred  
**Execution profile:** `TEST_ONLY`  
**Candidate version:** `0.1.0-test-only`

---

## 1. Canonical identity and immutable position

LINK is canonical engine ID `007`, firing position `18`, and class `SKILL`. Engine ID and firing position are separate identifiers. LINK is not engine ID `018` (INDEX), and it is not an ORC, SPINE, ARC controller, LOG implementation, or additional engine.

The adjacent sequence is:

| Position | Engine ID | Engine | Relationship to LINK |
|---:|---:|---|---|
| 17 | 006 | TRACE | Provides provenance-lineage references. |
| **18** | **007** | **LINK** | Validates dependency, evidence and cause links. |
| 19 | 005 | CHANGE | Produces a new change/version candidate without rewriting history. |

The binding manifest must resolve `canonical_engine_id=007` and `canonical_step_no=18` independently. Neither may be derived from a filename, class name, row number, directory, array index or sorted display order.

## 2. Normative responsibility

MSSV V2.0.0 assigns LINK the responsibility **“bind a record to a valid dependency, evidence or cause reference.”** LINK validates the integrity, identity, direction, registered semantics and applicability of explicitly supplied link objects against declared snapshots and versioned registry inputs.

LINK distinguishes reference integrity from authentication, evidence sufficiency, causal support and truth. A matching hash proves only that the supplied bytes match that digest. A graph edge proves only that an edge is represented. Neither establishes source authority, causal truth or claim truth.

## 3. Position and activation

| Property | Rule |
|---|---|
| Position | `18`, fixed and immutable |
| Canonical engine ID | `007` |
| Predecessor | TRACE `006`, position `17` |
| Successor | CHANGE `005`, position `19` |
| Criticality | `CONDITIONAL` |
| Trigger | A cause, dependency, evidence or record link is present, or the task/policy requires link validation. |
| Trigger true | LINK must be invoked. A validation failure is not SKIPPED. |
| Trigger false | ARC may assign SKIPPED only with a registered skip-reason code. |
| Prior stop condition | ARC assigns ABORTED if dispatch has stopped. |

Every opened ARC run retains all 39 positions exactly once. LINK does not create, remove, duplicate, reorder or compact a position. ARC—not LINK—owns the run-level slot outcome `FIRED`, `SKIPPED`, `FAILED` or `ABORTED`.

## 4. Relationship classes and CAUSE separation

LINK must preserve these relationship classes:

| Relationship class | Meaning | May populate CAUSE? |
|---|---|---:|
| `CAUSAL_PREDECESSOR` | Earlier record asserted to be a cause of the current record | Yes, subject to the strict CAUSE rule and causal-support policy |
| `DEPENDENCY` | Declared prerequisite, derivation input or structural dependency | No |
| `EVIDENCE` | Record/claim bound to evidence receipt and artifact | No |
| `PROVENANCE` | Source lineage or acquisition history | No |
| `GENERAL` | Other registered typed record relation | No |

`CAUSE` is `NONE` or an existing positive `SEQUENCE` lower than the current record's `SEQUENCE`. It represents an asserted causal predecessor only. LINK must not convert dependency, evidence, provenance or general relations into CAUSE. Chronology, sequence order, co-occurrence, shared source and dependency do not prove causation.

## 5. Canonical record boundary

The record remains exactly ten fields, in this exact order:

`SEQUENCE, LOCATION, MODE, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION, CAUSE`

LINK may inspect and hash-check the record snapshot but must not change it. Link IDs, target IDs, hashes, timestamps, signatures, identities, registry values, verdicts and validation statuses remain external metadata. None may be inserted as an eleventh record field.

## 6. Link-object contract

MSSV V2.0.0 §2.6 requires a separate immutable link object with at least:

1. Unique immutable `link_id`.
2. Source record `SEQUENCE` and canonical record hash.
3. Target evidence receipt ID and source artifact hash, where applicable.
4. Link kind from a versioned controlled registry.
5. Explicit direction and relationship semantics.
6. Creator principal, creation time and authenticated signature.
7. Schema and registry versions.
8. Verification status/evidence and revocation or supersession state.

The detailed proposal uses this candidate envelope (Item 009 must freeze the final schema):

| Field | Meaning |
|---|---|
| `link_id` | Immutable link identity |
| `ledger_id` | Source ledger identity |
| `source_record_sequence` | Positive source sequence |
| `source_record_sha256` | Hash of exact source-record canonical bytes |
| `target_kind` | `RECORD`, `EVIDENCE_RECEIPT`, `SOURCE_ARTIFACT` or `DEPENDENCY` |
| `target_id` | Immutable target identity |
| `target_sha256` | Target bytes/content hash where applicable |
| `link_kind_id` | Stable entry ID in pinned link-kind registry |
| `direction` | Explicit relationship direction; no implicit inversion |
| `relationship_semantics` | Registered relation semantics |
| `creator_principal_id` | Asserted/authenticated creator identity |
| `created_at_utc` | UTC creation timestamp |
| `schema_id`, `schema_version` | Link schema identity/version |
| `registry_id`, `registry_version`, `registry_digest` | Exact pinned registry identity/version/digest |
| `signature_envelope_ref` | Detached signature/key/algorithm reference, not secret key material |
| `verification_state` | External lifecycle state; caller text is not proof |
| `supersedes_link_id` | Optional immutable prior-link reference |

Both ends must be independently resolved and hash-checked. The receipt signature and claim binding must be checked by an approved trust boundary. LINK must not mutate the submitted link. Corrections require a new immutable link or an append-only supersession/revocation event.

## 7. Request and input boundary

The full proposal calls for an immutable request containing, at minimum:

- isolated TEST_ONLY run identity or opened production ARC identity;
- ledger identity;
- exact ten-field source record, canonical bytes and supplied digest;
- proposed/stored immutable link objects;
- read-only target/ledger snapshot;
- pinned link-kind registry;
- trust registry snapshot;
- signature-verification receipt bound to the exact link bytes;
- evidence-verification receipts where relevant;
- domain/cause policy snapshot;
- source/link/receipt/target schema versions;
- pinned execution context and bounded resource limits.

All inputs are untrusted until independently checked. Caller-supplied `PASS`, `signature_valid`, identity or verification-state strings are not evidence.

## 8. Preconditions and source/target resolution

Before returning a structural result, LINK must check:

1. Engine identity and position are exactly `007` and `18`.
2. The selected execution profile is permitted.
3. Source record has exactly ten fields in canonical order and valid field types.
4. Source record bytes recompute to the supplied source digest.
5. Source sequence and ledger identity agree across the record, link and snapshot.
6. Link object has the exact schema and unique immutable ID.
7. Link-kind registry ID/version/digest is pinned and recomputed.
8. Link kind exists, is enabled and specifies target kind, direction and semantics.
9. Source and target endpoints independently resolve in the pinned snapshot.
10. Exact target bytes recompute to the declared target digest.
11. Target kind and ledger match the link definition.
12. Resource limits are respected.
13. Signature/trust/authority evidence is obtained from the approved verifier boundary before any production-valid state can be asserted.

Missing, ambiguous, stale, revoked, mismatched or untrusted values fail closed or remain explicitly unresolved. No ambient filesystem, network, database, clock or trust-store access is permitted by the pure candidate implementation.

## 9. CAUSE validation

If source `CAUSE` is `NONE`, LINK must not invent an earlier record. A causal-predecessor link supplied alongside `CAUSE=NONE` is inconsistent and must be rejected.

If source `CAUSE` is an integer:

1. It must be a positive integer; Boolean values and numeric strings are invalid.
2. It must be strictly lower than source `SEQUENCE`.
3. The referenced sequence must exist in the same pinned ledger snapshot.
4. The target record's ten-field bytes and hash must independently match.
5. The target sequence/hash must identify the exact earlier record.
6. The registered relation class must be `CAUSAL_PREDECESSOR`.
7. The linked target sequence must equal the source record's `CAUSE` value.
8. The declared causal-support method/policy must be pinned and satisfied before Gate 5 can pass.

A valid earlier record reference does not itself prove causation. A result may establish structural reference integrity while retaining `CAUSAL_SUPPORT_UNRESOLVED`. Such a result cannot satisfy Gate 5 or enable MODE 1 promotion.

## 10. Dependency, evidence and general-link validation

**Dependencies:** both endpoints, target hashes, registry entry, direction and relation semantics must validate. LINK does not infer a causal relation. Cycle restrictions apply only when a specific approved link kind/policy declares them.

**Evidence:** the link must bind the exact source claim hash to the receipt and artifact hashes. Receipt identity, claim binding and artifact bytes must match. Signature, issuer authority, method approval, revocation, expiry and evidential sufficiency require trusted external verification; a TEST_ONLY structural check cannot supply them.

**Provenance and general links:** remain typed external relations. They cannot be silently relabelled as CAUSE.

## 11. Outputs

For each fired LINK invocation, the engine may produce a deterministic set of per-link structural results containing:

- link ID and test-only link-object digest;
- source record sequence/hash;
- target kind, ID and hash, plus sequence where the target is a record;
- registry ID/version/digest and relation class;
- direction and relationship semantics;
- structural checks performed;
- unresolved trust, signature, revocation, causal-support or policy checks;
- explicit non-claims and a deterministic TEST_ONLY report digest.

A result digest is not a signature. The result is external metadata and is never inserted into the ten-field record. The local candidate does not issue a production validation receipt, ARC event, ledger commit or truth verdict.

## 12. Error and failure behaviour

The normative error catalogue and Item 009 mapping control production codes. The proposal identifies relevant MSSV errors, including `ENGINE_ID_MISMATCH`, `ENGINE_CONTRACT_VIOLATION`, `STEP_PRECONDITION_FAILED`, `STEP_OUT_OF_ORDER`, `FIELD_COUNT_INVALID`, `FIELD_VALUE_INVALID`, `CAUSE_NOT_EARLIER`, `CAUSE_NOT_FOUND`, `RECORD_HASH_MISMATCH`, `EVIDENCE_HASH_MISMATCH`, `EVIDENCE_SIGNATURE_INVALID`, `KEY_NOT_TRUSTED`, `KEY_REVOKED`, `AUTHORITY_UNRESOLVED`, `POLICY_VERSION_UNAPPROVED`, `IDEMPOTENCY_CONFLICT` and ARC integrity errors.

Proposed LINK-specific examples include `LINK_OBJECT_INVALID`, `LINK_ID_DUPLICATE`, `LINK_KIND_UNKNOWN`, `LINK_KIND_REVOKED`, `LINK_REGISTRY_UNPINNED`, `LINK_ENDPOINT_NOT_FOUND`, `LINK_DIRECTION_INVALID`, `LINK_SEMANTICS_INVALID`, `LINK_SIGNATURE_UNVERIFIED`, `LINK_TARGET_HASH_MISMATCH`, `LINK_CLAIM_BINDING_MISMATCH`, `LINK_LEDGER_MISMATCH`, `LINK_POLICY_UNRESOLVED` and `LINK_RESOURCE_LIMIT_EXCEEDED`.

These LINK-local names are not asserted to be registered production error IDs. Item 009 must map/freeze them. Unknown errors fail closed. An invoked failure is never converted into SKIPPED after the fact.

## 13. Determinism, replay and concurrency

For identical source bytes, link bytes, target/ledger snapshot, registry, trust snapshot, receipts, policy, schemas, implementation version, limits and declared time context, the structural result should be deterministic.

Durable idempotency, replay prevention, concurrent validation, atomic persistence and read-back belong to approved adapter/store boundaries. The local pure function does not claim to provide them.

## 14. Security and TEST_ONLY boundary

This build is restricted to isolated synthetic fixtures and in-memory inputs. It performs no network access, filesystem access, production database reads, signing, signature verification, key custody, trust registry authentication, ARC persistence, LOG commit, record mutation or production sequence allocation.

The implementation can recompute test-fixture hashes and validate structure. It cannot authenticate creator identity, prove signatures, verify revocation against a trusted live registry, determine causal sufficiency, or establish truth. Every output marks trust as `NOT_AUTHENTICATED_TEST_ONLY` and Gate 5 as ineligible.

`DRY_RUN` and `PRODUCTION` are not accepted by this candidate. A TEST_ONLY result cannot be promoted in place to PRODUCTION.

## 15. Required conformance coverage

The local suite covers identity/position; exact ten-field record shape/order; source/target hash checks; ledger binding; registry digest/pinning/entry state; link identity uniqueness; direction and semantics; target-kind matching; timestamp form; CAUSE earlier-sequence and link matching; distinction among dependency/evidence/provenance/general relations; evidence claim/artifact binding; duplicate IDs; size/count limits; determinism; immutability; refusal of production mode; and explicit non-claims for signatures, Gate 5, ARC and ledger persistence.

Production conformance still requires trusted registry/signature/revocation verification, full evidence receipt checks, domain causal-support policy, durable idempotency, concurrency, persistence/read-back, canonical ARC integration and supported-platform tests.

## 16. Decisions required from Item 009

Item 009 must freeze:

1. Exact link-object and request/receipt schemas and canonical serialization.
2. Link-kind registry schema, stable IDs and relation semantics.
3. Direction/inversion rules and endpoint-type matrix.
4. Link-cycle rules per relation class, if any.
5. Signature algorithm/format and trusted verifier interface.
6. Trust registry, signer authority, key rotation, expiry, revocation and supersession behaviour.
7. Ledger snapshot/record resolver consistency model.
8. Target hash definitions for each target kind.
9. Exact CAUSE and Gate 5 receipt schema and aggregation semantics.
10. Domain-specific causal-support policy and evidence method.
11. Error/result code registry and mapping to ARC outcomes.
12. Idempotency, replay and concurrency semantics.
13. Resource and timeout limits.
14. Persistence transaction, event schema and independent read-back.
15. Whether LINK only validates pre-authenticated links or may create proposed envelopes. This candidate follows the conservative validation-only rule.
16. Official Item 007 and Item 009 file allocations via Item 001; this package does not invent or ratify them.

## 17. Production qualification gates

Production qualification remains blocked until all applicable conditions are evidenced:

- Item 001 confirms the implementation allocation/path and Item 009 contract/test allocations.
- Item 009 ratifies the complete contract and error/result mappings.
- Link-kind and trust registries are approved, signed, current and revocation-checked.
- Both link endpoints are independently resolved and hash-verified.
- Signatures, creator authority and evidence receipt binding are independently verified.
- CAUSE strictly references an existing earlier record and applicable causal-support policy passes.
- Historical links are immutable and corrections are append-only.
- Determinism, negative/security, replay, concurrency and integration tests pass.
- ARC position-18 outcome, event persistence and independent read-back pass.
- Windows/Python 3.11 and other supported platform runs are evidenced.
- Independent qualification binds the exact source/test/package digests.

## 18. Status

| Deliverable | Status |
|---|---|
| Canonical identity `007` / LINK / position `18` / SKILL | DEFINED by MSSV V2.0.0 |
| Responsibility and conditional activation | DEFINED by MSSV V2.0.0 |
| Item 007 filename `007.27_POS18_LINK_LNK.py` | PROPOSED; Item 001 allocation NOT_VERIFIED; preserve as ID_PENDING until confirmed |
| Item 009 contract ID/path | ID_PENDING — NOT_ALLOCATED_OR_VERIFIED |
| Item 009 test ID/path | ID_PENDING — NOT_ALLOCATED_OR_VERIFIED |
| Test-only structural implementation | BUILT |
| Package-local tests | 62/62 PASS in this container after final rerun |
| Trusted signature/authority verification | NOT_IMPLEMENTED |
| Causal sufficiency / Gate 5 | NOT_IMPLEMENTED; always ineligible in TEST_ONLY |
| Durable idempotency / concurrency | NOT_IMPLEMENTED |
| ARC / LOG / ledger integration | NOT_TESTED |
| Windows / Python 3.11 | NOT_TESTED |
| Contract ratification | NOT_DONE |
| Production qualification | NOT_QUALIFIED |

**Acceptance boundary:** a local source file, unit-test pass, deterministic hash or self-generated result does not establish an authenticated link or production Gate 5. LINK remains a TEST_ONLY candidate until the contract, trusted registries, signature verifier, causal-support policy, Item allocations, ARC persistence and independent verification have passed.
