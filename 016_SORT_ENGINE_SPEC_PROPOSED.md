# PRIME ENGINE SPECIFICATION — 016 SORT (SRT)

**Document status:** PROPOSED — NOT RATIFIED  
**Authority baseline:** Owner-ratified MSSV V2.0.0 and `Axi0mPr1me_MASTER_SPECIFICATION.md`  
**Canonical engine ID:** `016`  
**Canonical firing position:** `20`  
**Engine:** `SORT`  
**Acronym:** `SRT` (filename alias; not a separate identity)  
**Class:** `SKILL`  
**Implementation owner:** Item 007 — PRIME Runtime Core  
**Contract and conformance-test owner:** Item 009 — Semantic Tester  
**Proposed implementation file:** `007.29_POS20_SORT_SRT.py`  
**Proposed implementation class:** `ClassificationEngine`  
**Item 009 contract/test file IDs:** NOT_ALLOCATED_HERE — Item 001 allocation required  
**Execution profile for initial implementation:** `TEST_ONLY`

---

## 1. Canonical identity and invariants

SORT is canonical Engine ID `016`, firing position `20`, and class `SKILL`.

Engine identity and firing position are separate properties. `016` identifies SORT permanently; `20` is its immutable position in the 39-engine sequence. SORT is not Engine ID `020` ORDER, which fires at position `11`.

The canonical sequence around SORT is:

| Position | Engine ID | Engine | SORT relationship |
|---:|---:|---|---|
| 17 | 006 | TRACE | Supplies source/provenance lineage references. |
| 18 | 007 | LINK | Supplies validated dependency/evidence/cause links. |
| 19 | 005 | CHANGE | Supplies the current version candidate and supersession references. |
| **20** | **016** | **SORT** | **Classifies the applicable record/claim into an approved class.** |
| 21 | 023 | COMPARE | May compare the record or classification result under its own contract. |

SORT is one of the 29 SKILLS. It is not a SPINE, ORC, ARC controller, or additional firing position. No helper, classifier model, ontology adapter, or test harness may create a 40th canonical engine.

## 2. Purpose

SORT classifies an applicable PRIME record or atomic claim into a class explicitly defined by a pinned, approved classification scheme.

Its result must be deterministic, traceable to the exact input record/claim, and reproducible from the pinned classification artefacts and algorithm version. The selected class must be a registered class identifier; free-text labels alone are not authoritative.

The master specification's binding proposal names `ClassificationEngine` and requires versioned deterministic classification, with domain conflicts held.

## 3. Core responsibility

**Input:** an applicable record/claim and a declared classification request.  
**Operation:** resolve the record's classification using the approved, version-pinned class scheme and deterministic rules.  
**Output:** an external classification result bound to the exact record/claim hash and the classification artefact versions.

SORT does not edit the ten-field record. Its classification result is separate metadata/event evidence and must not be added as an eleventh field.

### 3.1 Primary field relevance

The canonical field-to-engine mapping names `TARGET` as SORT's directly relevant ten-field value. The implementation may use approved contextual inputs and other record fields when the pinned classification policy expressly requires them, but it must preserve which field/value caused the class assignment and must not silently substitute `SOURCE` for `TARGET`.

The input PRIME record retains exactly these ten fields, in this order:

1. `SEQUENCE`
2. `LOCATION`
3. `MODE`
4. `SOURCE`
5. `RELATION`
6. `TARGET`
7. `QUANTITY`
8. `RESULT`
9. `OBSERVATION`
10. `CAUSE`

The class result, class label, confidence/score, classifier version, explanations, timestamps, hashes, and event references belong in external metadata, not in the ten-field record.

## 4. Critical distinction: SORT versus ARC ORC domain assignment

There are two different operations and they must not be merged.

### 4.1 Earlier ARC ORC domain/family assignment

After position `10` PACK and before position `11` ORDER, ARC ORC assigns each atomic claim exactly one approved domain and one family using the PACK candidate, original source span, converted representation, parsed/resolved outputs, declared task type/context, and pinned domain ontology/classifier.

That decision is an ARC controller checkpoint. It is not SORT, is not position `20`, and is not an additional canonical engine position. It must not be inferred from the 128 × 24 activation matrix.

### 4.2 SORT at position 20

SORT operates only at its fixed position `20`, after TRACE, LINK, and CHANGE. It applies the registered classification scheme relevant to the record/claim's `TARGET` and approved context. It does not retroactively assign, replace, or repair the earlier ARC domain/family decision.

If SORT's registered classification scheme uses domain-related classes and it detects a material conflict with the domain/family already assigned by ARC ORC, SORT must return a held/conflict result with references to both decisions. It must not overwrite the ARC decision or invent an adjudication. A resolution requires an authorised, separately recorded controller/adjudication event and, where required, a new ARC run.

The fact that both operations may use ontology data does not make them the same operation. The exact taxonomy used by SORT must be pinned in its own contract; it must not be assumed to be identical to the 128-domain catalogue unless a controlled artefact explicitly binds them.

## 5. Firing, activation, and criticality

SORT is fixed at position `20` in every canonical run manifest. Its baseline criticality is `CONDITIONAL`:

- If a registered classification is required for the claim/task and the approved activation/precondition rules are satisfied, SORT must fire.
- If no registered classification is required, SORT receives a reasoned `SKIPPED` run-level outcome using a registered skip-reason code.
- If classification is triggered but the required registry, version, input binding, or policy is missing/invalid, SORT must fail closed. It must not convert an invoked failure into a skip.

The 128 × 24 activation matrix governs positions `11–34`, including position `20`, but does not override the separate 39-position criticality table. A matrix `SKIP` cannot override a true CONDITIONAL trigger. A missing, unsigned, stale, revoked, malformed, or inconsistent production activation artefact blocks production dispatch.

The engine returns its classification sub-result; ARC owns the one run-level outcome for position `20` (`FIRED`, `SKIPPED`, `FAILED`, or `ABORTED`) and the overall run status (`COMPLETE`, `PARTIAL`, `FAILED`, or `UNSEALED`). Per-claim classifications are subordinate events and do not create extra firing positions.

## 6. Non-responsibilities and prohibited behaviour

SORT MUST NOT:

1. Perform ARC ORC's post-PACK/pre-ORDER domain/family assignment.
2. Decide whether position `20` is activated; ARC owns activation and dispatch.
3. Reorder, add, remove, merge, duplicate, or bypass any canonical engine position.
4. Allocate or change `SEQUENCE`; that belongs to ORDER.
5. Change, rewrite, normalize, or delete any of the ten PRIME fields.
6. Add a `CLASS`, `CATEGORY`, `DOMAIN`, `CONFIDENCE`, or other eleventh field.
7. Treat an unregistered/free-text class label as an approved class.
8. Guess when the class scheme is missing, ambiguous, contradictory, or out of date.
9. Treat a classifier score, label, majority vote, or model output as evidence that a claim is true.
10. Change `MODE`, produce a MODE 1 record, or award any of the seven promotion gates.
11. Resolve source authenticity, evidence independence, claim/evidence match, quantity validity, cause/provenance, or durable commit; those belong to their respective engines/gates.
12. Change an ARC domain assignment or use the activation matrix as the class taxonomy.
13. Persist a canonical ledger row or claim a committed record; LOG owns durable ledger commit.
14. Use an unpinned online model or external taxonomy at runtime without an approved, recorded version and deterministic interface.

## 7. Required inputs

The implementation contract must define an immutable request containing, at minimum:

| Input | Requirement |
|---|---|
| `arc_run_id` | Open ARC run identity. |
| `claim_id` | Exact atomic claim/record identity. |
| `record_hash` | Digest of the exact canonical ten-field record representation supplied by the approved serializer. |
| `record_fields` | Exactly ten canonical fields in canonical order; validation only, no mutation. |
| `target_value` | Exact value/reference from `TARGET`; must agree with `record_fields.TARGET`. |
| `classification_request_id` | Unique request identity for this SORT operation. |
| `classification_scheme_id` | Explicit classification scheme identifier. |
| `classification_scheme_version` | Pinned scheme version. |
| `class_registry_digest` | Digest of the exact approved class registry used. |
| `classifier_id` / `classifier_version` | Exact deterministic classifier and version. |
| `ruleset_id` / `ruleset_version` | Exact selection, precedence, ambiguity, and conflict rules. |
| `context_refs` | Approved contextual/source-span references, if required by the scheme. |
| `domain_assignment_ref` | Existing ARC domain/family decision reference; read-only, when available. |
| `activation_ref` | ARC's approved position-20 activation decision and reason context. |
| `idempotency_key` | Replay and concurrency control. |
| `execution_profile` | `TEST_ONLY`, `DRY_RUN`, or separately authorised `PRODUCTION`. |

Missing mandatory input or mismatch between `target_value`, the supplied record, and `record_hash` fails closed. The engine must not accept caller-provided `validated=true`, `approved=true`, or `integrity_pass=true` flags as proof.

## 8. Approved class registry

The class registry is a controlled artefact independent of the ten-field record. The Item 009 contract must freeze its schema and validation rules.

At minimum, each class definition should provide:

- stable `class_id` and canonical label;
- parent class ID, if hierarchical;
- scheme ID and scheme version;
- definition and scope;
- aliases/synonyms as non-authoritative lookup aids;
- applicable record/claim types and permitted TARGET value types;
- precedence/exclusivity rules;
- valid-from/valid-until or lifecycle state;
- deprecated/replaced-by references without deleting history;
- owner/authority, approval state, digest, signature, and revocation information where production policy requires them.

Only classes in the pinned, currently approved registry are selectable. Aliases resolve to a stable class ID under explicit versioned rules; alias collisions remain ambiguous and must be held.

The class registry must not be populated dynamically from classifier guesses or untrusted input. A new or altered class requires a versioned registry change and the required approval/signature process.

## 9. Classification procedure

The following procedure is normative for the proposed contract. Item 009 must convert it into exact input/output schemas and test vectors before ratification.

1. **Bind the request.** Verify canonical engine identity `016`, position `20`, open ARC identity, claim identity, activation reference, record hash, and exact ten-field order/types.
2. **Check immutability.** Recompute or independently verify the record digest using the approved canonical serializer; verify `TARGET` is identical to the field value. Keep the original bytes/representation unchanged.
3. **Pin artefacts.** Load and verify the approved class registry, classifier, scheme, and ruleset versions/digests. Reject missing, unapproved, stale, or revoked artefacts.
4. **Resolve applicability.** Confirm that the class scheme applies to this record/claim type and the requested target scope. If it does not apply, return the contract-defined non-applicable result; do not fabricate a class.
5. **Extract approved features.** Use only declared inputs, transformations, fields, source spans, and context references. Every derived feature must be reproducible and traceable to the exact source representation.
6. **Generate candidates deterministically.** Apply the pinned rules/classifier. Any model-assisted component must be frozen, versioned, and deterministic under the contract; otherwise the result remains advisory and cannot select an authoritative class.
7. **Resolve precedence.** Apply only a predeclared registry precedence/tie-break rule. Do not use arrival order, iteration order, hash-map order, nondeterministic sampling, or an unrecorded human preference.
8. **Check ambiguity/conflict.** If two or more materially distinct classes remain and the registry has no approved deterministic resolution, return a held/ambiguous result with candidate references. Do not pick the first or most convenient class.
9. **Check domain consistency.** If a domain/family decision is supplied by ARC, verify the SORT result does not contradict a declared crosswalk/constraint. A conflict is recorded and held; SORT cannot alter the ARC decision.
10. **Construct result metadata.** Bind the class ID, scheme/registry/ruleset/classifier digests, input record hash, TARGET reference, reason codes, candidate/ambiguity information, and ARC run/position identity.
11. **Canonicalize and digest.** Serialize the result under the contract's canonical JSON profile, reject duplicate keys/non-finite values, calculate the result digest, and preserve exact canonical bytes.
12. **Read back.** Independently re-read any persisted TEST_ONLY result and recompute the digest. Production persistence and signature requirements remain subject to approved storage/authority profiles.
13. **Return to ARC.** Return the result reference and digest. ARC alone records the run-level position-20 outcome and event-chain links.

## 10. Output contract

The output is a classification result object outside the ten-field PRIME record.

The exact schema ID/version is reserved for Item 009 to allocate and ratify. The proposed content includes:

| Output property | Meaning |
|---|---|
| `classification_result_id` | Unique result identity. |
| `arc_run_id` / `claim_id` | Run and atomic claim binding. |
| `engine_id` / `position` | Must be `016` / `20`. |
| `input_record_hash` | Hash of the exact input record representation. |
| `target_binding` | Exact field and target reference/value digest. |
| `classification_status` | Contract-defined result such as `CLASSIFIED`, `UNRESOLVED`, `AMBIGUOUS`, `CONFLICT`, or `NOT_APPLICABLE`. These are proposed sub-result labels, not ARC slot outcomes. |
| `selected_class_id` | Stable approved class ID when and only when classification succeeds. |
| `selected_class_label` | Registry label for display; not the identity key. |
| `parent_path` | Registered hierarchy path, if applicable. |
| `candidate_class_ids` | Retained alternatives when ambiguity/conflict exists. |
| `reason_codes` | Versioned reasons explaining selection, hold, or non-applicability. |
| `scheme_id` / `scheme_version` | Pinned classification scheme. |
| `class_registry_digest` | Digest of exact class registry. |
| `classifier_id` / `classifier_version` | Pinned classifier identity. |
| `ruleset_id` / `ruleset_version` | Pinned deterministic decision rules. |
| `feature_refs` | Exact references to the input spans/features used. |
| `domain_assignment_ref` | Read-only ARC assignment reference, where applicable. |
| `result_digest` | Digest of canonical classification result bytes. |

A successful class assignment must include exactly one selected primary class unless an explicitly approved multi-label policy is defined. Until such a policy is ratified, ambiguous multi-class results are held rather than emitted as multiple authoritative classes.

## 11. Determinism, reproducibility, and idempotency

For identical canonical record bytes, TARGET value, context references, class registry, classifier, scheme, ruleset, activation decision, and implementation version, SORT must produce identical classification content and result digest.

All inputs that can affect classification must be explicit and pinned. Hidden clocks, live web lookups, mutable global vocabularies, locale-dependent parsing, non-deterministic sampling, unseeded model inference, unpinned embeddings, and unordered candidate selection are prohibited in an authoritative classification path.

- Same idempotency key and same canonical request: return the prior verified result.
- Same idempotency key with changed record, TARGET, registry, classifier, or ruleset digest: reject with the registered idempotency conflict error.
- Changed class scheme or ruleset: create a new versioned classification result; never overwrite the historical result.
- A deprecated/revoked class remains visible in historical results but cannot be newly selected where policy forbids it.
- Result persistence must use exclusive/transactional creation and independent read-back under the approved storage profile.

A digest establishes byte identity only. It is not a signature, owner approval, class validity, or proof that the classification is semantically correct.

## 12. MODE and truth protection

SORT may classify either MODE 0 or MODE 1 records if the pinned class scheme permits that record type. The classification result does not change MODE.

A classification label is not evidence of truth. A class such as `VERIFIED`, `TRUE`, `OFFICIAL`, `SAFE`, or a similar label must not be treated as a verdict merely because it appears in a taxonomy. Truth/policy evaluation belongs to RULE and CHECK under their own contracts.

SORT supplies none of the seven MODE 0-to-MODE 1 promotion gates. It cannot substitute for PROVE, CHECK, LINK, PACK, or LOG. `VERIFIED1` cannot be emitted or inferred from a SORT result.

## 13. ARC and inter-engine integration

ARC owns:

- the position-20 activation/criticality decision;
- the canonical dispatch binding and implementation version;
- the single run-level slot outcome;
- per-claim sub-result aggregation;
- event-chain persistence and closure verification.

SORT receives a bounded request and returns a bounded result. It does not open/close ARC, set the run status, create another step, or alter another engine's outcome.

| Upstream/downstream | Contract boundary |
|---|---|
| PACK 014 / position 10 | Supplies the ten-field candidate. SORT does not rebuild it. |
| ORDER 020 / position 11 | Owns SEQUENCE/order allocation. SORT cannot edit sequence. |
| MAP 022 / position 12 | May supply a graph reference; SORT cannot change graph identity. |
| GRID 021 / position 13 | May supply a matrix reference; SORT cannot change matrix identity. |
| SEE 035 / position 14 | May supply an observation reference; SORT cannot create observations. |
| STATE 036 / position 15 | Supplies run/claim state; SORT cannot change it. |
| ACT 037 / position 16 | Any action must already be authorised elsewhere; SORT is not an action engine. |
| TRACE 006 / position 17 | Supplies provenance references. |
| LINK 007 / position 18 | Supplies validated dependency/evidence/cause links. |
| CHANGE 005 / position 19 | Supplies current version and supersession lineage. |
| COMPARE 023 / position 21 | May consume the classification result under its own comparison policy. |
| PROVE 008 / position 30 | Evidence assessment remains separate; a class assignment is not proof. |
| RULE 031 / position 31 | Applies declared truth/policy rules. |
| CHECK 032 / position 32 | Validates record, evidence, applicable gates, and contract compliance. |
| LOG 038 / position 35 | Persists approved event/record and integrity evidence. |

## 14. Errors and failure behaviour

The implementation must use the ratified MSSV V2.0.0 error catalogue and any approved extension. It must not emit invented codes as canonical errors.

Relevant existing error classes include:

- `ENGINE_BINDING_MISSING`, `ENGINE_BINDING_DUPLICATE`, `ENGINE_ID_MISMATCH`, `ENGINE_VERSION_UNPINNED`;
- `ENGINE_CONTRACT_VIOLATION`, `STEP_PRECONDITION_FAILED`, `STEP_OUT_OF_ORDER`, `STEP_ABORTED`;
- `POLICY_VERSION_UNAPPROVED`, `AUTHORITY_UNRESOLVED`;
- applicable hash/integrity, registry, and idempotency errors already present in the controlled catalogue.

Item 009 must map the following proposed conditions to exact approved error/reason codes before implementation ratification:

| Condition | Required behaviour |
|---|---|
| Record schema/order/field mismatch | Fail closed; no class output. |
| TARGET does not match the record | Fail closed; no class output. |
| Record hash mismatch | Fail closed; preserve diagnostic evidence. |
| Missing/stale/revoked class registry | Fail closed if classification is triggered. |
| Unregistered class ID or alias collision | Hold or fail under the pinned registry policy; never guess. |
| Multiple classes with no approved tie-break | `AMBIGUOUS`/held sub-result. |
| Conflict with ARC domain/family decision | `CONFLICT`/held sub-result; ARC assignment remains unchanged. |
| Unknown classifier/ruleset version | Fail closed. |
| Result persistence/read-back mismatch | Fail/UNSEALED as required by the trust layer. |
| Duplicate request with different content | Reject as idempotency conflict. |

A mandatory/triggered engine failure must not be converted to `SKIPPED`. ARC determines whether the run becomes `FAILED`, `PARTIAL`, or `UNSEALED` from the persisted slot/event evidence and the governing lifecycle rules.

## 15. Execution profiles

| Profile | Permitted behaviour |
|---|---|
| `TEST_ONLY` | Synthetic record fixtures, synthetic class registries and deterministic fixture classifiers. No production class authority, ledger commit, or production dispatch. |
| `DRY_RUN` | Validate an intended classification request without committing a production result. `DRY_RUN` is an execution flag, not an ARC status. |
| `PRODUCTION` | Only with signed current class registry, approved deterministic classifier/ruleset, signed activation/criticality artefacts, approved binding manifest, authenticated execution authority, durable persistence, independent read-back, and release qualification. |

A TEST_ONLY class registry or fixture result must never be represented as a production classification.

## 16. Proposed implementation structure

**Proposed Item 007 file:** `007.29_POS20_SORT_SRT.py`  
**Proposed class:** `ClassificationEngine`  
**Proposed public operation:** `classify(request) -> ClassificationResult`

The module should contain only the SORT implementation and narrowly scoped supporting types. It must not implement ARC control, the canonical router, ORDER's sequence allocator, an evidence engine, a truth engine, or the ledger.

Suggested conceptual types (names remain subject to the Item 009 contract):

- `SortRequest` — immutable request carrying record binding and pinned class artefacts;
- `SortPolicy` — verified registry/classifier/ruleset snapshot;
- `ClassificationResult` — immutable external result and canonical digest;
- `SortError` — wrapper for approved MSSV error codes only.

The public operation should:

1. validate identity, position, request schema, field order, TARGET binding and record hash;
2. validate activation and pinned policy/registry artefacts;
3. run deterministic class selection;
4. retain unresolved/ambiguous/conflicting candidates without selecting arbitrarily;
5. generate canonical external metadata and digest;
6. persist only within the declared execution profile;
7. return result references for ARC to record.

Item 001 must confirm file ID `007.29` and exact path before publication. Item 009 must allocate exact contract/test file IDs; do not derive those IDs from firing position `20`.

## 17. Required conformance tests

The Item 009 suite must include, at minimum:

### Identity and registration

1. Canonical ID is exactly `016`.
2. Firing position is exactly `20`.
3. Class is exactly `SKILL`.
4. Binding resolves to the approved `ClassificationEngine` version.
5. A different engine ID at position 20 is rejected.
6. SORT does not create or dispatch a 40th engine.

### Record and TARGET integrity

7. Exact ten-field order is accepted.
8. Missing, extra, reordered, or wrongly typed fields are rejected.
9. TARGET binding mismatch is rejected.
10. Record-hash mismatch is rejected.
11. Original ten-field bytes/values remain unchanged after classification.
12. Class result is external metadata, not an eleventh field.

### Registry and policy

13. Known registered class resolves to the expected stable class ID.
14. Unknown class/alias is not accepted.
15. Duplicate alias/colliding definitions are held or rejected.
16. Missing, stale, revoked, unsigned, or unapproved production registry blocks production use.
17. Unknown classifier/ruleset version fails closed.
18. Deprecated class behaviour follows the pinned registry policy.
19. Precedence/tie-break is deterministic and versioned.

### Ambiguity and conflict

20. Ambiguous candidate set is retained and not guessed.
21. Multi-class output is rejected unless an explicit approved multi-label policy exists.
22. Domain conflict with ARC's earlier assignment is held and never overwrites ARC's assignment.
23. No-domain/held input does not fabricate a domain or activation row.

### Activation and ARC lifecycle

24. False CONDITIONAL trigger yields a reasoned SKIPPED slot outcome from ARC.
25. True trigger invokes SORT and cannot be overridden by matrix SKIP.
26. Missing preconditions on a triggered call fail; they do not become a skip.
27. ARC records exactly one run-level slot outcome for position 20.
28. Per-claim results remain auxiliary sub-results, not extra positions.
29. SORT cannot open/close ARC or set overall run status.
30. A SORT failure cannot be rewritten as SKIPPED after execution.

### Determinism and persistence

31. Identical pinned inputs produce identical canonical result bytes/digest.
32. Changed registry/classifier/ruleset produces a distinct versioned result.
33. Same idempotency key/content replays the prior verified result.
34. Same key/different content is rejected.
35. Independent read-back reproduces the result digest.
36. Concurrent identical requests do not create conflicting result identities.
37. Result/tamper/corruption tests fail closed.

### Truth and mode separation

38. SORT does not alter MODE 0 or MODE 1.
39. A classification label cannot create a truth verdict.
40. SORT cannot emit VERIFIED1 or satisfy a promotion gate.

Tests must run against the exact implementation bytes and record the source digest, test digest, environment, Python version, invocation, output, exit code and result artefact. Mock-only tests do not qualify production dispatch or ARC integration.

## 18. Production qualification gates

Production SORT remains blocked until all applicable items are evidenced:

1. Item 001 confirms the implementation file ID/path and Item 009 contract/test allocations.
2. Item 009 ratifies the exact request/result schema, status semantics, error mapping, tie-break and multi-label policy.
3. A machine-readable class registry is versioned, canonically serialized, approved, signed, current and revocation-checked.
4. The classifier and decision rules are pinned, deterministic, versioned, and independently reproducible.
5. The signed 128 × 24 activation matrix and separate signed 39-position criticality artefact are current and bound into ARC_OPEN.
6. The approved 39-engine binding manifest binds canonical ID `016`, position `20`, implementation hash/version, and exact contract.
7. Tests cover contract behaviour, ambiguity/conflicts, all failure modes, idempotency, concurrency, storage/read-back, ARC aggregation and supported platforms.
8. Windows/POSIX and approved Python versions are tested under the declared deployment profile.
9. Independent qualification binds the exact candidate artefact digests and reports any unresolved defects.

No result from a synthetic registry or local test proves the production ontology, activation matrix, live dispatcher, ARC lifecycle, or production classification capability.

## 19. Current status

| Deliverable | Status |
|---|---|
| Canonical identity `016` | DEFINED by governing specification |
| Firing position `20` | DEFINED by governing specification |
| Class `SKILL` | DEFINED by governing specification |
| Responsibility: classify into approved class | DEFINED at architecture level |
| Field relevance `TARGET` | DEFINED in field-to-engine mapping |
| Proposed class `ClassificationEngine` | PROPOSED binding; runtime NOT_PROVED |
| Proposed implementation file `007.29` | PROPOSED; Item 001 confirmation required |
| Item 009 contract/test allocations | NOT_ALLOCATED_HERE |
| Detailed SORT request/result contract | PROPOSED; Item 009 review required |
| SORT implementation | NOT_BUILT in this deliverable |
| SORT conformance tests | NOT_RUN |
| Signed class registry | NOT_PROVED |
| Signed activation/criticality artefacts | NOT_PROVED |
| Canonical binding and ARC integration | NOT_PROVED |
| Production qualification | NOT_QUALIFIED |

## 20. Ratification checklist for Item 009

Item 009 must explicitly approve or return each of the following before this proposal can be called a ratified contract:

- the separation between ARC domain assignment and position-20 SORT;
- exact class-registry schema and relationship to the 128-domain/15-family catalogue;
- whether classification is single-label only or may be multi-label under a controlled extension;
- deterministic feature extraction, candidate generation, precedence, ambiguity and conflict rules;
- exact input/output schemas and canonical serialization;
- approved result-state vocabulary and error/reason-code mapping;
- idempotency, persistence, transaction and read-back behaviour;
- ARC auxiliary-event and per-claim aggregation interface;
- all conformance vectors and deployment/qualification criteria.

**Acceptance rule:** SORT is not complete because it returns a category string. It is complete only when an approved deterministic class assignment is bound to the exact record/TARGET, pinned registry and classifier versions, ambiguity/conflict rules, and ARC position-20 event evidence—without changing the ten-field record, domain checkpoint, truth status, or firing order.
