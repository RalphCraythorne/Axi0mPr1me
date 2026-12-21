# TOOLS LOCATION AND PURPOSE

**Item number:** 016  
**Short reference:** `TOOLS-INFO`  
**Parent folder:** Unnumbered organisational container `TOOLS/`

## Purpose

This is the repository-side location for reusable, owner-managed tools associated with Axi0mPr1me.

| Side | Location |
|---|---|
| Local Windows tool root | `Z:\tools\` |
| Repository tool root | `TOOLS/\` |

The local `Z:\\tools\\` folder and repository Item 15 are intended to represent the same logical tools collection. When the local structure is migrated, both mirrored folder names and their managed contents must use the same registered numbers. Keep matching tool copies at the corresponding relative path and keep their bytes identical. A conflict is preserved and reported; neither side silently overwrites the other.

## Tool rules

- Use one clear responsibility per tool.
- Use descriptive numbered filenames under Item 1.
- Use Windows PowerShell 5.1 by default for PowerShell tools.
- Provide interactive numbered menus by default.
- Never store credentials, tokens or private keys in the repository.
- Every executable follows Item 14 — `OPS-GIT-EXEC`.
- Do not claim automatic two-way synchronisation until the shared controller is implemented and verified.

This file explains the location. Item 14 is the single operating procedure.
