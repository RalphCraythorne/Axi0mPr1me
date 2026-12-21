# 2_DOCUMENT_MAP_AND_VERSION_STATUS__MAP

**Item number:** 2  
**Short reference:** `MAP`  
**Purpose:** One starting point for the repository, reading order and specification authority.

## 1. Start here

Read Item 1 — `UNR` first. It defines the only numbering and naming rule and contains the only number register.

Use this page to find the source documents and understand their authority. Every managed file and folder has its own number. The number is the permanent reference; the short reference is a readable alias.

## 2. Which specification is approved?

| Item | Specification | Authority |
|---:|---|---|
| 3 — `MSS-V1.0.1` | Master System Specification Version 1.0.1 | **Last approved and ratified build baseline.** |
| 5 — `MSS-V2.0.0-DRAFT` | Master System Specification Version 2.0.0 | **Draft only. Not ratified. Not implementation-qualified.** |

Item 5 is the proposed successor to Item 3. It does not replace Item 3 until a separate formal ratification decision is recorded.

## 3. Main reading sequence

| Item | Document | What it contains |
|---:|---|---|
| 1 | [Universal numbering and naming rule — UNR](1_UNIVERSAL_NUMBERING_AND_NAMING_RULE__UNR.md) | One rule and the complete number register. |
| 2 | This document — MAP | Reading route and authority status. |
| 3 | [MSS-V1.0.1](3_OLD_MASTER_SYSTEM_SPECIFICATION_V1_0_1_LAST_APPROVED_BUILD_BASELINE__MSS_V1_0_1.md) | The last approved predecessor build baseline. |
| 4 | [FND-V1.0.1](4_FINDINGS_ON_MASTER_SYSTEM_SPECIFICATION_V1_0_1__FND_V1_0_1.md) | Why a successor specification was needed. |
| 5 | [MSS-V2.0.0-DRAFT](5_DRAFT_MASTER_SYSTEM_SPECIFICATION_V2_0_0_PROPOSED_SUCCESSOR__MSS_V2_0_0_DRAFT.md) | Proposed Version 2 successor and primary technical review target. |
| 6 | [FND-V2-DOMAIN](6_V2_DOMAIN_FAMILY_AND_ACTIVATION_MATRIX_FINDINGS__FND_V2_DOMAIN.md) | Domain, family, ontology and activation-matrix findings. |
| 7 | [REV-V2](7_COMPREHENSIVE_V2_SPECIFICATION_AND_ENGINEERING_REVIEW__REV_V2.md) | Consolidated engineering, specification and assurance findings. |
| 8 | [EIR-V2](8_EXTERNAL_INDEPENDENT_REVIEW_BRIEF_AND_PROMPTS__EIR_V2.md) | Instructions and prompts for two independent reviewers; not yet sent. |
| 9 | [IR-TEMPLATE](9_INDEPENDENT_REVIEW_REPORT_TEMPLATE__IR_TEMPLATE.md) | The one required format for independent review reports. |

This ordered source set replaces the former duplicated consolidated master package. Use the source documents above rather than maintaining a second embedded copy that can drift.

## 4. Research and proposals

- [Item 10 — PROJECT-REVIEW](10_OTHER_GIT_PROJECTS_REVIEW_PURPOSE_AND_CAPABILITIES__PROJECT_REVIEW.md) explains what the other Git projects were intended to build.
- [Item 11 — PROJECT-INTEGRATION](11_PROJECT_INTEGRATION_PROPOSAL_DRAFT_NOT_AUTHORITY__PROJECT_INTEGRATION.md) is a proposed integration draft. It is not approved and does not change Item 5.

## 5. Evidence

- Item 12 — `E01` is the original 2048 × 716 field-to-engine matrix source image. It is recorded as held in the ChatGPT Library, but is not currently present in this Git repository.
- [Item 13 — E01-PROVENANCE](13_SOURCE_IMAGE_PROVENANCE_AND_AVAILABILITY_RECORD__E01_PROVENANCE.md) records its identity, hash and evidence limitations. A hash is an identity check, not proof of authority or correctness.

The source image is a field-to-engine eligibility design reference. It is not the production domain activation matrix and does not prove runtime qualification.

## 6. Operating instructions

- [Item 14 — OPS-GIT-EXEC](14_FILE_GIT_EXECUTION_AND_SYNCHRONISATION_PROCEDURE__OPS_GIT_EXEC.md) is the single operating procedure for executable creation, execution and Git synchronisation.
- [Item 15 — TOOLS-DIR](15_TOOLS/) is the repository-side location for managed tools. [Item 16 — TOOLS-INFO](15_TOOLS/16_TOOLS_LOCATION_AND_PURPOSE__TOOLS.md) explains the local/repository locations.
- [Item 17 — HISTORY-DIR](17_OLD_HISTORICAL_DOCUMENTS_REFERENCE_ONLY_NOT_CURRENT_AUTHORITY/) contains old specifications and review records for provenance only.

## 7. Rules that prevent confusion

1. Item 3 is the last approved specification. Item 5 is a draft successor.
2. Item 9 is the only independent review report template. Item 8 tells reviewers what to investigate.
3. Item 11 is a proposal, not an approved modification of Item 5.
4. Items 18–24 are historical records, not current authorities.
5. Item 12 is not in this Git tree. Item 13 documents its provenance; neither implies that the image has been uploaded to GitHub.
6. Item 1 is the only numbering rule and number register. There is no second register.
7. There is no second consolidated master package. The numbered source documents are the reading set.

## 8. Migration status

The numbered migration covers all tracked entries in the Axi0mPr1me `main` tree inspected for this change, including its folders. The approved Item 3 and historical source documents are retained byte-for-byte; Version 2 and operating documents receive updated item references and repository links.

The wider local drive and other Git repositories have not yet been migrated. Do not claim that the entire operating structure is numbered or synchronised until that separate inventory and reconciliation is complete.

**Fixed-width numbering transition:** Item 1 now permits and requires one global fixed-width, zero-padded numeric format (minimum three digits). The final digit width, complete Z-drive ordering and protected-name exceptions remain pending a full read-only inventory and owner approval. Existing paths are not to be partially renamed before that plan is approved.

---

**Start with Item 1. Use this page to navigate.**
