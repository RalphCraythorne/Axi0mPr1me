#Requires -Version 7.0
[CmdletBinding()]
param(
    [string]$PythonExe = '',
    [int]$TimeoutSeconds = 180
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$PackageRoot = Split-Path -Parent $PSCommandPath
$SourceName = '016.018.037_INDEX_ENGINE.py'
$TestName = '016.018.037_INDEX_ENGINE_TEST.py'
$SourcePath = Join-Path $PackageRoot $SourceName
$TestPath = Join-Path $PackageRoot $TestName

foreach ($Path in @($SourcePath, $TestPath)) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "BLOCKED: Required package file missing: $Path"
    }
}

function Get-Hash([string]$Path) {
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

if ([string]::IsNullOrWhiteSpace($PythonExe)) {
    if (-not [string]::IsNullOrWhiteSpace($env:PRIME_PYTHON_EXE) -and
        (Test-Path -LiteralPath $env:PRIME_PYTHON_EXE -PathType Leaf)) {
        $PythonExe = $env:PRIME_PYTHON_EXE
    }
    elseif (Test-Path -LiteralPath 'Z:\tools\python311\python.exe' -PathType Leaf) {
        $PythonExe = 'Z:\tools\python311\python.exe'
    }
    else {
        $Launcher = Get-Command py.exe -ErrorAction SilentlyContinue
        if ($Launcher) { $PythonExe = $Launcher.Source }
        else {
            $Python = Get-Command python.exe -ErrorAction SilentlyContinue
            if ($Python) { $PythonExe = $Python.Source }
        }
    }
}
if ([string]::IsNullOrWhiteSpace($PythonExe)) {
    throw 'BLOCKED: Python executable not found. Supply -PythonExe or PRIME_PYTHON_EXE.'
}

$IsLauncher = ([IO.Path]::GetFileName($PythonExe) -ieq 'py.exe')
$VersionArgs = if ($IsLauncher) { @('-3.11', '--version') } else { @('--version') }
$VersionOutput = (& $PythonExe @VersionArgs 2>&1 | Out-String).Trim()
$VersionExit = $LASTEXITCODE
if ($VersionExit -ne 0 -or $VersionOutput -notmatch 'Python 3\.11\.') {
    throw "BLOCKED: Python 3.11 required. Found '$VersionOutput' from '$PythonExe'."
}

$RunId = 'INDEX018_' + (Get-Date -Format 'yyyyMMdd_HHmmss_fff')
$EvidenceRoot = Join-Path $env:LOCALAPPDATA "Axi0mPr1me\ValidationEvidence\INDEX_018\$RunId"
$ScratchRoot = Join-Path $EvidenceRoot 'SCRATCH'
New-Item -ItemType Directory -Path $ScratchRoot -Force | Out-Null
$ScratchSource = Join-Path $ScratchRoot $SourceName
$ScratchTest = Join-Path $ScratchRoot $TestName
Copy-Item -LiteralPath $SourcePath -Destination $ScratchSource
Copy-Item -LiteralPath $TestPath -Destination $ScratchTest

$SourceHash = Get-Hash $SourcePath
$TestHash = Get-Hash $TestPath
if ((Get-Hash $ScratchSource) -ne $SourceHash -or (Get-Hash $ScratchTest) -ne $TestHash) {
    throw 'FAIL: Scratch-copy SHA-256 mismatch.'
}

$ArgumentsPrefix = if ($IsLauncher) { @('-3.11') } else { @() }
$SyntaxLog = Join-Path $EvidenceRoot 'SYNTAX_CHECK.log'
$TestLog = Join-Path $EvidenceRoot 'UNITTEST.log'

function Invoke-CapturedProcess {
    param(
        [string]$Executable,
        [string[]]$Arguments,
        [string]$WorkingDirectory,
        [int]$Timeout,
        [string]$LogPath
    )
    $Psi = [Diagnostics.ProcessStartInfo]::new()
    $Psi.FileName = $Executable
    $Psi.WorkingDirectory = $WorkingDirectory
    $Psi.UseShellExecute = $false
    $Psi.CreateNoWindow = $true
    $Psi.RedirectStandardOutput = $true
    $Psi.RedirectStandardError = $true
    foreach ($Argument in $Arguments) { $Psi.ArgumentList.Add($Argument) }
    $Psi.Environment['PYTHONDONTWRITEBYTECODE'] = '1'
    $Process = [Diagnostics.Process]::new()
    $Process.StartInfo = $Psi
    if (-not $Process.Start()) { throw "BLOCKED: Could not start $Executable" }
    $StdoutTask = $Process.StandardOutput.ReadToEndAsync()
    $StderrTask = $Process.StandardError.ReadToEndAsync()
    $Finished = $Process.WaitForExit($Timeout * 1000)
    if (-not $Finished) {
        try { $Process.Kill($true) } catch {}
        [void]$Process.WaitForExit(5000)
    }
    $Stdout = $StdoutTask.GetAwaiter().GetResult()
    $Stderr = $StderrTask.GetAwaiter().GetResult()
    $ExitCode = if ($Finished) { $Process.ExitCode } else { -9 }
    $Process.Dispose()
    $Combined = "STDOUT`n$Stdout`nSTDERR`n$Stderr"
    Set-Content -LiteralPath $LogPath -Value $Combined -Encoding utf8
    [pscustomobject]@{ ExitCode = $ExitCode; TimedOut = (-not $Finished); Output = $Combined }
}

$SyntaxArgs = $ArgumentsPrefix + @('-W', 'error::ResourceWarning', '-m', 'py_compile', $ScratchSource, $ScratchTest)
$Syntax = Invoke-CapturedProcess -Executable $PythonExe -Arguments $SyntaxArgs -WorkingDirectory $ScratchRoot -Timeout $TimeoutSeconds -LogPath $SyntaxLog
if ($Syntax.TimedOut -or $Syntax.ExitCode -ne 0) {
    throw "FAIL: Syntax compilation failed or timed out. See $SyntaxLog"
}

$TestArgs = $ArgumentsPrefix + @('-W', 'error::ResourceWarning', $ScratchTest)
$Tests = Invoke-CapturedProcess -Executable $PythonExe -Arguments $TestArgs -WorkingDirectory $ScratchRoot -Timeout $TimeoutSeconds -LogPath $TestLog
$CountMatch = [regex]::Match($Tests.Output, 'Ran\s+(\d+)\s+tests?')
$TestCount = if ($CountMatch.Success) { [int]$CountMatch.Groups[1].Value } else { 0 }
$Status = if (-not $Tests.TimedOut -and $Tests.ExitCode -eq 0 -and $TestCount -eq 44) { 'PASS' } else { 'FAIL' }

$Receipt = [ordered]@{
    receipt_version = '1.0.0'
    run_id = $RunId
    status = $Status
    evidence_class = 'LOCAL_WINDOWS_TEST_ONLY'
    timestamp_local = (Get-Date).ToString('o')
    python_executable = $PythonExe
    python_version = $VersionOutput
    package_source_sha256 = $SourceHash
    package_test_sha256 = $TestHash
    scratch_source_sha256 = Get-Hash $ScratchSource
    scratch_test_sha256 = Get-Hash $ScratchTest
    syntax_exit_code = $Syntax.ExitCode
    test_exit_code = $Tests.ExitCode
    test_timeout = $Tests.TimedOut
    expected_tests = 44
    observed_tests = $TestCount
    syntax_log = $SyntaxLog
    test_log = $TestLog
    qualification = 'NOT_QUALIFIED'
    git_modified = $false
    source_package_modified = $false
}
$Receipt | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $EvidenceRoot 'TEST_RECEIPT.json') -Encoding utf8

Write-Host "INDEX 018 WINDOWS TEST STATUS: $Status"
Write-Host "Tests: $TestCount / 44"
Write-Host "Evidence: $EvidenceRoot"
if ($Status -ne 'PASS') { exit 1 }
