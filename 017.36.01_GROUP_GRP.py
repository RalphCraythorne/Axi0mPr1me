"""PRIME Engine 017 GROUP — TEST_ONLY candidate.

Filename identity: 017.36.01_GROUP_GRP.py
017 = canonical engine ID; 36 = canonical firing position; 01 = package-local
candidate artefact ordinal. The suffix is not an Item 007/009 allocation.

This implementation performs deterministic exact-field grouping over a
caller-supplied immutable snapshot. It preserves member references and source
ordinals. It does not persist, mutate records, assign sequence numbers, or
control ARC.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
import re
from typing import Any, Mapping

ENGINE_ID = "017"
ENGINE_NAME = "GROUP"
ENGINE_ACRONYM = "GRP"
POSITION = 36
ENGINE_CLASS = "ORC"
EXECUTION_PROFILE = "TEST_ONLY"
POLICY_ID = "GROUP_EXACT_FIELDS_TEST_ONLY"
POLICY_VERSION = "1.0.0"
RECORD_FIELDS = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION",
    "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class GroupError(ValueError):
    """Base error for invalid GROUP requests or results."""


class GroupInputError(GroupError):
    """Request or source snapshot is malformed or outside this profile."""


class GroupIntegrityError(GroupError):
    """A declared digest or result-integrity check failed."""


def _json_bytes(value: Any) -> bytes:
    """Deterministic compact UTF-8 JSON for this TEST_ONLY envelope."""
    try:
        text = json.dumps(
            value, ensure_ascii=False, allow_nan=False,
            separators=(",", ":"), sort_keys=True,
        )
        return text.encode("utf-8", errors="strict")
    except (TypeError, ValueError, UnicodeEncodeError) as exc:
        raise GroupInputError(f"Value is not in the supported canonical JSON subset: {exc}") from exc


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _require_text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value or value != value.strip():
        raise GroupInputError(f"{label} must be a non-empty string without outer whitespace")
    try:
        value.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise GroupInputError(f"{label} contains invalid Unicode") from exc
    return value


def canonical_record_bytes(record_fields: Mapping[str, Any]) -> bytes:
    """Serialize exactly ten fields in PRIME field order for this fixture profile.

    This implementation-local serializer is not claimed to be the production
    canonical serializer or JCS/RFC 8785.
    """
    if not isinstance(record_fields, Mapping):
        raise GroupInputError("record_fields must be a mapping")
    if tuple(record_fields.keys()) != RECORD_FIELDS:
        raise GroupInputError("record_fields must contain exactly the ten PRIME fields in canonical order")
    clean = {}
    for name in RECORD_FIELDS:
        value = record_fields[name]
        if isinstance(value, bool) or isinstance(value, float) or isinstance(value, (list, tuple, dict, set)):
            raise GroupInputError(f"Unsupported TEST_ONLY record value type for {name}")
        if value is not None and not isinstance(value, (str, int)):
            raise GroupInputError(f"Unsupported TEST_ONLY record value type for {name}")
        clean[name] = value
    if type(clean["SEQUENCE"]) is not int or clean["SEQUENCE"] <= 0:
        raise GroupInputError("SEQUENCE must be a positive integer")
    if type(clean["MODE"]) is not int or clean["MODE"] not in (0, 1):
        raise GroupInputError("MODE must be integer 0 or 1")
    for field in ("LOCATION", "SOURCE", "RELATION", "TARGET"):
        _require_text(clean[field], field)
    cause = clean["CAUSE"]
    if cause != "NONE" and (type(cause) is not int or cause <= 0 or cause >= clean["SEQUENCE"]):
        raise GroupInputError("CAUSE must be NONE or a positive earlier SEQUENCE")
    try:
        record_text = json.dumps(
            {name: clean[name] for name in RECORD_FIELDS},
            ensure_ascii=False, allow_nan=False, separators=(",", ":"), sort_keys=False,
        )
        return record_text.encode("utf-8", errors="strict")
    except (TypeError, ValueError, UnicodeEncodeError) as exc:
        raise GroupInputError(f"Record is outside the TEST_ONLY canonical subset: {exc}") from exc


def record_sha256(record_fields: Mapping[str, Any]) -> str:
    return _sha256(canonical_record_bytes(record_fields))


def _validate_snapshot_record(item: Any, ordinal: int, snapshot_ref: str) -> dict:
    if not isinstance(item, Mapping):
        raise GroupInputError(f"records[{ordinal}] must be an object")
    allowed = {"record_ref", "record_hash", "record_fields", "source_artifact_ref"}
    required = {"record_ref", "record_hash", "record_fields"}
    if set(item.keys()) - allowed or not required.issubset(item.keys()):
        raise GroupInputError(f"records[{ordinal}] has missing or unsupported wrapper fields")
    record_ref = _require_text(item["record_ref"], f"records[{ordinal}].record_ref")
    supplied_hash = item["record_hash"]
    if not isinstance(supplied_hash, str) or not _SHA256_RE.fullmatch(supplied_hash):
        raise GroupInputError(f"records[{ordinal}].record_hash must be lowercase SHA-256")
    fields = deepcopy(item["record_fields"])
    actual_hash = record_sha256(fields)
    if actual_hash != supplied_hash:
        raise GroupIntegrityError(f"records[{ordinal}] record_hash mismatch")
    source_artifact_ref = item.get("source_artifact_ref")
    if source_artifact_ref is not None:
        source_artifact_ref = _require_text(source_artifact_ref, f"records[{ordinal}].source_artifact_ref")
    return {
        "record_ref": record_ref,
        "record_hash": actual_hash,
        "record_fields": fields,
        "source_artifact_ref": source_artifact_ref,
        "input_ordinal": ordinal,
        "source_snapshot_ref": snapshot_ref,
    }


def _group_identity(policy_id: str, policy_version: str, group_by: tuple[str, ...], key_values: dict) -> dict:
    return {
        "policy_id": policy_id,
        "policy_version": policy_version,
        "group_by": list(group_by),
        "key_values": key_values,
    }


class GroupingStore:
    """Deterministic TEST_ONLY grouping result builder; no durable store writes."""

    def group(self, request: Mapping[str, Any]) -> dict:
        if not isinstance(request, Mapping):
            raise GroupInputError("request must be a mapping")
        required = {
            "engine_id", "position", "grouping_request_id", "source_snapshot_ref",
            "grouping_policy_id", "grouping_policy_version", "group_by",
            "records", "execution_profile",
        }
        if set(request.keys()) != required:
            raise GroupInputError("request must contain exactly the declared request fields")
        if request["engine_id"] != ENGINE_ID or type(request["position"]) is not int or request["position"] != POSITION:
            raise GroupInputError("GROUP identity/position mismatch")
        if request["execution_profile"] != EXECUTION_PROFILE:
            raise GroupInputError("Only TEST_ONLY execution is supported")
        request_id = _require_text(request["grouping_request_id"], "grouping_request_id")
        snapshot_ref = _require_text(request["source_snapshot_ref"], "source_snapshot_ref")
        policy_id = _require_text(request["grouping_policy_id"], "grouping_policy_id")
        policy_version = _require_text(request["grouping_policy_version"], "grouping_policy_version")
        if policy_id != POLICY_ID or policy_version != POLICY_VERSION:
            raise GroupInputError("Unpinned or unsupported grouping policy")
        fields = request["group_by"]
        if not isinstance(fields, (list, tuple)) or not fields:
            raise GroupInputError("group_by must be a non-empty ordered list of PRIME field names")
        if any(not isinstance(f, str) or f not in RECORD_FIELDS for f in fields):
            raise GroupInputError("group_by contains an unknown PRIME field")
        if len(set(fields)) != len(fields):
            raise GroupInputError("group_by contains duplicate fields")
        group_by = tuple(fields)
        rows = request["records"]
        if not isinstance(rows, (list, tuple)):
            raise GroupInputError("records must be an ordered list/tuple snapshot")

        validated = [_validate_snapshot_record(row, i, snapshot_ref) for i, row in enumerate(rows)]
        sequences = [row["record_fields"]["SEQUENCE"] for row in validated]
        if len(sequences) != len(set(sequences)):
            raise GroupInputError("Snapshot contains duplicate SEQUENCE values")
        record_refs = [row["record_ref"] for row in validated]
        if len(record_refs) != len(set(record_refs)):
            raise GroupInputError("Snapshot contains duplicate record_ref values")

        buckets: dict[bytes, dict] = {}
        for row in validated:
            key_values = {field: row["record_fields"][field] for field in group_by}
            key_bytes = _json_bytes(key_values)
            if key_bytes not in buckets:
                buckets[key_bytes] = {"key_values": key_values, "members": []}
            membership_body = {
                "source_snapshot_ref": snapshot_ref,
                "record_ref": row["record_ref"],
                "record_hash": row["record_hash"],
            }
            membership_id = "mem-" + _sha256(_json_bytes(membership_body))
            buckets[key_bytes]["members"].append({
                "membership_id": membership_id,
                "record_ref": row["record_ref"],
                "record_hash": row["record_hash"],
                "sequence": row["record_fields"]["SEQUENCE"],
                "input_ordinal": row["input_ordinal"],
                "source_snapshot_ref": snapshot_ref,
                "source_artifact_ref": row["source_artifact_ref"],
            })

        result_groups = []
        for key_bytes in sorted(buckets):
            bucket = buckets[key_bytes]
            key_values = bucket["key_values"]
            identity = _group_identity(policy_id, policy_version, group_by, key_values)
            key_digest = _sha256(key_bytes)
            group_id = "grp-" + _sha256(_json_bytes(identity))
            members = sorted(bucket["members"], key=lambda m: (m["sequence"], m["record_hash"], m["record_ref"]))
            member_digest = _sha256(_json_bytes(members))
            result_groups.append({
                "group_id": group_id,
                "group_key_sha256": key_digest,
                "key_values": key_values,
                "member_count": len(members),
                "members": members,
                "membership_sha256": member_digest,
            })

        body = {
            "schema_id": "PRIME-GROUP-RESULT-TEST-ONLY",
            "schema_version": "1.0.0",
            "engine_id": ENGINE_ID,
            "position": POSITION,
            "engine_class": ENGINE_CLASS,
            "grouping_request_id": request_id,
            "source_snapshot_ref": snapshot_ref,
            "grouping_policy_id": policy_id,
            "grouping_policy_version": policy_version,
            "group_by": list(group_by),
            "input_record_count": len(validated),
            "group_count": len(result_groups),
            "groups": result_groups,
            "execution_profile": EXECUTION_PROFILE,
            "persistence": "NONE_IN_MEMORY_RESULT_ONLY",
        }
        result = deepcopy(body)
        result["result_sha256"] = _sha256(_json_bytes(body))
        return result

    @staticmethod
    def verify_result(result: Mapping[str, Any]) -> bool:
        if not isinstance(result, Mapping):
            return False
        supplied = result.get("result_sha256")
        if not isinstance(supplied, str) or not _SHA256_RE.fullmatch(supplied):
            return False
        body = {k: deepcopy(v) for k, v in result.items() if k != "result_sha256"}
        try:
            if body.get("engine_id") != ENGINE_ID or body.get("position") != POSITION:
                return False
            if body.get("execution_profile") != EXECUTION_PROFILE:
                return False
            groups = body.get("groups")
            if not isinstance(groups, list) or body.get("group_count") != len(groups):
                return False
            seen_group_ids = set()
            total_members = 0
            for group in groups:
                if not isinstance(group, dict):
                    return False
                gid = group.get("group_id")
                members = group.get("members")
                if not isinstance(gid, str) or gid in seen_group_ids or not isinstance(members, list):
                    return False
                seen_group_ids.add(gid)
                if group.get("member_count") != len(members):
                    return False
                if group.get("membership_sha256") != _sha256(_json_bytes(members)):
                    return False
                total_members += len(members)
            if total_members != body.get("input_record_count"):
                return False
            return _sha256(_json_bytes(body)) == supplied
        except (GroupError, TypeError, ValueError):
            return False


__all__ = [
    "ENGINE_ID", "ENGINE_NAME", "ENGINE_ACRONYM", "POSITION", "ENGINE_CLASS",
    "EXECUTION_PROFILE", "POLICY_ID", "POLICY_VERSION", "RECORD_FIELDS",
    "GroupError", "GroupInputError", "GroupIntegrityError", "GroupingStore",
    "canonical_record_bytes", "record_sha256",
]
