# PRIME ARRANGE Engine 019 — TEST_ONLY

Canonical ID `019` · firing position `38` · class `ORC` · binding class `Hierarchy`.

This package contains an in-memory deterministic DAG arrangement candidate. It preserves structural parent links separately from the canonical ten-field PRIME record and rejects cyclic input.

## Run

```powershell
py -3.11 -m unittest discover -s tests -v
```

Or, from this package root:

```powershell
python -m unittest discover -s tests -v
```

## Candidate entry point

`candidate/019.38.01_ARRANGE_ARR.py`

## Status

TEST_ONLY. A local test pass does not establish ARC integration, durable storage, runtime dispatcher binding, production serializer conformance, signed controlled artefact validity, or production qualification. See `spec/019.38.01_ARRANGE_ARR_SPEC.md` and `PACKAGE_STATUS.json`.
