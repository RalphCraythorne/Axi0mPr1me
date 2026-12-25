<!--
FILE ID: NOT_NUMBERED — package README
CANONICAL FILENAME: README.md
TITLE: Axi0mPr1me Phase 2 TEST_ONLY package
PURPOSE: Explain package scope, authority, execution boundary and known limitations.
FILE TYPE / FORMAT: Markdown
VERSION: 0.2.1
STATUS: TEST_ONLY — STATIC REMEDIATION CANDIDATE; NOT_TESTED
PROJECT: Axi0mPr1me / PRIME
OWNER: Repository owner
CREATED DATE: 2026-12-25
CREATED TIME: NOT_RECORDED
TIME ZONE: Africa/Johannesburg
CREATED BY: GPT-6 under the owner's repository-change instruction
GENERATOR / TOOL: ChatGPT; GitHub Git Data API
PARENT FILE ID AND VERSION: NOT_APPLICABLE — package README
SOURCE / ORIGIN: Existing phase2-testonly/README.md at main commit 5c80edbda3f2aba17c19a15b666d8fe54ceab33c
INPUT FILES AND VERSIONS: Items 001, 002, 005 V2.0.0; Phase 2 source v0.2.1
LOCAL ABSOLUTE PATH: NOT_AVAILABLE — repository-only edit
GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
GIT BRANCH: work/axiomprime/project-consolidation-item-043-20261225
GIT SOURCE BRANCH: work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2
GIT RELATIVE PATH: phase2-testonly/README.md
GIT COMMIT: Initial publication commit 2cf1bf8cdea6ab909a3a890862b8a567b7e902bc; header finalisation recorded in Item 006.
GIT PUBLICATION STATUS: SOURCE FILE READ-BACK VERIFIED; CARRIED INTO CONSOLIDATION BRANCH; MAIN NOT MERGED
DEPENDENCIES: Python 3.11+; optional pytest development dependency is not pinned by hash
WHAT THIS FILE DOES: Defines TEST_ONLY package purpose and safe execution boundary.
WHAT EACH PART DOES: Scope, authority, profile boundary, source review status and outstanding blockers.
FILES CREATED OR MODIFIED: phase2-testonly/README.md
FILES READ: Items 001, 002, 005; package source and runner
FILES NEVER TOUCHED: Item 005, Item 028, Item 029, main, production data, local worktrees
SIDE EFFECTS: Documentation only.
SECURITY / CREDENTIAL RULES: No production keys, credentials or production dispatch.
VALIDATION / TESTS: Static review only; NOT_RUN.
KNOWN LIMITATIONS: Not a production runtime; hash framing remains a TEST_ONLY candidate; B-03/B-04 schemas and production gates remain incomplete.
RELATED AUTHORITIES: Items 001, 002, 005, 006, 009.
REVISION HISTORY: 0.2.1 — clarified V2.0.0 authority and blocked Step B execution.
-->
# Axi0mPr1me Phase 2 TEST_ONLY

This package is a TEST_ONLY foundation, not the PRIME production runtime. The operative system authority is Item 005, MSSV2 V2.0.0 (owner-ratified). V1.0.1 references in earlier Phase 2 handover records are historical lineage; they do not supersede V2.0.0.

## Scope

The package contains:
- nine-field staging drafts with SEQUENCE assigned only by the ledger;
- strict MODE typing and basic field validation;
- duplicate-aware JSON decoding;
- deterministic canonical serialization for metadata objects and fixed-order committed records;
- Decimal support and rejection of binary floating-point values;
- candidate, domain-separated TEST_ONLY record and metadata hash framing;
- an append-only local SQLite ledger with atomic sequence allocation and read-back checks;
- TEST_ONLY profile rejection for PRODUCTION.

## Current source-review status

A static review found and prepared corrections for:
- dictionary canonicalisation incorrectly iterating over (key, value) tuples as if they were keys;
- mapping-order dependence in metadata canonicalisation;
- missing rejection of NFC-colliding object keys;
- SQLite connections not being explicitly closed.

The regression tests have been updated but were not run. No result is claimed for this source revision.

## Execution boundary

RUN_PHASE2_TESTONLY.ps1 is now a fail-closed guard. It exits BLOCKED before side effects because Item 002 §14.3 requires an exact owner-approved Item 028, while Item 001 records Item 028 as RESERVED — NOT CREATED. The script will not search for, recover, recreate or substitute Item 028.

The previous runner wrote .venv and evidence under the repository and installed an unpinned dependency. That execution path has been withdrawn. No Git, network, download, installation, test or repository-write operation is performed by the new guard.

## Hash-framing status

The code uses the candidate construction in docs/phase2/RECORD_HASH_FRAMING_DECISION.md. That candidate is not owner-frozen or production-approved. Open decision O-11 remains open. Do not use these hashes as production identifiers or cross-version proof material.

## Run status

- Source correction: STATIC REVIEW ONLY.
- Regression tests: NOT_RUN.
- PowerShell Step B: BLOCKED.
- Windows qualification: NOT_TESTED.
- Production dispatch and MODE 1 promotion: BLOCKED / NOT_IMPLEMENTED.
- Production PRIME qualification: NOT_QUALIFIED.


## Architecture requirements not implemented

This Phase 2 TEST_ONLY package does not implement the nine Item 043 architecture requirements. In particular, it does not provide one isolated episode per question, one bank per canonical reasoning function, a universal registry of bank/record addresses and provenance, a per-bank hash chain, separate verified-learning storage, reconstruction-to-original verification or a canonical shared-concept reference store. Its local SQLite append-only controls and record identity digest are limited to this prototype and do not prove those broader requirements.
