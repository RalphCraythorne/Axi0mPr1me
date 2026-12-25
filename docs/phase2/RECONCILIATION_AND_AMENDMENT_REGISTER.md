# Phase 2 Reconciliation and Amendment Register

**Status:** implementation companion; not an amendment to the ratified master specification.  
**Historical baseline:** Axi0mPr1me V1.0.1.  
**Current normative authority:** Item 005, MSSV2 V2.0.0 (OWNER-RATIFIED).  
**Detached cryptographic approval receipt:** NOT_AVAILABLE.

## Authority and fixed architecture

Axi0mPr1me V1.0.1 is retained as historical implementation lineage. Item 005 V2.0.0 is the current operative system authority. The 10-PRIME-39 document is historical/technical source material, not a parallel normative authority.

- Ten committed fields in the prescribed order.
- 6 SPINES + 29 SKILLS + 4 ORCS = 39 canonical firing identities.
- Engine identity and firing position are separate.
- ARC ORC is the controller above the 39, not engine 040.
- 41 expected top-level lifecycle positions: ARC_OPEN + 39 slots + ARC_CLOSE_AND_VERIFY.
- Domain assignment is after PACK (10) and before ORDER (11).
- SOURCE means the proposition subject. Publisher, author, witness and evidence supplier are external provenance metadata.
- MODE 0 and MODE 1 are immutable; promotion creates a new record.
- Run statuses, slot outcomes and claim outcomes must follow the operative Item 005 version and its explicit status.
- The 128 x 24 matrix and 39-position criticality artefact are separate.
- Seven promotion gates do not reorder the 39 firing positions.

## Accepted implementation clarifications

1. A staging draft has no SEQUENCE; the ledger assigns it atomically at commit.
2. Claim-defining metadata (measurement time, unit, method, precision, uncertainty) remains external to the ten fields and is cryptographically bound by a metadata digest.
3. Initial evidence methods are EXACT_SPAN, STRUCTURED_FIELD and HUMAN_REVIEW. Additional methods require versioned registry entries; unsupported methods return INSUFFICIENT or NEEDS_REVIEW.
4. CAUSE=NONE means no asserted causal predecessor; it says nothing about real-world causation.
5. The MODE 1 candidate's parent-claim relationship uses the promotion manifest, not CAUSE unless a causal relationship is actually asserted.
6. A valid REFUTES assessment is not inherently an engine failure.
7. Invalid receipt/signature alone does not mean UNSEALED. UNSEALED applies only when lifecycle/close integrity cannot be independently established.
8. Post-commit revocation must append trust-status/reassessment evidence; history is never rewritten.

## Phase order and schema freeze

| Phase | Deliverable | Frozen contracts | Exit evidence |
|---:|---|---|---|
| 1 | Application skeleton | Python 3.11+, src layout, TEST_ONLY guard, CLI/config/logging | Clean install, deterministic config, profile isolation, ResourceWarning-clean runner |
| 2 | Ten-field record and SQLite ledger | Record-hash framing candidate; B-03 criticality schema and B-04 registry/lexicon envelope | Exact fields/order, duplicate-key rejection, typed values, metadata binding, atomic sequence, append/read-back, concurrency, crash/reopen |
| 3 | Controlled Artefacts and integrity services | Character/event framing, Merkle tree shape, checkpoint/signature envelope, trusted-key registry envelope, anchor interface | Schema conformance, TEST_ONLY signature fixtures, test keys rejected in PRODUCTION |
| 4 | 39-engine contracts/bindings | ID-keyed binding manifest and adapter contracts | Exact 39-ID/39-position bijection and adapter tests |
| 5 | ARC ORC | Uses Phase 3 integrity/trust services and Phase 4 bindings | OPEN + 39 slots + CLOSE, read-back, recovery, persisted outcome derivation |
| 6 | Evidence receipts and seven-gate promotion | Issuance, reviewer identity, independence, replay/expiry/revocation | Claim-bound signed receipts and negative gate tests |
| 7 | ORCS, UI and API | User-facing evidence/status/audit projections | End-to-end persistence and read-back |
| 8 | Security, deployment, backup and migration | Supported-platform/durability profile, migration roots | Threat, restore, inventory and platform evidence |
| 9 | Independent qualification | Exact release candidate and artefact set | Full acceptance suite and independent QA |

**B-03/B-04 phase correction:** Their serialized schemas are frozen and tested during Phase 2. Phase 3 implements consumers/services, validation, fixtures and signature verification. Production population, approval and signing remain separately gated. Phase 3 must supply chain/Merkle/checkpoint/key-verification interfaces before Phase 5.

## Count reconciliation

The earlier phrase “eight implementation dependencies and six open decisions” was inaccurate and is withdrawn.

This package separates:
- 13 unresolved decisions in OPEN_DECISION_REGISTER.csv.
- 9 unavailable/pending production inputs in MISSING_CONTROLLED_INPUTS.csv.
- 6 Phase 3 implementation work packages.

These are three different counts and must not be conflated.

## Explicit non-decisions

Do not guess: the §16.1 error-code-to-claim/slot/run mapping; INSUFFICIENT to HELD versus terminal UNRESOLVED; REJECTED1 record creation; Gate 4 for non-numeric quantity; expired-receipt workflow; §4.2/§6.4 criticality precedence; DRY_RUN ORDER/LOG semantics; post-commit revocation; comparison-method enum names; key-registry field schema; hash framing/prefix freeze; §18 duplicate test numbering.

No production dispatch or MODE 1 VERIFIED1 promotion is enabled by the Phase 2 package. The detached cryptographic approval receipt remains NOT_AVAILABLE.

## Current authority and source-review addendum — 2026-12-25

The original V1.0.1 authority wording above is retained as historical lineage.
Item 005 V2.0.0 is the operative ratified specification. The v0.2.1 source
correction is a TEST_ONLY remediation candidate only; it does not change Item
005, close O-11, freeze a production hash algorithm, or qualify Phase 2.


## Item 043 architecture-requirement boundary — 2026-12-25

The nine Item 043 requirements are successor architecture requirements for MSSV2 V2.1.0 candidate review. They are not silently imported into the Phase 2 v0.2.1 package and are not implemented by this TEST_ONLY ledger. Phase 2 does not establish per-question episodes, per-engine banks, a universal address/provenance registry, per-bank record hash chains, candidate-learning verification, reconstruction against original source or shared-concept reference storage.

Item 005 MSSV2 V2.0.0 remains the current normative authority. Item 005 V2.1.0 amendments remain unratified until the owner separately decides. The Phase 2 record-hash construction remains TEST_ONLY and O-11 remains OPEN.
