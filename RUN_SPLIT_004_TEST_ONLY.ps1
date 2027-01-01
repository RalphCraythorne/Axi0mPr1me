# LOCAL TEST-ONLY RUNNER — Engine 004 SPLIT
# Requires PowerShell 7 and Python 3.13+ via the Windows py launcher.
# Runs from this extracted package directory. Python bytecode writes are disabled.
# Test fixtures use temporary directories; no production data, Git or network is used.

[CmdletBinding()]
param(
    [string]$PythonLauncher = 'py'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if ($PSVersionTable.PSVersion.Major -lt 7) {
    throw "POWERSHELL_7_REQUIRED: current=$($PSVersionTable.PSVersion)"
}

$launcher = Get-Command $PythonLauncher -ErrorAction Stop
$probe = & $launcher.Source -3.13 --version 2>&1
if ($LASTEXITCODE -ne 0 -or (($probe -join ' ') -notmatch 'Python\s+3\.(1[3-9]|[2-9][0-9])')) {
    throw "PYTHON_3_13_OR_LATER_REQUIRED: launcher=$PythonLauncher output=$(($probe -join ' '))"
}
$pythonVersion = ($probe -join ' ').Trim()

$required = @(
    '007.10_POS01_RECEIVE_RCV.py',
    '007.11_POS02_REGISTER_REG.py',
    '007.12_POS03_CONVERT_CNV.py',
    '007.13_POS04_SPLIT_SPL.py',
    'test_007_10_POS01_RECEIVE_RCV.py',
    'test_007_11_POS02_REGISTER_REG.py',
    'test_007_12_POS03_CONVERT_CNV.py',
    '009.86_POS04_SPLIT_SPL_TEST.py'
)
$missing = @($required | Where-Object { -not (Test-Path -LiteralPath (Join-Path $PSScriptRoot $_) -PathType Leaf) })
if ($missing.Count -gt 0) {
    throw "PACKAGE_INCOMPLETE: missing=$($missing -join ', ')"
}

$runId = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssfffZ')
$runRoot = Join-Path $PSScriptRoot (Join-Path '_RUNS' $runId)
New-Item -ItemType Directory -Path $runRoot -Force | Out-Null
$results = [System.Collections.Generic.List[object]]::new()

function Invoke-PrimePython {
    param(
        [Parameter(Mandatory)][string]$Label,
        [Parameter(Mandatory)][string[]]$Arguments,
        [Parameter(Mandatory)][string]$LogName
    )
    $log = Join-Path $runRoot $LogName
    $exitCode = -1
    Push-Location -LiteralPath $PSScriptRoot
    try {
        "RUN_ID=$runId" | Set-Content -LiteralPath $log -Encoding utf8
        "PYTHON=$pythonVersion" | Add-Content -LiteralPath $log -Encoding utf8
        "CWD=$PSScriptRoot" | Add-Content -LiteralPath $log -Encoding utf8
        "COMMAND=$PythonLauncher -3.13 -B $($Arguments -join ' ')" | Add-Content -LiteralPath $log -Encoding utf8
        & $launcher.Source -3.13 -B @Arguments *>> $log
        $exitCode = $LASTEXITCODE
    }
    finally {
        Pop-Location
    }
    $status = if ($exitCode -eq 0) { 'PASS' } else { 'FAIL' }
    $results.Add([pscustomobject]@{
        label = $Label
        status = $status
        exit_code = $exitCode
        log = $log
        log_sha256 = (Get-FileHash -LiteralPath $log -Algorithm SHA256).Hash.ToLowerInvariant()
    }) | Out-Null
    Write-Host "[$status] $Label (exit=$exitCode)"
}

# Syntax-check without py_compile so no __pycache__ is written into the package.
$astCode = 'import ast,pathlib,sys; [ast.parse(pathlib.Path(p).read_text(encoding="utf-8"), filename=p) for p in sys.argv[1:]]; print("AST_PARSE_PASS", len(sys.argv)-1)'
$syntaxArgs = @('-c', $astCode) + $required
Invoke-PrimePython -Label 'Python source/test syntax' -Arguments $syntaxArgs -LogName 'SYNTAX.log'

Invoke-PrimePython -Label 'SPLIT 004 conformance tests' -Arguments @('009.86_POS04_SPLIT_SPL_TEST.py') -LogName 'SPLIT_004.log'
Invoke-PrimePython -Label 'CONVERT 003 tests' -Arguments @('-m','unittest','-v','test_007_12_POS03_CONVERT_CNV') -LogName 'CONVERT_003.log'
Invoke-PrimePython -Label 'RECEIVE 001 tests' -Arguments @('-m','unittest','-v','test_007_10_POS01_RECEIVE_RCV') -LogName 'RECEIVE_001.log'
Invoke-PrimePython -Label 'REGISTER 002 tests' -Arguments @('-m','unittest','-v','test_007_11_POS02_REGISTER_REG') -LogName 'REGISTER_002.log'
Invoke-PrimePython -Label 'RECEIVE + REGISTER 001-002 regression' -Arguments @('-m','unittest','-v','test_007_10_POS01_RECEIVE_RCV','test_007_11_POS02_REGISTER_REG') -LogName 'RECEIVE_REGISTER_001_002.log'
Invoke-PrimePython -Label 'Combined 001-003 regression' -Arguments @('-m','unittest','-v','test_007_10_POS01_RECEIVE_RCV','test_007_11_POS02_REGISTER_REG','test_007_12_POS03_CONVERT_CNV') -LogName 'ENGINES_001_003.log'

$summary = [ordered]@{
    schema = 'PRIME_SPLIT_004_TEST_ONLY_RUN_SUMMARY_V1'
    run_id_utc = $runId
    python = $pythonVersion
    execution_profile = 'TEST_ONLY'
    package_root = $PSScriptRoot
    contract = [ordered]@{
        file_id = '009.47'
        path = '009.47_POS04_SPLIT_SPL_CONTRACT.md'
        blob_sha1 = '760e775399f31c6e31aaa971ae21834ad0c8baa3'
        status = 'PROPOSED_NOT_RATIFIED'
    }
    results = @($results)
    counts = [ordered]@{
        pass = @($results | Where-Object status -eq 'PASS').Count
        fail = @($results | Where-Object status -eq 'FAIL').Count
    }
    limitations = @(
        'TEST_ONLY candidate only; no production dispatch or canonical ARC qualification.'
        'The literal-byte delimiter fixture profile is explicitly unapproved.'
        'Tests establish byte segmentation and reconstruction, not semantic atomicity.'
        'No MODE 1 promotion, VERIFIED1, AVeriTeC prediction or official scoring.'
        'Windows execution of this runner is not claimed until the user runs it.'
    )
}
$summaryPath = Join-Path $runRoot 'RUN_SUMMARY.json'
$summary | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $summaryPath -Encoding utf8
$results | Export-Csv -LiteralPath (Join-Path $runRoot 'RUN_SUMMARY.csv') -NoTypeInformation -Encoding utf8
Write-Host "RUN_ROOT=$runRoot"
Write-Host "SUMMARY=$summaryPath"
if (@($results | Where-Object status -ne 'PASS').Count -gt 0) { exit 1 }
exit 0
