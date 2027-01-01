# FILE ID: 007.19 (PROPOSED; FORMAL ITEM001 RESERVATION NOT VERIFIED)
# CANONICAL PATH: 007_PRIME_RUNTIME_CORE/007.19_POS10_PACK_PCK.py
# OWNER: Item 007 — PRIME Runtime Core
# PURPOSE: TEST_ONLY reference implementation for canonical PACK engine ID 014, firing position 10.
# AUTHORITY: Owner-ratified Item 005 MSSV V2.0.0; §§2, 3, 4, 5, 9, 11, 15 and 16.
# STATUS: TEST_ONLY CANDIDATE; NOT PRODUCTION; NOT REGISTERED; NOT QUALIFIED.
# INPUT: One atomic claim's field values from the declared upstream processing result.
# OUTPUT: Structurally validated ten-field candidate, or a pre-ORDER staging envelope held for SEQUENCE allocation.
# CONTRACT / CONFORMANCE TEST: Item009 IDs NOT_ALLOCATED_OR_NOT_VERIFIED; included tests are local authoring checks only.
# IMPLEMENTATION CLASS: RowBuilder (proposed binding name; controlled binding NOT_PROVED).
# CREATED: 2026-12-31; Africa/Johannesburg.
# LIMITATION: Test serializer and local validation fixtures are not signed controlled artefacts, a production binding,
#             an ORDER allocator, a canonical ledger, an ARC dispatcher, or a production qualification result.

"""PRIME engine 014 — PACK, firing position 10 (SPINE).

This module is a standard-library-only TEST_ONLY reference candidate.

PACK's assigned responsibility is to build and validate the exact ten-field
record candidate. It does not allocate SEQUENCE: ORDER (engine 020, position
11) owns monotonic ledger sequence allocation. The MSSV V2.0.0 text defines
both constraints but does not fully specify the pre-ORDER representation.

To avoid inventing a SEQUENCE placeholder, this implementation exposes two
explicitly different values:

* PreOrderStagingCandidate: nine non-SEQUENCE fields plus a domain-separated
  staging digest. It is not a canonical PRIME record and is held pending ORDER.
* PackCandidate: an exact ten-field record with a positive integer SEQUENCE
  supplied by the caller. PACK validates but never allocates or changes it.

The caller-supplied sequence and optional ORDER reference are not
cryptographically authenticated here. A candidate is therefore never
production-commit eligible. The local JSON serializer is deterministic and
fixed-order for finite TEST_ONLY checks; it is not asserted to be RFC 8785 JCS
or the approved production canonicalization implementation.

No write, network, ledger, ARC, sequence-allocation, evidence-acquisition,
MODE-promotion, LOG, or production operation is performed by this module.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
import hashlib
import json
import re
import unicodedata
from types import MappingProxyType
from typing import Any, Mapping, Optional, Sequence

ENGINE_ID = "014"
ENGINE_NAME = "PACK"
ENGINE_ACRONYM = "PCK"  # Filename alias only.
STEP_NO = 10
ENGINE_CLASS = "SPINE"
IMPLEMENTATION_CLASS = "RowBuilder"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
MSSV_VERSION = "2.0.0"
EXECUTION_PROFILE = "TEST_ONLY"
OUTCOME = "FIRED"
ACTIVATION_DECISION = "MANDATORY"

CANONICAL_FIELDS: tuple[str, ...] = (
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
PRE_ORDER_FIELDS: tuple[str, ...] = tuple(
    field for field in CANONICAL_FIELDS if field != "SEQUENCE"
)

_RECORD_DOMAIN = b"AXI0MPR1ME-PACK-RECORD-TESTONLY-v1\0"
_STAGING_DOMAIN = b"AXI0MPR1ME-PACK-STAGING-TESTONLY-v1\0"
_CANDIDATE_ID_DOMAIN = b"AXI0MPR1ME-PACK-CANDIDATE-ID-TESTONLY-v1\0"
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_MAX_DECIMAL_DIGITS = 256
_MAX_DECIMAL_ADJUSTED_EXPONENT = 256


class PackError(Exception):
    """Base exception for PACK candidate construction and validation."""


class PackInputError(PackError):
    """Input is malformed, incomplete, ambiguous or outside the declared profile."""


class PackValidationError(PackError):
    """A field violates the ten-field record's structural/type rules."""


class PackIntegrityError(PackError):
    """A candidate's bytes, field order or digest fail read-back validation."""


class PackProfileError(PackError):
    """An execution profile other than isolated TEST_ONLY was requested."""


@dataclass(frozen=True)
class PackCandidate:
    """Immutable in-memory ten-field candidate; not a committed ledger record."""

    candidate_id: str
    record: Mapping[str, Any]
    record_bytes: bytes
    test_only_candidate_sha256: str
    order_assignment_ref: Optional[str]
    validation: Mapping[str, str]
    status: str
    execution_profile: str
    implementation_version: str
    mssv_version: str
    promotion_context: Optional[Mapping[str, Any]] = None

    @property
    def production_commit_eligible(self) -> bool:
        """Always false: this implementation cannot authenticate ORDER or production authority."""
        return False


@dataclass(frozen=True)
class PreOrderStagingCandidate:
    """Held pre-ORDER envelope; deliberately not a ten-field PRIME record."""

    staging_id: str
    fields: Mapping[str, Any]
    staging_bytes: bytes
    test_only_staging_sha256: str
    status: str
    missing_field: str
    sequence_state: str
    execution_profile: str
    implementation_version: str
    mssv_version: str


class RowBuilder:
    """Build and validate TEST_ONLY PACK candidates without allocating sequence numbers.

    Optional token sets are local test fixtures only. They are not treated as
    signed/approved production vocabularies. Omitting them leaves vocabulary
    checks explicitly NOT_TESTED rather than silently treating arbitrary tokens
    as approved.
    """

    def __init__(
        self,
        *,
        execution_profile: str = "TEST_ONLY",
        location_tokens: Optional[Sequence[str]] = None,
        relation_tokens: Optional[Sequence[str]] = None,
        quantity_sentinels: Sequence[str] = (),
        vocabulary_fixture_id: Optional[str] = None,
        vocabulary_fixture_version: Optional[str] = None,
    ) -> None:
        if execution_profile != "TEST_ONLY":
            raise PackProfileError("PACK_TEST_ONLY_ONLY: production execution is not implemented")
        self.execution_profile = execution_profile
        self._location_tokens = self._normalise_fixture_set("LOCATION", location_tokens)
        self._relation_tokens = self._normalise_fixture_set("RELATION", relation_tokens)
        self._quantity_sentinels = self._normalise_fixture_set("QUANTITY", quantity_sentinels)
        self._vocabulary_fixture_id = vocabulary_fixture_id
        self._vocabulary_fixture_version = vocabulary_fixture_version

        if any((self._location_tokens, self._relation_tokens, self._quantity_sentinels)):
            if not vocabulary_fixture_id or not vocabulary_fixture_version:
                raise PackInputError(
                    "TEST_FIXTURE_ID_AND_VERSION_REQUIRED: token/sentinel fixtures must be identified"
                )

    @staticmethod
    def _normalise_fixture_set(field_name: str, values: Optional[Sequence[str]]) -> Optional[frozenset[str]]:
        if values is None:
            return None
        if isinstance(values, (str, bytes, bytearray)):
            raise PackInputError(f"{field_name}_FIXTURE_MUST_BE_A_SEQUENCE_OF_TOKENS")
        normalised: set[str] = set()
        for value in values:
            if not isinstance(value, str) or not value or value.strip() == "":
                raise PackInputError(f"{field_name}_FIXTURE_TOKEN_INVALID")
            if unicodedata.normalize("NFC", value) != value:
                raise PackInputError(f"{field_name}_FIXTURE_TOKEN_NOT_NFC")
            normalised.add(value)
        return frozenset(normalised)

    @staticmethod
    def _required_mapping(fields: Mapping[str, Any], expected: tuple[str, ...], *, include_sequence: bool) -> dict[str, Any]:
        if not isinstance(fields, Mapping):
            raise PackInputError("FIELDS_NOT_MAPPING")
        actual = set(fields.keys())
        expected_set = set(expected)
        missing = [name for name in expected if name not in actual]
        extra = sorted(str(name) for name in actual - expected_set)
        if missing or extra:
            details = []
            if missing:
                details.append("MISSING=" + ",".join(missing))
            if extra:
                details.append("EXTRA=" + ",".join(extra))
            raise PackInputError("FIELD_SET_INVALID:" + ";".join(details))
        # Copy by the normative field order, never by caller mapping order.
        return {name: fields[name] for name in expected}

    @staticmethod
    def _validate_text(field_name: str, value: Any) -> str:
        if not isinstance(value, str) or value == "" or value.strip() == "":
            raise PackValidationError(f"{field_name}_MUST_BE_NONEMPTY_TEXT")
        if unicodedata.normalize("NFC", value) != value:
            raise PackValidationError(f"{field_name}_MUST_ALREADY_BE_NFC")
        # UTF-8 encodability rejects unpaired surrogate code points.
        try:
            value.encode("utf-8", errors="strict")
        except UnicodeEncodeError as exc:
            raise PackValidationError(f"{field_name}_NOT_VALID_UNICODE_SCALAR_TEXT") from exc
        return value

    @staticmethod
    def _decimal_lexeme(value: Decimal) -> str:
        if not value.is_finite():
            raise PackValidationError("NONFINITE_DECIMAL_NOT_ALLOWED")
        tup = value.as_tuple()
        if len(tup.digits) > _MAX_DECIMAL_DIGITS:
            raise PackValidationError("DECIMAL_DIGIT_LIMIT_EXCEEDED")
        if value != 0 and abs(value.adjusted()) > _MAX_DECIMAL_ADJUSTED_EXPONENT:
            raise PackValidationError("DECIMAL_EXPONENT_LIMIT_EXCEEDED")
        if value == 0:
            return "0"
        # Exact, non-rounding fixed-point representation; strip only redundant
        # fractional zeroes, not significant digits or units.
        text = format(value, "f")
        if "." in text:
            text = text.rstrip("0").rstrip(".")
        if text in {"-0", "+0", ""}:
            return "0"
        if text.startswith("+"):
            text = text[1:]
        return text

    @classmethod
    def _validate_scalar(cls, field_name: str, value: Any, *, allow_bool: bool = False) -> Any:
        if isinstance(value, str):
            cls._validate_text(field_name, value)
            return value
        if isinstance(value, bool):
            if allow_bool:
                return value
            raise PackValidationError(f"{field_name}_BOOLEAN_NOT_ALLOWED")
        if isinstance(value, int):
            return value
        if isinstance(value, Decimal):
            cls._decimal_lexeme(value)
            return value
        # In particular, reject float, None, mappings, sequences and custom
        # objects; the candidate must contain one atomic scalar per field.
        raise PackValidationError(f"{field_name}_MUST_BE_ATOMIC_SUPPORTED_SCALAR")

    def _validate_record_fields(self, fields: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, str]]:
        record = self._required_mapping(fields, CANONICAL_FIELDS, include_sequence=True)
        checks: dict[str, str] = {}

        sequence = record["SEQUENCE"]
        if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence <= 0:
            raise PackValidationError("SEQUENCE_MUST_BE_POSITIVE_INTEGER_NOT_BOOLEAN")
        checks["sequence_value_type"] = "PASS"

        location = self._validate_text("LOCATION", record["LOCATION"])
        source = self._validate_text("SOURCE", record["SOURCE"])
        relation = self._validate_text("RELATION", record["RELATION"])
        target = self._validate_text("TARGET", record["TARGET"])
        checks["text_scalar_and_nfc"] = "PASS"

        mode = record["MODE"]
        if isinstance(mode, bool) or not isinstance(mode, int) or mode not in (0, 1):
            raise PackValidationError("MODE_MUST_BE_EXACT_INTEGER_0_OR_1")
        checks["mode_value"] = "PASS"

        quantity = record["QUANTITY"]
        if isinstance(quantity, str):
            self._validate_text("QUANTITY", quantity)
            if self._quantity_sentinels is None or quantity not in self._quantity_sentinels:
                raise PackValidationError("QUANTITY_STRING_NOT_IN_IDENTIFIED_TEST_SENTINEL_FIXTURE")
            checks["quantity_type"] = "PASS_TEST_ONLY_SENTINEL_FIXTURE"
        elif isinstance(quantity, bool) or not isinstance(quantity, (int, Decimal)):
            raise PackValidationError("QUANTITY_MUST_BE_INTEGER_DECIMAL_OR_APPROVED_SENTINEL")
        else:
            if isinstance(quantity, Decimal):
                self._decimal_lexeme(quantity)
            checks["quantity_type"] = "PASS"

        result = self._validate_scalar("RESULT", record["RESULT"])
        observation = self._validate_scalar("OBSERVATION", record["OBSERVATION"], allow_bool=True)
        checks["result_and_observation_scalar"] = "PASS"

        cause = record["CAUSE"]
        if cause == "NONE":
            checks["cause_shape"] = "PASS"
        elif isinstance(cause, bool) or not isinstance(cause, int) or cause <= 0 or cause >= sequence:
            raise PackValidationError("CAUSE_MUST_BE_NONE_OR_POSITIVE_EARLIER_SEQUENCE")
        else:
            checks["cause_shape"] = "PASS"

        if self._location_tokens is None:
            checks["location_vocabulary"] = "NOT_TESTED"
        elif location not in self._location_tokens:
            raise PackValidationError("LOCATION_NOT_IN_TEST_VOCABULARY_FIXTURE")
        else:
            checks["location_vocabulary"] = "PASS_TEST_ONLY_FIXTURE"

        if self._relation_tokens is None:
            checks["relation_vocabulary"] = "NOT_TESTED"
        elif relation not in self._relation_tokens:
            raise PackValidationError("RELATION_NOT_IN_TEST_VOCABULARY_FIXTURE")
        else:
            checks["relation_vocabulary"] = "PASS_TEST_ONLY_FIXTURE"

        # Preserve a caller-provided scalar exactly. No coercion, rounding,
        # case-folding, whitespace rewriting or implicit unit conversion.
        return record, checks

    def _validate_pre_order_fields(self, fields: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, str]]:
        """Validate the provisional nine-field pre-ORDER staging shape.

        CAUSE can only be checked for positive-integer shape here. Its strict
        earlier-than-current-SEQUENCE rule is rechecked after ORDER supplies
        the sequence in ``complete_staging_after_order``.
        """
        staged = self._required_mapping(fields, PRE_ORDER_FIELDS, include_sequence=False)
        checks: dict[str, str] = {}
        for name in ("LOCATION", "SOURCE", "RELATION", "TARGET"):
            self._validate_text(name, staged[name])

        if isinstance(staged["MODE"], bool) or not isinstance(staged["MODE"], int) or staged["MODE"] not in (0, 1):
            raise PackValidationError("MODE_MUST_BE_EXACT_INTEGER_0_OR_1")
        checks["mode_value"] = "PASS"

        quantity = staged["QUANTITY"]
        if isinstance(quantity, bool) or not isinstance(quantity, (int, Decimal, str)):
            raise PackValidationError("QUANTITY_STAGING_TYPE_INVALID")
        if isinstance(quantity, Decimal):
            self._decimal_lexeme(quantity)
        elif isinstance(quantity, str):
            self._validate_text("QUANTITY", quantity)
            if self._quantity_sentinels is None or quantity not in self._quantity_sentinels:
                raise PackValidationError("QUANTITY_STRING_NOT_IN_IDENTIFIED_TEST_SENTINEL_FIXTURE")
            checks["quantity_type"] = "PASS_TEST_ONLY_SENTINEL_FIXTURE"
        else:
            checks["quantity_type"] = "PASS_TEST_ONLY_STRUCTURAL"

        self._validate_scalar("RESULT", staged["RESULT"])
        self._validate_scalar("OBSERVATION", staged["OBSERVATION"], allow_bool=True)
        checks["result_and_observation_scalar"] = "PASS"

        cause = staged["CAUSE"]
        if cause != "NONE" and (isinstance(cause, bool) or not isinstance(cause, int) or cause <= 0):
            raise PackValidationError("CAUSE_STAGING_MUST_BE_NONE_OR_POSITIVE_INTEGER")
        checks["cause_shape"] = "PASS_NOT_YET_SEQUENCE_BOUNDED"

        if self._location_tokens is None:
            checks["location_vocabulary"] = "NOT_TESTED"
        elif staged["LOCATION"] not in self._location_tokens:
            raise PackValidationError("LOCATION_NOT_IN_TEST_VOCABULARY_FIXTURE")
        else:
            checks["location_vocabulary"] = "PASS_TEST_ONLY_FIXTURE"

        if self._relation_tokens is None:
            checks["relation_vocabulary"] = "NOT_TESTED"
        elif staged["RELATION"] not in self._relation_tokens:
            raise PackValidationError("RELATION_NOT_IN_TEST_VOCABULARY_FIXTURE")
        else:
            checks["relation_vocabulary"] = "PASS_TEST_ONLY_FIXTURE"
        return staged, checks

    def stage_before_order(self, fields: Mapping[str, Any]) -> PreOrderStagingCandidate:
        """Create a nine-field held staging envelope; never invent SEQUENCE.

        The output is intentionally not a canonical record. Its digest is
        domain-separated and must not be presented to LOG as a record hash.
        """
        staged, _ = self._validate_pre_order_fields(fields)
        payload = self._serialize_fields(staged, PRE_ORDER_FIELDS)
        digest = hashlib.sha256(_STAGING_DOMAIN + payload).hexdigest()
        staging_id = "PCK-STAGE-" + hashlib.sha256(_CANDIDATE_ID_DOMAIN + payload).hexdigest()[:24]
        return PreOrderStagingCandidate(
            staging_id=staging_id,
            fields=MappingProxyType(dict(staged)),
            staging_bytes=payload,
            test_only_staging_sha256=digest,
            status="HELD_FOR_ORDER_SEQUENCE",
            missing_field="SEQUENCE",
            sequence_state="NOT_ASSIGNED_BY_PACK",
            execution_profile=self.execution_profile,
            implementation_version=IMPLEMENTATION_VERSION,
            mssv_version=MSSV_VERSION,
        )

    def build_candidate(
        self,
        fields: Mapping[str, Any],
        *,
        order_assignment_ref: Optional[str] = None,
        promotion_context: Optional[Mapping[str, Any]] = None,
    ) -> PackCandidate:
        """Validate and serialize an exact ten-field record candidate.

        SEQUENCE is mandatory and must already be a positive integer. PACK
        never allocates, increments, reserves, or repairs it. An ORDER reference
        may be attached as external metadata, but this module does not
        authenticate that reference.
        """
        record, checks = self._validate_record_fields(fields)
        if order_assignment_ref is not None:
            if not isinstance(order_assignment_ref, str) or not order_assignment_ref.strip():
                raise PackInputError("ORDER_ASSIGNMENT_REF_INVALID")
            checks["order_assignment_reference"] = "PRESENT_NOT_AUTHENTICATED_BY_PACK"
        else:
            checks["order_assignment_reference"] = "NOT_PROVIDED"

        if record["MODE"] == 1 and promotion_context is None:
            raise PackValidationError("MODE1_REQUIRES_SEPARATE_PROMOTION_CONTEXT")
        if record["MODE"] == 0 and promotion_context is not None:
            raise PackValidationError("PROMOTION_CONTEXT_NOT_ALLOWED_FOR_MODE0_CANDIDATE")

        promotion_copy: Optional[dict[str, Any]] = None
        if promotion_context is not None:
            promotion_copy = self._validate_promotion_context(promotion_context, record)
            checks["promotion_gate_receipts"] = "REFERENCES_PRESENT_NOT_AUTHENTICATED"
            checks["gate6"] = "CANDIDATE_ONLY_NOT_QUALIFIED"
        else:
            checks["promotion_gate_receipts"] = "NOT_APPLICABLE"

        payload = self._serialize_fields(record, CANONICAL_FIELDS)
        digest = hashlib.sha256(_RECORD_DOMAIN + payload).hexdigest()
        candidate_id = "PCK-" + hashlib.sha256(_CANDIDATE_ID_DOMAIN + payload).hexdigest()[:24]
        checks["ten_field_shape_and_types"] = "PASS"
        checks["fixed_field_order"] = "PASS"
        checks["test_only_serialization"] = "PASS_TEST_ONLY_NOT_RFC8785"
        checks["sequence_allocator_authority"] = "NOT_AUTHENTICATED_BY_PACK"
        checks["production_commit_authority"] = "NOT_AUTHORIZED"

        if checks["location_vocabulary"] == "NOT_TESTED" or checks["relation_vocabulary"] == "NOT_TESTED":
            status = "STRUCTURAL_CANDIDATE_VOCABULARY_NOT_TESTED"
        else:
            status = "TEST_ONLY_FIXTURE_VALIDATED_NOT_QUALIFIED"
        if record["MODE"] == 1:
            status = "GATE6_CANDIDATE_ONLY_NOT_QUALIFIED"

        return PackCandidate(
            candidate_id=candidate_id,
            record=MappingProxyType(dict(record)),
            record_bytes=payload,
            test_only_candidate_sha256=digest,
            order_assignment_ref=order_assignment_ref,
            validation=MappingProxyType(dict(checks)),
            status=status,
            execution_profile=self.execution_profile,
            implementation_version=IMPLEMENTATION_VERSION,
            mssv_version=MSSV_VERSION,
            promotion_context=(MappingProxyType(promotion_copy) if promotion_copy is not None else None),
        )

    def complete_staging_after_order(
        self,
        staging: PreOrderStagingCandidate,
        *,
        sequence: int,
        order_assignment_ref: str,
    ) -> PackCandidate:
        """Bind a staging envelope to an externally assigned ORDER sequence.

        This helper does not execute ORDER or authenticate its allocation. It
        exists only to exercise the hand-off boundary in TEST_ONLY fixtures.
        """
        if not isinstance(staging, PreOrderStagingCandidate):
            raise PackInputError("STAGING_CANDIDATE_TYPE_INVALID")
        self.verify_staging_candidate(staging)
        if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence <= 0:
            raise PackInputError("ORDER_SUPPLIED_SEQUENCE_MUST_BE_POSITIVE_INTEGER")
        if not isinstance(order_assignment_ref, str) or not order_assignment_ref.strip():
            raise PackInputError("ORDER_ASSIGNMENT_REF_REQUIRED")
        record = {"SEQUENCE": sequence}
        record.update(dict(staging.fields))
        return self.build_candidate(record, order_assignment_ref=order_assignment_ref)

    def pack_promotion_candidate(
        self,
        fields: Mapping[str, Any],
        *,
        original_record: Mapping[str, Any],
        order_assignment_ref: Optional[str],
        gate_receipt_refs: Mapping[int, str],
    ) -> PackCandidate:
        """Construct a separate MODE 1 Gate-6 candidate without awarding VERIFIED1.

        PACK checks only that prior-gate references are present and that this
        candidate is a separate record. It does not verify Gate 1–5 receipts,
        evidence truth, source independence, causal validity, or ORDER authority.
        """
        if not isinstance(order_assignment_ref, str) or not order_assignment_ref.strip():
            raise PackInputError("PROMOTION_ORDER_ASSIGNMENT_REF_REQUIRED")
        original, _ = self._validate_record_fields(original_record)
        candidate, _ = self._validate_record_fields(fields)
        if original["MODE"] != 0:
            raise PackValidationError("PROMOTION_PARENT_MUST_BE_MODE0")
        if candidate["MODE"] != 1:
            raise PackValidationError("PROMOTION_CANDIDATE_MUST_BE_MODE1")
        if candidate["SEQUENCE"] <= original["SEQUENCE"]:
            raise PackValidationError("PROMOTION_CANDIDATE_SEQUENCE_MUST_BE_LATER_THAN_PARENT")
        if tuple(original.keys()) != CANONICAL_FIELDS or tuple(candidate.keys()) != CANONICAL_FIELDS:
            raise PackValidationError("PROMOTION_RECORD_FIELD_ORDER_INVALID")

        parent_bytes = self._serialize_fields(original, CANONICAL_FIELDS)
        parent_digest = hashlib.sha256(_RECORD_DOMAIN + parent_bytes).hexdigest()
        if not isinstance(gate_receipt_refs, Mapping):
            raise PackInputError("GATE_RECEIPT_REFS_NOT_MAPPING")
        missing = [gate for gate in (1, 2, 3, 4, 5) if gate not in gate_receipt_refs]
        if missing:
            raise PackInputError("PRIOR_PROMOTION_GATE_RECEIPTS_MISSING:" + ",".join(map(str, missing)))
        receipts: dict[str, str] = {}
        for gate in (1, 2, 3, 4, 5):
            ref = gate_receipt_refs[gate]
            if not isinstance(ref, str) or not ref.strip():
                raise PackInputError(f"GATE_{gate}_RECEIPT_REF_INVALID")
            receipts[str(gate)] = ref

        promotion_context = {
            "protocol": "MSSV_V2.0.0_SEVEN_GATE",
            "gate": 6,
            "original_sequence": original["SEQUENCE"],
            "original_test_only_digest": parent_digest,
            "prior_gate_receipt_refs": receipts,
            "gate_receipts_status": "REFERENCES_PRESENT_NOT_AUTHENTICATED",
            "gate6_status": "CANDIDATE_ONLY_NOT_QUALIFIED",
            "gate7_status": "NOT_RUN_LOG_OWNS_COMMIT",
            "verdict": "NOT_ISSUED",
        }
        return self.build_candidate(
            candidate,
            order_assignment_ref=order_assignment_ref,
            promotion_context=promotion_context,
        )

    def verify_candidate(self, candidate: PackCandidate) -> bool:
        """Recompute the exact local TEST_ONLY serialization and digest."""
        if not isinstance(candidate, PackCandidate):
            raise PackInputError("CANDIDATE_TYPE_INVALID")
        if (
            candidate.execution_profile != "TEST_ONLY"
            or candidate.implementation_version != IMPLEMENTATION_VERSION
            or candidate.mssv_version != MSSV_VERSION
            or candidate.production_commit_eligible is not False
        ):
            raise PackIntegrityError("CANDIDATE_ENVELOPE_METADATA_INVALID")
        if tuple(candidate.record.keys()) != CANONICAL_FIELDS:
            raise PackIntegrityError("CANDIDATE_FIELD_ORDER_OR_SHAPE_MISMATCH")
        record, checks = self._validate_record_fields(candidate.record)
        if record["MODE"] == 1:
            if candidate.promotion_context is None:
                raise PackIntegrityError("MODE1_CANDIDATE_PROMOTION_CONTEXT_MISSING")
            verified_context = self._validate_promotion_context(candidate.promotion_context, record)
            if dict(candidate.promotion_context) != verified_context:
                raise PackIntegrityError("PROMOTION_CONTEXT_METADATA_MISMATCH")
            checks["promotion_gate_receipts"] = "REFERENCES_PRESENT_NOT_AUTHENTICATED"
            checks["gate6"] = "CANDIDATE_ONLY_NOT_QUALIFIED"
        elif candidate.promotion_context is not None:
            raise PackIntegrityError("MODE0_CANDIDATE_HAS_PROMOTION_CONTEXT")
        else:
            checks["promotion_gate_receipts"] = "NOT_APPLICABLE"
        if candidate.order_assignment_ref is not None:
            if not isinstance(candidate.order_assignment_ref, str) or not candidate.order_assignment_ref.strip():
                raise PackIntegrityError("ORDER_ASSIGNMENT_REF_INVALID")
            checks["order_assignment_reference"] = "PRESENT_NOT_AUTHENTICATED_BY_PACK"
        else:
            checks["order_assignment_reference"] = "NOT_PROVIDED"
        checks["ten_field_shape_and_types"] = "PASS"
        checks["fixed_field_order"] = "PASS"
        checks["test_only_serialization"] = "PASS_TEST_ONLY_NOT_RFC8785"
        checks["sequence_allocator_authority"] = "NOT_AUTHENTICATED_BY_PACK"
        checks["production_commit_authority"] = "NOT_AUTHORIZED"
        expected_status = (
            "GATE6_CANDIDATE_ONLY_NOT_QUALIFIED"
            if record["MODE"] == 1
            else (
                "STRUCTURAL_CANDIDATE_VOCABULARY_NOT_TESTED"
                if checks["location_vocabulary"] == "NOT_TESTED" or checks["relation_vocabulary"] == "NOT_TESTED"
                else "TEST_ONLY_FIXTURE_VALIDATED_NOT_QUALIFIED"
            )
        )
        if candidate.status != expected_status:
            raise PackIntegrityError("CANDIDATE_STATUS_METADATA_MISMATCH")
        if dict(candidate.validation) != checks:
            raise PackIntegrityError("CANDIDATE_VALIDATION_METADATA_MISMATCH")
        payload = self._serialize_fields(record, CANONICAL_FIELDS)
        if payload != candidate.record_bytes:
            raise PackIntegrityError("CANDIDATE_BYTES_MISMATCH")
        digest = hashlib.sha256(_RECORD_DOMAIN + payload).hexdigest()
        if digest != candidate.test_only_candidate_sha256:
            raise PackIntegrityError("CANDIDATE_DIGEST_MISMATCH")
        expected_id = "PCK-" + hashlib.sha256(_CANDIDATE_ID_DOMAIN + payload).hexdigest()[:24]
        if expected_id != candidate.candidate_id:
            raise PackIntegrityError("CANDIDATE_ID_MISMATCH")
        return True

    def verify_staging_candidate(self, staging: PreOrderStagingCandidate) -> bool:
        """Read-back verification for the non-record pre-ORDER staging envelope."""
        if not isinstance(staging, PreOrderStagingCandidate):
            raise PackInputError("STAGING_CANDIDATE_TYPE_INVALID")
        if (
            staging.status != "HELD_FOR_ORDER_SEQUENCE"
            or staging.missing_field != "SEQUENCE"
            or staging.sequence_state != "NOT_ASSIGNED_BY_PACK"
            or staging.execution_profile != "TEST_ONLY"
            or staging.implementation_version != IMPLEMENTATION_VERSION
            or staging.mssv_version != MSSV_VERSION
        ):
            raise PackIntegrityError("STAGING_ENVELOPE_METADATA_INVALID")
        validated, _ = self._validate_pre_order_fields(staging.fields)
        if tuple(validated.keys()) != PRE_ORDER_FIELDS:
            raise PackIntegrityError("STAGING_FIELD_SHAPE_OR_ORDER_MISMATCH")
        payload = self._serialize_fields(validated, PRE_ORDER_FIELDS)
        if payload != staging.staging_bytes:
            raise PackIntegrityError("STAGING_BYTES_MISMATCH")
        digest = hashlib.sha256(_STAGING_DOMAIN + payload).hexdigest()
        if digest != staging.test_only_staging_sha256:
            raise PackIntegrityError("STAGING_DIGEST_MISMATCH")
        expected_id = "PCK-STAGE-" + hashlib.sha256(_CANDIDATE_ID_DOMAIN + payload).hexdigest()[:24]
        if expected_id != staging.staging_id:
            raise PackIntegrityError("STAGING_ID_MISMATCH")
        return True

    @staticmethod
    def _validate_promotion_context(context: Mapping[str, Any], record: Mapping[str, Any]) -> dict[str, Any]:
        if not isinstance(context, Mapping):
            raise PackInputError("PROMOTION_CONTEXT_NOT_MAPPING")
        required = {
            "protocol", "gate", "original_sequence", "original_test_only_digest",
            "prior_gate_receipt_refs", "gate_receipts_status", "gate6_status",
            "gate7_status", "verdict",
        }
        if set(context.keys()) != required:
            raise PackInputError("PROMOTION_CONTEXT_FIELD_SET_INVALID")
        if context["protocol"] != "MSSV_V2.0.0_SEVEN_GATE" or context["gate"] != 6:
            raise PackInputError("PROMOTION_CONTEXT_PROTOCOL_OR_GATE_INVALID")
        parent_sequence = context["original_sequence"]
        if isinstance(parent_sequence, bool) or not isinstance(parent_sequence, int) or parent_sequence <= 0:
            raise PackInputError("PROMOTION_PARENT_SEQUENCE_INVALID")
        if record["SEQUENCE"] <= parent_sequence:
            raise PackInputError("PROMOTION_SEQUENCE_NOT_LATER_THAN_PARENT")
        if not isinstance(context["original_test_only_digest"], str) or not _SHA256_RE.fullmatch(context["original_test_only_digest"]):
            raise PackInputError("PROMOTION_PARENT_DIGEST_INVALID")
        receipt_refs = context["prior_gate_receipt_refs"]
        if not isinstance(receipt_refs, Mapping) or set(receipt_refs.keys()) != {"1", "2", "3", "4", "5"}:
            raise PackInputError("PROMOTION_PRIOR_GATE_RECEIPTS_INVALID")
        copied_refs: dict[str, str] = {}
        for gate, ref in receipt_refs.items():
            if not isinstance(ref, str) or not ref.strip():
                raise PackInputError(f"PROMOTION_GATE_{gate}_REF_INVALID")
            copied_refs[gate] = ref
        return {
            "protocol": context["protocol"],
            "gate": context["gate"],
            "original_sequence": parent_sequence,
            "original_test_only_digest": context["original_test_only_digest"],
            "prior_gate_receipt_refs": MappingProxyType(copied_refs),
            "gate_receipts_status": "REFERENCES_PRESENT_NOT_AUTHENTICATED",
            "gate6_status": "CANDIDATE_ONLY_NOT_QUALIFIED",
            "gate7_status": "NOT_RUN_LOG_OWNS_COMMIT",
            "verdict": "NOT_ISSUED",
        }

    @classmethod
    def _serialize_fields(cls, fields: Mapping[str, Any], order: tuple[str, ...]) -> bytes:
        parts = []
        for name in order:
            if name not in fields:
                raise PackInputError(f"SERIALIZATION_FIELD_MISSING:{name}")
            parts.append(json.dumps(name, ensure_ascii=False) + ":" + cls._serialize_scalar(fields[name], name))
        return ("{" + ",".join(parts) + "}").encode("utf-8", errors="strict")

    @classmethod
    def _serialize_scalar(cls, value: Any, field_name: str) -> str:
        if isinstance(value, str):
            cls._validate_text(field_name, value)
            return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        if isinstance(value, bool):
            if field_name not in {"RESULT", "OBSERVATION"}:
                raise PackValidationError(f"{field_name}_BOOLEAN_NOT_ALLOWED")
            return "true" if value else "false"
        if isinstance(value, int):
            return str(value)
        if isinstance(value, Decimal):
            return cls._decimal_lexeme(value)
        raise PackValidationError(f"{field_name}_UNSUPPORTED_SERIALIZATION_TYPE")


__all__ = [
    "ACTIVATION_DECISION",
    "CANONICAL_FIELDS",
    "ENGINE_ACRONYM",
    "ENGINE_CLASS",
    "ENGINE_ID",
    "ENGINE_NAME",
    "IMPLEMENTATION_CLASS",
    "IMPLEMENTATION_VERSION",
    "MSSV_VERSION",
    "OUTCOME",
    "PRE_ORDER_FIELDS",
    "STEP_NO",
    "EXECUTION_PROFILE",
    "PackCandidate",
    "PackError",
    "PackInputError",
    "PackIntegrityError",
    "PackProfileError",
    "PackValidationError",
    "PreOrderStagingCandidate",
    "RowBuilder",
]
