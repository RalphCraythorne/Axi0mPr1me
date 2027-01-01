# FILE: RUN_PRIME_ENGINE_TESTS_TESTONLY.ps1
# PURPOSE: Isolated Windows runner for the listed PRIME RECEIVE/REGISTER/CONVERT,
#          AVeriTeC blind-input and PROVE TEST_ONLY packages.
# STATUS: TEST_ONLY runner; no Git writes, package installation or source-tree edits.
# REQUIRES: PowerShell 7, Python 3.11+ via py -3.11 by default.
# NOTE: Source folders and ZIPs are copied/extracted into a unique evidence run folder.

[CmdletBinding()]
param(
    [string]$InputRoot = 'Z:\39_ENGINES',
    [string]$OutputRoot = '',
    [string]$PythonExe = 'py',
    [string[]]$PythonPrefixArgs = @('-3.11'),
    [string]$UpstreamAuditOutput = 'Z:\scratch_av\_AUDIT_RUNS\AVERI_AUDIT_20261231_124004_800',
    [string]$PreviousRunOutput = 'Z:\evidence_local\PRIME_SLICE_0052_20261231_094145',
    [int]$UpstreamAuditFiles = 641,
    [int]$UpstreamAuditZipEntries = 128,
    [int]$UpstreamAuditChecksumFails = 1,
    [int]$UpstreamAuditGitRepos = 1,
    [int]$UpstreamAuditDuplicateGroups = 75,
    [int]$UpstreamAuditErrors = 0,
    [switch]$Execute
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

function Get-FileSha256 {
    param([Parameter(Mandatory)][string]$Path)
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

function Get-TreeInventory {
    param([Parameter(Mandatory)][string]$Path)
    $files = @(Get-ChildItem -LiteralPath $Path -File -Recurse -Force | Where-Object {
        $parts = $_.FullName.Substring($Path.Length).TrimStart('\','/') -split '[\\/]'
        ($parts -notcontains '.git') -and
        ($parts -notcontains '__pycache__') -and
        ($parts -notcontains '.pytest_cache') -and
        ($parts -notcontains '.venv') -and
        ($parts -notcontains 'venv') -and
        ($parts -notcontains 'node_modules') -and
        ($_.Extension -ne '.pyc')
    })
    $rows = foreach ($file in $files) {
        $relative = $file.FullName.Substring($Path.Length).TrimStart('\','/').Replace('\','/')
        [pscustomobject]@{
            path = $relative
            sha256 = Get-FileSha256 -Path $file.FullName
            size = $file.Length
        }
    }
    $ordered = @($rows | Sort-Object path)
    $material = ($ordered | ForEach-Object { "$($_.path)|$($_.sha256)|$($_.size)" }) -join "`n"
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($material)
    $hasher = [System.Security.Cryptography.SHA256]::Create()
    try { $treeHash = ([Convert]::ToHexString($hasher.ComputeHash($bytes))).ToLowerInvariant() }
    finally { $hasher.Dispose() }
    return [pscustomobject]@{ tree_sha256 = $treeHash; files = $ordered; file_count = $ordered.Count }
}

function Copy-DirectorySnapshot {
    param([string]$Source, [string]$Destination)
    New-Item -ItemType Directory -Path $Destination -Force | Out-Null
    $base = (Get-Item -LiteralPath $Source).FullName.TrimEnd('\','/')
    $files = @(Get-ChildItem -LiteralPath $base -File -Recurse -Force)
    foreach ($file in $files) {
        $relative = $file.FullName.Substring($base.Length).TrimStart('\','/')
        $parts = $relative -split '[\\/]'
        if (($parts -contains '.git') -or ($parts -contains '__pycache__') -or
            ($parts -contains '.pytest_cache') -or ($parts -contains '.venv') -or
            ($parts -contains 'venv') -or ($parts -contains 'node_modules') -or
            ($file.Extension -eq '.pyc')) { continue }
        if (($file.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
            throw "BLOCKED_REPARSE_POINT: $($file.FullName)"
        }
        $target = Join-Path $Destination $relative
        $parent = Split-Path -Parent $target
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
        Copy-Item -LiteralPath $file.FullName -Destination $target
    }
}

function Expand-SafeZip {
    param([string]$ZipPath, [string]$Destination)
    New-Item -ItemType Directory -Path $Destination -Force | Out-Null
    $archive = [System.IO.Compression.ZipFile]::OpenRead($ZipPath)
    $seen = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
    $count = 0
    $total = [int64]0
    try {
        foreach ($entry in $archive.Entries) {
            $count++
            if ($count -gt 10000) { throw 'ZIP_ENTRY_LIMIT_EXCEEDED' }
            if ([string]::IsNullOrWhiteSpace($entry.FullName)) { continue }
            $name = $entry.FullName.Replace('\','/')
            if ($name.StartsWith('/') -or $name -match '^[A-Za-z]:' -or
                ($name.Split('/') -contains '..') -or $name.Contains(':') -or $name.Contains([char]0)) {
                throw "ZIP_PATH_TRAVERSAL_BLOCKED: $($entry.FullName)"
            }
            if ($name.EndsWith('/')) { continue }
            if (-not $seen.Add($name)) { throw "ZIP_DUPLICATE_ENTRY_BLOCKED: $name" }
            $total += [int64]$entry.Length
            if ($total -gt 1GB) { throw 'ZIP_UNCOMPRESSED_SIZE_LIMIT_EXCEEDED' }

            $destinationPath = [IO.Path]::GetFullPath((Join-Path $Destination ($name.Replace('/','\'))))
            $rootFull = [IO.Path]::GetFullPath($Destination).TrimEnd('\') + '\'
            if (-not $destinationPath.StartsWith($rootFull, [StringComparison]::OrdinalIgnoreCase)) {
                throw "ZIP_PATH_ESCAPE_BLOCKED: $name"
            }
            New-Item -ItemType Directory -Path (Split-Path -Parent $destinationPath) -Force | Out-Null
            $input = $entry.Open()
            try {
                $output = [IO.File]::Open($destinationPath, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
                try { $input.CopyTo($output); $output.Flush($true) }
                finally { $output.Dispose() }
            }
            finally { $input.Dispose() }
        }
    }
    finally { $archive.Dispose() }
    return [pscustomobject]@{ entry_count = $count; uncompressed_bytes = $total }
}

function Test-ChecksumManifests {
    param([string]$Root)
    $manifests = @(Get-ChildItem -LiteralPath $Root -File -Recurse -Force | Where-Object {
        $_.Name -match '^(SHA256SUMS.*|sha256sum.*|CHECKSUMS.*)\.(txt|sha256|sha)?$'
    })
    if ($manifests.Count -eq 0) {
        return [pscustomobject]@{ status = 'NO_MANIFEST_PRESENT'; checked = 0; failed = 0; details = @() }
    }
    $details = [System.Collections.Generic.List[object]]::new()
    $checked = 0
    $failed = 0
    foreach ($manifest in $manifests) {
        foreach ($line in Get-Content -LiteralPath $manifest.FullName) {
            if ($line -match '^\s*(?<hash>[A-Fa-f0-9]{64})\s+[* ]?(?<file>.+?)\s*$') {
                $expected = $Matches.hash.ToLowerInvariant()
                $relative = $Matches.file.Trim().Trim('"').Replace('/','\')
                $candidate = Join-Path $Root $relative
                if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) {
                    $matchesByName = @(Get-ChildItem -LiteralPath $Root -File -Recurse | Where-Object Name -eq (Split-Path -Leaf $relative))
                    if ($matchesByName.Count -eq 1) { $candidate = $matchesByName[0].FullName }
                }
                if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) {
                    $failed++
                    $details.Add([pscustomobject]@{ manifest = $manifest.Name; file = $relative; status = 'MISSING' })
                    continue
                }
                $checked++
                $actual = Get-FileSha256 -Path $candidate
                if ($actual -ne $expected) {
                    $failed++
                    $details.Add([pscustomobject]@{ manifest = $manifest.Name; file = $relative; expected = $expected; actual = $actual; status = 'MISMATCH' })
                } else {
                    $details.Add([pscustomobject]@{ manifest = $manifest.Name; file = $relative; status = 'PASS' })
                }
            }
        }
    }
    $status = if ($failed -gt 0) { 'FAIL' } elseif ($checked -gt 0) { 'PASS' } else { 'MANIFEST_UNPARSED' }
    return [pscustomobject]@{ status = $status; checked = $checked; failed = $failed; details = @($details) }
}

function Invoke-PythonLogged {
    param(
        [string[]]$Arguments,
        [string]$WorkingDirectory,
        [string]$LogPath
    )
    Push-Location $WorkingDirectory
    try {
        $invokeArgs = @()
        $invokeArgs += $PythonPrefixArgs
        $invokeArgs += $Arguments
        $output = & $PythonExe @invokeArgs 2>&1
        $exitCode = $LASTEXITCODE
        $output | Out-File -LiteralPath $LogPath -Encoding utf8
        return [pscustomobject]@{ exit_code = $exitCode; output = ($output -join "`n"); log = $LogPath }
    }
    finally { Pop-Location }
}

function Run-PythonTests {
    param([string]$Name, [string]$Root, [bool]$HasPytest)
    $tests = @(Get-ChildItem -LiteralPath $Root -File -Recurse | Where-Object {
        $_.Name -like 'test_*.py' -or $_.Name -like '*_test.py'
    })
    if ($tests.Count -eq 0) {
        return [pscustomobject]@{ name = $Name; status = 'NOT_TESTED'; reason = 'No conventional test_*.py or *_test.py files found.'; test_files = 0; exit_code = $null; log = $null }
    }
    if (-not $HasPytest) {
        $pytestUse = @(Select-String -LiteralPath $tests.FullName -Pattern '^\s*(import pytest|from pytest|@pytest\.|pytest\.)' -SimpleMatch:$false)
        if ($pytestUse.Count -gt 0) {
            return [pscustomobject]@{ name = $Name; status = 'BLOCKED'; reason = 'Tests use pytest, but pytest is not installed. Runner will not install packages.'; test_files = $tests.Count; exit_code = $null; log = $null }
        }
    }
    $safeName = ($Name -replace '[^A-Za-z0-9_.-]','_')
    $log = Join-Path $OutputRoot "logs\$safeName.log"
    if ($HasPytest) {
        $r = Invoke-PythonLogged -Arguments @('-m','pytest','-q',$Root) -WorkingDirectory $Root -LogPath $log
        $command = 'pytest'
    } else {
        $r = Invoke-PythonLogged -Arguments @('-m','unittest','discover','-s',$Root,'-p','test_*.py','-v') -WorkingDirectory $Root -LogPath $log
        $command = 'unittest discover'
    }
    return [pscustomobject]@{
        name = $Name
        status = if ($r.exit_code -eq 0) { 'PASS' } else { 'FAIL' }
        command = $command
        test_files = $tests.Count
        exit_code = $r.exit_code
        log = $r.log
        output_tail = (($r.output -split "`n" | Select-Object -Last 18) -join "`n")
    }
}

function Write-Json {
    param([string]$Path, [object]$Value)
    $json = $Value | ConvertTo-Json -Depth 30
    [IO.File]::WriteAllText($Path, $json + [Environment]::NewLine, [Text.UTF8Encoding]::new($false))
}

$start = Get-Date
if (-not $OutputRoot) {
    $stamp = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
    $OutputRoot = "Z:\evidence_local\PRIME_ENGINE_TEST_RUN_$stamp"
}
if (Test-Path -LiteralPath $OutputRoot) {
    throw "OutputRoot already exists; refusing to overwrite: $OutputRoot"
}
New-Item -ItemType Directory -Path $OutputRoot -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $OutputRoot 'logs') -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $OutputRoot 'source_snapshots') -Force | Out-Null

$results = [System.Collections.Generic.List[object]]::new()
$inputInventory = [System.Collections.Generic.List[object]]::new()
$overall = 'PARTIAL'
$pythonVersion = 'NOT_AVAILABLE'
$pytestAvailable = $false

if (-not (Test-Path -LiteralPath $InputRoot -PathType Container)) {
    $results.Add([pscustomobject]@{ name = 'INPUT_ROOT'; status = 'BLOCKED'; reason = "Input root not found: $InputRoot" })
    $overall = 'BLOCKED'
} else {
    $versionOutput = & $PythonExe @PythonPrefixArgs --version 2>&1
    $pyExit = $LASTEXITCODE
    $pythonVersion = ($versionOutput -join ' ').Trim()
    if ($pyExit -ne 0 -or $pythonVersion -notmatch 'Python\s+(?<major>\d+)\.(?<minor>\d+)') {
        $results.Add([pscustomobject]@{ name = 'PYTHON_ENVIRONMENT'; status = 'BLOCKED'; output = $pythonVersion; exit_code = $pyExit })
        $overall = 'BLOCKED'
    } elseif ([int]$Matches.major -lt 3 -or ([int]$Matches.major -eq 3 -and [int]$Matches.minor -lt 11)) {
        $results.Add([pscustomobject]@{ name = 'PYTHON_ENVIRONMENT'; status = 'BLOCKED'; reason = 'Python 3.11+ required by current project rules.'; output = $pythonVersion })
        $overall = 'BLOCKED'
    } else {
        $results.Add([pscustomobject]@{ name = 'PYTHON_ENVIRONMENT'; status = 'PASS'; output = $pythonVersion })
        $probe = & $PythonExe @PythonPrefixArgs -c "import importlib.util; print('YES' if importlib.util.find_spec('pytest') else 'NO')" 2>&1
        $pytestAvailable = (($LASTEXITCODE -eq 0) -and (($probe -join '').Trim() -eq 'YES'))
    }

    $packages = @(
        @{ name='PRIME_AVERITEC_BLIND_INPUT_TESTONLY'; folder='PRIME_AVERITEC_BLIND_INPUT_TESTONLY'; zip='PRIME_AVERITEC_BLIND_INPUT_TESTONLY.zip' },
        @{ name='PRIME_ENGINES_001_003_TEST_ONLY'; folder='PRIME_ENGINES_001_003_TEST_ONLY'; zip='PRIME_ENGINES_001_003_TEST_ONLY.zip' },
        @{ name='PRIME_RECEIVE_ENGINE_001_TEST_ONLY'; folder='PRIME_RECEIVE_ENGINE_001_TEST_ONLY'; zip='PRIME_RECEIVE_ENGINE_001_TEST_ONLY.zip' },
        @{ name='PRIME_REGISTER_ENGINE_002_TEST_ONLY'; folder='PRIME_REGISTER_ENGINE_002_TEST_ONLY'; zip='PRIME_REGISTER_ENGINE_002_TEST_ONLY.zip' }
    )

    foreach ($package in $packages) {
        if ($overall -eq 'BLOCKED') {
            $results.Add([pscustomobject]@{ name = $package.name; status = 'NOT_TESTED'; reason = 'Python/input environment is blocked; no tests executed.' })
            continue
        }
        $folderSource = Join-Path $InputRoot $package.folder
        $zipSource = Join-Path $InputRoot $package.zip
        $folderExists = Test-Path -LiteralPath $folderSource -PathType Container
        $zipExists = Test-Path -LiteralPath $zipSource -PathType Leaf
        if (-not $folderExists -and -not $zipExists) {
            $results.Add([pscustomobject]@{ name = $package.name; status = 'NOT_AVAILABLE'; reason = 'Neither listed folder nor ZIP exists.' })
            continue
        }

        $folderSnapshot = $null
        $zipSnapshot = $null
        $zipInfo = $null
        if ($folderExists) {
            $folderSnapshot = Join-Path $OutputRoot "source_snapshots\$($package.name)_DIR"
            Copy-DirectorySnapshot -Source $folderSource -Destination $folderSnapshot
        }
        if ($zipExists) {
            $zipSnapshot = Join-Path $OutputRoot "source_snapshots\$($package.name)_ZIP"
            $zipInfo = Expand-SafeZip -ZipPath $zipSource -Destination $zipSnapshot
        }
        $folderTree = if ($folderSnapshot) { Get-TreeInventory -Path $folderSnapshot } else { $null }
        $zipTree = if ($zipSnapshot) { Get-TreeInventory -Path $zipSnapshot } else { $null }
        $folderChecks = if ($folderSnapshot) { Test-ChecksumManifests -Root $folderSnapshot } else { $null }
        $zipChecks = if ($zipSnapshot) { Test-ChecksumManifests -Root $zipSnapshot } else { $null }

        $same = ($folderTree -and $zipTree -and $folderTree.tree_sha256 -eq $zipTree.tree_sha256)
        if ($same) {
            $selected = $folderSnapshot
            $selectedTree = $folderTree
            $checks = $folderChecks
            $sourceRelation = 'ZIP_AND_FOLDER_IDENTICAL; ZIP_EXTRACTION_VALIDATED; RUN_FOLDER_COPY_ONCE'
        } elseif ($folderSnapshot -and $zipSnapshot) {
            $selected = $folderSnapshot
            $selectedTree = $folderTree
            $checks = $folderChecks
            $sourceRelation = 'ZIP_AND_FOLDER_DIFFER; BOTH SNAPSHOTS_RETAINED; FOLDER_COPY_SELECTED; ZIP TESTS ALSO RUN BELOW'
        } elseif ($folderSnapshot) {
            $selected = $folderSnapshot
            $selectedTree = $folderTree
            $checks = $folderChecks
            $sourceRelation = 'FOLDER_ONLY'
        } else {
            $selected = $zipSnapshot
            $selectedTree = $zipTree
            $checks = $zipChecks
            $sourceRelation = 'ZIP_ONLY'
        }

        $inputInventory.Add([pscustomobject]@{
            name = $package.name
            folder_present = $folderExists
            zip_present = $zipExists
            folder_tree_sha256 = if ($folderTree) { $folderTree.tree_sha256 } else { $null }
            zip_tree_sha256 = if ($zipTree) { $zipTree.tree_sha256 } else { $null }
            folder_checksum = if ($folderChecks) { $folderChecks.status } else { $null }
            zip_checksum = if ($zipChecks) { $zipChecks.status } else { $null }
            zip_entries = if ($zipInfo) { $zipInfo.entry_count } else { $null }
            source_relation = $sourceRelation
        })

        $failedChecksum = (($checks -and $checks.status -eq 'FAIL') -or
            ($folderChecks -and $folderChecks.status -eq 'FAIL') -or
            ($zipChecks -and $zipChecks.status -eq 'FAIL'))
        if ($failedChecksum) {
            $results.Add([pscustomobject]@{ name = $package.name; status = 'BLOCKED'; reason = 'A package-local SHA256SUMS manifest failed. No tests executed for this package.' })
            continue
        }

        if (-not $Execute) {
            $results.Add([pscustomobject]@{ name = $package.name; status = 'NOT_TESTED'; reason = 'Preflight only; rerun with -Execute.'; files = $selectedTree.file_count; tree_sha256 = $selectedTree.tree_sha256; source_relation = $sourceRelation })
            continue
        }

        $results.Add((Run-PythonTests -Name ($package.name + '_FOLDER_OR_ZIP') -Root $selected -HasPytest $pytestAvailable))

        if ($folderSnapshot -and $zipSnapshot -and -not $same) {
            if (-not $Execute) { continue }
            if (($zipChecks -and $zipChecks.status -eq 'FAIL')) {
                $results.Add([pscustomobject]@{ name = ($package.name + '_ZIP'); status = 'BLOCKED'; reason = 'ZIP snapshot checksum manifest failed.' })
            } else {
                $results.Add((Run-PythonTests -Name ($package.name + '_ZIP') -Root $zipSnapshot -HasPytest $pytestAvailable))
            }
        }
    }

    # Snapshot and test the separately listed top-level RECEIVE files, if present.
    $standaloneDir = Join-Path $OutputRoot 'source_snapshots\STANDALONE_RECEIVE_AND_AVERITEC'
    New-Item -ItemType Directory -Path $standaloneDir -Force | Out-Null
    $standaloneNames = @(
        'test_007_10_POS01_RECEIVE_RCV.py',
        '007.10_POS01_RECEIVE_RCV.py',
        'averitec_blind_input.py',
        'README.md'
    )
    foreach ($name in $standaloneNames) {
        $source = Join-Path $InputRoot $name
        if (Test-Path -LiteralPath $source -PathType Leaf) {
            Copy-Item -LiteralPath $source -Destination (Join-Path $standaloneDir $name)
        }
    }
    $standaloneTest = Join-Path $standaloneDir 'test_007_10_POS01_RECEIVE_RCV.py'
    if (Test-Path -LiteralPath $standaloneTest -PathType Leaf) {
        if ($Execute -and $overall -ne 'BLOCKED') {
            $r = Invoke-PythonLogged -Arguments @($standaloneTest) -WorkingDirectory $standaloneDir -LogPath (Join-Path $OutputRoot 'logs\STANDALONE_RECEIVE.log')
            $results.Add([pscustomobject]@{ name='STANDALONE_RECEIVE_TEST'; status=if($r.exit_code -eq 0){'PASS'}else{'FAIL'}; command='python test_007_10_POS01_RECEIVE_RCV.py'; exit_code=$r.exit_code; log=$r.log })
        } else {
            $results.Add([pscustomobject]@{ name='STANDALONE_RECEIVE_TEST'; status='NOT_TESTED'; reason='Preflight only or Python environment blocked.' })
        }
    } else {
        $results.Add([pscustomobject]@{ name='STANDALONE_RECEIVE_TEST'; status='NOT_AVAILABLE'; reason='Top-level test file not found.' })
    }

    # The PROVE package is delivered separately and is TEST_ONLY.
    $proveZip = Join-Path $InputRoot 'PRIME_PROVE_TESTONLY_PACKAGE.zip'
    $proveFolder = Join-Path $InputRoot 'PRIME_PROVE_TESTONLY_PACKAGE'
    $proveSnapshot = Join-Path $OutputRoot 'source_snapshots\PRIME_PROVE_TESTONLY'
    if (Test-Path -LiteralPath $proveZip -PathType Leaf) {
        $proveZipInfo = Expand-SafeZip -ZipPath $proveZip -Destination $proveSnapshot
    } elseif (Test-Path -LiteralPath $proveFolder -PathType Container) {
        Copy-DirectorySnapshot -Source $proveFolder -Destination $proveSnapshot
    } else {
        $proveSnapshot = $null
        $results.Add([pscustomobject]@{ name='PROVE_TESTONLY'; status='NOT_AVAILABLE'; reason='Copy PRIME_PROVE_TESTONLY_PACKAGE.zip into InputRoot first.' })
    }
    if ($proveSnapshot) {
        $proveChecks = Test-ChecksumManifests -Root $proveSnapshot
        $proveTest = Join-Path $proveSnapshot '009.112_POS30_PROVE_PRV_TEST.py'
        if ($proveChecks.status -eq 'FAIL') {
            $results.Add([pscustomobject]@{ name='PROVE_TESTONLY'; status='BLOCKED'; reason='PROVE package checksum manifest failed.' })
        } elseif (-not (Test-Path -LiteralPath $proveTest -PathType Leaf)) {
            $results.Add([pscustomobject]@{ name='PROVE_TESTONLY'; status='BLOCKED'; reason='Allocated test file missing from the package.' })
        } elseif ($Execute -and $overall -ne 'BLOCKED') {
            $r = Invoke-PythonLogged -Arguments @($proveTest) -WorkingDirectory $proveSnapshot -LogPath (Join-Path $OutputRoot 'logs\PROVE_TESTONLY.log')
            $results.Add([pscustomobject]@{ name='PROVE_TESTONLY'; status=if($r.exit_code -eq 0){'PASS'}else{'FAIL'}; command='python 009.112_POS30_PROVE_PRV_TEST.py'; exit_code=$r.exit_code; log=$r.log; output_tail=(($r.output -split "`n" | Select-Object -Last 24) -join "`n") })
        } else {
            $results.Add([pscustomobject]@{ name='PROVE_TESTONLY'; status='NOT_TESTED'; reason='Preflight only or Python environment blocked.' })
        }
    }
}

$upstreamAudit = [pscustomobject]@{
    status = 'COMPLETED_WITHOUT_AUDIT_ERRORS'
    output = $UpstreamAuditOutput
    previous_run_output = $PreviousRunOutput
    files = $UpstreamAuditFiles
    zip_entries = $UpstreamAuditZipEntries
    checksum_fails = $UpstreamAuditChecksumFails
    git_repositories = $UpstreamAuditGitRepos
    duplicate_groups = $UpstreamAuditDuplicateGroups
    errors = $UpstreamAuditErrors
    disposition = if ($UpstreamAuditChecksumFails -gt 0) { 'WARNING_UNRESOLVED_CHECKSUM_FAILURE; selected packages are independently rechecked in this run; full 641-file audit is not declared clean.' } else { 'NO_UPSTREAM_CHECKSUM_FAILURE_REPORTED' }
}
$summary = [pscustomobject]@{
    schema = 'PRIME-ENGINE-TESTONLY-RUN'
    schema_version = '1.0.0'
    run_started = $start.ToString('o')
    run_finished = (Get-Date).ToString('o')
    timezone = [TimeZoneInfo]::Local.Id
    status = 'PENDING_RECALCULATION'
    execute_requested = [bool]$Execute
    repository_writes = 'NONE'
    package_installs = 'NONE'
    network_requests_by_runner = 'NONE'
    input_root = $InputRoot
    output_root = $OutputRoot
    powershell_version = $PSVersionTable.PSVersion.ToString()
    python_executable = $PythonExe
    python_prefix_args = $PythonPrefixArgs
    python_version = $pythonVersion
    pytest_available = $pytestAvailable
    upstream_audit = $upstreamAudit
    input_inventory = @($inputInventory)
    results = @($results)
}
$statuses = @($results | ForEach-Object { $_.status })
if ($statuses -contains 'FAIL') { $summary.status = 'FAIL' }
elseif ($statuses -contains 'BLOCKED') { $summary.status = 'BLOCKED' }
elseif (-not $Execute -or ($statuses -contains 'NOT_TESTED') -or ($statuses -contains 'NOT_AVAILABLE')) { $summary.status = 'PARTIAL' }
elseif ($statuses.Count -gt 0 -and ($statuses | Where-Object { $_ -ne 'PASS' }).Count -eq 0) { $summary.status = 'PASS_SELECTED_PACKAGES_ONLY' }
else { $summary.status = 'PARTIAL' }

Write-Json -Path (Join-Path $OutputRoot 'RUN_SUMMARY.json') -Value $summary
$summary | ConvertTo-Json -Depth 20 | Out-File -LiteralPath (Join-Path $OutputRoot 'RUN_SUMMARY_PRETTY.txt') -Encoding utf8
Write-Host "RUN_STATUS=$($summary.status)"
Write-Host "OUTPUT=$OutputRoot"
Write-Host "SUMMARY=$(Join-Path $OutputRoot 'RUN_SUMMARY.json')"
Write-Host "UPSTREAM_AUDIT_CHECKSUM_FAILS=$UpstreamAuditChecksumFails"
Write-Host "EXECUTE=$([bool]$Execute)"
if ($summary.status -eq 'FAIL') { exit 1 }
if ($summary.status -eq 'BLOCKED') { exit 2 }
exit 0
