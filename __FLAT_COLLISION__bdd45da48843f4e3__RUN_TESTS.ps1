$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = (Get-Command py -ErrorAction Stop).Source
& $python -3.11 --version
if ($LASTEXITCODE -ne 0) { throw 'Python 3.11 unavailable.' }
$src = Join-Path $root '007.027.001_CALCULATE_CAL.py'
$test = Join-Path $root 'TEST_027_CALCULATE_CAL.py'
& $python -3.11 -m py_compile $src $test
if ($LASTEXITCODE -ne 0) { throw 'Syntax check failed.' }
& $python -3.11 $test
if ($LASTEXITCODE -ne 0) { throw 'TEST_ONLY suite failed.' }
Write-Output 'RUNNER_STATUS=PASS'
Write-Output 'PROFILE=TEST_ONLY'
