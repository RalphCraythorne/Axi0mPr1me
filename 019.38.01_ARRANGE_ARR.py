"""PRIME Engine 019 ARRANGE — TEST_ONLY candidate.

Canonical identity: 019 ARRANGE
Firing position: 38
Class: ORC
Binding class proposed by the ratified master specification: Hierarchy

This module arranges references to canonical ten-field records as a stable,
acyclic directed graph. Structural parent links are external arrangement
metadata; they are not written into the PRIME record or confused with CAUSE.

The implementation is in-memory and has no persistence or ARC dispatch.
Its SHA-256 values are local deterministic identifiers, not signatures,
proof of truth, or a claim of conformance to the production serializer.
"""

from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Mapping
from typing import Any, Iterable

ENGINE_ID = "019"
ENGINE_NAME = "ARRANGE"
FIRING_POSITION = 38
ENGINE_CLASS = "ORC"
BINDING_CLASS = "Hierarchy"
CANDIDATE_VERSION = "0.1.0-test-only"

FIELD_ORDER = (
    "SEQUENCE",
    "LOCATION",
    "MODE",
    "SOURCE",
    "RELATION",
    "TARGET",
    "QUANTITY",
    "RESULT",
    "OBSERVATION",
    "CAUSE",
)


class ArrangeError(ValueError):
    """Base error for rejected arrangement inputs."""


class RecordValidationError(ArrangeError):
    """A supplied PRIME row does not meet the candidate input contract."""


class ParentLinkError(ArrangeError):
    """A supplied structural parent link is invalid."""


class CycleDetectedError(ArrangeError):
    """The proposed parent links contain at least one directed cycle."""


def _validate_json_value(value: Any, path: str = "$", depth: int = 0) -> None:
    """Reject non-JSON values and non-finite numbers without mutating input."""
    if depth > 64:
        raise RecordValidationError(f"maximum JSON nesting exceeded at {path}")
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise RecordValidationError(f"non-finite number at {path}")
        return
    if isinstance(value, list):
        for index, item in enumerate(value):
            _validate_json_value(item, f"{path}[{index}]", depth + 1)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise RecordValidationError(f"non-string object key at {path}")
            _validate_json_value(item, f"{path}.{key}", depth + 1)
        return
    raise RecordValidationError(
        f"unsupported JSON value type at {path}: {type(value).__name__}"
    )


def _stable_json_bytes(value: Any) -> bytes:
    """Candidate-local stable encoding; not the production PRIME serializer."""
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def _record_digest(record: Mapping[str, Any]) -> str:
    # Put the ten canonical values in fixed order. Nested JSON objects are
    # deterministically sorted by _stable_json_bytes; no source row is changed.
    values = [record[field] for field in FIELD_ORDER]
    return hashlib.sha256(_stable_json_bytes(values)).hexdigest()


def _validate_record(record: Any, ordinal: int) -> tuple[int, str]:
    if not isinstance(record, Mapping):
        raise RecordValidationError(f"record at input ordinal {ordinal} is not a mapping")
    supplied_keys = tuple(record.keys())
    if supplied_keys != FIELD_ORDER:
        raise RecordValidationError(
            f"record at input ordinal {ordinal} must contain exactly the ten fields "
            "in canonical order"
        )
    for field in FIELD_ORDER:
        _validate_json_value(record[field], f"record[{ordinal}].{field}")

    sequence = record["SEQUENCE"]
    if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence <= 0:
        raise RecordValidationError(
            f"record at input ordinal {ordinal} has invalid SEQUENCE"
        )

    mode = record["MODE"]
    if isinstance(mode, bool) or not isinstance(mode, int) or mode not in (0, 1):
        raise RecordValidationError(f"record {sequence} has invalid MODE")

    relation = record["RELATION"]
    if not isinstance(relation, str) or not relation or relation != relation.strip():
        raise RecordValidationError(f"record {sequence} has invalid RELATION token")

    cause = record["CAUSE"]
    if cause != "NONE":
        if isinstance(cause, bool) or not isinstance(cause, int):
            raise RecordValidationError(f"record {sequence} has invalid CAUSE")
        if cause <= 0 or cause >= sequence:
            raise RecordValidationError(
                f"record {sequence} CAUSE must be NONE or an earlier positive SEQUENCE"
            )

    return sequence, _record_digest(record)


class Hierarchy:
    """Deterministic, acyclic arrangement of PRIME record references.

    ``parent_links`` consists of ``(parent_sequence, child_sequence)`` pairs.
    Multiple parents are supported, so the arranged structure is a DAG/forest,
    not necessarily a strict single-parent tree. Nodes without incoming links
    are roots. Input records are never modified.
    """

    engine_id = ENGINE_ID
    engine_name = ENGINE_NAME
    firing_position = FIRING_POSITION
    engine_class = ENGINE_CLASS

    def arrange(
        self,
        records: Iterable[Mapping[str, Any]],
        parent_links: Iterable[tuple[int, int]] = (),
    ) -> dict[str, Any]:
        if not isinstance(records, (list, tuple)):
            raise RecordValidationError("records must be supplied as a list or tuple")
        if not isinstance(parent_links, (list, tuple)):
            raise ParentLinkError("parent_links must be supplied as a list or tuple")

        sequence_to_hash: dict[int, str] = {}
        input_ordinals: dict[int, int] = {}
        for ordinal, record in enumerate(records):
            sequence, row_hash = _validate_record(record, ordinal)
            if sequence in sequence_to_hash:
                raise RecordValidationError(f"duplicate SEQUENCE {sequence}")
            sequence_to_hash[sequence] = row_hash
            input_ordinals[sequence] = ordinal

        node_sequences = set(sequence_to_hash)
        parents: dict[int, set[int]] = {sequence: set() for sequence in node_sequences}
        children: dict[int, set[int]] = {sequence: set() for sequence in node_sequences}
        normalized_links: set[tuple[int, int]] = set()

        for index, link in enumerate(parent_links):
            if not isinstance(link, (list, tuple)) or len(link) != 2:
                raise ParentLinkError(f"parent link at index {index} must be a pair")
            parent, child = link
            for label, value in (("parent", parent), ("child", child)):
                if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                    raise ParentLinkError(
                        f"{label} sequence in parent link {index} must be a positive integer"
                    )
            if parent == child:
                raise ParentLinkError(f"self-parent link is not allowed for sequence {parent}")
            if parent not in node_sequences or child not in node_sequences:
                raise ParentLinkError(
                    f"parent link {parent}->{child} references a missing record"
                )
            edge = (parent, child)
            if edge in normalized_links:
                raise ParentLinkError(f"duplicate parent link {parent}->{child}")
            normalized_links.add(edge)
            parents[child].add(parent)
            children[parent].add(child)

        # Stable Kahn layering. Each layer is sequence-sorted, independent of
        # dict/set iteration order and caller's edge ordering.
        indegree = {sequence: len(parents[sequence]) for sequence in node_sequences}
        current_layer = sorted(
            sequence for sequence, degree in indegree.items() if degree == 0
        )
        layers: list[list[int]] = []
        visited: list[int] = []
        while current_layer:
            layer = list(current_layer)
            layers.append(layer)
            visited.extend(layer)
            next_ready: set[int] = set()
            for parent in layer:
                for child in sorted(children[parent]):
                    indegree[child] -= 1
                    if indegree[child] == 0:
                        next_ready.add(child)
            current_layer = sorted(next_ready)

        if len(visited) != len(node_sequences):
            cycle_members = sorted(
                sequence for sequence, degree in indegree.items() if degree > 0
            )
            raise CycleDetectedError(
                "directed cycle detected; unresolved sequences: "
                + ",".join(str(item) for item in cycle_members)
            )

        sorted_links = [list(edge) for edge in sorted(normalized_links)]
        roots = sorted(sequence for sequence in node_sequences if not parents[sequence])
        topological_order = [sequence for layer in layers for sequence in layer]

        # Arrangement identity depends on the input records and structural
        # links, but not on incidental input ordinal. Input ordinal remains in
        # each node's lineage metadata below.
        identity_payload = {
            "engine_id": ENGINE_ID,
            "firing_position": FIRING_POSITION,
            "records": [
                [sequence, sequence_to_hash[sequence]]
                for sequence in sorted(sequence_to_hash)
            ],
            "parent_links": sorted_links,
        }
        arrangement_id = hashlib.sha256(
            _stable_json_bytes(identity_payload)
        ).hexdigest()

        nodes = [
            {
                "sequence": sequence,
                "record_sha256": sequence_to_hash[sequence],
                "input_ordinal": input_ordinals[sequence],
                "parents": sorted(parents[sequence]),
                "children": sorted(children[sequence]),
            }
            for sequence in sorted(node_sequences)
        ]

        return {
            "engine_id": ENGINE_ID,
            "engine_name": ENGINE_NAME,
            "firing_position": FIRING_POSITION,
            "engine_class": ENGINE_CLASS,
            "status": "PASS",
            "structure_type": "DIRECTED_ACYCLIC_GRAPH",
            "arrangement_id": arrangement_id,
            "node_count": len(node_sequences),
            "edge_count": len(normalized_links),
            "roots": roots,
            "layers": layers,
            "topological_order": topological_order,
            "parent_links": sorted_links,
            "nodes": nodes,
        }


def arrange_records(
    records: Iterable[Mapping[str, Any]],
    parent_links: Iterable[tuple[int, int]] = (),
) -> dict[str, Any]:
    """Convenience wrapper around :class:`Hierarchy`."""
    return Hierarchy().arrange(records, parent_links)


__all__ = [
    "ArrangeError",
    "RecordValidationError",
    "ParentLinkError",
    "CycleDetectedError",
    "Hierarchy",
    "arrange_records",
    "FIELD_ORDER",
]
