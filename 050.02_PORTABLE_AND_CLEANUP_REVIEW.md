# AVeriTeC portable staging and PRIME root cleanup — engineering review

## 1. VERDICT

**Safe to test on Windows with the gates described below; not yet runtime-validated as PowerShell.** The immediate target was the prior executable artifact `RUN_AVERITEC_PORTABLE.ps1`. It has been corrected and reviewed as a staged-copy workflow. A separate `CLEAN_PRIME.ps1` incorporates the user's root cleanup proposal with a genuinely non-mutating dry run and a hash-backed rollback journal.

No source project directory is moved by either portable staging script. The cleanup script moves only selected files immediately under `C:\Users\Administrator\Desktop\PRIME`; it does not recurse into the four `ab0ut*` project folders.

## 2. ROOT CAUSE

### Portable staging script

The earlier version did not explicitly preserve every source-relative path during directory copying; its import check did not prove that imported modules came from the staged application; the printed output paths did not clearly distinguish the writable evaluation database from the runner's JSON report directory; and it did not verify full file/directory inventories for both application and evidence copies.

### User-supplied cleanup script

The supplied cleanup script creates the archive category directories before it checks whether `-Execute` was supplied. Therefore its advertised dry run still mutates the root. It also had no persistent move manifest, no post-move hash verification, and no rollback procedure. Its timestamp collision handling was not a durable transaction record.

## 3. CHANGE PLAN

### Portable staging

- Copy each file and directory to an explicit relative destination, preserving hidden entries and empty directories.
- Reject reparse points in the application and evidence roots rather than copying through links.
- Verify path, entry type, file size and SHA-256 for the copied application and evidence trees.
- Use the exact runner path reported in the Windows transcript and capture its SHA-256 at runtime; verify the staged copy against it.
- Keep the dataset SHA-256 pinned to `499793726B4A5406780928A3D9DEDC48D6DD53DE778F22437D129CACDB08E300` and validate all 500 records.
- Compare dataset evidence URLs/content-hash-derived filenames against the runner's flat-root snapshot candidate convention. Clearly label this as filename coverage, not semantic validation.
- Inspect SQLite integrity and schema read-only; require explicit operator confirmation because no authoritative S0038 schema signature is available in the runner.
- Back up SQLite through the online backup API, close both handles in `finally`, and verify database/WAL/journal content hashes before and after. Transient `-shm` metadata is excluded and disclosed.
- Prove the staged engine and policy imports resolve from the staged application directory.
- Require the runner's exact 22-test PASS sentinel before offering evaluation.
- Restore the caller's previous `PYTHONPATH` even on error.
- Report the staged input DB, writable evaluation DB, and JSON report directory as distinct paths.

### Root cleanup

- Keep the active runner, portable script, four project folders and `_ARCHIVE` protected.
- Default to a true dry run: no directories, manifest, or moves are created.
- On `-Execute`, create a unique archive folder and persist a transaction manifest before moves.
- Record source path, archive path, size, SHA-256 and move state; verify each moved file.
- Provide `-Rollback -ArchivePath ...`; rollback refuses to overwrite a recreated original path or restore content whose hash has changed.
- Never delete files.

## 4. PATCH

- `RUN_AVERITEC_PORTABLE.ps1`: complete revised replacement for the portable script.
- `CLEAN_PRIME.ps1`: revised reversible cleanup utility.
- `RUN_AVERITEC_PORTABLE.diff`: changes from the previously prepared V2 portable script.

The cleanup plan retains these root items:

- `RUN_AVERITEC_S0038_ONEFILE_HARDENED.py`
- `RUN_AVERITEC_PORTABLE.ps1`
- `ab0ut_pro_reflection_build`
- `ab0ut_pro_reflection_trial`
- `ab0ut_prod_patched`
- `ab0ut`

`RUN_AVERITEC_S0038_ONEFILE_HARDENED_FIXED.py` is treated as a one-off duplicate and is archived; the active runner path above is not moved.

## 5. TESTS

Executed in this review environment:

- Runner's built-in 22-test suite.
- Dataset validator against a synthetic 500-record dataset and a matching URL-hash snapshot filename.
- Embedded SQLite online-backup code against a disposable SQLite database; source database hash unchanged and copy integrity check `ok`.
- Static contract checks for both PowerShell files: runner path/hash, full tree checks, staged import provenance, self-test gate, environment restoration, no-move dry run, protected roots, transaction manifest, hash verification and rollback protection.
- Here-string boundary checks for the portable PowerShell script.

## 6. TEST RESULTS

- Python runner self-test: **PASS — 22 tests, 0 failures, 0 errors** in this environment.
- User's Windows runner self-test: **PASS — 22 tests, 0 failures, 0 errors**, as reported in the conversation.
- Synthetic dataset validator: **PASS — 500 fixture records**; one of one usable evidence answers had a matching snapshot filename.
- Synthetic SQLite backup: **PASS — source hash unchanged; backup `integrity_check=ok`**.
- Static PowerShell contract checks: **PASS — 15 checks**.
- PowerShell 7 parser/runtime: **NOT RUN**; `pwsh` is not installed in this review environment.
- Windows copy-helper fixture: **NOT RUN**; it is embedded in the portable script and executes when run on Windows.
- Actual application/database/evidence staging: **NOT RUN**.
- AVeriTeC benchmark evaluation: **NOT RUN**.

The user's Windows test result verifies the runner self-test only. It does not imply that the portable PowerShell script or the benchmark has passed.

## 7. RISKS

- The paths assume the app and runner remain under `C:\Users\Administrator\Desktop\PRIME` and the canonical dataset remains at the fixed Z: path.
- The portable script requires the Z: volume and Python 3.10+.
- Database identity is operator-confirmed, not independently proven by a known S0038 schema signature.
- Snapshot filename matches do not establish snapshot content integrity, quote presence, source independence, or claim support. The local backend and evaluation runner determine actual unresolved/insufficient results.
- The semantic backend and policy must exist in the staged application; import-path checks prove provenance/location, not broad semantic competence.
- The portable workspace does not bundle Python or third-party dependencies.
- The cleanup script's path is intentionally pinned to the stated PRIME root. Review the dry-run plan before using `-Execute`.
- Keep `CLEAN_PRIME.ps1` and the archive manifest until rollback is no longer required.

## 8. ROLLBACK

### Portable workspace

The portable script creates a unique `Z:\AVeriTeC_PORTABLE_<timestamp>_<nonce>` directory and does not modify the selected source app, runner, dataset, evidence, or source SQLite DB. If a staged workspace is not needed, first confirm it contains no evaluation results you need, then remove only its exact printed path. Do not use a wildcard.

### Root cleanup

Use the exact archive path printed by the cleanup script:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File .\CLEAN_PRIME.ps1 -Rollback -ArchivePath 'C:\Users\Administrator\Desktop\PRIME\_ARCHIVE\2026-12-15_cleanup'
```

Rollback checks each archived SHA-256 and refuses to overwrite any original file recreated since cleanup.

## 9. NEXT BLOCKER

Run the cleanup script in dry-run mode under PowerShell 7 and review the exact move list. If correct, execute it, confirm the active runner still returns 22/22, then run the portable staging script. The next substantive evaluation blocker will be the real local snapshot coverage and positive identification of the selected S0038 source database.
