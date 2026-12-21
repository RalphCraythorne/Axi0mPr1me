# 14_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC

**Item number:** 14  
**Short reference:** `OPS-GIT-EXEC`  
**Status:** ACTIVE OPERATING REQUIREMENT — SHARED CONTROLLER NOT YET IMPLEMENTED  
**Scope:** All managed executable and automation entry points.

## 1. One rule

Every managed executable must explicitly invoke the same shared Git synchronisation controller:

- before it performs managed work; and
- after it finishes, including handled failure and partial completion.

This applies to PowerShell, Python, Bash, shell, batch, CMD, JavaScript, compiled applications, EXE launchers, installers, build scripts, macros, scheduled tasks, services and CI/CD workflows.

When one executable starts another, the controlling execution chain must ensure that the child run is covered. Generated executable files must include the same integration. Passive libraries use the controller through the executable that runs them.

## 2. One shared controller

Every executable calls one shared controller. Do not copy different Git logic into every script.

The controller must:

1. Read the single authoritative number register in Item 1 and the repository mapping.
2. Verify repository identity, branch, credentials and working-tree state.
3. Fetch remote changes and compare both sides.
4. Scan mapped folders recursively.
5. Detect additions, edits, renames and deletions.
6. Preserve divergent local and remote changes and report CONFLICT.
7. Commit only authorised changes and use a normal non-force push.
8. Read back remote state and verify the result.
9. Record changed files, commits, repositories and pending work in a durable journal.
10. Recover safely after interruption and prevent concurrent controllers from racing.

A successful process exit code alone is not proof of successful synchronisation. Completion requires remote verification.

## 3. Required execution pattern

Every managed entry point follows this lifecycle:

1. Start an execution record with a unique run identifier.
2. Run pre-execution reconciliation.
3. Stop before changing files if repository identity, mapping or unresolved conflicts make safe execution impossible.
4. Perform the requested work and record its exit status.
5. Run post-execution reconciliation from a finalisation path, including after handled failures.
6. Verify the remote state.
7. Report the operation and synchronisation results separately.

The overall result is PASS only when the operation and required synchronisation both pass. Use PARTIAL, BLOCKED or CONFLICT when appropriate. Never conceal a failed sync behind a successful application result.

## 4. File and folder handling

All managed files and folders are recursively inventoried and numbered under Item 1. Do not silently omit files because of extension, size, age, origin or location.

Git cannot preserve every Windows filesystem property or act as a disk image. If an item requires another storage method, its exclusion from ordinary Git must be explicit and covered by a separate verified backup. Exclusion from Git does not mean deletion or abandonment.

Git does not track empty directories. If an empty directory must exist after checkout, retain a numbered explanatory placeholder file inside it. Detect and report symlinks, junctions, reserved Windows names, case collisions, long paths and metadata Git cannot represent.

## 5. Conflicts, failures and recovery

- Never silently overwrite a different version.
- Preserve both versions when they diverge.
- Do not force-push.
- Do not report PASS when a push, read-back, repository mapping or required file operation failed.
- Keep a durable record of files changed, commits created, repositories synchronised and outstanding work.
- Retry only after rechecking the current remote state.
- Recover interrupted runs without losing local or remote data.

For multiple repositories, record each result separately and report the overall run as PARTIAL if any required repository remains incomplete.

## 6. Executable creation

For reusable laptop PowerShell tools:

- Provide one complete paste-ready launcher.
- Save the full script under `Z:\tools\`, create the directory if necessary and verify the saved file before running it.
- Use Windows PowerShell 5.1 by default unless another runtime is required.
- Use a clear, numbered interactive menu by default.
- Include error handling, logs, exit-code checks and a final result report.
- Put the matching repository copy under Item 15, preserving the same relative tool path and bytes.

Other executable types use their appropriate runtimes but follow the same numbering, provenance, execution and synchronisation rules.

## 7. Current implementation status

This document defines the required procedure. The shared synchronisation controller, complete cross-repository mapping and independent reconciliation safety net have not yet been implemented and qualified.

Therefore:

- Do not claim every existing executable already synchronises automatically.
- Do not claim the entire drive is mirrored.
- Do not mark an executable compliant until its controller call and failure-path behaviour have been inspected and tested.
- Until the controller exists, report automatic synchronisation as BLOCKED/PENDING_IMPLEMENTATION rather than pretending a push occurred.

## 8. Mandatory instruction for AI assistants and coding agents

Before creating, changing, generating, building, packaging, installing or running a managed executable, read the current Item 1 and this complete Item 14 from the authoritative Git branch.

Repository: `RalphCraythorne/Axi0mPr1me`  
Numbering rule and register: `1_UNIVERSAL_NUMBERING_AND_NAMING_RULE__UNR.md`  
Execution procedure: `14_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC.md`

A chat summary or remembered filename is not a substitute for reading the current documents.

---

**Plain rule: every managed run reconciles before and after; no verified sync, no PASS.**
