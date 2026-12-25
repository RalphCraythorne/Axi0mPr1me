# ARCHITECTURE REQUIREMENTS AND EXTERNAL AI REVIEW PROMPT

**Item:** 043  
**Canonical filename:** 043_ARCHITECTURE_REQUIREMENTS_AND_EXTERNAL_AI_REVIEW_PROMPT.md  
**Purpose:** Preserve the owner-supplied architecture requirements, define their integration into the existing system specification, and provide one complete independent-review prompt for external AI reviewers.  
**Version:** 1.0.0  
**Status:** OWNER-DIRECTED REVIEW PACKAGE; specification amendments remain a V2.1.0 candidate until separately ratified.  
**Project:** Axi0mPr1me / PRIME  
**Repository:** RalphCraythorne/Axi0mPr1me  
**Branch:** main  
**Source working branch:** work/axiomprime/project-consolidation-item-043-20261225  
**Base commit:** fd714e00351197486b73926b6ef4952f20c0d4ad  
**Created:** 2026-12-25; Africa/Johannesburg; exact authoring time NOT_RECORDED  
**Created by:** GPT-6 under explicit owner direction  
**Source / origin:** Nine architecture requirements supplied by the owner in conversation; current repository specifications and governing documents listed below.  
**Local absolute path:** NOT_AVAILABLE — repository-only publication.  
**Git relative path:** 043_ARCHITECTURE_REQUIREMENTS_AND_EXTERNAL_AI_REVIEW_PROMPT.md  
**Git commit (creation):** 047b20b02369bad53dddd387fc6e61e497763efb.
**Merge commit:** 561ce415d91f062dfeb9498a6379b97a25e28d3b.
**Remote read-back:** verified in main after PR #21 merge.  
**Publication status:** MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; external review NOT_SENT; implementation NOT_TESTED.  
**Dependencies:** Item 001, Item 002, Item 005, Items 000, 004, 006, 007, 008 and 009; Phase 2 TEST_ONLY materials; PRIME STEST materials.  
**Files read:** Current repository tree and relevant branch histories; exact source files are listed in the integration and review sections below.  
**Files not changed by this document:** Production data, signing keys, production ledgers, Item 028, Item 029 and local device files.  
**Validation:** Document construction only. External review NOT_SENT. Runtime tests NOT_RUN.  
**Revision history:** 1.0.0 — owner-directed architecture requirements and external review package.

---

## 1. Purpose and boundary

This item is the source package for an independent technical review of nine owner-supplied architecture requirements. It is not a replacement for the master specification and does not itself prove that any requirement is implemented.

The requirements are to be integrated into the existing MSSV2 architecture and its relevant lifecycle, storage, registry, evidence, learning, reconstruction and test provisions. Do not paste the nine requirements into the specification as a disconnected duplicate section. Each requirement must be placed where its responsibility belongs and linked to its design, implementation, tests and evidence.

The canonical system constraints remain in force:

- Exactly ten canonical record fields, in their existing order.
- Exactly 39 canonical firing engines and 39 fixed firing positions.
- ARC ORC remains the controller, not an additional engine.
- Exactly 128 domains and 15 families in the current architecture baseline.
- The existing 41-position ARC lifecycle remains unchanged.
- MODE 0 and MODE 1 remain distinct immutable epistemic modes.
- No new canonical record field, engine identity or firing position may be invented to implement these requirements.
- The ratified MSSV2 V2.0.0 baseline remains distinguishable from the unratified V2.1.0 revision candidate.

## 2. The nine owner requirements

1. Every question creates a separate episode.
2. Every reasoning function writes to its own bank.
3. Banks are append-only.
4. The registry stores addresses and provenance.
5. Records are hash-chained.
6. Existing records are never silently edited.
7. Learning remains candidate learning until separately verified.
8. Reconstruction must be checked against the original.
9. Shared concepts are referenced rather than copied.

These are nine distinct requirements. A requirement may affect several specification sections and several implementation components. One specification section may satisfy parts of several requirements. The integration must be responsibility-based, not a one-file-per-rule exercise.

## 3. Required architectural interpretation

### 3.1 Episodes

An episode is the isolated processing scope created for one question. A new question receives a new immutable episode identity. A follow-up question also receives a new episode, with an explicit reference to the prior episode where context is relevant. It must not silently reuse, merge with or mutate the earlier episode.

An episode may contain multiple atomic claims, multiple ARC runs, retries and linked reasoning outputs. Episode identity is external metadata and orchestration state; it is not an eleventh canonical record field. A retry or replay of the same declared question is linked to its originating episode and identified as a new execution attempt, not a new user question.

### 3.2 Reasoning-function banks

Each canonical reasoning function/engine writes its output to its own bank. Bank identity is bound to the stable canonical engine/function identity and version. A support component that is not one of the 39 canonical engines may have a separately identified support bank, but it must not become an extra canonical engine or firing position.

A function may read permitted inputs and references from other banks. It writes its own output only to its designated bank. Cross-bank communication uses stable record references, not copied records. The design must define read permissions, write ownership, bank routing, versioning and failure behaviour.

### 3.3 Append-only banks

A bank is append-only. Existing bank entries cannot be updated or deleted in place. Corrections, supersession, withdrawal, revocation, expiry, access restrictions and adjudications are represented by new linked events or records. Any legal retention exception must be separately authorised, auditable and accurately described; it must not be represented as an ordinary append-only operation.

### 3.4 Registry addresses and provenance

The registry is an index and resolution authority. It stores stable bank and record addresses, ownership, schema/version, current head references, provenance and verification state. It resolves an address to the authoritative record and proves where that record came from.

The registry must not become a second copy of the bank contents. Registry updates are versioned and auditable. A stale, missing, ambiguous, revoked or mismatched address/provenance entry fails closed.

### 3.5 Hash-chained records

Every append-only bank record is bound into a cryptographic record chain. The chain must bind the bank identity, bank-local sequence, canonical record identity, previous record hash, relevant external metadata and the declared hash algorithm/version. The first record uses a defined genesis value.

The bank record chain is distinct from the ARC event chain, character chain and Merkle trees. Their responsibilities and roots must be explicit. A valid hash chain proves integrity of the specified bytes and order; it does not prove truth, authorship, authority or source independence.

### 3.6 No silent edits

An existing record is immutable. A correction creates a new record/event with a typed relationship to the original, the reason, actor/authority, time, policy/version and evidence. The original remains retrievable and verifiable. Supersession does not erase history and does not imply that the original was false.

### 3.7 Candidate learning and verification

Learning first produces candidate knowledge. Candidate learning remains explicitly marked as candidate, with provenance, uncertainty, source references, model/function identity, episode and bank references. It cannot be silently promoted into verified knowledge or used as verified evidence.

The rule applies in both MODE 0 and MODE 1. MODE 0 may generate candidate hypotheses, interpretations, deductions, inductions, abductions, analogies or predictions. MODE 1 may evaluate claims against evidence. The reasoning operation itself does not permanently belong to only one mode. A candidate generated in either mode remains a candidate until the separate verification protocol authorises a new verified record. Promotion creates a new record; it never changes the original record's mode or status in place.

### 3.8 Reconstruction against the original

Any reconstruction from episode records, banks, spans, fragments, logs or derived representations must be checked against the preserved original source. Where exact reconstruction is claimed, compare exact bytes, byte length, ordering, encoding and original content hash. For text, also verify character sequence, line endings and declared normalization rules.

If byte equality is not expected because a declared transformation is lossy or semantic, the system must preserve the original, declare the transformation and its limits, apply a separately specified equivalence test, and report that semantic equivalence is not byte identity. Missing fragments, reordered fragments, substituted content or unexplained differences must fail reconstruction verification.

### 3.9 Shared concepts

A shared concept has one canonical concept identity and version. Banks and episodes reference that identity instead of copying the concept definition into every record. Context-specific claims, interpretations, evidence and relations remain separate records linked to the shared concept.

If the concept meaning changes, create a new concept version and a supersession/relationship event. Do not silently alter the old definition. A reference must resolve to the exact concept version used by the claim.

## 4. Integration map into MSSV2

The following is the required traceability map. The exact wording and placement must be reviewed against the complete current MSSV2 source before final ratification.

| Requirement | MSSV2 integration points | Required design outcome |
|---|---|---|
| 1. Separate episode per question | §§8.6, 15.1–15.2, 18.2 and 18.6 | Episode identity, question boundary, follow-up linkage, isolation and retry semantics |
| 2. One bank per reasoning function | §§1.2, 15.1, 17 and 18.1 | Stable function-to-bank binding; owned writes; controlled cross-bank reads |
| 3. Append-only banks | §§2.5, 11.2, 12.3, 12.6 and 18.5 | No update/delete; append transaction; immutable corrections and recovery |
| 4. Registry stores addresses/provenance | §§1.2, 2.6, 13 and Appendix B | Stable address resolution, provenance, version and head references; no payload duplication |
| 5. Hash-chained records | §§2.5, 12.3–12.4, 18.5 | Per-bank record chain, genesis, previous-hash binding, verification and tamper tests |
| 6. No silent edits | §§2.5, 8.6, 11.2 and 20.1 | Append-only corrections, supersession links, retained original and audit event |
| 7. Candidate learning until verified | §§8–9, 11.2, 13, 18.3 and 18.4 | Candidate/verified separation in both modes; independent verification; no in-place promotion |
| 8. Reconstruction checked against original | §§12.1–12.2, 18.5 and 19 | Exact byte/character round-trip or declared semantic equivalence; mismatch fails |
| 9. Shared concepts referenced | §§1.2, 2.6, 6, 11.2 and Appendix B | Canonical concept IDs/versions; references instead of duplicate concept payloads |

This matrix is a requirements map, not implementation evidence. Every row must ultimately link to a controlled artefact, component, test, result and retained evidence.

## 5. Questions the independent reviewers must answer

1. What is the precise episode boundary? Does one question always create one episode, and how are follow-ups, multi-part questions, retries, replay and concurrent requests represented?
2. Is an episode distinct from an ARC run, claim, record, session, conversation and bank? Define each identity and relationship.
3. What is the correct bank granularity? Does each of the 39 canonical engines own one bank, and how are non-engine support functions handled without inventing canonical engines?
4. How are bank reads, writes, permissions, transactions, ordering, isolation and cross-bank references enforced?
5. Is a bank-local sequence sufficient, or is a global ledger sequence also required? Define both without changing the ten-field record.
6. What exactly does the registry store: address, provenance, bank head, schema, version, ownership, authority, revocation, access policy and integrity state? Which fields are required?
7. How is a registry address resolved safely across storage migrations, replicas, backups, restores and stale references?
8. What is the canonical record-hash preimage? How are bank ID, bank sequence, episode ID, engine identity, metadata, previous hash, genesis and algorithm version bound?
9. How do the per-bank record chain, ARC event chain, character chain and Merkle trees interact without duplicating or contradicting integrity responsibilities?
10. How are candidate learning, verified knowledge, rejected candidates, contradictions, corrections and forgetting represented in both MODE 0 and MODE 1?
11. What independent verification is required before candidate learning can be promoted? Which existing seven-gate rules apply, and what additional gates are genuinely necessary?
12. How is reconstruction checked when source bytes are available, when only fragments remain, and when a transformation is intentionally lossy?
13. What is the exact distinction between byte identity, character identity, structural equivalence and semantic equivalence?
14. How are shared concepts assigned canonical identities and versions? How are contextual meanings, aliases, ontology changes and concept supersession handled?
15. How are cycles, dangling references, duplicate concepts, stale concept versions and registry corruption detected?
16. What happens when a bank, registry, hash chain or source artifact is unavailable or fails verification?
17. What are the concurrency, crash-recovery, backup/restore, replication and disaster-recovery requirements?
18. What privacy, access-control, retention and legal-deletion exceptions apply to episodes and banks?
19. Do the requirements introduce hidden changes to the 39 engines, 39 positions, 10 fields, 41-position ARC lifecycle, 128 domains or 15 families? If so, identify the conflict and propose a compliant alternative.
20. Which requirements are already satisfied by MSSV2, which are only partially specified, which are missing, and which conflict with existing provisions?

## 6. Required independent-review work

The external AI reviewers must:

1. Read the exact source documents and commit identified in the review handover. Do not rely on prior chat summaries or a branch name alone.
2. Read the complete current MSSV2, not merely the sections listed in the integration map.
3. Read Item 001, Item 002, Items 000, 004, 006, 007, 008 and 009, plus all relevant Phase 2 and PRIME STEST documents.
4. Review all relevant branch histories, merge ancestry, source files, tests, evidence and open decisions.
5. Distinguish owner requirements, ratified specification, unratified candidate text, repository-observed facts, prior owner reports, inference and proposals.
6. Identify every existing provision that already satisfies or partially satisfies a requirement. Do not create duplicate rules.
7. Identify contradictions, omissions, ambiguous terms, missing interfaces, unsafe assumptions and untestable claims.
8. Propose a coherent data model for episodes, banks, registry addresses, provenance, record chains, candidate learning, reconstruction and shared concepts.
9. Map the model to the existing 39 engines/functions and 39 positions. Do not invent engines, fields or firing positions.
10. Provide exact proposed specification text at the correct existing sections. If the current document structure cannot support a sound integration, explain why and provide a complete successor proposal without claiming it is ratified.
11. Provide an implementation map: requirement → specification section → registry/schema → engine/component → test → evidence.
12. Provide complete test designs, including positive, negative, boundary, adversarial, concurrency, crash/recovery, replay, tampering and migration cases.
13. Identify which existing Phase 2 code is relevant, which remains TEST_ONLY, and what it does not implement.
14. Explain trade-offs and why the recommended design is better than alternatives.
15. Do not modify the repository, branches, files, pull requests or issues. Do not merge, commit, delete, rename, run production operations or make owner decisions.
16. Do not claim tests were run unless raw outputs, environment and exact source commit are supplied.
17. Do not claim a hash proves truth, source identity, authorship, authority or independence.
18. Do not claim a specification change is ratified. All proposed changes remain PENDING owner decision.

## 7. Required reviewer report

Return one complete report with:

1. Reviewer identity/model, date, tools and independence limitations.
2. Exact repository, branch, commit and hashes of all reviewed sources.
3. Executive result: PASS, PARTIAL, FAIL or BLOCKED.
4. Source coverage table: read, not read, inaccessible and reason.
5. Requirement-by-requirement disposition: ALREADY_SPECIFIED, PARTIAL, MISSING, CONFLICT or NOT_ASSESSED.
6. Findings table: unique ID, severity, exact source location, evidence, impact, root cause, recommendation, acceptance test and residual risk.
7. Episode, bank, registry, provenance, hash-chain, learning, reconstruction and concept-reference data model.
8. Mapping to the canonical 39 engines/functions and fixed 39 positions.
9. Exact proposed MSSV2 section changes, with no duplicate disconnected rule set.
10. Requirement-to-design-to-code-to-test-to-evidence traceability matrix.
11. Test plan with setup, inputs, expected outcomes, test oracle, failure states and evidence requirements.
12. Review of Phase 2 source and its limitations.
13. Review of project/Git/register consolidation and the single-register rule.
14. Migration, compatibility, versioning and rollback considerations.
15. Unresolved questions requiring an owner decision.
16. Final recommendation and explicit non-claims.

## 8. Source documents to inspect

The controlling and supporting repository documents include:

- Item 001 — permanent numbering, naming and the single master register.
- Item 002 — project, file, script, code-production, Git, branch and publication rules.
- Item 005 — MSSV2, including its ratified baseline and unratified V2.1.0 candidate.
- Item 000 — project history.
- Item 004 — findings that prompted MSSV2.
- Item 006 — append-only change and why record.
- Item 007 — independent AI review instructions.
- Item 008 — independent review submissions, findings and owner decisions.
- Item 009 — completion and capability assessment.
- Item 013 and evidence/item_012 — source-image provenance and field-to-engine source evidence.
- Items 030–037 — PRIME STEST harness, catalogue, receipt verifier, fixtures, adapters, tests and instructions.
- Items 038–042 — v7.0.1 synthetic replacement suite and owner-supplied Termux run evidence.
- docs/PHASE2_FOUNDATION_0_2_0_GIT_HANDOVER.md.
- docs/phase2/IMPLEMENTATION_PHASE_PLAN.md.
- docs/phase2/RECONCILIATION_AND_AMENDMENT_REGISTER.md.
- docs/phase2/RECORD_HASH_FRAMING_DECISION.md.
- docs/phase2/OPEN_DECISION_REGISTER.csv and docs/phase2/MISSING_CONTROLLED_INPUTS.csv.
- phase2-testonly/README.md, pyproject.toml, scripts/RUN_PHASE2_TESTONLY.ps1, source modules and tests.
- specification-history/01 through 04, retained as historical lineage and findings.
- _A_C_T_I_O_N_ field, engine, firing-order and mapping documents.
- _10__P_R_I_M_E__39_ engine registry, build report, status and migration documents.
- _10__P_R_I_M_E_ architecture, repair and migration documents.
- _M_2_M_ claim, provenance, engine and migration documents.
- _P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_ source and test documents.
- _BRANCH_DUPLICATES source-integration review and workstream documents.
- SOURCE_INVENTORY.md and CONSOLIDATION_STATUS.md, whose migration statuses must remain evidence-bounded.
- _BRANCH_DUPLICATES/docs-axiompr1me-source-integration-20261220/docs/SOURCE_INTEGRATION_REVIEW.md.
- _BRANCH_DUPLICATES/docs-axiompr1me-source-integration-20261220/docs/SEMANTIC_INTERPRETATION_AND_EVIDENCE_ADJUDICATION.md.
- _BRANCH_DUPLICATES/docs-axiompr1me-source-integration-20261220/docs/WORKSTREAM_INTEGRATION_REGISTER.md.
- _BRANCH_DUPLICATES/docs-axiompr1me-source-integration-20261220/Axi0mPr1me_MASTER_SPECIFICATION.md.
- _A_C_T_I_O_N_/00_MASTER_INDEX.md and 01_FIELDS.md through 04_MAPPING.md.
- _10__P_R_I_M_E_/README.md and migration/repair reports; _10__P_R_I_M_E__39_/CHANGELOG.md, STATUS.md and MIGRATION_STATUS.md.
- _M_2_M_/README.md and MIGRATION_STATUS.md; PCO README and migration status; COG2 and DRME migration status files.

The reviewer must distinguish canonical authority from historical source, duplicate source, test-only implementation, migration evidence and unverified material.

## 8.2 Historical specifications, reviews and evidence records

The current repository tree contains 82 Markdown documents, including canonical governing documents, current project instructions, historical specification generations, independent reviews, supplemental evidence, source-project READMEs and migration records. The reviewer must classify the relevant documents by authority and date rather than treat every copy as equally normative.

Historical and supporting documents to inspect include:

- Item 003 MSSV1; Item 018 MSSV0; Item 019 predecessor MSSV1; Items 020–021 original and corrected architecture drafts.
- Item 010 other-projects review; Item 013 source-image provenance; Item 014 legacy execution/Git procedure; Item 016 legacy tools/location record.
- Items 022–024 Git correction and independent review reports; Items 026–027 supplemental component test evidence.
- specification-history/01_Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md.
- specification-history/02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md.
- specification-history/03_Axi0mPr1me_MASTER_SPECIFICATION_v2_0_0.md.
- specification-history/04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md.
- _BRANCH_DUPLICATES/docs-axiompr1me-source-integration-20261220/archive/superseded/ and the supporting source-integration README files.
- The imported source project READMEs, CHANGELOGs, STATUS files, REPAIR_REPORTs and MIGRATION_STATUS.md files under _10__P_R_I_M_E_/, _10__P_R_I_M_E__39_/, _A_C_T_I_O_N_/, _M_2_M_/, _P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_/, _C_O_G_2_/ and _D_R_M_E__W_O_R_K_B_E_N_C_H_/.
- The _F_I_L_E_S_/ category README files and the source inventory / consolidation status documents.

Item 005 is the current normative specification. Historical specifications and independent reviews provide lineage, evidence and findings; they do not silently override Item 005. Item 002 is the current governing Git/code-production procedure; legacy Item 014 and Item 016 do not override it. Supplemental test evidence applies only to its stated source, environment, commit and test scope.

The external source inventory is not complete: 25 repositories still require tree inspection and the source consolidation record states that full migration, duplicate resolution, file-type sorting and original Git-history preservation are NOT_DONE. The reviewer must not claim all external source documents have been reviewed or migrated unless those repositories are actually inspected.

## 8.1 Document authority and source-lineage boundaries

The reviewer must not flatten every imported source into one architecture. Item 005 MSSV2 is the current normative Axi0mPr1me specification; V2.0.0 is ratified and V2.1.0 is a candidate. Item 001 is the single master register. Item 002 governs repository and change procedures. Items 000, 006 and 008 are specialised historical/change/review records. The source-integration review dated 2026-12-20 records the prior architecture decisions and conflicts.

The historical source-integration review explicitly distinguishes the 10-PRIME 10+39=49 model, the 10-PRIME-39 39 firing identities with 68 implementation classes, the proposed ACTION 10-parent/39-child governance model, and the Axi0mPr1me 39 total firing identities. The canonical Axi0mPr1me model remains 39 total. Do not import ten parent authorities as ten additional firing engines. ARC ORC remains above the 39 engines.

ACTION is a 30-workstream source collection, not an additional engine registry. M2M contributes conservative asserted-versus-verified semantics as a candidate pattern, not a qualified runtime. PCO remains experimental and is not a secure sandbox. COG2 and DRME are partial source imports with additional source copies elsewhere. 10-PRIME, 10-PRIME-39, tRaXiOm and CURN lineages remain separate unless a later owner-approved migration explicitly integrates a bounded component.

SOURCE_INVENTORY.md reports 34 files imported from seven project sources, while several source repositories contain thousands of tree entries and 25 additional repositories still require inspection. The reviewer MUST mark uninspected source material NOT_REVIEWED and MUST NOT claim complete repository-wide migration or source review.

## 9. Generic Git execution procedure

The following procedure is generic. It contains no project name or numbered-item identity.

1. Identify the repository. Record owner, name and default branch.
2. List all branches. Record name, head commit and last update.
3. List all open pull requests. Record number, title, source branch, target branch, draft/ready state and head commit.
4. List recent workflows. Record branch, commit, result, failed job and failed step.
5. Detect duplicate work. If the same task exists on another branch or pull request, stop and report it before creating more work.
6. Fetch the target branch ref and exact head commit.
7. Fetch the working branch ref and exact head commit.
8. Compare commits ahead/behind and changed files.
9. Fetch the repository tree at the exact head and list every path.
10. Inspect the tree recursively. Prove file existence from the returned tree.
11. Locate the main register and fetch it at the exact head.
12. Locate project register, manifest, change log and history records; fetch them at the exact head.
13. Read the registers and list every entry with number, name and status.
14. Verify uniqueness, explain gaps and set the next number to the highest used number plus one.
15. Verify every tree file is registered or explicitly allowed to be unregistered.
16. Verify every register entry exists or is explicitly marked NOT_DONE.
17. If register validation fails, stop before code changes.
18. Fetch every file to be read or changed at the exact head and record its blob hash.
19. Read the governing documents before taking action.
20. Search branches and commit history for prior work on the task.
21. Inspect relevant commit differences. Do not repeat a failed change without explaining why.
22. Check workflow triggers, operating systems, language versions and required checks.
23. Verify the last successful workflow commit. If it is not the current head, mark the current head NOT_TESTED.
24. List missing paths, filename errors and broken references.
25. State the plan before changes: files to create, modify and preserve, and the branch to use.
26. Use one working branch per task.
27. Work in small batches, with no more than six files per batch.
28. After each batch, run the applicable tests and record command, result and commit.
29. Update the register, change log and history in the same controlled batch.
30. Generate test counts. Never hand-edit test totals.
31. Never claim PASS for tests that were not run.
32. Commit with a clear message.
33. Push and read back the remote head. Verify local and remote match.
34. Open or update one pull request. Its body states the work, changes, tests, exact commit and remaining work.
35. Wait for CI on the exact head and record every job.
36. On failure, read the logs, identify the first error, fix the cause, push and repeat.
37. Do not merge if CI is red, the register is invalid or the handover is missing.
38. Recheck pull requests and branches for conflicts and duplicate work before merging.
39. Merge only with owner approval and record the merge hash.
40. Fetch the target branch and verify that the merge is present.
41. Update the register and history with the merge commit and any required new pull request.
42. Delete a merged branch only when permitted; otherwise record why it is retained.
43. Write a handover stating what is done, changed, complete and remaining, with branch, commit, next action and reason.
44. List every created or changed record and path.
45. Give an exact status for every area. Do not report overall PASS merely because code builds or starts.

## 10. Generic project build procedure

The following procedure is generic. It contains no project name or numbered-item identity.

1. Define the project in one sentence: what it is and what it is not.
2. Create the repository, protect the main branch and prohibit direct main commits.
3. Create the main register on day one. Include one entry per item number, name, purpose and status.
4. Record the next number. A number is unused until allocated in the register.
5. Use functional folders for source, tests, documentation, evidence, scripts and workflows.
6. Write a README with purpose, limits, requirements and exact operating-system run commands.
7. Decide licence and ownership. Do not publish before the intellectual-property check.
8. Use the status words BUILT, PASS, FAIL, NOT_DONE, NOT_TESTED, NOT_PROVED, BLOCKED, UNKNOWN and NOT_RELEASED.
9. Never convert NOT_TESTED to PASS, UNKNOWN to TRUE or a hash match to truth.
10. Detect the operating system and ask the user to confirm it. Record the actual system separately from any selected display profile.
11. Provide menu sections for system, project/Git, files, tests, evidence, reports and handover.
12. Each menu option states what it reads, writes, changes, accesses over the network and requires for authorisation.
13. Make read-only operations the default. Writes, moves, renames and deletions require a preview and explicit confirmation.
14. Validate the register before tests or changes. Stop if it is invalid.
15. Provide unit tests with exact command, commit and pass/fail counts.
16. Provide self-tests with deliberately broken controls and prove that the controls catch them.
17. Use external systems only when explicitly selected and authorised. A fixture is not a real system.
18. Preserve evidence for every run: manifest, logs, receipts, environment and commit.
19. Provide a separate receipt verifier. A hash proves integrity only, not truth, identity or authority.
20. Compare runs for reproducibility and list differences.
21. Produce machine-readable and human-readable reports.
22. Human reports include summary, environment, results, failures, limits, evidence index and next steps.
23. State limitations and what was not tested or cannot be claimed.
24. Preserve an evidence archive and manifest, including failed runs.
25. Run automated checks on every push: register validation, unit tests, operating-system matrix and script parsers.
26. Pin language and tool versions in CI and reports.
27. A previous CI pass does not prove the current commit. Rerun the exact head.
28. Test real devices separately from CI and record device, operating system, version and result.
29. Write a handover after milestones and document updates.
30. Merge duplicate records, remove duplicate active entries, update the whole document and relist numbers and names.
31. Use one branch per milestone and one pull request per branch. Do not mix unrelated scope.
32. Before starting, inspect open branches, pull requests and failed workflows for duplicates and conflicts.
33. On failure, classify it, identify the first error, fix the cause and rerun. Do not hide it.
34. Pre-empt known failures: missing files, stale numbers, wrong branch, duplicates, parser errors and timeouts.
35. Release only when the foundation, operator experience, reporting and real-system tests are proven. Otherwise mark NOT_RELEASED.
36. An independent person must be able to install, run, test, inspect evidence and understand the report unaided. Otherwise the project is not complete.

## 11. External AI review prompt

You are an independent architecture, data-model, storage, security and software-assurance reviewer.

Review the nine owner requirements in Section 2 against the complete source materials in Section 8. Use the exact repository commit supplied with your assignment. Read the complete governing documents and all relevant implementation, test, evidence and historical materials. Do not rely on summaries.

Your task is to determine how the nine requirements should be integrated into the existing MSSV2 architecture. Identify what is already specified, partially specified, missing or contradictory. Do not duplicate requirements that already exist. Place each rule in the correct existing architectural responsibility and provide exact proposed text.

Preserve all existing canonical invariants: ten record fields, 39 engines, 39 positions, 41 ARC lifecycle positions, 128 domains and 15 families. Do not add fields, engines or firing positions. Keep MODE 0 and MODE 1 distinct. Candidate learning must remain candidate until separate verification in either mode.

Review episode boundaries, bank ownership, append-only behaviour, registry addresses/provenance, record hash chains, immutable correction events, candidate learning, reconstruction against original source and shared concept references. Define data structures, identities, references, sequence rules, transaction boundaries, access controls, versioning, failure states, migration and recovery.

Provide:
- a complete findings table;
- the proposed episode/bank/registry data model;
- a mapping to existing canonical engines and components;
- exact MSSV2 section-level amendment text;
- a requirement-to-design-to-code-to-test-to-evidence matrix;
- complete positive, negative, boundary, adversarial, concurrency, replay, crash/recovery and migration test designs;
- a review of the Phase 2 TEST_ONLY source and its limitations;
- alternatives and trade-offs;
- unresolved owner decisions;
- a final PASS, PARTIAL, FAIL or BLOCKED result.

Do not edit the repository, create branches, write files, open pull requests, merge, delete, run production operations or make owner decisions. Recommendations remain proposals until the owner decides. Distinguish supplied tests from tests actually executed. Do not claim runtime behaviour from static source inspection. Do not treat hashes as proof of truth or authorship. Do not claim that V2.1.0 is ratified.

Before reporting, verify that every material finding has exact source evidence and a proposed acceptance test. If source access is incomplete, mark the review PARTIAL or BLOCKED.

**End of Item 043.**
