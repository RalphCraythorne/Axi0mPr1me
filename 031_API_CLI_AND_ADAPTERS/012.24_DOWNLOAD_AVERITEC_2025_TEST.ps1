# FILE ID: 012.24
# CANONICAL PATH: 031_API_CLI_AND_ADAPTERS/012.24_DOWNLOAD_AVERITEC_2025_TEST.ps1
# OWNER: Item 012 — item/012-input-reasoning-workbench
# PURPOSE: List the official FEVER 2025 AVeriTeC Drive folder and optionally download only its blind-test JSON/JSONL file.
# AUTHORITY: Item 003.01 MSSV V2.0.0; Items 002.02–002.04; Item 006.07 Stage H.
# SPECIFICATION AUTHORITY: Item003.01 MSSV V2.0.0
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0035; REQ-0045; REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-AVERITEC-2025-DATASET-DOWNLOADER — Item012; external blind-test data acquisition only; no claim-verdict authority
# IMPLEMENTATION_SCOPE: DATA_ACQUISITION_ONLY; official Drive folder listing and optional single-file download; no inference, knowledge-store download, production writes or VERIFIED1 promotion
# INPUTS/OUTPUTS: Official FEVER 2025 Google Drive folder, destination outside repository, folder listing and sidecar receipt.
# SECURITY: Uses pinned gdown 7.0.1 CLI supplied by the isolated workflow; no credentials, remote script execution, archive extraction or repository writes.
# RIGHTS: CC BY-NC 4.0 non-commercial acceptance required. Owner separately asserts additional permission; permission instrument is not included or independently inspected.
# POWERSHELL: 7+
# CREATED: 2026-12-29; Africa/Johannesburg.
# VALIDATION: Parser, WhatIf, folder listing, exact test-file selection, download hash and strict JSONL validation required on Windows. Ubuntu: NOT_SUPPORTED by owner decision, not tested.
[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'Medium')]
param(
    [Parameter(Mandatory)]
    [string]$Destination,

    [Parameter(Mandatory)]
    [switch]$AcceptNonCommercialLicense,

    [Parameter(Mandatory, ParameterSetName = 'List')]
    [switch]$ListOnly,

    [Parameter(Mandatory, ParameterSetName = 'Download')]
    [switch]$Download,

    [Parameter(ParameterSetName = 'Download')]
    [ValidatePattern('^[A-Za-z0-9_-]{10,}$')]
    [string]$FileId,

    [ValidateRange(1, 536870912)]
    [long]$MaximumBytes = 52428800
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not $AcceptNonCommercialLicense) {
    throw 'AVeriTeC data is restricted to non-commercial use under CC BY-NC 4.0 absent a separately verified permission instrument.'
}

$folderId = '1DzcJogH3592Ibv19uFWUI84FpbL7NCcC'
$folderUrl = "https://drive.google.com/drive/folders/$folderId"
$license = 'CC-BY-NC-4.0'
$requiredGdownVersion = '7.0.1'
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
    throw "Refusing to overwrite dataset destination: $targetFull"
}
$manifestPath = "$targetFull.manifest.json"
$listingPath = "$targetFull.folder-listing.json"
foreach ($pathToCheck in @($manifestPath, $listingPath)) {
    if (Test-Path -LiteralPath $pathToCheck) {
        throw "Refusing to overwrite existing receipt/listing: $pathToCheck"
    }
}

$action = if ($PSCmdlet.ParameterSetName -eq 'List') { 'List official FEVER 2025 Drive folder contents without downloading data' } else { 'Download exactly one selected FEVER 2025 blind-test JSON/JSONL file' }
if (-not $PSCmdlet.ShouldProcess($targetFull, $action)) {
    return
}

$gdown = Get-Command gdown -ErrorAction Stop
$versionOutput = & $gdown.Source --version
if ($LASTEXITCODE -ne 0 -or (($versionOutput -join ' ') -notmatch [regex]::Escape($requiredGdownVersion))) {
    throw "gdown $requiredGdownVersion is required; received: $($versionOutput -join ' ')"
}

$tempListing = Join-Path $resolvedParent ('.averitec-2025-folder-' + [guid]::NewGuid().ToString('N') + '.json.tmp')
$tempData = Join-Path $resolvedParent ('.averitec-2025-' + [guid]::NewGuid().ToString('N') + '.download.tmp')
$tempManifest = "$tempListing.manifest.tmp"
$publishedData = $false
$publishedListing = $false
$publishedManifest = $false

try {
    $listingOutput = & $gdown.Source $folderUrl --json --quiet
    if ($LASTEXITCODE -ne 0) {
        throw "gdown folder listing failed with exit code $LASTEXITCODE."
    }
    $listingText = ($listingOutput -join [Environment]::NewLine).Trim()
    if ([string]::IsNullOrWhiteSpace($listingText)) {
        throw 'gdown returned an empty Drive folder listing.'
    }
    $rawItems = @($listingText | ConvertFrom-Json)
    if ($rawItems.Count -eq 0) {
        throw 'The official FEVER 2025 Drive folder contains no visible files.'
    }

    $items = @($rawItems | ForEach-Object {
        $itemUrl = [string]$_.url
        $itemPath = [string]$_.path
        $itemId = $null
        if ($itemUrl -match '[?&]id=([^&]+)') {
            $itemId = [uri]::UnescapeDataString($Matches[1])
        }
        elseif ($itemUrl -match '/d/([^/?]+)') {
            $itemId = $Matches[1]
        }
        [ordered]@{
            path = $itemPath
            url = $itemUrl
            file_id = $itemId
            extension = [System.IO.Path]::GetExtension($itemPath).ToLowerInvariant()
            classification = if ([System.IO.Path]::GetExtension($itemPath).ToLowerInvariant() -in @('.jsonl', '.json')) { 'JSON_CANDIDATE' } elseif ($itemPath -match '(?i)knowledge|document|corpus|store|zip|tar') { 'KNOWLEDGE_STORE_OR_ARCHIVE_CANDIDATE' } else { 'OTHER' }
        }
    })

    $candidates = @($items | Where-Object {
        $_.classification -eq 'JSON_CANDIDATE' -and $_.path -match '(?i)test|claim|averitec'
    })

    $selected = $null
    if ($PSCmdlet.ParameterSetName -eq 'Download') {
        if ($FileId) {
            $selected = $items | Where-Object { $_.file_id -eq $FileId } | Select-Object -First 1
            if (-not $selected) {
                throw "Requested Drive file ID was not present in the official folder listing: $FileId"
            }
            if ($selected.extension -notin @('.jsonl', '.json')) {
                throw "Refusing to download non-JSON test data: $($selected.path)"
            }
        }
        else {
            if ($candidates.Count -ne 1) {
                $candidateNames = ($candidates | ForEach-Object { "$($_.path) [$($_.file_id)]" }) -join '; '
                throw "Expected exactly one test JSON/JSONL candidate; found $($candidates.Count): $candidateNames. Run -ListOnly and select an exact FileId."
            }
            $selected = $candidates[0]
        }
        if (-not $selected.file_id) {
            throw "Selected Drive item has no extractable file ID: $($selected.path)"
        }

        $downloadUrl = "https://drive.google.com/uc?id=$($selected.file_id)"
        $downloadOutput = & $gdown.Source $downloadUrl -O $tempData --no-cookies --retries 3 2>&1
        $downloadExitCode = $LASTEXITCODE
        if ($downloadExitCode -ne 0) {
            $diagnostic = ($downloadOutput | Select-Object -Last 20) -join [Environment]::NewLine
            throw "gdown file download failed with exit code $downloadExitCode. $diagnostic"
        }
        $downloadFile = [System.IO.FileInfo]::new($tempData)
        if (-not $downloadFile.Exists) {
            $diagnostic = ($downloadOutput | Select-Object -Last 20) -join [Environment]::NewLine
            throw "gdown returned exit code 0 but did not create the temporary dataset file. $diagnostic"
        }
        $downloadSize = $downloadFile.Length
        if ($downloadSize -le 0 -or $downloadSize -gt $MaximumBytes) {
            throw "Downloaded test file size is outside the permitted range: $downloadSize bytes."
        }
        $sha256 = (Get-FileHash -LiteralPath $tempData -Algorithm SHA256).Hash.ToLowerInvariant()
        Move-Item -LiteralPath $tempData -Destination $targetFull
        $publishedData = $true
        $dataStatus = 'DOWNLOADED_SHA256_RECORDED_SOURCE_CHECKSUM_NOT_AVAILABLE'
    }
    else {
        $downloadSize = $null
        $sha256 = $null
        $dataStatus = 'FOLDER_LISTED_ONLY_DATA_NOT_DOWNLOADED'
    }

    $listing = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-2025-DRIVE-FOLDER-LISTING'
        schema_version = '1.0.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source_folder_id = $folderId
        source_folder_url = $folderUrl
        gdown_version = $requiredGdownVersion
        items = $items
        test_json_candidates = $candidates
        knowledge_store_candidates = @($items | Where-Object { $_.classification -eq 'KNOWLEDGE_STORE_OR_ARCHIVE_CANDIDATE' })
    }
    $listingJson = $listing | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($tempListing, $listingJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    $manifest = [ordered]@{
        schema_id = 'AXIOMPRIME-AVERITEC-2025-DRIVE-DATASET-RECEIPT'
        schema_version = '1.0.0'
        retrieved_at_utc = [DateTime]::UtcNow.ToString('o')
        source = 'FEVER 8 Shared Task 2025 official AVeriTeC test-data Google Drive folder'
        source_folder_id = $folderId
        source_folder_url = $folderUrl
        source_file_id = if ($selected) { $selected.file_id } else { $null }
        source_file_name = if ($selected) { $selected.path } else { $null }
        source_file_url = if ($selected) { $selected.url } else { $null }
        gdown_version = $requiredGdownVersion
        status = $dataStatus
        sha256 = $sha256
        size_bytes = $downloadSize
        license = $license
        noncommercial_acceptance = $true
        owner_separately_granted_permission = 'ASSERTED_BY_OWNER; INSTRUMENT_NOT_INDEPENDENTLY_INSPECTED'
        commercial_use = 'NOT_CLEARED_BY_THIS_RECEIPT'
        execution = 'DATA_ACQUISITION_ONLY; NO_PRIME_CLAIM_INFERENCE_OR_PREDICTION'
        test_json_candidate_count = $candidates.Count
        knowledge_store_candidate_count = @($items | Where-Object { $_.classification -eq 'KNOWLEDGE_STORE_OR_ARCHIVE_CANDIDATE' }).Count
        knowledge_store_download_status = 'NOT_DOWNLOADED'
        source_checksum_status = 'NOT_PUBLISHED_IN_FOLDER_LISTING; LOCAL_SHA256_RECORDED_IF_DOWNLOADED'
        folder_listing_path = $listingPath
    }
    $manifestJson = $manifest | ConvertTo-Json -Depth 12
    [System.IO.File]::WriteAllText($tempManifest, $manifestJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

    Move-Item -LiteralPath $tempListing -Destination $listingPath
    $publishedListing = $true
    Move-Item -LiteralPath $tempManifest -Destination $manifestPath
    $publishedManifest = $true

    [pscustomobject]@{
        Status = $dataStatus
        SourceFolderUrl = $folderUrl
        Listing = $listingPath
        Manifest = $manifestPath
        TestJsonCandidateCount = $candidates.Count
        KnowledgeStoreCandidateCount = @($items | Where-Object { $_.classification -eq 'KNOWLEDGE_STORE_OR_ARCHIVE_CANDIDATE' }).Count
        SelectedFileName = if ($selected) { $selected.path } else { $null }
        SelectedFileId = if ($selected) { $selected.file_id } else { $null }
        SHA256 = $sha256
        SizeBytes = $downloadSize
        License = $license
        CommercialUse = 'NOT_CLEARED'
    } | ConvertTo-Json -Depth 8
}
catch {
    if ($publishedManifest -and (Test-Path -LiteralPath $manifestPath)) {
        Remove-Item -LiteralPath $manifestPath -Force
    }
    if ($publishedListing -and (Test-Path -LiteralPath $listingPath)) {
        Remove-Item -LiteralPath $listingPath -Force
    }
    if ($publishedData -and (Test-Path -LiteralPath $targetFull)) {
        Remove-Item -LiteralPath $targetFull -Force
    }
    throw
}
finally {
    foreach ($temporaryPath in @($tempListing, $tempData, $tempManifest)) {
        if (Test-Path -LiteralPath $temporaryPath) {
            Remove-Item -LiteralPath $temporaryPath -Force
        }
    }
}
