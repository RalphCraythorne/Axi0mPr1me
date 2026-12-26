# GitHub Source Inventory

All counts below are Git tree entries (files plus directories), not file-only counts. They are inventory observations, not migration counts.

| Source repository | Observed tree entries | Destination / disposition |
|---|---:|---|
| `_1_0__P_R_I_M_E_` | 632 | `_10__P_R_I_M_E_/` — 4 files imported |
| `_1_0__P_R_I_M_E__3_9_` | 259 | `_10__P_R_I_M_E__39_/` — 4 files imported |
| `_A_C_T_I_O_N_` | 1,090 | `_A_C_T_I_O_N_/` — 5 files imported |
| `_M__2__M_` | 35 | `_M_2_M_/` — 5 files imported |
| `_P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_` | 32 | PCO destination — 5 files imported |
| `tRaXiOm` | 6,513 | Contains nested ACTION, FILES, project knowledge base and project sources including COG_ITEMS and PRECOG_DRME |
| `_C_U_R_N__W_O_R_K_B_E_N_C_H_` | 24,455 | Additional CURN/workbench source; not migrated |
| `curn-workbench` | 6,044 | Additional CURN/workbench source; not migrated |
| `CURN` | 2,137 | Additional CURN source; not migrated |
| `_C_U_R_N__D_I_S_C_O_V_E_R_Y__A_R_C_H_I_V_E_` | 11,758 | Archive source; not migrated |
| `_tRaXiOm` | 60 | Additional source; not migrated |
| `0about1` | 40 | Additional source; not migrated |
| `_A_B_0_U_T_` | 43 | Additional source; not migrated |
| `_F_I_L_E_S` | Empty repository | No files available in this repository |
| `_0_A_B_O_U_T_1_` | Empty repository | No files available in this repository |
| `_C_U_R_N_` | Empty repository | No files available in this repository |
| `MISC` | 1 | No substantive project tree found |
| `UNSORTED` | 1 | No substantive project tree found |

Other repositories were present in the 25-repository GitHub inventory and still require tree inspection. No repository is classified as NOT_FOUND solely because a separate repository is absent; nested project locations must be checked first.

## File-type consolidation

The source `tRaXiOm/_F_I_L_E_S_/` tree contains existing category folders including archive, checksum, JSONL and JSON collections. These must be reconciled with the agreed destination buckets; JSONL belongs under `_F_I_L_E_S_/json_files/`. Full migration and duplicate resolution remain pending.

## 2026-12-26 current disposition

The table above is an earlier inventory snapshot, not a current full source audit. CHG-038 makes one integrated PRIME application the destination and phase branches the only active implementation branches. No permanent component/project branch is to be created.

Theory sources are separately pinned in Item 044: CURN main commit `00230b807aa5a0120fa5c522d75b031f7db8ecba`, five CSV files, 79 raw rows / 78 distinct names. The source CSV bytes are not copied into Axi0mPr1me pending security/provenance/licence review.

The owner reports a Gitleaks 8.30.1 scan of approximately 1.15 GB returned 289 findings. Those findings are not yet classified and the redacted report remains local. Source migration remains SECURITY_REVIEW_BLOCKED until every finding is disposed, active credentials are rotated/revoked, and the full pushed Git history has been scanned.

The legacy 34-file import from seven sources and seven representative byte-equality checks remain PARTIAL; no full migration, duplicate resolution or original commit-history preservation is claimed.