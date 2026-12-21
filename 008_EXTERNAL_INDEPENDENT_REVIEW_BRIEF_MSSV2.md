# Axi0mPr1me — MSSV2 External Independent AI Review Brief

**Repository item:** 008  
**Short reference:** `EIR-V2`  
**Status:** PREPARED FOR TWO INDEPENDENT REVIEWERS — NOT SENT; TARGET IS OWNER-RATIFIED MSSV2


**Owner-declared authorship and permitted-use notice:** I, Ralph Craythorne, declare that I created and own the original Axi0mPr1me material authored by me, including the Version 2.0.0 specification. Third-party materials remain subject to their respective rights and licences. The material is provided only for the requested independent technical review. No permission is granted for AI/ML training, pre-training, fine-tuning, model improvement, unrelated model-evaluation or benchmark datasets, scraping, crawling, indexing, harvesting, text-and-data mining, bulk extraction, dataset/corpus creation, republication, redistribution or unrelated commercial reuse. Check each AI service's current terms and settings before upload; this notice cannot technically control service-side retention or override provider terms or applicable law. Do not upload where prohibited training or reuse cannot be ruled out; declare any uncertainty in the review report.

**Document number:** 06  
**Document type:** External review protocol, evidence instructions and copy-ready prompts  
**Review target:** Axi0mPr1me Master System Specification Version 2.0.0  
**Review status:** REVIEW REQUEST PREPARED — NOT YET SENT; NO EXTERNAL REVIEW COMPLETED  
**Prepared:** 2026-12-21  
**Related documents:** Documents 1–5 in this repository sequence

---

## 1. Purpose

This document prepares two independent AI reviewers to conduct a rigorous, evidence-backed review of Axi0mPr1me Version 2.0.0.

The goal is not to obtain agreement, praise or a superficial summary. The goal is to discover defects, contradictions, unsafe assumptions, missing requirements, implementation barriers, security weaknesses, untestable claims and taxonomy problems before Version 2 is considered for ratification or implementation qualification.

Both reviewers must independently examine the full Version 2 specification and conduct their own research. Item 007 (REV-V2) is a useful list of earlier observations, not an answer key and not a limit on the review. Reviewers must challenge Item 007 (REV-V2) where they disagree and must report important issues that it missed.

**The prompts in this document have not been submitted to any external AI. No external review has been completed.**

## 2. Exact review materials

Provide each reviewer with the same source set:

| Sequence | Document | Purpose |
|---|---|---|
| 1 | [Item 003 (MSSV1) — Version 1.0.1 predecessor](003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md) | Last ratified predecessor baseline and inherited requirements |
| 2 | [Item 004 (MSSV1 findings) — Findings prompting Version 2](004_FINDINGS_PROMPTING_MSSV2.md) | Original reasons for the successor |
| 3 | [Item 005 (MSSV2) — Version 2.0.0 master specification](005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md) | Primary review target; complete owner-ratified specification |
| 4 | [Item 006 (MSSV2_DOMAIN_FINDINGS) — Version 2 domain/family findings](006_DOMAIN_FAMILY_ACTIVATION_MATRIX_FINDINGS_MSSV2.md) | Earlier ontology and coverage findings |
| 5 | [Item 007 (REV-V2) — Comprehensive review findings](7_COMPREHENSIVE_V2_SPECIFICATION_AND_ENGINEERING_REVIEW__REV_V2.md) | Recoverable earlier commentary and expanded internal review |

**Primary target:** Item 005 (MSSV2), the owner-ratified operative specification.  
**Context only:** Items 001, 002, 004 and 005.  
**Submission-format and self-contained source package:** `009_MASTER_AI_REVIEW_WORK_PACKAGE_MSSV2.md` is the mandatory review assignment and contains complete snapshots of `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md` and `014_EXECUTION_AND_GIT_PROCEDURE.md`, together with repository-governance and operating-rule review questions. Give the complete package to each reviewer. The embedded specifications are review snapshots only; Items 005 and 014 remain the canonical authorities. A discrepancy must be resolved in favour of the canonical source, not the embedded copy.  
**Rule:** Do not assume that an issue is real merely because Item 007 (REV-V2) says so. Verify it in the master and sources. Do not assume that an issue is absent merely because Item 007 (REV-V2) does not mention it.

The complete Version 2 specification is also embedded in Appendix Z of the mandatory report-template file. Reviewers must inspect all sections, appendices, inherited text and v2 successor amendments in that complete source. The canonical repository file remains the source of truth; compare the embedded copy with its recorded source blob SHA. If the AI platform cannot reliably process the entire file, the reviewer must say so, identify what was not read, and request or process the missing portions. It must not claim an exhaustive review of material it did not inspect.

## 3. Independence rules

Each reviewer must:

1. Receive the same source files and the same base prompt.
2. Work independently and not see the other reviewer's report before submitting its own.
3. Conduct its own line-by-line analysis of Version 2.
4. Conduct its own research using primary and authoritative sources.
5. Verify every issue against the exact text and section reference.
6. Challenge the earlier findings rather than simply repeat them.
7. Identify additional findings that are absent from Item 007 (REV-V2).
8. Distinguish a confirmed defect from a risk, hypothesis, recommendation or unresolved question.
9. Not invent tests, standards, clauses, quotations, source links, publication dates or implementation facts.
10. Not claim that code or runtime tests were executed unless it actually executed them and can provide the exact command, environment, inputs and raw output.
11. Not infer that a specification requirement has been implemented because it is described in the specification.
12. Not infer that a test passes because a test is specified, a test count is reported, or a process exits with code zero.
13. Avoid changing the canonical 10-field record, 39 engines, 39 positions, 128-domain/15-family baseline, two modes, seven gates or ARC architecture merely to make the design more conventional. Challenge these invariants where justified, but provide evidence and migration consequences before proposing a change.
14. Avoid wholesale rewriting as the first response. First provide an auditable defect report. A proposed successor draft may be supplied separately after findings are complete.

## 4. Required research standard

Use the highest-quality sources available. Prefer primary sources and standards bodies over summaries, blogs or vendor marketing.

### 4.1 Source hierarchy

Use sources in this order where relevant:

1. International standards bodies and official standards catalogues: ISO, IEC, IEEE, ITU and other recognised standards organisations.
2. Government technical authorities and laboratories: NIST, CISA, ENISA, national cybersecurity centres, national metrology institutes, data-protection regulators and relevant public authorities.
3. Official standards and technical specifications from W3C, IETF, IANA, Unicode Consortium, OASIS and similar bodies.
4. Official security and adversarial-testing resources: OWASP, MITRE ATT&CK/ATLAS, FIRST, CERT/CC and recognised red-team guidance.
5. Official domain classification authorities: UNESCO, OECD, WHO, ACM, national statistical agencies and specialist scientific bodies.
6. Peer-reviewed research, conference proceedings, technical reports and reputable academic institutions.
7. Practitioner material and community discussions only as supplementary evidence, clearly labelled as such.

Do not use a search-result snippet as the sole support for a material technical claim. Open and inspect the source. Where the source is paywalled, use the official abstract/catalogue and say that the full text was not available. Do not invent clause-level claims from an abstract.

### 4.2 Standards and reference areas to investigate

The following are a starting set, not a closed list. Verify their current edition/status and applicability at the time of review.

**AI governance, risk and assurance**
- NIST AI Risk Management Framework 1.0 (NIST AI 100-1).
- NIST Generative AI Profile (NIST AI 600-1).
- NIST SI Risk Management Framework 2.0 initial public draft, dated 9 December 2026. It is a draft open for public comment until 8 February 2027, not a final standard.
- ISO/IEC 42001:2023 — AI management systems.
- ISO/IEC 23894:2023 — AI risk management.
- IEEE 7000-2021 — ethical concerns during system design.
- Applicable AI laws and regulations in the proposed deployment jurisdictions. Distinguish binding law from voluntary frameworks.

**Systems and software engineering**
- ISO/IEC/IEEE 15288 — system life-cycle processes.
- ISO/IEC/IEEE 29119 series — software testing.
- ISO/IEC 25010:2023 — product quality model.
- ISO/IEC 12207 where software life-cycle processes are relevant.
- NIST SP 800-218 SSDF — secure software development.
- NIST Cybersecurity Framework 2.0.
- Relevant secure coding, supply-chain, configuration-management and operational-resilience guidance.

**AI security and adversarial testing**
- NIST adversarial machine-learning taxonomy, including NIST AI 100-2e2025.
- MITRE ATLAS.
- OWASP GenAI Red Teaming Guide and GenAI Red Teaming Manual v1.0 (2026).
- OWASP Top 10 for LLM Applications, checking the latest edition.
- CISA Secure by Design and secure software guidance.
- Relevant threat modelling, vulnerability disclosure and incident-response practices.

**Ontology, domains, data quality and provenance**
- W3C SKOS and relevant OWL/RDF recommendations.
- W3C PROV data model and PROV-O.
- ISO/IEC 11179 metadata registries.
- OECD Frascati Manual / Fields of Research and Development classification.
- UNESCO Fields of Education and Training classification.
- ACM Computing Classification System.
- WHO ICD-11 and ICF, within health-specific scope.
- Relevant scientific, engineering, legal, financial, geospatial, metrology and statistical classification systems.

**Evidence, cryptography and records**
- Current authoritative cryptographic standards and algorithm guidance.
- Key management, digital signature, trusted timestamp and certificate/trust framework standards.
- Evidence provenance, audit logging, tamper-evidence, transparency logs, secure backup and retention guidance.
- Applicable privacy, data-protection, records-management and electronic-signature laws.

### 4.3 Citation rules

For each important finding or recommendation:

- cite the issuing organisation, full title, identifier, edition/version, date and status;
- provide an official URL or DOI;
- cite the exact clause, section, page or numbered recommendation where available;
- explain what the source actually says and how it applies to Axi0mPr1me;
- distinguish a mandatory requirement from guidance, voluntary framework, draft proposal or research recommendation;
- state access limitations and uncertainty;
- do not claim that citing a standard means the specification conforms to it.

A citation must support the statement immediately next to it. Do not add decorative citations or cite a standard simply because its name sounds relevant.

## 5. Scope of the technical review

Review every major element, including but not limited to:

### 5.1 Normative coherence and document control
- Single normative keyword set and definitions.
- Inherited v1.0.1 text versus v2 delta.
- Precedence, supersession and conflict resolution.
- Historical approval statements versus v2 draft authority.
- Defined terms, abbreviations, references and cross-links.
- Internal consistency of all numbers, counts, tables and appendices.
- Whether every normative statement has an identifiable subject, condition, action and outcome.

### 5.2 Requirements quality and formal specification
- Completeness, consistency, necessity, feasibility, verifiability and traceability.
- Ambiguous terms such as “independent”, “complete”, “valid”, “real”, “deterministic”, “atomic”, “verified” and “authorised”.
- Preconditions, postconditions, invariants and failure behaviour.
- State machines, transition tables, temporal ordering and concurrency.
- Whether requirements can be translated into schemas, algorithms and tests without guesswork.
- Formal methods opportunities: state-transition systems, invariants, temporal logic, model checking, property-based testing and proof obligations.

### 5.3 Canonical architecture and engine execution
- Ten-field record contract.
- Six SPINES, 29 SKILLS, four ORCS and 39 canonical identities.
- Fixed 39-position order and eight execution blocks.
- ARC ORC as controller rather than an extra engine.
- 68 implementation classes versus 39 canonical engine bindings.
- Engine contracts, interfaces, preconditions, postconditions, side effects and error semantics.
- Controller events versus canonical firing positions.
- Whether the field-to-engine mapping is precise, consistent and executable.

### 5.4 Domains, families and ontology
- Whether the 15-family/128-domain baseline is coherent and fit for purpose.
- Family organising principles and category consistency.
- Definitions, inclusion/exclusion rules, aliases, hierarchy, relations and overlap.
- Single-primary-domain policy and interdisciplinary claims.
- Unknown, ambiguous, compound and out-of-catalogue input handling.
- Classifier design, confidence, calibration, thresholds and deterministic replay.
- Crosswalk to appropriate external taxonomies without treating one taxonomy as universal.
- Whether the proposed 128 × 24 matrix is correctly defined and governable.
- Whether all 3,072 decisions can be authored, tested, signed and maintained.

### 5.5 Records, semantics and measurement
- SEQUENCE allocation, uniqueness, concurrency and recovery.
- LOCATION, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION and CAUSE semantics.
- Atomic claim splitting and preservation of meaning.
- Identifier namespaces, controlled vocabularies and sentinels.
- Units, dimensional analysis, precision, uncertainty, calibration and traceability.
- Time zones, time intervals, temporal ordering and geospatial reference systems.
- Causal assertions versus correlation, chronology, provenance and dependency.
- Canonical serialization, Unicode, decimal/rational representation and schema evolution.

### 5.6 Modes, evidence and promotion
- MODE 0 versus MODE 1 separation.
- The seven promotion gates.
- Exact-claim support/refutation and semantic matching.
- Evidence quality, source authenticity, freshness, admissibility and method limitations.
- Reviewer identity, independence, conflicts of interest and common-source/correlation risks.
- Receipt binding, signatures, expiry, revocation and replay prevention.
- Separate MODE 1 record creation, sequence allocation and atomic commit.
- Whether PROVED0, VERIFIED1, REJECTED1, UNRESOLVED and other verdicts are correctly scoped.

### 5.7 ARC lifecycle and state model
- ARC_OPEN, all 39 positions and ARC_CLOSE_AND_VERIFY.
- Expected 41 top-level lifecycle positions.
- Slot outcomes, per-claim sub-results, run statuses, verdicts, workflow states and test states.
- Empty claim sets, held claims, skipped positions, aborted positions, optional failures and mandatory failures.
- Aggregation precedence and truth table.
- Persist/read-back/verify semantics.
- Crash recovery, partial writes, idempotency and replay.
- COMPLETE, PARTIAL, FAILED and UNSEALED semantics.
- Whether any status can be misreported as success.

### 5.8 Security and threat modelling
- Assets, adversaries, trust boundaries and attack surfaces.
- Authentication, authorisation, least privilege and separation of duties.
- Key custody, signing, verification, revocation, rotation and recovery.
- Supply-chain and dependency security.
- Prompt injection, tool abuse, malicious documents, data poisoning and retrieval/source substitution.
- Insider threat, reviewer collusion, source manipulation and authority impersonation.
- Rollback, replay, equivocation, fork and log tampering.
- Privacy, retention, deletion, data minimisation and leakage.
- Denial of service, resource limits and safe failure.
- Incident response, backup, restore and disaster recovery.
- Red-team and blue-team test design.

### 5.9 Testing, qualification and capability claims
- Requirement-to-test traceability.
- Test oracle independence and test-data leakage.
- Unit, integration, system, acceptance, security, resilience and independent qualification.
- Positive, negative, boundary, ambiguous, metamorphic, fuzz, mutation and adversarial testing.
- Matrix-cell and domain coverage.
- Predeclared metrics and thresholds.
- Held-out datasets and independent replication.
- Distinction between static inspection, schema validation, self-test, runtime test and independent qualification.
- Whether claimed intelligence/reasoning/learning/planning/memory capabilities have operational definitions and defensible metrics.

### 5.10 Operations, migration and governance
- Deployment profiles and supported platforms.
- SQLite/storage durability and concurrency assumptions.
- Installation, configuration, observability and operator controls.
- Backup, restore, migration and source inventory completeness.
- Release gates and change management.
- Regulatory applicability and sector-specific constraints.
- Lifecycle ownership, approvals, exceptions and auditability.

## 6. Required adversarial test scenarios

Do not limit the review to these scenarios. Add further cases based on the specification and research.

1. Empty input; whitespace-only input; malformed encoding; duplicate JSON keys.
2. Compound input with two claims requiring different domains.
3. One claim with two independent propositions that cannot be split without loss of meaning.
4. Ambiguous domain; out-of-catalogue domain; adversarial keyword bait; misleading alias.
5. Matrix missing one cell; duplicate cell; stale version; invalid signature; revoked signer.
6. Matrix says SKIP while a conditional trigger is true.
7. Mandatory slot is marked SKIP.
8. Conditional trigger is unknown or unavailable.
9. A held claim exists alongside an independently processable claim.
10. A PARTIAL run contains a claim whose evidence otherwise appears sufficient for promotion.
11. A mandatory engine fails after several positions have executed.
12. Optional engine fails while the store remains trustworthy.
13. Process crashes before ARC_OPEN; after OPEN; after a slot; during close persistence; after close write but before read-back.
14. Persisted close differs from proposed close.
15. Close event exists but a referenced event, receipt, Merkle proof or checkpoint is missing.
16. Two concurrent requests reserve the same sequence or use the same idempotency key.
17. Retry uses the same idempotency key with different input bytes.
18. Clock rollback, clock skew, daylight-saving transition and timestamp ambiguity.
19. Receipt is expired, revoked, replayed, signed by an untrusted key or bound to another claim.
20. Two apparently independent sources derive from the same upstream report.
21. Evidence matches wording but not time, location, population, quantifier, scope or negation.
22. A source reports an allegation; the system must not treat the allegation as a verified fact merely because the report exists.
23. Correlation or temporal precedence is presented as causation.
24. Measurement uses incompatible units or an invalid calibration record.
25. Model output changes across runs despite an unchanged declared request.
26. Prompt injection appears inside a source document, evidence artifact or retrieved webpage.
27. Malicious registry update attempts to downgrade policy or replace an approver.
28. Attacker restores an old database and old valid signature chain.
29. A user attempts to bypass TEST_ONLY isolation or execute an unapproved external action.
30. Migration scan omits an untracked file, LFS object, branch, local copy or inaccessible root.

For each scenario, state the expected safe result and the exact requirement that enforces it. If the specification does not define the result, report a gap rather than inventing a behaviour.

## Mandatory reviewer submission format — Markdown report

Each reviewer must observe the owner-declared authorship, ownership and limited-use notice at the beginning of this brief and in the Item 009 review work package. Use the materials solely to conduct the requested review and prepare the report. Do not use them for model training, fine-tuning, unrelated datasets, scraping, crawling, indexing, harvesting, mining, redistribution or other unrelated purposes. Before processing, check and disclose the AI service's current no-training, retention and confidentiality terms/settings. If these cannot be verified, disclose that limitation and do not describe the service as providing a no-training guarantee.

Each reviewer MUST submit one complete, standalone UTF-8 Markdown file (`.md`) as the primary deliverable. A chat response alone is not an acceptable final submission. Other formats may be supplementary but do not replace the Markdown report.

**Required filenames**
- Reviewer A: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_A.md`
- Reviewer B: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_B.md`
- Cross-review adjudication: `Axi0mPr1me_V2_DRAFT_CROSS_REVIEW_ADJUDICATION.md`

**Required structure:** use the 15-section report outline in §7.2 of this brief, in order, followed by appendices. Retain a non-applicable section and explain why; do not delete it.

**Freedom to investigate:** this is a common reporting contract, not a restriction on methods, depth, creativity, length or discovery. Add any extra sections, subsections, diagrams, formal models, test catalogues, threat models, taxonomies, code, comparisons and appendices needed. Do not omit mandatory sections or finding fields.

**Evidence discipline:** identify the exact reviewed commit/blob SHA; cite exact specification locations and external sources; separate fact from inference; distinguish static analysis from executed tests; never invent a test result, citation or source. Preserve original reviewer reports unchanged. A proposed revised specification must be a separate, clearly labelled unapproved proposal.

## 7. Required report format

The sole canonical report outline is §7.2 of this brief. Reviewers MUST preserve its 15 numbered sections, their order, the appendices heading and the required finding fields. Item 009 is the self-contained technical review assignment and source package; it is not a separate report-template authority.

The report outline is a submission-format control, not a source of system requirements. If report formatting and this brief differ, this brief controls the requested deliverable. If either differs from Item 005 on system behaviour, Item 005 is the review target and the reviewer must report the discrepancy rather than silently choosing one.

### 7.2 Mandatory 15-section report outline

1. Executive summary and overall disposition.
2. Scope, reviewed artefacts, branch, commit and blob identities.
3. Review methodology, tools, sources and evidence limitations.
4. System purpose, architecture and canonical invariants.
5. Normative language, document control and version lineage.
6. Requirements quality, completeness and traceability.
7. Ten-field record model, data semantics and serialization.
8. Canonical engines, fixed firing order and ARC lifecycle.
9. Domain catalogue, families, ontology and activation matrix.
10. MODE 0/MODE 1, evidence, trust and promotion gates.
11. Security, privacy, threat model and abuse resistance.
12. Testing, benchmarks, determinism and qualification.
13. Operations, implementation, migration and governance.
14. Complete findings register with severity, evidence, impact and required action.
15. Conclusions, prioritized recommendations and unresolved decisions.

Appendices MUST contain supporting test vectors, traceability matrices, source lists, calculations and supplementary evidence. A finding must not be counted as resolved solely because a proposed text change exists; identify the exact evidence required for closure.

### 7.1 Finding record schema

For every finding, use this structure:

| Field | Required content |
|---|---|
| Finding ID | Stable unique identifier, e.g. REV-A-F001 |
| Title | Short, specific statement |
| Severity | Critical / High / Medium / Low / Informational |
| Category | Normative / architecture / data / ontology / evidence / security / testing / operations / governance / other |
| Status | Confirmed defect / gap / risk / hypothesis / open decision |
| Exact location | Version, section, subsection, table, appendix and line/page if available |
| Evidence | Short quotation or precise paraphrase with citation |
| Reasoning | Why it is a defect, gap or risk |
| Impact | What can fail or be misunderstood |
| Reproducibility | Exact steps or conditions, if applicable |
| Proposed correction | Precise text, schema, algorithm or policy change |
| Required tests | Concrete test cases and expected outcomes |
| External references | Exact authoritative citations |
| Confidence | High / Medium / Low, with explanation |

Severity definitions:
- **Critical:** can enable false VERIFIED1/COMPLETE claims, unsafe execution, material security compromise, irrecoverable integrity loss or invalid authority.
- **High:** blocks reliable implementation, qualification, or a major required capability.
- **Medium:** material ambiguity, maintainability, interoperability or operational risk with a viable workaround.
- **Low:** local clarity, usability or documentation improvement.
- **Informational:** useful observation without a demonstrated defect.

## 8. Independent testing and validation rules

The reviewer must not confuse the following:

- Static text inspection is not runtime testing.
- A syntax/schema pass is not semantic correctness.
- A unit test is not an integration test.
- A synthetic fixture is not a production controlled artefact.
- A self-test is not independent qualification.
- A hash is not proof of truth, authorship or authority.
- A signature is not proof that a claim is true.
- A test count is not coverage.
- A passing test is not proof of untested behaviours.
- A specification requirement is not evidence of implementation.

If the reviewer can execute code, it must identify the exact repository commit, environment, command, input, expected result, actual result and raw output. If it cannot execute code, it must say **NOT EXECUTED** and provide a proposed test plan without implying that the test passed.

Reviewers must not create fake results to fill gaps. Use evidence labels such as PASS, FAIL, NOT_TESTED, NOT_PROVED, UNKNOWN, NOT_AVAILABLE, CONFLICT, BLOCKED and PARTIAL only with their stated meanings.

## 9. Citation and domain-taxonomy deliverables

In addition to ordinary citations, each reviewer must produce:

### 9.1 Standards applicability matrix

| Standard/framework | Edition/status | Scope | Relevant v2 sections | Applicable requirements/practices | Gap | Mandatory or voluntary | Source |
|---|---|---|---|---|---|---|---|

Do not state “compliant” unless a formal conformity assessment was actually performed against the applicable requirements and scope.

### 9.2 Domain reference crosswalk

| External taxonomy | Edition/version | Domain scope | PRIME family/domain mapping | Unmapped categories | Overlap/limitations | Recommended action |
|---|---|---|---|---|---|---|

Use multiple taxonomies because no single classification scheme covers every subject area and practical activity. Explain why each taxonomy is appropriate for its particular slice. Do not blindly import another organisation's hierarchy or IDs.

### 9.3 Threat/control/test matrix

| Threat ID | Asset | Adversary/capability | Attack path | Impact | Existing v2 control | Gap | Mitigation | Test ID | Residual risk |
|---|---|---|---|---|---|---|---|---|---|

### 9.4 Requirement/test traceability

| Requirement ID / exact section | Test ID | Test level | Test oracle | Expected result | Evidence required | Status |
|---|---|---|---|---|---|---|

## 10. What the reviewers may propose

Each reviewer may propose:

- precise replacement wording for a defective clause;
- a new state table, schema, algorithm or controlled artefact;
- additional domain definitions or a taxonomy crosswalk;
- additional security controls and threat tests;
- a revised test/qualification programme;
- a new successor specification (for example, a proposed Version 2.0.1 or 3.0.0) using the existing structure where appropriate.

Any proposed new master must:
1. identify every change from the supplied Version 2;
2. preserve unchanged requirements accurately;
3. identify conflicts and precedence;
4. retain the distinction between draft and ratified authority;
5. not silently alter canonical IDs or architecture;
6. include a change log and migration impact;
7. include citations for externally derived requirements;
8. state all unresolved decisions and unqualified claims.

A rewrite is a proposal only. It must not be represented as approved or implementation-qualified.

## 11. Copy-ready prompt for Reviewer A

Submit the complete source set in §2 and paste the following prompt.

---

**ROLE**

Act as an independent senior systems architect, formal-specification engineer, AI assurance researcher, ontology/classification reviewer and verification/validation lead. You are reviewing a proposed system specification, not validating an already implemented product.

**MISSION**

Conduct an exhaustive, independent and adversarial review of Axi0mPr1me Master System Specification Version 2.0.0. The complete v2 master is the primary target. Read all of it, including inherited predecessor clauses, appendices and the successor amendment. Also read the v1.0.1 predecessor, Documents 2 and 4, and Item 007 (REV-V2).

Item 007 (REV-V2) contains earlier review findings. Treat it only as context. Do not simply repeat it, agree with it, or limit your review to its list. Independently challenge every material statement in it. Find additional defects it missed.

**MANDATORY INDEPENDENCE AND EVIDENCE RULES**

- Do not assume the architecture is correct because it is detailed.
- Do not assume a rule is implementable because it uses MUST.
- Do not assume a requirement is testable because it mentions tests.
- Do not infer runtime implementation or successful tests from the specification.
- Do not claim to have run tests unless you actually ran them and can provide exact commands and raw results.
- Do not invent citations, standards clauses, quotes, dates, test results or repository facts.
- Cite exact sections and authoritative sources for material findings.
- Distinguish confirmed textual defects from gaps, risks, hypotheses and open decisions.
- If you cannot inspect the entire specification, including the full copy in Appendix Z of the report-template package, state exactly what you did not inspect and do not call the review exhaustive.
- Observe the owner's limited-use notice: no training, fine-tuning, unrelated AI evaluation datasets, scraping, crawling, harvesting, indexing, mining, corpus creation or unrelated reuse is authorised. Use the material only to conduct this review and prepare the report. Check and disclose the AI service's relevant terms and settings.
- Do not rewrite the specification before completing the findings report.

**RESEARCH**

Research current authoritative sources relevant to AI governance and risk, system/software engineering, formal specification, testing, secure development, cybersecurity, AI red teaming, cryptography, evidence provenance, ontology engineering, classification systems, measurement, causal inference, data quality and records management.

Start with the sources listed in Item 8 (EIR-V2) §4, but independently identify additional sources. Prefer official standards bodies, government technical authorities, recognised public authorities, W3C/IETF, OWASP, MITRE, domain classification custodians and peer-reviewed research. Verify edition, publication date, status and scope. Cite exact clauses/pages where accessible. Distinguish mandatory law, published standards, voluntary frameworks, draft standards and research guidance.

Pay particular attention to the NIST SI RMF 2.0 initial public draft dated 9 December 2026. It is a draft open for comment until 8 February 2027; do not represent it as a final or binding standard.

**REVIEW THE WHOLE SYSTEM**

Review document control, normative language, inheritance and precedence, requirements quality, all 10 record fields, 39 engine identities, 39 firing positions, 68-to-39 implementation mapping, ARC ORC, all state vocabularies, claim/run aggregation, two modes, seven promotion gates, evidence receipts, source/reviewer independence, cryptographic trust, the 128-domain/15-family ontology, the 3,072-cell activation matrix, criticality, deterministic replay, storage, concurrency, recovery, migration, testing, capability claims, security and operational governance.

Challenge whether the one-primary-domain rule, exact claim model, causal field, record schema, firing order and promotion model are coherent and fit for purpose. Do not change them casually; explain the evidence, trade-offs and migration consequences if you recommend change.

**INDEPENDENT ADVERSARIAL TEST DESIGN**

Create concrete test cases for empty/ambiguous/compound claims; unknown domains; matrix/criticality conflicts; invalid or revoked artefacts; held claims; partial-run promotion; mandatory and optional failures; ARC crash/close corruption; concurrent sequence allocation; idempotency replay; clock rollback; evidence substitution; correlated sources; false causality; unit/time/location ambiguity; prompt injection; poisoned evidence; key compromise; ledger rollback/fork; TEST_ONLY bypass; migration omissions.

For every test, state:
- stable test ID;
- requirement/section;
- setup and inputs;
- action;
- expected result;
- evidence to retain;
- whether you actually executed it.

**REQUIRED OUTPUT**

Return one complete UTF-8 Markdown report named `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_A.md` (Reviewer A) or `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_B.md` (Reviewer B). Use every numbered section in the mandatory report template linked in §7. This common format does not limit investigative methods, creativity, scope or additional analysis. Add sections and appendices as needed, but do not omit required sections; mark non-applicable items with a reason. A chat-only response is not a complete submission.

Use the standalone mandatory report template as the only report outline. Section 7.1 of this brief supplies the required finding-record fields. Provide a top 10 blocker list. For each finding include exact section, severity, status, evidence, reasoning, impact, correction, tests, citations and confidence. Provide a standards applicability matrix, domain-taxonomy crosswalk, threat/control/test matrix and requirement/test traceability matrix.

Give a direct conclusion on:
1. internal consistency;
2. implementability;
3. testability;
4. security and evidence integrity;
5. ontology adequacy;
6. ratification readiness;
7. what must be fixed before any implementation is treated as conformant.

If helpful, provide a separate proposed corrected specification after the findings report. Mark it clearly as an unapproved proposal and include a complete change log.

Do not give generic praise. Be specific, critical and evidence-led.

---

## 12. Copy-ready prompt for Reviewer B

Reviewer B must receive the same source set and the same base prompt above. To reduce shared blind spots, append this additional instruction:

**ADDITIONAL REVIEWER-B EMPHASIS**

Conduct a second, independent full review with particular emphasis on adversarial security, evidence integrity, epistemic failure, trust boundaries, malicious inputs, insider threat, cryptographic design, red-team/blue-team practice, attack simulation, abuse cases, operational resilience and false-success prevention.

Do not restrict your review to security. You must still review the complete specification and return every material systems, ontology, data-model, normative, implementation and testing finding.

Assume an intelligent and well-resourced adversary may control one or more input sources, documents, external tools, model adapters, user accounts, reviewer identities, signing keys, dependencies, storage layers or backup paths. Identify what happens if the adversary compromises each boundary separately and in combination.

Explicitly test the possibility that the system could:
- produce a valid-looking signature for a semantically false claim;
- accept multiple copied sources as independent evidence;
- promote a claim using evidence that matches wording but not scope;
- treat correlation or sequence order as causation;
- hide a held claim inside a successful aggregate;
- close an ARC run using incomplete or attacker-controlled persisted data;
- replay an old approval or restore an older valid ledger;
- accept a malicious ontology, classifier or matrix update;
- confuse test fixtures with production artefacts;
- report a capability beyond its demonstrated test distribution.

For each attack path, state preconditions, attacker capability, steps at a safe conceptual level, impact, existing control, missing control, detection, recovery, test ID and residual risk. Do not provide exploit instructions for attacking third-party systems.

Provide an explicit red-team test plan and a blue-team control/remediation plan. Identify which findings are specification defects and which require live implementation testing.

---

## 13. Second-stage comparison prompt

After both reports are received, keep them separate initially. Then provide both reports and the original source set to a third review pass (which may be performed by the owner or another reviewer) using this prompt:

**CROSS-REVIEW AND ADJUDICATION**

Submit the adjudication as `Axi0mPr1me_V2_DRAFT_CROSS_REVIEW_ADJUDICATION.md`, using the same mandatory template and retaining every required section. Add comparison-specific sections as needed.

Compare Reviewer A and Reviewer B findings against the complete Version 2 master and primary sources. Do not decide by majority vote. For each finding:
1. identify whether both reviewers found it;
2. verify the exact section and source evidence;
3. classify it as confirmed, partially confirmed, disputed, unsupported or not reproducible;
4. identify contradictions between reviewer recommendations;
5. determine whether the difference is a normative defect, implementation choice, risk appetite decision or owner decision;
6. propose the smallest safe correction;
7. identify required tests and affected requirements/artefacts;
8. assign severity and priority;
9. record unresolved decisions for the owner.

Also identify important defects missed by both reviewers. Produce a consolidated adjudication report and a proposed change list. Do not silently edit the master.

## 14. Handling proposed successor documents

If either reviewer supplies a revised master specification:

- preserve the original reviewer output unchanged;
- identify the exact input version and source hashes;
- compare it line by line against the current v2 master;
- identify additions, deletions, changed normative strength and altered architecture;
- verify every external citation;
- reject unsupported or untraceable requirements;
- check whether the proposed document accidentally changes the 10/39/128/15/2/7/41 architecture;
- verify all state models, matrices, schemas and appendices are internally consistent;
- maintain a separate proposal branch or file until owner review;
- do not replace the canonical Version 2 master without explicit approval.

A reviewer-produced document is an input to engineering review, not an authority.

## 15. Submission and confidentiality

The owner may submit the review materials to the selected AI services only after checking the service-specific data-use, model-training, retention, privacy and confidentiality terms. The owner's notice grants permission only for the requested review and report preparation. It does not grant permission for training, fine-tuning, unrelated evaluation or benchmark datasets, scraping, crawling, indexing, harvesting, mining, bulk extraction, dataset/corpus construction, republication, redistribution or unrelated commercial reuse.

Before processing, each reviewer must identify the AI service/provider and, where available, the product/model, account tier, no-training setting, retention setting and applicable contractual or published terms. State what was actually verified; use `UNKNOWN` or `NOT_VERIFIED` where appropriate. If prohibited use cannot be ruled out, do not claim that the provider's processing is compliant; report the limitation and do not submit further material to that service without the owner's express direction.

Do not send credentials, private keys, access tokens, personal information or unrelated repository secrets. Do not republish or share the materials beyond the commissioned review. The five numbered technical documents and the embedded specification are proprietary review materials; verify that the package contains no secrets before submission.

The assistant has prepared the prompts and the repository documents but has not sent them to external AI services.

## 16. Source links for reviewer orientation

The following official sources were verified as useful starting points during preparation. Reviewers must independently re-check current versions and exact applicability.

- [NIST AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10)
- [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [NIST SI RMF 2.0 draft announcement](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks)
- [NIST SI RMF 2.0 initial public draft PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf)
- [ISO/IEC 42001:2023](https://www.iso.org/standard/42001)
- [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html)
- [ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html)
- [ISO/IEC/IEEE 29119-1:2022](https://www.iso.org/standard/81291.html)
- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html)
- [IEEE 7000-2021](https://standards.ieee.org/ieee/7000/6781/)
- [NIST SP 800-218 SSDF](https://csrc.nist.gov/Pubs/sp/800/218/Final)
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20)
- [NIST Adversarial ML Taxonomy 2025](https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [OWASP GenAI Red Teaming Manual v1.0](https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/)
- [OWASP GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)
- [W3C SKOS Reference](https://www.w3.org/TR/skos-reference/)
- [W3C PROV-O](https://www.w3.org/TR/prov-o/)
- [ISO/IEC 11179-1:2023](https://www.iso.org/standard/78914.html)
- [OECD Frascati Manual 2015](https://www.oecd.org/en/publications/frascati-manual-2015_9789264239012-en.html)
- [UN Statistics — FORD classification record](https://unstats.un.org/unsd/classifications/Family/Detail/1039)
- [WHO ICD-11](https://icd.who.int/en/)

## 17. Document sequence

1. Item 003 (MSSV1) — Version 1.0.1 predecessor specification (archived).
2. Item 004 (MSSV1 findings) — Findings prompting Version 2.
3. Item 005 (MSSV2) — Version 2.0.0 master specification (primary review target).
4. Item 006 (MSSV2_DOMAIN_FINDINGS) — Version 2 domain/family findings.
5. Item 007 (REV-V2) — Comprehensive engineering, specification and assurance review findings.
6. **Item 8 (EIR-V2) — this external independent AI review brief and prompts.**

Supporting artefacts (not extra numbered technical documents): specification-history README; archive README records; package-control note; and the mandatory Markdown reviewer-report template. The template controls report structure and embeds the full Version 2 draft as Appendix Z for reviewer convenience; it does not amend the specification or create system requirements.

**Review status:** PREPARED — NOT SENT — NOT COMPLETED.  
**Historical Version 2 status at preparation:** DRAFT — NOT RATIFIED. Current status: Item 005 (MSSV2) is owner-ratified; implementation qualification remains separate.
