# PRIME TEST_ONLY rerun evidence — 31 December 2026

## Execution result

The following tests were independently rerun from the exact files materialized from the ChatGPT Library, using Linux and Python 3.13.5. These are not runs of the inaccessible files on the user's `Z:` drive.

| Suite | Result | ResourceWarning lines |
|---|---:|---:|
| SPLIT 004 | 29/29 PASS | 2 |
| CONVERT 003 | 37/37 PASS | 0 |
| RECEIVE 001 | 16/16 PASS | 0 |
| REGISTER 002 | 34/34 PASS | 6 |
| RECEIVE + REGISTER 001–002 | 50/50 PASS | 0 |
| Combined 001–003 | 87/87 PASS | 22 |

All reported test suites had zero failures and zero skips. The Python syntax check passed for all eight source/test modules. Resource warnings are retained in the raw logs; they did not fail the test runs.

## Source baseline and conflict

The files executed match the SHA-256 values in the current `SPLIT_TEST_RECEIPT.json`. However, three files differ from the hashes recorded in the older `CONVERT_TEST_RECEIPT.json`: RECEIVE source, RECEIVE test, and REGISTER test. The REGISTER source, CONVERT source and CONVERT test match.

Therefore these fresh results apply to the exact source set listed in this package's `SHA256SUMS_PACKAGE.txt`. They do not reproduce the older CONVERT receipt's exact historical source set. The differing versions must remain separate until the original ZIPs/folders are compared.

## Outstanding items

- Windows execution: NOT_TESTED.
- Original `Z:\39_ENGINES` ZIPs/folders: NOT_TESTED here.
- AVeriTeC synthetic tests: NOT_TESTED here because the test module was not retrievable from the Library.
- AVeriTeC source audit checksum failure: BLOCKED pending the failed CSV row and expected/actual hashes.
- Source migration: NOT_DONE.
- Git publication: NOT_DONE.
- Production qualification: NOT_QUALIFIED.

## SPLIT scope limit

The SPLIT tests use an explicitly unapproved TEST_ONLY delimiter profile. They demonstrate byte segmentation, complete source coverage and byte-for-byte reconstruction. They do not prove semantic atomicity, READ held-result hand-off, canonical ARC integration or production qualification. The Item009 contract remains PROPOSED_NOT_RATIFIED.
