# 001_NUMBERING_AND_NAMING_STANDARD

**Item:** 001  
**Purpose:** Sole authority for permanent file numbers, names, paths and the complete repository register.  
**Effective revision:** 2026-12-22

## 1. One sequence

Every managed file has one three-digit number. Numbered files live at repository root unless a technical need is recorded here. Container folders do not receive numbers. Number 000 is reserved for project history; ordinary allocation starts at 001.

## 2. Filename format

Use NNN_PURPOSE_ACRONYM.EXT. For a file tied to a master specification, use NNN_PURPOSE_MSSVn.EXT.

Rules: exactly three digits; one underscore; clear purpose immediately after the number; uppercase words separated by underscores; acronym/version after the purpose; correct extension. The filename, document title, header and register must agree.

Examples:
- 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md
- 004_FINDINGS_PROMPTING_MSSV2.md
- 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
- 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1

## 3. Permanent identity

A number identifies one managed item. Do not reuse retired numbers by default. An owner may explicitly authorise a structural reallocation. If so, record the former identity and reason in Items 000 and 006, update every reference, preserve former content in Git history or a registered historical file, and update this register in the same change.

The owner explicitly authorised the 2026-12-22 reallocation recorded in Items 000 and 006. This is not standing permission for future reuse.

## 4. Allocation

Before creating a file:
1. Read this register from the target branch.
2. Read the actual Git tree.
3. Identify the next unallocated number.
4. Check retired, external and reserved identities.
5. Reserve the number.
6. Create the file with its complete header.
7. Update Items 000 and 006.
8. Update all references.
9. Validate names, paths and content.
10. Commit to a working branch, push and read back the remote commit and files.

Allocation is serial. If the register or Git state cannot be read, stop. Never guess.

## 5. Header

Every managed text/source file uses the header in Item 002. It must distinguish actual local path, actual Git path, intended path, source/origin, parent generator, child files, creation date and version. Use NOT_AVAILABLE or NOT_VERIFIED for unknown facts. Never invent a path or origin.

## 6. Complete register

| No. | Canonical filename / identity | Purpose | Status |
|---:|---|---|---|
| 000 | 000_PROJECT_HISTORY.md | History and reasons | ACTIVE |
| 001 | 001_NUMBERING_AND_NAMING_STANDARD.md | Sole register and naming rules | ACTIVE |
| 002 | 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md | Project file/script/local/Git rules | ACTIVE — NON-NEGOTIABLE |
| 003 | 003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md | V1.0.1 predecessor | HISTORICAL |
| 004 | 004_FINDINGS_PROMPTING_MSSV2.md | Findings that prompted V2 | HISTORICAL RATIONALE |
| 005 | 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md | V2 system specification | V2.0.0 RATIFIED; V2.1.0 CANDIDATE |
| 006 | 006_CHANGE_AND_WHY_REGISTER.md | Change reasons and dispositions | ACTIVE |
| 007 | 007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS.md | Reviewer instructions | ACTIVE |
| 008 | 008_INDEPENDENT_REVIEW_REGISTER.md | Review submissions and decisions | ACTIVE |
| 009 | 009_SYSTEM_COMPLETION_AND_CAPABILITY_ASSESSMENT.md | Deterministic assessment | ACTIVE |
| 010 | 010_OTHER_PROJECTS_REVIEW.md | Other-project research | INFORMATIVE |
| 011 | Retired | Former integration package | RETIRED — RESERVED |
| 012 | External source image | Field-to-engine matrix source | IN GIT — owner override 2026-12-23 (see evidence/item_012/) |
| 013 | 013_SOURCE_IMAGE_PROVENANCE.md | Item 012 provenance | ACTIVE |
| 014 | 014_EXECUTION_AND_GIT_PROCEDURE.md | Former operating procedure, merged into 002 | RETIRED |
| 015 | Retired | Former tools container identity | RETIRED |
| 016 | 016_TOOLS_LOCATION_AND_PURPOSE.md | Former tools guide, merged into 002 | RETIRED |
| 017 | Retired | Former history container identity | RETIRED |
| 018 | 018_MASTER_SYSTEM_SPECIFICATION_MSSV0.md | Historical V0 master | HISTORICAL |
| 019 | 019_MASTER_SYSTEM_SPECIFICATION_PREDECESSOR_MSSV1.md | Historical V1.0.0 master | HISTORICAL |
| 020 | 020_ARCHITECTURE_DRAFT_ORIGINAL.md | Original architecture draft | HISTORICAL |
| 021 | 021_ARCHITECTURE_DRAFT_CORRECTED.md | Corrected architecture draft | HISTORICAL |
| 022 | 022_GIT_CORRECTION_REVIEW_2026_12_20.md | Historical Git review | HISTORICAL |
| 023 | 023_INDEPENDENT_REVIEW_S2_MSSV1.md | Historical S2 source | HISTORICAL |
| 024 | 024_INDEPENDENT_REVIEW_S4_MSSV1.md | Historical S4 source | HISTORICAL |
| 025 | 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 | Shared Git controller | PRESENT — NOT QUALIFIED |
| 026 | 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md | Supplemental component test evidence SCE-001 | PRESENT — OWNER ACCEPTED AS COMPONENT-LEVEL EVIDENCE ONLY (2026-12-22); NOT QUALIFIED |
| 027 | 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md | Supplemental component test evidence SCE-002 | PRESENT — COMPONENT-LEVEL EVIDENCE ONLY; NOT QUALIFIED |
| 028 | 028_SESSION_START_AND_STANDING_INSTRUCTIONS.md | Standing-instructions document | RESERVED — NOT CREATED; NO APPROVED FILE EXISTS (OWNER STATEMENT, 2026-12-23) |
| 029 | Provisional owner-authorised Script 029 identity for Item 012 image work; canonical filename and exact purpose NOT_RECONCILED | RESERVED — PROVISIONAL; NOT CREATED; retain pending owner disposition |
| 030 | 030_PRIME_STEST_SUITE_BOOTSTRAP.ps1 | PowerShell 5.1 preflight, self-test, target-run and evidence bootstrap | MAIN v1.0.0; PR #20 candidate v1.0.1; TEST_ONLY |
| 031 | 031_PRIME_STEST_SUITE_MSSV2.py | Python STEST catalogue validator, architecture checks, adapter runner and bounded assurance tests | MAIN v1.0.0; PR #20 candidate v1.1.0; TEST_ONLY |
| 032 | 032_PRIME_STEST_CATALOGUE_MSSV2.json | Source-derived reasoning test catalogue | MAIN v1.0.0; unchanged on PR #20; TEST_ONLY |
| 033 | 033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py | Separately implemented receipt structure and hash verifier | MAIN v1.0.1; unchanged on PR #20; hash integrity only |
| 034 | 034_PRIME_STEST_SUITE_README_MSSV2.md | Installation, execution, evidence and limitation documentation | MAIN v1.0.0; PR #20 candidate v1.2.0; TEST_ONLY |
| 035 | 035_PRIME_STEST_UNIT_TESTS_MSSV2.py | Standard-library unit and contract tests | MAIN v1.0.0; PR #20 candidate v1.1.0; TEST_ONLY |
| 036 | 036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py | Deliberately simple positive and negative TEST_ONLY adapters | MAIN v1.0.0; unchanged on PR #20; TEST_ONLY |
| 037 | 037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py | Opt-in HTTP adapter template; no live endpoint assumed | MAIN v1.0.0; unchanged on PR #20; TEST_ONLY |
| 038 | 038_PRIME_V7_0_1_TEST_SUITE.py | Self-contained source-authored v7.0.1 synthetic TEST_ONLY runner | PR #20 branch-only; TEST_ONLY; not merged to main |
| 039 | 039_PRIME_V7_0_1_TEST_CATALOGUE.json | Fourteen finite synthetic replacement test cases | PR #20 branch-only; TEST_ONLY; not merged to main |
| 040 | 040_PRIME_V7_0_1_RECEIPT_VERIFIER.py | Separate read-only JSONL receipt structure/digest verifier | PR #20 branch-only; TEST_ONLY; not merged to main |
| 041 | 041_PRIME_V7_0_1_TEST_SUITE_README.md | Git instructions, run commands, provenance and non-claims | PR #20 branch-only; TEST_ONLY; not merged to main |
| 042 | 042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md | Owner-supplied Android Termux run evidence for 14 synthetic PRIME v7.0.1 TEST_ONLY controls | PR #20 branch-only; owner-supplied evidence; not production qualification |

**Next available number:** 043. Item 028 remains reserved and not created. Item 029 remains a separate provisional owner-authorised identity; it has not been reused or reconstructed. Recheck the register and complete Git tree before every allocation.

## 7. Flat repository

Keep numbered files at repository root so the repository sorts in numerical order. Use a folder only when a runtime or product architecture requires it and record the reason.

## 8. Register maintenance

Every register change must have a matching Item 000 history entry and Item 006 reason record in the same controlled change.

Branch-aware register check: before every allocation or identity change, inspect the target branch and every remote branch tip and recursive tree. Check branch-specific additions, removals, renames, reserved numbers and same-purpose candidates. A number or filename collision on any live or unresolved branch must be investigated before allocation. Record the branch and commit evidence and the disposition of relevant conflicts in Item 006. Do not treat an old branch's lower next-number value as current authority; the target branch's register governs allocation after branch conflicts are resolved. Never silently merge, cherry-pick, delete or discard branch content.


**End of Item 001.**


## 9. Allocation record — 2026-12-25

The base-commit records in Items 000 and 013 already refer to an owner-authorised but provisional Script 029 associated with Item 012 image work. No canonical filename for that script was present in Item 001 and no such file was present in the inspected base Git tree. To avoid overwriting or silently reallocating that unresolved identity, 029 is explicitly retained as RESERVED — PROVISIONAL; NOT CREATED. The PRIME STEST package therefore uses 030–037. This record does not create, search for, recover or modify Item 028, Item 012 or Item 013.

The 030–037 files are test-only harness and supporting artefacts. Their presence does not qualify the PRIME runtime. The allocation was checked against the inspected main tree at `ba9c222408260618e626bd505e717427e04a34d3`; the working branch is `work/prime-stest-suite-v1-20261225`.


## 10. Allocation record — 2026-12-25 — PRIME v7.0.1 replacement suite

Numbers 038–041 were allocated serially on the target branch after rechecking the complete tree and all three visible remote branch tips. All three branch tips were at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; the recursive tree was complete. Existing 030–037 files were preserved. The new files are a source-authored replacement suite, not recovered originals. The 039 catalogue contains 14 synthetic cases, not the missing original JSON specifications. Item 028 and provisional Item 029 remain untouched. The next available number is 042.


## 11. Allocation record — 2026-12-25 — PRIME v7.0.1 Termux run evidence

Item 042 is allocated to `042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md`. Before allocation, the complete target-branch tree at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7` was inspected (172 entries; recursive tree not truncated), and all visible remote branches were enumerated with pagination exhausted: `main` at `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; `work/prime-stest-merge-record-20261225` at the same commit; and `work/prime-stest-suite-v1-20261225` at `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`. All three recursive trees were complete. The merge-record branch is identical to main; the target branch is one commit ahead of main and has no commits behind it. No Item 042 path or same-purpose numbered collision was present in any inspected tree.

Item 042 records the owner-supplied Termux execution report for the 038–041 TEST_ONLY suite. It is an evidence record, not a new test engine or production artefact. The exact raw files remain in the owner's Android package evidence directory; only the result details supplied in conversation are transcribed into Git. Item 028 remains RESERVED — NOT CREATED. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED. Next available number: 043.


## 12. Master control index and register ownership

Item 001 is the master navigation and identity register; detailed authorities remain separate.

| Register | Authority | Responsibility |
|---|---|---|
| File manifest | Item 001 §§6–11 | File identities and statuses |
| Software/project register | Item 001 §13 | Components, files and canonical branches |
| Permanent branch registry | Item 001 §14 | Branch purpose, base/head, PR, merge state and retention |
| Evidence/manifest registry | Item 001 §15 | Run/change manifests, raw logs and evidence |
| Code-production authority | Item 002 | Mandatory human/AI code workflow |
| History | Item 000 | Append-only milestones |
| Change register | Item 006 | Change IDs, rationale, files, tests and read-back |
| Independent reviews | Items 007–008 | Reviewer remit, submissions and decisions |
| Completion assessment | Item 009 | Evidence-bounded status |
| PRIME specification | Item 005 | Normative architecture and acceptance requirements |

## 13. Managed software and project register

| Project ID | Component | Files/path | Status | Canonical branch |
|---|---|---|---|---|
| PRIME-SPEC | PRIME normative system | Item 005; specification-history/ | V2.0.0 ratified; V2.1.0 candidate unratified | main |
| PRIME-STEST | PRIME Semantic Test & Evidence System (one managed project package; includes the MSSV2 harness and the separate v7.0.1 synthetic-control track) | Items 030–042; detailed register: `projects/PRIME-STEST/PROJECT_REGISTER.json` | TEST_ONLY; hosted Windows/macOS/Linux CI PASS; Item 031 Termux NOT_TESTED; live PRIME adapter NOT_TESTED; production NOT_QUALIFIED | `work/prime-stest-suite-v1-20261225` |
| PRIME-PHASE2-TESTONLY | Phase 2 isolated implementation | phase2-testonly/ | Active r2 candidate; no PR found | work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2 |
| GIT-SYNC-CONTROLLER | Two-way Git controller | Item 025 | PRESENT; NOT_QUALIFIED | main |

## 14. Permanent project and work-branch registry

Snapshot 2026-12-25. Five remote branches enumerated; five recursive trees complete and untruncated. STEST branch head at the start of CHG-032 was `9986aa8fa8ea71f7a80867730be4b9371a85e890`; this is a historical snapshot, not a live ref. The GitHub branch ref is authoritative for the current head.

| Branch | Purpose | Observed HEAD | Relation to main | PR/disposition | Retention |
|---|---|---|---|---|---|
| `main` | Default integration | `5c80edbda3f2aba17c19a15b666d8fe54ceab33c` | Baseline | API lists `protected=false` | Permanent |
| `work/prime-stest-suite-v1-20261225` | PRIME-STEST project package; STEST 030–037 and synthetic-control track 038–042 | `9986aa8fa8ea71f7a80867730be4b9371a85e890` (CHG-032 base snapshot) | 24 ahead / 0 behind at prior snapshot | PR #20 OPEN / DRAFT / NOT MERGED | Permanent project branch |
| `work/prime-stest-merge-record-20261225` | Historical merge record | `5c80edbda3f2aba17c19a15b666d8fe54ceab33c` | Identical to main | No unique tree content | Permanent historical reference |
| `work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2` | Phase 2 current remediation | `5267694c75195c4d0950580996af941c44b78ace` | 24 ahead / 0 behind | No PR found; active candidate | Permanent |
| `work/axiomprime/phase2-canonical-serialization-remediation-20261225` | Earlier Phase 2 revision | `8b42b16fd8ea340c86367cf5df9d87e7017158c8` | 9 ahead / 0 behind | Superseded by r2 | Permanent audit branch |

Tree entries at the latest snapshot: main 168; STEST 185; Phase 2 r2 173; Phase 2 earlier 168; merge-record 168; all `truncated=false`. No branch was merged, deleted or rewritten. Detailed classic protection and rulesets were not verifiable through the connected API; rulesets returned a GitHub plan restriction. Effective required-check enforcement is NOT_VERIFIED.

### 14.1 Permanent branch lifecycle

1. Each independently maintained software component gets a permanent project branch before implementation.
2. Each materially distinct hardening/remediation/proof campaign gets its own dated permanent work branch.
3. Register purpose, base/head, affected items/files, manifest, target and PR here before work is treated as started.
4. Keep merged, superseded, blocked and identical-to-main branches. Do not delete or force-push without explicit owner authority.
5. Merge reviewed work to main by PR; retain the source branch and record the merge commit.
6. Future changes use a new work branch from the canonical project branch or main as appropriate.
7. One branch contains one coherent deliverable, not unrelated projects or one branch per trivial edit.

### 13.1 Proposed project-package numbering model — OWNER REVIEW REQUIRED

**Purpose:** keep the main register short while retaining granular traceability for maintainers, code-makers and future AI agents.

1. The main register contains one entry per independently maintained software project/component, with its fully qualified project name, purpose, status, canonical branch and link to its project register.
2. The project register holds granular records for source files, modules, tests, adapters, defects, root causes, mitigations, enhancements, compatibility, troubleshooting, decisions, evidence and future work.
3. Proposed internal IDs use a stable project prefix and dotted sequence, for example `PRIME-STEST.001`, `.002`, `.003`. A record ID is not automatically a filename or a new top-level Item number.
4. A project package can contain several tracks or executable entry points. Related tracks remain one main-register project where they share a lifecycle, governance and release boundary; their track identity remains explicit inside the project register.
5. The current STEST files 030–037 and v7.0.1 files 038–042 are legacy top-level file identities. They are not renumbered by this proposal. The proposed internal IDs may cross-reference them without changing filenames or history.
6. No existing Item number, filename, register identity or branch is renumbered, merged, deleted or reclassified until the owner reviews and expressly approves a migration plan.
7. The detailed project register is `projects/PRIME-STEST/PROJECT_REGISTER.json`. Item 001 remains the human-readable master index; Item 002 defines the mandatory workflow; the JSON register is the machine-readable project-level source for current work, findings and routes.
8. New software projects receive a permanent branch and project register before implementation. Distinct enhancement, hardening, proof or troubleshooting campaigns receive their own permanent dated work branch when they are materially separate; minor follow-up work remains on the project's active branch.
9. Each branch must declare its parent project, objective, base commit, expected deliverables, test plan, exact changed paths, companion records, evidence location and disposition. Merged branches remain as permanent history and are listed as merged, not deleted.
10. Mainline integration occurs by reviewed PR. A permanent project branch is retained after merge so future maintainers can find the project and its full lineage.

This model is **PROPOSED / NOT YET OWNER-RATIFIED**. Review and override authority remains with the owner. Do not apply bulk renumbering or create a new top-level numbered item on the strength of this proposal.

## 15. Durable evidence and manifest registry

| Evidence ID | Run/change | Repository path | External reference | Retention |
|---|---|---|---|---|
| CI-STEST-51736476632 | Cross-platform STEST CI | `evidence/prime_stest_ci/51736476632/manifest.json` and three OS job logs | [Actions run 51736476632](https://github.com/RalphCraythorne/Axi0mPr1me/actions/runs/51736476632) | Logs/manifest in Git; ZIP artifacts 30 days |
| CHG-031 | Code-production governance | `evidence/change_control/CHG-031-prime-stest-governance.json` | PR #20; Item 006 | Manifest in Git |
| CHG-032 | Project package model and future-learning lifecycle | `evidence/change_control/CHG-032-project-package-and-forward-learning.json` | PR #20; Item 006 §2.24 | Manifest in Git; owner review required |
| CHG-033 | Multi-manifest change-control workflow defect and correction | `evidence/change_control/CHG-032-project-package-and-forward-learning.json`; `projects/PRIME-STEST/PROJECT_REGISTER.json` FND-001 | PR #20; Item 006 §2.25 | Failure and fix evidence linked; regression run 51779048537 PASS |

Evidence may be unnumbered under `evidence/<project>/<run-id>/`; identity is its evidence ID, path, run ID, source commit, byte count and digest in its manifest. Record whether evidence is committed or time-limited externally. Scan logs for credentials/private data. Preserve failed and superseded runs. Hashes identify bytes only.

**Next available number remains 043.** No numbered file allocated. Items 028 and 029 untouched.
