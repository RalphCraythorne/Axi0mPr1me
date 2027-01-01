# FILE ID: 007.32 (PROPOSED; FORMAL ITEM001 RESERVATION NOT VERIFIED)
# CANONICAL PATH: 007_PRIME_RUNTIME_CORE/007.32_POS23_OPERATE_OPR.py
# OWNER: Item 007 — PRIME Runtime Core
# PURPOSE: TEST_ONLY reference implementation for canonical OPERATE engine ID 012, firing position 23.
# AUTHORITY: Owner-ratified Item 005 MSSV V2.0.0; §§3, 4, 5, 7.1, 11, 15 and 16.
# STATUS: TEST_ONLY CANDIDATE; NOT PRODUCTION; NOT REGISTERED; NOT QUALIFIED.
# INPUT: Explicit operator, two typed exact operands, operand source references, unit registry and ruleset references.
# OUTPUT: Deterministic operator-application plan for CALCULATE; no evaluated numeric RESULT.
# CONTRACT / CONFORMANCE TEST: Item009 IDs NOT_ALLOCATED_OR_NOT_VERIFIED; included tests are local authoring checks only.
# IMPLEMENTATION CLASS: RestrictedArithmetic (proposed binding name; controlled binding NOT_PROVED).
# CREATED: 2026-12-31; Africa/Johannesburg.
# LIMITATION: Synthetic unit registry only; no unit conversion, evaluation, production registries, ARC, ledger or dispatcher.

"""PRIME engine 012 — OPERATE, firing position 23 (SKILL).

This is a standard-library-only TEST_ONLY reference candidate, constrained by
owner-ratified MSSV V2.0.0.

OPERATE applies and validates one explicitly named primitive operator:
+, -, * or /. CALCULATE (engine 027, position 24) evaluates the validated
operation. Accordingly this module emits a deterministic operation plan with
result_state=NOT_EVALUATED; it does not perform the arithmetic operation.

The implementation rejects binary floats and non-finite values. Operands are
represented exactly as integers, decimal strings/Decimal values or rationals.
Addition/subtraction require identical unit IDs (no implicit conversion).
Multiplication/division compose dimension vectors and retain a derived unit
expression. A zero divisor is rejected before CALCULATE. Explicit rounding
policy metadata is required and passed through unchanged for CALCULATE.

All registry contents and request references used here are TEST_ONLY fixtures.
The JSON digest format is deterministic local serialization, not a claim of
RFC 8785/JCS or approved production canonicalization. No arithmetic result,
record field, truth verdict, mode change, ARC event, ledger row or production
sequence is created by this module.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from fractions import Fraction
import hashlib
import json
import re
from types import MappingProxyType
from typing import Any, Mapping, Sequence

ENGINE_ID = "012"
ENGINE_NAME = "OPERATE"
ENGINE_ACRONYM = "OPR"  # Filename alias only.
STEP_NO = 23
ENGINE_CLASS = "SKILL"
IMPLEMENTATION_CLASS = "RestrictedArithmetic"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
MSSV_VERSION = "2.0.0"
EXECUTION_PROFILE = "TEST_ONLY"
OUTCOME = "FIRED"
ACTIVATION_DECISION = "CONDITIONAL"

CANONICAL_FIELDS = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION",
    "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)
SUPPORTED_OPERATORS = frozenset({"+", "-", "*", "/"})

_REQUEST_DOMAIN = b"AXI0MPRIME-OPERATE-REQUEST-TEST-v1\0"
_APPLICATION_DOMAIN = b"AXI0MPRIME-OPERATE-APPLICATION-TEST-v1\0"
_ZERO_HASH = "0" * 64
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]{0,127}$")
_UNIT_RE = re.compile(r"^(?:1|[A-Za-z][A-Za-z0-9_.:-]{0,63})$")
_DECIMAL_RE = re.compile(
    r"^[+-]?(?:(?:0|[1-9][0-9]*)(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][+-]?(?:0|[1-9][0-9]*))?$"
)
_DIMENSION_RE = re.compile(r"^[A-Z][A-Z0-9_]{0,31}$")

ROUNDING_MODES = frozenset({
    "NONE",
    "ROUND_HALF_EVEN",
    "ROUND_HALF_UP",
    "ROUND_HALF_DOWN",
    "ROUND_DOWN",
    "ROUND_UP",
    "ROUND_FLOOR",
    "ROUND_CEILING",
    "ROUND_05UP",
})


class OperateError(Exception):
    """Base class for OPERATE errors."""

    code = "OPERATE_ERROR"

    def __init__(self, message: str, *, details: Mapping[str, Any] | None = None):
        super().__init__(message)
        self.message = message
        self.details = dict(details or {})

    def as_dict(self) -> dict[str, Any]:
        return {"code": self.code, "message": self.message, "details": self.details}


class OperateInputError(OperateError):
    code = "OPERATE_INPUT_INVALID"


class MissingOperandError(OperateInputError):
    code = "OPERATE_OPERAND_MISSING"


class UnsupportedOperatorError(OperateInputError):
    code = "OPERATE_OPERATOR_UNSUPPORTED"


class ExactValueError(OperateInputError):
    code = "OPERATE_EXACT_VALUE_INVALID"


class OperandLimitError(OperateInputError):
    code = "OPERATE_NUMERIC_LIMIT_EXCEEDED"


class UnitRegistryError(OperateInputError):
    code = "OPERATE_UNIT_REGISTRY_INVALID"


class ArithmeticBudgetError(OperateInputError):
    code = "OPERATE_RESULT_BUDGET_EXCEEDED"


class UnitMismatchError(OperateInputError):
    code = "OPERATE_UNIT_MISMATCH"


class DimensionMismatchError(OperateInputError):
    code = "OPERATE_DIMENSION_MISMATCH"


class DivisionByZeroError(OperateInputError):
    code = "OPERATE_DIVISION_BY_ZERO"


class SourceReferenceError(OperateInputError):
    code = "OPERATE_SOURCE_REFERENCE_INVALID"


class RoundingPolicyError(OperateInputError):
    code = "OPERATE_ROUNDING_POLICY_INVALID"


class ArithmeticBudgetError(OperateInputError):
    code = "OPERATE_RESULT_BUDGET_EXCEEDED"


class CanonicalizationError(OperateError):
    code = "OPERATE_CANONICALIZATION_FAILED"


def _canonical_json(value: object) -> bytes:
    """Deterministic TEST_ONLY JSON; explicitly not an approved JCS encoder."""
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeEncodeError) as exc:
        raise CanonicalizationError(f"TEST_ONLY canonical JSON failed: {exc}") from exc


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _hash_json(domain: bytes, value: object) -> str:
    return _sha256(domain + _canonical_json(value))


def _require_mapping(value: object, name: str, *, exact_keys: set[str] | None = None,
                     required_keys: set[str] | None = None) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise OperateInputError(f"{name} must be a mapping")
    keys = set(value.keys())
    if any(not isinstance(key, str) for key in keys):
        raise OperateInputError(f"{name} keys must be strings")
    if exact_keys is not None and keys != exact_keys:
        raise OperateInputError(
            f"{name} keys do not match the required schema",
            details={"missing": sorted(exact_keys - keys), "extra": sorted(keys - exact_keys)},
        )
    if required_keys is not None and not required_keys.issubset(keys):
        raise OperateInputError(
            f"{name} is missing required keys",
            details={"missing": sorted(required_keys - keys)},
        )
    return value


def _require_id(value: object, name: str) -> str:
    if not isinstance(value, str) or not _ID_RE.fullmatch(value):
        raise OperateInputError(f"{name} is missing or has invalid syntax")
    return value


def _require_sha256(value: object, name: str) -> str:
    if not isinstance(value, str) or not _SHA256_RE.fullmatch(value):
        raise OperateInputError(f"{name} must be a lowercase SHA-256 hex digest")
    return value


def _require_positive_int(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise OperateInputError(f"{name} must be a positive integer")
    return value


def _fraction_bits(value: Fraction) -> tuple[int, int]:
    return (abs(value.numerator).bit_length(), value.denominator.bit_length())


def _parse_exact_value(value: object, *, max_chars: int, max_operand_bits: int) -> Fraction:
    """Parse an exact finite number; bool and binary float are always rejected."""
    if isinstance(value, bool) or isinstance(value, float):
        raise ExactValueError("Boolean and binary floating-point operands are forbidden")

    parsed: Fraction
    if isinstance(value, Fraction):
        parsed = value
    elif isinstance(value, int):
        parsed = Fraction(value, 1)
    elif isinstance(value, Decimal):
        if not value.is_finite():
            raise ExactValueError("Non-finite Decimal operands are forbidden")
        if len(value.as_tuple().digits) > max_chars or abs(value.as_tuple().exponent) > 512:
            raise OperandLimitError("Decimal operand exceeds the configured lexical limit")
        parsed = Fraction(value)
    elif isinstance(value, str):
        if len(value) > max_chars or not _DECIMAL_RE.fullmatch(value):
            raise ExactValueError("Operand string is not a permitted exact decimal literal")
        try:
            decimal_value = Decimal(value)
        except InvalidOperation as exc:
            raise ExactValueError("Operand decimal literal is invalid") from exc
        if not decimal_value.is_finite():
            raise ExactValueError("Non-finite decimal operands are forbidden")
        if abs(decimal_value.as_tuple().exponent) > 512:
            raise OperandLimitError("Decimal exponent exceeds the configured limit")
        parsed = Fraction(decimal_value)
    elif isinstance(value, Mapping):
        _require_mapping(value, "rational operand", exact_keys={"numerator", "denominator"})
        numerator = value["numerator"]
        denominator = value["denominator"]
        if (isinstance(numerator, bool) or not isinstance(numerator, int)
                or isinstance(denominator, bool) or not isinstance(denominator, int)):
            raise ExactValueError("Rational numerator and denominator must be integers")
        if denominator == 0:
            raise ExactValueError("Rational denominator must not be zero")
        if max(abs(numerator).bit_length(), abs(denominator).bit_length()) > max_operand_bits:
            raise OperandLimitError("Rational input exceeds the configured integer bit budget")
        parsed = Fraction(numerator, denominator)
    else:
        raise ExactValueError("Operand must be int, Decimal, Fraction, decimal string or rational mapping")

    numerator_bits, denominator_bits = _fraction_bits(parsed)
    if max(numerator_bits, denominator_bits) > max_operand_bits:
        raise OperandLimitError("Operand exceeds the configured exact-integer bit budget")
    return parsed


def _rational_payload(value: Fraction) -> dict[str, str]:
    return {
        "kind": "RATIONAL",
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
    }


def _dimension_tuple(dimensions: Mapping[str, object] | Sequence[tuple[str, object]]) -> tuple[tuple[str, int], ...]:
    items = dimensions.items() if isinstance(dimensions, Mapping) else dimensions
    normalized: dict[str, int] = {}
    for key, exponent in items:
        if not isinstance(key, str) or not _DIMENSION_RE.fullmatch(key):
            raise UnitRegistryError(f"Invalid dimension identifier: {key!r}")
        if isinstance(exponent, bool) or not isinstance(exponent, int) or not -16 <= exponent <= 16:
            raise UnitRegistryError(f"Invalid dimension exponent for {key}")
        if exponent != 0:
            if key in normalized:
                raise UnitRegistryError(f"Duplicate dimension identifier: {key}")
            normalized[key] = exponent
    return tuple(sorted(normalized.items()))


def _combine_dimensions(left: tuple[tuple[str, int], ...],
                        right: tuple[tuple[str, int], ...],
                        sign: int) -> tuple[tuple[str, int], ...]:
    result = dict(left)
    for dimension, exponent in right:
        result[dimension] = result.get(dimension, 0) + sign * exponent
        if result[dimension] == 0:
            del result[dimension]
        elif not -32 <= result[dimension] <= 32:
            raise DimensionMismatchError("Derived dimension exponent exceeds the supported TEST_ONLY bound")
    return tuple(sorted(result.items()))


@dataclass(frozen=True)
class UnitDefinition:
    """One unit token and its dimension vector; no conversion factors are implied."""
    unit_id: str
    dimensions: tuple[tuple[str, int], ...]

    def __post_init__(self) -> None:
        if not isinstance(self.unit_id, str) or not _UNIT_RE.fullmatch(self.unit_id):
            raise UnitRegistryError("Unit identifier is invalid")
        object.__setattr__(self, "dimensions", _dimension_tuple(self.dimensions))

    @classmethod
    def create(cls, unit_id: str, dimensions: Mapping[str, int] | Sequence[tuple[str, int]]) -> "UnitDefinition":
        return cls(unit_id=unit_id, dimensions=_dimension_tuple(dimensions))


class UnitRegistry:
    """Immutable, explicitly TEST_ONLY unit registry fixture."""

    def __init__(self, *, registry_id: str, version: str,
                 fixture_label: str, units: Sequence[UnitDefinition]):
        self.registry_id = _require_id(registry_id, "unit registry_id")
        self.version = _require_id(version, "unit registry version")
        if not isinstance(fixture_label, str) or not fixture_label.startswith("TEST_ONLY:"):
            raise UnitRegistryError("Unit registry must carry an explicit TEST_ONLY fixture label")
        if not isinstance(units, Sequence) or isinstance(units, (str, bytes)) or not units:
            raise UnitRegistryError("Unit registry must contain at least one UnitDefinition")
        entries: dict[str, UnitDefinition] = {}
        for unit in units:
            if not isinstance(unit, UnitDefinition):
                raise UnitRegistryError("Unit registry entries must be UnitDefinition objects")
            if unit.unit_id in entries:
                raise UnitRegistryError(f"Duplicate unit identifier: {unit.unit_id}")
            entries[unit.unit_id] = unit
        if "1" not in entries or entries["1"].dimensions:
            raise UnitRegistryError("Registry must define unit '1' with an empty dimension vector")
        self.fixture_label = fixture_label
        self._entries = MappingProxyType(entries)
        self.content_digest = _hash_json(
            b"PRIME-OPERATE-UNIT-REGISTRY-TEST-v1\0",
            {
                "registry_id": self.registry_id,
                "version": self.version,
                "fixture_label": self.fixture_label,
                "units": [
                    {"unit_id": unit_id, "dimensions": list(unit.dimensions)}
                    for unit_id, unit in sorted(entries.items())
                ],
            },
        )

    def resolve(self, unit_id: object) -> UnitDefinition:
        if not isinstance(unit_id, str) or not _UNIT_RE.fullmatch(unit_id):
            raise UnitRegistryError("Operand unit_id is invalid")
        try:
            return self._entries[unit_id]
        except KeyError as exc:
            raise UnitRegistryError(f"Unit {unit_id!r} is not present in the pinned TEST_ONLY registry") from exc


@dataclass(frozen=True)
class _SourceReference:
    sequence: int
    record_hash: str
    field: str

    def payload(self) -> dict[str, Any]:
        return {
            "sequence": self.sequence,
            "record_hash": self.record_hash,
            "field": self.field,
        }


@dataclass(frozen=True)
class _Operand:
    exact_value: Fraction
    unit: UnitDefinition
    source: _SourceReference

    def payload(self) -> dict[str, Any]:
        return {
            "exact_value": _rational_payload(self.exact_value),
            "unit_id": self.unit.unit_id,
            "dimensions": list(self.unit.dimensions),
            "source": self.source.payload(),
        }


def _parse_source_reference(value: object, *, input_sequence: int, name: str) -> _SourceReference:
    ref = _require_mapping(
        value, name, exact_keys={"sequence", "record_hash", "field"}
    )
    sequence = _require_positive_int(ref["sequence"], f"{name}.sequence")
    if sequence > input_sequence:
        raise SourceReferenceError(f"{name} cannot refer to a sequence later than the input record")
    record_hash = _require_sha256(ref["record_hash"], f"{name}.record_hash")
    field = ref["field"]
    if not isinstance(field, str) or field not in CANONICAL_FIELDS:
        raise SourceReferenceError(f"{name}.field must name one canonical PRIME field")
    return _SourceReference(sequence, record_hash, field)


def _parse_operand(value: object, *, name: str, input_sequence: int,
                   input_record_hash: str, registry: UnitRegistry,
                   max_chars: int, max_operand_bits: int) -> _Operand:
    operand = _require_mapping(
        value, name, required_keys={"unit_id", "source"}
    )
    allowed = {"value", "unit_id", "source"}
    extras = set(operand) - allowed
    if extras:
        raise OperateInputError(
            f"{name} contains undeclared keys",
            details={"extra": sorted(extras)},
        )
    if "value" not in operand or operand["value"] is None:
        raise MissingOperandError(f"{name}.value is required")
    exact_value = _parse_exact_value(
        operand["value"], max_chars=max_chars, max_operand_bits=max_operand_bits
    )
    unit = registry.resolve(operand["unit_id"])
    source = _parse_source_reference(
        operand["source"], input_sequence=input_sequence, name=f"{name}.source"
    )
    if source.field != "QUANTITY":
        raise SourceReferenceError(f"{name}.source.field must be QUANTITY under OPERATE field mapping")
    if source.sequence == input_sequence and source.record_hash != input_record_hash:
        raise SourceReferenceError(
            f"{name}.source hash conflicts with the current input record at the same sequence"
        )
    return _Operand(exact_value=exact_value, unit=unit, source=source)


def _parse_rounding_policy(value: object) -> dict[str, Any]:
    policy = _require_mapping(value, "rounding", exact_keys={"mode", "precision"})
    mode = policy["mode"]
    precision = policy["precision"]
    if not isinstance(mode, str) or mode not in ROUNDING_MODES:
        raise RoundingPolicyError("Rounding mode must be an explicitly supported mode")
    if mode == "NONE":
        if precision != "EXACT":
            raise RoundingPolicyError("NONE rounding requires precision='EXACT'")
        return {"mode": "NONE", "precision": "EXACT"}
    if isinstance(precision, bool) or not isinstance(precision, int) or not 0 <= precision <= 100:
        raise RoundingPolicyError("Rounded precision must be an integer from 0 through 100")
    return {"mode": mode, "precision": precision}


def _estimate_result_bits(operator: str, left: Fraction, right: Fraction) -> tuple[int, int]:
    ln, ld = _fraction_bits(left)
    rn, rd = _fraction_bits(right)
    if operator == "*":
        return ln + rn, ld + rd
    if operator == "/":
        return ln + rd, ld + rn
    # (a/b) +/- (c/d) = (ad +/- cb) / bd
    numerator_bits = max(ln + rd, rn + ld) + 1
    denominator_bits = ld + rd
    return numerator_bits, denominator_bits


def _derived_unit_id(operator: str, left: UnitDefinition,
                     right: UnitDefinition,
                     result_dimensions: tuple[tuple[str, int], ...]) -> str:
    if not result_dimensions:
        return "1"
    if operator == "*":
        return f"DERIVED[{left.unit_id}*{right.unit_id}]"
    return f"DERIVED[{left.unit_id}/{right.unit_id}]"


def _validate_dimensions(operator: str, left: UnitDefinition,
                          right: UnitDefinition) -> tuple[tuple[tuple[str, int], ...], str]:
    if operator in {"+", "-"}:
        if left.dimensions != right.dimensions:
            raise DimensionMismatchError(
                "Addition and subtraction require dimensionally compatible operands",
                details={"left": list(left.dimensions), "right": list(right.dimensions)},
            )
        if left.unit_id != right.unit_id:
            raise UnitMismatchError(
                "Addition and subtraction require identical unit IDs; implicit conversion is prohibited",
                details={"left_unit": left.unit_id, "right_unit": right.unit_id},
            )
        return left.dimensions, left.unit_id

    if operator == "*":
        dimensions = _combine_dimensions(left.dimensions, right.dimensions, +1)
    else:
        dimensions = _combine_dimensions(left.dimensions, right.dimensions, -1)
    return dimensions, _derived_unit_id(operator, left, right, dimensions)


class RestrictedArithmetic:
    """TEST_ONLY OPERATE implementation; applies an operator but does not evaluate it."""

    def __init__(self, unit_registry: UnitRegistry, *,
                 max_numeric_chars: int = 256,
                 max_operand_bits: int = 4096,
                 max_result_bits: int = 8192):
        if not isinstance(unit_registry, UnitRegistry):
            raise UnitRegistryError("A pinned TEST_ONLY UnitRegistry is required")
        for name, value in (
            ("max_numeric_chars", max_numeric_chars),
            ("max_operand_bits", max_operand_bits),
            ("max_result_bits", max_result_bits),
        ):
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise OperateInputError(f"{name} must be a positive integer")
        self.unit_registry = unit_registry
        self.max_numeric_chars = max_numeric_chars
        self.max_operand_bits = max_operand_bits
        self.max_result_bits = max_result_bits

    def apply(self, request: Mapping[str, Any]) -> dict[str, Any]:
        """Validate and bind one operation into a CALCULATE-ready plan.

        This method does not perform +, -, * or /. It only validates the
        operator, exact operands, source references, units, dimensions,
        division-by-zero precondition, arithmetic budget and rounding policy.
        """
        req = _require_mapping(
            request,
            "request",
            exact_keys={
                "request_id", "idempotency_key", "input_record", "operator",
                "operator_source", "left", "right", "arithmetic_model", "ruleset", "rounding",
            },
        )
        request_id = _require_id(req["request_id"], "request_id")
        idempotency_key = _require_id(req["idempotency_key"], "idempotency_key")

        record = _require_mapping(
            req["input_record"], "input_record",
            exact_keys={"sequence", "record_hash", "mode"},
        )
        input_sequence = _require_positive_int(record["sequence"], "input_record.sequence")
        input_record_hash = _require_sha256(record["record_hash"], "input_record.record_hash")
        mode = record["mode"]
        if isinstance(mode, bool) or not isinstance(mode, int) or mode not in (0, 1):
            raise OperateInputError("input_record.mode must be exactly integer 0 or 1")

        operator = req["operator"]
        if not isinstance(operator, str) or operator not in SUPPORTED_OPERATORS:
            raise UnsupportedOperatorError(
                "Only the explicitly permitted primitive operators +, -, * and / are supported",
                details={"received": operator, "supported": sorted(SUPPORTED_OPERATORS)},
            )

        operator_source = _parse_source_reference(
            req["operator_source"], input_sequence=input_sequence, name="operator_source"
        )
        if operator_source.field != "RELATION":
            raise SourceReferenceError("operator_source.field must be RELATION under OPERATE field mapping")
        if operator_source.sequence != input_sequence or operator_source.record_hash != input_record_hash:
            raise SourceReferenceError("operator_source must bind to the exact input record sequence and hash")

        left = _parse_operand(
            req["left"], name="left", input_sequence=input_sequence,
            input_record_hash=input_record_hash, registry=self.unit_registry,
            max_chars=self.max_numeric_chars, max_operand_bits=self.max_operand_bits,
        )
        right = _parse_operand(
            req["right"], name="right", input_sequence=input_sequence,
            input_record_hash=input_record_hash, registry=self.unit_registry,
            max_chars=self.max_numeric_chars, max_operand_bits=self.max_operand_bits,
        )
        if operator == "/" and right.exact_value == 0:
            raise DivisionByZeroError("Division by an exact zero operand is prohibited")

        result_bits = _estimate_result_bits(operator, left.exact_value, right.exact_value)
        if max(result_bits) > self.max_result_bits:
            raise ArithmeticBudgetError(
                "Estimated exact result exceeds the configured arithmetic bit budget",
                details={
                    "estimated_numerator_bits": result_bits[0],
                    "estimated_denominator_bits": result_bits[1],
                    "max_result_bits": self.max_result_bits,
                },
            )

        result_dimensions, result_unit_id = _validate_dimensions(operator, left.unit, right.unit)
        arithmetic_model = _require_mapping(
            req["arithmetic_model"], "arithmetic_model",
            exact_keys={"model_id", "version"},
        )
        model_id = _require_id(arithmetic_model["model_id"], "arithmetic_model.model_id")
        model_version = _require_id(arithmetic_model["version"], "arithmetic_model.version")
        ruleset = _require_mapping(req["ruleset"], "ruleset", exact_keys={"ruleset_id", "version"})
        ruleset_id = _require_id(ruleset["ruleset_id"], "ruleset.ruleset_id")
        ruleset_version = _require_id(ruleset["version"], "ruleset.version")
        rounding = _parse_rounding_policy(req["rounding"])

        normalized_request = {
            "request_id": request_id,
            "idempotency_key": idempotency_key,
            "input_record": {
                "sequence": input_sequence,
                "record_hash": input_record_hash,
                "mode": mode,
            },
            "operator": operator,
            "operator_source": operator_source.payload(),
            "left": left.payload(),
            "right": right.payload(),
            "arithmetic_model": {"model_id": model_id, "version": model_version},
            "ruleset": {"ruleset_id": ruleset_id, "version": ruleset_version},
            "rounding": rounding,
        }
        request_hash = _hash_json(_REQUEST_DOMAIN, normalized_request)
        application_id = "OPR-" + _hash_json(
            _APPLICATION_DOMAIN,
            {"request_id": request_id, "request_hash": request_hash},
        )[:24]

        plan = {
            "schema_id": "PRIME-OPERATE-APPLICATION",
            "schema_version": "TEST_ONLY-1.0.0",
            "execution_profile": EXECUTION_PROFILE,
            "canonicalization": "PYTHON_SORTED_JSON_TEST_ONLY_NOT_RFC8785",
            "engine": {
                "canonical_engine_id": ENGINE_ID,
                "canonical_engine_name": ENGINE_NAME,
                "canonical_step_no": STEP_NO,
                "engine_class": ENGINE_CLASS,
                "implementation_class": IMPLEMENTATION_CLASS,
                "implementation_version": IMPLEMENTATION_VERSION,
            },
            "application_id": application_id,
            "request_id": request_id,
            "idempotency_key": idempotency_key,
            "request_hash": request_hash,
            "input_record": normalized_request["input_record"],
            "operator": operator,
            "operator_source": operator_source.payload(),
            "operands": {
                "left": left.payload(),
                "right": right.payload(),
            },
            "arithmetic_model": normalized_request["arithmetic_model"],
            "ruleset": normalized_request["ruleset"],
            "unit_registry": {
                "registry_id": self.unit_registry.registry_id,
                "version": self.unit_registry.version,
                "fixture_label": self.unit_registry.fixture_label,
                "content_digest": self.unit_registry.content_digest,
            },
            "result_contract": {
                "responsible_engine_id": "027",
                "responsible_engine_name": "CALCULATE",
                "responsible_step_no": 24,
                "result_state": "NOT_EVALUATED",
                "result_value": None,
                "result_unit_id": result_unit_id,
                "result_dimensions": [list(item) for item in result_dimensions],
                "rounding": rounding,
            },
            "mode_handling": {
                "input_mode": mode,
                "mode_changed": False,
                "truth_verdict_created": False,
                "promotion_authorized": False,
            },
            "side_effects": [],
            "source_reference_verification": "SHAPE_ONLY_NOT_RESOLVED_OR_AUTHENTICATED",
            "idempotency_semantics": "REQUEST_BINDING_ONLY; REPLAY_DEDUPLICATION_NOT_IMPLEMENTED",
            "integrity_semantics": "LOCAL_DIGEST_ONLY; NO_SIGNATURE_OR_AUTHORITY_PROOF",
            "production_authority": "NONE_TEST_ONLY",
        }
        plan["application_digest"] = _hash_json(_APPLICATION_DOMAIN, plan)
        return plan

    @staticmethod
    def verify_plan(plan: Mapping[str, Any]) -> bool:
        """Recompute the local application digest without trusting its stored value."""
        if not isinstance(plan, Mapping):
            raise OperateInputError("plan must be a mapping")
        if "application_digest" not in plan:
            raise OperateInputError("plan is missing application_digest")
        supplied = _require_sha256(plan["application_digest"], "application_digest")
        unsigned = dict(plan)
        del unsigned["application_digest"]
        expected = _hash_json(_APPLICATION_DOMAIN, unsigned)
        return supplied == expected


__all__ = [
    "ACTIVATION_DECISION", "CANONICAL_FIELDS", "ENGINE_ACRONYM", "ENGINE_CLASS",
    "ENGINE_ID", "ENGINE_NAME", "EXECUTION_PROFILE", "IMPLEMENTATION_CLASS",
    "IMPLEMENTATION_VERSION", "MSSV_VERSION", "OUTCOME", "ROUNDING_MODES",
    "STEP_NO", "SUPPORTED_OPERATORS", "ArithmeticBudgetError", "DimensionMismatchError",
    "DivisionByZeroError", "ExactValueError", "MissingOperandError", "OperateError",
    "OperateInputError", "OperandLimitError", "RoundingPolicyError", "RestrictedArithmetic",
    "SourceReferenceError", "UnitDefinition", "UnitMismatchError", "UnitRegistry",
    "UnitRegistryError", "UnsupportedOperatorError",
]
