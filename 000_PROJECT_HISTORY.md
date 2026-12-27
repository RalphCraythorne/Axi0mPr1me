# 000_PROJECT_HISTORY

**Item:** 000  
**Purpose:** Explain why project documents and major decisions exist.  
**Authority:** Historical explanation only. Item 001 controls numbering. Item 002 controls project operations. Item 005 controls PRIME architecture.  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Date:** 2026-12-22

## 1. Project intent

Axi0mPr1me is the system being specified and built. The master specification defines the system. Separate project instructions define how project files, scripts, local execution and Git are handled. These are different subjects.

## 2. Core document set

| Item | Purpose |
|---:|---|
| 000 | Project history and reasons |
| 001 | Permanent numbering, naming and complete file register |
| 002 | File, script, local execution and Git instructions |
| 003 | V1 master specification |
| 004 | Findings that prompted V2 |
| 005 | V2 master system specification |
| 006 | Change and why register |
| 007 | Independent AI review instructions |
| 008 | Independent review register |
| 009 | Deterministic completion and capability assessment |
| 010 | Other-project research |
| 013 | Source-image provenance |
| 018–024 | Historical source documents and reviews |
| 025 | Two-way Git controller source; not qualified |
| 026–027 | Supplemental component test evidence SCE-001 and SCE-002; component-level only; not qualified |
| 042 | PRIME v7.0.1 Termux run evidence; 14 synthetic TEST_ONLY controls; not production qualification |
| 043 | Owner-supplied architecture requirements and external AI review prompt; candidate only, implementation NOT_TESTED |
| 050 | Cross-repository source integration and migration register; governance/inventory only, source code not imported |

## 3. Version history

- V1.0.0: original owner-ratified baseline, preserved as historical source.
- V1.0.1: maintenance revision and predecessor for V2, preserved as Item 003.
- Item 004: findings that prompted MSSV2. Its filename is intentional; it is not the V2 specification.
- V2.0.0: owner-ratified on 2026-12-21; remains the last ratified V2 version.
- V2.1.0: owner-directed correction candidate prepared on 2026-12-22; not yet ratified.

## 4. Why the structure changed

The previous structure mixed system architecture, daily file handling, Git operations, review prompts and status records. It also repeated source snapshots and retained stale references.

The owner clarified the intended separation:
1. Item 005 describes what PRIME is and how the system works.
2. Item 002 describes how project files and scripts are created, named, run, recorded and pushed.
3. Item 004 explains why V2 was needed.
4. Item 006 records what changed and why.
5. Item 007 tells independent reviewers what to inspect and how to report.
6. Item 008 records reviews and owner decisions.
7. Item 009 measures actual completion and capability.

## 5. Owner-directed restructuring

On 2026-12-22 the owner directed a compact core document set and authorised the specific reallocation recorded here:
- former Item 002 map identity is retired; 002 is allocated to the project instructions file;
- former domain and engineering findings are consolidated into the V2 candidate and Item 006;
- former independent review brief and embedded work package are consolidated into Item 007;
- Items 008 and 009 separate review tracking from deterministic assessment;
- former Items 014 and 016 are retired as active authorities; their useful content is consolidated into Item 002;
- historical numbered files 018–024 are retained as historical evidence.

This is a one-time owner-directed reallocation. It is not standing permission to reuse retired numbers.

## 6. Change log

| Date | Change | Reason | Status |
|---|---|---|---|
| 2026-12-22 | Expand Item 002 with run-manifest fields, paste-and-run authorisation and two-way sync test matrix | Make generated files, local execution and Git publication traceable and testable | OWNER-DIRECTED |
| 2026-12-22 | Add supplemental component test evidence SCE-001 (Item 026) and SCE-002 (Item 027); update Items 001 and 006 | Record component-level test evidence and platform limitations without qualifying PRIME | PROPOSED — PENDING PULL REQUEST REVIEW |
| 2026-12-22 | Correct titles, headers and status wording of Items 026 and 027; record publisher deviations from Item 002 | Meet Items 001 section 2 and 5 and Item 002 section 5 and 7; keep status text true after merge | PROPOSED — PENDING PULL REQUEST REVIEW |
| 2026-12-22 | Append detail records for CHG-013 to CHG-015 to Item 006 and correct the creator line in Items 026 and 027 | Meet the Item 006 section 1 record fields; remove an unsupported creator attribution; state that run manifests were partial | PROPOSED — PENDING PULL REQUEST REVIEW |
| 2026-12-22 | Append addendum to Item 006 correcting CHG-013 to CHG-015 records (commit reference, creator-line before/after, unverified reviewer statement, run manifest deviation) | Item 006 is append-only; complete the Item 006 section 1 fields and disclose that a later run wrote no manifest | PROPOSED — PENDING PULL REQUEST REVIEW |
| 2026-12-22 | Record owner acceptance of SCE-001 as supplemental component-level evidence only (Item 006 section 2.3; Item 026 appended record) | Owner decision in working session; no qualification, no P-item change | PROPOSED — PENDING PULL REQUEST REVIEW |
| 2026-12-22 | Correct four stale PENDING status lines for SCE-001 (Item 001 register; Item 026 header, owner acceptance line, bullet); append Item 006 section 2.4 | Stale labels contradicted the recorded acceptance | PROPOSED — PENDING PULL REQUEST REVIEW |
| 2026-12-22 | Correct Item 026 Document status line (SUBMITTED FOR OWNER REVIEW to OWNER ACCEPTED as component-level evidence only); append Item 006 section 2.5 | Stale label contradicted the recorded acceptance | PROPOSED — PENDING PULL REQUEST REVIEW |
| 2026-12-25 | Add Item 042 Termux run evidence; update Items 000, 001, 006 and 009 | Preserve the owner's 14/14 synthetic TEST_ONLY run and its exact limitations without claiming PRIME qualification | APPENDED FOR PULL REQUEST REVIEW |
| 2026-12-25 | Make the existing PRIME STEST Python harness cross-platform with OS confirmation/menu; correct the Windows bootstrap's stale next-number check | Make the existing semantic tester accessible on Windows, macOS, Linux and Termux without creating another numbered artefact | APPENDED FOR PULL REQUEST REVIEW |
| 2026-12-26 | Add Item 050 as the normal sequential cross-repository source-integration register; record a partial 13-repository/100-branch census and route candidate implementation to existing components 044–049 | Establish provenance and governed migration before importing selected source code; preserve existing architecture identities | GOVERNANCE_ONLY; SOURCE INVENTORY PARTIAL; CODE IMPORT NOT_STARTED; TESTS NOT_RUN |

## 6.1. Additional V2.1.0 aggregation clarification

On 2026-12-22 the run aggregation precedence was tightened: an unproven mandatory or triggered-conditional position yields SEALED_FAILED when close integrity passes; claim-scoped holds/failures yield SEALED_PARTIAL unless a higher-precedence condition applies. This prevents a mandatory execution gap from being reported as merely partial.

## 7. Evidence and limitations

OWNER-DIRECTED means the owner explicitly instructed the change. REPOSITORY-OBSERVED means the exact file or Git state was inspected. TESTED means the exact test ran and its output is retained.

NOT_TESTED, NOT_PROVED, BLOCKED, UNKNOWN and NOT_AVAILABLE are never PASS. A commit proves that Git stored a change; it does not prove that software works.

The local Windows working copy has not been inspected or changed in this repository operation. Item 025 has only had static review; its two-way synchronisation tests have not been executed. Do not claim that local automation or the controller is qualified.

**End of Item 000.**

- 2026-12-23 | Record PR #10's Create a merge commit at 2026-12-22 22:35:50 UTC (2026-12-23 00:35:50 SAST), merge commit `bf7ffbb53789d617764ccdef5af790547edd7e99`, and retained original commit chain; earlier draft/unmerged statements remain unchanged as historically true when written; evidence and qualification status remain unchanged (see Item 006 §2.6). | Preserve an accurate merge history without upgrading evidence or qualification | APPENDED FOR PULL REQUEST REVIEW


- 2026-12-23 — CHG-017: Expanded Items 007 and 008 so independent reviewers can challenge the whole PRIME design, identify faults, supply complete improved code and successor documents where appropriate, explain why changes are better, and provide reproducible test evidence. Reviewers cannot change the repository or make owner decisions.


- 2026-12-23 — CHG-018: Amended Item 008's Reviewer A record under the owner's APPROVE-008-AMEND instruction. Clarified that MSSV3-A v3.0.0-A is NOT_ACCEPTED by the owner while Part 1 findings remain PENDING; recorded the Item 007 executive-result vocabulary, the unnamed assessment attachment, and the PR #11/#12 ancestry and contents of commit fd65ef5209f54de48f80afe6bf3b9e5f30d1625f. Appended the matching explanation to Item 006. | Maintain an accurate, attributable review register without settling unverified Part 1 findings or unnamed assessment ratings | APPENDED FOR PULL REQUEST REVIEW


- 2026-12-23 — CHG-019: Appended Item 008 §10 recording the owner's acceptance of Reviewer A findings F001–F025 as recommendations for the next specification revision and as build design constraints; included the owner's technical notes on F001 ACT authorisation and F002 SEQUENCE allocation; appended the corresponding Item 006 §2.9 record. V2.0.0, V2.1.0, evidence and qualification status are unchanged; the findings remain unverified by a second party. | Preserve the owner's disposition without amending or ratifying a specification or upgrading evidence | APPENDED FOR NORMAL PULL REQUEST REVIEW


- 2026-12-23 — CHG-020: Added Item 002 §14 mandatory execution controls for Phase 2 TEST_ONLY Step A and Step B. Recorded the owner's statement that neither step has been run; separated authorisation and execution; required fail-closed source/Item 028 checks, temporary-only isolation, independent test results, retained manifests and raw outputs, and a separate publication boundary. This documentation change does not execute either step or qualify PRIME. | Prevent unapproved execution, repository contamination, guessed source state and unsupported PASS claims | OWNER-DIRECTED; DOCUMENTATION-ONLY; STEPS A/B NOT_RUN


- 2026-12-23 — CHG-021: Added repository-wide branch review and companion-record controls. Item 001 §8 now requires branch-aware allocation checks; Item 002 §15 requires remote branch inventory, recursive trees, relevant diffs/content, evidence-based branch disposition, a companion-record impact matrix, consistent logs/registers, full diff review and remote read-back; Items 007 and 008 make branch coverage part of independent-review completeness. The current change inspected all 18 non-main branch tips and untruncated recursive trees, but did not claim full content review of every divergent file. No branch content was merged or discarded; no numbered file was added. | Prevent branch-only work, collisions, missed dependencies and incomplete records; preserve evidence and make repository changes traceable | OWNER-DIRECTED; DOCUMENTATION-ONLY; BRANCH CONTENT REVIEW PARTIAL; SOFTWARE TESTS NOT_TESTED


- 2026-12-23 — Owner statement correction and local-drive recheck: the owner states that no approved Item 028 file exists anywhere and none was found on the owner's machine. Item 028 is a reserved identifier only for `028_SESSION_START_AND_STANDING_INSTRUCTIONS.md`; do not search for, recover, recreate or substitute a file. This supersedes earlier handover statements that an approved local Item 028 file exists. The owner also reports that the earlier backup attempt to `D:\BACKUP_GITS_20261223` failed because D: does not exist, and was superseded by a successful copy of `Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_` to `C:\BACKUPS\GITS_20261223` at 16:40, containing 12,582 files and 4,391 folders with zero reported failures; this is a single-disk copy. The owner reports two items remain local-only: `_D_I_F_F_S_C_O_P_E_` (no remote) and the `work/axiomprime/local-evidence-import-…` worktree (3 modified and 2 untracked files). The owner reports no cleanup, move, deletion or Git operation has been performed against those local items as part of this recheck. These local facts are owner-reported and have not been independently verified by this repository documentation change. | Preserve the corrected reservation state and current local preservation/backup facts without implying independent inspection or changing local assets | OWNER STATEMENT; APPEND-ONLY; DOCUMENTATION RECORD ONLY; LOCAL STATE NOT_INDEPENDENTLY_VERIFIED
## Change history entry 2026-12-23
Item 012 (field-to-engine matrix image) is now held in Git at evidence/item_012/ by OWNER OVERRIDE on 2026-12-23. Image 012_MATRIX_IMAGE.png, SHA-256 aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2, 191825 bytes, 2048x716, verified on the PC after copy from the owner's phone. Transcription SHA-256 318df05b0edd420b52c2f58976fe085f9cf144fab929b52a17378c53eebabf9e (derived, not authoritative). Script 029 (PROVISIONAL - OWNER AUTHORISED). Item 028 and PR #16 not touched.


- 2026-12-25 — CHG-023: Added PRIME STEST v1.0.0 as a TEST_ONLY package on `work/prime-stest-suite-v1-20261225`, branched from main commit `ba9c222408260618e626bd505e717427e04a34d3`. Preserved the earlier unresolved provisional Script 029 identity and allocated 030–037 to the STEST bootstrap, Python harness, catalogue, independent receipt verifier, README, unit tests, fixture adapters and opt-in HTTP adapter. Updated Items 001, 000, 006 and 009 together. The catalogue contains 57 recoverable specifications, 163 inputs and 390 checks across 14 goals; the source claim of 59 files remains a discrepancy. Local harness validation/unit/self-tests passed within stated scope; PowerShell execution and a live PRIME adapter run remain NOT_TESTED. L-1 process termination, L-2 TCP loopback streaming and L-3 structured proposition checks passed only within bounded test scopes. External AI reliability, defect-class exhaustiveness, authenticity, a regression baseline and production PRIME qualification remain NOT_PROVED/BLOCKED as applicable. Items 002, 005, 007, 008, 012, 013 and 028 were not modified; no change was made to main.

 
- 2026-12-25 — CHG-024: Corrected the 036 fixture adapter's parent-call attribution from bootstrap 030 to Python harness 031, matching the actual invocation/import contract. Updated the registered 036 source blob and preserved the prior commit in branch history. This is a documentation/header and source-synchronisation correction; the fixture remains TEST_ONLY. No change to Item 005, production data, Item 028, or main. Existing local unit and self-test results cover the same fixture implementation; the header-only correction was not separately runtime-tested. Remote read-back is required before this entry is considered synced.


- 2026-12-25 — CHG-025: Recorded the subsequent merge of PRIME STEST v1.0.0 PR #18 into main. Merge commit: `95ce4e517d44154c7bf0fbaac0a9e5be67fd2e2a`; feature branch `work/prime-stest-suite-v1-20261225` remains present and was fast-forwarded to the merge commit. The earlier CHG-023 statements that main was unchanged and the PR was unmerged describe the state when CHG-023 was written; this addendum records the later event. The STEST package remains TEST_ONLY and does not qualify the PRIME production runtime.


- 2026-12-25 — CHG-026: Added Item 038–041 as a separate PRIME v7.0.1 TEST_ONLY replacement suite on `work/prime-stest-suite-v1-20261225`. The owner authorised source-authored replacements where the supplied v7.0.1 package referred to prior chat responses or missing exact JSON source. The new suite is self-contained (038), declares 14 finite synthetic cases (039), independently checks receipt structure/digests (040), and documents Git instructions, run commands and non-claims (041). Existing PRIME STEST files 030–037 are preserved. This addition does not modify Item 005, implement production PRIME dispatch, or qualify a live runtime. Source execution by the owner remains NOT_TESTED.


- 2026-12-25 — CHG-027: Recorded the owner-supplied Android Termux execution of the PRIME v7.0.1 TEST_ONLY replacement suite. The retained local run summary reports 14/14 synthetic cases PASS, 0 failed, a separate receipt verifier reporting 14 verified and zero errors, and a bounded process-timeout probe that sent SIGTERM and reaped the child without SIGKILL. Added Item 042 and updated Items 001, 006 and 009. The raw run directory remains on the owner's Android device; Item 042 transcribes the supplied results and identifies the local evidence path. The run does not execute a live PRIME adapter, recover the original 14 JSON specifications, authenticate receipts, or qualify production PRIME. Item 005, Item 028, provisional Item 029 and main were not changed.


- 2026-12-25 — CHG-027 publication follow-up: recorded the first evidence-document commit `0f2d50ec10ea3679745f724c23c678abb33aae2a`, the subsequent Item 009 clarification / PR description commit `cd6b493dc8ee11371a9829b6d3c2c86bb67faab0`, and GitHub read-back of Items 000, 001, 006, 009 and 042. PR #20 remains OPEN / DRAFT / NOT MERGED. This follow-up records repository publication only; the raw Termux evidence remains on the owner's device.


- 2026-12-25 — CHG-029: Added Item 002 §17, a mandatory Windows Python project/file creation, environment selection, execution, validation, evidence and owner↔AI review procedure. The procedure separates declaration, authority, discovery, design, creation, Python environment, static checks, tests, evidence, independent verification and Git publication. It defines explicit lifecycle/result states and requires raw run evidence. It adds a specific Windows validation profile for the existing PRIME v7.0.1 TEST_ONLY package without changing or upgrading its recorded evidence or production qualification. | Make routine Windows Python work reproducible, bounded, authorised and verifiable; prevent ambiguous interpreter selection, hidden side effects, unsupported PASS claims and AI/local-execution confusion | OWNER-DIRECTED; RULES UPDATE; NO WINDOWS PYTHON OR PRIME RUNTIME TEST WAS EXECUTED BY THIS DOCUMENTATION CHANGE


- 2026-12-25 — CHG-030: Updated the existing PRIME STEST package for cross-platform use. Item 031 now detects Windows, macOS, Linux, Android and Android / Termux, displays the detected operating system, asks the operator to confirm or select a display profile, and opens a generic menu when launched without command arguments in an interactive terminal. The selected profile is display-only and does not emulate an OS. The existing direct CLI remains available; run manifests record the actual detected host. Item 035 adds platform-detection and selection tests; Item 034 documents all launch paths; Item 002 §17.16 establishes the cross-platform rules; Item 030 reads the current next-number value from Item 001 rather than relying on the stale value 038. An automated GitHub Actions matrix was added for Windows, macOS and Linux. No new numbered file was created; Item 001 and Item 005 are unchanged. Windows, macOS and Linux automated validation and actual Termux validation must be reported from their own execution evidence, not inferred from the source update. | Provide one standard-library Python tester across target operating systems, with a clear first-launch menu and no new numbered launcher | OWNER-DIRECTED; APPENDED FOR PULL REQUEST REVIEW |


- 2026-12-25 — CHG-030 evidence addendum: GitHub Actions run `51736476632` on commit `633b1daf87806ab842269a25fad0f6074c7a91e1` completed SUCCESS on Windows, macOS and Linux. Each platform ran 51 unit/contract tests and passed strict catalogue/architecture validation and the bounded harness self-test; nine negative controls were caught, 15 receipts independently hash-checked with zero verifier problems, and L-1/L-2/L-3 passed within their declared local/finite scopes. The Windows PowerShell 5.1 parser/register preflight also passed. Per-platform evidence archives were uploaded. Item 031 Android / Termux execution and a live PRIME adapter run remain NOT_TESTED; production qualification is unchanged. PR #20 remains OPEN / DRAFT / NOT MERGED. | Preserve the completed multi-OS validation evidence without overstating semantic or production coverage | CHG-030 EVIDENCE RECORDED; REVIEW PENDING |


- 2026-12-25 — CHG-031: Added Item 001 master control index with software, permanent branch and evidence registers; mandatory AI/code-maker rules in Item 002 §18; repository PR change-control workflow; durable CI logs and change manifest; and STEST clone/launch instructions. Corrected Item 001's distinction between mainline STEST files and PR #20 candidates. No new numbered file; next remains 043; Items 028/029 untouched. Main unchanged; PR #20 remains open pending review. | Make code creation, evidence, records and branch ownership traceable | CHG-031 DOCUMENTATION UPDATE; TERMUX ITEM 031 NOT_TESTED; PRODUCTION NOT_QUALIFIED


- 2026-12-25 — CHG-031 validation addendum: The updated PR head `f4eacd20c4a60f92e0016c93e99c22bec7873dfc` passed the new repository change-control workflow (run 51777768632) and the PRIME STEST cross-platform workflow (run 51777768630). The manifest path set exactly matched the 21-file PR diff. The cross-platform matrix passed again on the updated branch head. Item 031 Termux execution remains NOT_TESTED. | Verify the new repository-level change declaration and rerun STEST after governance/documentation changes | CHANGE_CONTROL PASS; STEST CI PASS; TERMUX NOT_TESTED


- 2026-12-25 — CHG-032: Added a proposed project-package model so the main register can show one concise entry per managed software component while each component keeps a granular internal register for files, defects, root causes, troubleshooting, enhancements, compatibility, evidence and future work. Added mandatory forward-learning and automated run-route rules. Consolidated PRIME-STEST and its related v7.0.1 synthetic-control track under one main project entry without renumbering Items 030–042. Owner review/ratification required before any numbering migration. | Preserve future maintenance knowledge and simplify project navigation without losing legacy traceability | DOCUMENTATION/REGISTER CHANGE; PROPOSED MODEL; NO LEGACY RENUMBERING


- 2026-12-25 — CHG-033: Corrected repository change-control manifest selection after CI exposed a false assumption that each PR contains exactly one change manifest. Added FND-001 to the PRIME-STEST project register with reproduction, cause, evidence, mitigation and regression requirement. The workflow now requires exactly one explicit `pr_manifest=true` record and permits other retained historical manifests. | Make repository governance automation support multi-change project history without discarding records | FIX IMPLEMENTED; REGRESSION CI PENDING


- 2026-12-25 — CHG-033 validation: the corrected manifest-selection workflow passed run 51779048537; the updated STEST matrix passed on Ubuntu, Windows and macOS in run 51779048524. FND-001 is resolved with regression evidence and remains retained as a reusable engineering lesson. | Verify the multi-manifest correction and rerun project checks | CHANGE_CONTROL PASS; CROSS_PLATFORM 3/3 PASS


- 2026-12-25 — CHG-034: Consolidated the STEST and both Phase 2 branch histories into one canonical integration branch. The merge commit has the STEST, Phase 2 r2 and earlier Phase 2 branch histories as parents; newer STEST versions of shared files were restored after the Phase 2 overlay. Allocated Item 043 for the nine owner-supplied architecture requirements and external AI review prompt. Item 005 receives V2.1.0 candidate amendments; Item 001 becomes the sole project/file/branch/evidence master register and the separate PRIME-STEST project-register file is retired after migration of its contents. Main is not yet updated; external review is NOT_SENT; Phase 2 regression tests remain NOT_RUN and Step B remains BLOCKED. | Stop parallel branch/register drift and integrate the requirements into the existing architecture and governing documents | OWNER-DIRECTED; CONSOLIDATION BRANCH; DOCUMENTATION CANDIDATE; TESTS NOT_RUN; PRODUCTION STATUS UNCHANGED


- 2026-12-25 — CHG-034 PR publication: opened consolidated PR #21 from work/axiomprime/project-consolidation-item-043-20261225 to main. The head at creation was 82e63260f70f9358d0eb96609c7090c8b0604877; the change manifest declared 37 paths and exactly matched the main-to-head comparison. Repository change-control run 51832313235 and PRIME STEST cross-platform run 51832313250 were IN_PROGRESS at this update. PR #20 remains open/draft until the consolidated PR is merged, after which it can be closed as superseded. No main merge or production qualification is claimed. | Publish one consolidated review path instead of parallel overlapping PRs | PR #21 OPEN; CI IN_PROGRESS; MAIN NOT MERGED


- 2026-12-25 — CHG-034 merge: consolidated PR #21 merged into main by merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b. GitHub also reports PR #20 merged as an ancestor at 125d2d223a6dde2856c13b9f8cadde4b24d5b043. Main read-back verified 188 tree entries, truncated=false; Item 043 present; Phase 2 source present; separate PRIME-STEST project-register JSON absent. Item 001 is the sole master register and main is the canonical integration branch. The source work branches remain retained for audit. Phase 2 tests remain NOT_RUN, Step B BLOCKED, external AI review NOT_SENT and production NOT_QUALIFIED. | Publish the integrated branch histories and architecture requirements to the canonical repository branch | MERGED; MAIN READBACK VERIFIED; TEST/PRODUCTION STATUS UNCHANGED


## Owner-directed AXIOM architecture and branch restructure — 2026-12-26

The owner directed that Axi0mPr1me be organised around the actual PRIME architecture, capabilities, modes, engines, ARC ORC lifecycle, implementation phases and related source material—not around the old 01–30 ACTION collection-folder numbers or arbitrary 050–056 side-project slots.

The numbered governance front matter remains at the beginning: Item 001 is the sole master register; Item 002 is the single general operating/code/Git instruction authority; Item 005 is the normative MSSV. Item 005 V2.0.0 remains the operative owner-ratified baseline on main. MSSV successor work is designated for a dedicated spec/mssv-next branch; no candidate changes the main baseline until owner ratification and reviewed merge.

The global main-level number sequence continues from 044. The owner allocated 044–049 to six functional Axi0mPr1me component branches: PRIME runtime core; ARC ORC orchestrator; semantic tester/qualification; evidence/trust/security; data/memory/provenance; and input/reasoning/workbench. Each branch may use its own NNN.NN item sequence and subordinate NNN.00 index. The exact MSSV coverage is mapped in Item 001 §13.8. No special 050–056 allocation block is authorised.

Implementation follows Item 005 §23 Phases 1–9 in order. Phase branches are short-lived, sequential delivery branches and are created only when the phase is active and a non-empty deliverable is ready. The older broader programme mobilisation/forensic/research plan is retained as historical planning lineage and is not substituted for the normative MSSV phase sequence. A read-only archive/source-corpus branch is designated for verified source preservation when a non-empty archive package is ready.

The seven previously created project/* branches for 10-PRIME, 10-PRIME-39, ACTION, M2M, PCO, COG2 and DRME are to be left intact as separate source-lineage snapshots. Their earlier 050–056 labels were an incorrect assistant allocation and are not Axi0mPr1me main-level project identities. No source folder, branch or external repository is removed or modified by this decision.

The owner also supplied a local Phase 2 evidence-path inventory under Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e_\axiom_evidence. The named cross-process initialisation results, stress scripts, process-round records, baseline/concurrent-writer outputs, logger/pytest diagnostics, patches and patched/pristine snapshots are classified as Phase 2 record/ledger evidence. Their bytes were not accessible to this Git review and remain NOT_IMPORTED/NOT_HASHED/NOT_REVIEWED. They must be preserved and handled under the Phase 2 workstream, not a generic evidence bucket.

No Item 005 architecture content, runtime source code, local Z: data, external repository or production environment was changed by this governance decision.

2026-12-26 branch setup receipt: created spec/mssv-next, phase/02-record-ledger and archive/source-corpus from the verified main baseline 508d371c808d37c90f77245de287e1f0b7c8fa3d. All three refs initially point to that same commit. The specification branch has no successor edit yet; the Phase 2 branch preserves the existing phase2-testonly and docs/phase2 baseline while owner-supplied local evidence remains NOT_IMPORTED/NOT_HASHED; the archive branch is only a preservation baseline and its inventory remains incomplete. No file was deleted, moved or rewritten by creating these refs.

- 2026-12-26 — CHG-037: Activated the existing `phase/02-record-ledger` delivery branch. The ref was fast-forwarded non-destructively from `e8d162b2b29a004c86616d4176e54c9268a7d933` to the live `main` head `2642eb61b8599bfcfff69d2db7953f4c8bb52301`; compare evidence showed zero branch-only commits and two commits behind. Added a Windows/Linux GitHub Actions workflow for the existing Phase 2 TEST_ONLY package, a hash-locked wheel requirements file, and an exact pytest development pin. Workflow copies tracked package files and creates its virtual environment under the ephemeral runner's temporary directory; the source checkout is not used as a test working directory. This is Phase 2 test automation, not Phase 2 completion. The local Step B guard remains BLOCKED by its separate Item 028 precondition; Item 028 remains RESERVED — NOT CREATED. The current record/SQLite source remains TEST_ONLY and does not yet implement the ARC event/hash-chain part of Item 005 §23.1. CI result: PENDING at publication.

- 2026-12-26 — CHG-037 first CI execution: GitHub Actions run `51998201370` executed the Phase 2 TEST_ONLY candidate on Windows Server 2022 and Ubuntu 24.04 with Python 3.11.9. Hash-locked dependency installation and `pip check` passed on both runners. The pytest suite reported 16 passed and 1 failed on each OS; both failures were the same assertion in `test_metadata_time_bound_into_identity`. The test compared two records with different assigned SEQUENCE values even though SEQUENCE is part of the ten-field content hash. The implementation was not changed; the test is being corrected to hold the exact record constant while varying only metadata. The TEST_ONLY self-check and temporary SQLite demo passed on both runners. Test result remains FAIL/PARTIAL pending the corrected rerun; no production qualification is claimed.

- 2026-12-26 — CHG-037 corrected Phase 2 TEST_ONLY run: after the first run exposed an invalid test assertion comparing records with different assigned SEQUENCE values, the test was corrected to hold one committed ten-field record constant and vary only external metadata. No ledger implementation algorithm changed. GitHub Actions run `51998575248` completed SUCCESS on Windows Server 2022 and Ubuntu 24.04 using Python 3.11.9. Both platforms passed all 17 tests, hash-locked dependency installation and `pip check`, TEST_ONLY self-check and temporary SQLite demo/read-back. The temporary database was deleted on exit. The package remains TEST_ONLY; durable ARC event/hash-chain implementation, owner-local Step B, local Phase 2 evidence import and production qualification remain outstanding.

- 2026-12-26 — CHG-037 hardened workflow rerun: after pinning checkout v7.0.1, setup-python v7.1.0 and upload-artifact v7.0.2 to immutable commit SHAs and setting `persist-credentials: false`, GitHub Actions run `51999390697` completed SUCCESS on Windows Server 2022 and Ubuntu 24.04. Both environments passed all 17 tests, dependency install and `pip check`, TEST_ONLY self-check and temporary SQLite demo/read-back. The logs show the exact pinned action commit SHAs were used and no Node 20 deprecation warning. Artifacts were uploaded for both platforms. This validates the hardened workflow on the same TEST_ONLY code; production qualification remains NOT_QUALIFIED.

- 2026-12-26 — CHG-037 governance-header alignment: added the exact machine-readable Item 005 traceability marker names required by the repository pull-request validator to the Phase 2 TEST_ONLY test module. This is metadata-only; no test assertion or ledger implementation changed. A new PR validation/Phase 2 CI run is required on the final branch head.

- 2026-12-26 — CHG-037 PR check correction: repository change-control run `52000117869` found that the workflow runner fetches remote branches as `origin/main` and does not create a local `main` ref. The source-ref lookup therefore failed even though the declared Item 005 blob SHA was correct. CHG-037 now cites `origin/main` consistently in the manifest and machine-readable test header. This is a traceability-reference correction only; the test logic and ledger implementation are unchanged. PR checks must rerun.



- 2026-12-27 — CHG-038: Added Item 050 as the normal sequential main-level source-integration and migration register. Updated Item 001 with the canonical file entry and next number 051, and Item 006 with the change record. The document records a partial 13-repository/100-branch source census and routes future implementation to existing components 044–049. No source runtime was imported or executed; no migration, runtime test, independent review or production qualification is claimed. The earlier draft PR changes to Items 000/001/006 were not merged wholesale; only these minimal companion updates were applied. The seven historical project/* source snapshots remain untouched.


- 2026-12-27 — CHG-036 component branch read-back: verified six existing refs `project/prime-runtime-core`, `project/arc-orchestrator`, `project/semantic-tester`, `project/evidence-trust-security`, `project/data-memory-provenance` and `project/input-reasoning-workbench`. Each recursive tree was complete and contained exactly its three branch-local starter documents. Item 001 was corrected from `ALLOCATED; NOT_CREATED` to the observed created state and now records exact branch heads. No runtime source was imported or executed; implementation and tests remain NOT_STARTED / NOT_RUN. PR #23's useful governance state is reconciled; stale branch-era register values were not copied over Item 050 or next number 051.


- 2026-12-26 — CHG-039: Appended publication reconciliation records CHG-020-A and CHG-021-A to Item 006. GitHub read-back confirms PR #14 merged at `271ebfe8d6bc235538ab0b4862968abf146517d7` and PR #15 merged at `be0ad1f60b5ee3de260d709540b82631a6538d41`; both merge commits are ancestors of current main. The exact PR changed-file lists match the addenda. Read-back result recorded as PASS. The original CHG-020 and CHG-021 entries, including their historical `Commit: PENDING` fields, remain unchanged; only those fields are superseded by the append-only addenda. Item 001 has a register-maintenance note because repository change-control requires it when numbered history files change; no identity, filename, path or allocation was changed and the complete register remains unchanged. The first PR check required this companion note; a corrected run is pending. No Step A or Step B execution is claimed, and no test/capability/qualification status changes. CHG-039 is documentation-only and awaits its own PR publication.

- 2026-12-26 — CHG-039 change-control validation: the first PR workflow run `52007273377` failed because the repository validator requires Item 001 whenever existing numbered root files 000/006 change. The second run `52007498774` then identified that Item 001 must record the exact PR branch name. Item 001 §8 now records the branch and base commit and confirms no register allocation changed. Final repository change-control run `52007547936` on PR head `3ebb1e5585c58496a39128589460471a610bdb8e` completed SUCCESS. The exact four-file diff matches the CHG-039 manifest; no software test was run and the PR remains open pending owner review.


- 2026-12-27 — CHG-040: Added the Phase 1 application skeleton to the active Phase 1 delivery branch. The local Windows evidence reports 40/40 pytest checks on the pre-hardening source version (exit 0; log SHA-256 `6CE8ACC02E0D304CF0987EC5A4709EB8667B6DACAC829366CE9F2E14251C5607`). Profile isolation was then hardened to reject unreadable directories and markers and to inspect all descendant directories without a fixed depth cutoff. Three regression tests were added; four targeted local checks of the hardened guard passed. The complete pytest suite has NOT_RUN on the hardened revision. Phase 1 exit gate remains NOT_QUALIFIED; production is NOT_AUTHORISED.


- 2026-12-27 — CHG-040 publication: PR #31 (Phase 1 application skeleton) merged into `main` via merge commit `023b466fcc62334ba76d40814bdcfae43c89065f`. Repository change-control run `52116812778` on final PR head `c0db4d72a3d7916b6e5d93666fd826a1acfe3421` completed SUCCESS; the 18 declared paths matched the PR diff. Profile isolation had been hardened to fail closed on unreadable markers/directories and to inspect all descendants. Four targeted local checks passed; the full updated pytest suite remains NOT_RUN. Phase 1 remains NOT_QUALIFIED; production remains NOT_AUTHORISED.

- 2026-12-27 — CHG-041: Consolidated PRIME menu architecture, query routing, project-menu boundaries and menu-to-MSSV2 mapping into new Item 051. Updated Item 001 numbering/register and branch record; aligned Item 002 cross-platform/menu operating rules; clarified Item 034 as the STEST-specific instructions; preserved Item 031 unchanged as the existing STEST assessment interface; reduced duplicate menu specifications in Item 050 to references to Item 051. Item 005 V2.0.0 remains unchanged. No runtime/menu implementation was created or tested; PRIME-wide routing and project menus remain NOT_PROVED. Working branch: work/axiomprime/051-prime-menu-standard-20261227; base main: 2b9f9ecdfe31c43b29eac4d4de1c981d4a54f604. Publication pending review.

- 2026-12-27 — CHG-041 PR validation: repository change-control run 52160474842 completed SUCCESS on validation commit 4ae2a40d7ed4d4ebbc6aa18b3aba8209bfad10ab with the exact eight-path PR manifest. PRIME STEST cross-platform run 52160474777 completed SUCCESS on the same commit across Ubuntu, macOS and Windows; catalogue/architecture validation, unit/platform-menu tests and bounded harness self-test passed on all three jobs. This validates the existing STEST package on that commit, not the proposed PRIME-wide Item 051 router. PR #32 remains OPEN / NOT MERGED.


- 2026-12-27 — CHG-042: Add workflow-level concurrency to Repository change-control so a newer run on the same workflow/ref cancels the older in-progress run. This limits redundant PR validation runs; it does not cancel runs from other workflow names or different refs. Validation is recorded in the CHG-042 manifest and final PR-head Actions results. No runtime code or PRIME qualification status changes.


- 2026-12-27 — CHG-043: Reconciled stale register and consolidation statements against live GitHub metadata after PR #32 and PR #33 merged. Corrected Item 051 to MAIN, updated component 044–049 states from NOT_CREATED to the observed three-file starter state, recorded PR #29 as closed without merge, and corrected the Item 051 branch/PR record. Reclassified `CONSOLIDATION_STATUS.md` as a historical partial-migration snapshot rather than live status. No runtime source, source repository, branch ref, Item 005 requirement or qualification result was changed. Main branch protection remains unconfigured/unverified; no passing status was fabricated.


- 2026-12-27 — CHG-044: Record the completed owner-authorised GitHub root cleanup from PR #36. Eight unrelated project/archive folders were removed from `main`; `_A_C_T_I_O_N_` was retained. PR #36 merged as `193ac4b5f0c74d31cc0027120cc04d859213cb51`. The original PR's repository change-control check failed because its diff had no `pr_manifest=true` declaration. This follow-up records the historical change and its limitation; it does not retroactively convert the failed original check into PASS. The eight paths were independently checked absent from `main`, and `_A_C_T_I_O_N_` was confirmed present. Local copies were not accessed or changed.


- 2026-12-27 — CHG-045: Extend existing Item 051 with the AXIOM Control Centre (ACC) cross-system control-plane and complete menu specification. Consolidate the ACC 00–19 menu, menu-layer ownership, DAGRE operation-specific gates, owner-bound one-time authorisation requirements, evidence/status vocabulary, controlled submissions, two-way verification, conditional immediate synchronisation/merge, audit requirements and negative-test criteria. Add common menu/CLI/API/direct-handler controls to Item 002 and cross-reference Item 050. No new main-level document number was allocated. Existing Item 031 and AXIOM OS functionality are explicitly preserved. The actual AXIOM OS and repository menu source files remain unidentified; runtime implementation, integration tests and security qualification are not claimed. Historical PR #29/PR #25 handovers were reconciled against later Item 001/main records and are treated as superseded snapshots.
