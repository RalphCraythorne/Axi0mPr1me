# PRIME Engine 010 — PLACE (TEST_ONLY candidate)

**Canonical engine ID:** `010`  
**Canonical firing position:** `09`  
**Name / acronym:** `PLACE / PLC`  
**Class:** `SKILL`  
**Proposed implementation class:** `LocationResolver`  
**Proposed Item 007 file:** `007.18_POS09_PLACE_PLC.py`  
**Implementation version:** `0.1.0`  
**Execution profile:** `TEST_ONLY` only  
**Authority:** owner-ratified MSSV V2.0.0. V2.1.0 is not operative.

## 1. Source basis and limitation

The build follows the ratified MSSV V2.0.0 requirements for PLACE:

- §3.2: Engine ID `010` is PLACE and resolves location and context.
- §4: PLACE is firing position `09`, after NAME (ID `015`, position `08`) and before PACK (ID `014`, position `10`).
- §4.2: position 09 is mandatory; failure is a run-stopping failure under the normal ARC rules.
- §5: PLACE is applicable to LOCATION and is context-aware; it must not turn inferred context into fact.
- §11: context awareness requires reading explicit context before state-changing work.
- §2: LOCATION is one canonical location value/identifier; an ambiguous location remains unresolved rather than guessed.

The Library contains `NAME_ENGINE_015_CONTRACT_PROPOSAL.md` as a relevant adjacent-engine precedent, and PLACE source/binding manifests. It does not currently expose a separate dedicated PLACE contract/specification file. The binding manifest describes the older `LocationResolver` source as a partial implementation: limited aliases/caller-provided map; no approved location authority; runtime import, instantiation and adapter execution untested; dispatch not proved. This package is therefore a fresh implementation candidate, not a claimed repair of recovered legacy source bytes.

## 2. Responsibility implemented

PLACE accepts ordered location mentions produced by upstream processing, each with:

- `mention_id`
- exact `surface_text`
- required `source_ref`
- optional opaque JSON `source_span`
- optional explicit `context` string qualifiers
- optional `explicit_location_id` hint

It resolves only against a pinned `TEST_ONLY_FIXTURE` location-registry snapshot. The registry envelope contains `schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `snapshot_ref`, `approval_state`, `entries`, and `content_digest`. Each entry has a stable `entry_id`, canonical value, aliases, location type, parent ID and explicit string qualifiers.

Resolution outcomes are `RESOLVED`, `AMBIGUOUS`, `UNRESOLVED` and `CONFLICT`. A location ID and canonical location value are returned only for `RESOLVED`.

## 3. Resolution rules

1. Full-string, case-sensitive, code-point-exact matching only.
2. No trimming, case folding, Unicode normalization, transliteration, tokenization, substring search, fuzzy matching, geocoding or external lookup.
3. Registry strings must already be NFC. Input text is not normalized; the original text is retained.
4. A supplied context qualifier can disqualify a candidate only when the pinned registry explicitly declares a contradictory value.
5. A missing registry qualifier does not prove a match. The result remains unresolved with the missing context keys stated.
6. Multiple remaining candidates remain ambiguous, with sorted stable candidate IDs retained.
7. An explicit location ID is only a hint: it must exist in the snapshot and be cross-checked against the exact surface and supplied context. This does not authenticate the identity assertion.
8. Parent references must resolve within the registry, and the hierarchy must be acyclic.
9. Registry and result digests are integrity/content identifiers only. They are not signatures, authenticity proof, source verification or truth seals.

## 4. Boundaries

The candidate does not:

- infer current user location, GPS, IP location, jurisdiction, region, country or parent location;
- contact a geocoder, map service, database or network endpoint;
- create or mint location IDs;
- authenticate the origin of the upstream mention or verify evidence signatures;
- decide whether any PRIME proposition is true;
- write or mutate the ten-field record;
- allocate SEQUENCE, create ARC events, write a ledger, dispatch another engine or promote MODE 0 to MODE 1.

All provenance, context qualifiers and source spans are external result-envelope metadata. The ten-field record remains exactly ten fields.

## 5. Test command

Run from the folder containing both Python files:

```powershell
py -3.13 -W error::ResourceWarning -m unittest -v test_007_18_POS09_PLACE_PLC.py
```

The authoring environment used CPython 3.13.5. Python 3.11 and Windows were not tested in this run.

## 6. Qualification status

| Gate | Status |
|---|---|
| Candidate source created | DONE |
| Local Python 3.13.5 conformance-style suite | PASS — 50/50 |
| Syntax compilation | PASS |
| Exact Item 009 contract ratification | NOT_DONE |
| Permanent Item 007 file allocation/read-back | NOT_DONE |
| Signed production location registry | NOT_AVAILABLE / NOT_TESTED |
| Production registry signature verification | NOT_IMPLEMENTED |
| Canonical binding-manifest approval | NOT_PROVED |
| Canonical dispatcher / ARC integration | NOT_TESTED |
| Windows | NOT_TESTED |
| Python 3.11 | NOT_TESTED |
| Independent qualification | NOT_TESTED |
| Production | NOT_QUALIFIED |

## 7. Decisions Item 009 / controlled-registry owner must freeze

- Production location-registry schema, owner, stable ID namespace and signature/key policy.
- Approved location-type and qualifier vocabularies.
- Alias governance, locale/language policy, Unicode normalization and collision policy.
- Hierarchy and containment semantics, including time-dependent boundary changes.
- Whether coordinates, address parsing, geospatial uncertainty or temporal validity are in scope (not implemented here).
- Source-span format and exact relationship to upstream NAME/READ/CONVERT artifacts.
- Context-reference authentication, registry freshness, revocation and supersession semantics.
- Production resolution and ambiguity adjudication rules.
- Binding-manifest version, ARC request/result envelope and required event evidence.

Until those decisions are ratified and real controlled artefacts, dispatcher, ARC, platform and independent checks are complete, this remains a TEST_ONLY candidate.

## 8. Candidate resource limits

The current candidate enforces: 50,000 registry entries; 1,000 mentions per call; 256 aliases per entry; 64 context qualifiers per mention/entry; 4,096 characters per required text value; 64 KiB per source-span object; 16 MiB for canonical registry payloads; and JSON nesting depth 32. These are local implementation safeguards, not owner-ratified global PRIME limits. Item 009 / security review must approve or replace them before production.
