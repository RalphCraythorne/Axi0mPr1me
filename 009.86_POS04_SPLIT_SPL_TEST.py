# FILE ID: 009.86
# CANONICAL PATH: 009_SEMANTIC_TESTER/conformance/009.86_POS04_SPLIT_SPL_TEST.py
# OWNER: Item 009 — item/009-semantic-tester
# PURPOSE: TEST_ONLY conformance tests for canonical engine ID 004 at firing position 04.
# CONTRACT: Proposed 009.47_POS04_SPLIT_SPL_CONTRACT.md, blob 760e775399f31c6e31aaa971ae21834ad0c8baa3.
# AUTHORITY: Ratified MSSV V2.0.0; the SPLIT contract itself remains PROPOSED_NOT_RATIFIED.
# STATUS: TEST_ONLY; allocation is on the open Item001 PR #216; no claim of main-branch registration.
# INPUTS: Real saved TEST_ONLY RECEIVE 001, REGISTER 002, and CONVERT 003 modules in this isolated test folder.
# OUTPUT: unittest results only; no production records, ledger, ARC or repository writes.
# CREATED: 2026-12-31; Africa/Johannesburg.
"""Independent tests for the proposed TEST_ONLY SPLIT implementation.

The fixture uses an explicitly unapproved delimiter profile. These tests prove
byte segmentation and reconstruction behaviour only, not semantic atomicity,
profile approval, canonical ARC integration, or production qualification.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def _load_module(module_name: str, filename: str):
    spec = importlib.util.spec_from_file_location(module_name, HERE / filename)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load test dependency: {filename}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


receive = _load_module("prime_receive_007_10_for_split_tests", "007.10_POS01_RECEIVE_RCV.py")
register = _load_module("prime_register_007_11_for_split_tests", "007.11_POS02_REGISTER_REG.py")
convert = _load_module("prime_convert_007_12_for_split_tests", "007.12_POS03_CONVERT_CNV.py")
split = _load_module("prime_split_007_13", "007.13_POS04_SPLIT_SPL.py")


class SplitEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

        self.raw_store = receive.RawArtifactStore(self.root / "raw")
        self.receive_engine = receive.ReceiveEngine(self.raw_store)

        self.registration_store = register.RegistrationStore(self.root / "register.sqlite3")
        fixed_time = datetime(2026, 12, 31, 12, 0, 0, 123456, tzinfo=timezone.utc)
        self.registration_engine = register.RegisterEngine(
            self.registration_store,
            clock=lambda: fixed_time,
            clock_source="SPLIT_TEST_FIXED_UTC",
        )

        self.convert_store = convert.DerivedArtifactStore(self.root / "derived")
        self.convert_engine = convert.ConvertEngine(self.convert_store)

        self.split_store = split.SplitStore(self.root / "split")
        self.split_engine = split.SplitEngine(self.split_store)
        self.conversion_counter = 0
        self.default_conversion = self.make_conversion(b"alpha||beta")

    def make_conversion(
        self,
        raw_bytes: bytes,
        *,
        media_type: str = "text/plain",
        encoding: str | None = "utf-8",
        conversion_profile: str | None = None,
    ):
        self.conversion_counter += 1
        number = self.conversion_counter
        receive_receipt = self.receive_engine.receive_bytes(
            raw_bytes,
            media_type=media_type,
            declared_encoding=encoding,
        )
        arc_open = register.ArcOpenEvidence(
            arc_run_id=f"ARC-TEST-SPLIT-{number:04d}",
            execution_profile="TEST_ONLY",
            event_reference=f"TEST-ARC-OPEN-SPLIT-{number:04d}",
            event_hash=hashlib.sha256(f"split arc open {number}".encode()).hexdigest(),
            raw_bytes_sha256=receive_receipt.raw_bytes_sha256,
            persisted=True,
            readback_verified=True,
        )
        arrival = register.ArrivalMetadata(
            arrival_channel="TEST_FIXTURE",
            acquisition_adapter="SPLIT_TEST_ADAPTER",
            external_source_reference=f"fixture://split/source-{number:04d}",
        )
        request_context = register.RequestContext(
            principal_id="TEST-PRINCIPAL-SPLIT",
            authentication_reference="TEST-AUTHN-SPLIT",
            authorization_reference="TEST-AUTHZ-SPLIT",
            authorization_scope="REGISTER_INPUT",
        )
        registration_result = self.registration_engine.register(
            receive_receipt,
            self.raw_store,
            arc_open=arc_open,
            idempotency_key=f"split-register-{number:04d}",
            arrival=arrival,
            request_context=request_context,
        )
        selected_profile = conversion_profile or convert.PROFILE_TEXT_NFC_UTF8
        return self.convert_engine.convert(
            registration_result,
            self.registration_store,
            self.raw_store,
            conversion_profile=selected_profile,
        )

    @staticmethod
    def profile(delimiter: bytes | None = b"||", *, max_segments: int = 10000):
        return split.SplitProfile(
            profile_id="TEST_ONLY_LITERAL_DELIMITER_V1",
            version="1.0.0-test-only",
            delimiter=delimiter,
            grammar_id="TEST_ONLY_LITERAL_BYTE_BOUNDARY",
            grammar_version="1.0.0-test-only",
            max_segments=max_segments,
        )

    def run_split(self, *, conversion=None, profile=None, key="split-key-001"):
        return self.split_engine.split(
            conversion or self.default_conversion,
            self.convert_store,
            profile=profile or self.profile(),
            idempotency_key=key,
        )

    def test_canonical_identity_position_group_and_profile(self):
        result = self.run_split()
        self.assertEqual(result.canonical_engine_id, "004")
        self.assertEqual(result.canonical_step_no, 4)
        self.assertEqual(result.engine_name, "SPLIT")
        self.assertEqual(result.engine_class, "SPINE")
        self.assertEqual(result.implementation_class, "LosslessDecomposition")
        self.assertEqual(result.execution_profile, "TEST_ONLY")
        self.assertEqual(result.outcome, "FIRED")
        self.assertTrue(result.held)

    def test_position_04_is_bound_to_persisted_convert_position_03(self):
        result = self.run_split()
        self.assertEqual(result.conversion_id, self.default_conversion.conversion_id)
        self.assertEqual(result.arc_run_id, self.default_conversion.arc_run_id)
        self.assertEqual(result.input_id, self.default_conversion.input_id)
        self.assertEqual(result.previous_event_hash, self.default_conversion.event_hash)
        self.assertEqual(result.parent_sha256, self.default_conversion.output_bytes_sha256)

    def test_delimiter_split_preserves_exact_order_and_spans(self):
        result = self.run_split()
        segments = result.segments
        self.assertEqual([s["kind"] for s in segments], ["PART", "PRESERVED", "PART"])
        self.assertEqual([(s["start_byte"], s["end_byte"]) for s in segments], [(0, 5), (5, 7), (7, 11)])
        self.assertEqual([self.split_store.read_object(s["content_reference"]) for s in segments], [b"alpha", b"||", b"beta"])
        self.assertEqual(result.part_count, 2)
        self.assertEqual(result.preserved_count, 1)

    def test_complete_source_coverage_and_byte_for_byte_reconstruction(self):
        result = self.run_split()
        self.assertTrue(result.bytewise_reconstruction_verified)
        self.assertEqual(result.reconstructed_sha256, result.parent_sha256)
        self.assertTrue(self.split_store.verify_split(result.split_id, self.convert_store))

    def test_multiple_parts_are_one_position_04_execution_and_one_event(self):
        result = self.run_split()
        self.assertEqual(result.part_count, 2)
        self.assertEqual(self.split_store.counts(), (1, 1))

    def test_no_delimiter_does_not_claim_semantic_atomicity(self):
        result = self.run_split(profile=self.profile(b"<not-present>"))
        self.assertEqual(result.part_count, 1)
        self.assertEqual(result.resolution_status, "HELD_ATOMICITY_UNPROVED")
        self.assertTrue(result.held)
        only = result.segments[0]
        self.assertEqual(self.split_store.read_object(only["content_reference"]), b"alpha||beta")

    def test_none_delimiter_is_unresolved_single_candidate_not_atomic_proof(self):
        result = self.run_split(profile=self.profile(None))
        self.assertEqual(result.part_count, 1)
        self.assertEqual(result.resolution_status, "HELD_ATOMICITY_UNPROVED")
        self.assertTrue(result.held)

    def test_empty_input_is_held_with_no_invented_part(self):
        conversion = self.make_conversion(b"")
        result = self.run_split(conversion=conversion, key="empty-input-key")
        self.assertEqual(result.part_count, 0)
        self.assertEqual(result.preserved_count, 0)
        self.assertEqual(result.segments, ())
        self.assertEqual(result.resolution_status, "HELD_EMPTY_INPUT_REPRESENTATION_OPEN")
        self.assertTrue(result.bytewise_reconstruction_verified)
        self.assertTrue(result.held)

    def test_leading_trailing_and_repeated_delimiters_are_preserved(self):
        conversion = self.make_conversion(b"||A||||B||")
        result = self.run_split(conversion=conversion, key="repeated-delimiter-key")
        payloads = [(s["kind"], self.split_store.read_object(s["content_reference"])) for s in result.segments]
        self.assertEqual(payloads, [
            ("PRESERVED", b"||"),
            ("PART", b"A"),
            ("PRESERVED", b"||"),
            ("PRESERVED", b"||"),
            ("PART", b"B"),
            ("PRESERVED", b"||"),
        ])
        self.assertTrue(self.split_store.verify_split(result.split_id, self.convert_store))

    def test_delimiter_only_parent_is_preserved_without_fabricated_empty_parts(self):
        conversion = self.make_conversion(b"||||")
        result = self.run_split(conversion=conversion, key="delimiter-only-key")
        self.assertEqual(result.part_count, 0)
        self.assertEqual(result.preserved_count, 2)
        self.assertEqual([self.split_store.read_object(s["content_reference"]) for s in result.segments], [b"||", b"||"])

    def test_utf8_multibyte_characters_remain_intact(self):
        conversion = self.make_conversion("café||東京".encode("utf-8"))
        result = self.run_split(conversion=conversion, key="utf8-key")
        parts = [self.split_store.read_object(s["content_reference"]) for s in result.segments if s["kind"] == "PART"]
        self.assertEqual(parts, ["café".encode("utf-8"), "東京".encode("utf-8")])
        self.assertTrue(self.split_store.verify_split(result.split_id, self.convert_store))

    def test_boundary_inside_multibyte_utf8_character_is_rejected(self):
        conversion = self.make_conversion("é".encode("utf-8"))
        with self.assertRaisesRegex(split.SplitInputError, "SPLIT_UTF8_BOUNDARY_INVALID"):
            self.run_split(conversion=conversion, profile=self.profile(b"\xa9"), key="invalid-utf8-boundary")

    def test_binary_identity_profile_preserves_invalid_utf8_and_nul_bytes(self):
        conversion = self.make_conversion(
            b"left\xff||right\x00",
            media_type="application/octet-stream",
            encoding=None,
            conversion_profile=convert.PROFILE_BINARY_IDENTITY,
        )
        result = self.run_split(conversion=conversion, key="binary-key")
        parts = [self.split_store.read_object(s["content_reference"]) for s in result.segments if s["kind"] == "PART"]
        self.assertEqual(parts, [b"left\xff", b"right\x00"])
        self.assertTrue(self.split_store.verify_split(result.split_id, self.convert_store))

    def test_wrong_convert_engine_identity_is_rejected(self):
        bad = replace(self.default_conversion, canonical_engine_id="004")
        with self.assertRaisesRegex(split.SplitInputError, "SPLIT_CONVERT_CANONICAL_ENGINE_ID_MISMATCH"):
            self.run_split(conversion=bad, key="wrong-id")

    def test_wrong_convert_position_is_rejected(self):
        bad = replace(self.default_conversion, canonical_step_no=4)
        with self.assertRaisesRegex(split.SplitInputError, "SPLIT_CONVERT_CANONICAL_STEP_NO_MISMATCH"):
            self.run_split(conversion=bad, key="wrong-position")

    def test_modified_convert_result_is_rejected_against_persisted_result(self):
        bad = replace(self.default_conversion, output_bytes_sha256="0" * 64)
        with self.assertRaisesRegex(split.SplitInputError, "SPLIT_CONVERT_SUPPLIED_RESULT_DIFFERS_FROM_PERSISTED_OUTPUT_BYTES_SHA256"):
            self.run_split(conversion=bad, key="altered-convert-result")

    def test_unpersisted_convert_result_is_rejected(self):
        empty_store = convert.DerivedArtifactStore(self.root / "empty-derived")
        with self.assertRaises(split.SplitIntegrityError):
            self.split_engine.split(
                self.default_conversion,
                empty_store,
                profile=self.profile(),
                idempotency_key="missing-convert-store",
            )

    def test_parent_artifact_tampering_blocks_split(self):
        parent_path = self.convert_store.object_path(self.default_conversion.output_bytes_sha256)
        parent_path.chmod(0o600)
        parent_path.write_bytes(b"tampered parent")
        with self.assertRaises(split.SplitIntegrityError):
            self.run_split(key="tampered-parent")

    def test_idempotent_replay_returns_same_split_and_one_event(self):
        first = self.run_split(key="same-split-key")
        second = self.run_split(key="same-split-key")
        self.assertFalse(first.idempotent_replay)
        self.assertTrue(second.idempotent_replay)
        self.assertEqual(first.split_id, second.split_id)
        self.assertEqual(first.event_reference, second.event_reference)
        self.assertEqual(first.event_hash, second.event_hash)
        self.assertEqual(self.split_store.counts(), (1, 1))

    def test_reused_idempotency_key_with_changed_profile_is_rejected(self):
        self.run_split(key="conflict-key")
        changed_profile = self.profile(b"|")
        with self.assertRaises(split.IdempotencyConflictError):
            self.run_split(profile=changed_profile, key="conflict-key")

    def test_child_object_tampering_is_detected_on_readback(self):
        result = self.run_split()
        reference = result.segments[0]["content_reference"]
        digest = reference[7:]
        path = self.split_store.object_path(digest)
        path.chmod(0o600)
        path.write_bytes(b"tampered part")
        with self.assertRaisesRegex(split.SplitIntegrityError, "SPLIT_OBJECT_HASH_MISMATCH"):
            self.split_store.verify_split(result.split_id, self.convert_store)

    def test_append_only_database_triggers_reject_update_and_delete(self):
        result = self.run_split()
        with closing(sqlite3.connect(self.split_store.database_path)) as db:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE splits SET result_json='{}' WHERE split_id=?", (result.split_id,))
            db.rollback()
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("DELETE FROM splits WHERE split_id=?", (result.split_id,))
            db.rollback()
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE split_events SET event_json='{}' WHERE event_reference=?", (result.event_reference,))
            db.rollback()
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("DELETE FROM split_events WHERE event_reference=?", (result.event_reference,))
            db.rollback()

    def test_tampered_event_is_detected_even_after_trigger_is_removed(self):
        result = self.run_split()
        with closing(sqlite3.connect(self.split_store.database_path)) as db:
            db.execute("DROP TRIGGER split_events_no_update")
            db.execute(
                "UPDATE split_events SET event_json=? WHERE event_reference=?",
                ('{"tampered":true}', result.event_reference),
            )
            db.commit()
        with self.assertRaisesRegex(split.SplitIntegrityError, "SPLIT_EVENT_HASH_MISMATCH"):
            self.split_store.verify_split(result.split_id, self.convert_store)

    def test_resource_limit_is_enforced(self):
        limited_store = split.SplitStore(self.root / "limited-split", max_bytes=1)
        limited_engine = split.SplitEngine(limited_store)
        with self.assertRaises(split.SplitLimitError):
            limited_engine.split(
                self.default_conversion,
                self.convert_store,
                profile=self.profile(),
                idempotency_key="size-limit",
            )

    def test_segment_count_limit_is_enforced(self):
        with self.assertRaises(split.SplitLimitError):
            self.run_split(profile=self.profile(b"||", max_segments=2), key="segment-limit")

    def test_invalid_empty_delimiter_is_rejected(self):
        with self.assertRaises(split.SplitInputError):
            self.profile(b"")

    def test_non_fixture_approval_state_is_rejected(self):
        with self.assertRaises(split.SplitInputError):
            split.SplitProfile(
                profile_id="NOT-A-TEST-FIXTURE",
                version="1",
                delimiter=b"||",
                grammar_id="NOT-TEST",
                grammar_version="1",
                approval_state="APPROVED",
            )

    def test_ten_field_record_is_not_created_or_extended(self):
        result = self.run_split()
        ten_fields = {
            "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION",
            "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
        }
        self.assertTrue(ten_fields.isdisjoint(result.__dict__.keys()))
        self.assertFalse(hasattr(result, "record_sequence"))

    def test_definition_of_atomicity_is_not_claimed(self):
        result = self.run_split()
        self.assertTrue(result.held)
        self.assertNotEqual(result.resolution_status, "ATOMIC")
        self.assertIn("TEST_ONLY", split.PROFILE_STATUS)


if __name__ == "__main__":
    unittest.main(verbosity=2)
