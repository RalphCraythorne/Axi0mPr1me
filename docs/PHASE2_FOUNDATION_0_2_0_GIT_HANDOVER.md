# Axi0mPr1me Phase 2 Foundation 0.2.0 — Git handover

**Historical baseline:** Axi0mPr1me master specification v1.0.1 (unchanged at the time of the 0.2.0 handover).  
**Current normative authority:** Item 005, MSSV2 V2.0.0 (OWNER-RATIFIED).  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Historical branch:** build/phase2-foundation-20261220  
**Base commit:** 6f764a1e643eefc5295d864fc0aaba6df2e57a60  
**Release package:** Axi0mPr1me_PHASE2_FOUNDATION_0_2_0.zip  
**Final ZIP SHA-256:** b2e409559e74d7ca4e39f476ebf01437d2676738ea189edd3e0b2d2d3d22d048  
**Source tarball SHA-256:** 49c480f060b07186b4b6e623683e343583a4a9da86ee332b786600c43b484119

## What is delivered

Phase 2 now contains exact ten-field records, duplicate-aware JSON input, canonical serialization, versioned record/metadata/binding hash framing, atomic monotonic sequence allocation, append-only local SQLite persistence, metadata binding, frozen Phase 2 B-03/B-04 schema contracts and tests. The package includes a sample pump-house MODE 0 record and operator commands.

The master specification v1.0.1 was not changed by that historical branch. The framing contract was a versioned Phase 2 implementation decision and was not literal text in §2.4.

## Verified test boundary

- 45 tests passed in the extracted ZIP smoke test.
- Runtime used for this historical evidence: Linux x86_64, Python 3.13.5.
- Wheel installation and CLI smoke tests passed in an isolated environment.
- PRODUCTION profile is blocked; TEST_ONLY is the only permitted execution profile.
- No Windows/Python 3.11 qualification is claimed.
- No production trust anchors, production identities/keys, signed domain matrix or production dispatch are supplied.
- Phase 2 does not implement the 39-engine dispatcher, ARC ORC, evidence receipt issuance, MODE 1 promotion or production release.
- The final ZIP passes archive integrity validation and contains no SQLite transient -wal / -shm sidecars.

## Historical hash framing

The 0.2.0 handover recorded a candidate implementation contract using RECORD-V1,
METADATA-V1 and RECORD-BINDING-V1 domain separators. That record is preserved as
historical evidence; it is not silently rewritten by the later checked-in
phase2-testonly source review.

## Install / run on Windows PowerShell

The historical package instructions below describe the 0.2.0 delivery only.
They are not current permission to execute Phase 2 Step B. Current execution is
governed by Item 002 §14, including its explicit Step B authority and evidence
requirements.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\INSTALL_AND_RUN_PHASE2.ps1
```

## Source review addendum — 2026-12-25

The checked-in phase2-testonly/src/axiompr1me/core.py is a source package
review target distinct from the historical source tarball named above. Its
current candidate framing uses RECORD-CONTENT-v1, RECORD-METADATA-v1 and
RECORD-IDENTITY-v1. The historical source archive has not been reconstructed
and compared in this review; equivalence is NOT_PROVED. Open decision O-11
remains OPEN. No production hash algorithm is selected or frozen here.

A static defect was found in the checked-in source's dictionary canonicaliser,
and SQLite connection closure was not explicit. A v0.2.1 correction candidate
was prepared on a separate working branch. Tests were NOT_RUN. The 45/45
historical result above remains a record of its original reported artifact and
environment; it is not evidence for the v0.2.1 source revision.

Step B remains BLOCKED because Item 002 §14.3 requires the exact owner-approved
Item 028, while Item 001 records Item 028 as RESERVED — NOT CREATED. No Item
028 search, recovery or recreation was performed.
