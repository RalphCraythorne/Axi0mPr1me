# Axi0mPr1me Implementation Phase Plan

**Governing specification:** Axi0mPr1me v1.0.1. Companion plan only.

| Phase | Status | Boundary |
|---:|---|---|
| 1 — application skeleton | PASS in earlier scaffold environment | Prior report: 13 tests passed and wheel installation succeeded; Windows rerun required |
| 2 — record/ledger | PARTIAL / TEST_ONLY | This delivery implements record drafts, canonical serialization, SQLite ledger, B-03/B-04 schema validators and tests |
| 3 — Controlled Artefacts/integrity | NOT_STARTED | Candidate framing documented; no production key, checkpoint or signed matrix |
| 4 — engine contracts/bindings | NOT_STARTED | No live 39-adapter runtime claim |
| 5 — ARC ORC | NOT_STARTED | No 41-position runtime |
| 6 — seven-gate promotion | NOT_STARTED | No production signed receipts/reviewer authentication |
| 7 — ORCS/UI/API | NOT_STARTED | No product interface claim |
| 8 — security/deployment/migration | NOT_STARTED | Platform and migration scope not qualified |
| 9 — independent qualification | NOT_STARTED | No release candidate or independent report |

## Phase 2

The TEST_ONLY slice demonstrates:
- staging draft without SEQUENCE;
- strict ten-field committed records;
- duplicate-key-safe decoding;
- canonical UTF-8/NFC serialization;
- Decimal support and rejection of binary float;
- separate hashes for record content and external metadata;
- an identity hash binding ledger ID, committed sequence, content digest and metadata digest;
- atomic sequence assignment using SQLite BEGIN IMMEDIATE;
- append-only update/delete triggers;
- CAUSE reference checks;
- read-back hash verification;
- a test proving a changed measurement timestamp changes record identity;
- TEST_ONLY keys rejected for PRODUCTION.

## Run on PowerShell 7.x / Python 3.11+

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force
.\scripts\RUN_PHASE2_TESTONLY.ps1
```

Manual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -W error::ResourceWarning -m pytest
python -m axiompr1me self-check
python -m axiompr1me demo
```

The demo uses a temporary TEST_ONLY database and deletes it at exit. Windows-specific locking, crash/power-loss and durability qualification remain NOT_TESTED until the user runs the suite on Windows.


## Current authority and static source review addendum — 2026-12-25

The operative governing specification is Item 005, MSSV2 V2.0.0 (OWNER-RATIFIED).
V1.0.1 references in the original Phase 2 handover remain historical lineage.

Static inspection of phase2-testonly/src/axiompr1me/core.py at main commit
5c80edbda3f2aba17c19a15b666d8fe54ceab33c found that canonical dictionary
serialization iterated over dict.items() pairs as if they were keys. Since
draft validation canonicalises the external metadata dictionary, the checked-in
source was expected to fail normal draft validation before a ledger commit.
The same source used SQLite connection context managers without explicitly
closing the connections. The package console script also referenced a missing
axiompr1me.cli module, and Decimal.normalize() could round long values under
the active Decimal context.

A v0.2.1 correction candidate addresses those source defects, adds deterministic
metadata key ordering and NFC key-collision rejection, and updates regression
test definitions. The tests were NOT_RUN. Phase 2 remains PARTIAL / TEST_ONLY;
no qualification level is increased.

The previous PowerShell runner wrote a virtual environment and evidence inside
the repository and installed an unpinned development dependency. It has been
replaced by a fail-closed guard. Step B remains BLOCKED because Item 002 §14.3
requires the exact owner-approved Item 028, while Item 001 records Item 028 as
RESERVED — NOT CREATED. No Item 028 search, recovery or recreation was done.

The record-hash construction remains a TEST_ONLY candidate. Open decision O-11
remains OPEN; no production algorithm is frozen by this addendum.
