# PRIME RECEIVE — Engine 001 / Position 01

- Implementation version: `0.1.1`

- Proposed Item 007 file: `007.10_POS01_RECEIVE_RCV.py`
- Canonical engine ID: `001`
- Canonical firing position: `01`
- Class: `SPINE`
- MSSV authority: V2.0.0 OWNER-RATIFIED
- Execution profile: `TEST_ONLY`

## Responsibility

Capture and preserve exact original bytes. The engine computes SHA-256 over
those exact bytes, stores them in a content-addressed no-overwrite object store,
reads them back and verifies the digest. It preserves invalid UTF-8 and line
endings. It does not normalize, parse, register, split, assign a SEQUENCE, or
construct the ten-field PRIME record.

Text must be explicitly encoded by the caller before invoking `receive_bytes`.
No implicit string encoding or replacement decoding is performed. The
§12.2 character-chain helper requires a declared encoding and the `run_id`
and `input_id` supplied after REGISTER has assigned the input identity.

## Run tests (Python 3.11+)

```powershell
py -3.11 -m unittest -v test_007_10_POS01_RECEIVE_RCV.py
```

## Example

```python
from pathlib import Path
from importlib.machinery import SourceFileLoader

module = SourceFileLoader(
    "receive_engine", "007.10_POS01_RECEIVE_RCV.py"
).load_module()

store = module.RawArtifactStore(Path("./receive_test_store"))
engine = module.ReceiveEngine(store)
receipt = engine.receive_bytes(
    b"original bytes\r\n",
    media_type="text/plain",
    declared_encoding="utf-8",
)
print(receipt.artifact_ref, receipt.raw_bytes_sha256, receipt.byte_length)
```

The SQLite helper connections are explicitly closed in implementation version 0.1.1.

This is a first-engine TEST_ONLY implementation. It is not the signed
39-engine binding manifest, ARC dispatcher, production storage profile, or
MSSV/MODE 1 qualification.
