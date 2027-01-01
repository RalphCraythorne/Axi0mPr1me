#requires -Version 5.1
param([int]$PackKB = 60, [switch]$SkipLogs)
Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'

# READ-ONLY. Builds SMALL review packs from the 17-item copy so an uploader with a tight size limit
# can send everything in order. Writes only a new folder under Z:\tools. Nothing in the copy is changed.
# Each pack is about -PackKB kilobytes. Files bigger than one pack are split by lines into labelled parts.
# Binary and encoded files are indexed by hash only. -SkipLogs also leaves .log files out of the packs.

$Root = 'Z:\Axi0mPr1me-17ITEM'
if (-not (Test-Path -LiteralPath $Root -PathType Container)) { throw "Not found: $Root" }
$Stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$OutDir = Join-Path 'Z:\tools' "AXIOMPRIME_PACKS_$Stamp"
New-Item -ItemType Directory -Path $OutDir | Out-Null
$Enc = New-Object System.Text.UTF8Encoding($false)
$Limit = [int]$PackKB * 1024
$BinExt = @('.png', '.gz', '.b64', '.zip', '.pdf', '.exe', '.dll', '.jpg', '.jpeg', '.gif', '.ico', '.pyc')

function Test-Skip([string]$Path, [string]$Name, [string]$Ext) {
    if ($Ext -in $BinExt) { return 'binary or encoded file type' }
    if ($Name -match '\.part\d\d$') { return 'split encoded archive part' }
    if ($SkipLogs -and $Ext -eq '.log') { return 'log file left out by -SkipLogs' }
    $fs = [IO.File]::OpenRead($Path)
    try {
        $buf = New-Object byte[] 8192
        $n = $fs.Read($buf, 0, 8192)
        if ($n -gt 0 -and ([Array]::IndexOf($buf, [byte]0, 0, $n) -ge 0)) { return 'contains NUL bytes (binary)' }
    }
    finally { $fs.Close() }
    return ''
}

function New-Seq([string]$Prefix, [string]$Title) {
    return @{ Prefix = $Prefix; Title = $Title; Sb = (New-Object System.Text.StringBuilder); Bytes = 0; N = 0; Files = (New-Object System.Collections.Generic.List[string]) }
}
function Close-Seq($q) {
    if ($q.Sb.Length -gt 0) {
        $q.N++
        $p = Join-Path $OutDir ('{0}_{1:D3}.txt' -f $q.Prefix, $q.N)
        [IO.File]::WriteAllText($p, $q.Sb.ToString(), $Enc)
        $q.Files.Add($p)
        [void]$q.Sb.Clear()
        $q.Bytes = 0
    }
}
function Add-Block($q, [string]$Text) {
    $b = $Enc.GetByteCount($Text)
    if ($q.Bytes -gt 0 -and ($q.Bytes + $b) -gt $Limit) { Close-Seq $q }
    if ($q.Bytes -eq 0) {
        $h = "AXIOMPRIME REVIEW PACK - $($q.Title) - PART $($q.N + 1)`r`nRead the index files (A_INDEX_*) first. Parts are in order. Content is unedited.`r`n`r`n"
        [void]$q.Sb.Append($h)
        $q.Bytes += $Enc.GetByteCount($h)
    }
    [void]$q.Sb.Append($Text)
    $q.Bytes += $b
}

$All = @(Get-ChildItem -LiteralPath $Root -Recurse -File -Force)
$Meta = New-Object System.Collections.Generic.List[object]
foreach ($f in $All) {
    $rel = $f.FullName.Substring($Root.Length).TrimStart('\')
    $parts = $rel -split '\\'
    $top = $parts[0]
    if ($parts.Count -gt 1 -and $top -match '^\d{3}_') { $grp = 0 }
    elseif ($parts.Count -eq 1) { $grp = 1 }
    elseif ($top -eq '.github') { $grp = 2 }
    elseif ($top -eq 'src') { $grp = 3 }
    elseif ($top -eq 'tests') { $grp = 4 }
    else { $grp = 5 }
    $skip = Test-Skip -Path $f.FullName -Name $f.Name -Ext $f.Extension.ToLowerInvariant()
    $hash = (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $Meta.Add([pscustomobject]@{ Group = $grp; Rel = $rel; Full = $f.FullName; Bytes = $f.Length; Sha = $hash; Skip = $skip })
}
$Ordered = @($Meta | Sort-Object Group, Rel)
$Total = $Ordered.Count

# Index files (A_INDEX_*), also small.
$Idx = New-Seq 'A_INDEX' 'INDEX'
$brief = @'
AXI0MPR1ME - REVIEW PACKS OF THE 17-ITEM COPY
Purpose: let an independent reviewer read the whole project in order, in small parts.
Brief: report overlapping or duplicate documents and conflicting statements; numbering and naming problems;
outdated, contradictory or misplaced statements; a proposed consolidation order; anything you cannot classify.
Cite file paths and SHA-256. Do not assume which copy of a repeated document is authoritative.
Order: 17 numbered folders (000 to 016), then root files, .github, src, tests.
Files are shown unedited. Binary and encoded files are listed with their hash only.
Decisions already made for the copy: (A) src/axiompr1me/__init__.py kept unchanged; (B) old Item 040 ACTION
content sits in 016_ACTION; (C) actual SHA-256 values are used instead of the stale 001.02 baseline.
The file named *.tar.gz.b64 (without .partNN) was created by the copy process; the four .partNN files are the originals.

FILE INDEX (number | path | bytes | sha256 | content)
'@
Add-Block $Idx ($brief + "`r`n")
$i = 0
foreach ($m in $Ordered) {
    $i++
    $state = if ($m.Skip -eq '') { 'INCLUDED' } else { 'NOT INCLUDED (' + $m.Skip + ')' }
    Add-Block $Idx ("{0:D3} | {1} | {2} | {3} | {4}`r`n" -f $i, $m.Rel, $m.Bytes, $m.Sha, $state)
}
Close-Seq $Idx

# Content packs (B_PACK_*).
$Pk = New-Seq 'B_PACK' 'CONTENT'
$Map = New-Object System.Collections.Generic.List[object]
$i = 0
foreach ($m in $Ordered) {
    $i++
    if ($m.Skip -ne '') {
        Add-Block $Pk ("=====FILE {0:D3}/{1:D3} | PATH: {2} | BYTES: {3} | SHA256: {4} =====`r`n[CONTENT NOT INCLUDED: {5}]`r`n=====END FILE {0:D3} =====`r`n`r`n" -f $i, $Total, $m.Rel, $m.Bytes, $m.Sha, $m.Skip)
        $Map.Add([pscustomobject]@{ PackNo = $Pk.N + 1; FileNo = $i; Path = $m.Rel; Note = 'hash only' })
        continue
    }
    $text = [IO.File]::ReadAllText($m.Full)
    if (-not $text.EndsWith("`n")) { $text += "`r`n" }
    $whole = "=====BEGIN FILE {0:D3}/{1:D3} | PATH: {2} | BYTES: {3} | SHA256: {4} =====`r`n{5}=====END FILE {0:D3}/{1:D3} =====`r`n`r`n" -f $i, $Total, $m.Rel, $m.Bytes, $m.Sha, $text
    if ($Enc.GetByteCount($whole) -le $Limit) {
        Add-Block $Pk $whole
        $Map.Add([pscustomobject]@{ PackNo = $Pk.N + 1; FileNo = $i; Path = $m.Rel; Note = 'whole file' })
        continue
    }
    # Oversize file: split by lines into labelled parts.
    $lines = New-Object System.Collections.Generic.List[string]
    foreach ($ln in ($text -split "`r?`n")) {
        if ($ln.Length -le 20000) { $lines.Add($ln) }
        else { for ($p = 0; $p -lt $ln.Length; $p += 20000) { $lines.Add($ln.Substring($p, [Math]::Min(20000, $ln.Length - $p))) } }
    }
    $chunks = New-Object System.Collections.Generic.List[object]
    $cur = New-Object System.Text.StringBuilder
    $curBytes = 0; $startLine = 1; $lineNo = 0
    foreach ($ln in $lines) {
        $lineNo++
        $lb = $Enc.GetByteCount($ln) + 2
        if ($curBytes -gt 0 -and ($curBytes + $lb) -gt ($Limit - 700)) {
            $chunks.Add([pscustomobject]@{ Text = $cur.ToString(); From = $startLine; To = $lineNo - 1 })
            [void]$cur.Clear(); $curBytes = 0; $startLine = $lineNo
        }
        [void]$cur.Append($ln + "`r`n"); $curBytes += $lb
    }
    if ($curBytes -gt 0) { $chunks.Add([pscustomobject]@{ Text = $cur.ToString(); From = $startLine; To = $lineNo }) }
    $K = $chunks.Count; $k = 0
    foreach ($c in $chunks) {
        $k++
        $blk = "=====BEGIN FILE {0:D3}/{1:D3} PART {2}/{3} | PATH: {4} | WHOLE-FILE BYTES: {5} | WHOLE-FILE SHA256: {6} | LINES {7}-{8} =====`r`n{9}=====END FILE {0:D3}/{1:D3} PART {2}/{3} =====`r`n`r`n" -f $i, $Total, $k, $K, $m.Rel, $m.Bytes, $m.Sha, $c.From, $c.To, $c.Text
        Add-Block $Pk $blk
        $Map.Add([pscustomobject]@{ PackNo = $Pk.N + 1; FileNo = $i; Path = $m.Rel; Note = "part $k of $K (lines $($c.From)-$($c.To))" })
    }
}
Close-Seq $Pk

$Map | Export-Csv -LiteralPath (Join-Path $OutDir 'PACK_MANIFEST.csv') -NoTypeInformation -Encoding UTF8

Write-Host ''
Write-Host 'PACKS COMPLETE (READ-ONLY ON THE COPY)'
Write-Host "FILES_INDEXED=$Total"
Write-Host "INDEX_FILES=$($Idx.N)  CONTENT_PACKS=$($Pk.N)  PACK_SIZE_KB=$PackKB"
Write-Host "OUTPUT_FOLDER=$OutDir"
Write-Host 'Upload the A_INDEX files first, then the B_PACK files in order. PACK_MANIFEST.csv shows what is in each pack.'
Write-Host 'FILES_CHANGED_IN_COPY=NONE'
Write-Host 'STATUS=COMPLETE'
