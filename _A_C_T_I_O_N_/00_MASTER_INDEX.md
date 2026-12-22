# Master folder index

Priority order. Each numbered folder must contain its own `STATUS_AND_NEXT_ACTION.md`.

| Folder | Subject | Starting status |
|---|---|---|
| 01_MODE_CONTROL_AND_AUTHORITY | MODE 0/1 gate, authority, permission | PARTIAL / NOT_PROVED |
| 02_AUTHENTICATED_EVIDENCE_AND_RECEIPTS | Ed25519, signed receipts, independent review | NOT_PROVED |
| 03_KNOWLEDGE_AND_MEMORY | KNW, KnowledgeStore, memory, versioning | PARTIAL |
| 04_ENGINE_REGISTRY_AND_PRIME10 | 39 identities, 68 implementation folders, authority map | BLOCKED / PARTIAL |
| 05_REPLAY_AND_VERIFICATION | Replay, verification, checkpoints, proof | PARTIAL |
| 06_PLANNING_AND_ACTION | Goal loop, real promotion, tool execution | PARTIAL |
| 07_SECURITY_AND_SECRET_ROTATION | Exposed SSH key, secret handling, isolation | SECURITY HOLD |
| 08_TESTS_AND_QUALIFICATION | Test count, skipped tests, acceptance | NOT_PROVED |
| 09_LOGGING_AND_AUDIT_TRAIL | Every state write, ledger and provenance | PARTIAL |
| 10_AVERITEC | Dataset, runner, verifier, external model policy | BLOCKED |
| 11_EVIDENCE_INTEGRITY_BENCHMARK | Adversarial evidence benchmark | NOT_IMPLEMENTED |
| 12_EXTERNAL_BENCHMARKS | AVERITEC, ProofWriter, TruthfulQA | NOT_IMPLEMENTED |
| 13_REASONING_CAPABILITIES | Deduction, induction, abduction, analogy, causal, temporal, spatial | IMPLEMENTED CANDIDATE / NOT QUALIFIED |
| 14_PROBABILITY_AND_CALIBRATION | Confidence and calibration | PARTIAL |
| 15_SELF_KNOWLEDGE_AND_METACOGNITION | Ability, accuracy, limits and failures | NOT_PROVED |
| 16_MEMORY_TYPES_AND_CONTINUAL_LEARNING | Episodic, semantic, procedural, working, continual | PARTIAL |
| 17_PERCEPTION_AND_MULTIMODAL_INPUT | Documents, handwriting, images, audio, video | PARTIAL / NOT_IMPLEMENTED |
| 18_PROVENANCE_AND_LOSSLESS_CONVERSION | Source lineage, transformation and reconstruction | IMPLEMENTED CANDIDATE |
| 19_CURN_AND_TRUTH_LOGIC | Evidence, proof, UNKNOWN and conflict | IMPLEMENTED CANDIDATE |
| 20_M2M_AND_DRME | Decomposition, relations and semantic lifecycle | PARTIAL |
| 21_KLETOS_AND_COG2 | Memory, observation and consensus | PARTIAL |
| 22_RECOVERY_AND_INGESTION | Recovery, ingestion, migration and rollback | IMPLEMENTED CANDIDATE |
| 23_EXECUTION_SANDBOX_AND_PCO | Execution restrictions and escape testing | RESEARCH ONLY |
| 24_WORKBENCH_AND_CANDIDATE_PROMOTION | Candidate registry, quarantine and promotion | PARTIAL |
| 25_ARCHIVE_AND_SOURCE_DISCOVERY | Historical source corpus and reuse | ARCHIVE |
| 26_DEMOS_AND_PUBLIC_SCORECARD | Three-verdict demo and score table | NOT_IMPLEMENTED |
| 27_LICENCE_AND_OWNERSHIP | Licence, authorship and third-party rights | NOT_DONE |
| 28_PATENT_AND_PRIOR_ART | Narrow invention candidates and patent advice | NOT_ASSESSED |
| 29_ENTERPRISE_PILOT_AND_CUSTOMERS | AI assurance pilot and customer proof | NOT_IMPLEMENTED |
| 30_INVESTOR_DATA_ROOM_AND_COMMERCIALS | Costs, market proof, revenue and investor material | NOT_IMPLEMENTED |

The 39 numbered AB0UT identities are mapped in folder 04. The 68 engine folders in 10-PRIME-39 are not to be treated as 68 canonical identities without reconciliation.

## Actual file collection update — 2026-12-18

The folder is now populated with source code, scripts, test files, benchmark harnesses, manifests and supporting project documents. It is still incomplete and no collection step should be treated as qualification.

| Folder | Current collection state |
|---|---|
| 01–13 | Actual source files collected; still need comparison, dependency mapping and testing |
| 14 | Predictor, probability-record and uncertainty engines improved; held-out calibration evaluator and 34-case test module added. Test execution and PRIME39 integration remain NOT_RUN / NOT_TESTED |
| 15–18 | Actual memory, self-knowledge, perception and provenance source files collected |
| 19 | Selected CURN source files and manifests collected; full CURN repo not mirrored |
| 20 | M2M/DRME reference documents collected; standalone DRME source not located |
| 21–24 | KLETOS/COG2, recovery, PCO and workbench source files collected |
| 25 | Archive/source discovery tools and records collected |
| 26 | Demo/feature test evidence collected; public scorecard not independently qualified |
| 27–28 | Ownership/IP declarations and plans collected; legal status not established |
| 29 | No customer pilot evidence located |
| 30 | Product/value handover collected; investor-ready evidence pack not established |

See `COLLECTION_MANIFEST.md` for source repositories, copied file groups, exclusions and remaining gaps. Folder-level next actions are in each `STATUS_AND_NEXT_ACTION.md`.



## Folder 13 implementation update — 2026-12-18

Folder 13 now contains a standalone candidate module and 39 dedicated acceptance tests on the separate tRaXiOm work branch. Target-branch execution, unseen benchmarks, KLETOS front-end integration and S0036 registry integration remain NOT_TESTED. See 13_REASONING_CAPABILITIES/STATUS_AND_NEXT_ACTION.md.
