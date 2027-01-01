# FILE ID: 007.28 — PROPOSED / NOT CONFIRMED IN CURRENT 001.02
# CANONICAL CANDIDATE FILENAME: 007.28_POS19_CHANGE_CHG.py
# OWNER: Item 007 — item/007-prime-runtime-core (current owner map)
# PURPOSE: TEST_ONLY candidate builder for canonical CHANGE engine ID 005 at firing position 19.
# STATUS: TEST_ONLY IMPLEMENTATION CANDIDATE; NOT BOUND, NOT RATIFIED, NOT PRODUCTION QUALIFIED.
# AUTHORITY: 003.01 MSSV V2.0.0 (OWNER-RATIFIED), especially §§2, 3.2, 4.2–4.4, 5, 8, 11.1–11.2, 16, 18.3, 18.5 and 20.
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-CHANGE-005 — create a new quantity-change candidate without modifying an existing record.
# IMPLEMENTATION_SCOPE: TEST_ONLY_PURE_CANDIDATE_BUILDER; NO_LEDGER_WRITE; NO_ARC_DISPATCH; NO_SEQUENCE_ALLOCATION.
# INPUTS: An immutable ten-field base-record snapshot, expected base digest, TEST_ONLY ORDER reservation, change reason and explicit request metadata.
# OUTPUTS: A new ten-field candidate plus external change/supersession proposal envelope.
# DEPENDENCIES: Python 3.11+ standard library only.
# PARENT GENERATOR: NOT_APPLICABLE.
# CREATED: 2026-12-31; Africa/Johannesburg.
# TESTS: test_change_005_testonly.py (package-local; not an allocated Item009 file).
# EVIDENCE: Local TEST_ONLY execution report shipped in this package; Windows/Python 3.11 remains NOT_TESTED here.

"""PRIME CHANGE (ID 005, firing position 19) — TEST_ONLY candidate builder.

The ratified MSSV maps CHANGE to QUANTITY only. The implementation therefore
creates a new ten-field candidate with a fresh SEQUENCE supplied by an external
ORDER reservation and a changed QUANTITY. The original record is never edited.

This module deliberately does not write a ledger, allocate a sequence, create
an ARC event, validate a production signature, resolve an approved link-kind
registry, or perform MODE 0 -> MODE 1 promotion.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from enum import Enum
from hashlib import sha256
import json
import re
import unicodedata
from types import MappingProxyType
from typing import Any, Mapping, Sequence


ENGINE_ID = "005"
ENGINE_NAME = "CHANGE"
FIRING_POSITION = 19
ENGINE_CLASS = "SKILL"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
EXECUTION_PROFILE = "TEST_ONLY"

FIELD_ORDER: tuple[str, ...] = (
    "SEQUENCE",
    "LOCATION",
    "MODE",
    "SOURCE",
    "RELATION",
    "TARGET",
    "QUANTITY",
    "RESULT",
    "OBSERVATION",
    "CAUSE",
)

# This is a package-local synthetic list for tests only. It is NOT a ratified
# or signed production change-type registry.
class TestOnlyChangeKind(str, Enum):
    CORRECTION = "CORRECTION"
    REVISION = "REVISION"
    SUPERSESSION = "SUPERSESSION"


class ChangeError(ValueError):
    """A fail-closed CHANGE error with a package-local, unregistered code."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


@dataclass(frozen=True)
class TestOnlySequenceReservation:
    """Synthetic proof-shaped input from ORDER; not an authenticated receipt."""

    sequence: int
    reservation_ref: str
    allocator_engine_id: str = "020"
    allocator_position: int = 11
    execution_profile: str = EXECUTION_PROFILE


@dataclass(frozen=True)
class ChangeRequest:
    """All behaviour-affecting request data is explicit and pinned."""

    change_request_id: str
    idempotency_key: str
    base_record_ref: str
    base_record: Mapping[str, Any]
    expected_base_record_digest: str
    sequence_reservation: TestOnlySequenceReservation
    change_kind: str
    proposed_quantity: int | Decimal
    reason: str
    actor_principal: str
    occurred_at_utc: str
    supporting_refs: tuple[str, ...] = ()
    authority_ref: str | None = None
    ruleset_version: str = "CHANGE-RULESET-TESTONLY-0.1.0"
    execution_profile: str = EXECUTION_PROFILE


@dataclass(frozen=True)
class ChangeResult:
    """A candidate result; none of its metadata is a canonical record field."""

    change_request_id: str
    engine_id: str
    engine_name: str
    firing_position: int
    engine_class: str
    operation_status: str
    base_record_ref: str
    base_sequence: int
    candidate_sequence: int
    changed_value_fields: tuple[str, ...]
    candidate_record: Mapping[str, Any]
    base_record_digest_testonly: str
    candidate_record_digest_testonly: str
    request_digest_testonly: str
    change_envelope: Mapping[str, Any]
    relation_proposal: Mapping[str, Any]

    def to_dict(self) -> dict[str, Any]:
        """Return a detached JSON-compatible view; it is not a PRIME record."""
        return {
            "change_request_id": self.change_request_id,
            "engine_id": self.engine_id,
            "engine_name": self.engine_name,
            "firing_position": self.firing_position,
            "engine_class": self.engine_class,
            "operation_status": self.operation_status,
            "base_record_ref": self.base_record_ref,
            "base_sequence": self.base_sequence,
            "candidate_sequence": self.candidate_sequence,
            "changed_value_fields": list(self.changed_value_fields),
            "candidate_record": dict(self.candidate_record),
            "base_record_digest_testonly": self.base_record_digest_testonly,
            "candidate_record_digest_testonly": self.candidate_record_digest_testonly,
            "request_digest_testonly": self.request_digest_testonly,
            "change_envelope": _thaw_json(self.change_envelope),
            "relation_proposal": _thaw_json(self.relation_proposal),
        }



def _freeze_json(value: Any) -> Any:
    """Recursively freeze JSON-like metadata before returning a result."""
    if isinstance(value, Mapping):
        return MappingProxyType({key: _freeze_json(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(_freeze_json(item) for item in value)
    return value


def _thaw_json(value: Any) -> Any:
    """Return detached JSON-compatible containers from recursively frozen data."""
    if isinstance(value, Mapping):
        return {key: _thaw_json(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_thaw_json(item) for item in value]
    return value

def _fail(code: str, message: str) -> None:
    raise ChangeError(code, message)


def _require_nfc_text(value: Any, label: str, *, max_length: int = 4096) -> str:
    if not isinstance(value, str):
        _fail("CHANGE_TEXT_TYPE_INVALID", f"{label} must be text.")
    if not value or not value.strip():
        _fail("CHANGE_TEXT_REQUIRED", f"{label} must not be empty.")
    if len(value) > max_length:
        _fail("CHANGE_TEXT_TOO_LONG", f"{label} exceeds {max_length} characters.")
    if unicodedata.normalize("NFC", value) != value:
        _fail("CHANGE_TEXT_NOT_NFC", f"{label} must already be NFC; CHANGE will not normalize it.")
    if "\x00" in value:
        _fail("CHANGE_TEXT_NUL", f"{label} contains a NUL character.")
    return value


def _canonical_decimal(value: Decimal) -> str:
    if not value.is_finite():
        _fail("CHANGE_QUANTITY_NONFINITE", "QUANTITY must be a finite Decimal.")
    if value.is_zero():
        return "0"
    normalized = value.normalize()
    # Fixed-point notation is used; no rounding is performed.
    text = format(normalized, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    if text in {"-0", "+0", ""}:
        return "0"
    return text


def _quantity_value(value: Any, label: str) -> int | Decimal:
    if isinstance(value, bool) or isinstance(value, float):
        _fail("CHANGE_QUANTITY_TYPE_INVALID", f"{label} must be an int or Decimal; bool/float are forbidden.")
    if isinstance(value, int):
        return value
    if isinstance(value, Decimal):
        _canonical_decimal(value)  # finite-value check
        return value
    _fail("CHANGE_QUANTITY_TYPE_INVALID", f"{label} must be an int or Decimal; string parsing is not implicit.")


def _json_scalar(value: Any) -> str:
    """Canonical test-only JSON scalar encoding; Decimal is emitted as a number."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, Decimal):
        return _canonical_decimal(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    if value is None:
        return "null"
    _fail("CHANGE_RECORD_VALUE_NOT_SCALAR", "PRIME record values must be supported scalar values.")


def canonical_record_bytes_testonly(record: Mapping[str, Any]) -> bytes:
    """Serialize the exact ten fields for TEST_ONLY digests; NOT MSSV JCS."""
    if tuple(record.keys()) != FIELD_ORDER:
        _fail(
            "CHANGE_RECORD_FIELD_ORDER_INVALID",
            "Record keys must be exactly the ten canonical fields in MSSV order.",
        )
    pairs: list[str] = []
    for field in FIELD_ORDER:
        key = json.dumps(field, ensure_ascii=False, separators=(",", ":"))
        value = _json_scalar(record[field])
        pairs.append(f"{key}:{value}")
    return ("{" + ",".join(pairs) + "}").encode("utf-8")


def record_digest_testonly(record: Mapping[str, Any]) -> str:
    """Domain-separated digest for fixture correlation only; not an official hash."""
    payload = canonical_record_bytes_testonly(record)
    return sha256(b"AXIOMPRIME-CHANGE-TESTONLY-RECORD-v1\0" + payload).hexdigest()


def _validate_ten_field_record(record: Mapping[str, Any], label: str) -> None:
    if not isinstance(record, Mapping):
        _fail("CHANGE_BASE_RECORD_TYPE_INVALID", f"{label} must be a mapping.")
    keys = tuple(record.keys())
    if keys != FIELD_ORDER:
        missing = [field for field in FIELD_ORDER if field not in record]
        extra = [field for field in keys if field not in FIELD_ORDER]
        _fail(
            "CHANGE_RECORD_SCHEMA_INVALID",
            f"{label} must contain the exact ten fields in order; missing={missing}; extra={extra}.",
        )

    sequence = record["SEQUENCE"]
    if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence <= 0:
        _fail("CHANGE_SEQUENCE_INVALID", f"{label}.SEQUENCE must be a positive integer (not bool).")

    mode = record["MODE"]
    if isinstance(mode, bool) or not isinstance(mode, int) or mode not in (0, 1):
        _fail("CHANGE_MODE_INVALID", f"{label}.MODE must be exactly integer 0 or 1.")

    _quantity_value(record["QUANTITY"], f"{label}.QUANTITY")

    cause = record["CAUSE"]
    if cause != "NONE":
        if isinstance(cause, bool) or not isinstance(cause, int) or cause <= 0 or cause >= sequence:
            _fail("CHANGE_CAUSE_INVALID", f"{label}.CAUSE must be NONE or an earlier positive SEQUENCE.")

    for field in ("LOCATION", "SOURCE", "RELATION", "TARGET", "RESULT", "OBSERVATION"):
        value = record[field]
        if isinstance(value, bool) or not isinstance(value, (str, int)):
            _fail("CHANGE_RECORD_VALUE_INVALID", f"{label}.{field} must be a scalar string or integer.")
        if isinstance(value, str):
            _require_nfc_text(value, f"{label}.{field}")

    canonical_record_bytes_testonly(record)


def _parse_utc_timestamp(value: Any) -> str:
    text = _require_nfc_text(value, "occurred_at_utc", max_length=64)
    if not text.endswith("Z"):
        _fail("CHANGE_TIMESTAMP_NOT_UTC", "occurred_at_utc must be an explicit UTC timestamp ending in Z.")
    try:
        parsed = datetime.fromisoformat(text[:-1] + "+00:00")
    except ValueError as exc:
        _fail("CHANGE_TIMESTAMP_INVALID", f"occurred_at_utc is not valid ISO-8601: {exc}")
    if parsed.tzinfo is None or parsed.utcoffset() != timezone.utc.utcoffset(parsed):
        _fail("CHANGE_TIMESTAMP_NOT_UTC", "occurred_at_utc must be UTC.")
    return text


def _request_digest_testonly(request: ChangeRequest, base_digest: str, quantity: int | Decimal) -> str:
    reservation = request.sequence_reservation
    payload = {
        "change_request_id": request.change_request_id,
        "idempotency_key": request.idempotency_key,
        "base_record_ref": request.base_record_ref,
        "base_record_digest_testonly": base_digest,
        "candidate_sequence": reservation.sequence,
        "sequence_reservation_ref": reservation.reservation_ref,
        "change_kind": request.change_kind,
        "proposed_quantity": _canonical_decimal(Decimal(quantity)) if isinstance(quantity, int) else _canonical_decimal(quantity),
        "reason": request.reason,
        "actor_principal": request.actor_principal,
        "occurred_at_utc": request.occurred_at_utc,
        "supporting_refs": list(request.supporting_refs),
        "authority_ref": request.authority_ref,
        "ruleset_version": request.ruleset_version,
        "execution_profile": request.execution_profile,
    }
    encoded = json.dumps(
        payload,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
        allow_nan=False,
    ).encode("utf-8")
    return sha256(b"AXIOMPRIME-CHANGE-TESTONLY-REQUEST-v1\0" + encoded).hexdigest()


class RevisionController:
    """Stateless CHANGE candidate builder; no canonical persistence side effects."""

    canonical_engine_id = ENGINE_ID
    canonical_step_no = FIRING_POSITION
    engine_name = ENGINE_NAME
    engine_class = ENGINE_CLASS
    implementation_version = IMPLEMENTATION_VERSION

    def create_candidate(self, request: ChangeRequest) -> ChangeResult:
        if not isinstance(request, ChangeRequest):
            _fail("CHANGE_REQUEST_TYPE_INVALID", "request must be a ChangeRequest instance.")
        if request.execution_profile != EXECUTION_PROFILE:
            _fail("CHANGE_PROFILE_UNSUPPORTED", "This package supports TEST_ONLY only; PRODUCTION is refused.")
        if not isinstance(request.sequence_reservation, TestOnlySequenceReservation):
            _fail("CHANGE_SEQUENCE_RESERVATION_INVALID", "sequence_reservation must be a TestOnlySequenceReservation.")
        if request.sequence_reservation.execution_profile != EXECUTION_PROFILE:
            _fail("CHANGE_RESERVATION_PROFILE_INVALID", "Sequence reservation must be a TEST_ONLY fixture.")

        _require_nfc_text(request.change_request_id, "change_request_id", max_length=128)
        _require_nfc_text(request.idempotency_key, "idempotency_key", max_length=256)
        _require_nfc_text(request.base_record_ref, "base_record_ref", max_length=512)
        _require_nfc_text(request.reason, "reason", max_length=4000)
        _require_nfc_text(request.actor_principal, "actor_principal", max_length=256)
        _require_nfc_text(request.ruleset_version, "ruleset_version", max_length=128)
        occurred_at_utc = _parse_utc_timestamp(request.occurred_at_utc)

        if request.authority_ref is not None:
            _require_nfc_text(request.authority_ref, "authority_ref", max_length=512)
        if not isinstance(request.supporting_refs, tuple):
            _fail("CHANGE_SUPPORTING_REFS_TYPE_INVALID", "supporting_refs must be a tuple of reference strings.")
        for index, reference in enumerate(request.supporting_refs):
            _require_nfc_text(reference, f"supporting_refs[{index}]", max_length=1024)

        try:
            change_kind = TestOnlyChangeKind(request.change_kind)
        except (ValueError, TypeError):
            _fail(
                "CHANGE_KIND_NOT_IN_TEST_REGISTRY",
                "change_kind is not in the package-local synthetic TEST_ONLY vocabulary.",
            )

        base = dict(request.base_record)
        _validate_ten_field_record(base, "base_record")
        actual_base_digest = record_digest_testonly(base)
        expected_digest = request.expected_base_record_digest
        if not isinstance(expected_digest, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_digest):
            _fail("CHANGE_EXPECTED_BASE_DIGEST_INVALID", "expected_base_record_digest must be 64 lowercase hex characters.")
        if actual_base_digest != expected_digest:
            _fail("CHANGE_BASE_DIGEST_MISMATCH", "The supplied base record does not match expected_base_record_digest.")

        reservation = request.sequence_reservation
        if not isinstance(reservation, TestOnlySequenceReservation):
            _fail("CHANGE_SEQUENCE_RESERVATION_INVALID", "sequence_reservation must be a TestOnlySequenceReservation.")
        if reservation.allocator_engine_id != "020" or reservation.allocator_position != 11:
            _fail("CHANGE_SEQUENCE_ALLOCATOR_MISMATCH", "Candidate SEQUENCE must be pre-reserved by canonical ORDER (ID 020, position 11).")
        _require_nfc_text(reservation.reservation_ref, "sequence_reservation.reservation_ref", max_length=512)
        if isinstance(reservation.sequence, bool) or not isinstance(reservation.sequence, int) or reservation.sequence <= 0:
            _fail("CHANGE_RESERVED_SEQUENCE_INVALID", "The ORDER reservation must contain a positive integer sequence.")
        base_sequence = base["SEQUENCE"]
        if reservation.sequence <= base_sequence:
            _fail("CHANGE_SEQUENCE_NOT_NEW", "The ORDER-reserved candidate SEQUENCE must be greater than the historical base SEQUENCE.")

        proposed_quantity = _quantity_value(request.proposed_quantity, "proposed_quantity")
        old_quantity = _quantity_value(base["QUANTITY"], "base_record.QUANTITY")
        if proposed_quantity == old_quantity:
            _fail("CHANGE_NO_EFFECT", "Proposed QUANTITY equals the existing QUANTITY; no new version candidate is created.")

        # CHANGE is field-scoped to QUANTITY. It changes no other semantic field.
        candidate = dict(base)
        candidate["SEQUENCE"] = reservation.sequence  # supplied by ORDER; never allocated here
        candidate["QUANTITY"] = proposed_quantity
        _validate_ten_field_record(candidate, "candidate_record")

        # MODE is immutable. The explicit comparison protects against accidental
        # promotion/demotion even if this implementation is later extended.
        if candidate["MODE"] != base["MODE"]:
            _fail("CHANGE_MODE_MUTATION", "CHANGE MUST preserve MODE; promotion requires a separate seven-gate process.")

        candidate_digest = record_digest_testonly(candidate)
        request_digest = _request_digest_testonly(request, actual_base_digest, proposed_quantity)
        change_envelope = {
            "schema_id": "AXIOMPRIME-CHANGE-ENVELOPE-TESTONLY",
            "schema_version": "0.1.0-test-only",
            "execution_profile": EXECUTION_PROFILE,
            "engine_id": ENGINE_ID,
            "engine_name": ENGINE_NAME,
            "canonical_step_no": FIRING_POSITION,
            "engine_class": ENGINE_CLASS,
            "implementation_version": IMPLEMENTATION_VERSION,
            "change_request_id": request.change_request_id,
            "idempotency_key": request.idempotency_key,
            "change_kind": change_kind.value,
            "base_record_ref": request.base_record_ref,
            "base_sequence": base_sequence,
            "base_record_digest_testonly": actual_base_digest,
            "candidate_sequence": reservation.sequence,
            "sequence_reservation_ref": reservation.reservation_ref,
            "sequence_allocator": {"engine_id": "020", "position": 11},
            "changed_value_fields": ["QUANTITY"],
            "identity_field_assigned_by_order": "SEQUENCE",
            "reason": request.reason,
            "actor_principal_asserted_not_authenticated": request.actor_principal,
            "authority_ref_unverified": request.authority_ref,
            "supporting_refs_unverified": list(request.supporting_refs),
            "occurred_at_utc": occurred_at_utc,
            "ruleset_version": request.ruleset_version,
            "candidate_record_digest_testonly": candidate_digest,
            "request_digest_testonly": request_digest,
            "persistence": "NOT_PERFORMED_LOG_OWNS_COMMIT",
            "history_mutation": "NONE",
            "mode_transition": "NONE",
            "production_signature": "NOT_PRESENT",
        }
        relation_proposal = {
            "proposal_type": "SUPERSESSION_RELATION_CANDIDATE",
            "link_kind_candidate": "SUPERSEDES",
            "status": "PROPOSED_NOT_REGISTERED_OR_AUTHENTICATED",
            "from_record_ref": request.base_record_ref,
            "from_sequence": base_sequence,
            "to_candidate_sequence": reservation.sequence,
            "reason": request.reason,
            "change_request_id": request.change_request_id,
            "authority_ref_unverified": request.authority_ref,
        }

        # MappingProxyType prevents accidental in-place edits to the returned
        # candidate/envelopes. The base record supplied by the caller was copied.
        return ChangeResult(
            change_request_id=request.change_request_id,
            engine_id=ENGINE_ID,
            engine_name=ENGINE_NAME,
            firing_position=FIRING_POSITION,
            engine_class=ENGINE_CLASS,
            operation_status="CANDIDATE_BUILT_TEST_ONLY",
            base_record_ref=request.base_record_ref,
            base_sequence=base_sequence,
            candidate_sequence=reservation.sequence,
            changed_value_fields=("QUANTITY",),
            candidate_record=MappingProxyType(candidate),
            base_record_digest_testonly=actual_base_digest,
            candidate_record_digest_testonly=candidate_digest,
            request_digest_testonly=request_digest,
            change_envelope=_freeze_json(change_envelope),
            relation_proposal=_freeze_json(relation_proposal),
        )


def build_change_candidate(request: ChangeRequest) -> ChangeResult:
    """Convenience function using the stateless RevisionController."""
    return RevisionController().create_candidate(request)


__all__ = [
    "ENGINE_ID",
    "ENGINE_NAME",
    "FIRING_POSITION",
    "ENGINE_CLASS",
    "IMPLEMENTATION_VERSION",
    "FIELD_ORDER",
    "TestOnlyChangeKind",
    "ChangeError",
    "TestOnlySequenceReservation",
    "ChangeRequest",
    "ChangeResult",
    "RevisionController",
    "build_change_candidate",
    "canonical_record_bytes_testonly",
    "record_digest_testonly",
]
