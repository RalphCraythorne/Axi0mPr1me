"""PRIME engine 003 — CONVERT, firing position 03 (SPINE).

MSSV authority: V2.0.0 OWNER-RATIFIED, §§2.4, 3.1, 4, 4.2–4.4, 11.1, 12.1–12.2, 17–18.
Owning implementation item: 007 — PRIME Runtime Core.
Contract/test owner: 009 — Semantic Tester (formal contract remains to be ratified).
Proposed file identity: 007.12.
Execution profile: TEST_ONLY. This module is not a production binding.

CONVERT consumes a persisted REGISTER result and its RECEIVE raw artifact.
It creates a deterministic derived representation while preserving the
original artifact unchanged. Text conversion is strict and declared-encoding
only; the decoded original code-point sequence is retained as a separate
sidecar, while the canonical text view is NFC UTF-8. Opaque binary input uses
an explicit identity/no-op profile. No parsing, splitting, record building,
truth assessment, sequence allocation, or ARC control occurs here.

The conversion profile, local content store, TEST_ONLY identity, event
serialization and local event sink are implementation fixtures. They are not
production controlled artefacts, RFC 8785 canonicalization, or the canonical
ARC event store.
"""
from __future__ import annotations

import codecs
import hashlib
import json
import os
import sqlite3
import tempfile
import unicodedata
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterator, Mapping

ENGINE_ID = "003"
ENGINE_NAME = "CONVERT"
ENGINE_ACRONYM = "CNV"  # Filename alias only.
STEP_NO = 3
ENGINE_CLASS = "SPINE"
IMPLEMENTATION_CLASS = "LosslessConversion"
IMPLEMENTATION_VERSION = "0.1.0"
MSSV_VERSION = "2.0.0"
EXECUTION_PROFILE = "TEST_ONLY"
OUTCOME = "FIRED"
ACTIVATION_DECISION = "MANDATORY"

PROFILE_TEXT_NFC_UTF8 = "TEXT_NFC_UTF8_V1"
PROFILE_BINARY_IDENTITY = "BINARY_IDENTITY_V1"
SUPPORTED_PROFILES = (PROFILE_TEXT_NFC_UTF8, PROFILE_BINARY_IDENTITY)

_TEST_ONLY_SCHEMA_VERSIONS = {
    "conversion_result": "TEST_ONLY-1.0.0",
    "conversion_event": "TEST_ONLY-1.0.0",
}
_TEST_ONLY_POLICY_VERSIONS = {
    "text_conversion": "STRICT_DECODE_NFC_UTF8_V1",
    "binary_conversion": "EXPLICIT_IDENTITY_NOOP_V1",
    "event_canonicalization": "PYTHON_SORTED_JSON_TEST_ONLY_NOT_RFC8785",
}

_REQUEST_DOMAIN = b"AXI0MPR1ME-CONVERT-REQUEST-TEST-v1\0"
_RESULT_DOMAIN = b"AXI0MPR1ME-CONVERT-RESULT-TEST-v1\0"
_STATE_DOMAIN = b"AXI0MPR1ME-CONVERT-STATE-TEST-v1\0"
_EVENT_DOMAIN = b"AXI0MPR1ME-EVENT-v1\0"
_CONVERSION_ID_DOMAIN = b"AXI0MPR1ME-CONVERT-ID-TEST-v1\0"
_ZERO_HASH = "0" * 64


class ConvertError(Exception):
    """Base class for CONVERT failures."""


class ConvertInputError(ConvertError):
    """A registration, profile or input parameter is invalid."""


class RegistrationIntegrityError(ConvertError):
    """REGISTER persistence or its event evidence failed verification."""


class RawArtifactIntegrityError(ConvertError):
    """The RECEIVE raw artifact is missing or does not match its identity."""


class ConversionError(ConvertError):
    """The requested deterministic conversion cannot be completed."""


class ConversionConflictError(ConvertError):
    """The same conversion identity was presented with different content."""


class ConversionPersistenceError(ConvertError):
    """The derived object, envelope or local event could not be persisted."""


class ConversionIntegrityError(ConvertError):
    """Persisted conversion evidence or a derived artifact failed read-back."""


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_json(value: object) -> bytes:
    """Deterministic TEST_ONLY JSON; expressly not RFC 8785 JCS."""
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8", errors="strict")
    except (TypeError, ValueError, UnicodeEncodeError) as exc:
        raise ConvertInputError("CONVERSION_METADATA_NOT_CANONICAL_JSON") from exc


def _hash_json(domain: bytes, value: object) -> str:
    return _sha256(domain + _canonical_json(value))


def _is_sha256(value: object) -> bool:
    return (
        isinstance(value, str)
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _required_text(name: str, value: object, *, max_bytes: int = 8192) -> str:
    if not isinstance(value, str) or not value:
        raise ConvertInputError(f"{name.upper()}_REQUIRED")
    try:
        encoded = value.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ConvertInputError(f"{name.upper()}_INVALID_UNICODE") from exc
    if len(encoded) > max_bytes:
        raise ConvertInputError(f"{name.upper()}_EXCEEDS_MAX_BYTES")
    return value


def _optional_text(name: str, value: object, *, max_bytes: int = 512) -> str | None:
    if value is None:
        return None
    return _required_text(name, value, max_bytes=max_bytes)


def _attribute(obj: object, name: str) -> object:
    try:
        return getattr(obj, name)
    except AttributeError as exc:
        raise ConvertInputError(f"REGISTER_RESULT_MISSING_{name.upper()}") from exc


def _event_hash(previous_hash: str, event_bytes: bytes) -> str:
    if not _is_sha256(previous_hash):
        raise ConversionIntegrityError("PREVIOUS_EVENT_HASH_INVALID")
    return _sha256(_EVENT_DOMAIN + bytes.fromhex(previous_hash) + event_bytes)


_CHARACTER_DOMAIN = b"AXI0MPR1ME-CHAR-v1\0"
_ZERO_HASH_BYTES = bytes(32)


def _frame(value: bytes) -> bytes:
    if len(value) > 0xFFFFFFFF:
        raise ConversionError("CHARACTER_CHAIN_VALUE_TOO_LARGE")
    return len(value).to_bytes(4, "big") + value


def _build_character_chain(
    original_text: str,
    *,
    arc_run_id: str,
    input_id: str,
) -> dict[str, object]:
    """Build the MSSV §12.2 chain over original decoded Unicode scalars.

    This is the same domain-separated construction used by RECEIVE's
    build_character_chain after REGISTER supplies the run and input IDs.
    """
    if not isinstance(original_text, str):
        raise ConvertInputError("CHARACTER_CHAIN_TEXT_REQUIRED")
    try:
        run_bytes = arc_run_id.encode("utf-8", errors="strict")
        input_bytes = input_id.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ConversionError("CHARACTER_CHAIN_ID_INVALID_UNICODE") from exc
    previous = _ZERO_HASH_BYTES
    entries: list[dict[str, object]] = []
    for index, character in enumerate(original_text):
        code_point = ord(character)
        if 0xD800 <= code_point <= 0xDFFF:
            raise ConversionError("NON_SCALAR_UNICODE_VALUE_REJECTED")
        utf8_bytes = character.encode("utf-8", errors="strict")
        preimage = (
            _CHARACTER_DOMAIN
            + _frame(run_bytes)
            + _frame(input_bytes)
            + index.to_bytes(8, "big")
            + code_point.to_bytes(4, "big")
            + _frame(utf8_bytes)
            + previous
        )
        current = hashlib.sha256(preimage).digest()
        entries.append({
            "index": index,
            "code_point": code_point,
            "utf8_bytes_hex": utf8_bytes.hex(),
            "previous_hash": previous.hex(),
            "current_hash": current.hex(),
        })
        previous = current
    if entries:
        root = previous.hex()
    else:
        root = _sha256(
            _CHARACTER_DOMAIN + b"EMPTY\0" + _frame(run_bytes) + _frame(input_bytes)
        )
    payload: dict[str, object] = {
        "schema": "MSSV_CHARACTER_CHAIN_TEST_ONLY_1.0.0",
        "arc_run_id": arc_run_id,
        "input_id": input_id,
        "entry_count": len(entries),
        "root_sha256": root,
        "entries": entries,
    }
    payload["payload_sha256"] = _sha256(_canonical_json(payload))
    return payload


@dataclass(frozen=True)
class ConversionResult:
    """External conversion envelope; never a PRIME ten-field record."""

    canonical_engine_id: str
    canonical_step_no: int
    engine_name: str
    engine_class: str
    implementation_class: str
    implementation_version: str
    mssv_version: str
    execution_profile: str
    outcome: str
    conversion_id: str
    input_id: str
    arc_run_id: str
    registration_event_reference: str
    registration_event_hash: str
    raw_artifact_reference: str
    raw_bytes_sha256: str
    raw_byte_length: int
    declared_media_type: str | None
    declared_encoding: str | None
    conversion_profile: str
    converter_id: str
    converter_version: str
    normalization_form: str | None
    source_codec: str | None
    output_artifact_reference: str
    output_bytes_sha256: str
    output_byte_length: int
    original_codepoints_artifact_reference: str | None
    original_codepoints_sha256: str | None
    original_unicode_scalar_count: int | None
    normalized_unicode_scalar_count: int | None
    normalization_changed_text: bool | None
    character_chain_artifact_reference: str | None
    character_chain_sha256: str | None
    character_chain_root_sha256: str | None
    character_chain_entry_count: int | None
    character_chain_status: str
    roundtrip_verified: bool
    conversion_state: str
    request_manifest: dict[str, object]
    request_hash: str
    result_hash: str
    before_state_hash: str
    after_state_hash: str
    previous_event_hash: str
    conversion_event_reference: str
    event_hash: str
    idempotent_replay: bool = False


class DerivedArtifactStore:
    """Content-addressed no-overwrite store plus TEST_ONLY result/event journal."""

    def __init__(self, root: str | os.PathLike[str], *, max_bytes: int | None = None) -> None:
        self.root = Path(root)
        self.objects = self.root / "objects"
        self.objects.mkdir(parents=True, exist_ok=True)
        self.database_path = self.root / "convert_test_only.sqlite3"
        if max_bytes is not None and (type(max_bytes) is not int or max_bytes < 0):
            raise ConvertInputError("MAX_BYTES_MUST_BE_NONNEGATIVE_INTEGER_OR_NONE")
        self.max_bytes = max_bytes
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
                CREATE TABLE IF NOT EXISTS conversion_events (
                    event_id INTEGER PRIMARY KEY,
                    event_reference TEXT NOT NULL UNIQUE,
                    conversion_id TEXT NOT NULL UNIQUE,
                    arc_run_id TEXT NOT NULL,
                    event_json TEXT NOT NULL,
                    previous_event_hash TEXT NOT NULL CHECK(length(previous_event_hash) = 64),
                    event_hash TEXT NOT NULL UNIQUE CHECK(length(event_hash) = 64)
                );
                CREATE TABLE IF NOT EXISTS conversions (
                    conversion_id TEXT PRIMARY KEY,
                    input_id TEXT NOT NULL,
                    arc_run_id TEXT NOT NULL,
                    conversion_profile TEXT NOT NULL,
                    request_hash TEXT NOT NULL CHECK(length(request_hash) = 64),
                    output_artifact_reference TEXT NOT NULL,
                    output_bytes_sha256 TEXT NOT NULL CHECK(length(output_bytes_sha256) = 64),
                    event_reference TEXT NOT NULL UNIQUE,
                    result_json TEXT NOT NULL,
                    FOREIGN KEY(event_reference) REFERENCES conversion_events(event_reference)
                );
                CREATE TRIGGER IF NOT EXISTS conversions_no_update
                BEFORE UPDATE ON conversions BEGIN SELECT RAISE(ABORT, 'CONVERT_APPEND_ONLY'); END;
                CREATE TRIGGER IF NOT EXISTS conversions_no_delete
                BEFORE DELETE ON conversions BEGIN SELECT RAISE(ABORT, 'CONVERT_APPEND_ONLY'); END;
                CREATE TRIGGER IF NOT EXISTS conversion_events_no_update
                BEFORE UPDATE ON conversion_events BEGIN SELECT RAISE(ABORT, 'CONVERT_EVENTS_APPEND_ONLY'); END;
                CREATE TRIGGER IF NOT EXISTS conversion_events_no_delete
                BEFORE DELETE ON conversion_events BEGIN SELECT RAISE(ABORT, 'CONVERT_EVENTS_APPEND_ONLY'); END;
                """
            )

    def object_path(self, digest: str) -> Path:
        if not _is_sha256(digest):
            raise ConvertInputError("INVALID_DERIVED_SHA256")
        return self.objects / digest[:2] / f"{digest}.derived"

    def put(self, data: bytes) -> tuple[str, str]:
        if not isinstance(data, bytes):
            raise ConvertInputError("DERIVED_ARTIFACT_MUST_BE_BYTES")
        if self.max_bytes is not None and len(data) > self.max_bytes:
            raise ConvertInputError("DERIVED_ARTIFACT_EXCEEDS_CONFIGURED_MAX_BYTES")
        digest = _sha256(data)
        destination = self.object_path(digest)
        destination.parent.mkdir(parents=True, exist_ok=True)
        db = self._connect()
        temporary_path: str | None = None
        try:
            # SQLite's immediate transaction serializes object installation
            # across threads and processes using this TEST_ONLY store. The
            # temporary file is fully flushed before atomic publication.
            db.execute("BEGIN IMMEDIATE")
            if destination.exists():
                existing = destination.read_bytes()
                if existing != data or _sha256(existing) != digest:
                    raise ConversionIntegrityError("EXISTING_DERIVED_OBJECT_MISMATCH")
            else:
                fd, temporary_path = tempfile.mkstemp(
                    prefix=f".{digest}.", suffix=".tmp", dir=destination.parent
                )
                with os.fdopen(fd, "wb") as handle:
                    handle.write(data)
                    handle.flush()
                    os.fsync(handle.fileno())
                os.replace(temporary_path, destination)
                temporary_path = None
            stored = destination.read_bytes()
            if len(stored) != len(data) or _sha256(stored) != digest:
                raise ConversionIntegrityError("DERIVED_ARTIFACT_READBACK_MISMATCH")
            db.commit()
        except Exception:
            if db.in_transaction:
                db.rollback()
            raise
        finally:
            if temporary_path is not None:
                try:
                    os.unlink(temporary_path)
                except FileNotFoundError:
                    pass
            db.close()
        return f"sha256:{digest}", digest

    def read_verified(self, artifact_reference: str) -> bytes:
        if not isinstance(artifact_reference, str) or not artifact_reference.startswith("sha256:"):
            raise ConvertInputError("INVALID_DERIVED_ARTIFACT_REFERENCE")
        digest = artifact_reference[7:]
        path = self.object_path(digest)
        try:
            data = path.read_bytes()
        except OSError as exc:
            raise ConversionIntegrityError("DERIVED_ARTIFACT_UNAVAILABLE") from exc
        if _sha256(data) != digest:
            raise ConversionIntegrityError("DERIVED_ARTIFACT_HASH_MISMATCH")
        return data

    @staticmethod
    def _result_from_json(raw_json: str, *, replay: bool) -> ConversionResult:
        try:
            data = json.loads(raw_json)
            data["idempotent_replay"] = replay
            return ConversionResult(**data)
        except (json.JSONDecodeError, TypeError, KeyError) as exc:
            raise ConversionPersistenceError("PERSISTED_CONVERSION_RESULT_INVALID") from exc

    def persist_conversion(
        self,
        *,
        proposed_result: dict[str, object],
        event_payload_base: dict[str, object],
    ) -> ConversionResult:
        conversion_id = str(proposed_result["conversion_id"])
        request_hash = str(proposed_result["request_hash"])
        output_hash = str(proposed_result["output_bytes_sha256"])
        arc_run_id = str(proposed_result["arc_run_id"])
        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute(
                "SELECT request_hash, result_json FROM conversions WHERE conversion_id = ?",
                (conversion_id,),
            ).fetchone()
            if prior is not None:
                if prior[0] != request_hash:
                    raise ConversionConflictError("CONVERSION_ID_REUSED_WITH_DIFFERENT_REQUEST")
                db.commit()
                result = self._result_from_json(prior[1], replay=True)
                self.verify_conversion(result.conversion_id)
                return result

            event_id = int(
                db.execute("SELECT COALESCE(MAX(event_id), 0) + 1 FROM conversion_events").fetchone()[0]
            )
            event_reference = f"TEST-CNV-EVENT:{event_id:020d}"
            event_payload = dict(event_payload_base)
            event_payload["event_id"] = event_id
            event_payload["event_reference"] = event_reference
            event_bytes = _canonical_json(event_payload)
            previous_hash = str(event_payload["previous_event_hash"])
            digest = _event_hash(previous_hash, event_bytes)
            proposed_result = dict(proposed_result)
            proposed_result["conversion_event_reference"] = event_reference
            proposed_result["event_hash"] = digest
            proposed_result["idempotent_replay"] = False
            result_bytes = _canonical_json(proposed_result)
            db.execute(
                "INSERT INTO conversion_events(event_id,event_reference,conversion_id,arc_run_id,event_json,previous_event_hash,event_hash) "
                "VALUES(?,?,?,?,?,?,?)",
                (event_id, event_reference, conversion_id, arc_run_id, event_bytes.decode("utf-8"), previous_hash, digest),
            )
            db.execute(
                "INSERT INTO conversions(conversion_id,input_id,arc_run_id,conversion_profile,request_hash,output_artifact_reference,output_bytes_sha256,event_reference,result_json) "
                "VALUES(?,?,?,?,?,?,?,?,?)",
                (
                    conversion_id,
                    proposed_result["input_id"],
                    arc_run_id,
                    proposed_result["conversion_profile"],
                    request_hash,
                    proposed_result["output_artifact_reference"],
                    output_hash,
                    event_reference,
                    result_bytes.decode("utf-8"),
                ),
            )
            db.commit()
        except (ConversionConflictError,):
            if db.in_transaction:
                db.rollback()
            raise
        except sqlite3.IntegrityError as exc:
            if db.in_transaction:
                db.rollback()
            raise ConversionPersistenceError("CONVERSION_ATOMIC_PERSISTENCE_CONFLICT") from exc
        except Exception:
            if db.in_transaction:
                db.rollback()
            raise
        finally:
            db.close()

        result = self.read_conversion(conversion_id)
        if result is None:
            raise ConversionPersistenceError("CONVERSION_RESULT_READBACK_MISSING")
        self.verify_conversion(conversion_id)
        return result

    def read_conversion(self, conversion_id: str) -> ConversionResult | None:
        with self._connection() as db:
            row = db.execute(
                "SELECT result_json FROM conversions WHERE conversion_id = ?", (conversion_id,)
            ).fetchone()
        if row is None:
            return None
        return self._result_from_json(row[0], replay=False)

    def verify_conversion(self, conversion_id: str) -> bool:
        with self._connection() as db:
            row = db.execute(
                "SELECT c.result_json, c.event_reference, e.event_json, e.previous_event_hash, e.event_hash "
                "FROM conversions c JOIN conversion_events e ON e.event_reference = c.event_reference "
                "WHERE c.conversion_id = ?",
                (conversion_id,),
            ).fetchone()
        if row is None:
            raise ConversionIntegrityError("CONVERSION_RESULT_OR_EVENT_MISSING")
        result_json, event_reference, event_json, previous_hash, stored_event_hash = row
        try:
            result_data = json.loads(result_json)
            event_data = json.loads(event_json)
            event_bytes = _canonical_json(event_data)
        except (json.JSONDecodeError, ConvertInputError) as exc:
            raise ConversionIntegrityError("CONVERSION_EVENT_SERIALIZATION_INVALID") from exc
        if _event_hash(previous_hash, event_bytes) != stored_event_hash:
            raise ConversionIntegrityError("CONVERSION_EVENT_HASH_MISMATCH")
        if event_data.get("event_reference") != event_reference:
            raise ConversionIntegrityError("CONVERSION_EVENT_REFERENCE_MISMATCH")
        if event_data.get("previous_event_hash") != previous_hash:
            raise ConversionIntegrityError("CONVERSION_EVENT_PREVIOUS_HASH_MISMATCH")
        if event_data.get("conversion_id") != conversion_id:
            raise ConversionIntegrityError("CONVERSION_EVENT_ID_MISMATCH")
        if result_data.get("conversion_event_reference") != event_reference:
            raise ConversionIntegrityError("CONVERSION_RESULT_EVENT_REFERENCE_MISMATCH")
        if result_data.get("event_hash") != stored_event_hash:
            raise ConversionIntegrityError("CONVERSION_RESULT_EVENT_HASH_MISMATCH")
        if result_data.get("previous_event_hash") != previous_hash:
            raise ConversionIntegrityError("CONVERSION_PREVIOUS_HASH_MISMATCH")
        if result_data.get("request_hash") != _hash_json(_REQUEST_DOMAIN, result_data.get("request_manifest")):
            raise ConversionIntegrityError("CONVERSION_REQUEST_HASH_MISMATCH")
        expected_after = _sha256(
            _STATE_DOMAIN
            + bytes.fromhex(result_data["before_state_hash"])
            + bytes.fromhex(result_data["output_bytes_sha256"])
            + bytes.fromhex(result_data["original_codepoints_sha256"] or _ZERO_HASH)
        )
        if expected_after != result_data.get("after_state_hash"):
            raise ConversionIntegrityError("CONVERSION_AFTER_STATE_HASH_MISMATCH")
        expected_result = _sha256(
            _RESULT_DOMAIN
            + bytes.fromhex(result_data["request_hash"])
            + bytes.fromhex(result_data["after_state_hash"])
        )
        if expected_result != result_data.get("result_hash"):
            raise ConversionIntegrityError("CONVERSION_RESULT_HASH_MISMATCH")
        for field, event_field in (
            ("input_id", "input_id"),
            ("arc_run_id", "arc_run_id"),
            ("output_bytes_sha256", "output_bytes_sha256"),
            ("request_hash", "request_hash"),
            ("result_hash", "result_hash"),
        ):
            if result_data.get(field) != event_data.get(event_field):
                raise ConversionIntegrityError(f"CONVERSION_EVENT_{field.upper()}_MISMATCH")
        expected_event_fields = {
            "event_type": "ENGINE_STEP",
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "engine_name": ENGINE_NAME,
            "implementation_version": result_data.get("implementation_version"),
            "execution_profile": EXECUTION_PROFILE,
            "outcome": OUTCOME,
            "activation_decision": ACTIVATION_DECISION,
            "arc_run_id": result_data.get("arc_run_id"),
            "input_id": result_data.get("input_id"),
            "input_state_hash": result_data.get("before_state_hash"),
            "output_state_hash": result_data.get("after_state_hash"),
            "raw_bytes_sha256": result_data.get("raw_bytes_sha256"),
            "output_bytes_sha256": result_data.get("output_bytes_sha256"),
            "original_codepoints_sha256": result_data.get("original_codepoints_sha256"),
            "character_chain_sha256": result_data.get("character_chain_sha256"),
            "character_chain_root_sha256": result_data.get("character_chain_root_sha256"),
            "character_chain_entry_count": result_data.get("character_chain_entry_count"),
            "character_chain_status": result_data.get("character_chain_status"),
            "registration_event_reference": result_data.get("registration_event_reference"),
            "registration_event_hash": result_data.get("registration_event_hash"),
            "previous_event_hash": previous_hash,
            "request_hash": result_data.get("request_hash"),
            "result_hash": result_data.get("result_hash"),
            "schema_versions": _TEST_ONLY_SCHEMA_VERSIONS,
            "ruleset_versions": _TEST_ONLY_POLICY_VERSIONS,
        }
        for field, expected in expected_event_fields.items():
            if event_data.get(field) != expected:
                raise ConversionIntegrityError(f"CONVERSION_EVENT_{field.upper()}_MISMATCH")
        if result_data.get("previous_event_hash") != result_data.get("registration_event_hash"):
            raise ConversionIntegrityError("CONVERSION_REGISTER_PREDECESSOR_BINDING_MISMATCH")
        manifest = result_data.get("request_manifest")
        if not isinstance(manifest, dict):
            raise ConversionIntegrityError("CONVERSION_REQUEST_MANIFEST_INVALID")
        manifest_bindings = {
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "engine_name": ENGINE_NAME,
            "implementation_version": result_data.get("implementation_version"),
            "execution_profile": EXECUTION_PROFILE,
            "input_id": result_data.get("input_id"),
            "arc_run_id": result_data.get("arc_run_id"),
            "registration_event_reference": result_data.get("registration_event_reference"),
            "registration_event_hash": result_data.get("registration_event_hash"),
            "raw_artifact_reference": result_data.get("raw_artifact_reference"),
            "raw_bytes_sha256": result_data.get("raw_bytes_sha256"),
            "raw_byte_length": result_data.get("raw_byte_length"),
            "declared_media_type": result_data.get("declared_media_type"),
            "declared_encoding": result_data.get("declared_encoding"),
            "conversion_profile": result_data.get("conversion_profile"),
            "converter_id": result_data.get("converter_id"),
            "converter_version": result_data.get("converter_version"),
            "output_bytes_sha256": result_data.get("output_bytes_sha256"),
            "output_byte_length": result_data.get("output_byte_length"),
            "original_codepoints_sha256": result_data.get("original_codepoints_sha256"),
            "character_chain_sha256": result_data.get("character_chain_sha256"),
            "character_chain_root_sha256": result_data.get("character_chain_root_sha256"),
            "character_chain_entry_count": result_data.get("character_chain_entry_count"),
            "character_chain_status": result_data.get("character_chain_status"),
            "roundtrip_verified": result_data.get("roundtrip_verified"),
        }
        for field, expected in manifest_bindings.items():
            if manifest.get(field) != expected:
                raise ConversionIntegrityError(f"CONVERSION_REQUEST_MANIFEST_{field.upper()}_MISMATCH")
        if result_data.get("canonical_engine_id") != ENGINE_ID or result_data.get("canonical_step_no") != STEP_NO:
            raise ConversionIntegrityError("CONVERSION_CANONICAL_IDENTITY_MISMATCH")
        if result_data.get("outcome") != OUTCOME or result_data.get("execution_profile") != EXECUTION_PROFILE:
            raise ConversionIntegrityError("CONVERSION_OUTCOME_OR_PROFILE_MISMATCH")
        if result_data.get("conversion_state") != "DERIVED_UNVERIFIED":
            raise ConversionIntegrityError("CONVERSION_STATE_MISMATCH")
        output = self.read_verified(result_data["output_artifact_reference"])
        if len(output) != result_data.get("output_byte_length"):
            raise ConversionIntegrityError("CONVERSION_OUTPUT_LENGTH_MISMATCH")
        if _sha256(output) != result_data.get("output_bytes_sha256"):
            raise ConversionIntegrityError("CONVERSION_OUTPUT_HASH_MISMATCH")
        codepoint_ref = result_data.get("original_codepoints_artifact_reference")
        codepoint_hash = result_data.get("original_codepoints_sha256")
        if (codepoint_ref is None) != (codepoint_hash is None):
            raise ConversionIntegrityError("CONVERSION_CODEPOINT_SIDECAR_REFERENCE_HASH_MISMATCH")
        if codepoint_ref is not None:
            codepoints = self.read_verified(codepoint_ref)
            if _sha256(codepoints) != codepoint_hash:
                raise ConversionIntegrityError("CONVERSION_CODEPOINT_SIDECAR_HASH_MISMATCH")
            original_text = codepoints.decode("utf-8", errors="strict")
            if len(original_text) != result_data.get("original_unicode_scalar_count"):
                raise ConversionIntegrityError("CONVERSION_CODEPOINT_COUNT_MISMATCH")
            chain_ref = result_data.get("character_chain_artifact_reference")
            chain_hash = result_data.get("character_chain_sha256")
            if not isinstance(chain_ref, str) or not _is_sha256(chain_hash):
                raise ConversionIntegrityError("CHARACTER_CHAIN_REFERENCE_OR_HASH_MISSING")
            chain_bytes = self.read_verified(chain_ref)
            if _sha256(chain_bytes) != chain_hash:
                raise ConversionIntegrityError("CHARACTER_CHAIN_ARTIFACT_HASH_MISMATCH")
            try:
                chain = json.loads(chain_bytes.decode("utf-8", errors="strict"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise ConversionIntegrityError("CHARACTER_CHAIN_SERIALIZATION_INVALID") from exc
            expected_chain = _build_character_chain(
                original_text,
                arc_run_id=result_data["arc_run_id"],
                input_id=result_data["input_id"],
            )
            if chain != expected_chain:
                raise ConversionIntegrityError("CHARACTER_CHAIN_RECOMPUTATION_MISMATCH")
            if chain.get("root_sha256") != result_data.get("character_chain_root_sha256"):
                raise ConversionIntegrityError("CHARACTER_CHAIN_ROOT_MISMATCH")
            if chain.get("entry_count") != result_data.get("character_chain_entry_count"):
                raise ConversionIntegrityError("CHARACTER_CHAIN_COUNT_MISMATCH")
            if result_data.get("character_chain_status") != "BUILT_AND_RECOMPUTED_TEST_ONLY":
                raise ConversionIntegrityError("CHARACTER_CHAIN_STATUS_MISMATCH")
        else:
            if any(result_data.get(key) is not None for key in (
                "character_chain_artifact_reference", "character_chain_sha256",
                "character_chain_root_sha256", "character_chain_entry_count",
            )):
                raise ConversionIntegrityError("BINARY_CHARACTER_CHAIN_MUST_BE_ABSENT")
            if result_data.get("character_chain_status") != "NOT_APPLICABLE_BINARY_INPUT":
                raise ConversionIntegrityError("BINARY_CHARACTER_CHAIN_STATUS_MISMATCH")
        return True

    def counts(self) -> tuple[int, int]:
        with self._connection() as db:
            conversions = int(db.execute("SELECT COUNT(*) FROM conversions").fetchone()[0])
            events = int(db.execute("SELECT COUNT(*) FROM conversion_events").fetchone()[0])
        return conversions, events


class ConvertEngine:
    """CONVERT engine 003, firing position 03, TEST_ONLY implementation."""

    canonical_engine_id = ENGINE_ID
    canonical_step_no = STEP_NO
    engine_name = ENGINE_NAME
    engine_class = ENGINE_CLASS
    implementation_class = IMPLEMENTATION_CLASS
    implementation_version = IMPLEMENTATION_VERSION
    execution_profile = EXECUTION_PROFILE

    def __init__(self, store: DerivedArtifactStore, *, max_bytes: int | None = None) -> None:
        if max_bytes is not None and (type(max_bytes) is not int or max_bytes < 0):
            raise ConvertInputError("MAX_BYTES_MUST_BE_NONNEGATIVE_INTEGER_OR_NONE")
        self.store = store
        self.max_bytes = max_bytes

    @staticmethod
    def _verify_registered_input(
        registration: object,
        registration_store: object,
        raw_store: object,
    ) -> tuple[bytes, dict[str, object]]:
        if _attribute(registration, "canonical_engine_id") != "002":
            raise ConvertInputError("REGISTER_CANONICAL_ENGINE_ID_MISMATCH")
        if _attribute(registration, "canonical_step_no") != 2:
            raise ConvertInputError("REGISTER_CANONICAL_STEP_MISMATCH")
        if _attribute(registration, "engine_name") != "REGISTER":
            raise ConvertInputError("REGISTER_ENGINE_NAME_MISMATCH")
        if _attribute(registration, "execution_profile") != EXECUTION_PROFILE:
            raise ConvertInputError("REGISTER_EXECUTION_PROFILE_MISMATCH")
        if _attribute(registration, "outcome") != "FIRED":
            raise ConvertInputError("REGISTER_OUTCOME_NOT_FIRED")
        if _attribute(registration, "registration_state") != "UNVERIFIED":
            raise ConvertInputError("REGISTER_STATE_NOT_UNVERIFIED")

        input_id = _required_text("input_id", _attribute(registration, "input_id"), max_bytes=512)
        if not hasattr(registration_store, "verify_registration") or not hasattr(registration_store, "read_registration"):
            raise ConvertInputError("REGISTER_PERSISTENCE_INTERFACE_MISSING")
        try:
            verified = registration_store.verify_registration(input_id)
            persisted = registration_store.read_registration(input_id)
        except Exception as exc:
            raise RegistrationIntegrityError("REGISTER_PERSISTENCE_VERIFICATION_FAILED") from exc
        if verified is not True or persisted is None:
            raise RegistrationIntegrityError("REGISTER_RESULT_NOT_PERSISTED_AND_VERIFIED")

        stable_fields = (
            "canonical_engine_id", "canonical_step_no", "engine_name", "implementation_version",
            "execution_profile", "outcome", "input_id", "arc_run_id", "raw_artifact_reference",
            "raw_bytes_sha256", "raw_byte_length", "declared_media_type", "declared_encoding",
            "registration_state", "registration_event_reference", "event_hash", "request_hash", "result_hash",
        )
        for field in stable_fields:
            if _attribute(registration, field) != _attribute(persisted, field):
                raise RegistrationIntegrityError(f"REGISTER_RESULT_NOT_EQUAL_TO_PERSISTED_{field.upper()}")

        raw_ref = _required_text("raw_artifact_reference", _attribute(persisted, "raw_artifact_reference"))
        raw_hash = _attribute(persisted, "raw_bytes_sha256")
        byte_length = _attribute(persisted, "raw_byte_length")
        if not _is_sha256(raw_hash):
            raise RegistrationIntegrityError("REGISTER_RAW_HASH_INVALID")
        if type(byte_length) is not int or byte_length < 0:
            raise RegistrationIntegrityError("REGISTER_RAW_BYTE_LENGTH_INVALID")
        if raw_ref != f"sha256:{raw_hash}":
            raise RegistrationIntegrityError("REGISTER_RAW_REFERENCE_HASH_MISMATCH")
        if not hasattr(raw_store, "read_verified"):
            raise ConvertInputError("RECEIVE_RAW_STORE_INTERFACE_MISSING")
        try:
            raw_bytes = raw_store.read_verified(raw_ref)
        except Exception as exc:
            raise RawArtifactIntegrityError("RECEIVE_RAW_ARTIFACT_READBACK_FAILED") from exc
        if not isinstance(raw_bytes, bytes):
            raise RawArtifactIntegrityError("RECEIVE_RAW_STORE_DID_NOT_RETURN_BYTES")
        if len(raw_bytes) != byte_length or _sha256(raw_bytes) != raw_hash:
            raise RawArtifactIntegrityError("RECEIVE_RAW_ARTIFACT_HASH_OR_LENGTH_MISMATCH")

        metadata: dict[str, object] = {
            "input_id": input_id,
            "arc_run_id": _required_text("arc_run_id", _attribute(persisted, "arc_run_id"), max_bytes=256),
            "registration_event_reference": _required_text(
                "registration_event_reference", _attribute(persisted, "registration_event_reference"), max_bytes=512
            ),
            "registration_event_hash": _attribute(persisted, "event_hash"),
            "registration_result_hash": _attribute(persisted, "result_hash"),
            "registration_implementation_version": _attribute(persisted, "implementation_version"),
            "receive_implementation_version": _attribute(persisted, "receive_implementation_version"),
            "raw_artifact_reference": raw_ref,
            "raw_bytes_sha256": raw_hash,
            "raw_byte_length": byte_length,
            "declared_media_type": _optional_text("declared_media_type", _attribute(persisted, "declared_media_type")),
            "declared_encoding": _optional_text("declared_encoding", _attribute(persisted, "declared_encoding")),
            "registration_state": _attribute(persisted, "registration_state"),
        }
        if not _is_sha256(metadata["registration_event_hash"]):
            raise RegistrationIntegrityError("REGISTER_EVENT_HASH_INVALID")
        if not _is_sha256(metadata["registration_result_hash"]):
            raise RegistrationIntegrityError("REGISTER_RESULT_HASH_INVALID")
        return raw_bytes, metadata

    @staticmethod
    def _convert_text(raw_bytes: bytes, declared_encoding: str) -> dict[str, object]:
        _required_text("declared_encoding", declared_encoding, max_bytes=128)
        try:
            codec_name = codecs.lookup(declared_encoding).name
        except LookupError as exc:
            raise ConversionError("DECLARED_ENCODING_UNKNOWN") from exc
        try:
            original_text = raw_bytes.decode(codec_name, errors="strict")
            reproduced_raw = original_text.encode(codec_name, errors="strict")
        except (UnicodeDecodeError, UnicodeEncodeError, LookupError) as exc:
            raise ConversionError("STRICT_DECODE_OR_ENCODE_FAILED") from exc
        if reproduced_raw != raw_bytes:
            raise ConversionError("RAW_TEXT_ROUNDTRIP_MISMATCH")
        try:
            original_codepoints_bytes = original_text.encode("utf-8", errors="strict")
            normalized_text = unicodedata.normalize("NFC", original_text)
            output_bytes = normalized_text.encode("utf-8", errors="strict")
            decoded_output = output_bytes.decode("utf-8", errors="strict")
            if decoded_output != normalized_text or decoded_output.encode("utf-8") != output_bytes:
                raise ConversionError("DERIVED_UTF8_ROUNDTRIP_MISMATCH")
        except UnicodeError as exc:
            raise ConversionError("UNICODE_CONVERSION_FAILED") from exc
        if original_codepoints_bytes.decode("utf-8", errors="strict") != original_text:
            raise ConversionError("ORIGINAL_CODEPOINT_SEQUENCE_MISMATCH")
        return {
            "output_bytes": output_bytes,
            "original_codepoints_bytes": original_codepoints_bytes,
            "source_codec": codec_name,
            "original_unicode_scalar_count": len(original_text),
            "normalized_unicode_scalar_count": len(normalized_text),
            "normalization_changed_text": normalized_text != original_text,
            "normalization_form": "NFC",
            "roundtrip_verified": True,
            "transformation": "STRICT_DECODE_PRESERVE_CODEPOINTS_NFC_UTF8",
        }

    def convert(
        self,
        registration: object,
        registration_store: object,
        raw_store: object,
        *,
        conversion_profile: str,
    ) -> ConversionResult:
        """Convert a verified TEST_ONLY REGISTER result without altering raw bytes.

        TEXT_NFC_UTF8_V1 strictly decodes the declared source encoding, verifies
        exact decode/encode round-trip, retains original code points as a
        separate UTF-8 sidecar, then emits NFC UTF-8. BINARY_IDENTITY_V1 is an
        explicit no-conversion path for opaque non-text bytes.
        """
        if conversion_profile not in SUPPORTED_PROFILES:
            raise ConvertInputError("CONVERSION_PROFILE_UNSUPPORTED")
        raw_bytes, registered = self._verify_registered_input(registration, registration_store, raw_store)
        if self.max_bytes is not None and len(raw_bytes) > self.max_bytes:
            raise ConvertInputError("RAW_INPUT_EXCEEDS_CONFIGURED_MAX_BYTES")
        media_type = registered["declared_media_type"]
        declared_encoding = registered["declared_encoding"]

        if conversion_profile == PROFILE_TEXT_NFC_UTF8:
            if declared_encoding is None:
                raise ConvertInputError("TEXT_CONVERSION_REQUIRES_DECLARED_ENCODING")
            converted = self._convert_text(raw_bytes, declared_encoding)
            transformation = str(converted["transformation"])
            converter_id = "PYTHON_CODECS_UNIDATA_NFC_TEST_ONLY"
            converter_version = f"{IMPLEMENTATION_VERSION};unicode={unicodedata.unidata_version}"
            output_bytes = bytes(converted["output_bytes"])
            codepoint_bytes = bytes(converted["original_codepoints_bytes"])
            codepoint_ref, codepoint_hash = self.store.put(codepoint_bytes)
            original_text_for_chain = codepoint_bytes.decode("utf-8", errors="strict")
            chain_payload = _build_character_chain(
                original_text_for_chain,
                arc_run_id=registered["arc_run_id"],
                input_id=registered["input_id"],
            )
            chain_bytes = _canonical_json(chain_payload)
            chain_ref, chain_hash = self.store.put(chain_bytes)
            chain_root = str(chain_payload["root_sha256"])
            chain_count = int(chain_payload["entry_count"])
            chain_status = "BUILT_AND_RECOMPUTED_TEST_ONLY"
            output_ref, output_hash = self.store.put(output_bytes)
            original_count = int(converted["original_unicode_scalar_count"])
            normalized_count = int(converted["normalized_unicode_scalar_count"])
            normalization_changed = bool(converted["normalization_changed_text"])
            normalization_form: str | None = "NFC"
            source_codec: str | None = str(converted["source_codec"])
            roundtrip_verified = bool(converted["roundtrip_verified"])
        else:
            if isinstance(media_type, str) and media_type.lower().startswith("text/"):
                raise ConvertInputError("TEXT_MEDIA_TYPE_REQUIRES_TEXT_CONVERSION_PROFILE")
            # The explicit binary profile does no decoding or byte alteration.
            # It is a valid mandatory-position no-op under MSSV §4.2.
            output_bytes = raw_bytes
            output_ref, output_hash = self.store.put(output_bytes)
            codepoint_ref = None
            codepoint_hash = None
            chain_ref = None
            chain_hash = None
            chain_root = None
            chain_count = None
            chain_status = "NOT_APPLICABLE_BINARY_INPUT"
            original_count = None
            normalized_count = None
            normalization_changed = None
            normalization_form = None
            source_codec = None
            roundtrip_verified = self.store.read_verified(output_ref) == raw_bytes
            if not roundtrip_verified:
                raise ConversionIntegrityError("BINARY_IDENTITY_NOOP_READBACK_MISMATCH")
            transformation = "BINARY_IDENTITY_NOOP"
            converter_id = "IDENTITY_COPY_TEST_ONLY"
            converter_version = IMPLEMENTATION_VERSION

        if self.store.read_verified(output_ref) != output_bytes:
            raise ConversionIntegrityError("DERIVED_OUTPUT_READBACK_BYTES_MISMATCH")
        request_manifest: dict[str, object] = {
            "canonical_engine_id": ENGINE_ID,
            "canonical_step_no": STEP_NO,
            "engine_name": ENGINE_NAME,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "input_id": registered["input_id"],
            "arc_run_id": registered["arc_run_id"],
            "registration_event_reference": registered["registration_event_reference"],
            "registration_event_hash": registered["registration_event_hash"],
            "registration_result_hash": registered["registration_result_hash"],
            "raw_artifact_reference": registered["raw_artifact_reference"],
            "raw_bytes_sha256": registered["raw_bytes_sha256"],
            "raw_byte_length": registered["raw_byte_length"],
            "declared_media_type": media_type,
            "declared_encoding": declared_encoding,
            "conversion_profile": conversion_profile,
            "converter_id": converter_id,
            "converter_version": converter_version,
            "output_bytes_sha256": output_hash,
            "output_byte_length": len(output_bytes),
            "original_codepoints_sha256": codepoint_hash,
            "character_chain_sha256": chain_hash,
            "character_chain_root_sha256": chain_root,
            "character_chain_entry_count": chain_count,
            "character_chain_status": chain_status,
            "original_unicode_scalar_count": original_count,
            "normalized_unicode_scalar_count": normalized_count,
            "normalization_changed_text": normalization_changed,
            "normalization_form": normalization_form,
            "source_codec": source_codec,
            "transformation": transformation,
            "roundtrip_verified": roundtrip_verified,
            "schema_versions": _TEST_ONLY_SCHEMA_VERSIONS,
            "policy_versions": _TEST_ONLY_POLICY_VERSIONS,
        }
        request_hash = _hash_json(_REQUEST_DOMAIN, request_manifest)
        conversion_id = "CV-" + _sha256(
            _CONVERSION_ID_DOMAIN + _canonical_json({
                "input_id": registered["input_id"],
                "profile": conversion_profile,
                "converter_version": converter_version,
            })
        )
        before_state_hash = _sha256(
            _STATE_DOMAIN + b"REGISTERED\0" + bytes.fromhex(str(registered["registration_result_hash"]))
        )
        after_state_hash = _sha256(
            _STATE_DOMAIN
            + bytes.fromhex(before_state_hash)
            + bytes.fromhex(output_hash)
            + bytes.fromhex(codepoint_hash or _ZERO_HASH)
        )
        result_hash = _sha256(
            _RESULT_DOMAIN + bytes.fromhex(request_hash) + bytes.fromhex(after_state_hash)
        )
        previous_event_hash = str(registered["registration_event_hash"])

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
            "conversion_id": conversion_id,
            "input_id": registered["input_id"],
            "arc_run_id": registered["arc_run_id"],
            "registration_event_reference": registered["registration_event_reference"],
            "registration_event_hash": registered["registration_event_hash"],
            "raw_artifact_reference": registered["raw_artifact_reference"],
            "raw_bytes_sha256": registered["raw_bytes_sha256"],
            "raw_byte_length": registered["raw_byte_length"],
            "declared_media_type": media_type,
            "declared_encoding": declared_encoding,
            "conversion_profile": conversion_profile,
            "converter_id": converter_id,
            "converter_version": converter_version,
            "normalization_form": normalization_form,
            "source_codec": source_codec,
            "output_artifact_reference": output_ref,
            "output_bytes_sha256": output_hash,
            "output_byte_length": len(output_bytes),
            "original_codepoints_artifact_reference": codepoint_ref,
            "original_codepoints_sha256": codepoint_hash,
            "original_unicode_scalar_count": original_count,
            "normalized_unicode_scalar_count": normalized_count,
            "normalization_changed_text": normalization_changed,
            "character_chain_artifact_reference": chain_ref,
            "character_chain_sha256": chain_hash,
            "character_chain_root_sha256": chain_root,
            "character_chain_entry_count": chain_count,
            "character_chain_status": chain_status,
            "roundtrip_verified": roundtrip_verified,
            "conversion_state": "DERIVED_UNVERIFIED",
            "request_manifest": request_manifest,
            "request_hash": request_hash,
            "result_hash": result_hash,
            "before_state_hash": before_state_hash,
            "after_state_hash": after_state_hash,
            "previous_event_hash": previous_event_hash,
            "conversion_event_reference": "PENDING_TEST_ONLY_EVENT_REFERENCE",
            "event_hash": _ZERO_HASH,
            "idempotent_replay": False,
        }
        event_payload_base: dict[str, object] = {
            "event_type": "ENGINE_STEP",
            "conversion_id": conversion_id,
            "arc_run_id": registered["arc_run_id"],
            "canonical_step_no": STEP_NO,
            "canonical_engine_id": ENGINE_ID,
            "engine_name": ENGINE_NAME,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "field_scope": "RAW_INPUT_DERIVED_REPRESENTATION",
            "outcome": OUTCOME,
            "activation_decision": ACTIVATION_DECISION,
            "input_id": registered["input_id"],
            "input_state_hash": before_state_hash,
            "output_state_hash": after_state_hash,
            "request_hash": request_hash,
            "result_hash": result_hash,
            "raw_bytes_sha256": registered["raw_bytes_sha256"],
            "output_bytes_sha256": output_hash,
            "original_codepoints_sha256": codepoint_hash,
            "character_chain_sha256": chain_hash,
            "character_chain_root_sha256": chain_root,
            "character_chain_entry_count": chain_count,
            "character_chain_status": chain_status,
            "registration_event_reference": registered["registration_event_reference"],
            "registration_event_hash": registered["registration_event_hash"],
            "previous_event_hash": previous_event_hash,
            "referenced_log_ids": [],
            "ruleset_versions": _TEST_ONLY_POLICY_VERSIONS,
            "schema_versions": _TEST_ONLY_SCHEMA_VERSIONS,
            "timestamp_metadata": {"clock_source": "NOT_USED_DETERMINISTIC_CONVERSION"},
        }
        return self.store.persist_conversion(
            proposed_result=proposed_result,
            event_payload_base=event_payload_base,
        )


__all__ = [
    "ENGINE_ID", "ENGINE_NAME", "ENGINE_ACRONYM", "STEP_NO", "ENGINE_CLASS",
    "IMPLEMENTATION_CLASS", "IMPLEMENTATION_VERSION", "MSSV_VERSION", "EXECUTION_PROFILE",
    "PROFILE_TEXT_NFC_UTF8", "PROFILE_BINARY_IDENTITY", "SUPPORTED_PROFILES",
    "ConversionResult", "DerivedArtifactStore", "ConvertEngine", "ConvertError",
    "ConvertInputError", "RegistrationIntegrityError", "RawArtifactIntegrityError",
    "ConversionError", "ConversionConflictError", "ConversionPersistenceError",
    "ConversionIntegrityError",
]
