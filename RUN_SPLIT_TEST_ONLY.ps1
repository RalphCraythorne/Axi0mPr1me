# FILE ID: NOT_ALLOCATED — standalone package helper, not a canonical repository file
# PURPOSE: Run the isolated proposed SPLIT 004 test-only suite without modifying source files.
# STATUS: TEST_ONLY helper; PowerShell execution on Windows NOT_TESTED in this build environment.
[CmdletBinding()]
param(
    [string]$PythonLauncher = 'py',
    [string]$PythonVersion = '3.13'
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$required = @(
    '007.10_POS01_RECEIVE_RCV.py',
    '007.11_POS02_REGISTER_REG.py',
    '007.12_POS03_CONVERT_CNV.py',
    '007.13_POS04_SPLIT_SPL.py',
    '009.86_POS04_SPLIT_SPL_TEST.py'
)
foreach ($name in $required) {
    $path = Join-Path $root $name
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        throw "REQUIRED_FILE_MISSING: $path"
    }
}
Push-Location -LiteralPath $root
try {
    & $PythonLauncher "-$PythonVersion" --version
    if ($LASTEXITCODE -ne 0) { throw "PYTHON_VERSION_NOT_AVAILABLE: $PythonVersion" }
    & $PythonLauncher "-$PythonVersion" -m py_compile @($required | Where-Object { $_.EndsWith('.py') })
    if ($LASTEXITCODE -ne 0) { throw 'PY_COMPILE_FAILED' }
    & $PythonLauncher "-$PythonVersion" '.\009.86_POS04_SPLIT_SPL_TEST.py'
    if ($LASTEXITCODE -ne 0) { throw "SPLIT_TEST_FAILED: exit=$LASTEXITCODE" }
    Write-Output 'SPLIT_TEST_ONLY_RESULT=PASS'
    Write-Output 'PRODUCTION_QUALIFICATION=NOT_QUALIFIED'
}
finally {
    Pop-Location
}
