# PRIME 39-engine inventory, package and test audit

**Audit date:** 31 December 2026  
**Execution environment:** Python 3.13.5, Linux x86_64 sandbox  
**Target drive:** `Z:\39_ENGINES` — **NOT ACCESSIBLE in this session**

## 1. Executive result

- **Canonical identity audit: DONE** — the master register defines 39 engine IDs and separate firing positions. Engine ID is not the firing position.
- **Library ZIP audit: DONE** — 19 ZIPs checked for archive integrity; all passed CRC checks. All 53 Python files extracted from those ZIPs passed Python syntax compilation.
- **Library test audit: DONE / PARTIAL** — the archived packages and the additional Library loose candidates listed below were tested in this sandbox. The Windows `Z:` extracted copies remain **NOT_TESTED** because the drive was not mounted.
- **Renaming: NOT_DONE** — no original folders/files were renamed. The exact local folder contents and hashes must be compared before renaming.

## 2. Numbering findings

Canonical master register: **Engine ID 001–039** with a separate firing-position mapping. Example: Engine `008` is PROVE at position `30`; Engine `009` is READ at position `05`; Engine `010` is PLACE at position `09`; Engine `016` is SORT at position `20`; Engine `020` is ORDER at position `11`. The master specification establishes the mapping; do not infer positions from the engine ID.

| Engine ID | Canonical engine | Firing position | Supplied Z-list finding |
|---:|---|---:|---|
| 001 | RECEIVE | 01 | Folder, ZIP and loose source/test listed |
| 002 | REGISTER | 02 | Folder, ZIP and loose source/test listed |
| 003 | CONVERT | 03 | Contained in combined 001–003 bundle; separate evidence ZIP also listed |
| 004 | SPLIT | 04 | Three candidate packages/folders plus evidence/review listed |
| 005 | CHANGE | 19 | Folder/ZIP/source listed |
| 006 | TRACE | 17 | Folder/ZIP/source listed; loose source may differ from passing ZIP source |
| 007 | LINK | 18 | Specification proposal only; no implementation/test identified |
| 008 | PROVE | 30 | Two package names/versions listed; source/test same in two ZIPs, contract/status differ |
| 009 | READ | 05 | No READ folder/ZIP in supplied path list; separate Library source/test candidate exists |
| 010 | PLACE | 09 | No PLACE folder/ZIP in supplied path list; separate Library source/test candidate exists |
| 011 | DEFINE | 07 | Folder/ZIP/source listed |
| 012 | OPERATE | 23 | Folder/ZIP/source listed |
| 013 | WORD | 06 | Folder/ZIP/source listed |
| 014 | PACK | 10 | Folder/ZIP/source listed |
| 015 | NAME | 08 | Folder/ZIP/source listed |
| 016 | SORT | 20 | Proposed specification in Library; no implementation/test package in supplied list |
| 017–039 | GROUP through KNOW | Various | No corresponding candidate packages represented in supplied path list |

**Immediate coverage gap among IDs 001–015:** Engine 007 LINK has only a proposal, while Engines 009 READ and 010 PLACE have candidate source/test files in the Library but are absent from the supplied Z-drive inventory. Engine 016 SORT is specification-only. IDs 017–039 are in the master register but not represented in this extracted package set; that is a scope gap, not proof that every one was scheduled for this build batch.

**Do not fill gaps in Item 007 file numbers by counting engine IDs.** Item 007 implementation file IDs, Item 009 test/contract IDs, Engine IDs, and firing positions are separate numbering systems. Do not invent Item 007 IDs for DEFINE/WORD/NAME or Item 009 IDs for local test harnesses.

## 3. Test results — exact ZIP contents

The following runs were performed on extracted copies of the Library ZIPs, not on the user’s Z-drive folders. Every test log is included in the evidence archive and has a SHA-256 recorded in the CSV.

| Engine / candidate | Tests | Result | Source SHA-256 (prefix) | Test SHA-256 (prefix) | Package ZIP |
|---|---:|---|---|---|---|
| 001 RECEIVE — standalone RECEIVE archive | 16/16 | PASS | `8d68ce264958` | `e403b7771626` | `PRIME_RECEIVE_ENGINE_001_TEST_ONLY.zip` |
| 002 REGISTER — standalone REGISTER archive | 34/34 | PASS | `4b7382ce514e` | `20ed90e9e18a` | `PRIME_REGISTER_ENGINE_002_TEST_ONLY.zip` |
| 001 RECEIVE — combined 001–003 archive RECEIVE variant | 16/16 | PASS | `224c6840c0a2` | `6a61d8be45d6` | `PRIME_ENGINES_001_003_TEST_ONLY.zip` |
| 002 REGISTER — combined 001–003 archive REGISTER variant | 34/34 | PASS | `4b7382ce514e` | `e038eec954bb` | `PRIME_ENGINES_001_003_TEST_ONLY.zip` |
| 003 CONVERT — combined 001–003 archive | 37/37 | PASS | `1c17ae03870e` | `171cc969e4f9` | `PRIME_ENGINES_001_003_TEST_ONLY.zip` |
| 004 SPLIT — A — legacy in-memory | 34/34 | PASS | `f5e7dbf260f3` | `0e46b3f2affa` | `PRIME_SPLIT_ENGINE_004_TEST_ONLY(1).zip` |
| 004 SPLIT — B — persisted-store package | 29/29 | PASS | `d98ae9692f77` | `9e755a565c8c` | `PRIME_SPLIT_ENGINE_004_TEST_ONLY.zip` |
| 004 SPLIT — C — persisted delivery bundle | 29/29 | PASS | `d98ae9692f77` | `9e755a565c8c` | `PRIME_SPLIT_ENGINE_004_TEST_ONLY(2).zip` |
| 005 CHANGE — official named ZIP package candidate | 54/54 | PASS | `0c205cc44913` | `286381468129` | `PRIME_CHANGE_ENGINE_005_TEST_ONLY.zip` |
| 006 TRACE — TRACE package ZIP candidate | 46/46 | PASS | `a1fdb844bdcb` | `eb2d10bcfbf3` | `PRIME_TRACE_ENGINE_006_TEST_ONLY.zip` |
| 008 PROVE — PRIME_PROVE_TESTONLY_PACKAGE ZIP | 24/24 | PASS | `5e85a20fbc84` | `0b8047d61c21` | `PRIME_PROVE_TESTONLY_PACKAGE.zip` |
| 008 PROVE — v0.1.1 ZIP package | 24/24 | PASS | `5e85a20fbc84` | `0b8047d61c21` | `PRIME_ENGINE_008_PROVE_TEST_ONLY_v0.1.1.zip` |
| 011 DEFINE — DEFINE package ZIP | 40/40 | PASS | `ddfed4bb8e7b` | `c53441efd5bf` | `PRIME_DEFINE_ENGINE_011_TEST_ONLY.zip` |
| 012 OPERATE — OPERATE package ZIP | 59/59 | PASS | `b86d33f9b978` | `8ce5258b4590` | `PRIME_OPERATE_ENGINE_012_TEST_ONLY.zip` |
| 013 WORD — WORD package ZIP | 55/55 | PASS | `0c6a61e38600` | `650d9941396a` | `PRIME_WORD_ENGINE_013_TEST_ONLY.zip` |
| 014 PACK — PACK package ZIP | 49/49 | PASS | `5f6adf78f6c4` | `74ba55f8bf63` | `PRIME_PACK_ENGINE_014_TEST_ONLY.zip` |
| 015 NAME — NAME package ZIP | 41/41 | PASS | `68cae66dd7ad` | `7484ece4d6a3` | `PRIME_NAME_ENGINE_015_TEST_ONLY.zip` |
| AVeriTeC blind-input adapter — synthetic blind-input test ZIP | 9/9 | PASS | `282b316486c2` | `5c307f6c9231` | `PRIME_AVERITEC_BLIND_INPUT_TESTONLY.zip` |

The combined `PRIME_ENGINES_001_003_TEST_ONLY.zip` contains separate RECEIVE, REGISTER and CONVERT suites: 16/16, 34/34 and 37/37. The standalone RECEIVE and REGISTER ZIPs were also run independently; their test/source versions are not all byte-identical to the combined bundle.

## 4. Additional Library candidates not present as complete ZIPs in the supplied list

| Engine / candidate | Tests | Result | Exact finding |
|---|---:|---|---|
| 009 READ — Library source/test pair; absent from supplied Z list | 21/21 | PASS_LIBRARY_COPY_ONLY | Source 007.14_POS05_READ_REA.py and test_007_14_POS05_READ_REA.py; no READ package folder/ZIP in supplied Z path list. |
| 010 PLACE — Library source/test pair; absent from supplied Z list | 53/53 | PASS_LIBRARY_COPY_ONLY | Source 007.18_POS09_PLACE_PLC.py and test_007_18_POS09_PLACE_PLC.py; README says 50 but current test file executes 53. |
| 006 TRACE — alternate loose Library source variant; not archive source | 43/46 | FAIL_LIBRARY_COPY_ONLY | Recursive depth traversal raises RecursionError; manifest omits lineage_link_refs and lineage_node_refs. This differs from the 17,193-byte ZIP source, which passes. |
| 005 CHANGE — alternate loose Library source variant; not archive source | 0/0 | FAIL_IMPORT | Test discovery fails: imported source has no ChangeRequest attribute. No test cases executed. |
| 008 PROVE — legacy loose Library source/test candidate; not user ZIP payload | 15/15 | PASS_LIBRARY_COPY_ONLY | Older candidate pair; do not merge with v0.1.1 package identity. |

**TRACE warning:** the passing 006 ZIP contains source SHA `a1fdb844…` (17,193 bytes). A separate loose Library file named `007.26_POS17_TRACE_TRC.py` has SHA `3eaa2410…` and fails three tests: recursion depth handling (`RecursionError`), missing `lineage_link_refs`, and missing `lineage_node_refs`. The loose Z-drive file in your list must be hash-matched to determine which candidate you have.

**CHANGE warning:** the passing CHANGE ZIP source SHA is `0c205cc4…`. A second loose candidate SHA `161ca8ca…` cannot load the bundled test because it lacks `ChangeRequest`; zero test cases ran for that candidate.

**PLACE count discrepancy:** the loose Library PLACE suite ran 53 tests, although the current README reports 50. The count in the executed test output is 53.

## 5. Duplicate and variant findings

- **SPLIT 004:** three ZIP identities represent two distinct source/test sets. Candidate A has 34 tests; candidates B and C have 29 tests each. B and C source/test files are byte-identical, although C is the larger delivery archive with additional records. No authoritative SPLIT candidate was selected in its review record. Preserve all three package identities until owner selection.
- **PROVE 008:** `PRIME_PROVE_TESTONLY_PACKAGE.zip` and `PRIME_ENGINE_008_PROVE_TEST_ONLY_v0.1.1.zip` use byte-identical implementation and conformance-test files (24/24 each), but their contract and package-status files differ. Do not delete either as a duplicate.
- **RECEIVE 001:** standalone ZIP and combined 001–003 ZIP use different source/test hashes, though both suites pass 16 tests. Keep the two generations distinct until exact Z-drive hashes are compared.
- **REGISTER 002:** the stand-alone and combined ZIP test files have different hashes, though both suites pass 34 tests. Preserve both.

## 6. Archive, syntax and checksum verification

- ZIP CRC/integrity: **19/19 PASS**.
- Python syntax: **53/53 PASS** across extracted ZIP `.py` files.
- Self-contained package checksum manifests: **126/126 entries matched**.

- SPLIT evidence/review bundle checksum manifest: **41/41 PASS**.

- Some checksum manifests embedded inside the SPLIT review evidence intentionally refer to original candidate source/test files not duplicated inside the evidence-only ZIP; those references were not treated as missing implementation packages.

## 7. Safe naming / renaming disposition

**No renames executed.** Recommended consistent package folder pattern for future owner-approved normalization: `PRIME_<ENGINE_NAME>_ENGINE_<3-digit-engine-ID>_TEST_ONLY`, adding a version suffix only where the package metadata itself declares a version. This pattern is a normalization recommendation, not an allocation of Item 007/009 file IDs.

| Current supplied name | Recommended disposition | Status |
|---|---|---|
| `PRIME_RECEIVE_ENGINE_001_TEST_ONLY` | Already follows proposed folder pattern; keep each version separate | **NO_RENAME** |
| `PRIME_REGISTER_ENGINE_002_TEST_ONLY` | Already follows proposed folder pattern | **NO_RENAME** |
| `PRIME_ENGINES_001_003_TEST_ONLY` | Keep as combined package; do not rename as a single engine | **KEEP_COMBINED** |
| `PRIME_SPLIT_ENGINE_004_TEST_ONLY / TEST_ONLY2 / TEST_ONLY3` | Retain three distinct candidate identities; replace numeric suffixes only after matching ZIP SHA to candidate A/B/C | **WAIT_FOR_HASH_MATCH** |
| `PRIME_CHANGE_ENGINE_005_TEST_ONLY` | Already follows proposed folder pattern; verify folder source SHA is 0c205cc4… | **HASH_CHECK_REQUIRED** |
| `PRIME_TRACE_ENGINE_006_TEST_ONLY` | Already follows pattern; verify its source SHA is a1fdb844… before accepting folder as passing variant | **HASH_CHECK_REQUIRED** |
| `PRIME_ENGINE_007_LINK_SPEC_AND_005_006_TESTONLY_BUILD_20261231` | Keep as a mixed specification/build bundle; not a completed LINK engine package | **KEEP_COMBINED_SPEC_BUNDLE** |
| `PRIME_PROVE_TESTONLY_PACKAGE` | Normalize order to PRIME_PROVE_ENGINE_008_TEST_ONLY only after recording its unique contract/status metadata | **RENAME_CANDIDATE_ONLY** |
| `PRIME_ENGINE_008_PROVE_TEST_ONLY_v0.1.1` | Normalize order to PRIME_PROVE_ENGINE_008_TEST_ONLY_v0.1.1; preserve as a distinct metadata version | **RENAME_CANDIDATE_ONLY** |
| `PRIME_DEFINE_ENGINE_011_TEST_ONLY` | Already follows proposed folder pattern | **NO_RENAME** |
| `PRIME_OPERATE_ENGINE_012_TEST_ONLY` | Already follows proposed folder pattern | **NO_RENAME** |
| `PRIME_WORD_ENGINE_013_TEST_ONLY` | Already follows proposed folder pattern | **NO_RENAME** |
| `PRIME_PACK_ENGINE_014_TEST_ONLY` | Already follows proposed folder pattern | **NO_RENAME** |
| `PRIME_NAME_ENGINE_015_TEST_ONLY` | Already follows proposed folder pattern | **NO_RENAME** |
| `SPLIT_004_CANDIDATE_TEST_EVIDENCE_20261231 / SPLIT_004_REVIEW_20261231` | Keep as evidence/review folders, not engine packages | **KEEP_EVIDENCE** |
| `PRIME_AVERITEC_BLIND_INPUT_TESTONLY` | Keep separate; proposed AVeriTeC adapter, not canonical 39-engine package | **KEEP_EXTERNAL_ADAPTER** |

**Loose source/test filenames:** `007.10`, `007.13`, `007.26`, `007.28`, and `007.39` carry Item 007 file numbering, but the exact source file ID is not derivable from an engine ID or position. `NAME_ENGINE_015_TEST_ONLY.py`, `DEFINE_ENGINE_011_TEST_ONLY.py`, `WORD_ENGINE_013_TEST_ONLY.py`, and local `test_...` files must not be renamed to invented `007.*` or `009.*` IDs. Confirm Item 001/007/009 allocation and exact source hash first.

## 8. What remains blocked / required for completion

1. The actual `Z:\39_ENGINES` extracted directories were not accessible; therefore the local copies have not been individually hashed, tested or renamed.
2. The Z-drive tree must be inventoried with relative paths, file sizes and SHA-256 values, including every extracted folder and ZIP. Then match each local file to the tested archive source/test hashes above.
3. Only after the hash map is reconciled should the rename plan be converted to an owner-approved, collision-checked rename operation. Preserve originals and create a before/after manifest.
4. Run each verified local package on the owner’s target Windows/Python version. This Linux/Python 3.13.5 pass does not establish Windows/Python 3.11 behaviour.
5. LINK 007, READ 009 and PLACE 010, SORT 016 and IDs 017–039 need owner-scope decisions and/or separate packages/specs before they can be called missing implementation work.

## 9. Evidence files

- `PRIME_39_ENGINE_TEST_RESULTS_20261231.csv` — per-candidate counts, statuses, source/test/archive SHA-256 and test-log SHA-256.
- `PRIME_39_ENGINE_AUDIT_EVIDENCE_20261231.zip` — archived test logs, ZIP integrity records, syntax-check output, checksum-manifest check, and this report.


**Final status:** numbering audit **DONE**; Library ZIP/source-copy test pass **DONE / PARTIAL**; exact Z-drive test pass **NOT_TESTED**; local renames **NOT_DONE**.
