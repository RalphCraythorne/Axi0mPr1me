
## Batch 4
- Added AppendLedger, RowBuilder, DependencyReorder, TemporalReasoner, ScopeGuard, UncertaintyTracker.
- Fixed a test-syntax bug in the DependencyReorder tests (missing dict brace) before accepting the batch.
- Full suite: 56 tests, all green.

## Batch 5
- Added KnowledgeConsistency, RevisionController, LexiconResolver, PortablePack, AnnotationMarker, EvidenceRouter.
- Fixed registry list not including new classes; fixed LexiconResolver underscore/space matching; updated integration count to 30.
- Full suite: 67 tests, all green.

## Batch 6
- Added CanonicalExport, ExternalHarvest, DeterministicTokenizer, PrimeTemplate, EntityIdentifier, QuantityParser.
- Full suite: 79 tests, all green (36 engines).

## Batch 7
- Added FieldRemapper, LocationResolver, CausalChain, SequenceEnforcer, HashVerifier, ExternalArtifactIndex.
- Full suite: 91 tests, all green (42 engines).

## Batch 8 (final)
- Added DefinitionRegistry, ReviewGate, ReverseLookupIndex, ConflictDetector, DependencyTracker, ProbabilityRecord, ArcOrchestrator engine.
- Registry now 49/49, validate_registry clean. Full suite 104 tests green.

## Lossless integration
- Added prime39/lossless.py (continuous per-character lossless hash chain).
- Wired into EngineLogger: every append records real content through the chain; LOSSLESS_HEAD bound per log; verify() checks lossless chain.
- Added 13 lossless tests (unit + integration). Suite: 117 green.

## Batch 10 (final improvements)
- Added checkpoints.py, reconcile.py, globalledger.py.
- Wired GlobalLedger into EngineLogger.append so every write joins one continuous system-wide chain.
- Fixed reconcile to only orphan-check real ARC ids; fixed checkpoints to remember interval.
- Suite: 125 green.

## Batch 11 (critical repairs - Fix-1..Fix-4)
- Fix-1: authenticated evidence receipts (receipts.py). EvidenceAttestor + ReviewGate issue hash-signed receipts with claim binding; VerificationAuthority accepts ONLY valid receipts (fabricated descriptors now yield UNRESOLVED). New test test_fabricated_evidence_rejected.
- Fix-2: canonical/field-order separated. validate_row checks membership/count, not dict order; round-trip of stored (sorted) rows now validates. test_roundtrip_field_order_fixed.
- Fix-3: ARC aggregate status truthful (COMPLETE/PARTIAL/FAILED) + try/except seals FAILED, never leaves open-as-success. test_arc_aggregate_complete.
- Fix-4: generate_manifest.py writes BUILD_REPORT.json + STATUS.md from live discovery; placeholder test_lexicon_version_rule marked NOT_TESTED (skipped).
- Verified: 128 executed, 127 passed, 1 skipped, 0 fail/error.

## Batch 12 (production hardening)
- Locking + fsync: LosslessChain and GlobalLedger now use fcntl exclusive locks and os.fsync per append; head re-derived under lock. Verified with 4 concurrent processes (chain intact).
- MDD mode dispatcher (mdd.py): refuses MODE 0/1 cross-routing (parity with original).
- Semantic evidence: receipts carry source_authority; VerificationAuthority enforces min_authority and max_age_seconds (recency) deterministically.
- Workbench (workbench.py): neutral compare() runs 10-PRIME-39 backend; original adapter returns NOT_IMPLEMENTED honestly.
- LosslessChain._load hardened (resets state; no duplicate entries on re-append).

## Batch 13 (hybrid batch 1)
- Restored LCV (LosslessConversion), DEC (Decomposition), TRT (TruthTable) engines; aliases kept. Registry now 52.
- TRT: MODE 0 classical {T,F} rejects non-bool; MODE 1 Kleene {T,F,U} via None.
- ModeComparator: runs same question MODE 0 and MODE 1, compares conclusions, blocks promotion on divergence/missing premises.
- Ask39: dispatches sub-questions across engine competences; honest NOT_IMPLEMENTED for absent engines.
- Benchmark harness (benchmarks/harness.py): GSM8K-mini, ProofWriter-mini, TruthfulQA-mini with false-VERIFIED_1 rate (must be 0).
- Verified: 146 tests, 0 fail. Benchmarks: gsm8k 1.0, proofwriter 1.0, false_verified 0.0.

## Batch 14 (full reasoning restoration - no shortcuts)
- Restored: MAT (matrix), GPH (graph reachability/cycle), PRD (deterministic linear predictor), CAU (structural-equation simulation + intervention), CNC (conclusion qualification vs declared basis), KNW (provisional->established, promote needs MODE1+reference), STA (state + transitions), ACT (action applicability/effects), OBS (observation log), ORG (hierarchy + path).
- Registry now 62 engines (all original subordinate capabilities present).
- 30 new reasoning tests. Verified: 172 tests, 0 fail.

## Batch 15 (side-by-side capability table)
- benchmarks/compare_table.py: 10-point table (deduction, missing premise, defeasible, contradiction, causal restraint, causal intervention, evidence integrity vs support, temporal overlap, MODE separation, invalid PRIME). New build: 10/10 PASS. Original: NOT_RUN (separate repo not present, never fabricated). test_compare_table guards all-10-pass.

## Batch 15 (Long-Term Memory)
- 6 engines (INVENTED / composite): EpisodicMemory (OBS+), SemanticMemory (KNW+), ProceduralMemory (ACT+), MemoryConsolidator, MemoryRetriever, ForgettingController.
- Episodic: MODE 1 only with valid receipt else MODE 0 (never auto-promote).
- Semantic: episode->semantic only via promotion (MODE 1 + receipt reference); keeps previous_status.
- Procedural: versioned; revise keeps old versions SUPERSEDED.
- Consolidator: dedup adds supersession records; originals unchanged.
- Retriever: returns rows + uncertainty (U), never a bare answer.
- Forgetting: supersession with mandatory reason + log; never deletes.
- learning.py: OBSERVE->RECORD->SIMULATE->VERIFY->PROMOTE->CONSOLIDATE->RE-CHECK->SUPERSEDE; old version retained.
- Registry 68. Tests 184, 0 fail.
