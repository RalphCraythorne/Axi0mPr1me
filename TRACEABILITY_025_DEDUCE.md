# Traceability — Engine 025 DEDUCE

| Requirement / constraint | Candidate implementation | Evidence | Boundary |
|---|---|---|---|
| Engine identity `025` and firing position `25` | Module constants and instance identity attributes | Identity regression test | Static/local only |
| Responsibility: Derive only conclusions entailed by explicit premises and declared Horn rules. | `SoundDeduction` public method(s) | Focused positive tests | TEST_ONLY candidate |
| Fail closed on invalid/unsupported inputs | Typed `DeduceError` exception | Negative tests | Not exhaustive |
| Deterministic local output identity | Canonical JSON + SHA-256 where included | Digest/determinism tests | Hash is not signature |
| Preserve ten-field schema / MODE boundary | External envelopes; no PRIME record mutation or promotion | Scope review and tests | Production adapter NOT_TESTED |
| Source/policy references remain explicit | Request/result metadata where applicable | Test fixtures | Authenticity NOT_PROVED |
| Item 007 allocation | Proposed `007.025.001_DEDUCE_DDC.py` | No Item 001 read-back | NOT_VERIFIED |
| Item 009 contract/test allocation | Local `TEST_025_DEDUCE_DDC.py` | No Item 009 allocation read-back | NOT_ALLOCATED / NOT_VERIFIED |
| ARC / dispatcher / persistence | Not integrated | No integration run | NOT_TESTED |
| Windows Python 3.11 / PowerShell 7 | Runner supplied | Not run in this environment | NOT_TESTED |
