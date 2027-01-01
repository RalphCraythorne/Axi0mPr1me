# FILE ID: 007.27 (PROPOSED; ITEM001 RESERVATION NOT_VERIFIED)
# CANONICAL PATH: 007_PRIME_RUNTIME_CORE/007.27_POS18_LINK_LNK.py
# OWNER: Item 007 — PRIME Runtime Core
# PURPOSE: TEST_ONLY reference implementation for canonical LINK engine ID 007, firing position 18.
# AUTHORITY: Owner-ratified MSSV V2.0.0; LINK proposal is included separately and remains NOT_RATIFIED.
# STATUS: TEST_ONLY CANDIDATE; NOT PRODUCTION; NOT REGISTERED; NOT QUALIFIED.
# IMPLEMENTATION CLASS: DependencyTracker (proposed binding; controlled binding NOT_PROVED).
# ITEM 009 CONTRACT / TEST IDs: ID_PENDING — no allocation invented.
# CREATED: 2026-12-31; Africa/Johannesburg.
# LIMITATION: Pure in-memory structural validator; no signatures, trust, live registries, ledger, ARC, LOG or production adapter.

"""PRIME Engine 007 — LINK, firing position 18 (SKILL).

TEST_ONLY reference candidate. LINK validates explicitly supplied record,
link, registry and target snapshots. It does not create/sign links, fetch
endpoints, modify canonical records, decide truth, infer causation, commit a
ledger row, allocate sequence values, or control ARC.

The local serializer and registry digest are test fixtures, not production
canonicalization or signed controlled artefacts. Authentication and causal
support remain unresolved by design. A structurally valid local result cannot
satisfy Gate 5 or support MODE 1 promotion.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from typing import Any, Mapping, Sequence

ENGINE_ID = "007"
ENGINE_NAME = "LINK"
ENGINE_ACRONYM = "LNK"  # Filename alias only.
STEP_NO = 18
ENGINE_CLASS = "SKILL"
IMPLEMENTATION_CLASS = "DependencyTracker"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
MSSV_VERSION = "2.0.0"
EXECUTION_PROFILE = "TEST_ONLY"
CRITICALITY = "CONDITIONAL"

CANONICAL_FIELDS = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET",
    "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)

LINK_FIELDS = (
    "link_id", "ledger_id", "source_record_sequence", "source_record_sha256",
    "target_kind", "target_id", "target_sha256", "link_kind_id", "direction",
    "relationship_semantics", "creator_principal_id", "created_at_utc",
    "schema_id", "schema_version", "registry_id", "registry_version",
    "registry_digest", "signature_envelope_ref", "verification_state",
    "supersedes_link_id",
)
REGISTRY_FIELDS = (
    "schema_id", "schema_version", "registry_id", "registry_version",
    "entries", "content_digest",
)
ENTRY_FIELDS = (
    "entry_id", "target_kind", "direction", "relationship_semantics",
    "relation_class", "enabled",
)
TARGET_FIELDS = (
    "target_id", "target_kind", "ledger_id", "canonical_bytes", "record_sequence",
)
REQUEST_FIELDS = (
    "execution_profile", "canonical_engine_id", "canonical_step_no", "ledger_id",
    "source_record", "source_record_sha256", "links", "target_snapshot",
    "link_kind_registry", "limits",
)
LIMIT_FIELDS = ("max_links", "max_targets", "max_total_bytes")

RELATION_CLASSES = {
    "CAUSAL_PREDECESSOR", "DEPENDENCY", "EVIDENCE", "PROVENANCE", "GENERAL"
}
TARGET_KINDS = {"RECORD", "EVIDENCE_RECEIPT", "SOURCE_ARTIFACT", "DEPENDENCY"}
_ZERO_HASH = "0" * 64


class LinkError(Exception):
    """Base error for the isolated LINK candidate."""


class LinkInputError(LinkError):
    """The request or one of its required structures is invalid."""


class LinkIntegrityError(LinkError):
    """A supplied digest or pinned object identity does not match its bytes."""


class LinkLimitError(LinkError):
    """A TEST_ONLY resource limit was exceeded."""


class LinkProfileError(LinkError):
    """The requested execution profile is not permitted by this candidate."""


def _fail(code: str, message: str, exc_type: type[LinkError] = LinkInputError) -> None:
    raise exc_type(f"{code}: {message}")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _is_sha256(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 64:
        return False
    try:
        int(value, 16)
    except ValueError:
        return False
    return value == value.lower()


def _canonical_json(value: object) -> bytes:
    """Deterministic TEST_ONLY JSON, not RFC 8785/JCS."""
    try:
        return json.dumps(
            value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise LinkInputError(f"TEST_CANONICAL_JSON_INVALID: {exc}") from exc


def _exact_keys(value: object, expected: Sequence[str], label: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        _fail("LINK_OBJECT_INVALID", f"{label} must be a mapping")
    actual = tuple(value.keys())
    if set(actual) != set(expected) or len(actual) != len(expected):
        missing = sorted(set(expected) - set(actual))
        extra = sorted(set(actual) - set(expected))
        _fail("LINK_OBJECT_INVALID", f"{label} key mismatch; missing={missing}; extra={extra}")
    return value


def _text(value: object, label: str) -> str:
    if not isinstance(value, str) or not value or value.strip() != value:
        _fail("LINK_OBJECT_INVALID", f"{label} must be non-empty trimmed text")
    return value


def _positive_int(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        _fail("LINK_OBJECT_INVALID", f"{label} must be a positive integer; booleans are invalid")
    return value


def _nonnegative_int(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        _fail("LINK_OBJECT_INVALID", f"{label} must be a non-negative integer; booleans are invalid")
    return value


def _utc_timestamp(value: object, label: str) -> None:
    text = _text(value, label)
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError as exc:
        raise LinkInputError(f"LINK_OBJECT_INVALID: {label} is not ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() != timezone.utc.utcoffset(parsed):
        _fail("LINK_OBJECT_INVALID", f"{label} must be UTC with an explicit offset")
    if not text.endswith("Z") and not text.endswith("+00:00"):
        _fail("LINK_OBJECT_INVALID", f"{label} must end in Z or +00:00")


def canonical_test_record_bytes(record: Mapping[str, Any]) -> bytes:
    """Serialize a ten-field record for local fixtures only.

    The exact mapping order is checked. The output is not the approved
    production MSSV canonical serialization profile.
    """
    _exact_keys(record, CANONICAL_FIELDS, "source record")
    if tuple(record.keys()) != CANONICAL_FIELDS:
        _fail("FIELD_ORDER_INVALID", "record keys must use the exact canonical field order")
    sequence = _positive_int(record["SEQUENCE"], "SEQUENCE")
    if isinstance(record["MODE"], bool) or record["MODE"] not in (0, 1):
        _fail("FIELD_VALUE_INVALID", "MODE must be integer 0 or 1")
    for field in ("LOCATION", "SOURCE", "RELATION", "TARGET", "RESULT"):
        _text(record[field], field)
    quantity = record["QUANTITY"]
    if isinstance(quantity, bool) or isinstance(quantity, float) or not isinstance(quantity, (str, int)):
        _fail("FIELD_VALUE_INVALID", "QUANTITY must be an exact integer or text fixture; float/bool rejected")
    observation = record["OBSERVATION"]
    if isinstance(observation, bool) or isinstance(observation, float) or not isinstance(observation, (str, int)):
        _fail("FIELD_VALUE_INVALID", "OBSERVATION must be exact text/integer or UNOBSERVED")
    cause = record["CAUSE"]
    if cause != "NONE":
        cause_seq = _positive_int(cause, "CAUSE")
        if cause_seq >= sequence:
            _fail("CAUSE_NOT_EARLIER", "CAUSE must reference an earlier sequence")
    # Preserve declared field order. The serializer is deliberately TEST_ONLY.
    try:
        return json.dumps(
            {key: record[key] for key in CANONICAL_FIELDS}, ensure_ascii=False,
            separators=(",", ":"), allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise LinkInputError(f"FIELD_VALUE_INVALID: {exc}") from exc


def _registry_digest(registry: Mapping[str, Any]) -> str:
    body = {
        "schema_id": registry["schema_id"],
        "schema_version": registry["schema_version"],
        "registry_id": registry["registry_id"],
        "registry_version": registry["registry_version"],
        "entries": sorted(
            (dict(entry) for entry in registry["entries"]),
            key=lambda item: item["entry_id"],
        ),
    }
    return _sha256(b"PRIME-LINK-REGISTRY-TEST-v1\0" + _canonical_json(body))


def _target_key(kind: str, target_id: str) -> tuple[str, str]:
    return kind, target_id


def _decode_record_target(target: Mapping[str, Any]) -> tuple[Mapping[str, Any], int]:
    raw = target["canonical_bytes"]
    if not isinstance(raw, bytes):
        _fail("LINK_OBJECT_INVALID", "record target canonical_bytes must be bytes")
    try:
        decoded = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise LinkIntegrityError(f"LINK_TARGET_RECORD_INVALID: {exc}") from exc
    _exact_keys(decoded, CANONICAL_FIELDS, "target record")
    if tuple(decoded.keys()) != CANONICAL_FIELDS:
        _fail("FIELD_ORDER_INVALID", "target record keys must use exact canonical field order")
    canonical = canonical_test_record_bytes(decoded)
    if canonical != raw:
        _fail("LINK_TARGET_CANONICAL_BYTES_MISMATCH", "record target bytes are not canonical TEST_ONLY bytes", LinkIntegrityError)
    return decoded, _positive_int(decoded["SEQUENCE"], "target SEQUENCE")


class DependencyTracker:
    """Read-only structural LINK validator for isolated TEST_ONLY snapshots."""

    def validate(self, request: Mapping[str, Any]) -> dict[str, Any]:
        _exact_keys(request, REQUEST_FIELDS, "request")
        if request["execution_profile"] != EXECUTION_PROFILE:
            raise LinkProfileError("PROFILE_NOT_SUPPORTED: only TEST_ONLY is permitted")
        if request["canonical_engine_id"] != ENGINE_ID:
            _fail("ENGINE_ID_MISMATCH", "LINK must bind canonical engine ID 007")
        if isinstance(request["canonical_step_no"], bool) or request["canonical_step_no"] != STEP_NO:
            _fail("STEP_OUT_OF_ORDER", "LINK must execute at firing position 18")

        ledger_id = _text(request["ledger_id"], "ledger_id")
        record = _exact_keys(request["source_record"], CANONICAL_FIELDS, "source record")
        record_bytes = canonical_test_record_bytes(record)
        source_hash = _text(request["source_record_sha256"], "source_record_sha256")
        if not _is_sha256(source_hash):
            _fail("RECORD_HASH_MISMATCH", "source_record_sha256 must be lowercase SHA-256")
        if _sha256(record_bytes) != source_hash:
            _fail("RECORD_HASH_MISMATCH", "source record digest does not match its exact TEST_ONLY bytes", LinkIntegrityError)
        source_sequence = _positive_int(record["SEQUENCE"], "source SEQUENCE")

        registry = _exact_keys(request["link_kind_registry"], REGISTRY_FIELDS, "link-kind registry")
        for field in ("schema_id", "schema_version", "registry_id", "registry_version"):
            _text(registry[field], f"registry.{field}")
        if not isinstance(registry["entries"], list) or not registry["entries"]:
            _fail("LINK_REGISTRY_UNPINNED", "registry entries must be a non-empty list")
        entries: dict[str, Mapping[str, Any]] = {}
        for index, raw_entry in enumerate(registry["entries"]):
            entry = _exact_keys(raw_entry, ENTRY_FIELDS, f"registry entry {index}")
            entry_id = _text(entry["entry_id"], "entry_id")
            if entry_id in entries:
                _fail("LINK_KIND_DUPLICATE", f"duplicate registry entry {entry_id}")
            entry_target_kind = _text(entry["target_kind"], "registry target_kind")
            if entry_target_kind not in TARGET_KINDS | {"ANY"}:
                _fail("LINK_OBJECT_INVALID", f"unsupported target_kind in registry entry {entry_id}")
            if entry["direction"] != "SOURCE_TO_TARGET":
                _fail("LINK_DIRECTION_INVALID", f"unsupported or reversed direction in {entry_id}")
            _text(entry["relationship_semantics"], "relationship_semantics")
            relation_class = _text(entry["relation_class"], "relation_class")
            if relation_class not in RELATION_CLASSES:
                _fail("LINK_SEMANTICS_INVALID", f"unknown relation_class in {entry_id}")
            if not isinstance(entry["enabled"], bool):
                _fail("LINK_OBJECT_INVALID", "registry enabled must be Boolean")
            entries[entry_id] = entry
        registry_digest = _registry_digest(registry)
        if not _is_sha256(registry["content_digest"]) or registry["content_digest"] != registry_digest:
            _fail("LINK_REGISTRY_DIGEST_MISMATCH", "registry digest mismatch", LinkIntegrityError)

        links = request["links"]
        targets = request["target_snapshot"]
        limits = _exact_keys(request["limits"], LIMIT_FIELDS, "limits")
        _nonnegative_int(limits["max_links"], "max_links")
        _nonnegative_int(limits["max_targets"], "max_targets")
        _positive_int(limits["max_total_bytes"], "max_total_bytes")
        if not isinstance(links, list) or not links:
            _fail("LINK_OBJECT_INVALID", "links must be a non-empty list when LINK fires")
        if not isinstance(targets, list):
            _fail("LINK_OBJECT_INVALID", "target_snapshot must be a list")
        if len(links) > limits["max_links"]:
            raise LinkLimitError("LINK_RESOURCE_LIMIT_EXCEEDED: max_links")
        if len(targets) > limits["max_targets"]:
            raise LinkLimitError("LINK_RESOURCE_LIMIT_EXCEEDED: max_targets")

        target_map: dict[tuple[str, str], Mapping[str, Any]] = {}
        total_bytes = len(record_bytes) + len(_canonical_json(registry))
        for raw_link in links:
            total_bytes += len(_canonical_json(raw_link))
        for index, raw_target in enumerate(targets):
            target = _exact_keys(raw_target, TARGET_FIELDS, f"target {index}")
            target_id = _text(target["target_id"], "target_id")
            target_kind = target["target_kind"]
            if target_kind not in TARGET_KINDS:
                _fail("LINK_OBJECT_INVALID", f"unsupported target kind {target_kind}")
            if target["ledger_id"] != ledger_id:
                _fail("LINK_LEDGER_MISMATCH", "target snapshot must be scoped to source ledger")
            raw_bytes = target["canonical_bytes"]
            if not isinstance(raw_bytes, bytes):
                _fail("LINK_OBJECT_INVALID", "target canonical_bytes must be bytes")
            total_bytes += len(raw_bytes)
            key = _target_key(target_kind, target_id)
            if key in target_map:
                _fail("LINK_ID_DUPLICATE", f"duplicate target snapshot identity {key}")
            if target_kind == "RECORD":
                _, target_sequence = _decode_record_target(target)
                target_declared_sequence = _positive_int(target["record_sequence"], "target record_sequence")
                if target_declared_sequence != target_sequence:
                    _fail("LINK_ENDPOINT_NOT_FOUND", "record_sequence does not match target record bytes")
            elif target["record_sequence"] is not None:
                _fail("LINK_OBJECT_INVALID", "non-record target record_sequence must be null")
            target_map[key] = target
        if total_bytes > limits["max_total_bytes"]:
            raise LinkLimitError("LINK_RESOURCE_LIMIT_EXCEEDED: max_total_bytes")

        link_ids: set[str] = set()
        per_link: list[dict[str, Any]] = []
        causal_targets: list[int] = []
        for index, raw_link in enumerate(links):
            try:
                result = self._validate_one(
                    raw_link, index, ledger_id, record, source_sequence,
                    source_hash, registry, registry_digest, entries, target_map,
                )
                per_link.append(result)
                link_ids.add(result["link_id"])
                if result["relation_class"] == "CAUSAL_PREDECESSOR" and result["target_sequence"] is not None:
                    causal_targets.append(result["target_sequence"])
            except LinkError as exc:
                per_link.append({
                    "index": index,
                    "result": "INVALID_REFERENCE",
                    "error": str(exc).split(":", 1)[0],
                    "trust_assessment": "NOT_AUTHENTICATED_TEST_ONLY",
                    "gate5_eligible": False,
                })

        # Duplicate link IDs are a request-level integrity error, not two valid links.
        observed_ids = [item.get("link_id") for item in per_link if item.get("link_id")]
        if len(observed_ids) != len(set(observed_ids)):
            _fail("LINK_ID_DUPLICATE", "duplicate link_id in request")

        source_cause = record["CAUSE"]
        if source_cause == "NONE":
            if causal_targets:
                _fail("LINK_CAUSE_MISMATCH", "causal link supplied while source CAUSE is NONE")
            cause_state = "NO_CAUSAL_PREDECESSOR_ASSERTED"
        else:
            expected_cause = source_cause
            if causal_targets.count(expected_cause) != 1:
                cause_state = "CAUSE_REFERENCE_UNRESOLVED"
            else:
                cause_state = "REFERENCE_RESOLVED_CAUSAL_SUPPORT_UNRESOLVED"

        per_link.sort(key=lambda item: (item.get("link_id") or "", item.get("index", -1)))
        all_structurally_valid = bool(per_link) and all(
            item.get("result") == "STRUCTURALLY_VALID_TEST_ONLY" for item in per_link
        )
        report_body = {
            "schema_id": "PRIME-LINK-VALIDATION-REPORT-TEST-ONLY",
            "schema_version": "1.0.0",
            "engine": {
                "canonical_engine_id": ENGINE_ID,
                "name": ENGINE_NAME,
                "firing_position": STEP_NO,
                "class": ENGINE_CLASS,
                "implementation_version": IMPLEMENTATION_VERSION,
                "criticality": CRITICALITY,
            },
            "execution_profile": EXECUTION_PROFILE,
            "source": {
                "ledger_id": ledger_id,
                "sequence": source_sequence,
                "record_sha256_test_only": source_hash,
            },
            "link_kind_registry": {
                "registry_id": registry["registry_id"],
                "registry_version": registry["registry_version"],
                "content_digest_test_only": registry_digest,
            },
            "links": per_link,
            "structural_validation": "PASS_TEST_ONLY" if all_structurally_valid else "FAILED_OR_INCOMPLETE",
            "cause_reference_state": cause_state,
            "causal_support_assessment": "NOT_PERFORMED_TEST_ONLY",
            "trust_assessment": "NOT_AUTHENTICATED_TEST_ONLY",
            "gate5_eligible": False,
            "record_mutated": False,
            "link_objects_mutated": False,
            "ledger_committed": False,
            "sequence_allocated": False,
            "arc_event_persisted": False,
            "production_qualified": False,
            "non_claims": [
                "No signature or signer authority was authenticated.",
                "No source truth or evidence sufficiency verdict was produced.",
                "No causal support was established.",
                "No canonical record, link object, ledger, ARC or LOG state was changed.",
                "TEST_ONLY digest/serializer/registry fixture is not a production controlled artefact.",
            ],
        }
        report_body["result_digest_test_only"] = _sha256(
            b"PRIME-LINK-RESULT-TEST-v1\0" + _canonical_json(report_body)
        )
        return report_body

    def _validate_one(
        self,
        raw_link: object,
        index: int,
        ledger_id: str,
        source_record: Mapping[str, Any],
        source_sequence: int,
        source_hash: str,
        registry: Mapping[str, Any],
        registry_digest: str,
        entries: Mapping[str, Mapping[str, Any]],
        targets: Mapping[tuple[str, str], Mapping[str, Any]],
    ) -> dict[str, Any]:
        link = _exact_keys(raw_link, LINK_FIELDS, f"link {index}")
        link_id = _text(link["link_id"], "link_id")
        if link["ledger_id"] != ledger_id:
            _fail("LINK_LEDGER_MISMATCH", "link ledger differs from pinned source ledger")
        if _positive_int(link["source_record_sequence"], "source_record_sequence") != source_sequence:
            _fail("LINK_CLAIM_BINDING_MISMATCH", "link source sequence does not match current record")
        if link["source_record_sha256"] != source_hash:
            _fail("LINK_CLAIM_BINDING_MISMATCH", "link source hash does not match current record")
        if not _is_sha256(link["source_record_sha256"]):
            _fail("RECORD_HASH_MISMATCH", "link source hash is malformed")
        target_kind = _text(link["target_kind"], "target_kind")
        if target_kind not in TARGET_KINDS:
            _fail("LINK_OBJECT_INVALID", "unsupported target_kind")
        target_id = _text(link["target_id"], "target_id")
        target_hash = link["target_sha256"]
        if not _is_sha256(target_hash):
            _fail("LINK_OBJECT_INVALID", "target_sha256 must be lowercase SHA-256")
        target = targets.get(_target_key(target_kind, target_id))
        if target is None:
            _fail("LINK_ENDPOINT_NOT_FOUND", f"target {target_kind}/{target_id} missing from pinned snapshot")
        actual_target_hash = _sha256(target["canonical_bytes"])
        if actual_target_hash != target_hash:
            _fail("LINK_TARGET_HASH_MISMATCH", "target hash does not match exact target bytes", LinkIntegrityError)

        entry_id = _text(link["link_kind_id"], "link_kind_id")
        entry = entries.get(entry_id)
        if entry is None:
            _fail("LINK_KIND_UNKNOWN", f"unknown link-kind entry {entry_id}")
        if not entry["enabled"]:
            _fail("LINK_KIND_REVOKED", f"link-kind entry {entry_id} is disabled")
        if entry["target_kind"] not in ("ANY", target_kind):
            _fail("LINK_SEMANTICS_INVALID", "target kind conflicts with registered link kind")
        if link["direction"] != entry["direction"] or link["direction"] != "SOURCE_TO_TARGET":
            _fail("LINK_DIRECTION_INVALID", "link direction does not match pinned registry semantics")
        if link["relationship_semantics"] != entry["relationship_semantics"]:
            _fail("LINK_SEMANTICS_INVALID", "relationship semantics conflict with pinned registry")
        if link["registry_id"] != registry["registry_id"] or link["registry_version"] != registry["registry_version"] or link["registry_digest"] != registry_digest:
            _fail("LINK_REGISTRY_UNPINNED", "link is not bound to exact registry ID/version/digest")
        for field in ("schema_id", "schema_version", "creator_principal_id", "signature_envelope_ref", "verification_state"):
            _text(link[field], field)
        _utc_timestamp(link["created_at_utc"], "created_at_utc")
        if link["supersedes_link_id"] is not None:
            _text(link["supersedes_link_id"], "supersedes_link_id")
            _fail("LINK_SUPERSESSION_NOT_IMPLEMENTED", "supersession target resolution is not implemented in this TEST_ONLY build")
        if link["schema_id"] != "PRIME-LINK-OBJECT-TEST" or link["schema_version"] != "1.0.0-test":
            _fail("LINK_OBJECT_INVALID", "link schema ID/version is not the pinned TEST_ONLY schema")
        target_sequence = None
        if target_kind == "RECORD":
            target_record, target_sequence = _decode_record_target(target)
            if target["ledger_id"] != ledger_id:
                _fail("LINK_LEDGER_MISMATCH", "record target is not in the same ledger")
            if entry["relation_class"] == "CAUSAL_PREDECESSOR":
                if target_sequence >= source_sequence:
                    _fail("CAUSE_NOT_EARLIER", "causal predecessor sequence must be lower than source")
                if source_record["CAUSE"] != target_sequence:
                    _fail("LINK_CAUSE_MISMATCH", "target sequence does not equal source CAUSE")
        elif entry["relation_class"] == "CAUSAL_PREDECESSOR":
            _fail("LINK_SEMANTICS_INVALID", "causal predecessor target must be a RECORD")

        evidence_binding = "NOT_APPLICABLE"
        if entry["relation_class"] == "EVIDENCE":
            if target_kind != "EVIDENCE_RECEIPT":
                _fail("LINK_SEMANTICS_INVALID", "EVIDENCE relation must target an EVIDENCE_RECEIPT")
            evidence_binding = self._validate_evidence_receipt(
                target["canonical_bytes"], target_id, source_hash, targets, ledger_id
            )
        elif target_kind == "EVIDENCE_RECEIPT":
            _fail("LINK_SEMANTICS_INVALID", "EVIDENCE_RECEIPT target requires EVIDENCE relation class")

        return {
            "index": index,
            "link_id": link_id,
            "link_object_sha256_test_only": _sha256(_canonical_json(dict(link))),
            "source_record_sequence": source_sequence,
            "source_record_sha256_test_only": source_hash,
            "target_kind": target_kind,
            "target_id": target_id,
            "target_sha256_test_only": target_hash,
            "target_sequence": target_sequence,
            "link_kind_id": entry_id,
            "relation_class": entry["relation_class"],
            "direction": link["direction"],
            "result": "STRUCTURALLY_VALID_TEST_ONLY",
            "evidence_claim_artifact_binding": evidence_binding,
            "trust_assessment": "NOT_AUTHENTICATED_TEST_ONLY",
            "causal_support_assessment": "NOT_PERFORMED_TEST_ONLY" if entry["relation_class"] == "CAUSAL_PREDECESSOR" else "NOT_APPLICABLE",
            "gate5_eligible": False,
            "signature_verified": False,
            "record_mutated": False,
        }

    def _validate_evidence_receipt(
        self,
        raw_receipt: bytes,
        target_receipt_id: str,
        source_hash: str,
        targets: Mapping[tuple[str, str], Mapping[str, Any]],
        ledger_id: str,
    ) -> str:
        try:
            receipt = json.loads(raw_receipt.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise LinkIntegrityError(f"LINK_EVIDENCE_RECEIPT_INVALID: {exc}") from exc
        expected = (
            "receipt_id", "claim_sha256", "artifact_id", "artifact_sha256",
            "evidence_method_id", "evidence_method_version", "issuer_principal_id",
            "key_id", "signature_envelope_ref",
        )
        _exact_keys(receipt, expected, "evidence receipt")
        for field in ("receipt_id", "artifact_id", "evidence_method_id", "evidence_method_version", "issuer_principal_id", "key_id", "signature_envelope_ref"):
            _text(receipt[field], f"evidence_receipt.{field}")
        if receipt["receipt_id"] != target_receipt_id:
            _fail("LINK_ENDPOINT_NOT_FOUND", "evidence receipt ID differs from target snapshot identity")
        if receipt["claim_sha256"] != source_hash:
            _fail("LINK_CLAIM_BINDING_MISMATCH", "evidence receipt refers to another claim")
        artifact_hash = receipt["artifact_sha256"]
        if not _is_sha256(artifact_hash):
            _fail("EVIDENCE_HASH_MISMATCH", "evidence artifact digest malformed")
        artifact = targets.get(_target_key("SOURCE_ARTIFACT", receipt["artifact_id"]))
        if artifact is None:
            _fail("EVIDENCE_MISSING", "evidence artifact not present in pinned target snapshot")
        if _sha256(artifact["canonical_bytes"]) != artifact_hash:
            _fail("EVIDENCE_HASH_MISMATCH", "evidence artifact digest does not match bytes", LinkIntegrityError)
        return "CLAIM_AND_ARTIFACT_HASHES_BOUND_TEST_ONLY"


__all__ = [
    "CANONICAL_FIELDS", "DependencyTracker", "ENGINE_ACRONYM", "ENGINE_CLASS",
    "ENGINE_ID", "ENGINE_NAME", "IMPLEMENTATION_CLASS", "IMPLEMENTATION_VERSION",
    "LinkError", "LinkInputError", "LinkIntegrityError", "LinkLimitError",
    "LinkProfileError", "MSSV_VERSION", "STEP_NO", "canonical_test_record_bytes",
]
