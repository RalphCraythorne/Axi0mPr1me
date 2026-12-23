# 001_NUMBERING_AND_NAMING_STANDARD

**Item:** 001  
**Purpose:** Sole authority for permanent file numbers, names, paths and the complete repository register.  
**Effective revision:** 2026-12-22

## 1. One sequence

Every managed file has one three-digit number. Numbered files live at repository root unless a technical need is recorded here. Container folders do not receive numbers. Number 000 is reserved for project history; ordinary allocation starts at 001.

## 2. Filename format

Use NNN_PURPOSE_ACRONYM.EXT. For a file tied to a master specification, use NNN_PURPOSE_MSSVn.EXT.

Rules: exactly three digits; one underscore; clear purpose immediately after the number; uppercase words separated by underscores; acronym/version after the purpose; correct extension. The filename, document title, header and register must agree.

Examples:
- 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md
- 004_FINDINGS_PROMPTING_MSSV2.md
- 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
- 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1

## 3. Permanent identity

A number identifies one managed item. Do not reuse retired numbers by default. An owner may explicitly authorise a structural reallocation. If so, record the former identity and reason in Items 000 and 006, update every reference, preserve former content in Git history or a registered historical file, and update this register in the same change.

The owner explicitly authorised the 2026-12-22 reallocation recorded in Items 000 and 006. This is not standing permission for future reuse.

## 4. Allocation

Before creating a file:
1. Read this register from the target branch.
2. Read the actual Git tree.
3. Identify the next unallocated number.
4. Check retired, external and reserved identities.
5. Reserve the number.
6. Create the file with its complete header.
7. Update Items 000 and 006.
8. Update all references.
9. Validate names, paths and content.
10. Commit to a working branch, push and read back the remote commit and files.

Allocation is serial. If the register or Git state cannot be read, stop. Never guess.

## 5. Header

Every managed text/source file uses the header in Item 002. It must distinguish actual local path, actual Git path, intended path, source/origin, parent generator, child files, creation date and version. Use NOT_AVAILABLE or NOT_VERIFIED for unknown facts. Never invent a path or origin.

## 6. Complete register

| No. | Canonical filename / identity | Purpose | Status |
|---:|---|---|---|
| 000 | 000_PROJECT_HISTORY.md | History and reasons | ACTIVE |
| 001 | 001_NUMBERING_AND_NAMING_STANDARD.md | Sole register and naming rules | ACTIVE |
| 002 | 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md | Project file/script/local/Git rules | ACTIVE — NON-NEGOTIABLE |
| 003 | 003_MASTER_SYSTEM_SPECIFICATION_MSSV1.md | V1.0.1 predecessor | HISTORICAL |
| 004 | 004_FINDINGS_PROMPTING_MSSV2.md | Findings that prompted V2 | HISTORICAL RATIONALE |
| 005 | 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md | V2 system specification | V2.0.0 RATIFIED; V2.1.0 CANDIDATE |
| 006 | 006_CHANGE_AND_WHY_REGISTER.md | Change reasons and dispositions | ACTIVE |
| 007 | 007_INDEPENDENT_AI_REVIEW_INSTRUCTIONS.md | Reviewer instructions | ACTIVE |
| 008 | 008_INDEPENDENT_REVIEW_REGISTER.md | Review submissions and decisions | ACTIVE |
| 009 | 009_SYSTEM_COMPLETION_AND_CAPABILITY_ASSESSMENT.md | Deterministic assessment | ACTIVE |
| 010 | 010_OTHER_PROJECTS_REVIEW.md | Other-project research | INFORMATIVE |
| 011 | Retired | Former integration package | RETIRED — RESERVED |
| 012 | External source image | Field-to-engine matrix source | IN GIT — owner override 2026-12-23 (see evidence/item_012/) |
| 013 | 013_SOURCE_IMAGE_PROVENANCE.md | Item 012 provenance | ACTIVE |
| 014 | 014_EXECUTION_AND_GIT_PROCEDURE.md | Former operating procedure, merged into 002 | RETIRED |
| 015 | Retired | Former tools container identity | RETIRED |
| 016 | 016_TOOLS_LOCATION_AND_PURPOSE.md | Former tools guide, merged into 002 | RETIRED |
| 017 | Retired | Former history container identity | RETIRED |
| 018 | 018_MASTER_SYSTEM_SPECIFICATION_MSSV0.md | Historical V0 master | HISTORICAL |
| 019 | 019_MASTER_SYSTEM_SPECIFICATION_PREDECESSOR_MSSV1.md | Historical V1.0.0 master | HISTORICAL |
| 020 | 020_ARCHITECTURE_DRAFT_ORIGINAL.md | Original architecture draft | HISTORICAL |
| 021 | 021_ARCHITECTURE_DRAFT_CORRECTED.md | Corrected architecture draft | HISTORICAL |
| 022 | 022_GIT_CORRECTION_REVIEW_2026_12_20.md | Historical Git review | HISTORICAL |
| 023 | 023_INDEPENDENT_REVIEW_S2_MSSV1.md | Historical S2 source | HISTORICAL |
| 024 | 024_INDEPENDENT_REVIEW_S4_MSSV1.md | Historical S4 source | HISTORICAL |
| 025 | 025_TWO_WAY_GIT_SYNCHRONISATION_CONTROLLER.ps1 | Shared Git controller | PRESENT — NOT QUALIFIED |
| 026 | 026_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE001.md | Supplemental component test evidence SCE-001 | PRESENT — OWNER ACCEPTED AS COMPONENT-LEVEL EVIDENCE ONLY (2026-12-22); NOT QUALIFIED |
| 027 | 027_SUPPLEMENTAL_COMPONENT_TEST_EVIDENCE_SCE002.md | Supplemental component test evidence SCE-002 | PRESENT — COMPONENT-LEVEL EVIDENCE ONLY; NOT QUALIFIED |
| 028 | 028_SESSION_START_AND_STANDING_INSTRUCTIONS.md | Standing-instructions document | RESERVED — NOT CREATED; NO APPROVED FILE EXISTS (OWNER STATEMENT, 2026-12-23) |

**Next available number:** 029 (028 is reserved and not yet created). Recheck the register and complete Git tree before every allocation.

## 7. Flat repository

Keep numbered files at repository root so the repository sorts in numerical order. Use a folder only when a runtime or product architecture requires it and record the reason.

## 8. Register maintenance

Every register change must have a matching Item 000 history entry and Item 006 reason record in the same controlled change.

Branch-aware register check: before every allocation or identity change, inspect the target branch and every remote branch tip and recursive tree. Check branch-specific additions, removals, renames, reserved numbers and same-purpose candidates. A number or filename collision on any live or unresolved branch must be investigated before allocation. Record the branch and commit evidence and the disposition of relevant conflicts in Item 006. Do not treat an old branch's lower next-number value as current authority; the target branch's register governs allocation after branch conflicts are resolved. Never silently merge, cherry-pick, delete or discard branch content.


**End of Item 001.**
