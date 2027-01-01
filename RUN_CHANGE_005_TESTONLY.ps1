# TEST_ONLY runner for PRIME CHANGE ID 005 / position 19.
# Uses built-in unittest. Does not install packages or modify the source package.
[CmdletBinding()]
param(
    [string]$EvidenceRoot = 'Z:\evidence_local'
)

$ErrorActionPreference = 'Stop'
$SourceRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Required = @(
    '007.28_POS19_CHANGE_CHG.py',
    'test_change_005_testonly.py'
)

foreach ($Name in $Required) {
    $Path = Join-Path $SourceRoot $Name
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "BLOCKED: Required package file missing: $Path"
    }
}

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw 'BLOCKED: Python launcher py.exe is unavailable.'
}

& py -3.11 --version
if ($LASTEXITCODE -ne 0) {
    throw 'BLOCKED: Python 3.11 is unavailable.'
}

if (-not (Test-Path -LiteralPath $EvidenceRoot -PathType Container)) {
    New-Item -ItemType Directory -Path $EvidenceRoot -Force | Out-Null
}

$RunId = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
$RunRoot = Join-Path $EvidenceRoot "PRIME_CHANGE_005_$RunId"
$WorkRoot = Join-Path $RunRoot 'work'
$LogRoot = Join-Path $RunRoot 'logs'

if (Test-Path -LiteralPath $RunRoot) {
    throw "BLOCKED: Evidence directory already exists: $RunRoot"
}

New-Item -ItemType Directory -Path $WorkRoot -Force | Out-Null
New-Item -ItemType Directory -Path $LogRoot -Force | Out-Null

$HashRows = @()
foreach ($Name in $Required) {
    $Source = Join-Path $SourceRoot $Name
    $Copy = Join-Path $WorkRoot $Name
    Copy-Item -LiteralPath $Source -Destination $Copy

    $SourceHash = (Get-FileHash -LiteralPath $Source -Algorithm SHA256).Hash.ToLowerInvariant()
    $CopyHash = (Get-FileHash -LiteralPath $Copy -Algorithm SHA256).Hash.ToLowerInvariant()

    $HashRows += [pscustomobject]@{
        File = $Name
        SourceSHA256 = $SourceHash
        StagedSHA256 = $CopyHash
        Match = ($SourceHash -eq $CopyHash)
    }
}

$HashRows | Export-Csv -LiteralPath (Join-Path $RunRoot 'SOURCE_COPY_SHA256.csv') -NoTypeInformation -Encoding utf8
if (@($HashRows | Where-Object { -not $_.Match }).Count -gt 0) {
    throw "BLOCKED: Source/staged hash mismatch. See $RunRoot\SOURCE_COPY_SHA256.csv"
}
Write-Host 'SOURCE_COPY_SHA256=PASS'

$PythonInfo = & py -3.11 -c 'import sys; print(sys.executable); print(sys.version)'
$PowerShellInfo = $PSVersionTable.PSVersion.ToString()
@(
    "RUN_ID=$RunId"
    "DATE=$(Get-Date -Format o)"
    "POWERSHELL=$PowerShellInfo"
    "SOURCE=$SourceRoot"
    "WORK=$WorkRoot"
    "PYTHON=$PythonInfo"
    'FRAMEWORK=unittest (Python standard library)'
) | Set-Content -LiteralPath (Join-Path $RunRoot 'ENVIRONMENT.txt') -Encoding utf8

Push-Location $WorkRoot
try {
    $CompileOutput = & py -3.11 -B -m py_compile @Required 2>&1
    $CompileExit = $LASTEXITCODE
    $CompileOutput | Set-Content -LiteralPath (Join-Path $LogRoot 'PYTHON_SYNTAX.txt') -Encoding utf8

    if ($CompileExit -ne 0) {
        throw "PYTHON_SYNTAX_FAILED: exit=$CompileExit"
    }
    Write-Host 'PYTHON_SYNTAX=PASS'

    $TestOutput = & py -3.11 -B -m unittest -v test_change_005_testonly 2>&1
    $TestExit = $LASTEXITCODE
    $TestText = $TestOutput | Out-String
    $TestOutput | Set-Content -LiteralPath (Join-Path $LogRoot 'UNITTEST_OUTPUT.txt') -Encoding utf8

    $RunMatch = [regex]::Match($TestText, 'Ran\s+(\d+)\s+tests?')
    $Count = if ($RunMatch.Success) { [int]$RunMatch.Groups[1].Value } else { 0 }
    $HasOk = $TestText -match '(?m)^OK\s*$'
    $TestStatus = if ($TestExit -eq 0 -and $Count -gt 0 -and $HasOk) { 'PASS' } else { 'FAIL' }

    Write-Host "UNITTEST_STATUS=$TestStatus"
    Write-Host "TEST_CASES=$Count"
    Write-Host "UNITTEST_EXIT=$TestExit"
}
finally {
    Pop-Location
}

$Summary = [pscustomobject]@{
    run_id = $RunId
    timestamp = Get-Date -Format o
    source = $SourceRoot
    work = $WorkRoot
    python = ($PythonInfo -join "`n")
    powershell = $PowerShellInfo
    source_copy_sha256 = 'PASS'
    syntax = if ($CompileExit -eq 0) { 'PASS' } else { 'FAIL' }
    unittest = $TestStatus
    test_cases = $Count
    unittest_exit = $TestExit
    production_qualification = 'NOT_QUALIFIED'
}

$Summary | ConvertTo-Json -Depth 5 |
    Set-Content -LiteralPath (Join-Path $RunRoot 'RUN_EVIDENCE.json') -Encoding utf8

Write-Host "RUN_OUTPUT=$RunRoot"
if ($TestStatus -ne 'PASS') {
    Write-Host 'OVERALL_STATUS=FAIL'
    throw 'CHANGE TESTS FAILED. Preserve the evidence directory.'
}
Write-Host 'OVERALL_STATUS=PASS_TEST_ONLY'
