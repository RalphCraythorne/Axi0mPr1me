#requires -Version 7.0
<#
.SYNOPSIS
  Read-only forensic inventory of the supplied AVeriTeC / PRIME source locations.
.DESCRIPTION
  Inventories files and directories, calculates SHA-256 hashes, lists ZIP entries
  without extracting them, checks local SHA256SUMS manifests, summarizes JSON
  receipts, and reads Git repository identities/status. It does not run project
  code or tests, install packages, modify Git, move/delete source files, or upload.

  Output is written to a new timestamped folder under OutputParent.
#>
[CmdletBinding()]
param(
    [string[]]$Roots = @(
        'Z:\scratch_av',
        'Z:\scratch_menu',
        'Z:\AVERIREDBUILD',
        'Z:\REASON',
        'Z:\39_ENGINES'
    ),
    [string]$OutputParent = 'Z:\scratch_av\_AUDIT_RUNS',
    [string]$RepoRoot = ''
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$script:Inventory = [System.Collections.Generic.List[object]]::new()
$script:ZipEntries = [System.Collections.Generic.List[object]]::new()
$script:ChecksumResults = [System.Collections.Generic.List[object]]::new()
$script:ReceiptResults = [System.Collections.Generic.List[object]]::new()
$script:GitResults = [System.Collections.Generic.List[object]]::new()
$script:Errors = [System.Collections.Generic.List[object]]::new()
$script:GitRoots = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::OrdinalIgnoreCase)

function Add-AuditError {
    param([string]$Stage, [string]$Path, [string]$Message)
    $script:Errors.Add([pscustomobject]@{
        stage = $Stage
        path = $Path
        message = $Message
    })
}

function Get-Sha256 {
    param([Parameter(Mandatory)][string]$LiteralPath)
    return (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
}

function Get-Classification {
    param([string]$Path, [string]$Extension)
    if ($Path -match '(?i)\\__pycache__\\|\.pyc$|\\\.pytest_cache\\|\\\.mypy_cache\\') {
        return 'DO_NOT_COMMIT_GENERATED_CACHE'
    }
    if ($Path -match '(?i)\\(venv|\.venv|node_modules)\\') {
        return 'DO_NOT_COMMIT_ENVIRONMENT_OR_DEPENDENCY_CACHE'
    }
    if ($Extension -eq '.zip') { return 'ARCHIVE_REVIEW_NO_AUTOMATIC_IMPORT' }
    if ($Extension -in @('.py', '.ps1', '.md', '.diff', '.patch')) { return 'SOURCE_OR_DOCUMENT_REVIEW' }
    if ($Extension -in @('.json', '.jsonl', '.csv', '.txt', '.log')) { return 'DATA_OR_EVIDENCE_REVIEW' }
    return 'UNCLASSIFIED_REVIEW'
}

function Get-RelativePathSafe {
    param([string]$BasePath, [string]$FullPath)
    try {
        return [System.IO.Path]::GetRelativePath($BasePath, $FullPath)
    } catch {
        return $FullPath
    }
}

function Read-SourceTree {
    param([Parameter(Mandatory)][string]$RootPath)

    if (-not (Test-Path -LiteralPath $RootPath)) {
        Add-AuditError -Stage 'ROOT_CHECK' -Path $RootPath -Message 'ROOT_NOT_FOUND'
        return
    }

    $rootItem = Get-Item -LiteralPath $RootPath -Force
    if (-not $rootItem.PSIsContainer) {
        Add-AuditError -Stage 'ROOT_CHECK' -Path $RootPath -Message 'ROOT_IS_NOT_A_DIRECTORY'
        return
    }

    $stack = [System.Collections.Generic.Stack[string]]::new()
    $stack.Push($rootItem.FullName)

    while ($stack.Count -gt 0) {
        $current = $stack.Pop()
        try {
            $children = @(Get-ChildItem -LiteralPath $current -Force -ErrorAction Stop)
        } catch {
            Add-AuditError -Stage 'DIRECTORY_ENUMERATION' -Path $current -Message $_.Exception.Message
            continue
        }

        foreach ($child in $children) {
            if ($child.Name -eq '.git') {
                [void]$script:GitRoots.Add($current)
                $script:Inventory.Add([pscustomobject]@{
                    root = $RootPath
                    relative_path = Get-RelativePathSafe -BasePath $RootPath -FullPath $child.FullName
                    full_path = $child.FullName
                    entry_type = 'GIT_METADATA_OMITTED'
                    extension = ''
                    size_bytes = $null
                    last_write_utc = $child.LastWriteTimeUtc.ToString('o')
                    sha256 = ''
                    classification = 'NOT_SOURCE_CONTENT'
                    hash_status = 'NOT_APPLICABLE'
                })
                continue
            }

            if ($child.PSIsContainer) {
                $isReparse = (($child.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0)
                $script:Inventory.Add([pscustomobject]@{
                    root = $RootPath
                    relative_path = Get-RelativePathSafe -BasePath $RootPath -FullPath $child.FullName
                    full_path = $child.FullName
                    entry_type = if ($isReparse) { 'DIRECTORY_REPARSE_POINT_NOT_FOLLOWED' } else { 'DIRECTORY' }
                    extension = ''
                    size_bytes = $null
                    last_write_utc = $child.LastWriteTimeUtc.ToString('o')
                    sha256 = ''
                    classification = if ($child.Name -eq '__pycache__') { 'GENERATED_CACHE_DIRECTORY' } else { 'DIRECTORY' }
                    hash_status = 'NOT_APPLICABLE'
                })
                if (-not $isReparse) { $stack.Push($child.FullName) }
                continue
            }

            $ext = $child.Extension.ToLowerInvariant()
            $hash = ''
            $hashStatus = 'NOT_COMPUTED'
            try {
                $hash = Get-Sha256 -LiteralPath $child.FullName
                $hashStatus = 'PASS_SHA256_COMPUTED'
            } catch {
                $hashStatus = 'HASH_ERROR'
                Add-AuditError -Stage 'FILE_HASH' -Path $child.FullName -Message $_.Exception.Message
            }

            $script:Inventory.Add([pscustomobject]@{
                root = $RootPath
                relative_path = Get-RelativePathSafe -BasePath $RootPath -FullPath $child.FullName
                full_path = $child.FullName
                entry_type = 'FILE'
                extension = $ext
                size_bytes = [long]$child.Length
                last_write_utc = $child.LastWriteTimeUtc.ToString('o')
                sha256 = $hash
                classification = Get-Classification -Path $child.FullName -Extension $ext
                hash_status = $hashStatus
            })
        }
    }
}

function Read-ZipArchives {
    Add-Type -AssemblyName System.IO.Compression -ErrorAction SilentlyContinue
    Add-Type -AssemblyName System.IO.Compression.FileSystem -ErrorAction SilentlyContinue

    $archives = @($script:Inventory | Where-Object { $_.entry_type -eq 'FILE' -and $_.extension -eq '.zip' })
    foreach ($archive in $archives) {
        $zip = $null
        try {
            $zip = [System.IO.Compression.ZipFile]::OpenRead($archive.full_path)
            foreach ($entry in $zip.Entries) {
                $entryHash = ''
                $status = 'DIRECTORY_ENTRY'
                if (-not $entry.FullName.EndsWith('/')) {
                    $stream = $null
                    $sha = $null
                    try {
                        $stream = $entry.Open()
                        $sha = [System.Security.Cryptography.SHA256]::Create()
                        $entryHash = ([Convert]::ToHexString($sha.ComputeHash($stream))).ToLowerInvariant()
                        $status = 'PASS_ENTRY_SHA256_COMPUTED'
                    } catch {
                        $status = 'ENTRY_HASH_ERROR'
                        Add-AuditError -Stage 'ZIP_ENTRY_HASH' -Path ($archive.full_path + '!' + $entry.FullName) -Message $_.Exception.Message
                    } finally {
                        if ($stream) { $stream.Dispose() }
                        if ($sha) { $sha.Dispose() }
                    }
                }
                $script:ZipEntries.Add([pscustomobject]@{
                    archive_path = $archive.full_path
                    archive_sha256 = $archive.sha256
                    entry_path = $entry.FullName
                    uncompressed_size = [long]$entry.Length
                    compressed_size = [long]$entry.CompressedLength
                    entry_sha256 = $entryHash
                    status = $status
                })
            }
        } catch {
            Add-AuditError -Stage 'ZIP_READ' -Path $archive.full_path -Message $_.Exception.Message
        } finally {
            if ($zip) { $zip.Dispose() }
        }
    }
}

function Read-ChecksumManifests {
    $sumFiles = @($script:Inventory | Where-Object {
        $_.entry_type -eq 'FILE' -and ($_.full_path -match '(?i)(^|\\)(SHA256SUMS?(\.[^\\]+)?|[^\\]+\.sha256)$')
    })

    foreach ($sumFile in $sumFiles) {
        try {
            $lines = Get-Content -LiteralPath $sumFile.full_path -ErrorAction Stop
            foreach ($line in $lines) {
                $trimmed = ([string]$line).Trim()
                if ([string]::IsNullOrWhiteSpace($trimmed) -or $trimmed.StartsWith('#')) { continue }

                $expected = ''
                $name = ''
                if ($trimmed -match '^(?<hash>[A-Fa-f0-9]{64})\s+\*?(?<name>.+)$') {
                    $expected = $Matches.hash.ToLowerInvariant()
                    $name = $Matches.name.Trim().Trim('"')
                } elseif ($trimmed -match '^SHA256\s+\((?<name>.+)\)\s*=\s*(?<hash>[A-Fa-f0-9]{64})$') {
                    $expected = $Matches.hash.ToLowerInvariant()
                    $name = $Matches.name.Trim().Trim('"')
                } else {
                    $script:ChecksumResults.Add([pscustomobject]@{
                        manifest_path = $sumFile.full_path
                        entry = $trimmed
                        expected_sha256 = ''
                        resolved_path = ''
                        actual_sha256 = ''
                        result = 'UNPARSED_LINE'
                    })
                    continue
                }

                $candidatePath = if ([System.IO.Path]::IsPathRooted($name)) { $name } else { Join-Path (Split-Path -Parent $sumFile.full_path) $name }
                $resolved = ''
                $actual = ''
                $result = 'MISSING_REFERENCE'
                if (Test-Path -LiteralPath $candidatePath -PathType Leaf) {
                    $resolved = (Get-Item -LiteralPath $candidatePath).FullName
                    $row = $script:Inventory | Where-Object { $_.full_path -eq $resolved -and $_.entry_type -eq 'FILE' } | Select-Object -First 1
                    if ($row) { $actual = $row.sha256 } else { $actual = Get-Sha256 -LiteralPath $resolved }
                    $result = if ($actual -eq $expected) { 'PASS_HASH_MATCH' } else { 'FAIL_HASH_MISMATCH' }
                } else {
                    $baseNameMatches = @($script:Inventory | Where-Object { $_.entry_type -eq 'FILE' -and (Split-Path -Leaf $_.full_path) -eq (Split-Path -Leaf $name) })
                    if ($baseNameMatches.Count -eq 1) {
                        $resolved = $baseNameMatches[0].full_path
                        $actual = $baseNameMatches[0].sha256
                        $result = if ($actual -eq $expected) { 'PASS_HASH_MATCH_BASENAME_RESOLVED' } else { 'FAIL_HASH_MISMATCH_BASENAME_RESOLVED' }
                    } elseif ($baseNameMatches.Count -gt 1) {
                        $result = 'AMBIGUOUS_BASENAME'
                    }
                }
                $script:ChecksumResults.Add([pscustomobject]@{
                    manifest_path = $sumFile.full_path
                    entry = $name
                    expected_sha256 = $expected
                    resolved_path = $resolved
                    actual_sha256 = $actual
                    result = $result
                })
            }
        } catch {
            Add-AuditError -Stage 'CHECKSUM_MANIFEST' -Path $sumFile.full_path -Message $_.Exception.Message
        }
    }
}

function Read-ReceiptSummaries {
    $jsonFiles = @($script:Inventory | Where-Object { $_.entry_type -eq 'FILE' -and $_.extension -eq '.json' })
    $interesting = $jsonFiles | Where-Object {
        $_.full_path -match '(?i)receipt|manifest|bundle|validation|probe|adapter'
    }
    foreach ($file in $interesting) {
        try {
            $obj = Get-Content -LiteralPath $file.full_path -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
            $fields = @()
            foreach ($key in @('schema','schema_id','schema_version','status','overall_status','result','run_id','run','commit','commit_sha','head','head_sha','timestamp','created_at','python_version','test_count','tests_run','passed','failed','skipped','sha256','source_sha256')) {
                $property = $obj.PSObject.Properties[$key]
                if ($null -ne $property) {
                    $value = [string]$property.Value
                    if ($value.Length -gt 500) { $value = $value.Substring(0,500) }
                    $fields += ($key + '=' + $value)
                }
            }
            $script:ReceiptResults.Add([pscustomobject]@{
                path = $file.full_path
                sha256 = $file.sha256
                parse_status = 'PASS_JSON_PARSE_ONLY_NOT_EVIDENCE_VERIFICATION'
                top_level_fields = ($obj.PSObject.Properties.Name -join ';')
                key_values = ($fields -join ' | ')
            })
        } catch {
            $script:ReceiptResults.Add([pscustomobject]@{
                path = $file.full_path
                sha256 = $file.sha256
                parse_status = 'FAIL_JSON_PARSE'
                top_level_fields = ''
                key_values = $_.Exception.Message
            })
            Add-AuditError -Stage 'JSON_PARSE' -Path $file.full_path -Message $_.Exception.Message
        }
    }
}

function Invoke-GitReadOnly {
    param([string]$WorkingDirectory, [string[]]$GitArguments)
    $output = & git -C $WorkingDirectory @GitArguments 2>&1
    $code = $LASTEXITCODE
    return [pscustomobject]@{ exit_code = $code; output = (($output | ForEach-Object { [string]$_ }) -join "`n").Trim() }
}

function Read-GitRepositories {
    if (-not [string]::IsNullOrWhiteSpace($RepoRoot)) {
        if (Test-Path -LiteralPath $RepoRoot -PathType Container) {
            [void]$script:GitRoots.Add((Get-Item -LiteralPath $RepoRoot).FullName)
        } else {
            Add-AuditError -Stage 'EXPLICIT_REPO_ROOT' -Path $RepoRoot -Message 'REPO_ROOT_NOT_FOUND'
        }
    }

    $gitCommand = Get-Command git -ErrorAction SilentlyContinue
    foreach ($repo in ($script:GitRoots | Sort-Object)) {
        if (-not $gitCommand) {
            $script:GitResults.Add([pscustomobject]@{ repo_root=$repo; identity='GIT_NOT_INSTALLED'; origin=''; branch=''; head=''; status='NOT_TESTED'; status_detail=''; expected_repository='NOT_TESTED' })
            continue
        }

        $top = Invoke-GitReadOnly -WorkingDirectory $repo -GitArguments @('rev-parse','--show-toplevel')
        $head = Invoke-GitReadOnly -WorkingDirectory $repo -GitArguments @('rev-parse','HEAD')
        $branch = Invoke-GitReadOnly -WorkingDirectory $repo -GitArguments @('branch','--show-current')
        $status = Invoke-GitReadOnly -WorkingDirectory $repo -GitArguments @('status','--porcelain=v2','--branch')
        $origin = Invoke-GitReadOnly -WorkingDirectory $repo -GitArguments @('remote','get-url','origin')
        $originText = $origin.output -replace '(?i)(https?://)[^/@]+@','$1[REDACTED]@'
        $identity = if ($top.exit_code -eq 0) { 'GIT_REPOSITORY_READ' } else { 'NOT_A_GIT_REPOSITORY' }
        $expected = if ($originText -match '(?i)github\.com[:/]RalphCraythorne/Axi0mPr1me(?:\.git)?$') { 'MATCHES_AXI0MPR1ME_REMOTE' } elseif ($origin.exit_code -eq 0) { 'DIFFERENT_OR_UNCONFIRMED_REMOTE' } else { 'NO_ORIGIN_REMOTE' }
        $statusLabel = if ($status.exit_code -ne 0) { 'STATUS_READ_FAILED' } elseif ($status.output -match '(?m)^1 |^2 |^u |^\? ') { 'DIRTY_OR_UNTRACKED' } else { 'CLEAN_OR_BRANCH_HEADER_ONLY' }

        $script:GitResults.Add([pscustomobject]@{
            repo_root = $repo
            identity = $identity
            git_toplevel = $top.output
            origin = $originText
            branch = $branch.output
            head = $head.output
            status = $statusLabel
            status_detail = $status.output
            expected_repository = $expected
        })
    }
}

# Capture environment and verify that the required tools are identifiable.
$environment = [ordered]@{
    captured_local = (Get-Date).ToString('o')
    captured_utc = (Get-Date).ToUniversalTime().ToString('o')
    timezone = (Get-TimeZone).Id
    powershell_version = $PSVersionTable.PSVersion.ToString()
    os_platform = [System.Runtime.InteropServices.RuntimeInformation]::OSDescription
    git_path = (Get-Command git -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty Source -ErrorAction SilentlyContinue)
    git_version = ''
    python_path = (Get-Command python -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty Source -ErrorAction SilentlyContinue)
    python_version = ''
    py_launcher_path = (Get-Command py -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty Source -ErrorAction SilentlyContinue)
    py_launcher_versions = ''
}
if ($environment.git_path) {
    $v = & git --version 2>&1
    $environment.git_version = (($v | ForEach-Object { [string]$_ }) -join ' ').Trim()
}
if ($environment.python_path) {
    $v = & python --version 2>&1
    $environment.python_version = (($v | ForEach-Object { [string]$_ }) -join ' ').Trim()
}
if ($environment.py_launcher_path) {
    $v = & py -0p 2>&1
    $environment.py_launcher_versions = (($v | ForEach-Object { [string]$_ }) -join "`n").Trim()
}

foreach ($root in $Roots) { Read-SourceTree -RootPath $root }
Read-ZipArchives
Read-ChecksumManifests
Read-ReceiptSummaries
Read-GitRepositories

# Detect exact-content duplicates using SHA-256; retain all source locations.
$duplicateGroups = @(
    $script:Inventory |
      Where-Object { $_.entry_type -eq 'FILE' -and $_.sha256 } |
      Group-Object -Property sha256 |
      Where-Object { $_.Count -gt 1 } |
      ForEach-Object {
          [pscustomobject]@{
              sha256 = $_.Name
              count = $_.Count
              paths = (@($_.Group | ForEach-Object { $_.full_path }) -join ' | ')
          }
      }
)

$runStamp = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
if (-not (Test-Path -LiteralPath $OutputParent)) {
    New-Item -ItemType Directory -Path $OutputParent -Force | Out-Null
}
$outputDir = Join-Path $OutputParent "AVERI_AUDIT_$runStamp"
New-Item -ItemType Directory -Path $outputDir -ErrorAction Stop | Out-Null

$script:Inventory | Sort-Object root,relative_path | Export-Csv -LiteralPath (Join-Path $outputDir 'INVENTORY.csv') -NoTypeInformation -Encoding utf8
$script:ZipEntries | Sort-Object archive_path,entry_path | Export-Csv -LiteralPath (Join-Path $outputDir 'ZIP_CONTENTS.csv') -NoTypeInformation -Encoding utf8
$script:ChecksumResults | Export-Csv -LiteralPath (Join-Path $outputDir 'CHECKSUM_VERIFICATION.csv') -NoTypeInformation -Encoding utf8
$script:ReceiptResults | Export-Csv -LiteralPath (Join-Path $outputDir 'RECEIPT_JSON_SUMMARY.csv') -NoTypeInformation -Encoding utf8
$script:GitResults | Export-Csv -LiteralPath (Join-Path $outputDir 'GIT_REPOSITORIES.csv') -NoTypeInformation -Encoding utf8
$duplicateGroups | Export-Csv -LiteralPath (Join-Path $outputDir 'DUPLICATE_SHA256_GROUPS.csv') -NoTypeInformation -Encoding utf8
$environment | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $outputDir 'ENVIRONMENT.json') -Encoding utf8

$summary = [ordered]@{
    audit_status = if ($script:Errors.Count -eq 0) { 'COMPLETED_WITHOUT_AUDIT_ERRORS' } else { 'COMPLETED_WITH_AUDIT_ERRORS_REVIEW_REQUIRED' }
    scope_roots = $Roots
    output_directory = $outputDir
    captured_utc = (Get-Date).ToUniversalTime().ToString('o')
    file_count = @($script:Inventory | Where-Object entry_type -eq 'FILE').Count
    directory_count = @($script:Inventory | Where-Object entry_type -eq 'DIRECTORY').Count
    zip_archive_count = @($script:Inventory | Where-Object { $_.entry_type -eq 'FILE' -and $_.extension -eq '.zip' }).Count
    zip_entry_count = $script:ZipEntries.Count
    checksum_line_count = $script:ChecksumResults.Count
    checksum_pass_count = @($script:ChecksumResults | Where-Object result -like 'PASS*').Count
    checksum_fail_count = @($script:ChecksumResults | Where-Object result -like 'FAIL*').Count
    receipt_json_count = $script:ReceiptResults.Count
    git_repository_count = $script:GitResults.Count
    duplicate_hash_group_count = $duplicateGroups.Count
    audit_error_count = $script:Errors.Count
    limits = @(
        'No source code or test suite was executed.',
        'A valid JSON receipt was only parsed; its claims were not independently verified.',
        'A matching SHA-256 proves byte identity only, not correctness, authority or qualification.',
        'No files were moved, renamed, deleted, staged, committed, pushed or uploaded.'
    )
}
$summary | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $outputDir 'AUDIT_SUMMARY.json') -Encoding utf8
$script:Errors | Export-Csv -LiteralPath (Join-Path $outputDir 'AUDIT_ERRORS.csv') -NoTypeInformation -Encoding utf8
@"
AVeriTeC / PRIME source collection audit

Status: $($summary.audit_status)
Files: $($summary.file_count)
ZIP archives: $($summary.zip_archive_count)
ZIP entries inventoried and hashed: $($summary.zip_entry_count)
Checksum lines: $($summary.checksum_line_count)
Checksum passes: $($summary.checksum_pass_count)
Checksum fails: $($summary.checksum_fail_count)
JSON receipts/manifests parsed: $($summary.receipt_json_count)
Git repositories discovered: $($summary.git_repository_count)
Duplicate SHA-256 groups: $($summary.duplicate_hash_group_count)
Audit errors: $($summary.audit_error_count)

This was a read-only source audit. No project source or tests were executed.
No Git changes or uploads were performed.

Review GIT_REPOSITORIES.csv first. Only a repository whose origin is confirmed as
RalphCraythorne/Axi0mPr1me is eligible for the Axi0mPr1me publication workflow.
"@ | Set-Content -LiteralPath (Join-Path $outputDir 'AUDIT_README.txt') -Encoding utf8

Write-Host "AUDIT_STATUS=$($summary.audit_status)"
Write-Host "FILES=$($summary.file_count) ZIP_ENTRIES=$($summary.zip_entry_count) CHECKSUM_FAILS=$($summary.checksum_fail_count) GIT_REPOS=$($summary.git_repository_count) DUPLICATE_GROUPS=$($summary.duplicate_hash_group_count) ERRORS=$($summary.audit_error_count)"
Write-Host "OUTPUT=$outputDir"
