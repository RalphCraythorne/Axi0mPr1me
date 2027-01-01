"""TEST_ONLY conformance candidate tests for 007.13_POS04_SPLIT_SPL.py.

Run directly with Python 3.11+: python 009.86_POS04_SPLIT_SPL_TEST.py
or with pytest: python -m pytest -q 009.86_POS04_SPLIT_SPL_TEST.py
"""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path
import sys
import unittest

MODULE_PATH = Path(__file__).with_name("007.13_POS04_SPLIT_SPL.py")
_spec = importlib.util.spec_from_file_location("prime_split_004_testonly", MODULE_PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"Cannot load implementation: {MODULE_PATH}")
_module = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _module
_spec.loader.exec_module(_module)

CANONICAL_ENGINE_ID = _module.CANONICAL_ENGINE_ID
CANONICAL_STEP_NO = _module.CANONICAL_STEP_NO
ENGINE_CLASS = _module.ENGINE_CLASS
SplitContractError = _module.SplitContractError
SplitEngine = _module.SplitEngine
SplitProfile = _module.SplitProfile
SplitRequest = _module.SplitRequest


def make_profile(**overrides):
    values = dict(
        profile_id="TESTONLY-UTF8-LF-LINE-DELIMITER",
        version="1.0.0",
        grammar_id="TESTONLY-LF-BOUNDARY",
        grammar_version="1.0.0",
        media_type="text/plain",
        encoding="utf-8",
        boundary_mode="DELIMITER",
        approved=True,
        approval_ref="TESTONLY:SYNTHETIC-APPROVAL",
        delimiter=b"\n",
        allow_empty_input=False,
        max_input_bytes=1024 * 1024,
    )
    values.update(overrides)
    return SplitProfile(**values)


def make_request(parent=b"claim one\nclaim two", profile=None, **overrides):
    if profile is None:
        profile = make_profile()
    values = dict(
        arc_run_id="ARC-TEST-0001",
        input_id="INPUT-TEST-0001",
        parent_artifact_id="CONVERT-PARENT-0001",
        parent_bytes=parent,
        parent_sha256=hashlib.sha256(parent).hexdigest(),
        parent_byte_length=len(parent),
        raw_artifact_id="RECEIVE-RAW-0001",
        raw_sha256="a" * 64,
        conversion_ref="CONVERT-RECEIPT-0001",
        media_type=profile.media_type,
        encoding=profile.encoding,
        profile=profile,
        ruleset_id="TESTONLY-RULESET",
        ruleset_version="1.0.0",
        execution_profile="TEST_ONLY",
        authority_context="TESTONLY-SYNTHETIC-AUTHORITY",
        run_binding={
            "canonical_engine_id": 4,
            "canonical_step_no": 4,
            "class": "SPINE",
            "implementation_version": _module.IMPLEMENTATION_VERSION,
        },
        idempotency_key="IDEMPOTENCY-TEST-0001",
    )
    values.update(overrides)
    return SplitRequest(**values)


class TestSplitIdentityAndPreconditions(unittest.TestCase):
    def setUp(self):
        self.engine = SplitEngine()

    def test_001_canonical_identity(self):
        self.assertEqual(CANONICAL_ENGINE_ID, 4)
        self.assertEqual(CANONICAL_STEP_NO, 4)
        self.assertEqual(ENGINE_CLASS, "SPINE")

    def test_002_wrong_engine_id_fails_closed(self):
        req = make_request(run_binding={"canonical_engine_id": 3, "canonical_step_no": 4, "class": "SPINE", "implementation_version": "x"})
        with self.assertRaises(SplitContractError) as cm:
            self.engine.split(req)
        self.assertEqual(cm.exception.code, "ENGINE_ID_MISMATCH")

    def test_003_wrong_position_fails_closed(self):
        req = make_request(run_binding={"canonical_engine_id": 4, "canonical_step_no": 5, "class": "SPINE", "implementation_version": "x"})
        with self.assertRaises(SplitContractError) as cm:
            self.engine.split(req)
        self.assertEqual(cm.exception.code, "STEP_OUT_OF_ORDER")

    def test_004_wrong_class_fails_closed(self):
        req = make_request(run_binding={"canonical_engine_id": 4, "canonical_step_no": 4, "class": "SKILL", "implementation_version": "x"})
        with self.assertRaises(SplitContractError):
            self.engine.split(req)

    def test_005_unpinned_implementation_fails_closed(self):
        req = make_request(run_binding={"canonical_engine_id": 4, "canonical_step_no": 4, "class": "SPINE", "implementation_version": ""})
        with self.assertRaises(SplitContractError) as cm:
            self.engine.split(req)
        self.assertEqual(cm.exception.code, "ENGINE_VERSION_UNPINNED")

    def test_006_parent_hash_mismatch_fails_closed(self):
        req = make_request(parent_sha256="b" * 64)
        with self.assertRaises(SplitContractError) as cm:
            self.engine.split(req)
        self.assertEqual(cm.exception.code, "ENGINE_CONTRACT_VIOLATION")

    def test_007_parent_length_mismatch_fails_closed(self):
        req = make_request(parent_byte_length=999)
        with self.assertRaises(SplitContractError):
            self.engine.split(req)

    def test_008_unapproved_profile_fails_closed(self):
        profile = make_profile(approved=False)
        with self.assertRaises(SplitContractError):
            self.engine.split(make_request(profile=profile))

    def test_009_media_type_mismatch_fails_closed(self):
        req = make_request(media_type="application/json")
        with self.assertRaises(SplitContractError):
            self.engine.split(req)

    def test_010_unpinned_delimiter_fails_closed(self):
        profile = make_profile(delimiter=None)
        with self.assertRaises(SplitContractError):
            self.engine.split(make_request(profile=profile))

    def test_011_production_profile_rejected(self):
        req = make_request(execution_profile="PRODUCTION")
        with self.assertRaises(SplitContractError):
            self.engine.split(req)

    def test_012_input_size_limit(self):
        profile = make_profile(max_input_bytes=4)
        req = make_request(parent=b"too long", profile=profile)
        with self.assertRaises(SplitContractError):
            self.engine.split(req)


class TestSplitByteCoverage(unittest.TestCase):
    def setUp(self):
        self.engine = SplitEngine()

    def assert_exact_coverage(self, parent, result):
        self.assertTrue(result.byte_for_byte_match)
        rebuilt = self.engine.reconstruct(list(result.segments))
        self.assertEqual(rebuilt, parent)
        self.assertEqual(hashlib.sha256(rebuilt).hexdigest(), result.reconstructed_sha256)
        self.assertEqual(result.parent_byte_length, len(parent))
        cursor = 0
        for expected_ordinal, seg in enumerate(result.segments):
            self.assertEqual(seg.segment_ordinal, expected_ordinal)
            self.assertEqual(seg.start_byte, cursor)
            self.assertGreaterEqual(seg.end_byte, seg.start_byte)
            self.assertLessEqual(seg.end_byte, len(parent))
            piece = parent[seg.start_byte:seg.end_byte]
            self.assertEqual(piece, __import__("base64").b64decode(seg.content_b64))
            self.assertEqual(hashlib.sha256(piece).hexdigest(), seg.sha256)
            cursor = seg.end_byte
        self.assertEqual(cursor, len(parent))

    def test_013_atomic_pass_through_is_one_part(self):
        parent = b"one atomic claim"
        profile = make_profile(boundary_mode="ATOMIC", delimiter=None)
        result = self.engine.split(make_request(parent=parent, profile=profile))
        self.assertEqual(result.status, "RESOLVED")
        self.assertEqual(len(result.segments), 1)
        self.assertEqual(result.segments[0].kind, "PART")
        self.assertEqual(self.engine.reconstruct(list(result.segments)), parent)

    def test_014_delimiter_split_preserves_delimiter(self):
        parent = b"claim one\nclaim two"
        result = self.engine.split(make_request(parent=parent))
        self.assertEqual([s.kind for s in result.segments], ["PART", "PRESERVED", "PART"])
        self.assertEqual([s.part_ordinal for s in result.segments if s.kind == "PART"], [1, 2])
        self.assert_exact_coverage(parent, result)

    def test_015_leading_trailing_repeated_delimiters_preserved(self):
        parent = b"\nfirst\n\nsecond\n"
        result = self.engine.split(make_request(parent=parent))
        self.assert_exact_coverage(parent, result)
        self.assertEqual(sum(s.kind == "PART" for s in result.segments), 2)
        self.assertEqual(sum(s.kind == "PRESERVED" for s in result.segments), 4)

    def test_016_punctuation_is_not_removed(self):
        parent = b"What? This is a claim.\nAnd another!"
        result = self.engine.split(make_request(parent=parent))
        parts = [__import__("base64").b64decode(s.content_b64) for s in result.segments if s.kind == "PART"]
        self.assertEqual(parts, [b"What? This is a claim.", b"And another!"])
        self.assert_exact_coverage(parent, result)

    def test_017_crlf_line_endings_are_preserved(self):
        parent = b"one\r\ntwo\r\n"
        profile = make_profile(delimiter=b"\r\n")
        result = self.engine.split(make_request(parent=parent, profile=profile))
        self.assert_exact_coverage(parent, result)
        preserved = b"".join(__import__("base64").b64decode(s.content_b64) for s in result.segments if s.kind == "PRESERVED")
        self.assertEqual(preserved, b"\r\n\r\n")

    def test_018_utf8_multibyte_and_combining_marks_are_unchanged(self):
        parent = "café\nnaïve e\u0301".encode("utf-8")
        result = self.engine.split(make_request(parent=parent))
        self.assert_exact_coverage(parent, result)
        self.assertEqual(self.engine.reconstruct(list(result.segments)).decode("utf-8"), "café\nnaïve e\u0301")

    def test_019_invalid_utf8_is_held_without_replacement(self):
        parent = b"valid\xffinvalid\nbytes"
        result = self.engine.split(make_request(parent=parent))
        self.assertEqual(result.status, "HELD")
        self.assertEqual(result.hold_reason, "INVALID_UTF8_PRESERVED_AS_ORIGINAL_BYTES")
        self.assertEqual(len(result.segments), 1)
        self.assertEqual(result.segments[0].kind, "PRESERVED")
        self.assert_exact_coverage(parent, result)

    def test_020_explicit_hold_profile_does_not_emit_part(self):
        parent = b"unresolved boundary material"
        profile = make_profile(boundary_mode="HOLD", delimiter=None)
        result = self.engine.split(make_request(parent=parent, profile=profile))
        self.assertEqual(result.status, "HELD")
        self.assertTrue(all(s.kind == "PRESERVED" for s in result.segments))
        self.assert_exact_coverage(parent, result)

    def test_021_empty_parent_requires_explicit_profile(self):
        profile = make_profile(boundary_mode="ATOMIC", delimiter=None, allow_empty_input=True)
        result = self.engine.split(make_request(parent=b"", profile=profile))
        self.assertEqual(result.status, "RESOLVED")
        self.assertEqual(len(result.segments), 1)
        self.assertEqual(result.segments[0].kind, "PART")
        self.assert_exact_coverage(b"", result)

    def test_022_empty_parent_without_profile_rule_rejected(self):
        profile = make_profile(boundary_mode="ATOMIC", delimiter=None, allow_empty_input=False)
        with self.assertRaises(SplitContractError):
            self.engine.split(make_request(parent=b"", profile=profile))

    def test_023_binary_structural_profile_is_explicit(self):
        parent = b"field1\x00field2\x00field3"
        profile = make_profile(
            profile_id="TESTONLY-BINARY-NUL",
            grammar_id="TESTONLY-NUL-DELIMITER",
            media_type="application/octet-stream",
            encoding=None,
            delimiter=b"\x00",
        )
        result = self.engine.split(make_request(parent=parent, profile=profile))
        self.assertEqual(result.status, "RESOLVED")
        self.assert_exact_coverage(parent, result)

    def test_024_no_delimiter_means_one_part_under_explicit_profile(self):
        parent = b"single atomic under this test profile"
        result = self.engine.split(make_request(parent=parent))
        self.assertEqual(len([s for s in result.segments if s.kind == "PART"]), 1)
        self.assert_exact_coverage(parent, result)

    def test_025_parent_bytes_are_not_mutated(self):
        parent = b"keep exact\nbytes"
        before = bytes(parent)
        self.engine.split(make_request(parent=parent))
        self.assertEqual(parent, before)


class TestSplitReplayAndEnvelope(unittest.TestCase):
    def test_026_same_request_replays_same_result(self):
        engine = SplitEngine()
        req = make_request()
        first = engine.split(req)
        second = engine.split(req)
        self.assertIs(first, second)
        self.assertEqual(first.result_hash, second.result_hash)

    def test_027_same_key_changed_parent_conflicts(self):
        engine = SplitEngine()
        engine.split(make_request())
        changed = make_request(parent=b"changed parent")
        with self.assertRaises(SplitContractError) as cm:
            engine.split(changed)
        self.assertEqual(cm.exception.code, "IDEMPOTENCY_CONFLICT")

    def test_028_changed_profile_version_is_distinct_result(self):
        engine = SplitEngine()
        req1 = make_request()
        first = engine.split(req1)
        profile2 = make_profile(version="2.0.0")
        req2 = make_request(profile=profile2)
        second = engine.split(req2)
        self.assertNotEqual(first.manifest_hash, second.manifest_hash)
        self.assertEqual(first.profile_version, "1.0.0")
        self.assertEqual(second.profile_version, "2.0.0")

    def test_029_ten_field_record_is_not_extended(self):
        result = SplitEngine().split(make_request())
        self.assertEqual(
            _module.TEN_FIELD_RECORD_FIELDS,
            ("SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE"),
        )
        envelope = result.to_dict()
        for field in _module.TEN_FIELD_RECORD_FIELDS:
            self.assertNotIn(field, envelope)

    def test_030_external_lineage_references_are_carried(self):
        result = SplitEngine().split(make_request())
        self.assertEqual(result.raw_artifact_id, "RECEIVE-RAW-0001")
        self.assertEqual(result.conversion_ref, "CONVERT-RECEIPT-0001")
        self.assertEqual(result.arc_run_id, "ARC-TEST-0001")
        self.assertIn("RAW_ARTIFACT_AND_CONVERT_RECEIPT_REFERENCES_CARRIED_NOT_EXTERNALLY_VERIFIED", result.evidence_limits)

    def test_031_manifest_hash_and_result_hash_are_deterministic(self):
        first = SplitEngine().split(make_request())
        second = SplitEngine().split(make_request())
        self.assertEqual(first.manifest_hash, second.manifest_hash)
        self.assertEqual(first.request_hash, second.request_hash)
        self.assertEqual(first.result_hash, second.result_hash)

    def test_032_held_result_is_not_misrepresented_as_part(self):
        parent = b"uncertain\xffboundary"
        result = SplitEngine().split(make_request(parent=parent))
        self.assertEqual(result.status, "HELD")
        self.assertFalse(any(s.kind == "PART" for s in result.segments))

    def test_033_result_records_one_canonical_engine_position(self):
        result = SplitEngine().split(make_request())
        self.assertEqual(result.canonical_engine_id, 4)
        self.assertEqual(result.canonical_step_no, 4)
        self.assertEqual(result.engine_class, "SPINE")

    def test_034_execution_timestamp_is_outside_result_hash_inputs(self):
        first = SplitEngine().split(make_request())
        second = SplitEngine().split(make_request())
        self.assertEqual(first.result_hash, second.result_hash)


if __name__ == "__main__":
    unittest.main(verbosity=2)
