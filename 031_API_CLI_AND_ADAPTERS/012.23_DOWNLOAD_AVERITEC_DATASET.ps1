# FILE ID: 012.23
# OWNER: Item 012 — item/012-input-reasoning-workbench
# PURPOSE: Download a pinned official AVeriTeC 2023 JSON split and verify its Git blob identity.
# SECURITY: No code execution, package installation, credential use or repository writes.
# RIGHTS: CC BY-NC 4.0; non-commercial acceptance required. Separate owner-asserted permission remains unverified.
# POWERSHELL: 7+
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
        source_path = $expected.Path
        split = $Split
        source_git_blob_sha1 = $actualGitBlob
        sha256 = $sha256
        size_bytes = $bytes.LongLength
        license = $license
        noncommercial_acceptance = $true
        owner_separately_granted_permission = 'ASSERTED_BY_OWNER; INSTRUMENT_NOT_INDEPENDENTLY_INSPECTED'
        commercial_use = 'NOT_CLEARED_BY_THIS_RECEIPT'
        execution = 'DATA_DOWNLOAD_ONLY; NO_SOURCE_CODE_EXECUTED'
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
