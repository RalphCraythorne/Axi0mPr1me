# PROVE 008 — build verification record

**Run date:** 2026-12-31  
**Scope:** Exact included implementation/test files in this package  
**Profile:** TEST_ONLY  
**Environment:** Linux x86_64, Python 3.13.5  
**Warning policy:** `ResourceWarning` promoted to error

## 1. Source provenance

The input archive was the Library-supplied `PRIME_PROVE_TESTONLY_PACKAGE.zip` (31,786 bytes), SHA-256:

`a81c3623e34a936c023f24457fc1e347f93db7afd12fcdef5dc6a92a46ad93a3`

The extracted implementation and test files were preserved byte-for-byte from that source archive. The contract copy has only its stale test-count references refreshed from 22 to 24; it remains `PROPOSED_NOT_RATIFIED`.

## 2. Package integrity

The source archive's internal `SHA256SUMS.txt` was checked before extraction: **7/7 PASS**.

The final build package has its own `SHA256SUMS.txt`, covering all included files except the manifest itself. Verify it with:

```bash
sha256sum -c SHA256SUMS.txt
```

## 3. Compile check

Command:

```bash
python -m py_compile 007.39_POS30_PROVE_PRV.py 009.112_POS30_PROVE_PRV_TEST.py
```

Result: **PASS**, exit code `0`.

## 4. Conformance rerun

Command:

```bash
python -W error::ResourceWarning 009.112_POS30_PROVE_PRV_TEST.py
```

Result: **24 tests run, 24 passed, 0 failures, 0 errors**, exit code `0`.

The passing cases cover identity/profile, absent/mismatched hashes, synthetic source/method rejection, exact-span and structured-field limits, invalid-byte preservation, receipt/artifact read-back, TEST_ONLY HMAC labelling and tamper checks, idempotency/replay, invalid MODE, no fabricated ARC event, separate claim/artifact hashes, and concurrent same-request identity.

## 5. Not tested or not qualified

| Capability/environment | Status |
|---|---|
| Windows execution | NOT_TESTED |
| Python 3.11 execution | NOT_TESTED |
| PowerShell runner execution | NOT_TESTED |
| User's `Z:\39_ENGINES` source tree | NOT_TESTED |
| Live source acquisition and authentication | NOT_IMPLEMENTED / NOT_TESTED |
| Production issuer authentication and asymmetric signature | NOT_IMPLEMENTED / NOT_TESTED |
| Production source/authority/trust registries | NOT_TESTED |
| Production Merkle proof and external checkpoint | NOT_IMPLEMENTED / NOT_TESTED |
| Canonical serializer/binding manifest integration | NOT_TESTED |
| Canonical ARC integration | NOT_TESTED |
| Production Gate 1 | NOT_QUALIFIED |
| MODE 1 promotion / VERIFIED1 | NOT_QUALIFIED |

**Conclusion:** the included TEST_ONLY candidate builds and passes its 24 synthetic tests in the recorded environment. This is not evidence of production evidence capture, a production Gate 1 result, or production qualification.
