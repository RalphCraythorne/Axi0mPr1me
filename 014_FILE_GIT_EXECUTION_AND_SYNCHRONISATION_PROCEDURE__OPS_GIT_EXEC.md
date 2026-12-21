# 14_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC

**Item number:** 14  
**Short reference:** `OPS-GIT-EXEC`  
**Version:** 2.0.0  
**Status:** OWNER-DIRECTED NON-NEGOTIABLE OPERATING PROCEDURE  
**Effective owner direction:** 2026-12-21  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Canonical repository path:** `0014_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC.md`  
**Scope:** All managed files, folders, scripts, executables, generated artefacts, migration operations and Git synchronisation workflows.

## 0. Authority and precedence — NON-NEGOTIABLE

1. The owner has ratified Item 5, `MSS-V2.0.0`, as the operative system authority for current Axi0mPr1me work. Item 3 is historical only and MUST NOT govern new development.
2. Item 3, Version 1.0.1, is retained for historical provenance only. It is not the governing architecture for new work under this owner direction.
3. Item 5 governs system architecture and requirements. Item 1 governs numbering, naming and permanent file identity. This Item 14 governs execution, file handling, provenance, migration and Git operations. The execution manifest records what actually happened; it does not create competing rules.
4. Where these documents conflict, stop and record the conflict. Apply this precedence: owner-approved direction for the specific issue; Item 5 for system requirements; Item 1 for numbering and naming; Item 14 for execution mechanics. Do not silently reconcile a material conflict by guessing.
5. Item 2, the duplicate document map, is retired. Item 1 now contains the sole register, navigation index and status record. No separate document map or competing register may be recreated.
6. All requirements labelled NON-NEGOTIABLE in this document are mandatory. No agent, script, operator or workflow may waive them without explicit owner authorisation recorded in the execution record.

## 1. One shared execution and synchronisation controller

Every managed executable MUST invoke the same shared Git synchronisation controller:

- before managed work begins; and
- after managed work finishes, including handled failure and partial completion.

This applies to PowerShell, Python, Bash, shell, batch, CMD, JavaScript, compiled applications, EXE launchers, installers, build scripts, macros, scheduled tasks, services and CI/CD workflows.

When one executable starts another, the controlling execution chain MUST ensure that the child run is covered. Generated executable files MUST include the same integration. Passive libraries use the controller through the executable that runs them.

Do not duplicate divergent Git synchronisation implementations across scripts. A controller not yet implemented or qualified MUST be reported as BLOCKED/PENDING_IMPLEMENTATION. A script MUST NOT claim automatic synchronisation merely because it contains a placeholder call.

## 2. Controller responsibilities

The shared controller MUST:

1. Read the authoritative Item 1 numbering register and repository mapping.
2. Verify repository identity, branch, configured remote, credentials availability and working-tree state without exposing secret values.
3. Fetch remote changes and compare local and remote states.
4. Recursively inspect all mapped paths within the declared scope.
5. Detect additions, edits, renames, deletions, case-only collisions, path collisions and untracked files.
6. Preserve divergent local and remote changes and report CONFLICT; never silently choose one.
7. Commit only explicitly authorised changes and use a normal non-force push.
8. Read back remote state and verify the resulting commit and file contents.
9. Record changed files, commits, repositories, branch names, commit IDs and pending work in a durable execution manifest.
10. Recover safely after interruption and prevent concurrent controllers from racing.
11. Report each repository independently and the overall result without concealing partial failure.

A successful process exit code alone is not proof of successful synchronisation. Completion requires read-back verification against the intended remote state.

## 3. Mandatory file identity and location record

Every managed file MUST have an unambiguous identity and location record. For each file created, copied, moved, renamed, modified, deleted or inspected as part of a managed operation, record where applicable:

- stable file-record ID and exact filename;
- extension, byte size and relevant timestamps;
- original absolute local path;
- final absolute local path;
- intended local destination, if not yet created;
- GitHub owner/repository and canonical repository URL;
- exact repository-relative path;
- branch/ref inspected or targeted;
- commit SHA and blob SHA when available;
- Git tracking/publication state;
- operation performed and execution timestamp;
- source and destination SHA-256 values when content comparison applies;
- verification method and result;
- errors, omissions, conflicts and recovery reference.

Local and Git locations are separate facts and MUST never be conflated.

Use explicit states, including:
- `NOT_IN_GIT`: deliberately local-only or not intended for Git;
- `NOT_TRACKED`: local file is not tracked by the inspected repository;
- `UNCOMMITTED`: tracked or staged local change is not committed;
- `COMMITTED_NOT_PUSHED`: commit exists locally but is not verified on the remote;
- `PUSHED_NOT_READBACK_VERIFIED`: push reported success but remote content has not been read back;
- `COMMITTED_AND_REMOTE_VERIFIED`: commit and remote file state were read back and matched;
- `NOT_AVAILABLE`, `UNKNOWN`, `CONFLICT` or `BLOCKED` where applicable.

An intended repository path MUST be labelled INTENDED, not presented as an actual committed location. Never invent a Git path, branch, commit or local path.

## 4. Execution manifest — NON-NEGOTIABLE

Every non-trivial managed run MUST create a durable execution manifest before mutation begins and update it throughout the run. The manifest is the authoritative record of that execution, not a second numbering or naming authority.

The manifest MUST include:

1. Manifest schema/version and unique execution ID.
2. Script/tool identity, version, exact executing path and SHA-256.
3. Operator/initiating authority, host identity, user context, runtime and runtime version.
4. Start/end timestamps with time zone and elapsed duration.
5. Declared scope, exact source roots, destinations and exclusions.
6. Repository identity, branch, starting commit and remote identity.
7. Pre-run inventory and pre-existing state.
8. Planned actions and approval decision before mutation.
9. Per-file original/final local paths and Git locations/status.
10. Per-operation result, timestamps, source/destination sizes and hashes where relevant.
11. Collision decisions, skipped items, errors and incomplete scans.
12. Verification results, final inventory and remaining differences.
13. Rollback/recovery instructions and references to preserved originals.
14. Final outcome and unresolved work.

The manifest MUST distinguish observed facts, intended actions, completed actions and unverified claims. A manifest is not proof that its recorded claims are true unless the underlying checks and evidence are retained.

Manifest identity and numbering MUST be allocated under Item 1. Do not reuse an existing number or create a second numbering register. If the proposed number is already occupied, stop and resolve the register before assigning it.

## 5. Reports and generated artefacts

Every generated report, log, manifest, backup, helper or other artefact MUST identify:

- the generating script/tool name, final sequence number if assigned, version and execution ID;
- creation timestamp and time zone;
- exact local output path;
- intended repository and repository-relative path, if applicable;
- actual branch, commit and remote verification state, if published;
- source inputs and scope;
- status and verification limits.

Reports MUST use unique, collision-safe names. Do not overwrite earlier run evidence. Keep machine-readable records where practical, alongside a concise human-readable summary. The manifest MUST index every output generated by the run.

## 6. Inventory, migration and file operations

All declared source roots MUST be recursively inventoried before migration. Do not silently omit files because of extension, size, age, origin or location.

The inventory MUST record:
- files and directories, exact paths, names, sizes and extensions;
- timestamps and attributes needed for the operation;
- access-denied and enumeration errors;
- reparse points, symlinks, junctions and skipped paths;
- nested Git repositories and worktrees;
- case collisions, reserved names, path-length risks and metadata Git cannot represent;
- duplicate candidates, with byte comparison before classifying identical content.

A scan is COMPLETE only if all declared roots were accessible and fully enumerated, except explicitly approved exclusions. Otherwise its status is PARTIAL or BLOCKED and the omitted scope is listed.

Before mutation, produce a preview/plan and require explicit approval. No destructive action may be inferred from a request to inspect or inventory.

For copy/move operations:
1. Never overwrite a different existing file.
2. If source and destination are byte-identical, record the duplicate and apply only the approved deduplication action.
3. If contents differ, preserve both using a deterministic collision-safe destination and record the mapping.
4. Copy first, verify destination size and SHA-256, and only then remove the source when removal is explicitly authorised.
5. Record each operation and its outcome immediately.
6. Preserve originals or a tested recovery path until final verification is complete.
7. Never delete a source directory merely because it is empty unless explicitly authorised.
8. Do not move, merge or alter a nested Git repository or worktree until its boundaries and consequences have been inspected and explicitly approved.

Git does not preserve every Windows filesystem property or act as a disk image. Any exclusion from ordinary Git MUST be explicit and covered by a separately verified backup. Exclusion from Git does not mean deletion or abandonment. Git does not track empty directories; use a documented placeholder only when required by the naming rules.

## 7. Numbering and naming

Item 1 is the sole authority for numbering and naming. Every managed file and folder MUST use its registered permanent number padded to exactly three digits, followed by one underscore. This applies at the repository root and at every nested level. Unpadded names and mixed widths are NON-CONFORMING. The leading-zero format is mandatory because GitHub sorts names lexically.

1. Permanent numeric identities MUST NOT change. Adding or changing zero-padding is a display-name change only and MUST preserve each item's identity.
2. The owner has authorised the current repository structural rename. Apply the exact three-digit names registered in Item 1. After this migration, preserve names unless a separate approved rename plan exists.
3. Allocate a new script's permanent sequence only after the other approved file operations and final inventory are complete, as required by the approved naming rule.
4. If the script must save itself into its destination, use a temporary staging name, verify the staged bytes, complete other approved operations, then allocate and apply its final sequence as the last managed file operation.
5. If the script cannot reliably identify its own source bytes or executing path, self-registration MUST be BLOCKED rather than guessed.
6. A sequence number is not proof of approval, correctness or successful execution.

## 8. Conflict handling, failures and recovery

- Never silently overwrite a different version.
- Preserve divergent versions and report CONFLICT.
- Never force-push.
- Never delete a source before destination verification.
- Never report PASS when a required operation, repository mapping, push or remote read-back failed.
- Keep a durable record of files changed, commits created, repositories synchronised and outstanding work.
- Retry only after rechecking current local and remote state.
- Recover interrupted runs from the manifest without losing local or remote data.
- For multiple repositories, record each result separately and report the overall run as PARTIAL if any required repository remains incomplete.

A rollback plan MUST identify the original path, destination path, preserved source, and reverse operation for each reversible change. If an action is not safely reversible, declare that before approval.

## 9. Required execution lifecycle

Every managed entry point MUST follow this lifecycle:

1. Read current authoritative Item 1, Item 5 and Item 14 from the selected repository branch.
2. Create the execution ID and initial manifest.
3. Verify host, runtime, source scope, destination scope, repository identity and starting state.
4. Inventory and record all declared roots and exclusions.
5. Produce a proposed change plan, collision report and recovery plan.
6. Obtain explicit approval before mutation.
7. Perform only approved operations, recording each result.
8. Verify every copy, move, rename or generated file.
9. Run post-execution reconciliation, including from a finalisation path after handled failure.
10. Read back and verify remote state when synchronisation is available and authorised.
11. Finalise reports and manifest, record remaining differences and calculate the overall result.

Operation result and synchronisation result MUST be reported separately. Overall PASS is permitted only when all required operations and required synchronisation pass. Use PARTIAL, BLOCKED, CONFLICT, FAILED, NOT_TESTED, NOT_PROVED or UNKNOWN as applicable.

## 10. Executable creation requirements

For reusable Windows PowerShell tools:

- Default to Windows PowerShell 5.1 compatibility unless another runtime is necessary and justified.
- Provide a complete, runnable script with explicit prerequisites and invocation instructions.
- Save the canonical local copy under the approved tools location and verify it before execution.
- Store the matching Git copy at the explicitly registered repository-relative path.
- Record both locations and their independent verification states.
- Include structured error handling, logs, exit-code capture and a final result report.
- Label functional code sections and explain each section's purpose and the operations it performs.
- Do not claim runtime success based only on parsing, static inspection or a zero exit code.

Other executable types use their appropriate runtimes but follow the same identity, provenance, execution and synchronisation requirements.

## 11. Current implementation status and fail-closed rule

This document defines mandatory behaviour; it does not prove that the shared controller, complete repository mapping or independent reconciliation safety net has been implemented.

Until those components are implemented and qualified:
- automatic synchronisation MUST be reported as BLOCKED/PENDING_IMPLEMENTATION;
- scripts may perform separately authorised local work only where their safety and recovery requirements are met;
- no script may claim that local and remote repositories are synchronised without remote read-back verification;
- no agent may claim compliance until the relevant code paths and failure handling have been inspected and tested.

## 12. AI assistant and coding-agent instructions

Before creating, changing, generating, building, packaging, installing, migrating or running a managed artefact, an AI assistant or coding agent MUST:

1. Read the current Item 1, Item 5 and complete Item 14 from the target branch.
2. Confirm repository, branch, exact file path and current commit before editing.
3. Check the Item 1 register and relevant dependent documents for conflicts.
4. Preserve the authority distinction and owner direction in §0.
5. Make related documentation changes together where a change affects shared rules.
6. Never claim a file was changed, tested, committed, pushed or verified unless that action actually occurred and evidence is available.
7. Report concise results, exact paths, branch, commit and remaining blockers.

A chat summary, remembered filename or stale local copy is not a substitute for reading the current authoritative documents.

## 13. Repository references

Repository: `RalphCraythorne/Axi0mPr1me`  
Repository URL: `https://github.com/RalphCraythorne/Axi0mPr1me`  
Numbering rule/register: `001_UNIVERSAL_NUMBERING_AND_NAMING_STANDARD__UNR.md`  
Document map: `2_DOCUMENT_MAP_AND_VERSION_STATUS__MAP.md`  
Operative master specification by owner direction: `005_MASTER_SYSTEM_SPECIFICATION_V2_0_0__MSS_V2_0_0.md`  
Execution procedure: `0014_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC.md`

---

**Non-negotiable summary:** every managed file and folder uses the registered three-digit leading-zero name; Item 1 is the sole register; identify every file; record exact local and Git locations separately; inventory before mutation; obtain approval; preserve conflicts; verify before deleting; keep a durable manifest; never claim an unverified operation or synchronisation passed.
