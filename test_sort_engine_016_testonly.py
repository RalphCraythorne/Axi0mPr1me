import copy
import importlib.util
import json
from pathlib import Path
import sys
import unittest

SRC = Path(__file__).resolve().parents[1] / "candidate" / "007.29_POS20_SORT_SRT.py"
spec = importlib.util.spec_from_file_location("prime_sort_candidate", SRC)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)

FIELDS = {
    "SEQUENCE": 7,
    "LOCATION": "test/location-1",
    "MODE": 0,
    "SOURCE": "fixture/source-1",
    "RELATION": "ABOUT",
    "TARGET": "invoice",
    "QUANTITY": {"count": 1},
    "RESULT": None,
    "OBSERVATION": "synthetic fixture",
    "CAUSE": "NONE",
}


def make_policy(rules=None, classes=None):
    if classes is None:
        classes = [
            {"class_id": "DOC", "canonical_label": "Document", "parent_class_id": None, "active": True},
            {"class_id": "FIN", "canonical_label": "Financial", "parent_class_id": "DOC", "active": True},
            {"class_id": "ORG", "canonical_label": "Organisation", "parent_class_id": None, "active": True},
        ]
    if rules is None:
        rules = [{"target_value": "invoice", "class_ids": ["FIN"], "context_equals": {}}]
    return mod.SortPolicy.from_test_fixture(
        scheme_id="FIXTURE-SCHEME", scheme_version="1.0",
        classes=classes, rules=rules,
    )


def make_request(policy=None, **overrides):
    policy = policy or make_policy()
    fields = copy.deepcopy(FIELDS)
    base = {
        "arc_run_id": "arc-test-1",
        "claim_id": "claim-test-1",
        "record_hash": mod.digest_object(fields),
        "record_fields": fields,
        "target_value": fields["TARGET"],
        "classification_request_id": "sort-request-1",
        "classification_scheme_id": policy.scheme_id,
        "classification_scheme_version": policy.scheme_version,
        "class_registry_digest": policy.registry_digest,
        "classifier_id": policy.classifier_id,
        "classifier_version": policy.classifier_version,
        "ruleset_id": policy.ruleset["ruleset_id"],
        "ruleset_version": policy.ruleset["ruleset_version"],
        "context_refs": [],
        "activation_ref": {"activation_id": "activation-test-1", "engine_id": "016", "position": 20, "decision": "FIRE"},
        "idempotency_key": "idem-1",
        "execution_profile": "TEST_ONLY",
    }
    base.update(overrides)
    return base


class SortTests(unittest.TestCase):
    def setUp(self):
        self.policy = make_policy()
        self.engine = mod.ClassificationEngine(self.policy)

    def test_01_canonical_engine_id(self):
        self.assertEqual(mod.ENGINE_ID, "016")
        self.assertEqual(self.engine.canonical_engine_id, "016")

    def test_02_canonical_position(self):
        self.assertEqual(mod.POSITION, 20)
        self.assertEqual(self.engine.canonical_position, 20)

    def test_03_canonical_class(self):
        self.assertEqual(self.engine.engine_class, "SKILL")

    def test_04_proposed_file_id_not_allocated(self):
        self.assertEqual(mod.IMPLEMENTATION_FILE_STATUS, "PROPOSED_NOT_ALLOCATED")

    def test_05_exact_target_classifies(self):
        result = self.engine.classify(make_request(self.policy))
        self.assertEqual(result["classification_status"], "CLASSIFIED")
        self.assertEqual(result["selected_class_id"], "FIN")

    def test_06_result_binds_record_hash(self):
        req = make_request(self.policy)
        result = self.engine.classify(req)
        self.assertEqual(result["input_record_hash"], req["record_hash"])

    def test_07_result_binds_target_field(self):
        result = self.engine.classify(make_request(self.policy))
        self.assertEqual(result["target_binding"]["field"], "TARGET")
        self.assertEqual(result["target_binding"]["value_digest"], mod.digest_object("invoice"))

    def test_08_record_hash_mismatch_rejected(self):
        req = make_request(self.policy, record_hash="0" * 64)
        with self.assertRaisesRegex(mod.SortInputError, "RECORD_HASH_MISMATCH"):
            self.engine.classify(req)

    def test_09_target_mismatch_rejected(self):
        req = make_request(self.policy, target_value="receipt")
        with self.assertRaisesRegex(mod.SortInputError, "TARGET_BINDING_MISMATCH"):
            self.engine.classify(req)

    def test_10_reordered_fields_rejected(self):
        fields = dict(reversed(list(FIELDS.items())))
        req = make_request(self.policy, record_fields=fields, record_hash=mod.digest_object(fields))
        with self.assertRaisesRegex(mod.SortInputError, "CANONICAL_ORDER"):
            self.engine.classify(req)

    def test_11_extra_field_rejected(self):
        fields = copy.deepcopy(FIELDS); fields["CLASS"] = "FIN"
        req = make_request(self.policy, record_fields=fields, record_hash=mod.digest_object(fields))
        with self.assertRaises(mod.SortInputError):
            self.engine.classify(req)

    def test_12_missing_field_rejected(self):
        fields = copy.deepcopy(FIELDS); fields.pop("CAUSE")
        req = make_request(self.policy, record_fields=fields, record_hash=mod.digest_object(fields))
        with self.assertRaises(mod.SortInputError):
            self.engine.classify(req)

    def test_13_sequence_must_be_positive_integer(self):
        fields = copy.deepcopy(FIELDS); fields["SEQUENCE"] = 0
        req = make_request(self.policy, record_fields=fields, record_hash=mod.digest_object(fields))
        with self.assertRaisesRegex(mod.SortInputError, "SEQUENCE"):
            self.engine.classify(req)

    def test_14_mode_must_be_zero_or_one(self):
        fields = copy.deepcopy(FIELDS); fields["MODE"] = 2
        req = make_request(self.policy, record_fields=fields, record_hash=mod.digest_object(fields))
        with self.assertRaisesRegex(mod.SortInputError, "MODE"):
            self.engine.classify(req)

    def test_15_wrong_engine_activation_rejected(self):
        activation = {"activation_id": "x", "engine_id": "015", "position": 20, "decision": "FIRE"}
        with self.assertRaisesRegex(mod.SortInputError, "ACTIVATION"):
            self.engine.classify(make_request(self.policy, activation_ref=activation))

    def test_16_wrong_position_activation_rejected(self):
        activation = {"activation_id": "x", "engine_id": "016", "position": 19, "decision": "FIRE"}
        with self.assertRaisesRegex(mod.SortInputError, "ACTIVATION"):
            self.engine.classify(make_request(self.policy, activation_ref=activation))

    def test_17_non_fire_activation_rejected(self):
        activation = {"activation_id": "x", "engine_id": "016", "position": 20, "decision": "SKIP"}
        with self.assertRaisesRegex(mod.SortInputError, "ACTIVATION"):
            self.engine.classify(make_request(self.policy, activation_ref=activation))

    def test_18_unknown_target_is_unresolved(self):
        fields = copy.deepcopy(FIELDS); fields["TARGET"] = "unlisted-target"
        req = make_request(self.policy, record_fields=fields, target_value="unlisted-target", record_hash=mod.digest_object(fields), idempotency_key="idem-unresolved")
        result = self.engine.classify(req)
        self.assertEqual(result["classification_status"], "UNRESOLVED")
        self.assertIsNone(result["selected_class_id"])

    def test_19_multiple_classes_are_ambiguous(self):
        p = make_policy(rules=[{"target_value":"invoice","class_ids":["FIN","ORG"],"context_equals":{}}])
        result = mod.ClassificationEngine(p).classify(make_request(p))
        self.assertEqual(result["classification_status"], "AMBIGUOUS")
        self.assertEqual(result["candidate_class_ids"], ["FIN", "ORG"])
        self.assertIsNone(result["selected_class_id"])

    def test_20_domain_conflict_is_held(self):
        req = make_request(self.policy, domain_assignment_ref={"decision_ref":"arc-domain-1", "allowed_class_ids":["ORG"]})
        result = self.engine.classify(req)
        self.assertEqual(result["classification_status"], "CONFLICT")
        self.assertIsNone(result["selected_class_id"])
        self.assertEqual(result["domain_assignment_ref"]["decision_ref"], "arc-domain-1")

    def test_21_domain_assignment_is_not_mutated(self):
        domain = {"decision_ref":"arc-domain-1", "allowed_class_ids":["ORG"]}
        before = copy.deepcopy(domain)
        req = make_request(self.policy, domain_assignment_ref=domain)
        self.engine.classify(req)
        self.assertEqual(domain, before)

    def test_22_record_is_not_mutated(self):
        req = make_request(self.policy)
        before = copy.deepcopy(req["record_fields"])
        self.engine.classify(req)
        self.assertEqual(req["record_fields"], before)

    def test_23_no_eleventh_class_field_added(self):
        req = make_request(self.policy)
        self.engine.classify(req)
        self.assertEqual(tuple(req["record_fields"].keys()), mod.CANONICAL_FIELDS)
        self.assertNotIn("CLASS", req["record_fields"])

    def test_24_mode_is_not_changed(self):
        req = make_request(self.policy)
        original_mode = req["record_fields"]["MODE"]
        self.engine.classify(req)
        self.assertEqual(req["record_fields"]["MODE"], original_mode)

    def test_25_deterministic_result_digest(self):
        e1 = mod.ClassificationEngine(self.policy)
        e2 = mod.ClassificationEngine(self.policy)
        r1 = e1.classify(make_request(self.policy, idempotency_key="same-key"))
        r2 = e2.classify(make_request(self.policy, idempotency_key="same-key"))
        # Identical complete request bytes and policy pins yield identical result bytes/digest.
        self.assertEqual(r1, r2)

    def test_26_idempotent_replay_returns_same_result(self):
        req = make_request(self.policy)
        a = self.engine.classify(req); b = self.engine.classify(req)
        self.assertEqual(a, b)

    def test_27_idempotency_key_changed_content_rejected(self):
        req = make_request(self.policy)
        self.engine.classify(req)
        changed_fields = copy.deepcopy(req["record_fields"]); changed_fields["TARGET"] = "receipt"
        changed = dict(req, record_fields=changed_fields, target_value="receipt", record_hash=mod.digest_object(changed_fields))
        with self.assertRaises(mod.SortIdempotencyConflict):
            self.engine.classify(changed)

    def test_28_wrong_registry_digest_rejected(self):
        req = make_request(self.policy, class_registry_digest="f" * 64)
        with self.assertRaisesRegex(mod.SortInputError, "REGISTRY_PIN"):
            self.engine.classify(req)

    def test_29_wrong_scheme_version_rejected(self):
        req = make_request(self.policy, classification_scheme_version="2.0")
        with self.assertRaisesRegex(mod.SortInputError, "SCHEME"):
            self.engine.classify(req)

    def test_30_wrong_classifier_version_rejected(self):
        req = make_request(self.policy, classifier_version="9.9")
        with self.assertRaisesRegex(mod.SortInputError, "CLASSIFIER"):
            self.engine.classify(req)

    def test_31_wrong_ruleset_version_rejected(self):
        req = make_request(self.policy, ruleset_version="9.9")
        with self.assertRaisesRegex(mod.SortInputError, "RULESET"):
            self.engine.classify(req)

    def test_32_production_profile_rejected(self):
        req = make_request(self.policy, execution_profile="PRODUCTION")
        with self.assertRaisesRegex(mod.SortInputError, "EXECUTION_PROFILE"):
            self.engine.classify(req)

    def test_33_result_digest_verifies(self):
        result = self.engine.classify(make_request(self.policy))
        self.assertTrue(mod.ClassificationEngine.verify_result(result))

    def test_34_tampered_result_digest_fails(self):
        result = self.engine.classify(make_request(self.policy))
        tampered = copy.deepcopy(result); tampered["selected_class_label"] = "Wrong"
        self.assertFalse(mod.ClassificationEngine.verify_result(tampered))

    def test_35_context_condition_must_match(self):
        p = make_policy(rules=[{"target_value":"invoice","class_ids":["FIN"],"context_equals":{"task":"finance"}}])
        req = make_request(p, context_refs=[{"key":"task","value":"other"}], idempotency_key="ctx-miss")
        result = mod.ClassificationEngine(p).classify(req)
        self.assertEqual(result["classification_status"], "UNRESOLVED")

    def test_36_context_condition_match_classifies(self):
        p = make_policy(rules=[{"target_value":"invoice","class_ids":["FIN"],"context_equals":{"task":"finance"}}])
        req = make_request(p, context_refs=[{"key":"task","value":"finance"}], idempotency_key="ctx-hit")
        result = mod.ClassificationEngine(p).classify(req)
        self.assertEqual(result["classification_status"], "CLASSIFIED")

    def test_37_duplicate_class_id_in_registry_rejected(self):
        classes = [
            {"class_id":"A", "canonical_label":"A", "parent_class_id":None, "active":True},
            {"class_id":"A", "canonical_label":"A2", "parent_class_id":None, "active":True},
        ]
        p = make_policy(classes=classes, rules=[{"target_value":"invoice","class_ids":["A"],"context_equals":{}}])
        with self.assertRaisesRegex(mod.SortPolicyError, "DUPLICATE"):
            mod.ClassificationEngine(p)

    def test_38_class_hierarchy_cycle_rejected(self):
        classes = [
            {"class_id":"A", "canonical_label":"A", "parent_class_id":"B", "active":True},
            {"class_id":"B", "canonical_label":"B", "parent_class_id":"A", "active":True},
        ]
        p = make_policy(classes=classes, rules=[{"target_value":"invoice","class_ids":["A"],"context_equals":{}}])
        with self.assertRaisesRegex(mod.SortPolicyError, "CYCLE"):
            mod.ClassificationEngine(p)

    def test_39_unknown_class_reference_in_rules_rejected(self):
        p = make_policy(rules=[{"target_value":"invoice","class_ids":["MISSING"],"context_equals":{}}])
        with self.assertRaisesRegex(mod.SortPolicyError, "UNKNOWN"):
            mod.ClassificationEngine(p)

    def test_40_unapproved_registry_rejected(self):
        p = make_policy()
        reg = copy.deepcopy(dict(p.registry)); reg["approval_state"] = "APPROVED_PRODUCTION"
        reg.pop("content_digest", None); reg["content_digest"] = mod.digest_object(reg)
        altered = mod.SortPolicy(p.scheme_id, p.scheme_version, reg, p.ruleset, p.classifier_id, p.classifier_version)
        with self.assertRaisesRegex(mod.SortPolicyError, "NON_TEST"):
            mod.ClassificationEngine(altered)

    def test_41_result_contains_no_truth_or_mode_promotion(self):
        result = self.engine.classify(make_request(self.policy))
        self.assertNotIn("VERIFIED1", result)
        self.assertNotIn("MODE", result)

    def test_42_canonical_result_is_json_serializable(self):
        result = self.engine.classify(make_request(self.policy))
        parsed = json.loads(mod.canonical_bytes(result))
        self.assertEqual(parsed["classification_status"], "CLASSIFIED")

