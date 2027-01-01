"""PRIME canonical engine 005 — CHANGE, firing position 19.

TEST_ONLY candidate implementation. It validates and emits a new immutable
record-version candidate; it does not allocate a permanent SEQUENCE, modify
history, persist records, authenticate signatures, or promote MODE.
Python standard library only; compatible with Python 3.11+.
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import unicodedata
from collections.abc import Mapping
from typing import Any

CANONICAL_ENGINE_ID = "005"
CANONICAL_NAME = "CHANGE"
CANONICAL_STEP_NO = 19
ENGINE_CLASS = "SKILL"
BINDING_CLASS = "RevisionController"
IMPLEMENTATION_VERSION = "0.1.0"
EXECUTION_PROFILE = "TEST_ONLY"

FIELD_ORDER = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET",
    "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class ChangeError(ValueError):
    """Contract failure with a stable machine-readable error code."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def _text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ChangeError("CHANGE_INPUT_INVALID", f"{field} must be a non-empty string")
    return value


def _positive_int(value: Any, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ChangeError("CHANGE_INPUT_INVALID", f"{field} must be a positive integer")
    return value


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _digest(value: Any, field: str) -> str:
    if not isinstance(value, str) or not _SHA256_RE.fullmatch(value):
        raise ChangeError("CHANGE_INPUT_INVALID", f"{field} must be a lowercase SHA-256 hex digest")
    return value


def _canonical_json_bytes(value: Any) -> bytes:
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ChangeError("CHANGE_INPUT_INVALID", f"record is not canonical-JSON compatible: {exc}") from exc


def canonical_record_bytes(record: Mapping[str, Any]) -> bytes:
    """Serialize the exact ten-field record in the MSSV-prescribed field order."""
    if not isinstance(record, Mapping):
        raise ChangeError("CHANGE_FIELD_SET_INVALID", "record must be an object")
    if tuple(record.keys()) != FIELD_ORDER:
        raise ChangeError(
            "CHANGE_FIELD_SET_INVALID",
            "record keys must be exactly the ten canonical fields in canonical order",
        )
    sequence = record["SEQUENCE"]
    if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence <= 0:
        raise ChangeError("CHANGE_FIELD_VALUE_INVALID", "SEQUENCE must be a positive integer")
    mode = record["MODE"]
    if isinstance(mode, bool) or not isinstance(mode, int) or mode not in (0, 1):
        raise ChangeError("CHANGE_FIELD_VALUE_INVALID", "MODE must be integer 0 or 1")
    cause = record["CAUSE"]
    if cause != "NONE":
        if isinstance(cause, bool) or not isinstance(cause, int) or cause <= 0 or cause >= sequence:
            raise ChangeError("CHANGE_CAUSE_NOT_EARLIER", "CAUSE must be NONE or a positive earlier SEQUENCE")
    for field in FIELD_ORDER:
        value = record[field]
        if field in ("SEQUENCE", "MODE", "CAUSE"):
            continue
        if isinstance(value, bool) or not isinstance(value, (str, int)):
            raise ChangeError(
                "CHANGE_FIELD_VALUE_INVALID",
                f"{field} must be one atomic string/integer value under this TEST_ONLY adapter",
            )
        if isinstance(value, str) and not unicodedata.is_normalized("NFC", value):
            raise ChangeError("CHANGE_FIELD_VALUE_INVALID", f"{field} text must already be Unicode NFC")
    return _canonical_json_bytes({field: record[field] for field in FIELD_ORDER})


def _registry_entry(registry: Any, entry_id: str) -> tuple[str, str, dict[str, Any]]:
    if not isinstance(registry, Mapping):
        raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", "change_kind_registry is required")
    envelope_keys = {
        "schema_id", "schema_version", "registry_id", "registry_version",
        "canonicalization_id", "entries", "content_digest",
    }
    if set(registry) != envelope_keys:
        raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", "change_kind_registry schema is invalid")
    for key in ("schema_id", "schema_version", "registry_id", "registry_version", "canonicalization_id"):
        _text(registry[key], f"change_kind_registry.{key}")
    registry_id = registry["registry_id"]
    registry_version = registry["registry_version"]
    entries = registry["entries"]
    if not isinstance(entries, list):
        raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", "registry entries must be a list")
    digest_body = {key: registry[key] for key in envelope_keys if key != "content_digest"}
    try:
        digest_bytes = json.dumps(
            digest_body, ensure_ascii=False, sort_keys=True,
            separators=(",", ":"), allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError) as exc:
        raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", f"registry is not canonical JSON: {exc}") from exc
    if _digest(registry["content_digest"], "change_kind_registry.content_digest") != _sha256(digest_bytes):
        raise ChangeError("CHANGE_KIND_REGISTRY_DIGEST_MISMATCH", "change-kind registry content digest mismatch")
    found: dict[str, Any] | None = None
    seen: set[str] = set()
    for item in entries:
        if not isinstance(item, Mapping) or set(item) != {"entry_id", "enabled", "allowed_changed_fields"}:
            raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", "change-kind registry entry schema is invalid")
        item_id = _text(item["entry_id"], "registry entry_id")
        if item_id in seen:
            raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", f"duplicate change kind: {item_id}")
        seen.add(item_id)
        if item_id == entry_id:
            found = dict(item)
    if found is None:
        raise ChangeError("CHANGE_KIND_UNKNOWN", f"unknown change kind: {entry_id}")
    if not isinstance(found["enabled"], bool):
        raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", "enabled must be boolean")
    if not found["enabled"]:
        raise ChangeError("CHANGE_KIND_UNKNOWN", f"disabled change kind: {entry_id}")
    if not isinstance(found["allowed_changed_fields"], list):
        raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", "allowed_changed_fields must be a list")
    allowed = set()
    for field in found["allowed_changed_fields"]:
        if not isinstance(field, str) or field not in FIELD_ORDER:
            raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", f"invalid allowed field: {field!r}")
        if field in ("SEQUENCE", "MODE"):
            raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", f"{field} cannot be an editable change field")
        if field in allowed:
            raise ChangeError("CHANGE_KIND_REGISTRY_UNPINNED", f"duplicate allowed field: {field}")
        allowed.add(field)
    found["allowed_changed_fields"] = sorted(allowed)
    return registry_id, registry_version, found


def _validate_cause_receipt(receipt: Any, candidate: Mapping[str, Any], candidate_hash: str) -> str:
    if not isinstance(receipt, Mapping):
        raise ChangeError("CHANGE_CAUSE_LINK_UNVERIFIED", "a LINK receipt is required when CAUSE changes")
    required = {"receipt_ref", "result", "candidate_sequence", "candidate_sha256", "cause_sequence"}
    if set(receipt) != required:
        raise ChangeError("CHANGE_CAUSE_LINK_UNVERIFIED", "LINK receipt schema is invalid")
    receipt_ref = _text(receipt["receipt_ref"], "link_validation_receipt.receipt_ref")
    if receipt["result"] != "PASS":
        raise ChangeError("CHANGE_CAUSE_LINK_UNVERIFIED", "LINK receipt result is not PASS")
    if receipt["candidate_sequence"] != candidate["SEQUENCE"]:
        raise ChangeError("CHANGE_CAUSE_LINK_UNVERIFIED", "LINK receipt candidate sequence mismatch")
    if receipt["candidate_sha256"] != candidate_hash:
        raise ChangeError("CHANGE_CAUSE_LINK_UNVERIFIED", "LINK receipt candidate hash mismatch")
    expected_cause = candidate["CAUSE"]
    if receipt["cause_sequence"] != expected_cause:
        raise ChangeError("CHANGE_CAUSE_LINK_UNVERIFIED", "LINK receipt CAUSE sequence mismatch")
    return receipt_ref


class RevisionController:
    """Canonical ID 005 / position 19 — immutable new-version candidate builder."""

    CANONICAL_ENGINE_ID = CANONICAL_ENGINE_ID
    CANONICAL_STEP_NO = CANONICAL_STEP_NO
    NAME = CANONICAL_NAME
    CLASS = ENGINE_CLASS
    INPUTS = ("parent_record", "candidate_record", "change_kind_registry", "authority_ref")
    OUTPUTS = ("change_candidate", "change_candidate_sha256")

    def execute(self, request: Mapping[str, Any]) -> dict[str, Any]:
        return self.create_candidate(request)

    def create_candidate(self, request: Mapping[str, Any]) -> dict[str, Any]:
        if not isinstance(request, Mapping):
            raise ChangeError("CHANGE_INPUT_INVALID", "request must be an object")
        required = {
            "ledger_id", "change_id", "idempotency_key", "change_kind_id",
            "parent_record", "parent_canonical_bytes", "parent_sha256",
            "candidate_record", "candidate_canonical_bytes", "candidate_sha256",
            "change_kind_registry", "reason_code", "reason_text", "principal_id",
            "authorization_ref", "created_at_utc",
        }
        optional = {"link_validation_receipt"}
        if required - set(request) or set(request) - required - optional:
            raise ChangeError(
                "CHANGE_INPUT_INVALID",
                f"request keys invalid; missing={sorted(required-set(request))}, extra={sorted(set(request)-required-optional)}",
            )

        ledger_id = _text(request["ledger_id"], "ledger_id")
        change_id = _text(request["change_id"], "change_id")
        idempotency_key = _text(request["idempotency_key"], "idempotency_key")
        change_kind_id = _text(request["change_kind_id"], "change_kind_id")
        reason_code = _text(request["reason_code"], "reason_code")
        reason_text = _text(request["reason_text"], "reason_text")
        principal_id = _text(request["principal_id"], "principal_id")
        authorization_ref = _text(request["authorization_ref"], "authorization_ref")
        created_at_utc = _text(request["created_at_utc"], "created_at_utc")

        parent_record = request["parent_record"]
        candidate_record = request["candidate_record"]
        parent_bytes = request["parent_canonical_bytes"]
        candidate_bytes = request["candidate_canonical_bytes"]
        if not isinstance(parent_bytes, bytes) or not isinstance(candidate_bytes, bytes):
            raise ChangeError("CHANGE_INPUT_INVALID", "record canonical bytes must be bytes")
        parent_expected = _digest(request["parent_sha256"], "parent_sha256")
        candidate_expected = _digest(request["candidate_sha256"], "candidate_sha256")
        parent_actual_bytes = canonical_record_bytes(parent_record)
        candidate_actual_bytes = canonical_record_bytes(candidate_record)
        if parent_bytes != parent_actual_bytes:
            raise ChangeError("CHANGE_PARENT_HASH_MISMATCH", "parent bytes do not match supplied ten-field record")
        if candidate_bytes != candidate_actual_bytes:
            raise ChangeError("CHANGE_CANDIDATE_HASH_MISMATCH", "candidate bytes do not match supplied ten-field record")
        parent_actual_hash = _sha256(parent_bytes)
        candidate_actual_hash = _sha256(candidate_bytes)
        if parent_expected != parent_actual_hash:
            raise ChangeError("CHANGE_PARENT_HASH_MISMATCH", "parent record SHA-256 mismatch")
        if candidate_expected != candidate_actual_hash:
            raise ChangeError("CHANGE_CANDIDATE_HASH_MISMATCH", "candidate record SHA-256 mismatch")

        parent_sequence = _positive_int(parent_record["SEQUENCE"], "parent_record.SEQUENCE")
        candidate_sequence = _positive_int(candidate_record["SEQUENCE"], "candidate_record.SEQUENCE")
        if candidate_sequence <= parent_sequence:
            raise ChangeError("CHANGE_SEQUENCE_NOT_MONOTONIC", "new version candidate SEQUENCE must exceed parent SEQUENCE")
        if candidate_record["MODE"] != parent_record["MODE"]:
            raise ChangeError("CHANGE_MODE_MUTATION_FORBIDDEN", "CHANGE cannot change MODE or promote a record")

        registry_id, registry_version, kind_entry = _registry_entry(
            request["change_kind_registry"], change_kind_id
        )
        changed_fields = [
            field for field in FIELD_ORDER
            if field != "SEQUENCE" and parent_record[field] != candidate_record[field]
        ]
        if not changed_fields:
            raise ChangeError("CHANGE_NO_EFFECT", "candidate must change at least one field other than SEQUENCE")
        allowed_fields = set(kind_entry["allowed_changed_fields"])
        prohibited = sorted(set(changed_fields) - allowed_fields)
        if prohibited:
            raise ChangeError(
                "CHANGE_FIELD_SCOPE_INVALID",
                f"changed fields are not permitted by registry entry: {prohibited}",
            )

        cause_receipt_ref = None
        if candidate_record["CAUSE"] != "NONE":
            # The LINK evidence must bind to this exact child candidate hash,
            # not merely to the parent record from which it was derived.
            cause_receipt_ref = _validate_cause_receipt(
                request.get("link_validation_receipt"), candidate_record, candidate_actual_hash
            )
        elif "link_validation_receipt" in request:
            raise ChangeError("CHANGE_CAUSE_LINK_UNVERIFIED", "unexpected LINK receipt when candidate CAUSE is NONE")

        change_manifest = {
            "schema_id": "prime-change-candidate",
            "schema_version": "0.1.0",
            "change_id": change_id,
            "idempotency_key": idempotency_key,
            "engine": {
                "canonical_engine_id": CANONICAL_ENGINE_ID,
                "canonical_name": CANONICAL_NAME,
                "canonical_step_no": CANONICAL_STEP_NO,
                "implementation_version": IMPLEMENTATION_VERSION,
                "execution_profile": EXECUTION_PROFILE,
            },
            "ledger_id": ledger_id,
            "change_kind": {
                "entry_id": change_kind_id,
                "registry_id": registry_id,
                "registry_version": registry_version,
                "registry_content_digest": request["change_kind_registry"]["content_digest"],
                "allowed_changed_fields": kind_entry["allowed_changed_fields"],
            },
            "parent": {
                "sequence": parent_sequence,
                "record_sha256": parent_actual_hash,
            },
            "candidate": {
                "sequence": candidate_sequence,
                "record_sha256": candidate_actual_hash,
                "record": {field: candidate_record[field] for field in FIELD_ORDER},
                "canonical_bytes_base64": base64.b64encode(candidate_bytes).decode("ascii"),
            },
            "changed_fields": changed_fields,
            "reason": {"code": reason_code, "text": reason_text},
            "actor": {"principal_id": principal_id, "authorization_ref": authorization_ref},
            "created_at_utc": created_at_utc,
            "cause_validation": {
                "required": candidate_record["CAUSE"] != "NONE",
                "link_receipt_ref": cause_receipt_ref,
                "receipt_binding_checked": cause_receipt_ref is not None,
                "signature_verification": "NOT_PERFORMED_BY_CHANGE",
            },
            "preservation": {
                "parent_record_mutated": False,
                "parent_record_sha256_after": parent_actual_hash,
                "sequence_allocation": "NOT_PERFORMED_BY_CHANGE",
                "ledger_persistence": "NOT_PERFORMED",
                "event_persistence": "NOT_PERFORMED",
                "authorization_verification": "NOT_PERFORMED",
                "signature_verification": "NOT_PERFORMED",
                "mode_promotion": "NOT_PERFORMED",
                "truth_assessment": "NOT_PERFORMED",
            },
        }
        payload_digest = _sha256(_canonical_json_bytes(change_manifest))
        return {
            "change_candidate": change_manifest,
            "change_candidate_sha256": payload_digest,
            "slot_outcome": "FIRED",
        }


__all__ = [
    "RevisionController", "ChangeError", "canonical_record_bytes", "FIELD_ORDER",
    "CANONICAL_ENGINE_ID", "CANONICAL_NAME", "CANONICAL_STEP_NO", "ENGINE_CLASS",
    "BINDING_CLASS", "IMPLEMENTATION_VERSION",
]
