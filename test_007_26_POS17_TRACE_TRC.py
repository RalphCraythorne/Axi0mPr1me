from __future__ import annotations

import copy
import hashlib
import importlib.util
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "007.26_POS17_TRACE_TRC.py"
SPEC = importlib.util.spec_from_file_location("prime_trace_006_candidate", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Could not load TRACE implementation")
TRACE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = TRACE
SPEC.loader.exec_module(TRACE)

ProvenanceRecorder = TRACE.ProvenanceRecorder
TraceError = TRACE.TraceError


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(obj) -> bytes:
    import json
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def make_registry(entries=None):
    if entries is None:
        entries = [
            {"entry_id": "LK-PROV", "relation_class": "PROVENANCE", "enabled": True},
            {"entry_id": "LK-EVID", "relation_class": "EVIDENCE", "enabled": True},
            {"entry_id": "LK-DEP", "relation_class": "DEPENDENCY", "enabled": True},
            {"entry_id": "LK-DISABLED", "relation_class": "PROVENANCE", "enabled": False},
        ]
    body = {
        "schema_id": "prime-link-kind-registry",
        "schema_version": "0.1.0-test-only",
        "registry_id": "TEST-LINK-KINDS",
        "registry_version": "1.0.0-test-only",
        "canonicalization_id": "PRIME_TEST_ONLY_SORTED_JSON_UTF8_V1",
        "entries": entries,
    }
    return {**body, "content_digest": sha(json_bytes(body))}


def node(node_id: str, content: bytes, *, node_kind="ARTIFACT", sequence=None):
    item = {
        "node_id": node_id,
        "node_kind": node_kind,
        "content_bytes": content,
        "content_sha256": sha(content),
    }
    if sequence is not None:
        item["sequence"] = sequence
    return item


def edge(link_id: str, source: str, target: str, *, kind="LK-PROV", content: bytes | None = None, registry=None):
    registry = registry or make_registry()
    content = content if content is not None else f"link:{link_id}".encode()
    return {
        "link_id": link_id,
        "source_node_id": source,
        "target_node_id": target,
        "link_kind_id": kind,
        "registry_id": registry["registry_id"],
        "registry_version": registry["registry_version"],
        "link_bytes": content,
        "link_sha256": sha(content),
    }


def request(*, nodes=None, edges=None, limits=None, registry=None, root_node_id=None):
    registry = registry or make_registry()
    if nodes is None:
        nodes = [
            node("LOG:000001", b"record-1", node_kind="RECORD", sequence=1),
            node("ART:source-A", b"source artifact A"),
            node("RCP:evidence-A", b"receipt A", node_kind="EVIDENCE_RECEIPT"),
        ]
    if edges is None:
        edges = [
            edge("LNK:001", "LOG:000001", "ART:source-A", registry=registry),
            edge("LNK:002", "ART:source-A", "RCP:evidence-A", registry=registry),
        ]
    if root_node_id is None:
        root_node_id = nodes[0]["node_id"] if nodes else "LOG:000001"
    return {
        "trace_id": "TRACE-TEST-001",
        "root_node_id": root_node_id,
        "nodes": nodes,
        "edges": edges,
        "link_kind_registry": registry,
        "limits": limits or {"max_nodes": 20, "max_edges": 20, "max_depth": 10, "max_total_bytes": 10000},
    }


class TraceIdentityTests(unittest.TestCase):
    def setUp(self):
        self.engine = ProvenanceRecorder()

    def test_canonical_identity_and_position(self):
        self.assertEqual(TRACE.CANONICAL_ENGINE_ID, "006")
        self.assertEqual(TRACE.CANONICAL_NAME, "TRACE")
        self.assertEqual(TRACE.CANONICAL_STEP_NO, 17)
        self.assertEqual(TRACE.ENGINE_CLASS, "SKILL")
        self.assertEqual(TRACE.BINDING_CLASS, "ProvenanceRecorder")
        self.assertEqual(self.engine.CANONICAL_ENGINE_ID, "006")
        self.assertEqual(self.engine.CANONICAL_STEP_NO, 17)

    def test_execute_aliases_trace(self):
        req = request()
        self.assertEqual(self.engine.execute(req), self.engine.trace(req))

    def test_successful_manifest_is_test_only_and_position_17(self):
        result = self.engine.trace(request())
        manifest = result["trace_manifest"]
        self.assertEqual(result["slot_outcome"], "FIRED")
        self.assertEqual(manifest["engine"]["canonical_engine_id"], "006")
        self.assertEqual(manifest["engine"]["canonical_step_no"], 17)
        self.assertEqual(manifest["engine"]["execution_profile"], "TEST_ONLY")

    def test_output_preserves_exact_node_refs_and_hashes(self):
        manifest = self.engine.trace(request())["trace_manifest"]
        self.assertEqual([x["node_id"] for x in manifest["lineage_node_refs"]], ["LOG:000001", "ART:source-A", "RCP:evidence-A"])
        self.assertEqual(manifest["lineage_node_refs"][0]["content_sha256"], sha(b"record-1"))

    def test_output_preserves_exact_link_refs_and_hashes(self):
        manifest = self.engine.trace(request())["trace_manifest"]
        self.assertEqual([x["link_id"] for x in manifest["lineage_link_refs"]], ["LNK:001", "LNK:002"])
        self.assertEqual(manifest["lineage_link_refs"][0]["link_sha256"], sha(b"link:LNK:001"))

    def test_explicit_non_assessment_boundaries(self):
        checks = self.engine.trace(request())["trace_manifest"]["checks"]
        self.assertEqual(checks["signature_authenticity"], "NOT_ASSESSED_BY_TRACE")
        self.assertEqual(checks["truth_assessment"], "NOT_PERFORMED")
        self.assertEqual(checks["causal_assessment"], "NOT_PERFORMED_BY_TRACE")

    def test_no_canonical_record_mutation_or_persistence(self):
        manifest = self.engine.trace(request())["trace_manifest"]
        self.assertEqual(manifest["side_effects"], {
            "record_mutation": "NOT_PERFORMED",
            "ledger_write": "NOT_PERFORMED",
            "event_persistence": "NOT_PERFORMED",
            "promotion": "NOT_PERFORMED",
        })


class TraceGraphTests(unittest.TestCase):
    def setUp(self):
        self.engine = ProvenanceRecorder()

    def test_only_provenance_edges_are_traversed(self):
        reg = make_registry()
        nodes = [node("R", b"r", node_kind="RECORD", sequence=1), node("A", b"a"), node("B", b"b")]
        edges = [edge("P", "R", "A", kind="LK-PROV", registry=reg), edge("E", "R", "B", kind="LK-EVID", registry=reg)]
        manifest = self.engine.trace(request(nodes=nodes, edges=edges, registry=reg))["trace_manifest"]
        self.assertEqual(manifest["node_order"], ["R", "A"])
        self.assertEqual(manifest["edge_order"], ["P"])
        self.assertEqual([x["link_id"] for x in manifest["edges"]], ["P"])

    def test_dependency_edge_is_not_followed(self):
        reg = make_registry()
        nodes = [node("R", b"r"), node("D", b"d")]
        edges = [edge("D1", "R", "D", kind="LK-DEP", registry=reg)]
        result = self.engine.trace(request(nodes=nodes, edges=edges, registry=reg, root_node_id="R"))
        self.assertEqual(result["trace_manifest"]["node_order"], ["R"])

    def test_deterministic_order_independent_of_input_edge_order(self):
        reg = make_registry()
        nodes = [node("R", b"r"), node("B", b"b"), node("A", b"a")]
        e1 = edge("02", "R", "B", registry=reg)
        e2 = edge("01", "R", "A", registry=reg)
        a = self.engine.trace(request(nodes=nodes, edges=[e1, e2], registry=reg))["trace_manifest"]
        b = self.engine.trace(request(nodes=nodes, edges=[e2, e1], registry=reg))["trace_manifest"]
        self.assertEqual(a["node_order"], b["node_order"])
        self.assertEqual(a["edge_order"], b["edge_order"])

    def test_cycle_is_rejected(self):
        reg = make_registry()
        nodes = [node("R", b"r"), node("A", b"a"), node("B", b"b")]
        edges = [edge("01", "R", "A", registry=reg), edge("02", "A", "B", registry=reg), edge("03", "B", "R", registry=reg)]
        with self.assertRaises(TraceError) as caught:
            self.engine.trace(request(nodes=nodes, edges=edges, registry=reg))
        self.assertEqual(caught.exception.code, "TRACE_CYCLE_DETECTED")

    def test_non_provenance_cycle_does_not_fail_trace(self):
        reg = make_registry()
        nodes = [node("R", b"r"), node("A", b"a")]
        edges = [edge("01", "R", "A", kind="LK-EVID", registry=reg), edge("02", "A", "R", kind="LK-EVID", registry=reg)]
        result = self.engine.trace(request(nodes=nodes, edges=edges, registry=reg, root_node_id="R"))
        self.assertEqual(result["trace_manifest"]["node_order"], ["R"])
        self.assertEqual(result["trace_manifest"]["edges"], [])

    def test_unreachable_nodes_are_not_in_manifest(self):
        nodes = [node("R", b"r"), node("UNREACHABLE", b"x")]
        manifest = self.engine.trace(request(nodes=nodes, edges=[], root_node_id="R"))["trace_manifest"]
        self.assertEqual(manifest["node_order"], ["R"])
        self.assertEqual(manifest["counts"]["nodes"], 1)

    def test_empty_edge_set_is_valid(self):
        nodes = [node("R", b"r", node_kind="RECORD", sequence=1)]
        manifest = self.engine.trace(request(nodes=nodes, edges=[], root_node_id="R"))["trace_manifest"]
        self.assertEqual(manifest["node_order"], ["R"])
        self.assertEqual(manifest["edge_order"], [])

    def test_deep_graph_is_iterative_and_respects_declared_depth(self):
        nodes = [node(f"N{i}", f"{i}".encode()) for i in range(1200)]
        edges = [edge(f"E{i:04d}", f"N{i}", f"N{i+1}") for i in range(1199)]
        limits = {"max_nodes": 1300, "max_edges": 1300, "max_depth": 1200, "max_total_bytes": 100000}
        manifest = self.engine.trace(request(nodes=nodes, edges=edges, limits=limits, root_node_id="N0"))["trace_manifest"]
        self.assertEqual(len(manifest["node_order"]), 1200)
        self.assertEqual(manifest["node_order"][-1], "N1199")


class TraceValidationTests(unittest.TestCase):
    def setUp(self):
        self.engine = ProvenanceRecorder()

    def assert_code(self, req, code):
        with self.assertRaises(TraceError) as caught:
            self.engine.trace(req)
        self.assertEqual(caught.exception.code, code)

    def test_non_mapping_request_rejected(self):
        with self.assertRaises(TraceError) as caught:
            self.engine.trace([])
        self.assertEqual(caught.exception.code, "TRACE_INPUT_INVALID")

    def test_missing_request_field_rejected(self):
        req = request()
        del req["trace_id"]
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_extra_request_field_rejected(self):
        req = request()
        req["mode"] = 0
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_invalid_limits_rejected(self):
        req = request(limits={"max_nodes": True, "max_edges": 1, "max_depth": 1, "max_total_bytes": 10})
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_extra_limit_field_rejected(self):
        req = request()
        req["limits"]["max_files"] = 5
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_root_not_found_rejected(self):
        req = request()
        req["root_node_id"] = "MISSING"
        self.assert_code(req, "TRACE_ROOT_NOT_FOUND")

    def test_duplicate_nodes_rejected(self):
        req = request()
        req["nodes"].append(copy.deepcopy(req["nodes"][0]))
        self.assert_code(req, "TRACE_DUPLICATE_NODE")

    def test_node_hash_mismatch_rejected(self):
        req = request()
        req["nodes"][0]["content_sha256"] = "0" * 64
        self.assert_code(req, "TRACE_NODE_HASH_MISMATCH")

    def test_record_sequence_required(self):
        req = request(nodes=[node("R", b"record", node_kind="RECORD")], edges=[], root_node_id="R")
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_boolean_record_sequence_rejected(self):
        req = request(nodes=[node("R", b"record", node_kind="RECORD", sequence=True)], edges=[], root_node_id="R")
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_edge_endpoint_missing_rejected(self):
        req = request()
        req["edges"][0]["target_node_id"] = "MISSING"
        self.assert_code(req, "TRACE_ENDPOINT_NOT_FOUND")

    def test_duplicate_link_id_rejected(self):
        req = request()
        req["edges"].append(copy.deepcopy(req["edges"][0]))
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_edge_hash_mismatch_rejected(self):
        req = request()
        req["edges"][0]["link_sha256"] = "0" * 64
        self.assert_code(req, "TRACE_EDGE_HASH_MISMATCH")

    def test_duplicate_registry_entry_id_rejected(self):
        entries = [
            {"entry_id": "DUP", "relation_class": "PROVENANCE", "enabled": True},
            {"entry_id": "DUP", "relation_class": "EVIDENCE", "enabled": True},
        ]
        req = request(registry=make_registry(entries))
        self.assert_code(req, "TRACE_REGISTRY_UNPINNED")

    def test_registry_enabled_value_must_be_boolean(self):
        entries = [{"entry_id": "LK-PROV", "relation_class": "PROVENANCE", "enabled": 1}]
        req = request(registry=make_registry(entries))
        self.assert_code(req, "TRACE_REGISTRY_UNPINNED")

    def test_edge_registry_id_mismatch_rejected(self):
        req = request()
        req["edges"][0]["registry_id"] = "OTHER-REGISTRY"
        self.assert_code(req, "TRACE_REGISTRY_UNPINNED")

    def test_unreachable_provenance_cycle_is_not_in_root_trace(self):
        reg = make_registry()
        nodes = [node("R", b"root"), node("X", b"x"), node("Y", b"y")]
        edges = [edge("X1", "X", "Y", registry=reg), edge("X2", "Y", "X", registry=reg)]
        result = ProvenanceRecorder().trace(request(nodes=nodes, edges=edges, registry=reg, root_node_id="R"))
        self.assertEqual(result["trace_manifest"]["node_order"], ["R"])
        self.assertEqual(result["trace_manifest"]["edge_order"], [])

    def test_root_only_graph_accepts_zero_max_depth(self):
        req = request(
            nodes=[node("R", b"root")],
            edges=[],
            root_node_id="R",
            limits={"max_nodes": 1, "max_edges": 0, "max_depth": 0, "max_total_bytes": 4},
        )
        manifest = self.engine.trace(req)["trace_manifest"]
        self.assertEqual(manifest["node_order"], ["R"])

    def test_unreachable_node_bytes_still_count_against_total_budget(self):
        req = request(
            nodes=[node("R", b"r"), node("UNREACHABLE", b"this is much more than four bytes")],
            edges=[],
            root_node_id="R",
            limits={"max_nodes": 2, "max_edges": 0, "max_depth": 0, "max_total_bytes": 4},
        )
        self.assert_code(req, "TRACE_LIMIT_EXCEEDED")

    def test_manifest_digest_recomputes(self):
        import json
        manifest = self.engine.trace(request())["trace_manifest"]
        expected = hashlib.sha256(json.dumps(manifest, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()
        result = self.engine.trace(request())
        self.assertEqual(result["trace_sha256"], expected)

    def test_registry_digest_mismatch_rejected(self):
        req = request()
        req["link_kind_registry"]["content_digest"] = "0" * 64
        self.assert_code(req, "TRACE_REGISTRY_DIGEST_MISMATCH")

    def test_unknown_link_kind_rejected(self):
        req = request()
        req["edges"][0]["link_kind_id"] = "NOT-REGISTERED"
        self.assert_code(req, "TRACE_LINK_KIND_UNKNOWN")

    def test_disabled_link_kind_rejected(self):
        req = request()
        req["edges"][0]["link_kind_id"] = "LK-DISABLED"
        self.assert_code(req, "TRACE_LINK_KIND_UNKNOWN")

    def test_registry_version_mismatch_rejected(self):
        req = request()
        req["edges"][0]["registry_version"] = "2.0"
        self.assert_code(req, "TRACE_REGISTRY_UNPINNED")

    def test_non_bytes_node_content_rejected(self):
        req = request()
        req["nodes"][0]["content_bytes"] = "text not bytes"
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_non_bytes_edge_content_rejected(self):
        req = request()
        req["edges"][0]["link_bytes"] = "text not bytes"
        self.assert_code(req, "TRACE_INPUT_INVALID")

    def test_node_count_limit_enforced(self):
        req = request(limits={"max_nodes": 1, "max_edges": 20, "max_depth": 10, "max_total_bytes": 10000})
        self.assert_code(req, "TRACE_LIMIT_EXCEEDED")

    def test_edge_count_limit_enforced(self):
        req = request(limits={"max_nodes": 20, "max_edges": 1, "max_depth": 10, "max_total_bytes": 10000})
        self.assert_code(req, "TRACE_LIMIT_EXCEEDED")

    def test_total_bytes_limit_enforced(self):
        req = request(limits={"max_nodes": 20, "max_edges": 20, "max_depth": 10, "max_total_bytes": 1})
        self.assert_code(req, "TRACE_LIMIT_EXCEEDED")

    def test_depth_limit_enforced(self):
        req = request(limits={"max_nodes": 20, "max_edges": 20, "max_depth": 1, "max_total_bytes": 10000})
        self.assert_code(req, "TRACE_LIMIT_EXCEEDED")

    def test_input_request_is_not_mutated(self):
        req = request()
        original = copy.deepcopy(req)
        self.engine.trace(req)
        self.assertEqual(req, original)


if __name__ == "__main__":
    unittest.main(verbosity=2)
