# 050_AXIOMPRIME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN

**FILE ID:** 050
**CANONICAL FILENAME:** 050_AXIOMPRIME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN.md
**TITLE:** Axi0mPr1me Cross-Repository Source Integration and Migration Plan
**PURPOSE:** Register the 13-source-repository / 100-branch inventory; classify source lineages; select candidate implementations; map all imports to existing Axi0mPr1me components 044–049; and govern staged, evidence-led migration.
**FILE TYPE / FORMAT:** Markdown document
**VERSION:** 1.0.0
**STATUS:** GOVERNANCE_ONLY; SOURCE INVENTORY RECORDED; SELECTED SOURCE REVIEW PARTIAL; CODE IMPORT NOT_STARTED; TESTS NOT_RUN; PRODUCTION NOT_QUALIFIED
**PROJECT:** Axi0mPr1me / PRIME
**OWNER:** Repository owner
**CREATED DATE:** 2026-12-26
**CREATED TIME:** NOT_RECORDED
**TIME ZONE:** Europe/Amsterdam
**CREATED BY:** GPT-6 under the owner's explicit instruction to allocate and use Item 050
**GENERATOR / TOOL:** ChatGPT; connected GitHub repository read/write connector
**PARENT FILE ID AND VERSION:** Items 001, 002, 005 V2.0.0, 006, 007, 008, 009 and 043; source inventories and per-repository branch/tree snapshots listed below
**SOURCE / ORIGIN:** Owner-directed request to integrate the supplied generic reasoner with the semantic tester, ACTION, 10-PRIME, 10-PRIME-39, CURN, DRME/Precog, GPRE, M2M, COG2, KLETOS, PCO, operator menus and related source work into the Axi0mPr1me architecture.
**INPUT FILES AND VERSIONS:** Axi0mPr1me main at `2642eb61b8599bfcfff69d2db7953f4c8bb52301`; Item 005 V2.0.0; 13 repository default/main tree inventories; selected source branches and files listed in §§5–9 and Appendix A.
**LOCAL ABSOLUTE PATH:** NOT_AVAILABLE — no local worktree was accessed.
**GIT REPOSITORY:** RalphCraythorne/Axi0mPr1me
**GIT REPOSITORY URL:** https://github.com/RalphCraythorne/Axi0mPr1me
**GIT BRANCH:** `work/axiomprime/050-source-integration-20261226`
**GIT RELATIVE PATH:** `050_AXIOMPRIME_SOURCE_INTEGRATION_AND_MIGRATION_PLAN.md`
**GIT COMMIT:** The introducing commit and final branch head are recorded in Item 006 CHG-037 and GitHub PR metadata; this field deliberately avoids a self-referential commit hash.
**GIT PUBLICATION STATUS:** Working-branch proposal; PR review required; main not changed.
**DEPENDENCIES:** Governance document only; no runtime dependency added.
**WHAT THIS FILE DOES:** Defines source inventory, source priority, component mapping, migration sequence, acceptance conditions, unresolved gaps and preservation rules.
**WHAT EACH PART DOES:** §§1–4 define authority and current state; §§5–9 inventory repositories, branches and high-value source families; §§10–13 specify architecture mapping, generic-reasoner disposition, candidate selection and migration controls; §§14–17 define phases, testing and blockers; Appendix A records the observed branch refs and heads.
**FILES CREATED OR MODIFIED:** This document; Items 000, 001 and 006; CHG-037 change manifest. No source runtime files are imported or changed.
**FILES READ:** Current Axi0mPr1me Items 000, 001, 002, 005–010 and 043; Items 031–037 were inspected at tree/metadata level, with detailed source read-back for Items 031, 032, 033, 035 and 036; selected trees/files in tRaXiOm, _tRaXiOm, _A_C_T_I_O_N_, _1_0__P_R_I_M_E_, _1_0__P_R_I_M_E__3_9_, CURN, curn-workbench, curn-discovery-archive, PCO-integrity-suite and _M__2__M_.
**FILES NEVER TOUCHED:** Item 028; production ledger; signing keys; local Z: drives; owner device storage; CURN-SECURE-VAULT encrypted contents; external live systems; production databases; original source repositories/branches.
**SIDE EFFECTS:** One governance-only working branch and one draft pull request; no package installation, source execution, model training, data migration, production mutation or source deletion.
**SECURITY / CREDENTIAL RULES:** Do not read vault plaintext or secret material; do not execute legacy installers or PCO test payloads; do not use model outputs as MODE 1 evidence; authenticate claims and bytes separately; do not treat names/labels/hashes as signer identity or truth.
**VALIDATION / TESTS:** Repository tree inventory and branch census read from GitHub; selected candidate source read-back; document/register consistency; exact PR changed-path and companion-record CI after PR creation. Runtime tests NOT_RUN.
**KNOWN LIMITATIONS:** All 100 branch refs were enumerated, but not every branch tree and every file was semantically audited. One _tRaXiOm security-work branch tree fetch was unavailable. Selected source review is not an independent review, code qualification or production integration.
**RELATED AUTHORITIES:** Items 001, 002 §§5, 8–12, 17–19, 005 V2.0.0 §§0–23 and Appendices A–F, 006, 007, 008, 009 and 043.
**SPECIFICATION AUTHORITY:** Item 005 V2.0.0, owner-ratified and operative.
**MSSV DOCUMENT / PATH:** `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md`
**MSSV VERSION / STATUS:** 2.0.0 / OWNER-RATIFIED; V2.1.0 amendments -01 through -35 remain UNRATIFIED CANDIDATE.
**MSSV SOURCE REF / COMMIT:** `2642eb61b8599bfcfff69d2db7953f4c8bb52301`
**MSSV SOURCE BLOB:** `8a8092832c03beede824cbdabad4cafe354cb560`
**MSSV REQUIREMENT REFERENCES:** §§0–7 (canonical identity, record and fields); §§8–10 (MODE and evidence); §§11–14 (learning, integrity, provenance and security); §§15–17 (ARC, status and binding); §§18–20 (acceptance, migration and change control); §§21–23 (execution separation and delivery phases); Appendices A–F.
**COMPONENT ID / RESPONSIBILITY:** 050 is a governance document and integration register only. Runtime responsibilities remain in components 044–049. 050 is not a canonical engine, ARC slot, ORC or seventh permanent implementation component.
**IMPLEMENTATION SCOPE:** GOVERNANCE_ONLY
**REVISION HISTORY:** 1.0.0 — initial source census, source-role mapping, migration plan and candidate disposition; no implementation imported.

---

## 1. Authority, purpose and decision

This file is the cross-repository source-integration register for Axi0mPr1me. It answers four separate questions:

1. What source repositories, branches, nested folders and candidate implementations exist?
2. Which inspected source version is the most useful starting point for each capability?
3. Which already-allocated Axi0mPr1me component owns the adaptation and acceptance work?
4. What evidence must exist before a candidate may be imported, tested, promoted or released?

**Item 050 is not a new runtime component.** The one global sequence assigns 050 to this document. It does not allocate a 050 component branch, create a 50th engine or move the responsibilities of 044–049.

The current ratified authority is Item 005 V2.0.0 at commit `2642eb61b8599bfcfff69d2db7953f4c8bb52301`, blob `8a8092832c03beede824cbdabad4cafe354cb560`. V2.1.0 remains unratified. No candidate source, historical specification or branch-local architecture may override the ratified contract.

The owner’s instruction “use050” authorises this normal sequential document allocation and the associated governance/source-integration record. It does not authorise rewriting source histories, deleting repositories, replacing Item 005, bulk-merging every branch, running arbitrary code or promoting untested code to production.

## 2. Status at this source-integration baseline

| Area | Status | Evidence-bounded statement |
|---|---|---|
| Axi0mPr1me target | VERIFIED | Current main HEAD is `2642eb61b8599bfcfff69d2db7953f4c8bb52301`; recursive tree has 194 entries, 145 files, and was not truncated. |
| Source repository census | PASS — INVENTORY ONLY | 13 primary source repositories enumerated. |
| Branch census | PASS — REF INVENTORY ONLY | 100 branch refs enumerated across those 13 repositories. |
| Main/default tree census | PASS — INVENTORY ONLY | All 13 selected default/main trees were read; each reported `truncated=false`. |
| Branch-specific source review | PARTIAL | Selected high-value work branches and snapshots were read; not all 100 branch trees were fully reviewed. |
| Nested project collections | PARTIAL | DRME, COG_ITEMS, GPRE, COG_M2M_GPRE, ACTION and menus were identified and selected source files inspected. |
| Candidate architecture mapping | DRAFT | Candidate responsibilities are mapped to 044–049; exact function-level bindings remain NOT_TRACED until implementation review. |
| Code imported to Axi0mPr1me | NOT_DONE | This change imports no production or candidate source code. |
| Runtime tests | NOT_RUN | No source runtime, installer, model, benchmark or PCO payload was executed. |
| Independent review | NOT_SENT | This document is not an independent review. |
| Production qualification | NOT_QUALIFIED | No production capability is upgraded by this inventory. |

The branch count is a count of visible branch refs at the census point, not a count of commits, pull requests, every historical ref, or verified source files. A branch ref being visible does not mean its tree has been read or its code is safe.

## 3. Fixed target architecture — no added canonical identities

The integration target is the existing six-component structure:

| Main ID | Component branch | Integration responsibility | Source families routed here |
|---:|---|---|---|
| 044 | `project/prime-runtime-core` | Ten-field record contract; exact 39 canonical identity/position registry; field bindings; 128 domains/15 families; controlled artefact and schema interfaces. | 10-PRIME-39 registry and engine pool; ACTION Folder 04; CURN registries; original PRIME record contracts. |
| 045 | `project/arc-orchestrator` | Fixed 39-position dispatch; 41-event ARC lifecycle; run/claim aggregation; event and state transitions; close, seal, crash recovery and replay orchestration. | 10-PRIME-39 ARC; ACTION Folders 05, 06 and 09; legacy ARC implementations; DRME orchestration only as a subordinate candidate. |
| 046 | `project/semantic-tester` | STEST; requirement/test oracles; semantic, conformance, regression, negative, adversarial, benchmark and independent qualification harnesses. | Axi0mPr1me Items 031–037; ACTION Folder 08 and Folder 13 tests; semantic-reasoner tests; PCO/M2M/DRME source-specific acceptance suites. |
| 047 | `project/evidence-trust-security` | MODE controls; seven-gate promotion; signed claim-bound receipts; key and reviewer policy; source and evidence integrity; security boundaries and PCO interface controls. | ACTION Folders 01, 02, 07 and 23; Ed25519 receipt work; 10-PRIME-39 EvidenceAttestor/ReviewGate/VerificationAuthority; PCO integrity candidates. |
| 048 | `project/data-memory-provenance` | Append-only banks; ledger; knowledge and memory; event/record provenance; lossless byte preservation; hashes, Merkle/checkpoints; replay, recovery and reconstruction. | ACTION Folders 03, 05, 09, 16, 18 and 22; 10-PRIME-39 memory classes; M2M truth/provenance; CURN memory; DRME ledger and source manifests. |
| 049 | `project/input-reasoning-workbench` | Input/ingestion; parsing and meaning; perception; bounded reasoning; calibration; planning and action requests; candidate workbench; CLI, UI, API and operator menu. | ACTION Folders 06, 13–17, 19–21 and 24; semantic reasoner; bounded reasoning r4; COG2 as MODE 0 only; DRME/Precog; M2M; opinion/reflection workflow; operator menus. |

**Non-negotiable invariants:** exactly 10 record fields; exactly 39 canonical firing identities and positions; 41 ARC lifecycle events; 128 domains; 15 families; MODE 0 and MODE 1. The 39 count is (6 + 29 + 4). The historical 10-parent/39-capability model, 39 current PRIME positions and 68 implementation classes are separate concepts and must be reconciled, not added together.

A support class, implementation folder, memory adapter, helper, menu, policy, test, API, benchmark or controller event does not become an extra canonical firing identity. The production 128×24 activation matrix is not supplied as a signed artefact in this inventory; no implementation may invent production decisions.

## 4. Primary repository census

The connected owner account exposed 25 repositories in total at the census. The 13 substantive source repositories selected for this integration are listed below. Twelve other repositories are mirrors, archive/utility repositories, empty shells or supporting repositories; they are not silently counted as additional primary source projects. Repository names are preserved exactly as GitHub reports them.

| Repository | Default branch | Tree entries | Files | Code files counted | Document files counted | Inventory note |
|---|---|---:|---:|---:|---:|---|
| `RTD-TUT0R1AL` | main | 15 | 13 | 2 | 6 | Tutorial/reference source. |
| `CURN` | main | 2,137 | 2,025 | 384 | 1,388 | Large reasoning, memory, KLETOS and historical source corpus. |
| `0about1` | main | 40 | 38 | 27 | 1 | Small launcher/support lineage; separate PRECGDRME branch. |
| `CURN-SECURE-VAULT` | main | 23 | 21 | 14 | 2 | Encrypted/security material; plaintext/secret content is out of scope. |
| `curn-workbench` | master | 6,044 | 3,562 | 1,891 | 748 | Large CURN workbench; tree includes code, UI assets, archives and duplicates. |
| `curn-discovery-archive` | main | 2,268 | 1,950 | 166 | 1,203 | Historical and discovery corpus. |
| `PCO-integrity-suite` | main | 13 | 13 | 10 | 2 | PCO execution-restriction prototype. |
| `tRaXiOm` | main | 6,554 | 5,926 | 916 | 1,502 | Largest cross-project corpus; nested ACTION, DRME, COG2, GPRE and menu material. |
| `_tRaXiOm` | main | 137 | 108 | 39 | 45 | Additional governance, audit and improvement branch lineage. |
| `_1_0__P_R_I_M_E_` | main | 632 | 446 | 387 | 26 | Original PRIME/AB0UT and opinion/reflection implementation. |
| `_1_0__P_R_I_M_E__3_9_` | main | 259 | 187 | 180 | 3 | PRIME39 implementation with 68 implementation classes. |
| `Axi0mPr1me` | main | 194 | 145 | 27 | 87 | Target repository at the pinned base above. |
| `_A_C_T_I_O_N_` | main | 1,090 | 855 | 538 | 213 | Standalone ACTION collection; distinct from the embedded tRaXiOm copy. |

Tree-entry and file-type totals are inventory measurements, not counts of validated application modules. Generated caches, logs, backups, archives, fixtures and conflict-suffixed files are included in these tree totals. No tree was executed to obtain these counts.

## 5. Critical nested source collections

### 5.1 ACTION — 30 workstreams, not 30 PRIME engines

The separate `_A_C_T_I_O_N_` repository contains 1,090 tree entries and 855 file blobs. The tRaXiOm main repository contains an embedded `_A_C_T_I_O_N_/` collection with 343 file blobs. They are distinct source trees. The embedded set is not a complete byte-for-byte substitute for the standalone ACTION repository.

| ACTION folder | Subject | Primary target(s) | Integration boundary |
|---:|---|---|---|
| 01 | MODE control and authority | 047 | Authority, permission, MODE gate; not a new engine. |
| 02 | Authenticated evidence and receipts | 047, 048 | Claim-bound signed receipts and byte-integrity interfaces. |
| 03 | Knowledge and memory | 048 | Knowledge/memory adapter; preserve provisional vs established state. |
| 04 | Engine registry and PRIME10/PRIME39 | 044, 046 | Registry and implementation-class reconciliation; 68 classes are not 68 canonical engines. |
| 05 | Replay and verification | 045, 048 | Replay and durable verification; re-execution is required for replay PASS. |
| 06 | Planning and action | 045, 049 | Plans are candidates; actions require explicit authorization. |
| 07 | Security and secret rotation | 047 | Secret/key handling and security controls. |
| 08 | Tests and qualification | 046 | Test-only harnesses; no suite pass implies whole-system qualification. |
| 09 | Logging and audit trail | 045, 048 | Event, ledger and audit records. |
| 10 | AVERITEC | 046, 047, 049 | Benchmark and semantic evidence; data/licence/method status must be reconciled first. |
| 11 | Evidence integrity benchmark | 046, 047 | Adversarial evidence integrity testing. |
| 12 | External benchmarks | 046, 049 | External model/dataset adapters; distinguish synthetic and real benchmark runs. |
| 13 | Reasoning capabilities | 049, 046 | Bounded reasoning candidate and independent tests. |
| 14 | Probability and calibration | 049, 048 | Forecast/cohort records and held-out calibration. |
| 15 | Self-knowledge and metacognition | 049, 046 | Measured capability/limits; do not accept self-report as qualification. |
| 16 | Memory types and continual learning | 048, 049 | Candidate learning and memory; candidate learning cannot silently promote facts. |
| 17 | Perception and multimodal input | 049 | Input adapters; modality outputs remain observations/hypotheses until verified. |
| 18 | Provenance and lossless conversion | 048, 044 | Raw-byte preservation, source links and conversion receipts. |
| 19 | CURN and truth logic | 044, 047, 049 | Formal/evidence verdict separation and mode semantics. |
| 20 | M2M and DRME | 048, 049 | Meaning decomposition, relations, lifecycle and workbench candidates. |
| 21 | KLETOS and COG2 | 048, 049, 047 | COG2 hypotheses, KLETOS workflow and evidence boundary. |
| 22 | Recovery and ingestion | 048, 049 | Source recovery and import; preserve originals and verify reconstruction. |
| 23 | Execution sandbox and PCO | 047, 046 | Security boundary and escape tests; not assumed to be a secure sandbox. |
| 24 | Workbench and candidate promotion | 049, 047, 048 | Quarantine, review and promotion controls. |
| 25 | Archive and source discovery | 048, 046 | Read-only inventory and provenance; do not execute archive scripts by default. |
| 26 | Demos and public scorecard | 046, 049 | Synthetic demos are not public qualification. |
| 27 | Licence and ownership | Governance / 047 | Rights review before redistribution or product use. |
| 28 | Patent and prior art | Governance | Legal/patent investigation, not runtime capability. |
| 29 | Enterprise pilot and customers | Governance / 046 | Customer/pilot evidence, not system implementation. |
| 30 | Investor data room and commercials | Governance | Business and diligence artefacts, not runtime capability. |

The standalone and embedded ACTION versions require per-file SHA-256/blob comparison and functional review. Same filename or folder name is not proof of identity. Preserve both copies and their branch history.

### 5.2 DRME / Precog V1.3 reconstruction

tRaXiOm main contains `__P_R_O_J_E_C_T_S__/PRECOG_DRME_V1.3/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/` with 26 blobs, including 13 Python files, tests, README, provenance and packaging metadata. Axi0mPr1me main contains only an 8-file partial extraction under `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/`: `core.py`, `cli.py`, one test, README, provenance, test-results text, pyproject and parent migration status.

The README identifies the source as a **reconstruction**. It provides source inventory/AST analysis, capability contracts, approval-gated test execution, candidate/ledger operations, research prompt generation, matrix/decomposition helpers and diagnostic hypotheses. The promotion operation copies candidate artefacts; copying is not correctness or security qualification. Its runner is not an OS-level sandbox. The source's `PASSED_UNVERIFIED` status must not be rewritten as PASS or production-ready.

Target: 049 for input/workbench/research and 048 for ledger/provenance; 046 owns the imported source tests. Recover missing source files from the exact source repository/commit before calling the Axiom copy complete. Do not treat the Axiom partial folder as the authoritative full workbench.

### 5.3 COG2 and COG_ITEMS

tRaXiOm main `__P_R_O_J_E_C_T_S__/COG_ITEMS/` contains 19 blobs: 17 Python sources and two saved state/archive artefacts. AxiomPrime's `_C_O_G_2_/COG_ITEMS/` currently contains only `cog2.py`, `cog2_1.py`, `cog2_ext.py`, `cog_project.py`, plus migration status at the parent. Other source variants include `cog_ingest.py`, `cognitive_kernel.py`, CURN cognitive controller/engine variants and `teach_cog2_agi.py`.

The inspected `cog2.py` and `cog2_1.py` are materially different versions. Both are small pure-Python hybrid prototypes using a character classifier, character-level trigram generation, exact rule matching and token-hash memory. Their classifier is trained and evaluated on synthetic five-character lowercase/digit/uppercase classification. That result does not establish language understanding, broad reasoning, semantic truth, autonomous learning or AGI. No canonical choice between A and B is approved.

The teacher pipeline analyses Python AST/source structure and creates graph/index/N-gram/rule artefacts; it does not train the COG2 MLP. COG2 output is MODE 0 hypothesis material only. Any future COG2 adapter must label model/version, input/output hashes and task-specific uncertainty, preserve model state separately, and must not issue MODE 1 or a truth verdict.

Target: 049 (candidate reasoner / hypothesis provider), 048 (memory and model-state provenance), 046 (bounded task-specific test). Axiom must not silently import COG2 as a new engine identity.

### 5.4 GPRE and COG_M2M_GPRE

tRaXiOm main `__P_R_O_J_E_C_T_S__/gpre_work/` has 333 blobs (including manifests, logs, source extraction, archives, snapshots, inventories and acceptance fixtures). `__P_R_O_J_E_C_T_S__/COG_M2M_GPRE/` has 27 blobs, including Python, shell and PowerShell training/install scripts. These are source discovery, archive/recovery, training/install and validation toolchains—not a COG2 cognitive model.

Target: 048 for read-only inventory/provenance and 049 for controlled ingestion adapters. Scripts that install, copy, train, overwrite, recover or modify a workspace remain NOT_AUTHORIZED for execution by this source audit. Do not execute legacy GPRE installer scripts as a migration shortcut.

### 5.5 Semantic reasoner candidates

tRaXiOm main `_F_I_L_E_S_/PYTHON_FILES/semantic_reasoner.py` (blob `9c5f033bad2b24aa14ffc0769e0dffac8c19812b`) and `semantic_reasoner-1.py` (blob `eca7bf14ee2c4027b2775b4458d183ea683af35f`) are separate variants. The inspected design includes tokenization, POS tags, shallow dependency parsing, semantic roles/triples, hand-built lexical semantics and Datalog/Horn rule evaluation. It can classify a limited set of supplied propositions as SUPPORTED/REFUTED/UNKNOWN/CONFLICT.

It is a bounded parser/reasoner candidate, not an evidence authority. Facts are not tied to authenticated source receipts; lexicon/grammar coverage is narrow; the rule loop has no enforced inference budget; a tautological self-test assertion (`or True`) and a success flag that is not consistently updated limit its test value. It requires bounded execution, explicit provenance, test repair and adversarial semantic evaluation before reuse.

Target: 049 for parsing/semantic analysis and 046 for tests. The semantic tester must include unknown, conflict, negation, scope, quantifier, time, entity resolution, unsupported overlap and missing-source cases. Semantic output must not promote a claim.

### 5.6 Operator menus and launchers

The authoritative AxiomPrime STEST menu is already in Item 031 (v1.1.0). It includes actual host OS detection, operator confirmation, separate actual-platform vs display-profile information, common menu/CLI handlers and run-manifest platform capture. It is the existing semantic-test menu; do not create a second STEST launcher.

tRaXiOm contains a candidate S0039 operator menu in `__P_R_O_J_E_C_T_S__/tRaXiOm/S0039_R0001_UNIFIED_STANDALONE_MACHINE_CANDIDATE/S0039_OPERATOR_MENU.py` (blob `e934e9662c5a2e67c89c1c5e62ef3a50bbcb4ed2`). It is byte-identical to the S0039 menu in the `S0039_P0002_P0022_OPERATOR_MENU_TERMUX-1/S0039_PATCH_BUILD/` path at that source ref. It dispatches menu options to command handlers using argument arrays; it is a candidate for 049's overall operator interface after dependency and safety review.

The `_F_I_L_E_S_/PYTHON_FILES/menu.py` candidate imports `pydantic` and `auditforge.*` and is not a self-contained standard-library launcher. The DRME `workbench/cli.py`, KLETOS `0kletos1.py`, COG2 dispatcher and ACTION front/menu utilities are separate launchers with varying path/dependency assumptions. Keep one product interface in 049; all menu options must call the same validated command handlers exposed by CLI/API. Item 002 §17.16 OS detection/confirmation and cross-platform evidence apply.

## 6. Candidate source priority and exact inspected anchors

This is a priority order for **further adaptation**, not an approval to copy or import.

| Priority | Candidate | Inspected source anchor | Destination | Why it is useful | Required corrections / limits |
|---:|---|---|---|---|---|
| 1 | PRIME opinion/reflection workflow | `_1_0__P_R_I_M_E_/ab0ut_pro_reflection_build/ab0ut_prod/ab0ut/opinion/workflow.py`; evidence, policy, critic, scoring and calibration siblings | 047, 049, 048 | Best inspected end-to-end opinion workflow reference: structured claim/evidence assessment, policy/rubric versions, blind critic, explicit abstention, answer-policy binding, outcome/reflection audit. | Re-map old engine interfaces; source authenticity and publisher independence still depend on trusted intake/human attestation; not general open-domain entailment; Ollama adapter not live-tested. |
| 2 | ACTION 02 Ed25519 receipt | tRaXiOm `work/traxiom/action-02-authenticated-evidence-20261218`, source SHA `007dee763d105a0d6d144deaabdfc506ab78b493` | 047, 048 | Claim-bound payload, Ed25519 signature, scoped signing-key registry, reviewer/producer separation, expiry, byte-integrity check and nonce replay prevention. | Uses external `cryptography` dependency; key registry/secure storage/revocation/external anchoring and Axiom seven-gate contract require review; verifier says truth NOT_ASSESSED, which must remain distinct. |
| 3 | AxiomPrime STEST suite | Items 031, 032, 033, 035, 036, 037 on main | 046 | Existing architecture assertions and menu; exact 39 positions, 128 domains, 15 families, 41 ARC positions, 10 fields, seven-gate order, receipt structural checks and fixture adapters. | TEST_ONLY harness, not a live runtime or production qualification authority; digest integrity is not signer identity or truth. |
| 4 | ACTION Folder 13 r4 bounded reasoning | tRaXiOm `work/traxiom/13-reasoning-capabilities-20261218-r4`, `13_REASONING_CAPABILITIES.py` SHA `8466f9cf6278343c3021f321138588b5ae40af0f`, `epistemics.py` SHA `004cadfd2e8c8fd45c4fab5399d9b8a0363ab40a`, test SHA `1391df7477a6fe2160e2d80c5f4d5a6d737f239e` | 049, 046 | Bounded deduction, induction, abduction, analogy, causal, temporal and spatial candidate operations; explicit unknown/missing-slot/limit outcomes. | CI/test report is branch-owned historical evidence, not our re-run; domain/model validity not established; adapter contracts and per-position mapping remain NOT_TRACED. |
| 5 | PRIME39 record/ARC/engine pool | `_1_0__P_R_I_M_E__3_9_` main; `ENGINE_REGISTRY.json`; `prime39/core.py`; `prime39/storage.py` | 044, 045, 048 | Rich candidate contracts, 10-field record, ARC and log/memory implementation; broad class pool useful for mapping. | Registry says 68 classes; Axiom canonical count remains 39. Build report is PARTIAL (187/188, one skipped); historical tests not re-run. Review self-hash vs signed receipt, atomicity, concurrency, POSIX locks and mutability before use. |
| 6 | PRIME39 memory composite classes | EpisodicMemory, SemanticMemory, ProceduralMemory, MemoryConsolidator, MemoryRetriever, ForgettingController source files under `prime39/engines/` | 048, 047, 049 | Explicit provisional/established versions, episode receipt gate, supersession rather than deletion, retrieval uncertainty. | Several are explicitly marked `INVENTED=True`; some use direct JSON writes; receipt semantics rely on local receipt helpers; these are support classes/candidates, not canonical identities. |
| 7 | ACTION 14 calibration | `_A_C_T_I_O_N_/14_PROBABILITY_AND_CALIBRATION/calibration.py` | 049, 048, 046 | Homogeneous held-out cohort, observed outcomes, duplicate ID rejection, Brier/log-loss/reliability and Wilson uncertainty. | Caller-supplied split label is not independently proven; bind forecasts/outcomes to provenance, domain, event and signed receipts. |
| 8 | M2M TruthEngine and lifecycle | `_M__2__M_/truth_engine.py`, `lifecycle.py`, `coherence.py` | 048, 049, 046 | Asserted vs verified separation, provenance-aware claims, positive rules from verified premises, explicit undetermined/unknown, multimodal proposition cycle, DPLL coherence. | Its seven phases are not PRIME's 41-event ARC; file persistence, inference budgets and exact ten-field interfaces need qualification. |
| 9 | DRME / Precog reconstruction | tRaXiOm `__P_R_O_J_E_C_T_S__/PRECOG_DRME_V1.3/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/` | 049, 048, 046 | Research, inventory, candidate contract, ledger, diagnostic, matrix and CLI patterns. | Reconstructed source; Axiom copy is partial; runner is not a secure sandbox; promotion-copy is not correctness. |
| 10 | PCO execution integrity prototype | `PCO-integrity-suite/pco_execution_gate.py`, `cog2_runtime.py` | 047, 046 | AST restrictions, module scrub, resource limits, timeout/error outcomes, ledger/Merkle and red-team test ideas. | README explicitly says experimental and not established as a secure sandbox; POSIX-only signal/resource behaviour and fallback limits; do not run untrusted code under this assumption. |
| 11 | Semantic reasoner prototype | tRaXiOm `_F_I_L_E_S_/PYTHON_FILES/semantic_reasoner.py`, SHA `9c5f033bad2b24aa14ffc0769e0dffac8c19812b` | 049, 046 | Natural-language parsing/triples/rule-based inference; useful bounded parser candidate. | Limited lexicon/grammar; no source authentication; inference loop unbounded; tautological assertion and stale success flag undermine current tests. |
| 12 | S0039 operator menu | tRaXiOm `S0039_R0001_UNIFIED_STANDALONE_MACHINE_CANDIDATE/S0039_OPERATOR_MENU.py`, SHA `e934e9662c5a2e67c89c1c5e62ef3a50bbcb4ed2` | 049, 046 | Menu-to-existing command dispatch and reusable operator workflow. | Adapt to Item002 §17.16; one validated handler path; preserve direct CLI; do not copy Termux assumptions blindly. |
| 13 | Generic reasoner supplied in this conversation | User-supplied `generic_reasoner.py` | 047, 048, 049, 046 | Useful candidate algorithms and API shapes: hash log, blob storage, narrow pluggable rule interface, policy, sentinels, critic input, calibration, answer binding. | Not a canonical implementation; see §7 defects. It is not currently a 39-engine dispatcher, signed-receipt authority, seven-gate workflow, 41-event ARC or 10-field record runtime. |

## 7. Specific disposition of the supplied generic_reasoner.py

The supplied program is retained as a **candidate utility/workflow design**, not merged as the system's core. Its parts route as follows:

| Supplied class/function | Candidate Axiom placement | Disposition before reuse |
|---|---|---|
| ChainLog | 048; integrated through 045 | Preserve raw payload, bind full record metadata, concurrency/atomicity and crash tests; map event references to ARC/run/claim. |
| BlobStore | 048 | Add authenticated acquisition/provenance metadata, source reference, retention and receipt linkage; SHA-256 alone proves byte identity only. |
| SemanticVerifier / ExactSpanRule / CopularPolarityRule | 049; acceptance in 046 | Replace substring-as-support shortcut with explicit, source-bound semantic checks; unknown and conflict must remain first-class; no truth promotion. |
| KnowledgeStore | 048 with authority in 047 | Replace supplied verdict names with Item005 vocabulary; persist receipt references, not process-local RAM; verify exact claim and all gates. |
| PolicyEngine | 047 | Validate rule schema, policy versions and jurisdiction/authority inputs; fail closed on unknown rule outcomes; preserve decision provenance. |
| validate_scores | 049 | Retain sentinels; align score rubric/policy; reject bools and unreasoned sentinel use; scores never authenticate evidence. |
| BlindCritic | 049, gate decisions in 047 | Deep-sanitize nested producer fields; record reviewer/producer identities and authenticated review; declared different model name is not proof of independence. |
| CalibrationTracker | 049/048 | Resolve receipts and outcomes, reject bool probability, duplicate/conflicting outcomes and mixed cohorts; maintain held-out split and population/horizon. |
| bind_answer / binding_valid | 047/049 | Bind exact answer, policy and rubric digests, evidence/review receipt IDs and final decision; digest alone does not authenticate signer. |
| Workflow / audit | 045, 047–049 | Rebuild around canonical ARC and 39 positions, seven-gate promotion, append-only storage and Item005 result vocabulary; no arbitrary shortcut to response. |

Identified defects to resolve before any implementation:
1. The log hashes only `core`; `recorded_at` and `note` are outside the hash. There is no cross-process lock, atomic write/fsync, crash consistency or truncation recovery.
2. BlobStore records bytes by SHA-256 but does not authenticate acquisition, source identity, signer, reviewer or claim truth.
3. ExactSpan substring matching may count a phrase fragment or incidental substring as support. The copular rule handles only a narrow explicit proposition grammar. Rule exceptions are swallowed, obscuring implementation errors.
4. Supported MODE 1 backing exists only in an in-memory receipt dictionary; it does not implement Ed25519, durable receipt resolution, key lifecycle or seven-gate promotion.
5. `opt_mode(int(v))` allows bools and string coercion; a strict canonical mode validator must reject bools and non-integers.
6. Policy custom rules are not fully schema-validated; unrecognised conclusions can create ambiguous priority behaviour.
7. Blind-critic sanitisation is top-level only. A producer can potentially nest forbidden fields. Independence is a label, not a verified principal or authenticated reviewer relationship.
8. Calibration accepts bools as numeric probabilities; repeated outcome records overwrite in-memory statistics; evidence refs are never resolved to source bytes/receipts.
9. Workflow maps both contradiction and insufficient evidence to evidence score 0, does not distinguish failure classes sufficiently, and has no canonical position or ARC lifecycle enforcement.
10. The final hash binding binds answer text and basic policy metadata but is not a signed decision receipt bound to the exact evidence/gate/authority set.

None of these issues invalidates the idea of using isolated algorithms. They prevent calling the supplied file an AxiomPrime implementation or merging it wholesale.

## 8. Menu and user-interface decision

There must be one AxiomPrime operator interface in 049, with one set of validated command handlers shared by menu, CLI and eventual API. Item 031 retains its STEST-specific menu because it already implements the OS-aware test-harness launch contract.

tRaXiOm contains a candidate S0039 operator menu in `__P_R_O_J_E_C_T_S__/tRaXiOm/S0039_R0001_UNIFIED_STANDALONE_MACHINE_CANDIDATE/S0039_OPERATOR_MENU.py` (blob `e934e9662c5a2e67c89c1c5e62ef3a50bbcb4ed2`). It is byte-identical to the S0039 menu in the `S0039_P0002_P0022_OPERATOR_MENU_TERMUX-1/S0039_PATCH_BUILD/` path at that source ref. It dispatches menu options to command handlers using argument arrays; it is a candidate for 049's overall operator interface after dependency and safety review.

The `_F_I_L_E_S_/PYTHON_FILES/menu.py` candidate imports `pydantic` and `auditforge.*` and is not a self-contained standard-library launcher. The DRME `workbench/cli.py`, KLETOS `0kletos1.py`, COG2 dispatcher and ACTION front/menu utilities are separate launchers with varying path/dependency assumptions. Keep one product interface in 049; all menu options must call the same validated command handlers exposed by CLI/API. Item 002 §17.16 OS detection/confirmation and cross-platform evidence apply.

## 9. Duplicate, provenance and preservation rules

1. Preserve every source repository and branch in place. Item 050 does not delete, archive, rename, reset or force-push any source ref.
2. Record repository, branch, exact commit SHA, path, Git blob SHA, byte length, version header, status and licence/ownership note for every file proposed for import.
3. Treat raw-byte identical files as exact duplicates only when their SHA-256 byte digests match. Record all source locations; choose a single destination copy only after authority, recency and tests are reviewed.
4. Record normalized-text equivalence (for example CRLF/LF differences) separately from byte identity. Do not call normalized equivalence byte identity.
5. Same filename is not a duplicate. Different contents are competing variants and require explicit disposition.
6. Keep historical, TEST_ONLY, candidate, experimental, source, test, benchmark, demo, installer, runtime and evidence artefacts separately classified.
7. Never import `__pycache__`, compiled bytecode, temporary state, cache files, SQLite WAL/SHM, transient logs or generated outputs as runtime source. Preserve them in source evidence only when needed and permitted.
8. Do not run installers, migration scripts, recovery scripts, training scripts, PCO payloads or source code merely to inspect them. Use read-only tree/content/hash inspection first.
9. Check each repository's licence, owner declarations, external dataset/model terms and third-party dependencies before any product redistribution.
10. The AxiomPrime `archive/source-corpus` branch is a preservation starting point only. Do not state that it contains this full inventory until a verified archive package and manifest are committed there.

## 10. Ordered migration design

The source integration follows Item 005 §23 exactly. These are phase exit conditions; the existence of a source file does not satisfy a phase.

| Phase | Item005 §23 deliverable | Source/migration focus | Destination(s) | Exit evidence required |
|---:|---|---|---|---|
| 1 | Python 3.11+ application skeleton using pyproject.toml and src/axiompr1me/ package layout; configuration, CLI, logging, profile guard and repeatable test runner. | One coherent cross-platform package/CLI baseline and host detection; no duplicate menus. | 049, 044 | Clean install; CLI self-check; deterministic configuration dump; TEST_ONLY isolation and profile-bypass negative tests. |
| 2 | Exact ten-field record types and validators; duplicate-aware JSON decoder; canonical serialization; monotonic atomic sequence allocator; append-only local SQLite store. | Ten-field validation, canonical bytes, sequence allocation, atomic append/readback, source/evidence references. | 048, 044 | Reject missing/extra/duplicate keys; prove UNOBSERVED differs from zero; test monotonic sequence, atomic readback, concurrency, crash/reopen and recovery. |
| 3 | Controlled Artefacts service consuming the Phase 2 frozen schemas: ontology, vocabularies/lexicons, skip reasons, criticality artefact, activation-matrix schema, registry version management and signature verification. | Registry, definitions, domains, families, skip reasons and signed artefact version/digest controls. | 044, 047 | Shared-schema and signature tests; reject incomplete, stale, revoked, mismatched and schema-drift artefacts; production matrix must be supplied, not invented. |
| 4 | 39 canonical engine contracts, ID-keyed binding manifest, adapter registry and fixed 39-position dispatcher. | Map each source implementation/support class to existing canonical contract; choose adapters; classify unresolved/retired copies. | 044, 046 | Exactly 39 unique IDs and positions, exact bijection, per-class contract tests and no extra dispatched support classes. |
| 5 | ARC ORC: 41-position lifecycle, event chain, close read-back, recovery and claim aggregation. | Integrate controller lifecycle, fixed order, slot outcomes, aggregation, close verification and recovery. | 045, 048 | Exact 41 events, 39 positions, failure/abort/skip cases, persisted close read-back, replay and crash tests. |
| 6 | Evidence/provenance store and seven-gate MODE 0 → MODE 1 promotion. | Claim-bound signed receipts, evidence byte integrity, reviewer identity/independence, expiry/revocation/replay and separate MODE 1 records. | 047, 048, 045 | Ed25519 key-policy tests; seven sequential gates; negative/forged/replay tests; no in-place MODE 0 promotion. |
| 7 | ORCS knowledge operations, domain-aware processing, UI/API and operator reports. | Knowledge/memory integrations, bounded reasoning, calibration, plans/actions, unified menu and command handlers. | 048, 049, 045 | Typed adapters, source-specific tests, uncertainty/conflict handling, command/menu equivalence, no unauthorized action. |
| 8 | Security hardening, backup/restore, deployment and migration. | Threat tests, secrets/key management, storage permissions, backups, restoration, migration dry-run and rollback. | 047, 048, 046 | Threat/control evidence, offline restore/reconstruction comparison, platform-specific tests, reviewed licence/dependency inventory. |
| 9 | Independent qualification of one exact release candidate. | One pinned release candidate across supported OS/runtime with complete acceptance, adversarial and independent review. | 046, all components | Full tests on the exact commit, manifests and raw evidence, independent signed report, owner release decision. |

Phase branches remain short-lived and are created only when the relevant phase is active and has a non-empty deliverable. This document does not create Phases 1 or 3–9 branches.

## 11. Minimum source-to-component traceability

Before importing any code, create a row for each candidate source file/function:

`repository + branch + commit + path + blob SHA`
→ `Item005 section / requirement`
→ `component 044–049`
→ `canonical engine ID / step OR support-class classification`
→ `adapter/interface contract`
→ `test ID + expected outcome`
→ `actual result + evidence manifest`
→ `review/approval + migration disposition`.

A missing link is NOT_TRACED. An uninspected source is NOT_REVIEWED. A missing test is NOT_TESTED. A source hash proves byte identity only. A successful AST parse or import is not runtime correctness. A successful test of one source file does not establish integrated component conformance.

## 12. Test and qualification strategy

Item 031 v1.1.0 is the structural STEST baseline. Item 032 is the source-derived catalogue; Item 033 independently validates receipt structure/digests; Item 035 tests the suite; Item 036 provides TEST_ONLY fixtures; Item 037 is an HTTP adapter template. Use these as the test harness and add test cases to the registered 046 workstream after requirement mapping.

Required coverage for every imported component:
- contract-positive, contract-negative, schema-missing/extra/duplicate/wrong-type and boundary cases;
- conflict, unknown, contradictory source, insufficient evidence and semantic scope errors;
- MODE0/1 immutability and all seven-gate failures (missing, mismatched, expired, revoked, replayed, wrong reviewer/key/policy);
- 39-position identity/ordering, all 41 lifecycle events, failure/abort/skip and exact log binding;
- append-only/readback, same-file/tail tamper, concurrent writers, interrupted writes, crash/restart, checkpoint/Merkle and reconstruction;
- inference budget, cycles, unknowns, counterexamples, model/causal limits and deterministic replay;
- calibration held-out/population/horizon/outcome validation and duplicate/outcome conflict;
- CLI/menu/API dispatch equivalence and platform confirmation;
- execution security/escape tests only in an approved isolated environment; PCO is not assumed to be a secure sandbox;
- actual supported OS/Python versions, tested separately.

Record discovery separately from execution. A passing unit or synthetic test does not qualify a live dispatcher, production data, secure sandbox, general language reasoning, verified fact, or production release.

## 13. Source families not to be conflated

- 10-PRIME and 10-PRIME-39 are distinct source lineages. The original opinion/reflection workflow is not the current AxiomPrime architecture.
- 10-PRIME-39's 68 implementation classes are a candidate class pool, not 68 additional canonical engines. The registry/implementation crosswalk must select at most one implementation per canonical identity and classify all other classes as support, adapter, extension, retired or unresolved.
- ACTION's 30 folders are a workstream collection; their folder numbers do not map to canonical engine IDs or AxiomPrime main-level numbers.
- COG2, the COG2 PCO runtime and KLETOS are distinct systems despite similar filenames. COG2 predictions remain MODE0 hypotheses. PCO runtime/inspection tools are execution-integrity prototypes.
- DRME V1.3 is a reconstruction. The partial copy in AxiomPrime is not the full source.
- GPRE is a discovery/build/install/tooling corpus, not an autonomous reasoning engine.
- M2M truth/lifecycle/coherence are candidate logic and lifecycle code, not a second ARC ORC.
- Semantic reasoner outputs are not source-authenticated facts. It must not bypass 047 or KNW promotion rules.
- Menu, CLI, GUI, API, test, registry, orchestrator, receipt, memory and support modules do not add firing positions.
- AVERITEC, ProofWriter, TruthfulQA and external datasets require exact dataset version, licence, split, source and benchmark-method review before use.

## 14. Current unresolved work and stop conditions

| ID | Issue | State | Required action before implementation |
|---|---|---|---|
| SRC-001 | Full tree-by-tree review of all 100 branch refs | PARTIAL | Inspect each branch tree and compare relevant paths; prioritize divergent branches and overlapping candidate files. |
| SRC-002 | _tRaXiOm `work/10prime39/07-security-and-secret-rotation-20261218` tree read | NOT_AVAILABLE on this pass | Retry by exact branch/ref; do not infer its files from branch name. |
| SRC-003 | ACTION standalone vs tRaXiOm embedded copy | CONFLICT / DIFFERENT INVENTORIES | Per-file hash map and path/branch provenance; preserve both versions. |
| SRC-004 | 10-PRIME opinion/reflection integration tests and support-engine dependencies | PARTIAL | Read full test modules and all imported contracts; map the workflow to 044–049 and Item005 before adapting. |
| SRC-005 | ACTION02 crypto dependency and key lifecycle | PARTIAL | Review dependency pin/licence, key registry lifecycle, secure key custody, revocation and trust anchor design. |
| SRC-006 | 10-PRIME-39 68-class crosswalk | NOT_TRACED | Build exact source class → canonical ID/step/support disposition; resolve duplicates and unsupported responsibilities. |
| SRC-007 | DRME full reconstruction vs Axiom partial import | PARTIAL | Compare exact blobs; preserve missing source files and source provenance; run no recovery without approval. |
| SRC-008 | COG2 A/B canonical choice and broader capability | UNRESOLVED | Keep variants; hidden task families, held-out tests and source-bound output contracts; no AGI claims. |
| SRC-009 | Semantic reasoner grammar/logic quality | NOT_QUALIFIED | Fix unbounded inference and tests; add adversarial natural-language cases and provenance; compare both variants. |
| SRC-010 | PCO sandbox/security claim | SECURITY HOLD | Independent escape/threat tests in a real OS sandbox; verify Windows/macOS/Android behaviour; do not call experimental code secure. |
| SRC-011 | GPRE and workbench script side effects | NOT_EXECUTED | Read-only review, path/command inventory, side-effect declarations, rollback and dry-run tests. |
| SRC-012 | Dataset/model ownership, licence and prior art | NOT_CLEARED | Owner/legal review before redistribution, benchmark release or commercial packaging. |
| SRC-013 | Production domain matrix, signing keys and real evidence | NOT_AVAILABLE / BLOCKED | Acquire owner-approved controlled artefacts and external trust anchors under Item005. |
| SRC-014 | Full cross-platform runtime compatibility | NOT_TESTED | Actual Windows, macOS, Linux and Android/Termux test evidence; one platform does not qualify another. |

Stop implementation of the affected area when a required source is missing, contradictory or unratified; a code dependency or owner decision is undefined; source identity/licence is unresolved; tests cannot be specified; or an integration would violate an Item005 invariant. Continue only unrelated safe read-only investigation.

## 15. Immediate next actions

1. Inspect the remaining branch trees and file versions from Appendix A; produce a path/commit/blob inventory with exact duplicates, normalized-text variants and semantic conflicts separated.
2. Finish function-level source review of the highest priority opinion/reflection, ACTION02, ACTION13 r4, PRIME39, DRME, M2M and PCO code.
3. Build the first 044–049 source crosswalk; do not import code until each selected source maps to a requirement, interface, test, evidence and disposition.
4. Start with Phase 1/2 only when their prerequisites and non-empty deliverables are ready. Phase 2 external local evidence remains not accessed by this GitHub review.
5. Submit each implementation batch through its proper component branch and PR, with Item002 headers, exact file list, manifests, tests and read-back.
6. Keep Item 005 V2.0.0 operative. Any architecture change must follow the MSSV successor process; no implementation is permitted to redefine the architecture.

## 16. Explicit non-claims

This item does not claim that AxiomPrime now contains an integrated general reasoner, AGI, complete semantic understanding, secure sandbox, autonomous learning, verified memory, a fully working 39-engine runtime, a completed 41-event ARC, or production-ready evidence verification. It does not claim that any source repository has been migrated, that all branch content has been reviewed, or that a model/benchmark has passed.

The current result is an inventory-backed migration plan and source-selection register. Runtime implementation, component tests, integration tests, independent review and production qualification remain separate future evidence gates.

## Appendix A — branch-ref census (point-in-time snapshot)

The following 100 branch refs and commit heads were returned by GitHub for the 13 primary source repositories at this census. This is a ref inventory only; it is not a full branch-tree audit. All listed repositories had at most 100 branches, so one page (`per_page=100&page=1`) returned each visible branch list. Exact branch names and commit SHAs are retained for reproducibility.

### RTD-TUT0R1AL (1)

- `main` — `abe1a89dc9aea4a8e4b61316aaef289874b2904a`

### CURN (10)

- `PRECOGDRME` — `6b519e930b40f2cdba4baebd66d9a3bd604cb67e`
- `RalphCraythorne-patch-1` — `cefc9bc7f5f8c9322bc81fe1c0c4532015eca647`
- `develop` — `c537e7d570f77362234fb12862df8044cf12b6b5`
- `feature/kletos_case_engine_v1` — `1b193baf47a5c9a626d109a16a47908a518d8b98`
- `feature/kletos_report_generator_v1` — `f2f53b547951502cd3aff1b76016721eb8aed0e0`
- `feature/kletos_validation_suite_v1` — `a697932885f85e83ca753e00469efc79166ef9d1`
- `kern-axiom-prime-amalgamation` — `ca7c3f72a66cd4ba0b30789cd79e17d90a4872e6`
- `main` — `00230b807aa5a0120fa5c522d75b031f7db8ecba`
- `work/axiompr1me-aligned-structure-20261221` — `00230b807aa5a0120fa5c522d75b031f7db8ecba`
- `work/global/security-hardening-20261218` — `dad8ddf5899d41f65e722f890452c5e92305a8e6`

### 0about1 (3)

- `PRECGDRME` — `a2ab5523f686c1274b3ade31d78ed50f75bb7515`
- `main` — `be0d2484e980294c3f3a8af404458136cf2e7ec2`
- `work/global/ssh-key-exposure-removal-20261218` — `46404cb4afcfd7ed0c365d1caf06c9442caa8dfa`

### CURN-SECURE-VAULT (1)

- `main` — `4e27a27cbb2033e1cdb03a8980eda1861b89c58a`

### curn-workbench (2)

- `master` — `ff1ce40754368001c389e973444046e0149ccb6d`
- `work/global/preview-auth-secret-20261218` — `403293fe90733a16fd1be2ab0efa5f3a7629e32a`

### curn-discovery-archive (1)

- `main` — `465ee4c222685635f8deb734e370e47a48ac2bbe`

### PCO-integrity-suite (1)

- `main` — `6b81a94adb5ea80f321421ecde2a0e83d7378b57`

### tRaXiOm (25)

- `archive/cross-project-handovers-20261220` — `f77b74979d7bbc028fb3b6b366680e852c3a7646`
- `archive/traxiom-averitec-handover-20261220` — `9df7c4282f21744b2532ec16778dc2d6594567c1`
- `handover/averitec-forensic-preservation-20261220` — `99ed8f52c98051e4948e75903daf34cc9ab10634`
- `main` — `ea7191ef43e90a944e9637ca9f3ef7614bd654b1`
- `prime39/action-folders-10-11-17-18-19-24-25` — `474910f2f86033a2a7d8ea64361b3545759f2bdf`
- `work/forensic/prime-automation-origin-investigation-20261218` — `dd10d45a0a3ad5f230d9b8c83a8c21e86f02e602`
- `work/prime/master-integration-governance-20261218` — `f815b3af954d10c602d8cdccd432e6508508cc11`
- `work/traxiom/action-01-authority-qualification-20261218` — `1ab2c43b1b3350a22f8990e7043a6394a300a0a9`
- `work/traxiom/action-02-authenticated-evidence-20261218` — `16078b81f68857423aa7d1fc74c6ef44867060e9`
- `work/traxiom/action-29-enterprise-pilot-20261218` — `c2c1c33fb1316979cace49e589daa412e3cd31b8`
- `work/traxiom/05-replay-and-verification-20261218-r1` — `7d3499ac4ab116e5a606b5d731e08b2f524aa3a2`
- `work/traxiom/10-averitec-improvement-20261218` — `1169ee3a0c3673e4a0ccd074392173e42e9b18a7`
- `work/traxiom/13-reasoning-capabilities-20261218-r2` — `79741b142d08bef2ddb6f94cb822fb87fe4749fa`
- `work/traxiom/13-reasoning-capabilities-20261218-r3` — `3380cfaeaa409836f9ecba6c2752207e6a144bd2`
- `work/traxiom/13-reasoning-capabilities-20261218-r4` — `383d782297dbfb91b98a48ab9ab4f0b0e20dc0eb`
- `work/traxiom/13-reasoning-capabilities-20261218` — `735c4e8424c8d902666cb7f8d1d56b13827615aa`
- `work/10prime39/folder-12-21-engineering-repair-20261219` — `6278e31450cb38b1aeb1bf63f208419be46e0c01`
- `work/10prime39/04-engine-registry-audit-20261218` — `5b4007d7dfec94a1323d5a509e65ac10c10fce39`
- `work/10prime39/04-engine-registry-improvement-20261218` — `b93a54156e5c693fd41b87f313af4e654c8c11dc`
- `work/10prime39/08-tests-and-qualification-improvement-20261218` — `b0f3243c9e679dec13e2f2c3c7bacd822319e27e`
- `work/10prime39/12-external-benchmarks-improvement-20261218` — `162017677335628b7aa798f20eb6e7f5e3642121`
- `work/10prime39/13-reasoning-capabilities-layout-20261218` — `ba5cc5e3fae19340ebe63324bff8ffc2a4ccf237`
- `work/10prime39/21-kletos-cog2-integration-20261218` — `517f3e5605ee12816dce1f5a24b0d6811b7ccbf4`
- `work/10prime39/29-enterprise-pilot-customers-improvement-20261218-r1` — `622778df0b0632e62a7c1bbd586fded57490773f`
- `work/10prime39/29-enterprise-pilot-customers-improvement-20261218-r2` — `6a04108357c47f0956970f576b1903ed8cedcb23`

### _tRaXiOm (18)

- `action-folder/bootstrap-20261218` — `969e4af00677bb297538945c5f0449639d749fc9`
- `audit/ab0ut-value-assessment-20261215_222527` — `3db0a5d4c07c8074b8ff4baeb2452d4aee63e020`
- `averitec-native-no-ollama-qwen-20261212_074241` — `8ea057b62f5afc4fa7e1c93a680433f3684ca85a`
- `handover/library-supplement-20261220` — `c0862ca782f410e0a88656f96b0eb403367bfdc2`
- `main` — `c399dd7c090574f9e62acbacc1046ec03412f9f1`
- `research/tpr-001-prime-formalization-20261216` — `fe408f69870a01cde8719771f58820a9ebd35502`
- `work/global/git-wide-audit-20261218` — `bf6e872a8ebb7ad0cfc55660eac8bacddaa1359b`
- `work/global/git-wide-improvement-20261218` — `018a7aa5d7039165af71692830d52b8ae32c4ac0`
- `work/10prime39/05-replay-and-verification-improvement-20261218` — `618c30d6066bd5159fcab977049bf988b05f820b`
- `work/10prime39/07-security-and-secret-rotation-20261218` — `e77536a1c5b04ff2660a3debbec1d655ae75c3fa7`
- `work/10prime39/08-tests-and-qualification-improvement-20261218` — `0aa81db7c4d134f84ae4f04bf8f8d5a48cf14a02`
- `work/10prime39/09-logging-and-audit-trail-improvement-20261218` — `2842cce0801024995ca4b8a966160f618041500f`
- `work/10prime39/10-averitec-improvement-20261218` — `d94d0e094de7f1a4da0f21a3b1411348a561916c`
- `work/10prime39/11-improvement-20261218` — `7708fced7b98e38d6c44ccbf09d4b78eef47f2c7`
- `work/10prime39/12-external-benchmarks-improvement-20261218` — `b30270ae8c199d11cd19312a5e41dcd73b760f98`
- `work/10prime39/13-reasoning-capabilities-improvement-20261218` — `040dee8884a22d1db5e616f86fc3f95fd4ce2e78`
- `work/10prime39/14-probability-and-calibration-improvement-20261218` — `351ad00f1b2d9ba3b328cdf78c183f8b124e2f94`
- `work/10prime39/15-improvement-20261218` — `ffe76d3851545216c3de453bb0f494d246b7ebca`

### _1_0__P_R_I_M_E_ (3)

- `archive/10prime-handover-20261220` — `32d6b275cf5285fbc7c5b3013208389082cdba7e4a2b3d1a387ead4baa80ea39`
- `main` — `b846ec88cf2723a29f0d2675ec7a65a466131c7d7e3046c993a65ef3acd3fd93`
- `work/global/core-log-safety-20261218` — `3adc5266b803a866cba4c2bf4b81a05e5fa2be7551f00aebcc0abdf3776dc23b`

### _1_0__P_R_I_M_E__3_9_ (7)

- `PRIME` — `1c2b1b5f44a81f2f9ee651e29651e76cf8b67c323f837706e15797f07a1520cb`
- `archive/prime-handover-library-20261220` — `a97fd5ea95457f1bb5246f8a5a01fa2bcfe87ac33f9b6c30ce05b5567d436185`
- `archive/prime-library-snapshot-20261220` — `d52aac6409a1f7c4d6b3587a951d1a9ff78dcc0a559ba1e8db27d4aa085f3695`
- `handover/library-artifact-preservation-20261220` — `18666847704705051784e4f01c7ef93500ea6c7132c69126797a8cb7be2eea01`
- `hardening/evidence-execution-authority-20261217` — `2957f1f684dde8f3ef62ec1c662484289a14fac78a071d8bd03650e0dc5ac6dd`
- `main` — `8b194457e9c9490051bfd49d0d757320cb4fafb17c4865d039c5b3825e2076e9`
- `work/global/git-wide-improvement-20261218` — `8cad6134738c6ee0de52b4fa2b4f8364feaf98684a2caccd3e7dd410c9bbba4a`

### Axi0mPr1me (27)

- `archive/source-corpus` — `e8d162b2b29a004c86616d4176e54c9268a7d933`
- `main` — `2642eb61b8599bfcfff69d2db7953f4c8bb52301`
- `phase/02-record-ledger` — `e8d162b2b29a004c86616d4176e54c9268a7d933`
- `project/action` — `f2f29e8d7a481af2563e4ff540d4be98c99eaf96`
- `project/arc-orchestrator` — `7c65c8a37b7805d88f3a84bb7225d269fabeb736`
- `project/cog2` — `1d8abb1b4763f655643b89e9bcf761e99410904c`
- `project/data-memory-provenance` — `7fbdedf6afaf40c2e74b2b68cddab1fd9c7daa7e`
- `project/drme-workbench` — `ee1280117fe3a9bc1acb88324f34694dc4fa753e`
- `project/evidence-trust-security` — `8dea04ba11635ae0bc4dd11ca256ac3bb9460f17`
- `project/input-reasoning-workbench` — `96261364faaffd8606ca4801f7ece0012c299d42`
- `project/m2m` — `aba53e7b1caef79bdd80df6c0c15ececdca266a5`
- `project/pco-integrity-suite` — `c1d70ad9951d08af9d2152ef5f40b4b4d4bba400`
- `project/prime-runtime-core` — `d9c5b4607749761f9a97b6816421f552c2b4288e`
- `project/semantic-tester` — `c144948b94992fe1237c3314ac428d944131b957`
- `project/10-prime` — `b03ec609b4404d3931b407d9e85b11be454460ab`
- `project/10-prime-39` — `801cba44c894e6916b4eec664423b4adbbf1903f`
- `spec/mssv-next` — `e8d162b2b29a004c86616d4176e54c9268a7d933`
- `work/axiomprime/architecture-restructure-20261226` — `64d5ddfb986dbe5869c3d98da0e5d930b638d9e4`
- `work/axiomprime/item-043-merge-record-20261225` — `333cbe449b409265392859ba4a6a6180c63fdfae`
- `work/axiomprime/nine-architecture-requirements-investigation-20261225` — `fd714e00351197486b73926b6ef4952f20c0d4ad`
- `work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2` — `5267694c75195c4d0950580996af941c44b78ace`
- `work/axiomprime/phase2-canonical-serialization-remediation-20261225` — `8b42b16fd8ea340c86367cf5df9d87e7017158c8`
- `work/axiomprime/project-consolidation-item-043-20261225` — `718c66481c4dc3f90fabc5ed890ebc7302ef5d63`
- `work/axiomprime/001-register-reorg-20261226` — `61df77b3cedc8047d70ff8c0d995021e1cd3426f`
- `work/axiomprime/044-project-creation-standard-20261226` — `e9ff03ed1c501252e13073f2e164ace70dd0bd70`
- `work/prime-stest-merge-record-20261225` — `5c80edbda3f2aba17c19a15b666d8fe54ceab33c`
- `work/prime-stest-suite-v1-20261225` — `fd714e00351197486b73926b6ef4952f20c0d4ad`

### _A_C_T_I_O_N_ (1)

- `main` — `1488595a38ccb6b1c5930276d8ad9f111a3a7ce6`

## Appendix B — AxiomPrime source copies and current tree paths

Axi0mPr1me main at `2642eb61b8599bfcfff69d2db7953f4c8bb52301` currently contains the following partial source collections:
- `_A_C_T_I_O_N_/`: six documentation files only (master index, fields, engines, firing order, mapping, migration status); not the 30-folder ACTION implementation corpus.
- `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/`: 8 blobs (2 Python modules, 1 test, README, provenance, test-results, pyproject, migration status); not the full 26-blob reconstruction in tRaXiOm.
- `_C_O_G_2_/COG_ITEMS/`: four Python files (COG2 A/B, extension dispatcher, project reasoner) plus migration status; not the 19-blob COG_ITEMS collection.
- `_M_2_M_/`: six blobs including engine, truth_engine, claims and provenance manifest; not the full 35-entry M2M repository.
- `_P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_/`: six files (four Python, README, migration status); not the 13-file PCO main repository.
- `_10__P_R_I_M_E_/`: five documentation files including opinion/reflection handover; source runtime remains in the separate PRIME repository.
- `_10__P_R_I_M_E__39_/`: engine registry, build report, changelog, status and migration files; runtime implementation remains in the separate PRIME39 repository.

The partial AxiomPrime source folders are preservation/inventory artefacts, not proof of completed migration. Source blobs must be compared before any further import.

**End of Item 050.**
