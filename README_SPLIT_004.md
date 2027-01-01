# PRIME Engine 004 — SPLIT (SPL) — TEST_ONLY package

**Item007 implementation allocation:** `007.13_POS04_SPLIT_SPL.py`  
**Item009 test allocation:** `009.86_POS04_SPLIT_SPL_TEST.py`  
**Canonical engine ID:** `004`  
**Canonical firing position:** `04`  
**Class:** `SPINE`  
**Contract:** `009.47_POS04_SPLIT_SPL_CONTRACT.md` — proposed, not ratified  
**Contract blob SHA-1 read-back:** `760e775399f31c6e31aaa971ae21834ad0c8baa3`  
**Execution profile:** `TEST_ONLY`  
**Implementation version:** `0.1.0-test-only`

## Why these files are being supplied

PR #225 contains the proposed Item009 contract `009.47`, but it does not contain the Item007 implementation or Item009 test module. Those were allocated as `007.13` and `009.86` and left `PLANNED_NOT_CREATED` in the owner PRs. This package supplies local test-only candidate files so the proposed behaviour can be exercised without changing Git or claiming production completion.

## Important boundary

This is **not** an approved production segmentation engine. The contract remains `PROPOSED_NOT_RATIFIED`. The implementation accepts only an explicitly declared, unapproved literal-byte-delimiter fixture profile. A delimiter creates structural test boundaries; it does not prove semantic atomicity. The implementation marks results held and does not implement the final READ held-result hand-off. Empty input is held because the contract leaves its approved representation open.

Do not use this candidate for production dispatch, MODE 1 promotion, VERIFIED1, or AVeriTeC predictions.

## Package contents

- `007.13_POS04_SPLIT_SPL.py` — TEST_ONLY candidate implementation.
- `009.86_POS04_SPLIT_SPL_TEST.py` — 29 conformance-style TEST_ONLY tests. It imports the actual upstream modules listed below and uses synthetic fixtures.
- `007.10_POS01_RECEIVE_RCV.py` — upstream RECEIVE dependency.
- `007.11_POS02_REGISTER_REG.py` — upstream REGISTER dependency.
- `007.12_POS03_CONVERT_CNV.py` — upstream CONVERT dependency.
- `test_007_10_POS01_RECEIVE_RCV.py`, `test_007_11_POS02_REGISTER_REG.py`, `test_007_12_POS03_CONVERT_CNV.py` — upstream regression suites.
- `README_CONVERT_003.md`, `README_REGISTER_002.md` — upstream usage notes.
- `SPLIT_TEST_RECEIPT.json` — exact local test run and source SHA-256 values.

## Run on Windows PowerShell 7

Extract the ZIP to a new test directory. Open PowerShell 7 (`pwsh`) in that directory. Use Python 3.13 or later for this combined SPLIT test package, consistent with the CONVERT package's stated runtime requirement.

```powershell
py -3.13 --version
py -3.13 -m py_compile .\007.10_POS01_RECEIVE_RCV.py .\007.11_POS02_REGISTER_REG.py .\007.12_POS03_CONVERT_CNV.py .\007.13_POS04_SPLIT_SPL.py .\009.86_POS04_SPLIT_SPL_TEST.py
py -3.13 .\009.86_POS04_SPLIT_SPL_TEST.py
```

Run the upstream first-three-engine regression suite separately:

```powershell
py -3.13 -m unittest -v test_007_10_POS01_RECEIVE_RCV test_007_11_POS02_REGISTER_REG test_007_12_POS03_CONVERT_CNV
```

The `009.86` filename begins with a numeric file identity and contains a dot, so invoke it as a script path (`py .\009.86_...py`); do not pass it as a dotted Python module name to `-m unittest`.

## Recorded local result

The included test receipt records 29/29 SPLIT tests passing in the current build container using Python 3.13.5 on Linux. The run emitted `ResourceWarning` messages from upstream RECEIVE/REGISTER SQLite connections that are not explicitly closed by those upstream modules. This candidate package does not edit those upstream sources to suppress the warnings. Windows execution is **NOT_TESTED** until you run it on the target PC.

## Qualification status

- SPLIT test assertions: PASS in the recorded Linux TEST_ONLY run.
- Windows test run: NOT_TESTED.
- Item009 contract ratification: NOT_DONE.
- Approved segmentation profile/grammar: NOT_DONE.
- READ held-result hand-off: OPEN / NOT_QUALIFIED.
- Canonical ARC store and dispatcher integration: NOT_TESTED.
- Production qualification: NOT_QUALIFIED.
