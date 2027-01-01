# CONVERT 003 — isolated TEST_ONLY evidence

Date: 31 December 2026
Canonical engine ID: 003
Canonical firing position: 03
Class: SPINE
Implementation version: 0.1.0

The CONVERT implementation and its own test module were copied to an isolated folder. The exact RECEIVE v0.1.1 and REGISTER v0.1.0 implementation modules required by CONVERT were supplied as dependencies from the combined 001–003 package. Original ZIPs and source files were not modified.

The CONVERT README specifies Python 3.13+ and the built-in `unittest` framework. Only this test module was executed:

`python3 -m unittest -v test_007_12_POS03_CONVERT_CNV.py`

Result: **PASS — 37/37 tests; zero failures; zero skips; zero ResourceWarning occurrences; exit code 0**, using Python 3.13.5 on Linux. No `pytest` dependency was required.

The RECEIVE and REGISTER implementations were loaded as CONVERT dependencies. Their test suites were not run in this execution. The pre-existing source-package receipt is retained for provenance; its combined 87/87 result is not counted as this run.

CONVERT remains TEST_ONLY. Its local derived-artifact store and test event journal do not qualify the canonical ARC event store, 41-event lifecycle, formal Item 009 contract, production storage, MODE 1 or VERIFIED1. Windows and the actual `Z:\39_ENGINES` folder remain NOT_TESTED.
