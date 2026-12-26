# AI entrypoint — PCO Integrity Suite

This file is a pointer, not a separate authority.

Before reading, creating or changing files on this branch:

1. Read the current `main` versions of Item 001 (registry), Item 002 (operating/Git rules) and Item 005 (MSSV) from the canonical repository. Record the exact main commit and blob SHAs actually read.
2. Read this branch's `054.00_PROJECT_REGISTER.json` and `README.md`.
3. Keep this branch's scope limited to project 054 (PCO Integrity Suite). Use branch-local item identities `54.1`, `54.2`, etc.; filenames use `054.01_PURPOSE.EXT`. These local numbers do not allocate main-level numbers.
4. If code is intended to implement PRIME architecture, use the exact owner-ratified MSSV identified by Item 001 together with Item 002 Section 19. For PRIME system/runtime work, Item 005 V2.0.0 is the operative ratified version; V2.1.0 remains unratified.
5. Do not infer this legacy/source project is already part of PRIME. Map and obtain owner approval before any such integration.
6. Use a separate task branch/PR for material changes; do not rewrite or force-push this canonical project branch. Do not remove the matching source folder from main until the separate cleanup PR has been reviewed and merged.
