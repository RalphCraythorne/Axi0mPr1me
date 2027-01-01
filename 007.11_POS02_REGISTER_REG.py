"""PRIME engine 002 — REGISTER, firing position 02 (SPINE).

MSSV authority: V2.0.0 OWNER-RATIFIED, §§3.1, 4, 8, 11, 12, 14–18.
Owning implementation item: 007 — PRIME Runtime Core.
Contract/test owner: 009 — Semantic Tester (contract still to be formally ratified).
Proposed file identity: 007.11.
Execution profile: TEST_ONLY. This module is not a production binding.

REGISTER assigns a stable input identity, binds that input to an already-opened
ARC run, and persists arrival metadata and a registration event. It consumes a
RECEIVE receipt and verifies the referenced immutable raw artifact. It does not
capture or transform bytes, create claims or ten-field records, allocate record
SEQUENCE, decide truth, or control the ARC lifecycle.

The input-ID scheme, metadata schema, local persistence schema, and event
canonicalization in this module are explicitly TEST_ONLY implementation
choices. They are not represented as owner-ratified production controlled
artifacts. The event journal is a local test sink anchored to the supplied
ARC_OPEN digest; it is not the canonical ARC event store or a 41-event ARC.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Iterator, Mapping

ENGINE_ID = "002"
ENGINE_NAME = "REGISTER"
ENGINE_ACRONYM = "REG"  # Filename alias only.
STEP_NO = 2
ENGINE_CLASS = "SPINE"
IMPLEMENTATION_CLASS = "ExternalHarvest"
IMPLEMENTATION_VERSION = "0.1.0"
MSSV_VERSION = "2.0.0"
EXECUTION_PROFILE = "TEST_ONLY"
REGISTRATION_STATE = "UNVERIFIED"
OUTCOME = "FIRED"
ACTIVATION_DECISION = "MANDATORY"

# These versions and schemes identify this isolated implementation only.
TEST_ONLY_SCHEMA_VERSIONS = {
    "registration_envelope": "TEST_ONLY-1.0.0",
    "arrival_metadata": "TEST_ONLY-1.0.0",
    "registration_event": "TEST_ONLY-1.0.0",
}
TEST_ONLY_POLICY_VERSIONS = {
    "input_identity": "TEST_ONLY_SHA256_V1",
    "idempotency": "TEST_ONLY_KEY_AND_RAW_HASH_V1",
    "authorization": "TEST_ONLY_ASSERTED_CONTEXT_V1",
    "event_canonicalization": "PYTHON_SORTED_JSON_TEST_ONLY_NOT_RFC8785",
}

_INPUT_ID_DOMAIN = b"AXI0MPR1ME-REGISTER-INPUT-ID-TEST-v1\0"
_IDEMPOTENCY_DOMAIN = b"AXI0MPR1ME-REGISTER-IDEMPOTENCY-TEST-v1\0"
_REQUEST_DOMAIN = b"AXI0MPR1ME-REGISTER-REQUEST-TEST-v1\0"
_RESULT_DOMAIN = b"AXI0MPR1ME-REGISTER-RESULT-TEST-v1\0"
_EVENT_DOMAIN = b"AXI0MPR1ME-EVENT-v1\0"
_STATE_DOMAIN = b"AXI0MPR1ME-REGISTER-STATE-TEST-v1\0"
_ZERO_HASH = "0" * 64
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_ARC_RUN_RE = re.compile(r"^ARC-[A-Za-z0-9][A-Za-z0-9._:-]{0,126}$")
_MAX_IDEMPOTENCY_KEY_BYTES = 4096


class RegisterError(Exception):
    """Base class for REGISTER failures."""


class RegisterInputError(RegisterError):
    """A required input or metadata value is invalid."""


class RawArtifactIntegrityError(RegisterError):
    """The RECEIVE artifact is missing or fails byte/hash verification."""


class ArcContextError(RegisterError):
    """The supplied TEST_ONLY ARC_OPEN evidence is missing or inconsistent."""


class RequestContextError(RegisterError):
    """The TEST_ONLY request/caller context is missing or malformed."""


class IdempotencyConflictError(RegisterError):
    """An idempotency key was reused with different raw bytes."""


class RegistrationConflictError(RegisterError):
    """The run/input identity conflicts with an existing registration."""


class RegistrationPersistenceError(RegisterError):
    """Persistence or independent read-back failed."""


class RegistrationEventIntegrityError(RegisterError):
    """A persisted registration event or event hash does not verify."""


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _frame(data: bytes) -> bytes:
    if len(data) > 0xFFFFFFFF:
        raise RegisterInputError("FRAMED_VALUE_TOO_LARGE")
    return len(data).to_bytes(4, "big") + data


def _is_sha256(value: object) -> bool:
    return isinstance(value, str) and bool(_SHA256_RE.fullmatch(value))


def _canonical_json(value: object) -> bytes:
    """Deterministic TEST_ONLY JSON; intentionally not claimed as RFC 8785 JCS."""
    try:
        rendered = json.dumps(
            value,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
        return rendered.encode("utf-8", errors="strict")
    except (TypeError, ValueError, UnicodeEncodeError) as exc:
        raise RegisterInputError("VALUE_NOT_CANONICAL_JSON_SERIALIZABLE") from exc


def _hash_json(domain: bytes, value: object) -> str:
    return _sha256(domain + _frame(_canonical_json(value)))


def _input_id_for(key_hash: str, raw_hash: str) -> str:
    material = _INPUT_ID_DOMAIN + bytes.fromhex(key_hash) + bytes.fromhex(raw_hash)
    return "IN-" + _sha256(material)


def _state_hash_for(input_id: str, arc_run_id: str, raw_hash: str, request_hash: str) -> str:
    return _sha256(
        _STATE_DOMAIN
        + b"REGISTERED\0"
        + _frame(input_id.encode("ascii"))
        + _frame(arc_run_id.encode("utf-8"))
        + bytes.fromhex(raw_hash)
        + bytes.fromhex(request_hash)
    )


def _result_hash_for(
    input_id: str, arc_run_id: str, raw_hash: str, request_hash: str, after_state_hash: str
) -> str:
    return _sha256(
        _RESULT_DOMAIN
        + _frame(input_id.encode("ascii"))
        + _frame(arc_run_id.encode("utf-8"))
        + bytes.fromhex(raw_hash)
        + bytes.fromhex(request_hash)
        + bytes.fromhex(after_state_hash)
        + _frame(REGISTRATION_STATE.encode("ascii"))
    )


def _nonempty_text(name: str, value: object, *, max_bytes: int = 8192) -> str:
    if not isinstance(value, str) or not value or not value.strip():
        raise RegisterInputError(f"{name.upper()}_MUST_BE_NONEMPTY_TEXT")
    try:
        encoded = value.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise RegisterInputError(f"{name.upper()}_MUST_BE_VALID_UNICODE") from exc
    if len(encoded) > max_bytes:
        raise RegisterInputError(f"{name.upper()}_EXCEEDS_MAX_BYTES")
    return value


def _optional_text(name: str, value: object, *, max_bytes: int = 8192) -> str | None:
    if value is None:
        return None
    return _nonempty_text(name, value, max_bytes=max_bytes)


def _utc_timestamp(value: datetime) -> str:
    if not isinstance(value, datetime):
        raise RegisterInputError("CLOCK_MUST_RETURN_DATETIME")
    if value.tzinfo is None or value.utcoffset() is None:
        raise RegisterInputError("CLOCK_DATETIME_MUST_BE_TIMEZONE_AWARE")
    return value.astimezone(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


@dataclass(frozen=True)
class ArcOpenEvidence:
    """TEST_ONLY evidence that ARC ORC already opened and read back a run.

    A caller-created instance is not cryptographic proof of ARC authority. This
    structure exists to exercise REGISTER's required precondition in isolation.
    """

    arc_run_id: str
    execution_profile: str
    event_reference: str
    event_hash: str
    raw_bytes_sha256: str
    persisted: bool
    readback_verified: bool
    event_type: str = "ARC_OPEN"


@dataclass(frozen=True)
class RequestContext:
    """TEST_ONLY asserted caller context; it does not authenticate a principal."""

    principal_id: str
    authentication_reference: str
    authorization_reference: str
    authorization_scope: str
    trust_status: str = "TEST_ONLY_ASSERTED"


@dataclass(frozen=True)
class ArrivalMetadata:
    """Arrival fields external to the canonical ten-field PRIME record."""

    arrival_channel: str
    acquisition_adapter: str
    supplied_source_time: str | None = None
    external_source_reference: str | None = None


@dataclass(frozen=True)
class RegistrationResult:
    """REGISTER result envelope; none of these properties are record fields."""

    canonical_engine_id: str
    canonical_step_no: int
    engine_name: str
    engine_class: str
    implementation_class: str
    implementation_version: str
    mssv_version: str
    execution_profile: str
    outcome: str
    input_id: str
    arc_run_id: str
    raw_artifact_reference: str
    raw_bytes_sha256: str
    raw_byte_length: int
    receive_implementation_version: str
    receive_request_hash: str
    receive_result_hash: str
    declared_media_type: str | None
    declared_encoding: str | None
    arrival_metadata: dict[str, object]
    request_context: dict[str, str]
    idempotency_key_sha256: str
    registration_state: str
    registration_event_reference: str
    event_hash: str
    previous_event_hash: str
    arc_open_event_reference: str
    arc_open_event_hash: str
    request_hash: str
    result_hash: str
    before_state_hash: str
    after_state_hash: str
    schema_versions: dict[str, str]
    policy_versions: dict[str, str]
    event_canonicalization: str
    event_chain_status: str
    idempotent_replay: bool


class RegistrationStore:
    """SQLite TEST_ONLY store for registration envelopes and local event receipts.

    The database uses atomic transactions, an exclusive idempotency key, a
    unique ARC run binding, and no-update/no-delete triggers. It is deliberately
    separate from the canonical PRIME record ledger and does not allocate a
    record SEQUENCE.
    """

    def __init__(self, database_path: str | os.PathLike[str]) -> None:
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(
            self.database_path,
            timeout=30.0,
            isolation_level=None,
        )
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
                CREATE TABLE IF NOT EXISTS registration_events (
                    event_id INTEGER PRIMARY KEY,
                    event_reference TEXT NOT NULL UNIQUE,
                    arc_run_id TEXT NOT NULL UNIQUE,
                    event_json TEXT NOT NULL,
                    previous_event_hash TEXT NOT NULL CHECK(length(previous_event_hash) = 64),
                    event_hash TEXT NOT NULL UNIQUE CHECK(length(event_hash) = 64)
                );

                CREATE TABLE IF NOT EXISTS registrations (
                    input_id TEXT PRIMARY KEY,
                    arc_run_id TEXT NOT NULL UNIQUE,
                    idempotency_key_sha256 TEXT NOT NULL UNIQUE
                        CHECK(length(idempotency_key_sha256) = 64),
                    raw_bytes_sha256 TEXT NOT NULL CHECK(length(raw_bytes_sha256) = 64),
                    raw_artifact_reference TEXT NOT NULL,
                    raw_byte_length INTEGER NOT NULL CHECK(raw_byte_length >= 0),
                    request_hash TEXT NOT NULL CHECK(length(request_hash) = 64),
                    result_hash TEXT NOT NULL CHECK(length(result_hash) = 64),
                    event_reference TEXT NOT NULL UNIQUE,
                    result_json TEXT NOT NULL,
                    FOREIGN KEY(event_reference)
                        REFERENCES registration_events(event_reference)
                );

                CREATE TRIGGER IF NOT EXISTS registrations_no_update
                BEFORE UPDATE ON registrations
                BEGIN SELECT RAISE(ABORT, 'REGISTER_REGISTRATIONS_APPEND_ONLY'); END;

                CREATE TRIGGER IF NOT EXISTS registrations_no_delete
                BEFORE DELETE ON registrations
                BEGIN SELECT RAISE(ABORT, 'REGISTER_REGISTRATIONS_APPEND_ONLY'); END;

                CREATE TRIGGER IF NOT EXISTS registration_events_no_update
                BEFORE UPDATE ON registration_events
                BEGIN SELECT RAISE(ABORT, 'REGISTER_EVENTS_APPEND_ONLY'); END;

                CREATE TRIGGER IF NOT EXISTS registration_events_no_delete
                BEFORE DELETE ON registration_events
                BEGIN SELECT RAISE(ABORT, 'REGISTER_EVENTS_APPEND_ONLY'); END;
                """
            )

    @staticmethod
    def _result_from_json(raw_json: str, *, idempotent_replay: bool) -> RegistrationResult:
        try:
            data = json.loads(raw_json)
            data["idempotent_replay"] = idempotent_replay
            return RegistrationResult(**data)
        except (json.JSONDecodeError, TypeError, KeyError) as exc:
            raise RegistrationPersistenceError("PERSISTED_REGISTER_RESULT_INVALID") from exc

    def persist_registration(
        self,
        *,
        proposed_result: dict[str, object],
        event_payload_base: dict[str, object],
    ) -> RegistrationResult:
        """Atomically persist one result and a local event, then read it back."""
        key_hash = str(proposed_result["idempotency_key_sha256"])
        raw_hash = str(proposed_result["raw_bytes_sha256"])
        input_id = str(proposed_result["input_id"])
        arc_run_id = str(proposed_result["arc_run_id"])

        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute(
                "SELECT raw_bytes_sha256, result_json FROM registrations "
                "WHERE idempotency_key_sha256 = ?",
                (key_hash,),
            ).fetchone()
            if prior is not None:
                if prior[0] != raw_hash:
                    raise IdempotencyConflictError("IDEMPOTENCY_CONFLICT")
                db.commit()
                result = self._result_from_json(prior[1], idempotent_replay=True)
                self.verify_registration(result.input_id)
                return result

            run_prior = db.execute(
                "SELECT input_id FROM registrations WHERE arc_run_id = ?",
                (arc_run_id,),
            ).fetchone()
            if run_prior is not None:
                raise RegistrationConflictError("ARC_RUN_ALREADY_HAS_REGISTERED_INPUT")

            event_id = int(
                db.execute("SELECT COALESCE(MAX(event_id), 0) + 1 FROM registration_events").fetchone()[0]
            )
            event_reference = f"TEST-REG-EVENT:{event_id:020d}"
            previous_event_hash = str(event_payload_base["previous_event_hash"])
            event_payload = dict(event_payload_base)
            event_payload["event_reference"] = event_reference
            event_payload["event_id"] = event_id
            event_json_bytes = _canonical_json(event_payload)
            event_json = event_json_bytes.decode("utf-8")
            event_hash = _sha256(
                _EVENT_DOMAIN + bytes.fromhex(previous_event_hash) + event_json_bytes
            )

            proposed_result = dict(proposed_result)
            proposed_result["registration_event_reference"] = event_reference
            proposed_result["event_hash"] = event_hash
            proposed_result["previous_event_hash"] = previous_event_hash
            proposed_result["idempotent_replay"] = False
            result_json = _canonical_json(proposed_result).decode("utf-8")

            db.execute(
                "INSERT INTO registration_events "
                "(event_id, event_reference, arc_run_id, event_json, previous_event_hash, event_hash) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (event_id, event_reference, arc_run_id, event_json,
                 previous_event_hash, event_hash),
            )
            db.execute(
                "INSERT INTO registrations "
                "(input_id, arc_run_id, idempotency_key_sha256, raw_bytes_sha256, "
                "raw_artifact_reference, raw_byte_length, request_hash, result_hash, "
                "event_reference, result_json) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    input_id,
                    arc_run_id,
                    key_hash,
                    raw_hash,
                    proposed_result["raw_artifact_reference"],
                    proposed_result["raw_byte_length"],
                    proposed_result["request_hash"],
                    proposed_result["result_hash"],
                    event_reference,
                    result_json,
                ),
            )
            db.commit()
        except (IdempotencyConflictError, RegistrationConflictError):
            if db.in_transaction:
                db.rollback()
            raise
        except sqlite3.IntegrityError as exc:
            if db.in_transaction:
                db.rollback()
            if "arc_run_id" in str(exc):
                raise RegistrationConflictError("ARC_RUN_ALREADY_HAS_REGISTERED_INPUT") from exc
            raise RegistrationPersistenceError("REGISTER_ATOMIC_PERSISTENCE_CONFLICT") from exc
        except Exception:
            if db.in_transaction:
                db.rollback()
            raise
        finally:
            db.close()

        # Independent database read-back, including event hash recomputation.
        result = self.read_registration(input_id)
        if result is None:
            raise RegistrationPersistenceError("REGISTER_RESULT_READBACK_MISSING")
        self.verify_registration(input_id)
        return result

    def read_registration(self, input_id: str) -> RegistrationResult | None:
        with self._connection() as db:
            row = db.execute(
                "SELECT result_json FROM registrations WHERE input_id = ?", (input_id,)
            ).fetchone()
        if row is None:
            return None
        return self._result_from_json(row[0], idempotent_replay=False)

    def verify_registration(self, input_id: str) -> bool:
        with self._connection() as db:
            row = db.execute(
                "SELECT r.result_json, r.event_reference, e.event_json, "
                "e.previous_event_hash, e.event_hash "
                "FROM registrations r JOIN registration_events e "
                "ON e.event_reference = r.event_reference WHERE r.input_id = ?",
                (input_id,),
            ).fetchone()
        if row is None:
            raise RegistrationPersistenceError("REGISTER_RESULT_OR_EVENT_MISSING")
        result_json, event_reference, event_json, previous_hash, stored_event_hash = row
        try:
            result_data = json.loads(result_json)
            event_data = json.loads(event_json)
            event_bytes = _canonical_json(event_data)
        except (json.JSONDecodeError, RegisterInputError) as exc:
            raise RegistrationEventIntegrityError("REGISTER_EVENT_SERIALIZATION_INVALID") from exc
        recomputed_event_hash = _sha256(
            _EVENT_DOMAIN + bytes.fromhex(previous_hash) + event_bytes
        )
        if recomputed_event_hash != stored_event_hash:
            raise RegistrationEventIntegrityError("REGISTER_EVENT_HASH_MISMATCH")
        if event_data.get("event_reference") != event_reference:
            raise RegistrationEventIntegrityError("REGISTER_EVENT_REFERENCE_MISMATCH")
        if event_data.get("previous_event_hash") != previous_hash:
            raise RegistrationEventIntegrityError("REGISTER_EVENT_PREVIOUS_HASH_MISMATCH")
        if result_data.get("previous_event_hash") != previous_hash:
            raise RegistrationEventIntegrityError("REGISTER_RESULT_PREVIOUS_HASH_MISMATCH")
        if result_data.get("arc_open_event_hash") != previous_hash:
            raise RegistrationEventIntegrityError("REGISTER_ARC_OPEN_ANCHOR_MISMATCH")
        if not _is_sha256(result_data.get("idempotency_key_sha256")):
            raise RegistrationEventIntegrityError("REGISTER_IDEMPOTENCY_HASH_INVALID")
        if not _is_sha256(result_data.get("raw_bytes_sha256")):
            raise RegistrationEventIntegrityError("REGISTER_RAW_HASH_INVALID")
        if result_data.get("input_id") != _input_id_for(
            result_data.get("idempotency_key_sha256", ""),
            result_data.get("raw_bytes_sha256", ""),
        ):
            raise RegistrationEventIntegrityError("REGISTER_INPUT_ID_DERIVATION_MISMATCH")
        expected_request_payload = {
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "input_id": result_data.get("input_id"),
            "arc_run_id": result_data.get("arc_run_id"),
            "raw_artifact_reference": result_data.get("raw_artifact_reference"),
            "raw_bytes_sha256": result_data.get("raw_bytes_sha256"),
            "raw_byte_length": result_data.get("raw_byte_length"),
            "receive_implementation_version": result_data.get("receive_implementation_version"),
            "receive_request_hash": result_data.get("receive_request_hash"),
            "receive_result_hash": result_data.get("receive_result_hash"),
            "declared_media_type": result_data.get("declared_media_type"),
            "declared_encoding": result_data.get("declared_encoding"),
            "idempotency_key_sha256": result_data.get("idempotency_key_sha256"),
            "arrival_metadata": result_data.get("arrival_metadata"),
            "request_context": result_data.get("request_context"),
            "arc_open_event_reference": result_data.get("arc_open_event_reference"),
            "arc_open_event_hash": result_data.get("arc_open_event_hash"),
            "schema_versions": result_data.get("schema_versions"),
            "policy_versions": result_data.get("policy_versions"),
        }
        expected_request_hash = _hash_json(_REQUEST_DOMAIN, expected_request_payload)
        if expected_request_hash != result_data.get("request_hash"):
            raise RegistrationEventIntegrityError("REGISTER_REQUEST_HASH_RECOMPUTATION_FAILED")
        expected_after_hash = _state_hash_for(
            result_data["input_id"], result_data["arc_run_id"],
            result_data["raw_bytes_sha256"], result_data["request_hash"],
        )
        if expected_after_hash != result_data.get("after_state_hash"):
            raise RegistrationEventIntegrityError("REGISTER_AFTER_STATE_HASH_RECOMPUTATION_FAILED")
        expected_result_hash = _result_hash_for(
            result_data["input_id"], result_data["arc_run_id"],
            result_data["raw_bytes_sha256"], result_data["request_hash"],
            result_data["after_state_hash"],
        )
        if expected_result_hash != result_data.get("result_hash"):
            raise RegistrationEventIntegrityError("REGISTER_RESULT_HASH_RECOMPUTATION_FAILED")
        if event_data.get("result_hash") != result_data.get("result_hash"):
            raise RegistrationEventIntegrityError("REGISTER_EVENT_RESULT_BINDING_MISMATCH")
        if event_data.get("request_hash") != result_data.get("request_hash"):
            raise RegistrationEventIntegrityError("REGISTER_EVENT_REQUEST_BINDING_MISMATCH")
        if event_data.get("arc_run_id") != result_data.get("arc_run_id"):
            raise RegistrationEventIntegrityError("REGISTER_EVENT_RUN_BINDING_MISMATCH")
        if event_data.get("raw_bytes_sha256") != result_data.get("raw_bytes_sha256"):
            raise RegistrationEventIntegrityError("REGISTER_EVENT_RAW_HASH_BINDING_MISMATCH")
        if result_data.get("event_hash") != stored_event_hash:
            raise RegistrationEventIntegrityError("REGISTER_RESULT_EVENT_HASH_MISMATCH")
        if result_data.get("registration_event_reference") != event_reference:
            raise RegistrationEventIntegrityError("REGISTER_RESULT_EVENT_REFERENCE_MISMATCH")
        if result_data.get("registration_state") != REGISTRATION_STATE:
            raise RegistrationEventIntegrityError("REGISTER_STATE_MISMATCH")
        if result_data.get("outcome") != OUTCOME:
            raise RegistrationEventIntegrityError("REGISTER_OUTCOME_MISMATCH")
        return True

    def counts(self) -> tuple[int, int]:
        """TEST_ONLY inspection helper: (registrations, local registration events)."""
        with self._connection() as db:
            registrations = int(db.execute("SELECT COUNT(*) FROM registrations").fetchone()[0])
            events = int(db.execute("SELECT COUNT(*) FROM registration_events").fetchone()[0])
        return registrations, events


class RegisterEngine:
    """REGISTER engine 002, firing position 02, TEST_ONLY implementation."""

    canonical_engine_id = ENGINE_ID
    canonical_step_no = STEP_NO
    engine_name = ENGINE_NAME
    engine_class = ENGINE_CLASS
    implementation_class = IMPLEMENTATION_CLASS
    implementation_version = IMPLEMENTATION_VERSION
    execution_profile = EXECUTION_PROFILE

    def __init__(
        self,
        store: RegistrationStore,
        *,
        clock: Callable[[], datetime] | None = None,
        clock_source: str = "SYSTEM_UTC",
        schema_versions: Mapping[str, str] | None = None,
        policy_versions: Mapping[str, str] | None = None,
    ) -> None:
        self.store = store
        self.clock = clock or (lambda: datetime.now(timezone.utc))
        self.clock_source = _nonempty_text("clock_source", clock_source, max_bytes=128)
        self.schema_versions = dict(schema_versions or TEST_ONLY_SCHEMA_VERSIONS)
        self.policy_versions = dict(policy_versions or TEST_ONLY_POLICY_VERSIONS)
        self._validate_versions("schema_versions", self.schema_versions)
        self._validate_versions("policy_versions", self.policy_versions)

    @staticmethod
    def _validate_versions(name: str, values: Mapping[str, str]) -> None:
        if not isinstance(values, Mapping) or not values:
            raise RegisterInputError(f"{name.upper()}_MUST_BE_NONEMPTY_MAPPING")
        for key, value in values.items():
            _nonempty_text(f"{name}.key", key, max_bytes=128)
            _nonempty_text(f"{name}.{key}", value, max_bytes=256)

    @staticmethod
    def _read_receipt_attribute(receipt: object, name: str) -> object:
        try:
            return getattr(receipt, name)
        except AttributeError as exc:
            raise RegisterInputError(f"RECEIVE_RECEIPT_MISSING_{name.upper()}") from exc

    def _validate_receive_artifact(self, receive_receipt: object, raw_store: object) -> tuple[bytes, dict[str, object]]:
        expected = {
            "canonical_engine_id": "001",
            "canonical_step_no": 1,
            "engine_name": "RECEIVE",
            "outcome": "FIRED",
            "execution_profile": "TEST_ONLY",
            "engine_class": "SPINE",
            "mssv_version": MSSV_VERSION,
        }
        for attribute, wanted in expected.items():
            actual = self._read_receipt_attribute(receive_receipt, attribute)
            if actual != wanted:
                raise RegisterInputError(f"RECEIVE_RECEIPT_{attribute.upper()}_MISMATCH")

        artifact_ref = self._read_receipt_attribute(receive_receipt, "artifact_ref")
        raw_hash = self._read_receipt_attribute(receive_receipt, "raw_bytes_sha256")
        byte_length = self._read_receipt_attribute(receive_receipt, "byte_length")
        media_type = self._read_receipt_attribute(receive_receipt, "media_type")
        declared_encoding = self._read_receipt_attribute(receive_receipt, "declared_encoding")
        receive_version = _nonempty_text(
            "receive_implementation_version",
            self._read_receipt_attribute(receive_receipt, "implementation_version"),
            max_bytes=128,
        )
        receive_request_hash = self._read_receipt_attribute(receive_receipt, "request_hash")
        receive_result_hash = self._read_receipt_attribute(receive_receipt, "result_hash")
        if not _is_sha256(receive_request_hash) or not _is_sha256(receive_result_hash):
            raise RegisterInputError("RECEIVE_REQUEST_OR_RESULT_HASH_INVALID")
        if not isinstance(artifact_ref, str) or not artifact_ref.startswith("sha256:"):
            raise RegisterInputError("RECEIVE_ARTIFACT_REFERENCE_INVALID")
        if not _is_sha256(raw_hash):
            raise RegisterInputError("RECEIVE_RAW_SHA256_INVALID")
        if type(byte_length) is not int or byte_length < 0:
            raise RegisterInputError("RECEIVE_BYTE_LENGTH_INVALID")
        _optional_text("declared_media_type", media_type, max_bytes=512)
        _optional_text("declared_encoding", declared_encoding, max_bytes=128)
        if artifact_ref != f"sha256:{raw_hash}":
            raise RawArtifactIntegrityError("RECEIVE_ARTIFACT_REFERENCE_HASH_MISMATCH")
        if not hasattr(raw_store, "read_verified"):
            raise RegisterInputError("RECEIVE_RAW_STORE_INTERFACE_MISSING")
        try:
            raw_bytes = raw_store.read_verified(artifact_ref)
        except Exception as exc:
            raise RawArtifactIntegrityError("RECEIVE_RAW_ARTIFACT_READBACK_FAILED") from exc
        if not isinstance(raw_bytes, bytes):
            raise RawArtifactIntegrityError("RECEIVE_RAW_STORE_DID_NOT_RETURN_BYTES")
        if len(raw_bytes) != byte_length:
            raise RawArtifactIntegrityError("RECEIVE_RAW_BYTE_LENGTH_MISMATCH")
        if _sha256(raw_bytes) != raw_hash:
            raise RawArtifactIntegrityError("RECEIVE_RAW_BYTES_HASH_MISMATCH")
        return raw_bytes, {
            "raw_artifact_reference": artifact_ref,
            "raw_bytes_sha256": raw_hash,
            "raw_byte_length": byte_length,
            "receive_implementation_version": receive_version,
            "receive_request_hash": receive_request_hash,
            "receive_result_hash": receive_result_hash,
            "declared_media_type": media_type,
            "declared_encoding": declared_encoding,
        }

    @staticmethod
    def _validate_arc_open(arc_open: ArcOpenEvidence, raw_hash: str) -> None:
        if not isinstance(arc_open, ArcOpenEvidence):
            raise ArcContextError("ARC_OPEN_EVIDENCE_TYPE_INVALID")
        if not isinstance(arc_open.arc_run_id, str) or not _ARC_RUN_RE.fullmatch(arc_open.arc_run_id):
            raise ArcContextError("ARC_RUN_ID_NAMESPACE_INVALID")
        if arc_open.execution_profile != EXECUTION_PROFILE:
            raise ArcContextError("ARC_EXECUTION_PROFILE_MISMATCH")
        if arc_open.event_type != "ARC_OPEN":
            raise ArcContextError("ARC_OPEN_EVENT_TYPE_INVALID")
        _nonempty_text("arc_open_event_reference", arc_open.event_reference, max_bytes=512)
        if not _is_sha256(arc_open.event_hash):
            raise ArcContextError("ARC_OPEN_EVENT_HASH_INVALID")
        if not _is_sha256(arc_open.raw_bytes_sha256):
            raise ArcContextError("ARC_OPEN_RAW_HASH_INVALID")
        if arc_open.raw_bytes_sha256 != raw_hash:
            raise ArcContextError("ARC_OPEN_RAW_HASH_MISMATCH")
        if arc_open.persisted is not True or arc_open.readback_verified is not True:
            raise ArcContextError("ARC_OPEN_NOT_PERSISTED_AND_READBACK_VERIFIED")

    @staticmethod
    def _validate_request_context(context: RequestContext) -> dict[str, str]:
        if not isinstance(context, RequestContext):
            raise RequestContextError("REQUEST_CONTEXT_TYPE_INVALID")
        if context.trust_status != "TEST_ONLY_ASSERTED":
            raise RequestContextError("PRODUCTION_AUTHENTICATION_NOT_AVAILABLE_IN_TEST_ONLY")
        return {
            "principal_id": _nonempty_text("principal_id", context.principal_id, max_bytes=256),
            "authentication_reference": _nonempty_text(
                "authentication_reference", context.authentication_reference, max_bytes=512
            ),
            "authorization_reference": _nonempty_text(
                "authorization_reference", context.authorization_reference, max_bytes=512
            ),
            "authorization_scope": _nonempty_text(
                "authorization_scope", context.authorization_scope, max_bytes=256
            ),
            "trust_status": context.trust_status,
        }

    @staticmethod
    def _validate_arrival(arrival: ArrivalMetadata) -> dict[str, object]:
        if not isinstance(arrival, ArrivalMetadata):
            raise RegisterInputError("ARRIVAL_METADATA_TYPE_INVALID")
        return {
            "arrival_channel": _nonempty_text("arrival_channel", arrival.arrival_channel, max_bytes=256),
            "acquisition_adapter": _nonempty_text(
                "acquisition_adapter", arrival.acquisition_adapter, max_bytes=256
            ),
            "supplied_source_time": _optional_text(
                "supplied_source_time", arrival.supplied_source_time, max_bytes=256
            ),
            "external_source_reference": _optional_text(
                "external_source_reference", arrival.external_source_reference, max_bytes=2048
            ),
        }

    @staticmethod
    def _input_id(key_hash: str, raw_hash: str) -> str:
        # Full digest is retained; this is a test-only deterministic identity scheme.
        return _input_id_for(key_hash, raw_hash)

    def register(
        self,
        receive_receipt: object,
        raw_store: object,
        *,
        arc_open: ArcOpenEvidence,
        idempotency_key: str,
        arrival: ArrivalMetadata,
        request_context: RequestContext,
    ) -> RegistrationResult:
        """Register a RECEIVE artifact under an already-opened TEST_ONLY ARC.

        Repeated key + same raw hash returns the original registration. Reusing
        a key with different bytes raises IDEMPOTENCY_CONFLICT. The returned
        replay retains its original ARC run association and event reference.
        """
        if not isinstance(idempotency_key, str) or not idempotency_key:
            raise RegisterInputError("IDEMPOTENCY_KEY_REQUIRED")
        try:
            key_bytes = idempotency_key.encode("utf-8", errors="strict")
        except UnicodeEncodeError as exc:
            raise RegisterInputError("IDEMPOTENCY_KEY_MUST_BE_VALID_UNICODE") from exc
        if len(key_bytes) > _MAX_IDEMPOTENCY_KEY_BYTES:
            raise RegisterInputError("IDEMPOTENCY_KEY_EXCEEDS_MAX_BYTES")

        raw_bytes, artifact = self._validate_receive_artifact(receive_receipt, raw_store)
        raw_hash = str(artifact["raw_bytes_sha256"])
        self._validate_arc_open(arc_open, raw_hash)
        principal = self._validate_request_context(request_context)
        arrival_values = self._validate_arrival(arrival)

        idempotency_key_hash = _sha256(_IDEMPOTENCY_DOMAIN + _frame(key_bytes))
        input_id = self._input_id(idempotency_key_hash, raw_hash)
        received_at = _utc_timestamp(self.clock())
        arrival_envelope: dict[str, object] = {
            **arrival_values,
            "received_at_utc": received_at,
            "clock_source": self.clock_source,
            "arrival_schema_version": self.schema_versions["arrival_metadata"],
        }

        request_payload: dict[str, object] = {
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "input_id": input_id,
            "arc_run_id": arc_open.arc_run_id,
            "raw_artifact_reference": artifact["raw_artifact_reference"],
            "raw_bytes_sha256": raw_hash,
            "raw_byte_length": len(raw_bytes),
            "receive_implementation_version": artifact["receive_implementation_version"],
            "receive_request_hash": artifact["receive_request_hash"],
            "receive_result_hash": artifact["receive_result_hash"],
            "declared_media_type": artifact["declared_media_type"],
            "declared_encoding": artifact["declared_encoding"],
            "idempotency_key_sha256": idempotency_key_hash,
            "arrival_metadata": arrival_envelope,
            "request_context": principal,
            "arc_open_event_reference": arc_open.event_reference,
            "arc_open_event_hash": arc_open.event_hash,
            "schema_versions": self.schema_versions,
            "policy_versions": self.policy_versions,
        }
        request_hash = _hash_json(_REQUEST_DOMAIN, request_payload)
        before_state_hash = _sha256(
            _STATE_DOMAIN + b"ABSENT\0" + bytes.fromhex(idempotency_key_hash)
        )
        after_state_hash = _state_hash_for(
            input_id, arc_open.arc_run_id, raw_hash, request_hash
        )
        result_hash = _result_hash_for(
            input_id, arc_open.arc_run_id, raw_hash, request_hash, after_state_hash
        )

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
            "input_id": input_id,
            "arc_run_id": arc_open.arc_run_id,
            "raw_artifact_reference": artifact["raw_artifact_reference"],
            "raw_bytes_sha256": raw_hash,
            "raw_byte_length": len(raw_bytes),
            "receive_implementation_version": artifact["receive_implementation_version"],
            "receive_request_hash": artifact["receive_request_hash"],
            "receive_result_hash": artifact["receive_result_hash"],
            "declared_media_type": artifact["declared_media_type"],
            "declared_encoding": artifact["declared_encoding"],
            "arrival_metadata": arrival_envelope,
            "request_context": principal,
            "idempotency_key_sha256": idempotency_key_hash,
            "registration_state": REGISTRATION_STATE,
            "registration_event_reference": "PENDING_LOCAL_EVENT_REFERENCE",
            "event_hash": _ZERO_HASH,
            "previous_event_hash": arc_open.event_hash,
            "arc_open_event_reference": arc_open.event_reference,
            "arc_open_event_hash": arc_open.event_hash,
            "request_hash": request_hash,
            "result_hash": result_hash,
            "before_state_hash": before_state_hash,
            "after_state_hash": after_state_hash,
            "schema_versions": self.schema_versions,
            "policy_versions": self.policy_versions,
            "event_canonicalization": self.policy_versions["event_canonicalization"],
            "event_chain_status": (
                "TEST_ONLY_LOCAL_EVENT_PERSISTED_READBACK_VERIFIED;"
                "NOT_CANONICAL_ARC_EVENT_STORE"
            ),
            "idempotent_replay": False,
        }

        event_payload_base: dict[str, object] = {
            "event_type": "ENGINE_STEP",
            "arc_run_id": arc_open.arc_run_id,
            "canonical_step_no": STEP_NO,
            "canonical_engine_id": ENGINE_ID,
            "engine_name": ENGINE_NAME,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "field_scope": "RAW_INPUT_REGISTRATION_ENVELOPE",
            "outcome": OUTCOME,
            "activation_decision": ACTIVATION_DECISION,
            "input_state_hash": before_state_hash,
            "output_state_hash": after_state_hash,
            "request_hash": request_hash,
            "result_hash": result_hash,
            "raw_bytes_sha256": raw_hash,
            "receive_implementation_version": artifact["receive_implementation_version"],
            "receive_request_hash": artifact["receive_request_hash"],
            "receive_result_hash": artifact["receive_result_hash"],
            "referenced_log_ids": [],
            "ruleset_versions": self.policy_versions,
            "schema_versions": self.schema_versions,
            "timestamp_metadata": {
                "received_at_utc": received_at,
                "clock_source": self.clock_source,
            },
            "arc_open_event_reference": arc_open.event_reference,
            "previous_event_hash": arc_open.event_hash,
        }

        # The store returns a result reconstructed from persisted bytes.
        return self.store.persist_registration(
            proposed_result=proposed_result,
            event_payload_base=event_payload_base,
        )


__all__ = [
    "ENGINE_ID",
    "ENGINE_NAME",
    "ENGINE_ACRONYM",
    "STEP_NO",
    "ENGINE_CLASS",
    "IMPLEMENTATION_CLASS",
    "IMPLEMENTATION_VERSION",
    "MSSV_VERSION",
    "EXECUTION_PROFILE",
    "REGISTRATION_STATE",
    "ArcOpenEvidence",
    "RequestContext",
    "ArrivalMetadata",
    "RegistrationResult",
    "RegistrationStore",
    "RegisterEngine",
    "RegisterError",
    "RegisterInputError",
    "RawArtifactIntegrityError",
    "ArcContextError",
    "RequestContextError",
    "IdempotencyConflictError",
    "RegistrationConflictError",
    "RegistrationPersistenceError",
    "RegistrationEventIntegrityError",
]
