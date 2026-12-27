# 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES

**Item:** 002  
**Status:** ACTIVE — NON-NEGOTIABLE PROJECT OPERATING AUTHORITY  
**Version:** 1.3.0  
**Last revised:** 2026-12-26  
**Created:** 2026-12-22  
**Project:** Axi0mPr1me / PRIME  
**Repository:** `RalphCraythorne/Axi0mPr1me`  
**Canonical Git path:** `002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md`  
**Local Windows path:** NOT_VERIFIED — obtain from the active local repository; never invent it  
**Owner:** Repository owner  
**Applies to:** Every person, AI agent, script, generator, local run, generated file and Git operation.

## 1. Purpose and boundary

This file is the generic project-creation, file/script, local-execution, Git, testing, evidence and publication operating authority. It does NOT define PRIME's technical architecture. Item 005 is the normative PRIME architecture authority. Item 001 controls permanent main-level identities, permanent project branches and branch-local numbering. Item 000 records history. Item 006 records changes and reasons. Section 19 makes use of the applicable owner-ratified MSSV mandatory for all code work.

## 2. Non-negotiable rules

1. Read the current Git branch, Item 001 and this file before creating or changing a managed file.
2. Read the actual repository tree. Never guess the next number.
3. Use one global three-digit sequence for main-level entries. A permanent project branch retains its main-level number; items inside that branch use its local NNN.NN sequence under Item 001. Dotted branch-local numbers never consume main-level numbers.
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
15. Item 001 is the single authoritative main register for managed files, main-level projects, permanent project branches, findings, run routes and evidence. Each permanent project branch may have one NNN.00_PROJECT_REGISTER.json local index for only that branch's NNN.NN items. The local index is subordinate to Item 001 and is not a second main project register.
16. Item 000, Item 006 and Item 008 remain specialised append-only history, change and independent-review records. They record different event types and do not create competing project inventories.

## 3. Create a script by pasting into PowerShell

The owner must be able to create a script by copying a ready-to-run PowerShell block and pasting it into a Windows terminal. The owner must not have to save the generator first.

A compliant paste-and-run generator MUST:
1. Confirm the current directory is inside the intended repository.
2. Read the current branch and remote state.
3. Read Item 001 from the target branch. For a main-level entry, identify the next available main-level number. For an item within a permanent project branch, read its NNN.00 register and identify the next local dotted number.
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
- Main-level file: `NNN_PURPOSE_ACRONYM.EXT`
- Main-level file tied to a specification: `NNN_PURPOSE_MSSVn.EXT`
- Project-branch item: `NNN.NN_PURPOSE_ACRONYM.EXT`
- Branch-local register: `NNN.00_PROJECT_REGISTER.json`

Main-level identities use three digits. A permanent project branch retains its main-level identity; its own items use a two-digit local sequence after the dot. Use uppercase purpose words and one underscore after the complete identity. A generated group reserves all required main or branch-local numbers serially before writing. No two distinct items within the same numbering scope share an identity. Dotted branch-local identities must never be allocated in main.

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
SPECIFICATION AUTHORITY:
MSSV DOCUMENT / PATH:
MSSV VERSION / STATUS:
MSSV SOURCE REF / COMMIT:
MSSV SOURCE BLOB:
MSSV REQUIREMENT REFERENCES:
COMPONENT ID / RESPONSIBILITY:
IMPLEMENTATION SCOPE:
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
- result: use the result vocabulary and dimensions defined in §17.10; do not create local status lists;
- exact local files created or changed;
- exact Git paths;
- branch and commit;
- push and remote read-back results;
- commands and tests actually run;
- errors, conflicts and skipped work;
- remaining actions.

Never turn NOT_TESTED into PASS. Never say “synced” without both-direction reconciliation and remote read-back.

**End of Section 13.**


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
2. Before any side effect, re-read the current target branch, current commit, Items 001 and 002, the complete Git tree and all required source files. Record commit IDs and source blob IDs. Check Section 16 for the controlling Item 028 status: Item 028 is RESERVED — NOT CREATED. It is not an existing approved document. Step B remains BLOCKED until the owner explicitly resolves the Item 028-dependent precondition. Do not search for or reconstruct Item 028 to satisfy it.
3. Do not claim that an approved Item 028 document exists, do not substitute another document, and do not alter any Item 028 content. Follow the owner decision in Section 16. This cross-reference resolves the former contradictory wording in this section.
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
5. Report Step A parser results separately from Step B runtime/test results. Use the result vocabulary and separate dimensions defined in §17.10. Never convert NOT_TESTED, NOT_PROVED, UNKNOWN or NOT_AVAILABLE into PASS.
6. State explicitly whether a step was not authorised, not started, started, completed or interrupted. If it was not run, say NOT_RUN; do not imply a test result.
7. On any mismatch or failure, stop the affected operation, preserve diagnostics and state exactly what remains untouched. Do not attempt an unapproved cleanup or rollback.

### 14.5 Publication boundary

1. Step A and Step B are test-preparation/execution tools, not publication tools.
2. Any later repository change must follow Sections 8 and 9: inventory, exact approved file list, complete staged diff, review, commit, push and remote read-back. Do not stage broad paths.
3. Main-branch changes must follow the pull-request process. A request to prepare or test does not authorise a commit, push or merge.
4. A Git commit or successful read-back proves stored repository content only. It does not prove that Step A or Step B ran, that tests passed, or that PRIME is qualified.

**End of Section 14.**


## 15. Mandatory repository-wide branch review and companion-record control

This section applies to every managed repository change, including documentation-only changes, script changes, test exercises, file additions, renames, removals, migrations, branch synchronisation and publication. It supplements Sections 2–14 and does not grant authority to change unrelated content. Item 001 is the only master register for project/file/branch/evidence inventory.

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

**End of Section 15.**



## 16. Owner correction — Item 028 is reserved, not an existing approved file

**Owner statement, 2026-12-23:** The owner states that no approved Item 028 file exists anywhere and none was found on the owner's machine. Item 028 is a reserved identifier only, reserved for `028_SESSION_START_AND_STANDING_INSTRUCTIONS.md` unless the owner authors or approves one later.

1. Do not search for, recover, recreate, reconstruct, or substitute an Item 028 file. Do not claim that an approved local copy exists.
2. Item 028 is recorded as RESERVED — NOT CREATED in Item 001. The next available unreserved number is 029. This register entry reserves an identity only; it does not create a file or approve content.
3. This owner correction supersedes earlier wording in §14.3 that describes Item 028 as an already-approved existing file. The earlier wording is retained as historical text; this section records the current owner-stated position.
4. The absence of Item 028 is not a blocker to the separate local backup, read-only inventory, or recovery work described by the owner. Do not search for or create Item 028 as part of those activities.
5. This correction does not itself authorise Step B or silently waive its other execution controls. The Item 028-dependent Step B precondition in §14.3 must be resolved by a separate explicit owner direction before Step B is authorised. No operator may satisfy that precondition by searching for, recreating, or substituting the reserved document.
6. Any later creation or approval of Item 028 requires an explicit owner decision, the normal Item 001 allocation/register process, and the required companion records. Until then, the identifier remains reserved and no Item 028 content is assumed.

**Evidence classification:** OWNER STATEMENT; not an independently verified filesystem search. No search for Item 028 was performed for this correction.

**End of Section 16.**


## 17. Windows Python project and script lifecycle — mandatory operating procedure

**Status:** ACTIVE PROJECT PROCEDURE  
**Applies to:** Every owner, AI assistant, developer, script generator, test runner and reviewer creating, changing, running, testing, debugging or gathering evidence for a managed project or Python file on Windows.  
**Primary environment:** Windows 10/11; Windows PowerShell 5.1 by default; PowerShell 7 only where required; Python selected and pinned per project.  
**Purpose:** Make every project/file creation and every Python execution reproducible, authorised, evidence-backed and safe to review through the owner/AI exchange.  
**Rule:** Do not skip a stage because a script is short, a command is familiar, the AI says it is safe, or an earlier run passed.

### 17.1 Separate the work into declared stages

Treat these as separate activities. A pass in one stage does not pass a later stage.

1. **REQUEST:** understand the owner's exact task and required outcome.
2. **AUTHORITY:** identify who has authorised each file write, command, network call, installation, test, commit or publication.
3. **DISCOVERY:** identify the exact project, repository, branch, commit, files, dependencies and Windows environment.
4. **DESIGN:** define file identity, purpose, inputs, outputs, behaviour, side effects, failure behaviour and acceptance tests.
5. **CREATION:** create the exact approved file or patch without overwriting existing work.
6. **ENVIRONMENT:** select and verify the exact Python interpreter and isolated environment.
7. **STATIC VALIDATION:** inspect and parse source without running the program.
8. **TEST EXECUTION:** run only the declared test commands against the declared test data.
9. **EVIDENCE COLLECTION:** preserve raw output, exit status, environment, inputs, outputs and file identities.
10. **AI REVIEW:** compare the supplied evidence with the predeclared requirements; identify facts, inferences, gaps and conflicts separately.
11. **CORRECTION AND RETEST:** make a separately identified correction, preserve the earlier failure evidence and run a new test.
12. **INDEPENDENT VERIFICATION:** obtain a check that is not merely the producer repeating its own assertion.
13. **GIT PUBLICATION:** review the exact change list and diff, commit only the approved files, push to the authorised working branch and read back the remote result.
14. **CLOSEOUT:** state what is complete, what is not, what remains unknown and what is required next.

The run manifest MUST identify which stages were attempted, completed, failed, skipped or blocked. A stage that was not run MUST be recorded as NOT_TESTED or BLOCKED, not PASS.

### 17.2 Declare the task before creating or running anything

Before a file is written or a program is run, create a task/run declaration containing:

- task ID and unique run ID;
- owner request and exact intended result;
- project name and purpose;
- exact local project root and, where applicable, Git repository URL;
- target branch and starting commit;
- exact file paths to read, create or modify;
- source files and versions used;
- exact Python script or command to be run;
- selected Python executable and required version;
- current working directory;
- input files, data sets, command-line arguments and relevant configuration;
- output paths and expected output files;
- tests and acceptance criteria fixed before execution;
- expected side effects, including temporary files, caches, logs, network calls and child processes;
- paths, files, data and systems that must not be touched;
- whether network, package installation, database access, external services or production data are involved;
- timeout and resource limits, where applicable;
- the evidence that must be returned;
- the action that must cause execution to stop.

**Declaration is not authorisation.** Obtain explicit owner authority for every material side effect not already covered by a clear standing instruction. A request to inspect code does not authorise execution. A request to run a test does not authorise package installation, production access, file deletion, Git publication or unrelated cleanup. If the permission or scope is unclear, stop and report BLOCKED.

A declaration MUST exist before the operation. It MUST NOT be edited after the event to make the observed action appear authorised. Any approved change to scope requires a new or amended declaration before that changed action occurs.

### 17.3 Identify the real Windows environment; do not guess

Before selecting Python, report the Windows version, PowerShell edition/version, Git version, repository root, and the available Python launchers/interpreters.

Use read-only discovery commands such as:

~~~powershell
$PSVersionTable
Get-Command git, py, python -ErrorAction SilentlyContinue |
    Select-Object Name, Source, CommandType
where.exe git
where.exe python
if (Get-Command py -ErrorAction SilentlyContinue) {
    py -0p
}
git --version
~~~

Rules:

1. Do not assume that python, py, python3 or pip refers to the same installation. Windows App Execution Aliases can also affect command resolution.
2. Record the full path of the selected python.exe, its --version output, and the result of python -m pip --version where pip is required.
3. Select the interpreter from the project's declared minimum/maximum version, pyproject.toml, supported-version metadata, lock file, CI configuration or explicit owner instruction. Do not silently choose the newest interpreter.
4. If more than one installation could satisfy the requirement, show the available paths and choose one explicitly. Use the Python launcher with an explicit version (for example, py -3.11) or the full path to the executable. Do not rely on an ambiguous bare python command.
5. If the required interpreter is missing, report BLOCKED. Do not download Python, change PATH, alter Windows App Execution Aliases, change machine-wide settings or modify execution policy without explicit authority.
6. Preserve the original PATH and relevant environment state. Do not use setx or make persistent environment changes as a shortcut.
7. PowerShell 5.1 is the default shell for Windows automation. If PowerShell 7 is required, declare why and record its exact version.

### 17.4 Verify the project and Git state before file changes

For a repository-backed task:

1. Resolve the repository root using Git; do not infer it from the current folder name.
2. Verify the remote repository identity, active branch and exact HEAD commit.
3. Read Item 001 and Item 002 from the target branch. Read the relevant sections of Item 005 and every other applicable authority.
4. Inspect the complete target-branch tree and working-tree status. Preserve staged, unstaged and untracked work.
5. Complete repository-wide branch enumeration, recursive-tree inspection and relevant content/diff review under Section 15.1. Do not maintain a second branch-review procedure here.
6. Record branch-review coverage, classifications and exclusions exactly as required by Section 15.1. If a relevant branch, tree or diff cannot be inspected, mark the review PARTIAL or BLOCKED and stop the affected change.
7. Search for same-purpose files, earlier attempts, generated duplicates, dependencies and conflicting identities before assigning a number or creating a file.
8. Never overwrite, delete, move, rename, reset, clean, stash or discard existing work merely to make the new task easier.
9. If the repository, authority, branch, source file or remote state cannot be read, stop before writing. Record the exact blocker and source that could not be read.
10. Follow all standing path exclusions. Do not broaden a task into a drive-wide scan or unrelated repository search.

### 17.5 Design every file so its name and declaration state its real purpose

For every proposed file, state in plain English:

- what the file is;
- which project and task it belongs to;
- exactly what it does;
- why that work is required;
- which inputs it reads;
- which outputs it creates;
- which files or systems it changes;
- which files or systems it never touches;
- how it is run;
- how it is tested;
- what a successful result means;
- what a successful result does NOT prove.

Naming rules:

1. Apply Item 001 exactly. A managed file has one permanent number and one unambiguous purpose-first filename.
2. The filename, document title, header, register entry, command examples and references MUST describe the same artefact and purpose.
3. Avoid labels such as FINAL, NEW, FIXED, LATEST, GENERAL, HELPER, AUDIT or TOOL when they do not identify the actual task. Add the subject and intended operation.
4. Do not create a new numbered file when the correct action is to amend an existing authority or record.
5. Recheck the complete tree and all relevant branches before allocating any number. Never infer a number from a previous chat, a local folder count or a stale branch.
6. Never overwrite an existing file. If the proposed path exists, compare its content and identity. Identical content is a duplicate to reconcile, not permission to overwrite. Different content is a conflict requiring owner disposition.
7. Use a temporary construction path only when declared. Validate the complete output, then create the final destination with a no-overwrite operation. If the final path appears before creation, stop.
8. No placeholder, guessed path, fabricated version, invented author, assumed test result or made-up Git commit may be written as a verified fact. Use the Item 002 NOT_AVAILABLE / NOT_VERIFIED / NOT_APPLICABLE values where appropriate.

Every generated file MUST have the complete Item 002 §5 header. A Python source file MUST additionally contain a useful module docstring explaining purpose, invocation, inputs, outputs, side effects, safety boundary and limitations. Every function with non-obvious behaviour MUST have a clear contract or comment. Comments must describe real behaviour, not intended behaviour that the code does not implement.

### 17.6 Build a project-specific Python environment on Windows

Python dependencies belong to the selected project's isolated environment, not the machine-wide Python installation.

1. Prefer the Python standard library where it meets the requirement. Do not add a dependency merely for convenience.
2. Read the project's dependency declaration and lock file before creating an environment or installing a package.
3. Use a virtual environment created from the exact interpreter selected in §17.3.
4. Keep the environment outside the Git working tree by default, under a declared owner-local location such as %LOCALAPPDATA%\PythonEnvironments\<project>\<python-version>. A project-local .venv is allowed only where the repository explicitly standardises it and the ignore rule is verified.
5. Do not reuse an existing environment until its interpreter path, Python version and installed dependency set have been inspected. Never delete or recreate an existing environment with --clear or by deleting its folder to fix an unexplained problem.
6. After creating or selecting the environment, use its full Scripts\python.exe path for every Python and pip command. Do not invoke a bare pip.
7. Verify the active interpreter and pip binding:

~~~powershell
$PythonExe = 'FULL_PATH_TO_THE_SELECTED_VENV\Scripts\python.exe'
& $PythonExe --version
& $PythonExe -c "import sys; print(sys.executable); print(sys.prefix); print(sys.base_prefix)"
& $PythonExe -m pip --version
~~~

8. Install packages only when the task is authorised, a declared dependency file requires them, and the source/version is approved. Prefer pinned versions and hash-checked lock files. Where a supported lock file provides hashes, use the project's prescribed --require-hashes procedure.
9. Never use machine-wide pip install, an unpinned pip install -U, an unreviewed package name, a package copied from an unknown source, or an AI-suggested dependency without reviewing its provenance and necessity.
10. Do not silently upgrade Python, pip, build tools or existing dependencies. A dependency change is a project change and must be recorded.
11. Record Python version, executable path, virtual-environment path, pip version, dependency lock-file identity and installed package inventory. pip freeze is environment evidence; it does not prove that the dependency set is safe or correct.
12. If a dependency cannot be resolved, installed or verified within the declaration, stop. Do not substitute a different package or version without approval.

### 17.7 Review source before execution

A Python file MUST NOT be run merely because it exists, was generated by an AI, has a plausible filename, parses, contains a self-test switch or was run successfully before.

Before execution:

1. Read the complete target source and relevant imported modules.
2. Trace file and directory reads, writes, deletes, renames and subprocesses.
3. Identify network calls, downloads, package installs, registry access, environment-variable reads, credentials, external services and production-data access.
4. Identify input validation, output locations, overwrite behaviour, timeouts, exception handling and cleanup.
5. Check that the implementation matches the declaration and that forbidden operations are absent.
6. Check that tests use the declared fixtures and do not silently reach production systems.
7. Record unresolved behaviour as UNKNOWN or NOT_PROVED.
8. Obtain owner authority for the declared execution profile.

Static inspection is not runtime evidence. Source review by the authoring AI is not independent verification.

### 17.8 Run validation in increasing-risk order

Run only the stages applicable to the project and authorised in advance. Stop at the first blocking failure unless the test plan explicitly allows safe independent diagnostics.

**Stage A — file and path checks**

- Confirm exact file exists and is a regular file.
- Confirm expected size is plausible and file encoding is readable.
- Confirm all required inputs exist and match their declared identities.
- Confirm output directory is new or explicitly approved for reuse.
- Confirm the working directory is the one declared.

**Stage B — syntax and static checks**

- Parse/compile the exact source using the selected interpreter.
- Prefer in-memory AST/compile checks for a source-only syntax check so that no bytecode file is written into the project.
- If py_compile, compileall, linters or type checkers are used, declare their cache/output locations first.
- Run only configured linters/type checkers that are already available in the selected environment.
- Record the command, interpreter, output and exit code for each check separately.

A syntax pass proves syntax acceptance by that interpreter. It does not prove importability, runtime behaviour, test correctness or production readiness.

**Stage C — dependency and import checks**

- Verify each declared dependency is installed in the selected virtual environment.
- Run pip check only when pip is part of the declared environment.
- Perform imports only after source review because importing a module can execute top-level code.
- Record the exact imported module path and any import-time side effects.

**Stage D — interface checks**

- Run --help, --version, --list or equivalent only where source review confirms the command is non-mutating.
- Confirm that the displayed options match the actual implementation.
- A help/list command is not a functional test.

**Stage E — self-tests and unit tests**

- Run the project's documented self-test and unit-test commands.
- Record each test suite and each case separately, including skipped, failed, blocked and not-run cases.
- Do not replace a missing test suite with an invented command.
- A self-test is authored by the producer and is not independent proof.

**Stage F — functional and integration tests**

- Use declared synthetic fixtures first.
- Test positive, negative, boundary, missing-input, malformed-input, duplicate-input, permission, encoding and recovery behaviour as applicable.
- Run integration tests only against the named test service, database or adapter.
- Do not connect to a production system merely because a test endpoint is unavailable.

**Stage G — performance, stress, security and recovery**

- Use predeclared thresholds, bounded data, timeouts and resource limits.
- Do not improvise stress limits or flood a real service.
- Include cleanup/retention expectations in the declaration.
- If a process is interrupted, times out or needs termination, record the process identity, termination action, observed exit status and whether the process was reaped.

**Stage H — production or live-system operation**

- Production execution is a separate authorised task, not the automatic next step after tests pass.
- It requires a specific deployment declaration, approved target, rollback/recovery plan, monitoring, data-handling plan and owner authority.
- TEST_ONLY, mocked, fixture, loopback and synthetic tests cannot be promoted into production evidence.

### 17.9 Capture execution without confusing process exit and correctness

For each command, preserve:

- exact command and arguments;
- current working directory;
- exact Python executable path and version;
- PowerShell version and Windows version/build;
- repository, branch, starting commit and pre-run working-tree state;
- run ID and timestamps with timezone;
- input paths and hashes where appropriate;
- stdout and stderr as separate raw files;
- process exit code;
- test totals: applicable, executed, passed, failed, skipped, blocked and not-tested;
- output paths, file sizes and hashes;
- observed side effects and final file inventory;
- errors, warnings, retries, interruptions and recovery actions.

Do not rely only on the text printed to the terminal. Save stdout, stderr and exit status to the declared evidence directory. Capture the native process exit code immediately after the command, before running another command that could overwrite it.

The default evidence directory for Windows validation MUST be outside the repository, for example:

%LOCALAPPDATA%\Axi0mPr1me\ValidationEvidence\<project>\<run-id>\

The exact directory must be declared before creation. Use a new run-specific directory; never overwrite an earlier run. If the project has an approved alternative evidence location, use that location and record why.

Do not store passwords, access tokens, private keys, private customer data or unredacted secrets in transcripts, manifests, AI prompts or Git. Redact secrets without changing the original protected evidence. Record that redaction occurred and preserve the unredacted source in the approved secure location.

### 17.10 Use the following result vocabulary consistently

Record statuses in separate dimensions. Do not use one word to hide a different outcome.

| Dimension | Permitted result | Meaning |
|---|---|---|
| Authority | AUTHORIZED | The specific operation had valid prior authority. |
| Authority | NOT_AUTHORIZED | Required permission was absent. |
| Authority | OUT_OF_SCOPE | The action exceeded the declared scope. |
| Authority | EXPIRED / REVOKED | Authority was no longer valid when the action was attempted. |
| Preparation | READY | All declared preconditions were verified. |
| Preparation | BLOCKED | A required precondition prevented safe execution. |
| Preparation | UNKNOWN | The precondition could not be established. |
| Preparation | CONFLICT | Two or more governing sources or states disagree. |
| Execution | NOT_RUN | The command was not started. |
| Execution | STARTED / RUNNING | Process start or ongoing execution was observed. |
| Execution | COMPLETED | The process reached an observed end state. |
| Execution | FAILED | The process or required operation failed. |
| Execution | TIMED_OUT | The declared time limit was exceeded. |
| Execution | INTERRUPTED | Execution stopped unexpectedly or was externally interrupted. |
| Execution | CANCELLED | An authorised cancellation was requested and observed. |
| Execution | PARTIAL | Some declared work completed, but the full operation did not. |
| Test | PASS | The exact predeclared assertion passed against the exact declared source and inputs. |
| Test | FAIL | The exact predeclared assertion failed. |
| Test | PARTIAL | Some applicable checks passed and others did not complete. |
| Test | NOT_TESTED | The test did not run. |
| Test | SKIPPED | The test was deliberately omitted; the reason is recorded. |
| Test | BLOCKED | A precondition prevented the test. |
| Test | NOT_APPLICABLE | The test does not apply; the reason is recorded. |
| Evidence | COLLECTED | Evidence was captured; correctness is not implied. |
| Evidence | VERIFIED | A stated verifier checked the evidence within an explicit scope. |
| Evidence | PARTIAL | Only some required evidence was captured or checked. |
| Evidence | NOT_AVAILABLE | Required evidence could not be obtained. |
| Evidence | NOT_VERIFIED | Evidence exists but has not been checked. |
| Evidence | CONFLICT | Evidence sources disagree. |
| Claim | NOT_PROVED | Available evidence does not establish the claim. |
| Claim | UNKNOWN | Available information is insufficient to classify the claim. |
| Git | LOCAL_ONLY | File exists locally but is not committed. |
| Git | COMMITTED | File is present in a named local commit. |
| Git | PUSHED | Commit was sent to the named remote branch. |
| Git | REMOTE_READBACK_VERIFIED | Remote commit and exact file/blob contents were read back and matched. |
| Git | PR_OPEN / MERGED | Pull request state is recorded separately. |

Rules for result interpretation:

1. STARTED, RUNNING or COMPLETED describes process lifecycle, not test success.
2. Exit code zero is an observation, not proof of correctness. A program can return zero after doing the wrong thing.
3. PASS is permitted only for an exact, predeclared, applicable test whose actual result and required evidence were examined.
4. NOT_TESTED, SKIPPED, BLOCKED, UNKNOWN, NOT_AVAILABLE, NOT_PROVED, PARTIAL and CONFLICT MUST NOT be relabelled PASS.
5. Missing output is not an empty successful output. A missing test is not a skipped test unless the omission was deliberate and recorded.
6. A hash proves byte identity only for the bytes actually hashed. It does not prove authorship, authenticity, completeness, authority, correctness or truth.
7. A successful commit proves Git stored the commit. A successful remote read-back proves the named Git objects were retrievable. Neither proves the program ran or worked.
8. Report per-test counts and denominators. Do not hide skipped, blocked or not-tested cases. If the denominator is unknown, report NOT_ENOUGH or UNKNOWN as applicable.
9. Do not collapse execution, test, evidence, independent verification, Git publication and product qualification into a single PASS.

### 17.11 Use this exact owner ↔ AI evidence exchange

The AI and owner MUST use the following loop for routine validation and troubleshooting.

**AI step 1 — state the task.** The AI states the exact file/project, requested result, sources read, proposed changes, commands, expected outputs, side effects, exclusions and acceptance criteria. It identifies missing information before code is written.

**Owner step 2 — authorise.** The owner approves or rejects the exact file list, execution profile, commands, environment changes, network activity, output locations and Git actions. No approval is inferred from silence.

**AI step 3 — deliver inspectable work.** The AI provides the complete file or exact patch, the final intended filename/path, the complete header, exact run commands, expected output names, test plan and known limitations. It does not claim local execution unless it actually has execution evidence from the owner's machine.

**Owner step 4 — run locally.** The owner runs only the approved command in the declared Windows environment. The owner does not remove failed output or edit evidence to make the run appear successful.

**Owner step 5 — return the run packet.** The owner supplies:
- run ID;
- exact command and working directory;
- Windows and PowerShell versions;
- selected Python executable path and --version;
- Git remote, branch, starting commit and working-tree status where applicable;
- relevant source/input file names and hashes;
- full stdout and stderr or the exact saved reports;
- native exit code;
- test result counts and per-test failures;
- output file names, sizes and hashes;
- any warning, timeout, interruption, unexpected prompt or side effect.

The owner may redact secrets, but MUST state which evidence was redacted or withheld. Do not paraphrase an error where the raw error text can be supplied.

**AI step 6 — assess, do not assume.** The AI distinguishes:
- directly observed facts in the supplied output;
- facts previously verified in repository files;
- owner-reported facts not independently inspected;
- technical inferences;
- unresolved questions and missing evidence.

Every finding identifies the relevant run ID, file, command or evidence reference. The AI does not say that a test passed when only a command was run or an exit code was shown.

**AI step 7 — request the next evidence precisely.** If evidence is missing, the AI gives one exact command or one exact file/range to inspect, states whether it is read-only, identifies its expected output and explains why it is needed. It does not issue broad, unrelated scans.

**Owner step 8 — provide the next observation.** The owner runs that exact command and returns the output. The AI updates the same investigation while preserving all earlier evidence and statuses.

**AI step 9 — correct with traceability.** If source changes are needed, the AI identifies the defect, exact affected files, reason, proposed diff and regression test. A correction receives a new source version/hash. A new execution gets a new run ID. Earlier failing runs remain in the record.

**Owner step 10 — rerun and verify.** The owner runs the approved validation again. The AI compares the new evidence with the earlier run and verifies that the reported correction addresses the observed failure. An independent reviewer or separately designed verifier is used where the claim requires independent verification.

**AI step 11 — report and close.** The AI reports the exact outcomes, evidence references, unresolved gaps and next action. It never claims to have inspected the local Windows filesystem, run the local Python executable or read local output unless those facts are actually available through a connected tool or owner-supplied evidence.

### 17.12 Failure handling and stop conditions

| Event | Required response |
|---|---|
| Wrong repository, branch, commit or project root | Stop before writes; report the observed identity and expected identity. |
| Dirty, staged or untracked work not included in the declaration | Preserve it; do not clean, stash, reset or overwrite; request owner disposition. |
| Missing authority, source, input or required file | BLOCKED; do not reconstruct or substitute it. |
| Python launcher or interpreter ambiguity | Stop; list discovered paths and versions; require explicit selection. |
| Required Python version absent | BLOCKED; do not install or alter PATH without authority. |
| Virtual environment already exists or points to a different interpreter | Stop; inspect it; do not clear or replace it automatically. |
| Dependency missing or incompatible | BLOCKED or FAIL as applicable; do not install an unapproved replacement. |
| Syntax/parse error | FAIL the syntax check; preserve full error and source hash; do not run the program. |
| Import error | Record exact module path and traceback; establish whether the dependency or import path is wrong before changing it. |
| Runtime exception | Preserve traceback, stdout/stderr, exit code and any partial outputs; do not erase the run. |
| Test assertion fails | Record case, expected, actual and raw evidence; do not relabel it as a warning or pass. |
| Timeout or hung process | Record PID, timeout, termination attempt, exit code and reaping state; do not claim termination if not observed. |
| Encoding/path/permission error | Preserve exact path, encoding and operating context; do not broaden permissions or change encoding silently. |
| Output missing, truncated or malformed | Evidence is PARTIAL, NOT_AVAILABLE or FAIL as applicable; do not infer success from absence of an error. |
| Unexpected file/network/database/process side effect | Stop further execution; preserve state and evidence; classify as execution drift and obtain owner direction. |
| AI and owner evidence disagree | CONFLICT; retain both sources and resolve by provenance, not preference. |
| Remote branch moves or remote read-back differs | Stop publication; preserve both states and re-inspect. |
| Tool, API or local access unavailable | NOT_AVAILABLE or BLOCKED; never claim the operation occurred. |

A retry is a new attempt, not a rewrite of history. Each retry has its own run ID and links to the failed or blocked run it follows. Record the cause, correction, authority, changed inputs/source, new command and new evidence.

Do not automatically delete temporary files, caches, virtual environments, logs or partial output after a failure. Cleanup is a separate declared operation and must preserve required evidence.

### 17.13 Completion criteria

Report completion by dimension, not by impression. A task is complete only to the level actually demonstrated.

Minimum closeout:

1. Exact target file exists at the declared path.
2. Its filename, header, title, purpose and register identity agree.
3. Source hash and version are recorded.
4. The selected Windows interpreter and environment are identified.
5. Every required validation stage has an explicit result.
6. The exact commands, working directory, exit codes, raw output and evidence files are retained.
7. All required test counts include applicable, executed, passed, failed, skipped, blocked and not-tested values.
8. Side effects match the declaration; unexpected side effects are disclosed.
9. Corrections and reruns preserve prior failure evidence and are separately identified.
10. Independent verification is recorded where required; a producer's self-test is not called independent.
11. Git status is reported separately as LOCAL_ONLY, COMMITTED, PUSHED, REMOTE_READBACK_VERIFIED, PR_OPEN or MERGED.
12. Remaining limits and next actions are explicit.

Use the Item 009 completion ladder where capability or product completion is being assessed. Specification, source existence, successful parsing, a passing self-test, synthetic fixture results, a repository commit and a successful file read-back are different evidence levels. None may be promoted to a higher level without the additional evidence required by Item 009.

### 17.14 Specific application to PRIME v7.0.1 semantic TEST_ONLY validation

The current PRIME v7.0.1 package consists of:

- 038_PRIME_V7_0_1_TEST_SUITE.py — finite synthetic TEST_ONLY runner;
- 039_PRIME_V7_0_1_TEST_CATALOGUE.json — fourteen replacement synthetic test definitions;
- 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py — separate structural and SHA-256 receipt verifier;
- 041_PRIME_V7_0_1_TEST_SUITE_README.md — package instructions and limitations;
- 042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md — owner-supplied Android/Termux run report.

For a Windows validation run:

1. Read Items 038–042 from the selected commit and verify their blob identities.
2. Use Python 3.10 or later, as stated by Item 041, and record the exact Windows python.exe path and version. The package declares standard-library-only dependencies.
3. Run the non-mutating case-list command first:

~~~powershell
& $PythonExe .\038_PRIME_V7_0_1_TEST_SUITE.py --list
$ListExitCode = $LASTEXITCODE
"LIST_EXIT_CODE=$ListExitCode"
~~~

4. Before the full run, declare an external evidence output root. The runner creates a unique run directory and writes a manifest, results, JSONL receipts, verifier stdout/stderr and summary. Its default output is under verification_out; use --out-root to direct output to the approved Windows evidence directory instead.
5. Run the exact command with the approved stream limit (the runner accepts 0–64 MiB; 64 MiB is the documented default):

~~~powershell
& $PythonExe .\038_PRIME_V7_0_1_TEST_SUITE.py --max-stream-mb 64 --out-root $EvidenceRoot
$SuiteExitCode = $LASTEXITCODE
"SUITE_EXIT_CODE=$SuiteExitCode"
~~~

6. Record the exact run directory printed by the runner. Do not guess its generated run ID.
7. Verify the receipts as a separate command:

~~~powershell
& $PythonExe .\040_PRIME_V7_0_1_RECEIPT_VERIFIER.py --receipts (Join-Path $RunDirectory 'receipts.jsonl')
$VerifierExitCode = $LASTEXITCODE
"RECEIPT_VERIFIER_EXIT_CODE=$VerifierExitCode"
~~~

8. Return the manifest, results, receipts, summary, verifier stdout/stderr, command output and exit codes to the AI for review. Redact secrets only; do not edit the evidence.
9. Keep the Windows run separate from the Item 042 Android/Termux report. Do not overwrite Item 042 or claim the Windows environment was tested until a Windows run has actually occurred and its evidence has been reviewed.
10. The fourteen cases are finite synthetic controls. The suite does not invoke a live PRIME runtime or adapter, production 39-engine dispatch, production domain matrix, ARC lifecycle, seven-gate promotion or signed/authenticated evidence. Item 040 validates structure and digest, not signer identity, signature, authenticity or claim truth.
11. Therefore, a passing Windows run establishes only the named synthetic controls under the recorded Windows/Python environment. It does not by itself complete Semantic V7, qualify PRIME production or upgrade any live capability in Item 009.

### 17.15 Required AI response format for each validation cycle

Every AI response that creates, changes, runs or reviews a project/script MUST state:

1. **TASK:** the precise project and operation.
2. **SOURCE STATE:** repository, branch, commit, local paths and source files actually inspected.
3. **AUTHORITY:** what the owner authorised and what remains unauthorised.
4. **CHANGE:** exact files and purpose; or NO FILES CHANGED.
5. **COMMANDS:** exact commands, shell and interpreter to use.
6. **SIDE EFFECTS:** exact expected reads, writes, processes, network activity and outputs.
7. **VALIDATION:** each check and its own result.
8. **EVIDENCE:** run ID, raw outputs, hashes and provenance actually available.
9. **LIMITATIONS:** what the evidence does not establish.
10. **NEXT ACTION:** one specific action, or NONE.

The AI MUST distinguish repository-observed facts, locally executed facts, owner-reported facts, model inference and unverified assumptions. It MUST NOT state that a file was created, a test was run, a process completed, a branch was pushed or a result was verified without the evidence required for that exact claim.

**SWYDDWYS alignment:** This procedure applies declaration, prior authority, evidence and independent-verification controls to file creation and Python execution. The available SWYDDWYS source supplied for this procedure is marked draft/not frozen; this section does not falsely claim that the separate draft has been ratified as an Axi0mPr1me authority.



### 17.16 Cross-platform Python applications and operator menus

The PRIME-wide menu architecture, query-routing contract, project-menu boundaries, menu-operation schema and menu-to-MSSV2 mapping are governed by Item 051. This section retains the mandatory cross-platform implementation controls; it does not create a second menu specification.

1. Use one Python implementation where the standard library can perform the work. Do not create OS-specific copies merely to provide different launch instructions.
2. State the minimum supported Python version and identify each OS-specific wrapper separately. A PowerShell bootstrap is Windows-specific; it does not make the Python application Windows-only.
3. A generic first-launch interface MUST detect the actual host OS, display it in plain language, ask the operator to confirm it, and offer explicit alternatives when detection is incorrect.
4. A manually selected OS profile is display/operator selection only. It MUST NOT pretend to emulate another OS or be recorded as proof that the selected OS was executed.
5. Capture actual runtime platform and Python version in the run manifest. Keep actual detection separate from any manually selected display profile.
6. Preserve direct command-line operation for automation. Menus MUST dispatch to the same validated command handlers; they MUST NOT implement weaker duplicate paths.
7. Do not install packages automatically. Use the declared interpreter and standard library unless a separately authorised dependency is required.
8. Test each OS on which compatibility is claimed. A successful Linux run does not prove Windows, macOS or Android / Termux compatibility. Android / Termux requires an actual Termux execution.
9. Use argument arrays and subprocess with shell disabled where child processes are required. Avoid assumptions about drive letters, path separators, executable names, shells or temporary-directory locations.
10. Record an OS-specific failure as an evidence result; do not silently fall back to another interpreter or platform.

Item 031 remains the existing MSSV2 / PRIME STEST assessment operator menu. It is not the PRIME-wide main router. Item 030 remains the optional Windows PowerShell wrapper. See Item 051 for the complete menu architecture and routing contract.

## 18. AI-assisted code production, review, automation and permanent project branches — mandatory

Applies to the owner, every AI agent, code generator, reviewer and automation workflow contributing code or code-related documentation to this repository. It does not authorise production operations.

### 18.1 Declare before coding
The AI MUST identify project/outcome, target repository/branch/commit, authorities and source files read, exact intended file set, dependencies/platforms, side effects/risks, tests/evidence and owner authority. Identify material unknowns; ask only the most important clarification. Discussion is not authority to execute.

### 18.2 Trace requirements
Break the request into stable requirement IDs or observable acceptance criteria. Link each to authority, implementation, tests and evidence. Distinguish requirements, preferences, assumptions and unknowns. Never silently omit unsupported requirements or convert NOT_TESTED/NOT_PROVED into PASS. Implementation convenience never amends Item 005.

### 18.3 Design before implementation
Inspect current code, callers and branch differences. Prefer the smallest design that meets requirements; avoid duplicate implementations, unnecessary folders/frameworks/dependencies. Prefer standard library and platform-native tools. Define interfaces, schemas, failure states, resource limits and security boundaries before multi-file implementation. Validate external input; treat files, network responses, subprocess output and model output as untrusted. Use bounded timeouts/retries/resources, safe paths, atomic writes, idempotency where practical and explicit recovery. Keep secrets out of source/logs/manifests. Prefer one portable implementation with narrow OS wrappers.

### 18.4 Implementation
Follow §§5–7. Use purpose-first names, explicit interfaces, descriptive errors and controlled statuses. Fail closed on wrong source, authority, path, branch, schema, version or unexpected state. Never silently substitute interpreters, dependencies, endpoints, files or test data. Do not swallow exceptions, hide exit codes, treat missing output as success or delete failed evidence. Use subprocess argument arrays and shell-disabled execution unless justified. Separate read-only inspection, local writes, network calls, Git publication and production operations.

### 18.5 Test in increasing-risk order
Declare applicable checks: path/header/manifest; syntax/import; static/schema/dependency/licence; unit; positive/negative/boundary/regression; controlled integration; platform matrix; performance/stress/security under declared limits; authorised TEST_ONLY adapter; production only with separate explicit authority. Mark non-applicable checks with reasons. Report denominators and all pass/fail/skipped/blocked/not-tested outcomes. Parsing is not runtime proof; unit tests are not integration proof; synthetic fixtures are not live evidence; one OS does not prove another; hashes do not prove authenticity; producer self-tests are not independent review.

### 18.6 Documentation and companion records
Every code change updates Item 000 and Item 006. Update Item 001 for file identity, project, branch, manifest and evidence changes. Update Item 009 when capability/qualification claims change; otherwise record why unaffected. Update guides/interfaces/examples when behaviour changes. Update Items 007–008 only for review instructions/submissions/findings/decisions; never call the author's own review independent. Item 005 changes only with explicit owner authority. Reconcile versions, statuses, commands, references and branches in the same campaign.

### 18.7 Machine-readable manifests
Every PR/change campaign includes one JSON change manifest under `evidence/change_control/`. It declares project, change ID, branch, base commit, exact changed paths, requirements, files read, companion impact, tests/evidence, side effects, exclusions and limitations. Its path set MUST equal the PR diff, including the manifest itself. Every non-trivial execution creates a run manifest before the first side effect under §12 and links it to source commit/change ID. CI validates manifest structure, branch identity, exact write set and companion records. Commit raw logs/results when safe. For external artifacts, record ID, size, SHA-256, contents, URL and expiry. A manifest declares; raw outputs are evidence.

### 18.8 Permanent branches and one canonical integration branch

The authoritative rules for permanent project branches, canonical branch selection, project numbers, branch-local item numbering, temporary task branches, branch review, branch registration, retention and main cleanup are in Item 001 §§6, 13.7, 14 and 14.1. Follow those sections. This section does not create or repeat a second branch registry. Every branch change still requires the repository-wide preflight in §15.1, a change manifest, the required companion records and owner approval for merge or deletion.

### 18.9 Automate repeatable checks, not authority
### 18.9 Automate repeatable checks, not authority
Automate syntax/tests/schema/catalogue/header checks, manifest/path matching, branch/companion checks, evidence/hashes, platform CI, diff summaries and read-back where safe. Do not silently install software, run untrusted/live adapters, access production/credentials, delete/overwrite/reset/clean/force-push, merge/deploy, change owner decisions or promote evidence status. Owner approval remains necessary for consequential side effects. A workflow is not a mandatory merge gate unless GitHub branch protection/rulesets require it.

### 18.10 AI and code-maker responsibilities
The AI MUST inspect real branch/tree/diffs and authorities; distinguish repository facts, owner reports, local/CI execution and inference; provide complete runnable code and exact paths/commands; explain risks/recovery; keep code/tests/docs/manifests/registers consistent; run only authorised checks; preserve outputs; correct stale records. The AI should provide copy/paste commands for the owner's OS/shell (PowerShell 5.1 by default on Windows), explain side effects, automate safe checks and give a milestone summary after every milestone/document update. The owner/code-maker supplies missing decisions and authorises consequential operations; silence is not approval. The AI MUST also preserve reusable future findings, defects, root causes, workarounds, enhancements and troubleshooting knowledge in the Item 001 master register under §18.12; a one-off change log entry is not a substitute.

### 18.11 Stop and closeout
Stop if repository, branch, authority, source, path, number, dependency, data scope or owner decision is missing/conflicting. Close only when requirements map to code/tests/evidence; files and companion records agree; manifest matches Git diff; tests have actual results/logs; source/docs have remote read-back; PR/merge state is explicit; permanent branch is registered/retained; limitations and next actions are stated.

### 18.12 Continuous project learning and future maintenance

Every code-producing or code-maintenance task MUST record more than the immediate implementation result. The responsible AI/code-maker MUST inspect and update the Item 001 master register with any newly discovered defect, root cause, failed approach, workaround, risk, dependency, platform limitation, enhancement opportunity, regression, test gap, troubleshooting procedure or future verification requirement. Findings are durable project knowledge, not disposable chat notes.

Each finding MUST include: stable finding ID; date; affected project/component and version/commit; environment/platform; trigger or reproduction steps; expected and actual behaviour; evidence/log reference; impact/severity; confidence/status; root cause (or explicitly UNKNOWN); workaround/mitigation; permanent fix and linked change/commit when available; regression test; remaining risk; and next action/owner. Do not invent a root cause or mark a workaround as a fix.

The Item 001 master register MUST distinguish at least: DEFECT, ROOT_CAUSE, TROUBLESHOOTING, ENHANCEMENT, COMPATIBILITY, SECURITY, DEPENDENCY, TEST_GAP, DECISION, LESSON and FUTURE_WORK. Keep project details under the relevant project entry in Item 001 §13; do not create a separate project register. Link each finding to source files, tests, branches, PRs and evidence. Preserve failed and superseded findings as history; update their status rather than erase them.

At each milestone, the AI MUST retrieve relevant open findings and unresolved risks before coding; check whether the current change reproduces or resolves any; add new findings discovered; and update regression coverage. On a future return to a project, Item 001 master register is the first project-specific handover after Item 001/002 and the actual branch/tree are checked.

### 18.13 Project-run instructions and automated routing

Each project README MUST provide a short, exact run route for supported environments; Item 001 §13 stores the authoritative project run route and evidence references: required Python/runtime version; OS detection/confirmation behaviour; install prerequisites only when absent; command to run; ordered checks; expected output/evidence location; cleanup behaviour; and stop conditions. Use the PRIME-wide router and project-menu boundaries defined in Item 051. Do not create a giant menu of unrelated commands or claim platform support without execution evidence.

Automate safe, repeatable steps: environment detection, interpreter/version checks, dependency presence checks, syntax/compile checks, unit/contract tests, catalogue/schema validation, static checks, evidence packaging, digest verification, diff/manifest comparison, documentation/register completeness and report generation. Keep network, installation, production, destructive and externally consequential actions explicit and separately authorised. Record each automated check's exact command, version, result, log and scope. A successful automation step proves only what it actually tested.

### 18.14 Owner-directed one-register and branch-consolidation rule

The owner has directed that Item 001 is the sole main-level master register. Permanent component branches may keep a subordinate NNN.00_PROJECT_REGISTER.json index of only their own NNN.NN items. Do not create a second main-level project inventory. Keep specialised history, change and independent-review records because they record different event types.

For related branch work, create one canonical integration branch, inspect and merge all relevant branch histories, resolve shared-file differences deliberately, retain source branches as audit references, and record every disposition in Item 001. Do not report consolidation complete until the final recursive tree, merge ancestry, changed-file read-back and exact branch head have been verified.

**End of Section 18.**

## 19. Mandatory MSSV-compliant AI and code development

**Status:** MANDATORY — APPLIES TO EVERY CODE-PRODUCING OR CODE-MAINTENANCE TASK.  
**Applies to:** Every AI agent, developer, code generator, script generator, reviewer and automation workflow creating, changing, refactoring, testing or approving project code in this repository.

### 19.1 M-1 — Dual-authority rule

Every code task MUST use this operating authority together with:
1. Item 001, the authoritative main-level project/file/branch register and branch-local numbering authority.
2. The exact applicable, owner-approved Master System Specification (MSSV), which defines what the code must implement and preserve.
3. Any registered component, schema or interface contract governing the target.

Item 002 governs how the project and its code are created, structured, written, executed, tested, evidenced and published. The MSSV governs the technical architecture, required behaviour, data structures, interfaces, invariants and constraints. Neither can replace the other. All applicable authorities are compulsory, even for small code changes.

### 19.2 M-2 — Exact applicable specification and version

Before coding, identify the exact MSSV document, repository path, branch/ref, source commit, blob SHA, version and ratification/approval status.

For PRIME system/runtime implementation, Item 005 MSSV Version 2.0.0 is the last owner-ratified and operative specification. Version 2.1.0 remains an owner-directed revision candidate and is NOT RATIFIED. It MUST NOT be silently treated as operative, used to override V2.0.0 or described as approved architecture.

For another managed project, use the exact architecture/specification authority identified in Item 001 and that project's branch register. Do not substitute a similarly named Library copy, stale branch, draft, review prompt or AI summary for the registered authority.

### 19.3 M-3 — Mandatory pre-code read and extraction

Before creating or modifying code, the responsible AI/developer MUST:
1. Read the current Item 001 register and identify the project, component, target branch and applicable MSSV.
2. Read this complete Item 002 authority, including relevant creation, file-header, Git, execution, testing and evidence procedures.
3. Read the exact applicable MSSV from its pinned source ref and read relevant sections, schemas and registered interface contracts.
4. Record each authority's path, ref/commit, blob SHA, version and status.
5. Extract the applicable normative requirement IDs, architecture constraints and acceptance conditions.
6. Identify the component's responsibility, non-responsibilities, interfaces, dependencies, inputs, outputs and failure behaviour.
7. Prepare the traceability map required by §19.4 before implementation begins.

A statement such as "architecture reviewed" is not sufficient. The sources, versions and traceability map must be identifiable.

### 19.4 M-4 — MSSV-to-code traceability

Every code-producing change MUST preserve this trace:

MSSV version/section/requirement ID → project/component responsibility → exact source file and function/class/module → test ID or exact test command and expected result → actual result and retained evidence → review/approval and release decision.

Every changed code file MUST map to at least one applicable requirement. Every material requirement MUST map to its implementation or an explicit NOT_IMPLEMENTED/BLOCKED disposition, its test and its evidence. Missing links are NOT_TRACED, not assumed complete.

### 19.5 M-5 — Mandatory code-file architecture header

Every new or materially modified code file MUST include, in a syntax-safe comment/header, these fields:

- SPECIFICATION AUTHORITY:
- MSSV_DOCUMENT:
- MSSV_VERSION:
- MSSV_STATUS:
- MSSV_SOURCE_REF:
- MSSV_SOURCE_BLOB:
- MSSV_REQUIREMENTS:
- COMPONENT_ID_AND_RESPONSIBILITY:
- IMPLEMENTATION_SCOPE: IMPLEMENTATION | TEST_ONLY | GOVERNANCE_ONLY | SUPPORT_ONLY

The header MUST name exact MSSV requirement IDs/sections, not merely say "PRIME-compatible". The rest of the file header follows Section 5. For governance/support files that do not implement product behaviour, state GOVERNANCE_ONLY or SUPPORT_ONLY, identify relevant MSSV boundary provisions and explain why no product/runtime behaviour is implemented. This declaration is subject to review and is not a way to disguise product code as tooling.

Do not mass-rewrite legacy code headers during unrelated work. When a legacy code file is materially modified, update its header in the same change.

### 19.6 M-6 — Correct architectural placement

Before implementing a capability, classify it as one of:
- implementation of an existing canonical engine;
- adapter to an existing canonical engine;
- supporting component/service;
- controlled artefact, registry or policy;
- UI/API/integration layer;
- test or qualification tool.

Reuse existing engine identities and responsibilities. A helper, service, menu, test harness or adapter does not become a new canonical engine merely because it has code or a branch. If the requested capability does not fit an approved place, propose an architecture decision; do not invent a new engine or position.

### 19.7 M-7 — No silent architecture changes

Ordinary implementation work MUST NOT add, remove, duplicate, merge, split or renumber canonical engines or firing positions; alter the canonical record fields/order; change MODE 0/MODE 1 semantics; bypass ARC ORC; weaken evidence, provenance, security, storage, immutability or promotion requirements; or introduce incompatible schemas, interfaces or behaviour without the formal specification-change process and explicit owner approval.

### 19.8 M-8 — Unratified candidates remain candidates

Do not implement an unratified MSSV candidate as though it were operative. A separate owner-authorised experiment may test candidate material only when it is isolated, explicitly TEST_ONLY and non-normative, records the owner's approval and candidate version, cannot silently enter the production path, and is not described as architecture-compliant with the ratified baseline. It cannot be merged as baseline implementation until the required specification ratification and review occur.

### 19.9 M-9 — Architecture-linked testing

Tests MUST map to the requirement IDs they verify. Include positive, negative, boundary, malformed, conflict, unknown, failure/recovery and security cases where relevant. Report test discovery separately from execution; record exact commands, commit, environment, results and evidence.

Parsing, a green build, exit code zero, a passing self-test, synthetic fixtures or a hash comparison do not by themselves establish semantic architecture compliance, truth, authenticity or production qualification. Independent verification remains separate from the author's own checks.

### 19.10 M-10 — Change manifest and CI enforcement

Every code change's active JSON change manifest MUST include:
- the exact MSSV path, version, status, source ref/commit and blob SHA;
- implementation scope (IMPLEMENTATION, TEST_ONLY, GOVERNANCE_ONLY or SUPPORT_ONLY);
- applicable requirement IDs/sections and component responsibility;
- each changed code file mapped to its requirement(s);
- test IDs/commands and expected results;
- actual test results and evidence references when tests have run;
- limitations and approval state.

CI MUST reject a source-code change when this traceability object is missing, the specification source/ref/blob cannot be resolved, a changed code file has no requirement mapping, or its header lacks the required MSSV version/status/requirement fields. CI can validate structure and references; semantic conformance still requires review against the actual MSSV.

### 19.11 M-11 — Stop conditions

Stop before implementing the affected behaviour when the applicable MSSV is missing, inaccessible, stale, unratified, ambiguous or contradictory; a required interface/decision is undefined; Item 001 does not identify the project/MSSV; requested behaviour conflicts with a ratified invariant; or required tests/evidence cannot be specified.

Report the exact source, requirement ID, conflict and owner decision required. Continue only unrelated safe read-only investigation. Do not guess or silently substitute another version.

### 19.12 M-12 — No architecture-by-implementation and no false completion

Never alter the MSSV merely to justify code already written. Specification changes follow their separate versioning, review and ratification process. Code that has not been checked against the exact applicable MSSV MUST NOT be called architecture-compliant, integrated, qualified, complete or released.

A producer's self-review is not independent approval. Owner approval, independent verification, component qualification, integration and release are distinct decisions and must be recorded separately.

**End of Section 19.**


---

## 20. ACC, menu routing and controlled operations

### 20.1 Shared control-plane rule

All controlled AXIOM OS, PRIME, project-menu, CLI, API, scheduled and direct-handler operations MUST use the applicable ACC control contract. A menu is not an authority boundary. A route that bypasses permission checks, DAGRE prerequisites, action-bound authorisation, evidence capture, verification or audit is non-compliant.

The ACC architecture, 00–19 operation list, component boundaries, DAGRE progression, status vocabulary, authorisation requirements, two-way verification and conditional immediate-merge sequence are specified in Item 051 §18. Item 051 is the sole PRIME-wide menu architecture reference. Item 031 remains the specialised MSSV2/PRIME STEST assessment operator interface.

### 20.2 Approved requirements only

DAGRE MUST evaluate requirements from approved specifications, policies, registers and operation contracts. It MUST NOT invent requirements, requirement IDs, phase names, acceptance thresholds or approval roles. Missing or contradictory authority results in BLOCKED or NOT_PROVED, not an inferred PASS.

### 20.3 No bypass and common handler

Menu, CLI, API and direct-handler invocation MUST dispatch through the same validated operation handler and enforce the same controls. Handler-level checks are mandatory; menu-only checks are insufficient. Project menus may define project-specific presentation and operations but may not weaken global controls.

### 20.4 Evidence and status

PASS requires valid, applicable and independently checkable evidence. A successful exit code, menu selection, hash match, producer self-test or AI assertion alone is insufficient. Preserve FAIL, BLOCKED, NOT_PROVED, NOT_TESTED, NOT_CONFIRMED, NOT_AVAILABLE, NOT_APPLICABLE and CONFLICT distinctly. Evidence invalidated by a changed manifest, target, revision, policy or environment MUST be reevaluated.

### 20.5 Owner authority and AI separation

The owner remains the approval authority for controlled changes. AI-produced changes cannot self-authorise or self-approve. One-time approval material MUST be cryptographically random, single-use, expiring and bound to the exact canonical change manifest and operation context. Reusable secrets MUST NOT be committed to Git. The technical protocol and secret lifecycle require independent security review before any security claim.

### 20.6 Two-way verification and merge

Where applicable, ACC verification and AI evidence-visibility verification MUST be separate records. If the AI cannot access the exact submitted evidence, record NOT_CONFIRMED. AI-originated changes are synchronised and read back, inspected by the owner with AI visibility of the same evidence, and merged immediately into the registered parent once all applicable checks and approvals pass. “Immediate” removes unnecessary discretionary waiting only; it does not override failed checks, conflicts, missing evidence, repository policy or required owner verification.

### 20.7 Preserve existing menu functionality

Existing AXIOM OS and PRIME menu functionality MUST be inventoried and preserved before runtime integration. Do not replace an existing menu based only on a design proposal. Record source path, version, content hash, existing options, side effects and test baseline before modifying it. New ACC routing is additive until equivalence and regression tests prove that existing operations remain available and correctly controlled.

### 20.8 Stop conditions

Stop implementation of the affected route if the actual source menu, governing requirement, phase register, handler, target resource, approval authority or required evidence is unavailable or ambiguous. Record the exact missing authority/evidence and continue only unrelated safe read-only work. Do not infer source identity from a filename search excerpt or infer implementation from this specification.
