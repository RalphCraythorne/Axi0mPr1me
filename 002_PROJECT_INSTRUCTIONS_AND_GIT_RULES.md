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
