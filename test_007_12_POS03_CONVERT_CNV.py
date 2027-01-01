from __future__ import annotations

import hashlib
import json
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import datetime, timezone
from dataclasses import replace
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
def _load_module(module_name: str, filename: str):
    spec = importlib.util.spec_from_file_location(module_name, HERE / filename)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load test dependency: {filename}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


receive = _load_module("prime_receive_007_10_for_convert_tests", "007.10_POS01_RECEIVE_RCV.py")
register = _load_module("prime_register_007_11_for_convert_tests", "007.11_POS02_REGISTER_REG.py")
convert = _load_module("prime_convert_007_12", "007.12_POS03_CONVERT_CNV.py")


class ConvertEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.raw_store = receive.RawArtifactStore(self.root / "raw")
        self.receive_engine = receive.ReceiveEngine(self.raw_store)
        self.registration_store = register.RegistrationStore(self.root / "register.sqlite3")
        self.registration_engine = register.RegisterEngine(
            self.registration_store,
            clock=lambda: datetime(2026, 12, 31, 10, 0, 0, 123456, tzinfo=timezone.utc),
            clock_source="CONVERT_TEST_FIXED_UTC",
        )
        self.convert_store = convert.DerivedArtifactStore(self.root / "derived")
        self.convert_engine = convert.ConvertEngine(self.convert_store)
        self.raw_bytes = "Cafe\u0301\r\nsecond line\n".encode("utf-8")
        self.receive_receipt = self.receive_engine.receive_bytes(
            self.raw_bytes,
            media_type="text/plain",
            declared_encoding="utf-8",
        )
        self.arc_open = self.arc_open_for(self.receive_receipt)
        self.arrival = register.ArrivalMetadata(
            arrival_channel="TEST_FIXTURE",
            acquisition_adapter="CONVERT_TEST_ADAPTER",
            external_source_reference="fixture://convert/source-001",
        )
        self.request_context = register.RequestContext(
            principal_id="TEST-PRINCIPAL-003",
            authentication_reference="TEST-AUTHN-003",
            authorization_reference="TEST-AUTHZ-003",
            authorization_scope="REGISTER_INPUT",
        )
        self.registration = self.register_input()

    @staticmethod
    def arc_open_for(receipt, *, run_id="ARC-TEST-CNV-0001", **overrides):
        values = {
            "arc_run_id": run_id,
            "execution_profile": "TEST_ONLY",
            "event_reference": "TEST-ARC-OPEN-CNV-0001",
            "event_hash": hashlib.sha256(b"test arc open for convert").hexdigest(),
            "raw_bytes_sha256": receipt.raw_bytes_sha256,
            "persisted": True,
            "readback_verified": True,
        }
        values.update(overrides)
        return register.ArcOpenEvidence(**values)

    def receive(self, raw_bytes: bytes, *, media_type="text/plain", encoding="utf-8"):
        return self.receive_engine.receive_bytes(
            raw_bytes,
            media_type=media_type,
            declared_encoding=encoding,
        )

    def register_input(self, *, receipt=None, arc_open=None, key="convert-test-key"):
        return self.registration_engine.register(
            receipt or self.receive_receipt,
            self.raw_store,
            arc_open=arc_open or self.arc_open,
            idempotency_key=key,
            arrival=self.arrival,
            request_context=self.request_context,
        )

    def run_convert(self, *, registration=None, profile=None):
        return self.convert_engine.convert(
            registration or self.registration,
            self.registration_store,
            self.raw_store,
            conversion_profile=profile or convert.PROFILE_TEXT_NFC_UTF8,
        )

    def test_canonical_identity_position_name_class_and_profile(self):
        result = self.run_convert()
        self.assertEqual(result.canonical_engine_id, "003")
        self.assertEqual(result.canonical_step_no, 3)
        self.assertEqual(result.engine_name, "CONVERT")
        self.assertEqual(result.engine_class, "SPINE")
        self.assertEqual(result.implementation_class, "LosslessConversion")
        self.assertEqual(result.execution_profile, "TEST_ONLY")
        self.assertEqual(result.outcome, "FIRED")

    def test_fixed_transition_is_after_register_and_before_split(self):
        result = self.run_convert()
        self.assertEqual(result.canonical_step_no, 3)
        self.assertEqual(result.previous_event_hash, self.registration.event_hash)
        self.assertEqual(result.input_id, self.registration.input_id)
        self.assertEqual(result.arc_run_id, self.registration.arc_run_id)

    def test_text_conversion_emits_nfc_utf8(self):
        result = self.run_convert()
        expected = "Café\r\nsecond line\n".encode("utf-8")
        self.assertEqual(self.convert_store.read_verified(result.output_artifact_reference), expected)
        self.assertEqual(result.normalization_form, "NFC")
        self.assertTrue(result.normalization_changed_text)
        self.assertEqual(result.source_codec, "utf-8")

    def test_original_raw_artifact_is_unchanged(self):
        result = self.run_convert()
        self.assertEqual(self.raw_store.read_verified(result.raw_artifact_reference), self.raw_bytes)
        self.assertEqual(result.raw_bytes_sha256, self.receive_receipt.raw_bytes_sha256)
        self.assertEqual(result.raw_byte_length, len(self.raw_bytes))
        self.assertNotEqual(result.output_bytes_sha256, result.raw_bytes_sha256)

    def test_original_codepoint_sequence_is_preserved_as_sidecar(self):
        result = self.run_convert()
        sidecar = self.convert_store.read_verified(result.original_codepoints_artifact_reference)
        self.assertEqual(sidecar.decode("utf-8"), "Cafe\u0301\r\nsecond line\n")
        self.assertEqual(result.original_unicode_scalar_count, len("Cafe\u0301\r\nsecond line\n"))
        self.assertEqual(result.normalized_unicode_scalar_count, len("Café\r\nsecond line\n"))

    def test_mssv_character_chain_is_persisted_and_recomputed(self):
        result = self.run_convert()
        chain_bytes = self.convert_store.read_verified(result.character_chain_artifact_reference)
        chain = json.loads(chain_bytes.decode("utf-8"))
        expected = receive.build_character_chain(
            self.raw_bytes,
            declared_encoding="utf-8",
            run_id=self.registration.arc_run_id,
            input_id=self.registration.input_id,
        )
        self.assertEqual(chain["root_sha256"], expected.root_sha256)
        self.assertEqual(chain["entry_count"], expected.count)
        self.assertEqual(chain["entries"], [entry.__dict__ for entry in expected.entries])
        self.assertEqual(result.character_chain_root_sha256, expected.root_sha256)
        self.assertEqual(result.character_chain_entry_count, expected.count)
        self.assertEqual(result.character_chain_status, "BUILT_AND_RECOMPUTED_TEST_ONLY")

    def test_empty_text_has_valid_empty_character_chain(self):
        receipt = self.receive(b"", media_type="text/plain", encoding="utf-8")
        arc = self.arc_open_for(receipt, run_id="ARC-TEST-CNV-EMPTY")
        registration = self.register_input(receipt=receipt, arc_open=arc, key="empty-key")
        result = self.run_convert(registration=registration)
        self.assertEqual(self.convert_store.read_verified(result.output_artifact_reference), b"")
        self.assertEqual(result.character_chain_entry_count, 0)
        self.assertTrue(result.character_chain_root_sha256)
        self.assertTrue(self.convert_store.verify_conversion(result.conversion_id))

    def test_binary_identity_profile_is_explicit_noop(self):
        raw = b"\x00\xff\x10\r\nBINARY"
        receipt = self.receive(raw, media_type="application/octet-stream", encoding=None)
        arc = self.arc_open_for(receipt, run_id="ARC-TEST-CNV-BINARY")
        registration = self.register_input(receipt=receipt, arc_open=arc, key="binary-key")
        result = self.run_convert(
            registration=registration,
            profile=convert.PROFILE_BINARY_IDENTITY,
        )
        self.assertEqual(self.convert_store.read_verified(result.output_artifact_reference), raw)
        self.assertEqual(result.output_bytes_sha256, result.raw_bytes_sha256)
        self.assertTrue(result.roundtrip_verified)
        self.assertEqual(result.transformation if hasattr(result, "transformation") else result.request_manifest["transformation"], "BINARY_IDENTITY_NOOP")
        self.assertIsNone(result.character_chain_artifact_reference)
        self.assertEqual(result.character_chain_status, "NOT_APPLICABLE_BINARY_INPUT")

    def test_binary_profile_cannot_be_used_for_declared_text_media(self):
        with self.assertRaisesRegex(convert.ConvertInputError, "TEXT_MEDIA_TYPE_REQUIRES_TEXT_CONVERSION_PROFILE"):
            self.run_convert(profile=convert.PROFILE_BINARY_IDENTITY)

    def test_text_profile_requires_declared_encoding(self):
        receipt = self.receive(b"plain text", media_type="text/plain", encoding=None)
        arc = self.arc_open_for(receipt, run_id="ARC-TEST-CNV-NO-ENC")
        registration = self.register_input(receipt=receipt, arc_open=arc, key="no-encoding-key")
        with self.assertRaisesRegex(convert.ConvertInputError, "TEXT_CONVERSION_REQUIRES_DECLARED_ENCODING"):
            self.run_convert(registration=registration)
        self.assertEqual(self.convert_store.counts(), (0, 0))

    def test_invalid_utf8_is_not_repaired_or_replaced(self):
        receipt = self.receive(b"bad-\xff-text", media_type="text/plain", encoding="utf-8")
        arc = self.arc_open_for(receipt, run_id="ARC-TEST-CNV-BAD-UTF8")
        registration = self.register_input(receipt=receipt, arc_open=arc, key="bad-utf8-key")
        with self.assertRaisesRegex(convert.ConversionError, "STRICT_DECODE_OR_ENCODE_FAILED"):
            self.run_convert(registration=registration)
        self.assertEqual(self.raw_store.read_verified(receipt.artifact_ref), b"bad-\xff-text")
        self.assertEqual(self.convert_store.counts(), (0, 0))

    def test_unknown_declared_encoding_is_rejected(self):
        receipt = self.receive(b"abc", media_type="text/plain", encoding="x-no-such-codec")
        arc = self.arc_open_for(receipt, run_id="ARC-TEST-CNV-BAD-CODEC")
        registration = self.register_input(receipt=receipt, arc_open=arc, key="bad-codec-key")
        with self.assertRaisesRegex(convert.ConversionError, "DECLARED_ENCODING_UNKNOWN"):
            self.run_convert(registration=registration)

    def test_utf16_roundtrip_creates_utf8_derived_view(self):
        raw = "café\r\n".encode("utf-16")
        receipt = self.receive(raw, media_type="text/plain", encoding="utf-16")
        arc = self.arc_open_for(receipt, run_id="ARC-TEST-CNV-UTF16")
        registration = self.register_input(receipt=receipt, arc_open=arc, key="utf16-key")
        result = self.run_convert(registration=registration)
        self.assertEqual(self.convert_store.read_verified(result.output_artifact_reference), "café\r\n".encode("utf-8"))
        self.assertEqual(self.raw_store.read_verified(result.raw_artifact_reference), raw)
        self.assertTrue(result.roundtrip_verified)

    def test_unverified_registration_is_a_precondition(self):
        bad = replace(self.registration, registration_state="VERIFIED")
        with self.assertRaisesRegex(convert.ConvertInputError, "REGISTER_STATE_NOT_UNVERIFIED"):
            self.run_convert(registration=bad)

    def test_wrong_register_engine_identity_is_rejected(self):
        bad = replace(self.registration, canonical_engine_id="003")
        with self.assertRaisesRegex(convert.ConvertInputError, "REGISTER_CANONICAL_ENGINE_ID_MISMATCH"):
            self.run_convert(registration=bad)

    def test_wrong_register_position_is_rejected(self):
        bad = replace(self.registration, canonical_step_no=3)
        with self.assertRaisesRegex(convert.ConvertInputError, "REGISTER_CANONICAL_STEP_MISMATCH"):
            self.run_convert(registration=bad)

    def test_wrong_register_profile_is_rejected(self):
        bad = replace(self.registration, execution_profile="PRODUCTION")
        with self.assertRaisesRegex(convert.ConvertInputError, "REGISTER_EXECUTION_PROFILE_MISMATCH"):
            self.run_convert(registration=bad)

    def test_registration_must_be_persisted_and_verified(self):
        bad_store = register.RegistrationStore(self.root / "empty-register.sqlite3")
        with self.assertRaises(convert.RegistrationIntegrityError):
            self.convert_engine.convert(
                self.registration,
                bad_store,
                self.raw_store,
                conversion_profile=convert.PROFILE_TEXT_NFC_UTF8,
            )
        self.assertEqual(self.convert_store.counts(), (0, 0))

    def test_registration_event_tampering_blocks_conversion(self):
        with closing(sqlite3.connect(self.registration_store.database_path)) as db:
            db.execute("DROP TRIGGER registration_events_no_update")
            db.execute(
                "UPDATE registration_events SET event_json = ? WHERE event_reference = ?",
                ('{"tampered":true}', self.registration.registration_event_reference),
            )
            db.commit()
        with self.assertRaises(convert.RegistrationIntegrityError):
            self.run_convert()
        self.assertEqual(self.convert_store.counts(), (0, 0))

    def test_raw_artifact_tampering_blocks_conversion(self):
        path = self.raw_store.object_path(self.receive_receipt.raw_bytes_sha256)
        path.chmod(0o600)
        path.write_bytes(b"tampered raw bytes")
        with self.assertRaises(convert.RawArtifactIntegrityError):
            self.run_convert()
        self.assertEqual(self.convert_store.counts(), (0, 0))

    def test_conversion_output_is_read_back_verified(self):
        result = self.run_convert()
        self.assertTrue(self.convert_store.verify_conversion(result.conversion_id))
        self.assertEqual(self.convert_store.read_conversion(result.conversion_id), result)
        self.assertEqual(self.convert_store.counts(), (1, 1))

    def test_conversion_event_has_correct_identity_and_register_anchor(self):
        result = self.run_convert()
        with closing(sqlite3.connect(self.convert_store.database_path)) as db:
            row = db.execute(
                "SELECT event_json, previous_event_hash, event_hash FROM conversion_events WHERE event_reference = ?",
                (result.conversion_event_reference,),
            ).fetchone()
        event = json.loads(row[0])
        self.assertEqual(event["canonical_engine_id"], "003")
        self.assertEqual(event["canonical_step_no"], 3)
        self.assertEqual(event["conversion_id"], result.conversion_id)
        self.assertEqual(event["arc_run_id"], result.arc_run_id)
        self.assertEqual(row[1], self.registration.event_hash)
        self.assertEqual(row[2], result.event_hash)

    def test_conversion_event_binds_request_result_and_state_hashes(self):
        result = self.run_convert()
        with closing(sqlite3.connect(self.convert_store.database_path)) as db:
            event_json = db.execute(
                "SELECT event_json FROM conversion_events WHERE event_reference = ?",
                (result.conversion_event_reference,),
            ).fetchone()[0]
        event = json.loads(event_json)
        self.assertEqual(event["request_hash"], result.request_hash)
        self.assertEqual(event["result_hash"], result.result_hash)
        self.assertEqual(event["input_state_hash"], result.before_state_hash)
        self.assertEqual(event["output_state_hash"], result.after_state_hash)
        self.assertEqual(event["raw_bytes_sha256"], result.raw_bytes_sha256)
        self.assertEqual(event["output_bytes_sha256"], result.output_bytes_sha256)

    def test_identical_repeat_reuses_same_conversion(self):
        first = self.run_convert()
        replay = self.run_convert()
        self.assertFalse(first.idempotent_replay)
        self.assertTrue(replay.idempotent_replay)
        self.assertEqual(first.conversion_id, replay.conversion_id)
        self.assertEqual(first.conversion_event_reference, replay.conversion_event_reference)
        self.assertEqual(first.event_hash, replay.event_hash)
        self.assertEqual(self.convert_store.counts(), (1, 1))

    def test_same_input_different_profiles_have_separate_conversion_identities(self):
        receipt = self.receive(self.raw_bytes, media_type="application/octet-stream", encoding="utf-8")
        arc = self.arc_open_for(receipt, run_id="ARC-TEST-CNV-PROFILES")
        registration = self.register_input(receipt=receipt, arc_open=arc, key="profile-key")
        text_result = self.run_convert(registration=registration, profile=convert.PROFILE_TEXT_NFC_UTF8)
        binary_result = self.run_convert(registration=registration, profile=convert.PROFILE_BINARY_IDENTITY)
        self.assertNotEqual(text_result.conversion_id, binary_result.conversion_id)
        self.assertEqual(self.convert_store.counts(), (2, 2))

    def test_conversion_idempotency_survives_store_reopen(self):
        first = self.run_convert()
        reopened = convert.DerivedArtifactStore(self.root / "derived")
        replay = convert.ConvertEngine(reopened).convert(
            self.registration,
            self.registration_store,
            self.raw_store,
            conversion_profile=convert.PROFILE_TEXT_NFC_UTF8,
        )
        self.assertTrue(replay.idempotent_replay)
        self.assertEqual(replay.conversion_id, first.conversion_id)
        self.assertTrue(reopened.verify_conversion(first.conversion_id))

    def test_concurrent_identical_conversion_creates_one_result_and_event(self):
        def work(_: int):
            return self.run_convert()
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(work, range(8)))
        self.assertEqual(self.convert_store.counts(), (1, 1))
        self.assertEqual(len({item.conversion_id for item in results}), 1)
        self.assertEqual(len({item.conversion_event_reference for item in results}), 1)
        self.assertEqual(sum(not item.idempotent_replay for item in results), 1)

    def test_persisted_output_tampering_is_detected(self):
        result = self.run_convert()
        path = self.convert_store.object_path(result.output_bytes_sha256)
        path.chmod(0o600)
        path.write_bytes(b"tampered derived bytes")
        with self.assertRaises(convert.ConversionIntegrityError):
            self.convert_store.verify_conversion(result.conversion_id)

    def test_character_chain_sidecar_tampering_is_detected(self):
        result = self.run_convert()
        path = self.convert_store.object_path(result.character_chain_sha256)
        path.chmod(0o600)
        path.write_bytes(b"{\"tampered\":true}")
        with self.assertRaises(convert.ConversionIntegrityError):
            self.convert_store.verify_conversion(result.conversion_id)

    def test_event_tampering_is_detected(self):
        result = self.run_convert()
        with closing(sqlite3.connect(self.convert_store.database_path)) as db:
            db.execute("DROP TRIGGER conversion_events_no_update")
            db.execute(
                "UPDATE conversion_events SET event_json = ? WHERE event_reference = ?",
                ('{"tampered":true}', result.conversion_event_reference),
            )
            db.commit()
        with self.assertRaises(convert.ConversionIntegrityError):
            self.convert_store.verify_conversion(result.conversion_id)

    def test_rehashed_event_with_wrong_firing_position_is_rejected(self):
        result = self.run_convert()
        with closing(sqlite3.connect(self.convert_store.database_path)) as db:
            row = db.execute(
                "SELECT event_json, previous_event_hash FROM conversion_events WHERE event_reference = ?",
                (result.conversion_event_reference,),
            ).fetchone()
            event = json.loads(row[0])
            event["canonical_step_no"] = 4
            event_bytes = convert._canonical_json(event)
            new_event_hash = convert._event_hash(row[1], event_bytes)
            result_data = json.loads(db.execute(
                "SELECT result_json FROM conversions WHERE conversion_id = ?",
                (result.conversion_id,),
            ).fetchone()[0])
            result_data["event_hash"] = new_event_hash
            db.execute("DROP TRIGGER conversion_events_no_update")
            db.execute("DROP TRIGGER conversions_no_update")
            db.execute(
                "UPDATE conversion_events SET event_json = ?, event_hash = ? WHERE event_reference = ?",
                (event_bytes.decode("utf-8"), new_event_hash, result.conversion_event_reference),
            )
            db.execute(
                "UPDATE conversions SET result_json = ? WHERE conversion_id = ?",
                (convert._canonical_json(result_data).decode("utf-8"), result.conversion_id),
            )
            db.commit()
        with self.assertRaisesRegex(convert.ConversionIntegrityError, "CONVERSION_EVENT_CANONICAL_STEP_NO_MISMATCH"):
            self.convert_store.verify_conversion(result.conversion_id)

    def test_database_append_only_triggers_reject_update_and_delete(self):
        self.run_convert()
        with closing(sqlite3.connect(self.convert_store.database_path)) as db:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE conversions SET event_reference='x'")
            db.rollback()
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("DELETE FROM conversion_events")
            db.rollback()

    def test_no_ten_field_record_or_record_sequence_is_created(self):
        result = self.run_convert()
        ten_fields = {
            "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET",
            "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
        }
        self.assertTrue(ten_fields.isdisjoint(result.__dict__.keys()))
        self.assertFalse(hasattr(result, "SEQUENCE"))
        self.assertFalse(hasattr(result, "record_sequence"))

    def test_conversion_does_not_parse_or_split_input(self):
        result = self.run_convert()
        self.assertFalse(hasattr(result, "claims"))
        self.assertFalse(hasattr(result, "tokens"))
        self.assertFalse(hasattr(result, "record_candidate"))

    def test_max_raw_input_limit_is_enforced(self):
        limited = convert.ConvertEngine(self.convert_store, max_bytes=2)
        with self.assertRaisesRegex(convert.ConvertInputError, "RAW_INPUT_EXCEEDS_CONFIGURED_MAX_BYTES"):
            limited.convert(
                self.registration,
                self.registration_store,
                self.raw_store,
                conversion_profile=convert.PROFILE_TEXT_NFC_UTF8,
            )

    def test_unknown_profile_is_rejected(self):
        with self.assertRaisesRegex(convert.ConvertInputError, "CONVERSION_PROFILE_UNSUPPORTED"):
            self.run_convert(profile="UNDECLARED_PROFILE")

    def test_implementation_is_test_only_and_never_production(self):
        result = self.run_convert()
        self.assertEqual(result.execution_profile, "TEST_ONLY")
        self.assertNotEqual(result.execution_profile, "PRODUCTION")
        self.assertEqual(result.conversion_state, "DERIVED_UNVERIFIED")


if __name__ == "__main__":
    unittest.main(verbosity=2)
