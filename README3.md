# PRIME — Engines 001–003 (TEST_ONLY)

This folder contains the first three separate SPINE engine implementations, in fixed firing order. Canonical engine IDs remain separate from firing positions.

| Item 007 file | Position | Engine ID | Engine | Class | Version |
|---|---:|---:|---|---|---:|
| `007.10_POS01_RECEIVE_RCV.py` | 01 | 001 | RECEIVE | SPINE | 0.1.1 |
| `007.11_POS02_REGISTER_REG.py` | 02 | 002 | REGISTER | SPINE | 0.1.0 |
| `007.12_POS03_CONVERT_CNV.py` | 03 | 003 | CONVERT | SPINE | 0.1.0 |

## Run all first-three-engine tests

From this directory, using Python 3.13:

```powershell
py -3.13 -m unittest -v test_007_10_POS01_RECEIVE_RCV.py test_007_11_POS02_REGISTER_REG.py test_007_12_POS03_CONVERT_CNV.py
```

Recorded local result: **87/87 PASS**, Python 3.13.5 on Linux, with warnings treated as errors. Python 3.11 and Windows remain NOT_TESTED.

## Responsibility boundaries

- RECEIVE captures and preserves exact original bytes.
- REGISTER assigns a stable TEST_ONLY input identity, binds it to an ARC run fixture and records arrival metadata/idempotency.
- CONVERT creates a separate derived representation while retaining the original artifact; text conversion uses a declared encoding and NFC UTF-8 output, with a separate original-codepoint sidecar and character-chain evidence. Binary input uses an explicit identity/no-op profile.

No engine creates the canonical ten-field record or allocates its SEQUENCE. No engine controls ARC lifecycle or dispatch order.

## Qualification

These are isolated TEST_ONLY implementations and local persistence/event fixtures. They do not constitute the canonical production binding manifest, dispatcher, or 41-event ARC. Item 009 formal contracts remain to be ratified. Production authentication, signed controlled artefacts, storage qualification, MODE 1 and VERIFIED1 are not qualified. **The AVeriTeC full benchmark has NOT_RUN.**
