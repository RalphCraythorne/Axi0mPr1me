from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).resolve().parents[1] / "007.28_POS19_CHANGE_CHG.py"
spec = importlib.util.spec_from_file_location("prime_change_candidate", MODULE_PATH)
change_module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(change_module)
RevisionController = change_module.RevisionController
ChangeError = change_module.ChangeError
FIELD_ORDER = change_module.FIELD_ORDER
canonical_record_bytes = change_module.canonical_record_bytes


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def record(sequence: int = 10, quantity: str = "5", mode: int = 0, cause="NONE") -> dict:
    return {
        "SEQUENCE": sequence,
        "LOCATION": "LOC-1",
        "MODE": mode,
        "SOURCE": "SUBJECT-1",
        "RELATION": "HAS-VALUE",
        "TARGET": "OBJECT-1",
        "QUANTITY": quantity,
        "RESULT": "candidate-result",
        "OBSERVATION": "UNOBSERVED",
        "CAUSE": cause,
    }


def registry_envelope() -> dict:
    registry = {
        "schema_id": "prime-change-kind-registry",
        "schema_version": "1.0.0",
        "registry_id": "CHANGE-KINDS",
        "registry_version": "1.0.0",
        "canonicalization_id": "PRIME-TEST-CJSON-v1",
        "entries": [{"entry_id": "CORRECTION", "enabled": True,
                     "allowed_changed_fields": ["QUANTITY"]}],
    }
    registry_bytes = json.dumps(registry, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    registry["content_digest"] = sha(registry_bytes)
    return registry


def refresh_registry_digest(registry: dict) -> None:
    registry.pop("content_digest", None)
    registry_bytes = json.dumps(registry, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    registry["content_digest"] = sha(registry_bytes)


def base_request() -> dict:
    parent = record(10, "5")
    candidate = record(11, "6")
    parent_bytes = canonical_record_bytes(parent)
    candidate_bytes = canonical_record_bytes(candidate)
    return {
        "ledger_id": "LEDGER-TEST-01",
        "change_id": "CHANGE-TEST-001",
        "idempotency_key": "idem-001",
        "change_kind_id": "CORRECTION",
        "parent_record": parent,
        "parent_canonical_bytes": parent_bytes,
        "parent_sha256": sha(parent_bytes),
        "candidate_record": candidate,
        "candidate_canonical_bytes": candidate_bytes,
        "candidate_sha256": sha(candidate_bytes),
        "change_kind_registry": registry_envelope(),
        "reason_code": "SOURCE_CORRECTION",
        "reason_text": "Correction based on newly reviewed source material.",
        "principal_id": "TEST-OPERATOR",
        "authorization_ref": "TEST-AUTH-REF-001",
        "created_at_utc": "2026-12-31T00:00:00Z",
    }


class ChangeTests(unittest.TestCase):
    def setUp(self):
        self.engine = RevisionController()

    def test_valid_revision_candidate_created(self):
        out = self.engine.execute(base_request())
        candidate = out["change_candidate"]
        self.assertEqual(out["slot_outcome"], "FIRED")
        self.assertEqual(candidate["engine"]["canonical_engine_id"], "005")
        self.assertEqual(candidate["engine"]["canonical_step_no"], 19)
        self.assertEqual(candidate["changed_fields"], ["QUANTITY"])
        self.assertEqual(candidate["candidate"]["sequence"], 11)

    def test_parent_is_preserved(self):
        req = base_request()
        before = bytes(req["parent_canonical_bytes"])
        self.engine.create_candidate(req)
        self.assertEqual(req["parent_canonical_bytes"], before)
        self.assertEqual(sha(req["parent_canonical_bytes"]), req["parent_sha256"])

    def test_candidate_is_a_distinct_ten_field_record(self):
        out = self.engine.create_candidate(base_request())
        record_out = out["change_candidate"]["candidate"]["record"]
        self.assertEqual(tuple(record_out.keys()), FIELD_ORDER)
        self.assertEqual(len(record_out), 10)

    def test_candidate_sequence_must_exceed_parent(self):
        req = base_request()
        req["candidate_record"]["SEQUENCE"] = 10
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_SEQUENCE_NOT_MONOTONIC")

    def test_mode_change_is_forbidden(self):
        req = base_request()
        req["candidate_record"]["MODE"] = 1
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_MODE_MUTATION_FORBIDDEN")

    def test_parent_hash_recomputed(self):
        req = base_request()
        req["parent_sha256"] = "0" * 64
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_PARENT_HASH_MISMATCH")

    def test_candidate_hash_recomputed(self):
        req = base_request()
        req["candidate_sha256"] = "0" * 64
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_CANDIDATE_HASH_MISMATCH")

    def test_record_field_order_is_exact(self):
        req = base_request()
        req["candidate_record"] = dict(reversed(list(req["candidate_record"].items())))
        req["candidate_canonical_bytes"] = b"{}"
        req["candidate_sha256"] = sha(b"{}")
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_FIELD_SET_INVALID")

    def test_extra_record_field_rejected(self):
        rec = record(1)
        rec["EXTRA"] = "not allowed"
        with self.assertRaises(ChangeError) as cm:
            canonical_record_bytes(rec)
        self.assertEqual(cm.exception.code, "CHANGE_FIELD_SET_INVALID")

    def test_non_earlier_cause_rejected(self):
        rec = record(10, cause=10)
        with self.assertRaises(ChangeError) as cm:
            canonical_record_bytes(rec)
        self.assertEqual(cm.exception.code, "CHANGE_CAUSE_NOT_EARLIER")

    def test_cause_change_requires_link_receipt_bound_to_candidate(self):
        req = base_request()
        req["parent_record"]["CAUSE"] = "NONE"
        req["candidate_record"]["CAUSE"] = 4
        req["change_kind_registry"]["entries"][0]["allowed_changed_fields"].append("CAUSE")
        refresh_registry_digest(req["change_kind_registry"])
        req["parent_canonical_bytes"] = canonical_record_bytes(req["parent_record"])
        req["parent_sha256"] = sha(req["parent_canonical_bytes"])
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_CAUSE_LINK_UNVERIFIED")

    def test_existing_non_none_cause_requires_receipt_bound_to_child_candidate(self):
        req = base_request()
        req["parent_record"]["CAUSE"] = 4
        req["candidate_record"]["CAUSE"] = 4
        req["change_kind_registry"]["entries"][0]["allowed_changed_fields"].append("CAUSE")
        refresh_registry_digest(req["change_kind_registry"])
        req["parent_canonical_bytes"] = canonical_record_bytes(req["parent_record"])
        req["parent_sha256"] = sha(req["parent_canonical_bytes"])
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_CAUSE_LINK_UNVERIFIED")

    def test_validly_bound_link_receipt_is_referenced_not_cryptographically_verified(self):
        req = base_request()
        req["parent_record"]["CAUSE"] = "NONE"
        req["candidate_record"]["CAUSE"] = 4
        req["parent_canonical_bytes"] = canonical_record_bytes(req["parent_record"])
        req["parent_sha256"] = sha(req["parent_canonical_bytes"])
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        req["change_kind_registry"]["entries"][0]["allowed_changed_fields"].append("CAUSE")
        refresh_registry_digest(req["change_kind_registry"])
        req["link_validation_receipt"] = {
            "receipt_ref": "LINK-RECEIPT-001", "result": "PASS",
            "candidate_sequence": 11, "candidate_sha256": req["candidate_sha256"],
            "cause_sequence": 4,
        }
        out = self.engine.create_candidate(req)["change_candidate"]
        self.assertTrue(out["cause_validation"]["receipt_binding_checked"])
        self.assertEqual(out["cause_validation"]["signature_verification"], "NOT_PERFORMED_BY_CHANGE")

    def test_wrong_candidate_hash_in_link_receipt_rejected(self):
        req = base_request()
        req["parent_record"]["CAUSE"] = "NONE"
        req["candidate_record"]["CAUSE"] = 4
        req["parent_canonical_bytes"] = canonical_record_bytes(req["parent_record"])
        req["parent_sha256"] = sha(req["parent_canonical_bytes"])
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        req["change_kind_registry"]["entries"][0]["allowed_changed_fields"].append("CAUSE")
        refresh_registry_digest(req["change_kind_registry"])
        req["link_validation_receipt"] = {
            "receipt_ref": "LINK-RECEIPT-001", "result": "PASS",
            "candidate_sequence": 11, "candidate_sha256": "0" * 64,
            "cause_sequence": 4,
        }
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_CAUSE_LINK_UNVERIFIED")

    def test_unapproved_field_change_rejected(self):
        req = base_request()
        req["candidate_record"]["RESULT"] = "changed result"
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_FIELD_SCOPE_INVALID")

    def test_registry_digest_is_recomputed(self):
        req = base_request()
        req["change_kind_registry"]["content_digest"] = "0" * 64
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_KIND_REGISTRY_DIGEST_MISMATCH")

    def test_unknown_change_kind_rejected(self):
        req = base_request()
        req["change_kind_id"] = "UNKNOWN"
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_KIND_UNKNOWN")

    def test_registry_cannot_allow_sequence_or_mode_changes(self):
        req = base_request()
        req["change_kind_registry"]["entries"][0]["allowed_changed_fields"].append("MODE")
        refresh_registry_digest(req["change_kind_registry"])
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_KIND_REGISTRY_UNPINNED")

    def test_authority_reference_is_required(self):
        req = base_request()
        req["authorization_ref"] = " "
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_INPUT_INVALID")

    def test_engine_does_not_claim_authority_persistence_or_truth(self):
        out = self.engine.create_candidate(base_request())["change_candidate"]
        preservation = out["preservation"]
        self.assertEqual(preservation["authorization_verification"], "NOT_PERFORMED")
        self.assertEqual(preservation["ledger_persistence"], "NOT_PERFORMED")
        self.assertEqual(preservation["truth_assessment"], "NOT_PERFORMED")

    def test_no_effect_revision_rejected(self):
        req = base_request()
        req["candidate_record"] = record(11, quantity="5")
        req["candidate_canonical_bytes"] = canonical_record_bytes(req["candidate_record"])
        req["candidate_sha256"] = sha(req["candidate_canonical_bytes"])
        with self.assertRaises(ChangeError) as cm:
            self.engine.create_candidate(req)
        self.assertEqual(cm.exception.code, "CHANGE_NO_EFFECT")

    def test_same_request_is_deterministic(self):
        req = base_request()
        first = self.engine.create_candidate(req)
        second = self.engine.create_candidate(req)
        self.assertEqual(first["change_candidate_sha256"], second["change_candidate_sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
