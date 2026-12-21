# File Git Execution Procedures

**Document ID:** AXI0MPR1ME-OPS-FILE-GIT-EXECUTION  
**Document type:** Standing executable creation, execution, automation and Git synchronisation procedure  
**Folder:** `file_git_execution_procedures/`  
**Canonical filename:** `FILE_GIT_EXECUTION_PROCEDURES.md`  
**Status:** ACTIVE OWNER WORKFLOW INSTRUCTION — NOT PART OF THE NORMATIVE PRIME PRODUCT SPECIFICATION  
**Default runtime:** Windows PowerShell 5.1 for PowerShell tools; use the approved runtime for each other executable type  
**Local tool root:** `Z:\tools\`  
**Repository tool root:** `tools/\` at the root of the local Axi0mPr1me Git checkout  
**Git publication target:** `main` — direct commit/push; no feature branch unless the owner explicitly changes this rule

---

## 1. Purpose and scope

This document defines the standing rules for creating, saving, running, publishing and synchronising every owner-managed executable or automation entry point used on the owner's machines and within the managed operating structure. It covers interpreted scripts, shell and command files, compiled programs, launchers, installers, macros, build and package hooks, scheduled jobs, services and CI/CD workflows. The execution-completion synchronisation rule applies to the actual entry point or orchestrator that controls each run, not merely to files stored under Z:\tools\.

The short rule is:

> Every owner-managed executable or automation entry point must explicitly invoke the approved shared two-way Git synchronisation controller when its work finishes, including handled failure paths. This applies to scripts, shell and batch files, compiled programs, launchers, installers, macros, build/package hooks, scheduled tasks, services and CI/CD workflows. The PowerShell-specific copy/paste launcher and mirrored-tool rules below remain the delivery standard for reusable laptop PowerShell tools.

The local and repository tool folders are intended to be two-way mirrors. Neither side may silently overwrite a different version on the other side.

This is an operational workflow instruction. It does not modify the Axi0mPr1me product specification, canonical record, engine count, firing order, modes, ARC lifecycle, evidence rules or release authority.

## 2. Canonical locations and path mirroring

There are two corresponding roots:

| Purpose | Canonical location |
|---|---|
| Local Windows tools | `Z:\tools\` |
| Axi0mPr1me repository tools | `<Axi0mPr1me repository root>\tools\` |
| This procedure document | `file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md` |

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


## 15. Mandatory two-way synchronisation after every executable run

This section is a standing requirement for every owner-managed executable entry point and automation runner used to perform work in the managed operating structure. It applies regardless of operating system, file extension, programming language, project folder, packaging format or whether the executable was created by the owner, generated by another tool or built from source.

### 15.1 Non-optional execution-completion rule

Every executable entry point MUST explicitly invoke the approved shared two-way synchronisation controller when its operation finishes.

The invocation MUST be part of the script's own source and control flow. It is not sufficient to rely on the owner remembering to sync, a separate manual instruction, a scheduled background job, a Git hook, or an undocumented side effect.

The requirement applies after:

- successful execution;
- handled execution failure;
- partial completion;
- cancellation or interruption when the script still has an opportunity to run its cleanup/finalisation path;
- a dry-run or read-only run (the controller may perform a no-change reconciliation and report that no repository changes were required).

The synchronisation call MUST occur after the script has finished creating, changing, deleting or generating its intended outputs, reports and logs. It is normally placed in a finally/finalisation path so that an ordinary exception does not bypass it.

The operation and synchronisation outcomes MUST be reported separately. A task failure MUST NOT be hidden by a successful sync. A sync failure MUST NOT be hidden by a successful task. The final status is PASS only when the task's acceptance checks pass and required synchronisation is verified; otherwise report FAIL, PARTIAL, BLOCKED or CONFLICT as appropriate.

### 15.2 Shared controller; explicit call in every executable

Use one centrally maintained synchronisation controller and one authoritative repository-mapping configuration. Do not embed a different hand-written Git implementation in every project script.

Every managed executable entry point or automation runner MUST contain an explicit call, hook or finalisation step that invokes that controller:

- PowerShell, Python, Bash/POSIX shell, Zsh, Fish, Windows batch/CMD and other interpreted or command-script runtimes MUST invoke the controller through their documented process/API interface and check its returned exit code/result.
- Compiled applications MUST implement the controller call in their source-level top-level completion/shutdown path and rebuild the executable. If the compiled executable cannot be modified, it MUST only be run through a managed launcher that waits for it to finish, records its exit result and invokes the controller in its own finalisation path.
- Build, package, installer, macro, scheduled-task, service and CI/CD orchestration definitions MUST include a finalisation step that invokes the controller after the managed work, including on handled failure. The finalisation must use the platform's reliable always/finally mechanism.
- All runtimes MUST pass enough context to identify the originating executable, operation, affected paths and intended repository scope. No runtime may implement a separate, inconsistent Git sync algorithm.
- Repository selection MUST come from the approved mapping configuration. An executable MUST NOT guess a repository from a partial folder name or silently create a new repository.
- Until a local path has an approved repository mapping, the controller MUST report BLOCKED for publication of that path. It may still record the local operation and its unsynchronised status.

The actual controller path and repository map are deployment configuration. They MUST be discovered or configured explicitly and verified before use; no script may assume that an unverified path or repository is correct.

A helper module that is only imported by another program is not a separate executable entry point. Every file or configuration that can be launched directly, starts a process, installs/runs code, or orchestrates a managed execution is an executable entry point or automation runner and MUST perform its own completion call. A parent process may therefore cause more than one idempotent sync invocation when it launches child executables; the controller MUST make repeated no-change invocations safe.

### 15.3 Required control-flow pattern

PowerShell executables MUST place the sync call in a finally-equivalent finalisation path. They MUST capture the operation's result, invoke the controller, capture its result, and return a non-success status if the operation or sync failed.

Python executables MUST use try/finally or an equivalent top-level execution wrapper to invoke the controller after the operation. They MUST capture and report the controller result without accidentally suppressing the original exception or replacing the original task failure with a misleading success.

Illustrative PowerShell structure:

~~~powershell
$operationStatus = 'PASS'
try {
    Invoke-MainOperation
}
catch {
    $operationStatus = 'FAIL'
    # Retain and report the original exception and diagnostics.
}
finally {
    # Explicitly invoke the approved shared sync controller here.
    # Check its exit code/result and report SYNC_PASS, SYNC_PARTIAL,
    # SYNC_BLOCKED or SYNC_CONFLICT. Do not silently ignore failure.
}
# Exit non-zero unless both the operation and required sync passed.
~~~

Illustrative Python structure:

~~~python
operation_error = None
sync_result = None
try:
    main()
except Exception as exc:
    operation_error = exc
    raise
finally:
    try:
        # Explicitly invoke the same approved controller using subprocess.
        # Check and record its return code and diagnostic output.
        sync_result = run_shared_sync_controller()
    except Exception as sync_error:
        record_sync_failure(sync_error)
        # Preserve any original operation exception; never report sync success.
~~~

These are control-flow examples, not drop-in implementations of the controller. Actual scripts MUST use the verified controller interface and preserve the original process exit status while also making a sync failure visible. In particular, an implementation MUST NOT use a bare finally block that can mask an earlier exception with an unrelated sync exception.

### 15.4 What the controller must do

For every repository affected by the operation, the shared controller MUST:

1. Identify the repository using the authoritative path-to-repository map.
2. Verify the repository root, origin, branch and working-tree identity.
3. Fetch the current remote branch before deciding what to publish or retrieve.
4. Inspect tracked changes, deletions, untracked files and remote commits within the approved repository scope.
5. Apply the repository's explicit include/exclude policy; do not silently omit a file merely because it is inconvenient or large.
6. Preserve all non-conflicting local and remote work. Reconcile remote-only changes into the local worktree and prepare local-only authorised changes for publication.
7. Resolve non-overlapping changes using normal Git operations where safe.
8. Stop on divergent/conflicting changes without overwriting either version. Report CONFLICT, preserve both sides and provide the paths and relevant commit/hash information.
9. Stage and commit only intended, authorised repository content. Never stage secrets, credentials, private keys or excluded transient/system data.
10. Push using a normal non-force push. Never use force-push, reset --hard or git clean as a routine synchronisation shortcut.
11. Fetch/read back the remote result and verify the relevant commit and file state.
12. Write a durable run report or journal recording the operation, repositories, paths, commit identifiers, excluded paths, errors and final sync result.

The controller MUST be idempotent: running it repeatedly with no new changes MUST not create pointless commits or alter file contents. It MUST include a re-entry guard so that invoking the controller does not recursively invoke itself. The controller's own source changes are synchronised by its controlled publication routine, not by recursively launching another copy of itself.

### 15.5 Inclusion, exclusions and files Git cannot represent

The goal is complete synchronisation of intended project content, recursively through all subfolders. Git's normal behaviour and explicit repository policy still apply:

- Git tracks files, not empty directories. A meaningful empty directory MUST contain an explicit placeholder such as .gitkeep or a documented equivalent.
- Every .gitignore rule and other exclusion MUST be deliberate, reviewed and scoped. Do not use broad patterns that accidentally hide real source, specifications, evidence or project data.
- Python bytecode (*.pyc, __pycache__), package/download caches, temporary working files and volatile operating-system indexes (including Windows Search database and crawl-log files) SHOULD normally be excluded from source repositories.
- Excluded data MUST be identified in the repository's exclusion policy or inventory. Exclusion from Git is not proof that the data has been backed up; important excluded data requires a separately specified backup/archive path.
- Do not blanket-exclude all logs, archives, ZIP files, JSON files or files named temp. Some may be deliberate evidence, source inputs or release artefacts and must be assessed by purpose and location.
- Large or binary project artefacts MUST receive an explicit storage decision (ordinary Git, Git LFS, a separately verified archive or an approved external store). Do not silently omit them or commit volatile caches.
- The controller MUST report excluded or untracked items that may represent user work. It MUST NOT silently claim that the complete drive has been synchronised when exclusions or unmapped paths remain.

### 15.6 Failures, interruptions and recovery

A script MUST attempt its final sync after an ordinary task error and after a handled cancellation. If the sync controller is unavailable, authentication fails, the network is unavailable, a repository is unmapped, GitHub rejects a push, a repository is divergent or a conflict exists, the script MUST report the exact condition and leave the work intact.

The script MUST NOT report full completion while required changes remain unsynchronised. Record a pending-sync marker or durable local journal entry so that the next controller run can discover and retry the outstanding work.

No software can guarantee execution of a finally block after power loss, process termination, operating-system failure, forced shutdown or physical disconnection. Therefore, the controller MUST also perform startup/recovery reconciliation when invoked again and MUST inspect any pending-sync journal before declaring the repository current.

A failure to sync MUST NOT cause the script to delete, reset, discard or overwrite the work it just produced. Preserve local outputs and diagnostics until synchronisation is verified or the owner resolves the blocker.

### 15.7 Generated scripts and quality gates

Any tool that generates, compiles, packages or templates an executable, launcher, installer, macro, workflow or automation definition MUST include the explicit shared-controller invocation and the required failure/finalisation handling in every generated executable entry point or orchestration runner.

Before a generated executable is accepted as complete, its creator MUST:

- inspect the generated source and confirm the sync call is present in the actual final file;
- verify that the controller path/interface and repository-map configuration are valid for the target machine;
- perform syntax/static validation appropriate to the language;
- run a controlled test proving that the controller is invoked on success and on a handled failure;
- verify that the task's status and sync status are both reported accurately.

A search showing that a call string exists is not, by itself, proof that the call executes on every relevant path. Runtime evidence is required for a PASS claim.

### 15.8 Completion definition

For an executable operation, report these as separate facts:

- OPERATION_STATUS: result of the requested work and its acceptance checks;
- SYNC_STATUS: result of the required two-way reconciliation and remote verification;
- PENDING_SYNC: whether any local or remote change remains unresolved or unpublished;
- REPOSITORIES: every repository affected, including any unmapped or blocked path;
- EXCLUSIONS: files or folders deliberately excluded and the policy reason.

The operation is fully complete only when the task itself passes, all required affected repositories have been reconciled, the relevant remote state has been read back and verified, and no unresolved pending sync remains. Otherwise the overall result MUST be PARTIAL, BLOCKED, FAIL or CONFLICT, never PASS.



## 16. Executable and automation artefact coverage

The word "executable" in this procedure is functional, not extension-only. It includes any file, binary, package, project manifest or configuration that can directly start code, trigger an action, install or update software, schedule execution, or orchestrate a chain of other executable steps.

The following classes are explicitly covered. The list is illustrative, not exhaustive:

| Class | Examples | Required synchronisation integration |
|---|---|---|
| PowerShell | .ps1, executable PowerShell entry points | Explicit shared-controller call in finalisation |
| Windows command scripts | .bat, .cmd | Explicit controller call after commands; preserve prior exit status |
| Unix/Linux/macOS shells | .sh, .bash, .zsh, .ksh, .fish, .command, extensionless shebang scripts | Explicit controller call in trap/finalisation path |
| Python and other interpreted languages | .py, .pyw, .pyz, Ruby, Perl, PHP CLI, Lua, R scripts, Node.js/Deno/Bun scripts | Explicit controller call in the top-level completion path |
| Windows Script Host and automation | .vbs, .vbe, .js, .jse, .wsf, .wsh, HTA and similar runnable host files | Explicit finalisation call or managed wrapper |
| Compiled/native applications | .exe, .com, native Linux/macOS binaries, Go/Rust/C/C++ applications | Controller call compiled into the application, or mandatory managed wrapper |
| Managed runtimes and archives | Java .jar/main classes, .NET executable .dll/.exe, WebAssembly modules when run as programs | Top-level runtime finalisation hook or managed wrapper |
| Installers and packages | .msi, .msix, setup/install/uninstall executables, self-extracting archives, application bundles | Installer/launcher completion action or managed wrapper; record install result |
| Build and package machinery | Makefile, CMake scripts, Gradle/Maven files, package.json lifecycle scripts, pyproject.toml build/entry-point configuration, setup scripts, task-runner files | Final task after build/package/install, including failure paths |
| Workflow and orchestration | GitHub Actions, GitLab CI, Azure Pipelines, Jenkinsfiles, other CI/CD workflow definitions | Final always-run step that invokes controller and records sync result |
| Scheduled/background execution | cron entries, Windows Task Scheduler definitions, systemd/service definitions, daemon launchers and job files | Sync at each job completion and controlled service shutdown; startup recovery for interrupted runs |
| Office and application macros | VBA projects, macro-enabled Office files, add-ins, application automation macros | Macro/job completion hook or managed host wrapper |
| Database and infrastructure execution | SQL migration/procedure runners, deployment scripts, infrastructure-as-code provisioners and configuration-management playbooks | Runner/orchestrator performs final sync and records the execution result |

### 16.1 Executable entry point versus passive dependency

The sync call belongs at the boundary that owns the execution lifecycle.

- A directly runnable script or executable MUST call the controller.
- A parent script that launches child processes MUST wait for the managed child processes to finish, collect their exit results, and call the controller in its own finalisation path.
- A child executable launched as its own process MUST also call the controller. Repeated no-change calls MUST be safe and idempotent.
- A passive library/module that is only imported or linked and does not own a separate process lifecycle does not need to launch a second synchronisation operation for every function call. The actual top-level executable that hosts it MUST perform the completion call.
- A module that runs actions during import/load, exposes a directly runnable CLI, or starts background work has executable behaviour and MUST be covered by the corresponding top-level lifecycle or a managed wrapper.
- A workflow, manifest or project file that triggers execution is covered even if its syntax is declarative rather than a conventional programming language.

### 16.2 Compiled executables and immutable third-party programs

A compiled .exe cannot be made compliant by appending PowerShell, Python or shell text to the binary. The requirement MUST be implemented correctly:

1. When source code is available, integrate the controller invocation into the program's normal top-level finalisation/shutdown path, rebuild the executable, and test success and failure paths.
2. When source code is not available or the binary cannot safely be changed, create a managed launcher that invokes the binary, waits for process completion, records its exit code and diagnostics, then invokes the shared controller in its own finalisation path.
3. The launcher MUST preserve the target program's exit status and separately report the sync status.
4. A managed third-party executable MUST not be launched directly around the wrapper. If direct execution cannot be prevented or reliably observed, mark that execution path as NOT_INTEGRATED or BLOCKED until a compliant wrapper/host is in place.

The same rule applies to installers, self-extracting archives and other opaque executable packages.

### 16.3 Chain-reaction and nested process handling

When one executable launches another, the following lifecycle applies:

1. The parent performs a pre-execution sync/reconciliation check before it starts work, so it does not knowingly execute against stale or conflicted repository state.
2. Each directly launched managed child performs its own final sync when its process ends.
3. The parent waits for children it owns, records their exit statuses and output locations, and performs its own final sync after all child work and parent-generated reports are complete.
4. The shared controller MUST be safe when called repeatedly and MUST avoid recursive self-invocation.
5. If a child is detached, daemonised or scheduled for later execution, that child/job's own managed entry point is responsible for its later completion sync.

The controller MUST not report full completion while any child process started by the operation is still running or while its outputs are still being written.

### 16.4 Long-running services, scheduled jobs and macros

For a scheduled job, synchronise after every completed run, including handled failure. For a long-running service or daemon, synchronise at the completion of each discrete managed job where practical and at controlled shutdown; do not launch a Git sync for every internal event or callback. On next startup, reconcile any pending-sync journal left by an unclean shutdown.

Macros and automation embedded in documents or applications MUST invoke the controller after the macro/job finishes, or be run through a managed host wrapper that can reliably detect completion.

### 16.5 Workflow and CI/CD finalisers

CI/CD and deployment workflow definitions MUST include a final sync step using the platform's documented always-run/finalisation mechanism, so that a prior task failure does not silently skip reporting or synchronisation. The step MUST check out or otherwise identify the correct repository and branch, use authorised credentials without exposing secrets, and preserve the workflow's original success/failure result separately from the sync result.

If the execution environment has no safe repository credentials, no network access, or no approved repository mapping, it MUST report BLOCKED/PENDING_SYNC rather than claim that the remote has been synchronised. A CI workflow MUST NOT use broad write permissions or force-push merely to make the final step succeed.

### 16.6 Pre-execution and post-execution reconciliation

A managed operation MUST perform a pre-execution reconciliation check before consequential work and a post-execution reconciliation after outputs and logs are complete.

- Pre-execution: fetch remote changes, reconcile safe non-conflicting changes, verify repository identity and branch, and stop before running if an unresolved conflict or unsafe state exists.
- Post-execution: reconcile local outputs and remote changes, publish authorised changes using normal Git operations, read back/verify the remote result, and record the final status.
- If the pre-execution controller cannot establish a safe starting state, the executable MUST NOT proceed with a consequential mutation unless the owner has explicitly authorised a documented offline mode.
- Offline mode MUST retain a pending-sync record and MUST NOT be reported as fully synchronised.

### 16.7 Coverage and compliance gate

Before an executable or automation artefact is accepted, classify it as one of:

- MANAGED_ENTRY_POINT — directly runs and must contain the controller call;
- MANAGED_ORCHESTRATOR — starts or coordinates other work and must contain a finaliser;
- MANAGED_COMPILED_PROGRAM — embeds the sync hook in source and build output;
- MANAGED_WRAPPER_REQUIRED — opaque/third-party executable controlled by a wrapper;
- PASSIVE_LIBRARY — no independent process lifecycle; covered by its host entry point;
- NOT_INTEGRATED — executable work exists without a verified sync call or wrapper;
- BLOCKED — integration cannot proceed because required controller, mapping, permissions or credentials are unavailable.

No owner-managed executable or automation artefact may be described as fully integrated merely because a sync-related string appears in its source or configuration. The actual finalisation path, return-code handling, conflict behaviour and runtime invocation MUST be inspected and tested. Until the shared controller has been implemented and tested in the target environment, this document defines the required design; it does not prove that existing programs already comply.



## 17. Mandatory AI/agent discovery and operating instruction

Every AI assistant, coding agent, automation agent or human operator performing managed work in the Axi0mPr1me repository MUST locate and read the current canonical procedure before creating, generating, editing, compiling, packaging, installing, launching or executing an owner-managed executable or automation artefact.

The canonical repository location is:

- Repository: RalphCraythorne/Axi0mPr1me
- Branch: main
- Folder: file_git_execution_procedures/
- Canonical document: FILE_GIT_EXECUTION_PROCEDURES.md
- Full repository path: file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md

The agent MUST:

1. Fetch and read the current document from the repository's main branch, rather than relying only on a previous chat summary, remembered instructions, cached copy or partial excerpt.
2. Apply the current procedure to all executable and automation artefacts within the requested task scope, including generated child scripts and chain-reaction processes.
3. Confirm that the shared controller and authoritative repository mapping are actually available and verified before claiming that automatic synchronisation is operational.
4. Include the required pre-execution reconciliation and post-execution synchronisation call/hook in every managed executable entry point or orchestrator it creates or changes.
5. Preserve the task's original result and the separate synchronisation result; never hide one with the other.
6. If the canonical document cannot be fetched/read, the controller is unavailable, a path is unmapped or a permission/credential is missing, stop the affected managed execution or explicitly request an authorised offline exception. Record BLOCKED/PENDING_SYNC; do not silently proceed and claim compliance.
7. Report which revision/document SHA was read, what files were changed, which executable entry points received sync integration, and whether the sync controller's invocation was actually tested.

The owner may give an instruction such as "Read the File Git Execution Procedures in Axi0mPr1me before doing this work." That instruction identifies this canonical path. It does not replace the requirement for the agent to retrieve and follow the current document from GitHub.

This section is an operating instruction for AI agents and human operators. It is not a claim that all existing repository code has already been updated or that the shared synchronisation controller has already been implemented.


---

**End of procedure.**
