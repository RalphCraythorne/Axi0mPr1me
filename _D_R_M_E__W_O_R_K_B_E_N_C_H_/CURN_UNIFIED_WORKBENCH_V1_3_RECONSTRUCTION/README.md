# CURN Unified Workbench V1.3 — Reconstruction

**Provenance:** This is a new reconstruction from retained requirements. It is not the recovered original V1.3 source and is not byte-identical to any unavailable original archive.

## Requirements
- Python 3.10+
- Standard library only for the included implementation.
- No network access is performed by the engine.
- Candidate code is not imported by the static catalogue.

## Quick start
Run from this directory:

```bash
python 0start1.py init
python 0start1.py status
python 0start1.py
```

Set a different data root:

```bash
python 0start1.py --root ./workbench-data init
```

## Commands

```bash
python 0start1.py inventory PATH --output inventory.json
python 0start1.py ast PATH --output-jsonl ast-catalog.jsonl
python 0start1.py contract --name NAME --description TEXT --entrypoint MODULE:CALLABLE --expected TEXT --output contract.json
python 0start1.py test-contract contract.json --project PATH
python 0start1.py ledger append --type EVENT --details '{"key":"value"}'
python 0start1.py ledger verify
python 0start1.py diagnose "SQL query failed because title column missing"
python 0start1.py research-prompt "Research question"
python 0start1.py matrix create --file matrix.json --json '[{"id":"A","claim":"..."}]'
```

Contract execution is disabled unless `--execute` is supplied and requires `--approve`:

```bash
python 0start1.py test-contract contract.json --project PATH --execute --approve
```

**Important:** this is not an OS sandbox. A child test process runs with the current user's privileges. Do not execute untrusted candidate code on a machine containing sensitive data. AST inspection does not prove code is safe.

## Governance
- Read-only operations are the default.
- Promotion requires `--approve`.
- Promotion copies a candidate into `approved_build`; it does not establish correctness, quality or security.
- Existing destination paths are never overwritten.
- No automatic repair, remote upload, Git push or baseline mutation is implemented.
- The evidence ledger is a SHA-256 hash-linked JSONL sequence. It is not a Merkle tree and is not externally anchored.

## Test
```bash
python -m unittest discover -s tests -v
```

## Status semantics
`PASS`, `FAIL`, `PARTIAL`, `UNKNOWN`, and `NOT_TESTED` are evidence states. `PASSED_UNVERIFIED` means the declared command returned exit code 0; it is not an independent proof of capability correctness.
