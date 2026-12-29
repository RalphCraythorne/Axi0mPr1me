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
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-AVERITEC-EVALUATION-ADAPTER — Item012; external blind-test data acquisition only; no claim-verdict authority
# IMPLEMENTATION_SCOPE: EVALUATION_ONLY; pinned download and provenance receipt; no inference, production ledger writes or VERIFIED1 promotion
# INPUTS/OUTPUTS: Hugging Face dataset revision and destination outside repository; blind test JSON and sidecar receipt.
# SECURITY: Requires a read-only HF_TOKEN from the process environment for gated access; token is never printed or persisted. Uses shallow Git metadata fetch with LFS smudge disabled; no remote scripts, package installation, archive extraction or repository writes.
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
    [long]$MaximumBytes = 52428800,

    [ValidateRange(1, 10000)]
    [int]$MaximumKnowledgeStoreEntries = 5000
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not $AcceptNonCommercialLicense) {
    throw 'The AVeriTeC dataset is CC BY-NC 4.0. Pass -AcceptNonCommercialLicense only for non-commercial use.'
}

$sourceRepo = 'chenxwh/AVeriTeC'
$sourceUrl = 'https://huggingface.co/datasets/chenxwh/AVeriTeC'
$sourcePath = 'data/test_2025.json'
$knowledgeStorePath = 'data_store/knowledge_store/test_2025'
$license = 'CC-BY-NC-4.0'
$repoUrl = "https://huggingface.co/datasets/$sourceRepo"
$userAgent = 'Axi0mPr1me-AVeriTeC-2025-Downloader/1.1'
$hfToken = [Environment]::GetEnvironmentVariable('HF_TOKEN')
$headers = @{ 'User-Agent' = $userAgent }
if (-not [string]::IsNullOrWhiteSpace($hfToken)) {
    $headers['Authorization'] = "Bearer $hfToken"
}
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
$gitCommand = Get-Command git -ErrorAction Stop

if (-not $PSCmdlet.ShouldProcess($targetFull, 'Resolve repository commit, download and verify the FEVER 2025 AVeriTeC blind test split')) {
    return
}

if ([string]::IsNullOrWhiteSpace($hfToken)) {
    throw 'HF_TOKEN environment variable is required for this gated dataset. Add a read-only token as a protected GitHub Actions secret; never paste it into chat or commit it.'
}

if ([string]::IsNullOrWhiteSpace($hfToken)) {
    throw 'HF_TOKEN environment variable is required for this gated dataset. Add a read-only token as a protected GitHub Actions secret; never paste it into chat or commit it.'
}

$nonce = [guid]::NewGuid().ToString('N')
$tempRepo = Join-Path $resolvedParent ('.averitec-2025-meta-' + $nonce)
$tempData = Join-Path $resolvedParent ('.averitec-2025-' + $nonce + '.download.tmp')
$tempManifest = "$tempData.manifest.tmp"
$publishedData = $false
$publishedManifest = $false
$priorLfsSmudge = $env:GIT_LFS_SKIP_SMUDGE
$priorGitConfigCount = $env:GIT_CONFIG_COUNT
$gitConfigIndex = 0
if ($priorGitConfigCount -match '^\d+$priorGitConfigCount = $env:GIT_CONFIG_COUNT
$gitConfigIndex = 0
if ($priorGitConfigCount -match '^\d+$priorGitPrompt = $env:GIT_TERMINAL_PROMPT

function Invoke-GitChecked {
    param([string[]]$Arguments)
    $output = & $gitCommand.Source @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Git metadata command failed (exit $LASTEXITCODE): $($output -join [Environment]::NewLine)"
    }
    return @($output | ForEach-Object { [string]$_ })
}

function Get-LfsPointerMetadata {
    param([string]$BlobOid)
    $blobSizeText = (& $gitCommand.Source -C $tempRepo cat-file -s $BlobOid 2>&1)
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object size for $BlobOid"
    }
    $blobSize = [long]($blobSizeText | Select-Object -First 1)
    if ($blobSize -gt 4096) {
        return [pscustomobject]@{
            IsLfs = $false
            BlobSize = $blobSize
            LfsSha256 = $null
            ContentSize = $blobSize
        }
    }
    $blobText = (& $gitCommand.Source -C $tempRepo cat-file blob $BlobOid 2>&1) -join [Environment]::NewLine
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object $BlobOid"
    }
    if ($blobText -match '(?m)^version https://git-lfs.github.com/spec/v1$') {
        $shaMatch = [regex]::Match($blobText, '(?m)^oid sha256:([0-9a-f]{64})$')
        $sizeMatch = [regex]::Match($blobText, '(?m)^size ([0-9]+)$')
        if (-not $shaMatch.Success -or -not $sizeMatch.Success) {
            throw "Malformed Git LFS pointer for object $BlobOid"
        }
        return [pscustomobject]@{
            IsLfs = $true
            BlobSize = $blobSize
            LfsSha256 = $shaMatch.Groups[1].Value
            ContentSize = [long]$sizeMatch.Groups[1].Value
        }
    }
    return [pscustomobject]@{
        IsLfs = $false
        BlobSize = $blobSize
        LfsSha256 = $null
        ContentSize = $blobSize
    }
}

try {
    $repoInfo = Invoke-RestMethod -Uri "https://huggingface.co/api/datasets/$sourceRepo" -TimeoutSec 45 -Headers @{
        'User-Agent' = $userAgent
    }
    $publishedLicense = [string]$repoInfo.cardData.license
    if ($publishedLicense.ToLowerInvariant() -ne 'cc-by-nc-4.0') {
        throw "Published Hugging Face license metadata must be cc-by-nc-4.0; received '$publishedLicense'."
    }

    New-Item -ItemType Directory -Path $tempRepo -Force | Out-Null
    $env:GIT_LFS_SKIP_SMUDGE = '1'
    $env:GIT_TERMINAL_PROMPT = '0'
    [Environment]::SetEnvironmentVariable($gitConfigKeyName, 'http.extraheader')
    [Environment]::SetEnvironmentVariable($gitConfigValueName, "AUTHORIZATION: Bearer $hfToken")
    $env:GIT_CONFIG_COUNT = [string]($gitConfigIndex + 1)
    [Environment]::SetEnvironmentVariable($gitConfigKeyName, 'http.extraheader')
    [Environment]::SetEnvironmentVariable($gitConfigValueName, "AUTHORIZATION: Bearer $hfToken")
    $env:GIT_CONFIG_COUNT = [string]($gitConfigIndex + 1)
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'init', '--quiet') | Out-Null
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'remote', 'add', 'origin', $repoUrl) | Out-Null

    if ($Revision) {
        $fetchRef = $Revision
        $revisionMode = 'EXPLICIT_COMMIT_PIN'
    }
    else {
        $fetchRef = 'refs/heads/main'
        $revisionMode = 'MAIN_BRANCH_RESOLVED_TO_COMMIT_WITHIN_THIS_RUN'
    }

    $fetchOutput = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'fetch', '--depth=1', '--filter=blob:none', 'origin', $fetchRef)
    $resolvedRevision = (& $gitCommand.Source -C $tempRepo rev-parse FETCH_HEAD 2>&1 | Select-Object -First 1)
    if ($LASTEXITCODE -ne 0 -or [string]$resolvedRevision -notmatch '^[0-9a-f]{40}$') {
        throw "Could not resolve a full 40-character Hugging Face commit: $resolvedRevision"
    }
    $resolvedRevision = [string]$resolvedRevision

    $dataTreeLine = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', $resolvedRevision, '--', $sourcePath) |
        Where-Object { $_ -match '\bblob\b' } | Select-Object -First 1
    if (-not $dataTreeLine -or $dataTreeLine -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
        throw "Pinned Hugging Face commit $resolvedRevision does not contain $sourcePath"
    }
    $dataGitBlobSha1 = $Matches[1]
    $dataBlobMetadata = Get-LfsPointerMetadata -BlobOid $dataGitBlobSha1
    if ($dataBlobMetadata.ContentSize -le 0 -or $dataBlobMetadata.ContentSize -gt $MaximumBytes) {
        throw "Blind test file size is outside the permitted range: $($dataBlobMetadata.ContentSize) bytes (maximum $MaximumBytes)."
    }

    $rawUri = "https://huggingface.co/$sourceRepo/resolve/$resolvedRevision/$sourcePath?download=true"
    try {
        Invoke-WebRequest -Uri $rawUri -OutFile $tempData -TimeoutSec 600 -MaximumRedirection 5 -Headers $headers
    }
    catch {
        $status = 0
        try { $status = [int]$_.Exception.Response.StatusCode } catch { }
        if ($status -in 401, 403) {
            throw "Hugging Face denied blind-test download (HTTP $status). Confirm dataset access and the read-only HF_TOKEN secret; credential values are never logged."
        }
        throw "Hugging Face blind-test download failed (HTTP $status); response body suppressed."
    }

    $bytes = [System.IO.File]::ReadAllBytes($tempData)
    if ($bytes.LongLength -ne $dataBlobMetadata.ContentSize) {
        throw "Downloaded byte count mismatch. Expected $($dataBlobMetadata.ContentSize); received $($bytes.LongLength)."
    }

    $sha256 = (Get-FileHash -LiteralPath $tempData -Algorithm SHA256).Hash.ToLowerInvariant()
    $gitHeaderText = "blob $($bytes.LongLength)" + [char]0
    $gitHeader = [System.Text.Encoding]::UTF8.GetBytes($gitHeaderText)
    $gitPayload = [byte[]]::new($gitHeader.Length + $bytes.Length)
    [System.Buffer]::BlockCopy($gitHeader, 0, $gitPayload, 0, $gitHeader.Length)
    [System.Buffer]::BlockCopy($bytes, 0, $gitPayload, $gitHeader.Length, $bytes.Length)
    $downloadedGitBlobSha1 = [System.Convert]::ToHexString([System.Security.Cryptography.SHA1]::HashData($gitPayload)).ToLowerInvariant()

    if ($dataBlobMetadata.IsLfs) {
        if ($sha256 -ne $dataBlobMetadata.LfsSha256) {
            throw "Hugging Face LFS SHA-256 mismatch. Expected $($dataBlobMetadata.LfsSha256); received $sha256."
        }
        $identityMethod = 'GIT_LFS_POINTER_AND_CONTENT_SHA256_VERIFIED'
    }
    else {
        if ($downloadedGitBlobSha1 -ne $dataGitBlobSha1) {
            throw "Hugging Face Git blob SHA-1 mismatch. Expected $dataGitBlobSha1; received $downloadedGitBlobSha1."
        }
        $identityMethod = 'GIT_BLOB_SHA1_VERIFIED'
    }

    $knowledgeStoreFiles = @()
    $knowledgeStoreTotalBytes = 0L
    $knowledgeStoreStatus = 'INVENTORY_EMPTY_OR_PATH_MISSING'
    $knowledgeStoreWarning = $null
    $storeTreeLines = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', '-r', $resolvedRevision, '--', $knowledgeStorePath)
    $storeFiles = @($storeTreeLines | Where-Object { $_ -match '\bblob\b' -and $_ -match '\.zip$' })
    if ($storeFiles.Count -gt $MaximumKnowledgeStoreEntries) {
        throw "Knowledge-store inventory has $($storeFiles.Count) files; maximum permitted is $MaximumKnowledgeStoreEntries."
    }
    foreach ($line in $storeFiles) {
        if ($line -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
            throw "Malformed knowledge-store tree entry: $line"
        }
        $oid = $Matches[1]
        $relativePath = $Matches[2]
        $metadata = Get-LfsPointerMetadata -BlobOid $oid
        $knowledgeStoreTotalBytes += $metadata.ContentSize
        $knowledgeStoreFiles += [ordered]@{
            path = $relativePath
            git_blob_sha1 = $oid
            size_bytes = $metadata.ContentSize
            lfs_sha256 = $metadata.LfsSha256
            storage = if ($metadata.IsLfs) { 'GIT_LFS' } else { 'GIT_BLOB' }
        }
    }
    if ($knowledgeStoreFiles.Count -gt 0) {
        $knowledgeStoreStatus = 'INVENTORIED_NOT_DOWNLOADED'
    }

    $manifest = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-2025-DATASET-RECEIPT'
        schema_version = '1.1.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source_repository = $sourceRepo
        source_url = $sourceUrl
        source_revision = $resolvedRevision
        source_revision_mode = $revisionMode
        authentication_mode = 'HF_TOKEN_ENVIRONMENT'
        credential_value_stored = $false
        authentication_mode = 'HF_TOKEN_ENVIRONMENT'
        credential_value_stored = $false
        source_commit_verification = 'GIT_COMMIT_RESOLVED; FILE_GIT_BLOB_OR_LFS_SHA256_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED'
        source_path = $sourcePath
        split = 'test_2025'
        source_git_blob_sha1 = $dataGitBlobSha1
        downloaded_git_blob_sha1 = $downloadedGitBlobSha1
        source_lfs_sha256 = $dataBlobMetadata.LfsSha256
        file_identity_method = $identityMethod
        sha256 = $sha256
        size_bytes = $bytes.LongLength
        claim_count = $null
        claim_count_validation = 'NOT_TESTED_BY_DOWNLOADER; RUN_STRICT_JSONL_ADAPTER_VALIDATION'
        license = $license
        published_license = $publishedLicense
        published_license_match = $true
        license_metadata_url = "https://huggingface.co/api/datasets/$sourceRepo"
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
        source_citation = 'FEVER 8 Shared Task 2025 baseline download_data.sh; chenxwh/AVeriTeC dataset repository.'
    }
    $manifestJson = $manifest | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($tempManifest, $manifestJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    Move-Item -LiteralPath $tempData -Destination $targetFull
    $publishedData = $true
    Move-Item -LiteralPath $tempManifest -Destination $manifestPath
    $publishedManifest = $true

    [pscustomobject]@{
        Status = 'DOWNLOADED_AND_FILE_INTEGRITY_VERIFIED'
        SourceRevision = $resolvedRevision
        RevisionMode = $revisionMode
        Path = $targetFull
        Manifest = $manifestPath
        SHA256 = $sha256
        GitBlobSha1 = $downloadedGitBlobSha1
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
    if ($priorGitConfigCount) {
        $env:GIT_CONFIG_COUNT = $priorGitConfigCount
    }
    else {
        Remove-Item Env:GIT_CONFIG_COUNT -ErrorAction SilentlyContinue
    }
    [Environment]::SetEnvironmentVariable($gitConfigKeyName, $priorGitConfigKey)
    [Environment]::SetEnvironmentVariable($gitConfigValueName, $priorGitConfigValue)
    if ($priorGitConfigCount) {
        $env:GIT_CONFIG_COUNT = $priorGitConfigCount
    }
    else {
        Remove-Item Env:GIT_CONFIG_COUNT -ErrorAction SilentlyContinue
    }
    [Environment]::SetEnvironmentVariable($gitConfigKeyName, $priorGitConfigKey)
    [Environment]::SetEnvironmentVariable($gitConfigValueName, $priorGitConfigValue)
    if ($priorGitPrompt) {
        $env:GIT_TERMINAL_PROMPT = $priorGitPrompt
    }
    else {
        Remove-Item Env:GIT_TERMINAL_PROMPT -ErrorAction SilentlyContinue
    }
    if ($priorLfsSmudge) {
        $env:GIT_LFS_SKIP_SMUDGE = $priorLfsSmudge
    }
    else {
        Remove-Item Env:GIT_LFS_SKIP_SMUDGE -ErrorAction SilentlyContinue
    }
    foreach ($temporaryPath in @($tempData, $tempManifest)) {
        if (Test-Path -LiteralPath $temporaryPath) {
            Remove-Item -LiteralPath $temporaryPath -Force
        }
    }
    if (Test-Path -LiteralPath $tempRepo) {
        Remove-Item -LiteralPath $tempRepo -Recurse -Force
    }
}
) { $gitConfigIndex = [int]$priorGitConfigCount }
$gitConfigKeyName = "GIT_CONFIG_KEY_$gitConfigIndex"
$gitConfigValueName = "GIT_CONFIG_VALUE_$gitConfigIndex"
$priorGitConfigKey = [Environment]::GetEnvironmentVariable($gitConfigKeyName)
$priorGitConfigValue = [Environment]::GetEnvironmentVariable($gitConfigValueName)
$priorGitPrompt = $env:GIT_TERMINAL_PROMPT

function Invoke-GitChecked {
    param([string[]]$Arguments)
    $output = & $gitCommand.Source @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Git metadata command failed (exit $LASTEXITCODE): $($output -join [Environment]::NewLine)"
    }
    return @($output | ForEach-Object { [string]$_ })
}

function Get-LfsPointerMetadata {
    param([string]$BlobOid)
    $blobSizeText = (& $gitCommand.Source -C $tempRepo cat-file -s $BlobOid 2>&1)
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object size for $BlobOid"
    }
    $blobSize = [long]($blobSizeText | Select-Object -First 1)
    if ($blobSize -gt 4096) {
        return [pscustomobject]@{
            IsLfs = $false
            BlobSize = $blobSize
            LfsSha256 = $null
            ContentSize = $blobSize
        }
    }
    $blobText = (& $gitCommand.Source -C $tempRepo cat-file blob $BlobOid 2>&1) -join [Environment]::NewLine
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object $BlobOid"
    }
    if ($blobText -match '(?m)^version https://git-lfs.github.com/spec/v1$') {
        $shaMatch = [regex]::Match($blobText, '(?m)^oid sha256:([0-9a-f]{64})$')
        $sizeMatch = [regex]::Match($blobText, '(?m)^size ([0-9]+)$')
        if (-not $shaMatch.Success -or -not $sizeMatch.Success) {
            throw "Malformed Git LFS pointer for object $BlobOid"
        }
        return [pscustomobject]@{
            IsLfs = $true
            BlobSize = $blobSize
            LfsSha256 = $shaMatch.Groups[1].Value
            ContentSize = [long]$sizeMatch.Groups[1].Value
        }
    }
    return [pscustomobject]@{
        IsLfs = $false
        BlobSize = $blobSize
        LfsSha256 = $null
        ContentSize = $blobSize
    }
}

try {
    New-Item -ItemType Directory -Path $tempRepo -Force | Out-Null
    $env:GIT_LFS_SKIP_SMUDGE = '1'
    $env:GIT_TERMINAL_PROMPT = '0'
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'init', '--quiet') | Out-Null
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'remote', 'add', 'origin', $repoUrl) | Out-Null

    if ($Revision) {
        $fetchRef = $Revision
        $revisionMode = 'EXPLICIT_COMMIT_PIN'
    }
    else {
        $fetchRef = 'refs/heads/main'
        $revisionMode = 'MAIN_BRANCH_RESOLVED_TO_COMMIT_WITHIN_THIS_RUN'
    }

    $fetchOutput = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'fetch', '--depth=1', '--filter=blob:none', 'origin', $fetchRef)
    $resolvedRevision = (& $gitCommand.Source -C $tempRepo rev-parse FETCH_HEAD 2>&1 | Select-Object -First 1)
    if ($LASTEXITCODE -ne 0 -or [string]$resolvedRevision -notmatch '^[0-9a-f]{40}$') {
        throw "Could not resolve a full 40-character Hugging Face commit: $resolvedRevision"
    }
    $resolvedRevision = [string]$resolvedRevision

    $dataTreeLine = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', $resolvedRevision, '--', $sourcePath) |
        Where-Object { $_ -match '\bblob\b' } | Select-Object -First 1
    if (-not $dataTreeLine -or $dataTreeLine -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
        throw "Pinned Hugging Face commit $resolvedRevision does not contain $sourcePath"
    }
    $dataGitBlobSha1 = $Matches[1]
    $dataBlobMetadata = Get-LfsPointerMetadata -BlobOid $dataGitBlobSha1
    if ($dataBlobMetadata.ContentSize -le 0 -or $dataBlobMetadata.ContentSize -gt $MaximumBytes) {
        throw "Blind test file size is outside the permitted range: $($dataBlobMetadata.ContentSize) bytes (maximum $MaximumBytes)."
    }

    $rawUri = "https://huggingface.co/$sourceRepo/resolve/$resolvedRevision/$sourcePath?download=true"
    try {
        Invoke-WebRequest -Uri $rawUri -OutFile $tempData -TimeoutSec 600 -MaximumRedirection 5 -Headers $headers
    }
    catch {
        $status = 0
        try { $status = [int]$_.Exception.Response.StatusCode } catch { }
        if ($status -in 401, 403) {
            throw "Hugging Face denied blind-test download (HTTP $status). Confirm dataset access and the read-only HF_TOKEN secret; credential values are never logged."
        }
        throw "Hugging Face blind-test download failed (HTTP $status); response body suppressed."
    }

    $bytes = [System.IO.File]::ReadAllBytes($tempData)
    if ($bytes.LongLength -ne $dataBlobMetadata.ContentSize) {
        throw "Downloaded byte count mismatch. Expected $($dataBlobMetadata.ContentSize); received $($bytes.LongLength)."
    }

    $sha256 = (Get-FileHash -LiteralPath $tempData -Algorithm SHA256).Hash.ToLowerInvariant()
    $gitHeaderText = "blob $($bytes.LongLength)" + [char]0
    $gitHeader = [System.Text.Encoding]::UTF8.GetBytes($gitHeaderText)
    $gitPayload = [byte[]]::new($gitHeader.Length + $bytes.Length)
    [System.Buffer]::BlockCopy($gitHeader, 0, $gitPayload, 0, $gitHeader.Length)
    [System.Buffer]::BlockCopy($bytes, 0, $gitPayload, $gitHeader.Length, $bytes.Length)
    $downloadedGitBlobSha1 = [System.Convert]::ToHexString([System.Security.Cryptography.SHA1]::HashData($gitPayload)).ToLowerInvariant()

    if ($dataBlobMetadata.IsLfs) {
        if ($sha256 -ne $dataBlobMetadata.LfsSha256) {
            throw "Hugging Face LFS SHA-256 mismatch. Expected $($dataBlobMetadata.LfsSha256); received $sha256."
        }
        $identityMethod = 'GIT_LFS_POINTER_AND_CONTENT_SHA256_VERIFIED'
    }
    else {
        if ($downloadedGitBlobSha1 -ne $dataGitBlobSha1) {
            throw "Hugging Face Git blob SHA-1 mismatch. Expected $dataGitBlobSha1; received $downloadedGitBlobSha1."
        }
        $identityMethod = 'GIT_BLOB_SHA1_VERIFIED'
    }

    $knowledgeStoreFiles = @()
    $knowledgeStoreTotalBytes = 0L
    $knowledgeStoreStatus = 'INVENTORY_EMPTY_OR_PATH_MISSING'
    $knowledgeStoreWarning = $null
    $storeTreeLines = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', '-r', $resolvedRevision, '--', $knowledgeStorePath)
    $storeFiles = @($storeTreeLines | Where-Object { $_ -match '\bblob\b' -and $_ -match '\.zip$' })
    if ($storeFiles.Count -gt $MaximumKnowledgeStoreEntries) {
        throw "Knowledge-store inventory has $($storeFiles.Count) files; maximum permitted is $MaximumKnowledgeStoreEntries."
    }
    foreach ($line in $storeFiles) {
        if ($line -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
            throw "Malformed knowledge-store tree entry: $line"
        }
        $oid = $Matches[1]
        $relativePath = $Matches[2]
        $metadata = Get-LfsPointerMetadata -BlobOid $oid
        $knowledgeStoreTotalBytes += $metadata.ContentSize
        $knowledgeStoreFiles += [ordered]@{
            path = $relativePath
            git_blob_sha1 = $oid
            size_bytes = $metadata.ContentSize
            lfs_sha256 = $metadata.LfsSha256
            storage = if ($metadata.IsLfs) { 'GIT_LFS' } else { 'GIT_BLOB' }
        }
    }
    if ($knowledgeStoreFiles.Count -gt 0) {
        $knowledgeStoreStatus = 'INVENTORIED_NOT_DOWNLOADED'
    }

    $manifest = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-2025-DATASET-RECEIPT'
        schema_version = '1.1.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source_repository = $sourceRepo
        source_url = $sourceUrl
        source_revision = $resolvedRevision
        source_revision_mode = $revisionMode
        source_commit_verification = 'GIT_COMMIT_RESOLVED; FILE_GIT_BLOB_OR_LFS_SHA256_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED'
        source_path = $sourcePath
        split = 'test_2025'
        source_git_blob_sha1 = $dataGitBlobSha1
        downloaded_git_blob_sha1 = $downloadedGitBlobSha1
        source_lfs_sha256 = $dataBlobMetadata.LfsSha256
        file_identity_method = $identityMethod
        sha256 = $sha256
        size_bytes = $bytes.LongLength
        claim_count = $null
        claim_count_validation = 'NOT_TESTED_BY_DOWNLOADER; RUN_STRICT_JSONL_ADAPTER_VALIDATION'
        license = $license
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
        source_citation = 'FEVER 8 Shared Task 2025 baseline download_data.sh; chenxwh/AVeriTeC dataset repository.'
    }
    $manifestJson = $manifest | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($tempManifest, $manifestJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    Move-Item -LiteralPath $tempData -Destination $targetFull
    $publishedData = $true
    Move-Item -LiteralPath $tempManifest -Destination $manifestPath
    $publishedManifest = $true

    [pscustomobject]@{
        Status = 'DOWNLOADED_AND_FILE_INTEGRITY_VERIFIED'
        SourceRevision = $resolvedRevision
        RevisionMode = $revisionMode
        Path = $targetFull
        Manifest = $manifestPath
        SHA256 = $sha256
        GitBlobSha1 = $downloadedGitBlobSha1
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
    if ($priorGitPrompt) {
        $env:GIT_TERMINAL_PROMPT = $priorGitPrompt
    }
    else {
        Remove-Item Env:GIT_TERMINAL_PROMPT -ErrorAction SilentlyContinue
    }
    if ($priorLfsSmudge) {
        $env:GIT_LFS_SKIP_SMUDGE = $priorLfsSmudge
    }
    else {
        Remove-Item Env:GIT_LFS_SKIP_SMUDGE -ErrorAction SilentlyContinue
    }
    foreach ($temporaryPath in @($tempData, $tempManifest)) {
        if (Test-Path -LiteralPath $temporaryPath) {
            Remove-Item -LiteralPath $temporaryPath -Force
        }
    }
    if (Test-Path -LiteralPath $tempRepo) {
        Remove-Item -LiteralPath $tempRepo -Recurse -Force
    }
}
) { $gitConfigIndex = [int]$priorGitConfigCount }
$gitConfigKeyName = "GIT_CONFIG_KEY_$gitConfigIndex"
$gitConfigValueName = "GIT_CONFIG_VALUE_$gitConfigIndex"
$priorGitConfigKey = [Environment]::GetEnvironmentVariable($gitConfigKeyName)
$priorGitConfigValue = [Environment]::GetEnvironmentVariable($gitConfigValueName)
$priorGitConfigCount = $env:GIT_CONFIG_COUNT
$gitConfigIndex = 0
if ($priorGitConfigCount -match '^\d+$priorGitPrompt = $env:GIT_TERMINAL_PROMPT

function Invoke-GitChecked {
    param([string[]]$Arguments)
    $output = & $gitCommand.Source @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Git metadata command failed (exit $LASTEXITCODE): $($output -join [Environment]::NewLine)"
    }
    return @($output | ForEach-Object { [string]$_ })
}

function Get-LfsPointerMetadata {
    param([string]$BlobOid)
    $blobSizeText = (& $gitCommand.Source -C $tempRepo cat-file -s $BlobOid 2>&1)
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object size for $BlobOid"
    }
    $blobSize = [long]($blobSizeText | Select-Object -First 1)
    if ($blobSize -gt 4096) {
        return [pscustomobject]@{
            IsLfs = $false
            BlobSize = $blobSize
            LfsSha256 = $null
            ContentSize = $blobSize
        }
    }
    $blobText = (& $gitCommand.Source -C $tempRepo cat-file blob $BlobOid 2>&1) -join [Environment]::NewLine
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object $BlobOid"
    }
    if ($blobText -match '(?m)^version https://git-lfs.github.com/spec/v1$') {
        $shaMatch = [regex]::Match($blobText, '(?m)^oid sha256:([0-9a-f]{64})$')
        $sizeMatch = [regex]::Match($blobText, '(?m)^size ([0-9]+)$')
        if (-not $shaMatch.Success -or -not $sizeMatch.Success) {
            throw "Malformed Git LFS pointer for object $BlobOid"
        }
        return [pscustomobject]@{
            IsLfs = $true
            BlobSize = $blobSize
            LfsSha256 = $shaMatch.Groups[1].Value
            ContentSize = [long]$sizeMatch.Groups[1].Value
        }
    }
    return [pscustomobject]@{
        IsLfs = $false
        BlobSize = $blobSize
        LfsSha256 = $null
        ContentSize = $blobSize
    }
}

try {
    $repoInfo = Invoke-RestMethod -Uri "https://huggingface.co/api/datasets/$sourceRepo" -TimeoutSec 45 -Headers @{
        'User-Agent' = $userAgent
    }
    $publishedLicense = [string]$repoInfo.cardData.license
    if ($publishedLicense.ToLowerInvariant() -ne 'cc-by-nc-4.0') {
        throw "Published Hugging Face license metadata must be cc-by-nc-4.0; received '$publishedLicense'."
    }

    New-Item -ItemType Directory -Path $tempRepo -Force | Out-Null
    $env:GIT_LFS_SKIP_SMUDGE = '1'
    $env:GIT_TERMINAL_PROMPT = '0'
    [Environment]::SetEnvironmentVariable($gitConfigKeyName, 'http.extraheader')
    [Environment]::SetEnvironmentVariable($gitConfigValueName, "AUTHORIZATION: Bearer $hfToken")
    $env:GIT_CONFIG_COUNT = [string]($gitConfigIndex + 1)
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'init', '--quiet') | Out-Null
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'remote', 'add', 'origin', $repoUrl) | Out-Null

    if ($Revision) {
        $fetchRef = $Revision
        $revisionMode = 'EXPLICIT_COMMIT_PIN'
    }
    else {
        $fetchRef = 'refs/heads/main'
        $revisionMode = 'MAIN_BRANCH_RESOLVED_TO_COMMIT_WITHIN_THIS_RUN'
    }

    $fetchOutput = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'fetch', '--depth=1', '--filter=blob:none', 'origin', $fetchRef)
    $resolvedRevision = (& $gitCommand.Source -C $tempRepo rev-parse FETCH_HEAD 2>&1 | Select-Object -First 1)
    if ($LASTEXITCODE -ne 0 -or [string]$resolvedRevision -notmatch '^[0-9a-f]{40}$') {
        throw "Could not resolve a full 40-character Hugging Face commit: $resolvedRevision"
    }
    $resolvedRevision = [string]$resolvedRevision

    $dataTreeLine = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', $resolvedRevision, '--', $sourcePath) |
        Where-Object { $_ -match '\bblob\b' } | Select-Object -First 1
    if (-not $dataTreeLine -or $dataTreeLine -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
        throw "Pinned Hugging Face commit $resolvedRevision does not contain $sourcePath"
    }
    $dataGitBlobSha1 = $Matches[1]
    $dataBlobMetadata = Get-LfsPointerMetadata -BlobOid $dataGitBlobSha1
    if ($dataBlobMetadata.ContentSize -le 0 -or $dataBlobMetadata.ContentSize -gt $MaximumBytes) {
        throw "Blind test file size is outside the permitted range: $($dataBlobMetadata.ContentSize) bytes (maximum $MaximumBytes)."
    }

    $rawUri = "https://huggingface.co/$sourceRepo/resolve/$resolvedRevision/$sourcePath?download=true"
    try {
        Invoke-WebRequest -Uri $rawUri -OutFile $tempData -TimeoutSec 600 -MaximumRedirection 5 -Headers $headers
    }
    catch {
        $status = 0
        try { $status = [int]$_.Exception.Response.StatusCode } catch { }
        if ($status -in 401, 403) {
            throw "Hugging Face denied blind-test download (HTTP $status). Confirm dataset access and the read-only HF_TOKEN secret; credential values are never logged."
        }
        throw "Hugging Face blind-test download failed (HTTP $status); response body suppressed."
    }

    $bytes = [System.IO.File]::ReadAllBytes($tempData)
    if ($bytes.LongLength -ne $dataBlobMetadata.ContentSize) {
        throw "Downloaded byte count mismatch. Expected $($dataBlobMetadata.ContentSize); received $($bytes.LongLength)."
    }

    $sha256 = (Get-FileHash -LiteralPath $tempData -Algorithm SHA256).Hash.ToLowerInvariant()
    $gitHeaderText = "blob $($bytes.LongLength)" + [char]0
    $gitHeader = [System.Text.Encoding]::UTF8.GetBytes($gitHeaderText)
    $gitPayload = [byte[]]::new($gitHeader.Length + $bytes.Length)
    [System.Buffer]::BlockCopy($gitHeader, 0, $gitPayload, 0, $gitHeader.Length)
    [System.Buffer]::BlockCopy($bytes, 0, $gitPayload, $gitHeader.Length, $bytes.Length)
    $downloadedGitBlobSha1 = [System.Convert]::ToHexString([System.Security.Cryptography.SHA1]::HashData($gitPayload)).ToLowerInvariant()

    if ($dataBlobMetadata.IsLfs) {
        if ($sha256 -ne $dataBlobMetadata.LfsSha256) {
            throw "Hugging Face LFS SHA-256 mismatch. Expected $($dataBlobMetadata.LfsSha256); received $sha256."
        }
        $identityMethod = 'GIT_LFS_POINTER_AND_CONTENT_SHA256_VERIFIED'
    }
    else {
        if ($downloadedGitBlobSha1 -ne $dataGitBlobSha1) {
            throw "Hugging Face Git blob SHA-1 mismatch. Expected $dataGitBlobSha1; received $downloadedGitBlobSha1."
        }
        $identityMethod = 'GIT_BLOB_SHA1_VERIFIED'
    }

    $knowledgeStoreFiles = @()
    $knowledgeStoreTotalBytes = 0L
    $knowledgeStoreStatus = 'INVENTORY_EMPTY_OR_PATH_MISSING'
    $knowledgeStoreWarning = $null
    $storeTreeLines = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', '-r', $resolvedRevision, '--', $knowledgeStorePath)
    $storeFiles = @($storeTreeLines | Where-Object { $_ -match '\bblob\b' -and $_ -match '\.zip$' })
    if ($storeFiles.Count -gt $MaximumKnowledgeStoreEntries) {
        throw "Knowledge-store inventory has $($storeFiles.Count) files; maximum permitted is $MaximumKnowledgeStoreEntries."
    }
    foreach ($line in $storeFiles) {
        if ($line -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
            throw "Malformed knowledge-store tree entry: $line"
        }
        $oid = $Matches[1]
        $relativePath = $Matches[2]
        $metadata = Get-LfsPointerMetadata -BlobOid $oid
        $knowledgeStoreTotalBytes += $metadata.ContentSize
        $knowledgeStoreFiles += [ordered]@{
            path = $relativePath
            git_blob_sha1 = $oid
            size_bytes = $metadata.ContentSize
            lfs_sha256 = $metadata.LfsSha256
            storage = if ($metadata.IsLfs) { 'GIT_LFS' } else { 'GIT_BLOB' }
        }
    }
    if ($knowledgeStoreFiles.Count -gt 0) {
        $knowledgeStoreStatus = 'INVENTORIED_NOT_DOWNLOADED'
    }

    $manifest = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-2025-DATASET-RECEIPT'
        schema_version = '1.1.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source_repository = $sourceRepo
        source_url = $sourceUrl
        source_revision = $resolvedRevision
        source_revision_mode = $revisionMode
        authentication_mode = 'HF_TOKEN_ENVIRONMENT'
        credential_value_stored = $false
        source_commit_verification = 'GIT_COMMIT_RESOLVED; FILE_GIT_BLOB_OR_LFS_SHA256_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED'
        source_path = $sourcePath
        split = 'test_2025'
        source_git_blob_sha1 = $dataGitBlobSha1
        downloaded_git_blob_sha1 = $downloadedGitBlobSha1
        source_lfs_sha256 = $dataBlobMetadata.LfsSha256
        file_identity_method = $identityMethod
        sha256 = $sha256
        size_bytes = $bytes.LongLength
        claim_count = $null
        claim_count_validation = 'NOT_TESTED_BY_DOWNLOADER; RUN_STRICT_JSONL_ADAPTER_VALIDATION'
        license = $license
        published_license = $publishedLicense
        published_license_match = $true
        license_metadata_url = "https://huggingface.co/api/datasets/$sourceRepo"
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
        source_citation = 'FEVER 8 Shared Task 2025 baseline download_data.sh; chenxwh/AVeriTeC dataset repository.'
    }
    $manifestJson = $manifest | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($tempManifest, $manifestJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    Move-Item -LiteralPath $tempData -Destination $targetFull
    $publishedData = $true
    Move-Item -LiteralPath $tempManifest -Destination $manifestPath
    $publishedManifest = $true

    [pscustomobject]@{
        Status = 'DOWNLOADED_AND_FILE_INTEGRITY_VERIFIED'
        SourceRevision = $resolvedRevision
        RevisionMode = $revisionMode
        Path = $targetFull
        Manifest = $manifestPath
        SHA256 = $sha256
        GitBlobSha1 = $downloadedGitBlobSha1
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
    if ($priorGitConfigCount) {
        $env:GIT_CONFIG_COUNT = $priorGitConfigCount
    }
    else {
        Remove-Item Env:GIT_CONFIG_COUNT -ErrorAction SilentlyContinue
    }
    [Environment]::SetEnvironmentVariable($gitConfigKeyName, $priorGitConfigKey)
    [Environment]::SetEnvironmentVariable($gitConfigValueName, $priorGitConfigValue)
    if ($priorGitPrompt) {
        $env:GIT_TERMINAL_PROMPT = $priorGitPrompt
    }
    else {
        Remove-Item Env:GIT_TERMINAL_PROMPT -ErrorAction SilentlyContinue
    }
    if ($priorLfsSmudge) {
        $env:GIT_LFS_SKIP_SMUDGE = $priorLfsSmudge
    }
    else {
        Remove-Item Env:GIT_LFS_SKIP_SMUDGE -ErrorAction SilentlyContinue
    }
    foreach ($temporaryPath in @($tempData, $tempManifest)) {
        if (Test-Path -LiteralPath $temporaryPath) {
            Remove-Item -LiteralPath $temporaryPath -Force
        }
    }
    if (Test-Path -LiteralPath $tempRepo) {
        Remove-Item -LiteralPath $tempRepo -Recurse -Force
    }
}
) { $gitConfigIndex = [int]$priorGitConfigCount }
$gitConfigKeyName = "GIT_CONFIG_KEY_$gitConfigIndex"
$gitConfigValueName = "GIT_CONFIG_VALUE_$gitConfigIndex"
$priorGitConfigKey = [Environment]::GetEnvironmentVariable($gitConfigKeyName)
$priorGitConfigValue = [Environment]::GetEnvironmentVariable($gitConfigValueName)
$priorGitPrompt = $env:GIT_TERMINAL_PROMPT

function Invoke-GitChecked {
    param([string[]]$Arguments)
    $output = & $gitCommand.Source @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Git metadata command failed (exit $LASTEXITCODE): $($output -join [Environment]::NewLine)"
    }
    return @($output | ForEach-Object { [string]$_ })
}

function Get-LfsPointerMetadata {
    param([string]$BlobOid)
    $blobSizeText = (& $gitCommand.Source -C $tempRepo cat-file -s $BlobOid 2>&1)
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object size for $BlobOid"
    }
    $blobSize = [long]($blobSizeText | Select-Object -First 1)
    if ($blobSize -gt 4096) {
        return [pscustomobject]@{
            IsLfs = $false
            BlobSize = $blobSize
            LfsSha256 = $null
            ContentSize = $blobSize
        }
    }
    $blobText = (& $gitCommand.Source -C $tempRepo cat-file blob $BlobOid 2>&1) -join [Environment]::NewLine
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to read Git object $BlobOid"
    }
    if ($blobText -match '(?m)^version https://git-lfs.github.com/spec/v1$') {
        $shaMatch = [regex]::Match($blobText, '(?m)^oid sha256:([0-9a-f]{64})$')
        $sizeMatch = [regex]::Match($blobText, '(?m)^size ([0-9]+)$')
        if (-not $shaMatch.Success -or -not $sizeMatch.Success) {
            throw "Malformed Git LFS pointer for object $BlobOid"
        }
        return [pscustomobject]@{
            IsLfs = $true
            BlobSize = $blobSize
            LfsSha256 = $shaMatch.Groups[1].Value
            ContentSize = [long]$sizeMatch.Groups[1].Value
        }
    }
    return [pscustomobject]@{
        IsLfs = $false
        BlobSize = $blobSize
        LfsSha256 = $null
        ContentSize = $blobSize
    }
}

try {
    New-Item -ItemType Directory -Path $tempRepo -Force | Out-Null
    $env:GIT_LFS_SKIP_SMUDGE = '1'
    $env:GIT_TERMINAL_PROMPT = '0'
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'init', '--quiet') | Out-Null
    Invoke-GitChecked -Arguments @('-C', $tempRepo, 'remote', 'add', 'origin', $repoUrl) | Out-Null

    if ($Revision) {
        $fetchRef = $Revision
        $revisionMode = 'EXPLICIT_COMMIT_PIN'
    }
    else {
        $fetchRef = 'refs/heads/main'
        $revisionMode = 'MAIN_BRANCH_RESOLVED_TO_COMMIT_WITHIN_THIS_RUN'
    }

    $fetchOutput = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'fetch', '--depth=1', '--filter=blob:none', 'origin', $fetchRef)
    $resolvedRevision = (& $gitCommand.Source -C $tempRepo rev-parse FETCH_HEAD 2>&1 | Select-Object -First 1)
    if ($LASTEXITCODE -ne 0 -or [string]$resolvedRevision -notmatch '^[0-9a-f]{40}$') {
        throw "Could not resolve a full 40-character Hugging Face commit: $resolvedRevision"
    }
    $resolvedRevision = [string]$resolvedRevision

    $dataTreeLine = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', $resolvedRevision, '--', $sourcePath) |
        Where-Object { $_ -match '\bblob\b' } | Select-Object -First 1
    if (-not $dataTreeLine -or $dataTreeLine -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
        throw "Pinned Hugging Face commit $resolvedRevision does not contain $sourcePath"
    }
    $dataGitBlobSha1 = $Matches[1]
    $dataBlobMetadata = Get-LfsPointerMetadata -BlobOid $dataGitBlobSha1
    if ($dataBlobMetadata.ContentSize -le 0 -or $dataBlobMetadata.ContentSize -gt $MaximumBytes) {
        throw "Blind test file size is outside the permitted range: $($dataBlobMetadata.ContentSize) bytes (maximum $MaximumBytes)."
    }

    $rawUri = "https://huggingface.co/$sourceRepo/resolve/$resolvedRevision/$sourcePath?download=true"
    Invoke-WebRequest -Uri $rawUri -OutFile $tempData -TimeoutSec 600 -MaximumRedirection 5 -Headers @{
        'User-Agent' = $userAgent
    }

    $bytes = [System.IO.File]::ReadAllBytes($tempData)
    if ($bytes.LongLength -ne $dataBlobMetadata.ContentSize) {
        throw "Downloaded byte count mismatch. Expected $($dataBlobMetadata.ContentSize); received $($bytes.LongLength)."
    }

    $sha256 = (Get-FileHash -LiteralPath $tempData -Algorithm SHA256).Hash.ToLowerInvariant()
    $gitHeaderText = "blob $($bytes.LongLength)" + [char]0
    $gitHeader = [System.Text.Encoding]::UTF8.GetBytes($gitHeaderText)
    $gitPayload = [byte[]]::new($gitHeader.Length + $bytes.Length)
    [System.Buffer]::BlockCopy($gitHeader, 0, $gitPayload, 0, $gitHeader.Length)
    [System.Buffer]::BlockCopy($bytes, 0, $gitPayload, $gitHeader.Length, $bytes.Length)
    $downloadedGitBlobSha1 = [System.Convert]::ToHexString([System.Security.Cryptography.SHA1]::HashData($gitPayload)).ToLowerInvariant()

    if ($dataBlobMetadata.IsLfs) {
        if ($sha256 -ne $dataBlobMetadata.LfsSha256) {
            throw "Hugging Face LFS SHA-256 mismatch. Expected $($dataBlobMetadata.LfsSha256); received $sha256."
        }
        $identityMethod = 'GIT_LFS_POINTER_AND_CONTENT_SHA256_VERIFIED'
    }
    else {
        if ($downloadedGitBlobSha1 -ne $dataGitBlobSha1) {
            throw "Hugging Face Git blob SHA-1 mismatch. Expected $dataGitBlobSha1; received $downloadedGitBlobSha1."
        }
        $identityMethod = 'GIT_BLOB_SHA1_VERIFIED'
    }

    $knowledgeStoreFiles = @()
    $knowledgeStoreTotalBytes = 0L
    $knowledgeStoreStatus = 'INVENTORY_EMPTY_OR_PATH_MISSING'
    $knowledgeStoreWarning = $null
    $storeTreeLines = Invoke-GitChecked -Arguments @('-C', $tempRepo, 'ls-tree', '-r', $resolvedRevision, '--', $knowledgeStorePath)
    $storeFiles = @($storeTreeLines | Where-Object { $_ -match '\bblob\b' -and $_ -match '\.zip$' })
    if ($storeFiles.Count -gt $MaximumKnowledgeStoreEntries) {
        throw "Knowledge-store inventory has $($storeFiles.Count) files; maximum permitted is $MaximumKnowledgeStoreEntries."
    }
    foreach ($line in $storeFiles) {
        if ($line -notmatch '^\d+\s+blob\s+([0-9a-f]{40})\t(.+)$') {
            throw "Malformed knowledge-store tree entry: $line"
        }
        $oid = $Matches[1]
        $relativePath = $Matches[2]
        $metadata = Get-LfsPointerMetadata -BlobOid $oid
        $knowledgeStoreTotalBytes += $metadata.ContentSize
        $knowledgeStoreFiles += [ordered]@{
            path = $relativePath
            git_blob_sha1 = $oid
            size_bytes = $metadata.ContentSize
            lfs_sha256 = $metadata.LfsSha256
            storage = if ($metadata.IsLfs) { 'GIT_LFS' } else { 'GIT_BLOB' }
        }
    }
    if ($knowledgeStoreFiles.Count -gt 0) {
        $knowledgeStoreStatus = 'INVENTORIED_NOT_DOWNLOADED'
    }

    $manifest = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-2025-DATASET-RECEIPT'
        schema_version = '1.1.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source_repository = $sourceRepo
        source_url = $sourceUrl
        source_revision = $resolvedRevision
        source_revision_mode = $revisionMode
        source_commit_verification = 'GIT_COMMIT_RESOLVED; FILE_GIT_BLOB_OR_LFS_SHA256_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED'
        source_path = $sourcePath
        split = 'test_2025'
        source_git_blob_sha1 = $dataGitBlobSha1
        downloaded_git_blob_sha1 = $downloadedGitBlobSha1
        source_lfs_sha256 = $dataBlobMetadata.LfsSha256
        file_identity_method = $identityMethod
        sha256 = $sha256
        size_bytes = $bytes.LongLength
        claim_count = $null
        claim_count_validation = 'NOT_TESTED_BY_DOWNLOADER; RUN_STRICT_JSONL_ADAPTER_VALIDATION'
        license = $license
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
        source_citation = 'FEVER 8 Shared Task 2025 AVeriTeC test data mirror; official task instructions and baseline download_data.sh.'
    }
    $manifestJson = $manifest | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($tempManifest, $manifestJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    Move-Item -LiteralPath $tempData -Destination $targetFull
    $publishedData = $true
    Move-Item -LiteralPath $tempManifest -Destination $manifestPath
    $publishedManifest = $true

    [pscustomobject]@{
        Status = 'DOWNLOADED_AND_FILE_INTEGRITY_VERIFIED'
        SourceRevision = $resolvedRevision
        RevisionMode = $revisionMode
        Path = $targetFull
        Manifest = $manifestPath
        SHA256 = $sha256
        GitBlobSha1 = $downloadedGitBlobSha1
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
    if ($priorGitPrompt) {
        $env:GIT_TERMINAL_PROMPT = $priorGitPrompt
    }
    else {
        Remove-Item Env:GIT_TERMINAL_PROMPT -ErrorAction SilentlyContinue
    }
    if ($priorLfsSmudge) {
        $env:GIT_LFS_SKIP_SMUDGE = $priorLfsSmudge
    }
    else {
        Remove-Item Env:GIT_LFS_SKIP_SMUDGE -ErrorAction SilentlyContinue
    }
    foreach ($temporaryPath in @($tempData, $tempManifest)) {
        if (Test-Path -LiteralPath $temporaryPath) {
            Remove-Item -LiteralPath $temporaryPath -Force
        }
    }
    if (Test-Path -LiteralPath $tempRepo) {
        Remove-Item -LiteralPath $tempRepo -Recurse -Force
    }
}
