# PRIME Engine 015 — NAME (NME) — TEST_ONLY package

**Canonical identity:** Engine ID `015`; firing position `08`; class `SKILL`.  
**Proposed implementation class:** `EntityIdentifier`.  
**Status:** TEST_ONLY candidate; not ratified, not bound, not in Git, not production-qualified.

## Package contents

- `NAME_ENGINE_015_TEST_ONLY.py` — in-memory exact-match candidate implementation.
- `NAME_ENGINE_015_CONTRACT_PROPOSAL.md` — Item009 contract proposal, not ratified.
- `test_name_engine_015_testonly.py` — local unittest conformance-style tests; not a permanently allocated Item009 test file.
- `PACKAGE_STATUS.json` — source authority, exact run status and limitations.
- `SHA256SUMS.txt` — SHA-256 values for the package files.

## Run

Python 3.11 or later, standard library only:

```powershell
py -3.11 --version
py -3.11 -m py_compile .\NAME_ENGINE_015_TEST_ONLY.py .\test_name_engine_015_testonly.py
py -3.11 -m unittest -v .\test_name_engine_015_testonly.py
```

Or on Linux/macOS:

```bash
python3 --version
python3 -m py_compile NAME_ENGINE_015_TEST_ONLY.py test_name_engine_015_testonly.py
python3 -m unittest -v test_name_engine_015_testonly.py
```

## Behaviour boundary

The candidate resolves exact, case-sensitive canonical names/aliases against a caller-supplied synthetic registry snapshot. It does not apply fuzzy matching, create entity IDs, authenticate identity assertions, fetch external sources, write to storage, create ARC events, or modify the ten-field PRIME record. Unknown, ambiguous and conflicting mentions remain unresolved/held. Its digest is a local content digest, not a signature or truth proof.

No permanent Item001 file numbers are claimed. Allocate the Item007 implementation and Item009 contract/test identities only after the current Item001 register and target branch tree have been read and checked.
