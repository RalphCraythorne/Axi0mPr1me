# PRIME Engine 011 — DEFINE (position 07)

**Package status:** TEST_ONLY candidate; not registered, bound, ratified at contract level, or production qualified.  
**Canonical identity:** Engine ID `011` / `DEFINE` / acronym `DEF`  
**Firing position:** `07`  
**Class:** `SKILL`  
**Proposed implementation class:** `DefinitionRegistry`  
**Authority baseline:** owner-ratified MSSV V2.0.0; `Axi0mPr1me_MASTER_SPECIFICATION.md`  
**Item 007 implementation ID/path:** NOT_ALLOCATED_OR_VERIFIED  
**Item 009 contract/test IDs:** NOT_ALLOCATED_OR_VERIFIED

## Responsibility

The master specification assigns DEFINE the transition **Terms → versioned meanings** and the responsibility **resolve an approved versioned definition**. Position 07 is MANDATORY. DEFINE must resolve the definition or explicitly preserve it as unresolved; it cannot skip the slot or invent a meaning.

This candidate is a read-only resolver. It accepts an immutable `TEST_ONLY_FIXTURE` registry snapshot and an exact query from the preceding WORD stage. It returns one of:

- `RESOLVED` — exactly one approved, active, applicable definition matched;
- `UNRESOLVED` — no approved active applicable definition exists;
- `AMBIGUOUS` — multiple applicable meanings exist across scopes;
- `CONFLICT` — multiple overlapping approved versions exist in the same scope;
- `INVALID` — request schema is invalid; ARC slot outcome is `FAILED`.

A semantic `UNRESOLVED`, `AMBIGUOUS`, or `CONFLICT` outcome still means the mandatory DEFINE slot **FIRED** and reported its result. Invalid request/configuration is a failure, never a skip.

## Key boundaries

1. Matching is exact and case-sensitive. No trimming, casefolding, NFKC/NFC normalization, fuzzy matching or silent alias expansion is performed.
2. Registry version, entry version, language, effective interval and scope are explicit. `as_of` must be pinned and timezone-aware.
3. Before post-PACK domain assignment, only `GLOBAL` definitions can resolve. Domain-specific definitions are not guessed. When a domain is explicitly supplied, global and domain-specific matches that both apply remain ambiguous; the engine invents no precedence.
4. Candidate, rejected, revoked and superseded entries are not accepted as approved definitions.
5. Prior definitions are never rewritten. This candidate has no authoring, approval, supersession or persistence API.
6. Definition resolution is a separate semantic result. No value is inserted into the ten-field PRIME record as an eleventh field; none of the ten fields is changed.
7. DEFINE does not determine claim truth, assess evidence, change MODE, assign SEQUENCE, control ARC or commit LOG.
8. Snapshot and receipt digests use `DEFINE-TEST-ONLY-CANON-1`. They prove only identity of package-local serialized bytes. They are not production JCS, signatures, authenticated approval, authority or truth evidence.

## Interface

```python
from DEFINE_ENGINE_011_TEST_ONLY import DefinitionRegistry

snapshot = {
    "registry_id": "TEST-DEFINE-REGISTRY",
    "registry_version": "0.1.0",
    "snapshot_status": "TEST_ONLY_FIXTURE",
    "entries": [{
        "definition_id": "DEF-TERM-001-V1",
        "term_id": "TERM-001",
        "term_text": "example",
        "meaning": "A synthetic fixture definition.",
        "definition_version": "1.0.0",
        "language": "en",
        "scope_id": "GLOBAL",
        "approval_state": "APPROVED",
        "effective_from": "2026-01-01T00:00:00Z",
        "effective_to": None,
        "supersedes_definition_id": None,
    }],
}

engine = DefinitionRegistry(snapshot)
result = engine.execute({
    "term_text": "example",
    "term_id": "TERM-001",
    "language": "en",
    "as_of": "2026-12-31T12:00:00Z",
    "source_ref": "WORD-TOKEN-001",
    "mode": 0,
})
```

The `APPROVED` field above is only a synthetic fixture declaration. The class explicitly labels the snapshot unauthenticated and TEST_ONLY. Do not use this fixture shape as a production trust decision.

## Run tests

Python 3.11+ standard library only:

```powershell
py -3.13 -W error::ResourceWarning -m unittest discover -s tests -p "test_*.py" -v
```

No third-party packages are required.

## Deliberately not implemented

- production definition registry, registry signatures, owner authority or approval verification;
- authoritative definition schema, vocabulary, ontology or domain-policy artefacts;
- Item 009 normative contract or formally allocated contract/test IDs;
- canonical Item 007 binding manifest, dispatcher or real engine integration;
- ARC 41-event persistence, event signatures or independent close verification;
- ledger, ORDER/LOG, database writes, source retrieval, or network access;
- production canonical serialization (including JCS-RFC8785);
- production qualification or MODE 1 promotion.

## Historical-source disposition

The historical 10-PRIME `DefinitionEngine` source was not reused. Its creation/write path, mutable JSON storage and unpinned semantics do not satisfy this candidate's read-only resolution boundary. Historical source presence is not treated as evidence of current Axi0mPr1me conformance.
