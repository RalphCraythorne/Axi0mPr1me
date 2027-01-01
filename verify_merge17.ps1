#requires -Version 5.1
param(
    [string]$Merged = 'Z:\tools\AXIOMPRIME_FULL_MERGED_20261230_212555.txt',
    [string]$Baseline = 'Z:\Axi0mPr1me-17ITEM',
    [string]$ExpectedMergedSha = 'aff26be0698dd4192a33be92a7af25dc12785e9f388a2216458174f12c729a81'
)
Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'

# READ-ONLY integrity check: is the merged text file a faithful copy of the baseline?
# Writes nothing to the baseline. Writes one report to Z:\tools. No pytest, no apply mode.
if (-not (Test-Path -LiteralPath $Merged -PathType Leaf)) { throw "Merged file not found: $Merged" }
if (-not (Test-Path -LiteralPath $Baseline -PathType Container)) { throw "Baseline not found: $Baseline" }

$mergedSha = (Get-FileHash -LiteralPath $Merged -Algorithm SHA256).Hash.ToLowerInvariant()
$text = [IO.File]::ReadAllText($Merged)

$beginRe = [regex]'(?m)^=====BEGIN FILE (\d{3})/(\d{3}) \| PATH: (.*?) \| BYTES: (\d+) \| SHA256: ([0-9a-f]{64}) =====\r?\n'
$begins = $beginRe.Matches($text)

$blocks = New-Object System.Collections.Generic.List[object]
$problems = New-Object System.Collections.Generic.List[string]
$included = 0; $listed = 0; $bodyMismatch = 0; $hashMismatch = 0; $missing = 0

foreach ($m in $begins) {
    $n = $m.Groups[1].Value; $t = $m.Groups[2].Value
    $rel = $m.Groups[3].Value; $sha = $m.Groups[5].Value
    $start = $m.Index + $m.Length
    $endMarker = "=====END FILE $n/$t ====="
    $endIdx = $text.IndexOf($endMarker, $start, [StringComparison]::Ordinal)
    if ($endIdx -lt 0) { $problems.Add("NO END MARKER: $rel"); continue }
    $body = $text.Substring($start, $endIdx - $start)
    $blocks.Add($rel)

    $full = Join-Path $Baseline $rel
    if (-not (Test-Path -LiteralPath $full -PathType Leaf)) { $missing++; $problems.Add("NOT IN BASELINE: $rel"); continue }

    $actualSha = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualSha -ne $sha) { $hashMismatch++; $problems.Add("BASELINE HASH DIFFERS FROM INDEX: $rel") }

    if ($body.StartsWith('[CONTENT NOT INCLUDED')) { $listed++; continue }

    $orig = [IO.File]::ReadAllText($full)
    $expected = $orig
    if (-not $expected.EndsWith("`n")) { $expected += "`r`n" }
    if ($body -ceq $expected) { $included++ } else { $bodyMismatch++; $problems.Add("CONTENT DIFFERS: $rel") }
}

$baseFiles = @(Get-ChildItem -LiteralPath $Baseline -Recurse -File -Force | ForEach-Object { $_.FullName.Substring($Baseline.TrimEnd('\').Length + 1) })
$inMerged = @{}
foreach ($b in $blocks) { $inMerged[$b.ToLowerInvariant()] = $true }
$unexpected = 0
foreach ($bf in $baseFiles) { if (-not $inMerged.ContainsKey($bf.ToLowerInvariant())) { $unexpected++; $problems.Add("IN BASELINE BUT NOT IN MERGED FILE: $bf") } }

$Stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$Report = "Z:\tools\MERGE_VERIFICATION_$Stamp.txt"
$lines = New-Object System.Collections.Generic.List[string]
$lines.Add('MERGED FILE VERIFICATION (READ-ONLY)')
$lines.Add("MERGED=$Merged")
$lines.Add("MERGED_SHA256=$mergedSha")
$lines.Add("MERGED_SHA256_MATCHES_EXPECTED=$($mergedSha -eq $ExpectedMergedSha.ToLowerInvariant())")
$lines.Add("BASELINE=$Baseline")
$lines.Add("BASELINE_FILE_COUNT=$($baseFiles.Count)")
$lines.Add("BLOCKS_IN_MERGED_FILE=$($blocks.Count)")
$lines.Add("TEXT_BLOCKS_IDENTICAL_TO_BASELINE=$included")
$lines.Add("BINARY_OR_ENCODED_LISTED_BY_HASH_ONLY=$listed")
$lines.Add("CONTENT_DIFFERENCES=$bodyMismatch")
$lines.Add("BASELINE_HASH_DIFFERS_FROM_INDEX=$hashMismatch")
$lines.Add("MISSING_FROM_BASELINE=$missing")
$lines.Add("UNEXPECTED_IN_BASELINE_NOT_IN_MERGED=$unexpected")
$lines.Add('PROBLEMS:')
if ($problems.Count -eq 0) { $lines.Add('None.') } else { foreach ($p in $problems) { $lines.Add("- $p") } }
Set-Content -LiteralPath $Report -Value $lines -Encoding UTF8

Write-Host ''
Write-Host 'VERIFICATION COMPLETE (READ-ONLY)'
$lines | Select-Object -First 12 | ForEach-Object { Write-Host $_ }
Write-Host "PROBLEM_COUNT=$($problems.Count)"
Write-Host "REPORT=$Report"
Write-Host 'BASELINE_MODIFIED=NO'
