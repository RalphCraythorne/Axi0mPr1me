# 014_EXECUTION_AND_GIT_PROCEDURE

**Item number:** 014  
**Short reference:** `OPS-GIT-EXEC`  
**Version:** 2.0.0  
**Status:** OWNER-DIRECTED NON-NEGOTIABLE OPERATING PROCEDURE  
**Effective owner direction:** 2026-12-21  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Canonical repository path:** `014_EXECUTION_AND_GIT_PROCEDURE.md`  
**Scope:** All managed files, folders, scripts, executables, generated artefacts, migration operations and Git synchronisation workflows.

## 0. Authority and precedence — NON-NEGOTIABLE

1. The owner has ratified Item 005, `MSSV2`, as the operative system authority for current Axi0mPr1me work. Item 003 is historical only and MUST NOT govern new development.
2. Item 003, Version 1.0.1, is retained for historical provenance only. It is not the governing architecture for new work under this owner direction.
3. Item 005 governs system architecture and requirements. Item 001 governs numbering, naming and permanent file identity. This Item 014 governs execution, file handling, provenance, migration and Git operations. The execution manifest records what actually happened; it does not create competing rules.
5. Where these documents conflict, stop and record the conflict. Apply this precedence: owner-approved direction for the specific issue; Item 005 for system requirements; Item 001 for numbering and naming; Item 014 for execution mechanics. Do not silently reconcile a material conflict by guessing.
6. Item 002, the duplicate document map, is retired. Item 001 now contains the sole register, navigation index and status record. No separate document map or competing register may be recreated.
7. All requirements labelled NON-NEGOTIABLE in this document are mandatory. No agent, script, operator or workflow may waive them without explicit owner authorisation recorded in the execution record.

## 1. One shared execution and synchronisation controller

Every managed executable MUST invoke the same shared Git synchronisation controller:

- before managed work begins; and
- after managed work finishes, including handled failure and partial completion.

This applies to PowerShell, Python, Bash, shell, batch, CMD, JavaScript, compiled applications, EXE launchers, installers, build scripts, macros, scheduled tasks, services and CI/CD workflows.

When one executable starts another, the controlling execution chain MUST ensure that the child run is covered. Generated executable files MUST include the same integration. Passive libraries use the controller through the executable that runs them.

Do not duplicate divergent Git synchronisation implementations across scripts. A controller not yet implemented or qualified MUST be reported as BLOCKED/PENDING_IMPLEMENTATION. A script MUST NOT claim automatic synchronisation merely because it contains a placeholder call.

## 2. Controller responsibilities

The shared controller MUST:

1. Read the explanatory Item 000 Y-file where history/rationale matters, then read the authoritative Item 001 numbering register and repository mapping.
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

Manifest identity and numbering MUST be allocated under Item 001. Do not reuse an existing number or create a second numbering register. If the proposed number is already occupied, stop and resolve the register before assigning it.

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

## 7. Numbering and naming — NON-NEGOTIABLE

Item 001 is the sole authority for numbering, naming, permanent identities and the complete register. Item 000 is explanatory history only and MUST NOT allocate numbers or create a competing register. Container folders are organisational paths and MUST NOT receive item numbers.

Every managed numbered FILE MUST use its registered permanent identity as exactly three leading digits, followed by exactly one underscore, followed immediately by a meaningful, purpose-specific description. The description is mandatory; a short reference or version token MUST NOT replace it.

For a document tied to a master-specification version, the exact filename structure is:

`NNN_MEANINGFUL_DOCUMENT_PURPOSE_MSSVn.extension`

Examples:
- `003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md`
- `004_FINDINGS_PROMPTING_MSSV2.md`
- `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md`

For other managed files, use:

`NNN_MEANINGFUL_DOCUMENT_PURPOSE.extension`

The version token MUST be written as one unbroken token: `MSSV1`, `MSSV2`, and so on. Never write `MSS_V1`, `MSS_V2`, or place the version token before the purpose. Where used, the version token MUST be the final filename component immediately before the extension. Do not put patch-level values such as `V1_0_1` into the filename.

This rule applies to every managed file type, including scripts, generated files, historical documents, evidence, reports and files inside unnumbered containers. A historical file is not exempt. File headings, canonical-path metadata, links, manifests, generated outputs and references MUST agree with the registered exact path.

Unpadded names, missing purpose descriptions, version tokens in the wrong position, `MSS_Vn` tokens, duplicate identities and mixed widths are NON-CONFORMING. The leading-zero format is mandatory because GitHub sorts names lexically.

Before any creation, rename, generation, migration or publication:
1. Read the current Item 001 naming rules and register from the target branch.
2. Determine whether the file is version-specific; if so, identify its MSSV token.
3. Write the meaningful purpose immediately after the numeric identity.
4. Append the MSSV token after the purpose only when applicable.
5. Check the exact final filename against Item 001 and the register.
6. Update all affected references and the register in the same controlled change.
7. Verify the final Git tree for uniqueness, naming conformance and stale paths.

If Item 001 does not explicitly cover a naming case, stop and obtain an owner decision; do not invent a competing pattern.

1. Permanent numeric identities MUST NOT change. Adding or changing zero-padding is a display-name change only and MUST preserve each item's identity.
2. The owner has authorised the current repository structural rename. Apply the exact three-digit names registered in Item 001. After this migration, preserve names unless a separate approved rename plan exists.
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

1. Read current authoritative Item 001, Item 005 and Item 014 from the selected repository branch.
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

1. Read the current Item 001, Item 005 and complete Item 014 from the target branch.
2. Confirm repository, branch, exact file path and current commit before editing.
3. Check the Item 001 register and relevant dependent documents for conflicts.
4. Preserve the authority distinction and owner direction in §0.
5. Make related documentation changes together where a change affects shared rules.
6. Never claim a file was changed, tested, committed, pushed or verified unless that action actually occurred and evidence is available.
7. Report concise results, exact paths, branch, commit and remaining blockers.

A chat summary, remembered filename or stale local copy is not a substitute for reading the current authoritative documents.

## 13. Repository references

Repository: `RalphCraythorne/Axi0mPr1me`  
Repository URL: `https://github.com/RalphCraythorne/Axi0mPr1me`  
Numbering rule/register: `001_NUMBERING_AND_NAMING_STANDARD.md`  
Document map: `000_PROJECT_HISTORY.md` (history) and `001_NUMBERING_AND_NAMING_STANDARD.md` (sole register)  
Operative master specification by owner direction: `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md`  
Execution procedure: `014_EXECUTION_AND_GIT_PROCEDURE.md`


## 14. Complete script authoring and local execution standard — NON-NEGOTIABLE

This section governs the complete lifecycle of every managed script, not merely its Git publication. It applies to PowerShell, Python, Bash/sh, batch/CMD and other executable formats. Language-specific rules MUST be adapted to the runtime without weakening the common controls.

### 14.1 Before writing a script

The authoring agent/operator MUST:

1. Read current Items 000 (history where relevant), 001 (identity/naming), 005 (system requirements where applicable) and this complete Item 014 from the target branch.
2. Establish the actual operating system, shell/runtime and version. Do not assume PowerShell 7 when Windows PowerShell 5.1 compatibility is required.
3. Identify the script's purpose, inputs, outputs, side effects, privilege needs, execution roots, exclusions and dependencies.
4. Identify whether the script is a one-off, reusable tool, generator, migration utility, validator, synchronisation component or child process.
5. Define the failure states, recovery path, logging, verification method and exit-code contract before implementing mutation.
6. Check the Item 001 register before allocating the script's permanent identity. Do not invent or reuse a number.
7. Produce a complete runnable script and invocation example. Do not provide disconnected fragments where a complete executable is requested.

### 14.2 Script filename and path

Every managed script MUST:

- Follow the complete Item 001 filename structure: three-digit identity, underscore, full meaningful purpose, optional final `MSSVn` token only for a master-specification-version-specific file, then the correct language extension.
- Retain the correct language extension, such as `.ps1`, `.py`, `.sh` or `.cmd`.
- Use a name that describes its actual job, not a vague label such as `script`, `final`, `new` or `latest`.
- Be saved only to an approved, recorded local path and, when Git-managed, an explicitly recorded repository-relative path.
- Have one canonical maintained source. Copies in other locations MUST be identified as mirrors, deployment copies or generated instances; they must not become competing authorities.
- Never overwrite an existing different script merely because the filename matches. Preserve both and report CONFLICT.

Do not add an unapproved second sequence, category prefix or ad hoc version counter. If multiple versions must coexist, allocate distinct permanent identities or use a documented version field within the filename as permitted by Item 001.

### 14.3 Required script header

Every managed script MUST begin with a structured header, expressed in comments using the syntax of its language. At minimum it MUST state:

- Canonical script name and permanent item number.
- Purpose and scope.
- Version/revision.
- Status (for example, DRAFT, ACTIVE, DEPRECATED).
- Authoring/ownership attribution when known; otherwise UNKNOWN.
- Creation date and last substantive update date, where known.
- Supported operating system, shell/runtime and minimum version.
- Compatibility target (PowerShell 5.1 by default on Windows unless a justified exception is approved).
- Exact invocation examples and required parameters.
- Inputs, outputs and side effects.
- Required permissions and dependencies.
- Local canonical path and Git repository-relative path, with UNKNOWN/NOT_REGISTERED where not yet established.
- Applicable authority documents and their versions/commit references when available.
- Logging and manifest locations/policy.
- Synchronisation-controller integration point.
- Safety statement describing destructive or externally visible operations and approval requirements.

A header MUST describe the actual script. Do not claim compatibility, tests, approvals or capabilities that have not been verified.

### 14.4 Required body structure and explanatory comments

A managed script MUST be organised into clearly labelled functional sections appropriate to its language. A typical structure is:

1. Header and purpose.
2. Strict mode/runtime configuration and encoding.
3. Parameters and validated configuration.
4. Prerequisite and environment checks.
5. Authority, repository and path discovery.
6. Execution ID, logging and initial manifest.
7. Pre-run inventory and dry-run/preview.
8. Approval gate for mutation.
9. Core operations, divided into named functions.
10. Per-operation verification and evidence capture.
11. Error handling and recovery.
12. Final reconciliation and synchronisation.
13. Manifest/report finalisation.
14. Exit-code/result summary.

Each non-trivial function MUST have a comment-based explanation stating its purpose, inputs, outputs, side effects and important failure behaviour. Comments MUST explain why a non-obvious decision exists, not merely restate the next line of code.

Use meaningful variable and function names. Avoid unexplained magic values, hidden global state, opaque abbreviations, silent exception suppression and broad catch blocks that conceal failure. Keep configuration separate from operational logic. Validate untrusted paths and input data. Quote/escape paths and arguments correctly for the target runtime.

### 14.5 Runtime, safety and execution behaviour

Scripts MUST:

- Declare or enforce the expected runtime and fail early with a clear diagnostic when prerequisites are absent.
- Use deterministic input handling and explicit character encoding.
- Validate paths, permissions, free space where relevant, repository identity and expected starting state.
- Default to non-destructive preview/dry-run when an operation could overwrite, delete, move or publish user data.
- Require explicit approval for destructive or externally visible mutations unless a previously approved unattended policy explicitly covers the exact operation.
- Use structured error handling and preserve the original error details.
- Avoid writing secrets, tokens, credentials or sensitive values to console output, logs, manifests or Git.
- Use bounded retries only for transient failures and re-check state before retrying.
- Return documented exit codes that distinguish success, partial completion, validation failure, conflict, blocked prerequisites and execution failure.
- Run finalisation/reconciliation on success and on handled failure; do not let a cleanup error conceal the primary failure.
- Never convert an incomplete scan or failed verification into PASS.

### 14.6 Required footer and end-of-script contract

Every managed script MUST end with a clearly identified finalisation section. It MUST:

1. Capture the final status and preserve the primary failure if one occurred.
2. Close/flush logs and persist the final manifest.
3. Record generated files and their exact paths.
4. Record verification results and outstanding differences.
5. Attempt the authorised synchronisation/reconciliation step, or record why it was BLOCKED/NOT_AVAILABLE.
6. Print a concise human-readable result with execution ID, status, key output paths and unresolved work.
7. Return the documented process exit code.

A footer comment MUST identify the end of the canonical script and, where practical, repeat its permanent item number and version. The footer is not a substitute for executable finalisation logic. Do not place important cleanup or synchronisation only in a comment.

### 14.7 Commentary, explanations and operator-facing messages

Console commentary and generated documentation MUST be useful to an operator who did not write the script.

- Explain what stage is running and what it is checking or changing.
- Distinguish preview from mutation.
- State the scope and destination before consequential operations.
- Report counts and exact paths where available.
- Explain why an item was skipped, blocked or treated as a conflict.
- Identify whether a result is observed, intended or unverified.
- Do not print success messages before verification.
- Avoid vague messages such as "done" when only one phase completed.
- Do not flood the console with every low-level event; keep detailed diagnostics in logs and provide a concise summary.
- Use consistent status vocabulary: PASS, FAIL/FAILED, PARTIAL, BLOCKED, CONFLICT, NOT_TESTED, NOT_PROVED, UNKNOWN and NOT_AVAILABLE.
- Human-readable commentary MUST agree with the machine-readable manifest and exit code.

### 14.8 Logs, manifests and generated reports

Each non-trivial run MUST create a unique execution ID and durable manifest before mutation. Logs and reports MUST be collision-safe and MUST NOT overwrite prior evidence. They MUST identify the generating script, version, execution ID, timestamp/time zone, source scope, output path, repository mapping and verification status.

Use structured machine-readable output (for example JSON or CSV) when downstream processing is expected, and a readable summary for operators. Record errors and skipped items, not only successful operations. A generated report MUST not imply that a test, remote read-back or full scan occurred unless it did.

### 14.9 Generated scripts and chained automation — NON-NEGOTIABLE

A script that creates, modifies or emits another executable is a **generator** and MUST preserve the current operating contract in every generated child.

The generator MUST:

1. Read the current Item 001 naming register and Item 014 rules before generating.
2. Allocate or reserve each child's permanent identity through the controlled register process; never independently invent a sequence.
3. Emit the child's correct three-digit filename, extension, header, body structure, explanatory comments and footer.
4. Include runtime checks, input validation, logging, execution ID and manifest behaviour appropriate to the child's scope.
5. Include the shared synchronisation-controller integration at the required pre-run and post-run/finalisation points.
6. Include safe failure handling, conflict preservation and truthful status reporting.
7. Embed or reference the current approved template/version in a way that can be traced. A generated child MUST NOT silently use an obsolete template.
8. Record the parent generator identity/version and the template/authority version used to create the child.
9. Verify the generated file's name, content, parse/static validity where appropriate, and required integration markers before declaring generation complete.
10. Record generated-child paths and hashes in the parent's manifest.

Every generated child that itself generates another script MUST repeat this process. The rule is transitive through the entire generation chain: parent → child → grandchild. A generated script MUST carry the same current rules forward, not merely the first-generation script.

If the generator cannot read the current rules, allocate a valid identity, or include the shared controller, it MUST stop or emit a clearly marked non-executable draft. It MUST NOT emit an apparently production-ready script that bypasses mandatory controls.

A template update MUST be versioned and applied to future generated outputs. Existing generated scripts MUST be inventoried and assessed for migration; they are not silently assumed to have inherited later template changes.

### 14.10 Shared two-way Git synchronisation contract

The intended operating model is automatic two-way reconciliation between each registered local working repository and its configured Git remote. "Two-way" means both directions are handled:

- **Remote → local:** fetch and safely integrate remote commits/changes into the local repository.
- **Local → remote:** preserve approved local changes, commit them under the configured policy, push normally and verify the remote read-back.

The controller MUST NOT equate two-way synchronisation with blindly copying one directory over another.

For every run it MUST:

1. Confirm repository identity, local root, remote URL identity (without exposing credentials), branch, current HEAD and upstream tracking.
2. Inspect staged, unstaged, untracked and ignored state; do not discard or overwrite local uncommitted work.
3. Fetch remote refs and compare local HEAD, remote-tracking HEAD and merge base.
4. Identify local-only commits, remote-only commits, shared commits and divergent histories.
5. Integrate clean fast-forward or non-conflicting changes only under the approved integration policy.
6. Preserve and report conflicts. Same-path files with different content, case-only collisions and rename/add/delete conflicts MUST never be silently resolved by choosing a side.
7. Never use force push, hard reset, destructive clean, or implicit checkout that discards user work.
8. Stage and commit only changes within the declared and authorised scope. Do not automatically commit secrets, credentials, generated noise or unrelated working-tree changes.
9. Push using normal non-force semantics.
10. Read back the remote branch and affected file/tree state, then verify commit ancestry and content.
11. Report local-to-remote and remote-to-local results separately, including files/commits transferred, pending differences and conflicts.
12. Recover safely after interruption using the execution manifest and a fresh state inspection.
13. Use a repository-level lock or equivalent concurrency control to prevent two controllers racing.
14. Operate per repository independently; one successful repository MUST NOT hide another repository's failure.

A clean synchronised state may be reported only when local and remote references are reconciled under the approved policy, no unaccounted changes remain in the declared scope, and remote read-back verification succeeds. Uncommitted local changes may remain preserved, but then the repository is not fully synchronised and the result must say so.

### 14.11 Automatic invocation and coverage

Every managed executable MUST call the shared controller before its work and in finalisation after its work. The controller itself MUST avoid recursive self-invocation and MUST have a documented bootstrap path. Child processes MUST be covered by the controlling execution chain; independently launched child tools MUST invoke the controller themselves.

The design MUST include an independent reconciliation/safety-net mechanism for missed events or interrupted runs. Event-triggered sync alone is insufficient: a scheduled or next-launch reconciliation MUST detect changes missed while the device was offline or the process was terminated.

Do not create multiple inconsistent copies of the controller. Generated tools MUST use the same canonical controller interface/version. If it is unavailable, scripts MUST apply the fail-closed rule in §11 and record the sync as BLOCKED/PENDING_IMPLEMENTATION unless an explicitly approved offline mode applies.

### 14.12 Required synchronisation test matrix

The controller is NOT QUALIFIED until evidence exists for at least these scenarios on a disposable test repository:

| Scenario | Required safe result |
|---|---|
| Local clean; remote clean | Confirm reconciled state and read-back. |
| Local-only committed change | Push normally; verify remote commit and content. |
| Remote-only committed change | Fetch/integrate locally; verify local content. |
| Local and remote non-overlapping changes | Integrate both without loss; verify both directions. |
| Same file changed differently on both sides | Preserve both histories/working data; report CONFLICT; no silent overwrite. |
| Same filename, different byte content in file migration | Preserve both versions and report conflict. |
| Uncommitted local modification | Preserve it; do not reset or overwrite. |
| Untracked local file | Preserve it; stage only if explicitly in approved scope. |
| Local deletion versus remote modification | Preserve evidence and report conflict. |
| Network unavailable/offline device | Preserve local work; mark sync BLOCKED/PENDING and retry safely later. |
| Process interruption during fetch/merge/push | Recover from fresh state and manifest without data loss. |
| Two concurrent controller starts | Lock/serialize safely; no racing writes. |
| Authentication failure | No credential disclosure; preserve work; report BLOCKED. |
| Remote push accepted but read-back fails | PUSHED_NOT_READBACK_VERIFIED; never report full PASS. |
| Multiple repositories, one failing | Per-repository results; overall PARTIAL/BLOCKED as appropriate. |

Each test record MUST include the exact fixture setup, command, runtime, raw output, resulting local/remote commit IDs, content comparisons and outcome. Tests against a disposable fixture do not by themselves prove production deployment or all-host reliability.

### 14.13 Implementation state and authority to claim completion

The requirements in §§14.1–14.12 define the target operating contract. They do not prove that templates, generators, controller, hooks, scheduler or tests currently exist.

Until implementation is inspected and the test matrix is executed with retained evidence:

- script-template coverage: NOT_PROVED;
- generated-child propagation: NOT_PROVED;
- automatic two-way synchronisation: BLOCKED/PENDING_IMPLEMENTATION or NOT_PROVED;
- independent reconciliation safety net: NOT_PROVED;
- production-wide reliability: NOT_PROVED.

An implementation report MUST identify the exact source paths, versions, commits, test commands and raw outputs. Static inspection, a successful parse, a zero exit code, or a single happy-path run is not sufficient.

## 15. Required relationship with Item 000 and Item 001

1. Item 000 records why this procedure and its amendments exist. It does not replace operational rules.
2. Item 001 allocates permanent identities and controls the exact naming format. Item 014 MUST follow it and MUST NOT invent an alternative sequence.
3. Every material change to this procedure MUST be recorded in Item 000, including the reason, affected sections, authority and resulting commit.
4. Every newly generated managed script or document MUST be registered according to Item 001 and explained in Item 000 where it is a new numbered item.
5. Every generator MUST ensure its generated child follows the current Item 001 and Item 014 requirements.


---

**Non-negotiable summary:** every managed numbered file uses the Item 001 format: three-digit identity, meaningful purpose immediately after the number, optional final `MSSVn` token where applicable, and correct extension; organisational folders are unnumbered; Item 001 is the sole register; Item 000 explains history; every script has a documented identity, header, explanatory body, safe execution and finalisation footer; generated scripts propagate the current rules and controller integration transitively; local and remote Git states are reconciled in both directions without data loss; identify every file; record exact local and Git locations separately; inventory before mutation; obtain approval; preserve conflicts; verify before deleting; keep a durable manifest; never claim an unverified operation or synchronisation passed.


---

## 18. Complete script authoring and local execution standard — NON-NEGOTIABLE

Item 014 is the single operational rulebook for all maintained scripts and script-producing tools. It applies to PowerShell, Python, Bash/POSIX shell, batch/CMD and other executable formats.

### 18.1 Script identity and filename

Every managed script receives a permanent number from Item 001. Use the exact Item 001 structure: three digits, one underscore, a meaningful action-oriented purpose, an optional final `MSSVn` token only when the script is specifically tied to that master-specification version, and the correct runtime extension. Do not place version labels before the purpose or write `MSS_Vn`. Do not invent a number, reuse a retired number, overwrite a different file or create a second numbering sequence. An `MSSVn` suffix is used only when the file is specifically tied to a master-specification version; it comes after the purpose and immediately before the extension. For other version coexistence, use the versioning approach expressly registered in Item 001; do not improvise a suffix. Update Items 000 and 001 in the same controlled change that creates a new numbered script.

### 18.2 Mandatory header

Every maintained script must begin with a language-appropriate structured header containing: canonical filename and item number; title and purpose; version; owner/project/repository; repository-relative path; supported runtime and minimum version; dependencies; invocation examples; parameters and defaults; source and destination scope; exclusions; read/write/delete/network/Git side effects; required privileges; credential handling; child scripts and generated outputs; Item 025 controller integration; log and manifest destinations; exit-code meanings; recovery method; related authorities; and creation/revision date with timezone. Never place secret values in source comments, headers, logs or manifests.

### 18.3 Standard body order

Unless genuinely inapplicable, use this sequence: header; runtime and dependency checks; parameter validation; repository/path identity checks; pre-run sync; preflight inventory and manifest; main work in named functions/stages; output validation; post-run sync; human and machine-readable summaries; error handling/recovery; footer and exit behaviour. Destructive actions must not precede scope validation, required approval and recovery preparation.

### 18.4 Commentary, comments and explanations

File-level documentation explains what the script does, why it exists, what it changes, what it never changes and how to run it. Section comments explain stage purpose, inputs, outputs and failure behaviour. Function comments explain parameters, return values, side effects, exceptions and invariants. Inline comments explain non-obvious algorithms, compatibility workarounds and safety controls. Console commentary explains the current stage, affected scope, intended change and any decision required. Logs record observable events. Comments must not merely narrate obvious syntax, substitute for tests, or claim that unimplemented behaviour works. Remove stale comments when behaviour changes.

### 18.5 Functions, variables, paths and inputs

Use descriptive names, cohesive functions, explicit inputs and outputs, validated external input, explicit normalised paths and safe argument binding. Avoid hidden global state and shell command construction from untrusted strings. Quote paths correctly. Validate repository identity and branch before Git side effects.

### 18.6 Runtime compatibility

PowerShell 5.1 is the default. A PowerShell 7+ requirement must be justified and checked before side effects. Python scripts declare their minimum version and use the standard library first unless a dependency is justified. Shell scripts declare interpreter and platform assumptions.

### 18.7 Errors and exit codes

Catch errors at meaningful boundaries, log context and propagate failures. Never swallow an exception and report success. Exit 0 means no detected process error, not proof of correctness. Document stable non-zero codes. Report partial completion separately from success. A failed post-run sync must not conceal the primary task result; report both.

### 18.8 Footer

Every maintained script ends with a language-appropriate footer identifying its canonical filename/item number, version and end-of-file marker, plus finalisation/exit handling where needed. The footer must not claim success without runtime evidence.

### 18.9 Recursive generated-script inheritance

A script that creates another script, executable, workflow or tool must allocate the child's number through Item 001; use the correct filename and extension; write the complete mandatory header and body structure; include comments, usage explanation, error handling, footer and controller integration; record parent-child relationship and generation execution ID; update Items 000 and 001; validate generated bytes and syntax using the target runtime where available; retain generation inputs and output hash; and ensure the child applies the same rules to its own descendants. A child may add stricter controls but may not weaken or omit inherited rules. Conflicts must be escalated.

### 18.10 Generated reports and other outputs

Every generated report, data file, manifest, log, backup, helper and other artefact must record its generating script identity/version, execution ID, timestamp/timezone, output path, source inputs, intended repository path, publication state and verification limits. Managed outputs use registered identities under Item 001. Run-specific logs may use unique execution IDs only beneath a documented registered output location.

### 18.11 Local execution lifecycle

Before execution, verify script path/hash, runtime, parameters, repository root, branch, remote, scope, exclusions, permissions, disk space where relevant and recovery route. Create a manifest and pre-run inventory before mutation. During execution, report stages, record material actions, validate intermediate outputs and stop when invariants fail. Afterwards, independently verify outputs, record differences/errors, run post-execution sync and state remaining work. Never infer correctness from an exit code alone.

### 18.12 Mandatory automatic two-way Git synchronisation

Every managed executable invokes Item 025 before and after managed work. Local approved changes are committed and pushed; remote commits are fetched and integrated locally; the resulting remote branch head is read back and compared. No force-push, destructive reset, clean, silent overwrite or automatic discard is permitted. The controller must verify repository identity, branch, remote URL, upstream, fetch, local commit, merge, push and remote read-back. If histories conflict, preserve both histories, preserve local commits on a separate conflict branch, leave the target remote branch unchanged and report the conflict. Do not manufacture a merged result. A push response without read-back is incomplete.

### 18.13 Security

Never log secrets. Keep credentials, private keys, tokens, credential stores, private exports and local runtime data outside the repository. Do not automatically stage known secret material. Broad staging requires displaying the exact staged-file list before commit. A denylist cannot prove that all secrets have been found; review repository contents and ignore rules.

### 18.14 Required script tests

Test normal operation, invalid parameters, missing dependencies/paths, permission failure, partial failure, interruption, rerun/idempotency, pre-existing destinations, collisions, offline remote, remote-ahead, local-ahead, diverged histories, merge conflict, failed push, failed read-back and recovery. Retain exact commands and outputs. Do not describe unexecuted tests as passing.

## 19. AI review questionnaire for Item 014

An AI reviewer must answer each question with exact section references, evidence and proposed replacement wording:

1. Is Item 014 a complete and internally consistent authority for local execution and Git?
2. Are the boundaries between Items 000, 001, 005, 009 and 014 unambiguous?
3. Are script filename, identity and version rules complete?
4. Are header fields sufficient for safe operation by a new developer?
5. Is the body order complete, especially preflight and postflight?
6. Are comments, console commentary, documentation and logs distinguished?
7. Are function, variable, path, quoting and input-validation rules sufficient?
8. Are PowerShell 5.1, Python and shell compatibility rules implementable?
9. Are errors, partial completion, exit codes and recovery adequately defined?
10. Is the footer requirement useful and safe?
11. Is recursive child-script inheritance complete?
12. Are generated outputs registered and traceable?
13. Does the local execution lifecycle prevent unsafe mutation?
14. Does two-way sync handle local-ahead, remote-ahead and diverged histories?
15. Are conflicts preserved without force-push, reset or data loss?
16. Are secrets and accidental staging adequately protected?
17. Does the controller avoid committing unrelated or unsafe files?
18. Are concurrency, interruption, retry, offline operation and idempotency covered?
19. Are the required tests sufficient and objectively verifiable?
20. What is ambiguous, contradictory, missing or impossible to implement?
21. What must change before Item 025 can be treated as the standard controller?
22. Is a single-document operational authority coherent and maintainable?

The reviewer must distinguish specification defects from implementation defects and must not claim implementation merely because a requirement is written.
