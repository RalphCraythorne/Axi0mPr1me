# Axi0mPr1me — 30 ACTION Workstream Integration Register

**Source:** tRaXiOm branch-only PRIME_INTEGRATION_CONTROL_REGISTER.md, blob c44f44e178139df676eeb3f3aa4b1bfa6cd66972, snapshot date 2026-12-18.  
**Status:** Historical starting-state register; not a fresh qualification of all workstreams.  
**Purpose:** classify engineering programme inputs without treating every folder as a runtime engine.

| ID | Workstream | 2026-12-18 starting state | Intended role | Axi0mPr1me disposition |
|---:|---|---|---|---|
| 01 | MODE_CONTROL_AND_AUTHORITY | PARTIAL / NOT_PROVED | Mode, authority and protected-state control | Use as security requirements/source review only; HMAC/caller-mode candidate is insufficient. |
| 02 | AUTHENTICATED_EVIDENCE_AND_RECEIPTS | NOT_PROVED | Claim-bound receipts and review | Use for schema ideas; current helper receipts are hash-only, not signed. |
| 03 | KNOWLEDGE_AND_MEMORY | PARTIAL | Knowledge and memory services | Candidate architecture; require append-only versioning and durable tests. |
| 04 | ENGINE_REGISTRY_AND_PRIME10 | BLOCKED / PARTIAL | Canonical identities and parent/child map | Major architecture conflict; do not import 10+39 map without owner decision. |
| 05 | REPLAY_AND_VERIFICATION | PARTIAL | Replay, verification and checkpoints | Candidate; external anchor, trust and crash/recovery qualification required. |
| 06 | PLANNING_AND_ACTION | PARTIAL | Planning, orchestration and controlled actions | Candidate; no arbitrary caller plans or unauthorised side effects. |
| 07 | SECURITY_AND_SECRET_ROTATION | SECURITY HOLD | Security response and key governance | Hold; credential/key state requires owner-controlled handling and independent evidence. |
| 08 | TESTS_AND_QUALIFICATION | NOT_PROVED | Test governance and qualification | Candidate qualification tooling; exact branch test evidence only. |
| 09 | LOGGING_AND_AUDIT_TRAIL | PARTIAL | Shared audit and event recording | Candidate; multi-store atomicity and signed checkpoint unresolved. |
| 10 | AVERITEC | BLOCKED | Evidence-based verifier evaluation | Benchmark blocked; do not claim accuracy or independent scoring. |
| 11 | EVIDENCE_INTEGRITY_BENCHMARK | NOT_IMPLEMENTED | Adversarial evidence benchmark | Not implemented in snapshot. |
| 12 | EXTERNAL_BENCHMARKS | NOT_IMPLEMENTED | External reasoning/truthfulness benchmark | Not implemented in snapshot. |
| 13 | REASONING_CAPABILITIES | IMPLEMENTED CANDIDATE / NOT QUALIFIED | Bounded reasoning operations | Strong candidate: 57 tests across four Python versions; integration and external qualification remain open. |
| 14 | PROBABILITY_AND_CALIBRATION | PARTIAL | Prediction uncertainty/calibration | Calibration candidates exist; require held-out outcomes and independent evaluation. |
| 15 | SELF_KNOWLEDGE_AND_METACOGNITION | NOT_PROVED | Ability and limitation reporting | Candidate design; require benchmarked calibration and anti-overclaim controls. |
| 16 | MEMORY_TYPES_AND_CONTINUAL_LEARNING | PARTIAL | Memory services | Candidate; preserve provenance, retention and immutable review state. |
| 17 | PERCEPTION_AND_MULTIMODAL_INPUT | PARTIAL / NOT_IMPLEMENTED | Multimodal perception | Not a current Axi0m core dependency; modality and source provenance need separate qualification. |
| 18 | PROVENANCE_AND_LOSSLESS_CONVERSION | IMPLEMENTED CANDIDATE | Source lineage and lossless transformation | Candidate and relevant to Axi0m intake/storage; test with Axi0m formats and transactional store. |
| 19 | CURN_AND_TRUTH_LOGIC | IMPLEMENTED CANDIDATE | Truth logic and evidence reasoning | Current simple implementations are not durable/authenticated production stores; reuse semantics only. |
| 20 | M2M_AND_DRME | PARTIAL | Decomposition and semantic lifecycle | M2M exact-assertion semantics are useful; full source lineage and current runtime qualification unresolved. |
| 21 | KLETOS_AND_COG2 | PARTIAL | Memory, observation and consensus support | Separate product/architecture lineages; no automatic integration. |
| 22 | RECOVERY_AND_INGESTION | IMPLEMENTED CANDIDATE | Recovery, ingestion and migration | Read-only source inventory candidates; destructive recovery not authorised. |
| 23 | EXECUTION_SANDBOX_AND_PCO | RESEARCH ONLY | Execution restriction and isolation | PCO is not a proven OS sandbox; research only. |
| 24 | WORKBENCH_AND_CANDIDATE_PROMOTION | PARTIAL | Candidate staging and promotion | 2026-11-03 pre-audit manifest records zero approved_build items and 110 candidates. |
| 25 | ARCHIVE_AND_SOURCE_DISCOVERY | ARCHIVE | Source discovery and provenance | Historical read-only source evidence. |
| 26 | DEMOS_AND_PUBLIC_SCORECARD | NOT_IMPLEMENTED | Demonstrations and public scorecard | Historical demo/test reports are not independent public qualification. |
| 27 | LICENCE_AND_OWNERSHIP | NOT_DONE | Ownership and third-party rights | Legal/IP evidence not assessed; no ownership assumption. |
| 28 | PATENT_AND_PRIOR_ART | NOT_ASSESSED | Prior-art investigation | No legal opinion or patentability clearance. |
| 29 | ENTERPRISE_PILOT_AND_CUSTOMERS | NOT_IMPLEMENTED | Customer validation | No customer/pilot evidence located in source snapshot. |
| 30 | INVESTOR_DATA_ROOM_AND_COMMERCIALS | NOT_IMPLEMENTED | Commercial evidence | Not an engineering/runtime component. |

## Integration rules

1. A workstream is not an engine, product, runtime API or approved source of truth merely because it has a numbered folder.
2. The statuses above are copied historical starting states. Update them only with exact source commits and new evidence.
3. A green test in one workstream does not qualify Axi0mPr1me or the integration boundary.
4. Keep security holds, source-availability gaps, untested Windows/Termux paths, missing benchmark splits and external authority questions visible.
5. Do not import workstream code until input/output schema, authority boundary, source provenance, dependencies, licence and tests are reviewed.
6. No source cleanup, deletion, rename, merge or branch rewrite is authorised by this register.