# 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES

**Item:** 002  
**Status:** ACTIVE — NON-NEGOTIABLE PROJECT OPERATING AUTHORITY  
**Version:** 1.0.0  
**Last revised:** 2026-12-22  
**Created:** 2026-12-22  
**Project:** Axi0mPr1me / PRIME  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Canonical Git path:** `002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md`  
**Local Windows path:** NOT_VERIFIED — obtain from the active local repository; never invent it  
**Owner:** Repository owner  
**Applies to:** Every person, AI agent, script, generator, local run, generated file and Git operation.

## 1. Purpose and boundary

This file controls how project files are named, created, saved, run, tracked and pushed. It does NOT define PRIME's architecture. Item 005 defines PRIME. Item 001 controls permanent file numbers. Item 000 records history. Item 006 records changes and reasons.

## 2. Non-negotiable rules

1. Read the current Git branch, Item 001 and this file before creating or changing a managed file.
2. Read the actual repository tree. Never guess the next number.
3. Use one three-digit sequence across the project.
4. Use the exact Item 001 filename format.
5. Every file has a complete, truthful header.
6. Every script explains its purpose, stages, inputs, outputs, side effects and failure behaviour in comments.
7. Record actual local path and Git path separately.
8. Record each generated file's origin and parent generator.
9. Update Items 000, 001 and 006 in the same controlled change when a numbered file is added, removed, renamed or materially changed.
10. Push approved changes to a working branch. Do not push directly to main without explicit owner approval for that operation.
11. Read the pushed files and commit back from GitHub.
12. Never overwrite, delete, reset, clean or force-push over user work.
13. If a required source, path, number, authority, test or remote state is unavailable, stop.
14. Never report an action complete without evidence.

## 3. Create a script by pasting into PowerShell

The owner must be able to create a script by copying a ready-to-run PowerShell block and pasting it into a Windows terminal. The owner must not have to save the generator first.

A compliant paste-and-run generator MUST:
1. Confirm the current directory is inside the intended repository.
2. Read the current branch and remote state.
3. Read Item 001 from the target branch and identify the next available number.
4. Check the full Git tree for collisions and reserved identities.
5. Build the filename from that number and a clear purpose.
6. Write the generated script to its final local path.
7. Write its own final filename and identity into its header.
8. Create required companion files using the same numbering rules.
9. Update Items 001, 000 and 006.
10. Validate paths, headers, references and generated content.
11. Run only tests declared safe for that generator.
12. Create/use a working branch, commit the exact approved file list, push and read back the remote commit and files.
13. Report local paths, Git paths, branch, commit, remote verification and failures.

The pasted block is the bootstrap. It creates the saved, numbered script that becomes the permanent tool. It may then run the saved script only when its declared action is safe and parameters are valid.

If the register, remote or branch cannot be read, stop before allocating a number or writing a final file. Never guess.

## 4. Number and filename rules

Use Item 001:
- `NNN_PURPOSE_ACRONYM.EXT`
- `NNN_PURPOSE_MSSVn.EXT` for files tied to a master-specification version.

Use three digits, one underscore, clear purpose immediately after the number, uppercase words separated by underscores, then the acronym/version. A generated group reserves all required numbers serially before writing. No two distinct files share a number.

## 5. Mandatory file header

Every managed text, source, script, data and generated file carries a header appropriate to its format. Binary files have a sidecar provenance record in the manifest.

Use this field set. If inapplicable, write NOT_APPLICABLE. If unknown, write NOT_AVAILABLE or NOT_VERIFIED.

~~~text
FILE ID:
CANONICAL FILENAME:
TITLE:
PURPOSE:
FILE TYPE / FORMAT:
VERSION:
STATUS:
PROJECT:
OWNER:
CREATED DATE:
CREATED TIME:
TIME ZONE:
CREATED BY:
GENERATOR / TOOL:
PARENT FILE ID AND VERSION:
SOURCE / ORIGIN:
INPUT FILES AND VERSIONS:
LOCAL ABSOLUTE PATH:
GIT REPOSITORY:
GIT REPOSITORY URL:
GIT BRANCH:
GIT RELATIVE PATH:
GIT COMMIT:
GIT PUBLICATION STATUS:
DEPENDENCIES:
WHAT THIS FILE DOES:
WHAT EACH PART DOES:
FILES CREATED OR MODIFIED:
FILES READ:
FILES NEVER TOUCHED:
SIDE EFFECTS:
SECURITY / CREDENTIAL RULES:
VALIDATION / TESTS:
KNOWN LIMITATIONS:
RELATED AUTHORITIES:
REVISION HISTORY:
~~~

Never claim a Git commit or local path before it exists. A generator may write PENDING values, then update the header after save and commit. The final header records verified facts.

## 6. Mandatory script structure and comments

Every script uses this order unless a section truly does not apply:
1. Full header.
2. Runtime and dependency checks.
3. Parameter and input validation.
4. Repository, local path and branch validation.
5. Pre-run inventory and manifest.
6. Named stages and functions.
7. Output and side-effect verification.
8. Post-run Git reconciliation.
9. Human and machine-readable result.
10. Error handling, recovery and exit code.
11. Footer.

Comments explain what the script does and why; what each stage does; what each function receives and returns; which files it reads, creates, changes or never touches; what can fail and what happens; and how to run and recover. Do not repeat obvious syntax. Update comments when code changes.

PowerShell 5.1 is the default Windows target. Use PowerShell 7 only when necessary and check the version before side effects. Python declares its minimum version and uses the standard library first unless a dependency is justified.

## 7. Parent and child traceability

Every generated file records parent script name/number/version, parent execution ID, source inputs and versions, generation date/time/timezone, final local path, intended and actual Git path, content digest, validation and child files.

A generator lists every child it creates. A child that generates more files repeats these rules. The parent manifest records each child's name, path, size, digest, result and Git publication state. This inheritance continues through every generation level.

## 8. Local execution and evidence

Before mutation, create a run ID and manifest. Record starting branch, commit, local root, remote identity, file inventory and planned changes.

Never use broad staging or commit without showing the exact file list. Never force-push, hard reset or destructive clean. Preserve uncommitted work. On conflict, stop, preserve both sides and create a conflict branch.

Record exact commands, raw output, exit code, files changed, tests run, skipped tests, errors and final differences. Exit code zero is not proof of correctness.

A file may be local-only, untracked, committed-not-pushed or pushed-not-read-back-verified. Do not collapse these states into “synced”.

## 9. Git publishing

For every approved change:
1. Fetch and inspect.
2. Confirm repository and branch.
3. Compare local and remote histories.
4. Preserve pre-existing changes.
5. Stage only the approved file list.
6. Review the staged diff.
7. Commit with a clear message.
8. Push without force.
9. Fetch/read back the remote branch.
10. Verify commit ancestry and exact file contents.
11. Record branch, commit SHA, blob SHAs and result.

If main needs the change, open a pull request. Do not merge without owner approval. If push or read-back fails, report COMMITTED_NOT_PUSHED or PUSHED_NOT_READBACK_VERIFIED.

## 10. Shared controller

Item 025 is the intended shared two-way Git controller. Its source exists but is NOT QUALIFIED. Do not describe it as safe or production-ready until its security defects are corrected and the full local/remote test matrix passes.

Until then, use only a separately reviewed and explicitly authorised Git procedure. Do not claim automatic two-way sync. The requirement remains: fetch remote changes, preserve local changes, reconcile safely, push approved work and verify remote read-back.

## 11. File operation safety

Inventory before moving, renaming, merging or deleting. Show the plan. Preserve both versions when same-name content differs. Verify destination bytes before any authorised source removal. Do not delete a source merely because a copy exists. Record conflicts, exclusions, errors and recovery paths.

## 12. Run manifest and sync tests

Every non-trivial run creates a manifest before changing files. It records the run ID; script ID/version/hash; owner/initiator; host and runtime; start/end time and timezone; local repository root; remote identity without credentials; branch and starting commit; exact inputs, outputs and exclusions; pre-run inventory; planned actions; approval; each file's old/new local path and Git path; hashes and sizes where relevant; child files; tests and raw outputs; errors, conflicts, skipped items; final inventory; commit/push/read-back state; and recovery instructions.

The two-way Git workflow is not qualified until it passes a disposable-repository test for: clean sync; local-only commit; remote-only commit; non-overlapping changes in both directions; same-file conflict; pre-existing staged/unstaged/untracked work; rename/delete conflict; offline operation; authentication failure; interrupted merge/push; concurrent controller starts; failed push; and push accepted but remote read-back mismatch. Retain exact commands, raw outputs and resulting commit IDs. Item 025 is NOT QUALIFIED until this evidence exists.

## 13. Required end report

Every managed run reports:
- result: PASS / FAIL / PARTIAL / BLOCKED / NOT_TESTED;
- exact local files created or changed;
- exact Git paths;
- branch and commit;
- push and remote read-back results;
- commands and tests actually run;
- errors, conflicts and skipped work;
- remaining actions.

Never turn NOT_TESTED into PASS. Never say “synced” without both-direction reconciliation and remote read-back.

**End of Item 002.**


## 14. Mandatory execution controls for Phase 2 TEST_ONLY scripts A and B

This section is mandatory for the Phase 2 TEST_ONLY bootstrap (Step A), isolated runner (Step B), every regenerated version of either script, and every person or AI agent preparing, authorising, running, reviewing or reporting those exercises.

### 14.1 Current execution record and authority

1. The owner stated on 2026-12-23 that neither Step A nor Step B has been run. This is the recorded starting declaration for this change. It is not a parser result, test result or independently observed machine state.
2. Preparation, code review, generation of proposed instructions, or discussion of a command is not execution and must not be reported as execution.
3. Step A and Step B are separate actions. Approval or execution of one does not authorise the other.
4. Do not run either step merely because its script exists, has been drafted, parses, or contains an execution switch. Obtain explicit owner authorisation for the specific step and disclose its side effects before execution.
5. Never infer approval from silence, a previous approval for another step, a reviewer recommendation, or an AI-generated statement.

### 14.2 Step A — temporary bootstrap only

1. Step A may create only the two declared PowerShell files under the current user's `%TEMP%` directory. It must not write, stage, commit, push, merge, delete, move or modify anything in the repository.
2. Step A must make no Git or network calls and must not execute Step B.
3. Step A must parse both generated PowerShell files using the PowerShell language parser. Report each file's parse result separately, including the exact parser errors when parsing fails.
4. A parse PASS means syntax parsing only. It does not prove runtime behaviour, safety, correctness, test success or repository compliance.
5. Do not overwrite existing temporary outputs without an explicit, disclosed collision policy. Preserve generated files and diagnostics on failure.

### 14.3 Step B — isolated test execution

1. Step B is a separate, explicitly authorised test action. It must stop before Git, network, download, installation, test, branch or repository-write operations unless the owner supplies the documented explicit confirmation switch `-ConfirmStepBEffects`. The switch is an execution gate, not a substitute for explaining the effects and obtaining owner authorisation.
2. Before any side effect, re-read the current target branch, current commit, Items 001 and 002, the complete Git tree, all required source files and the exact owner-approved Item 028 document. Record the commit ID and source blob IDs. If any required item is absent, unreadable, inconsistent, unapproved or has an unexpected hash, stop without guessing or reconstructing it.
3. Item 028 is the already-approved `028_SESSION_START_AND_STANDING_INSTRUCTIONS.md`. Do not recreate it from its title or a prior draft. Preserve its content; only the specifically authorised local-path token in the `LOCAL ABSOLUTE PATH` field may be substituted, and only after verifying that the token occurs exactly once in that field.
4. Copy only the required tracked `phase2-testonly` files into a fresh, uniquely named temporary work area. Verify each source against its expected Git blob and verify the copied bytes against the source bytes. Do not use the repository's tracked test runner if it writes a virtual environment, cache, evidence or other output into the repository.
5. Run Python, virtual-environment creation, pip, pytest, self-check and demo with the temporary copied `phase2-testonly` directory as the working directory. Keep the source copy, virtual environment, wheelhouse, requirements, pip cache and test artefacts under `%TEMP%`. Disable pip and pytest caches and Python bytecode writes. No Python command may write into the repository.
6. Use only the explicitly pinned Python executable and approved package versions and hashes recorded by the runner. Reject a Python executable that is an alias or does not report the required version. Verify downloaded package hashes before installation. If a package, hash, licence/provenance field or dependency is missing or mismatched, do not silently substitute another version or package.
7. Replace `PYTHONPATH` with only the temporary copied `src` directory for the test process; do not append the caller's existing value. Record the original value in the manifest and restore it after execution, including on failure.
8. Run pytest, self-check and demo as separate checks. Capture each command, raw standard output and error output, exit code, working directory and status. A failure in one check must not suppress later independent checks that remain safe to run.
9. If installation or another prerequisite fails, mark dependent checks NOT_TESTED or BLOCKED, not PASS. A skipped test is not a passed test. A successful process exit alone is not proof of correctness.
10. Do not change Item 005, the tracked `phase2-testonly` source, or any unrelated file as part of the exercise. Test execution and documentation/publication are separate operations. Any later documentation change requires its own exact approved file list and normal change-control record.
11. Do not commit, push, merge, reset, clean, force-push, delete or overwrite repository work from Step B. Preserve all temporary evidence and all pre-existing repository state.

### 14.4 Evidence, manifests and reporting

1. Create a unique run ID and pre-run manifest before the first side effect. Record the owner authorisation, step name, script identity/version/hash, host, PowerShell and Python versions, date/time/timezone, repository root, remote identity without credentials, branch, starting commit, source paths and blob IDs, original `PYTHONPATH`, temporary paths, planned operations and exclusions.
2. Record every downloaded file's exact URL, package/version, filename, published digest, locally calculated digest and verification result. Record dependency metadata and licence/provenance availability without inventing missing values.
3. Record source and copied-file paths, sizes and SHA-256 values; every command; raw output; exit code; duration where available; test count and outcomes where reported; errors; skipped or blocked checks; and the final temporary inventory.
4. Preserve the complete manifest and raw outputs under the temporary run directory. Do not rely on console output alone.
5. Report Step A parser results separately from Step B runtime/test results. Use only PASS, FAIL, PARTIAL, BLOCKED, NOT_TESTED, NOT_PROVED, UNKNOWN or NOT_AVAILABLE where applicable. Never convert NOT_TESTED, NOT_PROVED, UNKNOWN or NOT_AVAILABLE into PASS.
6. State explicitly whether a step was not authorised, not started, started, completed or interrupted. If it was not run, say NOT_RUN; do not imply a test result.
7. On any mismatch or failure, stop the affected operation, preserve diagnostics and state exactly what remains untouched. Do not attempt an unapproved cleanup or rollback.

### 14.5 Publication boundary

1. Step A and Step B are test-preparation/execution tools, not publication tools.
2. Any later repository change must follow Sections 8 and 9: inventory, exact approved file list, complete staged diff, review, commit, push and remote read-back. Do not stage broad paths.
3. Main-branch changes must follow the pull-request process. A request to prepare or test does not authorise a commit, push or merge.
4. A Git commit or successful read-back proves stored repository content only. It does not prove that Step A or Step B ran, that tests passed, or that PRIME is qualified.

**End of Item 014.**


## 15. Mandatory repository-wide branch review and companion-record control

This section applies to every managed repository change, including documentation-only changes, script changes, test exercises, file additions, renames, removals, migrations, branch synchronisation and publication. It supplements Sections 2–14 and does not grant authority to change unrelated content.

### 15.1 Inspect all branches before deciding what to change

1. Read the target branch name and exact HEAD commit. Read Items 001 and 002 from that target branch and inspect the complete target-branch tree.
2. Enumerate every remote branch/ref visible to the connected repository account. Record each branch name and exact head commit SHA. Do not assume a short or filtered branch list is complete; paginate until exhausted.
3. Inspect the recursive tree at every branch tip. Record tree completeness/truncation, entry count and relevant path differences against the target branch. Do not compare branch names alone.
4. For every branch containing relevant changed, added, deleted, renamed or conflicting files, inspect the actual commit history and complete contents of the relevant files. Inspect the relevant diffs and parent relationships. A tree listing alone is not a content review.
5. Classify each relevant branch or change as one of: merged into target; equivalent duplicate; superseded; historical/archive; active candidate; unrelated; conflicting; or unresolved. Give the evidence and rationale. Branch age or name alone does not establish its disposition.
6. Never automatically merge, cherry-pick, rebase, delete, overwrite or discard a branch because its name looks old, duplicated or complete. Preserve potentially valuable work. Check references, dependencies, evidence and registers before proposing any movement or retirement.
7. If branch enumeration, a branch tip, required tree, relevant diff or relevant file cannot be read, mark the review BLOCKED or PARTIAL and stop the affected change. Do not claim that all branches were reviewed when only the target branch or a subset was inspected.
8. Record the target commit, all branch names/head SHAs, inspection coverage, relevant differences, classifications, unresolved conflicts and any excluded branches in the change evidence. Never expose credentials or tokens in that record.

### 15.2 Build a change-impact and companion-record matrix

Before editing, list every affected requirement, numbered position, source file, implementation, test, register, history/log, evidence record and downstream reference. For each, state: affected/not affected; why; required action; exact path; authority; and verification method.

Check the current Item 001 and Item 002 requirements, and determine whether each of these records must change:
- Item 001: number, filename, path, identity and complete register, when allocation or identity changes.
- Item 000: chronological project history and matching change summary.
- Item 006: append-only change-and-why detail, before/after, authority, affected files, evidence, tests, commit and status.
- Item 007: reviewer instructions, when review scope, inputs or reviewer obligations change.
- Item 008: review submission, findings, decision and branch-coverage register, when review or owner disposition changes.
- Item 009: completion/capability assessment, only when assessment criteria or evidenced status actually changes.
- Item 005 and specification history: only through the separately authorised, versioned specification process; never silently alter ratified authority.
- Source inventories, manifests, test registers, implementation maps, migration records, README/indexes and cross-reference tables, wherever the change affects them.
- Any other numbered or controlled document explicitly required by the current governing positions.

This list is a mandatory impact check, not an instruction to edit every listed file. Do not make irrelevant edits. State why each applicable record is updated and why each non-applicable record is unchanged.

### 15.3 Numbering, logs and registers must remain consistent

1. A numbered addition, removal, rename or reallocation must follow Item 001 and update all required companion records and references in the same controlled change.
2. Every Item 001 register change must have a matching Item 000 history entry and Item 006 reason record in the same change.
3. Every material change must have a traceable Item 006 record even when no new number is allocated. Item 000 receives the corresponding history entry.
4. Review findings and owner decisions belong in Item 008; implementation/change rationale belongs in Item 006. Do not substitute one register for the other.
5. Preserve append-only history. Correct errors with a dated, attributable addendum; do not silently rewrite historical facts or erase prior dispositions.
6. Do not create a new numbered item merely to hold a process rule if the current governing documents require the rule to be incorporated into an existing authority. If a new item is genuinely required, recheck the full tree and every branch before allocation.
7. No change is complete until all required companion records, references and cross-links have been checked against the final proposed file set.

### 15.4 Review and publication evidence

1. Before staging, produce the exact proposed file list and the change-impact matrix. Stage no broad directories or wildcard paths.
2. Review the full diff for every changed file, including companion records. Check that the history, why record, numbering register, review register and source changes agree.
3. Preserve the complete diff and validation output. Record old/new blob identities where applicable.
4. After publication, read back the target branch commit and every changed file. Verify the expected parent/merge ancestry and exact blob identities.
5. Report separately: branch review coverage; documentation consistency; tests actually run; publication/read-back; and software qualification. A successful documentation merge does not prove tests ran or software works.

**End of Item 015.**



## 16. Owner correction — Item 028 is reserved, not an existing approved file

**Owner statement, 2026-12-23:** The owner states that no approved Item 028 file exists anywhere and none was found on the owner's machine. Item 028 is a reserved identifier only, reserved for \`028_SESSION_START_AND_STANDING_INSTRUCTIONS.md\` unless the owner authors or approves one later.

1. Do not search for, recover, recreate, reconstruct, or substitute an Item 028 file. Do not claim that an approved local copy exists.
2. Item 028 is recorded as RESERVED — NOT CREATED in Item 001. The next available unreserved number is 029. This register entry reserves an identity only; it does not create a file or approve content.
3. This owner correction supersedes earlier wording in §14.3 that describes Item 028 as an already-approved existing file. The earlier wording is retained as historical text; this section records the current owner-stated position.
4. The absence of Item 028 is not a blocker to the separate local backup, read-only inventory, or recovery work described by the owner. Do not search for or create Item 028 as part of those activities.
5. This correction does not itself authorise Step B or silently waive its other execution controls. The Item 028-dependent Step B precondition in §14.3 must be resolved by a separate explicit owner direction before Step B is authorised. No operator may satisfy that precondition by searching for, recreating, or substituting the reserved document.
6. Any later creation or approval of Item 028 requires an explicit owner decision, the normal Item 001 allocation/register process, and the required companion records. Until then, the identifier remains reserved and no Item 028 content is assumed.

**Evidence classification:** OWNER STATEMENT; not an independently verified filesystem search. No search for Item 028 was performed for this correction.

**End of Section 16.**
