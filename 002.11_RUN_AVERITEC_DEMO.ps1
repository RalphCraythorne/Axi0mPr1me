# Item 002.11 - run the synthetic claims through PRIME and validate the export.
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$env:PYTHONPATH = Join-Path $root "src"
$env:PYTHONDONTWRITEBYTECODE = "1"
Set-Location $root
$in  = "012_INPUT_REASONING_WORKBENCH\012.10_SAMPLE_CLAIMS_SYNTHETIC.json"
python -B -m prime.averitec_cli_012_03 run --input $in --output "012_INPUT_REASONING_WORKBENCH\012.11_SUBMISSION_OUTPUT.json" --receipts "012_INPUT_REASONING_WORKBENCH\012.12_PRIME_RUN_RECEIPTS.json"
python -B -m prime.averitec_cli_012_03 validate --input "012_INPUT_REASONING_WORKBENCH\012.11_SUBMISSION_OUTPUT.json"
