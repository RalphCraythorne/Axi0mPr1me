# PRIME repository AI entrypoint

This file is a discovery pointer, not a numbered authority and not a separate rule source.

Before changing any project, read the current main-branch versions of:
1. 001_NUMBERING_AND_NAMING_STANDARD.md — sole main register, project branch identities and branch-local numbering.
2. 002_PROJECT_INSTRUCTIONS_AND_GIT_RULES.md — operating authority, including mandatory Section 19.
3. The exact applicable owner-approved MSSV identified by Item 001. For PRIME system/runtime code, Item 005 MSSV V2.0.0 is the last owner-ratified authority. V2.1.0 remains unratified.

For every code task, Section 19 of Item 002 is mandatory. Extract the applicable MSSV requirements before writing code. Map requirements to component responsibilities, exact files/functions, tests, verification evidence and approval. Every created or materially modified code file must identify the exact MSSV version/status and requirement references in its syntax-safe header. The active change manifest must carry the MSSV traceability object. CI checks the structural trace; code review checks semantic conformance.

If the applicable MSSV is missing, unreadable, stale, unratified, ambiguous or contradictory, stop the affected implementation. Do not invent architecture, use a candidate as ratified, add or alter engines/fields/modes/behaviour without approval, or change the MSSV to justify code already written.

For projects 050–056, use the matching permanent project branch recorded in Item 001 and its NNN.00 local register. Branch-local NNN.NN identities do not allocate new main-level numbers. Read the branch's AGENTS.md and README.md as navigation aids, then load the current main authorities above. These pointer files do not override the numbered authorities.

Do not merge to main, delete source folders, delete branches or change protection settings without the specific owner approval required by Item 002.
