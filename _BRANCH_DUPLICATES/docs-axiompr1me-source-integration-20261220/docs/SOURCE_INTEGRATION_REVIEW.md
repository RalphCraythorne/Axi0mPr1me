# Axi0mPr1me — Cross-Repository Source Integration Review

**Review date:** 2026-12-20  
**Target:** Axi0mPr1me v1.0.1 active baseline; v1.0.2 documentation review candidate  
**Review type:** Targeted source, lineage, branch and qualification-evidence review  
**Runtime change:** None  
**Integration claim:** None — this report does not say any source code has been integrated into Axi0mPr1me.

## 1. Executive disposition

The review supports retaining Axi0mPr1me's existing ten-field, 39-identity/39-position, 128-domain and two-mode architecture. The reviewed repositories contain useful candidate implementations and stronger test evidence than the earliest Axi0mPr1me source inventory showed, but also contain incompatible architecture generations and unqualified security/semantic claims.

The principal architectural conflict is between distinct lineages:

- 10-PRIME describes ten primary plus 39 subordinate components (49 coordinated engines).
- 10-PRIME-39 defines 39 canonical firing identities and has a 68-class implementation pool.
- A branch-only PRIME integration governance draft describes ten parent authorities plus 39 child capabilities (49 positions), with ARC/MDD as controllers.
- Axi0mPr1me v1.0.1 is ratified as six SPINES + 29 SKILLS + four ORCS = 39 firing identities, with ARC ORC above them.

The 49-component models are preserved as lineage evidence. They are not imported into Axi0mPr1me and do not create ten extra positions.

The strongest candidates for later engineering review are the 10-PRIME-39 process-safe storage branch; its separate qualification branch; the tRaXiOm reasoning-capabilities r4 branch; M2M's conservative asserted-versus-verified semantics; the AB0UT opinion/reflection separation, blind-critic and policy-gate pattern; and the AVeriTeC adapter contracts, which refuse to fabricate results when a backend or benchmark input is absent.

None is currently an Axi0mPr1me-qualified module. The separate semantic interpretation and evidence adjudication services are specified in the companion document.

## 2. Scope and method

This review pinned GitHub default branches and selected working branches, read relevant master specifications, README/status/manifest material, selected implementation modules and test sources, and checked GitHub Actions run records identified below.

The large tRaXiOm, CURN and curn-workbench repositories contain many historical copies, experimental files, private archives and branch-specific candidates. This was a targeted review of their architecture, engine registry, reasoning, semantic interpretation, evidence, authority, storage, AVeriTeC, M2M and sandbox artifacts. It was not an exhaustive read of every file in every repository. Uninspected files remain NOT_REVIEWED.

No source script, patch installer, recovery script, sandbox attack fixture or migration operation was executed during this review. No repository source branch was edited by this review.

## 3. Architecture and data-model conflicts

### 3.1 39 total versus 10 + 39

The active Axi0mPr1me ratified model is 39 total firing identities. This remains the product architecture. The 10-PRIME README lineage states 10 primary + 39 subordinate = 49 coordinated components. The 10-PRIME-39 specification instead defines 39 firing identities and a 68-class registry; the extra 29 classes are support/extension components, not further firing identities. The ACTION master-integration governance branch proposes P01–P10 parent authorities and E01–E39 child capabilities. That governance draft identifies itself as branch-only/proposed, not adopted.

**Decision:** retain Axi0mPr1me 39 total. Do not import P01–P10 as ten additional engines or merge ARC/MDD into the canonical firing list. Any future change requires a new owner-approved architecture decision, registry change, migration analysis and conformance suite.

### 3.2 SOURCE, quantity, observation and sequence

The legacy 10-PRIME/10-PRIME-39 wording sometimes uses SOURCE for the immediate supplier/origin of a statement. Axi0mPr1me uses SOURCE as the proposition subject; supplier, publisher, author, witness and evidence provider remain external provenance. These are not interchangeable. On migration, preserve the old source-origin value as provenance and do not guess the new proposition subject.

The older PRIME V2/10-doc mode materials contain rules that the later 10-PRIME-39 specification corrected: blanket prohibition of negative quantities; using OBSERVATION=0 to mean unmeasured; allowing MODE 0 sequence to move backwards; requiring exact RESULT/OBSERVATION equality without a domain-specific comparison method; and family-level blanket MODE 1 exclusions.

Axi0mPr1me's existing rules are retained: typed/domain-specific quantity constraints; UNOBSERVED distinct from numeric zero; monotonically increasing committed SEQUENCE across both modes; predeclared comparison methods/tolerances; claim-specific promotion rules. The older rules are historical, not fallback behaviour.

### 3.3 Engine identity and firing order

The source field-to-engine map is not an execution order. The 10-PRIME-39 §17 crosswalk is ordered by firing position while carrying canonical engine IDs separately. The binding manifest and validators must use canonical_engine_id as identity and canonical_step_no as the distinct firing position. Reordering rows, files or arrays must not alter either value.

The static 39-to-68 crosswalk is supplied in CANONICAL_ENGINE_CANDIDATE_BINDINGS.csv. It is a source-proposed mapping, not a final Axi0mPr1me binding approval. Each adapter remains NOT_TESTED until imported, instantiated, contract-tested and dispatched by the actual Axi0mPr1me implementation.

## 4. Candidate reuse findings

### 4.1 PRIME39 process-safe storage

Source: RalphCraythorne/_1_0__P_R_I_M_E__3_9_, branch work/global/git-wide-improvement-20261218, commit 8cad6134738c6ee0de52b4fa2b4f8364feaf98684a2caccd3e7dd410c9bbba4a. Workflow run 50265364348.

The branch replaces stale marker-file reclamation with kernel-managed POSIX/Windows locks, protects global identifier reservation, refreshes the event-chain head under lock, and adds ten process-safety tests. GitHub Actions reports nine successful jobs across Ubuntu, Windows and macOS with Python 3.11, 3.12 and 3.13. Logs show the existing suite ran 203 tests with one skipped and the targeted process-safe-storage suite ran ten tests in each environment.

**Disposition:** strong candidate for the Axi0mPr1me storage adapter. This does not prove a single ACID transaction spanning per-engine logs, the lossless character chain and the global ledger. Cross-store crash consistency and a durable commit/recovery protocol remain NOT_PROVED. The branch is not main and is not integrated into Axi0mPr1me.

### 4.2 PRIME39 qualification branch

Source: work/10prime39/08-qualification-ci-20261218, commit 441d7b7fc2ae07dbf937e7b12b423a4687f39d3002064327ef77845acea736a5. Workflow run 50258438208.

Two Linux jobs, Python 3.11 and 3.13, each recorded 220 discovered/executed tests, zero failures, zero errors and zero skips. Per-version qualification artifacts bind the output to the source commit. The resulting qualification state is PASS for that test scope; release readiness is explicitly NOT_RELEASE_READY.

**Disposition:** useful qualification machinery and evidence-manifest pattern. It is not a release qualification for Axi0mPr1me or code on another branch.

### 4.3 Reasoning capabilities

Source: tRaXiOm, branch work/traxiom/13-reasoning-capabilities-20261218-r4; tested code commit d7d53efef6edb9c64fb5a50409ea7885c410af5d. Workflow run 50267052167.

The focused suite contains 57 cases and passed on Python 3.10, 3.11, 3.12 and 3.13 (four separate jobs). The module supplies bounded Horn deduction, finite-sample induction, unranked abduction, proposal-only analogy, structural causal simulation conditional on supplied equations, half-open temporal intervals and 2D spatial relations.

The branch's own reports leave held-out benchmarks, persistence, source authenticity, Axi0m/ARC integration and MODE 1 authority NOT_TESTED or NOT_PROVED. It is not a general natural-language understanding system.

**Disposition:** reuse as a bounded reasoning candidate after interface, premise-provenance, state and engine-position mapping review. Abductive candidates remain unranked and unverified.

### 4.4 Authority and receipts

Source: ACTION authority qualification candidate commit e813b6f96cc8eca71f9e7208f17c197cdc8b1e37, GitHub Actions run 50266621696. Four CI jobs each passed 37 embedded tests.

The source review found caller-supplied mode integers, HMAC/shared-secret approvals rather than asymmetric identity-backed signatures, reviewer-name fields rather than independently authenticated identities, a missing exact candidate key/value binding in the evidence-review receipt, incomplete durable actor/approval provenance, and no OS-level isolation against same-process hostile code. The module itself says it does not establish non-repudiation or OS isolation.

The ACTION Folder 02 receipt helpers collected from PRIME39 compute SHA-256 hashes over canonical fields. Those hashes detect alteration relative to their bytes but do not authenticate a signer. The storage candidate improves process-safe write serialization but has a multi-store atomicity problem.

**Disposition:** keep these as design/test candidates only. Axi0m's Ed25519/trust-registry requirement remains. No HMAC receipt or hash-only receipt is accepted as production authority.

### 4.5 AB0UT Pro opinion/reflection

The 10-PRIME/AB0UT material separates evidence, logic, consistency, alternatives, calibration and values; it includes a blind-critic stage, policy gating, abstention and controlled return. Its staged test report lists 278 tests, including adversarial cases. The report explicitly leaves real Windows/Termux testing, live Ollama critic testing, external source authenticity, source independence and general natural-language entailment untested.

**Disposition:** reuse the separation-of-dimensions, blind-critic, policy-gate and abstention patterns. Do not copy its reported count into Axi0m's test totals or describe it as a qualified subsystem.

### 4.6 Semantic and truth prototypes

The M2M Truth AGI prototype deliberately distinguishes exact corpus assertions from verified truth. Exact proposition matches may be returned as ASSERTED/UNVERIFIED; similarity is retrieval only; negated queries do not inherit an affirmative verdict; missing evidence remains UNKNOWN; conflicting assertions remain DISPUTED. It is a narrow, corpus-grounded prototype. The current main test file contains 27 test methods, but no current main-commit run was established in this review. A separate 2026-10-18 M2M harness log records 73 tests on Python 3.14.3 at historical commit 486c47f; it is not the present main revision.

The older tRaXiOm semantic_reasoner is a shallow parser over a small hand-built vocabulary and closed-world triples; its self-test includes a vacuous 'or True' morphology assertion. The AB0UT DEC decomposition engine splits primarily on punctuation; it is not semantic atomic-claim decomposition. The KNW semantic backend is a narrow exact-span/structured-field adapter with limited tests, not general entailment.

**Disposition:** retain M2M's epistemic separation and fail-closed UNKNOWN behavior as design guidance. Do not use these prototypes as Axi0m's semantic core.

### 4.7 AVeriTeC and PCO

The AVeriTeC improvement branch has a 24-method active S0038 runner and a 500-record development dataset with a pinned digest. Its status says the generated 100-case blind payload, independent scorer and valid benchmark result are not established; Python self-tests and PowerShell portable staging are NOT_TESTED. The current KNW evidence backend explicitly does not claim general factual verification.

PCO states that it is an experimental Python execution-restriction prototype. It does not demonstrate filesystem isolation, network isolation or an independent OS security boundary.

**Disposition:** AVeriTeC remains a benchmark/evaluation adapter candidate, not an independently qualified verifier. PCO remains research-only; it must not be used or described as a secure sandbox for untrusted code.

### 4.8 CURN, CURN Workbench and archives

CURN/KLETOS are separate architecture and product lineages. The reviewed current CURN examples include in-memory evidence storage, simple hash provenance and mutable JSON knowledge writes; they do not establish Axi0m-grade persistent/authenticated evidence or ARC lifecycle.

The CURN Workbench manifest describes a standalone candidate workbench. Its 2026-11-03 pre-audit manifest records zero approved_build entries and 110 candidate workspace items. It is a candidate/research staging system, not an approved Axi0m runtime. The CURN discovery archive is historical source material, not a canonical runtime. The _tRaXiOm handover is a dated provisional architecture/recovery record. The small RTD-TUT0R1AL repo carries the same 10-PRIME-39 specification blob; it adds no distinct architecture.

**Disposition:** preserve lineage and potentially reusable ideas. No silent code import or architecture merge.

## 5. Thirty-workstream register

The 30-workstream statuses are taken from the dated ACTION integration register snapshot (2026-12-18). They are starting states, not fresh qualification results. See WORKSTREAM_INTEGRATION_REGISTER.md.

## 6. Source material not promoted

No code is promoted to canonical Axi0mPr1me implementation by this review. The binding table is a static candidate crosswalk. All source candidate imports, adapters, runtime dispatch, persistence, source authenticity, independence, key custody and Axi0m-specific qualification remain NOT_TESTED or NOT_PROVED unless a scoped result is explicitly stated above.

## 7. Build implications

The first implementation can begin against the ratified Axi0m v1.0.1 contracts, while source-integration work proceeds in parallel on a separate branch:

1. Freeze ten-field record and shared registry schemas.
2. Implement the storage abstraction and run the cross-platform process-safety tests against Axi0m's own contract.
3. Implement Stage A semantic interpretation and Stage B evidence adjudication as separate services.
4. Bind exact engine candidates by canonical ID and separate position.
5. Implement ARC only against persisted slot events and independent close verification.
6. Keep PRODUCTION blocked when any required signed ontology, matrix, criticality, binding, trust or checkpoint artifact is absent.
7. Perform independent qualification on one exact Axi0m commit; do not add historical source test counts to its results.