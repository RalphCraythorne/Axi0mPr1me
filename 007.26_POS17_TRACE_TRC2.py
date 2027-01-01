"""PRIME canonical engine 006 — TRACE, firing position 17.

TEST_ONLY candidate implementation. This module is deliberately pure: it does
not write records, persist events, authenticate signatures, or promote claims.
Python standard library only; compatible with Python 3.11+.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping, Sequence
from typing import Any

CANONICAL_ENGINE_ID = "006"
CANONICAL_NAME = "TRACE"
CANONICAL_STEP_NO = 17
ENGINE_CLASS = "SKILL"
BINDING_CLASS = "ProvenanceRecorder"
IMPLEMENTATION_VERSION = "0.1.1-test-only"
EXECUTION_PROFILE = "TEST_ONLY"

_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class TraceError(ValueError):
    """Contract failure with a stable machine-readable error code."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def _text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise TraceError("TRACE_INPUT_INVALID", f"{field} must be a non-empty string")
    return value


def _positive_int(value: Any, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise TraceError("TRACE_INPUT_INVALID", f"{field} must be a positive integer")
    return value


def _nonnegative_int(value: Any, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise TraceError("TRACE_INPUT_INVALID", f"{field} must be a non-negative integer")
    return value


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _digest(value: Any, field: str) -> str:
    if not isinstance(value, str) or not _SHA256_RE.fullmatch(value):
        raise TraceError("TRACE_INPUT_INVALID", f"{field} must be a lowercase SHA-256 hex digest")
    return value


def _json_bytes(value: Any) -> bytes:
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise TraceError("TRACE_INPUT_INVALID", f"Value is not canonical-JSON compatible: {exc}") from exc


def _require_exact_keys(obj: Mapping[str, Any], required: set[str], field: str) -> None:
    missing = required - set(obj)
    extra = set(obj) - required
    if missing or extra:
        raise TraceError(
            "TRACE_INPUT_INVALID",
            f"{field} keys invalid; missing={sorted(missing)}, extra={sorted(extra)}",
        )


def _normalise_registry(registry: Any) -> tuple[str, str, str, dict[str, dict[str, Any]]]:
    if not isinstance(registry, Mapping):
        raise TraceError("TRACE_REGISTRY_UNPINNED", "link_kind_registry is required")
    envelope_keys = {
        "schema_id", "schema_version", "registry_id", "registry_version",
        "canonicalization_id", "entries", "content_digest",
    }
    _require_exact_keys(registry, envelope_keys, "link_kind_registry")
    for key in ("schema_id", "schema_version", "registry_id", "registry_version", "canonicalization_id"):
        _text(registry[key], f"link_kind_registry.{key}")
    registry_id = registry["registry_id"]
    registry_version = registry["registry_version"]
    entries = registry["entries"]
    if not isinstance(entries, list):
        raise TraceError("TRACE_REGISTRY_UNPINNED", "registry entries must be a list")
    digest_body = {key: registry[key] for key in envelope_keys if key != "content_digest"}
    actual_digest = _sha256(_json_bytes(digest_body))
    supplied_digest = _digest(registry["content_digest"], "link_kind_registry.content_digest")
    if supplied_digest != actual_digest:
        raise TraceError("TRACE_REGISTRY_DIGEST_MISMATCH", "link-kind registry content digest mismatch")
    by_id: dict[str, dict[str, Any]] = {}
    for index, entry in enumerate(entries):
        if not isinstance(entry, Mapping):
            raise TraceError("TRACE_REGISTRY_UNPINNED", f"registry entry {index} is not an object")
        _require_exact_keys(entry, {"entry_id", "relation_class", "enabled"}, f"registry entry {index}")
        entry_id = _text(entry["entry_id"], f"registry entry {index}.entry_id")
        relation_class = _text(entry["relation_class"], f"registry entry {index}.relation_class")
        if not isinstance(entry["enabled"], bool):
            raise TraceError("TRACE_REGISTRY_UNPINNED", f"registry entry {entry_id}.enabled must be boolean")
        if entry_id in by_id:
            raise TraceError("TRACE_REGISTRY_UNPINNED", f"duplicate link kind: {entry_id}")
        by_id[entry_id] = {
            "entry_id": entry_id,
            "relation_class": relation_class,
            "enabled": entry["enabled"],
        }
    return registry_id, registry_version, supplied_digest, by_id


def _normalise_nodes(nodes: Any, max_nodes: int) -> dict[str, dict[str, Any]]:
    if not isinstance(nodes, list):
        raise TraceError("TRACE_INPUT_INVALID", "nodes must be a list")
    if len(nodes) > max_nodes:
        raise TraceError("TRACE_LIMIT_EXCEEDED", "node count exceeds declared limit")
    result: dict[str, dict[str, Any]] = {}
    for index, item in enumerate(nodes):
        if not isinstance(item, Mapping):
            raise TraceError("TRACE_INPUT_INVALID", f"node {index} must be an object")
        allowed = {"node_id", "node_kind", "content_bytes", "content_sha256", "sequence"}
        if set(item) - allowed or not {"node_id", "node_kind", "content_bytes", "content_sha256"}.issubset(item):
            raise TraceError("TRACE_INPUT_INVALID", f"node {index} has missing or extra fields")
        node_id = _text(item["node_id"], f"node {index}.node_id")
        if node_id in result:
            raise TraceError("TRACE_DUPLICATE_NODE", f"duplicate node_id: {node_id}")
        node_kind = _text(item["node_kind"], f"node {node_id}.node_kind")
        content = item["content_bytes"]
        if not isinstance(content, bytes):
            raise TraceError("TRACE_INPUT_INVALID", f"node {node_id}.content_bytes must be bytes")
        supplied_hash = _digest(item["content_sha256"], f"node {node_id}.content_sha256")
        actual_hash = _sha256(content)
        if supplied_hash != actual_hash:
            raise TraceError("TRACE_NODE_HASH_MISMATCH", f"node content hash mismatch: {node_id}")
        sequence = item.get("sequence")
        if node_kind == "RECORD":
            _positive_int(sequence, f"node {node_id}.sequence")
        elif sequence is not None:
            _positive_int(sequence, f"node {node_id}.sequence")
        result[node_id] = {
            "node_id": node_id,
            "node_kind": node_kind,
            "content_sha256": actual_hash,
            "content_bytes_length": len(content),
            "sequence": sequence,
        }
    return result


def _normalise_edges(
    edges: Any,
    nodes: Mapping[str, dict[str, Any]],
    registry_id: str,
    registry_version: str,
    registry_entries: Mapping[str, dict[str, Any]],
    max_edges: int,
) -> list[dict[str, Any]]:
    if not isinstance(edges, list):
        raise TraceError("TRACE_INPUT_INVALID", "edges must be a list")
    if len(edges) > max_edges:
        raise TraceError("TRACE_LIMIT_EXCEEDED", "edge count exceeds declared limit")
    normalised: list[dict[str, Any]] = []
    seen: set[str] = set()
    for index, item in enumerate(edges):
        if not isinstance(item, Mapping):
            raise TraceError("TRACE_INPUT_INVALID", f"edge {index} must be an object")
        required = {
            "link_id", "source_node_id", "target_node_id", "link_kind_id",
            "registry_id", "registry_version", "link_bytes", "link_sha256",
        }
        _require_exact_keys(item, required, f"edge {index}")
        link_id = _text(item["link_id"], f"edge {index}.link_id")
        if link_id in seen:
            raise TraceError("TRACE_INPUT_INVALID", f"duplicate link_id: {link_id}")
        seen.add(link_id)
        source_id = _text(item["source_node_id"], f"edge {link_id}.source_node_id")
        target_id = _text(item["target_node_id"], f"edge {link_id}.target_node_id")
        if source_id not in nodes or target_id not in nodes:
            raise TraceError("TRACE_ENDPOINT_NOT_FOUND", f"link endpoint missing: {link_id}")
        if item["registry_id"] != registry_id or item["registry_version"] != registry_version:
            raise TraceError("TRACE_REGISTRY_UNPINNED", f"link registry mismatch: {link_id}")
        link_kind_id = _text(item["link_kind_id"], f"edge {link_id}.link_kind_id")
        kind = registry_entries.get(link_kind_id)
        if kind is None:
            raise TraceError("TRACE_LINK_KIND_UNKNOWN", f"unregistered link kind: {link_kind_id}")
        if not kind["enabled"]:
            raise TraceError("TRACE_LINK_KIND_UNKNOWN", f"disabled link kind: {link_kind_id}")
        link_bytes = item["link_bytes"]
        if not isinstance(link_bytes, bytes):
            raise TraceError("TRACE_INPUT_INVALID", f"edge {link_id}.link_bytes must be bytes")
        supplied_hash = _digest(item["link_sha256"], f"edge {link_id}.link_sha256")
        actual_hash = _sha256(link_bytes)
        if supplied_hash != actual_hash:
            raise TraceError("TRACE_EDGE_HASH_MISMATCH", f"link content hash mismatch: {link_id}")
        normalised.append({
            "link_id": link_id,
            "source_node_id": source_id,
            "target_node_id": target_id,
            "link_kind_id": link_kind_id,
            "relation_class": kind["relation_class"],
            "link_sha256": actual_hash,
            "link_bytes_length": len(link_bytes),
        })
    return sorted(normalised, key=lambda edge: edge["link_id"])


def _traverse(
    root_id: str,
    edges: Sequence[dict[str, Any]],
    max_depth: int,
) -> tuple[list[str], list[str]]:
    """Iterative deterministic DFS over PROVENANCE edges only.

    Iteration avoids Python recursion-limit failures on deep but otherwise
    policy-permitted graphs. Node/edge ordering is stable by link_id.
    """
    adjacency: dict[str, list[dict[str, Any]]] = {}
    for edge in edges:
        if edge["relation_class"] == "PROVENANCE":
            adjacency.setdefault(edge["source_node_id"], []).append(edge)
    for values in adjacency.values():
        values.sort(key=lambda edge: edge["link_id"])

    colour: dict[str, int] = {root_id: 1}  # 0 unseen, 1 active, 2 complete
    node_order: list[str] = [root_id]
    edge_order: list[str] = []
    # Frames are [node_id, depth, next_edge_index, sorted_outgoing_edges].
    stack: list[list[Any]] = [[root_id, 0, 0, adjacency.get(root_id, [])]]

    while stack:
        node_id, depth, edge_index, outgoing = stack[-1]
        if edge_index >= len(outgoing):
            colour[node_id] = 2
            stack.pop()
            continue

        edge = outgoing[edge_index]
        stack[-1][2] = edge_index + 1
        target_id = edge["target_node_id"]
        next_depth = depth + 1
        if next_depth > max_depth:
            raise TraceError("TRACE_LIMIT_EXCEEDED", "provenance depth exceeds declared limit")

        edge_order.append(edge["link_id"])
        state = colour.get(target_id, 0)
        if state == 1:
            raise TraceError("TRACE_CYCLE_DETECTED", f"provenance cycle detected at {target_id}")
        if state == 2:
            continue

        colour[target_id] = 1
        node_order.append(target_id)
        stack.append([target_id, next_depth, 0, adjacency.get(target_id, [])])

    return node_order, edge_order


class ProvenanceRecorder:
    """Canonical ID 006 / position 17 — deterministic provenance traversal."""

    CANONICAL_ENGINE_ID = CANONICAL_ENGINE_ID
    CANONICAL_STEP_NO = CANONICAL_STEP_NO
    NAME = CANONICAL_NAME
    CLASS = ENGINE_CLASS
    INPUTS = ("root_node_id", "nodes", "edges", "link_kind_registry", "limits")
    OUTPUTS = ("trace_manifest", "trace_sha256")

    def execute(self, request: Mapping[str, Any]) -> dict[str, Any]:
        return self.trace(request)

    def trace(self, request: Mapping[str, Any]) -> dict[str, Any]:
        if not isinstance(request, Mapping):
            raise TraceError("TRACE_INPUT_INVALID", "request must be an object")
        required = {"trace_id", "root_node_id", "nodes", "edges", "link_kind_registry", "limits"}
        _require_exact_keys(request, required, "request")
        trace_id = _text(request["trace_id"], "trace_id")
        root_id = _text(request["root_node_id"], "root_node_id")
        limits = request["limits"]
        if not isinstance(limits, Mapping):
            raise TraceError("TRACE_INPUT_INVALID", "limits must be an object")
        _require_exact_keys(limits, {"max_nodes", "max_edges", "max_depth", "max_total_bytes"}, "limits")
        max_nodes = _positive_int(limits["max_nodes"], "limits.max_nodes")
        max_edges = _nonnegative_int(limits["max_edges"], "limits.max_edges")
        max_depth = _nonnegative_int(limits["max_depth"], "limits.max_depth")
        max_total_bytes = _nonnegative_int(limits["max_total_bytes"], "limits.max_total_bytes")

        registry_id, registry_version, registry_digest, registry_entries = _normalise_registry(request["link_kind_registry"])
        nodes = _normalise_nodes(request["nodes"], max_nodes)
        if root_id not in nodes:
            raise TraceError("TRACE_ROOT_NOT_FOUND", f"root node not found: {root_id}")
        edges = _normalise_edges(
            request["edges"], nodes, registry_id, registry_version, registry_entries, max_edges
        )
        total_bytes = sum(n["content_bytes_length"] for n in nodes.values()) + sum(
            e["link_bytes_length"] for e in edges
        )
        if total_bytes > max_total_bytes:
            raise TraceError("TRACE_LIMIT_EXCEEDED", "total source bytes exceed declared limit")
        node_order, edge_order = _traverse(root_id, edges, max_depth)
        reachable = set(node_order)
        reachable_edges = set(edge_order)
        ordered_nodes = [nodes[node_id] for node_id in node_order]
        ordered_edges = [edge for edge in edges if edge["link_id"] in reachable_edges]
        manifest = {
            "schema_id": "prime-trace-manifest",
            "schema_version": "0.1.0",
            "trace_id": trace_id,
            "engine": {
                "canonical_engine_id": CANONICAL_ENGINE_ID,
                "canonical_name": CANONICAL_NAME,
                "canonical_step_no": CANONICAL_STEP_NO,
                "implementation_version": IMPLEMENTATION_VERSION,
                "execution_profile": EXECUTION_PROFILE,
            },
            "registry": {
                "registry_id": registry_id,
                "registry_version": registry_version,
                "content_digest": registry_digest,
                "signature_approval": "NOT_VERIFIED_BY_TRACE",
            },
            "root_node_id": root_id,
            "node_order": node_order,
            "edge_order": edge_order,
            "nodes": ordered_nodes,
            "edges": ordered_edges,
            "lineage_node_refs": [
                {
                    "node_id": node["node_id"],
                    "node_kind": node["node_kind"],
                    "content_sha256": node["content_sha256"],
                    "sequence": node["sequence"],
                }
                for node in ordered_nodes
            ],
            "lineage_link_refs": [
                {
                    "link_id": edge["link_id"],
                    "source_node_id": edge["source_node_id"],
                    "target_node_id": edge["target_node_id"],
                    "link_sha256": edge["link_sha256"],
                    "link_kind_id": edge["link_kind_id"],
                }
                for edge in ordered_edges
            ],
            "counts": {"nodes": len(reachable), "edges": len(reachable_edges)},
            "checks": {
                "node_bytes_sha256": "PASS",
                "link_bytes_sha256": "PASS",
                "registry_resolution": "PASS",
                "endpoint_resolution": "PASS",
                "source_log_reference_binding": "PRESERVED_AS_NODE_ID_AND_CONTENT_HASH",
                "provenance_link_binding": "PRESERVED_AS_LINK_ID_ENDPOINTS_AND_LINK_HASH",
                "cycle_check": "PASS",
                "signature_authenticity": "NOT_ASSESSED_BY_TRACE",
                "truth_assessment": "NOT_PERFORMED",
                "causal_assessment": "NOT_PERFORMED_BY_TRACE",
            },
            "side_effects": {
                "record_mutation": "NOT_PERFORMED",
                "ledger_write": "NOT_PERFORMED",
                "event_persistence": "NOT_PERFORMED",
                "promotion": "NOT_PERFORMED",
            },
        }
        digest = _sha256(_json_bytes(manifest))
        return {"trace_manifest": manifest, "trace_sha256": digest, "slot_outcome": "FIRED"}


__all__ = [
    "ProvenanceRecorder", "TraceError", "CANONICAL_ENGINE_ID", "CANONICAL_NAME",
    "CANONICAL_STEP_NO", "ENGINE_CLASS", "BINDING_CLASS", "IMPLEMENTATION_VERSION",
]
