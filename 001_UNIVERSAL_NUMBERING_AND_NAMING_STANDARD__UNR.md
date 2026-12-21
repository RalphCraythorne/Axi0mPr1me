# 001_UNIVERSAL_NUMBERING_AND_NAMING_STANDARD__UNR

**Item number:** 001  
**Short reference:** `UNR`  
**Status:** ACTIVE — SOLE NUMBERING REGISTER AND NAMING AUTHORITY  
**Rule class:** NON-NEGOTIABLE  
**Purpose:** One permanent identity sequence, one naming format and one authoritative register for all managed Axi0mPr1me files and folders.

## 1. Non-negotiable naming rule

Every managed file and every managed folder MUST have one permanent whole-number identity from a single controlled sequence. The special front-matter identity `000` is reserved exclusively for the project history/rationale Y-file. The ordinary managed-item sequence begins at `001`.

Every managed name MUST begin with its identity, padded to exactly three decimal digits, followed by one underscore:

- `000_PROJECT_HISTORY_AND_DOCUMENT_RATIONALE__Y_FILE.md` (reserved special front-matter item)
- `001_DESCRIPTION.ext`
- `002_DESCRIPTION.ext`
- `009_DESCRIPTION/`
- `010_DESCRIPTION.ext`
- `025_DESCRIPTION.ext`

**Three-digit zero-padding is mandatory.** It is not optional styling. It MUST be used for every managed file and folder in this project, including files in nested folders. This makes ordinary alphabetical listings, including GitHub's file view, sort in numerical order.

Names such as `1_DESCRIPTION`, `9_DESCRIPTION`, `10_DESCRIPTION` or `16_DESCRIPTION` are non-conforming. Never mix padded and unpadded forms.

The same sequence applies across the project, all folders, file types, repositories and approved storage locations. Never restart numbering inside a folder or repository. A child does not inherit its parent's number; every folder and every file receives its own number.

## 2. Canonical format

Use:

`NNN_MEANINGFUL_DESCRIPTION[__SHORT_REFERENCE].extension`

Rules:

1. `NNN` is exactly three digits. `000` is reserved only for the Y-file; ordinary item allocation is from `001` through `999`.
2. Put the number at the very beginning of the name.
3. Follow the number with exactly one underscore.
4. Use a clear, relevant description that identifies the item's actual purpose.
5. Use underscores between words; preserve deliberate project spelling and capitalization.
6. Put an optional short reference at the end, preceded by a double underscore.
7. Keep meaningful version numbers in the descriptive portion.
8. Preserve the correct extension.
9. Do not use category letters or a second numbering sequence in place of the numeric identity.

If the managed collection approaches 999 identities, stop allocation and obtain owner approval for a wider common format before assigning another number. Do not independently change digit width or mix widths.

## 3. What must be numbered

Number every managed file and folder regardless of extension, age, size, origin or purpose, including source code, scripts, documents, images, evidence, data, archives, reports, logs, generated artefacts, tools and nested folders.

Git does not track empty directories. If a numbered empty directory must exist after checkout, place an approved explanatory placeholder file inside it and register that file separately.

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
5. Prefix the name with the reserved number in exactly three-digit form.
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
- **Item 005 — MSS-V2.0.0:** operative, owner-ratified master system specification for current Axi0mPr1me architecture and requirements.
- **Item 014 — OPS-GIT-EXEC:** mandatory execution, provenance, manifest, migration and Git operating procedure.
- Other documents are findings, reviews, templates, evidence, research, proposals or historical records only to the extent stated in this register and in the document itself.

A filename or number does not grant authority. If a conflict exists, stop and record it; do not silently guess.

## 8. Current repository register

The register below records the Axi0mPr1me repository structure. Item 000 is a special front-matter history/rationale file; it does not replace this register or create a second numbering authority. Item 12 is an external source image and is not currently a Git-tracked file. Items 2 and 11 have been retired from the current tree; their identities remain reserved and MUST NOT be reused.

| Number | Short reference | Item and purpose | Canonical path or known location | Status |
|---:|---|---|---|---|
| 0 | Y-FILE | Historical rationale for every document and material structural action; explanatory, append-only | `000_PROJECT_HISTORY_AND_DOCUMENT_RATIONALE__Y_FILE.md` | ACTIVE — HISTORICAL / EXPLANATORY |
| 1 | UNR | Universal numbering and naming standard; sole register | `001_UNIVERSAL_NUMBERING_AND_NAMING_STANDARD__UNR.md` | ACTIVE — NON-NEGOTIABLE |
| 2 | MAP | Former document map; retired because it duplicated this register | Not present in current tree | RETIRED — NUMBER RESERVED |
| 3 | MSS-V1.0.1 | Master System Specification Version 1.0.1 — predecessor baseline | `003_MASTER_SYSTEM_SPECIFICATION_V1_0_1_HISTORICAL_BUILD_BASELINE__MSS_V1_0_1.md` | HISTORICAL — NOT CURRENT AUTHORITY |
| 4 | FND-V1.0.1 | Findings that prompted the Version 2 successor | `004_VERSION_1_0_1_FINDINGS_PROMPTING_VERSION_2__FND_V1_0_1.md` | HISTORICAL FINDINGS |
| 5 | MSS-V2.0.0 | Master System Specification Version 2.0.0 | `005_MASTER_SYSTEM_SPECIFICATION_V2_0_0__MSS_V2_0_0.md` | OWNER-RATIFIED — OPERATIVE AUTHORITY |
| 6 | FND-V2-DOMAIN | Version 2 domain, family and activation-matrix findings | `006_VERSION_2_DOMAIN_FAMILY_AND_ACTIVATION_MATRIX_FINDINGS__FND_V2_DOMAIN.md` | OPEN FINDINGS |
| 7 | REV-V2 | Version 2 specification, engineering and assurance review | `007_VERSION_2_SPECIFICATION_ENGINEERING_AND_ASSURANCE_REVIEW__REV_V2.md` | REVIEW FINDINGS — NON-NORMATIVE |
| 8 | EIR-V2 | External independent review brief and prompts | `008_EXTERNAL_INDEPENDENT_REVIEW_BRIEF_AND_PROMPTS__EIR_V2.md` | PREPARED — NOT SENT; TARGET IS OWNER-RATIFIED VERSION 2.0.0 |
| 9 | IR-TEMPLATE | Independent review report template; no embedded specification copy | `009_MASTER_AI_REVIEW_WORK_PACKAGE_AND_COMPLETE_SPECIFICATION__AI_REVIEW.md` | ACTIVE TEMPLATE |
| 10 | PROJECT-REVIEW | Research review of other Git projects and their capabilities | `010_OTHER_GIT_PROJECTS_REVIEW_PURPOSE_AND_CAPABILITIES__PROJECT_REVIEW.md` | INFORMATIVE — NON-NORMATIVE |
| 11 | PROJECT-INTEGRATION | Former unapproved, duplicated integration package | Not present in current tree | RETIRED — NUMBER RESERVED |
| 12 | E01 | Original field-to-engine matrix source image | ChatGPT Library: `/Axi0mPr1me/archive/source-evidence/field_engine_matrix.png` | EXTERNAL — NOT IN THIS GIT TREE |
| 13 | E01-PROVENANCE | Source image provenance and availability record | `013_SOURCE_IMAGE_PROVENANCE_AND_AVAILABILITY_RECORD__E01_PROVENANCE.md` | PROVENANCE RECORD |
| 14 | OPS-GIT-EXEC | File/Git execution, manifest, migration and synchronisation procedure | `014_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC.md` | ACTIVE — NON-NEGOTIABLE |
| 15 | TOOLS-DIR | Repository tools directory | `015_TOOLS/` | ACTIVE LOCATION |
| 16 | TOOLS-INFO | Tools location and purpose | `015_TOOLS/016_TOOLS_LOCATION_AND_PURPOSE__TOOLS.md` | OPERATING GUIDE |
| 17 | HISTORY-DIR | Historical source and review archive | `017_HISTORICAL_REFERENCE/` | REFERENCE ONLY |
| 18 | MSS-V0.1.0 | Historical Master System Specification Version 0.1.0 | `017_HISTORICAL_REFERENCE/018_MASTER_SYSTEM_SPECIFICATION_V0_1_0_HISTORICAL__MSS_V0_1_0.md` | HISTORICAL |
| 19 | MSS-V1.0.0 | Historical Master System Specification Version 1.0.0 | `017_HISTORICAL_REFERENCE/019_MASTER_SYSTEM_SPECIFICATION_V1_0_0_HISTORICAL_SUPERSEDED__MSS_V1_0_0.md` | HISTORICAL — SUPERSEDED |
| 20 | ARCH-DRAFT-01 | Original Part 0–1 architecture draft | `017_HISTORICAL_REFERENCE/020_ORIGINAL_ARCHITECTURE_PART_0_TO_1_DRAFT_HISTORICAL__ARCH_DRAFT_01.md` | HISTORICAL |
| 21 | ARCH-DRAFT-02 | Corrected Part 0–1 architecture draft | `017_HISTORICAL_REFERENCE/021_CORRECTED_ARCHITECTURE_PART_0_TO_1_DRAFT_HISTORICAL__ARCH_DRAFT_02.md` | HISTORICAL |
| 22 | REVIEW-2026-12-20 | Git correction review report | `017_HISTORICAL_REFERENCE/022_GIT_CORRECTION_REVIEW_REPORT_2026_12_20__REVIEW.md` | HISTORICAL EVIDENCE |
| 23 | REVIEW-S2 | Independent reviewer S2 Version 1.0.1 original draft | `017_HISTORICAL_REFERENCE/023_INDEPENDENT_REVIEWER_S2_V1_0_1_ORIGINAL_DRAFT_HISTORICAL__REVIEW_S2.md` | HISTORICAL SOURCE |
| 24 | REVIEW-S4 | Independent reviewer S4 Version 1.0.1 revised draft | `017_HISTORICAL_REFERENCE/024_INDEPENDENT_REVIEWER_S4_V1_0_1_REVISED_DRAFT_HISTORICAL__REVIEW_S4.md` | HISTORICAL SOURCE |

**Next available ordinary number in this repository register:** 025. Special identity `000` is reserved for the Y-file and is not part of the ordinary allocation sequence. The external Item 12 remains part of the permanent sequence. Retired numbers 002 and 011 are not available for reuse.

## 9. Migration status

The three-digit, leading-zero naming rule is mandatory for the Axi0mPr1me Git repository. The complete tracked Git tree on this branch has been renamed to the registered `NNN_` format and read back from GitHub. All 19 tracked files and both numbered folders use the three-digit format; the two retired document identities are absent from the current tree and remain reserved in this register.

This repository migration does not prove that the owner's local Z-drive, other Git repositories, external Library files or other storage roots have been inventoried or renamed. Those locations remain pending until separately inventoried, reconciled and migrated under Item 14. Do not claim global migration completion from a Git-only change.

---

**Plain rule: one managed item, one permanent number, one three-digit name, one registered identity and one verified location record.**


## 10. New allocation — Item 025

| Number | Short reference | Item and purpose | Canonical path | Status |
|---|---|---|---|---|
| 025 | TWO-WAY-SYNC | Shared PowerShell 5.1-compatible controller for local/remote Git reconciliation, safe merge, push and remote read-back | 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 | ACTIVE — controller source |

Item 025 is permanently allocated. The next ordinary identity is 026, subject to checking this register before allocation. The controller is mandatory for managed scripts under Item 014.
