# FILE ID: LOCAL TEST RUNNER — not a registered Axi0mPr1me source file
# PURPOSE: Run the supplied PRIME 001/002/003 and AVeriTeC TEST_ONLY suites on Windows.
# STATUS: Operator utility; PowerShell 7 target-host execution NOT_TESTED here.
# MUTATIONS: Creates a new _TEST_RUNS/<run-id> evidence directory only. Does not edit
# source files, extract over existing folders, install packages, use Git, or use network.
# AVeriTeC: Runs synthetic unit tests only; never invokes prediction, dataset projection,
# retrieval, a verifier, official scoring, MODE 1, or VERIFIED1.

[CmdletBinding()]
param(
    [string]$Root = 'Z:\39_ENGINES',
    [switch]$SkipArchives,
    [switch]$SkipExistingFolders,
    [switch]$SkipLooseRootTests
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if ($PSVersionTable.PSVersion.Major -lt 7) {
    throw "POWERSHELL_7_REQUIRED: current=$($PSVersionTable.PSVersion)"
}
$tokens = $null
$parseErrors = $null
[System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path, [ref]$tokens, [ref]$parseErrors) | Out-Null
if (@($parseErrors).Count -gt 0) {
    $parseErrors | Format-List Message, Extent | Out-String | Write-Error
    throw 'RUNNER_SELF_PARSE_FAILED'
}
if (-not (Test-Path -LiteralPath $Root -PathType Container)) {
    throw "ROOT_NOT_FOUND: $Root"
}
$Root = (Resolve-Path -LiteralPath $Root).Path

$runId = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssfffZ')
$runRoot = Join-Path $Root (Join-Path '_TEST_RUNS' $runId)
$archiveRoot = Join-Path $runRoot 'ARCHIVE_EXTRACTIONS'
$logRoot = Join-Path $runRoot 'LOGS'
New-Item -ItemType Directory -Path $archiveRoot -Force | Out-Null
New-Item -ItemType Directory -Path $logRoot -Force | Out-Null

$script:Results = [System.Collections.Generic.List[object]]::new()
$script:PythonCandidates = @{}

function Add-Result {
    param(
        [string]$Area,
        [string]$Status,
        [string]$Detail,
        [string]$Log = '',
        [int]$ExitCode = -1
    )
    $script:Results.Add([pscustomobject]@{
        area = $Area
        status = $Status
        detail = $Detail
        log = $Log
        exit_code = $ExitCode
    }) | Out-Null
}

function Get-PythonCandidates {
    $candidates = @{}
    $py = Get-Command py -ErrorAction SilentlyContinue
    if ($null -ne $py) {
        foreach ($version in @('3.15','3.14','3.13','3.12','3.11')) {
            $probe = & $py.Source "-$version" --version 2>&1
            if ($LASTEXITCODE -eq 0) {
                $line = ($probe | Out-String).Trim()
                $candidates[$version] = [pscustomobject]@{ exe = $py.Source; prefix = @("-$version"); version = $line }
            }
        }
    }
    $python = Get-Command python -ErrorAction SilentlyContinue
    if ($null -ne $python) {
        $probe = & $python.Source --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            $line = ($probe | Out-String).Trim()
            if ($line -match 'Python\s+(\d+)\.(\d+)') {
                $key = "$($Matches[1]).$($Matches[2])"
                if (-not $candidates.ContainsKey($key)) {
                    $candidates[$key] = [pscustomobject]@{ exe = $python.Source; prefix = @(); version = $line }
                }
            }
        }
    }
    return $candidates
}

$script:PythonCandidates = Get-PythonCandidates

function Select-Python {
    param([Version]$Minimum)
    $eligible = @()
    foreach ($key in $script:PythonCandidates.Keys) {
        try {
            $version = [Version]($key + '.0')
            if ($version -ge $Minimum) { $eligible += [pscustomobject]@{ key=$key; version=$version; value=$script:PythonCandidates[$key] } }
        } catch { }
    }
    if ($eligible.Count -eq 0) { return $null }
    return ($eligible | Sort-Object version -Descending | Select-Object -First 1).value
}

function Invoke-PythonCheck {
    param(
        [string]$Area,
        [string]$WorkingDirectory,
        [string[]]$Arguments,
        [string]$LogName,
        [Version]$Minimum = [Version]'3.11.0'
    )
    $python = Select-Python -Minimum $Minimum
    if ($null -eq $python) {
        Add-Result -Area $Area -Status 'BLOCKED' -Detail "Python $Minimum or later is not available; detected=$(@($script:PythonCandidates.Keys) -join ',')"
        return $false
    }
    $logPath = Join-Path $logRoot $LogName
    $allArgs = @($python.prefix) + $Arguments
    $display = "{0} {1}" -f $python.exe, ($allArgs -join ' ')
    $code = -1
    Push-Location -LiteralPath $WorkingDirectory
    try {
        "RUN_ID=$runId" | Set-Content -LiteralPath $logPath -Encoding utf8
        "PYTHON=$($python.version)" | Add-Content -LiteralPath $logPath -Encoding utf8
        "CWD=$WorkingDirectory" | Add-Content -LiteralPath $logPath -Encoding utf8
        "COMMAND=$display" | Add-Content -LiteralPath $logPath -Encoding utf8
        & $python.exe @allArgs *>> $logPath
        $code = $LASTEXITCODE
    }
    catch {
        $_ | Out-String | Add-Content -LiteralPath $logPath -Encoding utf8
        $code = 998
    }
    finally {
        Pop-Location
    }
    $warnings = 0
    if (Test-Path -LiteralPath $logPath) {
        $warnings = @(Select-String -LiteralPath $logPath -Pattern 'ResourceWarning|DeprecationWarning|SyntaxWarning' -SimpleMatch:$false -ErrorAction SilentlyContinue).Count
    }
    $status = if ($code -eq 0) { 'PASS' } else { 'FAIL' }
    $detail = "python=$($python.version); command=$display; warning_lines=$warnings"
    Add-Result -Area $Area -Status $status -Detail $detail -Log $logPath -ExitCode $code
    return ($code -eq 0)
}

function Test-ZipSafety {
    param([string]$ZipPath, [long]$MaximumUncompressedBytes = 1073741824, [int]$MaximumEntries = 5000)
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $archive = [System.IO.Compression.ZipFile]::OpenRead($ZipPath)
    try {
        if ($archive.Entries.Count -gt $MaximumEntries) { throw "ZIP_ENTRY_LIMIT_EXCEEDED:$($archive.Entries.Count)" }
        [long]$total = 0
        foreach ($entry in $archive.Entries) {
            $name = $entry.FullName.Replace('\','/')
            if ([IO.Path]::IsPathRooted($entry.FullName) -or $name.StartsWith('/') -or $name -match '(^|/)\.\.(?:/|$)' -or $name -match '^[A-Za-z]:') {
                throw "ZIP_UNSAFE_ENTRY_PATH:$($entry.FullName)"
            }
            $total += [long]$entry.Length
            if ($total -gt $MaximumUncompressedBytes) { throw "ZIP_UNCOMPRESSED_SIZE_LIMIT_EXCEEDED:$total" }
        }
        return [pscustomobject]@{ entries=$archive.Entries.Count; uncompressed_bytes=$total }
    }
    finally { $archive.Dispose() }
}

function Test-ReceiptHashes {
    param([string]$Directory, [string]$ReceiptName, [string]$Area)
    $receiptPath = Join-Path $Directory $ReceiptName
    if (-not (Test-Path -LiteralPath $receiptPath -PathType Leaf)) {
        Add-Result -Area "$Area receipt" -Status 'NOT_AVAILABLE' -Detail "$ReceiptName absent"
        return
    }
    try {
        $receipt = Get-Content -LiteralPath $receiptPath -Raw | ConvertFrom-Json
        $hashItems = [System.Collections.Generic.List[object]]::new()
        if ($ReceiptName -eq 'CONVERT_TEST_RECEIPT.json') {
            foreach ($property in $receipt.source_sha256.PSObject.Properties) {
                $hashItems.Add([pscustomobject]@{ name=$property.Name; sha256=[string]$property.Value }) | Out-Null
            }
        }
        elseif ($ReceiptName -eq 'LOCAL_TEST_RECEIPT.json') {
            foreach ($property in $receipt.artifact_hashes.PSObject.Properties) {
                $hashItems.Add([pscustomobject]@{ name=$property.Name; sha256=[string]$property.Value.sha256 }) | Out-Null
            }
        }
        if ($hashItems.Count -eq 0) {
            Add-Result -Area "$Area receipt" -Status 'NOT_TESTED' -Detail 'No source hash map in receipt'
            return
        }
        $mismatches = [System.Collections.Generic.List[string]]::new()
        $missing = [System.Collections.Generic.List[string]]::new()
        foreach ($item in $hashItems) {
            $target = Join-Path $Directory $item.name
            if (-not (Test-Path -LiteralPath $target -PathType Leaf)) { $missing.Add($item.name); continue }
            $actual = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
            $expected = $item.sha256.ToLowerInvariant()
            if ($actual -ne $expected) { $mismatches.Add("$($item.name): expected=$expected actual=$actual") }
        }
        if ($mismatches.Count -eq 0 -and $missing.Count -eq 0) {
            Add-Result -Area "$Area receipt hashes" -Status 'PASS' -Detail "All $($hashItems.Count) listed file hashes match the receipt"
        } else {
            Add-Result -Area "$Area receipt hashes" -Status 'CONFLICT' -Detail "mismatches=$($mismatches -join '; '); missing=$($missing -join ', ')"
        }
    }
    catch {
        Add-Result -Area "$Area receipt" -Status 'FAIL' -Detail $_.Exception.Message
    }
}

function Test-ChecksumSidecar {
    param([string]$Directory, [string]$FileName, [string]$Area)
    $sidecar = Join-Path $Directory $FileName
    if (-not (Test-Path -LiteralPath $sidecar -PathType Leaf)) {
        Add-Result -Area "$Area checksum sidecar" -Status 'NOT_AVAILABLE' -Detail "$FileName absent"
        return
    }
    $checked = 0
    $mismatches = [System.Collections.Generic.List[string]]::new()
    $unparsed = [System.Collections.Generic.List[string]]::new()
    foreach ($line in Get-Content -LiteralPath $sidecar) {
        $value = $line.Trim()
        if (-not $value) { continue }
        $match = [regex]::Match($value, '^(?<hash>[A-Fa-f0-9]{64})\s+\*?(?<name>.+)$')
        if (-not $match.Success) { $match = [regex]::Match($value, '^SHA256\s+\((?<name>.+)\)\s*=\s*(?<hash>[A-Fa-f0-9]{64})$', [System.Text.RegularExpressions.RegexOptions]::IgnoreCase) }
        if (-not $match.Success) { $match = [regex]::Match($value, '^(?<name>.+?)\s+(?<hash>[A-Fa-f0-9]{64})$') }
        if (-not $match.Success) { $unparsed.Add($value); continue }
        $name = $match.Groups['name'].Value.Trim().Trim([char]'"')
        $expected = $match.Groups['hash'].Value.ToLowerInvariant()
        $target = Join-Path $Directory $name
        if (-not (Test-Path -LiteralPath $target -PathType Leaf)) { $mismatches.Add("MISSING:$name"); continue }
        $actual = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
        $checked++
        if ($actual -ne $expected) { $mismatches.Add("HASH:$name expected=$expected actual=$actual") }
    }
    if ($unparsed.Count -gt 0 -and $checked -eq 0) {
        Add-Result -Area "$Area checksum sidecar" -Status 'NOT_TESTED' -Detail "Could not parse sidecar lines: $($unparsed -join '; ')"
    } elseif ($mismatches.Count -gt 0) {
        Add-Result -Area "$Area checksum sidecar" -Status 'CONFLICT' -Detail ($mismatches -join '; ')
    } else {
        Add-Result -Area "$Area checksum sidecar" -Status 'PASS' -Detail "Verified $checked checksum entries; unparsed_nonempty_lines=$($unparsed.Count)"
    }
}

function Test-PowerShellScriptParse {
    param([string]$Path, [string]$Area)
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        Add-Result -Area $Area -Status 'NOT_AVAILABLE' -Detail "PowerShell file absent: $Path"
        return
    }
    $tokens = $null
    $errors = $null
    [System.Management.Automation.Language.Parser]::ParseFile($Path, [ref]$tokens, [ref]$errors) | Out-Null
    if (@($errors).Count -eq 0) {
        Add-Result -Area $Area -Status 'PASS' -Detail 'PowerShell parser reported no syntax errors; script was not executed'
    } else {
        $detail = @($errors | ForEach-Object { $_.Message }) -join '; '
        Add-Result -Area $Area -Status 'FAIL' -Detail $detail
    }
}

function Get-TestDirectory {
    param([string]$BaseDirectory, [string]$SuiteType)
    $target = switch ($SuiteType) {
        'AVeriTeC' { 'test_averitec_blind_input.py' }
        'RECEIVE' { 'test_007_10_POS01_RECEIVE_RCV.py' }
        'REGISTER' { 'test_007_11_POS02_REGISTER_REG.py' }
        'ENGINES001003' { 'test_007_12_POS03_CONVERT_CNV.py' }
        'SPLIT004' { '009.86_POS04_SPLIT_SPL_TEST.py' }
        default { '' }
    }
    if (-not $target) { return $null }
    $hit = Get-ChildItem -LiteralPath $BaseDirectory -Filter $target -File -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($null -eq $hit) { return $null }
    return $hit.Directory.FullName
}

function Invoke-Suite {
    param([string]$Directory, [string]$SuiteType, [string]$Label)
    if (-not (Test-Path -LiteralPath $Directory -PathType Container)) {
        Add-Result -Area $Label -Status 'NOT_AVAILABLE' -Detail "Directory absent: $Directory"
        return
    }
    $testDirectory = Get-TestDirectory -BaseDirectory $Directory -SuiteType $SuiteType
    if ($null -eq $testDirectory) {
        Add-Result -Area $Label -Status 'NOT_AVAILABLE' -Detail "Required test file for $SuiteType not found under $Directory"
        return
    }

    if ($SuiteType -eq 'AVeriTeC') {
        if (Test-Path -LiteralPath (Join-Path $testDirectory 'LOCAL_TEST_RECEIPT.json')) {
            Test-ReceiptHashes -Directory $testDirectory -ReceiptName 'LOCAL_TEST_RECEIPT.json' -Area $Label
        }
        $runner = Join-Path $testDirectory 'RUN_AVERITEC_BLIND_INPUT.ps1'
        if (Test-Path -LiteralPath $runner -PathType Leaf) {
            Test-PowerShellScriptParse -Path $runner -Area "$Label PowerShell runner parse only"
        }
        $null = Invoke-PythonCheck -Area "$Label syntax" -WorkingDirectory $testDirectory -Arguments @('-m','py_compile','averitec_blind_input.py','test_averitec_blind_input.py') -LogName "$($Label -replace '[^A-Za-z0-9_-]','_')_compile.log" -Minimum ([Version]'3.11.0')
        $null = Invoke-PythonCheck -Area "$Label synthetic unit tests" -WorkingDirectory $testDirectory -Arguments @('-m','unittest','-v','test_averitec_blind_input') -LogName "$($Label -replace '[^A-Za-z0-9_-]','_')_tests.log" -Minimum ([Version]'3.11.0')
        return
    }

    if ($SuiteType -eq 'ENGINES001003' -and (Test-Path -LiteralPath (Join-Path $testDirectory 'CONVERT_TEST_RECEIPT.json'))) {
        Test-ReceiptHashes -Directory $testDirectory -ReceiptName 'CONVERT_TEST_RECEIPT.json' -Area $Label
    }
    if ($SuiteType -eq 'REGISTER' -and (Test-Path -LiteralPath (Join-Path $testDirectory 'SHA256SUMS_001_002.txt'))) {
        Test-ChecksumSidecar -Directory $testDirectory -FileName 'SHA256SUMS_001_002.txt' -Area $Label
    }
    $modules = switch ($SuiteType) {
        'RECEIVE' { @('test_007_10_POS01_RECEIVE_RCV') }
        'REGISTER' { @('test_007_10_POS01_RECEIVE_RCV','test_007_11_POS02_REGISTER_REG') }
        'ENGINES001003' { @('test_007_10_POS01_RECEIVE_RCV','test_007_11_POS02_REGISTER_REG','test_007_12_POS03_CONVERT_CNV') }
    }
    $minimum = if ($SuiteType -eq 'ENGINES001003') { [Version]'3.13.0' } else { [Version]'3.11.0' }
    $sourceFiles = switch ($SuiteType) {
        'RECEIVE' { @('007.10_POS01_RECEIVE_RCV.py') }
        'REGISTER' { @('007.10_POS01_RECEIVE_RCV.py','007.11_POS02_REGISTER_REG.py') }
        'ENGINES001003' { @('007.10_POS01_RECEIVE_RCV.py','007.11_POS02_REGISTER_REG.py','007.12_POS03_CONVERT_CNV.py') }
    }
    $sourceFiles += @($modules | ForEach-Object { "${_}.py" })
    $existing = @($sourceFiles | Where-Object { Test-Path -LiteralPath (Join-Path $testDirectory $_) -PathType Leaf })
    if ($existing.Count -gt 0) {
        $compileArgs = @('-m','py_compile') + $existing
        $null = Invoke-PythonCheck -Area "$Label compile" -WorkingDirectory $testDirectory -Arguments $compileArgs -LogName "$($Label -replace '[^A-Za-z0-9_-]','_')_compile.log" -Minimum $minimum
    }
    $testArgs = @('-m','unittest','-v') + $modules
    $null = Invoke-PythonCheck -Area "$Label unit tests" -WorkingDirectory $testDirectory -Arguments $testArgs -LogName "$($Label -replace '[^A-Za-z0-9_-]','_')_tests.log" -Minimum $minimum
}

$packageSpecs = @(
    @{ zip='PRIME_AVERITEC_BLIND_INPUT_TESTONLY.zip'; folder='PRIME_AVERITEC_BLIND_INPUT_TESTONLY'; type='AVeriTeC' },
    @{ zip='PRIME_ENGINES_001_003_TEST_ONLY.zip'; folder='PRIME_ENGINES_001_003_TEST_ONLY'; type='ENGINES001003' },
    @{ zip='PRIME_RECEIVE_ENGINE_001_TEST_ONLY.zip'; folder='PRIME_RECEIVE_ENGINE_001_TEST_ONLY'; type='RECEIVE' },
    @{ zip='PRIME_REGISTER_ENGINE_002_TEST_ONLY.zip'; folder='PRIME_REGISTER_ENGINE_002_TEST_ONLY'; type='REGISTER' },
    @{ zip='PRIME_SPLIT_ENGINE_004_TEST_ONLY.zip'; folder='PRIME_SPLIT_ENGINE_004_TEST_ONLY'; type='SPLIT004' }
)

if (-not $SkipArchives) {
    foreach ($spec in $packageSpecs) {
        $zipPath = Join-Path $Root $spec.zip
        if (-not (Test-Path -LiteralPath $zipPath -PathType Leaf)) {
            Add-Result -Area "archive $($spec.zip)" -Status 'NOT_AVAILABLE' -Detail 'ZIP file not found'
            continue
        }
        $destination = Join-Path $archiveRoot ([IO.Path]::GetFileNameWithoutExtension($spec.zip))
        try {
            New-Item -ItemType Directory -Path $destination -Force | Out-Null
            $zipCheck = Test-ZipSafety -ZipPath $zipPath
            Expand-Archive -LiteralPath $zipPath -DestinationPath $destination -ErrorAction Stop
            Add-Result -Area "archive $($spec.zip)" -Status 'PASS' -Detail "ZIP extracted to a new run-specific directory after path/size preflight; entries=$($zipCheck.entries); uncompressed_bytes=$($zipCheck.uncompressed_bytes); original archive unchanged"
            if ($spec.type -eq 'SPLIT004') {
                $splitDir = Get-TestDirectory -BaseDirectory $destination -SuiteType 'SPLIT004'
                if ($null -eq $splitDir) { Add-Result -Area 'SPLIT 004 tests' -Status 'NOT_AVAILABLE' -Detail 'SPLIT test file not found in archive' }
                else { $null = Invoke-PythonCheck -Area 'SPLIT 004 TEST_ONLY tests' -WorkingDirectory $splitDir -Arguments @('009.86_POS04_SPLIT_SPL_TEST.py') -LogName 'SPLIT004_tests.log' -Minimum ([Version]'3.13.0') }
            } else {
                Invoke-Suite -Directory $destination -SuiteType $spec.type -Label "ZIP $($spec.folder)"
            }
        }
        catch {
            Add-Result -Area "archive $($spec.zip)" -Status 'FAIL' -Detail $_.Exception.Message
        }
    }
}

if (-not $SkipExistingFolders) {
    foreach ($spec in $packageSpecs) {
        $folderPath = Join-Path $Root $spec.folder
        if ($spec.type -eq 'SPLIT004') {
            if (Test-Path -LiteralPath $folderPath -PathType Container) {
                $splitDir = Get-TestDirectory -BaseDirectory $folderPath -SuiteType 'SPLIT004'
                if ($null -eq $splitDir) { Add-Result -Area "folder $($spec.folder)" -Status 'NOT_AVAILABLE' -Detail 'SPLIT test file not found' }
                else { $null = Invoke-PythonCheck -Area 'SPLIT 004 folder tests' -WorkingDirectory $splitDir -Arguments @('009.86_POS04_SPLIT_SPL_TEST.py') -LogName 'SPLIT004_folder_tests.log' -Minimum ([Version]'3.13.0') }
            } else { Add-Result -Area "folder $($spec.folder)" -Status 'NOT_AVAILABLE' -Detail 'Folder not found' }
        } else {
            Invoke-Suite -Directory $folderPath -SuiteType $spec.type -Label "FOLDER $($spec.folder)"
        }
    }
}

if (-not $SkipLooseRootTests) {
    $receiveTest = Join-Path $Root 'test_007_10_POS01_RECEIVE_RCV.py'
    $receiveSource = Join-Path $Root '007.10_POS01_RECEIVE_RCV.py'
    if ((Test-Path -LiteralPath $receiveTest -PathType Leaf) -and (Test-Path -LiteralPath $receiveSource -PathType Leaf)) {
        $null = Invoke-PythonCheck -Area 'ROOT loose RECEIVE test' -WorkingDirectory $Root -Arguments @('-m','unittest','-v','test_007_10_POS01_RECEIVE_RCV') -LogName 'ROOT_RECEIVE_tests.log' -Minimum ([Version]'3.11.0')
    } else {
        Add-Result -Area 'ROOT loose RECEIVE test' -Status 'NOT_AVAILABLE' -Detail 'Root RECEIVE source/test pair not present'
    }
    $averitecSource = Join-Path $Root 'averitec_blind_input.py'
    if (Test-Path -LiteralPath $averitecSource -PathType Leaf) {
        $null = Invoke-PythonCheck -Area 'ROOT AVeriTeC source compile only' -WorkingDirectory $Root -Arguments @('-m','py_compile','averitec_blind_input.py') -LogName 'ROOT_AVERITEC_compile.log' -Minimum ([Version]'3.11.0')
    }
}

$summary = [pscustomobject]@{
    schema = 'PRIME_TEST_ONLY_LOCAL_RUN_SUMMARY_V1'
    run_id_utc = $runId
    root = $Root
    powershell_version = $PSVersionTable.PSVersion.ToString()
    python_detected = @($script:PythonCandidates.GetEnumerator() | ForEach-Object { [pscustomobject]@{ key=$_.Key; version=$_.Value.version; executable=$_.Value.exe; prefix=$_.Value.prefix } })
    scope = 'TEST_ONLY_LOCAL_UNIT_TESTS_AND_PACKAGE_EXTRACTION'
    averitec_limit = 'Synthetic blind-input unit tests only; no real dataset projection, PRIME inference, verifier, retrieval, benchmark scoring, MODE 1 or VERIFIED1.'
    source_mutation = 'NONE_INTENDED'
    git_operations = 'NONE'
    results = @($script:Results)
    counts = [pscustomobject]@{
        pass = @($script:Results | Where-Object status -eq 'PASS').Count
        fail = @($script:Results | Where-Object status -eq 'FAIL').Count
        blocked = @($script:Results | Where-Object status -eq 'BLOCKED').Count
        not_available = @($script:Results | Where-Object status -eq 'NOT_AVAILABLE').Count
        conflict = @($script:Results | Where-Object status -eq 'CONFLICT').Count
        not_tested = @($script:Results | Where-Object status -eq 'NOT_TESTED').Count
    }
    production_qualification = 'NOT_QUALIFIED'
    windows_results = 'Results in this file are produced only when the owner runs this script on Windows.'
}
$summaryPath = Join-Path $runRoot 'RUN_SUMMARY.json'
$summary | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $summaryPath -Encoding utf8
$script:Results | Format-Table -AutoSize | Out-String -Width 240 | Set-Content -LiteralPath (Join-Path $runRoot 'RUN_SUMMARY.txt') -Encoding utf8

Write-Host "Run output: $runRoot"
Write-Host "Summary:    $summaryPath"
$failures = @($script:Results | Where-Object { $_.status -in @('FAIL','BLOCKED','CONFLICT','NOT_AVAILABLE') })
if ($failures.Count -gt 0) { exit 1 }
exit 0
