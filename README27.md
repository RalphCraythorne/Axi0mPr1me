# SPLIT 004 — candidate comparison and individual test record

Date: 31 December 2026  
Canonical identity: Engine 004 / firing position 04 / SPINE  
Overall disposition: **three ZIP identities, two distinct implementation/test sets; no authoritative candidate selected**.

## 1. Package identity comparison

| ZIP | Size | Package SHA-256 | Implementation SHA-256 | Test SHA-256 | Content classification |
|---|---:|---|---|---|---|
| `PRIME_SPLIT_ENGINE_004_TEST_ONLY(1).zip` | 15696 | `753ac2fb14c8dab1b8b8996d590d50045471d0c11d28c233e1d7417766acd6ec` | `f5e7dbf260f3657a8c87b3a80e17a3d47e2b9267bfef6ac133abc4ce65681ba3` | `0e46b3f2affaba08868079ba2638ade082b0d5954b64b94b8d0064e968237779` | Earlier in-memory candidate; separate source/test set |
| `PRIME_SPLIT_ENGINE_004_TEST_ONLY.zip` | 66241 | `fee2c5d3d5801bd65441ca0e6d6d82c434b72b2c3eb5cea4dc79a03ee71dd7cb` | `d98ae9692f77831ac95ca525a2b871dead92df37bffb27d56fd17d9fd198a46a` | `9e755a565c8ce52a276b8366982b7dae1edd04304a210d9ccf3174a0d696bd59` | Persisted-store candidate package |
| `PRIME_SPLIT_ENGINE_004_TEST_ONLY(2).zip` | 87624 | `b3c00fd58f0331376b643ac4033aee4ed5296f24134da06f2f9fe2f4d515d8f2` | `d98ae9692f77831ac95ca525a2b871dead92df37bffb27d56fd17d9fd198a46a` | `9e755a565c8ce52a276b8366982b7dae1edd04304a210d9ccf3174a0d696bd59` | Larger delivery archive; execution-set files identical to prior row |

All three ZIPs passed archive integrity checks. The B and C execution sets use byte-identical RECEIVE, REGISTER, CONVERT, SPLIT, and SPLIT test files. C contains additional packaging, receipts, historical logs and runner/documentation files; these do not change the implementation/test bytes.

## 2. Individually executed test results

| Candidate | Documented command executed | Python | Result | Warnings |
|---|---|---:|---:|---:|
| A — in-memory | `python 009.86_POS04_SPLIT_SPL_TEST.py` | 3.13.5 | **PASS 34/34**, exit 0 | 0 |
| B — persisted store | `python -m py_compile ...` then `python 009.86_POS04_SPLIT_SPL_TEST.py` | 3.13.5 | **PASS 29/29**, exit 0; compile exit 0 | 1 upstream REGISTER SQLite `ResourceWarning` |
| C — delivery bundle | `python -B 009.86_POS04_SPLIT_SPL_TEST.py` | 3.13.5 | **PASS 29/29**, exit 0 | 0 |

The B and C test modules were executed directly as documented. Only the SPLIT test module was run. The RECEIVE, REGISTER, CONVERT and combined 001–003 test suites were **not run** as part of these SPLIT executions. For B, the source syntax compile check covered the four dependency/engine source modules and the SPLIT test module; it did not execute their test suites.

## 3. Candidate differences

- Candidate A is the earlier in-memory implementation. Its test suite has 34 cases and imports its SPLIT implementation directly.
- Candidates B and C share a later content-addressed object store and local SQLite test journal implementation, with the same 29-case test module and exact upstream dependency source bytes.
- B emitted one `ResourceWarning` attributable to the upstream REGISTER SQLite connection handling. The upstream dependency was not modified. C's fresh execution emitted no such warning; the differing warning observation is retained, not used to infer the underlying connection lifecycle has been fixed.
- The test counts (34 versus 29) are different test suites and are not directly comparable as a quality score.

## 4. Test-only boundary

All implementations remain TEST_ONLY candidates. The candidate package documentation states the 009.47 contract is proposed and not ratified. The delimiter fixture profile is not approved for semantic segmentation; passing tests prove only the tested byte-handling, ordering, span, reconstruction, held-output and integrity assertions for the exact source bytes. They do not prove semantic atomicity, a qualified READ held-result hand-off, canonical ARC integration, production dispatch, MODE 1, VERIFIED1, or production qualification.

**No authoritative SPLIT variant is selected.** Preserve all three original ZIP identities. Actual Windows execution against `Z:\39_ENGINES` remains NOT_TESTED.

## 5. Captured evidence

The adjacent candidate directories preserve the tested package files' exact SHA-256 identities, Python version, stdout, stderr, exit codes, and B's compile output. The ZIP archive for this evidence set includes those captures and the machine-readable comparison record.
