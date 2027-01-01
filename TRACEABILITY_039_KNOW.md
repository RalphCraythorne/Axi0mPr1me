# Traceability — Engine 039 KNOW

| Requirement / constraint | Candidate implementation | Evidence | Boundary |
|---|---|---|---|
| Engine identity `039` and firing position `39` | Module constants and instance identity attributes | Identity regression test | Static/local only |
| Responsibility: Create append-only knowledge-base versions from eligible, qualified inputs; preserve supersession history. | `KnowledgeStore` public method(s) | Focused positive tests | TEST_ONLY candidate |
| Fail closed on invalid/unsupported inputs | Typed `KnowError` exception | Negative tests | Not exhaustive |
| Deterministic local output identity | Canonical JSON + SHA-256 where included | Digest/determinism tests | Hash is not signature |
| Preserve ten-field schema / MODE boundary | External envelopes; no PRIME record mutation or promotion | Scope review and tests | Production adapter NOT_TESTED |
| Source/policy references remain explicit | Request/result metadata where applicable | Test fixtures | Authenticity NOT_PROVED |
| Item 007 allocation | Proposed `007.039.001_KNOW_KNW.py` | No Item 001 read-back | NOT_VERIFIED |
| Item 009 contract/test allocation | Local `TEST_039_KNOW_KNW.py` | No Item 009 allocation read-back | NOT_ALLOCATED / NOT_VERIFIED |
| ARC / dispatcher / persistence | Not integrated | No integration run | NOT_TESTED |
| Windows Python 3.11 / PowerShell 7 | Runner supplied | Not run in this environment | NOT_TESTED |
