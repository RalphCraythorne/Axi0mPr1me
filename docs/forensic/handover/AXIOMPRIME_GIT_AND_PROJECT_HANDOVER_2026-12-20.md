# Axi0mPr1me / Git / tRaXiOm — conversation handover

**Handover date:** 20 December 2026  
**Timezone:** Europe/Amsterdam  
**Purpose:** Preserve the working context, decisions, known repository state, evidence, uncertainties, and next safe steps for another assistant or operator.

## 1. Scope and provenance of this handover

This is a consolidated handover from the conversation context and retained project summaries available to the assistant. It is **not a verbatim export of every historical chat message**, and it does not include hidden internal reasoning. Where the raw earlier transcript or local files are not available, that limitation is stated rather than filled with guesses.

The assistant has **not** accessed the user's `Z:\` filesystem, run Git commands on the user's machine, fetched repositories, or changed any local or remote repository. All local Git evidence below was pasted by the user from PowerShell sessions.

## 2. Operator instructions and safety constraints

1. Treat the user's existing files, folders, moves, branches, commits, and repository states as intentional unless the user asks for an action.
2. Do not delete, overwrite, move, reset, clean, rebase, merge, stage, commit, push, fetch, or sync anything without a clear, specific instruction.
3. The user explicitly clarified: **they moved the old `tRaXiOm` folder**. Its absence from the former path is expected and must not be described as deletion or as evidence of a failed operation. Do not recommend moving it again.
4. For forensic work, preserve first; inspect second; propose changes only after the evidence is reviewed.
5. The user wants verified facts kept separate from claims and hypotheses. Use evidence statuses carefully: `PASS`, `NOT_TESTED`, `FAILED`, `UNKNOWN`, `NOT_AVAILABLE`, `NOT_PROVED`, `CONFLICT`, `PARTIAL`.
6. A hash proves byte/object identity only. A successful command exit code does not prove end-to-end correctness. An AST parse does not prove runtime behaviour. A self-test proves only the tested cases.
7. The user prefers numbered replies, direct and concise wording, runnable PowerShell, exact paths and commands, evidence reports even after failures, and no overwrites. Prefer PowerShell 5.1-compatible syntax unless newer PowerShell is necessary.
8. The user has limited free space on `C:`; prefer `Z:` for project files, tools, models, and reports.
9. Current product naming decision retained in prior context: **Axi0mPr1me**. `_A_C_T_I_O_N_` is a collection of 30 workstreams, not the product name. Do not relabel the product `tRaXiOm` or `PRIME` unless the user changes that decision.

## 3. Most recent local Git sync event — user's console evidence

A first attempt to paste a PowerShell script failed because `else` clauses were not accepted as part of the submitted line-by-line input. The assistant initially concluded nothing had run. That conclusion was later corrected by the user: a **second paste did execute the sync logic**. A later `finally` block then failed with:

```text
finally: The term 'finally' is not recognized ...
```

This means the final reporting block did not complete. The `ReportPath` printed afterwards referred to an earlier report whose `Results` collection was empty; it is **not** a reliable final report for the later sync run.

The second run's in-memory `$Results` output, pasted by the user, reported:

| Repository | Reported status | Reported detail |
|---|---|---|
| `_1_0__P_R_I_M_E_` | `FETCH_FAILED` | `fatal: mismatched algorithms: client sha1; server sha256` |
| `_1_0__P_R_I_M_E__3_9_` | `HASH_FORMAT_REVIEW` | `sha256` |
| `_A_B_0_U_T_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_A_C_T_I_O_N_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_A_x_i_0_m__P_r_1_m_e_` | `PARTIAL` | `main : DIVERGED; no force push attempted` |
| `_C_U_R_N_` | `NO_COMMIT` | No existing HEAD commit |
| `_C_U_R_N__D_I_S_C_O_V_E_R_Y__A_R_C_H_I_V_E_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_C_U_R_N__S_E_C_U_R_E__V_A_U_L_T_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_C_U_R_N__W_O_R_K_B_E_N_C_H_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_D_I_F_F_S_C_O_P_E_` | `NO_ORIGIN` | No such remote `origin` |
| `_M__2__M_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_P_R_I_M_E_` | `NO_ORIGIN` | No such remote `origin` |
| `_R_T_D__T_U_T_0_R_1_A_L_` | `SYNC_VERIFIED` | All local branches match origin after fetch; tag push accepted |
| `_T_R_A_X__U_N_I__R_E_V_I_E_W_` | `NO_ORIGIN` | No such remote `origin` |
| `_T_R_A_X__W_B_E_N_C_H_` | `NO_ORIGIN` | No such remote `origin` |
| `_T_R_A_X_I_O_M__T_E_S_T__C_O_N_S_O_L_E_` | `NO_ORIGIN` | No such remote `origin` |
| `_T_R_A_X_I_O_M__T_P_R_` | `NO_ORIGIN` | No such remote `origin` |
| `.TRAXIOM_SYNC` | `NOT_A_REPOSITORY` | No `.git` metadata |

The script printed `SYNC VERIFIED: 8`, `PARTIAL: 1`, `RATE LIMIT STOP: False`.

**Evidence interpretation:** these are outcomes reported by the script in the user's console, not independently verified remote states. The eight successful results indicate the script believed all local branches matched their origin after fetch and that tag pushes were accepted. They do not, on their own, prove that all files were safe, that no credentials were committed, or that all refs were reconciled correctly. The sync script reportedly used `git add -A`; this could stage and commit untracked material. Treat the secure-vault push as requiring a separate content/security review.

## 4. Axi0mPr1me local repository — exact evidence pasted by user

**Local repository path:**

```text
Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\_A_x_i_0_m__P_r_1_m_e_
```

### 4.1 Local vs cached remote state

Latest exact values shown by the user:

| Item | Value |
|---|---|
| Local `HEAD` | `348e4c624b6bd89b61e5b6272a2f684378d2fe23` |
| Cached `origin/main` | `6f764a1e643eefc5295d864fc0aaba6df2e57a60` |
| `origin/docs/axiompr1me-source-integration-20261220` | `910c0c68bfbf6ffefd09fc5de646f2879ff813c6` |
| Local branch | `main` |
| Ahead/behind | `+1 -6` |

The porcelain-v2 status showed:

```text
# branch.oid 348e4c624b6bd89b61e5b6272a2f684378d2fe23
# branch.head main
# branch.upstream origin/main
# branch.ab +1 -6
```

At that point there were no ordinary working-tree status entries in the output. The earlier untracked files had become part of the local commit described below.

### 4.2 Local-only commit created by sync

Commit:

```text
348e4c624b6bd89b61e5b6272a2f684378d2fe23
Sync local changes 2026-12-20 12:42:39
Author/committer date: 2026-12-20 12:42:39 +0200
```

The pasted `git show --stat --summary HEAD` reported **30 files changed, 3,377 insertions**. It committed:

- `Axi0mPr1me_MASTER_SPECIFICATION.md` (1,765 lines)
- `GIT_GLOBAL_READONLY_INVENTORY.ps1` (672 lines)
- the entire `.git_sha256_unpushed_20261220_075629/` directory, including a separate Git-directory-like set of `HEAD`, `config`, `index`, hooks, logs, refs and object files.

This commit is local-only in the evidence supplied: the sync result for Axi0mPr1me was `PARTIAL`, with `main : DIVERGED; no force push attempted`. Do not push this commit or merge/reset/rebase it without reviewing its contents and intended handling.

The `.git_sha256_unpushed_20261220_075629/` folder should be treated as evidence. Do not delete it or modify it during the audit.

### 4.3 Local v1.0.0 document identity

The local specification file was 144,500 bytes. Git reported:

```text
Local file blob: 0d65eca6c3be04d53be99b9fd172f5d3ad338344
origin/main archive/superseded/Axi0mPr1me_MASTER_SPECIFICATION_v1_0_0.md:
                 0d65eca6c3be04d53be99b9fd172f5d3ad338344
Archived size:   144500 bytes
```

This is a **PASS for Git blob identity**: the local file is byte-identical to the v1.0.0 document archived on cached `origin/main`.

The current root file on cached `origin/main` (v1.0.1) has a different blob:

```text
6dfcf5f8f12cc4c2b574f7862d7873f23e227153
```

The v1.0.1 root header displayed by `git show origin/main:Axi0mPr1me_MASTER_SPECIFICATION.md` states:

```text
Specification version: 1.0.1
Status: OWNER-RATIFIED MAINTENANCE REVISION 1.0.1 — FINAL BUILD BASELINE; PRODUCTION AND RELEASE REMAIN GATED BY §22
Implementation status: NOT ASSESSED.
```

The archive comparison was conclusive. A separate attempt to export the v1.0.1 blob to `Z:\_Z_DRIVE_FORENSIC_SEARCH\...` failed because that destination path did not exist. No file was created by that attempt.

### 4.4 Relevant main history

The local `git log --left-right --decorate --oneline origin/main...HEAD` output showed:

```text
> 348e4c6 (HEAD -> main) Sync local changes 2026-12-20 12:42:39
< 6f764a1 (origin/main, origin/HEAD) Publish Axi0mPr1me master specification v1.0.1
< 36aa3c4 (origin/spec/v1.0.1-maintenance-corrections-20261220) Apply Axi0mPr1me v1.0.1 maintenance corrections
< 3f4485e Ratify Axi0mPr1me master specification v1.0.0
< 75e0eb4 (origin/spec/v1.0.0-owner-ratified-20261220) Ratify Axi0mPr1me master specification v1.0.0
< c4f841f (origin/spec/v0.1.0-build-baseline-20261220) Resolve held-claim execution and aggregation rules
< a96205b Add Axi0mPr1me v0.1.0 master system build specification
```

Other known commit identifiers:

- v1.0.0 merge on `main`: `3f4485ed39c381bf96f112d0dee4771d00b0439a`
- v1.0.0 published root spec blob: `0d65eca6c3be04d53be99b9fd172f5d3ad338344`
- v1.0.1 `main` merge/head: `6f764a1e643eefc5295d864fc0aaba6df2e57a60`
- v1.0.1 root spec blob: `6dfcf5f8f12cc4c2b574f7862d7873f23e227153`
- PR #3 candidate branch: `docs/axiompr1me-source-integration-20261220`
- branch head as last seen: `910c0c68bfbf6ffefd09fc5de646f2879ff813c6`

These are local/cached-ref observations at the time of the console output. No fetch was performed in the forensic session described here, so cached remote-tracking refs may now be stale.

## 5. Axi0mPr1me specification and ratification history

1. The user explicitly instructed ChatGPT to finish the master specification, upload it to GitHub, replace prior material, and “make it ratified” and finalized. That instruction is preserved in prior conversation context.
2. ChatGPT treated the delegated instruction as authority to produce and publish v1.0.0 and later v1.0.1 with owner-ratified labels.
3. That establishes delegated user instruction to the assistant. It does **not** establish that the user personally authored every word or reviewed every paragraph of the final content.
4. The user also wanted two AIs to review the same final text and independently agree. The conversation does not establish that independent peer-AI agreement occurred. One responding AI explicitly said it was Perplexity, not Gemini, and made no agreement claim.
5. Current `main` as last observed identifies v1.0.1 as the published owner-ratified maintenance revision. Its implementation status is `NOT ASSESSED`; production/release remain gated by §22.
6. v1.0.2 is a documentation review candidate in PR #3, not ratified and not merged to `main` in the last known state.
7. The assistant should not retroactively rewrite history, relabel releases, or alter the GitHub repository unless the user directs that action. Approval-history wording needs a carefully documented clarification, not an unsanctioned history rewrite.

## 6. PR #3 / v1.0.2 candidate — last known state

PR #3: `https://github.com/RalphCraythorne/Axi0mPr1me/pull/3`  
Branch: `docs/axiompr1me-source-integration-20261220`  
Last known branch head: `910c0c68bfbf6ffefd09fc5de646f2879ff813c6`.

Candidate files included:

- `docs/README.md`
- `docs/SOURCE_INTEGRATION_REVIEW.md`
- `docs/SEMANTIC_INTERPRETATION_AND_EVIDENCE_ADJUDICATION.md`
- `docs/WORKSTREAM_INTEGRATION_REGISTER.md`
- `docs/CANONICAL_ENGINE_CANDIDATE_BINDINGS.csv`
- `docs/SOURCE_REPOSITORY_REGISTER.csv`
- candidate v1.0.2 root spec and archive copy of v1.0.1, as described in the PR review context.

The candidate added §24 cross-repository source integration, §25 semantic interpretation/evidence adjudication, Phase 7 Stage A and Phase 8 Stage B, §18.8 acceptance criteria, and source-evidence appendices. Its 39-entry crosswalk had unique canonical engine IDs and step numbers, all designated `STATIC_CANDIDATE_NOT_AXIOM_TESTED`. The workstream register listed all 30 ACTION workstreams. The review was targeted, not exhaustive; uninspected archives remained `NOT_REVIEWED`.

The PR description said it was documentation-only, that v1.0.1 remained the active owner-ratified release until owner approval/merge, and that no software implementation or test qualification had been performed by that PR. Candidate status must be rechecked before relying on it today.

## 7. Root folder inventory reported by user

User-provided scan totals:

- **Total:** 67.989 GB (0.066 TB)
- **Scan errors:** 0
- The console said the scan was read-only and no files were modified.

Largest directories reported:

| Folder | Size | Files |
|---|---:|---:|
| `_T_R_A_X_I_O_M_` | 56.57 GB | 160,396 |
| `_0_A_B_0_U_T_1_` | 5.59 GB | 14,659 |
| `_C_U_R_N_` | 4.44 GB | 37,855 |
| `_C_U_R_N__W_O_R_K_B_E_N_C_H_` | 0.67 GB | 25,429 |
| `_1_0__P_R_I_M_E_` | 0.51 GB | 2,575 |
| `_C_U_R_N__D_I_S_C_O_V_E_R_Y__A_R_C_H_I_V_E_` | 0.15 GB | 13,694 |
| `_A_C_T_I_O_N_` | 0.04 GB | 1,999 |
| `_P_R_I_M_E_` | 0.01 GB | 1,327 |
| `.TRAXIOM_SYNC` | 0.01 GB | 46 |
| `_1_0__P_R_I_M_E__3_9_` | 0.00 GB | 595 |
| `_T_R_A_X__U_N_I__R_E_V_I_E_W_` | 0.00 GB | 392 |
| `_T_R_A_X_I_O_M__T_P_R_` | 0.00 GB | 69 |
| `_A_x_i_0_m__P_r_1_m_e_` | 0.00 GB | 126 |
| `_M__2__M_` | 0.00 GB | 97 |
| `_C_U_R_N__S_E_C_U_R_E__V_A_U_L_T_` | 0.00 GB | 141 |
| `_T_R_A_X__W_B_E_N_C_H_` | 0.00 GB | 86 |
| `_D_I_F_F_S_C_O_P_E_` | 0.00 GB | 149 |
| `_P_C_O__I_N_T_E_G_R_I_T_Y__S_U_I_T_E_` | 0.00 GB | 71 |
| `_A_B_0_U_T_` | 0.00 GB | 110 |
| `_T_R_A_X_I_O_M__T_E_S_T__C_O_N_S_O_L_E_` | 0.00 GB | 46 |
| `_R_T_D__T_U_T_0_R_1_A_L_` | 0.00 GB | 65 |
| `Axi0mPr1me_READING_COPY.md` | 0.00 GB | 1 |

The user separately checked former path `Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\tRaXiOm`; `Test-Path` returned `False`. The user then explicitly clarified that this folder had been **moved**. Current `_T_R_A_X_I_O_M_` is a large directory in the same root inventory, but a content-identity comparison is required before asserting it is the exact move destination.

## 8. Cross-repository source review — retained findings

The following are targeted findings from previous project work. They are **not a fresh scan** and should be revalidated against current refs and files before implementation decisions.

### 8.1 PRIME / 10-PRIME / 39-engine work

- `RalphCraythorne/_1_0__P_R_I_M_E_`: described as 10-PRIME master; lineage 10 primary plus 39 subordinate components (49 coordinated components); AB0UT Pro had 40 implementation directories. This is distinct from the 39-engine Axi0m model.
- `RalphCraythorne/_1_0__P_R_I_M_E__3_9_`: 10-PRIME-39. Main commit last known `8b194457e9c9490051bfd49d0d757320cb4fafb17c4865d039c5b3825e2076e9`. Reported 39 canonical identities and 68 implementation classes, with static 39-to-68 mapping; main runtime not fully qualified.
- A process-safe storage branch `work/global/git-wide-improvement-20261218`, commit `8cad6134738c6ee0de52b4fa2b4f8364feaf98684a2caccd3e7dd410c9bbba4a`, had Actions run `50265364348`: nine successful OS/Python jobs (Ubuntu, Windows, macOS × Python 3.11, 3.12, 3.13); existing suite 203 tests with one skipped plus 10 new process-safe storage tests each environment. Strong storage candidate, but cross-store atomicity remained `NOT_PROVED`.
- 10-PRIME-39 qualification branch `work/10prime39/08-qualification-ci-20261218`, commit `441d7b7fc2ae07dbf937e7b12b423a4687f39d3002064327ef77845acea736a5`, Actions run `50258438208`: Python 3.11/3.13 Linux jobs each 220 tests, zero failure/error/skip; branch explicitly `NOT_RELEASE_READY`. Branch-local evidence only, not Axi0m qualification.

### 8.2 tRaXiOm / reasoning / ACTION / AVeriTeC / CURN etc.

- `RalphCraythorne/tRaXiOm` main last noted `6278e31450cb38b1aeb1bf63f208419be46e0c01`, 25 branches and a large historical repository; review was targeted only.
- Reasoning branch `work/traxiom/13-reasoning-capabilities-20261218-r4`, branch head `383d782297dbfb91b98a48ab9ab4f0b0e20dc0eb`; tested code commit `d7d53efef6edb9c64fb5a50409ea7885c410af5d`; Actions run `50267052167`; 57 focused tests passed on Python 3.10–3.13. Capabilities described: bounded deduction, finite-sample induction, unranked abduction, proposal-only analogy, structural causal simulation when equations supplied, temporal intervals and 2D spatial relations. Held-out benchmarks, persistence, source authenticity, ARC and MODE1 not qualified.
- ACTION authority branch commit `e813b6f96cc8eca71f9e7208f17c197cdc8b1e37`, run `50266621696`: four CI jobs, 37 embedded tests each. Defects identified: caller-supplied mode values, HMAC/shared secret rather than asymmetric identity-backed signature, reviewer-name fields without independently authenticated identity, receipt lacks exact candidate key/value binding, durable provenance incomplete, no OS isolation. Candidate only, not production authority.
- AVeriTeC branch `work/traxiom/10-averitec-improvement-20261218`, head `1169ee3a0c3673e4a0ccd074392173e42e9b18a7`; S0038 runner 24 test methods; generated 100-case blind payload, independent scorer and real benchmark not established; Python self-tests and PowerShell portable staging `NOT_TESTED`. Not general factual verification.
- `_A_C_T_I_O_N_` main last noted `1488595a38ccb6b1c5930276d8ad9f111a3a7ce6`; 10 original docs and 30 engineering workstreams, not 30 engines.
- `CURN` main last noted `00230b807aa5a0120fa5c522d75b031f7db8ecba`; distinct CURN/KLETOS lineages; examples included in-memory evidence stores/simple hashes/mutable JSON, not durable authenticated production stores.
- `curn-workbench` master last noted `ff1ce40754368001c389e973444046e0149ccb6d`; pre-audit manifest dated 2026-11-03 lists zero `approved_build`, 110 candidate workspace items; candidate workbench only.
- `curn-discovery-archive` main last noted `465ee4c222685635f8deb734e370e47a48ac2bbe`; historical archive.
- `_M__2__M_` main last noted `e2c26e4dcb4b6e5101a30a06f23bb8278ffd06a3`; exact assertion vs verified separation, missing=UNKNOWN, no negation inversion; prototype narrow corpus, no current main Actions run established. Historical harness at old SHA `486c47f`, Python 3.14.3, 73 tests, separate.
- `PCO-integrity-suite` main last noted `6b81a94adb5ea80f321421ecde2a0e83d7378b57`; experimental, with no demonstrated filesystem/network isolation or independent OS security boundary; not a sandbox.
- `_tRaXiOm` main last noted `f031828c5cf0fa0059705c0c391e0b57a1cee7d1`; 2026-12-04 provisional handover; no new canonical design.
- `CURN-SECURE-VAULT` main last noted `4e27a27cbb2033e1cdb03a8980eda1861b89c58`; private vault; preserve separately and review any recent push carefully.
- `_A_B_0_U_T_` main last noted `5973d78d61ea5d2880e6628a27c54b713dd78509`; early AB0UT demonstrator, historical defects.
- `0about1` main last noted `be0d2484e980294c3f3a8af404458136cf2e7ec2`; old support prototype.
- `RTD-TUT0R1` main last noted `abe1a89dc9aea4a8e4b61316aaef289874b2904a`; same specification blob as 10-PRIME-39, not an independent line.
- `_0_A_B_O_U_T_1_` was previously empty.

### 8.3 Semantic / architecture reconciliation points

- Some legacy `SOURCE` fields mean claim-source supplier; Axi0mPr1me `SOURCE` means proposition subject. Supplier/author/publisher belongs in external provenance. When migrating old data, preserve supplier as provenance; do not guess the subject.
- Older PRIME V2 blanket-prohibited negative MODE1 quantities; current model uses typed/domain-specific quantity rules.
- Older `0` observation sentinel differs from current `UNOBSERVED`; do not conflate an unobserved state with numeric zero.
- Current committed ledger `SEQUENCE` is strictly increasing in both modes.
- `RESULT` and `OBSERVATION` are distinct; comparison method/tolerance should be predeclared.
- Do not impose blanket family-level MODE1 prohibitions; decisions are claim-specific.
- The 10+39 parent/child proposals are distinct lineages. Current Axi0m 39 total remains unchanged unless the owner explicitly decides otherwise.
- Older tRaXiOm `semantic_reasoner` was shallow and closed-world with a vacuous `or True` test; AB0UT DEC decomposition split punctuation only; KNW semantic backend was an exact-span/structured-field adapter, not general entailment. None should be represented as a universal semantic core.

## 9. AB0UT / AVeriTeC / engineering workstreams retained from prior history

### AB0UT engine

- v3.0.0: `AB0UT_ENGINE_PATCHED`, schema 3, SHA prefix `bb3274...b368705`, 15 self-tests, demo Paris / 45 events / head `5fc559...b9bef`; user flagged independence as `NOT_PROVED`.
- v3.1.1: file `ABOUT_ENGINE_V3_1_1.py`, SHA `E46D8236...F91A22`; early verify ABSTAIN emits `VerificationCompleted`; user wanted new-file save only.
- v3.1.2: target SHA `3CD7F7BC...9F2173`; schema 4; 35 tests pass twice; status `PROVISIONAL_PASS`; polarity `NOT_PROVED`. Independent verifier separate SHA `07521ea6...ab52b` (status discrepancy in later reports). Governance: first prove three forged v3.1.2 replay failures, then correct.
- v3.2.0: schema 5, backward schema-4 replay; fixes included `ContradictionDetected` polarity, duplicate `EdgeCreated` members, contradictory accepted edges; delivery SHA checks 21/21 PASS.
- v3.2.1: ZIP `AB0UT_ENGINE_V3_2_1_PATCH_CANDIDATE.zip`; source SHA `4ABF685E...CFE5C0`; audit 14 PASS / 0 FAIL; 52 regression tests PASS; demo component 1 Paris, solver t1 rejects depths 0–3 then accepts at 4, 45 events. Active path in reports `...
tegrations\vendor\ABOUT_ENGINE_V3_2_1.py`.

### AVeriTeC readiness and S0041/S0043

- Root/files previously referenced: `Z:\tRaXiOm\averitec_operator_platform`; evidence `evidence\averitec`; type-sorted scripts under `pyproject\scripts\ps1|py|md|history`; S0041 operator; S0043 lineage audit.
- Ollama model previously reported `qwen3.5:9b`, target storage `Z:\tools\ollama\models`; later `QWEN_READY` reported, but earlier readiness check had an empty-response false-success issue.
- AVeriTeC v1.0.1 verifier SHA `544940de...6bdd`, runner SHA `be9d0d...ac48`; integrated verifier SHA `64a649...24f9`, Bridge `143585...7eeb5`, AB0UT engine `4abf685e...cfe5c0`; v1.0.0 pristine verifier SHA `9f8c31...d6771` recovered from ZIPs; pristine Bridge expected `eed1ab...d742` required temporary-file recheck. Corrected local Linux-mock design PASS 52/52 + 11/11 + runner validator; Windows live corrected installer remained `NOT_TESTED`.
- Readiness v1.0.5 original root script: `Z:\tRaXiOm\TRAXIOM_AVERITEC_READINESS_BOOTSTRAP_v1_0_5.ps1`, 59,488 bytes SHA `11695F8B...11515c`, copied from Downloads and AST PASS. Initial run found 472,166 files / zero structurally valid case dirs / exit 1 due `.tests` property bug at line 911. Hotfix candidate SHA `477123...4328c`, target fix `bootstrap_self_tests=@($BootstrapSelfTests)`, but not installed in last context. User said BLIND100 not executed.
- S0041 latest canonical hashes after count guard: launcher `c1fa960f...30be`, support `2251dab...32ae`, record `aa11fce...e1fb`; read-only audit 25 checks, zero FAILED, one CONFLICT, three NOT_PROVED, one NOT_TESTED. Separate v1.0.5 launch/path failure did not prove install until later script copied bootstrap.
- S0043 canonical file: `Z:\tRaXiOm\pyproject\scripts\ps1\S0043_AVERITEC_INTEGRATION_LINEAGE_AUDIT.ps1`; current identity SHA `F67E4C13...976A`, 18,659 bytes, parser PASS, self-test PASS, `SOURCE_MUTATION: NONE`; prepatch backup `...\history\ps1\20261211T172302Z__002__S0043__PRE_RECURSION_FIX.ps1`; earlier pre-repair SHA `8426DC...9BB9`; failed empty install 0-byte preserved. Current installed `Get-StringLeaves` still recursive/PSObject.Properties at lines 125–127; iterative traversal fix had not been successfully installed. Builder/Blind100 not executed. User wanted version bump separate (`# VERSION: 1.0.0` at that time).

### S0036 / console / inventory

- S0036 target app described as AB0UT Cognitive Control Plane: SQLite + HMAC-SHA256 event chain, EngineSuite E01–E13, CURN 24-stipulation fail-closed advisory, M2M 16×7; v0.7.0 reports 74 unit + 76 self-tests in Linux.
- v0.4 console candidate hash `20f1a7...574c0`; v0.3 console hash `6377e9...6d` with 9 checks.
- Z scan earlier reported 687,926 files / 154,730 directories; phone export 133,838 files / zero errors.

## 10. Recommended next forensic sequence — no repository repair

1. Run the provided read-only audit script against `Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_` and write its output under `Z:\tools\logs\`. The script is designed not to fetch or mutate repositories. It captures all objects from each local object database, all refs, full ref tree manifests, commits, reflogs, status and integrity diagnostics.
2. Review `repository_summary.csv` and `command_exit_codes.csv` first. Then inspect each repository's `repository_audit.txt`, `remotes_sanitized.txt`, `objects_all.tsv`, `reachable_objects_with_paths.txt`, per-ref tree manifests, and fsck output.
3. For Axi0mPr1me, specifically preserve local `HEAD` `348e4c6` and the `.git_sha256_unpushed_20261220_075629/` directory. Determine its complete commit tree, all parent commits, and whether local branch contains only that one local-only commit before discussing reconciliation.
4. Review the secure vault's pushed refs and commit contents for accidental secret exposure. The previous filename/size guard is not sufficient. Do not paste credentials or secret values into chat; report secret file paths and rotate only under a separately agreed incident procedure.
5. Review the `_1_0__P_R_I_M_E_` object format issue separately; do not change its format or rewrite its object database during inventory.
6. Treat `SYNC_VERIFIED` as script-reported until current GitHub state and ref/object identities are independently checked.
7. Do not fast-forward or merge Axi0mPr1me until the local-only commit and all six remote-only commits are compared and the user explicitly authorises the chosen outcome.

## 11. What the next assistant must not assume

- Do not assume the former `tRaXiOm` path being absent means deletion. The user moved the folder.
- Do not assume the eight `SYNC_VERIFIED` statuses prove all files or secrets are safe.
- Do not assume the failed `finally` undid previous sync operations. The user-provided commit proves that a local commit was created.
- Do not assume the printed report file contains the second run's results; it was the earlier empty report.
- Do not assume the local Axi0mPr1me file is v1.0.1; it is v1.0.0 and matches the archived v1.0.0 blob exactly.
- Do not describe v1.0.2 as ratified.
- Do not claim independent peer-AI approval of v1.0.1.
- Do not claim that any fresh scan has been completed until the user runs the audit and shares the resulting evidence.

---

**End of handover.**


---

# Owner addendum — 23 December 2026

**This addendum is later than the original 20 December handover. It preserves the earlier text as historical context and supersedes only the specific Item 028 and local-drive status statements addressed below.**

## A. Item 028 — owner correction

The owner states that no approved Item 028 file exists anywhere and none was found on the owner's machine.

- Item 028 is a reserved identifier only for \`028_SESSION_START_AND_STANDING_INSTRUCTIONS.md\`.
- Do not search for, recover, recreate, reconstruct or substitute it.
- The owner may author or approve it later. Until then, it remains reserved and no content is assumed.
- The corresponding Item 001 register update records 028 as RESERVED — NOT CREATED; next available unreserved number is 029.
- This correction supersedes earlier statements in prior handovers that an approved local Item 028 file exists.
- The absence of Item 028 does not block the separate local backup or read-only recovery/inventory work. It does not waive other Step B controls; the specific Item 028-dependent Step B precondition requires a separate owner decision before Step B can be authorised.

**Classification:** OWNER STATEMENT; not an independently verified filesystem search. No search for Item 028 was performed for this addendum.

## B. Local-drive backup and preservation status — owner recheck

The owner reports the following rechecked state on 23 December 2026:

1. The earlier backup attempt to \`D:\BACKUP_GITS_20261223\` failed because drive D: does not exist. That failed attempt is superseded by the later copy below.
2. A full copy of \`Z:\__P_R_O_J_E_C_T_S__\_G_I_T_S_\` to \`C:\BACKUPS\GITS_20261223\` completed successfully at 16:40, with 12,582 files, 4,391 folders and zero reported failures.
3. This is a **single-disk copy**. It is not evidence of an independent second-medium backup.
4. Two items remain local-only:
   - \`_D_I_F_F_S_C_O_P_E_\` — no remote.
   - \`work/axiomprime/local-evidence-import-…\` worktree — 3 modified files and 2 untracked files.
5. The owner reports no cleanup, move, deletion or Git operation has been performed against these local items as part of the recheck.

**Evidence boundary:** these counts, paths, statuses and outcomes are owner-reported after the owner's recheck. They were not independently inspected or reproduced by this handover update. Do not describe the backup as independently verified, byte-compared, or multi-disk.

## C. Preservation instructions

- Preserve the local-only repository and worktree exactly as they stand.
- Do not clean, move, delete, reset, stage, commit, push, fetch or otherwise operate on those local items without separate explicit authorisation.
- Keep the successful copy and its single-disk limitation visible in future handovers.
- Treat the earlier failed D: backup attempt as superseded, not as the current backup status.
- Do not search for or attempt to recreate Item 028.

**End of owner addendum.**
