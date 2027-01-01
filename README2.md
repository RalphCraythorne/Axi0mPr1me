# PRIME Engine 005 — CHANGE (TEST_ONLY package)

**Canonical identity:** Engine ID `005`, name `CHANGE`, firing position `19`, class `SKILL`  
**Governing authority:** ratified MSSV V2.0.0, blob `8a8092832c03beede824cbdabad4cafe354cb560`  
**Package implementation:** `007.28_POS19_CHANGE_CHG.py`  
**Contract draft:** `009.19_19_CHANGE_CONTRACT.md`  
**Package-local test file:** `test_change_005_testonly.py`  
**Execution boundary:** TEST_ONLY only; no Git changes and no production writes.

## What CHANGE does

The ratified MSSV assigns CHANGE the responsibility to produce a new version/change representation without editing history. The field-to-engine map gives CHANGE responsibility for `QUANTITY` only.

This implementation therefore:

1. Takes an immutable ten-field base-record snapshot.
2. Verifies the exact ten fields and their canonical order.
3. Checks a supplied base-record digest to reject stale input.
4. Requires a fresh sequence reservation supplied by ORDER (ID `020`, position `11`). CHANGE does not allocate a sequence.
5. Creates a new candidate with the reserved `SEQUENCE` and changed `QUANTITY` only.
6. Preserves `MODE`, `CAUSE` and all other base-record values.
7. Returns external change metadata and an explicitly unregistered supersession-relation proposal.
8. Does not edit the base record, commit the candidate, write ARC/LOG, or promote a claim.

`CORRECTION`, `REVISION` and `SUPERSESSION` are a synthetic package-local TEST_ONLY change-kind list. They are not represented as an approved production registry.

## Files

| File | Purpose | Status |
|---|---|---|
| `007.28_POS19_CHANGE_CHG.py` | CHANGE candidate implementation | TEST_ONLY candidate; `007.28` current 001.02 allocation NOT_CONFIRMED |
| `009.19_19_CHANGE_CONTRACT.md` | Contract proposal | `009.19` is reserved in the Item009 engine-contract register; ratification and current canonical path NOT_CONFIRMED |
| `test_change_005_testonly.py` | Python `unittest` conformance harness | Package-local test; official Item009 test file ID/path NOT_ALLOCATED_OR_CONFIRMED |
| `RUN_CHANGE_005_TESTONLY.ps1` | Isolated PowerShell test runner | Included; NOT_TESTED on Windows here |
| `CHANGE_TEST_OUTPUT.txt` | Raw local unittest output | Python 3.13.5/Linux |
| `PYTHON_SYNTAX_OUTPUT.txt` | Syntax-check output | Python 3.13.5/Linux |
| `PACKAGE_STATUS.json` | Machine-readable status and limitations | Package metadata |
| `SHA256SUMS.txt` | File SHA-256 manifest | Package integrity reference |

The old `010_ENGINE_CONTRACT_TESTS` register uses a legacy item/branch namespace that conflicts with the current 17-item owner map. This package does **not** reuse an old test ID or invent a replacement official Item009 test ID.

## Run on Windows

Python 3.11 is the target. No third-party package is required. The tests use Python's built-in `unittest`; **pytest is not required**.

Open PowerShell 7 and run:

```powershell
Set-Location 'Z:\39_ENGINES\PRIME_CHANGE_ENGINE_005_TEST_ONLY'
py -3.11 --version
py -3.11 -m py_compile .\007.28_POS19_CHANGE_CHG.py .\test_change_005_testonly.py
py -3.11 -m unittest -v test_change_005_testonly
```

Or run the included isolated runner:

```powershell
pwsh -NoProfile -File .\RUN_CHANGE_005_TESTONLY.ps1
```

The runner stages the implementation and test in a fresh directory under `Z:\evidence_local`, checks source/copy SHA-256, compiles the files, executes the `unittest` suite, and saves logs plus a JSON receipt. It does not install packages or change the source package.

## Local build result in this package session

- Environment: Linux x86_64; Python 3.13.5.
- Syntax compilation: **PASS** — implementation and test file.
- `unittest`: **PASS — 54/54 tests**.
- Third-party dependencies: none.
- PowerShell runner: **NOT_TESTED** here.
- Python 3.11.9 / Windows: **NOT_TESTED** here.

The local result is not a Windows result. Re-run on the target Windows Python 3.11 interpreter and preserve that machine's raw output.

## Qualification limits

This package deliberately fails closed outside TEST_ONLY. It is not an approved production engine binding and does not implement:

- an approved/signed change-type registry;
- an approved/signed `SUPERSEDES` link-kind registry;
- authenticated owner/actor/approval authority;
- a verified ORDER sequence reservation or atomic global allocator;
- durable idempotency/replay protection across processes;
- concurrent-writer control or ledger transactions;
- the production canonical record serializer/digest and signature profile;
- ARC dispatch, event-chain append, LOG commit, persistence or independent read-back;
- seven-gate MODE 0 to MODE 1 promotion.

The hashes in this package are explicitly **TEST_ONLY fixture digests**. They are not the production MSSV canonical record hash, signatures, trust anchors or truth evidence.

**Contract ratification: NOT_DONE. Production qualification: NOT_QUALIFIED.**
