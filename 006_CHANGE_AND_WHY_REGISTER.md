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
