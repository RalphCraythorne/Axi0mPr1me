# 034 — PRIME STEST Suite (MSSV2)

**File ID:** 034
**Canonical filename:** `034_PRIME_STEST_SUITE_README_MSSV2.md`  
**Version:** 1.0.0  
**Status:** TEST_ONLY — harness and source-derived test corpus; not a production qualification certificate  
**Project:** Axi0mPr1me  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Branch:** `work/prime-stest-suite-v1-20261225`  
**Base commit inspected:** `ba9c222408260618e626bd505e717427e04a34d3`  
**Created:** 2026-12-25, Africa/Johannesburg; exact time NOT_RECORDED  
**Created by:** GPT-6 under explicit owner instruction  
**Parent / source:** Items 001, 002, 005 MSSV2 v2.0.0, 006, 007, 009; uploaded `SEMANTIC TEST CHAT EXPORT.txt`.  
**Local absolute path:** NOT_AVAILABLE until the owner checks out the branch.  
**Git relative path:** `034_PRIME_STEST_SUITE_README_MSSV2.md`  
**Publication status:** Pending final remote read-back at creation.  
**Dependencies:** Python 3.11+, Git, Windows PowerShell 5.1 for the bootstrap; Python standard library only.  
**Related files:** 030–033 and 035–037 in this branch.

## 1. Purpose and scope

PRIME STEST is a **test-only verification and evidence harness** aligned to the owner-ratified Axi0mPr1me MSSV2 v2.0.0 architecture. It validates the test catalogue, statically checks selected architecture invariants, executes a user-supplied adapter, enforces per-call process deadlines, creates hash-sealed test receipts, invokes a separately implemented receipt verifier, and tests bounded local behaviours related to process termination, payload streaming and structured semantic comparison.

It does not implement or replace the Axi0mPr1me runtime. It does not run ARC against the production ledger, does not populate or invent the signed 128 × 24 production activation matrix, does not create production MODE 1 records, and cannot issue VERIFIED1. Item 005's production preflight remains BLOCKED when its required signed controlled artefacts are unavailable.

A test result applies only to the adapter, version, configuration, data and environment actually tested. A harness self-test is not evidence that a live PRIME runtime works.

## 2. Files in this package

| File | Purpose |
|---|---|
| `030_PRIME_STEST_SUITE_BOOTSTRAP.ps1` | PowerShell 5.1 preflight, temporary venv, repeatable test execution and evidence packaging. |
| `031_PRIME_STEST_SUITE_MSSV2.py` | Standard-library catalogue validator, architecture contract checks, SUT runner, bounded L-1/L-2/L-3 tests, process timeout enforcement, reports and receipts. |
| `032_PRIME_STEST_CATALOGUE_MSSV2.json` | Extracted reasoning test catalogue, 14 goal dimensions. |
| `033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py` | Separate, read-only receipt hash/structure verifier; imports no producer code. |
| `034_PRIME_STEST_SUITE_README_MSSV2.md` | This document. |
| `035_PRIME_STEST_UNIT_TESTS_MSSV2.py` | Standard-library unit and contract tests for the harness. |
| `036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py` | Deliberately simple TEST_ONLY fixtures for adapter shape and defect/timeout behaviour. Not a PRIME engine. |
| `037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py` | Explicitly opt-in HTTP adapter template for a real endpoint the owner configures. |

All runtime evidence is written to an explicitly supplied output directory. The PowerShell runner uses a unique directory under the operating-system temporary folder and does not write run evidence into the Git checkout.

## 3. Test-corpus extraction reconciliation

The uploaded source describes 14 goal dimensions and claims 59 test files. The actual listed folder counts and distinct JSON test definitions recoverable from the supplied export total **57 test specifications**, not 59. The discrepancy is retained rather than inventing two missing files.

The extracted catalogue contains:

| Measure | Recovered total |
|---|---:|
| Distinct JSON test specifications | 57 |
| Goal dimensions | 14 / 14 |
| Input cases | 163 |
| Individual checks | 390 |
| Legacy substring `semantic_match` checks | 6 — explicitly NOT_PROVED as semantic equivalence |

The catalogue validator requires at least four checks and two inputs per test, at least three determinism runs, at least 100 declared stress iterations, bounded worker/time parameters, a performance object and an explicit regression declaration. Source test S05 declared 50 stress iterations; the catalogue sets it to 100 to meet the corpus-wide minimum and records the original value and controlled adjustment in `extraction_reconciliation.controlled_adjustments`. This is an explicit test-data adjustment, not an assertion that the original source contained 100 iterations. The P03 stress spec requests 32 workers, but the runner safety ceiling is 16; when stress is enabled, the actual count is reported as PARTIAL and the effective worker count is recorded. Increase the cap only after reviewing the target capacity. The `regression.stable` source value is a test-spec declaration, not an observed baseline. Therefore the suite reports `regression_baseline = NOT_PROVED` unless a separately approved, source-bound baseline and comparison procedure are introduced.

Certain source inputs are placeholder expressions. Only the explicitly recognised forms `[REPEATED PARAGRAPH x N] ...` and `[A repeated N times]` are materialised by the harness. The generated payload's byte count and hash are captured. Other bracketed strings, such as `[MISSING]`, `[REDACTED]` and injection text, remain literal test content.

## 4. Alignment with MSSV2

The harness statically encodes the following Item 005 v2.0.0 contracts:

- Ten fields, in exact order: `SEQUENCE`, `LOCATION`, `MODE`, `SOURCE`, `RELATION`, `TARGET`, `QUANTITY`, `RESULT`, `OBSERVATION`, `CAUSE`.
- `MODE` is an integer 0 or 1; boolean values are rejected as a mode.
- 39 immutable firing positions and canonical engine identities.
- 6 SPINES, 29 SKILLS and 4 ORCS; ARC ORC is the controller, not a fortieth engine.
- 128 domains grouped into 15 families.
- Seven promotion gates as specified by Item 005.
- A valid sealed ARC layout has 41 top-level lifecycle positions: OPEN + 39 fixed steps + CLOSE-AND-VERIFY.
- The 128 × 24 production activation decisions are NOT_AVAILABLE in this package; the matrix shape is checked (3,072 cells), but no production decisions are fabricated. Production dispatch remains BLOCKED.

The checks in 031 prove static agreement with these encoded specification values. They do not prove live dispatch, event persistence, a signed artefact registry or a qualified production system.

## 5. Installation and first execution (Windows)

1. Clone or fetch `RalphCraythorne/Axi0mPr1me`.
2. Check out `work/prime-stest-suite-v1-20261225`.
3. Ensure the working tree is clean and the local branch head equals the remote branch head.
4. Open Windows PowerShell 5.1 in the repository root.
5. Run:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\030_PRIME_STEST_SUITE_BOOTSTRAP.ps1
```

Default mode is `SelfTest`. The script checks the repository identity, branch, Items 001 and 002, required tree entries, Python version and source hashes before it creates an isolated venv. It does not install third-party packages.

It then:

1. Compiles every supplied Python source using Python's `compile()` without writing `.pyc` files into the checkout.
2. Runs strict catalogue and static architecture validation.
3. Runs the unit/contract tests.
4. Executes the harness self-test twice in separate clean output directories.
5. Compares stable verdict projections.
6. independently verifies both receipt files with 033.
7. Verifies that the Git HEAD, source hashes and clean worktree are unchanged.
8. Writes a JSON manifest and a ZIP evidence package under `%TEMP%`.

Expected output includes an evidence directory and a sibling `.zip` archive. Preserve both. The script exit code describes whether the harness execution completed. See the manifest for every command and exit code.

## 6. Run the suite against a real PRIME adapter

The actual runtime/adapter must be available and explicitly wired by the owner. This repository snapshot does not contain a proven live 39-engine adapter. Do not use fixture adapters as production results.

Create or identify an importable adapter exposing a callable with this interface:

```python
run(text: str, *, session_id: str, turn_seq: int, reset_scope: bool, **kwargs) -> dict
```

The adapter must return a JSON-serialisable dictionary. For the current adapter contract, it must supply non-empty trace and engine version values. It must report processed payload hash/byte count only when the runtime can substantiate those values; do not manufacture metadata.

Run from the repository root:

```powershell
.\030_PRIME_STEST_SUITE_BOOTSTRAP.ps1 `
  -Mode Target `
  -Adapter "my_prime_adapter:run" `
  -AdapterPath "C:\Path\To\Your\PrimeAdapter" `
  -RunStress `
  -MaxStressIterations 100 `
  -CallTimeoutSeconds 30
```

`MaxStressIterations` caps the declared stress count per test. If the cap is below a test's requested iterations, the stress result is explicitly PARTIAL. Increase it only when the target can safely tolerate the load.

Alternatively, configure the supplied HTTP template using environment variables and select it explicitly:

```powershell
$env:PRIME_STEST_ENDPOINT = 'https://your-approved-prime-test-endpoint/analyze'
$env:PRIME_STEST_HTTP_TIMEOUT_S = '20'
# Optional; never put the token in source code or a command history:
$env:PRIME_STEST_TOKEN = '<set through your approved secret handling>'

.\030_PRIME_STEST_SUITE_BOOTSTRAP.ps1 `
  -Mode Target `
  -Adapter "037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2:run" `
  -AdapterPath (Get-Location).Path
```

The endpoint path, authentication and response shape must be adapted to the actual runtime contract. No endpoint is assumed. Use TEST_ONLY credentials/data and an isolated test environment.

### Direct Python commands

```powershell
python -B .\031_PRIME_STEST_SUITE_MSSV2.py validate --strict
python -B .\035_PRIME_STEST_UNIT_TESTS_MSSV2.py
python -B .\031_PRIME_STEST_SUITE_MSSV2.py self-test --out-root .\TEMP_SELF_TEST_1
python -B .\031_PRIME_STEST_SUITE_MSSV2.py self-test --out-root .\TEMP_SELF_TEST_2
python -B .\031_PRIME_STEST_SUITE_MSSV2.py compare --run1 .\TEMP_SELF_TEST_1 --run2 .\TEMP_SELF_TEST_2

# Only after wiring a real TEST_ONLY adapter:
python -B .\031_PRIME_STEST_SUITE_MSSV2.py run `
  --adapter my_prime_adapter:run `
  --out-root .\TEMP_SUT_RUN `
  --stress `
  --max-stress-iters 100 `
  --call-timeout-s 30
```

Choose output directories that do not already exist. The harness refuses to overwrite existing evidence directories/files.

## 7. Evidence artifacts to return

The evidence ZIP and directory should contain, as applicable:

- `manifest.pre.json` and `manifest.json` from the PowerShell runner.
- Each stage's stdout and stderr files and actual exit code.
- `validation.json` with catalogue and static architecture results.
- Unit-test output.
- Two `self_test_results.json` reports.
- Two `architecture_contract.json` reports.
- Two `receipts.jsonl` files.
- Stable reproducibility comparison output.
- Independent receipt verifier output.
- If a real adapter was run: SUT `run_manifest.json`, `report.json`, `receipts.jsonl`, adapter worker cleanup/timeout details, stress results and optional `raw_outputs.jsonl`.

Raw output may contain private or sensitive information. `-IncludeRaw` is opt-in. Review and redact only under an approved process; preserve original evidence separately if redaction is required.

## 8. Status and exit-code interpretation

- `PASS`: the named bounded test actually executed and met its acceptance criteria.
- `FAIL`: an executed test violated its acceptance criteria.
- `NOT_TESTED`: no execution took place.
- `NOT_PROVED`: the available evidence is insufficient for the claim.
- `BLOCKED`: required source, environment, adapter or authority was unavailable.
- `PARTIAL`: part of the defined requirement was met, but required work remains absent or incomplete.
- `TIMEOUT`: the explicit deadline expired.

`031 validate` exit 0 means only the test catalogue schema and static specification contract passed. `031 self-test` exit 0 means the enumerated harness controls passed in this environment. `031 run` returns 0 for PASS, 1 for FAIL and 2 for PARTIAL/NOT_PROVED/BLOCKED execution results.

The PowerShell bootstrap distinguishes a harness execution failure from the SUT verdict. When a SUT run completes and returns 1 or 2, it preserves the target report and labels the target result FAIL or PARTIAL; a successful evidence collection process is not recast as a successful SUT result.

A target run will ordinarily remain PARTIAL until an approved source-bound regression baseline is supplied and the required stress work is executed. Do not downgrade this to PASS by changing status logic.

## 9. Explicit unresolved limitations / non-claims

| ID | Limitation | Bounded test supplied | Still not proved |
|---|---|---|---|
| N-01 | Arbitrary external AI reliability | Provider/adapter contract, error/timeout fixture support | Reliability of arbitrary providers or models |
| N-02 | Defect-class exhaustiveness | Expanded 14-dimension reasoning corpus and harness negative controls | Exhaustiveness of all defect classes |
| N-03 / L-1 | Actual termination | A locally spawned child process is terminated and joined; SUT calls use per-test isolated process workers with hard deadlines | Arbitrary Python thread termination; arbitrary OS/provider process termination; all platform behaviours |
| N-04 / L-2 | Streaming above 1 MB | Incremental TCP loopback send/receive, receiver-side byte count and SHA-256 | Remote network, external provider streaming, all payload sizes, universal bounded memory |
| N-05 / L-3 | Semantic equivalence | Finite structured proposition comparison with explicit alias registry, positive/negative/unknown cases | Universal natural-language equivalence, every context/language/pragmatic/cause/quantifier interpretation |
| N-06 | Regression baseline | Explicit NOT_PROVED baseline status | Regression-free claim without approved source-bound baseline |
| N-07 | Authenticity | Independent hash and structure verification | Authorship, reviewer identity, authority, truth or non-repudiation without trusted signatures/anchors |
| N-08 | Live PRIME execution | Static MSSV2 contract checks and user-adapter interface | Live 39-engine dispatch, persistence, production matrix and qualified ARC run |

The L-1 test proves termination only for the child process created in the current operating-system/Python environment. It does not establish forced termination of arbitrary threads. The worker timeout mechanism uses process isolation because Python cannot safely force-kill arbitrary threads.

The L-2 test uses a real local TCP socket and an incremental receiver. The expected size is above 1 MB; the receiver independently hashes received chunks and compares count/hash to the sender. It does not prove a remote provider's transport or model consumed the bytes.

The L-3 comparator uses a finite structured proposition schema and explicit alias table. Legacy `semantic_match` checks from the source corpus are therefore labelled NOT_PROVED and cannot become PASS merely by substring matching.

## 10. Security and handling

- Use only a dedicated TEST_ONLY target and test credentials.
- Keep bearer tokens outside source files and Git.
- Do not point the harness at a production endpoint without explicit approval.
- Do not execute untrusted adapters without operating-system isolation appropriate to their threat model.
- A Python virtual environment isolates dependencies, not filesystem/network/OS authority.
- The current receipt verifier proves only canonical digest/structure integrity. It does not authenticate the producer or signer.
- Keep output evidence access-controlled and retain raw source outputs where policy requires.

## 11. Change and qualification boundary

This package is a test harness and evidence collector. It does not revise Item 005, ratify MSSV2.1.0, establish 39-engine implementation bindings, populate controlled production registries, or grant production release authority. Item 005 v2.0.0 remains the operative owner-ratified specification. Item 002 remains the operating authority for every script and repository action.

A successful Git commit proves only that the repository stores the package. A successful syntax check proves only source parse/compile. A passing harness self-test proves only the bounded controls actually exercised. The owner must run the suite against the intended SUT adapter and provide the resulting unmodified evidence for review.

**End of Item 034.**