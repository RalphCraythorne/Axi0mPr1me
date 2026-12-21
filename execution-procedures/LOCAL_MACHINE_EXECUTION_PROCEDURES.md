# Axi0mPr1me — Local-Machine Execution Procedures

**Document ID:** AXI0MPR1ME-OPS-LOCAL-EXECUTION  
**Document type:** Repository operating procedure and user delivery convention  
**Location:** `execution-procedures/LOCAL_MACHINE_EXECUTION_PROCEDURES.md`  
**Status:** ACTIVE WORKFLOW INSTRUCTION — NOT PART OF THE NORMATIVE PRIME PRODUCT SPECIFICATION  
**Applies to:** Future local-machine scripts and execution procedures prepared for this project and its owner  
**Default shell:** Windows PowerShell 5.1 unless PowerShell 7 or another runtime is technically necessary  
**Default script directory:** `Z:\tools`

---

## 1. Purpose

This document records the owner's standing instructions for preparing executable procedures and scripts intended to run on the owner's local Windows machine.

The central delivery requirement is:

> A requested PowerShell script must be copy-and-paste-run-ready, must save its own executable `.ps1` file under `Z:\tools`, and must then execute that saved file. The script must provide a numbered interactive menu by default.

These rules govern the preparation and delivery of future local-machine PowerShell scripts unless the owner explicitly changes them for a particular task.

This document is a workflow and delivery convention. It does not modify the Axi0mPr1me ten-field record, 39-engine architecture, ARC lifecycle, modes, evidence rules or other normative product requirements.

## 2. Mandatory delivery contract for PowerShell scripts

Every delivered PowerShell script MUST follow this contract.

### 2.1 Copy, paste, save and execute

The response MUST contain one complete PowerShell code block that the owner can paste into a PowerShell terminal.

That pasted block MUST:

1. Check that the intended drive and required destination are available.
2. Create `Z:\tools` when it does not already exist.
3. Construct the complete script source in the launcher, normally using a PowerShell single-quoted here-string.
4. Save the script as a clearly named `.ps1` file in `Z:\tools`.
5. Confirm that the saved script exists and is non-empty.
6. Execute the saved script from `Z:\tools`.
7. Propagate the script's exit code and show the saved script path.

The owner must not have to open an editor, manually create a file, copy a second code block, or guess where to save the script.

A response may show supplementary commands or explanations, but the primary delivery MUST be one complete paste-ready launcher.

### 2.2 Script naming

Use a short, descriptive, operation-specific filename, for example:

- `SYNC_REPOSITORIES.ps1`
- `AUDIT_FILES.ps1`
- `VALIDATE_PRIME.ps1`
- `BACKUP_PROJECTS.ps1`

Use uppercase words separated by underscores. Do not overwrite a different existing script without first checking its identity and preserving the old version. When a same-name script already exists, use a safe versioned or timestamped filename unless the owner explicitly requests replacement.

### 2.3 PowerShell compatibility

PowerShell 5.1 is the default target.

If a feature requires PowerShell 7 or later, the response MUST say so before execution, check the installed version, and stop with an actionable message when the required runtime is unavailable. Do not silently assume a newer PowerShell version.

### 2.4 Menu is the default interface

Every interactive `.ps1` MUST present a clear numbered menu before carrying out the main operation.

The menu MUST:

- identify the script and its purpose;
- list only actions the script actually supports;
- explain whether each option is read-only, dry-run or mutating;
- accept a numeric selection and reject invalid input safely;
- include an Exit option;
- return to the menu after a completed action where that is useful;
- show a clear completion, failure or blocked result.

Where appropriate, include options such as:

1. Audit / inspect.
2. Dry-run / preview.
3. Execute the selected operation.
4. View or open the generated report/log.
5. Exit.

The menu MUST be adapted to the real task. Do not add meaningless menu entries merely to fill a standard layout. A non-interactive mode may be added for automation, but the interactive menu remains the default unless the owner explicitly requests headless execution.

### 2.5 Parameters and safe defaults

Use parameters for meaningful inputs such as source paths, destination paths, branch names, filters and execution mode. Provide sensible defaults only when supported by the request or verified environment.

A script MUST NOT silently choose a potentially destructive target or expand its scope beyond the owner's request.

## 3. File placement and output handling

### 3.1 Script placement

The executable script itself MUST be saved under:

`Z:\tools\<SCRIPT_NAME>.ps1`

The directory MUST be created when absent. If the Z: drive is unavailable, the script MUST stop and explain the problem. It MUST NOT silently save to another drive.

### 3.2 Operational outputs

Reports, exports, backups, generated source files and other task outputs MUST be written to the destination specified by the owner or to a clearly justified task-specific location.

Do not put all generated output into `Z:\tools` merely because the script lives there. Keep executable tools separate from the data they process.

Before running, state the intended output paths. Create required output directories when safe and appropriate. Do not create unrelated folders.

### 3.3 Logs and evidence

Where an operation changes files, repositories or system state, retain a timestamped log or report in the operation's output directory.

The report SHOULD include:

- script name and version;
- start and finish times;
- machine/runtime details relevant to reproducibility;
- source and destination paths;
- selected menu option and parameters;
- actions attempted and completed;
- exact commands for significant external operations;
- exit codes and errors;
- per-item results and final summary;
- paths to backups and recovery material.

Do not print credentials, tokens, private keys or other secrets into logs.

## 4. Execution safety and change control

### 4.1 Inspect before changing

For work involving existing files, repositories or data, the script SHOULD offer an audit or preview before mutation.

It MUST verify that paths exist and refer to the expected objects. It MUST distinguish files from directories, repositories from ordinary folders, and the intended repository from an unrelated repository.

### 4.2 Destructive operations

The following MUST NOT happen silently:

- deleting, truncating or replacing user data;
- overwriting an existing file or repository;
- removing branches, tags, commits or Git history;
- `git reset --hard`, `git clean`, force-push or history rewriting;
- resolving a merge conflict by choosing one side automatically;
- changing repository remotes or branch protections;
- changing permissions, credentials, keys or security settings;
- bulk-moving or renaming source folders.

Destructive actions require a specific explanation, a preview, and explicit confirmation. Prefer backups and reversible operations. If a safe recovery path cannot be established, stop and report the blocker.

### 4.3 Git two-way synchronisation

When the owner requests two-way Git synchronisation, the intended outcome is reconciliation of local and remote committed histories—not a one-way overwrite.

The procedure MUST:

1. Identify the repository root, current branch, remote, upstream and current commit.
2. Detect unfinished merge, rebase, cherry-pick or revert operations.
3. Inventory tracked modifications, staged changes, untracked files, ignored files, submodules and Git LFS state as applicable.
4. Preserve recoverable local state before mutation.
5. Inspect changes for likely secrets, private keys, oversized files and unintended data.
6. Commit eligible local changes only within the scope the owner has authorised.
7. Fetch the intended remote and compare local/remote history.
8. Fast-forward when possible; otherwise use a normal merge that preserves both histories.
9. Stop on content conflicts, ambiguous branch mappings, missing upstreams, protected-branch restrictions or unsafe conditions. Never guess a conflict resolution.
10. Push using a normal non-force push.
11. Verify the resulting commit relationship and working-tree status.
12. Report repositories that are clean, synchronised, blocked, conflicted, unavailable or not repositories.

Ignored files MUST NOT be assumed to be synchronised. A clean Git working tree does not prove that ignored files, external data, Git LFS objects or untracked data outside the repository are backed up.

### 4.4 Secrets and large files

A filename or text-pattern scan is only a heuristic. It is not proof that a repository contains no secrets.

Scripts MUST NOT knowingly commit credentials, private keys, tokens, personal secrets or unrelated confidential material. If possible secret content is detected, stop the commit and require manual review.

Respect GitHub and Git LFS size limits. Do not silently omit large files or claim they were synchronised when they were not. Report every skipped or unresolved large item.

## 5. Error handling and truthful reporting

Every script MUST:

- use explicit error handling;
- check the exit status of external commands such as Git;
- stop when a prerequisite fails;
- distinguish `PASS`, `FAIL`, `BLOCKED`, `PARTIAL`, `NOT_TESTED`, `UNKNOWN` and `NOT_AVAILABLE` where relevant;
- preserve diagnostic output for failed operations;
- avoid reporting success solely because a command returned exit code zero;
- perform read-back or independent verification appropriate to the operation;
- return a meaningful non-zero exit code when the requested operation fails.

A script MUST NOT claim that a task is complete when it only created a plan, inspected metadata, ran a dry-run, skipped files or encountered unresolved errors.

If an operation is only partially completed, report the completed and incomplete parts separately.

## 6. Standard launcher pattern

The response to the owner should use this overall structure. The actual script source replaces the illustrative payload below.

```powershell
$ErrorActionPreference = 'Stop'

$ToolsRoot = 'Z:\tools'
$ScriptName = 'EXAMPLE_OPERATION.ps1'
$ScriptPath = Join-Path $ToolsRoot $ScriptName

if (-not (Test-Path -LiteralPath 'Z:\')) {
    throw 'The Z: drive is unavailable. No alternate save location will be used.'
}

if (-not (Test-Path -LiteralPath $ToolsRoot)) {
    New-Item -ItemType Directory -Path $ToolsRoot -Force |
        Out-Null
}

$ScriptContent = @'
# Complete PowerShell 5.1-compatible script body goes here.
# The script body includes its own numbered interactive menu.
'@

Set-Content -LiteralPath $ScriptPath -Value $ScriptContent -Encoding UTF8

if (-not (Test-Path -LiteralPath $ScriptPath -PathType Leaf)) {
    throw "Script was not saved: $ScriptPath"
}

if ((Get-Item -LiteralPath $ScriptPath).Length -eq 0) {
    throw "Saved script is empty: $ScriptPath"
}

Write-Host "Saved script: $ScriptPath"

& $ScriptPath
$ExitCode = $LASTEXITCODE

if ($null -eq $ExitCode) {
    $ExitCode = 0
}

if ($ExitCode -ne 0) {
    throw "Script exited with code $ExitCode"
}
```

This is a structural example, not a reusable operational script. The delivered launcher MUST contain the complete task-specific script body. If the script needs arguments, the launcher MUST pass them explicitly to the saved script.

## 7. Standard response layout when delivering a script

When responding to a request for a local PowerShell procedure, provide:

1. One complete copy/paste-run-ready launcher code block.
2. The exact saved script path under `Z:\tools`.
3. A brief statement of the menu choices and the default safe behaviour.
4. The intended locations for reports, backups or generated outputs.
5. Any material prerequisites, permissions or runtime requirements.

Do not make the owner assemble the script from fragments. Do not provide a script that must be manually copied into an editor and saved by the owner.

## 8. Change to this procedure

These are standing workflow instructions. If the owner gives a more specific instruction for a particular task, follow the more specific instruction where it does not conflict with safety or technical constraints.

Changes to this document MUST be deliberate and version-controlled. Do not silently weaken the save-to-`Z:\tools`, copy/paste-run-ready, interactive-menu or safe-execution requirements.

---

**End of procedure.**
