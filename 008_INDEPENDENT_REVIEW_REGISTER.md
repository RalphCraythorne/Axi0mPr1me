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
| REV-A-001 | Independent AI Reviewer A | NOT_SENT | NOT_AVAILABLE | NOT_AVAILABLE | PREPARED | NOT_AVAILABLE | PENDING |
| REV-B-001 | Independent AI Reviewer B | NOT_SENT | NOT_AVAILABLE | NOT_AVAILABLE | PREPARED | NOT_AVAILABLE | PENDING |

No external independent review is claimed as sent or completed.

## 4. Finding register

| Finding ID | Review ID | Severity | Source location | Finding | Evidence | Proposed correction | Owner decision | Status |
|---|---|---|---|---|---|---|---|---|
| NONE | NONE | NONE | NONE | No reviewer findings received | NOT_AVAILABLE | NOT_AVAILABLE | PENDING | NOT_RECEIVED |

Allocate IDs such as REV-A-001-F001 when findings arrive. Preserve reviewer wording in the report.

## 5. Decision register

| Decision ID | Finding IDs | Decision | Reason | Specification change | Test required | Evidence | Date |
|---|---|---|---|---|---|---|---|
| NONE | NONE | PENDING | No findings received | NONE | NONE | NOT_AVAILABLE | NOT_AVAILABLE |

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
