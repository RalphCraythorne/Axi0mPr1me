from __future__ import annotations

import copy
import importlib.util
import math
import sys
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "candidate" / "019.38.01_ARRANGE_ARR.py"
spec = importlib.util.spec_from_file_location("arrange019_candidate", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = module
spec.loader.exec_module(module)

FIELD_ORDER = module.FIELD_ORDER
Hierarchy = module.Hierarchy
ArrangeError = module.ArrangeError
RecordValidationError = module.RecordValidationError
ParentLinkError = module.ParentLinkError
CycleDetectedError = module.CycleDetectedError


def row(sequence: int, *, mode: int = 0, cause="NONE", result=None):
    return {
        "SEQUENCE": sequence,
        "LOCATION": "LOC-TEST",
        "MODE": mode,
        "SOURCE": f"source-{sequence}",
        "RELATION": "relates-to",
        "TARGET": f"target-{sequence}",
        "QUANTITY": 1,
        "RESULT": {"value": sequence} if result is None else result,
        "OBSERVATION": "UNOBSERVED",
        "CAUSE": cause,
    }


class ArrangeIdentityTests(unittest.TestCase):
    def test_identity_constants(self):
        self.assertEqual((module.ENGINE_ID, module.ENGINE_NAME, module.FIRING_POSITION, module.ENGINE_CLASS), ("019", "ARRANGE", 38, "ORC"))

    def test_binding_class(self):
        self.assertEqual(module.BINDING_CLASS, "Hierarchy")

    def test_result_identity_fields(self):
        result = Hierarchy().arrange([row(1)])
        self.assertEqual(result["engine_id"], "019")
        self.assertEqual(result["engine_name"], "ARRANGE")
        self.assertEqual(result["firing_position"], 38)
        self.assertEqual(result["engine_class"], "ORC")

    def test_status_pass(self):
        self.assertEqual(Hierarchy().arrange([row(1)])["status"], "PASS")

    def test_structure_type(self):
        self.assertEqual(Hierarchy().arrange([row(1)])["structure_type"], "DIRECTED_ACYCLIC_GRAPH")


class RecordValidationTests(unittest.TestCase):
    def test_accepts_exact_ten_fields(self):
        self.assertEqual(Hierarchy().arrange([row(1)])["node_count"], 1)

    def test_rejects_eleven_field_record(self):
        item = row(1)
        item["EXTRA"] = "no"
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_missing_field(self):
        item = row(1)
        del item["OBSERVATION"]
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_noncanonical_field_order(self):
        item = row(1)
        item = dict(reversed(list(item.items())))
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_boolean_sequence(self):
        item = row(1)
        item["SEQUENCE"] = True
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_zero_sequence(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([row(0)])

    def test_rejects_negative_sequence(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([row(-1)])

    def test_rejects_string_sequence(self):
        item = row(1)
        item["SEQUENCE"] = "1"
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_boolean_mode(self):
        item = row(1)
        item["MODE"] = True
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_mode_outside_zero_one(self):
        for mode in (-1, 2, "0", None):
            with self.subTest(mode=mode), self.assertRaises(RecordValidationError):
                Hierarchy().arrange([row(1, mode=mode)])

    def test_accepts_mode_zero(self):
        self.assertEqual(Hierarchy().arrange([row(1, mode=0)])["node_count"], 1)

    def test_accepts_mode_one(self):
        self.assertEqual(Hierarchy().arrange([row(1, mode=1)])["node_count"], 1)

    def test_rejects_blank_relation(self):
        item = row(1)
        item["RELATION"] = ""
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_padded_relation(self):
        item = row(1)
        item["RELATION"] = " relation "
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_accepts_cause_none(self):
        self.assertEqual(Hierarchy().arrange([row(5, cause="NONE")])["node_count"], 1)

    def test_accepts_earlier_cause(self):
        self.assertEqual(Hierarchy().arrange([row(2, cause=1), row(1)])["node_count"], 2)

    def test_rejects_cause_same_sequence(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([row(3, cause=3)])

    def test_rejects_cause_later_sequence(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([row(3, cause=4)])

    def test_rejects_boolean_cause(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([row(3, cause=True)])

    def test_rejects_duplicate_sequence(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([row(1), row(1)])

    def test_rejects_non_json_value(self):
        item = row(1)
        item["RESULT"] = {"not-json": object()}
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_non_finite_float(self):
        item = row(1)
        item["RESULT"] = math.inf
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_non_string_nested_key(self):
        item = row(1)
        item["RESULT"] = {1: "bad"}
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([item])

    def test_rejects_non_mapping_record(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange([list(row(1).values())])

    def test_rejects_records_generator(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange((row(i) for i in (1, 2)))


class ParentLinkTests(unittest.TestCase):
    def test_single_parent_link(self):
        result = Hierarchy().arrange([row(1), row(2)], [(1, 2)])
        self.assertEqual(result["parent_links"], [[1, 2]])
        self.assertEqual(result["roots"], [1])

    def test_parent_child_adjacency_reciprocal(self):
        result = Hierarchy().arrange([row(1), row(2)], [(1, 2)])
        nodes = {item["sequence"]: item for item in result["nodes"]}
        self.assertEqual(nodes[1]["children"], [2])
        self.assertEqual(nodes[2]["parents"], [1])

    def test_multiple_parents_supported(self):
        result = Hierarchy().arrange([row(1), row(2), row(3)], [(1, 3), (2, 3)])
        nodes = {item["sequence"]: item for item in result["nodes"]}
        self.assertEqual(nodes[3]["parents"], [1, 2])
        self.assertEqual(result["roots"], [1, 2])

    def test_rejects_missing_parent(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(2)], [(1, 2)])

    def test_rejects_missing_child(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1)], [(1, 2)])

    def test_rejects_self_parent(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1)], [(1, 1)])

    def test_rejects_duplicate_link(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1), row(2)], [(1, 2), (1, 2)])

    def test_rejects_malformed_link(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1), row(2)], [(1,)])

    def test_rejects_boolean_parent(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1), row(2)], [(True, 2)])

    def test_rejects_boolean_child(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1), row(2)], [(1, False)])

    def test_rejects_links_generator(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1), row(2)], ((x, 2) for x in (1,)))

    def test_rejects_cycle_two_nodes(self):
        with self.assertRaises(CycleDetectedError):
            Hierarchy().arrange([row(1), row(2)], [(1, 2), (2, 1)])

    def test_rejects_cycle_three_nodes(self):
        with self.assertRaises(CycleDetectedError):
            Hierarchy().arrange([row(1), row(2), row(3)], [(1, 2), (2, 3), (3, 1)])

    def test_rejects_cycle_with_acyclic_prefix(self):
        with self.assertRaises(CycleDetectedError):
            Hierarchy().arrange([row(1), row(2), row(3), row(4)], [(1, 2), (2, 3), (3, 2), (3, 4)])

    def test_empty_links_make_all_roots(self):
        result = Hierarchy().arrange([row(3), row(1), row(2)])
        self.assertEqual(result["roots"], [1, 2, 3])


class DeterminismAndImmutabilityTests(unittest.TestCase):
    def test_topological_layers(self):
        result = Hierarchy().arrange([row(4), row(3), row(2), row(1)], [(1, 3), (2, 3), (3, 4)])
        self.assertEqual(result["layers"], [[1, 2], [3], [4]])

    def test_topological_order_is_layer_flattening(self):
        result = Hierarchy().arrange([row(1), row(2), row(3)], [(1, 3), (2, 3)])
        self.assertEqual(result["topological_order"], [1, 2, 3])

    def test_parent_links_sorted(self):
        result = Hierarchy().arrange([row(1), row(2), row(3), row(4)], [(3, 4), (1, 2), (2, 4)])
        self.assertEqual(result["parent_links"], [[1, 2], [2, 4], [3, 4]])

    def test_nodes_sorted_by_sequence(self):
        result = Hierarchy().arrange([row(3), row(1), row(2)])
        self.assertEqual([node["sequence"] for node in result["nodes"]], [1, 2, 3])

    def test_arrangement_id_stable_on_repeat(self):
        engine = Hierarchy()
        first = engine.arrange([row(1), row(2)], [(1, 2)])
        second = engine.arrange([row(1), row(2)], [(1, 2)])
        self.assertEqual(first["arrangement_id"], second["arrangement_id"])

    def test_arrangement_id_independent_of_record_input_order(self):
        first = Hierarchy().arrange([row(1), row(2), row(3)], [(1, 3), (2, 3)])
        second = Hierarchy().arrange([row(3), row(1), row(2)], [(2, 3), (1, 3)])
        self.assertEqual(first["arrangement_id"], second["arrangement_id"])

    def test_arrangement_id_independent_of_parent_link_input_order(self):
        first = Hierarchy().arrange([row(1), row(2), row(3)], [(1, 3), (2, 3)])
        second = Hierarchy().arrange([row(1), row(2), row(3)], [(2, 3), (1, 3)])
        self.assertEqual(first["arrangement_id"], second["arrangement_id"])

    def test_input_ordinal_preserved(self):
        result = Hierarchy().arrange([row(2), row(1)])
        nodes = {item["sequence"]: item for item in result["nodes"]}
        self.assertEqual(nodes[2]["input_ordinal"], 0)
        self.assertEqual(nodes[1]["input_ordinal"], 1)

    def test_input_records_not_mutated(self):
        records = [row(1), row(2)]
        before = copy.deepcopy(records)
        Hierarchy().arrange(records, [(1, 2)])
        self.assertEqual(records, before)

    def test_nested_record_payloads_not_mutated(self):
        records = [row(1, result={"nested": [1, {"x": "y"}]})]
        before = copy.deepcopy(records)
        Hierarchy().arrange(records)
        self.assertEqual(records, before)

    def test_no_extra_fields_added_to_input(self):
        records = [row(1)]
        Hierarchy().arrange(records)
        self.assertEqual(tuple(records[0].keys()), FIELD_ORDER)

    def test_empty_arrangement(self):
        result = Hierarchy().arrange([])
        self.assertEqual(result["node_count"], 0)
        self.assertEqual(result["edge_count"], 0)
        self.assertEqual(result["roots"], [])
        self.assertEqual(result["layers"], [])

    def test_empty_arrangement_has_stable_id(self):
        a = Hierarchy().arrange([])
        b = Hierarchy().arrange([])
        self.assertEqual(a["arrangement_id"], b["arrangement_id"])

    def test_node_and_edge_counts(self):
        result = Hierarchy().arrange([row(1), row(2), row(3)], [(1, 2), (1, 3)])
        self.assertEqual((result["node_count"], result["edge_count"]), (3, 2))

    def test_wrapper_function(self):
        result = module.arrange_records([row(1), row(2)], [(1, 2)])
        self.assertEqual(result["topological_order"], [1, 2])

    def test_non_list_record_collection_rejected(self):
        with self.assertRaises(RecordValidationError):
            Hierarchy().arrange({1: row(1)})

    def test_non_list_link_collection_rejected(self):
        with self.assertRaises(ParentLinkError):
            Hierarchy().arrange([row(1), row(2)], {"link": (1, 2)})


if __name__ == "__main__":
    unittest.main(verbosity=2)
