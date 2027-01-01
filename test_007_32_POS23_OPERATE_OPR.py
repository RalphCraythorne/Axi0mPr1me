# FILE ID: ITEM009 CONFORMANCE TEST ALLOCATION NOT_ALLOCATED_OR_NOT_VERIFIED
# PURPOSE: Local TEST_ONLY tests for canonical OPERATE engine ID 012, firing position 23.
# TARGET: 007.32_POS23_OPERATE_OPR.py — proposed Item007 allocation only.
# AUTHORITY: Owner-ratified Item 005 MSSV V2.0.0; §7.1 and the canonical engine/position tables.
# STATUS: TEST_ONLY PACKAGE TEST; NOT AN ITEM009 RATIFIED CONTRACT TEST.
"""Local tests for the proposed TEST_ONLY OPERATE reference implementation.

The tests validate operator application, type/dimension guards and the
CALCULATE handoff. They do not execute arithmetic or qualify production.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import unittest
from decimal import Decimal
from fractions import Fraction

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
IMPL = ROOT / "007_PRIME_RUNTIME_CORE" / "007.32_POS23_OPERATE_OPR.py"
spec = importlib.util.spec_from_file_location("prime_operate_012_testonly", IMPL)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Cannot load OPERATE implementation: {IMPL}")
operate = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = operate
spec.loader.exec_module(operate)


HASH_A = "a" * 64
HASH_B = "b" * 64
HASH_INPUT = "c" * 64


def make_registry():
    return operate.UnitRegistry(
        registry_id="UNIT-REGISTRY-TEST",
        version="1.0.0-test",
        fixture_label="TEST_ONLY: synthetic canonical units; no conversion factors",
        units=[
            operate.UnitDefinition.create("1", {}),
            operate.UnitDefinition.create("m", {"LENGTH": 1}),
            operate.UnitDefinition.create("km", {"LENGTH": 1}),
            operate.UnitDefinition.create("s", {"TIME": 1}),
            operate.UnitDefinition.create("kg", {"MASS": 1}),
            operate.UnitDefinition.create("m2", {"LENGTH": 2}),
        ],
    )


def make_request(operator="+", left_value="2.50", right_value="1.25",
                 left_unit="m", right_unit="m", **overrides):
    request = {
        "request_id": "REQ-TEST-0001",
        "idempotency_key": "IDEMP-TEST-0001",
        "input_record": {"sequence": 10, "record_hash": HASH_INPUT, "mode": 0},
        "operator": operator,
        "operator_source": {"sequence": 10, "record_hash": HASH_INPUT, "field": "RELATION"},
        "left": {
            "value": left_value,
            "unit_id": left_unit,
            "source": {"sequence": 8, "record_hash": HASH_A, "field": "QUANTITY"},
        },
        "right": {
            "value": right_value,
            "unit_id": right_unit,
            "source": {"sequence": 9, "record_hash": HASH_B, "field": "QUANTITY"},
        },
        "arithmetic_model": {"model_id": "EXACT_RATIONAL", "version": "1"},
        "ruleset": {"ruleset_id": "PRIMITIVE_OPERATORS", "version": "1"},
        "rounding": {"mode": "NONE", "precision": "EXACT"},
    }
    request.update(overrides)
    return request


class OperateIdentityTests(unittest.TestCase):
    def setUp(self):
        self.engine = operate.RestrictedArithmetic(make_registry())

    def test_001_identity_is_engine_012_position_23_skill(self):
        self.assertEqual(operate.ENGINE_ID, "012")
        self.assertEqual(operate.ENGINE_NAME, "OPERATE")
        self.assertEqual(operate.STEP_NO, 23)
        self.assertEqual(operate.ENGINE_CLASS, "SKILL")
        self.assertEqual(operate.IMPLEMENTATION_CLASS, "RestrictedArithmetic")

    def test_002_only_four_primitive_operators_are_registered(self):
        self.assertEqual(operate.SUPPORTED_OPERATORS, {"+", "-", "*", "/"})

    def test_003_profile_is_test_only(self):
        plan = self.engine.apply(make_request())
        self.assertEqual(plan["execution_profile"], "TEST_ONLY")
        self.assertEqual(plan["production_authority"], "NONE_TEST_ONLY")

    def test_004_operation_plan_is_bound_to_calculate_position_24(self):
        plan = self.engine.apply(make_request())
        self.assertEqual(plan["result_contract"]["responsible_engine_id"], "027")
        self.assertEqual(plan["result_contract"]["responsible_step_no"], 24)
        self.assertEqual(plan["result_contract"]["result_state"], "NOT_EVALUATED")
        self.assertIsNone(plan["result_contract"]["result_value"])


class ExactOperandTests(unittest.TestCase):
    def setUp(self):
        self.engine = operate.RestrictedArithmetic(make_registry())

    def test_005_integer_operand_is_exact(self):
        plan = self.engine.apply(make_request(left_value=7, right_value=3))
        self.assertEqual(plan["operands"]["left"]["exact_value"],
                         {"kind": "RATIONAL", "numerator": "7", "denominator": "1"})

    def test_006_decimal_string_is_exact(self):
        plan = self.engine.apply(make_request(left_value="12.3400"))
        self.assertEqual(plan["operands"]["left"]["exact_value"]["numerator"], "617")
        self.assertEqual(plan["operands"]["left"]["exact_value"]["denominator"], "50")

    def test_007_decimal_object_is_exact(self):
        plan = self.engine.apply(make_request(left_value=Decimal("0.125")))
        self.assertEqual(plan["operands"]["left"]["exact_value"]["numerator"], "1")
        self.assertEqual(plan["operands"]["left"]["exact_value"]["denominator"], "8")

    def test_008_fraction_object_is_exact(self):
        plan = self.engine.apply(make_request(left_value=Fraction(5, 7)))
        self.assertEqual(plan["operands"]["left"]["exact_value"]["numerator"], "5")
        self.assertEqual(plan["operands"]["left"]["exact_value"]["denominator"], "7")

    def test_009_rational_mapping_is_exact(self):
        plan = self.engine.apply(make_request(left_value={"numerator": 15, "denominator": 9}))
        self.assertEqual(plan["operands"]["left"]["exact_value"]["numerator"], "5")
        self.assertEqual(plan["operands"]["left"]["exact_value"]["denominator"], "3")

    def test_010_negative_values_are_permitted(self):
        plan = self.engine.apply(make_request(operator="-", left_value="-3", right_value="5"))
        self.assertEqual(plan["operator"], "-")

    def test_011_zero_is_a_valid_operand_for_non_division(self):
        plan = self.engine.apply(make_request(operator="+", left_value="0", right_value="5"))
        self.assertEqual(plan["operands"]["left"]["exact_value"]["numerator"], "0")

    def test_012_boolean_is_rejected_as_numeric(self):
        with self.assertRaises(operate.ExactValueError):
            self.engine.apply(make_request(left_value=True))

    def test_013_binary_float_is_rejected(self):
        with self.assertRaises(operate.ExactValueError):
            self.engine.apply(make_request(left_value=0.1))

    def test_014_decimal_nan_is_rejected(self):
        with self.assertRaises(operate.ExactValueError):
            self.engine.apply(make_request(left_value=Decimal("NaN")))

    def test_015_decimal_infinity_is_rejected(self):
        with self.assertRaises(operate.ExactValueError):
            self.engine.apply(make_request(left_value=Decimal("Infinity")))

    def test_016_malformed_decimal_is_rejected(self):
        for bad in ("1,2", " 2", "2 ", "01", "1e", "NaN", "Infinity", "1/2"):
            with self.subTest(value=bad), self.assertRaises(operate.ExactValueError):
                self.engine.apply(make_request(left_value=bad))

    def test_017_zero_rational_denominator_is_rejected(self):
        with self.assertRaises(operate.ExactValueError):
            self.engine.apply(make_request(left_value={"numerator": 1, "denominator": 0}))

    def test_018_missing_operand_is_rejected(self):
        request = make_request()
        request["left"] = {"unit_id": "m", "source": request["left"]["source"]}
        with self.assertRaises(operate.MissingOperandError):
            self.engine.apply(request)

    def test_019_oversized_operand_raises_limit_error(self):
        engine = operate.RestrictedArithmetic(make_registry(), max_operand_bits=8)
        with self.assertRaises(operate.OperandLimitError):
            engine.apply(make_request(left_value=str(2**100)))

    def test_059_oversized_rational_components_are_rejected_before_reduction(self):
        engine = operate.RestrictedArithmetic(make_registry(), max_operand_bits=8)
        with self.assertRaises(operate.OperandLimitError):
            engine.apply(make_request(left_value={"numerator": 2**100, "denominator": 2**100}))


class OperatorAndDimensionTests(unittest.TestCase):
    def setUp(self):
        self.engine = operate.RestrictedArithmetic(make_registry())

    def test_020_addition_same_unit_passes_application(self):
        plan = self.engine.apply(make_request(operator="+"))
        self.assertEqual(plan["result_contract"]["result_unit_id"], "m")

    def test_021_subtraction_same_unit_passes_application(self):
        plan = self.engine.apply(make_request(operator="-"))
        self.assertEqual(plan["operator"], "-")

    def test_022_addition_different_units_is_not_converted(self):
        with self.assertRaises(operate.UnitMismatchError):
            self.engine.apply(make_request(operator="+", left_unit="m", right_unit="km"))

    def test_023_addition_incompatible_dimensions_fail(self):
        with self.assertRaises(operate.DimensionMismatchError):
            self.engine.apply(make_request(operator="+", left_unit="m", right_unit="s"))

    def test_024_multiplication_combines_dimensions(self):
        plan = self.engine.apply(make_request(operator="*", left_unit="m", right_unit="s"))
        self.assertEqual(plan["result_contract"]["result_dimensions"], [["LENGTH", 1], ["TIME", 1]])
        self.assertEqual(plan["result_contract"]["result_unit_id"], "DERIVED[m*s]")

    def test_025_division_subtracts_dimensions(self):
        plan = self.engine.apply(make_request(operator="/", left_unit="m", right_unit="s"))
        self.assertEqual(plan["result_contract"]["result_dimensions"], [["LENGTH", 1], ["TIME", -1]])
        self.assertEqual(plan["result_contract"]["result_unit_id"], "DERIVED[m/s]")

    def test_026_identical_unit_division_is_dimensionless(self):
        plan = self.engine.apply(make_request(operator="/", left_unit="m", right_unit="m"))
        self.assertEqual(plan["result_contract"]["result_dimensions"], [])
        self.assertEqual(plan["result_contract"]["result_unit_id"], "1")

    def test_027_division_by_exact_zero_fails_closed(self):
        with self.assertRaises(operate.DivisionByZeroError):
            self.engine.apply(make_request(operator="/", right_value="0"))

    def test_028_division_by_zero_rational_fails_closed(self):
        with self.assertRaises(operate.DivisionByZeroError):
            self.engine.apply(make_request(operator="/", right_value={"numerator": 0, "denominator": 99}))

    def test_029_unknown_operator_fails_closed(self):
        for op in ("**", "%", "pow", "//", "", None):
            with self.subTest(operator=op), self.assertRaises(operate.UnsupportedOperatorError):
                self.engine.apply(make_request(operator=op))

    def test_030_missing_unit_fails_closed(self):
        request = make_request()
        request["left"]["unit_id"] = "unknown_unit"
        with self.assertRaises(operate.UnitRegistryError):
            self.engine.apply(request)

    def test_031_operand_reference_with_future_sequence_is_rejected(self):
        request = make_request()
        request["right"]["source"]["sequence"] = 11
        with self.assertRaises(operate.SourceReferenceError):
            self.engine.apply(request)

    def test_032_malformed_source_hash_is_rejected(self):
        request = make_request()
        request["left"]["source"]["record_hash"] = "xyz"
        with self.assertRaises(operate.OperateInputError):
            self.engine.apply(request)

    def test_033_noncanonical_source_field_is_rejected(self):
        request = make_request()
        request["left"]["source"]["field"] = "EXTRA_FIELD"
        with self.assertRaises(operate.SourceReferenceError):
            self.engine.apply(request)

    def test_055_operator_must_bind_to_relation_field_of_input_record(self):
        request = make_request()
        request["operator_source"]["field"] = "QUANTITY"
        with self.assertRaises(operate.SourceReferenceError):
            self.engine.apply(request)

    def test_056_operator_source_must_match_current_record_identity(self):
        request = make_request()
        request["operator_source"]["record_hash"] = HASH_A
        with self.assertRaises(operate.SourceReferenceError):
            self.engine.apply(request)

    def test_057_operand_must_bind_to_quantity_field(self):
        request = make_request()
        request["left"]["source"]["field"] = "RESULT"
        with self.assertRaises(operate.SourceReferenceError):
            self.engine.apply(request)

    def test_058_same_sequence_operand_hash_must_match_input_record(self):
        request = make_request()
        request["left"]["source"] = {"sequence": 10, "record_hash": HASH_A, "field": "QUANTITY"}
        with self.assertRaises(operate.SourceReferenceError):
            self.engine.apply(request)


class PolicyAndIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.engine = operate.RestrictedArithmetic(make_registry())

    def test_034_exact_no_rounding_must_be_explicit(self):
        plan = self.engine.apply(make_request())
        self.assertEqual(plan["result_contract"]["rounding"], {"mode": "NONE", "precision": "EXACT"})

    def test_035_rounding_policy_is_preserved_for_calculate(self):
        request = make_request()
        request["rounding"] = {"mode": "ROUND_HALF_EVEN", "precision": 2}
        plan = self.engine.apply(request)
        self.assertEqual(plan["result_contract"]["rounding"], request["rounding"])

    def test_036_rounding_mode_without_precision_fails(self):
        request = make_request()
        request["rounding"] = {"mode": "ROUND_HALF_UP", "precision": None}
        with self.assertRaises(operate.RoundingPolicyError):
            self.engine.apply(request)

    def test_037_undeclared_rounding_mode_fails(self):
        request = make_request()
        request["rounding"] = {"mode": "AUTO", "precision": 2}
        with self.assertRaises(operate.RoundingPolicyError):
            self.engine.apply(request)

    def test_038_unversioned_ruleset_fails(self):
        request = make_request()
        request["ruleset"] = {"ruleset_id": "PRIMITIVES", "version": ""}
        with self.assertRaises(operate.OperateInputError):
            self.engine.apply(request)

    def test_039_missing_mode_is_not_defaulted(self):
        request = make_request()
        request["input_record"].pop("mode")
        with self.assertRaises(operate.OperateInputError):
            self.engine.apply(request)

    def test_040_boolean_mode_is_rejected(self):
        request = make_request()
        request["input_record"]["mode"] = True
        with self.assertRaises(operate.OperateInputError):
            self.engine.apply(request)

    def test_041_mode_is_preserved_without_promotion(self):
        request = make_request()
        request["input_record"]["mode"] = 1
        plan = self.engine.apply(request)
        self.assertEqual(plan["mode_handling"]["input_mode"], 1)
        self.assertFalse(plan["mode_handling"]["mode_changed"])
        self.assertFalse(plan["mode_handling"]["promotion_authorized"])

    def test_042_unknown_request_keys_fail(self):
        request = make_request()
        request["truth_verdict"] = "VERIFIED1"
        with self.assertRaises(operate.OperateInputError):
            self.engine.apply(request)

    def test_043_missing_request_id_fails(self):
        request = make_request()
        request["request_id"] = ""
        with self.assertRaises(operate.OperateInputError):
            self.engine.apply(request)

    def test_044_nonpositive_input_sequence_fails(self):
        request = make_request()
        request["input_record"]["sequence"] = 0
        with self.assertRaises(operate.OperateInputError):
            self.engine.apply(request)

    def test_045_operation_digest_verifies(self):
        plan = self.engine.apply(make_request())
        self.assertTrue(self.engine.verify_plan(plan))

    def test_046_tampered_plan_fails_digest_verification(self):
        plan = self.engine.apply(make_request())
        changed = dict(plan)
        changed["operator"] = "-"
        self.assertFalse(self.engine.verify_plan(changed))

    def test_047_same_request_is_deterministic(self):
        first = self.engine.apply(make_request())
        second = self.engine.apply(make_request())
        self.assertEqual(first, second)

    def test_048_numeric_equivalents_normalize_to_same_exact_value(self):
        a = self.engine.apply(make_request(left_value="1.0"))
        b = self.engine.apply(make_request(left_value="1.00"))
        self.assertEqual(a["operands"]["left"]["exact_value"], b["operands"]["left"]["exact_value"])

    def test_049_result_size_budget_fails_closed(self):
        engine = operate.RestrictedArithmetic(make_registry(), max_result_bits=4)
        with self.assertRaises(operate.ArithmeticBudgetError):
            engine.apply(make_request(operator="*", left_value=str(2**10), right_value=str(2**10)))

    def test_050_unit_registry_requires_test_only_label(self):
        with self.assertRaises(operate.UnitRegistryError):
            operate.UnitRegistry(
                registry_id="REG", version="1", fixture_label="PRODUCTION",
                units=[operate.UnitDefinition.create("1", {})],
            )

    def test_051_unit_registry_must_define_dimensionless_unit(self):
        with self.assertRaises(operate.UnitRegistryError):
            operate.UnitRegistry(
                registry_id="REG", version="1", fixture_label="TEST_ONLY: bad",
                units=[operate.UnitDefinition.create("m", {"LENGTH": 1})],
            )

    def test_052_unit_registry_duplicate_id_fails(self):
        one = operate.UnitDefinition.create("1", {})
        with self.assertRaises(operate.UnitRegistryError):
            operate.UnitRegistry(
                registry_id="REG", version="1", fixture_label="TEST_ONLY: duplicate",
                units=[one, one],
            )

    def test_053_unit_dimension_invalid_identifier_fails(self):
        with self.assertRaises(operate.UnitRegistryError):
            operate.UnitDefinition.create("m", {"bad dimension": 1})

    def test_054_unit_dimension_invalid_exponent_fails(self):
        with self.assertRaises(operate.UnitRegistryError):
            operate.UnitDefinition.create("m", {"LENGTH": True})


if __name__ == "__main__":
    unittest.main(verbosity=2)
