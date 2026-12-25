# 007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS

**Item:** 007  
**Status:** ACTIVE — REVIEW INSTRUCTIONS  
**Version:** 1.0.0  
**Date:** 2026-12-22  
**Project:** Axi0mPr1me / PRIME

## 1. Purpose

Give independent AI reviewers the latest real project documents. Ask them to find errors, omissions, contradictions, risks and better designs. Permit creative improvements. Require evidence and measurable conclusions.

This is a review assignment, not the master specification. Reviewers cannot change the repository or silently replace the owner's approved design.

## 2. Exact materials

Give each reviewer the same repository, branch and commit. Provide:
1. Item 005 — latest MSSV2 source, including any unratified successor candidate.
2. Item 002 — project instructions and Git rules.
3. Item 001 — numbering and register.
4. Item 003 — V1 predecessor.
5. Item 004 — findings that prompted V2.
6. Item 006 — change and why register.
7. Item 009 — completion and capability assessment rules.
8. Relevant implementation/test sources when implementation claims are reviewed.

Do not use copied snapshots embedded in another document. State the exact commit and SHA-256 of every reviewed source file. Also enumerate all remote branches, record each head commit SHA, inspect recursive trees, and examine the full diffs and contents of all branches relevant to the review. Report branch classifications, duplicate or conflicting work, unresolved dependencies and any branch that could not be inspected. A review limited to main is PARTIAL, not COMPLETE.

## 3. Independence and research

Each reviewer works independently before seeing the other review. Reviewers analyse source files directly, challenge assumptions, identify contradictions, research primary standards and technical sources, distinguish fact/inference/proposal/unknown, cite exact source and edition, and state tests not run as NOT_TESTED.

Reviewers must not claim tests they did not run, claim capability from architecture text alone, silently rename files, change the repository or treat agreement as proof.

## 4. Technical review scope

Review purpose and boundaries; ten-field records and atomic claims; 39 engines and positions; SPINES, SKILLS, ORCS and ARC ORC; field-to-engine mapping; 15 families and 128 domains; ontology, classifier, activation matrix and criticality; MODE 0/MODE 1 and seven gates; evidence, provenance, independence and reviewer identity; signatures, keys, revocation and replay; ARC lifecycle, outcomes, aggregation, persistence and recovery; determinism, concurrency, security and AI threats; learning, memory, retention and forgetting; tests, capability measurement, deployment and release gates.

Review Item 002 separately. Determine whether headers, paste-and-run generator, numbering, local/Git path tracking, generated-child inheritance, safe execution, push and read-back rules are complete. Do not copy those operational rules into Item 005.

## 5. Creative licence

Reviewers may propose a different architecture, simpler data model, changed engine boundaries, better algorithms, storage, evidence model, domain design, execution method or learning method. Do not preserve a weak design because it is already written.

For every proposal, explain the problem, benefit, cost, risk, migration impact and test method.

If proposing a successor specification, return the COMPLETE document, not only a patch or comments. Keep the same broad style: title, control data, scope, numbered sections, tables, normative rules, tests, limitations and revision record. Preserve valid source facts. Mark each changed requirement and explain why. Improve the structure where clarity requires it.

## 6. Quantitative assessment

Use Item 009. Do not invent one intelligence score. For each requirement and capability report test set/version, sample size, applicable, executed, passed, failed, skipped and untested counts, coverage, pass rate, predeclared threshold, raw results, environment and limits. Coverage and pass rate are separate. Results apply only to tested tasks and environments.

## 7. Required report

Return one Markdown report with:
1. Reviewer identity, independence statement and date.
2. Repository, branch, commit and source hashes.
3. Executive result: PASS / PARTIAL / FAIL / BLOCKED.
4. System purpose and boundaries.
5. Architecture and data model.
6. Engines, positions and ARC.
7. Domains, ontology and activation.
8. Evidence, trust and promotion.
9. Security, replay, storage and recovery.
10. Tests and capability results.
11. Separate critique of Item 002.
12. Findings table: ID, severity, exact location, evidence, impact, proposed fix and acceptance test.
13. Quantitative completion/capability table.
14. Complete proposed successor specification, if changes are recommended.
15. Migration impact, tests performed/not performed and final recommendation.

## 8. Reviewer assignments

**Reviewer A — adversarial systems review:** Act as an independent principal systems architect, formal-methods reviewer and security reviewer. Try to falsify the specification. Find ambiguity, contradiction, missing states, unsafe assumptions, incomplete interfaces and untestable claims. Research primary sources. Propose a stronger complete successor where justified.

**Reviewer B — implementation and assurance review:** Act as an independent software architect, test engineer, data/provenance specialist and release assessor. Determine whether every requirement can be implemented and objectively tested. Challenge data model, engine mapping, storage, signatures, recovery, test oracles and capability thresholds. Propose a stronger complete successor where justified.

A reviewer must not see the other review until its own report and proposed successor are complete.

## 9. Comparison and owner decision

Compare findings by issue. Mark agreement, disagreement and unique findings. Reproduce disputed tests where possible. Reject unsupported claims. Record owner decisions in Item 008. Record accepted changes in Item 006. Update Item 005 only through a versioned revision. Preserve reports and source hashes. Run the agreed regression suite. Do not close findings without evidence.

## 10. Completion rule

A review is COMPLETE only when its full report, exact source identity, findings, quantitative tables and any proposed successor are received and registered. Sending a prompt is PREPARED. A response without source hashes or evidence is PARTIAL. An AI statement that it reviewed a file is not proof unless the source and output are retained.

**End of Item 007.**


## 11. Open-ended review, complete corrections and code deliverables

The review is deliberately open-ended. The reviewer is not being asked to confirm the owner's existing design or to reach a predetermined conclusion.

1. **Review the whole system.** Reviewer A and Reviewer B may examine and challenge any part of PRIME, its specifications, operating rules, data model, architecture, algorithms, implementation, tests, evidence model, security model, deployment model or project structure. Their assigned specialities guide emphasis; they do not restrict the scope of either review.
2. **Challenge assumptions.** Identify requirements that are ambiguous, contradictory, unnecessary, unsafe, untestable, technically unsound or more complicated than needed. Explain when an existing design should be simplified, replaced or removed. Do not preserve a design merely because it is already documented or implemented.
3. **Work within explicit boundaries.** Do not change the repository, branches, files, issues or pull requests during review. Do not run destructive operations, expose credentials, or claim owner authority. Treat existing requirements as reviewable propositions unless they are explicitly identified as legal, safety, security or owner-imposed constraints. Even then, explain conflicts and propose safe alternatives rather than silently overriding them. Separate mandatory constraints, owner preferences, inherited design choices and reviewer proposals.
4. **Evidence for every material finding.** Give a unique ID, severity, exact file and section or code location, quoted or precisely described evidence, reproducible reasoning, practical consequence, confidence and the test that would confirm or reject the finding. Label each statement FACT, INFERENCE, PROPOSAL, ASSUMPTION or UNKNOWN. Cite primary technical sources and exact editions where external standards or claims are used.
5. **Provide the actual correction.** For every finding for which a code correction is appropriate, provide complete, usable replacement code—not merely pseudocode, fragments, a diff, or instructions to the owner. Identify the exact destination path, filename, language/runtime, dependencies, interfaces, inputs, outputs, side effects and compatibility implications. Include all required supporting files. If a full implementation cannot responsibly be supplied, state precisely what is missing and mark it PARTIAL or NOT_TESTED; do not present a sketch as finished code.
6. **Explain why the correction is better.** For each proposed correction, compare the current and proposed approaches. Explain the fault addressed, expected benefit, trade-offs, complexity, performance/security/reliability effects, migration cost, compatibility impact and new risks. State why the proposal is preferable and the conditions under which it would not be.
7. **Test the correction.** Supply complete tests or reproducible test commands, test fixtures and expected results. Where execution is available and safe, run the tests and retain raw output, environment and exit status. Separate tests supplied from tests actually executed. Mark anything not run NOT_TESTED. Include regression, negative, boundary, failure-recovery and adversarial tests where relevant. A passing self-test is not independent proof.
8. **Compare alternatives.** Where materially different designs are plausible, compare them against explicit criteria and explain the selected recommendation. A reviewer may recommend a substantially different architecture or a clean replacement rather than patching the current design.
9. **Deliver complete successor documents when needed.** If specification changes are recommended, provide each complete proposed successor document, with title, control data, scope, definitions, normative requirements, tables, interfaces, test criteria, limitations and revision history. Do not provide only changed paragraphs. Preserve the existing ratified V2.0.0 source as historical authority; label any successor as a proposal and do not imply owner approval.
10. **No predetermined outcome.** A review may conclude that the current design is sound, partly sound, unsuitable or should be replaced. Explain the evidence for the conclusion. Do not optimise for agreement with the owner, another reviewer or a prior AI response.
11. **Separate reviewer work.** Each reviewer must complete and retain their own report, proposed code and successor documents before receiving the other review. Disclose model identity, tools, source access, limitations and any inability to provide genuine independence. Do not claim two independent reviews if the same model/session produced both.
12. **Required correction register.** Include a table linking each finding to: affected requirement/file; severity; evidence; root cause; proposed disposition; complete replacement file(s) or code; reason for improvement; tests supplied; tests executed; results; migration steps; residual risk; and owner decision (PENDING until the owner decides).

These requirements supplement sections 1–10. If there is a conflict, preserve the source and report the conflict rather than silently rewriting authority.

**End of Section 11.**


## 12. Item 043 — nine architecture requirements review assignment

The reviewer must review Item 043 and the exact MSSV2 source commit supplied in the assignment. The nine owner requirements concern: separate episodes per question; a dedicated bank for each reasoning function; append-only banks; registry-held addresses and provenance; hash-chained records; immutable existing records; candidate learning pending separate verification; reconstruction checked against original source; and shared concepts referenced rather than copied.

Review each requirement against the complete MSSV2 architecture and the governing project documents. Identify existing coverage, partial coverage, omissions and contradictions. Integrate recommendations into the correct existing specification responsibilities; do not create a disconnected duplicate list. Preserve the ten-field record, 39 engines, 39 positions, 41-position ARC lifecycle, 128 domains, 15 families and MODE 0 / MODE 1 contract. Candidate learning must remain unverified in both modes until the separate verification protocol passes.

The required output includes exact source identity and hashes; source coverage; findings with evidence and acceptance tests; episode/bank/registry/provenance/hash-chain data model; mapping to canonical engines; proposed MSSV2 text; requirement-to-design-to-code-to-test-to-evidence traceability; complete positive/negative/boundary/adversarial/concurrency/recovery/replay tests; Phase 2 TEST_ONLY limitations; alternatives; unresolved owner decisions; and an executive result of PASS, PARTIAL, FAIL or BLOCKED.

Item 043 supplies the complete external AI prompt and the two generic Git/project procedures. Reviewers are read-only: no repository writes, branch changes, pull requests, merges, production operations or owner decisions. A prompt being prepared or sent is not a completed review. Item 008 records submissions and owner decisions when actual reports are received.
