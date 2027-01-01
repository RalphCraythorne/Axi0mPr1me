"""PRIME canonical Engine 010 — PLACE, firing position 09.

TEST_ONLY candidate.  Resolves explicit location mentions against a pinned,
synthetic location-registry snapshot.  It performs exact code-point matching
and conservative context filtering.  It does not geocode, use network or
filesystem services, infer a location, mutate PRIME records, allocate SEQUENCE,
or create ARC/ledger events.

Authority: owner-ratified MSSV V2.0.0.  The binding class name and behaviour
remain a candidate pending the Item 009 contract and controlled-manifest gates.
"""
from __future__ import annotations

import copy
import hashlib
import json
import unicodedata
from collections.abc import Mapping, Sequence
from typing import Any


CANONICAL_ENGINE_ID = 10
CANONICAL_STEP_NO = 9
ENGINE_NAME = "PLACE"
ENGINE_ACRONYM = "PLC"
ENGINE_CLASS = "SKILL"
IMPLEMENTATION_CLASS = "LocationResolver"
IMPLEMENTATION_VERSION = "0.1.0"
EXECUTION_PROFILE = "TEST_ONLY"

REGISTRY_SCHEMA_ID = "prime-location-registry"
REGISTRY_SCHEMA_VERSION = "1.0"
REGISTRY_CANONICALIZATION_ID = "PLACE-REGISTRY-CJSON-1"
OUTPUT_CANONICALIZATION_ID = "PLACE-OUTPUT-CJSON-1"
MATCHING_POLICY_ID = "EXACT_CASE_AND_CODEPOINT_WITH_EXPLICIT_CONTEXT-v1"

LOCATION_TYPES = frozenset(
    {"CONTINENT", "COUNTRY", "ADMIN1", "ADMIN2", "CITY", "LOCALITY", "ADDRESS", "SITE", "OTHER"}
)

# Candidate safety bounds. These are implementation limits, not MSSV-wide limits.
MAX_REGISTRY_ENTRIES = 50_000
MAX_MENTIONS_PER_CALL = 1_000
MAX_ALIASES_PER_ENTRY = 256
MAX_CONTEXT_QUALIFIERS = 64
MAX_TEXT_CHARS = 4_096
MAX_SOURCE_SPAN_BYTES = 64 * 1_024
MAX_REGISTRY_CANONICAL_BYTES = 16 * 1_024 * 1_024
MAX_JSON_NESTING = 32

REGISTRY_KEYS = frozenset(
    {
        "schema_id", "schema_version", "registry_id", "registry_version",
        "canonicalization_id", "snapshot_ref", "approval_state", "entries",
        "content_digest",
    }
)
ENTRY_KEYS = frozenset(
    {"entry_id", "canonical_value", "aliases", "location_type", "parent_location_id", "qualifiers"}
)
REQUEST_KEYS = frozenset(
    {"canonical_engine_id", "canonical_step_no", "profile", "mentions", "registry"}
)
MENTION_REQUIRED_KEYS = frozenset({"mention_id", "surface_text", "source_ref"})
MENTION_OPTIONAL_KEYS = frozenset({"source_span", "context", "explicit_location_id"})


class PlaceError(ValueError):
    """Fail-closed PLACE error using the governing MSSV error vocabulary."""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value) and bool(value.strip())


def _require_string(value: Any, label: str, *, max_length: int = MAX_TEXT_CHARS) -> str:
    if not _is_nonempty_string(value):
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label} must be a non-empty string")
    if len(value) > max_length:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label} exceeds the {max_length}-character limit")
    try:
        value.encode("utf-8", errors="strict")
    except UnicodeError as exc:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label} is not valid UTF-8 text") from exc
    return value


def _validate_json_value(value: Any, path: str = "value", depth: int = 0) -> None:
    """Validate deterministic JSON-compatible data; floats are deliberately excluded."""
    if depth > MAX_JSON_NESTING:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{path} exceeds the JSON nesting limit")
    if value is None or isinstance(value, (str, bool, int)):
        if isinstance(value, str):
            try:
                value.encode("utf-8", errors="strict")
            except UnicodeError as exc:
                raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{path} contains invalid Unicode") from exc
        return
    if isinstance(value, float):
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{path} contains a binary float")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _validate_json_value(item, f"{path}[{index}]", depth + 1)
        return
    if isinstance(value, Mapping):
        for key, item in value.items():
            if not isinstance(key, str):
                raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{path} has a non-string object key")
            _require_string(key, f"{path} object key")
            _validate_json_value(item, f"{path}.{key}", depth + 1)
        return
    raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{path} is not JSON-compatible")


def _canonical_json_bytes(value: Any) -> bytes:
    _validate_json_value(value)
    try:
        rendered = json.dumps(
            value,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        return rendered.encode("utf-8", errors="strict")
    except (TypeError, ValueError, UnicodeError) as exc:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Value cannot be canonically serialized") from exc


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _registry_digest_payload(registry: Mapping[str, Any]) -> dict[str, Any]:
    """Canonicalize registry collections by their stable IDs, not row position."""
    payload = {key: copy.deepcopy(value) for key, value in registry.items() if key != "content_digest"}
    entries = payload.get("entries")
    if isinstance(entries, list):
        canonical_entries = []
        for entry in entries:
            item = copy.deepcopy(entry)
            if isinstance(item, dict):
                aliases = item.get("aliases")
                if isinstance(aliases, list):
                    item["aliases"] = sorted(aliases)
            canonical_entries.append(item)
        payload["entries"] = sorted(
            canonical_entries,
            key=lambda item: item.get("entry_id", "") if isinstance(item, Mapping) else "",
        )
    return payload


def compute_registry_digest(registry: Mapping[str, Any]) -> str:
    """Return the TEST_ONLY registry content digest (not a signature)."""
    return _sha256_hex(_canonical_json_bytes(_registry_digest_payload(registry)))


def _check_nfc(value: str, label: str) -> None:
    if unicodedata.normalize("NFC", value) != value:
        raise PlaceError(
            "ENGINE_CONTRACT_VIOLATION",
            f"{label} must already be NFC in the registry; PLACE will not normalize it",
        )


def _validate_registry(registry: Any) -> tuple[dict[str, Any], dict[str, dict[str, Any]], dict[str, list[dict[str, Any]]], str]:
    if not isinstance(registry, Mapping):
        raise PlaceError("AUTHORITY_UNRESOLVED", "A pinned location-registry snapshot is required")
    _validate_json_value(registry, "registry")
    if set(registry.keys()) != REGISTRY_KEYS:
        missing = sorted(REGISTRY_KEYS - set(registry.keys()))
        extra = sorted(set(registry.keys()) - REGISTRY_KEYS)
        raise PlaceError(
            "ENGINE_CONTRACT_VIOLATION",
            f"Registry envelope key mismatch; missing={missing}, extra={extra}",
        )

    if registry.get("schema_id") != REGISTRY_SCHEMA_ID:
        raise PlaceError("AUTHORITY_UNRESOLVED", "Unsupported location-registry schema_id")
    if registry.get("schema_version") != REGISTRY_SCHEMA_VERSION:
        raise PlaceError("AUTHORITY_UNRESOLVED", "Unsupported location-registry schema_version")
    if registry.get("canonicalization_id") != REGISTRY_CANONICALIZATION_ID:
        raise PlaceError("AUTHORITY_UNRESOLVED", "Unsupported location-registry canonicalization_id")
    if registry.get("approval_state") != "TEST_ONLY_FIXTURE":
        raise PlaceError("AUTHORITY_UNRESOLVED", "Only explicitly declared TEST_ONLY_FIXTURE registries are accepted")

    for key in ("registry_id", "registry_version", "snapshot_ref"):
        _require_string(registry.get(key), f"registry.{key}")

    entries = registry.get("entries")
    if not isinstance(entries, list) or not entries:
        raise PlaceError("AUTHORITY_UNRESOLVED", "Location registry must contain at least one entry")
    if len(entries) > MAX_REGISTRY_ENTRIES:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Location registry exceeds the candidate entry limit")

    by_id: dict[str, dict[str, Any]] = {}
    by_surface: dict[str, list[dict[str, Any]]] = {}
    for index, raw_entry in enumerate(entries):
        label = f"registry.entries[{index}]"
        if not isinstance(raw_entry, Mapping):
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label} must be an object")
        if set(raw_entry.keys()) != ENTRY_KEYS:
            missing = sorted(ENTRY_KEYS - set(raw_entry.keys()))
            extra = sorted(set(raw_entry.keys()) - ENTRY_KEYS)
            raise PlaceError(
                "ENGINE_CONTRACT_VIOLATION",
                f"{label} key mismatch; missing={missing}, extra={extra}",
            )
        entry_id = _require_string(raw_entry.get("entry_id"), f"{label}.entry_id")
        canonical_value = _require_string(raw_entry.get("canonical_value"), f"{label}.canonical_value")
        _check_nfc(canonical_value, f"{label}.canonical_value")
        if entry_id in by_id:
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"Duplicate location entry_id: {entry_id}")

        aliases = raw_entry.get("aliases")
        if not isinstance(aliases, list):
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label}.aliases must be a list")
        if len(aliases) > MAX_ALIASES_PER_ENTRY:
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label}.aliases exceeds the candidate per-entry limit")
        seen_aliases: set[str] = set()
        for alias_index, alias in enumerate(aliases):
            alias = _require_string(alias, f"{label}.aliases[{alias_index}]")
            _check_nfc(alias, f"{label}.aliases[{alias_index}]")
            if alias == canonical_value or alias in seen_aliases:
                raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"Duplicate canonical/alias value in {entry_id}")
            seen_aliases.add(alias)

        location_type = raw_entry.get("location_type")
        if not isinstance(location_type, str) or location_type not in LOCATION_TYPES:
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"Unsupported location_type in {entry_id}")

        parent_id = raw_entry.get("parent_location_id")
        if parent_id is not None:
            parent_id = _require_string(parent_id, f"{label}.parent_location_id")
            if parent_id == entry_id:
                raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"Location {entry_id} cannot be its own parent")

        qualifiers = raw_entry.get("qualifiers")
        if not isinstance(qualifiers, Mapping):
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label}.qualifiers must be an object")
        if len(qualifiers) > MAX_CONTEXT_QUALIFIERS:
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label}.qualifiers exceeds the candidate limit")
        normalized_qualifiers: dict[str, str] = {}
        for qualifier_key, qualifier_value in qualifiers.items():
            qualifier_key = _require_string(qualifier_key, f"{label}.qualifier key")
            qualifier_value = _require_string(qualifier_value, f"{label}.qualifier {qualifier_key}")
            _check_nfc(qualifier_key, f"{label}.qualifier key")
            _check_nfc(qualifier_value, f"{label}.qualifier {qualifier_key}")
            normalized_qualifiers[qualifier_key] = qualifier_value

        by_id[entry_id] = {
            "entry_id": entry_id,
            "canonical_value": canonical_value,
            "aliases": tuple(aliases),
            "location_type": location_type,
            "parent_location_id": parent_id,
            "qualifiers": normalized_qualifiers,
        }
        by_surface.setdefault(canonical_value, []).append(by_id[entry_id])
        for alias in aliases:
            by_surface.setdefault(alias, []).append(by_id[entry_id])

    # Parent references must resolve within the same pinned registry snapshot.
    for entry_id, entry in by_id.items():
        parent_id = entry["parent_location_id"]
        if parent_id is not None and parent_id not in by_id:
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"Unknown parent location {parent_id} for {entry_id}")

    # A parent hierarchy must be acyclic. Row order is never used as identity.
    completed: set[str] = set()
    for start_id in sorted(by_id):
        current = start_id
        chain: set[str] = set()
        while current is not None and current not in completed:
            if current in chain:
                raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"Location hierarchy cycle includes {current}")
            chain.add(current)
            current = by_id[current]["parent_location_id"]
        completed.update(chain)

    supplied_digest = registry.get("content_digest")
    if not isinstance(supplied_digest, str) or len(supplied_digest) != 64:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Registry content_digest must be a 64-character SHA-256 digest")
    if supplied_digest.lower() != supplied_digest or any(ch not in "0123456789abcdef" for ch in supplied_digest):
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Registry content_digest must be lowercase hexadecimal")
    registry_bytes = _canonical_json_bytes(_registry_digest_payload(registry))
    if len(registry_bytes) > MAX_REGISTRY_CANONICAL_BYTES:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Location registry exceeds the candidate canonical-byte limit")
    actual_digest = _sha256_hex(registry_bytes)
    if supplied_digest != actual_digest:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Location-registry content_digest mismatch")

    return copy.deepcopy(dict(registry)), by_id, by_surface, actual_digest


def make_test_registry(
    *,
    registry_id: str,
    registry_version: str,
    snapshot_ref: str,
    entries: list[dict[str, Any]],
) -> dict[str, Any]:
    """Convenience helper for synthetic fixtures; never creates production authority."""
    registry = {
        "schema_id": REGISTRY_SCHEMA_ID,
        "schema_version": REGISTRY_SCHEMA_VERSION,
        "registry_id": registry_id,
        "registry_version": registry_version,
        "canonicalization_id": REGISTRY_CANONICALIZATION_ID,
        "snapshot_ref": snapshot_ref,
        "approval_state": "TEST_ONLY_FIXTURE",
        "entries": copy.deepcopy(entries),
    }
    registry["content_digest"] = compute_registry_digest(registry)
    return registry


def _validate_span(span: Any, label: str) -> Any:
    if span is None:
        return None
    if not isinstance(span, Mapping):
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label} must be an opaque JSON object or null")
    _validate_json_value(span, label)
    if len(_canonical_json_bytes(span)) > MAX_SOURCE_SPAN_BYTES:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label} exceeds the candidate byte limit")
    return copy.deepcopy(dict(span))


def _validate_mention(raw: Any, index: int) -> dict[str, Any]:
    label = f"mentions[{index}]"
    if not isinstance(raw, Mapping):
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label} must be an object")
    keys = set(raw.keys())
    missing = MENTION_REQUIRED_KEYS - keys
    extra = keys - (MENTION_REQUIRED_KEYS | MENTION_OPTIONAL_KEYS)
    if missing or extra:
        raise PlaceError(
            "ENGINE_CONTRACT_VIOLATION",
            f"{label} key mismatch; missing={sorted(missing)}, extra={sorted(extra)}",
        )

    mention_id = _require_string(raw.get("mention_id"), f"{label}.mention_id")
    surface_text = _require_string(raw.get("surface_text"), f"{label}.surface_text")
    source_ref = _require_string(raw.get("source_ref"), f"{label}.source_ref")

    context = raw.get("context", {})
    if not isinstance(context, Mapping):
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label}.context must be an object")
    normalized_context: dict[str, str] = {}
    if len(context) > MAX_CONTEXT_QUALIFIERS:
        raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"{label}.context exceeds the candidate qualifier limit")
    for key, value in context.items():
        key = _require_string(key, f"{label}.context key")
        value = _require_string(value, f"{label}.context.{key}")
        normalized_context[key] = value

    explicit_id = raw.get("explicit_location_id")
    if explicit_id is not None:
        explicit_id = _require_string(explicit_id, f"{label}.explicit_location_id")

    return {
        "mention_id": mention_id,
        "surface_text": surface_text,
        "source_ref": source_ref,
        "source_span": _validate_span(raw.get("source_span"), f"{label}.source_span"),
        "context": normalized_context,
        "explicit_location_id": explicit_id,
    }


def _entry_accepts_surface(entry: Mapping[str, Any], surface_text: str) -> bool:
    return surface_text == entry["canonical_value"] or surface_text in entry["aliases"]


def _context_assessment(entry: Mapping[str, Any], context: Mapping[str, str]) -> tuple[bool, list[str]]:
    """Return (contradiction-free, missing-declarations)."""
    qualifiers = entry["qualifiers"]
    missing: list[str] = []
    for key, value in context.items():
        if key not in qualifiers:
            missing.append(key)
        elif qualifiers[key] != value:
            return False, []
    return True, sorted(missing)


def _resolve_one(mention: Mapping[str, Any], by_id: Mapping[str, dict[str, Any]], by_surface: Mapping[str, list[dict[str, Any]]]) -> dict[str, Any]:
    surface = mention["surface_text"]
    context = mention["context"]
    explicit_id = mention["explicit_location_id"]

    def result(
        *, status: str, reason: str, candidates: list[str], location_id: str | None = None,
        canonical_value: str | None = None, matched_by: str = "NONE", missing_context: list[str] | None = None,
    ) -> dict[str, Any]:
        return {
            "mention_id": mention["mention_id"],
            "status": status,
            "location_id": location_id,
            "canonical_location_value": canonical_value,
            "candidate_location_ids": sorted(candidates),
            "matched_by": matched_by,
            "reason": reason,
            "missing_context_keys": sorted(missing_context or []),
            "source_ref": mention["source_ref"],
            "source_span": copy.deepcopy(mention["source_span"]),
            "context": copy.deepcopy(dict(context)),
            "context_status": "EXPLICIT" if context else "NOT_SUPPLIED",
        }

    if explicit_id is not None:
        entry = by_id.get(explicit_id)
        if entry is None:
            return result(status="CONFLICT", reason="EXPLICIT_ID_NOT_FOUND", candidates=[])
        if not _entry_accepts_surface(entry, surface):
            return result(status="CONFLICT", reason="EXPLICIT_ID_NAME_MISMATCH", candidates=[explicit_id])
        consistent, missing_context = _context_assessment(entry, context)
        if not consistent:
            return result(status="CONFLICT", reason="EXPLICIT_ID_CONTEXT_CONFLICT", candidates=[explicit_id])
        if missing_context:
            return result(
                status="UNRESOLVED", reason="EXPLICIT_ID_CONTEXT_NOT_DECLARED", candidates=[explicit_id],
                missing_context=missing_context,
            )
        matched_by = "CANONICAL_NAME" if surface == entry["canonical_value"] else "REGISTERED_ALIAS"
        return result(
            status="RESOLVED", reason="EXPLICIT_ID_CROSSCHECKED", candidates=[explicit_id],
            location_id=explicit_id, canonical_value=entry["canonical_value"],
            matched_by="EXPLICIT_ID_CROSSCHECK:" + matched_by,
        )

    raw_candidates = list(by_surface.get(surface, []))
    if not raw_candidates:
        return result(status="UNRESOLVED", reason="NO_EXACT_MATCH", candidates=[])

    compatible: list[tuple[dict[str, Any], list[str]]] = []
    for entry in raw_candidates:
        consistent, missing_context = _context_assessment(entry, context)
        if consistent:
            compatible.append((entry, missing_context))

    if not compatible:
        return result(
            status="UNRESOLVED", reason="CONTEXT_CONTRADICTION", candidates=[e["entry_id"] for e in raw_candidates]
        )
    if len(compatible) > 1:
        return result(
            status="AMBIGUOUS", reason="MULTIPLE_EXACT_MATCHES",
            candidates=[entry["entry_id"] for entry, _ in compatible],
            missing_context=sorted({k for _, missing in compatible for k in missing}),
        )

    entry, missing_context = compatible[0]
    if missing_context:
        return result(
            status="UNRESOLVED", reason="CONTEXT_NOT_DECLARED", candidates=[entry["entry_id"]],
            missing_context=missing_context,
        )

    matched_by = "CANONICAL_NAME" if surface == entry["canonical_value"] else "REGISTERED_ALIAS"
    return result(
        status="RESOLVED", reason="UNIQUE_EXACT_MATCH", candidates=[entry["entry_id"]],
        location_id=entry["entry_id"], canonical_value=entry["canonical_value"], matched_by=matched_by,
    )


class LocationResolver:
    """Canonical PLACE adapter candidate: ID 010, position 09, TEST_ONLY."""

    CANONICAL_ENGINE_ID = CANONICAL_ENGINE_ID
    CANONICAL_STEP_NO = CANONICAL_STEP_NO
    NAME = ENGINE_NAME
    ACRONYM = ENGINE_ACRONYM
    CLASS = ENGINE_CLASS
    VERSION = IMPLEMENTATION_VERSION
    INPUTS = (
        "mentions", "pinned_location_registry_snapshot", "canonical_engine_id",
        "canonical_step_no", "profile",
    )
    OUTPUTS = ("location_resolutions", "registry_binding", "output_digest")
    FIELD_SCOPE = ("LOCATION", "SOURCE")
    DETERMINISM_CLASS = "DETERMINISTIC_FOR_PINNED_INPUTS"

    def execute(self, request: Mapping[str, Any]) -> dict[str, Any]:
        if not isinstance(request, Mapping):
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Request must be an object")
        _validate_json_value(request, "request")
        if set(request.keys()) != REQUEST_KEYS:
            missing = sorted(REQUEST_KEYS - set(request.keys()))
            extra = sorted(set(request.keys()) - REQUEST_KEYS)
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", f"Request key mismatch; missing={missing}, extra={extra}")

        engine_id = request.get("canonical_engine_id")
        step_no = request.get("canonical_step_no")
        if type(engine_id) is not int or engine_id != CANONICAL_ENGINE_ID:
            raise PlaceError("ENGINE_ID_MISMATCH", "PLACE requires canonical_engine_id=10")
        if type(step_no) is not int or step_no != CANONICAL_STEP_NO:
            raise PlaceError("STEP_OUT_OF_ORDER", "PLACE requires canonical_step_no=9")
        if request.get("profile") != EXECUTION_PROFILE:
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", "This candidate accepts TEST_ONLY profile only")

        mentions = request.get("mentions")
        if not isinstance(mentions, Sequence) or isinstance(mentions, (str, bytes, bytearray)):
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", "mentions must be an ordered sequence")
        if not mentions:
            raise PlaceError("INPUT_EMPTY", "At least one location mention is required")

        if len(mentions) > MAX_MENTIONS_PER_CALL:
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", "Mention list exceeds the candidate per-call limit")
        validated_mentions = [_validate_mention(item, index) for index, item in enumerate(mentions)]
        mention_ids = [item["mention_id"] for item in validated_mentions]
        if len(mention_ids) != len(set(mention_ids)):
            raise PlaceError("ENGINE_CONTRACT_VIOLATION", "mention_id values must be unique within an invocation")

        registry, by_id, by_surface, registry_digest = _validate_registry(request.get("registry"))
        resolutions = [_resolve_one(mention, by_id, by_surface) for mention in validated_mentions]
        output = {
            "schema_id": "prime-place-result",
            "schema_version": "1.0",
            "canonical_engine_id": CANONICAL_ENGINE_ID,
            "canonical_step_no": CANONICAL_STEP_NO,
            "engine_name": ENGINE_NAME,
            "implementation_class": IMPLEMENTATION_CLASS,
            "implementation_version": IMPLEMENTATION_VERSION,
            "profile": EXECUTION_PROFILE,
            "matching_policy_id": MATCHING_POLICY_ID,
            "registry_binding": {
                "registry_id": registry["registry_id"],
                "registry_version": registry["registry_version"],
                "snapshot_ref": registry["snapshot_ref"],
                "schema_id": registry["schema_id"],
                "schema_version": registry["schema_version"],
                "canonicalization_id": registry["canonicalization_id"],
                "content_digest": registry_digest,
                "approval_state": registry["approval_state"],
                "signature_verification": "NOT_IMPLEMENTED",
            },
            "resolution_count": len(resolutions),
            "resolutions": resolutions,
            "claims": {
                "no_record_mutation": True,
                "no_sequence_allocation": True,
                "no_ledger_or_arc_write": True,
                "no_network_access": True,
                "no_filesystem_access": True,
                "source_authenticity": "NOT_ASSESSED",
                "truth_assessment": "NOT_PERFORMED",
                "context_inference": "PROHIBITED",
            },
            "output_canonicalization_id": OUTPUT_CANONICALIZATION_ID,
        }
        output["output_digest"] = _sha256_hex(_canonical_json_bytes(output))
        return output


__all__ = [
    "LocationResolver", "PlaceError", "make_test_registry", "compute_registry_digest",
    "CANONICAL_ENGINE_ID", "CANONICAL_STEP_NO", "ENGINE_NAME", "ENGINE_ACRONYM",
    "IMPLEMENTATION_VERSION", "MATCHING_POLICY_ID", "REGISTRY_CANONICALIZATION_ID",
    "MAX_REGISTRY_ENTRIES", "MAX_MENTIONS_PER_CALL", "MAX_ALIASES_PER_ENTRY",
    "MAX_CONTEXT_QUALIFIERS", "MAX_TEXT_CHARS", "MAX_SOURCE_SPAN_BYTES",
    "MAX_REGISTRY_CANONICAL_BYTES", "MAX_JSON_NESTING",
]
