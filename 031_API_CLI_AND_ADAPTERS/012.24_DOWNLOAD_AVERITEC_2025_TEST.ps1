# FILE ID: 012.24
# CANONICAL PATH: 031_API_CLI_AND_ADAPTERS/012.24_DOWNLOAD_AVERITEC_2025_TEST.ps1
# OWNER: Item 012 — item/012-input-reasoning-workbench
# PURPOSE: Pin and download the FEVER 2025 AVeriTeC blind test JSON; inventory, but do not download, the test knowledge-store shards.
# AUTHORITY: Item 003.01 MSSV V2.0.0; Items 002.02–002.04; Item 006.07 Stage H.
# SPECIFICATION AUTHORITY: Item003.01 MSSV V2.0.0
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0035; REQ-0045; REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-AVERITEC-2025-DATASET-DOWNLOADER — Item012; external blind-test data acquisition only; no claim-verdict authority
# IMPLEMENTATION_SCOPE: DATA_ACQUISITION_ONLY; pinned download and provenance receipt; no inference, knowledge-store download, production ledger writes or VERIFIED1 promotion
# INPUTS/OUTPUTS: Hugging Face dataset revision and destination outside repository; blind test JSON and sidecar receipt.
# SECURITY: Reads optional read-only HF_TOKEN from process environment for gated access; token is never printed or persisted. No remote scripts, package installation, archive extraction or repository writes.
# RIGHTS: CC BY-NC 4.0; explicit non-commercial acceptance required. Additional owner-asserted permission instrument is not present in this repository.
# POWERSHELL: 7+
# CREATED: 2026-12-29; Africa/Johannesburg.
# VALIDATION: Parser, WhatIf, real download, JSON/JSONL validation and knowledge-store inventory must pass on Windows and Ubuntu before acceptance.
[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'Medium')]
param(
    [Parameter(Mandatory)]
    [string]$Destination,

    [Parameter(Mandatory)]
    [switch]$AcceptNonCommercialLicense,

    [ValidatePattern('^[0-9a-f]{40}$')]
    [string]$Revision,

    [ValidateRange(1, 536870912)]
    [long]$MaximumBytes = 52428800
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not $AcceptNonCommercialLicense) {
    throw 'The AVeriTeC dataset is CC BY-NC 4.0. Pass -AcceptNonCommercialLicense only for non-commercial use.'
}

$sourceRepo = 'chenxwh/AVeriTeC'
$sourceUrl = 'https://huggingface.co/chenxwh/AVeriTeC'
$sourcePath = 'data/test_2025.json'
$license = 'CC-BY-NC-4.0'
$userAgent = 'Axi0mPr1me-AVeriTeC-2025-Downloader/1.0'
$hfToken = [Environment]::GetEnvironmentVariable('HF_TOKEN')
$headers = @{ 'User-Agent' = $userAgent }
if (-not [string]::IsNullOrWhiteSpace($hfToken)) {
    $headers['Authorization'] = "Bearer $hfToken"
}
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

if (-not $PSCmdlet.ShouldProcess($targetFull, 'Resolve, download and verify the pinned FEVER 2025 AVeriTeC blind test split')) {
    return
}

if ([string]::IsNullOrWhiteSpace($hfToken)) {
    throw 'HF_TOKEN environment variable is required for this gated dataset. Add a read-only token as a protected GitHub Actions secret; never paste it into chat or commit it.'
}

$tempData = Join-Path $resolvedParent ('.averitec-2025-' + [guid]::NewGuid().ToString('N') + '.download.tmp')
$tempManifest = "$tempData.manifest.tmp"
$publishedData = $false
$publishedManifest = $false

try {
    try {
        $repoInfo = Invoke-RestMethod -Uri "https://huggingface.co/api/models/$sourceRepo" -TimeoutSec 45 -Headers $headers
    }
    catch {
        $status = 0
        try { $status = [int]$_.Exception.Response.StatusCode } catch { }
        if ($status -in 401, 403) { throw "Hugging Face denied repository metadata access (HTTP $status). Confirm account access and the read-only HF_TOKEN secret; credential values are never logged." }
        throw "Hugging Face repository metadata request failed (HTTP $status); response body suppressed."
    }
    $publishedLicense = [string]$repoInfo.cardData.license
    if ($publishedLicense.ToLowerInvariant() -ne 'cc-by-nc-4.0') {
        throw "Published Hugging Face license metadata must be cc-by-nc-4.0; received '$publishedLicense'."
    }

    $revisionMode = 'EXPLICIT_PIN'
    if (-not $Revision) {
        $Revision = [string]$repoInfo.sha
        $revisionMode = 'LATEST_DISCOVERED_AND_PINNED_WITHIN_THIS_RUN'
    }
    if ($Revision -notmatch '^[0-9a-f]{40}$') {
        throw "Hugging Face did not return a full 40-character repository revision: $Revision"
    }

    $treeUri = "https://huggingface.co/api/models/$sourceRepo/tree/$Revision/data?recursive=true&expand=true"
    try {
        $tree = @(Invoke-RestMethod -Uri $treeUri -TimeoutSec 90 -Headers $headers)
    }
    catch {
        $status = 0
        try { $status = [int]$_.Exception.Response.StatusCode } catch { }
        if ($status -in 401, 403) { throw "Hugging Face denied repository tree access (HTTP $status). Confirm account access and the read-only HF_TOKEN secret; credential values are never logged." }
        throw "Hugging Face repository tree request failed (HTTP $status); response body suppressed."
    }
    $entry = $tree | Where-Object {
        $_.type -eq 'file' -and ($_.path -eq $sourcePath -or $_.path -eq 'test_2025.json')
    } | Select-Object -First 1
    if (-not $entry) {
        throw "Pinned Hugging Face revision does not contain $sourcePath"
    }

    $expectedSize = [long]$entry.size
    if ($expectedSize -le 0 -or $expectedSize -gt $MaximumBytes) {
        throw "Blind test file size is outside the permitted range: $expectedSize bytes (maximum $MaximumBytes)."
    }

    $expectedGitOid = [string]$entry.oid
    $expectedLfsSha256 = $null
    if ($entry.PSObject.Properties.Name -contains 'lfs' -and $entry.lfs) {
        if ($entry.lfs.PSObject.Properties.Name -contains 'oid') {
            $expectedLfsSha256 = ([string]$entry.lfs.oid) -replace '^sha256:', ''
        }
    }
    if (-not $expectedGitOid -and -not $expectedLfsSha256) {
        throw 'Hugging Face tree metadata contains no verifiable file object identity.'
    }

    $rawUri = "https://huggingface.co/$sourceRepo/resolve/$Revision/$sourcePath?download=true"
    try {
        Invoke-WebRequest -Uri $rawUri -OutFile $tempData -TimeoutSec 600 -MaximumRedirection 5 -Headers $headers
    }
    catch {
        $status = 0
        try { $status = [int]$_.Exception.Response.StatusCode } catch { }
        if ($status -in 401, 403) { throw "Hugging Face denied blind-test download (HTTP $status). Confirm dataset access and the read-only HF_TOKEN secret; credential values are never logged." }
        throw "Hugging Face blind-test download failed (HTTP $status); response body suppressed."
    }

    $bytes = [System.IO.File]::ReadAllBytes($tempData)
    if ($bytes.LongLength -ne $expectedSize) {
        throw "Downloaded byte count mismatch. Expected $expectedSize; received $($bytes.LongLength)."
    }

    $sha256 = (Get-FileHash -LiteralPath $tempData -Algorithm SHA256).Hash.ToLowerInvariant()
    $gitBlobSha1 = $null
    if ($expectedLfsSha256) {
        if ($sha256 -ne $expectedLfsSha256.ToLowerInvariant()) {
            throw "Hugging Face LFS SHA-256 mismatch. Expected $expectedLfsSha256; received $sha256."
        }
        $identityMethod = 'HUGGING_FACE_LFS_SHA256_VERIFIED'
    }
    else {
        if ($expectedGitOid -notmatch '^[0-9a-f]{40}$') {
            throw "Hugging Face Git object ID is not a full SHA-1: $expectedGitOid"
        }
        $gitHeaderText = "blob $($bytes.LongLength)" + [char]0
        $gitHeader = [System.Text.Encoding]::UTF8.GetBytes($gitHeaderText)
        $gitPayload = [byte[]]::new($gitHeader.Length + $bytes.Length)
        [System.Buffer]::BlockCopy($gitHeader, 0, $gitPayload, 0, $gitHeader.Length)
        [System.Buffer]::BlockCopy($bytes, 0, $gitPayload, $gitHeader.Length, $bytes.Length)
        $gitBlobSha1 = [System.Convert]::ToHexString([System.Security.Cryptography.SHA1]::HashData($gitPayload)).ToLowerInvariant()
        if ($gitBlobSha1 -ne $expectedGitOid.ToLowerInvariant()) {
            throw "Hugging Face Git blob SHA-1 mismatch. Expected $expectedGitOid; received $gitBlobSha1."
        }
        $identityMethod = 'HUGGING_FACE_GIT_BLOB_SHA1_VERIFIED'
    }

    $knowledgeStoreStatus = 'NOT_INVENTORIED'
    $knowledgeStoreFiles = @()
    $knowledgeStoreTotalBytes = 0L
    $knowledgeStoreWarning = $null
    try {
        $storeUri = "https://huggingface.co/api/models/$sourceRepo/tree/$Revision/data_store/knowledge_store/test_2025?recursive=false&expand=true"
        $storeEntries = @(Invoke-RestMethod -Uri $storeUri -TimeoutSec 90 -Headers @{ 'User-Agent' = $userAgent })
        $knowledgeStoreFiles = @($storeEntries | Where-Object { $_.type -eq 'file' } | ForEach-Object {
            $size = [long]$_.size
            $knowledgeStoreTotalBytes += $size
            [ordered]@{
                path = [string]$_.path
                size_bytes = $size
                git_object_id = [string]$_.oid
                lfs_object_id = if ($_.PSObject.Properties.Name -contains 'lfs' -and $_.lfs) { [string]$_.lfs.oid } else { $null }
            }
        })
        $knowledgeStoreStatus = 'INVENTORIED_NOT_DOWNLOADED'
    }
    catch {
        $knowledgeStoreStatus = 'INVENTORY_NOT_AVAILABLE'
        $knowledgeStoreWarning = $_.Exception.Message
    }

    $manifest = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-2025-DATASET-RECEIPT'
        schema_version = '1.0.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source_repository = $sourceRepo
        source_url = $sourceUrl
        source_revision = $Revision
        source_revision_mode = $revisionMode
        authentication_mode = 'HF_TOKEN_ENVIRONMENT'
        credential_value_stored = $false
        source_path = $sourcePath
        split = 'test_2025'
        source_file_size_bytes = $expectedSize
        source_git_object_id = $expectedGitOid
        source_lfs_sha256 = $expectedLfsSha256
        source_git_blob_sha1 = $gitBlobSha1
        file_identity_method = $identityMethod
        sha256 = $sha256
        size_bytes = $bytes.LongLength
        claim_count = $null
        claim_count_validation = 'NOT_TESTED_BY_DOWNLOADER; RUN_STRICT_JSONL_ADAPTER_VALIDATION'
        license = $license
        published_license = $publishedLicense
        published_license_match = $true
        noncommercial_acceptance = $true
        owner_separately_granted_permission = 'ASSERTED_BY_OWNER; INSTRUMENT_NOT_INDEPENDENTLY_INSPECTED'
        commercial_use = 'NOT_CLEARED_BY_THIS_RECEIPT'
        execution = 'DATA_DOWNLOAD_ONLY; NO_PRIME_CLAIM_INFERENCE_OR_PREDICTION'
        knowledge_store_status = $knowledgeStoreStatus
        knowledge_store_file_count = $knowledgeStoreFiles.Count
        knowledge_store_total_bytes = $knowledgeStoreTotalBytes
        knowledge_store_files = $knowledgeStoreFiles
        knowledge_store_warning = $knowledgeStoreWarning
        knowledge_store_download_status = 'NOT_DOWNLOADED'
        source_citation = 'https://fever.ai/2025/task.html; https://github.com/Raldir/FEVER-8-Shared-Task/blob/main/download_data.sh'
    }
    $manifestJson = $manifest | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($tempManifest, $manifestJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    [System.IO.File]::Move($tempData, $targetFull)
    $publishedData = $true
    [System.IO.File]::Move($tempManifest, $manifestPath)
    $publishedManifest = $true

    [pscustomobject]@{
        Status = 'DOWNLOADED_AND_FILE_INTEGRITY_VERIFIED'
        SourceRevision = $Revision
        RevisionMode = $revisionMode
        Path = $targetFull
        Manifest = $manifestPath
        SHA256 = $sha256
        GitBlobSha1 = $gitBlobSha1
        LfsSha256 = $expectedLfsSha256
        SizeBytes = $bytes.LongLength
        KnowledgeStoreStatus = $knowledgeStoreStatus
        KnowledgeStoreFileCount = $knowledgeStoreFiles.Count
        KnowledgeStoreTotalBytes = $knowledgeStoreTotalBytes
        License = $license
        CommercialUse = 'NOT_CLEARED'
    } | ConvertTo-Json -Depth 6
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
