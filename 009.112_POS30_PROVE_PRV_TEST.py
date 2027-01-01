# FILE ID: 009.112
# CANONICAL FILE: 009.112_POS30_PROVE_PRV_TEST.py
# OWNER: Item 009 — item/009-semantic-tester
# PURPOSE: TEST_ONLY conformance tests for PROVE ID 008 at firing position 30.
# STATUS: TEST_ONLY; reservation is pending Item001 PR #216 merge; not a ratified test.
# AUTHORITY: Ratified MSSV V2.0.0 §§3, 4, 9, 13, 16.
# CREATED: 2026-12-31; Africa/Johannesburg.
# EXECUTION: python 009.112_POS30_PROVE_PRV_TEST.py
"""
TEST_ONLY tests for the local EvidenceAttestor candidate.
All data and signing material are synthetic. These tests do not qualify
production source authentication, asymmetric signatures, Merkle proofs or ARC.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import threading
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE_PATH = HERE / "007.39_POS30_PROVE_PRV.py"
spec = importlib.util.spec_from_file_location("prove_testonly_engine", ENGINE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Cannot load PROVE candidate at {ENGINE_PATH}")
prove = importlib.util.module_from_spec(spec)
import sys
sys.modules[spec.name] = prove
spec.loader.exec_module(prove)


class ProveTestOnlyConformance(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="prove-testonly-")
        self.root = Path(self.temp.name)
        self.engine = prove.EvidenceAttestor(
            self.root / "store",
            policy=prove.make_test_only_policy(),
            execution_profile="TEST_ONLY",
        )
        self.request = prove.build_test_request()

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_001_identity_is_engine_008_position_30_skill(self):
        self.assertEqual(prove.ENGINE_ID, "008")
        self.assertEqual(prove.POSITION, 30)
        self.assertEqual(prove.ENGINE_CLASS, "SKILL")
        self.assertEqual(prove.IMPLEMENTATION_CLASS, "EvidenceAttestor")

    def test_002_test_only_profile_is_mandatory(self):
        with self.assertRaises(prove.ProveError) as ctx:
            prove.EvidenceAttestor(self.root / "bad", execution_profile="PRODUCTION")
        self.assertEqual(ctx.exception.code, "APPROVAL_MISSING")

    def test_003_missing_artifact_hash_blocks_receipt(self):
        bad = prove.build_test_request(expected_source_hash="")
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "EVIDENCE_MISSING")

    def test_004_source_hash_is_recomputed_from_exact_bytes(self):
        bad = prove.build_test_request(expected_source_hash="0" * 64)
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "EVIDENCE_HASH_MISMATCH")

    def test_005_claim_hash_is_recomputed_from_exact_claim_bytes(self):
        bad = prove.build_test_request(claim_hash="0" * 64)
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "EVIDENCE_HASH_MISMATCH")

    def test_006_unknown_source_identity_fails_closed(self):
        bad = prove.build_test_request(source_identity="CALLER_ASSERTED_PUBLISHER")
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "AUTHORITY_UNRESOLVED")

    def test_007_unregistered_method_is_rejected(self):
        bad = prove.build_test_request(
            evidence_method_id="LLM_ENTAILMENT",
            evidence_method_version="1",
        )
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "EVIDENCE_METHOD_UNSUPPORTED")

    def test_008_exact_span_is_byte_checked_but_not_treated_as_truth(self):
        result = self.engine.attest(self.request)
        self.assertEqual(result["gate1_status"], "PASS_TEST_ONLY")
        self.assertEqual(result["semantic_result"], "INSUFFICIENT")
        self.assertEqual(result["receipt"]["method_observation"]["observation"], "EXACT_SPAN_PRESENT")
        self.assertFalse(result["promotion_eligible"])

    def test_009_exact_span_mismatch_does_not_fabricate_support(self):
        bad = prove.build_test_request(evidence_span_expected=b"some other text")
        result = self.engine.attest(bad)
        self.assertEqual(result["semantic_result"], "INSUFFICIENT")
        self.assertEqual(result["receipt"]["method_observation"]["observation"], "EXACT_SPAN_MISMATCH")

    def test_010_structured_field_is_narrow_and_returns_insufficient(self):
        raw = b'{"weather":"rain","date":"2026-12-30"}'
        bad = prove.build_test_request(
            source_artifact_bytes=raw,
            expected_source_hash=hashlib.sha256(raw).hexdigest(),
            evidence_method_id="STRUCTURED_FIELD",
            evidence_method_version="1.0.0-TEST",
            evidence_span_start=None,
            evidence_span_end=None,
            evidence_span_expected=None,
            structured_field_name="weather",
            structured_field_expected_json='"rain"',
            idempotency_key="TEST-STRUCTURED-FIELD-01",
        )
        result = self.engine.attest(bad)
        self.assertEqual(result["receipt"]["method_observation"]["observation"], "STRUCTURED_FIELD_MATCH")
        self.assertEqual(result["semantic_result"], "INSUFFICIENT")

    def test_011_invalid_utf8_bytes_are_preserved_without_replacement(self):
        raw = b"source\xffbytes"
        bad = prove.build_test_request(
            source_artifact_bytes=raw,
            expected_source_hash=hashlib.sha256(raw).hexdigest(),
            evidence_span_start=0,
            evidence_span_end=len(raw),
            evidence_span_expected=raw,
            idempotency_key="TEST-RAW-BYTES-INVALID-UTF8",
        )
        result = self.engine.attest(bad)
        stored = self.root / "store" / result["receipt"]["artifact_ref"]
        self.assertEqual(stored.read_bytes(), raw)
        self.assertEqual(result["receipt"]["encoding"], "NOT_ASSUMED_RAW_BYTES_PRESERVED")

    def test_012_receipt_and_artifact_survive_independent_readback(self):
        result = self.engine.attest(self.request)
        readback = self.engine.verify_receipt(result["receipt_id"])
        self.assertEqual(readback["receipt_hash"], result["receipt_hash"])
        self.assertEqual(readback["source_artifact_hash"], self.request.expected_source_hash)

    def test_013_receipt_is_signed_with_test_only_hmac_and_clearly_labelled(self):
        result = self.engine.attest(self.request)
        receipt = result["receipt"]
        self.assertEqual(receipt["signature_algorithm"], "HMAC-SHA256-TEST-ONLY")
        self.assertEqual(receipt["signature_policy_status"], "TEST_ONLY_HMAC_NOT_PRODUCTION_SIGNATURE")
        self.assertEqual(receipt["issuer_authentication_status"], "TEST_FIXTURE_ONLY_NOT_REAL_AUTHENTICATION")

    def test_014_signature_algorithm_tampering_is_detected(self):
        result = self.engine.attest(self.request)
        path = self.root / "store" / "receipts" / f'{result["receipt_id"]}.json'
        obj = json.loads(path.read_text(encoding="utf-8"))
        obj["signature_algorithm"] = "SHA256-UNAPPROVED"
        path.write_text(json.dumps(obj), encoding="utf-8")
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.verify_receipt(result["receipt_id"])
        self.assertEqual(ctx.exception.code, "EVIDENCE_SIGNATURE_INVALID")

    def test_015_authority_context_cannot_be_claimed_as_production(self):
        bad = prove.build_test_request(authority_context="OWNER_AUTHORISED_PRODUCTION")
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "APPROVAL_MISSING")

    def test_016_receipt_tampering_is_detected(self):
        result = self.engine.attest(self.request)
        path = self.root / "store" / "receipts" / f'{result["receipt_id"]}.json'
        obj = json.loads(path.read_text(encoding="utf-8"))
        obj["source_identity"] = "TAMPERED_SOURCE"
        path.write_text(json.dumps(obj), encoding="utf-8")
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.verify_receipt(result["receipt_id"])
        self.assertIn(ctx.exception.code, {"LOG_HASH_MISMATCH", "EVIDENCE_SIGNATURE_INVALID"})

    def test_017_artifact_storage_tampering_is_detected(self):
        result = self.engine.attest(self.request)
        path = self.root / "store" / result["receipt"]["artifact_ref"]
        path.write_bytes(b"tampered")
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.verify_receipt(result["receipt_id"])
        self.assertEqual(ctx.exception.code, "EVIDENCE_HASH_MISMATCH")

    def test_018_same_idempotency_key_and_same_request_returns_existing_receipt(self):
        first = self.engine.attest(self.request)
        second = self.engine.attest(self.request)
        self.assertEqual(first["receipt_id"], second["receipt_id"])
        self.assertEqual(second["result_status"], "IDEMPOTENT_READBACK_TEST_ONLY")

    def test_019_same_idempotency_key_with_changed_claim_is_rejected(self):
        self.engine.attest(self.request)
        changed_claim = b"A different exact claim."
        bad = prove.build_test_request(
            claim_representation=changed_claim,
            claim_hash=hashlib.sha256(changed_claim).hexdigest(),
            idempotency_key=self.request.idempotency_key,
        )
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "IDEMPOTENCY_CONFLICT")

    def test_020_locator_must_match_registered_test_source(self):
        bad = prove.build_test_request(canonical_locator="https://claimed.example")
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "AUTHORITY_UNRESOLVED")

    def test_021_invalid_mode_fails_closed(self):
        bad = prove.build_test_request(claim_mode=2)
        with self.assertRaises(prove.ProveError) as ctx:
            self.engine.attest(bad)
        self.assertEqual(ctx.exception.code, "STEP_PRECONDITION_FAILED")

    def test_022_arc_event_is_not_fabricated(self):
        result = self.engine.attest(self.request)
        self.assertIsNone(result["event_ref"])
        self.assertEqual(result["arc_integration_status"], "NOT_INTEGRATED")

    def test_023_claim_and_artifact_hashes_are_separate(self):
        result = self.engine.attest(self.request)
        self.assertNotEqual(
            result["receipt"]["claim_hash"],
            result["receipt"]["source_artifact_hash"],
        )
        self.assertTrue(result["receipt"]["claim_hash_basis"].endswith("_TEST_ONLY_NOT_CANONICAL_RECORD_SERIALIZATION"))

    def test_024_concurrent_same_request_returns_one_receipt_identity(self):
        results = []
        errors = []
        def invoke():
            try:
                results.append(self.engine.attest(self.request))
            except Exception as exc:  # captured for assertion in parent thread
                errors.append(exc)
        threads = [threading.Thread(target=invoke) for _ in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(errors, [])
        self.assertEqual(len({item["receipt_id"] for item in results}), 1)
        self.assertEqual(len(results), 8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
