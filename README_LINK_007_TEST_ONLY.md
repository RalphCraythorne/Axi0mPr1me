# PRIME LINK 007 — TEST_ONLY package

**Canonical engine:** `007` — LINK  
**Firing position:** `18`  
**Class:** `SKILL`  
**Build:** `0.1.0-test-only`  
**Authority:** owner-ratified MSSV V2.0.0; the detailed LINK proposal remains `PROPOSED_NOT_RATIFIED`.  
**Environment used:** CPython 3.13.5 / Linux container.  
**Git writes / Z-drive writes:** none.

## 1. Exact package tree

```text
PRIME_LINK_ENGINE_007_TEST_ONLY/
├── 007_PRIME_RUNTIME_CORE/
│   └── 007.27_POS18_LINK_LNK.py
├── spec/
│   ├── LINK_ENGINE_007_TEST_ONLY_BUILD_SPEC.md
│   └── LINK_POS18_ENGINE_007_SPEC_PROPOSAL.md
├── tests/
│   └── test_link_engine_007_testonly.py
├── PACKAGE_STATUS.json
├── TEST_RUN_RECEIPT.json
├── TEST_RUN_OUTPUT.txt
├── DEVELOPMENT_TEST_HISTORY.json
├── SHA256SUMS.txt
└── README_LINK_007_TEST_ONLY.md
```

The folder uses the audit's recommended package naming pattern. The implementation filename follows the existing LINK proposal, but `007.27` is **PROPOSED / ID_PENDING** until Item 001 verifies the formal allocation. The test filename is package-local and has **no Item 009 ID**. Do not rename it into a guessed `009.*` identity.

## 2. What the candidate does

- Validates canonical engine identity `007`, position `18`, class `SKILL`.
- Enforces a strict ten-field source record in canonical order.
- Recomputes the TEST_ONLY source-record hash.
- Checks link objects against an exact test schema and pinned test registry.
- Validates registry digest, stable entry ID, target kind, direction and registered semantics.
- Resolves target snapshots and recomputes exact target-byte hashes.
- Checks same-ledger binding and record-target sequence identity.
- Keeps `CAUSE` separate from dependency, evidence, provenance and general links.
- Checks that a causal predecessor is an existing earlier record matching the source `CAUSE` reference.
- For evidence links, checks receipt-to-claim and receipt-to-artifact hash binding.
- Enforces link/target/byte limits and deterministic result ordering/digests.
- Does not modify source records, links, target snapshots or ledger state.

## 3. Important limits

This is a pure in-memory TEST_ONLY structural validator. It does **not** authenticate link creators or signers, verify cryptographic signatures, load trusted production/revocation registries, prove causal support, establish evidence sufficiency, provide durable idempotency/concurrency, persist receipts, integrate with ARC/LOG or qualify production Gate 5. It always reports `NOT_AUTHENTICATED_TEST_ONLY` and `gate5_eligible=false`.

No production canonical serialization is claimed. Hashes and registry digests are test-fixture integrity checks only. The local validation report does not make a truth claim.

## 4. Run locally

Target command for the owner's Windows environment (not executed here):

```powershell
Set-Location 'Z:\39_ENGINES\PRIME_LINK_ENGINE_007_TEST_ONLY'
py -3.11 --version
py -3.11 -W error::ResourceWarning -m py_compile .\007_PRIME_RUNTIME_CORE\007.27_POS18_LINK_LNK.py .\tests\test_link_engine_007_testonly.py
py -3.11 -W error::ResourceWarning -m unittest discover -s .\tests -v
```

Container run used:

```text
python -W error::ResourceWarning -m unittest discover -s tests -v
```

## 5. Allocation and publication

- Proposed Item 007 source file: `007.27_POS18_LINK_LNK.py`; formal Item 001 allocation **NOT_VERIFIED**.
- Item 009 contract ID/path: **ID_PENDING**.
- Item 009 conformance-test ID/path: **ID_PENDING**.
- Contract ratification: **NOT_DONE**.
- Repository commit/push: **NOT_DONE**.
- Z-drive copy, rename or deduplication: **NOT_DONE**.
- Production qualification: **NOT_QUALIFIED**.

No other engine package was changed as part of this build.
