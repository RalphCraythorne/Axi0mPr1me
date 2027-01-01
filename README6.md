# PRIME Engine 008 — PROVE (TEST_ONLY build)

**Canonical engine ID:** `008`  
**Canonical firing position:** `30`  
**Class:** `SKILL`  
**Proposed implementation class:** `EvidenceAttestor`  
**Build package version:** `0.1.1` (repackaged and evidence-refreshed; implementation source unchanged)  
**Execution profile:** `TEST_ONLY`  
**Authority baseline:** Owner-ratified MSSV V2.0.0  
**Date:** 2026-12-31

## 1. Included artefacts

| File | Purpose | Status |
|---|---|---|
| `007.39_POS30_PROVE_PRV.py` | PROVE synthetic implementation candidate | TEST_ONLY; binding not proved |
| `009.73_POS30_PROVE_PRV_CONTRACT.md` | PROVE contract proposal | Proposed; not ratified |
| `009.112_POS30_PROVE_PRV_TEST.py` | Local synthetic conformance suite | 24 tests; rerun PASS |
| `PACKAGE_STATUS.json` | Machine-readable build/qualification status | Informational evidence record |
| `VERIFICATION_RECORD.md` | Exact rerun command, environment, hashes and limits | Local verification record |
| `SHA256SUMS.txt` | SHA-256 for the other package files | Verified |

## 2. What this build does

This implementation is deliberately limited to synthetic TEST_ONLY fixtures. It exercises:

- exact supplied claim/artifact bytes and SHA-256 digest checks;
- synthetic source and evidence-method fixture lookup;
- `EXACT_SPAN` and `STRUCTURED_FIELD` test observations;
- immutable local artifact/claim/receipt objects and independent read-back;
- explicitly labelled HMAC-SHA256 TEST_ONLY receipt sealing;
- receipt integrity/tamper detection;
- idempotency and concurrent same-request handling; and
- fail-closed handling of missing or mismatched inputs.

An exact span or structured field match does not establish that a proposition is true. The fixture result remains method-limited and synthetic.

## 3. What this build does not do

This is **not** a production PROVE engine and does not:

- acquire evidence from live web sources or authenticate a real publisher/source;
- verify production authority, trust, source-independence or reviewer registries;
- use Ed25519 or another production asymmetric signing arrangement;
- create production Merkle inclusion proofs or independent signed checkpoints;
- integrate with canonical 41-event ARC execution/persistence;
- integrate with the canonical ten-field serializer/binding manifest;
- award a production Gate 1 pass or any other promotion gate;
- change MODE 0 to MODE 1, issue VERIFIED1, or commit a production ledger row.

HMAC-SHA256 in this package is a test seal only. The synthetic fixture key is not secret material and must never be used in production.

## 4. Run the tests

From the extracted package directory, use Python 3.11 or later:

```powershell
py -3.13 -W error::ResourceWarning 009.112_POS30_PROVE_PRV_TEST.py
```

Or, when the intended Python interpreter is already selected:

```powershell
python -W error::ResourceWarning 009.112_POS30_PROVE_PRV_TEST.py
```

Run the file directly. Its numeric filename prefix is not importable as a normal Python module name using `python -m unittest 009.112...`.

## 5. Allocation and governance boundary

The supplied prior status record reported these proposed/reserved file identities:

- implementation `007.39` — proposed path `007_PRIME_RUNTIME_CORE/007.39_POS30_PROVE_PRV.py`;
- contract `009.73` — proposed path `009_SEMANTIC_TESTER/contracts/009.73_POS30_PROVE_PRV_CONTRACT.md`;
- conformance test `009.112` — proposed path `009_SEMANTIC_TESTER/conformance/009.112_POS30_PROVE_PRV_TEST.py`.

Those reservation/PR statuses are historical package metadata and were **not refreshed by this build**. Item 001 allocation/merge, Item 007 owner acceptance, Item 009 contract ratification, and the controlled `EvidenceAttestor` binding must be independently confirmed before repository publication. No Git operation was performed for this package.

## 6. Verification summary

- Package source ZIP hash checked against the source manifest: PASS.
- Internal source-package SHA256SUMS: 7/7 PASS.
- Python compile check of implementation and test: PASS.
- Synthetic conformance tests: 24/24 PASS, Python 3.13.5 on Linux.
- Windows, Python 3.11, PowerShell execution and user's local Windows folder: NOT_TESTED.
- Production authentication/signature/registry/Merkle/ARC/ledger integration: NOT_TESTED / NOT_IMPLEMENTED.
- Production qualification: NOT_QUALIFIED.

See `VERIFICATION_RECORD.md` and `PACKAGE_STATUS.json` for the exact test scope. A test pass applies only to the included bytes and tested environment.
