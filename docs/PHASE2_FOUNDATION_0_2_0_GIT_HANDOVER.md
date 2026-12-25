# Axi0mPr1me Phase 2 Foundation 0.2.0 — Git handover

**Baseline:** Axi0mPr1me master specification v1.0.1 (unchanged)  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Branch:** `build/phase2-foundation-20261220`  
**Base commit:** `6f764a1e643eefc5295d864fc0aaba6df2e57a60`  
**Release package:** `Axi0mPr1me_PHASE2_FOUNDATION_0_2_0.zip`  
**Final ZIP SHA-256:** `b2e409559e74d7ca4e39f476ebf01437d2676738ea189edd3e0b2d2d3d22d048`  
**Source tarball SHA-256:** `49c480f060b07186b4b6e623683e343583a4a9da86ee332b786600c43b484119`

## What is delivered

Phase 2 now contains exact ten-field records, duplicate-aware JSON input, canonical serialization, versioned record/metadata/binding hash framing, atomic monotonic sequence allocation, append-only local SQLite persistence, metadata binding, frozen Phase 2 B-03/B-04 schema contracts and tests. The package includes a sample pump-house MODE 0 record and operator commands.

The master specification v1.0.1 is not changed by this branch. The framing contract is a versioned Phase 2 implementation decision and must not be misrepresented as existing literal text in §2.4.

## Verified test boundary

- 45 tests passed in the extracted ZIP smoke test.
- Runtime used for this evidence: Linux x86_64, Python 3.13.5.
- Wheel installation and CLI smoke tests passed in an isolated environment.
- PRODUCTION profile is blocked; TEST_ONLY is the only permitted execution profile.
- No Windows/Python 3.11 qualification is claimed.
- No production trust anchors, production identities/keys, signed domain matrix or production dispatch are supplied.
- Phase 2 does not implement the 39-engine dispatcher, ARC ORC, evidence receipt issuance, MODE 1 promotion or production release.
- The final ZIP passes archive integrity validation and contains no SQLite transient `-wal` / `-shm` sidecars.

## Frozen Phase 2 record-hash framing (implementation contract)

Contract ID: `AXI0MPR1ME-RECORD-HASH-FRAMING-V1`.

```
FRAME(x) = U64BE(byte_length(x)) || x
record_hash  = SHA256("AXI0MPR1ME-RECORD-V1\0"  || FRAME(canonical_record_bytes))
metadata_hash = SHA256("AXI0MPR1ME-METADATA-V1\0" || FRAME(canonical_metadata_bytes))
binding_hash = SHA256("AXI0MPR1ME-RECORD-BINDING-V1\0"
                      || FRAME(NFC(ledger_id).UTF8)
                      || FRAME(raw_record_digest_bytes)
                      || FRAME(raw_metadata_digest_bytes))
```

Record, metadata and binding use separate domain separators. Measurement time is external metadata; it is included in `metadata_hash` and tied to the record by `binding_hash`, without adding an eleventh record field. The selected identifier prefix is `AXI0MPR1ME-`; `P39-` is not selected. This contract is versioned and test-vector-backed, but requires formal incorporation by a controlled specification revision before it is treated as an amendment to the normative master specification.

## Open decision register

There are **11 OPEN** decisions:
1. O-01 — Comparison approach identifiers versus evidence-method registry identifiers.
2. O-02 — Gate 4 receipt/outcome for non-numeric or quantity-inapplicable claims.
3. O-03 — Whether and how a MODE 1 record is created for REJECTED1.
4. O-04 — Expired receipt to claim workflow-state mapping.
5. O-05 — Field-by-field public-key registry entry schema.
6. O-06 — Post-commit receipt/key revocation and reassessment procedure.
7. O-07 — Error-code to claim-outcome, slot-outcome and run-status mapping.
8. O-08 — INSUFFICIENT disposition: HELD versus terminal UNRESOLVED.
9. O-09 — Matrix versus criticality precedence conflict between §§4.2 and 6.4.
10. O-10 — ORDER (11) and LOG (35) behaviour in DRY_RUN.
11. O-11 — Duplicate item 20 in §18 acceptance list (editorial correction).

There are **3 NOT_AVAILABLE** inputs:
- N-01 — Production external checkpoint / trust anchor.
- N-02 — Production trusted identities, keys and custody.
- N-03 — Detached cryptographic approval receipt for owner ratification.

Resolved reconciliation items include: MODE 1 parent linkage is through the promotion manifest, not CAUSE; CAUSE=NONE only means no asserted causal predecessor; B-03/B-04 schemas freeze in Phase 2; record hash framing is frozen in this versioned implementation contract; Phase 3 character/event chain and Merkle/checkpoint work remains later; TEST_ONLY fixtures must be rejected under a PRODUCTION profile.

## Install / run on Windows PowerShell

Download and extract `Axi0mPr1me_PHASE2_FOUNDATION_0_2_0.zip`, then in PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\INSTALL_AND_RUN_PHASE2.ps1
```

The installer checks Python 3.11+, creates `.venv` only when absent, installs the package and test dependencies, runs the test suite, and writes timestamped reports under `evidence\`. Run it from a new extraction folder; it does not overwrite existing evidence reports.

The source package can also be inspected with:

```powershell
.\.venv\Scripts\python.exe -m axiompr1me self-check
.\.venv\Scripts\python.exe -m axiompr1me ledger-demo --db .\runtime\pump-demo.sqlite3
.\.venv\Scripts\python.exe -m axiompr1me ledger-verify --db .\runtime\pump-demo.sqlite3
.\.venv\Scripts\python.exe -W error::ResourceWarning -m pytest -q
```

Use a new database path; the app refuses to overwrite an existing database.

## Reconstruct the source archive from this Git branch

The compressed source distribution is stored as four Base64 text chunks under `implementation/source/`. From the repository root in PowerShell:

```powershell
$names = 1..4 | ForEach-Object { "implementation/source/Axi0mPr1me_PHASE2_SOURCE_0_2_0.tar.gz.b64.part{0:D2}" -f $_ }
$b64 = ($names | ForEach-Object { [IO.File]::ReadAllText((Resolve-Path $_)) }) -join ''
$bytes = [Convert]::FromBase64String($b64)
[IO.File]::WriteAllBytes(".\Axi0mPr1me_PHASE2_SOURCE_0_2_0.tar.gz", $bytes)
$actual = (Get-FileHash ".\Axi0mPr1me_PHASE2_SOURCE_0_2_0.tar.gz" -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actual -ne "49c480f060b07186b4b6e623683e343583a4a9da86ee332b786600c43b484119") { throw "SOURCE ARCHIVE HASH MISMATCH: $actual" }
tar -xzf ".\Axi0mPr1me_PHASE2_SOURCE_0_2_0.tar.gz"
```

This branch is a Phase 2 build candidate, not an approved production release.


## Source review addendum — 2026-12-25

The checked-in phase2-testonly/src/axiompr1me/core.py is a source package
review target distinct from the historical source tarball named above. Its
current candidate framing uses RECORD-CONTENT-v1, RECORD-METADATA-v1 and
RECORD-IDENTITY-v1. The historical source archive has not been reconstructed
and compared in this review; equivalence is NOT_PROVED. Open decision O-11
remains OPEN. No production hash algorithm is selected or frozen here.

A static defect was found in the checked-in source's dictionary canonicaliser,
and SQLite connection closure was not explicit. The console entry point also
referenced a missing module, and Decimal.normalize() could round long values
under the active context. A v0.2.1 correction candidate was prepared on a
separate working branch. Tests were NOT_RUN. The 45/45 historical result above
remains a record of its original reported artifact and environment; it is not
evidence for the v0.2.1 source revision.

Step B remains BLOCKED because Item 002 §14.3 requires the exact owner-approved
Item 028, while Item 001 records Item 028 as RESERVED — NOT CREATED. No Item
028 search, recovery or recreation was performed.
