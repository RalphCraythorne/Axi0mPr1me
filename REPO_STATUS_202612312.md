# SPLIT 004 — repository status versus local test package

Checked against GitHub branch/PR metadata on 31 December 2026.

## Repository state

| Artefact | Repository state | Evidence |
|---|---|---|
| `009.47_POS04_SPLIT_SPL_CONTRACT.md` | Present on Item009 branch `item/009-semantic-tester`; proposed, not ratified | PR #225 head `87903317c9ec516265572a5c0e8aab161d40943d`; Git blob `760e775399f31c6e31aaa971ae21834ad0c8baa3` |
| `007.13_POS04_SPLIT_SPL.py` | File ID reserved; implementation not included in Item007 PR | PR #216 Item001 register status `RESERVED_PENDING_ITEM007_PR`; PR #224 says no engine implementation modules are included |
| `009.86_POS04_SPLIT_SPL_TEST.py` | File ID reserved; test not included in Item009 PR | PR #216 Item001 register status `RESERVED_PENDING_ITEM009_PR`; PR #225 change manifest says test not created |

PR #224 (Item007) and PR #225 (Item009) are both OPEN / DRAFT and unmerged. PR #224 contains the 39-engine register/plan changes but zero implementation code files. PR #225 contains the Item009 contracts, project register and change-control material; its description explicitly lists the SPLIT implementation and test as `PLANNED_NOT_CREATED`.

The contract itself also records `implementation NOT_CREATED; test NOT_CREATED; runtime NOT_TESTED` in its source header and lists both files as `PLANNED_NOT_CREATED` in its disposition table. Its §13 says test 009.86 has not been created or executed. This is the repository/contract snapshot status, not the status of separate local TEST_ONLY candidates.

## Local package supplied here

This ZIP includes local TEST_ONLY candidate copies of `007.13` and `009.86`, together with their exact RECEIVE/REGISTER/CONVERT dependencies and regression tests. The test module is **not** represented as committed, merged, or registered in the repository. It was run only from this isolated package in the current execution environment.

The local candidate files do not alter Git, PR #224, PR #225, Item001's reservations, or the Item009 project register. No repository operation was performed.

## Links

- Item007 PR #224: https://github.com/RalphCraythorne/Axi0mPr1me/pull/224
- Item009 PR #225: https://github.com/RalphCraythorne/Axi0mPr1me/pull/225
- Item001 reservation PR #216: https://github.com/RalphCraythorne/Axi0mPr1me/pull/216
- Pinned contract file: https://github.com/RalphCraythorne/Axi0mPr1me/blob/87903317c9ec516265572a5c0e8aab161d40943d/009_SEMANTIC_TESTER/contracts/009.47_POS04_SPLIT_SPL_CONTRACT.md
