# FILE ID: 007.13
# CANONICAL PATH: 007_PRIME_RUNTIME_CORE/007.13_POS04_SPLIT_SPL.py
# OWNER: Item 007 — item/007-prime-runtime-core
# PURPOSE: TEST_ONLY reference implementation for canonical SPLIT engine ID 004, firing position 04.
# AUTHORITY: Ratified MSSV V2.0.0; proposed Item009 contract 009.47, blob 760e775399f31c6e31aaa971ae21834ad0c8baa3.
# STATUS: TEST_ONLY CANDIDATE; NOT PRODUCTION; contract not ratified; Item001 allocation PR #216 remains open/draft.
# INPUT: Persisted TEST_ONLY CONVERT result and its DerivedArtifactStore; explicit TEST_ONLY byte-delimiter profile.
# OUTPUT: Persisted local decomposition manifest, content-addressed PART/PRESERVED objects, and one local test event.
# TESTS: Item009 proposed test 009.86_POS04_SPLIT_SPL_TEST.py; test results must be generated from the exact source bytes.
# CREATED: 2026-12-31; Africa/Johannesburg.
# LIMITATION: No approved production segmentation profile, READ held-result interface, canonical ARC store, or dispatcher binding is asserted.
"""TEST_ONLY reference implementation for PRIME Engine 004 — SPLIT.

This module is intentionally restricted to TEST_ONLY. Its fixture profiles are
not approved semantic segmentation profiles. A byte delimiter can establish a
structural boundary for a test, but it cannot prove semantic atomicity.
"""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import asdict, dataclass
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import threading
from typing import Any, Iterator, Mapping, Sequence

ENGINE_ID = "004"
ENGINE_NAME = "SPLIT"
ENGINE_ACRONYM = "SPL"
STEP_NO = 4
ENGINE_CLASS = "SPINE"
IMPLEMENTATION_CLASS = "LosslessDecomposition"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
MSSV_VERSION = "2.0.0"
EXECUTION_PROFILE = "TEST_ONLY"
OUTCOME = "FIRED"
PROFILE_STATUS = "TEST_ONLY_UNAPPROVED_FIXTURE"

REQUEST_DOMAIN = b"PRIME-SPLIT-TEST-ONLY-REQUEST-V1\0"
MANIFEST_DOMAIN = b"PRIME-SPLIT-TEST-ONLY-MANIFEST-V1\0"
RESULT_DOMAIN = b"PRIME-SPLIT-TEST-ONLY-RESULT-V1\0"
STATE_DOMAIN = b"PRIME-SPLIT-TEST-ONLY-STATE-V1\0"
EVENT_DOMAIN = b"PRIME-SPLIT-TEST-ONLY-EVENT-V1\0"
ZERO_HASH = "0" * 64


class SplitError(Exception):
    """Base error for the isolated SPLIT test implementation."""


class SplitInputError(SplitError):
    """Invalid request, profile, binding, or precondition."""


class SplitIntegrityError(SplitError):
    """Parent, segment, manifest, result, or event integrity failure."""


class SplitPersistenceError(SplitError):
    """Local TEST_ONLY persistence failure."""


class IdempotencyConflictError(SplitError):
    """An idempotency key was reused with different request content."""


class SplitLimitError(SplitError):
    """A configured test resource limit was exceeded."""


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_json(value: object) -> bytes:
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise SplitInputError(f"CANONICAL_JSON_INVALID: {exc}") from exc


def _hash_json(domain: bytes, value: object) -> str:
    return _sha256(domain + _canonical_json(value))


def _is_sha256(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 64:
        return False
    try:
        int(value, 16)
    except ValueError:
        return False
    return True


def _required_text(name: str, value: object) -> str:
    if not isinstance(value, str) or not value.strip():
        raise SplitInputError(f"{name.upper()}_MISSING_OR_INVALID")
    return value


def _get(value: object, name: str, default: object = None) -> object:
    if isinstance(value, Mapping):
        return value.get(name, default)
    return getattr(value, name, default)


def _utf8_boundary(data: bytes, offset: int) -> bool:
    if offset < 0 or offset > len(data):
        return False
    if offset in (0, len(data)):
        return True
    return (data[offset] & 0xC0) != 0x80


def _event_hash(previous_hash: str, event_bytes: bytes) -> str:
    if not _is_sha256(previous_hash):
        raise SplitIntegrityError("SPLIT_PREVIOUS_EVENT_HASH_INVALID")
    return _sha256(EVENT_DOMAIN + bytes.fromhex(previous_hash) + event_bytes)


@dataclass(frozen=True)
class SplitProfile:
    """Explicit, unapproved TEST_ONLY delimiter fixture.

    `delimiter=None` deliberately creates one unresolved candidate PART for a
    non-empty parent; it does not assert that the parent is semantically atomic.
    Empty input is always held pending a ratified empty-input representation.
    """

    profile_id: str
    version: str
    delimiter: bytes | None
    grammar_id: str
    grammar_version: str
    max_segments: int = 10000
    approval_state: str = PROFILE_STATUS

    def __post_init__(self) -> None:
        _required_text("profile_id", self.profile_id)
        _required_text("version", self.version)
        _required_text("grammar_id", self.grammar_id)
        _required_text("grammar_version", self.grammar_version)
        if self.delimiter is not None and (not isinstance(self.delimiter, bytes) or len(self.delimiter) == 0):
            raise SplitInputError("SPLIT_PROFILE_DELIMITER_MUST_BE_NONEMPTY_BYTES_OR_NONE")
        if type(self.max_segments) is not int or self.max_segments < 1:
            raise SplitInputError("SPLIT_PROFILE_MAX_SEGMENTS_INVALID")
        if self.approval_state != PROFILE_STATUS:
            raise SplitInputError("SPLIT_PRODUCTION_OR_APPROVED_PROFILE_NOT_SUPPORTED_BY_TEST_ONLY_MODULE")

    def manifest_value(self) -> dict[str, object]:
        return {
            "profile_id": self.profile_id,
            "version": self.version,
            "delimiter_hex": self.delimiter.hex() if self.delimiter is not None else None,
            "grammar_id": self.grammar_id,
            "grammar_version": self.grammar_version,
            "max_segments": self.max_segments,
            "approval_state": self.approval_state,
        }


@dataclass(frozen=True)
class SplitResult:
    """External SPLIT envelope. This is not a PRIME ten-field record."""

    canonical_engine_id: str
    canonical_step_no: int
    engine_name: str
    engine_class: str
    implementation_class: str
    implementation_version: str
    mssv_version: str
    execution_profile: str
    outcome: str
    split_id: str
    arc_run_id: str
    input_id: str
    parent_artifact_reference: str
    parent_sha256: str
    parent_byte_length: int
    raw_artifact_reference: str
    raw_bytes_sha256: str
    conversion_id: str
    conversion_event_reference: str
    conversion_event_hash: str
    profile_id: str
    profile_version: str
    grammar_id: str
    grammar_version: str
    segments: tuple[dict[str, object], ...]
    part_count: int
    preserved_count: int
    resolution_status: str
    held: bool
    reconstructed_sha256: str
    bytewise_reconstruction_verified: bool
    manifest_artifact_reference: str
    manifest_hash: str
    request_hash: str
    result_hash: str
    before_state_hash: str
    after_state_hash: str
    event_reference: str
    event_hash: str
    previous_event_hash: str
    idempotent_replay: bool = False


class SplitStore:
    """Content-addressed objects and append-only local TEST_ONLY result journal."""

    def __init__(self, root: str | os.PathLike[str], *, max_bytes: int | None = None) -> None:
        self.root = Path(root)
        self.objects = self.root / "objects"
        self.objects.mkdir(parents=True, exist_ok=True)
        self.database_path = self.root / "split_test_only.sqlite3"
        if max_bytes is not None and (type(max_bytes) is not int or max_bytes < 0):
            raise SplitInputError("MAX_BYTES_MUST_BE_NONNEGATIVE_INTEGER_OR_NONE")
        self.max_bytes = max_bytes
        self._lock = threading.RLock()
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.database_path, timeout=30.0, isolation_level=None)
        db.execute("PRAGMA busy_timeout=30000")
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA synchronous=FULL")
        return db

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        db = self._connect()
        try:
            yield db
        finally:
            db.close()

    def _initialize(self) -> None:
        with self._connection() as db:
            db.execute("PRAGMA journal_mode=WAL")
            db.executescript(
                """
                CREATE TABLE IF NOT EXISTS splits (
                    split_id TEXT PRIMARY KEY,
                    idempotency_key_sha256 TEXT NOT NULL UNIQUE CHECK(length(idempotency_key_sha256)=64),
                    request_hash TEXT NOT NULL CHECK(length(request_hash)=64),
                    manifest_artifact_reference TEXT NOT NULL,
                    manifest_hash TEXT NOT NULL CHECK(length(manifest_hash)=64),
                    result_json TEXT NOT NULL,
                    event_reference TEXT NOT NULL UNIQUE
                );
                CREATE TABLE IF NOT EXISTS split_events (
                    event_id INTEGER PRIMARY KEY,
                    event_reference TEXT NOT NULL UNIQUE,
                    split_id TEXT NOT NULL UNIQUE,
                    arc_run_id TEXT NOT NULL,
                    event_json TEXT NOT NULL,
                    previous_event_hash TEXT NOT NULL CHECK(length(previous_event_hash)=64),
                    event_hash TEXT NOT NULL UNIQUE CHECK(length(event_hash)=64),
                    FOREIGN KEY(split_id) REFERENCES splits(split_id)
                );
                CREATE TRIGGER IF NOT EXISTS splits_no_update
                BEFORE UPDATE ON splits BEGIN SELECT RAISE(ABORT, 'SPLIT_APPEND_ONLY'); END;
                CREATE TRIGGER IF NOT EXISTS splits_no_delete
                BEFORE DELETE ON splits BEGIN SELECT RAISE(ABORT, 'SPLIT_APPEND_ONLY'); END;
                CREATE TRIGGER IF NOT EXISTS split_events_no_update
                BEFORE UPDATE ON split_events BEGIN SELECT RAISE(ABORT, 'SPLIT_EVENTS_APPEND_ONLY'); END;
                CREATE TRIGGER IF NOT EXISTS split_events_no_delete
                BEFORE DELETE ON split_events BEGIN SELECT RAISE(ABORT, 'SPLIT_EVENTS_APPEND_ONLY'); END;
                """
            )

    def object_path(self, digest: str) -> Path:
        if not _is_sha256(digest):
            raise SplitInputError("INVALID_SPLIT_OBJECT_SHA256")
        return self.objects / digest[:2] / f"{digest}.splitobj"

    def put_object(self, data: bytes) -> tuple[str, str]:
        if not isinstance(data, bytes):
            raise SplitInputError("SPLIT_OBJECT_MUST_BE_BYTES")
        if self.max_bytes is not None and len(data) > self.max_bytes:
            raise SplitLimitError("SPLIT_OBJECT_EXCEEDS_CONFIGURED_MAX_BYTES")
        digest = _sha256(data)
        destination = self.object_path(digest)
        destination.parent.mkdir(parents=True, exist_ok=True)
        with self._lock:
            if destination.exists():
                existing = destination.read_bytes()
                if existing != data or _sha256(existing) != digest:
                    raise SplitIntegrityError("EXISTING_SPLIT_OBJECT_MISMATCH")
            else:
                fd, temporary_name = tempfile.mkstemp(
                    prefix=f".{digest}.", suffix=".tmp", dir=str(destination.parent)
                )
                try:
                    with os.fdopen(fd, "wb") as stream:
                        stream.write(data)
                        stream.flush()
                        os.fsync(stream.fileno())
                    # Do not overwrite a pre-existing content-addressed object.
                    if destination.exists():
                        os.unlink(temporary_name)
                        existing = destination.read_bytes()
                        if existing != data or _sha256(existing) != digest:
                            raise SplitIntegrityError("CONCURRENT_SPLIT_OBJECT_MISMATCH")
                    else:
                        os.rename(temporary_name, destination)
                except Exception:
                    try:
                        os.unlink(temporary_name)
                    except FileNotFoundError:
                        pass
                    raise
            stored = destination.read_bytes()
            if stored != data or _sha256(stored) != digest:
                raise SplitIntegrityError("SPLIT_OBJECT_READBACK_MISMATCH")
        return f"sha256:{digest}", digest

    def read_object(self, artifact_reference: str) -> bytes:
        if not isinstance(artifact_reference, str) or not artifact_reference.startswith("sha256:"):
            raise SplitInputError("INVALID_SPLIT_OBJECT_REFERENCE")
        digest = artifact_reference[7:]
        path = self.object_path(digest)
        try:
            data = path.read_bytes()
        except OSError as exc:
            raise SplitIntegrityError("SPLIT_OBJECT_UNAVAILABLE") from exc
        if _sha256(data) != digest:
            raise SplitIntegrityError("SPLIT_OBJECT_HASH_MISMATCH")
        return data

    @staticmethod
    def _result_from_json(raw: str, *, replay: bool) -> SplitResult:
        try:
            value = json.loads(raw)
            value["segments"] = tuple(value["segments"])
            value["idempotent_replay"] = replay
            return SplitResult(**value)
        except (json.JSONDecodeError, TypeError, KeyError) as exc:
            raise SplitPersistenceError("PERSISTED_SPLIT_RESULT_INVALID") from exc

    def _find_by_key(self, key_hash: str) -> tuple[str, str, str] | None:
        with self._connection() as db:
            return db.execute(
                "SELECT split_id, request_hash, result_json FROM splits WHERE idempotency_key_sha256=?",
                (key_hash,),
            ).fetchone()

    def persist_split(
        self,
        *,
        proposed_result: dict[str, object],
        manifest_bytes: bytes,
        event_payload: dict[str, object],
        idempotency_key_sha256: str,
    ) -> SplitResult:
        if not _is_sha256(idempotency_key_sha256):
            raise SplitInputError("IDEMPOTENCY_KEY_HASH_INVALID")
        split_id = str(proposed_result["split_id"])
        request_hash = str(proposed_result["request_hash"])
        manifest_ref, manifest_hash = self.put_object(manifest_bytes)
        if manifest_hash != proposed_result.get("manifest_hash"):
            raise SplitIntegrityError("SPLIT_MANIFEST_HASH_MISMATCH_BEFORE_PERSISTENCE")
        event_bytes = _canonical_json(event_payload)
        previous_hash = str(event_payload["previous_event_hash"])
        event_hash = _event_hash(previous_hash, event_bytes)
        event_reference = str(event_payload["event_reference"])
        result_data = dict(proposed_result)
        result_data.update(
            {
                "manifest_artifact_reference": manifest_ref,
                "manifest_hash": manifest_hash,
                "event_reference": event_reference,
                "event_hash": event_hash,
                "previous_event_hash": previous_hash,
                "idempotent_replay": False,
            }
        )
        result_json = _canonical_json(result_data).decode("utf-8")
        with self._lock, self._connection() as db:
            try:
                db.execute("BEGIN IMMEDIATE")
                key_row = db.execute(
                    "SELECT split_id, request_hash, result_json FROM splits WHERE idempotency_key_sha256=?",
                    (idempotency_key_sha256,),
                ).fetchone()
                if key_row is not None:
                    if key_row[1] != request_hash:
                        raise IdempotencyConflictError("IDEMPOTENCY_CONFLICT")
                    db.commit()
                    return self._result_from_json(key_row[2], replay=True)
                split_row = db.execute(
                    "SELECT result_json, request_hash FROM splits WHERE split_id=?", (split_id,)
                ).fetchone()
                if split_row is not None:
                    if split_row[1] != request_hash:
                        raise SplitIntegrityError("SPLIT_ID_COLLISION")
                    db.commit()
                    return self._result_from_json(split_row[0], replay=True)
                db.execute(
                    "INSERT INTO splits(split_id,idempotency_key_sha256,request_hash,manifest_artifact_reference,manifest_hash,result_json,event_reference) VALUES(?,?,?,?,?,?,?)",
                    (split_id, idempotency_key_sha256, request_hash, manifest_ref, manifest_hash, result_json, event_reference),
                )
                db.execute(
                    "INSERT INTO split_events(event_reference,split_id,arc_run_id,event_json,previous_event_hash,event_hash) VALUES(?,?,?,?,?,?)",
                    (event_reference, split_id, str(proposed_result["arc_run_id"]), event_bytes.decode("utf-8"), previous_hash, event_hash),
                )
                db.commit()
            except Exception:
                if db.in_transaction:
                    db.rollback()
                raise
        result = self.read_split(split_id)
        if result is None:
            raise SplitPersistenceError("SPLIT_RESULT_READBACK_MISSING")
        return result

    def read_split(self, split_id: str) -> SplitResult | None:
        with self._connection() as db:
            row = db.execute("SELECT result_json FROM splits WHERE split_id=?", (split_id,)).fetchone()
        if row is None:
            return None
        return self._result_from_json(row[0], replay=False)

    def counts(self) -> tuple[int, int]:
        with self._connection() as db:
            split_count = db.execute("SELECT COUNT(*) FROM splits").fetchone()[0]
            event_count = db.execute("SELECT COUNT(*) FROM split_events").fetchone()[0]
        return int(split_count), int(event_count)

    def verify_split(self, split_id: str, conversion_store: object) -> bool:
        with self._connection() as db:
            row = db.execute(
                "SELECT s.result_json,s.manifest_artifact_reference,s.manifest_hash,s.event_reference,e.event_json,e.previous_event_hash,e.event_hash "
                "FROM splits s JOIN split_events e ON e.split_id=s.split_id WHERE s.split_id=?",
                (split_id,),
            ).fetchone()
        if row is None:
            raise SplitIntegrityError("SPLIT_RESULT_OR_EVENT_MISSING")
        result_json, manifest_ref, stored_manifest_hash, event_reference, event_json, previous_hash, stored_event_hash = row
        result = self._result_from_json(result_json, replay=False)
        if result.split_id != split_id:
            raise SplitIntegrityError("SPLIT_RESULT_ID_MISMATCH")
        manifest_bytes = self.read_object(manifest_ref)
        if _sha256(manifest_bytes) != stored_manifest_hash or stored_manifest_hash != result.manifest_hash:
            raise SplitIntegrityError("SPLIT_MANIFEST_HASH_MISMATCH")
        try:
            manifest = json.loads(manifest_bytes.decode("utf-8"))
            event = json.loads(event_json)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise SplitIntegrityError("SPLIT_MANIFEST_OR_EVENT_INVALID") from exc
        if _canonical_json(event) != event_json.encode("utf-8"):
            raise SplitIntegrityError("SPLIT_EVENT_CANONICAL_SERIALIZATION_MISMATCH")
        if _event_hash(previous_hash, event_json.encode("utf-8")) != stored_event_hash:
            raise SplitIntegrityError("SPLIT_EVENT_HASH_MISMATCH")
        if event_reference != result.event_reference or event.get("event_reference") != event_reference:
            raise SplitIntegrityError("SPLIT_EVENT_REFERENCE_MISMATCH")
        if stored_event_hash != result.event_hash or previous_hash != result.previous_event_hash:
            raise SplitIntegrityError("SPLIT_RESULT_EVENT_HASH_BINDING_MISMATCH")
        if event.get("canonical_engine_id") != ENGINE_ID or event.get("canonical_step_no") != STEP_NO:
            raise SplitIntegrityError("SPLIT_EVENT_CANONICAL_IDENTITY_MISMATCH")
        if event.get("request_hash") != result.request_hash or event.get("result_hash") != result.result_hash:
            raise SplitIntegrityError("SPLIT_EVENT_REQUEST_RESULT_HASH_MISMATCH")
        if event.get("manifest_hash") != result.manifest_hash:
            raise SplitIntegrityError("SPLIT_EVENT_MANIFEST_HASH_MISMATCH")
        request_payload = manifest.get("request")
        if not isinstance(request_payload, dict) or _hash_json(REQUEST_DOMAIN, request_payload) != result.request_hash:
            raise SplitIntegrityError("SPLIT_REQUEST_HASH_MISMATCH")
        expected_result_hash = _sha256(
            RESULT_DOMAIN + bytes.fromhex(result.request_hash) + bytes.fromhex(result.manifest_hash)
        )
        if expected_result_hash != result.result_hash:
            raise SplitIntegrityError("SPLIT_RESULT_HASH_MISMATCH")
        try:
            conversion_store.verify_conversion(result.conversion_id)
            persisted_conversion = conversion_store.read_conversion(result.conversion_id)
            if persisted_conversion is None:
                raise SplitIntegrityError("SPLIT_CONVERSION_RESULT_MISSING")
            parent = conversion_store.read_verified(result.parent_artifact_reference)
        except Exception as exc:
            if isinstance(exc, SplitError):
                raise
            raise SplitIntegrityError("SPLIT_CONVERSION_PREDECESSOR_NOT_VERIFIED") from exc
        if _get(persisted_conversion, "event_hash") != result.conversion_event_hash:
            raise SplitIntegrityError("SPLIT_CONVERSION_EVENT_HASH_MISMATCH")
        if _get(persisted_conversion, "arc_run_id") != result.arc_run_id or _get(persisted_conversion, "input_id") != result.input_id:
            raise SplitIntegrityError("SPLIT_CONVERSION_RUN_BINDING_MISMATCH")
        if len(parent) != result.parent_byte_length or _sha256(parent) != result.parent_sha256:
            raise SplitIntegrityError("SPLIT_PARENT_HASH_OR_LENGTH_MISMATCH")
        if manifest.get("parent", {}).get("sha256") != result.parent_sha256:
            raise SplitIntegrityError("SPLIT_MANIFEST_PARENT_BINDING_MISMATCH")
        if manifest.get("segments") != list(result.segments):
            raise SplitIntegrityError("SPLIT_MANIFEST_SEGMENT_BINDING_MISMATCH")
        rebuilt = bytearray()
        cursor = 0
        for expected_ordinal, segment in enumerate(result.segments):
            kind = segment.get("kind")
            start = segment.get("start_byte")
            end = segment.get("end_byte")
            if kind not in ("PART", "PRESERVED"):
                raise SplitIntegrityError("SPLIT_SEGMENT_KIND_INVALID")
            if type(start) is not int or type(end) is not int or start != cursor or end < start or end > len(parent):
                raise SplitIntegrityError("SPLIT_SPAN_GAP_OVERLAP_OR_RANGE_INVALID")
            if segment.get("ordinal") != expected_ordinal:
                raise SplitIntegrityError("SPLIT_SEGMENT_ORDER_INVALID")
            data = self.read_object(str(segment.get("content_reference")))
            if len(data) != end - start or _sha256(data) != segment.get("content_sha256"):
                raise SplitIntegrityError("SPLIT_SEGMENT_CONTENT_MISMATCH")
            if data != parent[start:end]:
                raise SplitIntegrityError("SPLIT_SEGMENT_SOURCE_SPAN_MISMATCH")
            rebuilt.extend(data)
            cursor = end
        if cursor != len(parent):
            raise SplitIntegrityError("SPLIT_SOURCE_COVERAGE_INCOMPLETE")
        rebuilt_bytes = bytes(rebuilt)
        if rebuilt_bytes != parent or _sha256(rebuilt_bytes) != result.reconstructed_sha256:
            raise SplitIntegrityError("SPLIT_REBUILD_MISMATCH")
        if result.reconstructed_sha256 != result.parent_sha256 or not result.bytewise_reconstruction_verified:
            raise SplitIntegrityError("SPLIT_RECONSTRUCTION_PROOF_INVALID")
        if result.previous_event_hash != result.conversion_event_hash:
            raise SplitIntegrityError("SPLIT_CONVERT_PREDECESSOR_BINDING_MISMATCH")
        if result.execution_profile != EXECUTION_PROFILE or result.held is not True:
            raise SplitIntegrityError("SPLIT_TEST_ONLY_HOLD_STATE_MISMATCH")
        return True


class SplitEngine:
    """Decompose one persisted TEST_ONLY CONVERT parent into byte-exact segments."""

    def __init__(self, store: SplitStore, *, max_parent_bytes: int | None = None) -> None:
        if not isinstance(store, SplitStore):
            raise SplitInputError("SPLIT_STORE_INVALID")
        if max_parent_bytes is not None and (type(max_parent_bytes) is not int or max_parent_bytes < 0):
            raise SplitInputError("MAX_PARENT_BYTES_INVALID")
        self.store = store
        self.max_parent_bytes = max_parent_bytes

    @staticmethod
    def _verify_conversion(conversion_result: object, conversion_store: object) -> tuple[dict[str, object], bytes]:
        expected = {
            "canonical_engine_id": "003",
            "canonical_step_no": 3,
            "engine_name": "CONVERT",
            "engine_class": "SPINE",
            "execution_profile": "TEST_ONLY",
            "outcome": "FIRED",
            "conversion_state": "DERIVED_UNVERIFIED",
        }
        for field, value in expected.items():
            if _get(conversion_result, field) != value:
                raise SplitInputError(f"SPLIT_CONVERT_{field.upper()}_MISMATCH")
        required = (
            "conversion_id", "arc_run_id", "input_id", "output_artifact_reference",
            "output_bytes_sha256", "output_byte_length", "raw_artifact_reference",
            "raw_bytes_sha256", "conversion_event_reference", "event_hash", "conversion_profile",
        )
        values: dict[str, object] = {}
        for field in required:
            value = _get(conversion_result, field)
            if value is None or value == "":
                raise SplitInputError(f"SPLIT_CONVERT_{field.upper()}_MISSING")
            values[field] = value
        if not _is_sha256(values["output_bytes_sha256"]) or not _is_sha256(values["raw_bytes_sha256"]) or not _is_sha256(values["event_hash"]):
            raise SplitInputError("SPLIT_CONVERT_HASH_INVALID")
        try:
            conversion_store.verify_conversion(str(values["conversion_id"]))
            persisted = conversion_store.read_conversion(str(values["conversion_id"]))
            if persisted is None:
                raise SplitInputError("SPLIT_CONVERSION_RESULT_MISSING")
            stable_fields = (
                "canonical_engine_id", "canonical_step_no", "conversion_id", "arc_run_id", "input_id",
                "output_artifact_reference", "output_bytes_sha256", "output_byte_length",
                "raw_artifact_reference", "raw_bytes_sha256", "conversion_event_reference", "event_hash",
                "conversion_profile", "execution_profile", "outcome",
            )
            for field in stable_fields:
                if _get(persisted, field) != _get(conversion_result, field):
                    raise SplitInputError(f"SPLIT_CONVERT_SUPPLIED_RESULT_DIFFERS_FROM_PERSISTED_{field.upper()}")
            parent = conversion_store.read_verified(str(values["output_artifact_reference"]))
        except SplitError:
            raise
        except Exception as exc:
            raise SplitIntegrityError("SPLIT_CONVERT_PREDECESSOR_NOT_VERIFIED") from exc
        if len(parent) != values["output_byte_length"] or _sha256(parent) != values["output_bytes_sha256"]:
            raise SplitIntegrityError("SPLIT_PARENT_HASH_OR_LENGTH_MISMATCH")
        return values, parent

    @staticmethod
    def _segment_descriptors(parent: bytes, profile: SplitProfile, *, utf8_text: bool) -> tuple[list[dict[str, object]], str]:
        if len(parent) == 0:
            return [], "HELD_EMPTY_INPUT_REPRESENTATION_OPEN"
        delimiter = profile.delimiter
        if delimiter is None:
            raw_segments = [("PART", 0, len(parent), parent)]
            status = "HELD_ATOMICITY_UNPROVED"
        else:
            raw_segments: list[tuple[str, int, int, bytes]] = []
            cursor = 0
            found = False
            while True:
                position = parent.find(delimiter, cursor)
                if position < 0:
                    break
                found = True
                if position > cursor:
                    raw_segments.append(("PART", cursor, position, parent[cursor:position]))
                delimiter_end = position + len(delimiter)
                raw_segments.append(("PRESERVED", position, delimiter_end, parent[position:delimiter_end]))
                cursor = delimiter_end
                if len(raw_segments) > profile.max_segments:
                    raise SplitLimitError("SPLIT_MAX_SEGMENTS_EXCEEDED")
            if cursor < len(parent):
                raw_segments.append(("PART", cursor, len(parent), parent[cursor:]))
            if not found:
                raw_segments = [("PART", 0, len(parent), parent)]
                status = "HELD_ATOMICITY_UNPROVED"
            else:
                status = "HELD_TEST_ONLY_PROFILE_NOT_APPROVED"
        if len(raw_segments) > profile.max_segments:
            raise SplitLimitError("SPLIT_MAX_SEGMENTS_EXCEEDED")
        if utf8_text:
            try:
                parent.decode("utf-8", errors="strict")
            except UnicodeDecodeError as exc:
                raise SplitIntegrityError("SPLIT_CONVERT_TEXT_OUTPUT_IS_NOT_VALID_UTF8") from exc
            for _, start, end, _ in raw_segments:
                if not _utf8_boundary(parent, start) or not _utf8_boundary(parent, end):
                    raise SplitInputError("SPLIT_UTF8_BOUNDARY_INVALID")
        return raw_segments, status

    def split(
        self,
        conversion_result: object,
        conversion_store: object,
        *,
        profile: SplitProfile,
        idempotency_key: str,
    ) -> SplitResult:
        if not isinstance(profile, SplitProfile):
            raise SplitInputError("SPLIT_PROFILE_INVALID")
        if profile.approval_state != PROFILE_STATUS:
            raise SplitInputError("SPLIT_PROFILE_NOT_TEST_ONLY_FIXTURE")
        idempotency_key = _required_text("idempotency_key", idempotency_key)
        conversion, parent = self._verify_conversion(conversion_result, conversion_store)
        if self.max_parent_bytes is not None and len(parent) > self.max_parent_bytes:
            raise SplitLimitError("SPLIT_PARENT_EXCEEDS_CONFIGURED_MAX_BYTES")
        if profile.delimiter is not None and len(profile.delimiter) > len(parent) and parent:
            # It is still a valid no-match fixture; this is not an error.
            pass
        utf8_text = conversion["conversion_profile"] == "TEXT_NFC_UTF8_V1"
        raw_segments, resolution_status = self._segment_descriptors(parent, profile, utf8_text=utf8_text)
        idempotency_hash = _sha256(b"PRIME-SPLIT-TEST-ONLY-IDEMPOTENCY-V1\0" + idempotency_key.encode("utf-8"))
        request_payload: dict[str, object] = {
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "arc_run_id": conversion["arc_run_id"],
            "input_id": conversion["input_id"],
            "parent_artifact_reference": conversion["output_artifact_reference"],
            "parent_sha256": conversion["output_bytes_sha256"],
            "parent_byte_length": len(parent),
            "raw_artifact_reference": conversion["raw_artifact_reference"],
            "raw_bytes_sha256": conversion["raw_bytes_sha256"],
            "conversion_id": conversion["conversion_id"],
            "conversion_event_reference": conversion["conversion_event_reference"],
            "conversion_event_hash": conversion["event_hash"],
            "profile": profile.manifest_value(),
        }
        request_hash = _hash_json(REQUEST_DOMAIN, request_payload)
        split_id = "SPL-" + request_hash[:32]
        segment_descriptors: list[dict[str, object]] = []
        reconstructed = bytearray()
        cursor = 0
        part_count = 0
        preserved_count = 0
        for ordinal, (kind, start, end, data) in enumerate(raw_segments):
            if start != cursor or end < start or end - start != len(data):
                raise SplitIntegrityError("SPLIT_SOURCE_COVERAGE_GAP_OVERLAP_OR_LENGTH_INVALID")
            if parent[start:end] != data:
                raise SplitIntegrityError("SPLIT_SEGMENT_DOES_NOT_MATCH_PARENT")
            content_ref, content_hash = self.store.put_object(data)
            segment_descriptors.append(
                {
                    "ordinal": ordinal,
                    "kind": kind,
                    "start_byte": start,
                    "end_byte": end,
                    "byte_length": len(data),
                    "content_reference": content_ref,
                    "content_sha256": content_hash,
                }
            )
            reconstructed.extend(data)
            cursor = end
            if kind == "PART":
                part_count += 1
            else:
                preserved_count += 1
        if cursor != len(parent) and len(parent) != 0:
            raise SplitIntegrityError("SPLIT_SOURCE_COVERAGE_INCOMPLETE")
        rebuilt = bytes(reconstructed)
        if rebuilt != parent or _sha256(rebuilt) != _sha256(parent):
            raise SplitIntegrityError("SPLIT_REBUILD_MISMATCH")
        if not parent and segment_descriptors:
            raise SplitIntegrityError("SPLIT_EMPTY_PARENT_HAS_SEGMENTS")
        held = True  # all profiles in this module are explicitly unapproved TEST_ONLY fixtures.
        manifest: dict[str, object] = {
            "schema_id": "PRIME-SPLIT-MANIFEST-TEST-ONLY",
            "schema_version": "0.1.0",
            "engine": {
                "canonical_engine_id": ENGINE_ID,
                "canonical_step_no": STEP_NO,
                "engine_name": ENGINE_NAME,
                "engine_class": ENGINE_CLASS,
                "implementation_version": IMPLEMENTATION_VERSION,
                "execution_profile": EXECUTION_PROFILE,
            },
            "arc_run_id": conversion["arc_run_id"],
            "input_id": conversion["input_id"],
            "parent": {
                "artifact_reference": conversion["output_artifact_reference"],
                "sha256": conversion["output_bytes_sha256"],
                "byte_length": len(parent),
            },
            "raw_source": {
                "artifact_reference": conversion["raw_artifact_reference"],
                "sha256": conversion["raw_bytes_sha256"],
            },
            "conversion": {
                "conversion_id": conversion["conversion_id"],
                "event_reference": conversion["conversion_event_reference"],
                "event_hash": conversion["event_hash"],
                "profile": conversion["conversion_profile"],
            },
            "profile": profile.manifest_value(),
            "segments": segment_descriptors,
            "reconstruction": {
                "byte_length": len(rebuilt),
                "sha256": _sha256(rebuilt),
                "bytewise_equal_to_parent": rebuilt == parent,
            },
            "resolution_status": resolution_status,
            "held": held,
            "request": request_payload,
        }
        manifest_bytes = _canonical_json(manifest)
        manifest_hash = _sha256(manifest_bytes)
        result_hash = _sha256(RESULT_DOMAIN + bytes.fromhex(request_hash) + bytes.fromhex(manifest_hash))
        before_state_hash = _sha256(STATE_DOMAIN + bytes.fromhex(conversion["event_hash"]) + bytes.fromhex(conversion["output_bytes_sha256"]))
        after_state_hash = _sha256(STATE_DOMAIN + bytes.fromhex(before_state_hash) + bytes.fromhex(manifest_hash))
        event_reference = "SPLIT-EVT-" + request_hash[:24]
        event_payload = {
            "event_type": "ENGINE_STEP",
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "engine_name": ENGINE_NAME,
            "engine_class": ENGINE_CLASS,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "outcome": OUTCOME,
            "arc_run_id": conversion["arc_run_id"],
            "input_id": conversion["input_id"],
            "parent_sha256": conversion["output_bytes_sha256"],
            "manifest_hash": manifest_hash,
            "request_hash": request_hash,
            "result_hash": result_hash,
            "previous_event_hash": conversion["event_hash"],
            "event_reference": event_reference,
            "resolution_status": resolution_status,
            "held": held,
        }
        proposed_result: dict[str, object] = {
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "engine_name": ENGINE_NAME,
            "engine_class": ENGINE_CLASS,
            "implementation_class": IMPLEMENTATION_CLASS,
            "implementation_version": IMPLEMENTATION_VERSION,
            "mssv_version": MSSV_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "outcome": OUTCOME,
            "split_id": split_id,
            "arc_run_id": str(conversion["arc_run_id"]),
            "input_id": str(conversion["input_id"]),
            "parent_artifact_reference": str(conversion["output_artifact_reference"]),
            "parent_sha256": str(conversion["output_bytes_sha256"]),
            "parent_byte_length": len(parent),
            "raw_artifact_reference": str(conversion["raw_artifact_reference"]),
            "raw_bytes_sha256": str(conversion["raw_bytes_sha256"]),
            "conversion_id": str(conversion["conversion_id"]),
            "conversion_event_reference": str(conversion["conversion_event_reference"]),
            "conversion_event_hash": str(conversion["event_hash"]),
            "profile_id": profile.profile_id,
            "profile_version": profile.version,
            "grammar_id": profile.grammar_id,
            "grammar_version": profile.grammar_version,
            "segments": segment_descriptors,
            "part_count": part_count,
            "preserved_count": preserved_count,
            "resolution_status": resolution_status,
            "held": held,
            "reconstructed_sha256": _sha256(rebuilt),
            "bytewise_reconstruction_verified": rebuilt == parent,
            "request_hash": request_hash,
            "manifest_hash": manifest_hash,
            "result_hash": result_hash,
            "before_state_hash": before_state_hash,
            "after_state_hash": after_state_hash,
        }
        result = self.store.persist_split(
            proposed_result=proposed_result,
            manifest_bytes=manifest_bytes,
            event_payload=event_payload,
            idempotency_key_sha256=idempotency_hash,
        )
        if not self.store.verify_split(result.split_id, conversion_store):
            raise SplitIntegrityError("SPLIT_POST_PERSISTENCE_VERIFICATION_FAILED")
        return result


__all__ = [
    "ENGINE_ID", "ENGINE_NAME", "ENGINE_ACRONYM", "STEP_NO", "ENGINE_CLASS",
    "IMPLEMENTATION_CLASS", "IMPLEMENTATION_VERSION", "MSSV_VERSION", "EXECUTION_PROFILE",
    "PROFILE_STATUS", "SplitProfile", "SplitResult", "SplitStore", "SplitEngine",
    "SplitError", "SplitInputError", "SplitIntegrityError", "SplitPersistenceError",
    "IdempotencyConflictError", "SplitLimitError",
]
