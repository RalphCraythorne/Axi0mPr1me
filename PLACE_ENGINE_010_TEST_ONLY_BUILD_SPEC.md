# PRIME Engine 010 — PLACE (Position 09)
## TEST_ONLY candidate build specification

**Document status:** Build specification for the preserved TEST_ONLY candidate; not a normative Item 009 contract.  
**Canonical engine ID:** `010` — PLACE  
**Canonical firing position:** `09`  
**Class:** `SKILL`  
**Candidate implementation class:** `LocationResolver`  
**Candidate version:** `0.1.0`  
**Proposed Item 007 filename:** `007.18_POS09_PLACE_PLC.py` — filename preserved; formal allocation not verified here.  
**Item 009 PLACE contract:** No dedicated ratified PLACE contract was present in the inspected candidate materials.  
**Execution profile:** `TEST_ONLY` only.  
**Production status:** `NOT_QUALIFIED`.

---

## 1. Purpose and responsibility

PLACE resolves explicit location mentions against a pinned, synthetic `TEST_ONLY_FIXTURE` location-registry snapshot. Its responsibility is location/context resolution for the canonical LOCATION field. It may return a location identifier and canonical location value only when the candidate's exact matching and context checks yield a unique resolved candidate.

The implementation is deliberately conservative. It returns one of `RESOLVED`, `AMBIGUOUS`, `UNRESOLVED`, or `CONFLICT`. Ambiguous or unresolved results do not receive a location ID or canonical location value.

## 2. Canonical identity and firing position

| Property | Value | Status |
|---|---|---|
| Engine ID | `010` | Canonical mapping |
| Name / acronym | `PLACE / PLC` | Canonical mapping / candidate metadata |
| Firing position | `09` | Canonical mapping |
| Class | `SKILL` | Canonical mapping |
| Implementation class | `LocationResolver` | Candidate binding name |
| Version | `0.1.0` | Candidate version |
| Item 007 implementation filename | `007.18_POS09_PLACE_PLC.py` | Proposed filename; Item 001 allocation not verified |
| Item 009 contract/test ID | Not assigned in this package | No ID invented |

Engine ID, firing position, Item 007 implementation file ID, and Item 009 contract/test IDs are separate namespaces. `007.18` is retained as a proposed filename, not promoted to a registered ID by this package.

## 3. Position in the PRIME flow

PLACE fires at position 09 after NAME (Engine ID `015`, position 08) and before PACK (Engine ID `014`, position 10). This is the position mapping described by the candidate's MSSV V2.0.0 traceability material. PLACE does not change firing order or dispatch engines itself.

## 4. Request interface

The candidate's request envelope requires:

- `canonical_engine_id` — exactly `10`;
- `canonical_step_no` — exactly `9`;
- `profile` — exactly `TEST_ONLY`;
- `mentions` — ordered location mentions;
- `registry` — the pinned fixture registry envelope.

Each mention requires `mention_id`, exact `surface_text`, and `source_ref`. Optional values include opaque JSON `source_span`, explicit string `context` qualifiers, and an `explicit_location_id` hint. Mention order is preserved. Duplicate mention IDs, missing source references, empty surfaces, unknown request fields and invalid values are rejected.

## 5. Registry envelope

The synthetic registry envelope contains exactly:

- `schema_id`;
- `schema_version`;
- `registry_id`;
- `registry_version`;
- `canonicalization_id`;
- `snapshot_ref`;
- `approval_state`;
- `entries`;
- `content_digest`.

Only `approval_state = TEST_ONLY_FIXTURE` is accepted. The candidate validates the schema/version/canonicalization identifiers, registry content digest, stable entry IDs, entry structure, aliases, location types, explicit qualifier maps, parent references and acyclic hierarchy. The supplied registry's digest is an integrity/content digest, not an authority signature.

A registry entry has an `entry_id`, `canonical_value`, `aliases`, `location_type`, `parent_location_id`, and `qualifiers`. Supported candidate location-type values are `CONTINENT`, `COUNTRY`, `ADMIN1`, `ADMIN2`, `CITY`, `LOCALITY`, `ADDRESS`, `SITE`, and `OTHER`.

## 6. Resolution rules

1. Matching is full-string, case-sensitive and code-point-exact.
2. There is no trimming, case folding, Unicode normalization, transliteration, tokenization, substring matching, fuzzy matching, geocoding or external lookup.
3. Registry strings must already be NFC. Input text is not normalized.
4. Supplied context can exclude a candidate where the registry explicitly declares a contradiction.
5. A context key absent from a registry entry is not assumed to match; the result remains unresolved and records missing context keys.
6. Multiple surviving candidates remain `AMBIGUOUS`; candidate IDs are returned in stable sorted order.
7. An explicit location ID is only a hint. It must exist and be cross-checked against the exact mention and supplied context.
8. Parent references must resolve inside the registry and the hierarchy must be acyclic.
9. Result and registry digests establish integrity only; they do not establish authenticity, truth or signed authority.

## 7. Output and result states

The output is an external resolution envelope. The result preserves mention identity, source reference, optional source span and explicit context. It carries registry binding information and deterministic output digest metadata as implemented by the candidate.

- `RESOLVED`: unique exact candidate; a location ID and canonical value may be emitted.
- `AMBIGUOUS`: multiple candidates remain; no location ID/value is selected.
- `UNRESOLVED`: no match or context is insufficient/unknown; no location ID/value is guessed.
- `CONFLICT`: explicit ID or input assertions conflict with the pinned candidate evidence; no location ID/value is accepted.

These are candidate result states, not a ratified Item 009 status/error contract.

## 8. Determinism and integrity

The candidate uses implementation-local canonicalization identifiers `PLACE-REGISTRY-CJSON-1` and `PLACE-OUTPUT-CJSON-1`, sorted deterministic JSON serialization, and SHA-256 content/output digests. These identifiers are not claimed to be JCS/RFC 8785 or a ratified PRIME canonicalization standard.

Tests exercise registry digest binding, row-order invariance, alias-order invariance, tamper detection and deterministic output for pinned inputs.

## 9. Resource limits

The current implementation applies candidate-local limits:

| Resource | Limit |
|---|---:|
| Registry entries | 50,000 |
| Mentions per call | 1,000 |
| Aliases per entry | 256 |
| Context qualifiers | 64 |
| Text characters | 4,096 |
| Source-span object | 64 KiB |
| Canonical registry payload | 16 MiB |
| JSON nesting depth | 32 |

These are implementation safeguards only. They are not owner-ratified global PRIME limits and require Item 009/security review before any production use.

## 10. Ten-field record protection

PLACE returns an external resolution envelope. It does not create or mutate the canonical ten-field record:

`SEQUENCE, LOCATION, MODE, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION, CAUSE`

It does not allocate `SEQUENCE`, write a ledger row, create an ARC event, infer any missing record field, alter MODE 0/MODE 1, infer claim truth, or promote `VERIFIED1`.

## 11. Explicit non-responsibilities

This candidate does not infer current user location, GPS, IP location, jurisdiction, country, region or parent location. It does not contact geocoders, maps, external services, databases or network endpoints. It does not mint location IDs, authenticate upstream source identity, verify signatures or revocation, adjudicate truth, persist state, dispatch other engines, or control ARC lifecycle.

## 12. Conformance suite

The supplied test file contains 53 tests. Coverage includes canonical identity and position; wrong-ID/position and non-TEST_ONLY rejection; input and schema validation; exact matching; alias and duplicate-name handling; context contradiction and missing-context behaviour; explicit-ID cross-checks; mention order and provenance preservation; registry digest, tamper and hierarchy validation; deterministic output; no record writes or context inference; and resource-limit enforcement.

## 13. Test evidence and README discrepancy

The original machine-readable `TEST_RECEIPT.json` records 53 tests run, zero failures, zero errors, zero skips and exit code 0 on CPython 3.13.5 / Linux x86_64. The original `BUILD_README.md` still says 50/50 in its qualification table. That stale line is preserved unchanged in this package for provenance; the receipt and actual rerun agree on 53/53. This package does not rewrite the original README or treat its 50 count as current evidence.

The package rerun is performed against the exact preserved implementation/test bytes using Python 3.13.5 in this build environment. Windows and Python 3.11 remain `NOT_TESTED`.

## 14. Authority and ratification gaps

No dedicated PLACE-specific Item 009 contract was found in the accessible candidate materials. The detailed registry schema, exact-match policy, qualifier semantics, result-state vocabulary, implementation-local canonicalization IDs and limits remain candidate policy choices requiring Item 009 review and ratification.

Before production qualification, the owners must define and approve the production registry authority, stable ID namespace, signatures/keys and revocation/freshness policy, location ontology and aliases, language/locale/Unicode policy, hierarchy and temporal-boundary semantics, source-span schema, production adapter and binding manifest, ARC request/result/event evidence, persistence/recovery, independent verification, and supported runtime/platform profile.

## 15. Qualification status

| Gate | Status |
|---|---|
| Candidate source/test preserved byte-for-byte | PASS |
| Candidate source/test hashes match upstream manifest | PASS |
| Current test suite | PASS — 53/53 |
| Syntax compilation (in-memory; no bytecode artefact) | PASS |
| ZIP CRC/read-back | PASS — package result |
| Item 001 formal allocation of proposed implementation filename | NOT_VERIFIED |
| Dedicated Item 009 contract | NOT_FOUND / NOT_RATIFIED |
| Production location registry/signature/revocation | NOT_IMPLEMENTED |
| Canonical binding manifest | NOT_PROVED |
| Dispatcher / ARC integration | NOT_TESTED |
| Windows / Python 3.11 | NOT_TESTED |
| Independent production qualification | NOT_TESTED |
| Production use | NOT_QUALIFIED |

## 16. No-mutation statement

This package is built from materialized Library copies. It does not access or modify `Z:\39_ENGINES`, any user workstation folder, or the Axi0mPr1me Git repository. It makes no formal Item 001 or Item 009 allocation, no renames, no canonical winner selection, no installation, no commit and no push.
