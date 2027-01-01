# PRIME WORD Engine 013 — TEST_ONLY candidate

**Canonical identity:** ID `013` / WORD / `WRD`  
**Firing position:** `06`  
**Class:** `SKILL`  
**Proposed binding class:** `LexiconResolver`  
**Status:** TEST_ONLY candidate — proposed, not ratified, not bound, not production qualified.

## Contents

- `WORD_ENGINE_013_TEST_ONLY.py` — standard-library-only candidate implementation.
- `WORD_ENGINE_013_CONTRACT_PROPOSAL.md` — proposed Item009 contract; not ratified.
- `test_word_engine_013_testonly.py` — package-local `unittest` conformance-style tests; not an allocated Item009 test file.
- `PACKAGE_STATUS.json` — precise authority, test and qualification status.
- `TEST_RUN.txt` — retained output from the actual local test run.
- `SHA256SUMS.txt` — hashes of the package files other than the checksum list and ZIP archive.

## Run locally

Use Python 3.11 or later; this package uses only the Python standard library.

```powershell
py -3.11 -m py_compile WORD_ENGINE_013_TEST_ONLY.py test_word_engine_013_testonly.py
py -3.11 -m unittest -v test_word_engine_013_testonly.py
```

Or use the Python launcher available on your machine. Do not use a production registry with this candidate. The resolver constructor deliberately rejects any execution profile other than `TEST_ONLY` and any registry trust state other than `TEST_ONLY_FIXTURE`.

## Behaviour

The candidate accepts READ tokens with exact source spans and resolves them against a pinned synthetic lexicon snapshot and explicit policy. Exact canonical forms and explicitly registered aliases may match. Unknown terms remain unresolved; conflicting vocabulary matches remain ambiguous. It does not normalize text, case-fold, trim, fuzzy-match, infer synonyms, select definitions, identify entities, change MODE or mutate the ten-field record.

The candidate verifies source SHA-256 and checks that each token's byte span and code-point span both reproduce the exact original source form. The package-local digest algorithm is identified as `WORD_TEST_ONLY_JSON_CANON_V1`; it is not represented as the approved production serializer.

## Authority and limitations

The operative architecture authority remains Item 003 / MSSV V2.0.0. This package does not modify it. The candidate file IDs and canonical repository paths have not been allocated or verified against the live Item001 register. The filenames in this ZIP are package-local names, not a claim of canonical Item007 or Item009 registration.

No production controlled lexicon, signatures, trusted-key registry, revocation process, canonical dispatcher, ARC integration, durable logging, Windows runtime, or independent production qualification is supplied here. Those states remain `NOT_TESTED`, `NOT_PROVED` or `NOT_QUALIFIED` as shown in `PACKAGE_STATUS.json`.

No Git repository was modified. No files were written to the user's `Z:\39_ENGINES` path; this output is a separate local TEST_ONLY package.
