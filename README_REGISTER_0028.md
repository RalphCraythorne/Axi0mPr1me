# PRIME REGISTER — Engine 002 / Position 02

- Proposed Item 007 file: `007.11_POS02_REGISTER_REG.py`
- Canonical engine ID: `002`
- Canonical firing position: `02`
- Class: `SPINE`
- Proposed implementation class: `ExternalHarvest`
- Contract/test owner: Item 009 — Semantic Tester
- MSSV authority: V2.0.0 OWNER-RATIFIED
- Execution profile: `TEST_ONLY`
- Implementation version: `0.1.0`

## Responsibility

REGISTER consumes the `ReceiveReceipt` produced by Engine 001 and re-reads the
referenced raw artifact through the RECEIVE raw-artifact store. It checks the
artifact reference, exact SHA-256 and byte length; assigns a deterministic
TEST_ONLY `input_id`; binds it to an already-opened `ARC-...` run; records
arrival and asserted request/caller metadata; applies key/hash idempotency; and
persists a registration envelope in a separate append-only SQLite store.

The registration state is `UNVERIFIED`. This does not mean the source or any
claim is authentic or true.

## Responsibility boundaries

REGISTER does **not** capture or transform bytes, normalize/parse/split input,
assign meaning, classify domains, create the ten-field PRIME record, allocate
record `SEQUENCE`, write the canonical record ledger, decide truth, promote
MODE 0 to MODE 1, or open/close/control ARC. ARC ORC must supply an already
persisted and read-back-verified `ARC_OPEN` evidence object.

All registration metadata is an external envelope. No field is added to the
canonical ten-field record.

## TEST_ONLY limitations

The input-ID scheme (`IN-` + full SHA-256 over a domain-separated key/hash),
metadata schema, local SQLite schema, request/result hashing and Python
sorted-JSON event serialization are implementation fixtures only. They are
not approved production controlled artefacts. The caller context is asserted
TEST_ONLY fixture data, not cryptographic authentication or authorization.

The local registration event is persisted atomically and hash-bound to the
supplied ARC_OPEN event digest. It is **not** the canonical ARC event store,
full event chain, 41-event lifecycle, RFC 8785 JCS serializer, signed binding,
or production ledger. The implementation cannot establish production
conformance or VERIFIED1.

A same idempotency key and same raw hash returns the existing registration,
including its original run/event association. Reuse of the key with a
different raw hash raises `IDEMPOTENCY_CONFLICT`. A second distinct
registration for the same ARC run is rejected.

## Files and dependency

Keep these files together for the included test suite:

- `007.10_POS01_RECEIVE_RCV.py` — Engine 001 dependency
- `007.11_POS02_REGISTER_REG.py` — Engine 002 implementation
- `test_007_11_POS02_REGISTER_REG.py` — independent tests

Engine 002 imports the RECEIVE engine through the receipt/store interface only;
the runtime does not import the source module by filename. The tests load both
modules from the same directory.

## Run tests (Python 3.11+)

```powershell
py -3.11 -m unittest -v test_007_11_POS02_REGISTER_REG.py
```

## Example

```python
import hashlib
from pathlib import Path
from importlib.machinery import SourceFileLoader

receive_mod = SourceFileLoader(
    "receive_engine", "007.10_POS01_RECEIVE_RCV.py"
).load_module()
register_mod = SourceFileLoader(
    "register_engine", "007.11_POS02_REGISTER_REG.py"
).load_module()

raw_store = receive_mod.RawArtifactStore(Path("./test_store/raw"))
reg_store = register_mod.RegistrationStore(Path("./test_store/register.sqlite3"))

received = receive_mod.ReceiveEngine(raw_store).receive_bytes(
    b"original bytes\r\n", media_type="text/plain", declared_encoding="utf-8"
)

# This evidence object is a TEST_ONLY ARC controller fixture, not an ARC run.
arc_open = register_mod.ArcOpenEvidence(
    arc_run_id="ARC-TEST-0001",
    execution_profile="TEST_ONLY",
    event_reference="TEST-ARC-OPEN-0001",
    event_hash=hashlib.sha256(b"test arc open event").hexdigest(),
    raw_bytes_sha256=received.raw_bytes_sha256,
    persisted=True,
    readback_verified=True,
)

result = register_mod.RegisterEngine(reg_store).register(
    received,
    raw_store,
    arc_open=arc_open,
    idempotency_key="test-submission-001",
    arrival=register_mod.ArrivalMetadata(
        arrival_channel="TEST_FIXTURE",
        acquisition_adapter="REGISTER_TEST_ADAPTER",
    ),
    request_context=register_mod.RequestContext(
        principal_id="TEST-PRINCIPAL-001",
        authentication_reference="TEST-AUTHN-001",
        authorization_reference="TEST-AUTHZ-001",
        authorization_scope="REGISTER_INPUT",
    ),
)
print(result.input_id, result.arc_run_id, result.registration_state)
```

The example's zero event hash is only a placeholder-shaped test digest; a real
fixture should supply the hash read back from its own ARC_OPEN test event.


## Current test result and qualification boundary

- REGISTER tests: 34/34 PASS.
- RECEIVE + REGISTER combined regression: 50/50 PASS.
- Runtime used for this recorded run: Python 3.13.5.
- ResourceWarning treated as an error during the combined run; no connection-leak warnings remained.
- Python 3.11, Windows PowerShell, production ARC, signed binding, production authentication, production identity policy, and Item 009 contract approval: NOT_TESTED / NOT_QUALIFIED.

The supplied `ArcOpenEvidence` is a TEST_ONLY fixture. It does not replace ARC ORC. The local event row is a test persistence/read-back exercise and must be connected to the actual ARC event sink before canonical run conformance can be claimed.
