"""Local TEST_ONLY checks for canonical Engine 007 LINK at position 18.

This package-local suite is not an Item 009-allocated conformance test and
cannot establish signature trust, causal sufficiency, ARC integration or
production qualification.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
IMPL = HERE.parent / "007_PRIME_RUNTIME_CORE" / "007.27_POS18_LINK_LNK.py"
spec = importlib.util.spec_from_file_location("prime_link_007_testonly", IMPL)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Cannot load LINK implementation: {IMPL}")
linkmod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = linkmod
spec.loader.exec_module(linkmod)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def record(sequence: int = 8, cause="NONE") -> dict:
    return {
        "SEQUENCE": sequence,
        "LOCATION": "TEST:LOCAL",
        "MODE": 0,
        "SOURCE": "rain",
        "RELATION": "preceded-by",
        "TARGET": "wet-ground",
        "QUANTITY": "UNSPECIFIED",
        "RESULT": "ground is wet",
        "OBSERVATION": "UNOBSERVED",
        "CAUSE": cause,
    }


def target_record(sequence: int = 7) -> dict:
    return {
        "SEQUENCE": sequence,
        "LOCATION": "TEST:LOCAL",
        "MODE": 0,
        "SOURCE": "cloud",
        "RELATION": "produced",
        "TARGET": "rain",
        "QUANTITY": "UNSPECIFIED",
        "RESULT": "rain occurred",
        "OBSERVATION": "UNOBSERVED",
        "CAUSE": "NONE",
    }


def make_registry():
    entries = [
        {"entry_id": "DEPENDS_ON", "target_kind": "RECORD", "direction": "SOURCE_TO_TARGET", "relationship_semantics": "requires", "relation_class": "DEPENDENCY", "enabled": True},
        {"entry_id": "CAUSES", "target_kind": "RECORD", "direction": "SOURCE_TO_TARGET", "relationship_semantics": "causal-predecessor", "relation_class": "CAUSAL_PREDECESSOR", "enabled": True},
        {"entry_id": "EVIDENCE_FOR", "target_kind": "EVIDENCE_RECEIPT", "direction": "SOURCE_TO_TARGET", "relationship_semantics": "supported-by-evidence", "relation_class": "EVIDENCE", "enabled": True},
        {"entry_id": "FROM_SOURCE", "target_kind": "SOURCE_ARTIFACT", "direction": "SOURCE_TO_TARGET", "relationship_semantics": "derived-from", "relation_class": "PROVENANCE", "enabled": True},
        {"entry_id": "RELATED_TO", "target_kind": "ANY", "direction": "SOURCE_TO_TARGET", "relationship_semantics": "related-to", "relation_class": "GENERAL", "enabled": True},
    ]
    reg = {
        "schema_id": "PRIME-LINK-KIND-REGISTRY-TEST",
        "schema_version": "1.0.0-test",
        "registry_id": "LINK-KINDS-TEST",
        "registry_version": "1-test",
        "entries": entries,
        "content_digest": "0" * 64,
    }
    reg["content_digest"] = linkmod._registry_digest(reg)
    return reg


def make_target_record(sequence=7, ledger="LEDGER-TEST"):
    rec = target_record(sequence)
    raw = linkmod.canonical_test_record_bytes(rec)
    return {
        "target_id": f"REC-{sequence}",
        "target_kind": "RECORD",
        "ledger_id": ledger,
        "canonical_bytes": raw,
        "record_sequence": sequence,
    }


def make_link(source, registry, target, *, link_id="LINK-1", entry_id="DEPENDS_ON", relation=None):
    entry = next(item for item in registry["entries"] if item["entry_id"] == entry_id)
    return {
        "link_id": link_id,
        "ledger_id": "LEDGER-TEST",
        "source_record_sequence": source["SEQUENCE"],
        "source_record_sha256": sha(linkmod.canonical_test_record_bytes(source)),
        "target_kind": target["target_kind"],
        "target_id": target["target_id"],
        "target_sha256": sha(target["canonical_bytes"]),
        "link_kind_id": entry_id,
        "direction": entry["direction"],
        "relationship_semantics": entry["relationship_semantics"] if relation is None else relation,
        "creator_principal_id": "PRINCIPAL-TEST-1",
        "created_at_utc": "2026-12-31T12:00:00Z",
        "schema_id": "PRIME-LINK-OBJECT-TEST",
        "schema_version": "1.0.0-test",
        "registry_id": registry["registry_id"],
        "registry_version": registry["registry_version"],
        "registry_digest": registry["content_digest"],
        "signature_envelope_ref": "SIG-ENVELOPE-TEST-1",
        "verification_state": "PENDING",
        "supersedes_link_id": None,
    }


def make_request(source=None, links=None, targets=None, registry=None, limits=None):
    source = record() if source is None else source
    registry = make_registry() if registry is None else registry
    if targets is None:
        target = make_target_record()
        targets = [target]
    else:
        target = targets[0] if targets else None
    if links is None:
        links = [make_link(source, registry, target)]
    return {
        "execution_profile": "TEST_ONLY",
        "canonical_engine_id": "007",
        "canonical_step_no": 18,
        "ledger_id": "LEDGER-TEST",
        "source_record": source,
        "source_record_sha256": sha(linkmod.canonical_test_record_bytes(source)),
        "links": links,
        "target_snapshot": targets,
        "link_kind_registry": registry,
        "limits": {"max_links": 100, "max_targets": 100, "max_total_bytes": 1_000_000} if limits is None else limits,
    }


class LinkEngineTests(unittest.TestCase):
    def setUp(self):
        self.engine = linkmod.DependencyTracker()
        self.source = record()
        self.target = make_target_record()
        self.registry = make_registry()
        self.link = make_link(self.source, self.registry, self.target)
        self.request = make_request(self.source, [self.link], [self.target], self.registry)

    def test_001_canonical_identity_and_position(self):
        self.assertEqual(linkmod.ENGINE_ID, "007")
        self.assertEqual(linkmod.STEP_NO, 18)
        self.assertEqual(linkmod.ENGINE_CLASS, "SKILL")

    def test_002_name_and_class_binding(self):
        self.assertEqual(linkmod.ENGINE_NAME, "LINK")
        self.assertEqual(linkmod.IMPLEMENTATION_CLASS, "DependencyTracker")

    def test_003_conditional_criticality(self):
        self.assertEqual(linkmod.CRITICALITY, "CONDITIONAL")

    def test_004_valid_dependency_is_structural_only(self):
        result = self.engine.validate(self.request)
        self.assertEqual(result["structural_validation"], "PASS_TEST_ONLY")
        self.assertEqual(result["links"][0]["result"], "STRUCTURALLY_VALID_TEST_ONLY")

    def test_005_no_trust_claim(self):
        result = self.engine.validate(self.request)
        self.assertEqual(result["trust_assessment"], "NOT_AUTHENTICATED_TEST_ONLY")
        self.assertFalse(result["links"][0]["signature_verified"])

    def test_006_gate5_never_passes_in_test_only(self):
        self.assertFalse(self.engine.validate(self.request)["gate5_eligible"])

    def test_007_no_record_mutation(self):
        before = copy.deepcopy(self.request["source_record"])
        self.engine.validate(self.request)
        self.assertEqual(self.request["source_record"], before)

    def test_008_no_link_mutation(self):
        before = copy.deepcopy(self.request["links"])
        self.engine.validate(self.request)
        self.assertEqual(self.request["links"], before)

    def test_009_no_ledger_commit(self):
        self.assertFalse(self.engine.validate(self.request)["ledger_committed"])

    def test_010_no_sequence_allocation(self):
        self.assertFalse(self.engine.validate(self.request)["sequence_allocated"])

    def test_011_no_arc_persistence(self):
        self.assertFalse(self.engine.validate(self.request)["arc_event_persisted"])

    def test_012_deterministic_result_digest(self):
        one = self.engine.validate(self.request)
        two = self.engine.validate(self.request)
        self.assertEqual(one["result_digest_test_only"], two["result_digest_test_only"])

    def test_013_wrong_engine_id_rejected(self):
        req = copy.deepcopy(self.request); req["canonical_engine_id"] = "018"
        with self.assertRaisesRegex(linkmod.LinkInputError, "ENGINE_ID_MISMATCH"):
            self.engine.validate(req)

    def test_014_wrong_position_rejected(self):
        req = copy.deepcopy(self.request); req["canonical_step_no"] = 17
        with self.assertRaisesRegex(linkmod.LinkInputError, "STEP_OUT_OF_ORDER"):
            self.engine.validate(req)

    def test_015_boolean_position_rejected(self):
        req = copy.deepcopy(self.request); req["canonical_step_no"] = True
        with self.assertRaisesRegex(linkmod.LinkInputError, "STEP_OUT_OF_ORDER"):
            self.engine.validate(req)

    def test_016_production_profile_refused(self):
        req = copy.deepcopy(self.request); req["execution_profile"] = "PRODUCTION"
        with self.assertRaises(linkmod.LinkProfileError):
            self.engine.validate(req)

    def test_017_unknown_profile_refused(self):
        req = copy.deepcopy(self.request); req["execution_profile"] = "DRY_RUN"
        with self.assertRaises(linkmod.LinkProfileError):
            self.engine.validate(req)

    def test_018_extra_request_key_rejected(self):
        req = copy.deepcopy(self.request); req["trust_me"] = True
        with self.assertRaisesRegex(linkmod.LinkInputError, "LINK_OBJECT_INVALID"):
            self.engine.validate(req)

    def test_019_source_hash_mismatch_rejected(self):
        req = copy.deepcopy(self.request); req["source_record_sha256"] = "0" * 64
        with self.assertRaisesRegex(linkmod.LinkIntegrityError, "RECORD_HASH_MISMATCH"):
            self.engine.validate(req)

    def test_020_source_record_missing_field_rejected(self):
        req = copy.deepcopy(self.request); req["source_record"].pop("TARGET")
        with self.assertRaises(linkmod.LinkInputError):
            self.engine.validate(req)

    def test_021_source_record_extra_field_rejected(self):
        req = copy.deepcopy(self.request); req["source_record"]["EXTRA"] = "x"
        with self.assertRaises(linkmod.LinkInputError):
            self.engine.validate(req)

    def test_022_source_record_order_rejected(self):
        req = copy.deepcopy(self.request); req["source_record"] = dict(reversed(list(req["source_record"].items())))
        with self.assertRaisesRegex(linkmod.LinkInputError, "FIELD_ORDER_INVALID"):
            self.engine.validate(req)

    def test_023_boolean_source_sequence_rejected(self):
        req = copy.deepcopy(self.request)
        req["source_record"]["SEQUENCE"] = True
        with self.assertRaisesRegex(linkmod.LinkInputError, "SEQUENCE must be a positive integer"):
            self.engine.validate(req)

    def test_024_boolean_cause_rejected(self):
        source = record(cause=True)
        with self.assertRaisesRegex(linkmod.LinkInputError, "CAUSE must be a positive integer"):
            linkmod.canonical_test_record_bytes(source)

    def test_025_cause_not_earlier_rejected(self):
        source = record(sequence=8, cause=8)
        with self.assertRaisesRegex(linkmod.LinkInputError, "CAUSE_NOT_EARLIER"):
            linkmod.canonical_test_record_bytes(source)

    def test_026_cause_greater_than_source_rejected(self):
        source = record(sequence=8, cause=9)
        with self.assertRaisesRegex(linkmod.LinkInputError, "CAUSE_NOT_EARLIER"):
            linkmod.canonical_test_record_bytes(source)

    def test_027_quantity_float_rejected(self):
        source = record(); source["QUANTITY"] = 1.25
        with self.assertRaisesRegex(linkmod.LinkInputError, "QUANTITY must be an exact"):
            linkmod.canonical_test_record_bytes(source)

    def test_028_mode_boolean_rejected(self):
        source = record(); source["MODE"] = True
        with self.assertRaisesRegex(linkmod.LinkInputError, "MODE must be integer"):
            linkmod.canonical_test_record_bytes(source)

    def test_029_unknown_link_kind_returns_invalid_subresult(self):
        link = copy.deepcopy(self.link); link["link_kind_id"] = "NOT_REGISTERED"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_KIND_UNKNOWN")
        self.assertEqual(result["structural_validation"], "FAILED_OR_INCOMPLETE")

    def test_030_disabled_link_kind_returns_invalid_subresult(self):
        reg = copy.deepcopy(self.registry); reg["entries"][0]["enabled"] = False; reg["content_digest"] = linkmod._registry_digest(reg)
        link = make_link(self.source, reg, self.target)
        result = self.engine.validate(make_request(self.source, [link], [self.target], reg))
        self.assertEqual(result["links"][0]["error"], "LINK_KIND_REVOKED")

    def test_031_registry_digest_mismatch_fails_request(self):
        reg = copy.deepcopy(self.registry); reg["content_digest"] = "0" * 64
        req = make_request(self.source, [self.link], [self.target], reg)
        with self.assertRaisesRegex(linkmod.LinkIntegrityError, "LINK_REGISTRY_DIGEST_MISMATCH"):
            self.engine.validate(req)

    def test_032_link_registry_digest_mismatch_invalidates_link(self):
        link = copy.deepcopy(self.link); link["registry_digest"] = "0" * 64
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_REGISTRY_UNPINNED")

    def test_033_registry_version_mismatch_invalidates_link(self):
        link = copy.deepcopy(self.link); link["registry_version"] = "stale"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_REGISTRY_UNPINNED")

    def test_034_unknown_target_rejected_per_link(self):
        req = make_request(self.source, [self.link], [], self.registry)
        result = self.engine.validate(req)
        self.assertEqual(result["links"][0]["error"], "LINK_ENDPOINT_NOT_FOUND")

    def test_035_target_hash_mismatch_rejected_per_link(self):
        link = copy.deepcopy(self.link); link["target_sha256"] = "0" * 64
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_TARGET_HASH_MISMATCH")

    def test_036_direction_reversal_rejected(self):
        link = copy.deepcopy(self.link); link["direction"] = "TARGET_TO_SOURCE"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_DIRECTION_INVALID")

    def test_037_relationship_semantics_mismatch_rejected(self):
        link = copy.deepcopy(self.link); link["relationship_semantics"] = "causes"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_SEMANTICS_INVALID")

    def test_038_target_kind_registry_mismatch_rejected(self):
        link = copy.deepcopy(self.link); link["target_kind"] = "SOURCE_ARTIFACT"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_ENDPOINT_NOT_FOUND")

    def test_039_invalid_timestamp_without_timezone_rejected(self):
        link = copy.deepcopy(self.link); link["created_at_utc"] = "2026-12-31T12:00:00"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_OBJECT_INVALID")

    def test_040_invalid_timestamp_text_rejected(self):
        link = copy.deepcopy(self.link); link["created_at_utc"] = "yesterday"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_OBJECT_INVALID")

    def test_041_duplicate_link_ids_rejected(self):
        second = copy.deepcopy(self.link)
        req = make_request(self.source, [self.link, second], [self.target], self.registry)
        with self.assertRaisesRegex(linkmod.LinkInputError, "LINK_ID_DUPLICATE"):
            self.engine.validate(req)

    def test_042_missing_links_rejected_when_engine_invoked(self):
        req = make_request(self.source, [], [self.target], self.registry)
        with self.assertRaisesRegex(linkmod.LinkInputError, "links must be a non-empty"):
            self.engine.validate(req)

    def test_043_target_duplicate_identity_rejected(self):
        req = make_request(self.source, [self.link], [self.target, copy.deepcopy(self.target)], self.registry)
        with self.assertRaisesRegex(linkmod.LinkInputError, "LINK_ID_DUPLICATE"):
            self.engine.validate(req)

    def test_044_link_limit_enforced(self):
        req = make_request(self.source, [self.link], [self.target], self.registry, {"max_links": 0, "max_targets": 10, "max_total_bytes": 100000})
        with self.assertRaises(linkmod.LinkLimitError):
            self.engine.validate(req)

    def test_045_target_limit_enforced(self):
        req = make_request(self.source, [self.link], [self.target], self.registry, {"max_links": 10, "max_targets": 0, "max_total_bytes": 100000})
        with self.assertRaises(linkmod.LinkLimitError):
            self.engine.validate(req)

    def test_046_total_bytes_limit_enforced(self):
        req = make_request(self.source, [self.link], [self.target], self.registry, {"max_links": 10, "max_targets": 10, "max_total_bytes": 1})
        with self.assertRaises(linkmod.LinkLimitError):
            self.engine.validate(req)

    def test_047_cause_reference_not_assumed_from_dependency(self):
        source = record(cause=7)
        target = make_target_record()
        reg = make_registry()
        link = make_link(source, reg, target, entry_id="DEPENDS_ON")
        result = self.engine.validate(make_request(source, [link], [target], reg))
        self.assertEqual(result["cause_reference_state"], "CAUSE_REFERENCE_UNRESOLVED")
        self.assertFalse(result["gate5_eligible"])

    def test_048_cause_reference_resolved_but_support_unresolved(self):
        source = record(cause=7)
        target = make_target_record()
        reg = make_registry()
        link = make_link(source, reg, target, entry_id="CAUSES")
        result = self.engine.validate(make_request(source, [link], [target], reg))
        self.assertEqual(result["cause_reference_state"], "REFERENCE_RESOLVED_CAUSAL_SUPPORT_UNRESOLVED")
        self.assertEqual(result["causal_support_assessment"], "NOT_PERFORMED_TEST_ONLY")
        self.assertFalse(result["gate5_eligible"])

    def test_049_cause_link_to_wrong_sequence_rejected(self):
        source = record(cause=7)
        target = make_target_record(sequence=6)
        reg = make_registry()
        link = make_link(source, reg, target, entry_id="CAUSES")
        result = self.engine.validate(make_request(source, [link], [target], reg))
        self.assertEqual(result["links"][0]["error"], "LINK_CAUSE_MISMATCH")

    def test_050_cause_none_does_not_accept_causal_link(self):
        source = record(cause="NONE")
        target = make_target_record()
        reg = make_registry()
        link = make_link(source, reg, target, entry_id="CAUSES")
        result = self.engine.validate(make_request(source, [link], [target], reg))
        self.assertEqual(result["links"][0]["error"], "LINK_CAUSE_MISMATCH")
        self.assertFalse(result["gate5_eligible"])

    def test_051_causal_target_must_be_earlier(self):
        source = record(sequence=8, cause=8)
        # Directly bypass record serializer only to exercise target sequence branch.
        source["CAUSE"] = 7
        target = make_target_record(sequence=9)
        reg = make_registry()
        link = make_link(source, reg, target, entry_id="CAUSES")
        req = make_request(source, [link], [target], reg)
        result = self.engine.validate(req)
        self.assertEqual(result["links"][0]["error"], "CAUSE_NOT_EARLIER")

    def test_052_evidence_receipt_claim_and_artifact_binding(self):
        artifact_bytes = b"sample evidence raw bytes\x00\xff"
        artifact = {"target_id": "ART-1", "target_kind": "SOURCE_ARTIFACT", "ledger_id": "LEDGER-TEST", "canonical_bytes": artifact_bytes, "record_sequence": None}
        receipt = {
            "receipt_id": "ER-1",
            "claim_sha256": sha(linkmod.canonical_test_record_bytes(self.source)),
            "artifact_id": "ART-1",
            "artifact_sha256": sha(artifact_bytes),
            "evidence_method_id": "METHOD-TEST",
            "evidence_method_version": "1-test",
            "issuer_principal_id": "ISSUER-TEST",
            "key_id": "KEY-TEST",
            "signature_envelope_ref": "SIG-RECEIPT-TEST",
        }
        receipt_bytes = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode()
        receipt_target = {"target_id": "ER-1", "target_kind": "EVIDENCE_RECEIPT", "ledger_id": "LEDGER-TEST", "canonical_bytes": receipt_bytes, "record_sequence": None}
        reg = make_registry()
        link = make_link(self.source, reg, receipt_target, entry_id="EVIDENCE_FOR")
        result = self.engine.validate(make_request(self.source, [link], [artifact, receipt_target], reg))
        self.assertEqual(result["links"][0]["evidence_claim_artifact_binding"], "CLAIM_AND_ARTIFACT_HASHES_BOUND_TEST_ONLY")
        self.assertEqual(result["trust_assessment"], "NOT_AUTHENTICATED_TEST_ONLY")

    def test_053_evidence_receipt_wrong_claim_rejected(self):
        artifact_bytes = b"evidence"
        artifact = {"target_id": "ART-1", "target_kind": "SOURCE_ARTIFACT", "ledger_id": "LEDGER-TEST", "canonical_bytes": artifact_bytes, "record_sequence": None}
        receipt = {"receipt_id": "ER-1", "claim_sha256": "0" * 64, "artifact_id": "ART-1", "artifact_sha256": sha(artifact_bytes), "evidence_method_id": "M", "evidence_method_version": "1", "issuer_principal_id": "I", "key_id": "K", "signature_envelope_ref": "SIG"}
        raw = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode()
        rt = {"target_id": "ER-1", "target_kind": "EVIDENCE_RECEIPT", "ledger_id": "LEDGER-TEST", "canonical_bytes": raw, "record_sequence": None}
        reg = make_registry(); link = make_link(self.source, reg, rt, entry_id="EVIDENCE_FOR")
        result = self.engine.validate(make_request(self.source, [link], [artifact, rt], reg))
        self.assertEqual(result["links"][0]["error"], "LINK_CLAIM_BINDING_MISMATCH")

    def test_054_evidence_artifact_missing_rejected(self):
        receipt = {"receipt_id": "ER-1", "claim_sha256": sha(linkmod.canonical_test_record_bytes(self.source)), "artifact_id": "ART-X", "artifact_sha256": "0" * 64, "evidence_method_id": "M", "evidence_method_version": "1", "issuer_principal_id": "I", "key_id": "K", "signature_envelope_ref": "SIG"}
        raw = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode()
        rt = {"target_id": "ER-1", "target_kind": "EVIDENCE_RECEIPT", "ledger_id": "LEDGER-TEST", "canonical_bytes": raw, "record_sequence": None}
        reg = make_registry(); link = make_link(self.source, reg, rt, entry_id="EVIDENCE_FOR")
        result = self.engine.validate(make_request(self.source, [link], [rt], reg))
        self.assertEqual(result["links"][0]["error"], "EVIDENCE_MISSING")

    def test_055_evidence_artifact_hash_mismatch_rejected(self):
        artifact_bytes = b"actual"
        artifact = {"target_id": "ART-1", "target_kind": "SOURCE_ARTIFACT", "ledger_id": "LEDGER-TEST", "canonical_bytes": artifact_bytes, "record_sequence": None}
        receipt = {"receipt_id": "ER-1", "claim_sha256": sha(linkmod.canonical_test_record_bytes(self.source)), "artifact_id": "ART-1", "artifact_sha256": "0" * 64, "evidence_method_id": "M", "evidence_method_version": "1", "issuer_principal_id": "I", "key_id": "K", "signature_envelope_ref": "SIG"}
        raw = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode()
        rt = {"target_id": "ER-1", "target_kind": "EVIDENCE_RECEIPT", "ledger_id": "LEDGER-TEST", "canonical_bytes": raw, "record_sequence": None}
        reg = make_registry(); link = make_link(self.source, reg, rt, entry_id="EVIDENCE_FOR")
        result = self.engine.validate(make_request(self.source, [link], [artifact, rt], reg))
        self.assertEqual(result["links"][0]["error"], "EVIDENCE_HASH_MISMATCH")

    def test_056_evidence_receipt_id_must_match_snapshot(self):
        artifact_bytes = b"evidence"
        artifact = {"target_id": "ART-1", "target_kind": "SOURCE_ARTIFACT", "ledger_id": "LEDGER-TEST", "canonical_bytes": artifact_bytes, "record_sequence": None}
        receipt = {"receipt_id": "ER-OTHER", "claim_sha256": sha(linkmod.canonical_test_record_bytes(self.source)), "artifact_id": "ART-1", "artifact_sha256": sha(artifact_bytes), "evidence_method_id": "M", "evidence_method_version": "1", "issuer_principal_id": "I", "key_id": "K", "signature_envelope_ref": "SIG"}
        raw = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode()
        rt = {"target_id": "ER-1", "target_kind": "EVIDENCE_RECEIPT", "ledger_id": "LEDGER-TEST", "canonical_bytes": raw, "record_sequence": None}
        reg = make_registry(); link = make_link(self.source, reg, rt, entry_id="EVIDENCE_FOR")
        result = self.engine.validate(make_request(self.source, [link], [artifact, rt], reg))
        self.assertEqual(result["links"][0]["error"], "LINK_ENDPOINT_NOT_FOUND")

    def test_057_non_evidence_relation_cannot_target_receipt(self):
        raw = b"receipt"
        receipt_target = {"target_id": "ER-1", "target_kind": "EVIDENCE_RECEIPT", "ledger_id": "LEDGER-TEST", "canonical_bytes": raw, "record_sequence": None}
        reg = make_registry(); link = make_link(self.source, reg, receipt_target, entry_id="DEPENDS_ON")
        result = self.engine.validate(make_request(self.source, [link], [receipt_target], reg))
        self.assertEqual(result["links"][0]["error"], "LINK_SEMANTICS_INVALID")

    def test_058_non_record_target_sequence_must_be_null(self):
        raw = b"artifact"
        artifact = {"target_id": "A", "target_kind": "SOURCE_ARTIFACT", "ledger_id": "LEDGER-TEST", "canonical_bytes": raw, "record_sequence": 4}
        with self.assertRaisesRegex(linkmod.LinkInputError, "record_sequence must be null"):
            self.engine.validate(make_request(self.source, [self.link], [artifact], self.registry))

    def test_059_registry_entry_duplicate_rejected(self):
        reg = copy.deepcopy(self.registry); reg["entries"].append(copy.deepcopy(reg["entries"][0])); reg["content_digest"] = linkmod._registry_digest(reg)
        req = make_request(self.source, [self.link], [self.target], reg)
        with self.assertRaisesRegex(linkmod.LinkInputError, "LINK_KIND_DUPLICATE"):
            self.engine.validate(req)

    def test_060_multiple_links_sorted_deterministically(self):
        other = {"target_id": "ART-2", "target_kind": "SOURCE_ARTIFACT", "ledger_id": "LEDGER-TEST", "canonical_bytes": b"raw", "record_sequence": None}
        second = make_link(self.source, self.registry, other, link_id="LINK-0", entry_id="FROM_SOURCE")
        first = make_link(self.source, self.registry, self.target, link_id="LINK-1", entry_id="DEPENDS_ON")
        req = make_request(self.source, [first, second], [self.target, other], self.registry)
        report = self.engine.validate(req)
        self.assertEqual([x["link_id"] for x in report["links"]], ["LINK-0", "LINK-1"])

    def test_061_unregistered_link_schema_rejected(self):
        link = copy.deepcopy(self.link); link["schema_version"] = "9.9.9"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_OBJECT_INVALID")

    def test_062_supersession_reference_is_not_silently_accepted(self):
        link = copy.deepcopy(self.link); link["supersedes_link_id"] = "OLD-LINK"
        result = self.engine.validate(make_request(self.source, [link], [self.target], self.registry))
        self.assertEqual(result["links"][0]["error"], "LINK_SUPERSESSION_NOT_IMPLEMENTED")


if __name__ == "__main__":
    unittest.main(verbosity=2)
