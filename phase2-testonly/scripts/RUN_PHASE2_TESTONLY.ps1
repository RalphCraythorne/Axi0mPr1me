[CmdletBinding()]
param([string]$Python = "python")
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Evidence = Join-Path $Root "evidence\phase2"
$RunId = [DateTime]::UtcNow.ToString("yyyyMMddTHHmmssZ")
$ReportPath = Join-Path $Evidence "PHASE2_TESTONLY_RUN_$RunId.json"
New-Item -ItemType Directory -Path $Evidence -Force | Out-Null
$Report = [ordered]@{ run_id=$RunId; profile="TEST_ONLY"; status="NOT_TESTED"; python=$null; commands=@(); errors=@() }
try {
  Push-Location $Root
  $v = & $Python --version 2>&1
  if ($LASTEXITCODE -ne 0) { throw "Python unavailable: $v" }
  if ([string]$v -notmatch 'Python\s+(\d+)\.(\d+)') { throw "Could not parse Python version: $v" }
  if ([int]$Matches[1] -lt 3 -or ([int]$Matches[1] -eq 3 -and [int]$Matches[2] -lt 11)) { throw "Python 3.11+ required" }
  $Report.python = [string]$v
  $Venv = Join-Path $Root ".venv"
  if (-not (Test-Path -LiteralPath $Venv)) { & $Python -m venv $Venv; if ($LASTEXITCODE -ne 0) { throw "venv creation failed" } }
  $VPy = Join-Path $Venv "Scripts\python.exe"
  if (-not (Test-Path -LiteralPath $VPy)) { throw "Venv interpreter missing: $VPy" }
  & $VPy -m pip install -e ".[dev]"
  $x=$LASTEXITCODE; $Report.commands += @{name="pip install";exit_code=$x}; if ($x -ne 0) { throw "Install failed: $x" }
  & $VPy -W error::ResourceWarning -m pytest
  $x=$LASTEXITCODE; $Report.commands += @{name="pytest";exit_code=$x}; if ($x -ne 0) { throw "Tests failed: $x" }
  & $VPy -m axiompr1me self-check
  $x=$LASTEXITCODE; $Report.commands += @{name="self-check";exit_code=$x}; if ($x -ne 0) { throw "Self-check failed: $x" }
  & $VPy -m axiompr1me demo
  $x=$LASTEXITCODE; $Report.commands += @{name="demo";exit_code=$x}; if ($x -ne 0) { throw "Demo failed: $x" }
  $Report.status="PASS"
} catch {
  $Report.status="FAIL"; $Report.errors += [string]$_; throw
} finally {
  if ((Get-Location).Path -eq $Root) { Pop-Location }
  $Report | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $ReportPath -Encoding utf8
  Write-Host "Evidence report: $ReportPath"
  Write-Host "Status: $($Report.status)"
}
