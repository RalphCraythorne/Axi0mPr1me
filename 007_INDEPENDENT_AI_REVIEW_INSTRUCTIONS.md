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

Do not use copied snapshots embedded in another document. State the exact commit and SHA-256 of every reviewed source file.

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
