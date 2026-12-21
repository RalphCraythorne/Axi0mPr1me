# 01_UNIVERSAL_NUMBERING_AND_NAMING_RULE__UNR

**Item number:** 1  
**Short reference:** `UNR`  
**Status:** ACTIVE — ONE RULE AND ONE REGISTER  
**Purpose:** The single naming rule and complete number register.

## 1. The rule

Every managed file and every managed folder receives the next whole number in one continuous sequence:

**001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012 ...**

Put the number at the very beginning of the name, followed by one underscore.

- File: `005_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md`
- Folder: `017_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/`

There is one sequence only. Never restart it inside a folder, repository, project, file type, branch or computer.

## 2. What receives a number

Every managed file and every managed folder receives its own number, regardless of type, purpose, extension, source, location or age. This includes documents, code, scripts, executables, images, evidence, data, archives, project files and generated artefacts.

A folder has its own number. Every file and subfolder inside it has its own separate number. A child does not inherit its parent's number.

The Git repository root is the container for its entries; it is not an entry inside itself. Git's internal objects, refs and commit metadata are not ordinary managed files.

A logical item mirrored in two locations keeps the same number in both copies. A separate derivative or independently maintained copy receives a new number and a recorded relationship to its source.

## 3. Naming format

Use:

`PADDED_NUMBER_DESCRIPTION[__SHORT_REFERENCE].extension`

Use ordinary decimal integers left-padded with zeroes to one fixed width across the entire managed collection. The minimum width is three digits. The final width must be selected only after the complete in-scope inventory has been counted, with sufficient capacity for the highest allocated number and the owner-approved growth reserve. Do not mix widths between folders, files, projects, repositories or file types. Do not use letters or category prefixes in the numeric identifier. Use underscores between words. Retain meaningful version numbers in the descriptive part.

The short reference is optional, memorable and unique. Put it at the end of the descriptive filename. It is an alias, not another identifier or numbering sequence.

Examples:

- `003_OLD_MASTER_SYSTEM_SPECIFICATION_V1_0_1_LAST_APPROVED_BUILD_BASELINE__MSS_V1_0_1.md`
- `005_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md`
- `014_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC.md`

In prose, use the item number and short reference, for example **Item 5 — MSS-V2.0.0-DRAFT**. Avoid vague references such as “the old master” when a registered item can be named.

### 3.1 Fixed width, display order and protected-name exceptions

The fixed numeric width is a global property of the managed collection, not a local folder setting. Determine it after the read-only inventory identifies the complete in-scope population. Until that inventory is complete and the owner approves the width, existing paths remain unchanged; do not partially rename files or folders.

For a bulk tree migration, establish and record one deterministic depth-first pre-order before allocating numbers:

1. List the approved top-level roots in the owner-approved order.
2. Give each managed parent folder its number before numbering its contents.
3. Within a folder, process child folders in the approved stable sort order; recursively complete each child subtree before moving to the next sibling.
4. Number files in that folder in the approved stable sort order after its child-folder subtrees.
5. Continue the same sequence across every selected root. Never restart inside a folder, project or repository.

The descriptive part of a name preserves the owner's deliberate spelling, capitalization and underscore styling. Do not normalize stylized names merely to make them conventional. The numeric prefix is added without silently changing the descriptive stem.

**Protected-name exception:** An operating-system, application, runtime, dependency or repository-discovery path may retain its exact required name only when changing it would demonstrably break a dependency, tool, runtime, service or required discovery convention. Every exception must still appear in this one register with its assigned numeric identity, exact path, reason, dependency or consumer, evidence, and status PROTECTED_NAME_EXCEPTION. An assumption or preference alone is not sufficient. Do not apply the exception to unrelated user-created files or folders beside the protected item.

A deliberately excluded root is outside the migration scope only when the owner explicitly records that exclusion. Excluded roots are not scanned, renamed, committed or deleted by the migration tool.

## 4. Permanent identity

Once allocated, a number never changes and is never reused.

- Renaming or moving an item does not change its number.
- Adding or changing zero-padding is a display-format change only; it does not change the underlying numeric identity.
- Editing an item does not change its number.
- A new version that must coexist with its predecessor receives a new number.
- A deleted, superseded, withdrawn or abandoned number remains in the register.
- A mirrored copy uses the same number as the logical original.
- A duplicate is not silently treated as the original.

## 5. Allocation and change rule

This document contains the only number register. There is no separate numbering register.

Before creating, importing or admitting a managed item:

1. Read this document from the authoritative Git branch.
2. Check the register and confirm the next available number.
3. Reserve that number before using it.
4. Record the item's name, purpose, source, location and status.
5. Prefix its filename or folder name with that number, zero-padded to the currently approved common width, followed by one underscore.
6. Update the item and this register in the same controlled change.
7. Verify that no number is duplicated, skipped or reused.

Allocation must be serial. If two agents or processes could allocate at the same time, use a lock or one controlled reservation. If the register cannot be read or safely updated, do not guess; report **BLOCKED**.

A rename or structural migration must update affected paths and internal links in the same change. Preserve source content unless an authorised content change is intended. Never silently drop an item.

## 6. References and authority

Use the exact numbered filename for links. Use the short reference for concise prose. The number identifies the item; the short reference makes it recognisable.

A filename, number or short reference does not grant authority. Authority is stated in Item 2 and in the item itself.

Item 3 — `MSS-V1.0.1` remains the last approved baseline. Item 5 — `MSS-V2.0.0-DRAFT` remains a draft until formally ratified. Research, report templates and integration proposals are not competing specifications.

## 7. Storage and synchronisation

Numbering applies whether an item is stored in Git, another repository, a local folder, an approved archive or an external evidence library. If an item is not physically present in Git, this register must state its known location and status. Do not create a fake or empty file to imply missing evidence is present.

Storage and backup rules do not create a second numbering system. An item stored outside ordinary Git still remains identifiable in this register and must have an explicit preservation decision.

Every managed executable follows Item 14 — `OPS-GIT-EXEC`. The shared synchronisation controller is not yet implemented; automatic execution-time synchronisation must not be claimed until it exists and passes its acceptance tests.

## 8. Current register

This register covers every tracked item in the Axi0mPr1me `main` tree inspected for this migration, including folders. Item 12 is an external source image recorded for provenance; it is not currently present in the Git tree.

| Number | Short reference | Item | Canonical path or known location | Status |
|---:|---|---|---|---|
| 1 | UNR | Universal numbering and naming rule, including this register | `1_UNIVERSAL_NUMBERING_AND_NAMING_RULE__UNR.md` | ACTIVE |
| 2 | MAP | Document map and specification authority status | `2_DOCUMENT_MAP_AND_VERSION_STATUS__MAP.md` | ACTIVE |
| 3 | MSS-V1.0.1 | Master System Specification Version 1.0.1 — last approved build baseline | `3_OLD_MASTER_SYSTEM_SPECIFICATION_V1_0_1_LAST_APPROVED_BUILD_BASELINE__MSS_V1_0_1.md` | LAST APPROVED BASELINE |
| 4 | FND-V1.0.1 | Findings on Item 3 and reasons a successor was needed | `4_FINDINGS_ON_MASTER_SYSTEM_SPECIFICATION_V1_0_1__FND_V1_0_1.md` | HISTORICAL FINDINGS |
| 5 | MSS-V2.0.0-DRAFT | Master System Specification Version 2.0.0 — proposed successor | `5_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md` | DRAFT — NOT RATIFIED |
| 6 | FND-V2-DOMAIN | Version 2 domain, family and activation-matrix findings | `6_V2_DOMAIN_FAMILY_AND_ACTIVATION_MATRIX_FINDINGS__FND_V2_DOMAIN.md` | OPEN FINDINGS |
| 7 | REV-V2 | Comprehensive Version 2 specification, engineering and assurance review | `7_COMPREHENSIVE_V2_SPECIFICATION_AND_ENGINEERING_REVIEW__REV_V2.md` | REVIEW FINDINGS |
| 8 | EIR-V2 | External independent review brief and prompts | `8_EXTERNAL_INDEPENDENT_REVIEW_BRIEF_AND_PROMPTS__EIR_V2.md` | PREPARED — NOT SENT |
| 9 | IR-TEMPLATE | Independent review report template | `9_INDEPENDENT_REVIEW_REPORT_TEMPLATE__IR_TEMPLATE.md` | CANONICAL REPORT TEMPLATE |
| 10 | PROJECT-REVIEW | Review of what other Git projects were built to do | `10_OTHER_GIT_PROJECTS_REVIEW_PURPOSE_AND_CAPABILITIES__PROJECT_REVIEW.md` | INFORMATIVE RESEARCH |
| 11 | PROJECT-INTEGRATION | Unified project integration draft | `11_PROJECT_INTEGRATION_PROPOSAL_DRAFT_NOT_AUTHORITY__PROJECT_INTEGRATION.md` | PROPOSAL — NOT APPROVED |
| 12 | E01 | Original field-to-engine matrix source image | ChatGPT Library: `/Axi0mPr1me/archive/source-evidence/field_engine_matrix.png` | EXTERNAL — NOT IN THIS GIT TREE |
| 13 | E01-PROVENANCE | Source image provenance and availability record | `13_SOURCE_IMAGE_PROVENANCE_AND_AVAILABILITY_RECORD__E01_PROVENANCE.md` | PROVENANCE RECORD |
| 14 | OPS-GIT-EXEC | File Git execution and synchronisation procedure | `14_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC.md` | ACTIVE OPERATING RULE; CONTROLLER NOT YET IMPLEMENTED |
| 15 | TOOLS-DIR | Repository-side tools directory | `15_TOOLS/` | ACTIVE LOCATION |
| 16 | TOOLS-INFO | Tools location and purpose | `15_TOOLS/16_TOOLS_LOCATION_AND_PURPOSE__TOOLS.md` | OPERATING GUIDE |
| 17 | HISTORY-DIR | Historical documents archive | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/` | REFERENCE ONLY |
| 18 | MSS-V0.1.0 | Historical Master System Specification Version 0.1.0 | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/18_OLD_MASTER_SYSTEM_SPECIFICATION_V0_1_0.md` | HISTORICAL |
| 19 | MSS-V1.0.0 | Historical Master System Specification Version 1.0.0 | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/19_OLD_MASTER_SYSTEM_SPECIFICATION_V1_0_0_REPLACED_BY_V1_0_1.md` | SUPERSEDED |
| 20 | ARCH-ORIGINAL | Original Part 0–1 architecture draft | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/20_OLD_ARCHITECTURE_PART_0_TO_1_ORIGINAL_DRAFT.md` | HISTORICAL |
| 21 | ARCH-CORRECTED | Corrected Part 0–1 architecture draft | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/21_OLD_ARCHITECTURE_PART_0_TO_1_CORRECTED_DRAFT.md` | HISTORICAL |
| 22 | REVIEW-2026-12-20 | Historical Git correction review report | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/22_OLD_REVIEW_REPORT_2026_12_20.md` | HISTORICAL |
| 23 | REVIEW-S2 | Reviewer S2 Version 1.0.1 original draft | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/23_OLD_REVIEWER_S2_V1_0_1_ORIGINAL_DRAFT.md` | HISTORICAL |
| 24 | REVIEW-S4 | Reviewer S4 Version 1.0.1 revised draft | `17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/24_OLD_REVIEWER_S4_V1_0_1_REVISED_DRAFT.md` | HISTORICAL |

**Next number in this repository after this migration:** 025 (numeric value 25). Do not use it for the wider managed collection until the remaining repositories and local roots have been inventoried and reconciled into this same register. No separate counters are permitted.

**Fixed-width transition status:** The no-leading-zero restriction is withdrawn. Fixed-width zero-padding is now the required target format, with a minimum width of three digits. The final common width, full global order, protected-name exceptions and physical path renames are PENDING the complete Z-drive inventory and owner approval. Existing repository paths and links have not been renamed by this rule amendment. Keep the current paths intact until the coordinated migration plan is approved.

---

**Plain rule: one item, one number, one name, one registered location.**
