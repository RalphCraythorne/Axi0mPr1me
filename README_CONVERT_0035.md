# PRIME Engine 003 — CONVERT (CNV)

**File ID:** 007.12  
**Canonical engine ID:** `003`  
**Canonical firing position:** `03`  
**Class:** `SPINE`  
**Implementation class:** `LosslessConversion`  
**Contract/test owner:** Item 009 (formal contract ratification remains NOT_DONE)  
**Execution profile:** `TEST_ONLY`  
**Implementation version:** `0.1.0`

## Responsibility

CONVERT consumes a persisted REGISTER result and the RECEIVE raw artifact. It creates a derived representation while leaving the raw artifact unchanged. It does not parse, split, interpret, build ten-field records, allocate record SEQUENCE, assess truth, or control ARC.

## Implemented profiles

- `TEXT_NFC_UTF8_V1`: strictly decodes using the declared codec, emits NFC-normalized UTF-8 as a separate derived artifact, preserves the original raw artifact, preserves the original decoded Unicode scalar sequence as a sidecar, and builds/recomputes the MSSV §12.2 character chain for valid Unicode text.
- `BINARY_IDENTITY_V1`: explicit byte-preserving no-op for non-text/binary media. It does not attempt character decoding or create a fictional character chain.

The text profile verifies that decoding the derived UTF-8 representation returns the normalized text. This does not mean that the normalized output recreates the original encoded byte stream; the original raw bytes remain separately preserved and hash-bound.

## Files

- `007.12_POS03_CONVERT_CNV.py` — implementation.
- `test_007_12_POS03_CONVERT_CNV.py` — CONVERT tests, with RECEIVE and REGISTER fixtures.
- `007.10_POS01_RECEIVE_RCV.py` — required upstream engine dependency (RECEIVE v0.1.1).
- `007.11_POS02_REGISTER_REG.py` — required upstream engine dependency (REGISTER v0.1.0).
- `test_007_10_POS01_RECEIVE_RCV.py` and `test_007_11_POS02_REGISTER_REG.py` — upstream regression suites.
- `CONVERT_TEST_RECEIPT.json` — run summary and source hashes.

## Run tests

From the extracted package directory, with Python 3.13+:

```powershell
py -3.13 -m unittest -v test_007_12_POS03_CONVERT_CNV.py
```

Run the entire first-three-engine regression suite:

```powershell
py -3.13 -m unittest -v test_007_10_POS01_RECEIVE_RCV.py test_007_11_POS02_REGISTER_REG.py test_007_12_POS03_CONVERT_CNV.py
```

The completed run recorded 37/37 CONVERT tests and 87/87 combined RECEIVE + REGISTER + CONVERT tests passing under Python 3.13.5 on Linux. Python 3.11 and Windows have NOT_TESTED status.

## Qualification boundary

This is an isolated TEST_ONLY engine implementation with a local derived-artifact store and local test event journal. It is not the canonical production engine binding or event store. It does not establish a qualified dispatcher, a canonical 41-event ARC lifecycle, signed controlled artefacts, production authentication, production storage guarantees, MODE 1, VERIFIED1, or AVeriTeC benchmark execution.

The formal Item 009 contract remains to be ratified. No Git changes or repository registration are included in this package.
