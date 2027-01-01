# PRIME Engine 004 — SPLIT (SPL) — TEST_ONLY package

## Allocation (corrected)

| Role | File | Status in this package |
|---|---|---|
| Item009 contract | `009.47_POS04_SPLIT_SPL_CONTRACT.md` | Existing proposal; source link below; not copied into this ZIP |
| Item007 implementation | `007.13_POS04_SPLIT_SPL.py` | Created here as TEST_ONLY candidate; not committed to repository |
| Item009 conformance test | `009.86_POS04_SPLIT_SPL_TEST.py` | Created here as TEST_ONLY candidate; not committed to repository |

Canonical identity is engine ID `004`, firing position `04`, class `SPINE`. Item009 file numbers `47` and `86` are independent global document allocations; they are not computed from the firing position.

## Source contract

The contract is the proposed, not-ratified file at commit `87903317c9ec516265572a5c0e8aab161d40943d`:

https://github.com/RalphCraythorne/Axi0mPr1me/blob/87903317c9ec516265572a5c0e8aab161d40943d/009_SEMANTIC_TESTER/contracts/009.47_POS04_SPLIT_SPL_CONTRACT.md

Read-back blob SHA-1 recorded for that contract: `760e775399f31c6e31aaa971ae21834ad0c8baa3`.

## Run the SPLIT tests

Python 3.11 or later:

```powershell
py -3.11 "009.86_POS04_SPLIT_SPL_TEST.py"
```

Or:

```powershell
python "009.86_POS04_SPLIT_SPL_TEST.py"
```

The test file uses only the Python standard library. No dependency installation is required.

## Scope and qualification limits

This is an isolated in-memory TEST_ONLY candidate. It provides:

- canonical ID / position / SPINE checks;
- parent byte-length and SHA-256 recomputation;
- explicit approved-profile fixture and pinned grammar/version fields;
- PART and PRESERVED byte segments with half-open byte spans;
- exact parent reconstruction and independent SHA-256 comparison;
- UTF-8 validation without replacement decoding;
- explicit held output where a safe boundary cannot be established;
- TEST_ONLY idempotency checks and deterministic test manifest/result hashes.

It does **not** establish production qualification. In particular:

- profile approval is synthetic and not authenticated against a production registry;
- raw RECEIVE and CONVERT references are carried, not resolved against external stores;
- idempotency state is in-memory only, not durable;
- no ARC dispatcher, ARC event chain, ledger, persistence, restart recovery or READ batch hand-off is integrated;
- manifest serialization and part-reference construction are test-only choices pending Item009 ratification;
- the contract's blocking profile, manifest, empty-input, held-result/READ hand-off and persistence decisions remain open.

The implementation rejects execution profiles other than `TEST_ONLY`. It does not create PRIME ten-field records, allocate SEQUENCE, change MODE, establish truth, or set an ARC slot outcome.

## Status

- Candidate files created in this downloadable package: **YES**.
- Git repository changed: **NO**.
- Contract ratified: **NO**.
- Local synthetic tests: see `SPLIT_TEST_RESULT.txt` and `SHA256SUMS.txt` in this package.
- Windows execution on `Z:\39_ENGINES`: **NOT_TESTED** until the supplied PowerShell runner is run on that machine.
- Production qualification: **NOT_QUALIFIED**.
