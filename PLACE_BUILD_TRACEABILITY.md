# PLACE build traceability — Engine ID 010 / Position 09

This file separates direct ratified requirements from implementation choices introduced in the TEST_ONLY candidate. It is not an Item 009 ratified contract.

| Requirement | Authority / basis | Candidate implementation | Evidence |
|---|---|---|---|
| Engine ID 010 is PLACE, a SKILL | MSSV V2.0.0 §§3.2–3.3 | `CANONICAL_ENGINE_ID=10`, `NAME=PLACE`, `CLASS=SKILL` | Tests 001–002 |
| PLACE is firing position 09 | MSSV V2.0.0 §4 | `CANONICAL_STEP_NO=9`; wrong ID/position rejected | Tests 003–004 |
| Position 09 resolves location/context after NAME and before PACK | MSSV V2.0.0 §4 | accepts upstream mentions with source reference and explicit context | Tests 011–030 |
| LOCATION is one canonical value/identifier; ambiguous location is not guessed | MSSV V2.0.0 §2.2 | only unique exact registry match returns `location_id`; ambiguous/unresolved results have null ID | Tests 011–027, 050 |
| Context memory is explicit; inferred context is not fact | MSSV V2.0.0 §11 | supplied qualifiers are preserved; absent qualifiers are never inferred; missing registry context yields unresolved | Tests 021–022, 029, 042, 047 |
| Context is checked before a state-changing action | MSSV V2.0.0 §11 | in-memory resolution only; no state-changing actions are implemented | Tests 045–047 |
| Ten-field record remains exactly ten fields | MSSV V2.0.0 §§2.1–2.6 | output is an external resolution envelope; no record mutation or SEQUENCE | Test 045 |
| Engine execution is deterministic for pinned inputs | MSSV V2.0.0 §11.1; §16 | pinned TEST_ONLY registry, exact policy ID, deterministic registry/output digests | Tests 031–033, 043–044 |
| Controlled registries require stable IDs and versioned envelopes | MSSV V2.0.0 §1.2 | stable `entry_id`; strict registry schema/version/canonicalization; recomputed digest | Tests 031–041 |
| Source/provenance must remain explicit | MSSV V2.0.0 §§2.6, 5 | `source_ref` required; `source_span` passed through without interpretation | Tests 028–030 |
| Only TEST_ONLY synthetic fixtures are accepted in this candidate | Candidate safety boundary; no approved production location registry/signature service supplied | production profiles and non-fixture registry approval states rejected | Tests 005, 035–036 |

## Candidate policy choices requiring Item 009 approval

- Exact case/code-point matching; no trimming, case folding, Unicode normalization, transliteration, substring or fuzzy matching.
- `prime-location-registry/1.0` envelope and stable `entry_id`/alias/qualifier model.
- Location type vocabulary: `CONTINENT`, `COUNTRY`, `ADMIN1`, `ADMIN2`, `CITY`, `LOCALITY`, `ADDRESS`, `SITE`, `OTHER`.
- Explicit context qualifiers use exact string equality. If a supplied context key is absent from an entry, the engine holds the result rather than treating the key as matched.
- `RESOLVED`, `AMBIGUOUS`, `UNRESOLVED`, `CONFLICT` result vocabulary.
- Candidate resource limits documented in BUILD_README.md.
- Candidate canonicalization IDs `PLACE-REGISTRY-CJSON-1` and `PLACE-OUTPUT-CJSON-1`; these are implementation-local and are not claimed to be JCS/RFC 8785 or a ratified PRIME canonicalization standard.

## Unimplemented production gates

Real location registry authority/signature/revocation/freshness, location ontology and alias governance, temporal/geospatial semantics, source-span schema, production adapter, binding-manifest approval, dispatcher and ARC integration, persistence/recovery, Windows/Python 3.11 platform runs, independent verification and production qualification.
