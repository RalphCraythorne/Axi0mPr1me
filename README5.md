# PRIME PROVE — TEST_ONLY package

**Date:** 2026-12-31  
**Purpose:** Local synthetic testing of PROVE (canonical engine ID `008`, position `30`, class `SKILL`).  
**Status:** TEST_ONLY candidate. Not a production implementation, not ratified, not committed to Git.

## Correct file identities

| Responsibility | Canonical allocation | Included file |
|---|---|---|
| Item007 implementation | `007.39` — position 30 | `007.39_POS30_PROVE_PRV.py` |
| Item009 contract | `009.73` — position 30 | `009.73_POS30_PROVE_PRV_CONTRACT.md` |
| Item009 conformance test | `009.112` — position 30 | `009.112_POS30_PROVE_PRV_TEST.py` |
| Proposed class name | `EvidenceAttestor` | Used only inside this TEST_ONLY candidate |

The `.30` in `009.30_PROVE_CONTRACT.md` is not the correct file ID. It confuses firing position with Item009 file identity. Item001's pending reservation branch maps position 30 to `009.73` for the contract and `009.112` for the test.

## Authority and qualification boundary

The active authority is the owner-ratified MSSV V2.0.0, not the pasted historical v1.0.1 material. This package maps to V2.0.0 §§3, 4, 9, 13 and 16.

Git status read-back when this package was prepared:

- `main`: `1a2ea8fb7caa1ae7a455dc1a7f8a09f6df2bbac0`
- Item001 allocation PR #216: OPEN / DRAFT; file reservations are present on its branch but not merged to `main`.
- Item007 implementation PR #224: OPEN / DRAFT; no PROVE implementation has been committed.
- Item009 contract PR #225: OPEN / DRAFT; it does not contain the PROVE contract/test.
- `007.39`, `009.73`, `009.112`: reserved on the Item001 PR branch; publication/ratification remains pending.
- `EvidenceAttestor` controlled binding approval: NOT_PROVED.

No Axi0mPr1me repository file was changed by creating this package.

## What this candidate actually does

The local implementation supports only synthetic TEST_ONLY inputs:

- exact claim bytes and source-artifact bytes passed directly to the engine;
- SHA-256 recalculation and expected-digest comparisons;
- a synthetic source registry and synthetic issuer;
- test fixture `EXACT_SPAN` and `STRUCTURED_FIELD` observations;
- raw-byte artifact and claim persistence;
- immutable local receipt persistence and read-back;
- a clearly identified HMAC-SHA256 test seal;
- same-process idempotency/replay checks;
- a result of `INSUFFICIENT` for claim support and `PASS_TEST_ONLY` for the simulated Gate 1 capture path.

It deliberately does **not** acquire web or filesystem evidence on behalf of a real source, authenticate a real publisher, create a production digital signature, calculate a Merkle inclusion proof, verify production trust registries, integrate with ARC, or promote MODE 0 to MODE 1.

HMAC is not an asymmetric production signature. The fixture key, identities and authority registry are synthetic and must never be used as production evidence.

## Included files

1. `007.39_POS30_PROVE_PRV.py` — TEST_ONLY implementation candidate.
2. `009.73_POS30_PROVE_PRV_CONTRACT.md` — proposed Item009 contract.
3. `009.112_POS30_PROVE_PRV_TEST.py` — 24 local synthetic conformance tests.
4. `PACKAGE_STATUS.json` — exact status/authority boundaries.
5. `SHA256SUMS.txt` — SHA-256 checksums for the other package files.

## Run on the Windows test machine

Copy the ZIP and the runner to the requested directory:

```powershell
Copy-Item "$HOME\Downloads\PRIME_PROVE_TESTONLY_PACKAGE.zip" "Z:\39_ENGINES\"
Copy-Item "$HOME\Downloads\RUN_PRIME_ENGINE_TESTS_TESTONLY.ps1" "Z:\39_ENGINES\"
```

Then run a preflight without executing tests:

```powershell
pwsh -NoProfile -File "Z:\39_ENGINES\RUN_PRIME_ENGINE_TESTS_TESTONLY.ps1" -InputRoot "Z:\39_ENGINES"
```

Run the selected suites in isolated copied/extracted folders:

```powershell
pwsh -NoProfile -File "Z:\39_ENGINES\RUN_PRIME_ENGINE_TESTS_TESTONLY.ps1" -InputRoot "Z:\39_ENGINES" -Execute
```

The runner expects PowerShell 7 and Python 3.11+ through `py -3.11`. It does not install packages. If pytest is installed, it uses pytest; otherwise it uses standard-library unittest and blocks pytest-only suites instead of pretending they ran.

The runner processes these exact package names when they exist under `Z:\39_ENGINES`:

- `PRIME_AVERITEC_BLIND_INPUT_TESTONLY.zip` and `PRIME_AVERITEC_BLIND_INPUT_TESTONLY`
- `PRIME_ENGINES_001_003_TEST_ONLY.zip` and `PRIME_ENGINES_001_003_TEST_ONLY`
- `PRIME_RECEIVE_ENGINE_001_TEST_ONLY.zip` and `PRIME_RECEIVE_ENGINE_001_TEST_ONLY`
- `PRIME_REGISTER_ENGINE_002_TEST_ONLY.zip` and `PRIME_REGISTER_ENGINE_002_TEST_ONLY`
- top-level `test_007_10_POS01_RECEIVE_RCV.py`, `007.10_POS01_RECEIVE_RCV.py`, `averitec_blind_input.py` and `README.md`
- this PROVE TEST_ONLY package

Where a ZIP and its extracted directory have identical tree hashes, the runner verifies both but executes the package tests once. If they differ, both snapshots are retained and separately tested. ZIP extraction rejects path traversal and duplicate entry paths. Package-local SHA256SUMS manifests are checked before tests run.

All tests run from isolated copies under a new `Z:\evidence_local\PRIME_ENGINE_TEST_RUN_<timestamp>` directory. Original `Z:\39_ENGINES` source files are not modified. No Git changes or package installations are performed.

## Supplied upstream audit warning

This package records the audit output supplied with the task:

- Audit output: `Z:\scratch_av\_AUDIT_RUNS\AVERI_AUDIT_20261231_124004_800`
- Files: 641
- ZIP entries: 128
- Checksum failures: **1**
- Git repositories: 1
- Duplicate groups: 75
- Errors: 0
- Previous run output: `Z:\evidence_local\PRIME_SLICE_0052_20261231_094145`

The audit status `COMPLETED_WITHOUT_AUDIT_ERRORS` does not erase the reported checksum failure. The runner records it as unresolved upstream scope and independently verifies the selected package-local checksum manifests. A successful selected-package run does not certify all 641 collected files.

## Evidence statuses

The 24 PROVE tests were executed in the package-authoring environment using Python 3.13 on Linux: **24/24 PASS**.

Not executed here:

- PowerShell runner on Windows: NOT_TESTED.
- User's four existing ZIP/folder packages: NOT_TESTED.
- User's top-level RECEIVE test file: NOT_TESTED.
- Windows Python 3.11 test run: NOT_TESTED.
- Production source authentication, signing, trust registry, Merkle, ARC and Gate 1 qualification: NOT_TESTED / NOT_QUALIFIED.

The runner's `RUN_SUMMARY.json` records the actual results from the Windows machine. It must be read before any pass claim is made.
