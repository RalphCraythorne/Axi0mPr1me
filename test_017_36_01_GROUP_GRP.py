import copy
import importlib.util
import json
from pathlib import Path
import sys
import unittest

CANDIDATE = Path(__file__).resolve().parents[1] / "candidate" / "017.36.01_GROUP_GRP.py"
spec = importlib.util.spec_from_file_location("group017_test_target", CANDIDATE)
group = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = group
spec.loader.exec_module(group)


def record(seq, *, location="LOC-1", source="subject", relation="has", target="red", quantity=1, result="claim", observation="UNOBSERVED", cause="NONE"):
    fields = {
        "SEQUENCE": seq,
        "LOCATION": location,
        "MODE": 0,
        "SOURCE": source,
        "RELATION": relation,
        "TARGET": target,
        "QUANTITY": quantity,
        "RESULT": result,
        "OBSERVATION": observation,
        "CAUSE": cause,
    }
    return {"record_ref": f"rec-{seq}", "record_hash": group.record_sha256(fields), "record_fields": fields, "source_artifact_ref": f"artifact-{seq}"}


def request(rows=None, **overrides):
    value = {
        "engine_id": "017",
        "position": 36,
        "grouping_request_id": "group-request-001",
        "source_snapshot_ref": "snapshot:ledger-A:1-3",
        "grouping_policy_id": group.POLICY_ID,
        "grouping_policy_version": group.POLICY_VERSION,
        "group_by": ["TARGET"],
        "records": list(rows if rows is not None else [record(1, target="red"), record(2, target="blue"), record(3, target="red")]),
        "execution_profile": "TEST_ONLY",
    }
    value.update(overrides)
    return value


class Group017Tests(unittest.TestCase):
    def setUp(self):
        self.store = group.GroupingStore()

    def test_001_canonical_engine_id(self): self.assertEqual(group.ENGINE_ID, "017")
    def test_002_canonical_name(self): self.assertEqual(group.ENGINE_NAME, "GROUP")
    def test_003_canonical_acronym(self): self.assertEqual(group.ENGINE_ACRONYM, "GRP")
    def test_004_canonical_position(self): self.assertEqual(group.POSITION, 36)
    def test_005_class_is_orc(self): self.assertEqual(group.ENGINE_CLASS, "ORC")
    def test_006_wrong_engine_rejected(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(engine_id="018"))
    def test_007_wrong_position_rejected(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(position=37))
    def test_008_only_test_profile(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(execution_profile="PRODUCTION"))
    def test_009_policy_id_pinned(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(grouping_policy_id="UNPINNED"))
    def test_010_policy_version_pinned(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(grouping_policy_version="9"))
    def test_011_request_schema_exact(self):
        r = request(); r["extra"] = True
        with self.assertRaises(group.GroupInputError): self.store.group(r)
    def test_012_group_by_nonempty(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(group_by=[]))
    def test_013_unknown_group_field_rejected(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(group_by=["CLASS"]))
    def test_014_duplicate_group_field_rejected(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(group_by=["TARGET", "TARGET"]))
    def test_015_non_list_records_rejected(self):
        with self.assertRaises(group.GroupInputError): self.store.group(request(records="not-a-list"))
    def test_016_record_hash_checked(self):
        rows = [record(1)]; rows[0]["record_hash"] = "0"*64
        with self.assertRaises(group.GroupIntegrityError): self.store.group(request(rows))
    def test_017_exact_ten_fields_required(self):
        rows = [record(1)]; rows[0]["record_fields"]["CLASS"] = "x"
        rows[0]["record_hash"] = "a"*64
        with self.assertRaises(group.GroupInputError): self.store.group(request(rows))
    def test_018_record_field_order_required(self):
        rows = [record(1)]; rows[0]["record_fields"] = dict(reversed(list(rows[0]["record_fields"].items())))
        rows[0]["record_hash"] = "a"*64
        with self.assertRaises(group.GroupInputError): self.store.group(request(rows))
    def test_019_duplicate_sequences_rejected(self):
        rows = [record(1), record(1, target="blue")]
        with self.assertRaises(group.GroupInputError): self.store.group(request(rows))
    def test_020_duplicate_record_refs_rejected(self):
        a, b = record(1), record(2); b["record_ref"] = a["record_ref"]
        with self.assertRaises(group.GroupInputError): self.store.group(request([a,b]))
    def test_021_same_target_grouped(self):
        result = self.store.group(request())
        self.assertEqual(result["group_count"], 2)
        red = next(g for g in result["groups"] if g["key_values"]["TARGET"] == "red")
        self.assertEqual(red["member_count"], 2)
    def test_022_different_targets_separate(self):
        result = self.store.group(request())
        self.assertEqual(sorted(g["member_count"] for g in result["groups"]), [1,2])
    def test_023_every_input_member_retained_once(self):
        result = self.store.group(request())
        members = [m for g in result["groups"] for m in g["members"]]
        self.assertEqual(len(members), result["input_record_count"])
        self.assertEqual(len({m["record_ref"] for m in members}), len(members))
    def test_024_membership_provenance_retained(self):
        result = self.store.group(request())
        member = result["groups"][0]["members"][0]
        self.assertIn("record_ref", member); self.assertIn("record_hash", member)
        self.assertIn("source_snapshot_ref", member); self.assertIn("input_ordinal", member)
        self.assertIn("source_artifact_ref", member)
    def test_025_input_ordinal_is_original_position(self):
        rows = [record(10, target="z"), record(11, target="a")]
        result = self.store.group(request(rows))
        members = [m for g in result["groups"] for m in g["members"]]
        by_ref = {m["record_ref"]:m["input_ordinal"] for m in members}
        self.assertEqual(by_ref, {"rec-10":0,"rec-11":1})
    def test_026_member_order_sequence_stable(self):
        rows = [record(3, target="red"), record(1, target="red"), record(2, target="red")]
        result = self.store.group(request(rows))
        self.assertEqual([m["sequence"] for m in result["groups"][0]["members"]], [1,2,3])
    def test_027_group_ids_deterministic(self):
        r = request(); a = self.store.group(r); b = self.store.group(r)
        self.assertEqual([g["group_id"] for g in a["groups"]], [g["group_id"] for g in b["groups"]])
    def test_028_result_digest_deterministic(self):
        r = request(); self.assertEqual(self.store.group(r)["result_sha256"], self.store.group(r)["result_sha256"])
    def test_029_verify_result_passes(self): self.assertTrue(self.store.verify_result(self.store.group(request())))
    def test_030_tampered_result_rejected(self):
        value = self.store.group(request()); value["groups"][0]["members"].clear()
        self.assertFalse(self.store.verify_result(value))
    def test_031_tampered_result_digest_rejected(self):
        value = self.store.group(request()); value["result_sha256"] = "f"*64
        self.assertFalse(self.store.verify_result(value))
    def test_032_empty_snapshot_yields_zero_groups(self):
        result = self.store.group(request([]))
        self.assertEqual(result["input_record_count"], 0); self.assertEqual(result["group_count"], 0)
        self.assertTrue(self.store.verify_result(result))
    def test_033_singleton_preserved(self):
        result = self.store.group(request([record(1)]))
        self.assertEqual(result["group_count"], 1); self.assertEqual(result["groups"][0]["member_count"], 1)
    def test_034_composite_group_key(self):
        rows = [record(1, target="red", location="L1"), record(2, target="red", location="L2"), record(3, target="red", location="L1")]
        result = self.store.group(request(rows, group_by=["TARGET","LOCATION"]))
        self.assertEqual(result["group_count"], 2)
        self.assertEqual(sorted(g["member_count"] for g in result["groups"]), [1,2])
    def test_035_source_snapshot_is_bound(self):
        result = self.store.group(request())
        self.assertEqual(result["source_snapshot_ref"], "snapshot:ledger-A:1-3")
    def test_036_membership_id_deterministic(self):
        a = self.store.group(request()); b = self.store.group(request())
        ids_a = sorted(m["membership_id"] for g in a["groups"] for m in g["members"])
        ids_b = sorted(m["membership_id"] for g in b["groups"] for m in g["members"])
        self.assertEqual(ids_a, ids_b)
    def test_037_same_value_type_and_exact_value_are_respected(self):
        rows = [record(1, quantity=1), record(2, quantity="1")]
        result = self.store.group(request(rows, group_by=["QUANTITY"]))
        self.assertEqual(result["group_count"], 2)
    def test_038_no_input_mutation(self):
        r = request(); before = copy.deepcopy(r); self.store.group(r)
        self.assertEqual(r, before)
    def test_039_record_still_has_ten_fields(self):
        r = request(); before_keys = tuple(r["records"][0]["record_fields"].keys())
        self.store.group(r)
        self.assertEqual(before_keys, group.RECORD_FIELDS)
        self.assertEqual(len(r["records"][0]["record_fields"]), 10)
    def test_040_no_persistence_claim(self):
        result = self.store.group(request())
        self.assertEqual(result["persistence"], "NONE_IN_MEMORY_RESULT_ONLY")
    def test_041_bool_sequence_rejected(self):
        rows = [record(1)]; rows[0]["record_fields"]["SEQUENCE"] = True
        rows[0]["record_hash"] = "a"*64
        with self.assertRaises(group.GroupInputError): self.store.group(request(rows))
    def test_042_bool_mode_rejected(self):
        rows = [record(1)]; rows[0]["record_fields"]["MODE"] = True
        rows[0]["record_hash"] = "a"*64
        with self.assertRaises(group.GroupInputError): self.store.group(request(rows))
    def test_043_cause_must_be_earlier(self):
        rows = [record(1)]; rows[0]["record_fields"]["CAUSE"] = 2; rows[0]["record_hash"] = "a"*64
        with self.assertRaises(group.GroupInputError): self.store.group(request(rows))
    def test_044_floating_point_not_in_canonical_subset(self):
        rows = [record(1)]; rows[0]["record_fields"]["QUANTITY"] = 1.25; rows[0]["record_hash"] = "a"*64
        with self.assertRaises(group.GroupInputError): self.store.group(request(rows))
    def test_045_result_schema_identity(self):
        result = self.store.group(request())
        self.assertEqual(result["schema_id"], "PRIME-GROUP-RESULT-TEST-ONLY")
        self.assertEqual(result["engine_id"], "017"); self.assertEqual(result["position"], 36)
    def test_046_grouping_does_not_assign_truth_or_mode(self):
        result = self.store.group(request())
        self.assertNotIn("VERIFIED1", json.dumps(result)); self.assertNotIn("MODE", result)
    def test_047_untrusted_source_snapshot_is_only_reference(self):
        result = self.store.group(request())
        self.assertEqual(result["source_snapshot_ref"], "snapshot:ledger-A:1-3")
        self.assertEqual(result["execution_profile"], "TEST_ONLY")
    def test_048_verify_rejects_wrong_engine_identity(self):
        result = self.store.group(request()); result["engine_id"] = "018"
        self.assertFalse(self.store.verify_result(result))
    def test_049_verify_rejects_member_count_change(self):
        result = self.store.group(request()); result["groups"][0]["member_count"] += 1
        self.assertFalse(self.store.verify_result(result))
    def test_050_group_keys_ordered_by_canonical_key_bytes(self):
        result = self.store.group(request([record(1,target="z"), record(2,target="a"), record(3,target="m")]))
        keys = [group._json_bytes(g["key_values"]) for g in result["groups"]]
        self.assertEqual(keys, sorted(keys))


if __name__ == "__main__":
    unittest.main(verbosity=2)
