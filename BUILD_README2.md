# PRIME Engine 007 specification and Engine 005/006 TEST_ONLY build

**Build date:** 2026-12-31  
**Minimum target:** Python 3.11+  
**Build environment used here:** Python 3.13.5  
**Execution profile:** TEST_ONLY  
**Git/repository writes:** none  
**MSSV authority:** owner-ratified V2.0.0; no V2.1.0 candidate clauses used as authority

## 1. Package contents

| File | Canonical identity | Purpose | Status |
|---|---|---|---|
| `LINK_POS18_ENGINE_007_SPEC_PROPOSAL.md` | ID 007 LINK, position 18 | Full contract proposal | `PROPOSED_NOT_RATIFIED` |
| `007.26_POS17_TRACE_TRC.py` | ID 006 TRACE, position 17 | Deterministic TEST_ONLY provenance graph traversal | `IMPLEMENTED_CANDIDATE` |
| `007.28_POS19_CHANGE_CHG.py` | ID 005 CHANGE, position 19 | Immutable new-version candidate builder | `IMPLEMENTED_CANDIDATE` |
| `tests/test_007_26_POS17_TRACE_TRC.py` | ID 006 TRACE | Local conformance/negative tests | Present; run below |
| `tests/test_007_28_POS19_CHANGE_CHG.py` | ID 005 CHANGE | Local conformance/negative tests | Present; run below |
| `TEST_RECEIPT.json` | Both builds | Actual local test and environment receipt | Created after execution |
| `SHA256SUMS.txt` | Package files | File integrity inventory | Created after execution |

The proposed Item 007 names follow **firing position**, not engine ID. The proposed LINK implementation path is `007.27_POS18_LINK_LNK.py`; it is not included because this request was for the Engine 007 specification and builds of engines 005 and 006 only.

## 2. Source provenance and reuse decision

The Library contains `PRIME39_ENGINE_BINDING_MANIFEST(1).json` and `PRIME39_SOURCE_MANIFEST(4).json`, which identify the older 10-PRIME-39 lineage entries:

- TRACE: step 17, canonical ID 006, proposed class `ProvenanceRecorder`, source path `prime39/engines/provenancerecorder/engine.py`, recorded source blob `a6abc65176adca6763b3bf2ba79531c2af86fd61516dcbff856e85f6f752a18e`.
- CHANGE: step 19, canonical ID 005, proposed class `RevisionController`, source path `prime39/engines/revisioncontroller/engine.py`, recorded source blob `fed6d6f684be301704b8e0fc8a8b2957b5df4a864e43942f72f37905979b3a6e`.

Those manifests report static source/contract-shape observations, but they mark imports, instantiation, adapter-contract tests as `NOT_TESTED` and live dispatch as `NOT_PROVED`. The source manifest itself is marked `PARTIAL`. The Library inventory and materialized packages available for this build did not provide the exact Python source bodies for those two named modules. An older AB0UT consolidated archive was examined but is a different implementation lineage and was not substituted.

**Therefore:** these two modules are fresh, isolated TEST_ONLY candidate implementations built from the ratified PRIME V2.0.0 responsibilities and the available static binding information. They are not claimed to be recovered, copied, patched, or semantically equivalent to the unavailable legacy source bytes. Their names/classes preserve the proposed binding class names; the current live binding manifest has not been changed.

## 3. Engine 006 — TRACE candidate

`ProvenanceRecorder` accepts an explicit root node, content-addressed graph nodes, link edges, a pinned link-kind registry envelope and resource limits. It recomputes node/link SHA-256 digests, resolves endpoints and registry entries by stable ID, traverses only link kinds classed as `PROVENANCE`, sorts traversal deterministically and rejects provenance cycles and limit violations.

It explicitly does **not** authenticate source origin or signatures, prove custody, assess claim truth or causality, write a ledger/event store, mutate records, or promote MODE. It is a deterministic graph-traversal candidate, not yet the full MSSV production provenance capability. Hash equality proves byte identity under the declared digest; it does not prove authenticity.

## 4. Engine 005 — CHANGE candidate

`RevisionController` accepts an existing parent and a separately prepared ten-field child candidate. It enforces the exact ten-field key set and order, validates parent/candidate canonical bytes and SHA-256 hashes, requires a strictly later candidate sequence, prohibits MODE mutation, checks a pinned change-kind registry envelope and its allowed field scope, rejects no-op revisions, and requires a LINK validation receipt bound to the exact child candidate hash whenever child `CAUSE` is not `NONE`.

It returns an immutable change-candidate manifest. It does **not** allocate SEQUENCE, write or update the ledger, persist ARC events, authenticate the actor/authority, verify signatures, enforce durable idempotency/replay, decide truth, or promote MODE. The candidate SEQUENCE must already have been assigned/reserved outside CHANGE by the governing ordering/ledger service; this TEST_ONLY module checks monotonicity but cannot prove that external reservation.

The first candidate adapter supports atomic string/integer values for non-control fields and requires text already be Unicode NFC. It intentionally rejects unsupported value shapes; the full typed decimal/rational quantity contract and all domain-specific field types must be frozen in Item 009 before qualification.

## 5. Run tests

From the extracted package root:

```powershell
py -3.11 -m unittest discover -s tests -v
```

Or with the selected Python executable:

```powershell
python -m unittest discover -s tests -v
```

The test command above is portable; it does not write into any project repository. A syntax-only check can be run with:

```powershell
python -m py_compile .\007.26_POS17_TRACE_TRC.py .\007.28_POS19_CHANGE_CHG.py .\tests\test_007_26_POS17_TRACE_TRC.py .\tests\test_007_28_POS19_CHANGE_CHG.py
```

## 6. Qualification boundary

| Gate | Current status |
|---|---|
| Engine 005/006 candidate modules created | `DONE` |
| LINK position-18 specification proposal created | `DONE` |
| Local TEST_ONLY unit suite on Python 3.13.5 | `PASS` — see `TEST_RECEIPT.json` |
| Python 3.11 runtime | `NOT_TESTED` in this build environment |
| Windows runtime | `NOT_TESTED` |
| Item 009 formal contracts and ratification | `NOT_DONE` |
| Binding-manifest update/approval | `NOT_DONE` |
| Actual 39-position dispatcher integration | `NOT_TESTED` |
| Canonical ARC event-store persistence/read-back | `NOT_TESTED` |
| Production authentication, signature and authority validation | `NOT_QUALIFIED` |
| Production dispatch and end-to-end qualification | `NOT_QUALIFIED` |

Local unit-test success establishes only the tested behaviours of these isolated candidate functions under the recorded Python runtime. It does not qualify the full PRIME system or prove that the implementation is bound to the canonical dispatcher.

## 7. No-change statement

This package was generated as standalone files under the ChatGPT working container. No Git repository, branch, tracked project file, Item 005, Item 007 register, Item 009 register, or production data store was modified. To integrate any files, the owner must conduct the applicable project source, numbering, companion-record, contract and binding review separately.
