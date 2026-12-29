# Axi0mPr1me agent entry instructions

**Owner:** Item 000  
**File identity:** 000.03 (fixed root path)

Before a repository change:
1. Read `000_PROJECT_FOUNDATION/000.02_START_HERE.md`.
2. Read the Item001 numbering/file/branch registers and the owning item register.
3. Read Item002 operating, Git, platform, file-header, PR and evidence rules.
4. Read exact applicable requirements in `003.01_MSSV_V2_0_0_RATIFIED.md`. `003.02` is unratified and non-operative.
5. Work only on the permanent branch of the owning item. Cross-item work is separated into owner-specific PRs.
6. Record the exact changed paths, source/base/head SHAs, blob SHAs, tests actually run and retained receipts.
7. Report unexecuted checks as NOT_TESTED; do not promote a failed, skipped or unrun check to PASS.

Rules:
- Final layout: 17 main items, 000–016, and 18 branches including main.
- Preserve every source branch until each file has an accepted/rejected disposition and the final owner-confirmed retirement report exists.
- Do not create `__init__.py`; use namespace packages and prove clean imports on Windows. Ubuntu: NOT_SUPPORTED by owner decision, not tested.
- Phase 2 source remains TEST_ONLY. Moving it does not promote it.
- Do not create parallel specifications, a separate project-history file or obsolete project folders.
- `005.01` is the only current WHY/history/change explanation record.
- A hash proves byte identity only; it does not prove authorship, authority, truth, review or qualification.
