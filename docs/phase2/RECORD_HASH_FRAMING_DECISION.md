# Phase 2 Record Hash Framing — Candidate for Owner Freeze

**Status:** PROPOSED / TEST_ONLY; not a ratified production algorithm.  
**Decision point:** freeze at the start of Phase 2 before canonical ledger records are relied upon.

## Requirements

- Preserve exactly ten fields and their fixed order.
- Canonical UTF-8/NFC text; original raw bytes and code-point sequence remain preserved separately.
- Reject duplicate keys, non-finite numbers and binary floats for authoritative quantities.
- Include all ten fields, including committed SEQUENCE, in record content hashing.
- Bind ledger identity and sequence to record identity.
- Bind claim-defining metadata such as measurement time, unit, method and uncertainty without adding record fields.
- Use unambiguous length-framed/fixed-width encoding and a versioned domain-separation tag.

## TEST_ONLY candidate construction

1. `record_content_hash = SHA256("AXI0MPR1ME-RECORD-CONTENT-v1\\0" || U64BE(record_byte_length) || canonical_record_bytes)`
2. `metadata_hash = SHA256("AXI0MPR1ME-RECORD-METADATA-v1\\0" || U64BE(metadata_byte_length) || canonical_metadata_bytes)`
3. `record_identity_hash = SHA256("AXI0MPR1ME-RECORD-IDENTITY-v1\\0" || U32BE(ledger_id_byte_length) || ledger_id_UTF8 || U64BE(sequence) || content_hash_raw_32_bytes || metadata_hash_raw_32_bytes)`

U32BE/U64BE are unsigned big-endian integers. The identity preimage consists of a tag, length-framed ledger ID, fixed-width sequence and two fixed-size digests. The metadata digest binds measurement time and other claim-defining metadata while keeping it outside the ten-field record.

## Prefix decision

The prototype uses the AXI0MPR1ME-RECORD-* family as a candidate. It does not silently accept P39-* tags. The v1.0.1 character/event prefixes are AXI0MPR1ME-CHAR-v1 and AXI0MPR1ME-EVENT-v1; their framing is a Phase 3 decision.

No P39-to-AXI0MPR1ME migration is performed here. Inspect exact current code before production freeze.

## Owner freeze checklist

1. Confirm exact tag spelling and NUL byte 0x00.
2. Confirm content hash includes all ten fields including SEQUENCE.
3. Confirm external metadata digest is included in record identity.
4. Freeze canonical metadata schema and claim-defining timestamp semantics.
5. Freeze Decimal grammar including negative zero/exponent normalization.
6. Freeze NFC treatment and retention of raw bytes/code points.
7. Freeze ledger ID encoding and empty-ID prohibition.
8. Freeze version/migration and historical verification rules.
9. Inspect existing implementation for P39 or other tags.

Until approved, hashes are TEST_ONLY fixture hashes, not production identifiers or cross-version proof material.


## Repository source review addendum — 2026-12-25

The v0.2.1 Phase 2 source correction retains this document's TEST_ONLY candidate
tags and framing. It does not ratify or freeze them. The open decision O-11 in
docs/phase2/OPEN_DECISION_REGISTER.csv remains OPEN.

The repository's 0.2.0 handover and manifest describe an earlier hash-framing
construction using RECORD-V1, METADATA-V1 and RECORD-BINDING-V1 domains. The
current checked-in phase2-testonly/src/axiompr1me/core.py uses the candidate
RECORD-CONTENT-v1, RECORD-METADATA-v1 and RECORD-IDENTITY-v1 domains. The
source archive named by the 0.2.0 manifest has not been reconstructed and
compared in this review; equivalence between that archive and the checked-in
package is therefore NOT_PROVED. No migration or algorithm selection is made.
