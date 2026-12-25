#requires -Version 5.1
<#
FILE ID: 030
CANONICAL FILENAME: 030_PRIME_STEST_SUITE_BOOTSTRAP.ps1
TITLE: PRIME STEST Suite — PowerShell Bootstrap and Evidence Runner
PURPOSE: Preflight the exact Axi0mPr1me working branch, create an isolated Python environment, run suite validation/unit/self-tests and optionally run an explicitly selected SUT adapter.
FILE TYPE / FORMAT: Windows PowerShell 5.1 script
VERSION: 1.0.1
STATUS: TEST_ONLY / READY-TO-RUN EVIDENCE HARNESS; NOT A PRIME PRODUCTION RELEASE SCRIPT
PROJECT: Axi0mPr1me
OWNER: Ralph Craythorne
CREATED DATE: 2026-12-25
CREATED TIME: NOT_RECORDED
TIME ZONE: Africa/Johannesburg
CREATED BY: GPT-6 under explicit owner instruction
GENERATOR / TOOL: Standard-library PowerShell 5.1 and Python 3.11+; authored for this repository change
PARENT FILE ID AND VERSION: Items 001, 002, 005, 007, 008, 009; 031 Python harness v1.1.0; 032 catalogue v1.0.0; 033 verifier v1.0.1; 035 unit tests v1.0.0.
SOURCE / ORIGIN: Item 005 MSSV2 v2.0.0; Item 002 §§3, 5–9; user-provided STEST suite chat export.
INPUT FILES AND VERSIONS: 001_NUMBERING_AND_NAMING_STANDARD.md; 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md; 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (v2.0.0 ratified); 007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS.md; 008_INDEPENDENT_REVIEW_REGISTER.md; 031–037 PRIME STEST files on this branch.
LOCAL ABSOLUTE PATH: Resolved from the checked-out Git repository at runtime; no absolute workstation path is assumed.
GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
GIT BRANCH: main
# GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
GIT RELATIVE PATH: 030_PRIME_STEST_SUITE_BOOTSTRAP.ps1
GIT BASE COMMIT INSPECTED: ba9c222408260618e626bd505e717427e04a34d3
GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
DEPENDENCIES: Git; Windows PowerShell 5.1; Python 3.11+; no Python third-party packages.
WHAT THIS FILE DOES: Verifies repo/branch/Item 001/Item 002/tree state, writes pre/post manifests outside the repository, runs the harness tests, optionally runs an adapter, and packages evidence.
WHAT EACH PART DOES: Preflight verifies identity and clean state; setup creates a temporary venv; stages capture command output/exit codes; postflight checks repository cleanliness; evidence manifest records hashes and locations.
FILES CREATED OR MODIFIED: Evidence only under the OS temporary directory; no repository source file is modified by execution.
FILES READ: Current Git Item 001, Item 002, exact HEAD tree, and numbered STEST source/catalogue files.
FILES NEVER TOUCHED: Item 028; main; Item 005; Item 012; production ledger; signing keys; local-only worktrees; unrelated repositories.
SIDE EFFECTS: Creates temporary evidence/venv directories and may call the explicitly selected adapter only in Target/All mode. No Git push, commit, checkout, merge or production mutation.
SECURITY / CREDENTIAL RULES: Does not print secrets. Target endpoint/token configuration is supplied by the operator through environment variables. Raw outputs are not enabled unless explicitly requested.
VALIDATION / TESTS: SelfTest: validate, unittest, two isolated self-tests, reproducibility comparison and independent receipt verification. Target/All: same harness qualification plus explicitly configured SUT adapter execution.
KNOWN LIMITATIONS: A clean harness self-test does not qualify the live 39-engine runtime, production matrix, signed promotion gates, arbitrary external AI providers, universal thread termination, remote streaming or universal semantic equivalence.
RELATED AUTHORITIES: Items 001, 002 (§3, §5–9), 005 MSSV2 v2.0.0, 006, 007, 009.
REVISION HISTORY: 1.0.1 — read Item 001's next-number value dynamically; remove stale 038 expectation.
# -----------------------------------------------------------------------------

# .DESCRIPTION
#     Runs PRIME STEST in a temporary Python virtual environment. Default mode is SelfTest.
#     Target/All modes require an explicit adapter module:function. The script refuses to run
#     from main, from a dirty worktree, against a branch whose remote tip differs from local HEAD,
#     or when any required numbered file/authority is missing.
#
# .EXAMPLE
#     powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\030_PRIME_STEST_SUITE_BOOTSTRAP.ps1
#
# .EXAMPLE
#     .\030_PRIME_STEST_SUITE_BOOTSTRAP.ps1 -Mode Target -Adapter "my_prime_adapter:run" -AdapterPath "C:\MyPrimeRuntime" -RunStress
#>
[CmdletBinding()]
param(
    [ValidateSet('SelfTest', 'Target', 'All')]
    [string]$Mode = 'SelfTest',

    [string]$Adapter = '',
    [string]$AdapterPath = '',
    [switch]$RunStress,
    [ValidateRange(1, 10000)]
    [int]$MaxStressIterations = 100,
    [ValidateRange(0.05, 300.0)]
    [double]$CallTimeoutSeconds = 30.0,
    [switch]$IncludeRaw,
    [string]$PythonCommand = 'python'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$ExpectedBranch = 'work/prime-stest-suite-v1-20261225'
$ExpectedRepositoryPattern = '(?i)(github\.com[:/]RalphCraythorne/Axi0mPr1me)(\.git)?$'
$RequiredFiles = @(
    '001_NUMBERING_AND_NAMING_STANDARD.md',
    '002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md',
    '005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md',
    '007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS.md',
    '008_INDEPENDENT_REVIEW_REGISTER.md',
    '000_PROJECT_HISTORY.md',
    '006_CHANGE_AND_WHY_REGISTER.md',
    '009_SYSTEM_COMPLETION_AND_CAPABILITY_ASSESSMENT.md',
    '030_PRIME_STEST_SUITE_BOOTSTRAP.ps1',
    '031_PRIME_STEST_SUITE_MSSV2.py',
    '032_PRIME_STEST_CATALOGUE_MSSV2.json',
    '033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py',
    '034_PRIME_STEST_SUITE_README_MSSV2.md',
    '035_PRIME_STEST_UNIT_TESTS_MSSV2.py',
    '036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py',
    '037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py'
)
$StageResults = New-Object System.Collections.Generic.List[object]
$RunStatus = 'BLOCKED'
$RepoRoot = $null
$EvidenceRoot = $null
$VenvPython = $null
$VenvRoot = $null
$OriginalPythonPath = $env:PYTHONPATH
$TargetRunManifest = $null
$PythonBytecodeSetting = $env:PYTHONDONTWRITEBYTECODE
$StartUtc = [DateTime]::UtcNow.ToString('o')

function Invoke-GitText {
    param([string[]]$GitArgs)
    $output = & git @GitArgs 2>&1
    $code = $LASTEXITCODE
    if ($code -ne 0) {
        throw ("Git command failed (exit {0}): git {1}`n{2}" -f $code, ($GitArgs -join ' '), ($output -join "`n"))
    }
    return ($output -join "`n").Trim()
}

function Get-TrackedFileHashMap {
    param([string]$Root, [string[]]$Paths)
    $map = [ordered]@{}
    foreach ($relative in $Paths) {
        $full = Join-Path $Root $relative
        if (-not (Test-Path -LiteralPath $full -PathType Leaf)) {
            throw "Required tracked file missing: $relative"
        }
        $map[$relative] = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
    }
    return $map
}

function Invoke-PythonStage {
    param(
        [Parameter(Mandatory = $true)][string]$Name,
        [Parameter(Mandatory = $true)][string[]]$PythonArguments,
        [switch]$AllowTestVerdict
    )
    $stdoutPath = Join-Path $EvidenceRoot ($Name + '.stdout.txt')
    $stderrPath = Join-Path $EvidenceRoot ($Name + '.stderr.txt')
    $commandLine = @($VenvPython) + $PythonArguments
    $timer = [System.Diagnostics.Stopwatch]::StartNew()
    & $VenvPython @PythonArguments 1> $stdoutPath 2> $stderrPath
    $exit = $LASTEXITCODE
    $timer.Stop()
    $stage = [pscustomobject]@{
        name = $Name
        command = $commandLine
        working_directory = $RepoRoot
        exit_code = $exit
        duration_ms = [Math]::Round($timer.Elapsed.TotalMilliseconds, 3)
        stdout_path = $stdoutPath
        stderr_path = $stderrPath
        status = $(if ($exit -eq 0) { 'PASS' } elseif ($AllowTestVerdict -and $exit -in @(1, 2)) { 'EXECUTED' } else { 'FAIL' })
        test_verdict = $(if ($exit -eq 0) { 'PASS' } elseif ($exit -eq 1) { 'FAIL' } elseif ($exit -eq 2) { 'PARTIAL' } else { 'NOT_AVAILABLE' })
    }
    $StageResults.Add($stage)
    Write-Host ("[{0}] {1} (exit {2}; test verdict {3})" -f $stage.status, $Name, $exit, $stage.test_verdict)
    if ($exit -ne 0 -and -not ($AllowTestVerdict -and $exit -in @(1, 2))) {
        $err = ''
        if (Test-Path -LiteralPath $stderrPath) { $err = Get-Content -LiteralPath $stderrPath -Raw }
        throw ("Stage {0} failed with exit {1}. See {2}. {3}" -f $Name, $exit, $stderrPath, $err)
    }
    return $stage
}

try {
    # STAGE 01 — repository identity and branch preflight; no writes.
    $RepoRoot = Invoke-GitText -GitArgs @('rev-parse', '--show-toplevel')
    $RepoRoot = [IO.Path]::GetFullPath($RepoRoot)
    $repoLeaf = Split-Path -Leaf $RepoRoot
    if ($repoLeaf -ne 'Axi0mPr1me') { throw "Wrong repository root: $RepoRoot" }
    $remoteUrl = Invoke-GitText -GitArgs @('remote', 'get-url', 'origin')
    if ($remoteUrl -notmatch $ExpectedRepositoryPattern) { throw "origin is not RalphCraythorne/Axi0mPr1me: $remoteUrl" }
    $branch = Invoke-GitText -GitArgs @('branch', '--show-current')
    if ($branch -ne $ExpectedBranch) { throw "Wrong branch '$branch'; checkout '$ExpectedBranch' first." }
    if ($branch -eq 'main') { throw 'Refusing to run on main.' }
    $head = Invoke-GitText -GitArgs @('rev-parse', 'HEAD')
    $status = Invoke-GitText -GitArgs @('status', '--porcelain')
    if (-not [string]::IsNullOrWhiteSpace($status)) { throw "Working tree is not clean; preserve and review local changes first:`n$status" }
    $remoteLine = & git ls-remote origin ("refs/heads/{0}" -f $ExpectedBranch) 2>&1
    $remoteExit = $LASTEXITCODE
    if ($remoteExit -ne 0 -or -not $remoteLine) { throw 'Could not read the remote working-branch tip.' }
    $remoteHead = (($remoteLine -join "`n").Trim() -split '\s+')[0]
    if ($remoteHead -ne $head) { throw "Local HEAD $head differs from remote branch tip $remoteHead; fetch/review before running." }

    # STAGE 02 — governing documents and exact recursive Git tree.
    $item001 = Get-Content -LiteralPath (Join-Path $RepoRoot '001_NUMBERING_AND_NAMING_STANDARD.md') -Raw
    $item002 = Get-Content -LiteralPath (Join-Path $RepoRoot '002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md') -Raw
    $item005 = Get-Content -LiteralPath (Join-Path $RepoRoot '005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md') -Raw
    if ($item001 -notmatch '(?m)^\*\*Item:\*\* 001') { throw 'Item 001 header check failed.' }
    if ($item002 -notmatch '(?m)^\*\*Item:\*\* 002') { throw 'Item 002 header check failed.' }
    if ($item002 -notmatch '(?im)^#{1,4}\s*3\b') { throw 'Could not locate Item 002 section 3.' }
    if ($item002 -notmatch '(?i)paste-and-run|paste.{0,30}PowerShell|ready-to-run') { throw 'Item 002 paste-and-run instruction marker not found.' }
    if ($item005 -notmatch '(?i)Specification version.*2\.0\.0|V2\.0\.0') { throw 'Item 005 ratified MSSV2 version marker not found.' }
    $nextNumberMatch = [regex]::Match($item001, '(?im)^\*\*Next available number:\*\*\s*(\d{3})')
    if (-not $nextNumberMatch.Success) { throw 'Could not read the current next available number from Item 001.' }
    $item001NextNumber = $nextNumberMatch.Groups[1].Value
    if ($item005 -notmatch '(?i)128 domains|128-domain') { throw 'Item 005 domain architecture marker not found.' }
    $tree = Invoke-GitText -GitArgs @('ls-tree', '-r', '--name-only', 'HEAD')
    $treePaths = @($tree -split "`n" | Where-Object { $_ })
    foreach ($path in $RequiredFiles) {
        if ($treePaths -notcontains $path) { throw "Required branch file absent from Git tree: $path" }
    }
    if ($item001 -notmatch '030_PRIME_STEST_SUITE_BOOTSTRAP\.ps1' -or
        $item001 -notmatch '031_PRIME_STEST_SUITE_MSSV2\.py' -or
        $item001 -notmatch '037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2\.py') {
        throw 'Item 001 STEST file-register check failed.'
    }
    $sourceHashes = Get-TrackedFileHashMap -Root $RepoRoot -Paths $RequiredFiles
    $pythonInfo = & $PythonCommand --version 2>&1
    if ($LASTEXITCODE -ne 0) { throw "Python command unavailable: $PythonCommand" }
    $pythonText = ($pythonInfo -join ' ').Trim()
    if ($pythonText -notmatch 'Python\s+(?<major>\d+)\.(?<minor>\d+)\.(?<patch>\d+)') {
        throw "Could not parse Python version: $pythonText"
    }
    $pythonVersion = [version]("{0}.{1}.{2}" -f $Matches.major, $Matches.minor, $Matches.patch)
    if ($pythonVersion -lt [version]'3.11.0') { throw "Python 3.11+ required; found: $pythonText" }
    $pythonExe = (Get-Command $PythonCommand -ErrorAction Stop).Source

    # STAGE 03 — evidence workspace and pre-run manifest; only OS TEMP is written.
    $RunStatus = 'RUNNING'
    $stamp = [DateTime]::Now.ToString('yyyyMMdd_HHmmss')
    $EvidenceRoot = Join-Path ([IO.Path]::GetTempPath()) ("PRIME_STEST_EVIDENCE_{0}_{1}" -f $stamp, ([Guid]::NewGuid().ToString('N').Substring(0, 8)))
    New-Item -ItemType Directory -Path $EvidenceRoot -Force | Out-Null
    $VenvRoot = $EvidenceRoot + '.venv'
    $venvPath = $VenvRoot
    & $pythonExe -m venv $venvPath
    if ($LASTEXITCODE -ne 0) { throw 'Python virtual-environment creation failed.' }
    $VenvPython = Join-Path $venvPath 'Scripts\python.exe'
    if (-not (Test-Path -LiteralPath $VenvPython -PathType Leaf)) { throw "Venv Python executable missing: $VenvPython" }
    $env:PYTHONDONTWRITEBYTECODE = '1'

    $preManifest = [ordered]@{
        run_id = 'PRIME-STEST-' + [Guid]::NewGuid().ToString('N')
        started_utc = $StartUtc
        repository = 'RalphCraythorne/Axi0mPr1me'
        remote_url = $remoteUrl
        branch = $branch
        commit = $head
        remote_branch_commit = $remoteHead
        tree_entry_count = $treePaths.Count
        item001_next_number = $item001NextNumber
        item002_section_3_checked = $true
        item005_ratified_v2_0_0_checked = $true
        item007_and_item008_read = $true
        python_command = $pythonExe
        python_version = $pythonText
        powershell_version = $PSVersionTable.PSVersion.ToString()
        platform = [Environment]::OSVersion.VersionString
        source_sha256 = $sourceHashes
        evidence_root = $EvidenceRoot
        stages = @()
        scope = 'TEST_ONLY; no production ledger or canonical PRIME runtime writes'
    }
    $preManifest | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $EvidenceRoot 'manifest.pre.json') -Encoding UTF8

    # STAGE 04 — package syntax check without py_compile side effects in the Git worktree.
    $pyFiles = @(
        '031_PRIME_STEST_SUITE_MSSV2.py',
        '033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py',
        '035_PRIME_STEST_UNIT_TESTS_MSSV2.py',
        '036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py',
        '037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py'
    ) | ForEach-Object { Join-Path $RepoRoot $_ }
    $compileCode = 'import pathlib,sys; [compile(pathlib.Path(p).read_text(encoding="utf-8"), p, "exec") for p in sys.argv[1:]]'
    Invoke-PythonStage -Name 'syntax_compile' -PythonArguments (@('-B', '-c', $compileCode) + $pyFiles) | Out-Null

    # STAGE 05 — strict source catalogue and MSSV2 static-contract validation.
    Invoke-PythonStage -Name 'catalogue_architecture_validation' -PythonArguments @(
        '-B', (Join-Path $RepoRoot '031_PRIME_STEST_SUITE_MSSV2.py'), 'validate', '--strict',
        '--catalogue', (Join-Path $RepoRoot '032_PRIME_STEST_CATALOGUE_MSSV2.json'),
        '--out', (Join-Path $EvidenceRoot 'validation.json')
    ) | Out-Null

    # STAGE 06 — standalone standard-library unit and contract tests.
    Invoke-PythonStage -Name 'unit_contract_tests' -PythonArguments @('-B', (Join-Path $RepoRoot '035_PRIME_STEST_UNIT_TESTS_MSSV2.py')) | Out-Null

    # STAGE 07 — independent clean-directory self-tests, repeated twice.
    $run1Root = Join-Path $EvidenceRoot 'selftest_run1'
    $run2Root = Join-Path $EvidenceRoot 'selftest_run2'
    New-Item -ItemType Directory -Path $run1Root | Out-Null
    New-Item -ItemType Directory -Path $run2Root | Out-Null
    Invoke-PythonStage -Name 'self_test_run_1' -PythonArguments @('-B', (Join-Path $RepoRoot '031_PRIME_STEST_SUITE_MSSV2.py'), 'self-test', '--out-root', $run1Root) | Out-Null
    Invoke-PythonStage -Name 'self_test_run_2' -PythonArguments @('-B', (Join-Path $RepoRoot '031_PRIME_STEST_SUITE_MSSV2.py'), 'self-test', '--out-root', $run2Root) | Out-Null
    Invoke-PythonStage -Name 'self_test_reproducibility_compare' -PythonArguments @('-B', (Join-Path $RepoRoot '031_PRIME_STEST_SUITE_MSSV2.py'), 'compare', '--run1', $run1Root, '--run2', $run2Root) | Out-Null

    # STAGE 08 — receipt verification with the separately implemented verifier.
    foreach ($root in @($run1Root, $run2Root)) {
        $receiptFiles = @(Get-ChildItem -LiteralPath $root -Filter 'receipts.jsonl' -File -Recurse)
        if ($receiptFiles.Count -ne 1) { throw "Expected exactly one receipts.jsonl under $root; found $($receiptFiles.Count)." }
        $receiptPath = $receiptFiles[0].FullName
        $name = if ($root -eq $run1Root) { 'receipt_verify_run_1' } else { 'receipt_verify_run_2' }
        Invoke-PythonStage -Name $name -PythonArguments @('-B', (Join-Path $RepoRoot '033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py'), '--receipts', $receiptPath) | Out-Null
    }

    # STAGE 09 — optional target execution. No adapter is contacted in SelfTest mode.
    if ($Mode -in @('Target', 'All')) {
        if ([string]::IsNullOrWhiteSpace($Adapter)) { throw 'Target/All mode requires -Adapter module:function.' }
        if ($AdapterPath) {
            if (-not (Test-Path -LiteralPath $AdapterPath -PathType Container)) { throw "Adapter path not found: $AdapterPath" }
            if ($OriginalPythonPath) { $env:PYTHONPATH = $AdapterPath + [IO.Path]::PathSeparator + $OriginalPythonPath }
            else { $env:PYTHONPATH = $AdapterPath }
        }
        $targetOut = Join-Path $EvidenceRoot 'sut_target_run'
        New-Item -ItemType Directory -Path $targetOut | Out-Null
        $targetArgs = @('-B', (Join-Path $RepoRoot '031_PRIME_STEST_SUITE_MSSV2.py'), 'run',
            '--adapter', $Adapter,
            '--catalogue', (Join-Path $RepoRoot '032_PRIME_STEST_CATALOGUE_MSSV2.json'),
            '--out-root', $targetOut,
            '--call-timeout-s', ([string]$CallTimeoutSeconds),
            '--max-stress-iters', ([string]$MaxStressIterations))
        if ($RunStress) { $targetArgs += '--stress' }
        if ($IncludeRaw) { $targetArgs += '--include-raw' }
        Invoke-PythonStage -Name 'sut_catalogue_execution' -PythonArguments $targetArgs -AllowTestVerdict | Out-Null
        $targetManifestFiles = @(Get-ChildItem -LiteralPath $targetOut -Filter 'run_manifest.json' -File -Recurse)
        if ($targetManifestFiles.Count -ne 1) { throw "SUT run did not produce exactly one run_manifest.json; found $($targetManifestFiles.Count)." }
        $TargetRunManifest = Get-Content -LiteralPath $targetManifestFiles[0].FullName -Raw | ConvertFrom-Json
    }

    # STAGE 10 — post-run repository safety check and evidence package.
    $postHead = Invoke-GitText -GitArgs @('rev-parse', 'HEAD')
    $postStatus = Invoke-GitText -GitArgs @('status', '--porcelain')
    $postHashes = Get-TrackedFileHashMap -Root $RepoRoot -Paths $RequiredFiles
    if ($postHead -ne $head) { throw 'Repository HEAD changed during test execution.' }
    if (-not [string]::IsNullOrWhiteSpace($postStatus)) { throw "Repository became dirty during testing:`n$postStatus" }
    foreach ($key in $sourceHashes.Keys) {
        if ($sourceHashes[$key] -ne $postHashes[$key]) { throw "Source file changed during testing: $key" }
    }
    $RunStatus = if ($StageResults | Where-Object { $_.status -notin @('PASS', 'EXECUTED') }) { 'FAIL' } else { 'PASS' }
    if ($VenvRoot -and (Test-Path -LiteralPath $VenvRoot)) {
        Remove-Item -LiteralPath $VenvRoot -Recurse -Force
    }
    $finalManifest = [ordered]@{
        run_id = $preManifest.run_id
        started_utc = $StartUtc
        finished_utc = [DateTime]::UtcNow().ToString('o')
        status = $RunStatus
        mode = $Mode
        repository = $preManifest.repository
        branch = $branch
        commit = $head
        remote_branch_commit = $remoteHead
        tree_entry_count = $treePaths.Count
        python_version = $preManifest.python_version
        powershell_version = $preManifest.powershell_version
        source_sha256_pre = $sourceHashes
        source_sha256_post = $postHashes
        repository_clean_after = $true
        repository_head_unchanged = $true
        stages = @($StageResults)
        adapter = $Adapter
        adapter_path = $AdapterPath
        target_verdict = $(if ($TargetRunManifest) { $TargetRunManifest.status } else { 'NOT_RUN' })
        target_run_manifest = $TargetRunManifest
        stress_requested = [bool]$RunStress
        max_stress_iterations = $MaxStressIterations
        call_timeout_seconds = $CallTimeoutSeconds
        evidence_root = $EvidenceRoot
        evidence_scope = 'TEST_ONLY; harness self-test and optional adapter run only'
        explicit_non_claims = @(
            'arbitrary external AI reliability',
            'exhaustive defect-class discovery',
            'arbitrary Python thread termination',
            'remote-network streaming reliability',
            'universal natural-language semantic equivalence',
            'live 39-engine dispatch and 41-position ARC persistence',
            'signed production activation matrix and criticality artefacts',
            'seven-gate production promotion or VERIFIED1 qualification'
        )
    }
    $manifestPath = Join-Path $EvidenceRoot 'manifest.json'
    $finalManifest | ConvertTo-Json -Depth 15 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
    $zipPath = $EvidenceRoot + '.zip'
    if (Test-Path -LiteralPath $zipPath) { throw "Evidence archive already exists: $zipPath" }
    Compress-Archive -Path (Join-Path $EvidenceRoot '*') -DestinationPath $zipPath -CompressionLevel Optimal
    Write-Host ''
    Write-Host ("RESULT: {0}" -f $RunStatus)
    Write-Host ("EVIDENCE DIRECTORY: {0}" -f $EvidenceRoot)
    Write-Host ("EVIDENCE ZIP: {0}" -f $zipPath)
    Write-Host ("GIT COMMIT: {0}" -f $head)
    if ($TargetRunManifest) { Write-Host ("SUT VERDICT: {0}" -f $TargetRunManifest.status) }
    if ($Mode -eq 'Target') {
        Write-Host 'Target run verdict is in the SUT run_manifest.json; a PARTIAL/FAIL target result is evidence, not a harness bootstrap failure.'
    }
}
catch {
    if ($RunStatus -eq 'BLOCKED') { $RunStatus = 'BLOCKED' } else { $RunStatus = 'FAIL' }
    $message = $_.Exception.Message
    Write-Host ("ERROR: {0}" -f $message) -ForegroundColor Red
    if ($EvidenceRoot -and (Test-Path -LiteralPath $EvidenceRoot)) {
        $failure = [ordered]@{
            status = $RunStatus
            started_utc = $StartUtc
            finished_utc = [DateTime]::UtcNow().ToString('o')
            error = $message
            stages = @($StageResults)
            evidence_root = $EvidenceRoot
        }
        $failure | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $EvidenceRoot 'failure_manifest.json') -Encoding UTF8
        Write-Host ("PARTIAL EVIDENCE DIRECTORY: {0}" -f $EvidenceRoot)
    }
}
finally {
    if ($VenvRoot -and (Test-Path -LiteralPath $VenvRoot)) {
        Remove-Item -LiteralPath $VenvRoot -Recurse -Force -ErrorAction SilentlyContinue
    }
    $env:PYTHONPATH = $OriginalPythonPath
    if ($null -eq $PythonBytecodeSetting) { Remove-Item Env:\PYTHONDONTWRITEBYTECODE -ErrorAction SilentlyContinue }
    else { $env:PYTHONDONTWRITEBYTECODE = $PythonBytecodeSetting }
}

if ($RunStatus -eq 'PASS') { exit 0 }
if ($RunStatus -eq 'BLOCKED') { exit 2 }
exit 1