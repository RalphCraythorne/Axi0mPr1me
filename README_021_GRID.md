# PRIME Engine 021 GRID (MAT) — TEST_ONLY package

**Identity:** Engine `021`, firing position `13`, class `SKILL`. **Implementation:** `007.021.001_GRID_MAT.py`.
**Profile:** TEST_ONLY. **Production qualification:** NOT_QUALIFIED.

## What it does

Build deterministic matrix representations from ordered data.

## Included files

- `007.021.001_GRID_MAT.py` — candidate implementation.
- `TEST_021_GRID_MAT.py` — package-local `unittest` suite.
- `BUILD_SPEC_021_GRID.md` — build scope and requirements.
- `CONTRACT_PROPOSAL_021_GRID.md` — Item 009 proposal; not ratified.
- `TRACEABILITY_021_GRID.md` — requirement mapping.
- `PACKAGE_STATUS.json` — status and limitations.
- `TEST_RECEIPT.json`, `TEST_OUTPUT.txt`, `SYNTAX_OUTPUT.txt` — local execution record.
- `RUN_TESTS.ps1` — PowerShell 7 test launcher.
- `SHA256SUMS.txt` — SHA-256 for all other package files.

## Run on Windows

From PowerShell 7 in the extracted package directory:

```powershell
py -3.11 --version
py -3.11 -m py_compile .\007.021.001_GRID_MAT.py .\TEST_021_GRID_MAT.py
py -3.11 .\TEST_021_GRID_MAT.py
```

Or:

```powershell
pwsh -NoProfile -File .\RUN_TESTS.ps1
```

The runner uses the selected `py -3.11` interpreter, does not install packages and writes its evidence to a fresh temporary directory. Windows execution remains NOT_TESTED until the owner runs it.

## Limits

The tests validate only the included TEST_ONLY candidate. They do not prove Item 007/009 registration, approved binding, full MSSV compliance, 39-engine integration, ARC lifecycle/persistence, signed evidence, seven-gate promotion, MODE 1, VERIFIED1 or production readiness. Local hashes provide integrity checks only; they are not signatures.
