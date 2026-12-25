# Axi0mPr1me Phase 2 Foundation 0.2.0 — Git handover

**Historical package baseline:** Axi0mPr1me master specification V1.0.1 (unchanged at the time of the 0.2.0 handover).  
**Current normative authority:** Item 005, MSSV2 V2.0.0 (OWNER-RATIFIED).  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Historical build branch:** build/phase2-foundation-20261220  
**Current consolidation branch:** work/axiomprime/project-consolidation-item-043-20261225  
**Historical base commit:** 6f764a1e643eefc5295d864fc0aaba6df2e57a60  
**Integrated Phase 2 source branch:** work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2  
**Integrated Phase 2 source commit:** 5267694c75195c4d0950580996af941c44b78ace  
**Release package:** Axi0mPr1me_PHASE2_FOUNDATION_0_2_0.zip  
**Reported historical ZIP SHA-256:** b2e409559e74d7ca4e39f476ebf01437d2676738ea189edd3e0b2d2d3d22d048  
**Reported historical source tarball SHA-256:** 49c480f060b07186b4b6e623683e343583a4a9da86ee332b786600c43b484119  
**Current status:** PARTIAL / TEST_ONLY; v0.2.1 source correction candidate NOT_TESTED; Step B BLOCKED; production NOT_QUALIFIED.

## 1. Historical 0.2.0 package

The original Phase 2 package delivered a ten-field record model, duplicate-aware JSON input, canonical serialization, record/metadata/binding hash framing, atomic monotonic sequence allocation, append-only local SQLite persistence, metadata binding, B-03/B-04 schema contracts and tests. It included a sample pump-house MODE 0 record and operator commands.

The V1.0.1 master specification was not changed by the historical 0.2.0 branch. V1.0.1 is historical lineage only. Item 005 MSSV2 V2.0.0 is the current operative specification.

## 2. Historical test evidence and exact limits

- 45 tests were reported PASS in an extracted ZIP smoke test.
- Reported environment: Linux x86_64, Python 3.13.5.
- Wheel installation and CLI smoke tests were reported PASS in an isolated environment.
- These are historical results for the reported 0.2.0 artifact; they were not re-executed as part of the v0.2.1 source correction.
- Current checked-in v0.2.1 regression tests: NOT_RUN.
- Windows/Python 3.11 qualification: NOT_TESTED.
- Phase 2 is TEST_ONLY. Production profiles, production trust anchors, production identities/keys, signed domain matrices and production dispatch are unavailable.
- Phase 2 does not implement the 39-engine dispatcher, ARC ORC, evidence receipt issuance, MODE 1 promotion or production release.

A historical test result is not evidence for a later source revision. Do not combine the 45/45 historical report with the current v0.2.1 candidate and report one passing suite.

## 3. Current checked-in v0.2.1 source-review status

Static inspection of the checked-in package identified these defects in the earlier source:
- dictionary canonicalisation treated dict.items() pairs as keys;
- metadata canonicalisation depended on mapping iteration order;
- NFC-colliding object keys were not rejected;
- SQLite connections were not explicitly closed;
- the console entry point referenced a missing axiompr1me.cli module;
- Decimal.normalize() could round long values under the active Decimal context.

The v0.2.1 correction candidate adds deterministic metadata key ordering, NFC key-collision rejection, context-independent Decimal formatting, explicit SQLite connection closure, a corrected package entry point and updated regression test definitions. The source and test files were read back from the Phase 2 r2 branch and integrated into the consolidation branch. The r1 and r2 code/test contents are identical apart from publication-header differences.

**Tests for v0.2.1 were NOT_RUN.** This is a static source correction candidate, not a runtime pass.

## 4. Hash-framing status

The 0.2.0 handover recorded an earlier candidate implementation contract using RECORD-V1, METADATA-V1 and RECORD-BINDING-V1 domain separators. The current checked-in source uses RECORD-CONTENT-v1, RECORD-METADATA-v1 and RECORD-IDENTITY-v1 candidate domains, described in docs/phase2/RECORD_HASH_FRAMING_DECISION.md.

These are distinct candidate framings. The earlier source archive has not been reconstructed and compared with the current checked-in package; equivalence is NOT_PROVED. Open decision O-11 remains OPEN. No production hash algorithm is selected, frozen or ratified by this handover.

## 5. Open decisions and unavailable controlled inputs

The authoritative CSV registers contain:

- 13 OPEN decisions: O-01 through O-13 in docs/phase2/OPEN_DECISION_REGISTER.csv.
- 9 NOT_AVAILABLE controlled inputs: M-01 through M-09 in docs/phase2/MISSING_CONTROLLED_INPUTS.csv.
- 6 Phase 3 implementation work packages, listed in docs/phase2/RECONCILIATION_AND_AMENDMENT_REGISTER.md.

These are different counts and must not be conflated. The CSV files are the detailed records; this summary does not replace them.

## 6. Phase and qualification boundary

- Phase 1 application skeleton: earlier scaffold report only; Windows rerun required.
- Phase 2 record/ledger: PARTIAL / TEST_ONLY; v0.2.1 correction candidate NOT_TESTED.
- Phase 3 Controlled Artefacts/integrity: NOT_STARTED; no production keys, checkpoint or signed matrix.
- Phase 4 engine contracts/bindings: NOT_STARTED; no live 39-adapter runtime claim.
- Phase 5 ARC ORC: NOT_STARTED; no 41-position runtime.
- Phase 6 seven-gate promotion: NOT_STARTED; no production signed receipts or authenticated reviewer.
- Phase 7 ORCS/UI/API: NOT_STARTED.
- Phase 8 security/deployment/migration: NOT_STARTED; platform and migration scope not qualified.
- Phase 9 independent qualification: NOT_STARTED; no release candidate or independent report.

## 7. Execution boundary

The historical Windows PowerShell installer/run commands describe the original 0.2.0 package only. They are not current permission to execute Phase 2 Step B.

The current RUN_PHASE2_TESTONLY.ps1 is a fail-closed guard. Step B remains BLOCKED because Item 002 §14.3 requires the exact owner-approved Item 028, while Item 001 records Item 028 as RESERVED — NOT CREATED. No Item 028 search, recovery, recreation or substitution was performed. Do not run the historical installer or reconstruct a source archive as a workaround.

## 8. Source archive reconstruction status

The earlier r2 handover described four Base64 source chunks under implementation/source/. That directory and those four chunks are absent from the consolidated repository tree. The reconstruction command therefore cannot be run from this branch. The historical source tarball hash above is a reported historical value only; archive reconstruction and equivalence against the checked-in v0.2.1 source remain NOT_AVAILABLE / NOT_PROVED.

## 9. Relationship to Item 043 architecture requirements

Item 043 and Item 005 V2.1.0 candidate amendments define nine additional architecture requirements: separate episodes per question, function-specific banks, append-only banks, registry addresses/provenance, per-bank record hash chains, immutable corrections, candidate learning pending verification, reconstruction against original source and shared concept references.

The current Phase 2 TEST_ONLY package does not implement or prove those nine requirements. It has a local SQLite ledger and candidate record-identity hashes; it does not demonstrate question episodes, 39 function-specific banks, a universal address/provenance registry, per-bank record hash chains, verified learning, reconstruction verification or canonical shared-concept references.

**Final status:** PHASE 2 PARTIAL / TEST_ONLY; v0.2.1 TESTS NOT_RUN; STEP B BLOCKED; HASH FRAMING UNRATIFIED; SOURCE ARCHIVE EQUIVALENCE NOT_PROVED; PRODUCTION NOT_QUALIFIED.
