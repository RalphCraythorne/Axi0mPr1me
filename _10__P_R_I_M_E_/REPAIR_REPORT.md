# AVeriTeC runner and portable-staging repair report

## Source reviewed

Library file: `RUN_AVERITEC_S0038_ONEFILE_HARDENED.py`  
Library version reviewed: 1.1.0-hardened  
Original Library file retained unchanged.

## Root cause

The test suite used `with sqlite3.connect(...) as conn:` in temporary-directory fixtures. A `sqlite3.Connection` context manager controls transaction commit/rollback; it does not close the connection. On Windows, the still-open handles prevent `TemporaryDirectory` from deleting the SQLite database files, causing `PermissionError: [WinError 32]` during fixture cleanup.

The snapshot helper and the dataset evaluation function already close their SQLite connections explicitly. The identified defect was in the test-fixture connection lifecycle.

## Runner repair

- Added `contextlib.closing`.
- Replaced all 12 SQLite connection context sites in tests with a combined transaction and explicit-close context.
- Kept the existing runner API, evaluation logic, schema, safety checks, and output fields intact.
- Original Library source was not modified.

## Verification performed here

- `python RUN_AVERITEC_S0038_ONEFILE_HARDENED_FIXED.py --self-test`
- Result: **PASS**
- Tests: **22**
- Failures: **0**
- Errors: **0**
- `py_compile`: **PASS**
- Runtime used for these checks: Python 3.13.5 on Linux.

**Not yet verified:** Native Windows execution. The user must run the fixed runner's self-test on Windows before any evaluation starts. The repair addresses the Windows file-handle cause, but a Windows pass must not be claimed before that run.

## Portable script improvements

- Uses the repaired runner as a separate file beside the PowerShell script; does not overwrite the original runner.
- Pins and verifies the repaired runner SHA-256 and the canonical dataset SHA-256.
- Checks all 500 dataset records, required fields, labels, and questions.
- Checks whether evidence snapshot names match the runner's URL/content-hash naming convention at the selected evidence directory root.
- Copies the application and evidence tree, then verifies relative paths, sizes, and SHA-256 hashes.
- Creates the SQLite copy with SQLite's backup API, closes both connections, and checks source/copy integrity.
- Verifies that the source database main-file hash is unchanged across the backup operation.
- Restores the caller's original `PYTHONPATH` rather than deleting it.
- Writes the staging report before generating the checksum manifest; the manifest includes the report and all staged payloads, but excludes itself.
- Offers evaluation only after the runner self-test passes.

## Remaining limitations

- The PowerShell script has not been executed under native PowerShell 7 in this environment.
- The production S0038 database and evidence directory are selected by the user and have not been inspected here.
- Python and third-party runtime dependencies are not bundled.
- The runner reads local snapshots only; it does not fetch evidence from the network or invoke Ollama/Qwen.
- A successful 22-test self-test validates runner plumbing, not semantic accuracy on the AVeriTeC benchmark.
- SQLite read-only access in WAL mode can update transient `-shm` coordination metadata; the portable script verifies the source database main-file hash and records this limitation.
