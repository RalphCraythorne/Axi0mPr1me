# PRIME READ ENGINE 009 — TEST_ONLY package

**Engine:** 009 READ  
**Firing position:** 05  
**Class:** SKILL  
**Candidate version:** 0.1.0  
**Disposition:** TEST_ONLY; production NOT_QUALIFIED.

## Contents

- `candidate/007.14_POS05_READ_REA.py` — preserved candidate implementation.
- `candidate/test_007_14_POS05_READ_REA.py` — preserved 21-test candidate harness.
- `spec/READ_ENGINE_009_TEST_ONLY_BUILD_SPEC.md` — complete build specification; proposal, not Item 009 normative contract.
- `spec/README_READ_009.md` — original candidate README, unmodified.
- `evidence/READ_TEST_RECEIPT_LIBRARY.json` — pre-existing Library test receipt, retained as historical evidence.
- `evidence/TEST_RUN_OUTPUT.txt` and `evidence/TEST_RUN_RECEIPT.json` — this package build's independent test rerun.
- `PACKAGE_STATUS.json`, `PACKAGE_MANIFEST.json`, `SHA256SUMS.txt` — status and integrity metadata.

## Run

From this package directory:

```powershell
py -3.13 -W error::ResourceWarning -m unittest -v candidate/test_007_14_POS05_READ_REA.py
```

The preserved test file locates its implementation in the same directory, so the command above runs correctly without renaming either candidate file.

## Allocation warning

`007.14` is a proposed Item 007 ID and is not formally allocated/verified. Engine ID `009` and firing position `05` are separate canonical identifiers. Item 009 contract reference `009.05` remains PLANNED; no normative contract or official test ID is created here.
