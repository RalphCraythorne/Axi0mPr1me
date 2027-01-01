# PRIME TRACE Engine 006 — TEST_ONLY candidate

**Canonical ID:** `006` — TRACE (`TRC`)  
**Firing position:** `17`  
**Class:** `SKILL`  
**Implementation class:** `ProvenanceRecorder`  
**Implementation candidate:** `007.26_POS17_TRACE_TRC.py`  
**Execution profile:** `TEST_ONLY`  
**Status:** candidate built; Item 009 contract ratification and Item 001 allocation/read-back remain open.

## Contents

- `007.26_POS17_TRACE_TRC.py` — TRACE candidate implementation.
- `TRACE_POS17_ENGINE_006_SPEC_PROPOSAL.md` — standalone position-17 contract/specification proposal.
- `tests/test_007_26_POS17_TRACE_TRC.py` — package-local standard-library `unittest` suite (46 tests; not an Item 009 allocated test file).
- `TEST_RUN_LOG.txt` — actual output from the local test run.
- `TEST_RECEIPT.json` — environment, commands, counts and qualification limits.
- `PACKAGE_STATUS.json` — canonical identity, source lineage, allocation and qualification status.
- `SHA256SUMS.txt` — hashes for package files, excluding the checksum list itself.

## Requirements

Python 3.11 or later; Python standard library only. No pytest or third-party package is required.

## Run in PowerShell 7

Extract the archive, then run from the package directory:

```powershell
py -3.11 -m py_compile .\007.26_POS17_TRACE_TRC.py .\tests\test_007_26_POS17_TRACE_TRC.py
py -3.11 -m unittest discover -s .\tests -v
```

Or use the available Python executable:

```powershell
python -m py_compile .\007.26_POS17_TRACE_TRC.py .\tests\test_007_26_POS17_TRACE_TRC.py
python -m unittest discover -s .\tests -v
```

## Behaviour

`ProvenanceRecorder.trace(request)` accepts an explicit root, content-addressed nodes, link edges, a version-pinned link-kind registry envelope and explicit graph/byte limits. It verifies node and link SHA-256 values, resolves endpoints and link kinds by stable identifiers, traverses only `PROVENANCE` edges, sorts outgoing links deterministically, detects reachable provenance cycles, and emits a trace manifest with exact reachable node/link references and hashes.

The traversal uses iterative depth-first search. Resource limits include maximum node count, edge count, traversal depth and total bytes supplied.

## Explicit exclusions

TRACE is a lineage traversal engine, not the LINK or PROVE engine. It does not validate CAUSE semantics, authenticate source origin or signatures, validate trusted-key/revocation state, prove custody, decide claim truth, create evidence receipts, mutate the ten-field record, write the ledger, persist ARC events or promote MODE. Hash equality proves byte identity relative to the supplied digest, not authenticity or authority.

The local registry digest uses the module's deterministic JSON representation; it is not asserted to be a production JCS/RFC 8785 serializer. The package does not include a production-approved link-kind registry or signature authority.

## Authority and repository status

The operative system baseline remains the owner-ratified MSSV V2.0.0. This package does not modify MSSV. The canonical crosswalk describes the proposed binding class `ProvenanceRecorder`; the live production binding/dispatcher remains NOT_PROVED.

The filename `007.26_POS17_TRACE_TRC.py` follows the firing-position numbering used by the prior Library build. Current Item 001 allocation/read-back was not performed for this package. No Item 009 contract or conformance-test number is invented or claimed allocated.

No Git repository, branch, working tree, production ledger, ARC store, user `Z:` drive or Windows machine was modified by this build.
