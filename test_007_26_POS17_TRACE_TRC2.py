from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).resolve().parents[1] / "007.26_POS17_TRACE_TRC.py"
spec = importlib.util.spec_from_file_location("prime_trace_candidate", MODULE_PATH)
trace_module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(trace_module)
ProvenanceRecorder = trace_module.ProvenanceRecorder
TraceError = trace_module.TraceError


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def registry_envelope(registry_id: str, entries: list[dict]) -> dict:
    registry = {
        "schema_id": "prime-link-kind-registry",
        "schema_version": "1.0.0",
        "registry_id": registry_id,
        "registry_version": "1.0.0",
        "canonicalization_id": "PRIME-TEST-CJSON-v1",
        "entries": entries,
    }
    encoded = json.dumps(registry, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    registry["content_digest"] = sha(encoded)
    return registry


def base_request() -> dict:
    record_bytes = b'{"SEQUENCE":2,"MODE":0,"SOURCE":"claim-2"}'
    evidence_bytes = b"sample evidence bytes"
    link_bytes = b'{"link_id":"L-1","kind":"PROVENANCE"}'
    return {
        "trace_id": "TRACE-TEST-001",
        "root_node_id": "record:2",
        "nodes": [
            {"node_id": "record:2", "node_kind": "RECORD", "sequence": 2,
             "content_bytes": record_bytes, "content_sha256": sha(record_bytes)},
            {"node_id": "artifact:A", "node_kind": "ARTIFACT",
             "content_bytes": evidence_bytes, "content_sha256": sha(evidence_bytes)},
        ],
        "edges": [
            {"link_id": "L-1", "source_node_id": "record:2", "target_node_id": "artifact:A",
             "link_kind_id": "SOURCE_PROVENANCE", "registry_id": "LINK-KINDS",
             "registry_version": "1.0.0", "link_bytes": link_bytes, "link_sha256": sha(link_bytes)},
        ],
        "link_kind_registry": registry_envelope("LINK-KINDS", [
            {"entry_id": "SOURCE_PROVENANCE", "relation_class": "PROVENANCE", "enabled": True},
            {"entry_id": "DEPENDENCY", "relation_class": "DEPENDENCY", "enabled": True},
        ]),
        "limits": {"max_nodes": 10, "max_edges": 10, "max_depth": 5, "max_total_bytes": 10000},
    }


class TraceTests(unittest.TestCase):
    def setUp(self):
        self.engine = ProvenanceRecorder()

    def test_valid_lineage_returns_root_and_source(self):
        out = self.engine.execute(base_request())
        self.assertEqual(out["slot_outcome"], "FIRED")
        self.assertEqual(out["trace_manifest"]["node_order"], ["record:2", "artifact:A"])
        self.assertEqual(out["trace_manifest"]["edge_order"], ["L-1"])

    def test_output_digest_is_deterministic_under_input_order(self):
        a = base_request()
        b = base_request()
        b["nodes"] = list(reversed(b["nodes"]))
        b["edges"] = list(reversed(b["edges"]))
        self.assertEqual(self.engine.trace(a)["trace_sha256"], self.engine.trace(b)["trace_sha256"])

    def test_root_missing_rejected(self):
        req = base_request()
        req["root_node_id"] = "missing"
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_ROOT_NOT_FOUND")

    def test_node_hash_is_recomputed(self):
        req = base_request()
        req["nodes"][0]["content_sha256"] = "0" * 64
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_NODE_HASH_MISMATCH")

    def test_link_hash_is_recomputed(self):
        req = base_request()
        req["edges"][0]["link_sha256"] = "0" * 64
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_EDGE_HASH_MISMATCH")

    def test_unknown_link_kind_rejected(self):
        req = base_request()
        req["edges"][0]["link_kind_id"] = "UNKNOWN"
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_LINK_KIND_UNKNOWN")

    def test_disabled_link_kind_rejected(self):
        req = base_request()
        req["link_kind_registry"]["entries"][0]["enabled"] = False
        req["link_kind_registry"].pop("content_digest")
        body = dict(req["link_kind_registry"])
        req["link_kind_registry"]["content_digest"] = sha(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8"))
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_LINK_KIND_UNKNOWN")

    def test_missing_endpoint_rejected(self):
        req = base_request()
        req["edges"][0]["target_node_id"] = "absent"
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_ENDPOINT_NOT_FOUND")

    def test_provenance_cycle_rejected(self):
        req = base_request()
        raw = b"reverse provenance edge"
        req["edges"].append({
            "link_id": "L-2", "source_node_id": "artifact:A", "target_node_id": "record:2",
            "link_kind_id": "SOURCE_PROVENANCE", "registry_id": "LINK-KINDS",
            "registry_version": "1.0.0", "link_bytes": raw, "link_sha256": sha(raw),
        })
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_CYCLE_DETECTED")

    def test_zero_depth_limit_allows_root_but_rejects_children(self):
        req = base_request()
        req["limits"]["max_depth"] = 0
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_LIMIT_EXCEEDED")

    def test_zero_edge_limit_allows_no_edges_only(self):
        req = base_request()
        req["limits"]["max_edges"] = 0
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_LIMIT_EXCEEDED")

    def test_total_bytes_limit_enforced(self):
        req = base_request()
        req["limits"]["max_total_bytes"] = 5
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_LIMIT_EXCEEDED")

    def test_registry_digest_is_recomputed(self):
        req = base_request()
        req["link_kind_registry"]["content_digest"] = "0" * 64
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_REGISTRY_DIGEST_MISMATCH")

    def test_registry_version_must_match_link(self):
        req = base_request()
        req["edges"][0]["registry_version"] = "2.0.0"
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_REGISTRY_UNPINNED")

    def test_non_provenance_edge_is_not_traversed(self):
        req = base_request()
        raw = b"dependency edge bytes"
        req["edges"][0]["link_kind_id"] = "DEPENDENCY"
        req["edges"][0]["link_bytes"] = raw
        req["edges"][0]["link_sha256"] = sha(raw)
        out = self.engine.trace(req)
        self.assertEqual(out["trace_manifest"]["node_order"], ["record:2"])
        self.assertEqual(out["trace_manifest"]["edge_order"], [])

    def test_authenticity_is_not_claimed(self):
        out = self.engine.trace(base_request())
        checks = out["trace_manifest"]["checks"]
        self.assertEqual(checks["signature_authenticity"], "NOT_ASSESSED_BY_TRACE")
        self.assertEqual(checks["truth_assessment"], "NOT_PERFORMED")

    def test_trace_performs_no_writes(self):
        out = self.engine.trace(base_request())
        self.assertEqual(out["trace_manifest"]["side_effects"]["record_mutation"], "NOT_PERFORMED")
        self.assertEqual(out["trace_manifest"]["side_effects"]["ledger_write"], "NOT_PERFORMED")

    def test_input_not_mutated(self):
        req = base_request()
        original_nodes = [dict(n) for n in req["nodes"]]
        original_edges = [dict(e) for e in req["edges"]]
        self.engine.trace(req)
        self.assertEqual(req["nodes"], original_nodes)
        self.assertEqual(req["edges"], original_edges)

    def test_duplicate_nodes_rejected(self):
        req = base_request()
        req["nodes"].append(dict(req["nodes"][0]))
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_DUPLICATE_NODE")

    def test_boolean_limit_rejected_as_integer(self):
        req = base_request()
        req["limits"]["max_nodes"] = True
        with self.assertRaises(TraceError) as cm:
            self.engine.trace(req)
        self.assertEqual(cm.exception.code, "TRACE_INPUT_INVALID")


if __name__ == "__main__":
    unittest.main(verbosity=2)
