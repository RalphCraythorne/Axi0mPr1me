# Universal Number Register — All Items and Next Available Number

**Document number:** 08  
**Short reference:** UNR  
**Purpose:** Single authoritative list for allocating one continuous number across the managed Axi0mPr1me and project collection.  
**Rule:** See [7 — Universal Sequential Numbering Rule (USN)](7_UNIVERSAL_SEQUENTIAL_NUMBERING_RULE__ONE_NUMBER_IN_ORDER_FOR_EVERY_ITEM__USN.md).  
**Current sequence status:** INITIAL BASELINE — PARTIAL INVENTORY  
**Next available number:** 9

---

## 1. Number allocation

Use the next available number only after checking and updating this register on the authoritative Git branch. Never reuse an issued number.

The sequence is global across repositories, folders and item types. Do not maintain per-repository or per-folder counters.

## 2. Registered items

| Number | Short reference | Item | Current canonical path | Status |
|---:|---|---|---|---|
| 1 | MSS-V1.0.1 | Master System Specification Version 1.0.1 — last approved build baseline | `archive/predecessors/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_1.md` | REGISTERED — HISTORICAL APPROVED BASELINE |
| 2 | FND-MSS-V1.0.1 | Findings on the Version 1.0.1 master specification | `specification-history/02_Axi0mPr1me_MASTER_SPECIFICATION_FINDINGS_PROMOTING_TO_V2.md` | REGISTERED |
| 3 | MSS-V2.0.0-DRAFT | Master System Specification Version 2.0.0 — proposed successor | `Axi0mPr1me_MASTER_SPECIFICATION.md` | REGISTERED — DRAFT, NOT RATIFIED |
| 4 | FND-MSS-V2-DOMAIN | Version 2 domain, family and activation findings | `specification-history/04_Axi0mPr1me_MASTER_SPECIFICATION_v2_FINDINGS.md` | REGISTERED |
| 5 | REV-MSS-V2 | Comprehensive Version 2 engineering and assurance review | `specification-history/05_Axi0mPr1me_MASTER_SPECIFICATION_v2_COMPREHENSIVE_REVIEW_FINDINGS.md` | REGISTERED |
| 6 | IREV-MSS-V2 | Independent external review brief and prompts | `specification-history/06_Axi0mPr1me_V2_EXTERNAL_INDEPENDENT_AI_REVIEW_BRIEF.md` | REGISTERED — NOT YET SENT |
| 7 | USN | Universal Sequential Numbering Rule — one continuous number for every managed item | `7_UNIVERSAL_SEQUENTIAL_NUMBERING_RULE__ONE_NUMBER_IN_ORDER_FOR_EVERY_ITEM__USN.md` | REGISTERED — ACTIVE |
| 8 | UNR | Universal Number Register — this register | `8_UNIVERSAL_NUMBER_REGISTER__ALL_ITEMS_AND_NEXT_AVAILABLE_NUMBER__UNR.md` | REGISTERED — ACTIVE |

## 3. Initial inventory boundary

This is the starting register for the numbered Axi0mPr1me document sequence. Other files, folders, evidence, project-review artefacts, tool files, historical records and repositories already present in GitHub or the local operating structure have not yet all been assigned numbers.

They must be inventoried and assigned sequential numbers in a controlled migration. Do not interpret an unnumbered legacy path as permission to reuse an existing number. The next new assignment remains number 9 unless a controlled migration first registers intervening legacy items.

The six numbered technical documents retain their existing logical sequence and are now recorded as items 1–6. Their filenames and repository locations will be changed only as part of the controlled naming migration, with old-to-new paths and content hashes recorded.

## 4. Register update format

For every next item, append one row containing:

- number;
- short reference, where useful;
- descriptive item name;
- current canonical path or location;
- source/provenance;
- status;
- related item numbers, where applicable;
- original path when migrated or renamed;
- content SHA-256 for files where byte hashing applies.

Update the next available number in this document in the same change that registers the new item. The register itself is numbered 8 and keeps that number permanently.

---

**End of Universal Number Register.**
