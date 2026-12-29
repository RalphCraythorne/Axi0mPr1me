# SPECIFICATION AUTHORITY: Item 003.01 §§18–20 and controlled Item002 operating authority.
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0065,REQ-0068,REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: Item002 stage execution and repository control, not PRIME runtime logic.
# IMPLEMENTATION_SCOPE: GOVERNANCE_ONLY
# File identity: 002.16_STAGE_03_PLATFORM.ps1
# Owner: Item 002 — item/002-project-instructions
# Purpose: Verify platform controls, workflows, stage scripts and ruleset package
# Target: PowerShell 7; Windows only. Ubuntu: NOT_SUPPORTED by owner decision, not tested.

[CmdletBinding()]
param(
    [string]$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path,
    [string]$PythonExecutable = "python"
)

$ErrorActionPreference = "Stop"
$Stage = "03"
$Mode = "stage"
$Root = (Resolve-Path $RepositoryRoot).Path
$Validator = Join-Path $Root "002_PROJECT_INSTRUCTIONS\002.26_REPOSITORY_HISTORY_VALIDATOR.py"
$Git = Get-Command git -ErrorAction Stop
$Python = Get-Command $PythonExecutable -ErrorAction Stop

if ($PSVersionTable.PSVersion.Major -lt 7) {
    throw "PowerShell 7 or later is required. Actual: $($PSVersionTable.PSVersion)"
}
if (-not (Test-Path -LiteralPath $Validator -PathType Leaf)) {
    throw "NOT_TESTED: reusable validator is missing: $Validator"
}
$GitRoot = (& $Git.Source -C $Root rev-parse --show-toplevel).Trim()
if ($LASTEXITCODE -ne 0 -or -not $GitRoot) {
    throw "Unable to identify the Git repository root."
}
if ([IO.Path]::GetFullPath($GitRoot) -ne [IO.Path]::GetFullPath($Root)) {
    throw "RepositoryRoot is not the Git root. Expected $GitRoot; supplied $Root"
}

$RunId = [guid]::NewGuid().ToString("N")
$OutDir = Join-Path $Root ("artifacts\owner-stage-runs\stage-" + $Stage)
New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
$Receipt = Join-Path $OutDir ($RunId + ".json")
$RawLog = Join-Path $OutDir ($RunId + ".stdout-stderr.log")
$env:PRIME_STAGE_RUN_ID = $RunId
$env:PRIME_PWSH_VERSION = $PSVersionTable.PSVersion.ToString()
$env:PRIME_EXECUTION_SOURCE = "OWNER_LOCAL"
$Arguments = @(
    $Validator,
    "--repo-root", $Root,
    "--mode", $Mode,
    "--receipt", $Receipt
)
if ($Mode -eq "stage") {
    $Arguments += @("--stage", $Stage)
}
$Output = & $Python.Source @Arguments 2>&1
$ExitCode = $LASTEXITCODE
$OutputText = ($Output | Out-String)
$OutputText | Set-Content -LiteralPath $RawLog -Encoding utf8

if (Test-Path -LiteralPath $Receipt -PathType Leaf) {
    $Result = Get-Content -LiteralPath $Receipt -Raw | ConvertFrom-Json
    $Result | Add-Member -NotePropertyName "powershell_version" -NotePropertyValue $PSVersionTable.PSVersion.ToString() -Force
    $Result | Add-Member -NotePropertyName "python_executable" -NotePropertyValue $Python.Source -Force
    $Result | Add-Member -NotePropertyName "git_executable" -NotePropertyValue $Git.Source -Force
    $Result | Add-Member -NotePropertyName "stdout_stderr_path" -NotePropertyValue $RawLog -Force
    $Result | Add-Member -NotePropertyName "python_exit_code" -NotePropertyValue $ExitCode -Force
    $Result | ConvertTo-Json -Depth 50 | Set-Content -LiteralPath $Receipt -Encoding utf8
    Write-Output ("STAGE=" + $Stage)
    Write-Output ("STAGE_STATUS=" + $Result.status)
    Write-Output ("RECEIPT=" + $Receipt)
    Write-Output ("RAW_OUTPUT=" + $RawLog)
} else {
    Write-Output $OutputText
    throw "Validator did not create its receipt. Python exit code: $ExitCode"
}
if ($ExitCode -ne 0) {
    throw "Stage $Stage did not pass. Exact status and diagnostics are in $Receipt"
}
