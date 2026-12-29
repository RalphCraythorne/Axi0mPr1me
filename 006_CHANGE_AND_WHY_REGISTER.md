# 006_CHANGE_AND_WHY_REGISTER

**Item:** 006  
**Purpose:** Record every material project change and why it was made.  
**Status:** ACTIVE — APPEND-ONLY CHANGE REGISTER  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Updated:** 2026-12-22

## 1. Rule

Every material change to a specification, project instruction, numbered file, script, controlled artefact or repository structure is recorded here. Each record states date, source/owner instruction, item/section, before, after, why, authority, tests, evidence, status and commit. Never rewrite an old reason; append a correction.

## 2. Change records

| ID | Date | Items | Change | Why | Status |
|---|---|---|---|---|---|
| CHG-001 | 2026-12-22 | 002, 014, 016 | Consolidate file, script, local execution and Git rules into 002; retire 014/016 as active authorities | One operating rulebook, separate from architecture | OWNER-DIRECTED |
| CHG-002 | 2026-12-22 | 004 | Keep exact filename and clarify its meaning | It records findings that prompted MSSV2 | OWNER-DIRECTED |
| CHG-003 | 2026-12-22 | 005 | Prepare MSSV2.1.0 candidate with explicit outcomes, aggregation, promotion, domain, evidence, trust, replay, storage, tests, capability and qualification rules | Close specification gaps without inventing implementation | NOT YET RATIFIED |
| CHG-004 | 2026-12-22 | 006, former 007 | Merge domain/matrix findings and 26 engineering findings into this register and V2 candidate | Remove overlapping findings documents | OWNER-DIRECTED |
| CHG-005 | 2026-12-22 | 007, former 008–009 | Consolidate reviewer brief and work package into one current instruction file | Reviewers must inspect actual latest files, not stale snapshots | OWNER-DIRECTED |
| CHG-006 | 2026-12-22 | 008 | Establish review submission and decision register | Separate review tracking from review instructions | OWNER-DIRECTED |
| CHG-007 | 2026-12-22 | 009 | Establish deterministic completion/capability assessment | Quantify actual completion without invented scores | OWNER-DIRECTED |
| CHG-008 | 2026-12-22 | 001, 018–024 | Move numbered historical files to repository root | One repository, visibly ordered | OWNER-DIRECTED |
| CHG-009 | 2026-12-22 | 000–009 | Reallocate former Item 002 map identity and consolidate 006–009 roles | Restore intended core sequence | OWNER-DIRECTED; one-time reallocation |
| CHG-010 | 2026-12-22 | 010, 013 | Correct stale authority and repository-path references | Remove obsolete claims | OWNER-DIRECTED |
| CHG-011 | 2026-12-22 | 002 | Add complete run-manifest fields, paste-and-run authorisation and explicit two-way sync test matrix | Ensure generated files, local execution and Git publication are fully traceable | OWNER-DIRECTED |
| CHG-012 | 2026-12-22 | 005 | Clarify that an unproven mandatory/triggered-conditional position fails a sealed run, while claim-scoped failure produces PARTIAL | Prevent a mandatory execution gap from being misclassified as merely partial | OWNER-DIRECTED TECHNICAL CORRECTION |
| CHG-013 | 2026-12-22 | 026, 000, 001, 006 | Add SCE-001 supplemental component test evidence (assistant-environment run); owner acceptance pending | Retain component-level evidence without qualifying PRIME, MSSV2 or the repository | PROPOSED — PENDING PULL REQUEST REVIEW |
| CHG-014 | 2026-12-22 | 027, 000, 001, 006 | Add SCE-002 supplemental component test evidence (Windows original and patched runs); owner-accepted as component-level evidence only | Preserve Run A failures, patched-test provenance, skipped tests and limitations separately | PROPOSED — PENDING PULL REQUEST REVIEW |
| CHG-015 | 2026-12-22 | 026, 027, 000, 006 | Replace titles with filename-stem titles; add Item 002 section 5 headers; replace status wording that would become false after merge; record that the first publishing block was unnumbered, wrote no run ID or run manifest and did not use the section 13 end-report format (transcripts retained); the correction block adds a run ID and pre/post manifests but is also an unnumbered paste block | Comply with Items 001 and 002 as far as possible and disclose deviations instead of claiming compliance | PROPOSED — PENDING PULL REQUEST REVIEW; DEVIATIONS NOT WAIVED OR ACCEPTED BY OWNER |

## 2.1 Detail records for CHG-013 to CHG-015

Added by correction run RUN-20261222T225015 as an appended record. The table rows above are not rewritten. Fields follow section 1 of this item.

### CHG-013 (Item 026, SCE-001)
- Date: 2026-12-22, SAST. Exact time NOT_AVAILABLE.
- Source / owner instruction: the owner approved running the first publishing block by typing PUSH-BRANCH-ONLY in the console. The owner's explicit evidence acceptance on 2026-12-22 covers SCE-002 only; SCE-001 owner acceptance is PENDING.
- Items and sections: Item 026 (new); Items 000, 001, 006 (appended entries).
- Before / after: Item 026 did not exist on main (ab25bc2f0edcd2a7f1a3901e03d046ecac25ba1c); it is added on the working branch with the register row and next available number 028.
- Why: retain component-level assessment evidence with its limitations and without a qualification claim.
- Authority: owner approval of the publishing run; not an independent review.
- Tests and evidence: no software tests were run by the publishing block. It verified the SHA-256 of three source files, cross-checked totals against assessment_records.json, and read the pushed files back by Git blob ID. Transcript retained locally; its path is disclosed in the Item 026 header.
- Commit: branch commit ef1eaeb84268609b19c90cd098d527aa43b4b8c7; later header correction in de4e0e26c0779f5070d13a241a5356a0f881335f.
- Status: PROPOSED; owner acceptance of Item 026 PENDING; not merged at the time of this record.

### CHG-014 (Item 027, SCE-002)
- Date: 2026-12-22, SAST. Exact time NOT_AVAILABLE.
- Source / owner instruction: owner acceptance of SCE-002 as component-level evidence only (2026-12-22); owner approval of the publishing run by typing PUSH-BRANCH-ONLY.
- Items and sections: Item 027 (new); Items 000, 001, 006 (appended entries).
- Before / after: Item 027 did not exist on main; it is added on the working branch with its register row.
- Why: preserve the original Windows run, the patched-test run, skipped tests, limitations and hashes as separate records.
- Authority: owner acceptance (component-level only) and owner approval of the publishing run. Item 009 section 7 is unchanged.
- Tests and evidence: no software tests were run by the publishing block; the evidence files in Item 027 were hashed by the owner on the owner's machine and are not independently verified. Pushed files were read back by Git blob ID.
- Commit: ef1eaeb84268609b19c90cd098d527aa43b4b8c7; later header correction in de4e0e26c0779f5070d13a241a5356a0f881335f.
- Status: PROPOSED; evidence ACCEPTED as component-level only; not merged at the time of this record.

### CHG-015 (Items 026, 027, 000, 006)
- Date: 2026-12-22, SAST. Correction run RUN-20261222T225015 followed run RUN-20261222T224145.
- Source / owner instruction: owner approval of the correction run by typing PUSH-CORRECTION-ONLY. The owner has not waived or accepted the deviations listed here.
- Items and sections: Items 026 and 027 (titles, Item 002 section 5 headers, status wording); Items 000 and 006 (appended entries).
- Before / after: Items 026 and 027 had descriptive titles, no Item 002 section 5 header and status lines that become false after merge. They now have filename-stem titles, the section 5 header and status lines that do not depend on merge state.
- Why: Item 001 section 2 requires filename, title, header and register to agree; Item 002 section 5 requires a complete header.
- Deviations disclosed: the publishing blocks were unsaved and unnumbered, so Item 002 section 3 was not followed. The first block wrote no run ID, run manifest or section 13 end report. The correction block wrote a run ID and pre- and post-run manifests, but they are PARTIAL: they lack file sizes and hashes for every old and new path, a pre-run inventory, tests with raw outputs, a script hash and recovery instructions. Full compliance with Item 002 section 12 is NOT_PROVED.
- Authority: owner approval of the correction run; not an independent review.
- Tests and evidence: no software tests were run. Files were read back from the remote by Git blob ID. The remote branch tip, ahead and behind counts and blobs were also checked by a separate party using GitHub.
- Commit: de4e0e26c0779f5070d13a241a5356a0f881335f; the commit that adds this detail record is the head of PR 10 (a file cannot contain the hash of its own commit).
- Status: PROPOSED; deviations NOT WAIVED; draft pull request not merged at the time of this record.

## 2.2 Addendum to CHG-013 to CHG-015

Appended by correction run RUN-20261222T225401. Earlier text is not rewritten; this addendum corrects and completes it.

- Commit reference: commit 8b1eec57f2ccbb38472da0734db9bca5b6438140 added the section 2.1 detail records and corrected the CREATED BY line in Items 026 and 027. A file cannot contain the hash of the commit that adds it, so this addendum records the previous commit. The commit adding this addendum is the head of pull request 10.
- CHG-015 before / after, creator line: before, Items 026 and 027 stated that a named assistant product drafted the text. After, they state "Drafted by an AI assistant (identity NOT_VERIFIED); published by RalphCraythorne using the publishing blocks". Reason: the named attribution is not supported by evidence retained in the repository or the transcripts.
- Correction to the section 2.1 CHG-015 tests-and-evidence line: its statement that the branch tip, counts and blobs were checked by a separate party using GitHub is NOT_VERIFIED. No named evidence reference was retained. The verified evidence for this change set is the Git output in the retained run transcripts.
- Run manifest deviation for run RUN-20261222T225015 (commit 8b1eec57f2ccbb38472da0734db9bca5b6438140): that run wrote a transcript but no pre-run or post-run manifest, so it did not meet Item 002 sections 8 and 12. The earlier run RUN-20261222T224145 wrote partial manifests only. The run that appends this addendum writes pre-run and post-run manifests with an inventory (sizes and SHA-256 values), planned actions, approval state, old and new paths, tests, recovery instructions and the commit, push and read-back state. It is still an unsaved, unnumbered paste block with no script ID or script hash, so full compliance with Item 002 section 12 remains NOT_PROVED.
- Rollback: the checked-rollback code in the run that wrote section 2.1 was not exercised by that run. Its failure-recovery behaviour is NOT_TESTED.
- Status: PROPOSED; deviations NOT WAIVED by the owner; owner acceptance of Item 026 PENDING; draft pull request not merged at the time of this record.

## 2.3 Addendum: owner acceptance of SCE-001

Appended by run RUN-20261222T235108. Earlier text is not rewritten.

- Decision: the owner accepted SCE-001 as supplemental, component-level evidence only, by instruction in the working session on 2026-12-22 (SAST), followed by the typed approval token ACCEPT-SCE001.
- Scope limit: this acceptance does not approve or incorporate P-08 or P-10, does not close P-07 or P-09 (both remain OPEN), does not change Item 009 section 7, and does not establish PRIME, MSSV2, repository or complete-reference-implementation qualification.
- Evidence limit: SCE-001 was not independently verified by this run. SCE-002 remains supplemental component-level evidence only, not independently verified, source commit NOT_AVAILABLE.
- Tests and evidence: no software tests. This run wrote a transcript only; no pre-run or post-run manifest was written, so it did not meet Item 002 sections 8 and 12. Compliance with section 12 remains NOT_PROVED.
- Commit: the previous tip was 969001c2e5030a296ab3f61ee81543e8e79af3b0. The commit adding this note is the head of pull request 10.
- Status: pull request 10 is a draft and not merged; no merge is authorised by this record.

## 2.4 Addendum: stale SCE-001 acceptance status corrected

Appended by run RUN-20261223T002130. Earlier text is not rewritten except the four status lines listed below.

- Change: the status lines that still read PENDING after the owner acceptance recorded in section 2.3 were updated to ACCEPTED as component-level evidence only: Item 001 register row for Item 026, and Item 026 header STATUS line, "Owner acceptance" line and the "Owner acceptance of this record" bullet.
- Not changed: Item 026 evidence content, the SCE-002 record, P-07 to P-10, Item 009 section 7. No qualification is established.
- Evidence limit: SCE-001 and SCE-002 are not independently verified.
- Manifests: this run wrote a transcript, a pre-run manifest and a post-run manifest. They record the tip, file hashes, approval and result but not every Item 002 section 12.1 field. Full section 12 compliance remains NOT_PROVED.
- Commit: the previous tip was d565625ade7cb26ef0c9efd921187035260ae548. The commit adding this note is the head of pull request 10.
- Status: pull request 10 is a draft and not merged; no merge is authorised by this record.

## 2.5 Addendum: Item 026 document status line corrected

Appended by run RUN-20261223T003124. Earlier text is not rewritten except the one status line listed below.

- Change: the Item 026 "Document status" line read SUBMITTED FOR OWNER REVIEW after the owner acceptance recorded in section 2.3. The words SUBMITTED FOR OWNER REVIEW were replaced with OWNER ACCEPTED (2026-12-22) AS COMPONENT-LEVEL EVIDENCE ONLY. The rest of the line, including the merge-state note, is unchanged.
- Not changed: Item 026 evidence content and acceptance record, the SCE-002 record, P-07 to P-10, Item 009 section 7. No qualification is established.
- Evidence limit: SCE-001 and SCE-002 are not independently verified.
- Manifests: this run wrote a transcript, a pre-run manifest and a post-run manifest. They record the tip, file hashes, approval and result but not every Item 002 section 12.1 field. Full section 12 compliance remains NOT_PROVED.
- Commit: the previous tip was 7d2f8336f51f67590b7dcb7c86a1e44bab29d782. The commit adding this note is the head of pull request 10.
- Status: pull request 10 is a draft and not merged; no merge is authorised by this record.

## 3. V2 engineering finding disposition

| Finding | Required correction | V2.1.0 treatment | Evidence still required |
|---|---|---|---|
| F05-01 Normative terms | One closed vocabulary | Five terms only | Whole-document scan |
| F05-02 Outcome enums | Freeze slot, claim and run vocabularies | Defined in V2.1.0-02 | Schema and runtime tests |
| F05-03 Aggregation | One precedence rule and exhaustive vectors | Defined in V2.1.0-03 | Exhaustive/property tests |
| F05-04 Partial promotion | Remove discretionary claim-isolated promotion | Prohibited in V2.1.0-05 | Promotion tests |
| F05-05 Authority inheritance | Separate V1, ratified V2.0.0 and candidate V2.1.0 | Explicit revision/precedence banner | Whole-document scan |
| F05-06 Classifier confidence | Scores are not probabilities; ties/unknown held | Defined in V2.1.0-07 | Calibration tests if probabilities are claimed |
| F05-07 Ontology completeness | Define domains and test boundaries | Required in V2.1.0-08 | Domain definitions, crosswalk and tests |
| F05-08 Production matrix | Populate 3,072 decisions | Explicit production blocker | Signed matrix |
| F05-09 Criticality interaction | Keep criticality separate; conflicts block | Defined in V2.1.0-06/-08 | Signed artefact and tests |
| F05-10 Interdisciplinary claims | One primary domain; split or hold | Defined in V2.1.0-07 | Boundary fixtures |
| F05-11 Evidence match/independence | Exact claim binding and common-origin detection | Defined in V2.1.0-09 | Evidence registry and adversarial tests |
| F05-12 Trust profile | Named identity and claim-bound signed receipts | Ed25519 baseline in V2.1.0-10 | Key registry, revocation and signature tests |
| F05-13 Replay/time/concurrency | Pin inputs, time, randomness and event order | Defined in V2.1.0-11 | Replay and concurrent-write tests |
| F05-14 Persistence/close | Atomic commit, separate read-back, verify, then seal | Defined in V2.1.0-12 | Backend crash/recovery tests |
| F05-15 Record interchange | Strict schema, exactly ten keys | Defined in V2.1.0-13 | Schema and round-trip tests |
| F05-16 Measurement standards | Typed units, time and coordinate profiles | Defined in V2.1.0-14 | Approved profiles and conversion tests |
| F05-17 CAUSE semantics | CAUSE is causal predecessor only | Defined in V2.1.0-15 | Causal evidence tests |
| F05-18 Threat model | AI, evidence, identity, storage and supply-chain threats | Defined in V2.1.0-16 | Threat/control/test register |
| F05-19 Test oracle/coverage | Requirement-linked oracles and coverage dimensions | Defined in V2.1.0-17 | Test inventory and raw results |
| F05-20 Traceability | Requirement-to-test-to-release graph | Defined in V2.1.0-18 | Complete traceability graph |
| F05-21 Learning/memory | Govern storage, provenance, retention and forgetting | Defined in V2.1.0-19 | Approved policy and tests |
| F05-22 Capability thresholds | Separate task benchmarks and thresholds | Defined in V2.1.0-20 | Approved benchmarks and results |
| F05-23 Jurisdiction | Deployment-specific legal scope | Defined in V2.1.0-21 | Jurisdiction assessment |
| F05-24 Standards | Controlled exact-edition register | Defined in V2.1.0-22 | Verified sources and clause mapping |
| F05-25 Platform/crypto | Versioned deployment profiles | Defined in V2.1.0-23 | Per-profile tests |
| F05-26 Migration boundary | Declare source universe and exclusions | Defined in V2.1.0-24 | Complete inventory and reconciliation |

## 4. Domain and activation findings

Former Item 006 found that family/domain counts do not prove taxonomy completeness. It also found that 128 × 24 requires 3,072 activation decisions and that production values were not established.

Preserve the 15-family/128-domain baseline. Do not invent definitions or matrix values. Require definitions, boundaries, crosswalks and test vectors for every domain. Keep catalogue, ontology, activation matrix and criticality table separate. Block production domain-dependent dispatch until all 3,072 signed decisions exist and pass semantic tests. Synthetic matrices are TEST_ONLY.

## 5. Project operating-rule findings

The former Item 014 duplicated script standards, skipped section numbers and had inconsistent references. The former Item 025 static review found credential-bearing URL logging, unsafe staging/reset behaviour and no concurrency lock.

Item 002 is now the only project operating authority. Item 025 remains NOT QUALIFIED until corrected and tested. Do not claim automatic two-way sync before the complete conflict/recovery matrix and remote read-back pass. These rules do not belong in Item 005.

## 6. Review and capability evidence

No independent AI review is recorded as completed. No deterministic PRIME capability score is recorded. Review preparation is not review completion. A specification requirement is not implementation evidence.

## 7. Future change template

| Field | Required value |
|---|---|
| Change ID | Next unique CHG ID |
| Date/time/timezone | Exact recorded time |
| Owner instruction/source | Exact reference or NOT_AVAILABLE |
| Files and sections | Exact paths and sections |
| Before / after | Exact prior and new state |
| Why | Plain-language reason |
| Authority | Owner / approved policy / other |
| Tests and evidence | Exact command, result and evidence path |
| Commit | Branch and SHA, or PENDING |
| Status | PASS / FAIL / PARTIAL / BLOCKED / NOT_TESTED / NOT_PROVED |

**End of Item 006.**


## 2.6 Addendum: PR #10 merge recorded (documentation-only)

- Change ID: CHG-016.
- Date/time: 2026-12-23; merged at 2026-12-22 22:35:50 UTC (2026-12-23 00:35:50 SAST).
- Owner instruction/source: owner approval was given by Ralph Craythorne in conversation on 2026-12-23. GitHub's timeline shows Ralph Craythorne marked PR #10 ready for review and performed the merge. GitHub records no separate review event; the submitted-review list contains zero reviews. This is not described as a GitHub approval.
- Files and sections: append this record to Item 006 and one corresponding history line to Item 000 only. No other project file is changed by this documentation update.
- Merge: PR #10 was merged using Create a merge commit. Merge commit: bf7ffbb53789d617764ccdef5af790547edd7e99. The main branch points to this merge commit.
- Original commits retained, in order: ef1eaeb84268609b19c90cd098d527aa43b4b8c7; de4e0e26c0779f5070d13a241a5356a0f881335f; 8b1eec57f2ccbb38472da0734db9bca5b6438140; 969001c2e5030a296ab3f61ee81543e8e79af3b0; d565625ade7cb26ef0c9efd921187035260ae548; 7d2f8336f51f67590b7dcb7c86a1e44bab29d782; ca51e9fe322f1ae71c2512dd4b070ed24ac0b343.
- Branch: docs/axiomprime-sce-evidence-items-026-027-20261222 remains present. It is not to be deleted and has not been deleted.
- Historical accuracy: earlier statements that PR #10 was a draft or unmerged were true when written. They are retained unchanged as historical records; this addendum records the later merge and does not rewrite those statements.
- Evidence status unchanged: SCE-001 and SCE-002 remain supplemental, component-level evidence only and are not independently verified. P-07 and P-09 remain OPEN; P-08 and P-10 remain not approved. Item 002 section 12 compliance remains NOT_PROVED. PRIME, MSSV2, the repository and any reference implementation remain NOT qualified. Item 009 section 7 is unchanged.
- Tests and evidence: documentation-only update; no software tests are claimed or run by this record. GitHub read-back is the source for the merge commit, branch and retained commit sequence.
- Authority: owner-directed documentation update, authorised by the owner's APPROVE-MERGE-RECORD instruction in conversation on 2026-12-23.
- Status: appended on a new branch for normal pull-request review; this documentation pull request is not merged.


## 2.7 Addendum: open-ended independent review deliverables

- Change ID: CHG-017.
- Date: 2026-12-23.
- Source / owner instruction: owner instruction in conversation to update the review documents and push the update.
- Files: Item 007 and Item 008 are expanded to require open-ended whole-system review, challenge of assumptions, complete replacement code where appropriate, full successor specifications where needed, reasons for improvements, reproducible tests, migration analysis and residual risks.
- Purpose: reviewers must find faults and deliver practical corrections, not merely agree with the existing design or provide high-level comments.
- Boundaries: reviewers may recommend changes to any design or requirement but may not modify the repository, execute destructive actions or make owner decisions. Existing ratified authority is preserved until the owner approves a versioned change.
- Tests: documentation consistency and Git read-back checks only; no PRIME software tests are claimed.
- Status: submitted for normal pull-request review; owner decision on any reviewer findings remains PENDING.


## 2.8 Addendum: Reviewer A submission record amended

- Change ID: CHG-018.
- Date: 2026-12-23.
- Source / owner instruction: the owner's `APPROVE-008-AMEND` instruction in conversation on 2026-12-23. The owner expressly decides that MSSV3-A v3.0.0-A is NOT_ACCEPTED; the Part 1 findings F001–F025 remain PENDING.
- Files: Item 008 amended in place to clarify the Part 2 defect heading, the owner's decision, Part 1 receipt timestamp, the Item 007 permitted executive-result vocabulary, the unnamed assessment attachment and the commit ancestry/content of `fd65ef5209f54de48f80afe6bf3b9e5f30d1625f`. This entry is appended to Item 006; the matching history line is appended to Item 000.
- Review-record qualifications: Reviewer A's Part 1 source identity remains NOT_VERIFIED; F001–F025 remain received findings with owner decisions PENDING. The attachment `## 1. Overall verdict.txt` has unnamed authorship in its text; its ratings are not owner-confirmed and are not recorded as a settled disposition. Reviewer A's phrase "RETAIN WITH MAJOR CORRECTIONS" is preserved as reviewer wording but is not one of the executive results permitted by Item 007 §7 (PASS / PARTIAL / FAIL / BLOCKED).
- Commit context: `fd65ef5209f54de48f80afe6bf3b9e5f30d1625f` is PR #12's merge commit and has PR #11's merge commit `125ac360cad1c7dad1ea561c892638b56aea4699` as its first parent. It includes both PR #11 and PR #12. PR #11 changed Items 000 and 006; PR #12 changed Items 000, 006, 007 and 008.
- Tests and evidence: documentation-only change. No PRIME software tests were run or claimed. Item 007 §7 wording and the specified commit/PR ancestry were checked; the updated documents are read back after commit.
- Authority: owner-directed amendment authorised by `APPROVE-008-AMEND`.
- Status: appended on the existing review branch; not merged.


## 2.9 Addendum: owner disposition of Reviewer A Part 1 findings

- Change ID: CHG-019.
- Date / time / timezone: 2026-12-23; exact time NOT_AVAILABLE; SAST.
- Source / owner instruction: the owner's `APPROVE-DISPOSITION` instruction in conversation on 2026-12-23. The owner accepts F001–F025 as recommendations for incorporation into the next specification revision and as design constraints for the build. The instruction expressly preserves V2.0.0, leaves V2.1.0 unratified, and changes no evidence or qualification status; the findings remain unverified by a second party.
- Files and sections: append Item 008 §10; append this CHG-019 detail record as Item 006 §2.9; append the matching CHG-019 history line to Item 000. Item 001 is read and checked but is not changed because no numbered file is added, removed, renamed or reallocated.
- Before / after: before, F001–F025 were recorded as received findings with owner disposition PENDING. After, their owner disposition is ACCEPTED AS RECOMMENDATIONS AND BUILD DESIGN CONSTRAINTS. The findings remain unverified by a second party. No Item 005 text is changed.
- Why: record the owner's disposition without converting review recommendations into independently verified facts, specification amendments, ratification or qualification evidence.
- Authority: explicit owner approval token `APPROVE-DISPOSITION`, supplied on 2026-12-23.
- Tests and evidence: documentation-only change. Item 005 source locations for the owner-directed F001/F002 notes were checked against the repository text. No PRIME software tests were run. Git diff, commit ancestry and post-push file/blob read-back are the publication evidence.
- Commit: PENDING WHEN THIS TEXT WAS CREATED; the commit returned by Git for this change is reported in the publication record. A commit cannot contain its own final SHA inside its own tree.
- Status: NOT_TESTED — documentation-only; submitted for normal pull-request review; not merged.


## 2.10 Addendum: mandatory Phase 2 TEST_ONLY execution controls

- Change ID: CHG-020.
- Date: 2026-12-23.
- Source / owner instruction: owner instruction in conversation on 2026-12-23 to add non-negotiable controls to the exercise instructions and publish the documentation update to main.
- Files and sections: add Item 002 §14; append the matching CHG-020 history entry to Item 000. Item 001 was read and the complete Git tree checked; no numbered file is added, removed, renamed or reallocated, so Item 001 is unchanged.
- Before / after: before, Item 002 contained general project execution and evidence rules but no dedicated Phase 2 TEST_ONLY A/B gate. After, Item 002 §14 explicitly separates Step A and Step B authorisation, defines temporary-only Step A behaviour, requires fail-closed source and owner-approved Item 028 checks for Step B, confines Python and test writes to a temporary copy, requires independent test outputs and complete manifests, and prohibits publication actions from the exercise scripts.
- Execution declaration: the owner stated that neither Step A nor Step B has been run. This is recorded as the owner's declaration, not as independently observed execution telemetry. No script was run by this documentation change.
- Why: prevent an unapproved or accidental run, prevent test artefacts from contaminating repository source, ensure source identity and Item 028 are verified rather than reconstructed, and prevent untested or skipped checks from being reported as PASS.
- Authority: explicit owner instruction in conversation on 2026-12-23 to add the mandatory exercise controls and publish the update to main.
- Tests and evidence: documentation-only. No PowerShell parser, Python, pytest, self-check or demo execution was performed. GitHub tree and source blob IDs were read before editing. Post-publication blob read-back is required before claiming the documentation update is synced.
- Files never changed: Item 005, Item 028 content, Item 029, and all `phase2-testonly` source/test files.
- Commit: PENDING.
- Status: DOCUMENTATION-ONLY; Step A NOT_RUN; Step B NOT_RUN; software tests NOT_TESTED.


## 2.11 Addendum: repository-wide branch review and companion-record controls

- Change ID: CHG-021.
- Date: 2026-12-23.
- Source / owner instruction: owner instruction in conversation on 2026-12-23 to include the additional repository insights and require review of all branches and all applicable positions, logs, registers and rationale records before changes.
- Files and sections: amend Item 001 §8; add Item 002 §15; amend Item 007 §2 and add §12; add Item 008 §9; append the matching history entry to Item 000 and this change-and-why record to Item 006.
- Before / after: before, the controls required reading the target branch and complete target tree but did not explicitly require a complete remote branch inventory, recursive-tree inspection and content/diff review of every relevant divergent branch, nor a formal companion-record impact matrix. After, Item 002 §15 requires branch-wide discovery and evidence-based classification, preservation of branch work, fail-closed handling of unreadable relevant state, a per-change companion-record matrix, consistent append-only logs/registers, full diff review and post-publication read-back. Items 007 and 008 now make branch coverage and companion-record completeness part of review completion.
- Branch inspection performed for this change: GitHub returned 19 branches including main (18 non-main branches). The 18 non-main branch tips and recursive trees were retrieved; each returned tree reported truncated=false. Main was at 271ebfe8d6bc235538ab0b4862968abf146517d7 before this change. Several legacy/early branches contain materially different repository layouts; multiple documentation branches carry alternative or prior versions of the root control documents. The current main Item 001/002 and relevant current/branch document sections were read. This was a branch inventory and tree-level comparison with selected relevant document inspection, NOT a complete line-by-line content review of every divergent file on every branch. No branch content was merged, cherry-picked, deleted or discarded by this change. Earlier review records are not retroactively upgraded.
- Numbering: no new numbered file is allocated. Item 001's next available number remains unchanged. Item 001 was amended only to make branch-aware collision checks explicit.
- Companion-record rationale: Item 000 records the event; Item 006 records the change and why; Item 001 records register-maintenance rules; Item 002 is the governing operational rule; Item 007 applies the branch requirement to independent reviewers; Item 008 records review completeness. Item 005 and Item 009 are unchanged because no specification or capability assessment is being changed.
- Why: prevent branch-only work, duplicates, reserved identities, dependencies or conflicts from being overlooked; prevent incomplete companion records; preserve valuable work; and ensure that a repository change is traceable from source and authority through rationale, review, publication and remote read-back.
- Tests and evidence: documentation-only. No Step A, Step B, Python, pytest, self-check, demo or PRIME software test was run. Git branch inventory, recursive trees, current governing documents and selected relevant branch documents were inspected. Full content review of every divergent branch file remains NOT_DONE and is not claimed.
- Authority: explicit owner instruction in conversation on 2026-12-23 to add these controls.
- Commit: PENDING.
- Status: DOCUMENTATION-ONLY; branch inventory/tree review PARTIAL at content level; software tests NOT_TESTED.



## 2.12 Addendum: Item 028 reservation correction and local-drive preservation update

- Change ID: CHG-022.
- Date: 2026-12-23.
- Source / owner instruction: owner statement in conversation on 2026-12-23 correcting the Item 028 status and updating the local-drive backup/preservation record.
- Target repository / branch / starting commit: `RalphCraythorne/Axi0mPr1me`, `main`, `be0ad1f60b5ee3de260d709540b82631a6538d41`.
- Files and sections: Item 001 §6 (record Item 028 as reserved and change next available unreserved number to 029); append Item 002 §16; append this Item 006 §2.12; append the matching Item 000 history entry; append an owner update to `docs/forensic/handover/AXIOMPRIME_GIT_AND_PROJECT_HANDOVER_2026-12-20.md`.
- Item 028 owner statement: no approved Item 028 file exists anywhere and none was found on the owner's machine. Item 028 is a reserved identifier only for `028_SESSION_START_AND_STANDING_INSTRUCTIONS.md`, unless the owner authors or approves one later. Do not search for, recover, recreate, reconstruct or substitute it. This supersedes earlier handover statements that an approved local Item 028 file exists. No search for Item 028 was performed for this change.
- Number register effect: Item 028 is recorded as RESERVED — NOT CREATED; no Item 028 document is created or approved. The next available unreserved number becomes 029. Item identity remains reserved unless the owner directs otherwise.
- Local backup owner report: the earlier attempt to `D:\BACKUP_GITS_20261223` failed because D: does not exist. The owner reports it was superseded by a successful copy from `Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_` to `C:\BACKUPS\GITS_20261223` at 16:40, with 12,582 files, 4,391 folders and zero reported failures. The owner expressly describes this as a single-disk copy; independent second-medium backup is not established.
- Local-only owner report: `_D_I_F_F_S_C_O_P_E_` has no remote; the `work/axiomprime/local-evidence-import-…` worktree has 3 modified and 2 untracked files. The owner reports no cleanup, move, deletion or Git operation has been performed against those local items as part of the recheck.
- Evidence boundary: backup counts, destination, time, local-only status and local worktree status are recorded as OWNER-REPORTED / RECHECKED BY OWNER. They were not independently inspected by this repository-only operation. This record does not claim that the copy is a byte-verified backup or a second-disk backup.
- Branch review: current remote branch inventory was read at the stated starting commit; 20 branches were returned and recursive trees were available without truncation. No Item 028 search was performed, in compliance with the owner instruction. Branch content review remains PARTIAL as recorded in earlier handovers.
- Companion-record rationale: Item 000 records the event; Item 001 records the reserved identity; Item 002 records the current operating interpretation; Item 006 records why and the evidence boundary; the forensic handover preserves the local-drive update. Item 005, Items 007–009 and Phase 2 source/tests are not changed.
- Why: correct an inaccurate prior claim that an approved Item 028 file exists, preserve the reserved identity without inventing content, prevent prohibited searching/reconstruction, and replace the superseded failed-backup status with the owner's newer backup report while retaining the single-disk limitation.
- Tests and evidence: documentation-only. No PowerShell, Python, pytest, Step A, Step B, local filesystem inspection, backup, cleanup, move, deletion, or local Git operation was performed. No Item 028 search was performed. GitHub repository content was read from the exact starting commit.
- Files never changed: Item 005, the Item 028 file (not created), Item 029, all Phase 2 source/test files, all local-only repositories/worktrees and the backup source/destination.
- Commit: PENDING WHEN THIS TEXT WAS CREATED; the publication commit is reported separately.
- Status: DOCUMENTATION-ONLY; OWNER-REPORTED LOCAL STATE; ITEM 028 RESERVED / NOT CREATED; local backup NOT_INDEPENDENTLY_VERIFIED; no software tests run.
## Change record 2026-12-23 - Item 012 into Git
Authority: owner override, 2026-12-23. Reason: the image exists, is verified, and belongs with the record.
Evidence: evidence/item_012/.
Item 012 (field-to-engine matrix image) is now held in Git at evidence/item_012/ by OWNER OVERRIDE on 2026-12-23. Image 012_MATRIX_IMAGE.png, SHA-256 aa2f6646148f0dd46b36b3f4efa132a66d156485e104ad4f4d5ce5145c2a10f2, 191825 bytes, 2048x716, verified on the PC after copy from the owner's phone. Transcription SHA-256 318df05b0edd420b52c2f58976fe085f9cf144fab929b52a17378c53eebabf9e (derived, not authoritative). Script 029 (PROVISIONAL - OWNER AUTHORISED). Item 028 and PR #16 not touched.
Conflict closed: Item 001 previously marked Item 012 EXTERNAL — NOT IN GIT; changed by the owner.


## 2.13 Addendum: PRIME STEST v1.0.0 TEST_ONLY package

- Change ID: CHG-023.
- Date / timezone: 2026-12-25, Africa/Johannesburg. Exact authoring time NOT_RECORDED.
- Owner instruction/source: owner's explicit request in conversation to create and upload the PRIME STEST suite on a working branch of Axi0mPr1me, to provide executable artifacts and allow the owner to return runtime evidence. Source test requirements: uploaded `SEMANTIC TEST CHAT EXPORT.txt` and the v6.1 test-suite material in that export.
- Repository / starting state: `RalphCraythorne/Axi0mPr1me`; base branch `main`; exact starting commit `ba9c222408260618e626bd505e717427e04a34d3`; recursive tree inspected with 160 entries and `truncated=false`; branch inventory at preflight showed only `main`. Working branch created from that exact commit: `work/prime-stest-suite-v1-20261225`.
- MSSV authority: Item 005 MSSV2 v2.0.0 is the owner-ratified specification used by the harness. MSSV2.1.0 remains a candidate and was not treated as ratified. The harness statically checks selected architecture facts: ten record fields, MODE 0/1, 39 immutable firing identities, 6 SPINES / 29 SKILLS / 4 ORCS, 128 domains / 15 families, 41 ARC lifecycle positions and seven promotion gates. The 128 × 24 production activation decision values remain NOT_AVAILABLE; production dispatch remains BLOCKED. The harness does not implement production ARC or write production records.
- Numbering conflict and disposition: Item 000 and Item 013 already contained an owner-authorised provisional Script 029 reference associated with Item 012 image work. No canonical filename/purpose was reconciled in Item 001 and no Script 029 source file was present in the inspected main tree. The number was therefore preserved as RESERVED — PROVISIONAL; NOT CREATED. STEST uses 030–037. Item 028 remains reserved/not created and was not searched for, reconstructed, replaced or changed. Item 012 and Item 013 were not modified.
- Files added on the working branch: `030_PRIME_STEST_SUITE_BOOTSTRAP.ps1`; `031_PRIME_STEST_SUITE_MSSV2.py`; `032_PRIME_STEST_CATALOGUE_MSSV2.json`; `033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py`; `034_PRIME_STEST_SUITE_README_MSSV2.md`; `035_PRIME_STEST_UNIT_TESTS_MSSV2.py`; `036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py`; `037_PRIME_STEST_HTTP_ADAPTER_TEMPLATE_MSSV2.py`.
- Companion records changed in the same commit: Item 000 history; Item 001 register/allocation; Item 006 this reason record; Item 009 bounded assessment record. Items 002, 005, 007 and 008 were read and retained unchanged. No main-branch file was modified. No PR was merged.
- Before / after: before, no PRIME STEST package was registered on the current branch and no v6.1-to-MSSV2 test-only harness was present. After, a source-derived, standard-library-first test harness, 57-spec catalogue, separately implemented read-only receipt verifier, unit tests, test fixtures, optional HTTP template, Windows PowerShell bootstrap and execution/evidence instructions are prepared on the working branch.
- Source extraction reconciliation: the uploaded export's narrative claims 59 test files. Distinct recoverable JSON test definitions and their category counts total 57, containing 163 inputs and 390 checks across 14 goals. The two missing claimed definitions were not invented. Six legacy `semantic_match` checks are not accepted as semantic proof and are surfaced as NOT_PROVED. Source test S05 specifies 50 stress iterations; the catalogue raises that one declared value to 100 to satisfy the source's global minimum, preserving the source value and adjustment reason in the catalogue. P03 requests 32 workers; the runner caps workers at 16, reports PARTIAL and records the effective count. Stress is opt-in and capped; no load test against a live SUT is claimed.
- Implementation scope: test-only runner uses process isolation for SUT call deadlines, records worker termination observations, creates hash-sealed per-call receipts with top-level check records, reconciles report and receipt data before its verdict, and invokes a separate verifier implementation that imports no producer module. The verifier establishes canonical digest/structure integrity only; authenticity and trusted signature verification remain NOT_PROVED.
- Validation environment: Python 3.13.5; Linux x86_64; Git 2.47.3. Windows PowerShell 5.1 is not installed in the build environment; the PowerShell bootstrap was not executed or parsed by PowerShell here. The user's Windows PowerShell run is required.
- Tests actually executed:
  1. In-memory Python `compile()` checks for the five Python source/test modules: PASS (no `.pyc` write required).
  2. Strict catalogue and architecture validation: PASS; 57 specifications; 14/14 goals; 163 inputs; 390 checks; zero validation errors; eight warnings retained (six legacy semantic substring checks, 59-vs-57 source count discrepancy, and the controlled S05 stress-value adjustment).
  3. Standard-library unit/contract suite: PASS, 42 tests.
  4. Two isolated harness self-tests: both PASS; each accepted the good control, caught all 9 enumerated broken controls with control-specific diagnostics, and passed the bounded L-1, L-2, L-3 and verifier-adversarial checks.
  5. Reproducibility comparison: PASS; 15 stable verdict projections compared equal across the two self-test runs.
  6. Independent receipt verification: PASS; 15 receipts verified in each self-test run; zero receipt structure/hash problems. Receipt authenticity remains NOT_PROVED.
  7. L-1: PASS for one locally spawned Python child process: alive before termination; after `terminate()` + `join()`, alive=false; observed exit code -15. This is not a claim of arbitrary Python thread termination or cross-platform/remote process termination.
  8. L-2: PASS for a 2,000,001-byte local TCP loopback stream; sender and receiver counts matched; receiver hashed chunks incrementally; source and receiver SHA-256 matched; receiver maximum chunk was 65,536 bytes. Remote network/provider streaming and universal memory limits are NOT_PROVED.
  9. L-3: PASS for the finite structured-proposition contract (declared aliases, polarity/subject/temporal differences and unknown-alias abstention). Open-domain natural-language semantic equivalence remains NOT_PROVED.
  10. Adversarial timeout fixture: target run correctly returned FAIL for the intentionally slow fixture; isolated worker was observed alive before and dead after join, exit code -15; 15 receipts independently verified; report/receipt reconciliation PASS. This is a harness failure-detection probe, not a PRIME SUT pass.
  11. P03 fixture stress probe: 100/100 bounded iterations completed; 32 requested workers were capped to 16; stress verdict PARTIAL; receipts and report/receipt reconciliation PASS. Overall fixture run FAIL because the simple fixture failed performance/determinism checks and is not a reasoning SUT. This is not a production load test.
- Not executed / not proved: Windows PowerShell parser/runtime; complete 57-test execution against a live PRIME adapter; provider/network integration with a live AI; source-bound regression baseline; independent external-human review; signature/authenticity verification; defect-class exhaustiveness; arbitrary external AI reliability; all OS thread/process termination conditions; remote streaming; general natural-language semantic equivalence; live 39-engine dispatch; signed production activation matrix; seven-gate production promotion; VERIFIED1. Do not upgrade any of these to PASS.
- Files and state never touched: `main`; Item 002; Item 005; Items 007–008; Item 012 and Item 013; Item 028; `phase2-testonly`; production ledger; signing keys; local-only worktrees and unrelated repositories. No repository content was reset, cleaned or force-pushed.
- Why: provide the owner with a reproducible test-only harness and precise evidence boundary, while preserving MSSV2 architecture and repository governance and ensuring unsupported universal claims remain explicit non-claims.
- Tests/evidence: exact build evidence and outputs are retained in the deliverable evidence archive supplied with this change. The PowerShell runner will create a new pre/post manifest, stdout/stderr logs and a ZIP in the user's `%TEMP%` when the owner executes it. A successful Git commit proves repository storage only and is not qualification evidence.
- Commit: PENDING AT TREE CREATION; a commit cannot contain its own final SHA inside its own tree. The GitHub-returned package commit and read-back details are reported in the final publication record/response.
- Status: PARTIAL — package implemented and bounded harness tests executed; user-side PowerShell execution and live SUT evidence remain NOT_TESTED; PRIME runtime not qualified.


## 2.14 Addendum: Item 036 fixture parent-attribution correction

- Change ID: CHG-024.
- Date / timezone: 2026-12-25, Africa/Johannesburg; exact authoring time NOT_RECORDED.
- Source / owner instruction: corrective maintenance during the owner-requested PRIME STEST branch publication.
- Repository / branch / parent commit: `RalphCraythorne/Axi0mPr1me`; `work/prime-stest-suite-v1-20261225`; parent commit `c36f95e6d3a02d59e08b8aca961dd1c99a49cafb`.
- File changed: `036_PRIME_STEST_FIXTURE_ADAPTERS_MSSV2.py`; its header now correctly states that it is invoked by Python harness 031, not PowerShell bootstrap 030. Its import/call structure and implementation logic are unchanged.
- Why: correct parent/child traceability under Item 002 §7 and prevent the generated-file register from attributing the fixture to the wrong parent.
- Tests: no new runtime test was required for a header-only correction. The prior 42-test unit run and two harness self-tests used the same fixture implementation; those test results are not presented as tests of the header correction itself.
- Commit: the correcting publication commit is reported in the branch publication record; it cannot include its own final SHA in its tree.
- Status: SOURCE HEADER CORRECTED; remote read-back pending at time of writing; no qualification change.


## 2.15 Addendum: PRIME STEST v1.0.0 PR #18 merge recorded

- Change ID: CHG-025.
- Date / time / timezone: 2026-12-25 00:09:53 UTC / 2026-12-25 02:09:53 Africa/Johannesburg; taken from the GitHub merge commit metadata.
- Source / owner instruction: owner's request to create the PRIME STEST working branch and update the required companion documents on main. Main inclusion was completed through the Item 002 pull-request route, not by direct push.
- Repository: `RalphCraythorne/Axi0mPr1me`.
- Pull request: #18, `https://github.com/RalphCraythorne/Axi0mPr1me/pull/18`; state CLOSED / MERGED.
- Feature branch: `work/prime-stest-suite-v1-20261225`; final branch head `95ce4e517d44154c7bf0fbaac0a9e5be67fd2e2a`.
- Merge commit on main: `95ce4e517d44154c7bf0fbaac0a9e5be67fd2e2a`; first parent is pre-change main `ba9c222408260618e626bd505e717427e04a34d3`; second parent is feature commit `147d11f7795cbcbd8a869d8b2e780b3564137f48`.
- Files and sections: append this record to Item 006 and append the corresponding CHG-025 history line to Item 000. Item 001, Item 009 and the eight STEST artefacts are unchanged by this record-only follow-up.
- Before / after: before, PR #18 was open and the main branch did not yet contain STEST; after, PR #18 is merged and main contains the 8 STEST artefacts plus Items 000, 001, 006 and 009 updates. The original feature branch remains in Git and was fast-forwarded to the merge commit; it has not been deleted.
- Historical clarification: CHG-023's “main unchanged / PR not merged” statement was accurate when written. This addendum records the later merge; no earlier record is rewritten.
- Why: keep the append-only history and change register accurate after the controlled PR merge and make main-branch publication traceable.
- Tests and evidence: GitHub PR metadata, merge commit metadata/parents, main branch ref, feature branch ref and file/blob read-back. No additional Python, PowerShell or PRIME runtime tests were executed by this documentation-only addendum.
- Evidence boundary: the merge proves the repository accepted and stored the reviewed branch changes. It does not increase software test scope, does not mean the PowerShell bootstrap or live SUT was run by the owner, and does not qualify PRIME production.
- Status: REPOSITORY PUBLICATION PASS; software qualification remains PARTIAL; Windows PowerShell and live PRIME adapter validation remain NOT_TESTED.


## 2.16 Addendum: PRIME v7.0.1 source-authored replacement suite

- Change ID: CHG-026.
- Date / timezone: 2026-12-25, Africa/Johannesburg; exact authoring time NOT_RECORDED.
- Authority: explicit owner authorisation in conversation to author replacement modules and missing test specifications, clearly identifying them as newly authored.
- Repository / branch / starting commit: `RalphCraythorne/Axi0mPr1me`; `work/prime-stest-suite-v1-20261225`; `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`.
- Branch review: remote branch inventory returned three branches (main, work/prime-stest-merge-record-20261225, work/prime-stest-suite-v1-20261225); each pointed to `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`. Recursive tree for the target commit was complete (truncated=false). Existing 030–037 PRIME STEST package was preserved. No branch-only delta existed at the inspected tips. No main-branch ref was changed directly.
- Number allocation: Item 001 identified 038 as next available. Item 028 remains reserved/not created and was not searched for, reconstructed, replaced or changed. Provisional Item 029 remains reserved and untouched. Four root-level numbered files allocated serially: 038 suite, 039 catalogue, 040 receipt verifier, 041 README.
- Source provenance: 038–041 are newly authored replacements, not recovered copies of missing v6.1/v7 modules. The supplied user code excerpts informed the design; exact prior-response source and eight exact v7 JSON specs were unavailable. The 14 replacement case definitions are explicitly synthetic and are not claimed to be the original test data.
- Files added: `038_PRIME_V7_0_1_TEST_SUITE.py`, `039_PRIME_V7_0_1_TEST_CATALOGUE.json`, `040_PRIME_V7_0_1_RECEIPT_VERIFIER.py`, `041_PRIME_V7_0_1_TEST_SUITE_README.md`.
- Companion records: Items 000, 001 and 006 updated in this change. Items 002 and 005 retained unchanged; Item 005 is ratified authority and is not modified. Items 007–009 not changed because no independent review or capability assessment is being submitted. Item 028 not touched.
- Design corrections: semantic comparison preserves CONFLICT, UNKNOWN, NOT_TESTED and NOT_PROVED rather than upgrading them to EQUIVALENT; process completion requires a reaped child and clean exit; streaming is bounded; receipt verifier rejects duplicate JSON keys and validates digest/required fields; outputs are run-scoped.
- Validation/evidence boundary: Git tree/commit creation and file read-back are repository checks only. No Python runtime, py_compile, PowerShell, 64 MiB streaming run, or owner-side execution is claimed in this publication. Software test status is NOT_TESTED until the owner executes the documented commands. The script's own synthetic controls do not qualify a real PRIME runtime.
- Files/state never touched: main branch ref, Item 005, Item 028, provisional Item 029, production ledgers, signing keys, local-only worktrees, unrelated repositories and existing 030–037 files.
- Why: provide complete executable source in the repository while clearly separating authored replacements from missing originals and preserving the evidence boundary.
- Commit: pending tree/commit creation; final SHA cannot be embedded in its own tree.
- Status: SOURCE PACKAGE AUTHORED; PUBLISHING; RUNTIME NOT_TESTED; PRIME NOT QUALIFIED.


## 2.17 Addendum: PRIME v7.0.1 Termux execution evidence recorded

- Change ID: CHG-027.
- Date / timezone: 2026-12-25; Africa/Johannesburg (UTC+02:00). Exact authoring time NOT_RECORDED.
- Owner instruction/source: explicit owner request in conversation to save all results in Git documents, update the change-and-why record, inspect numbered documents and add all required entries. The execution output and report contents were supplied by the owner in conversation.
- Repository / target branch / parent commit: `RalphCraythorne/Axi0mPr1me`; `work/prime-stest-suite-v1-20261225`; `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`.
- Branch review: all three visible remote branches were enumerated and pagination exhausted. `main` and `work/prime-stest-merge-record-20261225` both point to `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; the target branch points to `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`. Recursive trees were complete and not truncated: main 168 entries; merge-record 168 entries; target 172 entries. The target is one commit ahead of main and zero behind. The only relevant target-branch delta is the existing 038–041 suite plus companion updates to Items 000, 001 and 006. Relevant source and companion contents were inspected. No branch was merged, deleted, rebased or discarded.
- Numbering: Item 001 identified 042 as next available. No 042 path or same-purpose collision existed in any of the three inspected branch trees. Item 042 is allocated to `042_PRIME_V7_0_1_TERMUX_RUN_EVIDENCE.md`; next available number becomes 043. Item 028 remains RESERVED — NOT CREATED and was not searched for or modified. Item 029 remains RESERVED — PROVISIONAL; NOT CREATED and was not reused.
- Files and sections changed: new Item 042; Item 001 §6 register and §11 allocation record; Item 000 §2 core-document list, §6 change log and appended CHG-027 history; Item 006 §2.17; Item 009 §11 assessment. Item 005 and Items 002, 007 and 008 are unchanged. Item 007 is unchanged because no reviewer instructions changed. Item 008 is unchanged because this is owner-run test evidence, not an independent reviewer submission or owner disposition of review findings. Item 009 is updated because a named bounded test result now exists. Item 005 is unchanged because this run does not change system requirements or specification authority.
- Before / after: before, the owner had supplied console output showing the launcher reached RUN RESULT PASS, but the detailed per-case results and receipt verifier output had not yet been transcribed into the repository. After, Item 042 records the exact supplied run IDs, environment, all 14 case results, process probe, receipt-verifier result, source digests and evidence limitations; Item 009 records the bounded assessment; Items 000, 001 and 006 contain the matching history, allocation and rationale.
- Run identity: outer launcher run `PRIME_V7_0_1_20261225T013747Z_20189`; suite run `20261225T013806-bd734a5a`; start `2026-12-25T01:38:06.189642+00:00`; launcher finished `2026-12-25T01:38:08.846448+00:00`. Owner-reported Android evidence directory: `/storage/emulated/0/Download/_G_I_T_S_/_A_X_1_0_M__P_R_I_M_E_/PRIME_V7_0_1_TEST_PACKAGE/verification_out/PRIME_V7_0_1_20261225T013747Z_20189`.
- Environment and source: Android / Termux; Python `3.14.11`; Git `2.98.0`; repository `RalphCraythorne/Axi0mPr1me`; branch `work/prime-stest-suite-v1-20261225`; commit and remote branch head both `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`; TEST_ONLY profile; catalogue digest `sha256:326ae3845fca77f39e4c0d059e99f9aa1626532112fd82753d3ab349846b8b9d`. Manifest source SHA-256 values: Item 001 `bb29b8248aee43fc3890c13fc6a17b114628e64e49364b8e2d7768cfdd48ee7c`; Item 002 `e64ed25441d4efebe6701e9b46ad0a677ebe441a83b3a6128814110c3a7f1edc`; Item 005 `898422b9c8920311dbf923d09343d03d0cab7a0da503c7932e606fd3d0c64423`; 038 `fe7e602abba78d3c59101caa3f223ad62d3ea4f21d9ab4274a80a17174904b9e`; 039 `326ae3845fca77f39e4c0d059e99f9aa1626532112fd82753d3ab349846b8b9d`; 040 `718115fbfa9ef836bc1b531a40bb735eefafb8677e57c44aaa22529e03b7d71c`; 041 `b7edb61dcbee9a108d55fa1f3235e61bf0df3c7c1a27ea2ecd83e2a8ae606c36`.
- Tests actually reported: test listing exit 0; suite exit 0; receipt verifier exit 0. The results JSON reports 14 cases, 14 PASS, 0 FAIL. Skipped count was not reported and is recorded as NOT_REPORTED, not assumed zero. All individual case IDs and their specific evidence are in Item 042.
- Process probe: `timed_out=true`; `terminate_sent=true`; `sigkill_sent=false`; `reaped=true`; `exit_code=-15`; `normal_completion=false`. This is one local subprocess observation only.
- Receipt verifier: `verified=14`; `errors=[]`; `status=PASS`. It checks receipt structure and digest only. It does not establish signature validity, signer identity, authenticity, claim truth or external independence. The separate verifier source is not an independent external evaluator.
- Launcher diagnostics: an earlier clone attempt stopped on Git's dubious-ownership protection; the exact clone path was then trusted and verified against origin, branch, commit and clean status. The next launcher attempt stopped on an incorrect repository-root check. The subsequent run reported the expected checkout and governing-document checks PASS and completed the suite. These earlier blocks are retained as recovery history, not as failures of the 14 synthetic test cases.
- Evidence availability: the owner supplied the manifest, results, summary and verifier output text in conversation and reported the exact on-device evidence directory. The raw `receipts.jsonl`, complete raw output files and evidence-directory digest were not uploaded as files to this session; their Git-side byte identity is therefore NOT_AVAILABLE. Item 042 records the owner-supplied report, not a claim that those raw files have been copied into Git.
- Why: preserve the actual owner-run outcome in the permanent repository record, make test counts and per-case semantics inspectable, distinguish a passing synthetic harness from production qualification, and prevent a zero exit code or digest check from being overstated.
- Tests / validation for this documentation change: source and companion file contents fetched from the exact parent branch; exact branch inventory and recursive trees inspected; no software tests rerun by this documentation update. GitHub blob read-back and commit ancestry are to be verified after publication.
- Commit: pending creation; a commit cannot contain its own final SHA in its own tree.
- Status: OWNER-SUPPLIED RUN EVIDENCE RECORDED; 14/14 SYNTHETIC CONTROLS REPORTED PASS; RAW RECEIPT BYTES NOT IN GIT; LIVE PRIME ADAPTER NOT_TESTED; PRODUCTION PRIME NOT QUALIFIED.


## 2.18 Addendum: CHG-027 publication and read-back

- First publication commit adding Item 042 and the companion records: `0f2d50ec10ea3679745f724c23c678abb33aae2a`, parent `ec174f48830825cfecef81e2bfe3c4441c7bf7e7`.
- Follow-up commit correcting Item 009's unreported blocked-count field and updating PR #20's evidence description: `cd6b493dc8ee11371a9829b6d3c2c86bb67faab0`, parent `0f2d50ec10ea3679745f724c23c678abb33aae2a`.
- Read-back at branch head `cd6b493dc8ee11371a9829b6d3c2c86bb67faab0`: Item 000 blob `5e476484487a26dc6be8a4088be1d0a77962865d`; Item 001 blob `8658321718f8635d492a367dbc579c31037466b0`; Item 006 blob `569e03bb390b85158d6a5267beaad28c451c88ac`; Item 009 blob `1ed45ee1de5ecbcaa4a62b39d71bea2cbca352b6`; Item 042 blob `0cbbb4f4f87e5d34b37a27a27c20bfbfa1874c19`.
- Recursive tree at that branch head: 173 entries; `truncated=false`.
- Pull request #20: OPEN, DRAFT, NOT MERGED; head `cd6b493dc8ee11371a9829b6d3c2c86bb67faab0`. The PR description now records the owner-supplied 14/14 synthetic result and the evidence boundary.
- No change to `main`, Item 005, Item 028, Item 029, production data or any other branch. The commit that adds this addendum cannot include its own final SHA; its final SHA is reported in the publication response.
- Status: REPOSITORY PUBLICATION AND READ-BACK PASS; PR REVIEW PENDING; PRIME PRODUCTION QUALIFICATION NOT_ESTABLISHED.


## 2.19 Addendum: Windows Python project and script lifecycle rules

- Change ID: CHG-029.
- Date / timezone: 2026-12-25 / Africa/Johannesburg.
- Authority: Owner request to write explicit, idiot-proof project and script creation, Windows Python execution, routine validation, evidence collection and AI-assisted verification rules into the existing RULES authority.
- Repository / target branch / starting commit: RalphCraythorne/Axi0mPr1me; work/prime-stest-suite-v1-20261225; 91db5309f6734f75626788412ed98ba57a165f27.
- Branch review: all five visible remote branches were enumerated; their recursive trees were complete and not truncated. Item 002 had the same source blob on the inspected branch tips. Relevant branch differences in Items 000, 001, 006 and 009 were preserved; no conflicting Item 002 §17 was found. The target branch remains associated with open draft PR #20; main was not modified.
- Before: Item 002 §§2–16 governed file and script creation, but did not provide one end-to-end Windows Python procedure covering interpreter discovery, virtual environments, safe package management, staged validation, outcome taxonomy, raw evidence capture and the owner↔AI review loop.
- After: Item 002 is version 1.1.0 and now contains §17 with mandatory staged procedures for task declaration and authority; Git/source discovery; purpose-first file identity; Windows/PowerShell/Python discovery; isolated environments; static validation; unit/functional/integration testing; evidence capture; failure handling; user/AI evidence exchange; completion reporting; and a specific Windows run profile for PRIME v7.0.1.
- V7.0.1 relevance: the §17.14 profile directs Windows validation of existing Items 038–041 and requires a separately recorded Windows run rather than altering Android/Termux Item 042. It explicitly preserves the TEST_ONLY/synthetic boundary and prohibits treating these controls as live PRIME or production qualification.
- Files changed: 000_PROJECT_HISTORY.md; 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md; 006_CHANGE_AND_WHY_REGISTER.md.
- Impact: Item 000 UPDATED; Item 002 UPDATED; Item 006 UPDATED; Item 001 NOT_CHANGED (no file identity or number was allocated); Item 005 NOT_CHANGED; Item 009 NOT_CHANGED (no capability or qualification status changed); Items 038–042 NOT_CHANGED. No new numbered file was created; Item 001's next available number is unaffected.
- SWYDDWYS: the section uses declaration, authority, evidence and independent-verification principles. The separate source available to this authoring operation is marked draft/not frozen; it is not represented as a ratified Axi0mPr1me authority.
- Validation: source blob identities and branch state were checked before writing; full proposed text was built from the exact fetched files. This documentation change does not run Python, execute PRIME, test the new procedure on a Windows machine, or prove local Windows configuration. Git blob/commit/tree/read-back checks are recorded separately after publication.
- Files and systems not touched: main branch; Item 005; Item 009; Items 038–042; production runtime/data; local Windows filesystem; local Python installations; owner device evidence.
- Status: RULES TEXT AUTHORED; GIT PUBLICATION AND READ-BACK PENDING; WINDOWS EXECUTION NOT_TESTED; PRIME PRODUCTION QUALIFICATION UNCHANGED.


## 2.20 Cross-platform PRIME STEST operator experience and bootstrap correction

- Change ID: CHG-030.
- Date / timezone: 2026-12-25 / Africa/Johannesburg.
- Source / owner instruction: owner request to finish the existing semantic tester as one Python application for Windows, macOS, Linux and Android / Termux, with OS detection/confirmation and a generic launch menu.
- Repository / target branch / starting commit: RalphCraythorne/Axi0mPr1me; work/prime-stest-suite-v1-20261225; d8608516bce0c95cdf11c359e1fc73c93ff7fea5.
- Branch review: Items 031, 034 and 035 were compared against work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2 and their blob identities matched. The target recursive tree was complete (truncated=false; 173 entries). The target branch is the head of open draft PR #20. The existing 030–037 package is being amended; no new numbered identity is allocated.
- Before: Item 031 exposed only required CLI subcommands; it had no generic first-launch OS confirmation/menu. Item 034 documented a Windows-first launch. Item 030 hard-coded Item 001's next available number as 038, a stale preflight condition after the existing register advanced.
- After: Item 031 v1.1.0 detects Windows, macOS, Linux, Android and Android / Termux; displays the detected OS; asks the operator to confirm or select a display profile; and starts a generic menu when run without command-line arguments in an interactive terminal. The menu dispatches to the existing CLI handlers. A manual profile is display-only and cannot simulate another OS. Existing CLI commands remain available. Run manifests record actual detected platform details.
- Supporting changes: Item 035 v1.1.0 adds OS-detection and profile-selection tests; Item 034 v1.1.0 documents launch commands on all four OS families; Item 030 v1.0.1 reads Item 001's current next-number value rather than assuming 038; Item 002 v1.1.1 §17.16 defines cross-platform Python/menu rules.
- Files changed: 000_PROJECT_HISTORY.md; 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md; 006_CHANGE_AND_WHY_REGISTER.md; 030_PRIME_STEST_SUITE_BOOTSTRAP.ps1; 031_PRIME_STEST_SUITE_MSSV2.py; 034_PRIME_STEST_SUITE_README_MSSV2.md; 035_PRIME_STEST_UNIT_TESTS_MSSV2.py; .github/workflows/prime-stest-cross-platform.yml.
- Impact: Item 000 UPDATED; Item 001 NOT_CHANGED (no number or file identity allocated); Item 002 UPDATED; Item 005 NOT_CHANGED; Item 006 UPDATED; Items 030, 031, 034 and 035 UPDATED; Items 032, 033, 036 and 037 NOT_CHANGED. Items 038–042 are outside this semantic-tester change and remain unchanged.
- Cross-platform CI: added .github/workflows/prime-stest-cross-platform.yml with a Python 3.11 matrix for ubuntu-latest, macos-latest and windows-latest. It runs strict catalogue/architecture validation, Item 035 unit tests and the bounded harness self-test.
- Validation: source patches were constructed from exact target-branch file read-back. Runtime tests, CI, Windows PowerShell execution and actual Android / Termux execution remain PENDING until their own outputs are observed and retained. Selecting a platform display profile is not a platform test.
- Side effects / non-claims: menu launch, platform detection, catalogue validation, unit tests and harness self-test do not call an adapter. Only the explicit SUT-adapter menu option can invoke the selected adapter; it displays a warning and requires the operator to type RUN. No packages are installed. No production endpoint, production ledger or PRIME runtime is invoked by this source change. No production qualification changes.
- Files and systems not touched: Item 001, Item 005, Items 032–033, 036–037, Items 038–042, reserved Items 028 and 029, production data, signing keys and local device files.
- Why: provide one standard-library Python STEST interface across target operating systems, expose the existing test capabilities through an operator menu, and remove the stale Windows-bootstrap number assertion without consuming another file identity.
- Publication: pending commit and remote read-back.
- Status: SOURCE UPDATE PREPARED; RUNTIME / PLATFORM VALIDATION PENDING; LIVE PRIME ADAPTER NOT_TESTED; PRODUCTION QUALIFICATION UNCHANGED.


## 2.21 Addendum: cross-platform STEST CI and PowerShell 5.1 preflight evidence for CHG-030

- Change ID: CHG-030 evidence addendum; this extends §2.20 and does not allocate a new change ID.
- Date / timezone: 2026-12-25 / Africa/Johannesburg.
- Repository / branch: `RalphCraythorne/Axi0mPr1me`; `work/prime-stest-suite-v1-20261225`.
- Validated source commit: `633b1daf87806ab842269a25fad0f6074c7a91e1`.
- GitHub Actions run: [51736476632 — PRIME STEST cross-platform checks](https://github.com/RalphCraythorne/Axi0mPr1me/actions/runs/51736476632); overall conclusion SUCCESS. The run is attached to PR #20, which remains OPEN / DRAFT / NOT MERGED.
- Runner and interpreter results:
  - Windows: `windows-latest`; Python 3.11.9; 51 unit/contract tests executed; job SUCCESS.
  - macOS: `macos-latest`; Python 3.11.9; 51 unit/contract tests executed; job SUCCESS.
  - Linux: `ubuntu-latest`; Python 3.11.18; 51 unit/contract tests executed; job SUCCESS.
  - Total: 153 unit/contract test executions across the three hosted runner environments; all three jobs completed SUCCESS.
- Each job ran strict catalogue and static MSSV2 architecture validation; Item 035 unit/contract tests; and Item 031 bounded harness self-test. Each self-test reported: overall PASS; good control passed; 9 expected broken controls and 9 caught; independent receipt verification PASS for 15 receipts with zero problems; adversarial receipt checks PASS (valid receipt accepted, altered receipt rejected, duplicate JSON key rejected); L-1 PASS; L-2 PASS; L-3 PASS.
- L-1 boundary: one disposable locally spawned child process was terminated and reaped in each runner. This does not prove arbitrary thread or remote-process termination.
- L-2 boundary: a 2,000,001-byte payload was sent and received through local TCP loopback; source and receiver hashes matched, and the receiver chunk limit was observed. This does not prove remote/provider streaming or universal resource bounds.
- L-3 boundary: finite structured-proposition cases passed (declared alias, polarity, subject, temporal and unknown/abstention controls). Open-domain paraphrase equivalence, all languages, and all contexts remain NOT_PROVED.
- Receipt boundary: the verifier checked canonical body/sealed digest structure. It does not authenticate authorship, signer identity or claim truth; authenticity remains NOT_PROVED. The verifier is a separate implementation, not an external independent reviewer.
- Windows PowerShell: the Windows job executed the Windows PowerShell 5.1 parser against Item 030 and checked the Item 001 register field plus the presence of the existing STEST files. `POWERSHELL_51_PARSE=PASS`. This is a syntax and register preflight only; the optional PowerShell bootstrap was not run end-to-end with its environment setup and all modes.
- Retained CI evidence (all uploaded by run 51736476632; 30-day GitHub artifact retention):
  - Linux artifact ID `17827959784`; run `STEST-SELF-20261225T060400-7cc0a4d1`; 9,362 bytes; SHA-256 `0c773b5c0ce70569c5a34b0dc056fa7965eb170adf9d3357624594ecd7c29473`.
  - macOS artifact ID `17829126512`; run `STEST-SELF-20261225T060355-39f22b42`; 9,362 bytes; SHA-256 `7e8b7211a8c86c3cf4151de5d46df95686c9c925b199b45a47bab5cbb590ee0f`.
  - Windows artifact ID `17829860324`; run `STEST-SELF-20261225T060409-a754967f`; 9,307 bytes; SHA-256 `8210af6afec8ad01ac0ca73a4aa0a809b24d6e5e73012b5edf501bfab015c67a`.
  - Each archive contains `self_test_results.json`, `architecture_contract.json`, the 15-line `receipts.jsonl`, and valid/altered/malformed verifier fixtures.
- What this result proves: on these named GitHub-hosted Windows, macOS and Linux runner images with the recorded Python versions, the current STEST source passes the named catalogue, 51 unit/contract tests, bounded self-test and receipt-integrity controls. The Windows bootstrap parses under the runner's Windows PowerShell 5.1 host.
- What remains NOT_TESTED / NOT_PROVED:
  - Actual Item 031 execution on Android / Termux. The prior owner-supplied Item 042 evidence concerns the separate v7.0.1 package (Items 038–042), not this STEST harness.
  - An owner-operated interactive session on a physical Windows, macOS, Linux or Termux device.
  - End-to-end execution of Item 030's bootstrap in each declared mode, including isolated environment creation, evidence packaging and optional adapter operation.
  - The 57 catalogue specifications against a live PRIME adapter. Catalogue validation checks definitions and static structure; the CI self-test uses synthetic controls only.
  - Open-domain natural-language semantic equivalence, general AI reliability, live 39-engine dispatch, production activation matrix, production receipts/signing, promotion gates or production qualification.
- Side effects: CI used disposable hosted runners, temporary folders, loopback networking and synthetic data. Evidence was uploaded as workflow artifacts. It did not call a live PRIME endpoint, access owner device data, modify the production ledger or install third-party Python packages.
- Files and authority: no new numbered file was created; Items 001 and 005 were not modified. The update remains within existing STEST source/documentation and the unnumbered workflow. Reserved Items 028 and 029 remain untouched.
- Status: CROSS-PLATFORM HOSTED CI PASS (3/3); 153/153 UNIT/CONTRACT TEST EXECUTIONS PASS; WINDOWS POWERSHELL 5.1 PARSE/REGISTER PREFLIGHT PASS; ITEM 031 TERMUX NOT_TESTED; LIVE PRIME ADAPTER NOT_TESTED; OPEN-DOMAIN SEMANTICS NOT_PROVED; PRODUCTION NOT_QUALIFIED.


## 2.22 CHG-031 — master index, AI code-production rules, permanent branches and durable CI logs

- Repository/branch: `RalphCraythorne/Axi0mPr1me` / `work/prime-stest-suite-v1-20261225`; base `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; observed pre-update head `a34e6a7d04fa4d974935eb22b04d38165d9a92cd`; PR #20 OPEN / DRAFT / NOT MERGED.
- Five remote branches enumerated; all five recursive trees complete/untruncated. Main and merge-record branch identical; STEST 12 ahead/0 behind; Phase2 r2 24 ahead/0 behind; earlier Phase2 9 ahead/0 behind. See Item 001 §14. No branch merged/deleted/rewritten.
- Main branch API says `protected=false`; classic protection and rulesets could not be verified through connected API; rulesets endpoint returned plan restriction. Required-check enforcement NOT_VERIFIED.
- CI run 51736476632 SUCCESS for source commit `633b1daf87806ab842269a25fad0f6074c7a91e1`: Windows job 159937195845, 51 tests, 736 log lines / 51,883 chars, blob `23f5ae68aeedbaaa6de82b4d394aa8143574a1f5`; macOS job 159937196016, 51 tests, 706 lines / 48,417 chars, blob `2fc281c821bf74173aa204d1b52ae7f5ffa7e567`; Linux job 159937195559, 51 tests, 725 lines / 49,112 chars, blob `8865bd197dcd868fea135e69c27810c8e89e5b94`. Total 153/153 PASS. Strict catalogue/architecture PASS. Each self-test caught 9/9 negative controls, checked 15 receipt digests with zero problems, and passed L-1/L-2/L-3 within finite scopes. Windows PowerShell 5.1 parser/register PASS; full bootstrap NOT_TESTED.
- Raw logs committed under `evidence/prime_stest_ci/51736476632/`; manifest `manifest.json`. Three six-file ZIPs remain external artifacts with 30-day retention: Linux 17827959784, 9,362 bytes, SHA-256 `0c773b5c0ce70569c5a34b0dc056fa7965eb170adf9d3357624594ecd7c29473`; macOS 17829126512, 9,362 bytes, SHA-256 `7e8b7211a8c86c3cf4151de5d46df95686c9c925b199b45a47bab5cbb590ee0f`; Windows 17829860324, 9,307 bytes, SHA-256 `8210af6afec8ad01ac0ca73a4aa0a809b24d6e5e73012b5edf501bfab015c67a`. Each ZIP contains self-test report, architecture contract, 15 receipts and valid/altered/malformed verifier fixtures. Raw logs/manifest committed; ZIPs not committed.
- Logs contain Node.js 20 deprecation warnings for checkout/setup-python/upload-artifact; runner forced Node.js 24. No job failed.
- Item 001 §§12–15 joins authority navigation, software register, permanent branch registry and evidence register. Item 002 §18 defines mandatory AI/code-maker rules for declaration, requirements, design, implementation, tests, companion docs, manifests, automation and permanent branches.
- Added repository PR change-control workflow to check one JSON manifest, branch/base identity, exact declared path set and companion-record reasons. It is a CI check, not a mandatory merge gate while main is unprotected/unverified.
- STEST README now contains clone/run instructions for Windows, Termux, macOS and Linux. Items 038–042 are separate from 030–037; Item 042 Termux report does not prove Item 031 Termux execution.
- No Item 005 change; no new numbered file; Items 028/029 untouched; no owner device, live adapter, production endpoint, ledger or signing key touched.
- Status: LOGS/MANIFEST/REGISTERS/RULES COMMITTED TO WORK BRANCH; UPDATED PR VALIDATION PENDING; ITEM 031 TERMUX NOT_TESTED; LIVE ADAPTER NOT_TESTED; PRODUCTION NOT_QUALIFIED.


## 2.23 CHG-031 validation addendum — repository change-control and updated STEST head

- Updated branch head: `f4eacd20c4a60f92e0016c93e99c22bec7873dfc`.
- Repository change-control workflow: [run 51777768632](https://github.com/RalphCraythorne/Axi0mPr1me/actions/runs/51777768632) — SUCCESS.
- PRIME STEST cross-platform workflow: [run 51777768630](https://github.com/RalphCraythorne/Axi0mPr1me/actions/runs/51777768630) — SUCCESS.
- The machine-readable CHG-031 manifest declares 21 changed paths; an exact comparison against the PR diff returned 21/21 identical, with no missing or stale paths.
- Both workflows completed successfully on the updated PR head. The cross-platform suite re-ran on Windows, macOS and Linux; the earlier run 51736476632 remains the detailed per-job log and artifact evidence record.
- PR #20 remains OPEN / DRAFT / NOT MERGED. Item 031 Termux remains NOT_TESTED; live PRIME adapter remains NOT_TESTED; production remains NOT_QUALIFIED.


## 2.24 CHG-032 — project-package register, forward learning and troubleshooting lifecycle

**Why:** A purely historical change log is insufficient for future enhancement, debugging and maintenance. A large flat top-level file list also makes it harder for a human or a future AI to find the relevant part of one software component.

**Changed:** Item 001 now presents PRIME-STEST as one managed project package and adds a proposed project-package numbering model. A granular machine-readable project register is added at `projects/PRIME-STEST/PROJECT_REGISTER.json`. Item 002 §18 now requires findings and lessons to persist across future work, with defined finding types and minimum fields, and requires exact project run routes and safe automation. The STEST README points operators to the project register and ordered run route. Item 000 records the milestone.

**Numbering decision:** This is a proposal for owner review, not a renumbering instruction. Existing top-level Items 030–042 and filenames remain unchanged. No new numbered file is allocated. The suggested dotted IDs (e.g. `PRIME-STEST.001`) are project-local record identifiers, not top-level Item numbers. No legacy records are deleted or silently reclassified.

**Future operation:** Before every project change, read its project register and open findings. During work, add reproducible defects, root causes, workarounds, enhancements, platform constraints, test gaps and evidence. At closeout, link fixes to regression tests, commits and evidence, and retain unresolved risks with explicit next actions. Use the project's ordered OS/runtime/check route; automate safe checks and keep consequential actions gated.

**Status:** DOCUMENTATION UPDATE COMMITTED TO WORK BRANCH; PROPOSED NUMBERING MODEL AWAITS OWNER REVIEW; TERMUX ITEM 031 NOT_TESTED; LIVE ADAPTER NOT_TESTED; PRODUCTION NOT_QUALIFIED.


## 2.24.1 CHG-032 registry/manifest reconciliation

- Added CHG-032 to Item 001 §15 so the master evidence register points to the machine-readable project change manifest.
- Corrected the CHG-032 manifest to declare the complete 23-path PR #20 diff against main, because the repository workflow validates the complete PR diff rather than only the last commit.
- The manifest base is main commit `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`; branch-head snapshot `80fbd1a393a62d267f7d2a139adb4958d97b00ac` is recorded separately.
- This reconciliation is documentation/manifest-only. It does not approve the proposed dotted numbering scheme or change any legacy file identity.


## 2.25 CHG-033 — change-control manifest selector defect and durable finding

- **Finding:** FND-001, recorded in `projects/PRIME-STEST/PROJECT_REGISTER.json`.
- **Observed failure:** Actions run 51778816072 failed because the workflow required exactly one changed JSON manifest. PR #20 legitimately contains multiple change manifests, including retained CHG-031 and CHG-032 records.
- **Root cause:** the workflow treated the number of historical manifests as the number of active PR manifests.
- **Correction:** require exactly one manifest explicitly marked `pr_manifest: true`; allow other changed manifests to remain as historical records; validate the active manifest against the complete PR diff and companion matrix. CHG-031 is marked historical; CHG-032 is the active PR manifest.
- **Regression requirement:** the current PR must pass with two manifests present and one active designation. Zero or multiple active manifests must fail closed.
- **Why retained:** this is a reusable governance lesson for every future project branch and AI-assisted change, not merely an STEST incident.
- **Status:** FIX COMMITTED TO WORK BRANCH; LATEST CI REGRESSION PENDING. No main merge or production action.


## 2.25.1 CHG-033 validation closeout

- Repository change-control run [51779048537](https://github.com/RalphCraythorne/Axi0mPr1me/actions/runs/51779048537): SUCCESS. The workflow selected exactly one `pr_manifest=true` complete-PR manifest, retained the historical CHG-031 manifest, and validated the complete declared 23-path PR diff.
- Cross-platform STEST run [51779048524](https://github.com/RalphCraythorne/Axi0mPr1me/actions/runs/51779048524): SUCCESS — Ubuntu, Windows and macOS jobs all completed successfully.
- FND-001 is marked RESOLVED with the failed-run evidence, cause, correction, regression result and remaining merge-gate limitation retained in the project register.
- These are hosted CI results. Item 031 Termux remains NOT_TESTED; live PRIME adapter remains NOT_TESTED; production remains NOT_QUALIFIED.


## 2.26 CHG-028 — Phase 2 v0.2.1 static remediation branch integrated

- Source branches: work/axiomprime/phase2-canonical-serialization-remediation-20261225 and work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2.
- Integrated source head: r2 commit 5267694c75195c4d0950580996af941c44b78ace; earlier audit head 8b42b16fd8ea340c86367cf5df9d87e7017158c8.
- Source correction: deterministic mapping serialization, fixed record field order, NFC key-collision rejection, Decimal formatting without context rounding, explicit SQLite connection closure, corrected package entry point and regression test definitions. The runner fails closed and does not perform Step B.
- The r1 and r2 source/test files are functionally identical apart from publication-header differences; r2 contains the later publication headers and later Phase 2 documentation addenda. Both histories are preserved as merge parents; r1 remains a superseded audit branch.
- Phase 2 documents retained: docs/PHASE2_FOUNDATION_0_2_0_GIT_HANDOVER.md; docs/phase2/IMPLEMENTATION_PHASE_PLAN.md; docs/phase2/RECONCILIATION_AND_AMENDMENT_REGISTER.md; docs/phase2/RECORD_HASH_FRAMING_DECISION.md; phase2-testonly/README.md; phase2-testonly/pyproject.toml; phase2-testonly/scripts/RUN_PHASE2_TESTONLY.ps1; source modules and tests.
- Hash framing remains TEST_ONLY and unratified; open decision O-11 remains OPEN. Historical archive equivalence remains NOT_PROVED.
- Tests: regression tests NOT_RUN; PowerShell Step B NOT_RUN / BLOCKED; no production adapter, ledger, signing key, matrix or MODE 1 promotion was used. Phase 2 remains PARTIAL / TEST_ONLY; production remains NOT_QUALIFIED.

### 2.26.1 Phase 2 publication and preservation evidence

The r2 branch recorded read-back of its 14 intended paths and append-only restoration of four historical Phase 2 companion documents. The source correction is a static candidate, not a runtime result. The r2 branch also disclosed a prior process deviation involving an impermissible reserved-path predicate; that disclosure is retained in the source branch history and MUST NOT be represented as a clean procedural pass. No content was created or changed for the reserved identity. The source branches are retained for audit.

## 2.27 CHG-034 — branch, document and register consolidation; Item 043

**Owner authority:** explicit owner instruction on 2026-12-25 to consolidate all related branches and documents, use Item 043, and maintain one master register.

**Base / working branch:** repository RalphCraythorne/Axi0mPr1me; canonical work branch work/axiomprime/project-consolidation-item-043-20261225; base STEST head fd714e00351197486b73926b6ef4952f20c0d4ad.

**Branch integration:** merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043 records the STEST, Phase 2 r2 and earlier Phase 2 branch histories as parents. Corrective commit 35fb39517c76a21708fa73dd593d98c0d2d31c8d restored the newer STEST versions of Item 002 and Items 030–042 after the Phase 2 tree overlay. Item 043 was created by commit 047b20b02369bad53dddd387fc6e61e497763efb. The integration branch is the canonical active branch; main has not been changed.

**Register decision:** Item 001 is the sole project/file/branch/evidence master register. The contents of projects/PRIME-STEST/PROJECT_REGISTER.json are transferred into Item 001 §§13.1–13.5. The separate JSON file is retired after read-back; the previous dotted project-local numbering proposal is NOT_ADOPTED. Historical manifests and earlier log entries remain unchanged as historical records. Items 000, 006 and 008 remain specialised history/change/review records.

**Architecture integration:** Item 043 records the nine owner requirements and external AI review prompt. Item 005 V2.1.0 candidate receives amendments for episode isolation, function-specific banks, append-only storage, registry addresses/provenance, per-bank record hash chains, immutable correction, candidate learning, reconstruction verification and shared concept references. Item 002 receives the one-register and canonical-branch operating rules. Item 007 receives the external-review scope. Item 009 records the evidence-bounded status.

**Tests and evidence:** branch/tree/read-back evidence is recorded separately from test evidence. The Phase 2 regression tests remain NOT_RUN; Step B remains BLOCKED. The STEST hosted CI results apply only to their original exact commits and finite test scope. A fresh CI run on the final consolidated PR head is required. External AI review is NOT_SENT. No live PRIME adapter, production dispatch, signed production receipt or production qualification is claimed.

**Files and records:** Item 000, Item 001, Item 002, Item 005, Item 006, Item 007, Item 009, Item 034, Item 043, evidence/change_control/CHG-034-architecture-requirements-consolidation.json, Phase 2 documentation/source paths, STEST files/evidence, and retirement of the separate project-register JSON. The active CHG-034 manifest declares 37 exact paths including itself; the final PR diff must be compared against that set and the changed files read back.

**Status:** PR #21 MERGED TO MAIN; PR #20 MERGED AS ANCESTOR; MAIN HEAD 561ce415d91f062dfeb9498a6379b97a25e28d3b; CI PASS ON FINAL PR HEAD 718c66481c4dc3f90fabc5ed890ebc7302ef5d63; PHASE 2 TESTS NOT_RUN; STEP B BLOCKED; PRODUCTION NOT_QUALIFIED.


### 2.27.1 CHG-034 repository change-control failures and corrections

**Run 51832313235 — FAIL; head 82e63260f70f9358d0eb96609c7090c8b0604877.** First error: the workflow found two manifests marked pr_manifest=true: CHG-032 and CHG-034. Root cause: CHG-032 was the active manifest for the earlier PR #20 and was carried into the consolidated branch without being reclassified for PR #21. Correction: the consolidated-branch copy of CHG-032 was changed to pr_manifest=false and given an explicit manifest lifecycle showing it was active for PR #20 and historical for PR #21; its original blob remains in Git history. CHG-034 remains the sole active manifest.

**Run 51832439212 — FAIL; head bcdd0046a2bdfa7815a99e021078a65c31e12037.** First error after the active-manifest correction: CHG-034 lacked required manifest fields validation and limitations. Root cause: the new manifest was not complete against the repository workflow schema. Correction: add both required fields with evidence-bounded validation states and explicit limitations. The corrected manifest has been pushed; the next repository change-control run must verify it on the exact new head.

**Related cross-platform evidence:** run 51832313250 SUCCESS on head 82e63260f70f9358d0eb96609c7090c8b0604877; run 51832393454 SUCCESS on head c48ffc3b223dc9bc50656ad11242e349df46e07c; run 51832439217 was IN_PROGRESS on head bcdd0046a2bdfa7815a99e021078a65c31e12037 at the time of this addendum. These do not replace the required final-head run.

**Status:** FAILURES DISCLOSED; CAUSES IDENTIFIED; MANIFEST CORRECTIONS PUSHED; FINAL CHANGE-CONTROL RERUN PENDING. Do not report repository change-control PASS until the exact final PR head succeeds.


### 2.27.2 CHG-034 successful workflow rerun on the corrected manifest

After the two disclosed change-control failures and their corrections, the exact PR #21 head 0896f71a8647724282eb92bdb4e6d43909104100 passed:

- Repository change-control: run 51832513333 — SUCCESS.
- PRIME STEST cross-platform checks: run 51832513323 — SUCCESS.

The repository change-control run verified the single active CHG-034 manifest, exact 37-path PR diff, required companion records, Item 001 update and branch registration. The cross-platform run passed on the same exact head. These results apply to commit 0896f71a8647724282eb92bdb4e6d43909104100. Any subsequent branch commit requires fresh exact-head checks before merge. Phase 2 v0.2.1 regression tests remain NOT_RUN; Step B remains BLOCKED; production remains NOT_QUALIFIED.


### 2.27.3 CHG-034 source-document and lineage inventory

The consolidated repository tree contains 82 Markdown documents. The current governing documents, MSSV2 lineage, source-integration review, STEST package, Phase 2 documents, source inventory, migration status records, and key source-project architecture documents were inspected for this change. Item 043 now identifies the wider historical document set for independent review and requires authority/date classification.

The source inventory reports 34 files imported from seven source projects; several source repositories contain thousands of tree entries and 25 additional repositories still require tree inspection. Full external source migration, duplicate resolution, file-type sorting and original Git-history preservation remain NOT_DONE. No external source repository was changed. The 10-PRIME 49-component lineage, 10-PRIME-39 39-identity/68-class lineage, ACTION workstream collection and Axi0mPr1me 39-engine architecture remain distinct. No incompatible engine model was merged.

**Status:** REPOSITORY DOCUMENT TREE ENUMERATED; RELEVANT AUTHORITY/SOURCE DOCS REVIEWED; HISTORICAL DOCUMENTS PRESERVED; EXTERNAL REPOSITORY REVIEW AND MIGRATION PARTIAL.


### 2.27.4 CHG-034 Phase 2 documentation reconciliation

The Phase 2 r1 and r2 branches contained identical package source/test contents apart from publication-header differences, but their handover and implementation-plan documents were not identical. The r1 handover/plan correctly identified Item 005 MSSV2 V2.0.0 as current normative authority and V1.0.1 as historical lineage. The r2 handover/plan contained stale V1.0.1 top-level authority wording and a source-archive reconstruction command pointing to implementation/source/ chunks absent from the repository tree.

The consolidated branch uses the corrected authority lineage and reconciles the useful r2 source-review detail. It updates docs/PHASE2_FOUNDATION_0_2_0_GIT_HANDOVER.md, docs/phase2/IMPLEMENTATION_PHASE_PLAN.md, docs/phase2/RECONCILIATION_AND_AMENDMENT_REGISTER.md and phase2-testonly/README.md. The handover now records 13 OPEN decisions and 9 NOT_AVAILABLE inputs from the authoritative CSV files, marks the historical 45-test result as limited to the old 0.2.0 ZIP, removes the unavailable archive reconstruction command, and states that the current v0.2.1 tests remain NOT_RUN. The Phase 2 README now points to the canonical consolidation branch and explicitly lists the Item 043 architecture requirements it does not implement.

This is a documentation reconciliation only. No Phase 2 runtime test was run, no source archive was reconstructed, no hash framing was ratified and no production qualification was granted.


## 2.28 CHG-035 — post-merge register and handover receipt

**PR #21:** MERGED into main using the merge method. Merge commit: 561ce415d91f062dfeb9498a6379b97a25e28d3b. Final tested PR head: 718c66481c4dc3f90fabc5ed890ebc7302ef5d63. Repository change-control run 51833297045 SUCCESS and PRIME STEST cross-platform run 51833297112 SUCCESS on that exact head.

**PR #20:** GitHub reports MERGED as an ancestor of the consolidation history; merge commit 125d2d223a6dde2856c13b9f8cadde4b24d5b043. Its STEST content is included in PR #21's merge ancestry.

**Main read-back:** main points to 561ce415d91f062dfeb9498a6379b97a25e28d3b. The recursive tree contains 188 entries, truncated=false; Item 043 is present; Phase 2 source is present; projects/PRIME-STEST/PROJECT_REGISTER.json is absent. Item 001 is the single master register. The four original work branches are retained as historical/audit references; main is now the canonical integration branch.

**Remaining:** Phase 2 v0.2.1 regression tests NOT_RUN; Step B BLOCKED; Item 031 Termux NOT_TESTED; external AI review NOT_SENT; 25 external source repositories remain to be inspected; production NOT_QUALIFIED. These states are unchanged by the merge.

**PR #22:** created as a documentation-only post-merge register/handover receipt from main. Its manifest is CHG-035. Its final merge state/hash are recorded in GitHub PR metadata, which is the external receipt for this self-referential merge event. No production code or runtime behaviour is changed by this follow-up.


### 2.28.1 STEST provenance headers after mainline merge

After PR #21 merged, the current-publication metadata in Items 030–042 was reconciled. Source-branch provenance and original source commit identities are retained; current branch/publication fields now identify main and merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b. Item 032 and Item 039 JSON metadata carry the same source/current-branch distinction. Item 041's clone/run instructions now use main. The Item 001 file register records the merged versions and TEST_ONLY boundaries. These are header and documentation updates; no STEST runtime logic was changed in this post-merge receipt.


### 2.28.2 CHG-035 workflow failures and corrections

**Repository change-control run 51834080997 — FAIL; head 44f8dfbd53ffad9cf15702c6e60f39debdf90769.** First errors: the declared path list did not match the PR diff, and the PR branch was not recorded in Item 001. The path mismatch occurred because the STEST provenance-header files were added after the original nine-path manifest. The manifest was expanded to the exact 21-path diff. The missing branch record was corrected by adding work/axiomprime/item-043-merge-record-20261225 to Item 001 §14.

**Repository change-control run 51834121010 — FAIL; head 340a0c6f515ca44bb940a1131a3067a29bc6bacf.** First error: PR branch not recorded in Item 001. The branch row was still missing at that exact head; it was then added. The final branch record is now present in Item 001.

**PRIME STEST cross-platform run 51834120997 — FAIL on all three OS jobs.** First error: SyntaxError at line 25 of Item 031, because the newly added GIT SOURCE BRANCH metadata line lacked a Python comment marker. The same header edit affected the Python source files. Correction: source-branch metadata lines are now comments in the affected Python files; the PowerShell line is also safely commented. No runtime logic was changed.

The corrected branch and source headers are pushed. Current-head change-control and cross-platform reruns are required before PR #22 can merge. Do not claim PASS for the failed runs above.


## 2.29 CHG-036 — AXIOM MSSV coverage and component-branch architecture

**Date / owner direction:** 2026-12-26. The owner directed a coherent Axi0mPr1me architecture/project structure based on the complete applicable MSSV, its engines, fields, domains, modes, ARC ORC lifecycle, capabilities, phases and source lineages. The owner specifically rejected the earlier assistant allocation of 050–056 to unrelated side-project source snapshots.

**Base:** RalphCraythorne/Axi0mPr1me, main 508d371c808d37c90f77245de287e1f0b7c8fa3d; governance working branch work/axiomprime/architecture-restructure-20261226.

**Changed governance design:**
- Keep Item 001 as the sole main-level master register, Item 002 as the single general operating/code/Git instruction authority, and Item 005 as the normative architecture authority.
- Preserve the operative Item 005 V2.0.0 ratified baseline on main. Designate spec/mssv-next for future MSSV successor development; V2.1.0 remains unratified.
- Allocate six sequential main-level component identities 044–049 to PRIME runtime core, ARC ORC, semantic tester/qualification, evidence/trust/security, data/memory/provenance, and input/reasoning/workbench.
- Permit NNN.NN branch-local items and an NNN.00 local index only within those permanent component branches; local indexes remain subordinate to Item 001.
- Map every Item 005 area from §§0–23 and Appendices A–F, together with V2.1.0 candidate amendments -01 through -35, to component responsibilities, tests and evidence in Item 001 §13.8.
- Use MSSV Phases 1–9 in Item 005 §23 as the sequential build programme. Phase branches are temporary and created only when active; Phase 2 record/ledger evidence receives a dedicated Phase 2 destination.
- Designate archive/source-corpus as a read-only source-preservation branch, created only when a verified archive package is ready.

**Source-lineage treatment:** the seven existing project/* snapshot branches for 10-PRIME, 10-PRIME-39, ACTION, M2M, PCO, COG2 and DRME are preserved unchanged. The previous labels 050–056 are not allocated Axi0mPr1me main-level project identities. Their source folders remain in main. No cleanup or merge is authorised by CHG-036.

**Phase 2 local evidence:** the owner supplied paths under the local axiom_evidence folder, including cross-process initialisation result JSON, stress scripts, process-round logs, baseline/concurrent-writer logs, pytest/logger diagnostics, patches, diffs and source snapshots. They are classified in Item 001 §13.8 as Phase 2 record/ledger evidence. Exact file bytes were not accessed, imported, hashed or re-executed in this change. They remain NOT_IMPORTED / NOT_HASHED / NOT_REVIEWED. The current Phase 2 v0.2.1 candidate remains TEST_ONLY/PARTIAL; its regression tests remain NOT_RUN and Step B remains BLOCKED.

**Source review findings used for the map:** the ACTION repository main tree was read with 1,090 entries and truncated=false; its Folder 22 contains 0reconstruct1.py, 0selfheal1.py, curn_universal_importer.py and its status record; Folder 01 contains authority/mode source candidates; Folder 04 contains the 68-class collection and AB0UT registry candidates; Folder 13 contains the reasoning candidate and its recorded 39-test suite; and EXPERIMENT/ contains the PRIME global branch-reading guide and TPR-001 research documents. The 10-PRIME, 10-PRIME-39, CURN, M2M, COG2, DRME and PCO repositories remain separate source lineages. This inventory does not imply full semantic source review or runtime integration.

**Tests and limitations:** governance/documentation and register changes only. No runtime tests, source-code tests, Phase 2 tests, independent review or production qualification were run. The local Z: evidence collection was not accessed. CI is pending exact PR head. Main is not changed. The seven source-snapshot branches remain intact. The earlier incorrect working branches are retained as audit records and are not approved for merge.

**Status:** DOCUMENTATION/REGISTER PROPOSAL FOR OWNER REVIEW; MSSV COVERAGE MAP ADDED; COMPONENT BRANCHES 044–049 ALLOCATED BUT NOT CREATED; PHASE 2 LOCAL EVIDENCE NOT_IMPORTED; NO MAIN MERGE; RUNTIME/PRODUCTION STATUS UNCHANGED.

**Branch creation follow-up:** created spec/mssv-next, phase/02-record-ledger and archive/source-corpus from main commit 508d371c808d37c90f77245de287e1f0b7c8fa3d. The three refs initially point to the same verified baseline. spec/mssv-next is reserved for successor-authoring and contains no new MSSV candidate commit. phase/02-record-ledger starts from the existing Phase 2 code/documentation baseline; local axiom_evidence bytes remain NOT_IMPORTED/NOT_HASHED/NOT_REVIEWED. archive/source-corpus is a preservation starting point only; source inventory and archive completeness remain NOT_PROVED. No component branches 044–049 have yet been created.

## 2.30 CHG-037 — Activate Phase 2 delivery and add isolated cross-platform tests

**Date:** 2026-12-26  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Base:** `main` / `phase/02-record-ledger` at `2642eb61b8599bfcfff69d2db7953f4c8bb52301`.  
**Working branch:** `phase/02-record-ledger`.

### Reason

The Phase 2 source and tests were present in the canonical tree, but the delivery branch was two commits behind `main` and had no unique commits. The existing Windows local Step B runner remains intentionally fail-closed because Item 028 is RESERVED — NOT CREATED. A separate CI route is required to produce an actual execution result without searching for, recreating or substituting Item 028.

### Change

1. Fast-forwarded `phase/02-record-ledger` from `e8d162b2b29a004c86616d4176e54c9268a7d933` to `2642eb61b8599bfcfff69d2db7953f4c8bb52301` with `force=false`. No branch-unique commit was discarded.
2. Added `.github/workflows/phase2-testonly.yml` to run the package tests on Windows Server 2022 and Ubuntu 24.04 using Python 3.11.9.
3. Added `phase2-testonly/requirements-test.txt` with exact versions and SHA-256 wheel hashes for pytest and its transitive runtime dependencies. Installation uses `--require-hashes`, `--only-binary=:all:` and `--no-deps`.
4. Changed the optional development requirement in `phase2-testonly/pyproject.toml` from an open-ended pytest range to `pytest==8.4.2`.
5. The workflow copies the tracked package into `RUNNER_TEMP`, creates a virtual environment there, and runs the tests, self-check and demo against that isolated copy. JUnit and environment metadata are uploaded as run evidence. It has read-only repository permissions and no repository credentials or production secrets.

### Exact source scope

No PRIME runtime `.py` source, Item 005 specification, production data, signing key, Item 028, main branch or local Z: file is changed. The test package remains TEST_ONLY. This workflow tests the current Phase 2 candidate; it does not claim a production ledger, durable ARC event, event hash chain, ratified hash framing or full §23.1 acceptance.

### Companion-record disposition

- Item 000: updated with the corresponding chronological event.
- Item 001: updated live main head and Phase 2 branch state.
- Item 002: unchanged; its local Step B and Item 028 rules remain in force.
- Item 005: unchanged; V2.0.0 remains operative.
- Item 006: this change record.
- Items 007 and 008: unchanged; no independent review or owner review decision is created by CI.
- Item 009: initial execution assessment is pending actual Actions output; it must be updated only from retained run evidence.

### Validation and limitations

- Git branch fast-forward/read-back: PASS.
- Workflow source and dependency-lock static review: completed before publication.
- GitHub Actions tests: PENDING at initial publication; no test result is claimed here.
- Local Windows Step B: BLOCKED / NOT_RUN.
- Local Phase 2 evidence: NOT_IMPORTED / NOT_HASHED / NOT_REVIEWED.
- Production qualification: NOT_QUALIFIED.
- Remaining technical gap: Phase 2 currently writes a ten-field record to SQLite and verifies row-level content/metadata/identity hashes on read-back. It does not yet append and verify the durable ARC event/hash chain required by Item 005 §23.1.

**Status:** IMPLEMENTATION-TEST AUTOMATION PUBLISHED TO PHASE 2 BRANCH; CI PENDING; TEST_ONLY; MAIN UNCHANGED.

### 2.30.1 First hosted Phase 2 TEST_ONLY run — 51998201370

**Commit tested:** `f893d513aa1aa1c26dd376afe682b8de2b3b5877`  
**Runners:** Windows Server 2022 and Ubuntu 24.04; Python 3.11.9 on both.

| Check | Windows | Ubuntu |
|---|---|---|
| Temporary source copy and venv | PASS | PASS |
| Hash-locked dependency install | PASS | PASS |
| `pip check` | PASS | PASS |
| pytest | FAIL — 16 PASS / 1 FAIL | FAIL — 16 PASS / 1 FAIL |
| TEST_ONLY self-check | PASS | PASS |
| Temporary SQLite demo/read-back | PASS | PASS |
| Evidence artifact upload | PASS | PASS |

**Failure diagnosis:** Both runners failed `test_metadata_time_bound_into_identity` at the same assertion. The test committed two separate records and compared their content hashes while the automatically allocated `SEQUENCE` changed from 1 to 2. Since SEQUENCE is part of the canonical ten-field record, the different content hashes are expected. The test's intended assertion is that changing only external metadata, while holding the exact record (including sequence) constant, leaves the content hash unchanged but changes the metadata hash and identity hash.

**Correction:** The test now uses the exact record returned by one commit for both digest calculations and varies only the metadata object. No production source algorithm is changed by this correction. Rerun is pending.

**Artifacts:** Windows artifact `17931626043`, SHA-256 `5abea99482590e67cb99492b4af12e1aab414db3b9c61d00b55e5b841be74c97`; Ubuntu artifact `17930798157`, SHA-256 `f66083489839a9a826a90012e24f65d146e956f8b016463edc9a52b6da0f9775`. Both are retained by GitHub Actions for 30 days.

**Disposition:** The initial test suite is FAIL (16/17) on both OSes. The self-check/demo passes do not override the test failure. The corrected test requires a new run before PASS can be reported. Production remains NOT_QUALIFIED.

### 2.30.2 Corrected hosted Phase 2 TEST_ONLY rerun — PASS

**Validated commit:** `49ac22af0ade6baa85909bc4cb1a762f8687f3d8`  
**GitHub Actions run:** `51998575248`  
**Platforms:** Windows Server 2022 and Ubuntu 24.04  
**Python:** 3.11.9 on both platforms.

| Check | Windows | Ubuntu |
|---|---|---|
| Temporary source copy and isolated virtual environment | PASS | PASS |
| Hash-locked dependency install | PASS | PASS |
| `pip check` | PASS | PASS |
| pytest | PASS — 17/17 | PASS — 17/17 |
| TEST_ONLY self-check | PASS | PASS |
| Temporary SQLite demo and read-back verification | PASS | PASS |
| Evidence artifact upload | PASS | PASS |

**Correction under test:** the first attempt (run `51998201370`) failed 1 of 17 tests on both platforms because the test compared the content hashes of two distinct records with different SEQUENCE values. Since SEQUENCE is one of the ten canonical fields, that equality assertion was invalid. The corrected test computes both digest triplets over the exact same committed record and varies only external metadata. The record content hash remains equal; metadata and identity hashes differ. No production digest/ledger algorithm was changed.

**Evidence artifacts:**

| Platform | Artifact ID | SHA-256 |
|---|---:|---|
| Windows Server 2022 | `17931389253` | `e046bfe260cf04aa5453567fdc67c6864211a42c8db82a162a6ad39132616c88` |
| Ubuntu 24.04 | `17931089330` | `b9d3802a2b0ccb4c840119e9d2815e42d0f9d972ffb17bd4bcb5f837d515a209` |

Artifacts are retained by GitHub Actions for 30 days from upload. The run passes only the bounded Phase 2 TEST_ONLY suite in the stated hosted environments.

**Limitations unchanged:** no owner-local Windows Step B execution; Item 028 remains RESERVED — NOT CREATED; owner-supplied local `axiom_evidence` bytes remain NOT_IMPORTED / NOT_HASHED / NOT_REVIEWED; hash framing remains unratified; the source does not yet append and verify the durable ARC event/hash chain required by Item 005 §23.1; production remains NOT_QUALIFIED.

### 2.30.3 Hardened workflow rerun — PASS

**Commit:** `afebfb27fe6141ac3e648b19956e7d66c46c2f95`  
**GitHub Actions run:** `51999390697`  
**Platforms:** Windows Server 2022 and Ubuntu 24.04.

The workflow now pins the exact action commits:
- `actions/checkout`: `3d3c42e5aac5ba805825da76410c181273ba90b1` (v7.0.1)
- `actions/setup-python`: `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` (v7.1.0)
- `actions/upload-artifact`: `cf430e030ddbb5b0abf93d22962f4752f3646cd9` (v7.0.2)

Checkout explicitly sets `persist-credentials: false`. The run logs confirm the actions executed at the expected SHAs. There is no Node 20 deprecation warning in either job log.

| Check | Windows | Ubuntu |
|---|---|---|
| Immutable action pins / checkout credential persistence disabled | PASS | PASS |
| Hash-locked dependency installation and `pip check` | PASS | PASS |
| pytest | PASS — 17/17 | PASS — 17/17 |
| TEST_ONLY self-check | PASS | PASS |
| Temporary SQLite demo/read-back | PASS | PASS |
| Evidence upload | PASS | PASS |

| Platform | Artifact ID | SHA-256 |
|---|---:|---|
| Windows Server 2022 | `17931933187` | `70a295c74339a66310acc26d00575a6f61cbd3c0dda60e2171769567bc7cfa46` |
| Ubuntu 24.04 | `17932446200` | `69900199bfb20472c915c8d35f9bc353ec4e5729f3bd45bb6acb4ca5b8ce262f` |

This rerun validates the hardened workflow on the same Phase 2 TEST_ONLY package. It does not expand the source's implementation scope or production qualification.

### 2.30.4 Source-header traceability preflight

The Phase 2 test module's header now carries both the descriptive Item 002 field labels and the exact machine-readable marker names required by `.github/workflows/repository-change-control.yml`: `MSSV_DOCUMENT`, `MSSV_VERSION`, `MSSV_STATUS`, `MSSV_SOURCE_REF`, `MSSV_SOURCE_BLOB`, `MSSV_REQUIREMENTS`, `COMPONENT_ID_AND_RESPONSIBILITY` and `IMPLEMENTATION_SCOPE`. This is metadata-only; no test logic or ledger implementation changed. The next PR-head change-control and Phase 2 CI runs will verify the complete branch diff.

### 2.30.5 PR change-control ref correction

PR run `52000117869` failed at the MSSV source-ref lookup because the workflow checks out remote refs into `origin/*` and does not create a local `main` ref. The declared Item 005 blob SHA was correct, but the branch name was not resolvable in that CI checkout. CHG-037 now uses `origin/main` for `mssv_traceability.specification_ref` and in the source's exact `MSSV_SOURCE_REF` header marker. The base commit remains `2642eb61b8599bfcfff69d2db7953f4c8bb52301`; the Item 005 blob remains unchanged. This change is reference metadata only. New change-control and Phase 2 PR checks are required.



## 2.31 CHG-038 — Add Item 050 source integration and migration register

**Date:** 2026-12-27  
**Owner direction:** Explicit owner instruction to create main-level Item 050 now, discard the unrelated/stale PR branch edits, and preserve existing source lineages.  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Target:** `main`  
**Base:** `2642eb61b8599bfcfff69d2db7953f4c8bb52301`  
**Changed paths:** `000_PROJECT_HISTORY.md`; `001_NUMBERING_AND_NAMING_STANDARD.md`; `006_CHANGE_AND_WHY_REGISTER.md`; `050_AXIOMPRIME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN.md`; `evidence/change_control/CHG-038-axiomprime-source-integration.json`.

**Change:** Added Item 050 as the normal sequential main-level governance document. Updated Item 001's master file register and next-number value to 051. Added this change record and the matching Item 000 history entry. The Item 050 source inventory records 13 repositories and 100 visible branch refs at the census point, but does not claim every branch tree or file was fully audited. Candidate implementation is routed to existing components 044–049; no seventh component or new canonical engine is created.

**Disposition of PR #25:** The five-file draft PR was not merged wholesale. Its Item 050 document was retained and its metadata corrected for canonical publication. Stale/overlapping edits from the PR to Items 000, 001 and 006 were not copied; only the minimum matching companion entries above were applied. The conflicting CHG-037 identifier was not reused; this change uses CHG-038. PR closure and working-ref deletion are recorded separately from this content change.

**Validation:** GitHub source-file read-back supplied the exact Item 050 document from the working branch and the current main versions of Items 000, 001 and 006. The final content writes and read-back must be checked after commit. No source runtime was imported or executed. No migration tests, runtime tests, independent review, benchmark or production qualification was performed. Status: GOVERNANCE_DOCUMENT_ADDED; SOURCE_INVENTORY_PARTIAL; CODE_IMPORT_NOT_STARTED; TESTS_NOT_RUN; PRODUCTION_NOT_QUALIFIED.

**Preservation:** The seven historical `project/*` source snapshot branches remain untouched. No source repository, source branch, source folder, Item 005 content, production data or local drive was modified. No Item 051 was created.


### 2.29.2 CHG-036 component branch read-back and register correction — 2026-12-27

GitHub read-back verified the six permanent component refs 044–049. Each ref has a complete, non-truncated recursive tree and exactly three component-local starter files: `NNN.00_PROJECT_REGISTER.json`, `NNN.01_README.md` and `NNN.02_STATUS_AND_NEXT_ACTION.md`. Exact head SHAs are recorded in Item 001 §14. The earlier `ALLOCATED; NOT_CREATED` statements describe the state before branch creation and are superseded by the current read-back. The starter files contain no imported runtime implementation; source reconciliation is NOT_DONE, implementation is NOT_STARTED, tests are NOT_RUN and qualification is NOT_PROVED. PR #23's useful architecture/register changes are reconciled into the canonical records. Its stale next-number value 050 was not applied because Item 050 is now allocated and the next number is 051. The PR will be closed as superseded; its source branch is retained for audit.


## 2.31 CHG-039 — Append-only publication reconciliation for CHG-020 and CHG-021

**Date recorded:** 2026-12-26  
**Type:** Publication reconciliation only. The original CHG-020 and CHG-021 entries remain unchanged. These addenda supersede only their historical `Commit: PENDING` fields.

### CHG-020-A — Publication reconciliation addendum for CHG-020

- **Addendum date:** 2026-12-23.
- **Type:** Append-only post-merge publication record. The original CHG-020 entry is unchanged and remains the historical record of what was prepared.
- **Reason:** CHG-020 still reads "Commit: PENDING" although its pull request has since merged.
- **Original change:** Added Item 002 §14, the Phase 2 TEST_ONLY Step A/Step B execution controls.
- **Pull request:** #14, "Add mandatory Phase 2 TEST_ONLY execution controls", closed and merged.
- **Merge commit:** `271ebfe8d6bc235538ab0b4862968abf146517d7`.
- **Merge time:** `2026-12-23T02:15:55Z`.
- **Files changed:**
  1. `000_PROJECT_HISTORY.md`
  2. `002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md`
  3. `006_CHANGE_AND_WHY_REGISTER.md`
- **Read-back:** **PASS** — verified against GitHub on 2026-12-26. PR #14 is closed and merged; its exact changed-file list matches the three paths above; merge commit `271ebfe8d6bc235538ab0b4862968abf146517d7` is an ancestor of current `main`. All three paths are present in the current main tree and their current contents were read back.
- **Superseded field:** "Commit: PENDING" in CHG-020 is superseded by the merge commit above. The original CHG-020 entry has not been edited.
- **Scope limit:** This addendum records publication identity only. It does not change Item 002 §14, does not record Step A or Step B as run, and does not change any capability or qualification status.

### CHG-021-A — Publication reconciliation addendum for CHG-021

- **Addendum date:** 2026-12-23.
- **Type:** Append-only post-merge publication record. The original CHG-021 entry is unchanged.
- **Reason:** CHG-021 still reads "Commit: PENDING" although its pull request has since merged.
- **Original change:** Added the branch-wide review and companion-record controls: Item 001 §8, Item 002 §15, Item 007 and Item 008.
- **Pull request:** #15, "Require repository-wide branch review and companion records", closed and merged.
- **PR head:** `934fb38079b5372e5fe27cbc5472fd04d856cb94`.
- **Merge commit:** `be0ad1f60b5ee3de260d709540b82631a6538d41`.
- **Merge time:** `2026-12-23T02:19:33Z`.
- **Files changed:**
  1. `000_PROJECT_HISTORY.md`
  2. `001_NUMBERING_AND_NAMING_STANDARD.md`
  3. `002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md`
  4. `006_CHANGE_AND_WHY_REGISTER.md`
  5. `007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS.md`
  6. `008_INDEPENDENT_REVIEW_REGISTER.md`
- **Read-back:** **PASS** — verified against GitHub on 2026-12-26. PR #15 is closed and merged; its head SHA and exact six-file changed list match the values above; merge commit `be0ad1f60b5ee3de260d709540b82631a6538d41` is an ancestor of current `main`. All six paths are present in the current main tree and their current contents were read back.
- **Branch-count note:** CHG-021 recorded 19 branches including main (18 non-main) when it was prepared. The live listing on 2026-12-23 shows 20 including main (19 non-main). The time the extra branch appeared is not established. The original figure stays as a historical observation. This 2026-12-26 read-back does not independently re-verify the historical 2026-12-23 branch count.
- **Superseded field:** "Commit: PENDING" in CHG-021 is superseded by the merge commit above. The original CHG-021 entry has not been edited.
- **Scope limit:** This addendum records publication identity only. It does not delete, tag, move or classify any branch or file, and it does not change Item 005 or any capability status.

### CHG-039 publication scope and companion-record disposition

- **Changed files:** Item 000 (chronological reconciliation entry), Item 006 (the two append-only publication addenda), and the CHG-039 evidence manifest.
- **Item 001:** UPDATED — this register-maintenance note records that no number, filename, path, status or allocation changed; the §6 register itself is unchanged.
- **Item 002:** NOT_AFFECTED — no operating rule or Step A/Step B control was changed.
- **Item 005:** NOT_AFFECTED — no specification or requirement changed.
- **Items 007 and 008:** NOT_AFFECTED — no reviewer instruction, review submission or owner review decision changed.
- **Item 009:** NOT_AFFECTED — no capability or qualification status changed.
- **Change-control validation:** Initial PR run `52007273377` failed because the repository validator requires Item 001 whenever any existing three-digit-prefixed root document is changed. Item 001 now contains the maintenance note above; the complete §6 register and next number remain unchanged. A fresh PR run is required.
- **Tests:** Documentation-only; no Step A, Step B, Python, pytest, self-check, demo or PRIME software test was run.
- **Branch disposition:** All 32 remote branch refs were enumerated. Their 28 unique tip commits had complete, non-truncated recursive trees. Relevant divergent history/register branches were compared and inspected for duplicate CHG-020-A/CHG-021-A entries. Older branch versions remain unmerged and preserved; no branch was deleted, rewritten, cherry-picked or merged by CHG-039.
- **Publication status at this record's creation:** Pending review and merge of the CHG-039 pull request. Its final publication identity must be recorded by a later append-only reconciliation if required.

### 2.31.1 CHG-039 repository change-control result

The initial PR run `52007273377` failed because repository change-control requires Item 001 whenever an existing numbered root document (including Item 000 or Item 006) is changed. After adding an Item 001 §8 maintenance note confirming no number/path allocation changed, run `52007498774` failed because the validator also requires Item 001 to contain the exact PR branch name. Item 001 now records the working branch `work/axiomprime/020-021-publication-reconciliation-20261226` and base commit `dcff4cea284f018d1bb856d5b3dffdcb5e14b845`.

**Final validation:** repository change-control run `52007547936`, commit `3ebb1e5585c58496a39128589460471a610bdb8e`, completed SUCCESS. The manifest's four paths exactly match the PR diff and all required companion-record entries passed. The workflow is documentation/change-control validation only; no Step A/B or software tests ran. PR #30 remains OPEN / NOT MERGED pending owner review.



## 2.32 CHG-040 — Phase 1 application skeleton and profile-isolation hardening

**Date:** 2026-12-27  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Target:** main  
**Working branch:** phase/01-application-skeleton  
**Reconciled base:** b863035daeeca75bc87d10b401f6cd5fb0b8572d  
**Component:** 049 — PRIME input, reasoning and workbench  
**Specification:** Item 005 V2.0.0, §23 Phase 1; source blob 8a8092832c03beede824cbdabad4cafe354cb560.

### Change-ID correction

CHG-038 is already allocated to the Item 050 source-integration register. CHG-039 is allocated to the CHG-020/CHG-021 publication reconciliation. The Phase 1 application-skeleton change is therefore CHG-040. The earlier file `evidence/change_control/CHG-038-phase1-application-skeleton.json` is retained as a non-active superseded audit manifest; it is not a second active change record.

### Implementation

Adds the Phase 1 Python package, CLI, configuration, logging, profile handling and test suite. Profile isolation was hardened after review: marker files must be regular non-symlink files; marker-read and directory-inspection failures reject access; and all descendant directories are checked without a fixed three-level cutoff. Directory creation and marker-write failures are reported as ProfileError and remain fail-closed.

### Evidence and limits

The owner-supplied local Windows run reported 40/40 pytest checks, exit code 0, SHA-256 `6CE8ACC02E0D304CF0987EC5A4709EB8667B6DACAC829366CE9F2E14251C5607`. That run predates the profile-isolation hardening and the three new regression tests; it is not evidence that the final hardened revision passed the full suite. Four targeted local checks of the hardened profile guard passed: deep conflicting marker detection, unreadable descendant rejection, unreadable marker rejection and same-profile initialisation/read-back. The full updated pytest suite is NOT_RUN. The isolated `pip --target` installation and installed-package CLI smoke were performed on the earlier revision and were not repeated after hardening.

Phase 1 exit gate remains NOT_QUALIFIED. No independent qualification, production deployment or production permission is claimed. Production remains NOT_AUTHORISED.

### Companion records and validation

Items 000, 001 and 009 record the change and evidence. Item 002 and Item 005 are unchanged. The CHG-040 manifest declares the complete 18-path PR diff. Repository change-control must pass on the final PR head before merge. Runtime/full-suite validation remains NOT_RUN on the hardened revision.


### 2.32.1 CHG-040 publication and repository-control receipt

PR #31 merged into `main` on 2026-12-27. Final reviewed PR head: `c0db4d72a3d7916b6e5d93666fd826a1acfe3421`. Merge commit: `023b466fcc62334ba76d40814bdcfae43c89065f`. Repository change-control run `52116812778` completed SUCCESS against the refreshed PR base `b863035daeeca75bc87d10b401f6cd5fb0b8572d`; its manifest declared paths matched the exact 18-path PR diff and the check verified one active `pr_manifest=true` record. Earlier stale-base run `52116729378` failed because it examined a superseded event base and counted the separately merged CHG-039 manifest; it is historical failed-run evidence, not the final-head result. Software testing remains bounded: four targeted profile-guard checks passed locally, but the complete updated pytest suite has NOT_RUN after hardening. Phase 1 remains NOT_QUALIFIED; production remains NOT_AUTHORISED.

## 2.33 CHG-041 — Consolidate PRIME menu architecture and routing into Item 051

**Date:** 2026-12-27  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Target:** main  
**Working branch:** work/axiomprime/051-prime-menu-standard-20261227  
**Base commit:** 2b9f9ecdfe31c43b29eac4d4de1c981d4a54f604  
**Change type:** GOVERNANCE / DOCUMENTATION CONSOLIDATION; no runtime implementation.

### Owner direction

Consolidate all PRIME-wide menu architecture, menu routing, project-menu boundaries, menu-to-MSSV2 mapping, operation definitions, adaptive gates, verification/evidence/reporting requirements and menu-source inventory into one dedicated main-level document. Preserve Item 031 as the MSSV2 / PRIME STEST assessment operator interface. Do not create a second STEST menu or modify Item 005.

### Change

Created Item 051, 051_PRIME_MENU_ARCHITECTURE_AND_ROUTING_STANDARD.md, as the single PRIME-wide menu architecture and routing authority.

Amended:
- Item 001: registered Item 051, corrected the current next-number statement to 052, updated AUTO-001/AUTO-002 menu backlog descriptions, added §13.10 and recorded the current main HEAD.
- Item 002: retained mandatory cross-platform execution controls in §17.16 and delegated menu architecture/routing to Item 051; §18.13 now points to Item 051.
- Item 031: NOT_CHANGED; its existing MSSV2 / PRIME STEST assessment interface remains intact.
- Item 034: clarified that it documents the STEST menu only.
- Item 050 §§5.6 and 8: removed duplicated menu architecture/source-candidate descriptions and replaced them with references to Item 051. Menu source candidates and routing details are consolidated in Item 051.

### Responsibility and authority boundaries

- Item 051: PRIME-wide menu architecture and routing.
- Item 001: sole numbering/project/branch register.
- Item 002: general operating and cross-platform controls.
- Item 005 V2.0.0: normative PRIME/MSSV2 architecture; unchanged.
- Item 031: MSSV2 / PRIME STEST assessment operator interface.
- Item 033: receipt hash/structure verifier; unchanged.
- Component 049: project-specific PRIME input/reasoning workbench and candidate operator-interface implementation.
- Components 044–048: own their registered functional operations and handlers.

### Branch and allocation checks

All 32 remote branch refs were enumerated. The complete recursive tree for main and each of the 31 non-main branch tips was fetched with truncated=false. The exact proposed Item 051 filename was absent from all 32 inspected trees. No existing Item 033 file or identity was changed or reused. Main HEAD at the start of this change was 2b9f9ecdfe31c43b29eac4d4de1c981d4a54f604. The next main-level identity after allocating Item 051 is 052.

### Companion-record disposition

- Item 000: UPDATED — chronological CHG-041 entry.
- Item 001: UPDATED — Item 051 allocation, register, next number, project menu authority, branch record and current main head.
- Item 002: UPDATED — cross-platform/menu operating rule and routing references.
- Item 005: NOT_AFFECTED — ratified MSSV V2.0.0 unchanged.
- Item 006: UPDATED — this CHG-041 record.
- Items 007–008: NOT_AFFECTED — no independent review submission or reviewer decision.
- Item 009: NOT_AFFECTED — no capability or qualification claim upgraded.
- Items 030–037: Item 034 README updated; Item 031 source and all other package files unchanged.
- Item 050: UPDATED — duplicate menu architecture material replaced by Item 051 references.
- Component branch 049: NOT_CHANGED — its existing charter already assigns the operator workbench responsibility; Item 051 now defines the governing menu contract.

### Validation and limits

- Repository/tree and source inspection: PASS for the exact inspected refs and files.
- Repository change-control CI: PASS, run 52160474842, validation commit 4ae2a40d7ed4d4ebbc6aa18b3aba8209bfad10ab.\n- Existing PRIME STEST cross-platform CI: PASS 3/3 jobs, run 52160474777 on the same validation commit; catalogue/architecture validation, unit/platform-menu tests and bounded harness self-test passed on Ubuntu, macOS and Windows.
- Item 051 document authoring: COMPLETE on the working branch.
- Cross-document reference/consistency review: PASS — final compare on validation commit 4ae2a40d7ed4d4ebbc6aa18b3aba8209bfad10ab confirmed the exact eight-path manifest match.
- PRIME-wide router/project-menu runtime tests: NOT_RUN. Existing Item 031 STEST CI run 52160474777 completed SUCCESS on Ubuntu, macOS and Windows; this tests the existing assessment harness, not Item 051 routing.
- PRIME menu implementation: NOT_PROVED.
- Project-menu implementation: NOT_PROVED.
- Independent review: NOT_SENT.
- Production qualification: NOT_AFFECTED; no qualification claim is made.

### Exact intended changed paths

000_PROJECT_HISTORY.md; 001_NUMBERING_AND_NAMING_STANDARD.md; 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md; 006_CHANGE_AND_WHY_REGISTER.md; 034_PRIME_STEST_SUITE_README_MSSV2.md; 050_AXIOMPRIME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN.md; 051_PRIME_MENU_ARCHITECTURE_AND_ROUTING_STANDARD.md; evidence/change_control/CHG-041-prime-menu-standard.json.

**Publication — superseding receipt:** PR #32 MERGED on 2026-12-27 via `191633dfdaa705c33cd285b2fdadc2d0205986e7`. The earlier OPEN / NOT MERGED statement records the pre-merge state only. Runtime/menu tests remain NOT_RUN; PRIME-wide router implementation remains NOT_PROVED.


## 2.34 CHG-042 — Suppress superseded repository change-control runs

**Date:** 2026-12-27  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Target:** main  
**Working branch:** work/axiomprime/042-workflow-concurrency-20261227  
**Base commit:** 191633dfdaa705c33cd285b2fdadc2d0205986e7  
**Change type:** CI WORKFLOW MAINTENANCE; no application/runtime implementation.

### Reason and change

Repeated updates to a pull-request branch were starting overlapping Repository change-control runs. Add workflow-level GitHub Actions concurrency to `.github/workflows/repository-change-control.yml`:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

The group isolates each workflow name and Git ref. A newer run for the same workflow/ref cancels the older in-progress run. Other workflow names and other refs remain separate. This reduces redundant work; it does not guarantee that every notification or every historical run disappears.

### Companion-record disposition

- Item 000: UPDATED — append CHG-042 history entry.
- Item 001: UPDATED — record the maintenance branch and its base; no main-level identity allocated; next number remains 052.
- Item 002: NOT_AFFECTED — no general operating rule changed.
- Item 005: NOT_AFFECTED — ratified MSSV V2.0.0 unchanged.
- Item 006: UPDATED — this change record.
- Items 007–008: NOT_AFFECTED — no review submission or decision.
- Item 009: NOT_AFFECTED — no capability or qualification status change.
- Application/runtime source and component branches: NOT_AFFECTED.

### Validation and limitations

The final result is determined by GitHub Actions on the exact PR head. Required checks: Repository change-control and PRIME STEST cross-platform checks. A successful run verifies the workflow change is accepted by GitHub and the declared repository-change checks pass; it does not prove PRIME-wide menu routing or production qualification. Historical failed runs remain preserved. Cancelled superseded runs are not failures of the final head.

**Publication:** PR #33 MERGED on 2026-12-27 via `a37065e75a3ee146248be4021495d88af8c4a8fb`. Repository change-control run `52162337529` completed SUCCESS on final PR head `6463ae9a41172c56425138b72303f6e63206c6e6`. PRIME STEST was separately dispatched on the pre-merge main commit; it did not test PR #33. This record is superseded by CHG-043 for current register status.


## 2.35 CHG-043 — Reconcile post-merge repository records

**Date:** 2026-12-27  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Target:** main  
**Working branch:** work/axiomprime/043-audit-register-reconciliation-20261227  
**Base commit:** a37065e75a3ee146248be4021495d88af8c4a8fb  
**Change type:** GOVERNANCE / REGISTER CORRECTION; no runtime implementation.

### Reason and changes

Live GitHub metadata confirms PR #32 merged Item 051 via `191633dfdaa705c33cd285b2fdadc2d0205986e7` and PR #33 merged workflow concurrency via `a37065e75a3ee146248be4021495d88af8c4a8fb`. Item 001 still described PR #32 as open and Item 051 as branch-only. The main-level table also retained stale `NOT_CREATED` states for component branches 044–049 even though later register sections record their creation and exact branch heads. This change reconciles the master register, records PR #29 as closed without merge, and labels `CONSOLIDATION_STATUS.md` as a historical partial-migration snapshot.

PR #29's one-register/phase-only proposal is not adopted: it was closed without merge, while the current main register and component branch records preserve the 044–049 functional workstreams. The closed branch is retained for audit; it is not merged or deleted.

### Branch protection disposition

GitHub's branches endpoint reported `main.protected=false`. The branch-protection API returned HTTP 403 to the connected integration, so the exact required-check/ruleset configuration could not be inspected or changed. This change does not claim branch protection is enabled. An administrator must configure and verify it separately.

### Companion records

- Item 000: UPDATED — append CHG-043 history entry.
- Item 001: UPDATED — reconcile current component and PR states; record protection limitation.
- Item 006: UPDATED — this change record.
- `CONSOLIDATION_STATUS.md`: UPDATED — mark as historical partial snapshot, not current live status.
- Item 005 and runtime/component source: NOT_CHANGED.

### Validation and limits

- Source metadata: PASS for PR #32 and PR #33 merge receipts and current main SHA at the base of this change.
- Register text reconciliation: pending final diff/read-back.
- Runtime tests: NOT_RUN; documentation-only change.
- PRIME menu runtime: NOT_PROVED.
- Component runtime implementation: NOT_STARTED / NOT_PROVED.
- Phase 1 full suite: NOT_RUN on hardened revision; NOT_QUALIFIED.
- Phase 2 Step B: BLOCKED; regression suite NOT_RUN.
- Security scan findings: NOT independently reviewed or cleared.
- Branch protection: UNCONFIGURED / NOT_VERIFIED.
- Production qualification: NOT_QUALIFIED.

**Publication:** PR and final-head checks to be recorded after creation and validation.


**CHG-043 publication addendum:** PR #32 and PR #33 are merged. PR #29 was closed without merge and is retained as an audit branch; its proposal was not integrated. Current `main` at the CHG-043 base is `a37065e75a3ee146248be4021495d88af8c4a8fb`. The CHG-043 working branch is `work/axiomprime/043-audit-register-reconciliation-20261227`; its PR manifest declares the exact documentation-only diff. No runtime or qualification status is upgraded.


## 2.36 CHG-044 — Record authorised root-folder removal and validation limitation

**Date:** 2026-12-27  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Target:** main  
**Original PR:** #36 — https://github.com/RalphCraythorne/Axi0mPr1me/pull/36  
**Original working branch:** work/axiomprime/remove-unrelated-project-folders-20261227  
**Original base:** 1bb2a495f53aaf6572de1a1803aa2510cf02a3d3  
**Merge commit:** 193ac4b5f0c74d31cc0027120cc04d859213cb51  
**Follow-up branch:** work/axiomprime/044-folder-removal-governance-record-20261227  
**Follow-up base:** 193ac4b5f0c74d31cc0027120cc04d859213cb51  
**Change type:** OWNER-AUTHORISED REPOSITORY STRUCTURE CLEANUP; RETROSPECTIVE GOVERNANCE RECORD.

### Authorised scope and result

The owner instructed: “Keep action delete the rest”. PR #36 removed exactly these eight root folders from the repository: `_10__P_R_I_M_E_`, `_10__P_R_I_M_E__39_`, `_C_O_G_2_`, `_D_R_M_E__W_O_R_K_B_E_N_C_H_`, `_M_2_M_`, `_P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_`, `_F_I_L_E_S_`, and `_BRANCH_DUPLICATES`. `_A_C_T_I_O_N_` was retained. No local device or local file operation was performed.

### Verification

- PR #36 merged: REPOSITORY-OBSERVED; merge commit above.
- All eight authorised root paths absent from `main`: PASS — GitHub Contents API returned 404 for each exact path after merge.
- `_A_C_T_I_O_N_` present on `main`: PASS — GitHub Contents API returned its directory entries.
- Original PR #36 change-control workflow: FAIL — exact PR-head job `Verify declared change and companion records`, run `52171791721`, reported `Expected exactly one pr_manifest=true record; found []`.
- This follow-up does not rewrite that historical failure. Its own manifest declares the exact follow-up PR diff and will be checked independently.
- Runtime tests: NOT_RUN — deletion-only repository structure change.
- Local copies unchanged: NOT_INSPECTED / NOT_MODIFIED by this operation; no claim is made about their current state.

### Companion records

- Item 000: UPDATED — append historical decision and verified outcome.
- Item 001: UPDATED — register the follow-up branch and base; no permanent main-level document number allocated.
- Item 002: NOT_AFFECTED — no operating rule changed.
- Item 005: NOT_AFFECTED — no system architecture requirement changed.
- Item 006: UPDATED — this detailed change record.
- Item 007: NOT_AFFECTED — review instructions unchanged.
- Item 008: NOT_AFFECTED — no independent review submission or decision changed.
- Item 009: NOT_AFFECTED — no capability or qualification claim upgraded.

### Limitations and disposition

The original PR's failed governance check remains a historical FAIL. This follow-up provides a properly declared governance record for the retrospective correction but cannot make the already-merged PR's original check pass. The repository must continue to enforce required checks on future PRs. No runtime, security, independent-verification or production-qualification status is upgraded.

 
## CHG-073 — AVeriTeC adapter, dataset integrity and PRIME record-bundle validation

**Date:** 2026-12-29  
**Owner:** Item 005 — change rationale and evidence register  
**Related change:** CHG-073; cross-item implementation  
**Linked pull requests:** #189 (Item005 central record), #197 (Item001 register), #198 (Item012 adapter), #199 (Item009 tests/CI), #200 (Item006 owner authorization)

### Why

The project needed a reproducible, offline evaluation boundary for AVeriTeC and FEVER 2025 formats without delegating PRIME truth/verdict authority to an external model. It also needed verifiable dataset provenance, strict handling of malformed source records, and a structural receiving check for optional PRIME ten-field evidence bundles.

### Changes recorded

- Added the Item012 Python AVeriTeC dataset/prediction adapter and CLI, PowerShell 7 evaluation runner, pinned train/dev downloader, operator documentation and optional PRIME ten-field record-bundle structural validator.
- Added Item009 synthetic, negative and CLI integration tests, plus cross-platform GitHub Actions validation.
- Added Item006 owner-authorization and Stage H execution evidence to the master TODO and capability register.
- Updated Item001 file/branch mappings and this Item005 WHY/CHG register.
- Kept the official dataset outside Git. CI downloaded pinned files to ephemeral runners, verified Git blob identities, byte counts and SHA-256, retained receipt-only artifacts, then removed the dataset files.

### Verified evidence

- GitHub Actions run 52432977002: 50/50 synthetic tests passed on Ubuntu and Windows; zero failures and zero skips.
- Python 3.11 compile, CLI help and both CLI PRIME-bundle paths passed.
- Both PowerShell 7 scripts parsed; downloader WhatIf passed.
- Official 2023 dev split: 500 claims; SHA-256 499793726b4a5406780928a3d9dedc48d6dd53de778f22437d129cacdb08e300.
- Official 2023 train split: 3,068 claims; SHA-256 ae5eda7c42ddf1695ef185a7ba1bc716928f5adf57103e4f78aae5f9afe00f9c.
- Two train-source anomalies were preserved and reported: blank question at claim index 438/question index 2; blank claim at index 1948. The blank-claim record is not scored or exported.
- Receipt-only artifacts: Ubuntu 18107591693 (ZIP SHA-256 9644c3a6dc642dbb3e4c73b20b8c01c4a5fb1873287009d0286308fd11bde54e); Windows 18107578405 (ZIP SHA-256 ddee3966d196870b337774504b1b83224db0a467a3c582b533b80807c8da4a5a).

### Limits — not promoted

The ten-field bundle validator is structural only. It does not generate PRIME records, recompute canonical record hashes, verify signatures, resolve controlled registries, independently read source artifacts or authorize MODE 1. PRIME runtime prediction generation is NOT_TESTED; official AVeriTeC 2023 and FEVER 2025 scores are NOT_CALCULATED; semantic evidence adequacy is NOT_ASSESSED; VERIFIED1 and production qualification remain NOT_QUALIFIED.

The published dataset licence is CC BY-NC 4.0. The owner states separate permission has been granted, but the rights-holder instrument and scope are not present in the repository and have not been independently inspected. The CI dataset run was non-commercial; commercial use is not cleared by this receipt.

### Governance state

The Item005 central change-control PR and linked Item001, Item006, Item009 and Item012 PRs remain open. This entry records verified adapter/data-integrity evidence only; it does not claim a merge, PRIME runtime qualification or production release.

 
### CHG-073 publication addendum — post-merge Item005 record

**Date:** 2026-12-29  
**Prior Item005 PR:** #189 — merged at 2026-12-29T02:26:48Z.  
**Follow-up PR:** #203 — https://github.com/RalphCraythorne/Axi0mPr1me/pull/203 (draft; not merged).  
**Current main base:** 2b4359d13ac64f39e4ad36d1cbe711374e88f30b.  
**Item005 merge commit:** ba665b530b481580e37913c8cd3ad5d58e6db02b.  
**Repository change-control:** PASS — run 52433976788.

PR #189 had already merged before the final CHG-073 WHY/log updates. Those updates were therefore published as a separate post-merge Item005 follow-up PR #203, not represented as changes to the closed PR #189. The permanent Item005 branch was aligned to current main using a non-force two-parent merge; no main-branch write or force-push was performed. The active CHG-073 manifest now declares the exact six-path diff against the current main base.

The latest Item009 conformance evidence remains run 52432977002: 50/50 synthetic tests PASS on Windows and Ubuntu; official train/dev integrity validation PASS; optional PRIME ten-field bundle validation PASS_STRUCTURAL_ONLY. PRIME runtime, official benchmark scores, semantic evidence adequacy, VERIFIED1 and production remain NOT_TESTED / NOT_CALCULATED / NOT_ASSESSED / NOT_QUALIFIED as applicable.

 
### CHG-073 follow-up PR replacement addendum

**Date:** 2026-12-29  
**Closed PR:** #203 — closed unmerged; its pull-request event used stale base SHA 2b4359d13ac64f39e4ad36d1cbe711374e88f30b after main advanced to 858b70f250e1da731d749a8a1cbddb606412c673. The branch push check passed against the refreshed merge base, but the PR event detected two active manifests because the stale base included other merged CHG-073 manifests.  
**Replacement PR:** #206 — draft, opened against the refreshed main base; exact active-manifest and changed-path validation pending.  
**Reason:** Preserve the single-active-manifest rule and ensure the push and pull-request workflows evaluate the same base commit. No force-push or main-branch write was performed.


 
### CHG-073 active PR set correction

**Date:** 2026-12-29  
**Item005:** PR #207 — draft; replacement for closed-unmerged PR #203.  
**Item012:** PR #206 — draft; replacement for closed-unmerged PR #204.  
**Item009:** PR #205 — draft; replacement for closed-unmerged PR #199.  
**Merged:** PRs #189, #197, #198 and #200.  
**Closed unmerged:** PRs #199, #203 and #204; their replacements are recorded above.

This addendum corrects the active PR cross-reference. It does not change the 50-test result or the separate 2025 Drive dataset validation state. The 2025 test dataset passed on Windows; the latest Ubuntu rerun remains pending. No active follow-up PR is claimed merged.


## CHG-075 — Item005 allocation and post-merge record correction

**Date:** 2026-12-29  
**Owner:** Item005  
**Linked PR:** #207  

This record corrects the earlier draft attribution of the Item005 follow-up. CHG-072 is allocated to Item015/PR #196 (merged commit `e44576d3159736eb286b806119ea71b6e657bc31`; historical change-control FAIL remains owner-waived; Ubuntu and Phase 2 remain NOT_TESTED). CHG-073 remains allocated to Item012/PR #198 (merged commit `2b4359d13ac64f39e4ad36d1cbe711374e88f30b`, merged `2026-12-29T02:29:44Z`); Item012 PR #206 is an open-draft sub-PR of that set. CHG-074 is allocated to Item003/PR #202 (open draft). CHG-075 is allocated to this Item005/PR #207 (open draft). The Item005 change records retain the adapter's 50-test evidence as cross-item evidence only; PRIME runtime prediction generation remains NOT_TESTED, official scores NOT_CALCULATED, semantic evidence adequacy NOT_ASSESSED, and VERIFIED1/production NOT_QUALIFIED.


## CHG-075 post-merge read-back correction

**Date:** 2026-12-29  
**Owner:** Item005  
**Original PR:** #207  
**Merge:** `2991b2da6749e9cf8bbac728f358f254d65ed411`  
**Merged at:** `2026-12-29T12:56:18Z`  
**Exact-head change-control:** PASS, workflow run `52525084488`, head `ee4c63b6fc2f5dfb004129c8c5c4a06fcac36538`.

This append-only correction updates the CHG-075 allocator and project/manifest state to match GitHub's merged state. CHG-075 remains allocated to Item005 / PR #207. CHG-073 remains allocated to Item012 / PR #198, with #206 as a sub-PR. No test, production, VERIFIED1 or benchmark status is promoted by this metadata read-back.
