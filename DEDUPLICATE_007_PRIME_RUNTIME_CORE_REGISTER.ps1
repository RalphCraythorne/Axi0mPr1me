#requires -Version 7.0
<#
.SYNOPSIS
    Finds exact duplicate files in the TOP LEVEL of Item 007 and, when -Execute
    is supplied, moves redundant copies to a timestamped quarantine sibling.

.DESCRIPTION
    Deduplicates by SHA-256 AND file extension. It never decides that files are
    duplicates merely because their names look similar or have numeric suffixes.
    Different contents are always preserved. Different extensions are not merged.

    The default mode is PREVIEW. No files are moved unless -Execute is supplied.
    Duplicate files are quarantined, not permanently deleted.

    Scope is deliberately limited to files directly inside the supplied root,
    matching the paths in the owner's inventory. Subdirectories such as 007_ZIPS
    are not traversed or modified.
#>

[CmdletBinding()]
param(
    [string]$Root = 'Z:\007_000_PRIME_RUNTIME_CORE_REGISTER',
    [switch]$Execute
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Write-RunLog {
    param(
        [Parameter(Mandatory)][string]$Message,
        [Parameter(Mandatory)][string]$Path
    )
    $line = '[{0}] {1}' -f (Get-Date -Format 'o'), $Message
    Add-Content -LiteralPath $Path -Value $line -Encoding utf8
    Write-Host $Message
}

function Get-StableFileHash {
    param([Parameter(Mandatory)][System.IO.FileInfo]$File)

    $before = Get-Item -LiteralPath $File.FullName -Force
    if ($before.PSIsContainer) {
        throw "NOT_A_FILE: $($File.FullName)"
    }
    if (($before.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
        throw "REPARSE_POINT_NOT_SUPPORTED: $($File.FullName)"
    }

    $hash = (Get-FileHash -LiteralPath $File.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $after = Get-Item -LiteralPath $File.FullName -Force

    if ($before.Length -ne $after.Length -or
        $before.LastWriteTimeUtc -ne $after.LastWriteTimeUtc) {
        throw "FILE_CHANGED_DURING_HASH: $($File.FullName)"
    }

    [pscustomobject]@{
        FullName         = $after.FullName
        Name             = $after.Name
        Extension        = $after.Extension.ToLowerInvariant()
        Length           = [int64]$after.Length
        SHA256           = $hash
        LastWriteTimeUtc = $after.LastWriteTimeUtc.ToString('o')
        Attributes       = [string]$after.Attributes
    }
}

function Export-Rows {
    param(
        [Parameter(Mandatory)][AllowEmptyCollection()][object[]]$Rows,
        [Parameter(Mandatory)][string]$Path,
        [Parameter(Mandatory)][string[]]$Headers
    )

    if ($Rows.Count -gt 0) {
        $Rows | Export-Csv -LiteralPath $Path -NoTypeInformation -Encoding utf8
    }
    else {
        Set-Content -LiteralPath $Path -Value ($Headers -join ',') -Encoding utf8
    }
}

# 1. Preflight.
if (-not (Test-Path -LiteralPath $Root -PathType Container)) {
    throw "BLOCKED: Root folder does not exist: $Root"
}

$rootItem = Get-Item -LiteralPath $Root -Force
if (($rootItem.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
    throw "BLOCKED: Root is a reparse point: $Root"
}

$runId = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
$reportRoot = Join-Path $env:TEMP "PRIME_007_DEDUP_$runId"
$null = New-Item -ItemType Directory -Path $reportRoot -ErrorAction Stop
$logPath = Join-Path $reportRoot 'DEDUPLICATION.log'
$inventoryPath = Join-Path $reportRoot 'INVENTORY.csv'
$duplicatesPath = Join-Path $reportRoot 'DUPLICATES.csv'
$crossExtensionPath = Join-Path $reportRoot 'CROSS_EXTENSION_REVIEW.csv'
$actionsPath = Join-Path $reportRoot 'ACTIONS.csv'

$quarantineRoot = Join-Path (Split-Path -Parent $Root) "007_DEDUP_QUARANTINE_$runId"

Write-RunLog -Path $logPath -Message 'START'
Write-RunLog -Path $logPath -Message "ROOT=$Root"
Write-RunLog -Path $logPath -Message 'SCOPE=TOP_LEVEL_FILES_ONLY; SUBFOLDERS_NOT_TOUCHED'
$modeMessage = 'MODE=PREVIEW; NO_FILES_WILL_BE_MOVED'
if ($Execute) { $modeMessage = 'MODE=EXECUTE; REDUNDANT_COPIES_WILL_BE_QUARANTINED' }
Write-RunLog -Path $logPath -Message $modeMessage

# 2. Inventory and hash every top-level file. Fail closed on unreadable/unstable files.
$topFiles = @(Get-ChildItem -LiteralPath $Root -File -Force | Sort-Object -Property Name)
$inventory = [System.Collections.Generic.List[object]]::new()

foreach ($file in $topFiles) {
    $record = Get-StableFileHash -File $file
    $inventory.Add($record)
}

$inventoryRows = @($inventory | ForEach-Object {
    [pscustomobject]@{
        FullName         = $_.FullName
        Name             = $_.Name
        Extension        = $_.Extension
        Length           = $_.Length
        SHA256           = $_.SHA256
        LastWriteTimeUtc = $_.LastWriteTimeUtc
        Attributes       = $_.Attributes
    }
})

Export-Rows -Rows $inventoryRows -Path $inventoryPath -Headers @(
    'FullName','Name','Extension','Length','SHA256','LastWriteTimeUtc','Attributes'
)

# 3. Group ONLY by same extension plus exact SHA-256.
$duplicateGroups = @(
    $inventory | Group-Object -Property {
        '{0}|{1}' -f $_.Extension, $_.SHA256
    } | Where-Object { $_.Count -gt 1 }
)

$duplicateRows = [System.Collections.Generic.List[object]]::new()
$actionRows = [System.Collections.Generic.List[object]]::new()
$duplicateIndex = 0

foreach ($group in $duplicateGroups) {
    $duplicateIndex++

    # Prefer a normal filename over a flatten-collision wrapper; then prefer
    # the shortest name; then deterministic case-insensitive lexical order.
    $ordered = @(
        $group.Group | Sort-Object `
            @{ Expression = { if ($_.Name -like '__FLAT_COLLISION__*') { 1 } else { 0 } } }, `
            @{ Expression = { $_.Name.Length } }, `
            @{ Expression = { $_.Name.ToLowerInvariant() } }
    )

    $keeper = $ordered[0]
    $groupHash = $keeper.SHA256
    $groupExtension = $keeper.Extension
    $groupFolder = Join-Path $quarantineRoot $groupHash
    $copyNumber = 0

    foreach ($duplicate in @($ordered | Select-Object -Skip 1)) {
        $copyNumber++
        $quarantineName = '{0:D4}__{1}' -f $copyNumber, $duplicate.Name
        $quarantinePath = Join-Path $groupFolder $quarantineName

        $duplicateRows.Add([pscustomobject]@{
            GroupNumber     = $duplicateIndex
            Extension       = $groupExtension
            SHA256          = $groupHash
            GroupFileCount  = $group.Count
            KeepPath        = $keeper.FullName
            DuplicatePath   = $duplicate.FullName
            QuarantinePath  = $quarantinePath
            Length          = $duplicate.Length
            Disposition     = if ($Execute) { 'PENDING_QUARANTINE' } else { 'PREVIEW_ONLY' }
        })
    }
}

Export-Rows -Rows @($duplicateRows) -Path $duplicatesPath -Headers @(
    'GroupNumber','Extension','SHA256','GroupFileCount','KeepPath',
    'DuplicatePath','QuarantinePath','Length','Disposition'
)

# Same bytes with different extensions are reported for review but never moved.
$crossExtensionRows = [System.Collections.Generic.List[object]]::new()
$crossExtensionGroups = @(
    $inventory | Group-Object -Property SHA256 | Where-Object {
        $_.Count -gt 1 -and @($_.Group.Extension | Select-Object -Unique).Count -gt 1
    }
)
$crossGroupNumber = 0
foreach ($crossGroup in $crossExtensionGroups) {
    $crossGroupNumber++
    foreach ($item in $crossGroup.Group) {
        $crossExtensionRows.Add([pscustomobject]@{
            GroupNumber = $crossGroupNumber
            SHA256      = $item.SHA256
            Extension   = $item.Extension
            FullName    = $item.FullName
            Length      = $item.Length
            Disposition = 'REVIEW_ONLY_DIFFERENT_EXTENSIONS_NOT_MOVED'
        })
    }
}
Export-Rows -Rows @($crossExtensionRows) -Path $crossExtensionPath -Headers @(
    'GroupNumber','SHA256','Extension','FullName','Length','Disposition'
)

# Initialise action report before any moves so the report exists if execution stops.
Export-Rows -Rows @() -Path $actionsPath -Headers @(
    'Timestamp','Status','SHA256','Length','KeepPath','OriginalPath','QuarantinePath','Error'
)

Write-RunLog -Path $logPath -Message "FILES_INVENTORIED=$($inventory.Count)"
Write-RunLog -Path $logPath -Message "EXACT_DUPLICATE_GROUPS=$($duplicateGroups.Count)"
Write-RunLog -Path $logPath -Message "REDUNDANT_COPIES=$($duplicateRows.Count)"
Write-RunLog -Path $logPath -Message "CROSS_EXTENSION_REVIEW_FILES=$($crossExtensionRows.Count)"

if (-not $Execute) {
    foreach ($row in $duplicateRows) {
        Write-Host ('DUPLICATE: {0} | KEEP: {1}' -f $row.DuplicatePath, $row.KeepPath)
    }
    Write-RunLog -Path $logPath -Message 'PREVIEW_COMPLETE; NO_SOURCE_FILES_CHANGED'
    Write-Host ''
    Write-Host "Inventory:  $inventoryPath"
    Write-Host "Duplicates: $duplicatesPath"
    Write-Host "Different extensions (review only): $crossExtensionPath"
    Write-Host "Log:        $logPath"
    Write-Host ''
    Write-Host 'PREVIEW ONLY. Inspect DUPLICATES.csv before executing with -Execute.'
    return
}

if ($duplicateRows.Count -eq 0) {
    Write-RunLog -Path $logPath -Message 'NO_EXACT_DUPLICATES_FOUND; NOTHING_MOVED'
    Write-Host "Inventory: $inventoryPath"
    Write-Host "Log:       $logPath"
    return
}

Write-Host ''
Write-Host "Review this candidate report before confirming: $duplicatesPath"
Write-Host "Different-extension matches (not moved): $crossExtensionPath"
Write-Host "Full inventory: $inventoryPath"
Write-Host "Quarantine destination: $quarantineRoot"
$confirmation = Read-Host 'Type QUARANTINE EXACT DUPLICATES to move the listed redundant copies'
if ($confirmation -cne 'QUARANTINE EXACT DUPLICATES') {
    Write-RunLog -Path $logPath -Message 'CANCELLED_BY_USER; NO_SOURCE_FILES_CHANGED'
    Write-Host 'CANCELLED. No files were moved.'
    Write-Host "Duplicates report: $duplicatesPath"
    return
}

# 4. Execute one duplicate move at a time. Verify the keeper and duplicate again.
$null = New-Item -ItemType Directory -Path $quarantineRoot -ErrorAction Stop
$completed = 0

foreach ($row in $duplicateRows) {
    $originalPath = $row.DuplicatePath
    $keeperPath = $row.KeepPath
    $destinationPath = $row.QuarantinePath
    $expectedHash = $row.SHA256
    $expectedLength = [int64]$row.Length

    try {
        if (-not (Test-Path -LiteralPath $keeperPath -PathType Leaf)) {
            throw "KEEPER_MISSING: $keeperPath"
        }
        if (-not (Test-Path -LiteralPath $originalPath -PathType Leaf)) {
            throw "DUPLICATE_MISSING: $originalPath"
        }
        if (Test-Path -LiteralPath $destinationPath) {
            throw "QUARANTINE_DESTINATION_EXISTS: $destinationPath"
        }

        $keeperNow = Get-StableFileHash -File (Get-Item -LiteralPath $keeperPath -Force)
        $duplicateNow = Get-StableFileHash -File (Get-Item -LiteralPath $originalPath -Force)

        if ($keeperNow.SHA256 -ne $expectedHash -or $duplicateNow.SHA256 -ne $expectedHash) {
            throw 'HASH_CHANGED_SINCE_INVENTORY'
        }
        if ($duplicateNow.Length -ne $expectedLength) {
            throw 'SIZE_CHANGED_SINCE_INVENTORY'
        }

        $null = New-Item -ItemType Directory -Path (Split-Path -Parent $destinationPath) -Force
        Move-Item -LiteralPath $originalPath -Destination $destinationPath -ErrorAction Stop

        $movedNow = Get-StableFileHash -File (Get-Item -LiteralPath $destinationPath -Force)
        if ($movedNow.SHA256 -ne $expectedHash -or $movedNow.Length -ne $expectedLength) {
            # Attempt restoration when the moved copy fails read-back verification.
            if (-not (Test-Path -LiteralPath $originalPath)) {
                Move-Item -LiteralPath $destinationPath -Destination $originalPath -ErrorAction Stop
            }
            throw 'POST_MOVE_HASH_OR_SIZE_MISMATCH; RESTORE_ATTEMPTED'
        }

        $completed++
        $action = [pscustomobject]@{
            Timestamp       = (Get-Date -Format 'o')
            Status          = 'QUARANTINED_AND_VERIFIED'
            SHA256          = $expectedHash
            Length          = $expectedLength
            KeepPath        = $keeperPath
            OriginalPath    = $originalPath
            QuarantinePath  = $destinationPath
            Error           = ''
        }
        $actionRows.Add($action)
        $action | Export-Csv -LiteralPath $actionsPath -Append -NoTypeInformation -Encoding utf8
        Write-RunLog -Path $logPath -Message "QUARANTINED_AND_VERIFIED: $originalPath -> $destinationPath"
    }
    catch {
        $action = [pscustomobject]@{
            Timestamp       = (Get-Date -Format 'o')
            Status          = 'FAILED_STOP'
            SHA256          = $expectedHash
            Length          = $expectedLength
            KeepPath        = $keeperPath
            OriginalPath    = $originalPath
            QuarantinePath  = $destinationPath
            Error           = $_.Exception.Message
        }
        $actionRows.Add($action)
        $action | Export-Csv -LiteralPath $actionsPath -Append -NoTypeInformation -Encoding utf8
        Write-RunLog -Path $logPath -Message "FAILED_STOP: $originalPath :: $($_.Exception.Message)"
        throw
    }
}

# 5. Final read-back: all keeper files remain and all quarantined files match hashes.
foreach ($row in $duplicateRows) {
    if (-not (Test-Path -LiteralPath $row.KeepPath -PathType Leaf)) {
        throw "FINAL_VERIFY_FAIL_KEEPER_MISSING: $($row.KeepPath)"
    }
    if (-not (Test-Path -LiteralPath $row.QuarantinePath -PathType Leaf)) {
        throw "FINAL_VERIFY_FAIL_QUARANTINE_MISSING: $($row.QuarantinePath)"
    }

    $qHash = (Get-FileHash -LiteralPath $row.QuarantinePath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($qHash -ne $row.SHA256) {
        throw "FINAL_VERIFY_FAIL_QUARANTINE_HASH: $($row.QuarantinePath)"
    }
}

Write-RunLog -Path $logPath -Message "COMPLETED_MOVES=$completed"
Write-RunLog -Path $logPath -Message "QUARANTINE_ROOT=$quarantineRoot"
Write-RunLog -Path $logPath -Message 'FINAL_STATUS=COMPLETED; EXACT_DUPLICATES_QUARANTINED; NO_PERMANENT_DELETION'

Write-Host ''
Write-Host 'DEDUPLICATION COMPLETE'
Write-Host "Files inventoried: $($inventory.Count)"
Write-Host "Duplicate groups:  $($duplicateGroups.Count)"
Write-Host "Copies quarantined: $completed"
Write-Host "Quarantine: $quarantineRoot"
Write-Host "Inventory:  $inventoryPath"
Write-Host "Duplicates: $duplicatesPath"
Write-Host "Actions:    $actionsPath"
Write-Host "Log:        $logPath"
Write-Host 'Permanent deletion: NONE'
