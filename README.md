# DRME Workbench

**Main-level project identity:** 056
**Canonical branch:** `project/drme-workbench`
**Branch register:** `056.00_PROJECT_REGISTER.json`
**Status:** source-lineage branch; no PRIME integration or production qualification is implied.

## Purpose and boundary

DRME Workbench reconstruction source. Provenance marks it as a new reconstruction, not recovered original source and not byte-identical to the unavailable original.

This branch contains only the numbered source files for this project lineage, this project README, its branch-local register and its AI-entrypoint pointer. The original source paths and original Git blob SHAs are recorded in the branch register. The numbered source entries reuse the original Git blobs without editing their contents.

## Governance references on main

- [Item 001 — sole project/file/branch/evidence register](https://github.com/RalphCraythorne/Axi0mPr1me/blob/main/001_NUMBERING_AND_NAMING_STANDARD.md)
- [Item 002 — project instructions and Git rules](https://github.com/RalphCraythorne/Axi0mPr1me/blob/main/002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md)
- [Item 005 — PRIME MSSV2](https://github.com/RalphCraythorne/Axi0mPr1me/blob/main/005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md)

The references point to `main`; each task must record the exact main commit/blob versions actually read. For PRIME runtime implementation, MSSV V2.0.0 is owner-ratified and V2.1.0 remains an unratified candidate. This source branch does not automatically become part of the PRIME runtime.

## Numbered contents

- `056.01_PROVENANCE.json` — source `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/PROVENANCE.json`; original blob `12036d633c785e27f14844ec14304313a4946871`.
- `056.02_SOURCE_README.md` — source `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/README.md`; original blob `b457eebca33b098db26db6dd1d2b37aee6ab0f31`.
- `056.03_TEST_RESULTS.txt` — source `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/TEST_RESULTS.txt`; original blob `84d73b967475bb12a7fa735f876d7f793fbfe486`.
- `056.04_PYPROJECT.toml` — source `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/pyproject.toml`; original blob `825855cf431defede5850f480ea1c47e49277be5`.
- `056.05_TEST_WORKBENCH.py` — source `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/tests/test_workbench.py`; original blob `cfb616f5ddacb966046e3985e71847d9374ea85d`.
- `056.06_WORKBENCH_CLI.py` — source `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/workbench/cli.py`; original blob `cf7864bc2153d0ca39715d2691967910182bbf8c`.
- `056.07_WORKBENCH_CORE.py` — source `_D_R_M_E__W_O_R_K_B_E_N_C_H_/CURN_UNIFIED_WORKBENCH_V1_3_RECONSTRUCTION/workbench/core.py`; original blob `60cb28649fb4661d2cc563a8cf5fccd43570ded1`.

## Migration status

The corresponding numbered source folder remains in `main` until a separate cleanup commit and pull request are prepared after this branch's tree and every file/blob have been read back and verified. Do not remove the main copy before that verification.
