# PRIME PLACE Engine 010 — TEST_ONLY candidate package

Canonical engine ID `010`; firing position `09`; class `SKILL`. Candidate implementation: `LocationResolver` version `0.1.0`.

## Contents

- `candidate/007.18_POS09_PLACE_PLC.py` — preserved candidate source.
- `candidate/test_007_18_POS09_PLACE_PLC.py` — preserved 53-test suite.
- `spec/PLACE_ENGINE_010_TEST_ONLY_BUILD_SPEC.md` — this package build specification.
- `spec/BUILD_README.md` and `spec/PLACE_BUILD_TRACEABILITY.md` — original candidate documents, preserved unchanged.
- `evidence/LIBRARY_TEST_RECEIPT.json` — original machine-readable candidate receipt.
- `evidence/TEST_RUN_RECEIPT.json` and `TEST_RUN_OUTPUT.txt` — this package rerun.

## Run tests

From `candidate/` with Python 3.13:

```powershell
py -3.13 -W error::ResourceWarning -m unittest -v test_007_18_POS09_PLACE_PLC.py
```

The current test suite is 53/53. The original BUILD_README qualification table says 50/50; that count is stale and is not silently rewritten. The original receipt and this rerun record 53/53.

## Status

TEST_ONLY candidate. `007.18_POS09_PLACE_PLC.py` remains a proposed filename; Item 001 allocation is not verified here. No dedicated ratified Item 009 PLACE contract was present in the inspected materials. Windows, Python 3.11, canonical dispatcher, ARC integration and production registry authentication are not tested/implemented. Production is NOT_QUALIFIED.

No Z-drive, Git, user workstation, canonical record, SEQUENCE allocator or ARC store was accessed or modified by this packaging operation.
