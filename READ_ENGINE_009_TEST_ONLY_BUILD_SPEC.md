# PRIME Engine 009 — READ (Position 05)
## TEST_ONLY implementation build specification

**Document status:** Build specification for an existing candidate; not a normative Item 009 contract.  
**Engine ID:** `009` — READ  
**Firing position:** `05`  
**Class:** `SKILL`  
**Candidate version:** `0.1.0`  
**Parser profile:** `PRIME-UNICODE-LEXER-1`  
**Proposed Item 007 implementation ID:** `007.14` — NOT FORMALLY ALLOCATED / NOT VERIFIED  
**Item 009 contract allocation:** `009.05` / `05_READ_CONTRACT.md` is recorded as PLANNED in candidate documentation; no ratified contract is included here.  
**Qualification:** TEST_ONLY; production NOT_QUALIFIED.

---

## 1. Purpose

READ performs deterministic lexical segmentation of a CONVERT-produced UTF-8/NFC text representation. It converts a text byte sequence into an ordered stream of typed tokens while retaining both Unicode code-point offsets and UTF-8 byte offsets.

The implemented token classes are:

- `WORD`
- `NUMBER`
- `WHITESPACE`
- `PUNCTUATION`
- `SYMBOL`

The result binds the input text digest, caller-supplied source-artifact digest, parser-profile identifier, token count and token sequence into a deterministic SHA-256 result digest.

This package preserves the supplied candidate implementation and its 21-test harness byte-for-byte. It packages and re-verifies that candidate; it does not claim that the candidate has been formally registered or production-qualified.

## 2. Canonical identity and position

| Field | Value | Authority/status |
|---|---|---|
| Engine ID | `009` | Canonical engine identity in the supplied inventory/master mapping |
| Name | `READ` | Canonical name |
| Acronym | `REA` | Candidate metadata |
| Firing position | `05` | Canonical position |
| Class | `SKILL` | Candidate metadata / canonical mapping |
| Version | `0.1.0` | Candidate version |
| Proposed Item 007 file ID | `007.14` | Proposal only; Item 001 allocation not verified |
| Item 009 contract | `009.05` | Planned only; not written/ratified in this package |
| Test file identity | `test_007_14_POS05_READ_REA.py` | Local candidate test filename; no official Item 009 test ID asserted |

Engine ID, firing position, Item 007 implementation file ID and Item 009 contract/test IDs are distinct namespaces. No ID is inferred from another.

## 3. Position in the PRIME flow

READ occupies position 05. Its conceptual responsibility is `parts → understood tokens`, operating on a CONVERT-produced representation. It is not the CONVERT engine and does not normalize or repair upstream bytes. The supplied implementation requires the input already to be strict UTF-8 and NFC-normalized.

## 4. Input interface

The primary interface is:

`ReadEngine.read_bytes(converted_utf8: bytes, *, source_sha256: str, parser_profile_id: str = PARSER_PROFILE_ID) -> ReadResult`

Input requirements implemented by the candidate:

1. `converted_utf8` must be a Python `bytes` value.
2. Bytes must decode as strict UTF-8; malformed sequences are rejected.
3. Decoded text must already be Unicode NFC; non-NFC text is rejected, not normalized in place.
4. NUL (`U+0000`) is rejected.
5. `source_sha256` must be exactly 64 lowercase hexadecimal characters.
6. `parser_profile_id` must equal `PRIME-UNICODE-LEXER-1`; no automatic fallback is permitted.

The source digest is supplied by the caller and is validated for shape. This candidate does not independently obtain the upstream artifact or prove that the supplied digest belongs to it.

A convenience function, `read_text(text: str, *, source_sha256: str)`, encodes the supplied string as UTF-8 and delegates to `read_bytes`; the same NFC and input checks apply.

## 5. Token data model

Each immutable `ReadToken` contains:

| Field | Meaning |
|---|---|
| `token_no` | One-based ordinal in the emitted token sequence |
| `token_type` | One of the five lexical classes |
| `text` | Exact token substring; whitespace is retained |
| `start_codepoint` | Inclusive Unicode code-point offset |
| `end_codepoint` | Exclusive Unicode code-point offset |
| `start_utf8_byte` | Inclusive UTF-8 byte offset |
| `end_utf8_byte` | Exclusive UTF-8 byte offset |

`ReadResult` contains the parser profile ID, caller-supplied source SHA-256, actual input-text SHA-256, token count, immutable token tuple, and deterministic result SHA-256.

## 6. Lexical segmentation rules implemented

The implementation scans the decoded string from left to right, emitting tokens in source order without dropping whitespace.

- **Whitespace:** a maximal consecutive run for which Python's Unicode `str.isspace()` is true.
- **Word start:** a character whose Unicode category begins with `L` or `M`, or underscore.
- **Word continuation:** Unicode categories beginning with `L`, `M` or `N`, plus underscore, straight apostrophe or right single quotation mark.
- **Number start:** a character whose Unicode category begins with `N`.
- **Number continuation:** Unicode category beginning with `N`, or a period or comma.
- **Punctuation:** a character whose Unicode category begins with `P`; the current implementation emits each such character as an individual token.
- **Symbol:** any remaining character; the current implementation emits each such character as an individual token.

These are lexical grouping rules only. In particular, READ does not validate numeric grammar, decimal separators, locale, quantities, dates, identifiers, language-specific morphology or semantic meaning. A comma or period consumed inside a number token is not proof of a valid numeric value.

## 7. Offset rules

Offsets are half-open intervals `[start, end)`. Code-point positions count Python Unicode string elements. UTF-8 byte positions are computed from the exact UTF-8 representation. Token boundaries are intended to be contiguous across the full input; the tests verify this for the supplied vectors.

The implementation preserves the original token text and does not trim, case-fold, normalize, translate or rewrite it.

## 8. Deterministic serialization and digest binding

The candidate serializes JSON using UTF-8, sorted object keys, compact separators, `ensure_ascii=False` and `allow_nan=False`.

The text digest is SHA-256 over the exact accepted UTF-8 input bytes. The result digest is SHA-256 over the canonical JSON representation of a body containing:

- `parser_profile_id`
- `source_sha256`
- `text_sha256`
- `token_count`
- the ordered token objects

The `result_sha256` field is not included in the body being hashed; it is added to the serialized `ReadResult` representation. Repeated calls over the same accepted bytes, source digest and parser profile are tested for deterministic output.

## 9. Result verification

`ReadEngine.verify_result(result)` verifies that the object is a `ReadResult`, token count equals the token tuple length, source and text digest strings have lowercase SHA-256 shape, and the canonical result-body digest equals `result_sha256`.

This is an integrity check over the supplied result object. Because the original input bytes are not retained in `ReadResult`, this method does not independently re-run tokenization or prove that the tokens were derived from a particular external artifact.

## 10. Errors

The implementation defines `ReadError`, `ReadInputError` and `ReadIntegrityError`. The exercised invalid-input paths raise `ReadInputError` for non-bytes input, malformed UTF-8, non-NFC text, NUL, malformed source digest, and unsupported parser profile. The package does not claim a ratified Item 009 error-code mapping.

## 11. Ten-field record boundary

READ does not construct, modify, append, allocate or persist a PRIME ten-field record. In particular, it does not assign `SEQUENCE`, `LOCATION`, `MODE`, `SOURCE`, `RELATION`, `TARGET`, `QUANTITY`, `RESULT`, `OBSERVATION` or `CAUSE`. Token offsets and token ordinals are internal lexical output, not PRIME record sequence allocation.

READ does not set MODE 0 or MODE 1, infer truth, assign `VERIFIED1`, establish causality, or promote any claim.

## 12. Responsibility boundaries

READ does not:

- convert, decode-repair, normalize or transform original source artifacts (CONVERT responsibility);
- split compound inputs into semantic components (SPLIT responsibility);
- define term meanings (DEFINE responsibility);
- resolve controlled vocabulary or word-level ontology (WORD responsibility);
- identify entities or resolve location (NAME / PLACE responsibilities);
- create or pack the ten-field record (PACK responsibility);
- establish evidence, provenance, truth, causal support or trust;
- write to a ledger, SQLite store, ARC, event log or production repository;
- allocate sequences or control engine dispatch/firing order.

## 13. Supplied conformance tests

The preserved candidate harness contains 21 `unittest` cases covering:

- canonical engine metadata;
- word, number and punctuation token presence;
- whitespace preservation;
- Unicode code-point and UTF-8 byte offsets;
- result verification and tamper detection;
- deterministic serialization;
- invalid UTF-8, non-NFC, NUL, non-bytes, invalid digest and unknown parser profile rejection;
- empty input;
- contiguous offsets and monotonic token numbering;
- source digest binding and actual text digest;
- JSON result shape;
- punctuation tokenization;
- underscore and apostrophe word grouping.

The test harness is preserved unchanged. Its test count and result are reported separately for the historical Library receipt and this package build.

## 14. Execution evidence and limitations

This package build reruns the supplied 21 tests under the Python runtime recorded in `evidence/TEST_RUN_RECEIPT.json`. That run establishes only that the supplied candidate passes its supplied local unit tests in that environment.

The recorded Library run also reports 21/21 passing on Python 3.13.5 / Linux. Neither run proves Windows behaviour, Python 3.11 compatibility, full 001→005 integration, live dispatch, ARC lifecycle, durable persistence, security, Unicode conformance beyond the supplied vectors, or production readiness.

## 15. Formal allocation and qualification gates

The following remain open:

1. Item 001 must verify and formally allocate the proposed implementation path/ID `007.14`, including the existing Item 007 register/project ownership issues noted in candidate documentation.
2. Item 009 must write, review and ratify the READ contract. The existing `009.05` reference is PLANNED only.
3. Item 009 must allocate official contract and test IDs; this package invents none.
4. The parser profile and exact tokenization/serialization semantics must be approved as a controlled profile before production use.
5. Approved cross-platform/runtime testing and independent conformance evidence must be completed.
6. Required integrations, canonical binding, dispatcher, ARC events, trust and persistence must be implemented and independently verified.

Until these gates pass, status remains `TEST_ONLY` and production remains `NOT_QUALIFIED`.

## 16. No-mutation statement

The package is built from copies of the Library candidate files. The source and supplied test harness are preserved byte-for-byte. No file on `Z:\39_ENGINES` is accessed or changed. No Axi0mPr1me Git repository is accessed or changed. No commit, push, rename, canonical promotion, formal allocation or production installation is performed.
