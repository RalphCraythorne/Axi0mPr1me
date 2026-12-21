# Laptop PowerShell Creation Rules

**Document ID:** AXI0MPR1ME-OPS-LAPTOP-PS1  
**Document type:** Standing local-tool creation, execution and synchronisation procedure  
**Folder:** `execution-procedures/`  
**Canonical filename:** `LAPTOP_PS1_CREATION_RULES.md`  
**Status:** ACTIVE OWNER WORKFLOW INSTRUCTION — NOT PART OF THE NORMATIVE PRIME PRODUCT SPECIFICATION  
**Default runtime:** Windows PowerShell 5.1  
**Local tool root:** `Z:\tools\`  
**Repository tool root:** `tools/\` at the root of the local Axi0mPr1me Git checkout  
**Git publication target:** `main` — direct commit/push; no feature branch unless the owner explicitly changes this rule

---

## 1. Purpose and scope

This document defines the standing rules for creating, saving, running, publishing and synchronising PowerShell scripts intended to run on the owner's Windows laptop.

The short rule is:

> Every requested laptop PowerShell script must be delivered as one complete copy/paste/run-ready launcher. The launcher creates and saves the complete `.ps1` file under `Z:\tools\`, mirrors the same relative path and identical file bytes into the Axi0mPr1me repository's `tools/\` folder, verifies both copies, commits and pushes the tool to `main` when authorised and technically possible, then runs the saved script and reports the result.

The local and repository tool folders are intended to be two-way mirrors. Neither side may silently overwrite a different version on the other side.

This is an operational workflow instruction. It does not modify the Axi0mPr1me product specification, canonical record, engine count, firing order, modes, ARC lifecycle, evidence rules or release authority.

## 2. Canonical locations and path mirroring

There are two corresponding roots:

| Purpose | Canonical location |
|---|---|
| Local Windows tools | `Z:\tools\` |
| Axi0mPr1me repository tools | `<Axi0mPr1me repository root>\tools\` |
| This procedure document | `execution-procedures/LAPTOP_PS1_CREATION_RULES.md` |

For every managed tool, its relative path below each root MUST be identical.

Example:

| Local copy | Git repository copy |
|---|---|
| `Z:\tools\SYNC_GIT_REPOSITORIES.ps1` | `tools/SYNC_GIT_REPOSITORIES.ps1` |
| `Z:\tools\PRIME\VALIDATE_PRIME_RECORDS.ps1` | `tools/PRIME/VALIDATE_PRIME_RECORDS.ps1` |
| `Z:\tools\GIT\RECONCILE_REPOSITORIES.ps1` | `tools/GIT/RECONCILE_REPOSITORIES.ps1` |

The script MUST preserve subfolders and filenames. It MUST NOT flatten folder structures or create duplicate copies under guessed names.

### 2.1 Repository discovery

Do not guess the local Axi0mPr1me checkout path. The launcher or tool MUST:

1. Detect whether its current directory is inside the Axi0mPr1me Git worktree and use `git rev-parse --show-toplevel` only after verifying the repository origin.
2. Otherwise check an explicitly configured `AXIOMPRIME_REPO_ROOT` environment variable, if present, and verify it.
3. Otherwise present a menu to browse for or enter the actual local repository root.
4. Verify the repository origin is `RalphCraythorne/Axi0mPr1me` before writing to it.
5. Verify that the target branch is `main` before committing or pushing.

A same-named folder is not proof that it is the correct repository. If origin, branch or repository identity is uncertain, stop without writing.

### 2.2 Exact folder reuse

Before creating any target folder, inspect the selected target and its parents. Reuse the exact existing folder when it is the intended destination. Do not create alternate spellings, case variants, duplicate numbered folders or near-identical directory names.

For a selected project folder, show its full path and repository-relative path. If no unambiguous match exists, ask the user to select the correct location from a numbered menu. Never infer the destination from a partial folder name.

## 3. Mandatory response format: one paste-ready launcher

When the owner asks for a PowerShell script, the response MUST provide one complete PowerShell code block that can be pasted directly into a PowerShell terminal.

The launcher MUST do all preparation automatically. The owner MUST NOT need to open an editor, manually create a file, combine code fragments or guess a save location.

The launcher MUST:

1. Set safe error handling.
2. Check that `Z:\` is available. If it is unavailable, stop; do not silently use another drive.
3. Create `Z:\tools\` if it does not exist.
4. Identify and verify the local Axi0mPr1me repository when the script is a managed repository tool.
5. Create the repository `tools\` folder if it does not exist.
6. Check whether the exact target filename and folder already exist in either location.
7. Avoid overwriting a different existing file without an explicit replacement path, backup and confirmation.
8. Write the complete script source to the local tools root.
9. Write the same script bytes to the corresponding repository tools path.
10. Calculate SHA-256 for both copies and require an exact match.
11. Verify that both files exist, are non-empty and are byte-identical.
12. Commit and push the repository copy directly to `main` when the change is authorised and all Git checks pass.
13. Execute the saved local script, not an unsaved or separately copied version.
14. Report the saved paths, hashes, commit and push result, execution result, output paths and any blockers.

If the operation is intentionally a one-time disposable snippet rather than a reusable tool, the response MUST say so. The script still saves to `Z:\tools\`; it need not be published to the repository unless the owner has requested it or it has reusable value. The default classification is a managed tool and therefore both copies are required.

## 4. Tool naming and atomicity

Every tool name MUST describe one clear action and target.

Preferred pattern:

`VERB_OBJECT[_SCOPE].ps1`

Examples:

- `AUDIT_GIT_REPOSITORIES.ps1`
- `SYNC_AXIOMPRIME_TOOLS.ps1`
- `VALIDATE_PRIME_RECORDS.ps1`
- `BACKUP_PROJECT_FOLDER.ps1`

Naming rules:

1. Use uppercase words separated by underscores.
2. Start with a precise verb such as `AUDIT`, `SYNC`, `VALIDATE`, `BACKUP`, `EXPORT`, `COMPARE` or `RESTORE`.
3. Name the object being acted on.
4. Add a scope suffix only when it disambiguates the tool.
5. One tool should perform one coherent responsibility. Do not combine unrelated maintenance operations into a single script.
6. Before choosing a name, inspect the repository `tools/` folder and local `Z:\tools\` for an existing exact or equivalent tool.
7. Reuse or extend the existing tool where appropriate. Do not create near-duplicates.
8. Prefer a reusable generic tool when the same operation applies to multiple project folders. Add a specialised variant only when it requires genuinely different rules, permissions, interfaces or validation.

## 5. Mandatory interactive menu

The saved `.ps1` MUST provide a numbered interactive menu by default.

The menu MUST be task-specific and MUST:

- show the tool name and purpose;
- list only real supported actions;
- identify which actions are read-only, preview-only or mutating;
- validate numeric input;
- include an Exit option;
- show the selected target in full before a mutation;
- return to the menu after an operation when useful;
- give a clear `PASS`, `FAIL`, `PARTIAL` or `BLOCKED` result.

For tools that operate on project folders, the menu SHOULD provide:

1. List and inspect available project folders.
2. Select a project folder by number.
3. Enter or browse to a different folder.
4. Audit or preview the operation.
5. Execute the selected operation.
6. View the report or log.
7. Exit.

Do not silently pick the first folder. Show full paths and make the selected target visible before execution.

For tools that modify data, provide an audit or dry-run option where practical. A dry-run MUST NOT be reported as an executed operation.

## 6. PowerShell version and code quality

Windows PowerShell 5.1 is the default target.

If PowerShell 7 or later is genuinely necessary:

- explain why before the launcher is run;
- detect the installed version;
- stop with a precise requirement if unavailable;
- do not silently change the user's execution environment.

Scripts MUST use explicit error handling, check external-command exit codes, quote paths safely, support spaces and non-ASCII path names where practical, and avoid reliance on the current working directory unless explicitly set.

Use functions for meaningful operations, validate inputs, and include comments for non-obvious behaviour. Avoid external modules when built-in PowerShell/.NET functionality is sufficient. If a dependency is required, check for it and explain installation requirements.

## 7. Two-way synchronisation rules for the tool folders

The managed tool set under `Z:\tools\` and repository `tools/\` MUST remain mirrored by relative path and content.

Synchronisation is two-way. It is not a one-directional copy from Git to the laptop or from the laptop to Git.

### 7.1 Required per-file reconciliation

A synchroniser SHOULD retain the last-common SHA-256 for each managed relative path in a local sync-state manifest, for example:

`Z:\tools\.axiomprime-sync\manifest.json`

For each relative tool path, compare:

- last-common hash;
- current local hash;
- current repository hash.

Apply these rules:

| Local state | Repository state | Required action |
|---|---|---|
| Both match last-common hash | Both unchanged | No action |
| Local changed; repository still matches last-common | Local is the only changed side | Copy local to repository; verify; commit/push |
| Repository changed; local still matches last-common | Repository is the only changed side | Copy repository to local; verify |
| Both changed to identical bytes | Same resulting content | Update manifest; no conflict |
| Both changed to different bytes | Concurrent divergent edits | Preserve both; mark `CONFLICT`; stop for user resolution |
| No manifest entry; only one side exists | Single initial copy | Copy to missing side after verification |
| No manifest entry; both exist and are identical | Same initial content | Establish common baseline |
| No manifest entry; both exist but differ | Unknown history | Preserve both; stop for user choice |

File timestamps alone MUST NOT decide which side wins. A newer timestamp is not proof that a file is the intended version.

The manifest MUST be updated only after successful copy, hash verification and any required Git commit/push. Back up the previous manifest before replacing it.

### 7.2 Folder structure

Preserve matching relative directory structures. Create a missing corresponding directory only when a managed tool needs it. Do not create or mirror unrelated user folders.

A tool may create task-specific subfolders inside `Z:\tools\` and repository `tools/\`, but the relative paths MUST match exactly.

### 7.3 Conflict behaviour

When both sides changed differently, or the last-common hash is missing and contents differ:

- do not overwrite either copy;
- preserve both versions;
- report both full paths and hashes;
- identify the last-common hash if available;
- stop synchronisation for that file;
- ask the owner to select, merge or retain both versions under distinct unambiguous names.

Never use `git reset --hard`, `git clean`, force-push or an automatic "take local" / "take remote" policy to resolve a tool conflict.

## 8. Direct publication to GitHub main

The owner's requested publication target for managed tools is the repository's `main` branch. Do not create a feature branch by default.

Before committing a tool, the launcher or synchronisation tool MUST:

1. Verify repository origin and root.
2. Verify the current branch is `main`.
3. Fetch `origin/main`.
4. Confirm the worktree and index state are understood.
5. Check whether the target path already exists and whether it is the same tool.
6. Back up the existing local/repository tool before replacement.
7. Review staged changes and file sizes.
8. Run available secret scanning. A heuristic scan alone is not proof that no secrets exist.
9. Run syntax/static checks where appropriate.
10. Verify the staged tool file is exactly the same as the local copy.
11. Commit only the intended tool files and required manifest/index updates.
12. Push normally to `origin main`.
13. Fetch/read back the remote commit and verify the resulting blob hash.

Use a normal non-force push only. If the branch is protected, credentials are unavailable, GitHub rejects the push or history has diverged, stop and report the exact reason. Do not silently fall back to another branch.

Direct-to-main publication is the default requested workflow, but it does not override repository branch protection, access controls, required checks or GitHub policy.

## 9. Execution order

For a new or updated managed tool, the normal order is:

1. Determine the exact operation and target scope.
2. Inspect existing tools and target folders.
3. Select or confirm the atomic filename and relative path.
4. Generate the complete PowerShell 5.1 script.
5. Save it under `Z:\tools\<relative path>`.
6. Save identical bytes under repository `tools/<relative path>`.
7. Verify both copies and SHA-256 equality.
8. Review secrets, dependencies, size and unintended content.
9. Commit and push to `main` using normal Git operations.
10. Fetch/read back and verify the remote file identity.
11. Execute the saved local script.
12. Retain logs/reports in the task's output directory.
13. Report Git publication and execution outcomes separately.

If the requested script is itself responsible for synchronising tool folders, it MUST explain whether it is synchronising the version currently running or a newly generated version. It MUST NOT replace the running executable while it is in use if the platform or script behaviour makes that unsafe; use a staged replacement and restart where necessary.

## 10. Target-folder selection for project operations

When a tool operates on project directories, it MUST provide a menu to select among the requested or discovered target folders.

The script MUST:

- use only the directories in the requested scope or a clearly displayed discovery root;
- show each candidate's full path;
- distinguish repositories from ordinary folders;
- check that the selected path is the intended target;
- reuse the exact existing folder instead of creating a near-duplicate;
- ask before creating a missing target folder;
- never recurse into unrelated large repositories or archives merely because they are nearby;
- provide a preview of affected files before mutation.

Where a specific project folder is supplied in the prompt, that folder is the default target. The menu may allow the owner to change it.

## 11. Output, logs and evidence

Keep executable tools separate from the data they process.

- Tool source belongs in `Z:\tools\` and the corresponding repository `tools/` path.
- Reports, exports, backups and task outputs belong in the task's specified output directory.
- Temporary files belong in a clearly identified temporary directory and SHOULD be cleaned only when their ownership and safety are clear.

For material operations, retain a timestamped report containing:

- tool name and version;
- execution date/time and PowerShell version;
- selected menu item and target path;
- source and destination paths;
- actions attempted and completed;
- commands and exit codes for significant external operations;
- per-item outcomes and error diagnostics;
- local and repository file hashes where mirroring is involved;
- Git branch, commit SHA and push/read-back result;
- backup and report paths;
- final status for each requested operation.

Never log secrets, passwords, access tokens or private keys.

## 12. Error handling and truthful status

Use status labels accurately:

- `PASS` — the named operation was executed and its acceptance checks passed.
- `FAIL` — the operation was executed and failed.
- `PARTIAL` — some work completed but the full requested operation did not.
- `BLOCKED` — a prerequisite, permission, conflict or safety rule prevented execution.
- `NOT_TESTED` — no test was performed.
- `NOT_PROVED` — available evidence does not establish the claim.
- `UNKNOWN` — state could not be determined.
- `NOT_AVAILABLE` — a required resource or capability was unavailable.
- `CONFLICT` — local and repository changes disagree and require resolution.

A zero exit code alone is not proof of success. A successful local save is not proof of Git publication. A successful push is not proof that the local and remote copies are identical. Read-back, hashes and task-specific acceptance checks are required.

When an operation fails, retain the exact diagnostics and do not report it as complete.

## 13. Standard response to the owner

When providing a laptop PowerShell script, the response MUST contain:

1. One complete copy/paste/run-ready PowerShell launcher.
2. The exact path where the script will be saved under `Z:\tools\`.
3. The exact matching path under the repository `tools/\`.
4. The numbered menu options and default safe behaviour.
5. The target folders or a menu to select them.
6. Any required permissions, dependencies or PowerShell version.
7. The expected report/backup locations.
8. A concise account of whether saving, Git commit, push, read-back and execution were actually completed.

Do not give multiple fragments that the owner must assemble. Do not say a script was saved or pushed unless the operation actually happened and the result was verified.

## 14. Change control and precedence

These are standing owner workflow instructions for future laptop PowerShell script requests.

A task-specific explicit instruction may refine the procedure. It does not authorise unrelated destructive actions or bypass safety checks.

This document is not a ratified Axi0mPr1me product requirement and must remain separate from the normative Version 2 specification. Changes to this procedure must be version-controlled and reflected in the folder README and consolidated documentation.

---

**End of procedure.**
