# 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1
<#
.SYNOPSIS
    Shared two-way Git synchronisation controller for Axi0mPr1me.

.DESCRIPTION
    PowerShell 5.1-compatible controller. Commits local repository changes,
    fetches the configured remote branch, integrates remote commits using a
    normal non-destructive merge, pushes without force, and verifies the
    remote branch head. A merge conflict is preserved on a separate local
    conflict branch; the target remote branch is not changed by this run.

    Review the repository contents and proposed staged file list before use.
    No automated denylist can identify every possible secret.

.PARAMETER RepositoryPath
    Local Git repository path. Defaults to the directory containing this script.

.PARAMETER RemoteName
    Git remote. Defaults to origin.

.PARAMETER AllowMainPush
    Explicitly permit pushing main/master. Refused by default.

.EXAMPLE
    .\025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 -RepositoryPath 'C:\Work\Axi0mPr1me'

.NOTES
    Item 025 | Version 1.0.0 | Windows PowerShell 5.1+
    Authorities: Items 000, 001 and 014.
    Side effects: stages/commits local changes, fetches, merges and pushes.
    Never force-pushes, resets hard, cleans or silently discards changes.
#>
[CmdletBinding(SupportsShouldProcess=$true,ConfirmImpact='High')]
param(
    [string]$RepositoryPath = $PSScriptRoot,
    [ValidateNotNullOrEmpty()][string]$RemoteName = 'origin',
        [string]$ExpectedRemotePattern = '(?i)github\.com[:/]RalphCraythorne/Axi0mPr1me(?:\.git)?$'
)
Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
$RunId = [Guid]::NewGuid().ToString('N')

function Invoke-Git {
    param([string[]]$GitArguments,[switch]$AllowFailure)
    $output = & git @GitArguments 2>&1
    $code = $LASTEXITCODE
    if ($code -ne 0 -and -not $AllowFailure) {
        throw ("git {0} failed ({1}): {2}" -f ($GitArguments -join ' '),$code,($output -join [Environment]::NewLine))
    }
    return [pscustomobject]@{ ExitCode=$code; Output=($output -join [Environment]::NewLine) }
}
function Get-GitValue {
    param([string[]]$GitArguments)
    return (Invoke-Git -GitArguments $GitArguments).Output.Trim()
}
function Write-RunLog {
    param([string]$Message,[string]$Level='INFO')
    $line='{0} [{1}] [{2}] {3}' -f (Get-Date).ToString('o'),$RunId,$Level,$Message
    Write-Host $line
    if ($script:LogPath) { Add-Content -LiteralPath $script:LogPath -Value $line -Encoding UTF8 }
}
function Test-SensitivePath {
    param([string]$Value)
    $p=$Value.Replace('\','/')
    $rules=@('(^|/)\.env($|\.)','(^|/)\.secrets?(/|$)','(^|/)(id_rsa|id_ed25519|.*\.pem|.*\.pfx|.*\.p12)$','(^|/)(credentials|token_cache)(/|$)','(^|/).*password.*','(^|/).*private.?key.*')
    foreach($rule in $rules){if($p -match $rule){return $true}}
    return $false
}
function Preserve-MergeConflict {
    param([string]$Branch,[string]$Details)
    $stamp=(Get-Date).ToString('yyyyMMdd-HHmmss')
    $safe=$Branch -replace '[^A-Za-z0-9._/-]','-'
    $backup='sync-conflict/{0}-{1}' -f $safe,$stamp
    $abort=Invoke-Git -GitArguments @('merge','--abort') -AllowFailure
    Write-RunLog -Level 'WARN' -Message ("Merge abort: "+$abort.Output)
    Invoke-Git -GitArguments @('branch',$backup) | Out-Null
    $push=Invoke-Git -GitArguments @('push',$RemoteName,("HEAD:refs/heads/{0}" -f $backup)) -AllowFailure
    if($push.ExitCode -eq 0){Write-RunLog -Message ("Preservation branch pushed: "+$backup)}
    else{Write-RunLog -Level 'ERROR' -Message ("Preservation branch remains local: "+$push.Output)}
    throw ("SYNC CONFLICT. Target remote branch unchanged. Local commits preserved on {0}. Details: {1}" -f $backup,$Details)
}
try {
    $resolved=(Resolve-Path -LiteralPath $RepositoryPath).Path
    Set-Location -LiteralPath $resolved
    $root=Get-GitValue -GitArguments @('rev-parse','--show-toplevel')
    if(-not $root){throw 'Selected path is not a Git working tree.'}
    Set-Location -LiteralPath $root
    $script:LogPath=Join-Path (Join-Path $root '.git') ('sync-'+$RunId+'.log')
    $branch=Get-GitValue -GitArguments @('branch','--show-current')
    if(-not $branch){throw 'Detached HEAD is not supported.'}
    if(@('main','master') -contains $branch.ToLowerInvariant() -and -not $AllowMainPush){throw 'Primary branch push refused. Use -AllowMainPush only with explicit owner approval.'}
    $remoteUrl=Get-GitValue -GitArguments @('remote','get-url',$RemoteName)
    if(-not $remoteUrl){throw ("Remote not configured: "+$RemoteName)}
    if($remoteUrl -notmatch $ExpectedRemotePattern){throw ("Remote URL does not identify the expected Axi0mPr1me repository: "+$remoteUrl)}
    Write-RunLog -Message ("Repository={0}; branch={1}; remote={2}; URL={3}" -f $root,$branch,$RemoteName,$remoteUrl)

    $status=Invoke-Git -GitArguments @('status','--porcelain','--untracked-files=all')
    if($status.Output.Trim()){
        $lines=@($status.Output -split "\r?\n" | Where-Object {$_.Trim()})
        $sensitive=@($lines | Where-Object {Test-SensitivePath -Value $_})
        if($sensitive.Count -gt 0){throw ("Potential secret/private files detected; nothing staged: "+($sensitive -join '; '))}
        Write-RunLog -Message 'Review proposed local changes before staging:'
        $lines | ForEach-Object {Write-Host ("  "+$_)}
        if(-not $PSCmdlet.ShouldProcess($root,'Stage and commit all non-ignored repository changes')){throw 'Staging declined; no synchronisation performed.'}
        Invoke-Git -GitArguments @('add','-A','--','.') | Out-Null
        $staged=Invoke-Git -GitArguments @('diff','--cached','--name-only')
        $files=@($staged.Output -split "\r?\n" | Where-Object {$_.Trim()})
        $bad=@($files | Where-Object {Test-SensitivePath -Value $_})
        if($bad.Count -gt 0){Invoke-Git -GitArguments @('reset') | Out-Null;throw ("Sensitive path staged; index reset: "+($bad -join '; '))}
        if($files.Count -gt 0){
            Write-RunLog -Message ("Staged file list ({0}):" -f $files.Count)
            $files | ForEach-Object {Write-Host ("  "+$_)}
            if(-not $PSCmdlet.ShouldProcess($root,'Commit listed changes')){Invoke-Git -GitArguments @('reset') | Out-Null;throw 'Commit declined; index reset.'}
            Invoke-Git -GitArguments @('commit','-m',("Sync local changes "+$RunId)) | Out-Null
        }
    } else {Write-RunLog -Message 'Local worktree clean.'}

    Invoke-Git -GitArguments @('fetch','--prune',$RemoteName) | Out-Null
    $up=Invoke-Git -GitArguments @('rev-parse','--abbrev-ref','--symbolic-full-name','@{u}') -AllowFailure
    if($up.ExitCode -eq 0 -and $up.Output.Trim()){
        $upstream=$up.Output.Trim()
        if(-not $upstream.StartsWith($RemoteName+'/')){throw ("Upstream does not match selected remote: "+$upstream)}
        $remoteBranch=$upstream.Substring($RemoteName.Length+1)
    } else {$remoteBranch=$branch}

    $remoteRef='refs/remotes/{0}/{1}' -f $RemoteName,$remoteBranch
    $remote=Invoke-Git -GitArguments @('rev-parse',$remoteRef) -AllowFailure
    if($remote.ExitCode -ne 0){
        $initial=Invoke-Git -GitArguments @('push','-u',$RemoteName,("HEAD:refs/heads/{0}" -f $remoteBranch)) -AllowFailure
        if($initial.ExitCode -ne 0){throw ("Initial branch push failed: "+$initial.Output)}
    } else {
        $remoteHead=$remote.Output.Trim()
        $localHead=Get-GitValue -GitArguments @('rev-parse','HEAD')
        if($remoteHead -ne $localHead){
            $baseResult=Invoke-Git -GitArguments @('merge-base','HEAD',$remoteHead) -AllowFailure
            if($baseResult.ExitCode -ne 0){Preserve-MergeConflict -Branch $branch -Details 'No common merge base.'}
            $base=$baseResult.Output.Trim()
            if($base -ne $remoteHead){
                $merge=Invoke-Git -GitArguments @('merge','--no-edit','--no-ff',$remoteHead) -AllowFailure
                if($merge.ExitCode -ne 0){Preserve-MergeConflict -Branch $branch -Details $merge.Output}
                Write-RunLog -Message 'Remote commits merged into local branch.'
            } else {Write-RunLog -Message 'Local branch is ahead of remote.'}
        } else {Write-RunLog -Message 'Local and remote already match.'}
    }

    $push=Invoke-Git -GitArguments @('push','-u',$RemoteName,("HEAD:refs/heads/{0}" -f $remoteBranch)) -AllowFailure
    if($push.ExitCode -ne 0){throw ("Push failed; local commits retained: "+$push.Output)}
    Invoke-Git -GitArguments @('fetch',$RemoteName) | Out-Null
    $localFinal=Get-GitValue -GitArguments @('rev-parse','HEAD')
    $remoteFinal=Get-GitValue -GitArguments @('rev-parse',$remoteRef)
    if($localFinal -ne $remoteFinal){throw ("Remote read-back mismatch. Local={0}; remote={1}" -f $localFinal,$remoteFinal)}
    $remaining=Get-GitValue -GitArguments @('status','--porcelain')
    if($remaining){throw ("Worktree not clean after sync: "+$remaining)}
    Write-RunLog -Message ("TWO-WAY SYNC COMPLETE; verified branch head "+$localFinal)
    exit 0
}
catch {
    Write-RunLog -Level 'ERROR' -Message $_.Exception.Message
    Write-RunLog -Level 'ERROR' -Message 'Sync did not complete. Inspect Git status and preserve this log before retrying.'
    exit 1
}
# END OF FILE — 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 — Version 1.0.0
,
    [switch]$AllowMainPush
)
Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
$RunId = [Guid]::NewGuid().ToString('N')

function Invoke-Git {
    param([string[]]$GitArguments,[switch]$AllowFailure)
    $output = & git @GitArguments 2>&1
    $code = $LASTEXITCODE
    if ($code -ne 0 -and -not $AllowFailure) {
        throw ("git {0} failed ({1}): {2}" -f ($GitArguments -join ' '),$code,($output -join [Environment]::NewLine))
    }
    return [pscustomobject]@{ ExitCode=$code; Output=($output -join [Environment]::NewLine) }
}
function Get-GitValue {
    param([string[]]$GitArguments)
    return (Invoke-Git -GitArguments $GitArguments).Output.Trim()
}
function Write-RunLog {
    param([string]$Message,[string]$Level='INFO')
    $line='{0} [{1}] [{2}] {3}' -f (Get-Date).ToString('o'),$RunId,$Level,$Message
    Write-Host $line
    if ($script:LogPath) { Add-Content -LiteralPath $script:LogPath -Value $line -Encoding UTF8 }
}
function Test-SensitivePath {
    param([string]$Value)
    $p=$Value.Replace('\','/')
    $rules=@('(^|/)\.env($|\.)','(^|/)\.secrets?(/|$)','(^|/)(id_rsa|id_ed25519|.*\.pem|.*\.pfx|.*\.p12)$','(^|/)(credentials|token_cache)(/|$)','(^|/).*password.*','(^|/).*private.?key.*')
    foreach($rule in $rules){if($p -match $rule){return $true}}
    return $false
}
function Preserve-MergeConflict {
    param([string]$Branch,[string]$Details)
    $stamp=(Get-Date).ToString('yyyyMMdd-HHmmss')
    $safe=$Branch -replace '[^A-Za-z0-9._/-]','-'
    $backup='sync-conflict/{0}-{1}' -f $safe,$stamp
    $abort=Invoke-Git -GitArguments @('merge','--abort') -AllowFailure
    Write-RunLog -Level 'WARN' -Message ("Merge abort: "+$abort.Output)
    Invoke-Git -GitArguments @('branch',$backup) | Out-Null
    $push=Invoke-Git -GitArguments @('push',$RemoteName,("HEAD:refs/heads/{0}" -f $backup)) -AllowFailure
    if($push.ExitCode -eq 0){Write-RunLog -Message ("Preservation branch pushed: "+$backup)}
    else{Write-RunLog -Level 'ERROR' -Message ("Preservation branch remains local: "+$push.Output)}
    throw ("SYNC CONFLICT. Target remote branch unchanged. Local commits preserved on {0}. Details: {1}" -f $backup,$Details)
}
try {
    $resolved=(Resolve-Path -LiteralPath $RepositoryPath).Path
    Set-Location -LiteralPath $resolved
    $root=Get-GitValue -GitArguments @('rev-parse','--show-toplevel')
    if(-not $root){throw 'Selected path is not a Git working tree.'}
    Set-Location -LiteralPath $root
    $script:LogPath=Join-Path (Join-Path $root '.git') ('sync-'+$RunId+'.log')
    $branch=Get-GitValue -GitArguments @('branch','--show-current')
    if(-not $branch){throw 'Detached HEAD is not supported.'}
    if(@('main','master') -contains $branch.ToLowerInvariant() -and -not $AllowMainPush){throw 'Primary branch push refused. Use -AllowMainPush only with explicit owner approval.'}
    $remoteUrl=Get-GitValue -GitArguments @('remote','get-url',$RemoteName)
    if(-not $remoteUrl){throw ("Remote not configured: "+$RemoteName)}
    Write-RunLog -Message ("Repository={0}; branch={1}; remote={2}; URL={3}" -f $root,$branch,$RemoteName,$remoteUrl)

    $status=Invoke-Git -GitArguments @('status','--porcelain','--untracked-files=all')
    if($status.Output.Trim()){
        $lines=@($status.Output -split "\r?\n" | Where-Object {$_.Trim()})
        $sensitive=@($lines | Where-Object {Test-SensitivePath -Value $_})
        if($sensitive.Count -gt 0){throw ("Potential secret/private files detected; nothing staged: "+($sensitive -join '; '))}
        Write-RunLog -Message 'Review proposed local changes before staging:'
        $lines | ForEach-Object {Write-Host ("  "+$_)}
        if(-not $PSCmdlet.ShouldProcess($root,'Stage and commit all non-ignored repository changes')){throw 'Staging declined; no synchronisation performed.'}
        Invoke-Git -GitArguments @('add','-A','--','.') | Out-Null
        $staged=Invoke-Git -GitArguments @('diff','--cached','--name-only')
        $files=@($staged.Output -split "\r?\n" | Where-Object {$_.Trim()})
        $bad=@($files | Where-Object {Test-SensitivePath -Value $_})
        if($bad.Count -gt 0){Invoke-Git -GitArguments @('reset') | Out-Null;throw ("Sensitive path staged; index reset: "+($bad -join '; '))}
        if($files.Count -gt 0){
            Write-RunLog -Message ("Staged file list ({0}):" -f $files.Count)
            $files | ForEach-Object {Write-Host ("  "+$_)}
            if(-not $PSCmdlet.ShouldProcess($root,'Commit listed changes')){Invoke-Git -GitArguments @('reset') | Out-Null;throw 'Commit declined; index reset.'}
            Invoke-Git -GitArguments @('commit','-m',("Sync local changes "+$RunId)) | Out-Null
        }
    } else {Write-RunLog -Message 'Local worktree clean.'}

    Invoke-Git -GitArguments @('fetch','--prune',$RemoteName) | Out-Null
    $up=Invoke-Git -GitArguments @('rev-parse','--abbrev-ref','--symbolic-full-name','@{u}') -AllowFailure
    if($up.ExitCode -eq 0 -and $up.Output.Trim()){
        $upstream=$up.Output.Trim()
        if(-not $upstream.StartsWith($RemoteName+'/')){throw ("Upstream does not match selected remote: "+$upstream)}
        $remoteBranch=$upstream.Substring($RemoteName.Length+1)
    } else {$remoteBranch=$branch}

    $remoteRef='refs/remotes/{0}/{1}' -f $RemoteName,$remoteBranch
    $remote=Invoke-Git -GitArguments @('rev-parse',$remoteRef) -AllowFailure
    if($remote.ExitCode -ne 0){
        $initial=Invoke-Git -GitArguments @('push','-u',$RemoteName,("HEAD:refs/heads/{0}" -f $remoteBranch)) -AllowFailure
        if($initial.ExitCode -ne 0){throw ("Initial branch push failed: "+$initial.Output)}
    } else {
        $remoteHead=$remote.Output.Trim()
        $localHead=Get-GitValue -GitArguments @('rev-parse','HEAD')
        if($remoteHead -ne $localHead){
            $baseResult=Invoke-Git -GitArguments @('merge-base','HEAD',$remoteHead) -AllowFailure
            if($baseResult.ExitCode -ne 0){Preserve-MergeConflict -Branch $branch -Details 'No common merge base.'}
            $base=$baseResult.Output.Trim()
            if($base -ne $remoteHead){
                $merge=Invoke-Git -GitArguments @('merge','--no-edit','--no-ff',$remoteHead) -AllowFailure
                if($merge.ExitCode -ne 0){Preserve-MergeConflict -Branch $branch -Details $merge.Output}
                Write-RunLog -Message 'Remote commits merged into local branch.'
            } else {Write-RunLog -Message 'Local branch is ahead of remote.'}
        } else {Write-RunLog -Message 'Local and remote already match.'}
    }

    $push=Invoke-Git -GitArguments @('push','-u',$RemoteName,("HEAD:refs/heads/{0}" -f $remoteBranch)) -AllowFailure
    if($push.ExitCode -ne 0){throw ("Push failed; local commits retained: "+$push.Output)}
    Invoke-Git -GitArguments @('fetch',$RemoteName) | Out-Null
    $localFinal=Get-GitValue -GitArguments @('rev-parse','HEAD')
    $remoteFinal=Get-GitValue -GitArguments @('rev-parse',$remoteRef)
    if($localFinal -ne $remoteFinal){throw ("Remote read-back mismatch. Local={0}; remote={1}" -f $localFinal,$remoteFinal)}
    $remaining=Get-GitValue -GitArguments @('status','--porcelain')
    if($remaining){throw ("Worktree not clean after sync: "+$remaining)}
    Write-RunLog -Message ("TWO-WAY SYNC COMPLETE; verified branch head "+$localFinal)
    exit 0
}
catch {
    Write-RunLog -Level 'ERROR' -Message $_.Exception.Message
    Write-RunLog -Level 'ERROR' -Message 'Sync did not complete. Inspect Git status and preserve this log before retrying.'
    exit 1
}
# END OF FILE — 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 — Version 1.0.0
