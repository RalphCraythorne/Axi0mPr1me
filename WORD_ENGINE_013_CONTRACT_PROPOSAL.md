# PRIME WORD Engine 013 — Item009 contract proposal

**Status:** `PROPOSED_NOT_RATIFIED`; implementation profile `TEST_ONLY` only.  
**Canonical engine ID:** `013` — WORD.  
**Canonical firing position:** `06`.  
**Class:** `SKILL`.  
**Proposed implementation class:** `LexiconResolver`.  
**Candidate implementation:** `WORD_ENGINE_013_TEST_ONLY.py`.  
**Candidate conformance test:** `test_word_engine_013_testonly.py`.  
**Item007 and Item009 file IDs/paths:** `NOT_ALLOCATED_OR_VERIFIED` in the currently inspected Library material. Do not infer a suffix from firing position.  
**Authority:** Item 003 / `003.01` MSSV V2.0.0, owner-ratified; source blob recorded in related package evidence as `8a8092832c03beede824cbdabad4cafe354cb560`. V2.1.0 is not operative.  
**Created:** 31 December 2026; Africa/Johannesburg.  
**Implementation qualification:** `NOT_QUALIFIED`.

## 1. Purpose and identity

WORD is canonical engine ID `013`, firing position `06`, class `SKILL`. The canonical binding crosswalk proposes `LexiconResolver` at `prime39/engines/lexiconresolver/engine.py`; that crosswalk describes a binding proposal, not proof of live dispatcher enforcement.

WORD resolves vocabulary and term matching under a pinned lexicon and pinned matching policy. It receives understood tokens from READ (ID `009`, position `05`) and returns matched canonical vocabulary entries, explicit registered aliases, ambiguity or unresolved results.

WORD is particularly applicable to `RELATION`, because the canonical field-to-engine mapping includes WORD among the eligible RELATION engines. The mapping is an eligibility rule, not a requirement that WORD invent or infer a predicate when no approved term is available.

## 2. Normative boundaries

WORD MUST:

1. Accept tokens produced by READ at position 05 and validate their source references and spans.
2. Resolve only against the exact lexicon snapshot bound to the run.
3. Use stable registry `entry_id` values, never array positions, as vocabulary identities.
4. Match only canonical values and explicitly registered surface forms/aliases.
5. Return the matched entry identity and canonical value only when one approved entry uniquely matches.
6. Return `AMBIGUOUS` with all candidate entry IDs when more than one entry matches the same best surface.
7. Return `UNRESOLVED` when no approved entry matches. Unknown terms are not silently replaced by a default.
8. Preserve the exact original token/phrase and source spans.
9. Bind every result to registry ID/version, distinct lexicon version, registry content digest, policy ID/version/digest and engine version.
10. Be deterministic for identical inputs and pinned versions.
11. Preserve MODE 0 or MODE 1 unchanged; never infer, promote, demote or rewrite it.
12. Return results to the controller; it does not independently create ARC events or durable records.

WORD MUST NOT:

- parse raw input in place of READ;
- select meanings/definitions (DEFINE, ID 011);
- resolve entity identity (NAME, ID 015);
- resolve physical location/context (PLACE, ID 010);
- assert that a permitted relation is factually true;
- decide evidence support, source authenticity, independence or any promotion gate;
- generate synonyms, translations, fuzzy matches, probabilistic matches or AI guesses;
- register or mutate vocabulary during resolution;
- change any of the ten PRIME fields or add an eleventh field;
- allocate SEQUENCE, build/commit records, write a ledger, append a canonical ARC event or promote MODE;
- access the network, execute registry-provided instructions or write files as a side effect.

## 3. Canonical record boundary

A committed PRIME record remains exactly these ten fields, in this order:

`SEQUENCE, LOCATION, MODE, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION, CAUSE`.

WORD's principal record-field relevance is `RELATION`. It resolves the lexical form representing a predicate against the controlled vocabulary. SOURCE remains the subject and TARGET remains the object/endpoint. A publisher, reviewer, author or evidence provider is not substituted into SOURCE by WORD.

Original surface text, source spans, lexicon IDs, registry versions, policy references, engine metadata, result status and digests are external result/provenance metadata. They MUST NOT be inserted into the ten-field record.

## 4. Position-06 contract

| Property | Required value |
|---|---|
| Canonical engine ID | `013` |
| Name | `WORD` |
| Acronym | `WRD` (candidate-local acronym) |
| Firing position | `06` |
| Class | `SKILL` |
| Proposed implementation | `LexiconResolver` |
| Required upstream engine | READ, ID `009` |
| Required upstream position | `05` |
| Output consumer | DEFINE, ID `011`, position `07` |

A caller cannot substitute a matching engine name at another position. WORD rejects a non-013 engine identity, any firing position other than 06, or upstream metadata other than READ 009 / position 05.

## 5. Input contract

The candidate API accepts an immutable `ReadBatch` containing:

- non-empty `arc_run_id`;
- `SourceDocument` with immutable original `raw_bytes`, `source_ref` and expected raw SHA-256;
- an immutable ordered tuple of READ `ReadToken` values;
- exact integer MODE `0` or `1` (`bool` is invalid);
- upstream engine ID `009`, upstream position `05` and a pinned parser version.

Each token supplies:

- unique `token_id`;
- exact `surface` string;
- half-open character span `[char_start, char_end)` into the original decoded UTF-8 source;
- half-open byte span `[byte_start, byte_end)` into the original byte stream;
- lexical scope `TERM` or `RELATION`.

### 5.1 Preconditions

WORD MUST fail closed if:

- READ identity or position is wrong;
- source bytes do not match the supplied SHA-256;
- source bytes are not strict UTF-8 for this candidate's text-token interface;
- the token list is empty;
- a token ID is duplicated;
- spans are negative, empty, out of bounds, overlapping or out of order;
- token surface differs from the original source character slice;
- byte and character spans do not map to the same original UTF-8 text;
- token scope is not `TERM` or `RELATION`;
- the lexicon or match policy is absent, malformed, unpinned or unsupported.

The candidate does not replace RECEIVE or CONVERT's raw-byte preservation responsibilities. Invalid/non-text source streams remain the preserved source artifact; this WORD text-token adapter blocks them rather than manufacturing a decoded replacement.

## 6. Lexicon registry contract

The registry envelope MUST contain exactly these top-level fields in this candidate interface:

- `schema_id` — `AXIOMPR1ME-LEXICON-REGISTRY-SCHEMA`;
- `schema_version`;
- `registry_id`;
- `registry_version`;
- `lexicon_version` — distinct immutable version identifier;
- `canonicalization_id`;
- `entries`;
- `content_digest`.

Every entry in this candidate interface contains exactly:

- `entry_id` — stable unique identity;
- `entry_kind` — `TERM` or `RELATION`;
- `canonical_value` — approved canonical vocabulary value;
- `surface_forms` — explicit registered aliases (array of strings).

The complete registry version and lexicon version are separate opaque identifiers. The registry version identifies the complete artefact; the lexicon version identifies the term/alias semantics. Neither may be inferred from file position, version-number ordering or array order.

### 6.1 Candidate digest limitation

The candidate implements a specifically named package-local canonicalization: `WORD_TEST_ONLY_JSON_CANON_V1`. It serializes strict UTF-8 JSON with deterministic key ordering and stable `entry_id` ordering for the digest. It does not claim to implement JCS/RFC 8785, the institutionally approved production canonicalizer, signature validation or production registry authentication. A registry with a different canonicalization ID is rejected.

The candidate accepts a registry snapshot only when explicitly labelled `TEST_ONLY_FIXTURE`. This is not a mechanism for authenticating a production registry. Production registry approval, signatures, key trust, revocation and authority remain outside this candidate.

## 7. Matching policy

Every resolver instance receives a fixed `WordMatchPolicy` with:

- stable `policy_id` and `policy_version`;
- `phrase_mode` of `SINGLE_TOKEN_ONLY` or `WHITESPACE_CONTIGUOUS_LONGEST`;
- `normalization = NONE`;
- `case_sensitive = true`;
- `punctuation = BREAK`;
- positive `max_phrase_tokens`.

Unsupported normalization, case-insensitive matching and punctuation-ignoring policies are rejected at construction. Policy identity and digest are emitted in the result.

### 7.1 Exact matching

Matching is by exact code-point string equality against the canonical value or a surface form explicitly stored in the pinned lexicon. No trimming, lowercasing, case-folding, NFKC/NFC conversion, transliteration, accent removal, punctuation removal, stemming, fuzzy matching, substring matching, translation or inferred synonym expansion occurs.

The canonical value is reported as `EXACT_MATCH`; an explicitly registered surface form is reported as `APPROVED_ALIAS_MATCH`.

### 7.2 Phrase matching

`SINGLE_TOKEN_ONLY` matches only one READ token at a time.

`WHITESPACE_CONTIGUOUS_LONGEST` may match consecutive READ tokens only when:

- they share the same lexical scope;
- the exact original source text between adjacent token spans consists only of whitespace;
- the exact original source substring from first token start to last token end equals a registered surface form or canonical value;
- the token count does not exceed the pinned maximum.

The longest matching phrase at a given token start is selected. Punctuation breaks phrase matching. If more than one lexicon entry has the same best surface, the result is `AMBIGUOUS` and no canonical entry is selected. There is no automatic semantic disambiguation.

## 8. Result contract

The run result binds:

- ARC run reference;
- canonical engine ID/name/acronym/position/class;
- implementation class/version/profile;
- MODE passed through unchanged;
- READ identity/position/parser version;
- source reference and raw SHA-256;
- registry ID, registry version, lexicon version, content digest and canonicalization ID;
- match policy ID/version/digest;
- ordered resolution records;
- deterministic result digest.

Each resolution contains token IDs, lexical scope, exact source surface, original character and byte spans, status, optional canonical value, optional unique entry ID, sorted candidate entry IDs, and match classification.

Statuses:

| Status | Meaning |
|---|---|
| `EXACT_MATCH` | Unique canonical value matched exactly |
| `APPROVED_ALIAS_MATCH` | Unique explicit alias matched exactly |
| `AMBIGUOUS` | Multiple entries match the same best surface; no selection |
| `UNRESOLVED` | No entry matches; no default or guess |

An unresolved token or ambiguous term is a valid lexical result, not proof of a proposition and not automatically a failed ARC run. The ARC controller applies the approved criticality/activation policy and records the position-06 run-level outcome once.

## 9. Determinism, immutability and concurrency

For identical source bytes, READ tokens, MODE, registry snapshot, policy and implementation version, WORD MUST return an identical result and digest.

WORD reads an immutable registry snapshot. It does not write or update the registry. Concurrent calls cannot change each other's vocabulary state. Reordering a serialized registry entries array cannot change entry identity or a unique resolution.

A registry change requires a new pinned snapshot/version for a subsequent run; an open run cannot silently switch snapshots.

The candidate has no filesystem, network, ledger, ARC or other persistent side effects. Its result digest is a TEST_ONLY reproducibility check, not a record hash, signature, proof of authority or production checkpoint.

## 10. MODE and promotion boundary

MODE is exactly 0 or 1 and is copied into the run result without inference or mutation. WORD does not decide truth or any of the seven promotion gates. It is not one of the seven gates and does not itself create a MODE 1 candidate.

## 11. Error handling

The candidate uses applicable master error concepts where available (`ENGINE_CONTRACT_VIOLATION`, `ENGINE_ID_MISMATCH`, `STEP_OUT_OF_ORDER`, `FIELD_VALUE_INVALID`, `RELATION_UNKNOWN` as a semantic unresolved case). The following additional codes are package-local proposals and are not claimed as registered master error codes:

- `LEXICON_REGISTRY_INVALID`, `LEXICON_DIGEST_MISMATCH`, `LEXICON_ENTRY_INVALID`, `LEXICON_ENTRY_DUPLICATE`;
- `LEXICON_CANONICALIZATION_UNSUPPORTED`, `AUTHORITY_UNRESOLVED`;
- `MATCH_POLICY_INVALID`, `MATCH_POLICY_UNSUPPORTED`;
- `SOURCE_HASH_INVALID`, `SOURCE_HASH_MISMATCH`, `SOURCE_ENCODING_INVALID`, `SOURCE_BYTES_INVALID`;
- `TOKEN_SPAN_INVALID`, `TOKEN_SPAN_MAPPING_FAILED`, `TOKEN_SOURCE_MISMATCH`, `TOKEN_ORDER_INVALID`, `TOKEN_ID_DUPLICATE`, `TOKEN_SCOPE_INVALID`;
- `UPSTREAM_BINDING_INVALID`, `INPUT_EMPTY`, `ENGINE_PROFILE_UNSUPPORTED`.

Item009 must allocate or map any new codes in the controlled error registry before ratification. Unknown errors fail closed.

## 12. Conformance-test requirements

The package-local test suite exercises canonical identity, term/relation scope separation, exact canonical matches, registered aliases, unknown and ambiguous results, case sensitivity, no normalization, phrase policy, punctuation breaks, source-byte and code-point span mapping, multibyte Unicode prefixes, hash mismatch, invalid UTF-8, READ identity and position, MODE validation/passthrough, duplicate/overlapping tokens, registry schema and digest checks, separate lexicon version, stable entry IDs, registry array-order independence, policy rejection, TEST_ONLY profile restriction and deterministic result digest.

The package-local test file is not an Item009-allocated test file and its results do not ratify this contract or qualify the production engine.

## 13. Explicit non-qualification

This candidate has no approved production lexicon schema/registry, signing-key validation, live binding manifest approval, canonical dispatcher or ARC integration, durable event recording, production canonical serializer, Windows execution evidence or independent verifier receipt. These are `NOT_TESTED` or `NOT_PROVED`; production use is prohibited by this candidate.

## 14. Decisions for Item009 / controlled-registry owner

Before ratification, Item009 must freeze:

1. The authoritative entry schema and allowed entry kinds.
2. The formal alias lifecycle and conflict policy.
3. Language and locale handling, if any.
4. The production canonicalization/JCS and digest rules.
5. Production registry authentication, signatures, key trust, revocation and effective dates.
6. Exact phrase and punctuation semantics.
7. Source-span coordinate system and the required byte/code-point relationship.
8. Error-code allocations and result envelope schema.
9. ARC event and per-token evidence binding requirements.
10. The Item007 implementation ID/path and Item009 contract/test IDs from Item001.
11. Approved binding manifest and live-dispatch acceptance requirements.

No unresolved decision may be silently converted into a production default.

## 15. Acceptance statement

Engine 013 is implemented here as a **TEST_ONLY candidate** for WORD at position 06. It performs deterministic, exact, controlled-vocabulary matching against a pinned test lexicon, preserves original UTF-8 source bytes and spans, returns unresolved/ambiguous states without guessing, and binds results to lexicon and policy digests. It is not a ratified Item007 implementation, not an Item009-approved contract, not bound to the canonical dispatcher, and not production qualified.
