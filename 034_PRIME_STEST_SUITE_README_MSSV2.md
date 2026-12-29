# 034 — PRIME STEST Suite (MSSV2)

**File ID:** 034
**Canonical filename:** `034_PRIME_STEST_SUITE_README_MSSV2.md`  
**Version:** 1.4.0  
**Status:** TEST_ONLY — harness and source-derived test corpus; not a production qualification certificate  
**Project:** Axi0mPr1me  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Branch:** `main`  
**Base commit inspected:** `ba9c222408260618e626bd505e717427e04a34d3`  
**Created:** 2026-12-25, Africa/Johannesburg; exact time NOT_RECORDED  
**Created by:** GPT-6 under explicit owner instruction  
**Parent / source:** Items 001, 002, 005 MSSV2 v2.0.0, 006, 007, 009; uploaded `SEMANTIC TEST CHAT EXPORT.txt`.  
**Local absolute path:** NOT_AVAILABLE until the owner checks out the branch.  
**Git relative path:** `034_PRIME_STEST_SUITE_README_MSSV2.md`  
**Publication status:** MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b. See Item 001 §14 and Item 006 §§2.27–2.28.  
**Dependencies:** Python 3.11+ and the Python standard library. Git is required for source-commit reporting and the optional Windows bootstrap. Windows PowerShell 5.1 is required only for Item 030.  
**Related files:** 030–033 and 035–037 in this branch.

**Menu boundary:** Item 051 is the single PRIME-wide menu architecture and routing authority. This README documents only the specialised MSSV2 / PRIME STEST assessment operator interface in Item 031; Item 031 is not the PRIME-wide router.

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

## 5. Cross-platform installation and first launch

This launch menu is specific to the MSSV2 / PRIME STEST harness. It does not implement the PRIME-wide menu or project-menu routing defined by Item 051.

The Python harness in Item 031 is the primary entry point. It uses the Python standard library and is intended to run on Windows, macOS and Android / Termux. Ubuntu: NOT_SUPPORTED by owner decision, not tested. Linux host detection is a display capability only and is not a Linux test claim. No PowerShell installation is required to run Item 031. Item 030 is an optional Windows PowerShell 5.1 bootstrap and evidence wrapper; it is not the cross-platform program.

### 5.1 Get the repository source

The repository is private. Sign in with your authorised GitHub account. Clone the exact STEST branch; do not download individual files because Item 031 expects its catalogue, verifier and tests beside it.

**Windows PowerShell / Command Prompt**
```powershell
git clone --single-branch --branch main https://github.com/RalphCraythorne/Axi0mPr1me.git
Set-Location .\Axi0mPr1me
py -3.11 --version
```

**macOS / Android Termux**
```bash
git clone --single-branch --branch main https://github.com/RalphCraythorne/Axi0mPr1me.git
cd Axi0mPr1me
python3 --version
```

On Termux, install Git/Python only if absent: `pkg update && pkg install git python -y`. Python 3.11+ is required; Termux normally launches it with `python`. Do not rename/move numbered files or use a partial source copy.

### 5.2 Start the generic menu

From the repository root, use the command appropriate to the installed Python launcher.

**Windows PowerShell / Command Prompt**

~~~powershell
py -3.11 .\031_PRIME_STEST_SUITE_MSSV2.py
~~~

or:

~~~powershell
python .\031_PRIME_STEST_SUITE_MSSV2.py
~~~

**macOS**

~~~bash
python3 ./031_PRIME_STEST_SUITE_MSSV2.py
~~~

**Ubuntu**

Ubuntu: NOT_SUPPORTED by owner decision, not tested.

**Android / Termux**

~~~bash
python ./031_PRIME_STEST_SUITE_MSSV2.py
~~~

At launch, the program prints the detected operating system and asks whether it is correct. Answer Y to confirm. Answer N to choose a display profile from Windows, macOS, Linux, Android, Android / Termux, or Other / unknown.

A manually selected profile changes only the menu's display label. It does not emulate another operating system, alter Python behaviour or count as a compatibility test. The run manifest records the actual detected platform and Python version separately.

The menu can also be opened explicitly:

~~~bash
python 031_PRIME_STEST_SUITE_MSSV2.py menu
~~~

The generic menu exposes the existing tester functions:

| Menu option | What it does | Expected side effects |
|---|---|---|
| 1 | Validate all 57 catalogue definitions and the static MSSV2 architecture contract | Read-only; prints validation report |
| 2 | Run the standard-library unit and contract test file | Creates temporary test files only |
| 3 | Run the bounded harness self-test and create run evidence | Creates a unique output directory under the OS temporary directory |
| 4 | Run the 57-case catalogue against a selected SUT adapter | Calls the selected adapter; may use a network/service; requires the operator to type RUN after the warning |
| 5 | Verify an existing receipts.jsonl file with the separate verifier | Reads the chosen receipt file; prints verification result |
| 6 | Compare two prior harness self-test runs | Reads both run directories; prints comparison |
| 7 | Package an evidence directory into a ZIP | Creates the chosen ZIP path; refuses to overwrite an existing file |
| 8 | Run the bounded L-1 local child-process termination check | Starts and terminates a disposable child process |
| 9 | Run the bounded L-2 local TCP streaming check | Opens a loopback TCP socket and transfers a synthetic payload |
| 10 | Run the bounded L-3 structured semantic contract check | Runs finite synthetic proposition cases only |
| 0 | Exit | No further operation |

The menu does not automatically install dependencies, contact a PRIME endpoint, run a live adapter or write to the production ledger. Adapter execution is a separate, explicitly authorised operation.

### 5.3 Direct command-line operation

The menu is optional. The existing command line remains available for automation and scripted runs.

~~~bash
python -B 031_PRIME_STEST_SUITE_MSSV2.py validate --strict
python -B 035_PRIME_STEST_UNIT_TESTS_MSSV2.py
python -B 031_PRIME_STEST_SUITE_MSSV2.py self-test --out-root /path/to/new/self-test-output
~~~

On Windows, use py -3.11 or the verified python.exe path instead of python. On macOS, use the verified python3 executable. Ubuntu: NOT_SUPPORTED by owner decision, not tested. On Termux, use the verified python executable. Choose output directories that do not already exist; the harness refuses to overwrite prior run evidence.

For the optional Windows preflight, isolated virtual environment and ZIP evidence wrapper only:

~~~powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\030_PRIME_STEST_SUITE_BOOTSTRAP.ps1
~~~

## 6. Run the suite against a real PRIME adapter

The actual runtime/adapter must be available and explicitly wired by the owner. This repository snapshot does not contain a proven live 39-engine adapter. Do not use fixture adapters as production results.

Create or identify an importable adapter exposing this interface:

~~~python
run(text: str, *, session_id: str, turn_seq: int, reset_scope: bool, **kwargs) -> dict
~~~

The adapter must return a JSON-serialisable dictionary and provide non-empty trace and engine-version values where the runtime can substantiate them. It must report processed-payload hashes and byte counts only when the runtime can substantiate those values. Do not manufacture metadata.

Direct CLI example after the owner selects and authorises a TEST_ONLY adapter:

~~~bash
python -B 031_PRIME_STEST_SUITE_MSSV2.py run \
  --adapter my_prime_adapter:run \
  --out-root /path/to/new/sut-evidence \
  --call-timeout-s 30
~~~

For a module outside the repository, add its containing directory to PYTHONPATH before launching Python, or use the generic menu's optional adapter-directory prompt. Use only TEST_ONLY endpoints, credentials and data. Do not point the harness at production without explicit owner authority.

The HTTP template is opt-in. Configure it only after verifying the intended test endpoint, authentication and response contract:

~~~bash
export PRIME_STEST_ENDPOINT="https://your-approved-test-endpoint/analyze"
export PRIME_STEST_HTTP_TIMEOUT_S="20"
# Set PRIME_STEST_TOKEN through an approved secret manager or environment mechanism.
python -B 031_PRIME_STEST_SUITE_MSSV2.py run \
  --adapter 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2:run \
  --out-root /path/to/new/http-test-evidence
~~~

On Windows, set the same environment variables using the approved Windows secret-handling method. No endpoint is assumed or contacted by menu launch, platform detection, validation, unit tests or harness self-test.

### 6.1 Stress and raw-output controls

Stress execution is opt-in. Add --stress only after the target owner authorises the expected load. Use --max-stress-iters to bound the run; a lower cap than the source request is reported as PARTIAL. The harness caps worker processes at 16.

Raw inputs and outputs are not saved unless --include-raw is supplied. They may contain private or sensitive data. Review the output handling and storage location before enabling this option.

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

## 9. Durable CI evidence and separate v7.0.1 package

The hosted validation for source commit `633b1daf87806ab842269a25fad0f6074c7a91e1` is recorded in `evidence/prime_stest_ci/51736476632/manifest.json` and the three committed OS job logs. Item 006 §2.22 and Item 009 §13 summarise it.

The six-file ZIP archives are GitHub Actions artifacts with 30-day retention. Their IDs, sizes and SHA-256 values are in the manifest. The raw job logs and manifest are committed in Git; the ZIPs themselves are not.

Items 038–042 are a separate v7.0.1 replacement suite. The earlier Item 042 Termux report does not prove Item 031 has run on Termux. Item 031 Termux execution remains NOT_TESTED.


## 12. Project register, future findings and maintenance

PRIME-STEST is managed as one project package in Item 001. The separate v7.0.1 synthetic-control track (Items 038–042) remains separately identified inside the same project package; it is not evidence that the MSSV2 harness (Item 031) has run on Termux.

Before changing this software, read:
1. Item 001 — master index and permanent branch registry.
2. Item 002 — mandatory code-production and change-control rules.
3. Item 001 §§13–15 — the sole master register for projects, tracks, files, findings, troubleshooting, enhancements, platform routes, branches and evidence. No separate project-register file is maintained.
4. Item 006 — detailed change history and rationale.
5. The actual branch head, tree and current source files; do not rely on this README or an old chat snapshot alone.

Record every reproducible defect, root cause, workaround, enhancement, compatibility issue, dependency risk, test gap and troubleshooting discovery in Item 001 §13, the sole master register. Link it to the affected file/version, reproduction steps, evidence, severity, status, fix commit and regression test. Preserve unresolved and superseded findings; do not silently delete them. At the start of future work, review open findings in Item 001; at closeout, update them and state remaining risks.

**Ordered operator route:** clone the registered project branch; confirm Python 3.11+; run the generic menu with the OS-specific command in §5.2; run the menu's safe preflight and unit tests first; run the bounded harness self-test next; verify the resulting receipts independently; only then consider an adapter run. Adapter execution can contact a service and requires explicit operator authorisation. Do not treat the v7.0.1 Termux report as a Termux result for Item 031.
