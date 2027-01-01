# Item 002.10 - run the full test suite on Windows PowerShell and write a receipt.
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$env:PYTHONPATH = Join-Path $root "src"
$env:PYTHONDONTWRITEBYTECODE = "1"
Set-Location $root
python --version
python -B -m unittest discover -s tests -p "test_*.py" -v
if ($LASTEXITCODE -ne 0) { Write-Host "TESTS FAILED"; exit $LASTEXITCODE }
python -B tests\run_and_receipt_009_07.py --environment "OWNER_WINDOWS_RUN"
Write-Host "Receipt written to 009_SEMANTIC_TESTER\009.02_TEST_RECEIPT.json"
