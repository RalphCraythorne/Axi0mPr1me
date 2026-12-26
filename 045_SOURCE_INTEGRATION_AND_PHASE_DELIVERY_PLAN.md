FILE ID: 045
CANONICAL FILENAME: 045_SOURCE_INTEGRATION_AND_PHASE_DELIVERY_PLAN.md
TITLE: PRIME source integration and phase delivery plan
PURPOSE: Control migration of related source lineages into one integrated PRIME application and define sequential phase-only Git development.
FILE TYPE / FORMAT: Markdown plan and source register
VERSION: 1.0.0
STATUS: ACTIVE — GOVERNANCE PLAN; SOURCE MIGRATION BLOCKED
PROJECT: Axi0mPr1me / PRIME
OWNER: Repository owner
CREATED DATE: 2026-12-26
CREATED TIME: NOT_RECORDED
TIME ZONE: Africa/Johannesburg
CREATED BY: OpenAI ChatGPT GPT-6 under owner-directed repository consolidation
GENERATOR / TOOL: GitHub repository connector; repository tree and PR inspection
PARENT FILE ID AND VERSION: Item 001; Item 002 v1.4.0; Item 005 V2.0.0
SOURCE / ORIGIN: Owner-directed one-system/one-register/phase-only instruction; existing Item 010 research; current Git branches and source inventories
INPUT FILES AND VERSIONS: Current main dcff4cea284f018d1bb856d5b3dffdcb5e14b845; Item 005 V2.0.0; Item 010; SOURCE_INVENTORY.md; CONSOLIDATION_STATUS.md
LOCAL ABSOLUTE PATH: NOT_AVAILABLE — remote Git file
GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
GIT BRANCH: work/axiomprime/044-theory-one-register-phase-only-20261226
GIT RELATIVE PATH: 045_SOURCE_INTEGRATION_AND_PHASE_DELIVERY_PLAN.md
GIT COMMIT: PENDING — exact commit recorded by CHG-038 and Item 006 after publication
GIT PUBLICATION STATUS: PENDING PR review and merge
DEPENDENCIES: Items 001, 002, 005, 006, 009, 010; Gitleaks source security review; source repository access and licence evidence
WHAT THIS FILE DOES: Defines one-system integration, source gates, phase branches, migration order and completion conditions.
WHAT EACH PART DOES: §1 target; §2 current branch truth; §3 source dispositions; §4 security gate; §5 migration process; §6 phase sequence; §7 closeout.
FILES CREATED OR MODIFIED: 045_SOURCE_INTEGRATION_AND_PHASE_DELIVERY_PLAN.md; CHG-038 companion documents
FILES READ: Item 001; Item 002; Item 005; Item 010; SOURCE_INVENTORY.md; CONSOLIDATION_STATUS.md; Axi0mPr1me branches/PRs; CURN Theory CSVs
FILES NEVER TOUCHED: Source repositories; local Z: folders; pushed source archive; production data; credentials and keys
SIDE EFFECTS: Governance documentation only. No code imported, executed, merged or deleted.
SECURITY / CREDENTIAL RULES: 289 Gitleaks findings remain untriaged; no source import or republish until classification, rotation/revocation and full-history scan.
VALIDATION / TESTS: Git ref/tree/PR inspection and source file read-back. No code tests or source migrations performed.
KNOWN LIMITATIONS: Full 113-file document audit is not complete; external source inventories remain partial; local filesystem is inaccessible.
RELATED AUTHORITIES: Items 000, 001, 002, 005, 006, 009, 010, 044; CHG-038.
SPECIFICATION AUTHORITY: Owner-ratified PRIME MSSV V2.0.0.
MSSV DOCUMENT / PATH: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
MSSV VERSION / STATUS: 2.0.0 / OWNER-RATIFIED
MSSV SOURCE REF / COMMIT: origin/main / dcff4cea284f018d1bb856d5b3dffdcb5e14b845
MSSV SOURCE BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
MSSV REQUIREMENT REFERENCES: §§2–23; especially §§12–20 and §23 phase sequence; preserve 39 identities and 41-slot ARC lifecycle.
COMPONENT ID / RESPONSIBILITY: DOCUMENT-045 — source integration, phase sequencing and migration governance; not a runtime component.
IMPLEMENTATION SCOPE: GOVERNANCE PLAN ONLY; SOURCE IMPORT NOT_AUTHORISED BY THIS DOCUMENT
REVISION HISTORY: 1.0.0 — records owner-directed one-application/one-register/phase-only model, 2026-12-26

# 045 — PRIME source integration and phase delivery plan

## 1. Target

Build and maintain **one integrated PRIME application in RalphCraythorne/Axi0mPr1me**. The main branch is the single canonical integration point. Functional capabilities are internal modules/packages connected by explicit contracts and tests. Do not create a separate permanent branch, repository or independent runtime for every capability.

All stable documentation, theory catalogues, specifications, design decisions, source registers, migration plans and evidence records belong on `main` under Item 001's one global sequential document number. Implementation proceeds through the nine phases in Item 005 §23. Only the currently active phase receives a development branch. Completed work is reviewed and merged into main before the next phase proceeds.

This plan governs integration; it does not approve source imports, claim code completeness or override Item 005.

## 2. Current verified Git structure

At preparation, main is `dcff4cea284f018d1bb856d5b3dffdcb5e14b845`. The repository had 31 remote branch refs at the last live listing; all queried branches were unprotected.

The six former `project/*` functional branches (runtime core, ARC, semantic tester, evidence/trust/security, data/memory/provenance, input/reasoning/workbench) each contain only a register, README and status scaffold. Their own registers state SOURCE_RECONCILIATION_NOT_DONE, IMPLEMENTATION_NOT_STARTED and TESTS_NOT_RUN. They are not six running applications. They are superseded and retained as audit refs.

The seven source-snapshot branches (10-PRIME, 10-PRIME-39, ACTION, M2M, PCO, COG2 and DRME) preserve source candidates and their prior Git heads. They are not active runtimes. Their useful functionality is to be assessed and integrated into the one PRIME codebase after source/security gates.

`phase/01-application-skeleton` is currently an empty placeholder at main head. `phase/02-record-ledger` contains the integrated TEST_ONLY package via PR #28 but is currently fast-forwarded to main. The Phase 2 code passed 17/17 hosted tests on Windows Server 2022 and Ubuntu 24.04, but is not production-qualified and lacks the durable ARC event/hash chain required by Item 005 §23.1.

`integration-20261226` and work branches associated with PRs #23, #25, #26 and #27 preserve earlier conflicting branch proposals. They are not the new governance model. Those PRs should be closed as superseded after this plan is accepted, while branch refs and contents remain preserved for audit.

The local `Z:\_GITHUB_BRANCHES\` folders are checkouts/materialisations of Git refs, not independent projects. Directories with `.INCOMPLETE` or run-suffixed names are local incomplete materialisations, not additional remote branches unless Git proves otherwise. No local folder cleanup is included in this plan.

## 3. One application, internal modules

The internal package responsibilities are, at minimum:

- record model, strict ten-field validation and canonical serialization;
- exact 39-engine registry/positions and execution contracts;
- domain/family registry, Theory and formal knowledge;
- input, conversion, splitting and perception;
- reasoning, logic, probability, causality, time and calibration;
- append-only storage, record/event ledger, memory, KnowledgeStore and provenance;
- ARC ORC lifecycle and dispatch;
- evidence receipts, MODE authority, seven-gate promotion and trust/security;
- planning/action control and operator confirmation;
- CLI, API, UI/workbench and reporting;
- tests, benchmarks, replay, adversarial checks and release qualification.

CURN, M2M, AB0UT, 10-PRIME, 10-PRIME-39, ACTION, COG2, DRME, PCO and other lineages are source candidates. They contribute knowledge, algorithms, adapters, tests or application ideas to internal modules only after reconciliation. Their original identity models must not be conflated:
- 10-PRIME's historical 10+39 component model is a separate lineage;
- 10-PRIME-39 defines 39 canonical firing identities and a 68-class implementation pool;
- Item 005 V2.0.0 remains the operative PRIME architecture with exactly 39 canonical firing identities/positions and ARC as an orchestrator, not a fortieth engine;
- ACTION is a 30-workstream input collection, not PRIME's numbering scheme.

## 4. Source security and provenance gate — BLOCKING

The owner supplied PowerShell output showing Gitleaks 8.30.1 scanned approximately 1.15 GB from `Z:\_UNIFIED_OUT\UNIFIED_20261226_140423`, reported **289 findings**, and exited 1. The redacted report was written locally to `Z:\_AUDIT_OUT\gitleaks_full.json`; its contents have not been inspected in this Git review. A full pushed Git-history scan has not yet been evidenced.

Until all 289 findings are classified:
1. Treat the affected source bundle and files derived from it as SECURITY_REVIEW_BLOCKED.
2. Do not import, copy, republish or execute source code/configuration from that bundle.
3. Inspect the redacted report locally; classify each hit as confirmed credential, false positive, test fixture, placeholder or unresolved.
4. Rotate/revoke every confirmed active credential before repository cleanup. Removing bytes from Git does not revoke credentials.
5. Scan the full Git history of every pushed archive/repository ref, not just the current directory snapshot.
6. Re-scan the cleaned candidate source, preserve redacted reports and manifests, and document exact commit/tree/blob hashes.
7. Review licence, authorship/rights, compatibility, dependencies and security impact before any source file is accepted.

The scan result is owner-supplied execution evidence; this register has not independently inspected the local report or classified any finding.

## 5. Source integration workflow

For every source repository/branch/file:

1. Pin repository, branch, commit, recursive tree and exact blob SHA.
2. Preserve original source path and history reference.
3. Identify duplicates by byte hash, not filename alone; retain every occurrence/path.
4. Classify the candidate as ACCEPT, MERGE, REWRITE, ADAPT, TEST_FIXTURE, ARCHIVE, REJECT or UNRESOLVED, with reasons.
5. Read the complete candidate and its relevant tests/docs; do not rely on filenames, README claims or heuristic tags.
6. Review licence/rights and any secrets, credentials, personal data or embedded tokens.
7. Map accepted behaviour to Item 005 requirement IDs and one internal PRIME package.
8. Write/refactor only in the active phase branch using local `PP.n` identities.
9. Add tests (positive, negative, boundary, failure, recovery, security and regression) and record actual results.
10. Update the main document register, source lineage disposition, Item 000 history, Item 006 reason record, Item 009 status and CHG manifest.
11. Open a PR, validate exact changed-path manifest and required CI, receive owner approval and merge.
12. Preserve source branch refs as read-only until a separate retention decision.

No source candidate is canonical merely because it appears in a branch, inventory, README, code score, slice-chain tag or earlier AI review.

## 6. Phase-only implementation route

Follow Item 005 §23 in exact order:

| Phase | Deliverable | Current state | Exit evidence required |
|---|---|---|---|
| 01 | Application skeleton | EMPTY PLACEHOLDER / NOT_QUALIFIED | Current Windows rerun, clean install, CLI/API skeleton, package/entrypoint tests and reproducible evidence |
| 02 | Record/ledger | PARTIAL / TEST_ONLY | Ten-field record, canonical serialization, sequence, append-only semantics, durable read-back, ARC event persistence/hash chain and full §23.1 evidence |
| 03 | Controlled Artefacts and integrity | NOT_STARTED | Exact artefact manifests, byte hashes, atomic operations, permissions, tamper/replay/recovery tests |
| 04 | Engine contracts/bindings | NOT_STARTED | Source-backed mapping for all 39 identities and 39 positions, support classes classified, contract/negative tests |
| 05 | ARC ORC lifecycle | NOT_STARTED | All 41 lifecycle slots, ordered dispatch, state/error handling, durable OPEN/CLOSE and replay/recovery |
| 06 | Evidence/provenance and seven-gate promotion | NOT_STARTED | Claim-bound signed receipts, key lifecycle, verifier/attestor separation, reviewer independence, promotion/replay/revocation tests |
| 07 | Knowledge operations, domain-aware processing, UI/API | NOT_STARTED | ORCS operations, 128-domain/15-family mapping, reasoning/calibration, workbench/interfaces and integration evidence |
| 08 | Security, backup/restore, deployment and migration | NOT_STARTED | Threat-control tests, backup/restore, deployment controls, migration provenance, secret/licence clearance |
| 09 | Independent qualification | NOT_STARTED | Independent tests against one frozen release candidate and signed review/evidence; owner release decision |

Create only the currently active phase branch. Phase-local files use `PP.1`, `PP.2`, etc. Stable documents remain globally numbered on main. Phase exit status is recorded in Item 001, Item 006 and Item 009. A passing synthetic test suite does not qualify production.

## 7. Current stop conditions and next actions

**Blocking now:** triage the 289 Gitleaks findings and complete the pushed-history scan. Do not import the source corpus or Theory CSV contents yet. Continue Phase 2 only within its existing TEST_ONLY scope until production acceptance is designed and approved.

**Next implementation sequence after security clearance:**
1. Close the superseded component-branch proposal PRs without deleting their branch refs.
2. Make Phase 1 evidence/status explicit; do not assume its historical 13-test report is a verified current pass.
3. Continue Phase 2 in one phase branch: settle canonical hash framing, add durable ARC event/hash-chain genesis/prev-hash/verification, integrate owner-supplied local evidence only after exact hash and security review, and satisfy Item 005 §23.1.
4. After Phase 2 exit is proven, begin Phase 3 on a new phase branch from merged main.
5. Bring all accepted legacy capabilities into the same runtime through later phases; do not recreate permanent component branches.

**Completion rule:** The repository is not consolidated merely because files are copied or branches exist. Completion requires a reviewed single main tree, one integrated runtime, exact source provenance, tests/evidence for each accepted capability, completed phase gates and a read-back verified merged commit.
