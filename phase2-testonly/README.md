# Axi0mPr1me Phase 2 TEST_ONLY

A runnable record/SQLite ledger foundation governed by Axi0mPr1me v1.0.1.

**Boundaries:** TEST_ONLY only; PRODUCTION is blocked. No 39-engine dispatcher, production matrix, production keys, external checkpoint or production VERIFIED1 promotion is included. Hash framing is a TEST_ONLY candidate pending owner freeze.

PowerShell 7.x / Python 3.11+:

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force
.\scripts\RUN_PHASE2_TESTONLY.ps1
```

The demo stages and commits a synthetic pump record to a temporary SQLite DB, reads it back and verifies record plus external metadata hashes. The temporary DB is deleted at exit.
