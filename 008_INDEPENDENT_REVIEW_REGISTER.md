# 008_INDEPENDENT_REVIEW_REGISTER

**Item:** 008  
**Status:** ACTIVE — REVIEW SUBMISSION AND DECISION REGISTER  
**Version:** 1.0.0  
**Date opened:** 2026-12-22

## 1. Purpose

Track independent reviews from assignment through receipt, verification, owner decision and closure. Item 007 defines the review method. Item 008 records activity. Item 005 remains the system authority.

## 2. Review status

Use only: NOT_PREPARED, PREPARED, SENT, RECEIVED, SOURCE_VERIFIED, UNDER_ASSESSMENT, PARTIAL, COMPLETE, DECISION_RECORDED, CLOSED or BLOCKED.

## 3. Review register

| Review ID | Reviewer | Assigned date | Source commit | Source files/hashes | Status | Report path | Decision |
|---|---|---|---|---|---|---|---|
| REV-A-001 | Independent AI Reviewer A (Claude, as declared in submission) | NOT_AVAILABLE | NOT_VERIFIED by reviewer | NOT_AVAILABLE — no source SHA-256 supplied | PARTIAL | CHAT SUBMISSION — not stored as a repository report file | MSSV3-A NOT_ACCEPTED; findings F001–F025 pending owner disposition |
| REV-B-001 | Independent AI Reviewer B | NOT_SENT | NOT_AVAILABLE | NOT_AVAILABLE | PREPARED | NOT_AVAILABLE | PENDING |

Reviewer A's two-part report was received in this conversation. It is not source-verified and does not qualify as a completed independent review. Reviewer B remains separate, PREPARED / NOT_SENT. Reviewer B has not been shown Reviewer A's report or proposal.

## 4. Finding register

| Finding ID | Review ID | Severity | Source location | Finding | Evidence | Proposed correction | Owner decision | Status |
|---|---|---|---|---|---|---|---|---|
| REV-A-001-F001 | REV-A-001 | CRITICAL | Item 005 §4.2 step 16; §4.4-A proposal | ACT precedes PROVE/RULE/CHECK/AGREE/CLASH; "explicitly authorised" is insufficiently defined. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Require a properly scoped, trusted prior authorisation receipt and safe failure behaviour; resolve bootstrap and replay controls. | PENDING | RECEIVED |
| REV-A-001-F002 | REV-A-001 | CRITICAL | Item 005 §§2, 2.1; proposed §2.0 | Candidate creation at PACK and permanent sequence allocation at ORDER are not reconciled with the ten-field committed-record rule and held claims. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define candidate/committed phases and a non-committable sequence sentinel; fully specify held-claim and audit handling. | PENDING | RECEIVED |
| REV-A-001-F003 | REV-A-001 | HIGH | Item 005 §7.2 | CONCLUDE occurs before PROVE, making "supported upstream" ambiguous. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define acceptable prior-run support and treatment of conclusions without it. | PENDING | RECEIVED |
| REV-A-001-F004 | REV-A-001 | HIGH | Item 005 §§4.2, 4.4, 15.4; V2.1.0-02/-03/-25 | Slot-outcome vocabulary and supersession statements conflict across the baseline and candidate amendments. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Establish one closed vocabulary, consistent slot/claim/run separation and complete supersession text. | PENDING | RECEIVED |
| REV-A-001-F005 | REV-A-001 | HIGH | Item 005 §16.1; V2.1.0-04 | CLAIM_SET_EMPTY is missing from the minimum error catalogue. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Add the pre-open error and test its namespace and no-run behaviour. | PENDING | RECEIVED |
| REV-A-001-F006 | REV-A-001 | HIGH | Item 005 §§12.5, 15.2, 15.5; proposed close split | ARC close attempts to bind a verification result before that result can exist. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Split persisted close payload from later verification evidence without creating a lifecycle-position contradiction. | PENDING | RECEIVED |
| REV-A-001-F007 | REV-A-001 | HIGH | Item 005 §§15.1, 15.5 | Close verification does not explicitly compare controlled-artefact bytes with the exact digests bound at ARC_OPEN. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Recheck against ARC_OPEN-pinned digests and fail closed on any mismatch. | PENDING | RECEIVED |
| REV-A-001-F008 | REV-A-001 | HIGH | Item 005 §§12.5, 15.5 | Checkpoint integrity is not sufficiently bound to a named external anchor and its trust state. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Bind and verify anchor identity and a signed receipt without creating a close/checkpoint dependency cycle. | PENDING | RECEIVED |
| REV-A-001-F009 | REV-A-001 | HIGH | Item 005 §12.2 | Per-scalar character-chain work has no explicit finite resource ceiling. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Specify finite limits and an unambiguous chunking/verification policy. | PENDING | RECEIVED |
| REV-A-001-F010 | REV-A-001 | HIGH | Item 005 §14 and parser path | Parsing untrusted input lacks a sufficiently explicit OS-level isolation boundary. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Require a confined process with enforceable resource, filesystem, network and credential restrictions. | PENDING | RECEIVED |
| REV-A-001-F011 | REV-A-001 | MEDIUM | Item 005 §§4.2, 15.4, 15.6; V2.1.0-02/-03 | FAILED does not consistently distinguish run-stopping failure from claim-scoped optional failure. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define scope and deterministic status precedence without losing per-claim outcomes. | PENDING | RECEIVED |
| REV-A-001-F012 | REV-A-001 | MEDIUM | Item 005 §15.6 | COMPLETE/PARTIAL language depends on undefined "required checks" and "permitted non-critical omission". | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Enumerate the checks and identify the controlled register governing permitted omissions. | PENDING | RECEIVED |
| REV-A-001-F013 | REV-A-001 | MEDIUM | Item 005 §16 | Determinism classes are referenced but not exhaustively enumerated. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define closed determinism classes and pin all behaviour-affecting inputs. | PENDING | RECEIVED |
| REV-A-001-F014 | REV-A-001 | MEDIUM | Item 005 §2.5 | "Ledger identity" is not sufficiently defined for record identity. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define stable repository, ledger and genesis identities and their canonical semantics. | PENDING | RECEIVED |
| REV-A-001-F015 | REV-A-001 | MEDIUM | Item 005 §§1.2, 15.1 | "Current" controlled artefact state lacks a complete operational definition. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define registry presence, activation, effective/expiry time, revocation/supersession and digest matching. | PENDING | RECEIVED |
| REV-A-001-F016 | REV-A-001 | MEDIUM | Item 005; V2.1.0-17/-18 | Stable requirement identifiers are required without a complete identifier scheme. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define requirement and test ID schemes and a traceability index. | PENDING | RECEIVED |
| REV-A-001-F017 | REV-A-001 | MEDIUM | V2.1.0-25 | The supersession list overstates which parts of §8 are superseded and omits relevant slot/aggregation text. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Identify exact subsection-level supersession and preserve unaffected verdict vocabulary. | PENDING | RECEIVED |
| REV-A-001-F018 | REV-A-001 | MEDIUM | Item 005 revision/status wording | Stale v1.0.0 wording can be mistaken for current version authority. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Harmonise historical-baseline labels without changing the ratification record. | PENDING | RECEIVED |
| REV-A-001-F019 | REV-A-001 | MEDIUM | Item 005 §§11.1, 15.1 | Preflight does not fully reconcile an idempotency key with previously used input bytes. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Reject key reuse with different bytes before opening a run. | PENDING | RECEIVED |
| REV-A-001-F020 | REV-A-001 | LOW | Item 005 §§4.2, 15.2–15.3 | Per-step audit logging and LOG at step 35 are not clearly distinguished. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Define per-step audit event/log identifiers separately from the canonical LOG engine's durable commit responsibility. | PENDING | RECEIVED |
| REV-A-001-F021 | REV-A-001 | LOW | Item 005 §15.3 dispatch algorithm | Domain classification may be reached after a run-stopping mandatory failure unless the controller short-circuits first. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Put the failure/stop check before further classification and define the resulting step/claim events. | PENDING | RECEIVED |
| REV-A-001-F022 | REV-A-001 | LOW | Item 005 §§15.1, 17, 22 B-05 | The engine-binding preflight dependency and unresolved blocker need explicit linkage. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Link preflight enforcement to B-05 closure and verify runtime blocking, not just a text reference. | PENDING | RECEIVED |
| REV-A-001-F023 | REV-A-001 | LOW | Item 005 §20.2 | Implementation-status wording is inconsistent across the status table. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | Use one precise status phrase without implying implementation qualification. | PENDING | RECEIVED |
| REV-A-001-F024 | REV-A-001 | LOW | Item 005 §4.2; 128 × 24 activation matrix | The 3,072-cell count does not distinguish fixed mandatory FIRE cells from remaining domain-specific decisions. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | State 512 fixed FIRE cells and 2,560 domain-specific cells, retaining all 3,072. | PENDING | RECEIVED |
| REV-A-001-F025 | REV-A-001 | INFORMATIONAL | Item 005 §2 | Consider whether SOURCE should be renamed SUBJECT in a future major version. | Reviewer A Part 1; source identity NOT_VERIFIED by reviewer | No immediate change; retain SOURCE unless a separately justified future revision is approved. | PENDING | RECEIVED |

Reviewer A's Part 1 verdict was RETAIN WITH MAJOR CORRECTIONS. Item 007 §7 requires the executive result to be one of PASS, PARTIAL, FAIL or BLOCKED. “RETAIN WITH MAJOR CORRECTIONS” is not one of the conclusions permitted by the assignment; it is retained only as Reviewer A's wording and is not treated as an assignment-compliant executive result. Its 25 findings are recorded as received recommendations, not accepted requirements or approved changes. Their individual owner dispositions remain PENDING.

## 5. Decision register

| Decision ID | Finding IDs | Decision | Reason | Specification change | Test required | Evidence | Date |
|---|---|---|---|---|---|---|---|
| DEC-REV-A-001-PROP | MSSV3-A proposal in REV-A-001 Part 2 | NOT_ACCEPTED | Owner decision (stated in conversation, 2026-12-23): MSSV3-A v3.0.0-A is NOT_ACCEPTED. Part 1 findings F001–F025 remain PENDING. | NONE — do not apply; retain V2.0.0 as ratified authority and V2.1.0 as unratified candidate. | No proposal tests were executed. Any corrected proposal requires a new static review and appropriate tests. | Part 2 received in chat; exact report SHA-256 NOT_AVAILABLE. See §9. | 2026-12-23 |

## 6. Rules

1. Keep reviewers separate until both reports are complete.
2. Preserve original reports and source hashes.
3. Do not merge contradictory findings into false consensus.
4. Record accepted, rejected, deferred and disputed recommendations.
5. Every accepted change points to Item 006 and the exact Item 005 revision.
6. Every closed finding has a test or reason no test applies.
7. A reviewer recommendation is not an owner decision.
8. Review completion requires the report and source identity.

## 7. Blank entry template

| Field | Value |
|---|---|
| Review ID | |
| Reviewer identity / model | |
| Independence declaration | |
| Date sent / received | |
| Repository / branch / commit | |
| Reviewed files and SHA-256 | |
| Report path and SHA-256 | |
| Tests executed / not executed | |
| Findings | |
| Proposed successor received | |
| Quantitative assessment received | |
| Item 002 critique received | |
| Owner decision | |
| Item 006 change IDs | |
| Final status | |

**End of Item 008.**


## 8. Open-ended review deliverables

For each reviewer, the submission is not complete merely because a critique or findings table has been supplied. The reviewer must also supply, where applicable:

- Complete replacement code for each recommended code correction, with exact repository destination paths and all required companion files.
- Complete proposed successor specification documents where requirements or architecture should change.
- A plain-language explanation of each fault, its evidence, consequences and why the proposed correction is better.
- Reproducible tests, fixtures, expected outcomes, raw outputs and environment details; tests not executed must be marked NOT_TESTED.
- A comparison of material alternatives, migration plan, compatibility effects and remaining risks.
- A clear list of recommendations that should not be implemented, with reasons.

Both reviewers may challenge any project design or requirement. Their specialist assignments do not limit their review scope. Neither reviewer may modify the repository or make owner decisions. All recommendations remain PENDING until the owner records a decision.

Add report and code artifact paths, SHA-256 hashes, test evidence paths and proposed successor document paths to the blank entry template when submissions arrive. Preserve each original submission unchanged.

**End of Section 8.**

## 9. REV-A-001 — submission receipt and proposal handling

### 9.1 Receipt record

| Field | Value |
|---|---|
| Review ID | REV-A-001 |
| Reviewer identity / model | Independent AI Reviewer A; Claude, as declared in the submission |
| Part 1 | Received 2026-12-23 at 02:06 SAST, per conversation timestamp; contains findings F001–F025, severity counts and the architecture verdict |
| Part 2 | Received 2026-12-23 after Part 1; contains MSSV3-A v3.0.0-A, clauses C.1–C.20, three proposed controlled artefacts, 48 test designs, migration notes and residual risks. Exact receipt time not separately recorded |
| Assessment attachment | `## 1. Overall verdict.txt` was received; author unnamed in the text; ratings unconfirmed by the owner; its disposition table is not treated as settled. |
| Submission completeness | Both parts received; the review record remains PARTIAL because source identity and required evidence are incomplete |
| Reviewer source access | Reviewer A declared no browsing, hashing or execution; source identity NOT_VERIFIED |
| Reviewer tests | 0 executed; all 48 Part 2 tests are TEST_DESIGNED |
| Tests against Item 005 | 0 executed by Reviewer A |
| Report storage | Content received in this conversation; full original report not stored as a separate repository file |
| Report SHA-256 | NOT_AVAILABLE |
| Repository commit context | Commit `fd65ef5209f54de48f80afe6bf3b9e5f30d1625f` is the merge commit for PR #12. Its first parent `125ac360cad1c7dad1ea561c892638b56aea4699` is the merge commit for PR #11, so `fd65ef…` includes both PR #11 and PR #12. PR #11 changed Items 000 and 006; PR #12 changed Items 000, 006, 007 and 008. The `fd65ef…` merge commit therefore contains the PR #11 and PR #12 history and the four-file PR #12 update. |
| Reviewer independence | One reviewer instance declared; does not establish two-reviewer separation |
| Reviewer B separation | Reviewer B has not been shown Part 1, Part 2 or this proposal; REV-B-001 remains PREPARED / NOT_SENT |
| Assessment attachment | `## 1. Overall verdict.txt` was received; author unnamed in the text; ratings not confirmed by the owner; not treated as a settled disposition. |

### 9.2 Part 2 proposal disposition

**MSSV3-A v3.0.0-A — RECEIVED, NOT ACCEPTED, NOT APPLIED, NOT EXECUTED, NOT SHARED WITH REVIEWER B.**

The proposal is not an operative specification, does not supersede Item 005, and does not alter the status of V2.0.0 or V2.1.0. The proposal's statement that V2.1.0-01 through -26 are "fully in force" is not accepted. Ratification of a successor must not implicitly ratify the still-unratified V2.1.0 candidate.

### 9.3 Defects identified in review of the Part 2 text (non-exhaustive)

The following defects were identified in the received Part 2 proposal and are recorded separately from Reviewer A's 25 Part 1 findings:

1. **Character-chain contradiction:** C.7 both rejects and requires chunked processing for inputs above MAX_SCALAR_COUNT; C.7 and C.16 use conflicting error codes for the limit condition.
2. **Run-status gap and silent requirement change:** C.14 bars SEALED_SUCCESS for certain terminal verdicts while C.12 says UNRESOLVED alone does not make the run PARTIAL. This also reverses the inherited MSSV2 treatment of terminal UNRESOLVED without identifying the change for owner approval.
3. **ACT/aggregation contradiction:** C.5 makes a missing AAR BLOCKED and SEALED_FAILED, while ACT is OPTIONAL and the proposed aggregation rules classify optional failures as claim-scoped. BLOCKED and NOT_REACHED are also insufficiently distinguished.
4. **Held-claim contradiction:** C.12 rule 5 can make the run-level outcome OUTCOME_UNKNOWN at positions 11, 15, 31 and 32, although the universal run-level controls at those positions must still execute for held claims.
5. **Close/checkpoint dependency cycle:** the inherited checkpoint binds the close hash, while C.11 makes the close payload bind the signed checkpoint and anchor attestation that depend on checkpoint creation.
6. **Clause-count/editorial error:** Section B says sixteen clause changes although C.1–C.20 are listed; C.20 duplicates a pointer to C.10 rather than supplying a distinct correction.
7. **AAR issuing-run qualification:** C.5 does not require the issuing run to be PRODUCTION and SEALED_SUCCESS, leaving TEST_ONLY or incomplete runs able to qualify as issuers.
8. **AAR replay protection:** D.1 does not define single-use enforcement or a trusted consumption record.
9. **AAR revocation:** a revocation_state embedded in the signed AAR is frozen at signing; current revocation must be checked against an independently trusted registry.
10. **Unapproved V2.1.0 absorption:** Section B makes every V2.1.0 amendment operative within MSSV3-A. That would implicitly ratify an independently unratified candidate.

These are reasons for not accepting the Part 2 successor proposal. They do not automatically reject or close the separate Part 1 findings. F001 and F002 remain received recommendations pending individual owner disposition.

### 9.4 Handling restrictions and baseline

1. Do not apply MSSV3-A to Item 005, V2.1.0 or any other repository file.
2. Do not send or show Reviewer A's material to Reviewer B. Maintain reviewer separation.
3. Do not claim that any Part 2 test or Item 005 test was executed by Reviewer A.
4. Preserve V2.0.0 as the last owner-ratified specification and V2.1.0 as an unratified revision candidate.
5. Record any future corrected successor as a new proposal; do not overwrite or silently revise the received submission.
6. The current NOT_ACCEPTED decision applies to MSSV3-A v3.0.0-A as submitted. It does not itself accept or reject individual Part 1 findings.

**End of Section 9.**


## 10. Owner disposition of Reviewer A Part 1 findings

**Owner decision — ACCEPTED AS RECOMMENDATIONS AND BUILD DESIGN CONSTRAINTS (2026-12-23).**

The owner accepts findings F001–F025 as recommendations for incorporation into the next specification revision and as design constraints for the build. This does not amend Item 005 V2.0.0, does not ratify V2.1.0, and does not change any evidence or qualification status. The findings remain unverified by a second party.

This disposition accepts the findings as recommendations and design constraints; it does not make them independently verified facts, implement proposed corrections, or establish that any related tests have passed.

The earlier PENDING owner-disposition wording in this register records the state before this decision. From this disposition onward, the owner disposition for F001–F025 is ACCEPTED AS RECOMMENDATIONS AND BUILD DESIGN CONSTRAINTS. Their source-verification and second-party-verification status remains unchanged.

### Owner-directed technical notes for F001 and F002

The following notes are recorded at the owner's direction and do not amend Item 005:

- F001: ACT authorisation exists only at request and contract level (Item 005 sections 15.1, 16, 17); it is not tied to the verification results, and ACT precedes steps 30 to 34. The phrase 'explicitly authorised' has no ACT-specific definition.
- F002: Item 005 does not define what a candidate's SEQUENCE holds between PACK and ORDER, or how the ARC_OPEN sequence reservation relates to ORDER's allocation.

**Specification and qualification boundary:** V2.0.0 remains the last ratified specification. V2.1.0 remains an unratified candidate. No specification text, implementation, evidence record or qualification status is changed by this disposition.


## 9. Branch coverage and companion-record completeness

A repository review is not COMPLETE unless its record includes:

1. Target repository, branch and exact commit SHA.
2. Complete remote branch inventory, each branch head SHA, and confirmation that branch pagination was exhausted.
3. Recursive-tree inspection status for each branch, including truncation or retrieval failures.
4. Relevant branch commit/diff review and exact files read; a tree listing alone is not full review evidence.
5. Classification and evidence-based disposition for each relevant branch: merged, equivalent duplicate, superseded, historical/archive, active candidate, unrelated, conflicting or unresolved.
6. Identified duplicate files, same-number/name collisions, branch-only work, dependencies and unresolved conflicts. No branch content is discarded or merged merely because it appears old or duplicated.
7. A companion-record matrix showing whether Items 001, 000, 006, 007, 008, 009, 005/specification history, implementation/test records, source inventories, manifests and cross-references are affected, with reasons and exact paths.
8. The final exact changed-file list, full diff review, validation evidence, commit ancestry and remote read-back.
9. Every inaccessible branch, unreadable diff, incomplete tree or unreviewed relevant file, explicitly marked PARTIAL/BLOCKED. Do not mark COMPLETE while required branch coverage is missing.

Add these fields to each new review entry. Preserve prior entries and decisions; do not retroactively upgrade earlier reviews that did not perform branch-wide inspection.

**End of Item 008.**
