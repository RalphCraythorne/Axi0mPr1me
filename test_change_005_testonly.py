# TEST FILE: test_change_005_testonly.py
# STATUS: PACKAGE-LOCAL TEST_ONLY CONFORMANCE CANDIDATE.
# ITEM009 TEST FILE ID/PATH: NOT_ALLOCATED_OR_CONFIRMED IN CURRENT 001.02.
# AUTHORITY: 003.01 MSSV V2.0.0 (OWNER-RATIFIED), §§2, 3.2, 4.2–4.4, 5, 8, 11.1–11.2, 16, 18.3 and 18.5.
# RUNNER: Python 3.11+ standard-library unittest; no pytest or third-party dependencies.

from __future__ import annotations

from copy import deepcopy
from decimal import Decimal
import importlib.util
from pathlib import Path
import sys
import unittest

_MODULE_PATH = Path(__file__).with_name("007.28_POS19_CHANGE_CHG.py")
_SPEC = importlib.util.spec_from_file_location("prime_change_005_testonly", _MODULE_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError(f"Cannot load CHANGE implementation: {_MODULE_PATH}")
_MODULE = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = _MODULE
_SPEC.loader.exec_module(_MODULE)

ChangeError = _MODULE.ChangeError
ChangeRequest = _MODULE.ChangeRequest
FIELD_ORDER = _MODULE.FIELD_ORDER
RevisionController = _MODULE.RevisionController
TestOnlySequenceReservation = _MODULE.TestOnlySequenceReservation
record_digest_testonly = _MODULE.record_digest_testonly


class Change005Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.base = {
            "SEQUENCE": 12,
            "LOCATION": "LOC-EXAMPLE-01",
            "MODE": 0,
            "SOURCE": "METER-01",
            "RELATION": "REPORTS",
            "TARGET": "ENERGY-USE",
            "QUANTITY": Decimal("10.25"),
            "RESULT": "ENERGY_USE_RECORDED",
            "OBSERVATION": 10,
            "CAUSE": "NONE",
        }
        self.snapshot = deepcopy(self.base)
        self.reservation = TestOnlySequenceReservation(
            sequence=19,
            reservation_ref="ORDER-TEST-RESERVATION-19",
        )
        self.request = ChangeRequest(
            change_request_id="CHG-TEST-0001",
            idempotency_key="IDEMPOTENCY-TEST-0001",
            base_record_ref="LEDGER-TEST/12",
            base_record=self.base,
            expected_base_record_digest=record_digest_testonly(self.base),
            sequence_reservation=self.reservation,
            change_kind="CORRECTION",
            proposed_quantity=Decimal("11.5"),
            reason="Correct a synthetic meter quantity using a declared correction request.",
            actor_principal="TEST-OPERATOR-01",
            occurred_at_utc="2026-12-31T10:00:00Z",
            supporting_refs=("EVIDENCE-TEST-01",),
            authority_ref="AUTHORITY-TEST-01",
        )
        self.engine = RevisionController()

    def assertChangeError(self, code: str, request: ChangeRequest) -> None:
        with self.assertRaises(ChangeError) as context:
            self.engine.create_candidate(request)
        self.assertEqual(context.exception.code, code)

    def test_identity_is_canonical_engine_005_position_19_skill(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.engine_id, "005")
        self.assertEqual(result.engine_name, "CHANGE")
        self.assertEqual(result.firing_position, 19)
        self.assertEqual(result.engine_class, "SKILL")

    def test_result_is_test_only_candidate_not_commit(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.operation_status, "CANDIDATE_BUILT_TEST_ONLY")
        self.assertEqual(result.change_envelope["persistence"], "NOT_PERFORMED_LOG_OWNS_COMMIT")
        self.assertEqual(result.change_envelope["execution_profile"], "TEST_ONLY")

    def test_exact_ten_fields_are_preserved(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(tuple(result.candidate_record.keys()), FIELD_ORDER)
        self.assertEqual(len(result.candidate_record), 10)

    def test_only_quantity_is_a_semantic_value_change(self):
        result = self.engine.create_candidate(self.request)
        for field in FIELD_ORDER:
            if field not in ("SEQUENCE", "QUANTITY"):
                self.assertEqual(result.candidate_record[field], self.base[field], field)
        self.assertEqual(result.changed_value_fields, ("QUANTITY",))
        self.assertEqual(result.candidate_record["QUANTITY"], Decimal("11.5"))

    def test_sequence_is_new_and_taken_from_order_reservation(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.candidate_record["SEQUENCE"], 19)
        self.assertGreater(result.candidate_sequence, result.base_sequence)
        self.assertEqual(result.change_envelope["sequence_allocator"], {"engine_id": "020", "position": 11})
        self.assertEqual(result.change_envelope["sequence_reservation_ref"], "ORDER-TEST-RESERVATION-19")

    def test_change_does_not_allocate_sequence(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.candidate_sequence, self.reservation.sequence)
        self.assertEqual(result.change_envelope["identity_field_assigned_by_order"], "SEQUENCE")

    def test_historical_base_record_is_not_mutated(self):
        before = deepcopy(self.base)
        self.engine.create_candidate(self.request)
        self.assertEqual(self.base, before)
        self.assertEqual(self.base, self.snapshot)

    def test_base_record_reference_and_sequence_are_retained_externally(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.base_record_ref, "LEDGER-TEST/12")
        self.assertEqual(result.base_sequence, 12)
        self.assertEqual(result.relation_proposal["from_sequence"], 12)
        self.assertEqual(result.relation_proposal["to_candidate_sequence"], 19)

    def test_mode_is_preserved_for_mode_zero(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.candidate_record["MODE"], 0)
        self.assertEqual(result.change_envelope["mode_transition"], "NONE")

    def test_mode_one_is_preserved_without_claiming_verification(self):
        base = dict(self.base)
        base["MODE"] = 1
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": record_digest_testonly(base),
        })
        result = self.engine.create_candidate(req)
        self.assertEqual(result.candidate_record["MODE"], 1)
        self.assertNotIn("VERIFIED1", result.to_dict().__str__())

    def test_mode_boolean_is_rejected(self):
        base = dict(self.base)
        base["MODE"] = True
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": record_digest_testonly(base),
        })
        self.assertChangeError("CHANGE_MODE_INVALID", req)

    def test_new_quantity_must_be_exact_integer_or_decimal(self):
        for invalid in (True, 1.25, "11.5", None):
            with self.subTest(invalid=invalid):
                self.assertChangeError(
                    "CHANGE_QUANTITY_TYPE_INVALID",
                    ChangeRequest(**{**self.request.__dict__, "proposed_quantity": invalid}),
                )

    def test_nonfinite_decimal_is_rejected(self):
        self.assertChangeError(
            "CHANGE_QUANTITY_NONFINITE",
            ChangeRequest(**{**self.request.__dict__, "proposed_quantity": Decimal("NaN")}),
        )

    def test_floating_point_base_quantity_is_rejected(self):
        base = dict(self.base)
        base["QUANTITY"] = 10.25
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": "0" * 64,
        })
        # Schema/quantity validation runs before the digest comparison.
        self.assertChangeError("CHANGE_QUANTITY_TYPE_INVALID", req)

    def test_boolean_sequence_is_rejected(self):
        base = dict(self.base)
        base["SEQUENCE"] = True
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": "0" * 64,
        })
        self.assertChangeError("CHANGE_SEQUENCE_INVALID", req)

    def test_sequence_must_be_newer_than_base(self):
        reservation = TestOnlySequenceReservation(12, "ORDER-TEST-RESERVATION-12")
        self.assertChangeError(
            "CHANGE_SEQUENCE_NOT_NEW",
            ChangeRequest(**{**self.request.__dict__, "sequence_reservation": reservation}),
        )

    def test_sequence_reservation_from_wrong_engine_is_rejected(self):
        reservation = TestOnlySequenceReservation(
            sequence=19,
            reservation_ref="SOME-OTHER-ENGINE",
            allocator_engine_id="005",
            allocator_position=19,
        )
        self.assertChangeError(
            "CHANGE_SEQUENCE_ALLOCATOR_MISMATCH",
            ChangeRequest(**{**self.request.__dict__, "sequence_reservation": reservation}),
        )

    def test_sequence_reservation_must_be_test_only(self):
        reservation = TestOnlySequenceReservation(
            sequence=19,
            reservation_ref="PRODUCTION-LOOKING-RESERVATION",
            execution_profile="PRODUCTION",
        )
        self.assertChangeError(
            "CHANGE_RESERVATION_PROFILE_INVALID",
            ChangeRequest(**{**self.request.__dict__, "sequence_reservation": reservation}),
        )

    def test_production_execution_is_refused(self):
        self.assertChangeError(
            "CHANGE_PROFILE_UNSUPPORTED",
            ChangeRequest(**{**self.request.__dict__, "execution_profile": "PRODUCTION"}),
        )

    def test_unknown_change_kind_is_rejected(self):
        self.assertChangeError(
            "CHANGE_KIND_NOT_IN_TEST_REGISTRY",
            ChangeRequest(**{**self.request.__dict__, "change_kind": "RETRACTION"}),
        )

    def test_no_effect_quantity_is_rejected(self):
        self.assertChangeError(
            "CHANGE_NO_EFFECT",
            ChangeRequest(**{**self.request.__dict__, "proposed_quantity": Decimal("10.250")}),
        )

    def test_missing_reason_is_rejected(self):
        self.assertChangeError(
            "CHANGE_TEXT_REQUIRED",
            ChangeRequest(**{**self.request.__dict__, "reason": "   "}),
        )

    def test_non_nfc_reason_is_rejected_without_normalizing(self):
        self.assertChangeError(
            "CHANGE_TEXT_NOT_NFC",
            ChangeRequest(**{**self.request.__dict__, "reason": "Cafe\u0301 correction"}),
        )

    def test_non_utc_timestamp_is_rejected(self):
        self.assertChangeError(
            "CHANGE_TIMESTAMP_NOT_UTC",
            ChangeRequest(**{**self.request.__dict__, "occurred_at_utc": "2026-12-31T10:00:00+02:00"}),
        )

    def test_invalid_timestamp_is_rejected(self):
        self.assertChangeError(
            "CHANGE_TIMESTAMP_INVALID",
            ChangeRequest(**{**self.request.__dict__, "occurred_at_utc": "2026-99-99T99:99:99Z"}),
        )

    def test_stale_base_digest_is_rejected(self):
        self.assertChangeError(
            "CHANGE_BASE_DIGEST_MISMATCH",
            ChangeRequest(**{**self.request.__dict__, "expected_base_record_digest": "0" * 64}),
        )

    def test_digest_format_is_validated(self):
        self.assertChangeError(
            "CHANGE_EXPECTED_BASE_DIGEST_INVALID",
            ChangeRequest(**{**self.request.__dict__, "expected_base_record_digest": "not-a-digest"}),
        )

    def test_extra_record_field_is_rejected(self):
        base = dict(self.base)
        base["VERDICT"] = "VERIFIED1"
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": "0" * 64,
        })
        self.assertChangeError("CHANGE_RECORD_SCHEMA_INVALID", req)

    def test_missing_record_field_is_rejected(self):
        base = dict(self.base)
        del base["CAUSE"]
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": "0" * 64,
        })
        self.assertChangeError("CHANGE_RECORD_SCHEMA_INVALID", req)

    def test_wrong_field_order_is_rejected(self):
        base = dict(reversed(list(self.base.items())))
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": "0" * 64,
        })
        self.assertChangeError("CHANGE_RECORD_SCHEMA_INVALID", req)

    def test_cause_must_be_none_or_earlier_sequence(self):
        base = dict(self.base)
        base["CAUSE"] = 12
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": record_digest_testonly(base),
        })
        self.assertChangeError("CHANGE_CAUSE_INVALID", req)

    def test_cause_earlier_than_base_is_preserved(self):
        base = dict(self.base)
        base["CAUSE"] = 8
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": record_digest_testonly(base),
        })
        result = self.engine.create_candidate(req)
        self.assertEqual(result.candidate_record["CAUSE"], 8)

    def test_record_output_does_not_contain_metadata_fields(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(tuple(result.candidate_record.keys()), FIELD_ORDER)
        self.assertNotIn("CHANGE_KIND", result.candidate_record)
        self.assertNotIn("REASON", result.candidate_record)
        self.assertNotIn("BASE_SEQUENCE", result.candidate_record)
        self.assertNotIn("EVIDENCE", result.candidate_record)

    def test_change_metadata_is_external(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.change_envelope["change_kind"], "CORRECTION")
        self.assertEqual(result.change_envelope["reason"], self.request.reason)
        self.assertEqual(result.change_envelope["base_sequence"], 12)

    def test_relation_is_only_a_proposal_not_an_approved_link(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.relation_proposal["link_kind_candidate"], "SUPERSEDES")
        self.assertEqual(result.relation_proposal["status"], "PROPOSED_NOT_REGISTERED_OR_AUTHENTICATED")

    def test_authority_and_evidence_references_are_not_claimed_verified(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.change_envelope["authority_ref_unverified"], "AUTHORITY-TEST-01")
        self.assertEqual(result.change_envelope["supporting_refs_unverified"], ("EVIDENCE-TEST-01",))
        self.assertIn("asserted_not_authenticated", " ".join(result.change_envelope.keys()))

    def test_same_request_produces_same_digests(self):
        first = self.engine.create_candidate(self.request)
        second = self.engine.create_candidate(self.request)
        self.assertEqual(first.request_digest_testonly, second.request_digest_testonly)
        self.assertEqual(first.candidate_record_digest_testonly, second.candidate_record_digest_testonly)

    def test_changed_reason_changes_request_digest(self):
        first = self.engine.create_candidate(self.request)
        changed = self.engine.create_candidate(
            ChangeRequest(**{**self.request.__dict__, "reason": "Different explicit reason."})
        )
        self.assertNotEqual(first.request_digest_testonly, changed.request_digest_testonly)

    def test_changed_proposed_quantity_changes_candidate_digest(self):
        first = self.engine.create_candidate(self.request)
        changed = self.engine.create_candidate(
            ChangeRequest(**{**self.request.__dict__, "proposed_quantity": Decimal("12.5")})
        )
        self.assertNotEqual(first.candidate_record_digest_testonly, changed.candidate_record_digest_testonly)

    def test_idempotency_key_is_bound_into_request_digest(self):
        first = self.engine.create_candidate(self.request)
        changed = self.engine.create_candidate(
            ChangeRequest(**{**self.request.__dict__, "idempotency_key": "IDEMPOTENCY-OTHER"})
        )
        self.assertNotEqual(first.request_digest_testonly, changed.request_digest_testonly)

    def test_candidate_mapping_is_read_only(self):
        result = self.engine.create_candidate(self.request)
        with self.assertRaises(TypeError):
            result.candidate_record["QUANTITY"] = Decimal("999")

    def test_to_dict_is_detached_from_result(self):
        result = self.engine.create_candidate(self.request)
        exported = result.to_dict()
        exported["candidate_record"]["QUANTITY"] = Decimal("999")
        self.assertEqual(result.candidate_record["QUANTITY"], Decimal("11.5"))

    def test_nested_change_envelope_metadata_is_read_only(self):
        result = self.engine.create_candidate(self.request)
        with self.assertRaises(TypeError):
            result.change_envelope["supporting_refs_unverified"][0] = "FORGED"
        exported = result.to_dict()
        exported["change_envelope"]["supporting_refs_unverified"][0] = "DETACHED"
        self.assertEqual(result.change_envelope["supporting_refs_unverified"], ("EVIDENCE-TEST-01",))

    def test_changed_fields_are_explicit_and_only_quantity(self):
        result = self.engine.create_candidate(self.request)
        self.assertEqual(result.change_envelope["changed_value_fields"], ("QUANTITY",))
        self.assertEqual(result.change_envelope["identity_field_assigned_by_order"], "SEQUENCE")

    def test_supporting_refs_must_be_tuple(self):
        self.assertChangeError(
            "CHANGE_SUPPORTING_REFS_TYPE_INVALID",
            ChangeRequest(**{**self.request.__dict__, "supporting_refs": ["EVIDENCE-1"]}),
        )

    def test_supporting_refs_must_be_nfc_text(self):
        self.assertChangeError(
            "CHANGE_TEXT_NOT_NFC",
            ChangeRequest(**{**self.request.__dict__, "supporting_refs": ("Cafe\u0301",)}),
        )

    def test_empty_authority_reference_is_rejected(self):
        self.assertChangeError(
            "CHANGE_TEXT_REQUIRED",
            ChangeRequest(**{**self.request.__dict__, "authority_ref": " "}),
        )

    def test_wrong_request_object_type_is_rejected(self):
        with self.assertRaises(ChangeError) as context:
            self.engine.create_candidate({})  # type: ignore[arg-type]
        self.assertEqual(context.exception.code, "CHANGE_REQUEST_TYPE_INVALID")

    def test_candidate_is_a_new_mapping_not_the_input_mapping(self):
        result = self.engine.create_candidate(self.request)
        self.assertIsNot(result.candidate_record, self.base)

    def test_decimal_canonical_digest_ignores_nonsemantic_trailing_zeroes(self):
        base_a = dict(self.base)
        base_b = dict(self.base)
        base_a["QUANTITY"] = Decimal("10.25")
        base_b["QUANTITY"] = Decimal("10.2500")
        self.assertEqual(record_digest_testonly(base_a), record_digest_testonly(base_b))

    def test_zero_observation_is_preserved_as_measurement(self):
        base = dict(self.base)
        base["OBSERVATION"] = 0
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": record_digest_testonly(base),
        })
        result = self.engine.create_candidate(req)
        self.assertEqual(result.candidate_record["OBSERVATION"], 0)

    def test_unobserved_sentinel_is_preserved(self):
        base = dict(self.base)
        base["OBSERVATION"] = "UNOBSERVED"
        req = ChangeRequest(**{
            **self.request.__dict__,
            "base_record": base,
            "expected_base_record_digest": record_digest_testonly(base),
        })
        result = self.engine.create_candidate(req)
        self.assertEqual(result.candidate_record["OBSERVATION"], "UNOBSERVED")

    def test_revision_kind_is_supported_by_synthetic_registry(self):
        request = ChangeRequest(**{**self.request.__dict__, "change_kind": "REVISION"})
        self.assertEqual(self.engine.create_candidate(request).change_envelope["change_kind"], "REVISION")

    def test_supersession_kind_is_supported_by_synthetic_registry(self):
        request = ChangeRequest(**{**self.request.__dict__, "change_kind": "SUPERSESSION"})
        self.assertEqual(self.engine.create_candidate(request).change_envelope["change_kind"], "SUPERSESSION")


if __name__ == "__main__":
    unittest.main(verbosity=2)
