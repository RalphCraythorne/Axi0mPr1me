from __future__ import annotations

import hashlib
import sqlite3
import tempfile
import threading
import unittest
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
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

receive = _load_module("prime_receive_007_10_for_register_tests", "007.10_POS01_RECEIVE_RCV.py")
register = _load_module("prime_register_007_11", "007.11_POS02_REGISTER_REG.py")


class RegisterEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.raw_store = receive.RawArtifactStore(self.root / "raw_store")
        self.register_store = register.RegistrationStore(self.root / "register.sqlite3")
        fixed_time = datetime(2026, 12, 31, 10, 0, 0, 123456, tzinfo=timezone.utc)
        self.engine = register.RegisterEngine(
            self.register_store,
            clock=lambda: fixed_time,
            clock_source="TEST_FIXED_UTC_CLOCK",
        )
        self.raw_bytes = b"Claim text\r\nwith invalid? \xff\x00"
        self.receive_receipt = self.raw_engine().receive_bytes(
            self.raw_bytes,
            media_type="text/plain",
            declared_encoding="utf-8",
        )
        self.arc_open = self.arc_open_for(self.receive_receipt)
        self.arrival = register.ArrivalMetadata(
            arrival_channel="TEST_FIXTURE",
            acquisition_adapter="REGISTER_TEST_ADAPTER",
            supplied_source_time="2026-12-30T23:59:00+02:00",
            external_source_reference="fixture://source/claim-1",
        )
        self.request_context = register.RequestContext(
            principal_id="TEST-PRINCIPAL-001",
            authentication_reference="TEST-AUTHN-REF-001",
            authorization_reference="TEST-AUTHZ-REF-001",
            authorization_scope="REGISTER_INPUT",
        )

    def raw_engine(self):
        return receive.ReceiveEngine(self.raw_store)

    @staticmethod
    def arc_open_for(receipt, *, run_id="ARC-TEST-0001", **overrides):
        values = {
            "arc_run_id": run_id,
            "execution_profile": "TEST_ONLY",
            "event_reference": "TEST-ARC-OPEN-0001",
            "event_hash": hashlib.sha256(b"test arc open event").hexdigest(),
            "raw_bytes_sha256": receipt.raw_bytes_sha256,
            "persisted": True,
            "readback_verified": True,
        }
        values.update(overrides)
        return register.ArcOpenEvidence(**values)

    def run_register(self, *, key="idem-001", arc_open=None, receipt=None, arrival=None,
                     request_context=None, raw_store=None):
        return self.engine.register(
            receipt or self.receive_receipt,
            raw_store or self.raw_store,
            arc_open=arc_open or self.arc_open,
            idempotency_key=key,
            arrival=arrival or self.arrival,
            request_context=request_context or self.request_context,
        )

    def test_canonical_identity_position_class_and_result(self) -> None:
        result = self.run_register()
        self.assertEqual(result.canonical_engine_id, "002")
        self.assertEqual(result.canonical_step_no, 2)
        self.assertEqual(result.engine_name, "REGISTER")
        self.assertEqual(result.engine_class, "SPINE")
        self.assertEqual(result.implementation_class, "ExternalHarvest")
        self.assertEqual(result.outcome, "FIRED")
        self.assertEqual(result.execution_profile, "TEST_ONLY")
        self.assertEqual(result.registration_state, "UNVERIFIED")

    def test_raw_artifact_identity_and_metadata_are_carried_forward(self) -> None:
        result = self.run_register()
        self.assertEqual(result.raw_bytes_sha256, self.receive_receipt.raw_bytes_sha256)
        self.assertEqual(result.raw_artifact_reference, self.receive_receipt.artifact_ref)
        self.assertEqual(result.raw_byte_length, len(self.raw_bytes))
        self.assertEqual(result.declared_media_type, "text/plain")
        self.assertEqual(result.declared_encoding, "utf-8")
        self.assertEqual(result.receive_implementation_version, self.receive_receipt.implementation_version)
        self.assertEqual(result.receive_request_hash, self.receive_receipt.request_hash)
        self.assertEqual(result.receive_result_hash, self.receive_receipt.result_hash)
        self.assertEqual(self.raw_store.read_verified(result.raw_artifact_reference), self.raw_bytes)

    def test_invalid_utf8_is_registered_without_decoding_or_rewriting(self) -> None:
        result = self.run_register()
        self.assertEqual(self.raw_store.read_verified(result.raw_artifact_reference), self.raw_bytes)
        self.assertIn(b"\xff", self.raw_store.read_verified(result.raw_artifact_reference))

    def test_arc_run_association_uses_existing_controller_run_id(self) -> None:
        result = self.run_register()
        self.assertEqual(result.arc_run_id, "ARC-TEST-0001")
        self.assertEqual(result.arc_open_event_reference, self.arc_open.event_reference)

    def test_non_arc_run_id_is_rejected(self) -> None:
        bad = self.arc_open_for(self.receive_receipt, run_id="RUN-1")
        with self.assertRaisesRegex(register.ArcContextError, "ARC_RUN_ID_NAMESPACE_INVALID"):
            self.run_register(arc_open=bad)

    def test_missing_arc_open_persistence_is_rejected(self) -> None:
        bad = self.arc_open_for(self.receive_receipt, persisted=False)
        with self.assertRaisesRegex(register.ArcContextError, "ARC_OPEN_NOT_PERSISTED"):
            self.run_register(arc_open=bad)

    def test_missing_arc_open_readback_is_rejected(self) -> None:
        bad = self.arc_open_for(self.receive_receipt, readback_verified=False)
        with self.assertRaisesRegex(register.ArcContextError, "ARC_OPEN_NOT_PERSISTED"):
            self.run_register(arc_open=bad)

    def test_arc_open_raw_hash_must_match_receive_artifact(self) -> None:
        bad = self.arc_open_for(self.receive_receipt, raw_bytes_sha256="0" * 64)
        with self.assertRaisesRegex(register.ArcContextError, "ARC_OPEN_RAW_HASH_MISMATCH"):
            self.run_register(arc_open=bad)

    def test_arc_open_event_hash_must_be_sha256(self) -> None:
        bad = self.arc_open_for(self.receive_receipt, event_hash="not-a-hash")
        with self.assertRaisesRegex(register.ArcContextError, "ARC_OPEN_EVENT_HASH_INVALID"):
            self.run_register(arc_open=bad)

    def test_receive_receipt_must_be_canonical_receive(self) -> None:
        class WrongReceipt:
            canonical_engine_id = "003"
            canonical_step_no = 1
            engine_name = "CONVERT"
            outcome = "FIRED"
            execution_profile = "TEST_ONLY"
        with self.assertRaisesRegex(register.RegisterInputError, "RECEIVE_RECEIPT_CANONICAL_ENGINE_ID"):
            self.run_register(receipt=WrongReceipt())

    def test_raw_artifact_readback_is_reverified(self) -> None:
        path = self.raw_store.object_path(self.receive_receipt.raw_bytes_sha256)
        path.chmod(0o600)
        path.write_bytes(b"changed bytes")
        with self.assertRaises(register.RawArtifactIntegrityError):
            self.run_register()
        self.assertEqual(self.register_store.counts(), (0, 0))

    def test_raw_artifact_length_mismatch_fails_closed(self) -> None:
        class AlteredReceipt:
            canonical_engine_id = "001"
            canonical_step_no = 1
            engine_name = "RECEIVE"
            outcome = "FIRED"
            execution_profile = "TEST_ONLY"
            engine_class = "SPINE"
            mssv_version = "2.0.0"
            implementation_version = self.receive_receipt.implementation_version
            request_hash = self.receive_receipt.request_hash
            result_hash = self.receive_receipt.result_hash
            artifact_ref = self.receive_receipt.artifact_ref
            raw_bytes_sha256 = self.receive_receipt.raw_bytes_sha256
            byte_length = self.receive_receipt.byte_length + 1
            media_type = self.receive_receipt.media_type
            declared_encoding = self.receive_receipt.declared_encoding
        with self.assertRaisesRegex(register.RawArtifactIntegrityError, "BYTE_LENGTH_MISMATCH"):
            self.run_register(receipt=AlteredReceipt())

    def test_arrival_time_is_distinct_from_supplied_source_time(self) -> None:
        result = self.run_register()
        self.assertEqual(result.arrival_metadata["received_at_utc"], "2026-12-31T10:00:00.123456Z")
        self.assertEqual(result.arrival_metadata["supplied_source_time"], "2026-12-30T23:59:00+02:00")
        self.assertNotEqual(
            result.arrival_metadata["received_at_utc"],
            result.arrival_metadata["supplied_source_time"],
        )

    def test_arrival_channel_and_acquisition_adapter_are_required(self) -> None:
        bad = register.ArrivalMetadata(arrival_channel="", acquisition_adapter="adapter")
        with self.assertRaisesRegex(register.RegisterInputError, "ARRIVAL_CHANNEL"):
            self.run_register(arrival=bad)

    def test_request_context_requires_test_only_authn_and_authz_references(self) -> None:
        bad = register.RequestContext("p", "", "authz", "REGISTER_INPUT")
        with self.assertRaisesRegex(register.RegisterInputError, "AUTHENTICATION_REFERENCE"):
            self.run_register(request_context=bad)

    def test_production_authentication_is_not_claimed_by_test_engine(self) -> None:
        bad = register.RequestContext(
            "p", "authn", "authz", "REGISTER_INPUT", trust_status="AUTHENTICATED"
        )
        with self.assertRaisesRegex(register.RequestContextError, "PRODUCTION_AUTHENTICATION_NOT_AVAILABLE"):
            self.run_register(request_context=bad)

    def test_missing_idempotency_key_is_rejected(self) -> None:
        with self.assertRaisesRegex(register.RegisterInputError, "IDEMPOTENCY_KEY_REQUIRED"):
            self.engine.register(
                self.receive_receipt, self.raw_store,
                arc_open=self.arc_open, idempotency_key="", arrival=self.arrival,
                request_context=self.request_context,
            )

    def test_same_key_and_same_hash_reuses_existing_registration(self) -> None:
        first = self.run_register(key="same-key")
        replay = self.run_register(key="same-key")
        self.assertFalse(first.idempotent_replay)
        self.assertTrue(replay.idempotent_replay)
        self.assertEqual(replay.input_id, first.input_id)
        self.assertEqual(replay.arc_run_id, first.arc_run_id)
        self.assertEqual(replay.registration_event_reference, first.registration_event_reference)
        self.assertEqual(replay.event_hash, first.event_hash)
        self.assertEqual(self.register_store.counts(), (1, 1))

    def test_same_key_same_hash_new_arc_attempt_returns_original_binding(self) -> None:
        first = self.run_register(key="retry-key")
        new_arc = self.arc_open_for(self.receive_receipt, run_id="ARC-TEST-RETRY-2")
        replay = self.run_register(key="retry-key", arc_open=new_arc)
        self.assertTrue(replay.idempotent_replay)
        self.assertEqual(replay.arc_run_id, first.arc_run_id)
        self.assertEqual(replay.arc_open_event_reference, first.arc_open_event_reference)
        self.assertEqual(self.register_store.counts(), (1, 1))

    def test_same_key_with_different_raw_bytes_is_idempotency_conflict(self) -> None:
        self.run_register(key="conflict-key")
        other_receipt = self.raw_engine().receive_bytes(b"different bytes")
        other_arc = self.arc_open_for(other_receipt, run_id="ARC-TEST-OTHER")
        with self.assertRaisesRegex(register.IdempotencyConflictError, "IDEMPOTENCY_CONFLICT"):
            self.run_register(key="conflict-key", receipt=other_receipt, arc_open=other_arc)
        self.assertEqual(self.register_store.counts(), (1, 1))

    def test_different_key_same_run_cannot_create_second_registration(self) -> None:
        self.run_register(key="first-key")
        with self.assertRaisesRegex(register.RegistrationConflictError, "ARC_RUN_ALREADY_HAS_REGISTERED_INPUT"):
            self.run_register(key="second-key")
        self.assertEqual(self.register_store.counts(), (1, 1))

    def test_different_key_same_bytes_gets_distinct_input_identity(self) -> None:
        first = self.run_register(key="key-a")
        second_arc = self.arc_open_for(self.receive_receipt, run_id="ARC-TEST-0002")
        second = self.run_register(key="key-b", arc_open=second_arc)
        self.assertNotEqual(first.input_id, second.input_id)
        self.assertEqual(first.raw_bytes_sha256, second.raw_bytes_sha256)

    def test_input_id_is_deterministic_for_same_key_and_raw_hash(self) -> None:
        result1 = self.run_register(key="deterministic-key")
        self.assertEqual(
            result1.input_id,
            self.engine._input_id(result1.idempotency_key_sha256, result1.raw_bytes_sha256),
        )

    def test_result_contains_external_metadata_not_ten_field_record(self) -> None:
        result = self.run_register()
        result_dict = result.__dict__
        ten_fields = {
            "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET",
            "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
        }
        self.assertTrue(ten_fields.isdisjoint(result_dict.keys()))
        self.assertNotIn("SEQUENCE", result_dict)
        self.assertNotIn("record_sequence", result_dict)

    def test_register_does_not_allocate_a_record_sequence(self) -> None:
        result = self.run_register()
        self.assertFalse(hasattr(result, "SEQUENCE"))
        self.assertFalse(hasattr(result, "record_sequence"))

    def test_registration_event_has_correct_identity_and_arc_open_anchor(self) -> None:
        result = self.run_register()
        self.assertTrue(self.register_store.verify_registration(result.input_id))
        with closing(sqlite3.connect(self.register_store.database_path)) as db:
            row = db.execute(
                "SELECT event_json, previous_event_hash, event_hash "
                "FROM registration_events WHERE event_reference = ?",
                (result.registration_event_reference,),
            ).fetchone()
        import json
        payload = json.loads(row[0])
        self.assertEqual(payload["canonical_engine_id"], "002")
        self.assertEqual(payload["canonical_step_no"], 2)
        self.assertEqual(payload["arc_run_id"], result.arc_run_id)
        self.assertEqual(row[1], self.arc_open.event_hash)
        self.assertEqual(row[2], result.event_hash)
        self.assertEqual(payload["activation_decision"], "MANDATORY")

    def test_registration_event_binds_request_result_and_state_hashes(self) -> None:
        result = self.run_register()
        with closing(sqlite3.connect(self.register_store.database_path)) as db:
            event_json = db.execute(
                "SELECT event_json FROM registration_events WHERE event_reference = ?",
                (result.registration_event_reference,),
            ).fetchone()[0]
        import json
        payload = json.loads(event_json)
        self.assertEqual(payload["request_hash"], result.request_hash)
        self.assertEqual(payload["result_hash"], result.result_hash)
        self.assertEqual(payload["input_state_hash"], result.before_state_hash)
        self.assertEqual(payload["output_state_hash"], result.after_state_hash)
        self.assertEqual(payload["raw_bytes_sha256"], result.raw_bytes_sha256)

    def test_local_event_is_not_misrepresented_as_canonical_arc_store(self) -> None:
        result = self.run_register()
        self.assertIn("NOT_CANONICAL_ARC_EVENT_STORE", result.event_chain_status)
        self.assertIn("NOT_RFC8785", result.event_canonicalization)

    def test_persistence_and_idempotency_survive_store_reopen(self) -> None:
        first = self.run_register(key="durable-key")
        reopened = register.RegistrationStore(self.root / "register.sqlite3")
        replay = register.RegisterEngine(
            reopened,
            clock=lambda: datetime(2027, 1, 1, tzinfo=timezone.utc),
        ).register(
            self.receive_receipt,
            self.raw_store,
            arc_open=self.arc_open,
            idempotency_key="durable-key",
            arrival=self.arrival,
            request_context=self.request_context,
        )
        self.assertTrue(replay.idempotent_replay)
        self.assertEqual(replay.input_id, first.input_id)
        self.assertEqual(reopened.counts(), (1, 1))
        self.assertTrue(reopened.verify_registration(first.input_id))

    def test_database_append_only_triggers_reject_update_and_delete(self) -> None:
        self.run_register()
        with closing(sqlite3.connect(self.register_store.database_path)) as db:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE registrations SET event_reference='x'")
            db.rollback()
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("DELETE FROM registration_events")
            db.rollback()

    def test_event_tampering_is_detected_by_hash_readback(self) -> None:
        result = self.run_register()
        with closing(sqlite3.connect(self.register_store.database_path)) as db:
            db.execute("DROP TRIGGER registration_events_no_update")
            db.execute(
                "UPDATE registration_events SET event_json = ? WHERE event_reference = ?",
                ('{"tampered":true}', result.registration_event_reference),
            )
            db.commit()
        with self.assertRaises(register.RegistrationEventIntegrityError):
            self.register_store.verify_registration(result.input_id)

    def test_concurrent_identical_registration_creates_one_result_and_event(self) -> None:
        def work(_: int):
            return self.run_register(key="concurrent-same")

        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(work, range(8)))
        self.assertEqual(self.register_store.counts(), (1, 1))
        self.assertEqual(len({r.input_id for r in results}), 1)
        self.assertEqual(len({r.registration_event_reference for r in results}), 1)
        self.assertEqual(sum(1 for r in results if not r.idempotent_replay), 1)

    def test_concurrent_conflicting_bytes_produce_one_registration_and_one_conflict(self) -> None:
        other_raw = b"other concurrent bytes"
        other_receipt = self.raw_engine().receive_bytes(other_raw)
        other_arc = self.arc_open_for(other_receipt, run_id="ARC-TEST-CONCURRENT-OTHER")

        def same():
            return self.run_register(key="concurrent-conflict")

        def different():
            return self.run_register(
                key="concurrent-conflict", receipt=other_receipt, arc_open=other_arc
            )

        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(same), pool.submit(different)]
            outcomes = []
            for future in futures:
                try:
                    outcomes.append(future.result())
                except register.IdempotencyConflictError:
                    outcomes.append("CONFLICT")
        self.assertEqual(outcomes.count("CONFLICT"), 1)
        self.assertEqual(self.register_store.counts(), (1, 1))

    def test_profile_is_fixed_to_test_only(self) -> None:
        result = self.run_register()
        self.assertEqual(result.execution_profile, "TEST_ONLY")
        self.assertNotEqual(result.execution_profile, "PRODUCTION")


if __name__ == "__main__":
    unittest.main(verbosity=2)
