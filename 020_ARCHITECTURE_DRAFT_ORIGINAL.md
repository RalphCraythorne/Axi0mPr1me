> **Current repository path:** `020_ARCHITECTURE_DRAFT_ORIGINAL.md`  
> **Historical content:** retained as source evidence; path references updated only.

# Axi0mPr1me — New Master Specification (rebuild)

**Working status:** PROPOSED — NOT APPROVED. Part 0 and Part 1 only. Later parts are not yet written.  
**Document label and version number:** to be decided by the owner. No number is assigned here.  
**Scope:** this is a rebuild of the specification only. It is not a rebuild of the software. No repository change, commit, rename, move, deletion or merge is authorised.

---

# Part 0 — Document control, conventions and decision register

## 0.1 Preserved source documents (unchanged)

These documents are historical source material. This rebuild does not edit them.

| Code | Document | Identity | Notes |
|---|---|---|---|
| S1 | Original v1.0.0 baseline | Reported GitHub blob `7329e993a70a1908f3bd1ead85110df785825c40335106cdb9c9c3568d46e957`, `10-PRIME-39_MASTER_SPECIFICATION.md` on `main` of `RalphCraythorne/10-PRIME-39` | Reported by the reviewer. Not hash-verified by the assistant. The text supplied in conversation may differ from it (for example in the normative-word definitions). |
| S2 | Assistant's original v1.0.1 draft | 80,883 bytes, SHA-256 `d65608955d641bb941c23382b912bd51bd017e037ec63b6bd21c2edfe03654db` | Preserved byte-for-byte. |
| S3 | Reviewer's corrected v1.0.1 draft | Hash unknown | The assistant has seen only part of it (from section 13.2 onward) as pasted text. It cannot be hash-verified. |
| S4 | Assistant's revised v1.0.1 | 99,435 bytes, SHA-256 `b46748bddf4ce3e39c8a6e4611725307b7213897c30cc7d8ff5febcca3120377` | Preserved byte-for-byte. Not in the owner's list of three. Kept because it is a further version. |

## 0.2 Provenance codes

Every adopted requirement carries exactly one provenance code. Provenance records where it came from. It never records approval.

| Code | Meaning |
|---|---|
| BASE | Taken from the v1.0.0 text supplied in conversation (S1 as pasted). |
| OWN | An explicit owner decision (see 0.5). |
| REV | A reviewer suggestion. It is not an owner decision until the owner confirms it. |
| AST | Wording or a rule drafted by the assistant. It is not an owner decision until the owner confirms it. |

## 0.3 Disposition and blockers

These are separate from provenance.

- **PROPOSED:** the requirement is part of the proposed specification. It binds only when the whole document is approved.
- **DRAFT:** the requirement is not decided. It is not binding even if the document is approved, until the owner approves that item.
- **BLOCKER B-nn:** a definition or registry that does not exist yet. It is listed in the blocker register. Nobody fills it in on the owner's behalf.

A reviewer or assistant suggestion (REV or AST) is always DRAFT until the owner confirms it. It is never silently promoted to an owner decision.

## 0.4 Normative words

`[AST — DRAFT]` The specification uses only MUST, MUST NOT, SHOULD, SHOULD NOT and MAY, with the meanings in S1. The reviewer reports that S1 also uses REQUIRED and SHALL. The words in S1 itself must be checked before this convention is approved.

## 0.5 Decision register

These are decisions recorded from the owner's messages in this conversation. Each must be confirmed or struck by the owner before the register is final. Where a message may have been relayed from another source, that is noted.

| ID | Decision | Source message |
|---|---|---|
| D-01 | v1.0.0 is a revision baseline, not an approved authority. The new document stays PROPOSED until the owner approves it. | 06:35 (confirm authorship) |
| D-02 | The 39-engine firing order stays fixed. Engine IDs and step numbers are separate identifiers. | 06:35 |
| D-03 | Do not run or modify the implementation against unresolved rules. Domain routing, SOURCE semantics, skip-reason codes and the missing signed registries need explicit definitions first. | 06:35 |
| D-04 | In a claim record, SOURCE is the proposition's subject, RELATION its predicate and TARGET its object. Evidence provenance is recorded separately and explicitly linked. The subject is never silently treated as the evidence source. | 06:35 |
| D-05 | ARC ORC assigns each atomic claim its domain and family immediately after SPLIT and before step 11, using the signed domain registry and matrix. Ambiguous claims are held for adjudication, never guessed. | 06:35 |
| D-06 | SEQUENCE values for committed records are unique and strictly increasing. Gap-free numbering is not required. | 06:35 |
| D-07 | The eight-verdict vocabulary, including CONTESTED0, is separate from lifecycle statuses. | 06:35 |
| D-08 | UNOBSERVED is the observation sentinel. Zero remains a valid observation. | 06:35 |
| D-09 | PARTIAL, FAILED and UNSEALED are defined precisely. A PARTIAL run cannot produce VERIFIED1. | 06:35 |
| D-10 | Quantity validation depends on a signed quantity-type registry. | 06:35 |
| D-11 | Authenticated signatures are required. Hashes and reviewer names are not enough. | 06:35 |
| D-12 | ARC close and seal failures propagate. They are never swallowed. | 06:35 |
| D-13 | A skip-reason registry is created and approved. | 06:35 |
| D-14 | The signed 128 × 24 domain matrix, the relation vocabulary, the key registry and the 39-engine binding manifest are required before execution. | 06:35 |
| D-15 | Conflicts found in existing code are findings to investigate, not proof. `prime.py`, `test_prime.py` and the hardening-branch results are unverified. | 06:35 |
| D-16 | No repository change, commit or rename is authorised. | 06:35 |
| D-17 | Rebuild the specification from scratch as one new master specification. Stop merging the documents. | 07:21 |
| D-18 | Preserve the original v1.0.0 baseline, the assistant's original v1.0.1 draft and the reviewer's corrected v1.0.1 draft unchanged. | 07:21 |
| D-19 | Keep the new document PROPOSED. Do not convert reviewer suggestions into owner decisions. | 07:21 |
| D-20 | Work from the architecture outward, section by section. | 07:21 |

## 0.6 Build order

1. Part 1 — Architecture (below).
2. Part 2 — The ten-field record and record types.
3. Part 3 — The 39 engines and the fixed order.
4. Part 4 — Domains, families, activation and criticality.
5. Part 5 — Modes, verdicts and promotion gates.
6. Part 6 — Evidence, signatures and key governance.
7. Part 7 — ARC ORC lifecycle, close and run statuses.
8. Part 8 — Integrity (chains, Merkle trees, checkpoints).
9. Part 9 — Controlled artefacts and the single blocker register.
10. Part 10 — The acceptance-test catalogue.
11. Part 11 — Migration (proposed rules only).

Each part is built from the previous ones. A part is not started until the owner has reviewed the one before it.

---

# Part 1 — Architecture

Each row is one requirement. Provenance and disposition are separate columns.

## 1.1 Elements and counts

| ID | Requirement | Provenance | Disposition |
|---|---|---|---|
| AX-A-001 | The architecture has six elements: Record, SPINES, SKILLS, ORCS, Domain system and ARC ORC. Each has one defined responsibility. | BASE | PROPOSED |
| AX-A-002 | The architecture has a seventh element, Controlled artefacts: the signed registries, manifests and tables that execution depends on. | AST | DRAFT |
| AX-A-003 | The architecture has exactly 10 record fields, 6 SPINES, 29 SKILLS, 4 ORCS, 39 firing engines, 39 execution positions, 128 domains, 15 families, 2 modes and 1 ARC ORC controller. | BASE | PROPOSED |
| AX-A-004 | ARC ORC is not a fortieth firing engine. | BASE | PROPOSED |
| AX-A-005 | Supporting software, adapters, utilities and helper classes do not create canonical firing engines. A supporting component must not silently take over another element's responsibility. | BASE | PROPOSED |

## 1.2 Identity and order

| ID | Requirement | Provenance | Disposition |
|---|---|---|---|
| AX-A-006 | An engine ID identifies an engine. A step number identifies an execution position. They are separate identifiers. Nothing may assume they are equal. | OWN (D-02) | PROPOSED |
| AX-A-007 | The 39-position firing order is fixed. A caller, a runtime setting or a domain profile cannot reorder, merge, renumber or replace it. | OWN (D-02); BASE | PROPOSED |
| AX-A-008 | All 39 position identities exist in every run. Whether a given position must fire is a separate matter, decided by an approved criticality table. | REV; BASE | DRAFT `[B-08]` |

## 1.3 Records and provenance

| ID | Requirement | Provenance | Disposition |
|---|---|---|---|
| AX-A-009 | Every committed record has exactly ten fields in a fixed order. No eleventh field exists. Other information is external metadata, bound to the record. | BASE | PROPOSED |
| AX-A-010 | Evidence provenance is recorded separately from the claim record and linked to it explicitly. A claim's SOURCE field is never treated as its evidence source. | OWN (D-04) | PROPOSED |
| AX-A-011 | The detailed field meanings and record types are defined in Part 2, not here. | AST | DRAFT |

## 1.4 Domain assignment

| ID | Requirement | Provenance | Disposition |
|---|---|---|---|
| AX-A-012 | ARC ORC assigns each atomic claim its domain and family after SPLIT and before step 11, using the signed domain registry and matrix. | OWN (D-05) | PROPOSED |
| AX-A-013 | An ambiguous claim is held for adjudication. The system never guesses a domain. | OWN (D-05) | PROPOSED |
| AX-A-014 | The exact placement inside that window (before step 05, or after step 10), the classifier's permitted inputs, and the adjudication process are not decided. | AST | BLOCKER |

## 1.5 Modes

| ID | Requirement | Provenance | Disposition |
|---|---|---|---|
| AX-A-015 | There are exactly two modes. A MODE 0 record is never edited into MODE 1. Promotion creates a new, separate MODE 1 record, and the original MODE 0 record stays unchanged. | BASE | PROPOSED |

## 1.6 Governing rules of operation

| ID | Requirement | Provenance | Disposition |
|---|---|---|---|
| AX-A-016 | Execution is blocked unless the required signed artefacts are present, valid and signed. The artefacts named by the owner are: the domain matrix, the relation vocabulary, the key registry, the engine binding manifest, the quantity-type registry and the skip-reason registry. | OWN (D-03, D-10, D-13, D-14) | PROPOSED |
| AX-A-017 | A missing, unsigned or invalid required artefact is never replaced by a default, a guess or generated content. | AST (from D-03) | DRAFT |
| AX-A-018 | A run's result is derived from persisted evidence, not from an in-memory flag or from the caller's plan. | BASE | PROPOSED |
| AX-A-019 | A failure to close or seal a run propagates to the caller. It is never swallowed or reported as success. | OWN (D-12) | PROPOSED |
| AX-A-020 | A failed mandatory check prevents successful completion. | BASE | PROPOSED |
| AX-A-021 | Authentication means a verified digital signature. A hash, a name or a label is not authentication. | OWN (D-11) | PROPOSED |
| AX-A-022 | A hash proves data identity, not truth. A successful test proves only the behaviour tested. Unknown information stays unknown. Historical records are not silently rewritten. | BASE | PROPOSED |
| AX-A-023 | Approving the specification and qualifying an implementation are separate decisions. One must not be reported as the other. | BASE | PROPOSED |
| AX-A-024 | Implementation status is NOT ASSESSED. Conflicts found in existing code are findings to investigate. They are not proof. | OWN (D-15) | PROPOSED |
| AX-A-025 | This specification authorises no repository change, commit, rename, move, deletion or merge. | OWN (D-16) | PROPOSED |

## 1.7 Part 1 summary

- 25 requirements. By disposition: 20 PROPOSED, 4 DRAFT and 1 BLOCKER. By first-listed provenance: 10 BASE, 10 OWN, 4 AST and 1 REV.
- Requirements that came from the reviewer or the assistant: AX-A-002, AX-A-008, AX-A-011, AX-A-014 and AX-A-017. None is an owner decision.

## 1.8 Questions the owner must answer before Part 2

1. **Controlled artefacts as an element (AX-A-002).** Should the signed registries, manifests and tables be a seventh architectural element, or stay outside the architecture as inputs?
2. **Criticality (AX-A-008).** Should a table of mandatory, conditional and optional positions exist as its own signed artefact, separate from the activation matrix?
3. **Document label.** What label or version number should this new master specification carry?
4. **Source of D-01 to D-16.** Were the 06:35 decisions yours, or relayed from another source? Confirm or strike each line in 0.5.
5. **Normative words.** Should the specification use only MUST, MUST NOT, SHOULD, SHOULD NOT and MAY?
