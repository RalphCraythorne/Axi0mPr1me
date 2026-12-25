# FILE ID: NOT_NUMBERED — package entry point
# CANONICAL FILENAME: __main__.py
# TITLE: Axi0mPr1me Phase 2 TEST_ONLY module entry point
# PURPOSE: Delegate module execution to the guarded package CLI.
# FILE TYPE / FORMAT: Python source
# VERSION: 0.2.1
# STATUS: TEST_ONLY — STATIC REMEDIATION CANDIDATE; NOT_TESTED
# PROJECT: Axi0mPr1me / PRIME
# OWNER: Repository owner
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under the owner's repository-change instruction
# GENERATOR / TOOL: ChatGPT; GitHub Git Data API
# PARENT FILE ID AND VERSION: NOT_APPLICABLE — package entry point
# SOURCE / ORIGIN: Existing phase2-testonly/src/axiompr1me/__main__.py at main commit 5c80edbda3f2aba17c19a15b666d8fe54ceab33c
# INPUT FILES AND VERSIONS: core.py v0.2.1; Item 002; Item 005 V2.0.0
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE — repository-only edit
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2
# GIT RELATIVE PATH: phase2-testonly/src/axiompr1me/__main__.py
# GIT COMMIT: Initial publication commit 2cf1bf8cdea6ab909a3a890862b8a567b7e902bc; header finalisation recorded in Item 006.
# GIT PUBLICATION STATUS: PUBLISHED TO r2 WORKING BRANCH; FILE READ-BACK VERIFIED
# DEPENDENCIES: Python 3.11+; standard library only
# WHAT THIS FILE DOES: Provides python -m axiompr1me entry.
# WHAT EACH PART DOES: Imports core.main and propagates its exit code.
# FILES CREATED OR MODIFIED: This file only.
# FILES READ: core.py.
# FILES NEVER TOUCHED: Item 005, Item 028, Item 029, main, production data
# SIDE EFFECTS: Executes the guarded TEST_ONLY CLI only when invoked.
# SECURITY / CREDENTIAL RULES: Production profile remains blocked.
# VALIDATION / TESTS: Static review only; NOT_RUN.
# KNOWN LIMITATIONS: CLI functionality remains untested on this revision.
# RELATED AUTHORITIES: Items 001, 002, 005, 006, 009.
# REVISION HISTORY: 0.2.1 — header and version alignment.
# -----------------------------------------------------------------------------
from .core import main

raise SystemExit(main())
