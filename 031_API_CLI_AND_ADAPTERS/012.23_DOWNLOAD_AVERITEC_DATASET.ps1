# FILE ID: 012.23
# CANONICAL PATH: 031_API_CLI_AND_ADAPTERS/012.23_DOWNLOAD_AVERITEC_DATASET.ps1
# OWNER: Item 012 — item/012-input-reasoning-workbench
# PURPOSE: Download a pinned official AVeriTeC 2023 JSON split and verify its Git blob identity.
# AUTHORITY: Item 003.01 MSSV V2.0.0; Items 002.02–002.04; Item 006.07 Stage H.
# SPECIFICATION AUTHORITY: Item003.01 MSSV V2.0.0
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0035; REQ-0045; REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-AVERITEC-EVALUATION-ADAPTER — Item012; external dataset acquisition only; no claim-verdict authority
# IMPLEMENTATION_SCOPE: EVALUATION_ONLY; pinned download and provenance receipt only; no production runtime writes, VERIFIED1 promotion or external model calls
# INPUTS/OUTPUTS: Pinned external dataset URL and destination outside repository; dataset file and sidecar receipt.
# SECURITY: No code execution, package installation, credential use or repository writes.
# RIGHTS: CC BY-NC 4.0; explicit non-commercial acceptance required. Additional owner-asserted permission instrument is not present in this repository.
# POWERSHELL: 7+
# CREATED: 2026-12-29; Africa/Johannesburg.
# VALIDATION: PowerShell parser and WhatIf CI checks pending current exact head; network download verification is separately reported.
[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'Medium')]
param(
    [Parameter(Mandatory)]
    [ValidateSet('dev', 'train')]
    [string]$Split,

    [Parameter(Mandatory)]
    [string]$Destination,

    [Parameter(Mandatory)]
    [switch]$AcceptNonCommercialLicense
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not $AcceptNonCommercialLicense) {
    throw 'The source dataset is CC BY-NC 4.0. Pass -AcceptNonCommercialLicense only for a non-commercial use.'
}

$sourceCommit = '7c62d1ec8df3fb560d6efe2b85fa191135636f81'
$sourceRepo = 'MichSchli/AVeriTeC'
$license = 'CC-BY-NC-4.0'
$expected = @{
    dev = @{
        Path = 'data/dev.json'
        BlobSha1 = '40974243267f395dc583d805d10f043812419249'
        SizeBytes = 1785475L
    }
    train = @{
        Path = 'data/train.json'
        BlobSha1 = '0f190e115cf2ee23416e8a539c8d6ac043d7cc83'
        SizeBytes = 10184813L
    }
}[$Split]

$repoRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$targetFull = [System.IO.Path]::GetFullPath($Destination)
$parentPath = Split-Path -Parent $targetFull
if (-not (Test-Path -LiteralPath $parentPath -PathType Container)) {
    throw "Destination parent must already exist: $parentPath"
}
$resolvedParent = (Resolve-Path -LiteralPath $parentPath).Path
$repoPrefix = $repoRoot.TrimEnd([System.IO.Path]::DirectorySeparatorChar, [System.IO.Path]::AltDirectorySeparatorChar) + [System.IO.Path]::DirectorySeparatorChar
if ($resolvedParent.StartsWith($repoPrefix, [System.StringComparison]::OrdinalIgnoreCase) -or
    $resolvedParent.Equals($repoRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "Dataset destination must be outside the Git repository: $resolvedParent"
}
if (Test-Path -LiteralPath $targetFull) {
    throw "Refusing to overwrite dataset: $targetFull"
}
$manifestPath = "$targetFull.manifest.json"
if (Test-Path -LiteralPath $manifestPath) {
    throw "Refusing to overwrite dataset manifest: $manifestPath"
}

$rawUri = "https://raw.githubusercontent.com/$sourceRepo/$sourceCommit/$($expected.Path)"
$tempData = Join-Path $resolvedParent ('.averitec-' + [guid]::NewGuid().ToString('N') + '.download.tmp')
$tempManifest = "$tempData.manifest.tmp"
$publishedData = $false
$publishedManifest = $false

if (-not $PSCmdlet.ShouldProcess($targetFull, "Download and verify pinned AVeriTeC $Split split")) {
    return
}

try {
    Invoke-WebRequest -Uri $rawUri -OutFile $tempData -TimeoutSec 120 -MaximumRedirection 5 -Headers @{
        'User-Agent' = 'Axi0mPr1me-AVeriTeC-Downloader/1.0'
    }

    $bytes = [System.IO.File]::ReadAllBytes($tempData)
    if ($bytes.LongLength -ne $expected.SizeBytes) {
        throw "Downloaded byte count mismatch. Expected $($expected.SizeBytes); received $($bytes.LongLength)."
    }

    $gitHeader = [System.Text.Encoding]::UTF8.GetBytes("blob $($bytes.LongLength)`0")
    $gitPayload = [byte[]]::new($gitHeader.Length + $bytes.Length)
    [System.Buffer]::BlockCopy($gitHeader, 0, $gitPayload, 0, $gitHeader.Length)
    [System.Buffer]::BlockCopy($bytes, 0, $gitPayload, $gitHeader.Length, $bytes.Length)
    $actualGitBlob = [System.Convert]::ToHexString([System.Security.Cryptography.SHA1]::HashData($gitPayload)).ToLowerInvariant()
    if ($actualGitBlob -ne $expected.BlobSha1) {
        throw "Git blob SHA-1 mismatch. Expected $($expected.BlobSha1); received $actualGitBlob."
    }

    $sha256 = (Get-FileHash -LiteralPath $tempData -Algorithm SHA256).Hash.ToLowerInvariant()
    $manifest = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-DATASET-RECEIPT'
        schema_version = '1.0.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source_repository = $sourceRepo
        source_commit = $sourceCommit
        source_commit_verification = 'SOURCE_COMMIT_PINNED; FILE_GIT_BLOB_SHA1_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED'
        source_path = $expected.Path
        split = $Split
        source_git_blob_sha1 = $actualGitBlob
        sha256 = $sha256
        size_bytes = $bytes.LongLength
        license = $license
        noncommercial_acceptance = $true
        owner_separately_granted_permission = 'ASSERTED_BY_OWNER; INSTRUMENT_NOT_INDEPENDENTLY_INSPECTED'
        commercial_use = 'NOT_CLEARED_BY_THIS_RECEIPT'
        execution = 'DATA_DOWNLOAD_ONLY; NO_PRIME_CLAIM_INFERENCE_OR_PREDICTION'
        source_citation = 'Schlichtkrull et al., AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web, NeurIPS 2023.'
    }
    $manifestJson = $manifest | ConvertTo-Json -Depth 8
    [System.IO.File]::WriteAllText($tempManifest, $manifestJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    Move-Item -LiteralPath $tempData -Destination $targetFull
    $publishedData = $true
    Move-Item -LiteralPath $tempManifest -Destination $manifestPath
    $publishedManifest = $true

    [pscustomobject]@{
        Status = 'DOWNLOADED_AND_GIT_BLOB_VERIFIED'
        Split = $Split
        Path = $targetFull
        Manifest = $manifestPath
        GitBlobSha1 = $actualGitBlob
        SHA256 = $sha256
        SizeBytes = $bytes.LongLength
        License = $license
        CommercialUse = 'NOT_CLEARED'
    } | ConvertTo-Json -Depth 5
}
catch {
    if ($publishedManifest -and (Test-Path -LiteralPath $manifestPath)) {
        Remove-Item -LiteralPath $manifestPath -Force
    }
    if ($publishedData -and (Test-Path -LiteralPath $targetFull)) {
        Remove-Item -LiteralPath $targetFull -Force
    }
    throw
}
finally {
    foreach ($temporaryPath in @($tempData, $tempManifest)) {
        if (Test-Path -LiteralPath $temporaryPath) {
            Remove-Item -LiteralPath $temporaryPath -Force
        }
    }
}
