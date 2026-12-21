# Axi0mPr1me — Version 2.0.0 DRAFT External Independent AI Review Brief and Prompts

**Document number:** 06  
**Document type:** External review protocol, evidence instructions and copy-ready prompts  
**Review target:** Axi0mPr1me Master System Specification v2.0.0 DRAFT  
**Review status:** REVIEW REQUEST PREPARED — NOT YET SENT; NO EXTERNAL REVIEW COMPLETED  
**Prepared:** 2026-12-21  
**Related documents:** Documents 1–5 in this repository sequence

---

## 1. Purpose

This document prepares two independent AI reviewers to conduct a rigorous, evidence-backed review of Axi0mPr1me Version 2.0.0 DRAFT.

The goal is not to obtain agreement, praise or a superficial summary. The goal is to discover defects, contradictions, unsafe assumptions, missing requirements, implementation barriers, security weaknesses, untestable claims and taxonomy problems before Version 2 is considered for ratification or implementation qualification.

Both reviewers must independently examine the full Version 2 specification and conduct their own research. Document 5 is a useful list of earlier observations, not an answer key and not a limit on the review. Reviewers must challenge Document 5 where they disagree and must report important issues that it missed.

**The prompts in this document have not been submitted to any external AI. No external review has been completed.**

## 2. Exact review materials

Provide each reviewer with the same source set:

| Sequence | Document | Purpose |
|---|---|---|
| 1 | [Document 1 — Version 1.0.1 predecessor](../archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md) | Last ratified predecessor baseline and inherited requirements |
| 2 | [Document 2 — Findings prompting Version 2](02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md) | Original reasons for the successor |
| 3 | [Document 3 — Version 2.0.0 DRAFT master specification](../Axi0mPr1me_MASTER_SPECIFICATION.md) | Primary review target; complete draft specification |
| 4 | [Document 4 — Version 2 domain/family findings](04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md) | Earlier ontology and coverage findings |
| 5 | [Document 5 — Comprehensive review findings](05_Axi0mPr1me_MASTER_SPECIFICATION_v2_COMPREHENSIVE_REVIEW_FINDINGS.md) | Recoverable earlier commentary and expanded internal review |

**Primary target:** Document 3.  
**Context only:** Documents 1, 2, 4 and 5.  
**Rule:** Do not assume that an issue is real merely because Document 5 says so. Verify it in the master and sources. Do not assume that an issue is absent merely because Document 5 does not mention it.

The canonical Version 2 file is the complete repository file, not an excerpt. Reviewers should inspect all sections, appendices, inherited text and the v2 successor amendments. If the AI platform cannot reliably process the entire file, the reviewer must say so, identify what was not read, and request or process the missing portions. It must not claim an exhaustive review of material it did not inspect.

## 3. Independence rules

Each reviewer must:

1. Receive the same source files and the same base prompt.
2. Work independently and not see the other reviewer's report before submitting its own.
3. Conduct its own line-by-line analysis of Version 2.
4. Conduct its own research using primary and authoritative sources.
5. Verify every issue against the exact text and section reference.
6. Challenge the earlier findings rather than simply repeat them.
7. Identify additional findings that are absent from Document 5.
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

Each reviewer MUST submit one complete, standalone UTF-8 Markdown file (`.md`) as the primary deliverable. A chat response alone is not an acceptable final submission. Other formats may be supplementary but do not replace the Markdown report.

**Required filenames**
- Reviewer A: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_A.md`
- Reviewer B: `Axi0mPr1me_V2_DRAFT_INDEPENDENT_REVIEW_B.md`
- Cross-review adjudication: `Axi0mPr1me_V2_DRAFT_CROSS_REVIEW_ADJUDICATION.md`

**Required structure:** use every numbered section in [the mandatory report template](../Axi0mPr1me_V2_DRAFT_REVIEW_REPORT_TEMPLATE.md), in order. Preserve all 15 numbered sections and the appendices heading. Retain a non-applicable section and explain why; do not delete it.

**Freedom to investigate:** this is a common reporting contract, not a restriction on methods, depth, creativity, length or discovery. Add any extra sections, subsections, diagrams, formal models, test catalogues, threat models, taxonomies, code, comparisons and appendices needed. Do not omit mandatory sections or finding fields.

**Evidence discipline:** identify the exact reviewed commit/blob SHA; cite exact specification locations and external sources; separate fact from inference; distinguish static analysis from executed tests; never invent a test result, citation or source. Preserve original reviewer reports unchanged. A proposed revised specification must be a separate, clearly labelled unapproved proposal.

## 7. Required report format

Each reviewer must return a report with these sections:

1. **Executive decision:** coherent / partially coherent / not coherent; implementable / partially implementable / not implementable; ratification readiness; confidence and review limitations.
2. **Scope actually inspected:** exact files, versions, sections, attachments and sources read; any material not inspected.
3. **Top 10 blockers:** ordered by severity and rationale.
4. **Confirmed defects:** exact section, quoted short text, defect explanation, consequence and proposed correction.
5. **Specification gaps:** missing schema, algorithm, state, policy, threshold, trust rule, test oracle or operational definition.
6. **Security and red-team findings:** threat, attack path, impact, existing control, missing control, test and residual risk.
7. **Ontology/domain findings:** taxonomy references, crosswalk, boundary analysis, ambiguity, overlap, missing coverage and recommended disposition.
8. **Architecture and data-model findings:** 10-field semantics, 39-engine contracts, 68-to-39 mapping, ARC lifecycle and data integrity.
9. **Evidence and epistemic findings:** exact-claim matching, evidence admissibility, source/reviewer independence, causality and promotion.
10. **Verification/validation plan:** concrete tests, expected results, test data, coverage and acceptance thresholds.
11. **Standards and authoritative-source register:** exact citations, edition/status, clauses/pages and relevance.
12. **Recommended corrections:** minimal amendments first; larger architectural changes separately justified.
13. **Proposed revised specification:** optional, separate file or clearly separated appendix; never silently overwrite the supplied Version 2.
14. **Unresolved questions:** decisions that require the owner, domain experts, legal counsel, security authority or implementation evidence.
15. **Limitations and confidence:** what could not be tested, verified or sourced.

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

Conduct an exhaustive, independent and adversarial review of Axi0mPr1me Master System Specification Version 2.0.0 DRAFT. The complete v2 master is the primary target. Read all of it, including inherited predecessor clauses, appendices and the successor amendment. Also read the v1.0.1 predecessor, Documents 2 and 4, and Document 5.

Document 5 contains earlier review findings. Treat it only as context. Do not simply repeat it, agree with it, or limit your review to its list. Independently challenge every material statement in it. Find additional defects it missed.

**MANDATORY INDEPENDENCE AND EVIDENCE RULES**

- Do not assume the architecture is correct because it is detailed.
- Do not assume a rule is implementable because it uses MUST.
- Do not assume a requirement is testable because it mentions tests.
- Do not infer runtime implementation or successful tests from the specification.
- Do not claim to have run tests unless you actually ran them and can provide exact commands and raw results.
- Do not invent citations, standards clauses, quotes, dates, test results or repository facts.
- Cite exact sections and authoritative sources for material findings.
- Distinguish confirmed textual defects from gaps, risks, hypotheses and open decisions.
- If you cannot inspect the entire specification, state exactly what you did not inspect and do not call the review exhaustive.
- Do not rewrite the specification before completing the findings report.

**RESEARCH**

Research current authoritative sources relevant to AI governance and risk, system/software engineering, formal specification, testing, secure development, cybersecurity, AI red teaming, cryptography, evidence provenance, ontology engineering, classification systems, measurement, causal inference, data quality and records management.

Start with the sources listed in Document 6 §4, but independently identify additional sources. Prefer official standards bodies, government technical authorities, recognised public authorities, W3C/IETF, OWASP, MITRE, domain classification custodians and peer-reviewed research. Verify edition, publication date, status and scope. Cite exact clauses/pages where accessible. Distinguish mandatory law, published standards, voluntary frameworks, draft standards and research guidance.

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

Return the report format in Document 6 §7. Provide a top 10 blocker list. For each finding include exact section, severity, status, evidence, reasoning, impact, correction, tests, citations and confidence. Provide a standards applicability matrix, domain-taxonomy crosswalk, threat/control/test matrix and requirement/test traceability matrix.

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

The owner may download the files from the repository and submit them to the two selected AI services. Reviewers should receive only material the owner is comfortable disclosing to those services. Check each service's data-use, retention, privacy and confidentiality terms before uploading proprietary source material.

Do not send credentials, private keys, access tokens, personal information or unrelated repository secrets. The five review documents are specifications and findings; verify that the downloaded package contains no secrets before submission.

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

1. Document 1 — Version 1.0.1 predecessor specification (archived).
2. Document 2 — Findings prompting Version 2.
3. Document 3 — Version 2.0.0 DRAFT master specification (primary review target).
4. Document 4 — Version 2 domain/family findings.
5. Document 5 — Comprehensive engineering, specification and assurance review findings.
6. **Document 6 — this external independent AI review brief and prompts.**

Supporting artefacts (not extra numbered technical documents): specification-history README; archive README records; package-control note; and the mandatory Markdown reviewer-report template. The template controls submission format only and does not amend the specification.

**Review status:** PREPARED — NOT SENT — NOT COMPLETED.  
**Version 2 status:** DRAFT — NOT RATIFIED — NOT IMPLEMENTATION-QUALIFIED.
