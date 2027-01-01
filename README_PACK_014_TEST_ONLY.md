# PRIME PACK — Engine 014 / Position 10

**Package status:** TEST_ONLY candidate; not registered, ratified, production-bound or qualified.  
**Authority:** Item 005 MSSV V2.0.0 (owner-ratified), especially §§2–5, 9, 11, 15 and 16.  
**Engine:** canonical ID `014`, firing position `10`, name `PACK`, acronym `PCK`, class `SPINE`.  
**Proposed Item007 implementation identity:** `007.19` — `007.19_POS10_PACK_PCK.py`; Item001 reservation/read-back is NOT_VERIFIED.  
**Proposed implementation class:** `RowBuilder`.  
**Item009 contract/test allocations:** NOT_ALLOCATED_OR_NOT_VERIFIED. The bundled test file is an unregistered local authoring harness, not an Item009 conformance artefact.

## Responsibility

PACK builds and validates the exact ten-field PRIME record candidate in the normative order:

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

The implementation enforces field shape, scalar types, MODE values, positive integer SEQUENCE, `CAUSE` being `NONE` or a positive earlier sequence, `UNOBSERVED` as an explicit observation sentinel, NFC text without silent normalization, exact Decimal handling, and rejection of binary floating-point quantities and compound field values.

## The unresolved PACK → ORDER interface

MSSV V2.0.0 requires PACK at position 10 to build/validate the ten-field candidate and ORDER at position 11 to own monotonic ledger sequence allocation. It does not fully define the pre-ORDER representation even though the canonical record requires a positive integer `SEQUENCE`.

This candidate fails closed rather than inventing `SEQUENCE=0`, `null`, an empty string or another placeholder:

- `stage_before_order(...)` produces a **nine-field external staging envelope** with no `SEQUENCE`. It is marked `HELD_FOR_ORDER_SEQUENCE` and uses a distinct staging digest. It is not a canonical PRIME record.
- `build_candidate(...)` accepts an exact ten-field mapping only when a positive integer `SEQUENCE` is already supplied. PACK validates but never assigns or changes it.
- `complete_staging_after_order(...)` exists only to exercise a TEST_ONLY hand-off after a caller supplies an ORDER sequence and reference. It does not run or authenticate ORDER.

The exact staging schema, lifecycle and ORDER-to-PACK hand-off still require an Item009 contract decision. Do not treat this implementation as resolving that normative interface gap.

## Serialization and trust boundary

The local serializer preserves the fixed ten-field order, uses UTF-8, preserves NFC text as supplied, rejects unsupported values and emits finite Decimal values as exact non-rounded JSON numeric lexemes. It is a deterministic TEST_ONLY serializer, **not** an assertion of RFC 8785 JCS compliance or approval as the production canonical serializer. Candidate digests are explicitly labelled `test_only_candidate_sha256`; they are not production ledger identities.

Optional location/relation/quantity-token sets are local TEST_ONLY fixtures and require a fixture ID and version. Without them, vocabulary checks are `NOT_TESTED`. With them, the result is only `PASS_TEST_ONLY_FIXTURE`.

MODE 1 construction is exposed only through the separate Gate-6 helper. It requires a MODE 0 parent, a later sequence, and references for Gates 1–5, but PACK does not authenticate those receipts. It emits no verdict, does not issue `VERIFIED1`, does not execute Gate 7 and does not modify the MODE 0 parent.

The module does not persist data, access a ledger, allocate sequences, write ARC events, call LOG, acquire evidence, perform network operations, or authenticate a production binding. `production_commit_eligible` is always `False`.

## Run the local authoring tests

From this package directory:

```powershell
py -3.11 -W error::ResourceWarning -m unittest discover -s tests -v
```

No third-party package is required. The bundled tests are local implementation checks only. They are not ratified Item009 conformance tests and do not establish Windows, repository, integration, ARC, production or MSSV qualification.

### Recorded local authoring run — 2026-12-31

- Environment: Linux container, CPython 3.13.5.
- Unit tests: **49/49 PASS**, zero failures/errors/skips; `ResourceWarning` treated as an error.
- Bytecode compilation: **PASS**.
- Full command, timestamp, environment details and non-claims: `TEST_RUN_RECEIPT.json`.
- These results do not establish Windows, Item009, repository, engine-chain, ARC, production or MSSV qualification.

## Completion boundary

| Item | Status |
|---|---|
| Source file authored | DONE — candidate only |
| Exact ten-field key set/order checks | Implemented; local tests determine current result |
| Sequence allocation by PACK | NOT IMPLEMENTED — ORDER owns it |
| Pre-ORDER staging schema | PARTIAL — provisional nine-field test envelope only |
| Item009 contract and formal test allocation | NOT_ALLOCATED_OR_NOT_VERIFIED |
| Signed vocabulary/sentinel registries | NOT_TESTED / NOT_AVAILABLE in this package |
| RFC 8785 / production canonical serializer binding | NOT_IMPLEMENTED / NOT_PROVED |
| Canonical 007/014 binding and dispatcher | NOT_IMPLEMENTED / NOT_PROVED |
| Canonical ARC 41-event integration | NOT_IMPLEMENTED / NOT_TESTED |
| Production persistence / LOG integration | NOT_IMPLEMENTED |
| Production qualification / MODE 1 promotion | NOT_QUALIFIED |
