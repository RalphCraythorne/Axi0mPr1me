# PRIME Engine 029 WHY (CAU) — TEST_ONLY package

**Identity:** Engine `029`, firing position `28`, class `SKILL`. **Implementation:** `007.029.001_WHY_CAU.py`.
**Profile:** TEST_ONLY. **Production qualification:** NOT_QUALIFIED.

## What it does

Evaluate a declared causal model or intervention without claiming causal discovery.

## Included files

- `007.029.001_WHY_CAU.py` — candidate implementation.
- `TEST_029_WHY_CAU.py` — package-local `unittest` suite.
- `BUILD_SPEC_029_WHY.md` — build scope and requirements.
- `CONTRACT_PROPOSAL_029_WHY.md` — Item 009 proposal; not ratified.
- `TRACEABILITY_029_WHY.md` — requirement mapping.
- `PACKAGE_STATUS.json` — status and limitations.
- `TEST_RECEIPT.json`, `TEST_OUTPUT.txt`, `SYNTAX_OUTPUT.txt` — local execution record.
- `RUN_TESTS.ps1` — PowerShell 7 test launcher.
- `SHA256SUMS.txt` — SHA-256 for all other package files.

## Run on Windows

From PowerShell 7 in the extracted package directory:

```powershell
py -3.11 --version
py -3.11 -m py_compile .\007.029.001_WHY_CAU.py .\TEST_029_WHY_CAU.py
py -3.11 .\TEST_029_WHY_CAU.py
```

Or:

```powershell
pwsh -NoProfile -File .\RUN_TESTS.ps1
```

The runner uses the selected `py -3.11` interpreter, does not install packages and writes its evidence to a fresh temporary directory. Windows execution remains NOT_TESTED until the owner runs it.

## Limits

The tests validate only the included TEST_ONLY candidate. They do not prove Item 007/009 registration, approved binding, full MSSV compliance, 39-engine integration, ARC lifecycle/persistence, signed evidence, seven-gate promotion, MODE 1, VERIFIED1 or production readiness. Local hashes provide integrity checks only; they are not signatures.
