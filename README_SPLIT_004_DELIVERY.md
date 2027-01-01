# PRIME Engine 004 — SPLIT — TEST_ONLY delivery

## Identity

- Canonical engine ID: `004`
- Canonical firing position: `04`
- Class: `SPINE`
- Item007 implementation file: `007.13_POS04_SPLIT_SPL.py`
- Item009 conformance test: `009.86_POS04_SPLIT_SPL_TEST.py`
- Item009 contract: `009.47_POS04_SPLIT_SPL_CONTRACT.md`
- Contract blob SHA-1 read-back: `760e775399f31c6e31aaa971ae21834ad0c8baa3`
- Contract status: `PROPOSED_NOT_RATIFIED`
- Execution profile: `TEST_ONLY`
- Implementation version: `0.1.0-test-only`

## Repository versus local candidate status

The Item009 contract exists on OPEN / DRAFT PR #225. The Item007 implementation allocation `007.13` and Item009 test allocation `009.86` are reserved in the Item001 register, but PR #224/#225 explicitly keep the implementation and test `PLANNED_NOT_CREATED` in the repository. This ZIP supplies separate local TEST_ONLY candidate copies for testing; it does not claim either file is committed, merged or main-registered. See `REPO_STATUS_20261231.md` for the checked branch/PR disposition.

Pinned contract: [009.47 at the Item009 branch head](https://github.com/RalphCraythorne/Axi0mPr1me/blob/87903317c9ec516265572a5c0e8aab161d40943d/009_SEMANTIC_TESTER/contracts/009.47_POS04_SPLIT_SPL_CONTRACT.md).

## What is included

This package includes the SPLIT candidate implementation and its tests, plus the exact RECEIVE 001, REGISTER 002 and CONVERT 003 dependencies and their regression tests. The byte versions are pinned in `SHA256SUMS_PACKAGE.txt`.

The package uses the versions identified in the current `SPLIT_TEST_RECEIPT.json`. It does not replace or reconcile the user's other copies of the RECEIVE/REGISTER packages.

## Run on Windows PowerShell 7

Extract this ZIP to a new folder. Open PowerShell 7 there and execute:

```powershell
pwsh -NoProfile -File .\RUN_SPLIT_004_TEST_ONLY.ps1
```

The runner requires Python 3.13+ through the Windows `py` launcher. It performs a no-bytecode syntax check, then runs SPLIT 004, CONVERT 003, RECEIVE 001, REGISTER 002, RECEIVE+REGISTER, and combined 001–003 regression suites. It stores output under a new `_RUNS` directory and does not write to the user's original `Z:\39_ENGINES` source folders.

To run only the SPLIT conformance tests manually:

```powershell
py -3.13 -B .\009.86_POS04_SPLIT_SPL_TEST.py
```

To run the combined upstream regression suite manually:

```powershell
py -3.13 -B -m unittest -v test_007_10_POS01_RECEIVE_RCV test_007_11_POS02_REGISTER_REG test_007_12_POS03_CONVERT_CNV
```

## Important limitations

- The contract remains proposed and unratified.
- The delimiter profile used by these tests is explicitly unapproved and TEST_ONLY.
- The tests demonstrate byte segmentation, coverage and reconstruction only. They do not prove semantic atomicity.
- The candidate remains held; it does not provide the final READ held-result hand-off.
- This package does not establish production ARC integration, canonical dispatch, MODE 1, VERIFIED1, AVeriTeC predictions or production qualification.

## Test execution evidence from package preparation

A fresh run on Linux with Python 3.13.5 completed:

- SPLIT 004: 29 passed, 0 failed, 0 skipped.
- CONVERT 003: 37 passed, 0 failed, 0 skipped.
- RECEIVE 001: 16 passed, 0 failed, 0 skipped.
- REGISTER 002: 34 passed, 0 failed, 0 skipped.
- RECEIVE+REGISTER 001–002: 50 passed, 0 failed, 0 skipped.
- Combined RECEIVE+REGISTER+CONVERT 001–003: 87 passed, 0 failed, 0 skipped.

ResourceWarning lines occurred in SPLIT, REGISTER-only, and combined 001–003 test runs. They did not cause test failures. Windows execution remains NOT_TESTED until run on the user's machine.
