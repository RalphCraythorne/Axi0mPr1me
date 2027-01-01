# PRIME Engine 023 COMPARE (CMP) — TEST_ONLY package

**Identity:** Engine `023`, firing position `21`, class `SKILL`. **Implementation:** `007.023.001_COMPARE_CMP.py`.
**Profile:** TEST_ONLY. **Production qualification:** NOT_QUALIFIED.

## What it does

Compare typed values or records under a predeclared comparison policy.

## Included files

- `007.023.001_COMPARE_CMP.py` — candidate implementation.
- `TEST_023_COMPARE_CMP.py` — package-local `unittest` suite.
- `BUILD_SPEC_023_COMPARE.md` — build scope and requirements.
- `CONTRACT_PROPOSAL_023_COMPARE.md` — Item 009 proposal; not ratified.
- `TRACEABILITY_023_COMPARE.md` — requirement mapping.
- `PACKAGE_STATUS.json` — status and limitations.
- `TEST_RECEIPT.json`, `TEST_OUTPUT.txt`, `SYNTAX_OUTPUT.txt` — local execution record.
- `RUN_TESTS.ps1` — PowerShell 7 test launcher.
- `SHA256SUMS.txt` — SHA-256 for all other package files.

## Run on Windows

From PowerShell 7 in the extracted package directory:

```powershell
py -3.11 --version
py -3.11 -m py_compile .\007.023.001_COMPARE_CMP.py .\TEST_023_COMPARE_CMP.py
py -3.11 .\TEST_023_COMPARE_CMP.py
```

Or:

```powershell
pwsh -NoProfile -File .\RUN_TESTS.ps1
```

The runner uses the selected `py -3.11` interpreter, does not install packages and writes its evidence to a fresh temporary directory. Windows execution remains NOT_TESTED until the owner runs it.

## Limits

The tests validate only the included TEST_ONLY candidate. They do not prove Item 007/009 registration, approved binding, full MSSV compliance, 39-engine integration, ARC lifecycle/persistence, signed evidence, seven-gate promotion, MODE 1, VERIFIED1 or production readiness. Local hashes provide integrity checks only; they are not signatures.
