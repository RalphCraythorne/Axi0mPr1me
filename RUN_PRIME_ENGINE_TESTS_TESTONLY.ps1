[CmdletBinding()]
param(
    [Parameter()]
    [string]$InputRoot = 'Z:\39_ENGINES',

    [Parameter()]
    [switch]$Execute,

    [Parameter()]
    [string]$RunRoot = (Join-Path $env:TEMP 'PRIME_TESTONLY_RUNS'),

    [Parameter()]
    [string]$ReportPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Write-Status {
    param([string]$Status, [string]$Message)
    Write-Host ('[{0}] {1}' -f $Status, $Message)
}

function Test-SafeZipEntry {
    param([string]$Name)
    $normalized = $Name.Replace('\', '/')
    if ([string]::IsNullOrWhiteSpace($normalized)) { return $true }
    if ($normalized.StartsWith('/') -or $normalized -match '^[A-Za-z]:') { return $false }
    $parts = $normalized.Split('/')
    return -not ($parts | Where-Object { $_ -eq '..' })
}

function Get-ZipInventory {
    param([string]$ZipPath)
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $zip = [System.IO.Compression.ZipFile]::OpenRead($ZipPath)
    try {
        $names = @()
        foreach ($entry in $zip.Entries) {
            if (-not (Test-SafeZipEntry -Name $entry.FullName)) {
                throw "Unsafe ZIP entry path: $($entry.FullName)"
            }
            $names += $entry.FullName
        }
        return $names
    }
    finally {
        $zip.Dispose()
    }
}

function Get-ExpectedRelativeFiles {
    param([string]$PackageName)
    switch ($PackageName) {
        'PRIME_ENGINES_001_003_TEST_ONLY' {
            return @(
                'README_CONVERT_003.md', 'README_RECEIVE_001.md', 'README_REGISTER_002.md',
                'REGISTER_TEST_RECEIPT.json', 'test_007_10_POS01_RECEIVE_RCV.py',
                'test_007_11_POS02_REGISTER_REG.py', 'test_007_12_POS03_CONVERT_CNV.py',
                '007.10_POS01_RECEIVE_RCV.py', '007.11_POS02_REGISTER_REG.py',
                '007.12_POS03_CONVERT_CNV.py', 'CONVERT_TEST_RECEIPT.json', 'README.md'
            )
        }
        'PRIME_RECEIVE_ENGINE_001_TEST_ONLY' {
            return @('test_007_10_POS01_RECEIVE_RCV.py', '007.10_POS01_RECEIVE_RCV.py', 'README.md')
        }
        'PRIME_REGISTER_ENGINE_002_TEST_ONLY' {
            return @(
                'SHA256SUMS_001_002.txt', 'test_007_10_POS01_RECEIVE_RCV.py',
                'test_007_11_POS02_REGISTER_REG.py', '007.10_POS01_RECEIVE_RCV.py',
                '007.11_POS02_REGISTER_REG.py', 'README_RECEIVE_001.md',
                'README_REGISTER_002.md', 'RECEIVE_TEST_RECEIPT.json',
                'REGISTER_COMBINED_TEST_OUTPUT.txt', 'REGISTER_TEST_RECEIPT.json'
            )
        }
        default { return @() }
    }
}

function Test-PackageExpectedFiles {
    param(
        [string]$PackageName,
        [string]$PackagePath,
        [bool]$IsZip
    )
    $expected = @(Get-ExpectedRelativeFiles -PackageName $PackageName)
    if ($expected.Count -eq 0) { return @() }

    if ($IsZip) {
        $entries = @(Get-ZipInventory -ZipPath $PackagePath)
        $missing = @()
        foreach ($file in $expected) {
            $found = $false
            foreach ($entry in $entries) {
                $candidate = $entry.TrimEnd('/')
                if ($candidate -eq $file -or $candidate.EndsWith('/' + $file, [System.StringComparison]::OrdinalIgnoreCase)) {
                    $found = $true
                    break
                }
            }
            if (-not $found) { $missing += $file }
        }
        return $missing
    }

    $missingFiles = @()
    foreach ($file in $expected) {
        if (-not (Test-Path -LiteralPath (Join-Path $PackagePath $file) -PathType Leaf)) {
            $missingFiles += $file
        }
    }
    return $missingFiles
}

function Test-Sha256Manifests {
    param([string]$PackageRoot)
    $results = @()
    $manifestFiles = @(Get-ChildItem -LiteralPath $PackageRoot -File -Recurse -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -match '^(SHA256SUMS.*|sha256sums.*|.*\.sha256)$' })
    foreach ($manifest in $manifestFiles) {
        $lineNo = 0
        foreach ($line in Get-Content -LiteralPath $manifest.FullName) {
            $lineNo++
            if ([string]::IsNullOrWhiteSpace($line) -or $line.TrimStart().StartsWith('#')) { continue }
            if ($line -match '^\s*([0-9a-fA-F]{64})\s+[* ]?(.+?)\s*$') {
                $expectedHash = $Matches[1].ToLowerInvariant()
                $relativeName = $Matches[2].Trim()
                $relativeName = $relativeName.TrimStart([char[]]@('/', '\'))
                while ($relativeName.StartsWith('./')) { $relativeName = $relativeName.Substring(2) }
                if ($relativeName -match '(^|[\\/])\.\.([\\/]|$)') {
                    $results += [pscustomobject]@{ Manifest = $manifest.Name; File = $relativeName; Status = 'FAIL'; Detail = 'Path traversal in manifest' }
                    continue
                }
                $candidate = Join-Path $manifest.DirectoryName $relativeName
                if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) {
                    $candidate = Join-Path $PackageRoot $relativeName
                }
                if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) {
                    $results += [pscustomobject]@{ Manifest = $manifest.Name; File = $relativeName; Status = 'FAIL'; Detail = 'Manifest file missing' }
                    continue
                }
                $actualHash = (Get-FileHash -LiteralPath $candidate -Algorithm SHA256).Hash.ToLowerInvariant()
                $status = if ($actualHash -eq $expectedHash) { 'PASS' } else { 'FAIL' }
                $results += [pscustomobject]@{ Manifest = $manifest.Name; File = $relativeName; Status = $status; Detail = "expected=$expectedHash actual=$actualHash" }
            }
            else {
                $results += [pscustomobject]@{ Manifest = $manifest.Name; File = "line:$lineNo"; Status = 'NOT_TESTED'; Detail = 'Unrecognised manifest syntax; line not interpreted' }
            }
        }
    }
    return $results
}

function Get-PythonCommand {
    $py = Get-Command 'py' -ErrorAction SilentlyContinue
    if ($null -ne $py) {
        & $py.Source -3.11 -c 'import sys; print(sys.version_info.major, sys.version_info.minor, sys.version)' *> $null
        if ($LASTEXITCODE -eq 0) {
            $version = (& $py.Source -3.11 -c 'import sys; print(".".join(map(str, sys.version_info[:3])))').Trim()
            return [pscustomobject]@{ Exe = $py.Source; Prefix = @('-3.11'); Version = $version; Launcher = 'py -3.11' }
        }
    }
    $python = Get-Command 'python' -ErrorAction SilentlyContinue
    if ($null -ne $python) {
        $versionOutput = & $python.Source -c 'import sys; print(".".join(map(str, sys.version_info[:3])))' 2>$null
        if ($LASTEXITCODE -eq 0) {
            $versionText = ($versionOutput | Select-Object -First 1).Trim()
            if ([version]$versionText -ge [version]'3.11') {
                return [pscustomobject]@{ Exe = $python.Source; Prefix = @(); Version = $versionText; Launcher = 'python' }
            }
        }
    }
    return $null
}

function Invoke-TestSuite {
    param(
        [string]$SuiteName,
        [string]$SuiteRoot,
        [string]$OutputRoot,
        [pscustomobject]$Python
    )
    $testFiles = @(Get-ChildItem -LiteralPath $SuiteRoot -File -Recurse -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -match '^(test_.*\.py|test.*\.py|.*_TEST\.py)$' } |
        Sort-Object FullName)
    if ($testFiles.Count -eq 0) {
        return [pscustomobject]@{ Name = $SuiteName; Status = 'BLOCKED'; ExitCode = $null; TestFiles = @(); Log = $null; Detail = 'No recognised test_*.py / *_TEST.py files found' }
    }

    $safeName = $SuiteName -replace '[^A-Za-z0-9_.-]', '_'
    $logPath = Join-Path $OutputRoot ($safeName + '.log')
    $normalTests = @($testFiles | Where-Object { $_.Name -notmatch '^\d+\.' })
    $numericTests = @($testFiles | Where-Object { $_.Name -match '^\d+\.' })
    $pythonPrefix = @($Python.Prefix)
    $pytestProbe = & $Python.Exe @pythonPrefix -c 'import pytest; print(pytest.__version__)' 2>$null
    $hasPytest = ($LASTEXITCODE -eq 0)
    $exitCode = 0
    $runnerParts = @()

    Push-Location $SuiteRoot
    try {
        if ($hasPytest) {
            $pytestTargets = @($normalTests | ForEach-Object { $_.FullName })
            # Python cannot import a source file whose leading numeric allocation is a
            # dotted prefix (for example 009.86_..._TEST.py). Make a byte-identical
            # runner-only copy with a legal pytest module basename; leave original intact.
            foreach ($numericTest in $numericTests) {
                $safeTestName = 'test_numeric_' + (($numericTest.Name -replace '[^A-Za-z0-9_]', '_')) + '.py'
                $safeTestPath = Join-Path $SuiteRoot $safeTestName
                Copy-Item -LiteralPath $numericTest.FullName -Destination $safeTestPath -Force
                $pytestTargets += $safeTestPath
            }
            if ($pytestTargets.Count -gt 0) {
                $arguments = $pythonPrefix + @('-m', 'pytest', '-q', '-ra', '--tb=short') + $pytestTargets
                & $Python.Exe @arguments *> $logPath
                $exitCode = $LASTEXITCODE
                $runnerParts += "pytest $pytestProbe"
            }
            else {
                Set-Content -LiteralPath $logPath -Value 'No pytest-compatible test target found.'
            }
        }
        else {
            if ($normalTests.Count -gt 0) {
                $arguments = $pythonPrefix + @('-m', 'unittest', 'discover', '-s', $SuiteRoot, '-p', 'test*.py', '-v')
                & $Python.Exe @arguments *> $logPath
                $exitCode = $LASTEXITCODE
                $unittestOutput = Get-Content -LiteralPath $logPath -Raw -ErrorAction SilentlyContinue
                if ($unittestOutput -match 'Ran 0 tests?') { $exitCode = 5 }
                $runnerParts += 'unittest discover'
            }
            foreach ($numericTest in $numericTests) {
                Add-Content -LiteralPath $logPath -Value "`n--- direct execution: $($numericTest.Name) ---"
                & $Python.Exe @pythonPrefix $numericTest.FullName *>> $logPath
                if ($LASTEXITCODE -ne 0) { $exitCode = $LASTEXITCODE }
                $runnerParts += "direct $($numericTest.Name)"
            }
        }
    }
    finally {
        # Remove only the runner-created renamed copies from the isolated stage.
        foreach ($numericTest in $numericTests) {
            $safeTestName = 'test_numeric_' + (($numericTest.Name -replace '[^A-Za-z0-9_]', '_')) + '.py'
            $safeTestPath = Join-Path $SuiteRoot $safeTestName
            if (Test-Path -LiteralPath $safeTestPath -PathType Leaf) {
                Remove-Item -LiteralPath $safeTestPath -Force
            }
        }
        Pop-Location
    }

    $status = if ($exitCode -eq 0) { 'PASS' } else { 'FAIL' }
    return [pscustomobject]@{
        Name = $SuiteName
        Status = $status
        ExitCode = $exitCode
        Runner = ($runnerParts -join '; ')
        TestFiles = @($testFiles | ForEach-Object { $_.FullName.Substring($SuiteRoot.Length).TrimStart([char[]]@('\','/')) })
        Log = $logPath
        Detail = if ($exitCode -eq 0) { 'Runner exit code 0; inspect log for collected test count.' } else { 'Test runner returned non-zero; inspect raw log.' }
    }
}

# Fixed inventory taken from the paths supplied for Z:\39_ENGINES.
$packageSpecs = @(
    [pscustomobject]@{ Name = 'PRIME_AVERITEC_BLIND_INPUT_TESTONLY'; Folder = 'PRIME_AVERITEC_BLIND_INPUT_TESTONLY'; Zip = 'PRIME_AVERITEC_BLIND_INPUT_TESTONLY.zip'; Optional = $false },
    [pscustomobject]@{ Name = 'PRIME_ENGINES_001_003_TEST_ONLY'; Folder = 'PRIME_ENGINES_001_003_TEST_ONLY'; Zip = 'PRIME_ENGINES_001_003_TEST_ONLY.zip'; Optional = $false },
    [pscustomobject]@{ Name = 'PRIME_RECEIVE_ENGINE_001_TEST_ONLY'; Folder = 'PRIME_RECEIVE_ENGINE_001_TEST_ONLY'; Zip = 'PRIME_RECEIVE_ENGINE_001_TEST_ONLY.zip'; Optional = $false },
    [pscustomobject]@{ Name = 'PRIME_REGISTER_ENGINE_002_TEST_ONLY'; Folder = 'PRIME_REGISTER_ENGINE_002_TEST_ONLY'; Zip = 'PRIME_REGISTER_ENGINE_002_TEST_ONLY.zip'; Optional = $false },
    [pscustomobject]@{ Name = 'PRIME_SPLIT_ENGINE_004_TEST_ONLY'; Folder = 'PRIME_SPLIT_ENGINE_004_TEST_ONLY'; Zip = 'PRIME_SPLIT_ENGINE_004_TEST_ONLY.zip'; Optional = $true },
    [pscustomobject]@{ Name = 'PRIME_PROVE_TESTONLY_PACKAGE'; Folder = 'PRIME_PROVE_TESTONLY_PACKAGE'; Zip = 'PRIME_PROVE_TESTONLY_PACKAGE.zip'; Optional = $true }
)

$timestamp = Get-Date -Format 'yyyyMMdd_HHmmss'
if ([string]::IsNullOrWhiteSpace($ReportPath)) {
    $ReportPath = Join-Path $env:TEMP "PRIME_TESTONLY_REPORT_$timestamp.json"
}

$report = [ordered]@{
    report_version = '1.0.0'
    created_at = (Get-Date).ToUniversalTime().ToString('o')
    input_root = $InputRoot
    mode = if ($Execute) { 'EXECUTE' } else { 'PREFLIGHT_ONLY' }
    python = $null
    inventory = @()
    checksum_results = @()
    test_runs = @()
    notes = @(
        'Original package folders and ZIP files are read-only inputs; tests run from isolated copies/extractions.',
        'No dependencies are installed.',
        'Receipts are inspected as files only; their presence is not treated as proof of runtime tests.',
        'A local runner PASS does not establish production or ARC qualification.',
        'An upstream checksum failure outside the selected package manifests is not cleared by this runner.'
    )
}

if (-not (Test-Path -LiteralPath $InputRoot -PathType Container)) {
    Write-Status 'BLOCKED' "InputRoot does not exist: $InputRoot"
    $report.inventory += [pscustomobject]@{ Name = 'INPUT_ROOT'; Status = 'BLOCKED'; Detail = 'Root directory missing' }
    $report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $ReportPath -Encoding utf8
    Write-Status 'REPORT' $ReportPath
    exit 2
}

Write-Status 'PASS' "Input root exists: $InputRoot"

# Root-level files explicitly listed by the user.
$rootFiles = @('README.md', 'test_007_10_POS01_RECEIVE_RCV.py', '007.10_POS01_RECEIVE_RCV.py', 'averitec_blind_input.py')
foreach ($file in $rootFiles) {
    $exists = Test-Path -LiteralPath (Join-Path $InputRoot $file) -PathType Leaf
    $status = if ($exists) { 'PASS' } else { 'NOT_FOUND' }
    $report.inventory += [pscustomobject]@{ Name = $file; Status = $status; Detail = if ($exists) { 'Present' } else { 'Not present at package root' } }
    Write-Status $status (Join-Path $InputRoot $file)
}

foreach ($spec in $packageSpecs) {
    $folderPath = Join-Path $InputRoot $spec.Folder
    $zipPath = Join-Path $InputRoot $spec.Zip
    $folderExists = Test-Path -LiteralPath $folderPath -PathType Container
    $zipExists = Test-Path -LiteralPath $zipPath -PathType Leaf
    if (-not $folderExists -and -not $zipExists) {
        $status = if ($spec.Optional) { 'NOT_FOUND_OPTIONAL' } else { 'BLOCKED' }
        $report.inventory += [pscustomobject]@{ Name = $spec.Name; Status = $status; Detail = 'Neither extracted folder nor ZIP exists' }
        Write-Status $status $spec.Name
        continue
    }

    if ($folderExists) {
        $missing = @(Test-PackageExpectedFiles -PackageName $spec.Name -PackagePath $folderPath -IsZip:$false)
        $folderStatus = if ($missing.Count -eq 0) { 'PASS' } else { 'FAIL' }
        $report.inventory += [pscustomobject]@{ Name = "$($spec.Name):folder"; Status = $folderStatus; Detail = if ($missing.Count -eq 0) { 'Expected files present' } else { 'Missing: ' + ($missing -join ', ') } }
        Write-Status $folderStatus "$($spec.Name) folder"
    }
    if ($zipExists) {
        try {
            $entries = @(Get-ZipInventory -ZipPath $zipPath)
            $missing = @(Test-PackageExpectedFiles -PackageName $spec.Name -PackagePath $zipPath -IsZip:$true)
            $zipStatus = if ($missing.Count -eq 0) { 'PASS' } else { 'FAIL' }
            $detail = if ($missing.Count -eq 0) { "ZIP readable; $($entries.Count) entries; expected files present" } else { 'Missing archive entries: ' + ($missing -join ', ') }
            $report.inventory += [pscustomobject]@{ Name = "$($spec.Name):zip"; Status = $zipStatus; Detail = $detail }
            Write-Status $zipStatus "$($spec.Name) ZIP"
        }
        catch {
            $report.inventory += [pscustomobject]@{ Name = "$($spec.Name):zip"; Status = 'FAIL'; Detail = $_.Exception.Message }
            Write-Status 'FAIL' "$($spec.Name) ZIP — $($_.Exception.Message)"
        }
    }
}

# Check the exact detailed paths supplied inside the 001-003 / RECEIVE / REGISTER directories.
$nestedChecks = @(
    @{ Root = 'PRIME_ENGINES_001_003_TEST_ONLY'; Files = @('README_CONVERT_003.md','README_RECEIVE_001.md','README_REGISTER_002.md','REGISTER_TEST_RECEIPT.json','test_007_10_POS01_RECEIVE_RCV.py','test_007_11_POS02_REGISTER_REG.py','test_007_12_POS03_CONVERT_CNV.py','007.10_POS01_RECEIVE_RCV.py','007.11_POS02_REGISTER_REG.py','007.12_POS03_CONVERT_CNV.py','CONVERT_TEST_RECEIPT.json','README.md') },
    @{ Root = 'PRIME_RECEIVE_ENGINE_001_TEST_ONLY'; Files = @('test_007_10_POS01_RECEIVE_RCV.py','007.10_POS01_RECEIVE_RCV.py','README.md') },
    @{ Root = 'PRIME_REGISTER_ENGINE_002_TEST_ONLY'; Files = @('SHA256SUMS_001_002.txt','test_007_10_POS01_RECEIVE_RCV.py','test_007_11_POS02_REGISTER_REG.py','007.10_POS01_RECEIVE_RCV.py','007.11_POS02_REGISTER_REG.py','README_RECEIVE_001.md','README_REGISTER_002.md','RECEIVE_TEST_RECEIPT.json','REGISTER_COMBINED_TEST_OUTPUT.txt','REGISTER_TEST_RECEIPT.json') }
)
foreach ($check in $nestedChecks) {
    $base = Join-Path $InputRoot $check.Root
    if (Test-Path -LiteralPath $base -PathType Container) {
        foreach ($relative in $check.Files) {
            $exists = Test-Path -LiteralPath (Join-Path $base $relative) -PathType Leaf
            $report.inventory += [pscustomobject]@{ Name = "$($check.Root)/$relative"; Status = if ($exists) { 'PASS' } else { 'NOT_FOUND' }; Detail = if ($exists) { 'Present' } else { 'Missing from extracted folder' } }
        }
    }
}

if (-not $Execute) {
    Write-Status 'NOT_TESTED' 'Preflight only. No tests were executed.'
    $report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $ReportPath -Encoding utf8
    Write-Status 'REPORT' $ReportPath
    exit 0
}

$python = Get-PythonCommand
if ($null -eq $python) {
    Write-Status 'BLOCKED' 'Python 3.11 launcher or python executable was not found.'
    $report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $ReportPath -Encoding utf8
    Write-Status 'REPORT' $ReportPath
    exit 3
}
$report.python = $python
Write-Status 'PASS' "Python $($python.Version) via $($python.Launcher)"

New-Item -ItemType Directory -Path $RunRoot -Force | Out-Null
$runDirectory = Join-Path $RunRoot "RUN_$timestamp"
New-Item -ItemType Directory -Path $runDirectory -Force | Out-Null

# Syntax-check the two root-level implementation modules in isolated copies.
# This compiles them without importing or executing their application logic.
$pythonPrefix = @($python.Prefix)
foreach ($moduleName in @('007.10_POS01_RECEIVE_RCV.py', 'averitec_blind_input.py')) {
    $sourceModule = Join-Path $InputRoot $moduleName
    if (Test-Path -LiteralPath $sourceModule -PathType Leaf) {
        $moduleStage = Join-Path $runDirectory (('ROOT_SYNTAX_' + ($moduleName -replace '[^A-Za-z0-9_.-]', '_')))
        New-Item -ItemType Directory -Path $moduleStage -Force | Out-Null
        $stagedModule = Join-Path $moduleStage $moduleName
        Copy-Item -LiteralPath $sourceModule -Destination $stagedModule
        $moduleLog = Join-Path $runDirectory (($moduleName -replace '[^A-Za-z0-9_.-]', '_') + '.py_compile.log')
        & $python.Exe @pythonPrefix -m py_compile $stagedModule *> $moduleLog
        $compileExit = $LASTEXITCODE
        $compileStatus = if ($compileExit -eq 0) { 'PASS' } else { 'FAIL' }
        $report.test_runs += [pscustomobject]@{ Name = "SYNTAX_$moduleName"; Status = $compileStatus; ExitCode = $compileExit; Runner = 'py_compile'; TestFiles = @($moduleName); Log = $moduleLog; Detail = 'Syntax compilation only; application logic was not executed' }
        Write-Status $compileStatus "Syntax check $moduleName"
    }
}

foreach ($spec in $packageSpecs) {
    $folderPath = Join-Path $InputRoot $spec.Folder
    $zipPath = Join-Path $InputRoot $spec.Zip
    $representations = @()
    if (Test-Path -LiteralPath $folderPath -PathType Container) {
        $representations += [pscustomobject]@{ Kind = 'folder'; Path = $folderPath; Label = "$($spec.Name)_FOLDER" }
    }
    if (Test-Path -LiteralPath $zipPath -PathType Leaf) {
        $representations += [pscustomobject]@{ Kind = 'zip'; Path = $zipPath; Label = "$($spec.Name)_ZIP" }
    }
    foreach ($representation in $representations) {
        $stage = Join-Path $runDirectory $representation.Label
        New-Item -ItemType Directory -Path $stage -Force | Out-Null
        try {
            if ($representation.Kind -eq 'folder') {
                Get-ChildItem -LiteralPath $representation.Path -Force | Copy-Item -Destination $stage -Recurse -Force
            }
            else {
                $null = Get-ZipInventory -ZipPath $representation.Path
                Expand-Archive -LiteralPath $representation.Path -DestinationPath $stage -Force
            }

            # Supply the user's root-level AVeriTeC module only when the package does not contain it.
            if ($spec.Name -eq 'PRIME_AVERITEC_BLIND_INPUT_TESTONLY') {
                $rootAveritec = Join-Path $InputRoot 'averitec_blind_input.py'
                $existingAveritec = @(Get-ChildItem -LiteralPath $stage -Filter 'averitec_blind_input.py' -File -Recurse -ErrorAction SilentlyContinue)
                if ((Test-Path -LiteralPath $rootAveritec -PathType Leaf) -and $existingAveritec.Count -eq 0) {
                    Copy-Item -LiteralPath $rootAveritec -Destination $stage
                }
            }

            $checksumResults = @(Test-Sha256Manifests -PackageRoot $stage)
            foreach ($item in $checksumResults) {
                $report.checksum_results += [pscustomobject]@{ Package = $representation.Label; Manifest = $item.Manifest; File = $item.File; Status = $item.Status; Detail = $item.Detail }
            }
            $checksumFails = @($checksumResults | Where-Object { $_.Status -eq 'FAIL' })
            if ($checksumFails.Count -gt 0) {
                Write-Status 'FAIL' "$($representation.Label) checksum manifest has $($checksumFails.Count) failure(s); tests still run and result remains visible."
            }

            # Validate JSON receipts as parseable data, never as proof that a test was executed.
            $receipts = @(Get-ChildItem -LiteralPath $stage -Filter '*RECEIPT.json' -File -Recurse -ErrorAction SilentlyContinue)
            foreach ($receipt in $receipts) {
                try { Get-Content -LiteralPath $receipt.FullName -Raw | ConvertFrom-Json | Out-Null; $receiptStatus = 'PASS' }
                catch { $receiptStatus = 'FAIL' }
                $report.inventory += [pscustomobject]@{ Name = "$($representation.Label)/$($receipt.Name)"; Status = $receiptStatus; Detail = 'JSON parse only; not treated as test proof' }
            }

            $suite = Invoke-TestSuite -SuiteName $representation.Label -SuiteRoot $stage -OutputRoot $runDirectory -Python $python
            $report.test_runs += $suite
            Write-Status $suite.Status "$($suite.Name) — $($suite.Detail)"
        }
        catch {
            $report.test_runs += [pscustomobject]@{ Name = $representation.Label; Status = 'FAIL'; ExitCode = $null; TestFiles = @(); Log = $null; Detail = $_.Exception.Message }
            Write-Status 'FAIL' "$($representation.Label) — $($_.Exception.Message)"
        }
    }
}

# Standalone RECEIVE test and implementation at the package root.
$rootTest = Join-Path $InputRoot 'test_007_10_POS01_RECEIVE_RCV.py'
$rootImpl = Join-Path $InputRoot '007.10_POS01_RECEIVE_RCV.py'
if ((Test-Path -LiteralPath $rootTest -PathType Leaf) -and (Test-Path -LiteralPath $rootImpl -PathType Leaf)) {
    $stage = Join-Path $runDirectory 'ROOT_RECEIVE_STANDALONE'
    New-Item -ItemType Directory -Path $stage -Force | Out-Null
    Copy-Item -LiteralPath $rootTest, $rootImpl -Destination $stage
    $suite = Invoke-TestSuite -SuiteName 'ROOT_RECEIVE_STANDALONE' -SuiteRoot $stage -OutputRoot $runDirectory -Python $python
    $report.test_runs += $suite
    Write-Status $suite.Status "$($suite.Name) — $($suite.Detail)"
}
else {
    $report.test_runs += [pscustomobject]@{ Name = 'ROOT_RECEIVE_STANDALONE'; Status = 'BLOCKED'; ExitCode = $null; TestFiles = @(); Log = $null; Detail = 'Root-level standalone test and implementation pair not both present' }
}

$report.run_directory = $runDirectory
$report.summary = [ordered]@{
    passed = @($report.test_runs | Where-Object Status -eq 'PASS').Count
    failed = @($report.test_runs | Where-Object Status -eq 'FAIL').Count
    blocked = @($report.test_runs | Where-Object Status -eq 'BLOCKED').Count
    not_tested = @($report.test_runs | Where-Object Status -eq 'NOT_TESTED').Count
    checksum_failures = @($report.checksum_results | Where-Object Status -eq 'FAIL').Count
}
$report | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $ReportPath -Encoding utf8
Write-Status 'REPORT' $ReportPath
Write-Status 'RUNS' $runDirectory

if ($report.summary.failed -gt 0 -or $report.summary.checksum_failures -gt 0) { exit 1 }
if ($report.summary.passed -eq 0) { exit 4 }
exit 0
