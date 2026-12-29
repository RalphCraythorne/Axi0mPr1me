#requires -Version 7.0
# FILE: menu_router_tests/menu/009.34_RUN_MENU_TESTS.ps1
# FILE ID: 009.34
# WHAT THIS FILE DOES: Exports the exact tested commit, builds a wheel in a separate pinned build environment, installs offline and runs Phase 1, router and menu suites.
# SPECIFICATION AUTHORITY: Owner-approved Project/Program Menu final plan and the owner's installed-package build/test overrides.
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0063
# COMPONENT_ID_AND_RESPONSIBILITY: Item 009 Windows TEST_ONLY runner; exact-head evidence and installed-package verification
# IMPLEMENTATION_SCOPE: TEST_ONLY
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[0-9a-fA-F]{40}$')]
    [string]$ExpectedCommit,

    [Parameter(Mandatory = $true)]
    [string]$PythonExe,

    [string]$RepoRoot = (Get-Location).Path,
    [string]$LogDirectory = (Join-Path $HOME '_AUDIT_OUT/runs'),
    [string]$RouterTestsPath = 'menu_router_tests/router',
    [string]$MenuTestsPath = 'menu_router_tests/menu',
    [switch]$KeepTemp
)

$ErrorActionPreference = 'Stop'
$script:RunRecords = [System.Collections.Generic.List[object]]::new()

# Pinned tooling. Network access is used only in the temporary build environment
# to obtain these exact build tools and the pytest wheel set. Test execution is offline.
$PinnedPip = '26.3.1'
$PinnedBuild = '1.6.1'
$PinnedSetuptools = '84.2.1'
$PinnedWheel = '0.48.0'
$PinnedPackaging = '25.0'
$PinnedPyprojectHooks = '1.2.0'
$PinnedPytest = '8.4.2'

function Add-RunRecord {
    param([object]$Record)
    $script:RunRecords.Add($Record)
}

function Get-PythonVersion {
    param([string]$Executable)
    $code = 'import sys; print("%d.%d.%d" % sys.version_info[:3])'
    $value = (& $Executable -c $code 2>&1 | Out-String).Trim()
    if ($LASTEXITCODE -ne 0) { throw "Could not run selected Python: $value" }
    return $value
}

function Invoke-LoggedNative {
    param(
        [Parameter(Mandatory = $true)][string]$Name,
        [Parameter(Mandatory = $true)][string]$FilePath,
        [Parameter(Mandatory = $true)][string[]]$Arguments,
        [Parameter(Mandatory = $true)][string]$WorkingDirectory
    )

    $stamp = [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')
    $log = Join-Path $LogDirectory ("{0}_{1}.log" -f $Name, $stamp)
    Push-Location -LiteralPath $WorkingDirectory
    try {
        Write-Host "RUN=$Name"
        Write-Host "COMMAND=$FilePath $($Arguments -join ' ')"
        & $FilePath @Arguments 2>&1 | Tee-Object -FilePath $log
        $exitCode = $LASTEXITCODE
    }
    finally {
        Pop-Location
    }

    "EXIT_CODE=$exitCode" | Add-Content -LiteralPath $log -Encoding utf8
    $hash = (Get-FileHash -LiteralPath $log -Algorithm SHA256).Hash.ToLowerInvariant()
    Write-Host "RUN=$Name EXIT_CODE=$exitCode LOG=$log SHA256=$hash"
    Add-RunRecord ([pscustomobject]@{
        Name = $Name; ExitCode = $exitCode; LogPath = $log; Sha256 = $hash
    })
    if ($exitCode -ne 0) { throw "Run '$Name' failed with exit code $exitCode. See $log" }
    return $log
}

function Invoke-PytestSuite {
    param(
        [Parameter(Mandatory = $true)][string]$Name,
        [Parameter(Mandatory = $true)][string]$RelativePath,
        [Parameter(Mandatory = $true)][string]$SourceRoot,
        [Parameter(Mandatory = $true)][string]$TestPython,
        [Parameter(Mandatory = $true)][string]$PytestConfig
    )

    $stamp = [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')
    $log = Join-Path $LogDirectory ("{0}_{1}.log" -f $Name, $stamp)
    $junit = Join-Path $LogDirectory ("{0}_{1}.junit.xml" -f $Name, $stamp)
    $suite = Join-Path $SourceRoot $RelativePath
    if (-not (Test-Path -LiteralPath $suite -PathType Container)) {
        throw "Required test directory is absent: $RelativePath"
    }

    Push-Location -LiteralPath $SourceRoot
    try {
        $pytestArgs = @('-m','pytest','-c',$PytestConfig,'-q','-ra','-p','no:cacheprovider',
                        "--junitxml=$junit",$RelativePath)
        Write-Host "RUN=$Name"
        Write-Host "COMMAND=$TestPython $($pytestArgs -join ' ')"
        & $TestPython @pytestArgs 2>&1 | Tee-Object -FilePath $log
        $pytestExit = $LASTEXITCODE
    }
    finally {
        Pop-Location
    }

    $collected = -1; $failures = -1; $errors = -1; $skipped = -1
    if (Test-Path -LiteralPath $junit -PathType Leaf) {
        try {
            [xml]$report = Get-Content -LiteralPath $junit -Raw
            $suites = @($report.SelectNodes("//*[local-name()='testsuite']"))
            if ($suites.Count -gt 0) {
                $collected = 0; $failures = 0; $errors = 0; $skipped = 0
                foreach ($node in $suites) {
                    $collected += [int]$node.GetAttribute('tests')
                    $failures += [int]$node.GetAttribute('failures')
                    $errors += [int]$node.GetAttribute('errors')
                    $skipped += [int]$node.GetAttribute('skipped')
                }
            }
        }
        catch { $collected = -1 }
    }

    $status = if ($pytestExit -eq 0 -and $collected -ge 0) { 'PASS' } else { 'FAIL' }
    $countText = if ($collected -ge 0) { "$collected" } else { 'NOT_REPORTED' }
    @(
        "PYTEST_EXIT_CODE=$pytestExit",
        "COLLECTED_TESTS=$countText",
        "FAILURES=$failures",
        "ERRORS=$errors",
        "SKIPPED=$skipped",
        "RUN_STATUS=$status"
    ) | Add-Content -LiteralPath $log -Encoding utf8

    $hash = (Get-FileHash -LiteralPath $log -Algorithm SHA256).Hash.ToLowerInvariant()
    Write-Host "RUN=$Name STATUS=$status PYTEST_EXIT_CODE=$pytestExit COLLECTED_TESTS=$countText LOG=$log SHA256=$hash"
    Add-RunRecord ([pscustomobject]@{
        Name = $Name; Status = $status; ExitCode = $pytestExit
        Collected = $countText; LogPath = $log; Sha256 = $hash
    })
    if ($status -ne 'PASS') { throw "Pytest suite '$Name' failed or did not report a collected count. See $log" }
}

function Get-VenvPython {
    param([string]$VenvPath)
    return (Join-Path $VenvPath 'Scripts/python.exe')
}

$TempRoot = $null
$overall = 'NOT_TESTED'

try {
    if (-not [IO.Path]::IsPathRooted($PythonExe)) {
        throw '-PythonExe must be a full absolute path.'
    }
    if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) {
        throw "Python executable not found: $PythonExe"
    }
    if (-not (Test-Path -LiteralPath $RepoRoot -PathType Container)) {
        throw "Repository path not found: $RepoRoot"
    }
    if (-not [IO.Path]::IsPathRooted($LogDirectory)) {
        throw '-LogDirectory must be a full absolute path.'
    }

    $PythonExe = (Resolve-Path -LiteralPath $PythonExe).Path
    $RepoRoot = (Resolve-Path -LiteralPath $RepoRoot).Path
    $LogDirectory = [IO.Path]::GetFullPath($LogDirectory)

    $gitRoot = (& git -C $RepoRoot rev-parse --show-toplevel 2>&1 | Out-String).Trim()
    if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($gitRoot)) {
        throw 'RepoRoot is not inside a Git repository.'
    }
    $RepoRoot = (Resolve-Path -LiteralPath $gitRoot).Path

    $head = (& git -C $RepoRoot rev-parse HEAD 2>&1 | Out-String).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'Unable to read Git HEAD.' }
    if ($head -ne $ExpectedCommit.ToLowerInvariant()) {
        throw "WRONG_HEAD: expected $ExpectedCommit; found $head. No tests were run."
    }
    $dirty = @(& git -C $RepoRoot status --porcelain --untracked-files=all)
    if ($LASTEXITCODE -ne 0) { throw 'Unable to read Git working-tree status.' }
    if ($dirty.Count -gt 0) { throw 'DIRTY_WORKTREE: use a clean disposable test worktree. No tests were run.' }

    $separators = [char[]]@([IO.Path]::DirectorySeparatorChar, [IO.Path]::AltDirectorySeparatorChar)
    $repoPrefix = $RepoRoot.TrimEnd($separators) + [IO.Path]::DirectorySeparatorChar
    if ($LogDirectory.Equals($RepoRoot, [StringComparison]::OrdinalIgnoreCase) -or
        $LogDirectory.StartsWith($repoPrefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw 'LogDirectory must be outside the Git worktree so the runner does not dirty the tested checkout.'
    }
    New-Item -ItemType Directory -Force -Path $LogDirectory | Out-Null

    $pythonVersion = Get-PythonVersion -Executable $PythonExe
    $versionParts = $pythonVersion.Split('.') | ForEach-Object { [int]$_ }
    if (($versionParts[0] -lt 3) -or ($versionParts[0] -eq 3 -and $versionParts[1] -lt 11)) {
        throw "Python 3.11 or newer is required; found $pythonVersion."
    }

    Write-Host "REPOSITORY=$RepoRoot"
    Write-Host "EXPECTED_COMMIT=$ExpectedCommit"
    Write-Host "VERIFIED_HEAD=$head"
    Write-Host "PYTHON_EXE=$PythonExe"
    Write-Host "PYTHON_VERSION=$pythonVersion"
    Write-Host 'PHASE2=NOT_TESTED (the repository Step B guard remains BLOCKED; this runner does not bypass it).'

    $TempRoot = Join-Path ([IO.Path]::GetTempPath()) ("axiompr1me-chat4-{0}" -f [guid]::NewGuid().ToString('N'))
    $null = New-Item -ItemType Directory -Path $TempRoot
    $sourceRoot = Join-Path $TempRoot 'source'
    $archive = Join-Path $TempRoot 'source.zip'
    $buildVenv = Join-Path $TempRoot 'build-venv'
    $testVenv = Join-Path $TempRoot 'test-venv'
    $wheelhouse = Join-Path $TempRoot 'wheelhouse'
    $dist = Join-Path $TempRoot 'dist'
    $pytestConfig = Join-Path $TempRoot 'pytest.ini'
    New-Item -ItemType Directory -Path $wheelhouse,$dist,$sourceRoot | Out-Null

    Invoke-LoggedNative -Name 'git-archive' -FilePath 'git' `
        -Arguments @('-C',$RepoRoot,'archive','--format=zip',"--output=$archive",$ExpectedCommit) `
        -WorkingDirectory $RepoRoot | Out-Null

    $extractCode = @'
import pathlib, sys, zipfile
archive = pathlib.Path(sys.argv[1])
dest = pathlib.Path(sys.argv[2]).resolve()
with zipfile.ZipFile(archive) as zf:
    for info in zf.infolist():
        target = (dest / info.filename).resolve()
        if target != dest and dest not in target.parents:
            raise SystemExit("archive path escapes extraction directory: " + info.filename)
        if info.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, target.open("wb") as dst:
                dst.write(src.read())
print("EXTRACTED_COMMIT_SOURCE=" + str(dest))
'@
    Invoke-LoggedNative -Name 'extract-commit-archive' -FilePath $PythonExe `
        -Arguments @('-c',$extractCode,$archive,$sourceRoot) -WorkingDirectory $TempRoot | Out-Null

    if (-not (Test-Path (Join-Path $sourceRoot 'pyproject.toml'))) {
        throw 'Exported commit has no root pyproject.toml; cannot build the application wheel.'
    }
    if (-not (Test-Path (Join-Path $sourceRoot 'tests') -PathType Container)) {
        throw 'Exported commit has no root tests directory.'
    }
    if (-not (Test-Path (Join-Path $sourceRoot $RouterTestsPath) -PathType Container)) {
        throw "Exported commit has no required router suite: $RouterTestsPath"
    }

    # Separate build environment. Network is allowed only for this pinned setup.
    Invoke-LoggedNative -Name 'create-build-venv' -FilePath $PythonExe `
        -Arguments @('-m','venv',$buildVenv) -WorkingDirectory $TempRoot | Out-Null
    $buildPython = Get-VenvPython -VenvPath $buildVenv
    Invoke-LoggedNative -Name 'install-pinned-build-tools' -FilePath $buildPython `
        -Arguments @('-m','pip','install','--disable-pip-version-check',
          "pip==$PinnedPip", "build==$PinnedBuild", "setuptools==$PinnedSetuptools",
          "wheel==$PinnedWheel", "packaging==$PinnedPackaging", "pyproject-hooks==$PinnedPyprojectHooks") `
        -WorkingDirectory $TempRoot | Out-Null
    Invoke-LoggedNative -Name 'download-pinned-pytest-wheelhouse' -FilePath $buildPython `
        -Arguments @('-m','pip','download','--only-binary=:all:','--disable-pip-version-check',
          '--dest',$wheelhouse,"pytest==$PinnedPytest") -WorkingDirectory $TempRoot | Out-Null
    Invoke-LoggedNative -Name 'build-application-wheel' -FilePath $buildPython `
        -Arguments @('-m','build','--wheel','--no-isolation','--outdir',$dist,$sourceRoot) `
        -WorkingDirectory $sourceRoot | Out-Null

    $wheels = @(Get-ChildItem -LiteralPath $dist -Filter '*.whl' -File)
    if ($wheels.Count -ne 1) { throw "Expected exactly one application wheel; found $($wheels.Count)." }
    $appWheel = $wheels[0].FullName
    $wheelHash = (Get-FileHash -LiteralPath $appWheel -Algorithm SHA256).Hash.ToLowerInvariant()
    Write-Host "APPLICATION_WHEEL=$appWheel"
    Write-Host "APPLICATION_WHEEL_SHA256=$wheelHash"

    # Clean test environment. Install pytest offline from downloaded wheels,
    # then install the tested commit's app wheel with --no-index --no-deps.
    Invoke-LoggedNative -Name 'create-test-venv' -FilePath $PythonExe `
        -Arguments @('-m','venv',$testVenv) -WorkingDirectory $TempRoot | Out-Null
    $testPython = Get-VenvPython -VenvPath $testVenv
    Invoke-LoggedNative -Name 'install-pytest-offline' -FilePath $testPython `
        -Arguments @('-m','pip','install','--no-index','--find-links',$wheelhouse,"pytest==$PinnedPytest") `
        -WorkingDirectory $TempRoot | Out-Null
    Invoke-LoggedNative -Name 'install-commit-wheel-offline' -FilePath $testPython `
        -Arguments @('-m','pip','install','--no-index','--no-deps',$appWheel) `
        -WorkingDirectory $TempRoot | Out-Null

    # Disable user-site and source-tree imports. The root tests configure one
    # subprocess test to exercise the source entry point; the other imports and
    # the explicit smoke checks resolve the package from this clean venv.
    $oldPythonPath = $env:PYTHONPATH
    $oldNoUserSite = $env:PYTHONNOUSERSITE
    $oldNoBytecode = $env:PYTHONDONTWRITEBYTECODE
    $oldPipNoIndex = $env:PIP_NO_INDEX
    $env:PYTHONPATH = ''
    $env:PYTHONNOUSERSITE = '1'
    $env:PYTHONDONTWRITEBYTECODE = '1'
    $env:PIP_NO_INDEX = '1'
    try {
        $pytestIniText = "[pytest]`naddopts = -ra`n"
        Set-Content -LiteralPath $pytestConfig -Value $pytestIniText -Encoding utf8

        $verifyCode = @'
import pathlib, sys, axiompr1me
module = pathlib.Path(axiompr1me.__file__).resolve()
prefix = pathlib.Path(sys.prefix).resolve()
if prefix not in module.parents:
    raise SystemExit("package did not import from the clean test environment: " + str(module))
print("INSTALLED_PACKAGE=" + str(module))
print("VENV_PREFIX=" + str(prefix))
print("PACKAGE_VERSION=" + axiompr1me.__version__)
'@
        Invoke-LoggedNative -Name 'installed-package-import-check' -FilePath $testPython `
            -Arguments @('-c',$verifyCode) -WorkingDirectory $sourceRoot | Out-Null
        Invoke-LoggedNative -Name 'installed-module-cli-version' -FilePath $testPython `
            -Arguments @('-m','axiompr1me','version') -WorkingDirectory $sourceRoot | Out-Null
        $consoleScript = Join-Path $testVenv 'Scripts/axiompr1me.exe'
        if (-not (Test-Path -LiteralPath $consoleScript -PathType Leaf)) {
            throw 'Installed axiompr1me console-script executable was not created.'
        }
        Invoke-LoggedNative -Name 'installed-console-cli-version' -FilePath $consoleScript `
            -Arguments @('version') -WorkingDirectory $sourceRoot | Out-Null

        Invoke-PytestSuite -Name 'phase1-installed-package' -RelativePath 'tests' `
            -SourceRoot $sourceRoot -TestPython $testPython -PytestConfig $pytestConfig
        Invoke-PytestSuite -Name 'router-installed-package' -RelativePath $RouterTestsPath `
            -SourceRoot $sourceRoot -TestPython $testPython -PytestConfig $pytestConfig

        $menuPath = Join-Path $sourceRoot $MenuTestsPath
        if (Test-Path -LiteralPath $menuPath -PathType Container) {
            Invoke-PytestSuite -Name 'menu-installed-package' -RelativePath $MenuTestsPath `
                -SourceRoot $sourceRoot -TestPython $testPython -PytestConfig $pytestConfig
        }
        else {
            Write-Host "MENU_SUITE=NOT_TESTED (directory absent in this commit: $MenuTestsPath)"
        }
    }
    finally {
        if ($null -eq $oldPythonPath) { Remove-Item Env:PYTHONPATH -ErrorAction SilentlyContinue } else { $env:PYTHONPATH = $oldPythonPath }
        if ($null -eq $oldNoUserSite) { Remove-Item Env:PYTHONNOUSERSITE -ErrorAction SilentlyContinue } else { $env:PYTHONNOUSERSITE = $oldNoUserSite }
        if ($null -eq $oldNoBytecode) { Remove-Item Env:PYTHONDONTWRITEBYTECODE -ErrorAction SilentlyContinue } else { $env:PYTHONDONTWRITEBYTECODE = $oldNoBytecode }
        if ($null -eq $oldPipNoIndex) { Remove-Item Env:PIP_NO_INDEX -ErrorAction SilentlyContinue } else { $env:PIP_NO_INDEX = $oldPipNoIndex }
    }

    $summaryLog = Join-Path $LogDirectory ("summary_{0}.log" -f [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssfffZ'))
    @(
        "EXPECTED_COMMIT=$ExpectedCommit",
        "VERIFIED_HEAD=$head",
        "PYTHON_VERSION=$pythonVersion",
        "APPLICATION_WHEEL=$appWheel",
        "APPLICATION_WHEEL_SHA256=$wheelHash",
        "PHASE2=NOT_TESTED",
        "MENU_SUITE=NOT_TESTED_IF_ABSENT",
        '--- RUN RECORDS ---'
    ) | Set-Content -LiteralPath $summaryLog -Encoding utf8
    foreach ($record in $script:RunRecords) {
        ($record | ConvertTo-Json -Compress) | Add-Content -LiteralPath $summaryLog -Encoding utf8
    }
    $summaryHash = (Get-FileHash -LiteralPath $summaryLog -Algorithm SHA256).Hash.ToLowerInvariant()
    Write-Host "SUMMARY_LOG=$summaryLog"
    Write-Host "SUMMARY_LOG_SHA256=$summaryHash"
    Write-Host 'OVERALL=PASS (all mandatory suites and installed-package checks completed; absent menu suite remains NOT_TESTED).'
    $overall = 'PASS'
}
catch {
    Write-Error "OVERALL=FAIL_OR_BLOCKED: $($_.Exception.Message)"
    $overall = 'FAIL_OR_BLOCKED'
}
finally {
    Write-Host ''
    Write-Host '===== CHAT FOUR RUN RECORDS ====='
    $script:RunRecords | Format-Table Name, Status, ExitCode, Collected, Sha256 -AutoSize
    if ($TempRoot -and (Test-Path -LiteralPath $TempRoot)) {
        if ($KeepTemp) {
            Write-Host "TEMP_RETAINED=$TempRoot"
        }
        else {
            Remove-Item -LiteralPath $TempRoot -Recurse -Force
            Write-Host 'TEMP_CLEANED=True'
        }
    }
}

if ($overall -ne 'PASS') { exit 1 }
exit 0