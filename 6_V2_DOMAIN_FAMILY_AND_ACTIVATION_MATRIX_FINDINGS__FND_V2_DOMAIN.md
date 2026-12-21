# Axi0mPr1me — Master Specification Version 2 Findings

**Repository item:** 6  
**Short reference:** `FND-V2-DOMAIN`  
**Status:** Open Version 2 findings


**Document number:** 04  
**Document name:** Axi0mPr1me Master Specification v2 — Findings  
**Related master document:** 5_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md  
**Review subject:** Domain and family completeness, ontology definition, activation-matrix readiness  
**Status:** FINDINGS — OPEN ITEMS; NO PRODUCTION QUALIFICATION  
**Evidence cut-off:** 2026-12-21

---

## 1. Purpose and scope

This document records the domain/family findings that prompted and follow the v2.0.0 DRAFT successor work. It is intentionally separate from the master specification. It does not silently modify the catalogue, create new domains, or approve a production ontology.

The review inspected the v1.0.1 master catalogue and its stable-ID table, including §6. The catalogue explicitly labels the 128 names and 15 family counts as the owner-ratified v1.0.0 baseline. IDs are assigned in listed order as FAM-01–FAM-15 and DOM-001–DOM-128. The source itself states that definitions, aliases, classifier precedence and changes belong in a signed ontology registry.

## 2. What is established

| Property | Finding | Evidence status |
|---|---|---|
| Family count | 15 | SPECIFIED |
| Domain count | 128 | SPECIFIED |
| Family counts total | 128 | ARITHMETICALLY RECONCILED |
| Family IDs | FAM-01–FAM-15 | SPECIFIED |
| Domain IDs | DOM-001–DOM-128 | SPECIFIED |
| Catalogue order | Stable sequential assignment | SPECIFIED |
| One primary family per domain | Normative requirement | SPECIFIED |
| Domain definitions and aliases | Delegated to signed ontology registry | REQUIRED; NOT PRESENT IN CATALOGUE |
| Classifier precedence | Delegated to signed ontology registry | REQUIRED; NOT PROVED COMPLETE |
| Signed production ontology | Required but not established in the inspected master | NOT AVAILABLE |
| Production activation matrix | 128 × 24 shape required; decisions not populated | NOT AVAILABLE |
| Comprehensive coverage of knowledge | No independent completeness proof | NOT PROVED |

The arithmetic result establishes only that the family counts reconcile with the declared total. It does not establish taxonomy completeness, conceptual consistency, correct boundaries or successful classification.

## 3. Baseline catalogue and family counts

The existing family counts are:

| Family ID | Family | Count |
|---|---|---:|
| FAM-01 | Math & logic | 8 |
| FAM-02 | Physical science | 10 |
| FAM-03 | Life & health | 13 |
| FAM-04 | Measurement & forensics | 6 |
| FAM-05 | Law & order | 7 |
| FAM-06 | Money | 7 |
| FAM-07 | Engineering & computing | 12 |
| FAM-08 | Language & arts | 10 |
| FAM-09 | Time & place | 7 |
| FAM-10 | Everyday & body | 5 |
| FAM-11 | Mind & society | 8 |
| FAM-12 | Talk & evidence | 8 |
| FAM-13 | Built & moved | 13 |
| FAM-14 | Emergencies & industry | 7 |
| FAM-15 | Checks & standards | 7 |
| **Total** | **15 families** | **128** |

The exact 128 canonical names and their stable IDs remain in Item 3 (MSS-V1.0.1) and are inherited unchanged in Item 5 (MSS-V2.0.0-DRAFT). This findings document does not reproduce or reassign those IDs.

## 4. Taxonomy design risks requiring investigation

The following are candidate boundary/consistency issues. They are review hypotheses, not confirmed defects and not approved taxonomy changes.

| Existing catalogue entries | Question to resolve |
|---|---|
| Astronomy / Astrophysics / Cosmology | Define their subject boundaries and overlap. |
| Biology / Medicine / Anatomy / Pharmacology | Clarify discipline, application and specialisation boundaries. |
| Metrology / Measurement science | Establish whether these are distinct scopes or overlapping labels. |
| Forensics / Ballistics / Toxicology / Pathology | Define forensic application versus underlying scientific discipline. |
| Law / Contracts / Statute / Evidence law | Distinguish broad discipline, legal subject, instrument and procedural/evidential area. |
| Engineering / Civil / Mechanical / Electrical | Clarify parent discipline versus specialisation and naming conventions. |
| Software / Computer science / Data / Networking / Security | Define distinct scopes and cross-domain relations. |
| Gossip / Journalism / Rumour / Testimony / Hearsay | Distinguish communication activity, publication practice, information status and evidential category. |
| Warfare / Strategy / Logistics | Distinguish domain, planning method and operational function. |
| Surveying / Survey research | Resolve lexical collision and ensure aliases do not collapse distinct meanings. |
| Emergency services / Disaster response / Energy / Utilities | Review whether the family has a coherent organising principle. |
| Audit / Compliance / Quality control / Standards / Certification | Define each activity and its relationship to the others. |

## 5. Coverage areas to audit

The audit should examine, without presuming that each item requires a new domain:

- political science, public administration and governance;
- environmental science, conservation and sustainability;
- computer science subfields, information systems and human-computer interaction;
- materials science and specialist engineering fields;
- earth-system and atmospheric sciences;
- social science subfields and interdisciplinary research;
- linguistics subfields and communication studies;
- medical specialities, allied health and public-health practice;
- business, management, organisational studies and operations;
- education subfields and learning sciences;
- information science, archives, libraries and knowledge organisation;
- ethics, philosophy subfields and formal methods;
- agriculture, food systems and veterinary specialities;
- energy systems, industrial processes and infrastructure;
- emergency management, safety and risk;
- design, architecture, media and creative practice.

For each candidate, the audit must decide whether it is already covered by an existing domain, should be an alias or child concept, should be a related-domain relation, belongs as a task type rather than a domain, or warrants a new domain.

## 6. Required audit method

### 6.1 Establish a reference basis

Select and record authoritative, versioned reference taxonomies and classification systems appropriate to the breadth of the product. The audit must not assume that any single external taxonomy is complete or directly compatible. Record source, edition, scope, licence/usage constraints and mapping limitations.

### 6.2 Build a coverage crosswalk

For every reference category considered relevant, map it to:
- one existing PRIME domain;
- multiple related domains with an explicit split rule;
- an alias or child concept;
- a task type or non-domain classification;
- a documented out-of-scope category; or
- an unresolved gap.

Every mapping requires rationale and reviewer disposition.

### 6.3 Define every domain

Complete the v2 domain-entry schema for all 128 existing domains before asserting that the catalogue is operationally defined. Each definition must contain inclusion and exclusion criteria, aliases, relations, examples, overlap rules and classification constraints.

### 6.4 Challenge boundaries

For every domain, construct:
- at least one unambiguous positive case;
- at least one near-neighbour negative case;
- at least one boundary case;
- at least one ambiguous case with the expected split or hold behaviour;
- relevant alias and paraphrase cases.

A test count alone is not sufficient. Test vectors must be reviewed for validity and must distinguish the target domain from adjacent domains.

### 6.5 Test classifier behaviour

Run the pinned classifier against the approved test corpus. Report per-domain precision/recall or other justified measures, confusion pairs, unresolved rate, false assignment rate, calibration where confidence is emitted, deterministic replay and version sensitivity. Thresholds must be declared before evaluating the qualification corpus. Test data used to tune the classifier must be separated from the held-out qualification set.

### 6.6 Build and qualify the activation matrix

Create exactly 24 ordered entries for each active domain, steps 11–34. Validate all 3,072 cells structurally and semantically. For each FIRE cell test preconditions and execution; for each SKIP cell test the trigger and reason code. Test interactions with the separate criticality table. A synthetic matrix is only a test fixture and is not a production artefact.

## 7. Required deliverables

1. Signed family registry.
2. Signed 128-domain baseline ontology registry, with complete definitions.
3. Reference-taxonomy crosswalk and coverage-gap report.
4. Alias and deprecated-term register.
5. Domain hierarchy and relation graph.
6. Classifier precedence and ambiguity policy.
7. Domain classification test corpus with stable IDs.
8. Classifier evaluation report, including confusion analysis.
9. Signed 128 × 24 activation matrix with 3,072 decisions.
10. Matrix semantic test report.
11. Change-impact and migration report for any approved additions or restructuring.
12. Independent review and approval evidence.

## 8. Acceptance gates

The ontology must not be marked complete until:
- all active family and domain IDs are unique and valid;
- every active domain has exactly one primary family;
- all required definition fields are populated or explicitly NOT_APPLICABLE with rationale;
- all candidate coverage gaps have a recorded disposition;
- all overlaps have explicit rules or an explicit unresolved hold;
- every active domain has positive, negative, boundary and ambiguity test vectors;
- classifier evaluation meets predeclared thresholds on held-out data;
- deterministic replay and pinned-version tests pass;
- all 3,072 matrix cells are present, valid, approved and signed;
- criticality precedence tests pass;
- independent review is recorded.

If a gate is not met, report the exact failed, blocked, unavailable or untested item. Do not report taxonomy completeness by inference.

## 9. Current conclusion

**The 15-family / 128-domain catalogue is an explicit owner-ratified baseline. It is not merely inferred from earlier discussion. However, its comprehensiveness and operational completeness are NOT PROVED.**

The specification's own structure distinguishes the prose catalogue from the signed ontology registry and the 128 × 24 activation matrix. The latter artefacts are required; their existence and approval have not been established by the inspected master.

Therefore:
- retain the 15/128 baseline and IDs for compatibility;
- do not claim it covers all knowledge;
- do not increase the count without evidence;
- complete the ontology definitions and crosswalk;
- resolve overlap and missing-coverage candidates;
- populate and qualify all 3,072 activation decisions;
- block production domain-dependent execution until the required artefacts are approved and valid.

## 10. Relationship to the master specification

This findings document is Item 6 (FND-V2-DOMAIN) and follows the v2.0.0 DRAFT master. It informs a later controlled revision if the ontology audit produces approved changes. It does not itself change the v2.0.0 DRAFT catalogue or authorize any production matrix entry.
