"""Local authoring tests for the PACK 014 TEST_ONLY candidate.

This is not an allocated or ratified Item009 conformance-test file.
"""
from __future__ import annotations

from decimal import Decimal
import importlib.util
from pathlib import Path
import sys
import unittest

BUNDLE_ROOT = Path(__file__).resolve().parents[1]
IMPLEMENTATION_PATH = (
    BUNDLE_ROOT / "007_PRIME_RUNTIME_CORE" / "007.19_POS10_PACK_PCK.py"
)
_SPEC = importlib.util.spec_from_file_location("prime_pack_014_testonly", IMPLEMENTATION_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError(f"Cannot load PACK implementation: {IMPLEMENTATION_PATH}")
pack = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = pack
_SPEC.loader.exec_module(pack)


class PackEngine014Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.builder = pack.RowBuilder()
        self.fields = {
            "SEQUENCE": 12,
            "LOCATION": "TEST:LOCAL",
            "MODE": 0,
            "SOURCE": "rain",
            "RELATION": "preceded-by",
            "TARGET": "wet-ground",
            "QUANTITY": 0,
            "RESULT": "ground is wet",
            "OBSERVATION": "UNOBSERVED",
            "CAUSE": "NONE",
        }

    def test_engine_identity_is_id014_position10_spine(self):
        self.assertEqual(pack.ENGINE_ID, "014")
        self.assertEqual(pack.STEP_NO, 10)
        self.assertEqual(pack.ENGINE_NAME, "PACK")
        self.assertEqual(pack.ENGINE_CLASS, "SPINE")

    def test_exact_ten_fields_in_normative_order(self):
        result = self.builder.build_candidate(self.fields)
        self.assertEqual(tuple(result.record.keys()), pack.CANONICAL_FIELDS)
        self.assertEqual(result.status, "STRUCTURAL_CANDIDATE_VOCABULARY_NOT_TESTED")

    def test_fixed_order_is_independent_of_input_mapping_order(self):
        reversed_fields = dict(reversed(list(self.fields.items())))
        result = self.builder.build_candidate(reversed_fields)
        self.assertEqual(tuple(result.record.keys()), pack.CANONICAL_FIELDS)
        self.assertIn(b'"SEQUENCE":12,"LOCATION":"TEST:LOCAL","MODE":0', result.record_bytes)

    def test_extra_field_rejected(self):
        fields = dict(self.fields, VERDICT="VERIFIED1")
        with self.assertRaises(pack.PackInputError):
            self.builder.build_candidate(fields)

    def test_missing_field_rejected(self):
        fields = dict(self.fields)
        del fields["TARGET"]
        with self.assertRaises(pack.PackInputError):
            self.builder.build_candidate(fields)

    def test_boolean_sequence_rejected(self):
        fields = dict(self.fields, SEQUENCE=True)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_zero_sequence_rejected(self):
        fields = dict(self.fields, SEQUENCE=0)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_mode_boolean_rejected(self):
        fields = dict(self.fields, MODE=False)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_mode_outside_zero_or_one_rejected(self):
        fields = dict(self.fields, MODE=2)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_non_nfc_source_is_rejected_not_rewritten(self):
        fields = dict(self.fields, SOURCE="Cafe\u0301")
        with self.assertRaisesRegex(pack.PackValidationError, "SOURCE_MUST_ALREADY_BE_NFC"):
            self.builder.build_candidate(fields)

    def test_empty_relation_rejected(self):
        fields = dict(self.fields, RELATION="   ")
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_observation_unobserved_is_preserved(self):
        result = self.builder.build_candidate(self.fields)
        self.assertEqual(result.record["OBSERVATION"], "UNOBSERVED")

    def test_numeric_zero_observation_is_not_unobserved(self):
        fields = dict(self.fields, OBSERVATION=0)
        result = self.builder.build_candidate(fields)
        self.assertEqual(result.record["OBSERVATION"], 0)
        self.assertIn(b'"OBSERVATION":0', result.record_bytes)

    def test_boolean_observation_is_atomic_scalar(self):
        fields = dict(self.fields, OBSERVATION=False)
        result = self.builder.build_candidate(fields)
        self.assertIn(b'"OBSERVATION":false', result.record_bytes)

    def test_cause_none_is_valid(self):
        result = self.builder.build_candidate(self.fields)
        self.assertEqual(result.record["CAUSE"], "NONE")

    def test_cause_must_be_earlier_sequence(self):
        fields = dict(self.fields, CAUSE=11)
        result = self.builder.build_candidate(fields)
        self.assertEqual(result.record["CAUSE"], 11)

    def test_cause_equal_to_current_sequence_rejected(self):
        fields = dict(self.fields, CAUSE=12)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_cause_later_than_current_sequence_rejected(self):
        fields = dict(self.fields, CAUSE=13)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_cause_boolean_rejected(self):
        fields = dict(self.fields, CAUSE=True)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_binary_float_quantity_rejected(self):
        fields = dict(self.fields, QUANTITY=0.1)
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_decimal_quantity_serialized_as_exact_json_number(self):
        fields = dict(self.fields, QUANTITY=Decimal("12.3400"))
        result = self.builder.build_candidate(fields)
        self.assertIn(b'"QUANTITY":12.34', result.record_bytes)
        self.assertNotIn(b'"QUANTITY":"12.34"', result.record_bytes)

    def test_nonfinite_decimal_quantity_rejected(self):
        fields = dict(self.fields, QUANTITY=Decimal("NaN"))
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_unregistered_quantity_sentinel_rejected(self):
        fields = dict(self.fields, QUANTITY="UNSPECIFIED")
        with self.assertRaises(pack.PackValidationError):
            self.builder.build_candidate(fields)

    def test_identified_test_quantity_sentinel_fixture_is_labelled(self):
        builder = pack.RowBuilder(
            quantity_sentinels=("UNSPECIFIED",),
            vocabulary_fixture_id="LOCAL-FIXTURE",
            vocabulary_fixture_version="1",
        )
        fields = dict(self.fields, QUANTITY="UNSPECIFIED")
        result = builder.build_candidate(fields)
        self.assertEqual(result.validation["quantity_type"], "PASS_TEST_ONLY_SENTINEL_FIXTURE")

    def test_local_location_and_relation_token_fixtures_are_explicit(self):
        builder = pack.RowBuilder(
            location_tokens=("TEST:LOCAL",),
            relation_tokens=("preceded-by",),
            vocabulary_fixture_id="LOCAL-TOKEN-FIXTURE",
            vocabulary_fixture_version="1",
        )
        result = builder.build_candidate(self.fields)
        self.assertEqual(result.validation["location_vocabulary"], "PASS_TEST_ONLY_FIXTURE")
        self.assertEqual(result.validation["relation_vocabulary"], "PASS_TEST_ONLY_FIXTURE")
        self.assertEqual(result.status, "TEST_ONLY_FIXTURE_VALIDATED_NOT_QUALIFIED")

    def test_unknown_location_token_fails_when_fixture_is_configured(self):
        builder = pack.RowBuilder(
            location_tokens=("TEST:OTHER",),
            relation_tokens=("preceded-by",),
            vocabulary_fixture_id="LOCAL-TOKEN-FIXTURE",
            vocabulary_fixture_version="1",
        )
        with self.assertRaises(pack.PackValidationError):
            builder.build_candidate(self.fields)

    def test_missing_fixture_identity_is_rejected(self):
        with self.assertRaises(pack.PackInputError):
            pack.RowBuilder(location_tokens=("TEST:LOCAL",))

    def test_fixture_tokens_must_be_a_sequence_not_a_string(self):
        with self.assertRaisesRegex(pack.PackInputError, "FIXTURE_MUST_BE_A_SEQUENCE"):
            pack.RowBuilder(
                location_tokens="TEST:LOCAL",
                vocabulary_fixture_id="LOCAL-FIXTURE",
                vocabulary_fixture_version="1",
            )

    def test_preorder_staging_applies_configured_vocabulary_fixtures(self):
        builder = pack.RowBuilder(
            location_tokens=("TEST:OTHER",),
            relation_tokens=("preceded-by",),
            vocabulary_fixture_id="LOCAL-TOKEN-FIXTURE",
            vocabulary_fixture_version="1",
        )
        fields = {name: self.fields[name] for name in pack.PRE_ORDER_FIELDS}
        with self.assertRaisesRegex(pack.PackValidationError, "LOCATION_NOT_IN_TEST_VOCABULARY"):
            builder.stage_before_order(fields)

    def test_preorder_cause_is_rechecked_against_order_sequence(self):
        fields = {name: self.fields[name] for name in pack.PRE_ORDER_FIELDS}
        fields["CAUSE"] = 12
        staged = self.builder.stage_before_order(fields)
        with self.assertRaisesRegex(pack.PackValidationError, "CAUSE_MUST_BE_NONE_OR_POSITIVE_EARLIER"):
            self.builder.complete_staging_after_order(
                staged, sequence=12, order_assignment_ref="TEST-ORDER-REF-12"
            )

    def test_no_sequence_is_ever_assigned_by_pack(self):
        fields = dict(self.fields)
        del fields["SEQUENCE"]
        staged = self.builder.stage_before_order(fields)
        self.assertNotIn("SEQUENCE", staged.fields)
        self.assertEqual(staged.missing_field, "SEQUENCE")
        self.assertEqual(staged.sequence_state, "NOT_ASSIGNED_BY_PACK")
        self.assertEqual(staged.status, "HELD_FOR_ORDER_SEQUENCE")

    def test_preorder_stage_has_nine_fields_not_a_record(self):
        fields = {name: self.fields[name] for name in pack.PRE_ORDER_FIELDS}
        staged = self.builder.stage_before_order(fields)
        self.assertEqual(tuple(staged.fields.keys()), pack.PRE_ORDER_FIELDS)
        self.assertNotEqual(len(staged.fields), len(pack.CANONICAL_FIELDS))
        self.assertTrue(self.builder.verify_staging_candidate(staged))

    def test_preorder_stage_rejects_a_caller_supplied_sequence_field(self):
        with self.assertRaises(pack.PackInputError):
            self.builder.stage_before_order(self.fields)

    def test_order_handoff_requires_explicit_order_reference(self):
        fields = {name: self.fields[name] for name in pack.PRE_ORDER_FIELDS}
        staged = self.builder.stage_before_order(fields)
        with self.assertRaises(pack.PackInputError):
            self.builder.complete_staging_after_order(staged, sequence=13, order_assignment_ref=" ")

    def test_order_handoff_uses_but_does_not_change_supplied_sequence(self):
        fields = {name: self.fields[name] for name in pack.PRE_ORDER_FIELDS}
        staged = self.builder.stage_before_order(fields)
        candidate = self.builder.complete_staging_after_order(
            staged, sequence=13, order_assignment_ref="TEST-ORDER-ALLOCATION-REF"
        )
        self.assertEqual(candidate.record["SEQUENCE"], 13)
        self.assertEqual(candidate.validation["sequence_allocator_authority"], "NOT_AUTHENTICATED_BY_PACK")
        self.assertFalse(candidate.production_commit_eligible)

    def test_candidate_digest_is_deterministic(self):
        first = self.builder.build_candidate(self.fields)
        second = self.builder.build_candidate(self.fields)
        self.assertEqual(first.candidate_id, second.candidate_id)
        self.assertEqual(first.test_only_candidate_sha256, second.test_only_candidate_sha256)
        self.assertEqual(first.record_bytes, second.record_bytes)

    def test_candidate_readback_verification_passes(self):
        result = self.builder.build_candidate(self.fields)
        self.assertTrue(self.builder.verify_candidate(result))

    def test_tampered_candidate_bytes_are_detected(self):
        from dataclasses import replace
        result = self.builder.build_candidate(self.fields)
        tampered = replace(result, record_bytes=result.record_bytes + b" ")
        with self.assertRaises(pack.PackIntegrityError):
            self.builder.verify_candidate(tampered)

    def test_tampered_candidate_status_is_detected(self):
        from dataclasses import replace
        result = self.builder.build_candidate(self.fields)
        tampered = replace(result, status="PASS_PRODUCTION")
        with self.assertRaisesRegex(pack.PackIntegrityError, "CANDIDATE_STATUS_METADATA_MISMATCH"):
            self.builder.verify_candidate(tampered)

    def test_tampered_candidate_validation_metadata_is_detected(self):
        from dataclasses import replace
        result = self.builder.build_candidate(self.fields)
        tampered = replace(result, validation={**dict(result.validation), "production_commit_authority":"AUTHORIZED"})
        with self.assertRaisesRegex(pack.PackIntegrityError, "CANDIDATE_VALIDATION_METADATA_MISMATCH"):
            self.builder.verify_candidate(tampered)

    def test_tampered_staging_status_is_detected(self):
        from dataclasses import replace
        fields = {name: self.fields[name] for name in pack.PRE_ORDER_FIELDS}
        staged = self.builder.stage_before_order(fields)
        tampered = replace(staged, status="READY_FOR_PRODUCTION")
        with self.assertRaisesRegex(pack.PackIntegrityError, "STAGING_ENVELOPE_METADATA_INVALID"):
            self.builder.verify_staging_candidate(tampered)

    def test_candidate_does_not_claim_production_readiness(self):
        result = self.builder.build_candidate(self.fields, order_assignment_ref="TEST-ORDER-REF")
        self.assertFalse(result.production_commit_eligible)
        self.assertEqual(result.validation["production_commit_authority"], "NOT_AUTHORIZED")
        self.assertEqual(result.validation["sequence_allocator_authority"], "NOT_AUTHENTICATED_BY_PACK")

    def test_production_profile_is_rejected_closed(self):
        with self.assertRaises(pack.PackProfileError):
            pack.RowBuilder(execution_profile="PRODUCTION")

    def test_mode1_candidate_requires_promotion_context(self):
        fields = dict(self.fields, SEQUENCE=13, MODE=1)
        with self.assertRaisesRegex(pack.PackValidationError, "MODE1_REQUIRES_SEPARATE_PROMOTION_CONTEXT"):
            self.builder.build_candidate(fields)

    def test_mode1_promotion_candidate_is_separate_and_gate6_only(self):
        parent = dict(self.fields)
        promoted = dict(self.fields, SEQUENCE=13, MODE=1)
        result = self.builder.pack_promotion_candidate(
            promoted,
            original_record=parent,
            order_assignment_ref="TEST-ORDER-REF-13",
            gate_receipt_refs={1: "g1", 2: "g2", 3: "g3", 4: "g4", 5: "g5"},
        )
        self.assertEqual(result.record["MODE"], 1)
        self.assertEqual(result.record["SEQUENCE"], 13)
        self.assertEqual(result.status, "GATE6_CANDIDATE_ONLY_NOT_QUALIFIED")
        self.assertEqual(result.promotion_context["gate7_status"], "NOT_RUN_LOG_OWNS_COMMIT")
        self.assertEqual(result.promotion_context["verdict"], "NOT_ISSUED")
        self.assertTrue(self.builder.verify_candidate(result))
        self.assertFalse(result.production_commit_eligible)
        self.assertEqual(parent["MODE"], 0)

    def test_promotion_requires_all_prior_gate_receipt_references(self):
        promoted = dict(self.fields, SEQUENCE=13, MODE=1)
        with self.assertRaisesRegex(pack.PackInputError, "PRIOR_PROMOTION_GATE_RECEIPTS_MISSING"):
            self.builder.pack_promotion_candidate(
                promoted,
                original_record=self.fields,
                order_assignment_ref="TEST-ORDER-REF-13",
                gate_receipt_refs={1: "g1", 2: "g2"},
            )

    def test_promotion_parent_must_be_mode0(self):
        parent = dict(self.fields, MODE=1)
        promoted = dict(self.fields, SEQUENCE=13, MODE=1)
        with self.assertRaisesRegex(pack.PackValidationError, "PROMOTION_PARENT_MUST_BE_MODE0"):
            self.builder.pack_promotion_candidate(
                promoted,
                original_record=parent,
                order_assignment_ref="TEST-ORDER-REF-13",
                gate_receipt_refs={1: "g1", 2: "g2", 3: "g3", 4: "g4", 5: "g5"},
            )

    def test_promotion_requires_order_assignment_reference(self):
        promoted = dict(self.fields, SEQUENCE=13, MODE=1)
        with self.assertRaisesRegex(pack.PackInputError, "PROMOTION_ORDER_ASSIGNMENT_REF_REQUIRED"):
            self.builder.pack_promotion_candidate(
                promoted,
                original_record=self.fields,
                order_assignment_ref=None,
                gate_receipt_refs={1: "g1", 2: "g2", 3: "g3", 4: "g4", 5: "g5"},
            )

    def test_promotion_requires_later_sequence(self):
        promoted = dict(self.fields, MODE=1)
        with self.assertRaises(pack.PackValidationError):
            self.builder.pack_promotion_candidate(
                promoted,
                original_record=self.fields,
                order_assignment_ref="TEST-ORDER-REF-12",
                gate_receipt_refs={1: "g1", 2: "g2", 3: "g3", 4: "g4", 5: "g5"},
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
