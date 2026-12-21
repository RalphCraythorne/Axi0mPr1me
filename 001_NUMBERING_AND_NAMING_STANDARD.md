# 001_NUMBERING_AND_NAMING_STANDARD

**Item number:** 001  
**Short reference:** `UNR`  
**Status:** ACTIVE — SOLE NUMBERING REGISTER AND NAMING AUTHORITY  
**Rule class:** NON-NEGOTIABLE  
**Purpose:** One permanent identity sequence, one concise naming format and one authoritative register for all managed Axi0mPr1me files.

## 1. Non-negotiable naming rule

Every managed document/file MUST have one permanent whole-number identity from a single controlled sequence. Container folders are organisational paths only and MUST NOT receive item numbers. The special front-matter identity `000` is reserved exclusively for the project history/rationale Y-file. The ordinary managed-file sequence begins at `001`.

Every managed numbered file name MUST begin with its identity, padded to exactly three decimal digits, followed by one underscore:

- `000_PROJECT_HISTORY.md` (reserved special front-matter item)
- `001_DESCRIPTION.ext`
- `002_DESCRIPTION.ext`
- `009_DESCRIPTION.ext`
- `010_DESCRIPTION.ext`
- `025_DESCRIPTION.ext`

**Three-digit zero-padding is mandatory.** It is not optional styling. It MUST be used for every managed numbered file in this project, including files inside unnumbered container folders. This makes ordinary alphabetical listings, including GitHub's file view, sort in numerical order.

Names such as `1_DESCRIPTION`, `9_DESCRIPTION`, `10_DESCRIPTION` or `16_DESCRIPTION` are non-conforming. Never mix padded and unpadded forms. A version-specific filename such as `003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md` is conforming; `003_MSS_V1.md`, `003_MSSV1_MASTER_SYSTEM_SPECIFICATION.md`, and `003_MASTER_SYSTEM_SPECIFICATION_MSS_V1.md` are non-conforming.

The same sequence applies across the project, all file types, repositories and approved storage locations. Never restart numbering inside a repository. Container folders are unnumbered and do not consume identities. Every numbered file has one unique permanent identity, regardless of its containing folder.

## 2. Canonical format

Use one of these two forms:

- Version-specific master-specification document: `NNN_MEANINGFUL_DOCUMENT_PURPOSE_MSSVn.extension`
- Other managed document: `NNN_MEANINGFUL_DOCUMENT_PURPOSE.extension`

The purpose is mandatory and MUST immediately follow the numeric identity. The version token, where applicable, MUST come after the purpose and immediately before the extension.

Rules:

1. `NNN` is exactly three digits. `000` is reserved only for the Y-file; ordinary item allocation is from `001` through `999`.
2. Put the number at the very beginning of the name.
3. Follow the number with exactly one underscore.
4. Immediately after the number, write the full meaningful purpose of the file. Do not put a version token or abbreviation in place of the purpose.
5. Use underscores between words in the purpose; preserve deliberate project spelling and capitalization.
6. For documents tied to a master specification version, append the version token after the purpose: `..._MSSV1.md`, `..._MSSV2.md`, etc.
7. The token MUST be written `MSSV1`, `MSSV2` with no underscore between `MSS` and `V`.
8. The version token MUST be the final filename component before the extension. Do not encode patch-level strings such as `V1_0_1` in the filename.
9. For documents not tied to a master specification version, use the purpose without an MSSV token. Preserve the correct extension and do not use category letters or a second numbering sequence in place of the numeric identity.

If the managed collection approaches 999 identities, stop allocation and obtain owner approval for a wider common format before assigning another number. Do not independently change digit width or mix widths.

## 3. What must be numbered

Number every managed file regardless of extension, age, size, origin or purpose, including source code, scripts, documents, images, evidence, data, archives, reports, logs and generated artefacts. Container folders such as `TOOLS/` and `HISTORICAL_REFERENCE/` are not numbered and do not consume item identities.

Git does not track empty directories. If a container folder must exist after checkout, place an approved explanatory placeholder file inside it and register/number that file separately; do not assign an identity to the container folder.

An operating-system, application, runtime, dependency or repository-discovery path may retain an exact required name only where changing it would demonstrably break a dependency, tool, runtime, service or required discovery convention. Each exception MUST be recorded here with its identity, exact path, reason, affected consumer, supporting evidence and status `PROTECTED_NAME_EXCEPTION`. Convenience or assumption is not sufficient.

## 4. Permanent identity

Once allocated, a number MUST never change or be reused.

- Moving or renaming an item does not change its number.
- Adding zero-padding changes the displayed name, not the underlying numeric identity.
- Editing an item does not change its number.
- A distinct version that must coexist with its predecessor receives a new number.
- A deleted, withdrawn, superseded or abandoned number remains reserved permanently.
- A byte-identical mirror of the same logical item uses the same identity; an independently maintained derivative receives a new identity and a recorded relationship.
- A number does not prove authority, correctness, approval or successful execution.

## 5. Allocation procedure — NON-NEGOTIABLE

Before creating, importing, generating or admitting a managed item:

1. Read this document from the target branch.
2. Check this sole register and confirm the next available number.
3. Reserve the number before using it.
4. Record the exact name, purpose, source, location and status.
5. Compose the complete filename using §2: begin with the reserved three-digit number, put the meaningful purpose immediately after it, and append the final unbroken `MSSVn` token after the purpose when the file is tied to a master-specification version.
6. Update the item and this register in the same controlled change.
7. Verify uniqueness, path correctness and all affected references.
8. Record the resulting commit and remote read-back state where Git is used.

Allocation MUST be serial. Concurrent agents or processes MUST use one controlled reservation or lock. If this register cannot be read or safely updated, stop and report BLOCKED. Never guess a number.

## 6. Rename and migration procedure — NON-NEGOTIABLE

A structural rename MUST preserve permanent numeric identities and content unless a separate content change is expressly approved.

Before changing paths:

1. Inventory every affected file and folder.
2. Record the original and proposed paths.
3. Check case collisions, path collisions, dependencies, scripts, links, imports, workflows and external references.
4. Produce a complete rename/delete plan and recovery path.
5. Obtain the required owner approval.
6. Apply the changes as one controlled change where practical.
7. Update all internal links, references, repository paths, manifests and dependent documents.
8. Verify every resulting path and confirm no source content was unintentionally lost.
9. Record deletions as retired identities; never reuse their numbers.

No partial renumbering or mixed-width state is permitted at the completion of a migration.

## 7. Authority and document responsibilities

There is no separate document map and no second numbering register.

- **Item 000 — Y-FILE:** historical explanation and rationale register; explanatory only and not a second current register.
- **Item 001 — UNR:** sole authority for numbering, naming, permanent identities and the complete document/file register.
- **Item 005 — MSSV2:** operative, owner-ratified master system specification for current Axi0mPr1me architecture and requirements.
- **Item 014 — OPS-GIT-EXEC:** mandatory execution, provenance, manifest, migration and Git operating procedure.
- Other documents are findings, reviews, templates, evidence, research, proposals or historical records only to the extent stated in this register and in the document itself.

A filename or number does not grant authority. If a conflict exists, stop and record it; do not silently guess.

## 8. Current repository register

The register below records the Axi0mPr1me repository structure. Item 000 is a special front-matter history/rationale file; it does not replace this register or create a second numbering authority. Item 12 is an external source image and is not currently a Git-tracked file. Items 2 and 11 have been retired from the current tree; their identities remain reserved and MUST NOT be reused.

| Number | Short reference | Item and purpose | Canonical path or known location | Status |
|---:|---|---|---|---|
| 000 | Y-FILE | Historical rationale for every document and material structural action; explanatory, append-only | `000_PROJECT_HISTORY.md` | ACTIVE — HISTORICAL / EXPLANATORY |
| 001 | UNR | Universal numbering and naming standard; sole register | `001_NUMBERING_AND_NAMING_STANDARD.md` | ACTIVE — NON-NEGOTIABLE |
| 002 | MAP | Former document map; retired because it duplicated this register | Not present in current tree | RETIRED — NUMBER RESERVED |
| 003 | MSSV1 | Master System Specification V1 — predecessor baseline | `003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md` | HISTORICAL — NOT CURRENT AUTHORITY |
| 004 | MSSV1_FINDINGS | Findings prompting the successor MSSV2 | `004_FINDINGS_PROMPTING_MSSV2.md` | HISTORICAL FINDINGS |
| 005 | MSSV2 | Master System Specification V2 | `005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md` | OWNER-RATIFIED — OPERATIVE AUTHORITY |
| 006 | FND-V2-DOMAIN | Version 2 domain, family and activation-matrix findings | `006_DOMAIN_FAMILY_ACTIVATION_MATRIX_FINDINGS_MSSV2.md` | OPEN FINDINGS |
| 007 | REV-V2 | Version 2 specification, engineering and assurance review | `007_SPECIFICATION_ENGINEERING_ASSURANCE_REVIEW_MSSV2.md` | REVIEW FINDINGS — NON-NORMATIVE |
| 008 | EIR-V2 | External independent review brief and prompts | `008_EXTERNAL_INDEPENDENT_REVIEW_BRIEF_MSSV2.md` | PREPARED — NOT SENT; TARGET IS OWNER-RATIFIED MSSV2 |
| 009 | AI-REVIEW | Master AI review work package, including complete review snapshots of Items 005 and 014 | `009_MASTER_AI_REVIEW_WORK_PACKAGE_MSSV2.md` | ACTIVE — NON-NORMATIVE REVIEW PACKAGE |
| 010 | PROJECT-REVIEW | Research review of other Git projects and their capabilities | `010_OTHER_PROJECTS_REVIEW.md` | INFORMATIVE — NON-NORMATIVE |
| 011 | PROJECT-INTEGRATION | Former unapproved, duplicated integration package | Not present in current tree | RETIRED — NUMBER RESERVED |
| 012 | E01 | Original field-to-engine matrix source image | ChatGPT Library: `/Axi0mPr1me/archive/source-evidence/field_engine_matrix.png` | EXTERNAL — NOT IN THIS GIT TREE |
| 013 | E01-PROVENANCE | Source image provenance and availability record | `013_SOURCE_IMAGE_PROVENANCE.md` | PROVENANCE RECORD |
| 014 | OPS-GIT-EXEC | File/Git execution, manifest, migration and synchronisation procedure | `014_EXECUTION_AND_GIT_PROCEDURE.md` | ACTIVE — NON-NEGOTIABLE |
| 015 | FORMER-TOOLS-CONTAINER | Former numbered tools container; no longer an item | Retired; current folder is `TOOLS/` | RETIRED — NUMBER RESERVED |
| 016 | TOOLS-INFO | Tools location and purpose | `TOOLS/016_TOOLS_LOCATION_AND_PURPOSE.md` | OPERATING GUIDE |
| 017 | FORMER-HISTORY-CONTAINER | Former numbered historical-reference container; no longer an item | Retired; current folder is `HISTORICAL_REFERENCE/` | RETIRED — NUMBER RESERVED |
| 018 | MSSV0 | Historical Master System Specification V0 | `HISTORICAL_REFERENCE/018_MASTER_SYSTEM_SPECIFICATION_MSSV0.md` | HISTORICAL |
| 019 | MSSV1_OLD | Historical Master System Specification V1 predecessor | `HISTORICAL_REFERENCE/019_MASTER_SYSTEM_SPECIFICATION_PREDECESSOR_MSSV1.md` | HISTORICAL — SUPERSEDED |
| 020 | ARCH-DRAFT-01 | Original Part 0–1 architecture draft | `HISTORICAL_REFERENCE/020_ARCHITECTURE_DRAFT_ORIGINAL.md` | HISTORICAL |
| 021 | ARCH-DRAFT-02 | Corrected Part 0–1 architecture draft | `HISTORICAL_REFERENCE/021_ARCHITECTURE_DRAFT_CORRECTED.md` | HISTORICAL |
| 022 | REVIEW-2026-12-20 | Git correction review report | `HISTORICAL_REFERENCE/022_GIT_CORRECTION_REVIEW_2026_12_20.md` | HISTORICAL EVIDENCE |
| 023 | REVIEW-S2 | Independent reviewer S2 MSSV1 original draft | `HISTORICAL_REFERENCE/023_INDEPENDENT_REVIEW_S2_MSSV1.md` | HISTORICAL SOURCE |
| 024 | REVIEW-S4 | Independent reviewer S4 MSSV1 revised draft | `HISTORICAL_REFERENCE/024_INDEPENDENT_REVIEW_S4_MSSV1.md` | HISTORICAL SOURCE |

**Next available ordinary number in this repository register:** 026. Special identity `000` is reserved for the Y-file and is not part of the ordinary allocation sequence. The external Item 12 remains part of the permanent sequence. Retired numbers 002 and 011 are not available for reuse.

## 9. Migration status

The three-digit, leading-zero naming rule applies to numbered files. Container folders are unnumbered. The complete tracked Git tree on this branch has been renamed to the concise registered file format and read back from GitHub. The former container identities 015 and 017 are retired/reserved and are not reused.

This repository migration does not prove that the owner's local Z-drive, other Git repositories, external Library files or other storage roots have been inventoried or renamed. Those locations remain pending until separately inventoried, reconciled and migrated under Item 014. Do not claim global migration completion from a Git-only change.

---

**Plain rule: one managed file, one permanent three-digit identity, one meaningful purpose immediately after the number, one final unbroken `MSSVn` token where applicable, one registered path and one verified location record.**


## 10. Existing allocation — Item 025

| Number | Short reference | Item and purpose | Canonical path | Status |
|---|---|---|---|---|
| 025 | TWO-WAY-SYNC | Shared PowerShell 5.1-compatible controller for local/remote Git reconciliation, safe merge, push and remote read-back | 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 | ACTIVE — controller source |

Item 025 is permanently allocated. The next ordinary identity is 026, subject to checking this register before allocation. The controller is mandatory for managed scripts under Item 014.
