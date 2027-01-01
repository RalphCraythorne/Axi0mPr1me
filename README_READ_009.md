# PRIME Engine 009 — READ (position 05)

**Disposition:** TEST_ONLY implementation candidate; not registered or qualified.

| Property | Value |
|---|---|
| Item 007 proposed file ID | `007.14` |
| Filename | `007.14_POS05_READ_REA.py` |
| Canonical firing position | `05` |
| Canonical engine ID | `009` |
| Name / acronym | READ / REA |
| Class | SKILL |
| Version | `0.1.0` |
| Parser profile | `PRIME-UNICODE-LEXER-1` |

## Responsibility

MSSV V2.0.0 §4 defines READ as **parts → understood tokens** and requires the input to be parsed under a pinned parser. This candidate performs deterministic Unicode lexical segmentation of a CONVERT-produced UTF-8/NFC text representation. It emits ordered WORD, NUMBER, WHITESPACE, PUNCTUATION and SYMBOL tokens with code-point and UTF-8 byte offsets. The source artifact digest and parser-profile identifier are bound into a deterministic result digest.

READ does not define terms (DEFINE), resolve approved vocabulary (WORD), identify entities (NAME), contextualize items (PLACE), create the ten-field record (PACK), allocate SEQUENCE, infer claim truth, retrieve evidence, or control ARC/dispatch. Those boundaries are intentional.

## Run tests

```powershell
py -3.13 -W error::ResourceWarning -m unittest -v test_007_14_POS05_READ_REA.py
```

Recorded local result: **21/21 PASS**, Python 3.13.5 on Linux. Python 3.11, Windows and full 001→005 integration are NOT_TESTED.

## Qualification limits

- Item 001 currently has a stale master-file baseline and the Item 007 folder/project-register ownership conflict remains unresolved.
- `007.14` is the proposed sequential allocation from the corrected 007.10–007.48 design; formal Item 001 allocation has NOT been completed.
- Item 009 already lists `009.05` / `05_READ_CONTRACT.md` as PLANNED; the normative contract has not been written or ratified.
- This parser profile is a TEST_ONLY candidate, not a signed production controlled artefact.
- No canonical binding manifest, dispatcher, ARC 41-event lifecycle or production authority is established by this package.
