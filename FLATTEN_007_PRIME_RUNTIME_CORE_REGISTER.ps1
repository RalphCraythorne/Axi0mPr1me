#requires -Version 7.0
<#
.SYNOPSIS
    Flattens the ENTIRE Item 007 runtime-core folder into its root.

.DESCRIPTION
    Recursively inventories every file under:
      Z:\007_000_PRIME_RUNTIME_CORE_REGISTER

    Moves every descendant file directly into that root. Files already at
    the root remain untouched. Descendant directories are removed only when
    empty after file moves.

    File contents are never edited. SHA-256 is captured before each move and
    verified afterwards. When two or more files have the same filename, the
    script preserves every file by assigning collision-safe temporary names
    to the duplicates that cannot retain the original basename. The original
    relative path and final path are recorded in an audit manifest.

    Reparse points (junctions, symbolic links, mount points) cause a fail-closed
    stop so the script cannot unexpectedly traverse outside the requested root.

    By default the script is PREVIEW ONLY. Supply -Execute to perform moves.

.NOTES
    No engine file-role numbers are allocated by this script.
    No files are renamed to the future numeric naming convention.
    No Git commands, commits, pushes, tests, package installs, or content edits
    are performed.
#>

[CmdletBinding()]
param(
    [Parameter()]
    [string]$Root = 'Z:\007_000_PRIME_RUNTIME_CORE_REGISTER',

    [Parameter()]
    [switch]$Execute,

    [Parameter()]
    [string]$AuditParent = [System.IO.Path]::GetTempPath()
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-Sha256Hex {
    param([Parameter(Mandatory)][string]$LiteralPath)
    return (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
}

function Get-RelativePathSafe {
    param(
        [Parameter(Mandatory)][string]$BasePath,
        [Parameter(Mandatory)][string]$FullPath
    )
    $baseWithSeparator = $BasePath.TrimEnd([System.IO.Path]::DirectorySeparatorChar, [System.IO.Path]::AltDirectorySeparatorChar) + [System.IO.Path]::DirectorySeparatorChar
    return $FullPath.Substring($baseWithSeparator.Length)
}

function Get-CollisionFileName {
    param(
        [Parameter(Mandatory)][string]$OriginalName,
        [Parameter(Mandatory)][string]$RelativePath,
        [Parameter(Mandatory)][System.Collections.Generic.HashSet[string]]$ReservedNames
    )

    $pathBytes = [System.Text.Encoding]::UTF8.GetBytes($RelativePath)
    $pathHash = [Convert]::ToHexString([System.Security.Cryptography.SHA256]::HashData($pathBytes)).ToLowerInvariant().Substring(0, 16)
    $extension = [System.IO.Path]::GetExtension($OriginalName)
    $stem = [System.IO.Path]::GetFileNameWithoutExtension($OriginalName)
    $prefix = "__FLAT_COLLISION__${pathHash}__"

    # Keep below the usual Windows component-length limit.
    $maxStemLength = 240 - $prefix.Length - $extension.Length
    if ($maxStemLength -lt 1) {
        throw "Cannot construct a safe collision filename for '$OriginalName'."
    }
    if ($stem.Length -gt $maxStemLength) {
        $stem = $stem.Substring(0, $maxStemLength)
    }

    $candidate = "$prefix$stem$extension"
    $counter = 0
    while ($ReservedNames.Contains($candidate)) {
        $counter++
        $suffix = "_$counter"
        $allowedStemLength = 240 - $prefix.Length - $extension.Length - $suffix.Length
        if ($allowedStemLength -lt 1) {
            throw "Unable to resolve filename collision for '$OriginalName'."
        }
        $shortStem = $stem
        if ($shortStem.Length -gt $allowedStemLength) {
            $shortStem = $shortStem.Substring(0, $allowedStemLength)
        }
        $candidate = "$prefix$shortStem$suffix$extension"
    }

    [void]$ReservedNames.Add($candidate)
    return $candidate
}

function Write-AuditLine {
    param(
        [Parameter(Mandatory)][string]$Message,
        [Parameter(Mandatory)][string]$LogPath
    )
    $line = "[$(Get-Date -Format o)] $Message"
    Add-Content -LiteralPath $LogPath -Value $line -Encoding utf8
    Write-Host $Message
}

# ---------------------------------------------------------------------------
# 1. Validate the exact target root.
# ---------------------------------------------------------------------------

if (-not (Test-Path -LiteralPath $Root -PathType Container)) {
    throw "BLOCKED: Target root does not exist: $Root"
}

$rootItem = Get-Item -LiteralPath $Root -Force
$rootFull = [System.IO.Path]::GetFullPath($rootItem.FullName).TrimEnd([System.IO.Path]::DirectorySeparatorChar, [System.IO.Path]::AltDirectorySeparatorChar)

if ($rootItem.Name -ne '007_000_PRIME_RUNTIME_CORE_REGISTER') {
    throw "BLOCKED: The selected folder is not the specified Item 007 root. Actual folder name: '$($rootItem.Name)'"
}

if (($rootItem.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
    throw 'BLOCKED: The Item 007 root itself is a reparse point.'
}

if (-not (Test-Path -LiteralPath $AuditParent -PathType Container)) {
    throw "BLOCKED: Audit parent folder does not exist: $AuditParent"
}

$auditParentFull = [System.IO.Path]::GetFullPath((Get-Item -LiteralPath $AuditParent).FullName)
if ($auditParentFull.StartsWith($rootFull + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase) -or
    $auditParentFull.Equals($rootFull, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw 'BLOCKED: Audit output must be outside the Item 007 folder.'
}

Write-Host ''
Write-Host 'ITEM 007 — PRIME RUNTIME CORE REGISTER'
Write-Host "EXACT TARGET ROOT: $rootFull"
Write-Host 'OPERATION: MOVE ALL DESCENDANT FILES TO THIS ROOT'
Write-Host 'MODE: PREVIEW ONLY (use -Execute to perform changes)'
Write-Host ''

# ---------------------------------------------------------------------------
# 2. Recursively enumerate items without following reparse points.
# ---------------------------------------------------------------------------

$allFiles = [System.Collections.Generic.List[System.IO.FileInfo]]::new()
$allDirectories = [System.Collections.Generic.List[System.IO.DirectoryInfo]]::new()
$reparsePoints = [System.Collections.Generic.List[string]]::new()
$pendingDirectories = [System.Collections.Generic.Stack[string]]::new()
$pendingDirectories.Push($rootFull)

while ($pendingDirectories.Count -gt 0) {
    $currentDirectory = $pendingDirectories.Pop()
    $children = @(Get-ChildItem -LiteralPath $currentDirectory -Force -ErrorAction Stop)

    foreach ($child in $children) {
        if (($child.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
            $reparsePoints.Add($child.FullName)
            continue
        }

        if ($child.PSIsContainer) {
            $directoryInfo = [System.IO.DirectoryInfo]::new($child.FullName)
            $allDirectories.Add($directoryInfo)
            $pendingDirectories.Push($child.FullName)
        }
        else {
            $allFiles.Add([System.IO.FileInfo]::new($child.FullName))
        }
    }
}

if ($reparsePoints.Count -gt 0) {
    Write-Host 'BLOCKED: Reparse points were found. No files have been moved.' -ForegroundColor Red
    $reparsePoints | ForEach-Object { Write-Host "  $_" }
    throw 'Resolve or explicitly disposition these links/junctions before flattening.'
}

# ---------------------------------------------------------------------------
# 3. Build a complete move plan and resolve duplicate basenames safely.
# ---------------------------------------------------------------------------

$rootFiles = @($allFiles | Where-Object {
    [System.IO.Path]::GetDirectoryName($_.FullName).TrimEnd([System.IO.Path]::DirectorySeparatorChar) -eq $rootFull
})

$reservedNames = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::OrdinalIgnoreCase)
foreach ($rootFile in $rootFiles) {
    [void]$reservedNames.Add($rootFile.Name)
}

$groups = @($allFiles | Group-Object -Property { $_.Name.ToUpperInvariant() })
$plan = [System.Collections.Generic.List[object]]::new()

foreach ($group in $groups) {
    $groupFiles = @($group.Group | Sort-Object -Property FullName)
    $rootCandidates = @($groupFiles | Where-Object {
        [System.IO.Path]::GetDirectoryName($_.FullName).TrimEnd([System.IO.Path]::DirectorySeparatorChar) -eq $rootFull
    })

    $keeper = $null
    if ($rootCandidates.Count -gt 0) {
        # Existing root-level file always keeps its existing name and location.
        $keeper = $rootCandidates[0]
    }
    else {
        # If all copies are nested, the lexically first relative path keeps the basename.
        $keeper = $groupFiles[0]
        [void]$reservedNames.Add($keeper.Name)
    }

    foreach ($file in $groupFiles) {
        $parentPath = [System.IO.Path]::GetDirectoryName($file.FullName).TrimEnd([System.IO.Path]::DirectorySeparatorChar)
        $relativePath = Get-RelativePathSafe -BasePath $rootFull -FullPath $file.FullName
        $alreadyAtRoot = $parentPath -eq $rootFull

        if ($alreadyAtRoot) {
            $targetName = $file.Name
            $action = 'ALREADY_AT_ROOT'
        }
        elseif ([string]::Equals($file.FullName, $keeper.FullName, [System.StringComparison]::OrdinalIgnoreCase)) {
            $targetName = $file.Name
            $action = 'MOVE_TO_ROOT'
        }
        else {
            $targetName = Get-CollisionFileName -OriginalName $file.Name -RelativePath $relativePath -ReservedNames $reservedNames
            $action = 'MOVE_TO_ROOT_WITH_COLLISION_SAFE_NAME'
        }

        $targetPath = Join-Path $rootFull $targetName
        if ($action -ne 'ALREADY_AT_ROOT' -and (Test-Path -LiteralPath $targetPath)) {
            throw "BLOCKED: Planned destination already exists: $targetPath"
        }

        $plan.Add([pscustomobject]@{
            OriginalRelativePath = $relativePath
            OriginalFullPath    = $file.FullName
            OriginalName        = $file.Name
            TargetName          = $targetName
            TargetFullPath      = $targetPath
            Action              = $action
            LengthBytes         = $file.Length
            LastWriteTimeUtc    = $file.LastWriteTimeUtc.ToString('o')
            SHA256              = $null
            FinalSHA256         = $null
            Result              = 'PLANNED'
        })
    }
}

$filesToMove = @($plan | Where-Object { $_.Action -ne 'ALREADY_AT_ROOT' })
$foldersToConsider = @($allDirectories | Sort-Object { $_.FullName.Length } -Descending)

# Check that no two planned moves target the same root filename.
$targetNames = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::OrdinalIgnoreCase)
foreach ($entry in $plan) {
    if (-not $targetNames.Add($entry.TargetName)) {
        throw "BLOCKED: Internal plan contains duplicate target filename: $($entry.TargetName)"
    }
}

Write-Host "Files discovered:       $($plan.Count)"
Write-Host "Files already at root:  $(@($plan | Where-Object Action -eq 'ALREADY_AT_ROOT').Count)"
Write-Host "Files to move:          $($filesToMove.Count)"
Write-Host "Descendant folders:     $($allDirectories.Count)"
Write-Host ''

$plan |
    Sort-Object OriginalRelativePath |
    Select-Object Action, OriginalRelativePath, TargetName, LengthBytes |
    Format-Table -AutoSize -Wrap

if (-not $Execute) {
    Write-Host ''
    Write-Host 'PREVIEW COMPLETE — NO FILES OR FOLDERS WERE CHANGED.' -ForegroundColor Yellow
    Write-Host 'To execute, rerun the same script with -Execute.'
    return
}

# ---------------------------------------------------------------------------
# 4. Create audit output outside the target root.
# ---------------------------------------------------------------------------

$runId = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
$auditDirectory = Join-Path $auditParentFull "PRIME_007_FLATTEN_$runId"
New-Item -ItemType Directory -Path $auditDirectory -ErrorAction Stop | Out-Null

$logPath = Join-Path $auditDirectory 'EXECUTION_LOG.txt'
$preCsvPath = Join-Path $auditDirectory 'PRE_MOVE_INVENTORY.csv'
$postCsvPath = Join-Path $auditDirectory 'POST_MOVE_INVENTORY.csv'
$summaryPath = Join-Path $auditDirectory 'SUMMARY.txt'

Write-AuditLine -Message "STARTED; ROOT=$rootFull" -LogPath $logPath
Write-AuditLine -Message "MAIN_HEAD_INSPECTED=1a2ea8fb7caa1ae7a455dc1a7f8a09f6df2bbac0 (remote reference only; no Git operation performed)" -LogPath $logPath

# Capture hashes for every file before moving any file.
foreach ($entry in $plan) {
    $entry.SHA256 = Get-Sha256Hex -LiteralPath $entry.OriginalFullPath
}

$plan |
    Select-Object OriginalRelativePath, OriginalFullPath, OriginalName, TargetName,
        TargetFullPath, Action, LengthBytes, LastWriteTimeUtc, SHA256 |
    Export-Csv -LiteralPath $preCsvPath -NoTypeInformation -Encoding utf8

Write-AuditLine -Message "PRE_MOVE_INVENTORY_WRITTEN=$preCsvPath" -LogPath $logPath

# ---------------------------------------------------------------------------
# 5. Move one file at a time and verify its SHA-256 immediately.
# ---------------------------------------------------------------------------

$movedCount = 0
$alreadyRootCount = 0

foreach ($entry in ($plan | Sort-Object OriginalRelativePath)) {
    if ($entry.Action -eq 'ALREADY_AT_ROOT') {
        $entry.FinalSHA256 = Get-Sha256Hex -LiteralPath $entry.TargetFullPath
        if ($entry.FinalSHA256 -ne $entry.SHA256) {
            throw "FAIL: Root-level file hash changed: $($entry.TargetFullPath)"
        }
        $entry.Result = 'PASS_ALREADY_AT_ROOT'
        $alreadyRootCount++
        continue
    }

    if (-not (Test-Path -LiteralPath $entry.OriginalFullPath -PathType Leaf)) {
        throw "BLOCKED: Source disappeared before move: $($entry.OriginalFullPath)"
    }
    if (Test-Path -LiteralPath $entry.TargetFullPath) {
        throw "CONFLICT: Destination appeared before move: $($entry.TargetFullPath)"
    }

    Write-AuditLine -Message "MOVING=$($entry.OriginalRelativePath) -> $($entry.TargetName)" -LogPath $logPath
    Move-Item -LiteralPath $entry.OriginalFullPath -Destination $entry.TargetFullPath -ErrorAction Stop

    if (-not (Test-Path -LiteralPath $entry.TargetFullPath -PathType Leaf)) {
        throw "FAIL: Destination missing after move: $($entry.TargetFullPath)"
    }

    $entry.FinalSHA256 = Get-Sha256Hex -LiteralPath $entry.TargetFullPath
    if ($entry.FinalSHA256 -ne $entry.SHA256) {
        throw "FAIL: SHA-256 mismatch after move: $($entry.TargetName)"
    }

    $entry.Result = 'PASS_MOVED_AND_HASH_VERIFIED'
    $movedCount++
    Write-AuditLine -Message "PASS_MOVE_HASH=$($entry.TargetName); SHA256=$($entry.FinalSHA256)" -LogPath $logPath
}

# ---------------------------------------------------------------------------
# 6. Remove descendant directories, deepest first, only if empty.
# ---------------------------------------------------------------------------

$removedDirectoryCount = 0
$remainingDirectoryCount = 0

$refreshDirectories = @(
    Get-ChildItem -LiteralPath $rootFull -Directory -Force -Recurse -ErrorAction Stop |
        Sort-Object { $_.FullName.Length } -Descending
)

foreach ($directory in $refreshDirectories) {
    $remainingChildren = @(Get-ChildItem -LiteralPath $directory.FullName -Force -ErrorAction Stop)
    if ($remainingChildren.Count -eq 0) {
        Remove-Item -LiteralPath $directory.FullName -Force -ErrorAction Stop
        $removedDirectoryCount++
        Write-AuditLine -Message "REMOVED_EMPTY_DIRECTORY=$($directory.FullName)" -LogPath $logPath
    }
    else {
        $remainingDirectoryCount++
        Write-AuditLine -Message "RETAINED_NONEMPTY_DIRECTORY=$($directory.FullName)" -LogPath $logPath
    }
}

# ---------------------------------------------------------------------------
# 7. Final read-back: every file must now be directly in the root.
# ---------------------------------------------------------------------------

$finalFiles = @(Get-ChildItem -LiteralPath $rootFull -File -Force -ErrorAction Stop)
$finalDirectories = @(Get-ChildItem -LiteralPath $rootFull -Directory -Force -Recurse -ErrorAction Stop)

if ($finalDirectories.Count -gt 0) {
    Write-AuditLine -Message "PARTIAL: DESCENDANT_DIRECTORIES_REMAIN=$($finalDirectories.Count)" -LogPath $logPath
}

foreach ($entry in $plan) {
    if (-not (Test-Path -LiteralPath $entry.TargetFullPath -PathType Leaf)) {
        throw "FAIL: Final read-back cannot find: $($entry.TargetFullPath)"
    }
    $readbackHash = Get-Sha256Hex -LiteralPath $entry.TargetFullPath
    if ($readbackHash -ne $entry.SHA256) {
        throw "FAIL: Final read-back SHA-256 mismatch: $($entry.TargetName)"
    }
    $entry.FinalSHA256 = $readbackHash
}

$plan |
    Select-Object OriginalRelativePath, OriginalFullPath, OriginalName, TargetName,
        TargetFullPath, Action, LengthBytes, LastWriteTimeUtc, SHA256, FinalSHA256, Result |
    Export-Csv -LiteralPath $postCsvPath -NoTypeInformation -Encoding utf8

$finalStatus = if ($finalDirectories.Count -eq 0 -and $plan.Count -eq $finalFiles.Count) {
    'PASS_FLATTENED_ALL_FILES_AT_ROOT'
}
else {
    'PARTIAL_REVIEW_REMAINING_DIRECTORIES_OR_FILE_COUNT'
}

$summary = @(
    'ITEM 007 PRIME RUNTIME CORE — FLATTEN SUMMARY'
    "Run ID: $runId"
    "Root: $rootFull"
    "Files discovered: $($plan.Count)"
    "Files moved: $movedCount"
    "Files already at root: $alreadyRootCount"
    "Final root-level files: $($finalFiles.Count)"
    "Empty descendant directories removed: $removedDirectoryCount"
    "Remaining descendant directories: $($finalDirectories.Count)"
    "Status: $finalStatus"
    'File content changes: NONE'
    'SHA-256 pre/post move verification: PASS for all inventoried files'
    'Filename collisions: collision-safe temporary names recorded in inventory, where required'
    'Permanent file-role numbering: NOT ASSIGNED'
    'Git commit/push: NOT PERFORMED'
    'Python tests: NOT RUN'
    "Pre-move inventory: $preCsvPath"
    "Post-move inventory: $postCsvPath"
    "Execution log: $logPath"
)
$summary | Set-Content -LiteralPath $summaryPath -Encoding utf8

Write-AuditLine -Message "FINAL_STATUS=$finalStatus" -LogPath $logPath
Write-AuditLine -Message "AUDIT_DIRECTORY=$auditDirectory" -LogPath $logPath

Write-Host ''
Write-Host 'ITEM 007 FLATTEN OPERATION FINISHED' -ForegroundColor Green
Write-Host "STATUS: $finalStatus"
Write-Host "FILES AT ROOT: $($finalFiles.Count)"
Write-Host "EMPTY FOLDERS REMOVED: $removedDirectoryCount"
Write-Host "AUDIT: $auditDirectory"
Write-Host ''

if ($finalStatus -ne 'PASS_FLATTENED_ALL_FILES_AT_ROOT') {
    Write-Warning 'Flattening is partial. Inspect the audit summary and remaining directories.'
}
