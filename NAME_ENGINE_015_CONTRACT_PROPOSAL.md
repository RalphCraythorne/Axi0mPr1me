# NAME Engine 015 (NME) — Item009 contract proposal

**Status:** `PROPOSED_NOT_RATIFIED`; candidate behaviour is `TEST_ONLY` only.  
**Canonical engine ID:** `015` — NAME.  
**Canonical firing position:** `08`.  
**Class:** `SKILL`.  
**Proposed implementation class:** `EntityIdentifier`.  
**Implementation candidate:** `NAME_ENGINE_015_TEST_ONLY.py` (`FILE ID: NOT_ALLOCATED`).  
**Conformance candidate:** `test_name_engine_015_testonly.py` (`FILE ID: NOT_ALLOCATED`).  
**Normative authority:** Item005 / MSSV V2.0.0, owner-ratified. V2.1.0 remains unratified and is not operative.  
**Source binding note:** MSSV V2.0.0 §17 crosswalk maps step 08 / ID 015 / NAME to `EntityIdentifier` and requires stable identity; ambiguous text alone is insufficient.  
**Created:** 2026-12-31; Africa/Johannesburg.

## 1. Authority and canonical identity

NAME is canonical engine ID `015`, firing position `08`, and class `SKILL`. Engine ID is a permanent identity; firing position is a separate property. The candidate MUST NOT substitute position 15 (SEE, canonical ID 035), create an additional engine, or dispatch itself at another position.

The proposed class name is `EntityIdentifier`. The name/class/path mapping is design-level until included in an approved controlled binding manifest and validated against the real dispatcher.

## 2. Purpose

NAME identifies an entity or item represented by an upstream mention. It resolves the mention against a pinned, versioned entity-registry snapshot and returns either one stable registered entity ID or a held result that preserves the ambiguity, absence or conflict.

The central safety invariant is: **a stable entity identity MUST NOT be inferred from ambiguous text alone.**

## 3. Responsibility

NAME MUST:

1. Receive entity mentions and term/definition outputs from the preceding understanding stages, with the exact mention text and upstream provenance reference carried forward.
2. Resolve only against an explicitly supplied, pinned entity-registry snapshot.
3. Bind the selected entity ID to the exact registry ID, registry version and snapshot reference used for resolution.
4. Apply an explicit, deterministic matching policy; this candidate uses case-sensitive, code-point-exact canonical-name and registered-alias matching only.
5. Use supplied structured context only to eliminate candidates that contradict a registered qualifier. Missing context MUST NOT be invented.
6. Return one `RESOLVED` result only when exactly one registered identity remains, or when an explicit entity-ID hint is cross-checked against a registered canonical name/alias and context.
7. Return `AMBIGUOUS`, `UNRESOLVED` or `CONFLICT` without assigning an entity ID when uniqueness or consistency cannot be established.
8. Preserve mention ID, source reference and source span in the result envelope.
9. Produce deterministic output for the same mention set, registry snapshot and implementation version.

## 4. Explicit non-responsibilities

NAME MUST NOT:

- create, mint, reserve or persist new entity IDs;
- decide whether a proposition is true or false;
- establish source authenticity or authenticate the publisher of a mention;
- perform fuzzy, probabilistic, substring, transliteration, case-folded or implicit Unicode-normalized matching;
- infer missing qualifiers, jurisdiction, date, legal status or other context;
- resolve a physical location (PLACE, ID 010, position 09 owns that work);
- define the meaning of a term (DEFINE, ID 011, position 07) or the vocabulary match (WORD, ID 013, position 06);
- alter any of the ten PRIME record fields or append an eleventh field;
- allocate SEQUENCE (ORDER, ID 020, position 11 owns sequence allocation);
- write the canonical ledger, open/close ARC, create slot events, or promote MODE 0 to MODE 1;
- issue `VERIFIED1` or bypass any of the seven promotion gates.

## 5. Inputs

The proposed input is a sequence of `EntityMention` values:

| Field | Requirement |
|---|---|
| `mention_id` | Non-empty unique identifier within this invocation. |
| `surface_text` | Exact mention string as received; no trimming or normalization. |
| `source_ref` | Required upstream source/provenance reference. |
| `source_span` | Optional `(start, end)` byte/character locator; interpretation must be fixed by the upstream contract. |
| `context` | Optional, explicit string key/value qualifiers; absent keys remain unknown. |
| `explicit_entity_id` | Optional asserted pointer; must exist in the pinned registry and be cross-checked against the exact name/alias and context. |

The registry input is an immutable snapshot containing registry ID, registry version, snapshot reference and entries. Each entry contains entity ID, canonical name, aliases, entity type and optional qualifiers. The candidate accepts only `approval_state=TEST_ONLY_FIXTURE`.

## 6. Matching and disambiguation rules

1. The candidate compares the complete `surface_text` to the complete canonical name and registered aliases using exact, case-sensitive string equality.
2. It MUST NOT silently trim spaces, fold case, normalize Unicode, transliterate, tokenize, match substrings or apply fuzzy similarity.
3. A candidate entry is excluded only when an explicitly supplied context key contradicts a qualifier on that entry. A missing context key does not count as a match and does not disqualify an entry.
4. No remaining candidates → `UNRESOLVED`, with `entity_id=null`.
5. More than one remaining candidate → `AMBIGUOUS`, with `entity_id=null` and the sorted candidate IDs preserved.
6. Exactly one remaining candidate → `RESOLVED` with its registered ID.
7. An explicit ID absent from the pinned snapshot → `CONFLICT`.
8. An explicit ID whose entry does not accept the exact name/alias or whose qualifiers conflict with supplied context → `CONFLICT`.
9. An explicit ID that passes the registry/name/context cross-check can select that entry even when the surface label is otherwise shared; this is an asserted-ID cross-check, not authentication of the identity assertion.
10. NAME never creates an entity from a no-match or ambiguous result.

## 7. Output and state

The result envelope contains canonical engine identity/position, implementation version/profile, registry ID/version/snapshot reference/digest, and one resolution for each input mention. Each resolution carries:

- `mention_id`;
- `status`: `RESOLVED`, `AMBIGUOUS`, `UNRESOLVED` or `CONFLICT`;
- `entity_id` (only when `RESOLVED`);
- sorted `candidate_entity_ids`;
- `matched_by`;
- a bounded reason token;
- original `source_ref` and `source_span`.

These are engine output/envelope fields, not additions to the ten-field PRIME record. A `RESOLVED` outcome means only that this candidate matched one registry entry under the declared test policy; it is not proof that the entity exists in reality or that the underlying proposition is true.

## 8. Preconditions and postconditions

**Preconditions:** canonical binding must be ID 015/position 08; the mention list is non-empty and well-formed; mention IDs are unique; a non-empty, pinned registry snapshot is supplied; its IDs are unique; its status is explicitly TEST_ONLY fixture; and the invocation profile is TEST_ONLY.

**Postconditions:** each input mention yields exactly one resolution in original input order; no unresolved/ambiguous/conflicting result has an entity ID; all selected IDs belong to the exact supplied snapshot; source references/spans are carried through; the input values are not mutated; no files/network/ledger/ARC writes occur; and output digest is reproducible for pinned inputs.

## 9. Determinism and digest semantics

The candidate serializes its output envelope using UTF-8 JSON with sorted object keys, compact separators and no non-finite numbers, then calculates SHA-256. This digest is a local TEST_ONLY content digest only. It is not the canonical PRIME ten-field record hash, a digital signature, an approved registry digest, proof of source authenticity or a truth seal.

Registry entry order does not affect the snapshot digest; alias arrays and candidate IDs are sorted for stable output. Input mention order is preserved because it is an explicit ordered input.

## 10. Errors and fail-closed behaviour

The candidate uses existing MSSV error identifiers only:

- `INPUT_EMPTY` — no mentions supplied.
- `ENGINE_CONTRACT_VIOLATION` — malformed input, duplicate mention ID, invalid object shape or attempt to use a non-TEST_ONLY profile.
- `ENGINE_ID_MISMATCH` — invocation attempts another canonical ID.
- `STEP_OUT_OF_ORDER` — invocation attempts another firing position.
- `AUTHORITY_UNRESOLVED` — missing, empty or not-explicitly-test-only registry snapshot.

Unknown errors MUST fail closed under the governing MSSV rule. The per-mention resolution `reason` tokens are output explanations, not new canonical error codes.

## 11. Execution profile, side effects and ARC

The supplied candidate accepts `TEST_ONLY` only. `DRY_RUN` and `PRODUCTION` are rejected because this package does not implement their authority/profile controls. The engine performs in-memory matching only. It has no filesystem or network capability, does not persist identities, does not create ARC events and does not touch a ledger.

In the canonical run, ARC remains responsible for the single run-level slot outcome at position 08. Per-mention resolutions are auxiliary claim/item-level results and MUST NOT become additional canonical firing positions or additional run-level slot events.

## 12. Required conformance coverage

Item009 should allocate and approve the permanent test identity, then extend the tests to cover:

1. exact engine ID/name/class/position and binding-manifest identity;
2. exact canonical-name and registered-alias matches;
3. unresolved no-match, ambiguity, repeated aliases and context disambiguation;
4. explicit-ID valid, absent, mismatched and context-conflicting cases;
5. no fuzzy, substring, case-fold or Unicode-normalization behaviour;
6. duplicate entity IDs, mention IDs, aliases and context keys;
7. missing/empty/unpinned/stale/unapproved/signed-invalid registry cases when production registry support exists;
8. output determinism, canonical digest recomputation and registry-version binding;
9. source reference/span preservation and exact upstream lineage;
10. multi-mention ordering and non-mutation;
11. negative attempt to mint IDs or mutate the ten-field record;
12. profile isolation and proof of no ledger/ARC/production writes;
13. real registry signature verification, revocation, concurrency, restart/recovery and dispatcher integration before production qualification.

Mock-only and synthetic tests cannot qualify production NAME execution.

## 13. Decisions required before ratification / production qualification

Item009 and the controlled-registry owner must freeze: the production entity-registry schema and authority; canonical ID namespace and ID issuance owner; alias lifecycle/versioning; temporal validity and entity merges/splits; identifier revocation/supersession; context/qualifier vocabulary; locale/language policy; Unicode/case/normalization policy; same-name collision policy; identity evidence threshold; multi-entity mention behaviour; source-span interpretation; registry signing/key trust/revocation; snapshot freshness; binding-manifest class/version; ARC per-claim envelope; error-registry extensions; concurrency and persistence semantics; and whether external lookup is allowed under a separate authorized acquisition component.

Until those decisions are approved and the real controlled registry, dispatcher, ARC and persistence are integrated and independently tested, the production engine status remains `NOT_QUALIFIED`.

## 14. Candidate disposition

| Deliverable | Status |
|---|---|
| Canonical identity | DEFINED — ID 015 / NAME |
| Canonical firing position | DEFINED — 08 |
| Class / proposed binding class | SKILL / EntityIdentifier |
| MSSV authority | V2.0.0 owner-ratified; V2.1.0 not operative |
| Item007 permanent file ID/path | NOT_ALLOCATED / NOT_VERIFIED |
| Item009 contract file ID/path | NOT_ALLOCATED / NOT_VERIFIED |
| Item009 conformance-test file ID/path | NOT_ALLOCATED / NOT_VERIFIED |
| Binding-manifest approval | NOT_PROVED |
| Candidate implementation | BUILT — TEST_ONLY |
| Local conformance-style tests | See PACKAGE_STATUS.json |
| User Windows / Python 3.11 test | NOT_TESTED |
| Canonical dispatcher / ARC integration | NOT_TESTED |
| Production entity registry / signatures | NOT_IMPLEMENTED / NOT_TESTED |
| Production qualification | NOT_QUALIFIED |

**Acceptance condition:** NAME is not complete merely because strings can be looked up. It must preserve stable identity references and exact provenance, hold ambiguity and conflict, use a formally approved entity registry and resolution policy, be bound to ID 015 at position 08 in the signed controlled manifest, and pass independent contract, runtime, ARC and recovery tests.
