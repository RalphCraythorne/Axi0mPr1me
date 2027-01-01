# AVeriTeC 2023 gold-blind input boundary — TEST_ONLY candidate

**Proposed Item 012 file:** `012.27` (not yet registered in `001.02`; do not copy into the repository as canonical).  
**Proposed canonical path:** `src/axiompr1me/averitec_blind_input.py`  
**Cross-item tests:** proposed Item 009 test file allocation is still pending.  
**Source split:** `MichSchli/AVeriTeC`, commit `7c62d1ec8df3fb560d6efe2b85fa191135636f81`, `data/dev.json`, 500 claims, SHA-256 `499793726b4a5406780928a3d9dedc48d6dd53de778f22437d129cacdb08e300`.

## What this stage does

It verifies the exact pinned dataset SHA-256 and 500-row count, then emits a JSONL input containing exactly `claim_id` and `claim`. The output directory and source dataset must both be outside the Git working tree. Existing output paths are never overwritten. The manifest records the allowed fields, excluded annotation-field names, source identity, and read-back hashes. The output contains no gold verdicts, questions, answers, URLs, justifications, article references, strategies, or claim-type annotations.

The projection is an isolated preparation step. It emits only `claims.blind.jsonl`; it does not itself enforce how a later process is launched. The later inference process must be separately started with only that JSONL file and must not be given the annotated dataset, the manifest's source path, or any file containing gold annotations. This module does not start PRIME or call any model.

## Local synthetic test

From this directory, using Python 3.11+:

```powershell
python -m unittest -v test_averitec_blind_input.py
```

These tests use synthetic fixtures only. They do not prove the real 500-claim projection has been run.

## Intended Windows PowerShell 7 use after registration/review

Extract the package outside the repository. Open `pwsh` at the Axi0mPr1me repository root. Resolve the executable path and run the candidate runner:

```powershell
$ErrorActionPreference = 'Stop'
$Bundle = (Resolve-Path -LiteralPath (Read-Host 'Full path to the extracted candidate package directory')).Path
$PythonExe = (Get-Command python -CommandType Application -ErrorAction Stop).Source
$Dataset = (Resolve-Path -LiteralPath 'Z:\averitec_data\dev.json').Path
$Out = 'Z:\evidence_local\AV23_DEV_BLIND_INPUT_20261231_001'
& (Join-Path $Bundle 'RUN_AVERITEC_BLIND_INPUT.ps1') `
  -DatasetPath $Dataset `
  -OutputDirectory $Out `
  -PythonExe $PythonExe
```

The PowerShell runner resolves the repository root from the current Git working directory, verifies PowerShell 7 and Python 3.11+, blocks dataset/output paths inside the repository, and refuses to overwrite existing output. The dataset and output parent path above are the previously used local locations; verify they still exist before running. The runner itself has not been executed in this authoring environment.

Do not use the same Python process for the subsequent inference step. Do not give the later PRIME inference process access to `dev.json`. No full benchmark is claimed until actual PRIME predictions, a compliant 39-position/41-slot ARC receipt, and the pinned official evaluator output are produced.

## Explicit limitations / current blockers

- The inspected Axi0mPr1me `main` contains no qualified live canonical 39-position dispatcher or ARC ORC runtime.
- Historical `_1_0__P_R_I_M_E__3_9_` code is not accepted as a substitute: its registry contains 68 implementation classes; its orchestrator accepts caller-supplied plans; its ARC closer accepts caller-provided log IDs/verdicts; it does not enforce canonical 39-position execution under Axi0mPr1me 003.01.
- PRIME-generated predictions: NOT_TESTED.
- Full AVeriTeC 2023 dev benchmark: NOT_TESTED.
- Official Question / Q-A / verdict / justification / thresholded AVeriTeC scores: NOT_CALCULATED.
- MODE 1 promotion / VERIFIED1: BLOCKED / NOT_QUALIFIED.
- Production qualification: NOT_QUALIFIED.

This artifact is a locally tested TEST_ONLY candidate. It is not registered, committed, merged, or an approved Item 012 implementation.
