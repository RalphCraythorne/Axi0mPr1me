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
