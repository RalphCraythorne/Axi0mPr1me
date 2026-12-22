# MASTER SPECIFICATION FINDINGS PROMPTING MSSV2

**Repository item:** 004  
**Short reference:** `MSSV1_FINDINGS_PROMPTING_MSSV2`  
**Status:** Historical findings; not a specification


**Document number:** 02  
**Document name:** Axi0mPr1me Master Specification — Findings Prompting Version 2  
**Related master document:** 003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md  
**Source specification:** MSSV1  
**Target specification:** MSSV2  
**Status:** HISTORICAL ENGINEERING FINDINGS — MSSV1 TO MSSV2 PROMOTION BASIS  
**Evidence cut-off:** 2026-12-21

---

## 1. Purpose

The filename is intentional: 004_FINDINGS_PROMPTING_MSSV2.md means “findings that prompted MSSV2”. MSSV2 identifies the successor these findings prompted; this file is not the V2 specification and is not a findings report produced after V2. This document records why the existing Axi0mPr1me Master Specification V1 requires a successor version. It is a findings and change-rationale document, not a replacement specification. It preserves the distinction between:

- requirements explicitly stated in v1.0.1;
- gaps or ambiguities found during review;
- engineering resolutions proposed for V2 DRAFT;
- items that remain unqualified and require implementation or independent testing.

The source master is retained unchanged as Item 003 (MSSV1). The successor master is Item 005 (MSSV2). This findings document sits between V1 and V2 so the promotion rationale is auditable. It is explanatory, not normative.

## 2. Principal finding

Version 1 is a substantial build baseline, but it leaves several system behaviours dependent on interpretation or on controlled artefacts that are not yet populated and approved. A successor is needed to make the operational contract more deterministic and to prevent an implementation from silently filling gaps with assumptions.

The promotion is not evidence that the software is implemented, qualified, production-authorised, or generally intelligent.

## 3. Findings prompting the successor

### F1 — Run-level and claim-level outcomes need separate definitions

A run processes one or more atomic claims. A single run-level slot outcome cannot safely stand in for every claim's result when claims differ in domain, evidence, eligibility, or hold status.

**Version 2 resolution:** Define run-level slot outcomes separately from per-claim sub-results. Preserve each claim's individual FIRE, SKIP, HELD, PASS, FAIL, or other permitted outcome and define deterministic aggregation. Do not let aggregation erase a held or failed claim.

### F2 — Empty claim-set behaviour needs an explicit rule

A run with no atomic claims must not proceed through a normal claim-processing lifecycle and later appear successful.

**Version 2 resolution:** Reject an empty claim set before ARC_OPEN with a stable error such as `CLAIM_SET_EMPTY`; create no normal ARC run and no successful close record. Any future non-claim operational run type must be separately specified.

### F3 — Partial runs and held claims need precise promotion boundaries

A held claim may coexist with independently processable claims. A run-level PARTIAL result must not be interpreted as proof that all claims passed.

**Version 2 resolution:** Permit independent claim work to continue where safe, but prohibit promotion of a held or otherwise unqualified claim. A claim promoted from a partial run must have its own complete qualifying evidence path and independently verified ARC result. The promotion rule must not allow a partial aggregate to bypass any of the seven gates.

### F4 — ARC close needs a verifiable persistence sequence

A computed close status is not proof that the close event was durably stored or that the stored record is intact.

**Version 2 resolution:** Compute a proposed close status; persist the close event; read it back; independently verify the stored event, lifecycle sequence and integrity links; only then mark the run sealed. If the verification step fails or its result is unknown, use an explicit unsealed/uncertain outcome and prohibit successful completion claims.

### F5 — Skip decisions need to respect criticality

A domain matrix cannot override mandatory or triggered conditional firing requirements.

**Version 2 resolution:** Only an OPTIONAL position, or a CONDITIONAL position whose trigger is demonstrably false, may be skipped. A missing or unknown trigger is not equivalent to false. The 39-position criticality table remains separate from the 128 × 24 domain activation matrix.

### F6 — Domain classification timing and unresolved handling require a single executable rule

The source material contains historical alternative proposals for classification timing. The maintained master fixes classification after PACK and before step 11, but this requires explicit controller-event semantics and held-claim behaviour.

**Version 2 resolution:** Treat domain assignment as an ARC ORC controller checkpoint after PACK and before ORDER. It is not a 40th engine or a new firing slot. An unresolved claim receives no fabricated domain or activation row and is held from domain-dependent per-claim processing. Run-level structural controls may still execute without implying domain validation.

### F7 — Domain catalogue completeness is not established by arithmetic

The 15 family counts reconcile to 128, and the master lists 128 names and stable IDs. This proves the internal count and mapping baseline, not that the taxonomy covers all relevant knowledge areas or that every domain has a sufficiently precise boundary.

**Version 2 resolution:** Preserve the 15-family/128-domain catalogue and stable IDs as the ratified baseline pending a formal ontology audit. Add definitions, inclusions, exclusions, aliases, parent/child relations, overlap rules, classifier precedence, positive/negative/boundary examples and a controlled change process. Do not add domains merely to increase the count. Add or restructure only where a documented coverage gap or ambiguity justifies it.

### F8 — The production activation matrix is specified structurally but not populated

A 128-row × 24-position matrix contains 3,072 domain/position decisions. The master defines the required shape and governance fields, but the production decisions are not populated and signed.

**Version 2 resolution:** Treat the matrix as a separate controlled artefact. Require one validated decision for every domain and every middle position 11–34, including conditions, field scope, preconditions, skip reasons, policy references, versions, digest, approver, signature and revocation status. Synthetic test matrices must be unmistakably marked TEST_ONLY and must never qualify production execution.

### F9 — Catalogue, ontology registry and activation matrix are distinct artefacts

A prose list of domains cannot substitute for machine-readable definitions or for engine activation decisions.

**Version 2 resolution:** Define three separately versioned artefacts: (1) canonical domain/family catalogue; (2) domain ontology registry and classifier rules; (3) domain-to-engine activation matrix. Each has its own schema, digest, approval, version and validation suite. Cross-bind them by immutable IDs and version references.

### F10 — Test identifiers and test coverage need to be unambiguous

Duplicated display numbering or tests that cover only family summaries can hide missing cases.

**Version 2 resolution:** Assign unique stable test IDs. Maintain traceability from requirement → ontology entry → matrix cell → engine contract → test vector → result evidence. Every domain and all 3,072 matrix decisions must be covered by validation, with positive, negative, ambiguous, boundary, missing-data, stale-version and invalid-signature cases.

### F11 — Determinism requires pinned operational inputs

A statement that classification is deterministic is incomplete if ontology, classifier, rules, model, runtime or external inputs can silently change.

**Version 2 resolution:** Pin and record all behaviour-affecting versions and digests. Declare nondeterministic operations and retain their outputs as non-authoritative/Thought evidence unless a separate controlled procedure establishes their admissibility. Same declared inputs and pinned versions must yield the same deterministic decision.

### F12 — Capability claims need measurable acceptance criteria

Names such as reasoning, learning, planning, memory, self-checking or intelligence do not themselves demonstrate those capabilities.

**Version 2 resolution:** Define each claimed capability operationally, specify benchmark tasks and adversarial cases, record environment and test provenance, and report only the level supported by reproducible evidence. Do not infer general intelligence, consciousness or human-equivalent understanding from architecture or component names.

## 4. Required version 2 additions

Version 2 is to add or consolidate:

1. Normative run-level and claim-level outcome semantics.
2. Empty-claim-set rejection.
3. Partial-run and held-claim promotion boundaries.
4. Persist/read-back/verify ARC close semantics.
5. Explicit skip eligibility and unknown-trigger behaviour.
6. One authoritative domain-classification checkpoint.
7. A formal ontology completeness and qualification process.
8. Separate catalogue, ontology and activation-matrix artefacts.
9. Complete 3,072-cell matrix population and validation requirements.
10. Stable test identifiers and traceability.
11. Pinned deterministic execution inputs.
12. Operational capability definitions and evidence-based qualification.

## 5. What this findings document does not claim

- It does not prove any implementation defect has been fixed.
- It does not prove the 128 domains are comprehensive.
- It does not supply the production 3,072-cell matrix.
- It does not approve new domains or family changes.
- It does not qualify the 39 engines or ARC runtime.
- It does not authorise production use or release.
- It does not replace the ten-field record, the 39 canonical engine identities, the 39 firing positions, the two modes, or the seven promotion gates.

## 6. Promotion decision

**Decision:** Prepare Master Specification Version 2 DRAFT as a successor engineering baseline, preserving Version 1.0.1 as an immutable historical source.

**Historical status at the time this findings document was written:** MSSV2 was DRAFT — ENGINEERING RESOLUTIONS INCORPORATED; NOT RATIFIED; NOT IMPLEMENTATION-QUALIFIED. **Current status:** Item 005 (`MSSV2`) is owner-ratified and is the operative authority; implementation qualification remains separate.

The Version 2 master must explicitly identify which clauses are inherited unchanged, which clauses are clarified, and which clauses are superseded. No silent change is permitted.

## 7. Document sequence

1. Item 003 (`MSSV1`) — predecessor Master System Specification.
2. Item 004 (`MSSV1_FINDINGS_PROMPTING_MSSV2`) — findings explaining why the successor was required.
3. Item 005 (`MSSV2`) — successor Master System Specification and current operative authority.
4. Item 006 — domain, family and activation-matrix findings arising from the MSSV2 review.

This file is Item 004 (`MSSV1_FINDINGS_PROMPTING_MSSV2`) in that sequence.


## 8. Filename meaning — explicit clarification

004_FINDINGS_PROMPTING_MSSV2.md is the permanent filename. “FINDINGS_PROMPTING_MSSV2” means findings that prompted the creation of MSSV2. The source is MSSV1; the intended successor is MSSV2. Do not rename this file to imply that it is the V2 specification or that its findings were produced after V2.
