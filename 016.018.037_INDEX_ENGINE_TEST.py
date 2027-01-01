"""Package-local unittest suite for PRIME Engine 018 INDEX."""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).with_name("016.018.037_INDEX_ENGINE.py")
SPEC = importlib.util.spec_from_file_location("prime_index_018_candidate", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Could not load INDEX implementation")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

DerivedIndex = MODULE.DerivedIndex
InvalidEvent = MODULE.InvalidEvent
IndexIntegrityError = MODULE.IndexIntegrityError
StaleSnapshot = MODULE.StaleSnapshot
merkle_root = MODULE.merkle_root
canonical_json = MODULE.canonical_json


def event(event_id, sequence, engine_id="018", event_type="ENGINE_EVENT", **extra):
    row = {
        "event_id": event_id,
        "sequence": sequence,
        "engine_id": engine_id,
        "event_type": event_type,
    }
    row.update(extra)
    return row


def write_log(path: Path, rows) -> bytes:
    raw = b"".join(canonical_json(row) + b"\n" for row in rows)
    path.write_bytes(raw)
    return raw


class IndexIdentityTests(unittest.TestCase):
    def test_001_canonical_identity(self):
        self.assertEqual(MODULE.ENGINE_ID, "018")
        self.assertEqual(MODULE.ENGINE_NAME, "INDEX")
        self.assertEqual(MODULE.FIRING_POSITION, "037")
        self.assertEqual(MODULE.ENGINE_CLASS, "ORC")
        self.assertEqual(MODULE.IMPLEMENTATION_CLASS, "DerivedIndex")
        self.assertEqual(MODULE.PROFILE, "TEST_ONLY")

    def test_002_position_is_not_engine_id(self):
        self.assertEqual(MODULE._STEP_BY_ID["018"], 37)
        self.assertNotEqual(int(MODULE.ENGINE_ID), int(MODULE.FIRING_POSITION))

    def test_003_valid_optional_engine_position_binding(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "events.jsonl"
            idx = Path(td) / "index.json"
            write_log(src, [event("e1", 1, canonical_step_no=37, canonical_name="INDEX")])
            result = DerivedIndex(src, idx).rebuild()
            self.assertEqual(result.event_count, 1)

    def test_004_reject_wrong_position_binding(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "events.jsonl"
            write_log(src, [event("e1", 1, canonical_step_no=18)])
            with self.assertRaises(InvalidEvent):
                MODULE.read_event_log(src)


class BuildAndLookupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "engine-events.jsonl"
        self.index = self.root / "derived-index.json"
        self.rows = [
            event("evt-001", 1, "001", "RECEIVE_ACCEPTED", run_id="run-A", record_id="rec-1"),
            event("evt-002", 2, "018", "INDEX_REQUESTED", run_id="run-A", record_id="rec-1", canonical_step_no=37, canonical_name="INDEX"),
            event("evt-003", 3, "038", "LEDGER_APPENDED", run_id="run-A", record_id="rec-1", source_ref="sha256:abc"),
            event("evt-004", 4, "018", "INDEX_COMPLETED", run_id="run-B", record_id="rec-2", target_ref="idx-2", canonical_step_no=37),
        ]
        self.raw = write_log(self.source, self.rows)
        self.engine = DerivedIndex(self.source, self.index)

    def tearDown(self):
        self.temp.cleanup()

    def test_005_rebuild_returns_bound_hashes(self):
        result = self.engine.rebuild()
        self.assertEqual(result.status, "BUILT_TEST_ONLY")
        self.assertEqual(result.source_sha256, MODULE.sha256_hex(self.raw))
        self.assertEqual(result.event_count, 4)
        self.assertTrue(self.index.is_file())

    def test_006_verify_independently_rebuilds_projection(self):
        self.engine.rebuild()
        result = self.engine.verify()
        self.assertEqual(result["status"], "VERIFIED_TEST_ONLY")
        self.assertEqual(result["canonical_engine_id"], "018")
        self.assertEqual(result["canonical_step_no"], "037")
        self.assertEqual(result["event_count"], 4)

    def test_007_lookup_by_engine_id(self):
        self.engine.rebuild()
        found = self.engine.lookup("engine_id", "018")
        self.assertEqual([x["event_id"] for x in found], ["evt-002", "evt-004"])

    def test_008_lookup_by_event_type(self):
        self.engine.rebuild()
        found = self.engine.lookup("event_type", "INDEX_COMPLETED")
        self.assertEqual([x["event_id"] for x in found], ["evt-004"])

    def test_009_lookup_by_optional_field(self):
        self.engine.rebuild()
        found = self.engine.lookup("run_id", "run-A")
        self.assertEqual([x["event_id"] for x in found], ["evt-001", "evt-002", "evt-003"])

    def test_010_unknown_lookup_category_rejected(self):
        self.engine.rebuild()
        with self.assertRaises(ValueError):
            self.engine.lookup("arbitrary", "x")

    def test_011_lookup_requires_string_arguments(self):
        self.engine.rebuild()
        with self.assertRaises(TypeError):
            self.engine.lookup("engine_id", 18)

    def test_012_source_log_is_not_modified(self):
        before = self.source.read_bytes()
        self.engine.rebuild()
        self.assertEqual(self.source.read_bytes(), before)

    def test_013_source_line_and_byte_offsets(self):
        self.engine.rebuild()
        envelope = json.loads(self.index.read_text(encoding="utf-8"))
        locations = envelope["document"]["source_locations"]
        self.assertEqual([x["line_number"] for x in locations], [1, 2, 3, 4])
        self.assertEqual(locations[0]["byte_offset"], 0)
        self.assertEqual(locations[-1]["byte_offset"] + locations[-1]["byte_length"], len(self.raw))

    def test_014_rebuild_is_byte_deterministic(self):
        self.engine.rebuild()
        first = self.index.read_bytes()
        other = DerivedIndex(self.source, self.root / "other-index.json")
        other.rebuild()
        self.assertEqual(first, other.index_path.read_bytes())

    def test_015_rebuild_is_idempotent(self):
        first = self.engine.rebuild()
        second = self.engine.rebuild()
        self.assertEqual(first.index_sha256, second.index_sha256)
        self.assertEqual(first.generation, second.generation)

    def test_016_generation_binds_source_and_merkle_root(self):
        self.engine.rebuild()
        doc = json.loads(self.index.read_text(encoding="utf-8"))["document"]
        expected = MODULE.sha256_hex(canonical_json({
            "schema_id": MODULE.SCHEMA_ID,
            "schema_version": MODULE.SCHEMA_VERSION,
            "source_sha256": doc["source_snapshot"]["sha256"],
            "event_count": doc["source_snapshot"]["event_count"],
            "merkle_root": doc["merkle"]["root"],
        }))
        self.assertEqual(doc["generation"], expected)

    def test_017_source_change_makes_index_stale(self):
        self.engine.rebuild()
        with self.source.open("ab") as handle:
            handle.write(canonical_json(event("evt-005", 5, "018", "LATER")) + b"\n")
        with self.assertRaises(StaleSnapshot):
            self.engine.verify()

    def test_018_index_tamper_detected(self):
        self.engine.rebuild()
        envelope = json.loads(self.index.read_text(encoding="utf-8"))
        envelope["document"]["postings"]["engine_id"]["018"].clear()
        self.index.write_text(json.dumps(envelope), encoding="utf-8")
        with self.assertRaises(IndexIntegrityError):
            self.engine.verify()

    def test_019_index_document_digest_tamper_detected(self):
        self.engine.rebuild()
        envelope = json.loads(self.index.read_text(encoding="utf-8"))
        envelope["document_sha256"] = "0" * 64
        self.index.write_text(json.dumps(envelope), encoding="utf-8")
        with self.assertRaises(IndexIntegrityError):
            self.engine.verify()

    def test_020_failed_rebuild_does_not_replace_previous_index(self):
        self.engine.rebuild()
        before = self.index.read_bytes()
        self.source.write_bytes(b'{"event_id":"bad"}\n')
        with self.assertRaises(InvalidEvent):
            self.engine.rebuild()
        self.assertEqual(self.index.read_bytes(), before)

    def test_021_source_and_index_paths_must_differ(self):
        with self.assertRaises(ValueError):
            DerivedIndex(self.source, self.source)

    def test_022_index_envelope_has_only_document_and_digest(self):
        self.engine.rebuild()
        envelope = json.loads(self.index.read_text(encoding="utf-8"))
        self.assertEqual(set(envelope), {"document", "document_sha256"})

    def test_023_lock_file_created_separately(self):
        self.engine.rebuild()
        self.assertTrue(self.engine.lock_path.is_file())
        self.assertNotEqual(self.engine.lock_path, self.source)


class InputValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "events.jsonl"

    def tearDown(self):
        self.temp.cleanup()

    def assert_invalid(self, payload: bytes):
        self.source.write_bytes(payload)
        with self.assertRaises(InvalidEvent):
            MODULE.read_event_log(self.source)

    def test_024_empty_log_is_valid_empty_projection(self):
        self.source.write_bytes(b"")
        events, raw, locations = MODULE.read_event_log(self.source)
        self.assertEqual(events, [])
        self.assertEqual(raw, b"")
        self.assertEqual(locations, [])

    def test_025_missing_required_field_rejected(self):
        self.assert_invalid(b'{"event_id":"e1","sequence":1}\n')

    def test_026_non_object_event_rejected(self):
        self.assert_invalid(b'[]\n')

    def test_027_duplicate_event_id_rejected(self):
        self.assert_invalid(
            canonical_json(event("e1", 1)) + b"\n" +
            canonical_json(event("e1", 2)) + b"\n"
        )

    def test_028_non_monotonic_sequence_rejected(self):
        self.assert_invalid(
            canonical_json(event("e1", 2)) + b"\n" +
            canonical_json(event("e2", 2)) + b"\n"
        )

    def test_029_boolean_sequence_rejected(self):
        self.assert_invalid(b'{"event_id":"e1","sequence":true,"engine_id":"018","event_type":"X"}\n')

    def test_030_negative_sequence_rejected(self):
        self.assert_invalid(canonical_json(event("e1", -1)) + b"\n")

    def test_031_unknown_engine_id_rejected(self):
        self.assert_invalid(canonical_json(event("e1", 1, "999")) + b"\n")

    def test_032_integer_engine_id_rejected(self):
        self.assert_invalid(b'{"event_id":"e1","sequence":1,"engine_id":18,"event_type":"X"}\n')

    def test_033_blank_line_rejected(self):
        self.assert_invalid(canonical_json(event("e1", 1)) + b"\n\n")

    def test_034_missing_final_newline_rejected(self):
        self.assert_invalid(canonical_json(event("e1", 1)))

    def test_035_invalid_utf8_rejected(self):
        self.assert_invalid(b'{"event_id":"e1","sequence":1,"engine_id":"018","event_type":"X","x":"\xff"}\n')

    def test_036_duplicate_json_key_rejected(self):
        self.assert_invalid(b'{"event_id":"e1","event_id":"e2","sequence":1,"engine_id":"018","event_type":"X"}\n')

    def test_037_float_rejected(self):
        self.assert_invalid(b'{"event_id":"e1","sequence":1,"engine_id":"018","event_type":"X","value":1.5}\n')

    def test_038_wrong_canonical_name_rejected(self):
        self.assert_invalid(canonical_json(event("e1", 1, canonical_name="GROUP")) + b"\n")

    def test_039_indexed_field_type_rejected(self):
        self.assert_invalid(canonical_json(event("e1", 1, run_id=123)) + b"\n")

    def test_040_merkle_empty_root_is_stable(self):
        self.assertEqual(merkle_root([]), MODULE.sha256_hex(b""))

    def test_041_merkle_root_is_deterministic(self):
        leaves = [MODULE.sha256_hex(x.encode()) for x in ("a", "b", "c")]
        self.assertEqual(merkle_root(leaves), merkle_root(leaves))

    def test_042_merkle_root_changes_when_leaf_changes(self):
        a = [MODULE.sha256_hex(b"a"), MODULE.sha256_hex(b"b")]
        b = [MODULE.sha256_hex(b"a"), MODULE.sha256_hex(b"c")]
        self.assertNotEqual(merkle_root(a), merkle_root(b))


class CliTests(unittest.TestCase):
    def test_043_cli_build_and_verify(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "events.jsonl"
            index = root / "index.json"
            write_log(source, [event("cli-1", 1)])
            build = subprocess.run(
                [sys.executable, str(SOURCE), "build", "--source", str(source), "--index", str(index)],
                capture_output=True, text=True, timeout=15,
            )
            self.assertEqual(build.returncode, 0, build.stderr)
            self.assertEqual(json.loads(build.stdout)["status"], "BUILT_TEST_ONLY")
            verify = subprocess.run(
                [sys.executable, str(SOURCE), "verify", "--source", str(source), "--index", str(index)],
                capture_output=True, text=True, timeout=15,
            )
            self.assertEqual(verify.returncode, 0, verify.stderr)
            self.assertEqual(json.loads(verify.stdout)["status"], "VERIFIED_TEST_ONLY")

    def test_044_cli_rejects_invalid_source_with_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "bad.jsonl"
            index = root / "index.json"
            source.write_bytes(b"not-json\n")
            proc = subprocess.run(
                [sys.executable, str(SOURCE), "build", "--source", str(source), "--index", str(index)],
                capture_output=True, text=True, timeout=15,
            )
            self.assertEqual(proc.returncode, 2)
            self.assertIn("INDEX_ERROR", proc.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
