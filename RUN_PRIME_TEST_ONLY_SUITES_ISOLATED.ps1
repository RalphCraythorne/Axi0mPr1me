# WINDOWS OPERATOR WRAPPER — SNAPSHOTS INPUTS BEFORE RUNNING TESTS
# Requires PowerShell 7. Copies the named package folders, ZIPs and loose files
# into a timestamped snapshot under Root, then runs the companion central runner
# against the snapshot. Original package/source folders are not test working dirs.

[CmdletBinding()]
param(
    [string]$Root = 'Z:\39_ENGINES'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -lt 7) {
    throw "POWERSHELL_7_REQUIRED: current=$($PSVersionTable.PSVersion)"
}
if (-not (Test-Path -LiteralPath $Root -PathType Container)) {
    throw "ROOT_NOT_FOUND: $Root"
}
$Root = (Resolve-Path -LiteralPath $Root).Path
$runnerSource = Join-Path $PSScriptRoot 'RUN_PRIME_TEST_ONLY_SUITES.ps1'
if (-not (Test-Path -LiteralPath $runnerSource -PathType Leaf)) {
    throw "CENTRAL_RUNNER_NOT_FOUND: $runnerSource"
}

$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssfffZ')
$snapshotRoot = Join-Path $Root (Join-Path '_TEST_INPUT_SNAPSHOTS' $stamp)
New-Item -ItemType Directory -Path $snapshotRoot -Force | Out-Null
$copied = [System.Collections.Generic.List[object]]::new()
$missing = [System.Collections.Generic.List[string]]::new()

$names = @(
    'PRIME_AVERITEC_BLIND_INPUT_TESTONLY.zip',
    'PRIME_ENGINES_001_003_TEST_ONLY.zip',
    'PRIME_RECEIVE_ENGINE_001_TEST_ONLY.zip',
    'PRIME_REGISTER_ENGINE_002_TEST_ONLY.zip',
    'PRIME_SPLIT_ENGINE_004_TEST_ONLY.zip',
    'PRIME_AVERITEC_BLIND_INPUT_TESTONLY',
    'PRIME_ENGINES_001_003_TEST_ONLY',
    'PRIME_RECEIVE_ENGINE_001_TEST_ONLY',
    'PRIME_REGISTER_ENGINE_002_TEST_ONLY',
    'PRIME_SPLIT_ENGINE_004_TEST_ONLY',
    'test_007_10_POS01_RECEIVE_RCV.py',
    '007.10_POS01_RECEIVE_RCV.py',
    'averitec_blind_input.py',
    'README.md'
)

foreach ($name in $names) {
    $source = Join-Path $Root $name
    if (Test-Path -LiteralPath $source -PathType Leaf) {
        Copy-Item -LiteralPath $source -Destination $snapshotRoot -Force
        $copied.Add([pscustomobject]@{ name=$name; kind='FILE'; sha256=(Get-FileHash -LiteralPath (Join-Path $snapshotRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant() }) | Out-Null
    }
    elseif (Test-Path -LiteralPath $source -PathType Container) {
        Copy-Item -LiteralPath $source -Destination $snapshotRoot -Recurse -Force
        $copied.Add([pscustomobject]@{ name=$name; kind='DIRECTORY'; status='COPIED_AS_SEPARATE_TREE' }) | Out-Null
    }
    else {
        $missing.Add($name) | Out-Null
    }
}
Copy-Item -LiteralPath $runnerSource -Destination (Join-Path $snapshotRoot 'RUN_PRIME_TEST_ONLY_SUITES.ps1') -Force

$manifest = [ordered]@{
    schema = 'PRIME_TEST_INPUT_SNAPSHOT_V1'
    created_utc = (Get-Date).ToUniversalTime().ToString('o')
    original_root = $Root
    snapshot_root = $snapshotRoot
    copied = @($copied)
    not_available = @($missing)
    original_sources_modified = $false
}
$manifest | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $snapshotRoot 'INPUT_SNAPSHOT_MANIFEST.json') -Encoding utf8

Write-Host "SNAPSHOT_ROOT=$snapshotRoot"
Write-Host "COPIED_ITEMS=$($copied.Count)"
Write-Host "NOT_AVAILABLE_ITEMS=$($missing.Count)"
Write-Host 'Running central test runner against the snapshot, not the original source folders.'
& (Get-Command pwsh -ErrorAction Stop).Source -NoProfile -File (Join-Path $snapshotRoot 'RUN_PRIME_TEST_ONLY_SUITES.ps1') -Root $snapshotRoot
$exitCode = $LASTEXITCODE
Write-Host "TEST_RUNNER_EXIT_CODE=$exitCode"
exit $exitCode
