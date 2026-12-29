# FILE ID: 012.20
# CANONICAL PATH: 031_API_CLI_AND_ADAPTERS/012.20_RUN_AVERITEC_EVALUATION.ps1
# OWNER: Item 012 — item/012-input-reasoning-workbench
# AUTHORITY: Item 003.01 MSSV V2.0.0; Items 002.02–002.04; Item 006.07 Stage H.
# SPECIFICATION AUTHORITY: Item003.01 MSSV V2.0.0
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0003; REQ-0014; REQ-0035; REQ-0045; REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-AVERITEC-EVALUATION-ADAPTER — Item012; offline evaluation only; no claim-verdict authority
# IMPLEMENTATION_SCOPE: EVALUATION_ONLY; no production runtime writes, VERIFIED1 promotion, network retrieval or external model calls
# INPUTS/OUTPUTS: External dataset, manifest, predictions and output directory; no data copied into Git.
# SOURCE: Axi0mPr1me Item 012.18–012.19 offline adapter.
# CREATED: 2026-12-29; Africa/Johannesburg.
# VALIDATION: Static review only; PowerShell execution NOT_TESTED (pwsh unavailable in authoring container).
# PURPOSE: Fail-closed Windows PowerShell 7 runner for the offline AVeriTeC evaluation adapter.
# RUNTIME: PowerShell 7; Python 3.11+; standard library only.
# NETWORK: None. DATASET: Must remain outside the Git working tree.
# STATUS: CANDIDATE — local execution NOT_TESTED in this authoring session.
[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'Medium')]
param(
    [Parameter(Mandatory = $true)] [string] $DatasetPath,
    [Parameter(Mandatory = $true)] [string] $ManifestPath,
    [Parameter(Mandatory = $true)] [string] $PredictionsPath,
    [Parameter(Mandatory = $true)] [string] $OutputDirectory,
    [Parameter(Mandatory = $true)] [string] $PythonExe,
    [switch] $AcceptNonCommercialLicense,
    [switch] $Execute
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Resolve-ExistingFile([string] $Path, [string] $Label) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "$Label does not exist or is not a file: $Path"
    }
    return (Resolve-Path -LiteralPath $Path).Path
}

function Test-PathWithinRoot([string] $Candidate, [string] $Root) {
    $candidateFull = [System.IO.Path]::GetFullPath($Candidate)
    $rootFull = [System.IO.Path]::GetFullPath($Root).TrimEnd(
        [System.IO.Path]::DirectorySeparatorChar,
        [System.IO.Path]::AltDirectorySeparatorChar
    )
    $rootWithSeparator = $rootFull + [System.IO.Path]::DirectorySeparatorChar
    return $candidateFull.Equals(
        $rootFull,
        [System.StringComparison]::OrdinalIgnoreCase
    ) -or $candidateFull.StartsWith(
        $rootWithSeparator,
        [System.StringComparison]::OrdinalIgnoreCase
    )
}

if ($PSVersionTable.PSVersion.Major -lt 7) {
    throw 'BLOCKED: this runner requires PowerShell 7 (pwsh).'
}
if (-not $AcceptNonCommercialLicense) {
    throw 'BLOCKED: pass -AcceptNonCommercialLicense only after confirming CC BY-NC 4.0 non-commercial-only use.'
}
if (-not [System.IO.Path]::IsPathFullyQualified($PythonExe)) {
    throw 'BLOCKED: PythonExe must be an absolute path.'
}
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) {
    throw "BLOCKED: PythonExe must be the full path to an existing python.exe: $PythonExe"
}

$repoRoot = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$dataset = Resolve-ExistingFile $DatasetPath 'Dataset'
$manifest = Resolve-ExistingFile $ManifestPath 'Manifest'
$predictions = Resolve-ExistingFile $PredictionsPath 'Predictions'
$python = (Resolve-Path -LiteralPath $PythonExe).Path
$outputFull = [System.IO.Path]::GetFullPath($OutputDirectory)

$pathsToCheck = @(
    @{ Label = 'Dataset'; Path = $dataset },
    @{ Label = 'Manifest'; Path = $manifest },
    @{ Label = 'Predictions'; Path = $predictions },
    @{ Label = 'Output directory'; Path = $outputFull }
)
foreach ($entry in $pathsToCheck) {
    if (Test-PathWithinRoot $entry.Path $repoRoot) {
        throw "BLOCKED: $($entry.Label) must be outside the Git repository: $($entry.Path)"
    }
}

$pythonVersionText = (& $python --version 2>&1 | Out-String).Trim()
if ($LASTEXITCODE -ne 0) {
    throw "BLOCKED: Python version check failed: $pythonVersionText"
}
$pythonCheck = & $python -c 'import sys; print("%d.%d.%d" % sys.version_info[:3]); raise SystemExit(0 if sys.version_info >= (3,11) else 1)' 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "BLOCKED: Python 3.11+ required; detected $pythonVersionText ($pythonCheck)"
}

$previousBytecodeSetting = $env:PYTHONDONTWRITEBYTECODE
$previousPythonPath = $env:PYTHONPATH
$env:PYTHONDONTWRITEBYTECODE = '1'
$sourceRoot = Join-Path $repoRoot 'src'
$env:PYTHONPATH = if ([string]::IsNullOrWhiteSpace($previousPythonPath)) {
    $sourceRoot
} else {
    "$sourceRoot$([System.IO.Path]::PathSeparator)$previousPythonPath"
}

$locationPushed = $false
try {
    Push-Location $repoRoot
    $locationPushed = $true
    $common = @('-m', 'axiompr1me.averitec_cli')
    $validateArgs = $common + @(
        'validate',
        '--dataset', $dataset,
        '--manifest', $manifest,
        '--accept-noncommercial-license'
    )
    Write-Host "Python: $pythonVersionText"
    Write-Host "Repository: $repoRoot"
    Write-Host 'Network access: NONE (this script does not download data or install packages).'
    & $python @validateArgs
    if ($LASTEXITCODE -ne 0) {
        throw "Dataset/manifest validation failed with exit code $LASTEXITCODE"
    }

    if (-not $Execute) {
        Write-Host 'PREFLIGHT_VALIDATED; EVALUATION_NOT_RUN. Pass -Execute to run the evaluation.'
        return
    }

    if ($PSCmdlet.ShouldProcess(
        $outputFull,
        'Write AVeriTeC evaluation receipt and human-review CSV'
    )) {
        $evaluateArgs = $common + @(
            'evaluate',
            '--dataset', $dataset,
            '--manifest', $manifest,
            '--predictions', $predictions,
            '--output-dir', $outputFull,
            '--accept-noncommercial-license'
        )
        & $python @evaluateArgs
        if ($LASTEXITCODE -ne 0) {
            throw "AVeriTeC evaluation failed with exit code $LASTEXITCODE"
        }
    }
}
finally {
    if ($locationPushed) {
        Pop-Location
    }
    $env:PYTHONPATH = $previousPythonPath
    $env:PYTHONDONTWRITEBYTECODE = $previousBytecodeSetting
}
