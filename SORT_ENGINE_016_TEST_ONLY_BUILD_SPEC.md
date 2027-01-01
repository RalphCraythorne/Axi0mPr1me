# PRIME Engine 016 SORT — TEST_ONLY Build Specification

**Status:** TEST_ONLY candidate built from `016_SORT_ENGINE_SPEC_PROPOSED.md` (PROPOSED / NOT RATIFIED).
**Canonical engine:** `016 SORT (SRT)`; **firing position:** `20`; **class:** `SKILL`.
**Proposed implementation filename:** `007.29_POS20_SORT_SRT.py` — **NOT ALLOCATED / Item 001 verification required**.
**Item 009 contract/test IDs:** NOT ALLOCATED.
**Production:** NOT QUALIFIED.

## 1. Implemented scope

This candidate implements a deterministic, fixture-only classifier that matches an exact `TARGET` string against a pinned `TEST_ONLY_FIXTURE` class registry and exact-value ruleset. It validates the identity/position activation reference, canonical ten-field order, record digest, TARGET binding, registry digest and version pins. It returns an external classification result with an integrity digest. `CLASSIFIED`, `UNRESOLVED`, `AMBIGUOUS`, and `CONFLICT` are candidate sub-result states. It retains ambiguity and does not choose an arbitrary class. A declared ARC domain-assignment constraint is read-only; a mismatch produces `CONFLICT`.

## 2. Canonical input record

The request record must contain exactly these fields in this order: `SEQUENCE, LOCATION, MODE, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION, CAUSE`. `SEQUENCE` must be a positive integer, `MODE` must be 0 or 1, and `TARGET` must be a non-empty string. The declared `target_value` must equal the record's `TARGET`. The record hash is checked using the local `SORT-TEST-CJSON-1` serializer. That serializer is implementation-local and is not JCS/RFC 8785 or a ratified PRIME serializer.

## 3. Fixture policy

`SortPolicy.from_test_fixture` creates a synthetic registry and exact-match ruleset with explicit IDs and versions. The registry must have `approval_state=TEST_ONLY_FIXTURE`; all referenced class IDs must exist and be active; duplicate IDs and hierarchy cycles are rejected. Rule matches use exact string equality only. Context predicates must match explicit `context_refs`. Unmatched targets return `UNRESOLVED`; multiple class IDs return `AMBIGUOUS`. The engine does not load an online model, production ontology, external taxonomy, or mutable class catalogue.

## 4. Activation and ARC boundary

The candidate requires a request-supplied activation reference for Engine ID `016`, position `20`, decision `FIRE`. It does not decide whether the position should fire, does not convert a false trigger into `SKIPPED`, and does not open/close ARC or assign run-level slot/run status. ARC must own activation, dispatch, aggregation and event persistence.

## 5. Output and mutation boundary

The classification result is a separate external metadata object. It records the input-record hash, TARGET digest, class selection or held candidates, policy version/digests, classifier/ruleset references, context refs, activation reference and result digest. The input record is deep-copied for validation and is not modified. No eleventh field is added. The engine does not allocate SEQUENCE, edit MODE, claim truth, produce `VERIFIED1`, satisfy promotion gates, write a ledger row, persist a result, or make Git/ARC changes.

## 6. Idempotency and limitations

The candidate keeps an in-process idempotency map protected by a thread lock. Identical request content with the same key replays the result; changed content with the same key is rejected. This is memory-only and is not durable, transactional, cross-process or production concurrency evidence. Result verification recomputes the local JSON digest; a digest is not a signature, authority proof or semantic correctness proof.

## 7. Test coverage

The package includes 42 `unittest` cases covering identity/position/class, proposed ID status, record field order and hash integrity, TARGET binding, activation binding, unknown and ambiguous classification, read-only domain conflict, input immutability, no eleventh field/MODE changes, deterministic output, idempotent replay/conflict, policy pin mismatch, production-profile rejection, result tamper detection, context predicates, registry validation, hierarchy cycles and fixture-only status.

## 8. Qualification status

| Gate | Status |
|---|---|
| Candidate implementation and tests | BUILT |
| Local unit tests | To be recorded in `evidence/TEST_RUN_RECEIPT.json` |
| Syntax / ZIP / manifest checks | To be recorded in package evidence |
| Item 001 allocation of `007.29` | NOT VERIFIED |
| Item 009 contract and test IDs | NOT ALLOCATED |
| Ratification of proposed SORT policy | NOT DONE |
| Production class registry/signatures/revocation | NOT IMPLEMENTED |
| ARC dispatcher/activation/persistence integration | NOT TESTED |
| Windows/Python 3.11 | NOT TESTED |
| Production qualification | NOT QUALIFIED |

## 9. No-mutation statement

Only a new TEST_ONLY package was created in the ChatGPT working container. No `Z:\39_ENGINES` path, Axi0mPr1me Git repository, user workstation, original source archive, or existing engine package was modified. No ID was formally allocated, no canonical winner was selected, and no commit or push was made.
