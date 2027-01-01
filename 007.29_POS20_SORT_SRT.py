"""PRIME Engine 016 SORT — deterministic TEST_ONLY classification candidate.

Proposed Item 007 filename: 007.29_POS20_SORT_SRT.py
Formal Item 001 allocation: NOT VERIFIED / NOT ALLOCATED.
This module is fixture-only. It does not implement production trust, ARC, persistence,
cryptographic signatures, or an approved production taxonomy.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
import hashlib
import json
import re
import threading
from typing import Any, Mapping

ENGINE_ID = "016"
ENGINE_NAME = "SORT"
ENGINE_ACRONYM = "SRT"
POSITION = 20
ENGINE_CLASS = "SKILL"
PROPOSED_IMPLEMENTATION_FILE = "007.29_POS20_SORT_SRT.py"
IMPLEMENTATION_FILE_STATUS = "PROPOSED_NOT_ALLOCATED"
EXECUTION_PROFILE = "TEST_ONLY"
CANONICAL_FIELDS = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION",
    "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)
CANONICALIZATION_ID = "SORT-TEST-CJSON-1"
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class SortError(ValueError):
    """Base error for rejected TEST_ONLY SORT requests."""


class SortInputError(SortError):
    """Input request or record is invalid."""


class SortPolicyError(SortError):
    """Pinned TEST_ONLY fixture policy is invalid or inconsistent."""


class SortIdempotencyConflict(SortError):
    """An idempotency key was reused with different request content."""


def canonical_bytes(value: Any) -> bytes:
    """Implementation-local deterministic JSON; explicitly not JCS/RFC 8785."""
    try:
        text = json.dumps(
            value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise SortInputError(f"VALUE_NOT_CANONICALIZABLE: {exc}") from exc
    return text.encode("utf-8", errors="strict")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_object(value: Any) -> str:
    return sha256_bytes(canonical_bytes(value))


def _nonempty(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise SortInputError(f"INVALID_{field.upper()}")
    return value


def _require_sha(value: Any, field: str) -> str:
    if not isinstance(value, str) or not SHA256_RE.fullmatch(value):
        raise SortInputError(f"INVALID_{field.upper()}")
    return value


@dataclass(frozen=True)
class SortPolicy:
    """Pinned synthetic registry/ruleset fixture for local TEST_ONLY classification."""
    scheme_id: str
    scheme_version: str
    registry: Mapping[str, Any]
    ruleset: Mapping[str, Any]
    classifier_id: str
    classifier_version: str

    @property
    def registry_digest(self) -> str:
        payload = dict(self.registry)
        payload.pop("content_digest", None)
        return digest_object(payload)

    @property
    def ruleset_digest(self) -> str:
        payload = dict(self.ruleset)
        payload.pop("content_digest", None)
        return digest_object(payload)

    @classmethod
    def from_test_fixture(
        cls,
        *,
        scheme_id: str,
        scheme_version: str,
        classes: list[dict[str, Any]],
        rules: list[dict[str, Any]],
        classifier_id: str = "SORT-EXACT-FIXTURE",
        classifier_version: str = "1.0.0",
        registry_id: str = "SORT-TEST-REGISTRY",
        registry_version: str = "1.0.0",
        ruleset_id: str = "SORT-EXACT-RULESET",
        ruleset_version: str = "1.0.0",
    ) -> "SortPolicy":
        registry: dict[str, Any] = {
            "schema_id": "SORT_TEST_CLASS_REGISTRY",
            "schema_version": "1",
            "registry_id": registry_id,
            "registry_version": registry_version,
            "scheme_id": scheme_id,
            "scheme_version": scheme_version,
            "canonicalization_id": CANONICALIZATION_ID,
            "approval_state": "TEST_ONLY_FIXTURE",
            "classes": deepcopy(classes),
        }
        ruleset: dict[str, Any] = {
            "ruleset_id": ruleset_id,
            "ruleset_version": ruleset_version,
            "classifier_id": classifier_id,
            "classifier_version": classifier_version,
            "matching": "EXACT_TARGET_VALUE",
            "rules": deepcopy(rules),
        }
        registry["content_digest"] = digest_object(registry)
        ruleset["content_digest"] = digest_object(ruleset)
        return cls(
            scheme_id=scheme_id,
            scheme_version=scheme_version,
            registry=registry,
            ruleset=ruleset,
            classifier_id=classifier_id,
            classifier_version=classifier_version,
        )


class ClassificationEngine:
    """Position-20 SORT fixture classifier; no ARC dispatch or persistence."""

    canonical_engine_id = ENGINE_ID
    canonical_position = POSITION
    engine_class = ENGINE_CLASS
    implementation_file = PROPOSED_IMPLEMENTATION_FILE
    implementation_file_status = IMPLEMENTATION_FILE_STATUS

    def __init__(self, policy: SortPolicy):
        if not isinstance(policy, SortPolicy):
            raise SortPolicyError("POLICY_TYPE_INVALID")
        self._policy = deepcopy(policy)
        self._lock = threading.RLock()
        self._idempotency: dict[str, tuple[str, dict[str, Any]]] = {}
        self._validate_policy()

    def _validate_policy(self) -> None:
        reg = dict(self._policy.registry)
        supplied_reg_digest = reg.get("content_digest")
        reg_body = dict(reg)
        reg_body.pop("content_digest", None)
        if supplied_reg_digest != digest_object(reg_body):
            raise SortPolicyError("CLASS_REGISTRY_DIGEST_INVALID")
        if reg.get("approval_state") != "TEST_ONLY_FIXTURE":
            raise SortPolicyError("NON_TEST_FIXTURE_REGISTRY_REJECTED")
        if reg.get("canonicalization_id") != CANONICALIZATION_ID:
            raise SortPolicyError("REGISTRY_CANONICALIZATION_UNSUPPORTED")
        if reg.get("scheme_id") != self._policy.scheme_id or reg.get("scheme_version") != self._policy.scheme_version:
            raise SortPolicyError("SCHEME_BINDING_MISMATCH")
        if not isinstance(reg.get("classes"), list) or not reg["classes"]:
            raise SortPolicyError("CLASS_REGISTRY_EMPTY_OR_INVALID")

        class_ids: set[str] = set()
        for item in reg["classes"]:
            if not isinstance(item, dict):
                raise SortPolicyError("CLASS_ENTRY_INVALID")
            cid = item.get("class_id")
            label = item.get("canonical_label")
            if not isinstance(cid, str) or not cid or cid in class_ids:
                raise SortPolicyError("CLASS_ID_MISSING_OR_DUPLICATE")
            if not isinstance(label, str) or not label:
                raise SortPolicyError("CLASS_LABEL_INVALID")
            if item.get("active", True) is not True:
                # Historical inactive classes remain in the fixture but cannot be selected.
                continue
            class_ids.add(cid)
        if not class_ids:
            raise SortPolicyError("NO_ACTIVE_CLASSES")
        for item in reg["classes"]:
            parent = item.get("parent_class_id")
            if parent is not None and parent not in {x.get("class_id") for x in reg["classes"]}:
                raise SortPolicyError("CLASS_PARENT_NOT_FOUND")

        # Parent-cycle guard.
        parents = {x["class_id"]: x.get("parent_class_id") for x in reg["classes"]}
        for cid in parents:
            seen: set[str] = set()
            cur = cid
            while cur is not None:
                if cur in seen:
                    raise SortPolicyError("CLASS_HIERARCHY_CYCLE")
                seen.add(cur)
                cur = parents.get(cur)

        ruleset = dict(self._policy.ruleset)
        supplied_rules_digest = ruleset.get("content_digest")
        rules_body = dict(ruleset)
        rules_body.pop("content_digest", None)
        if supplied_rules_digest != digest_object(rules_body):
            raise SortPolicyError("RULESET_DIGEST_INVALID")
        if ruleset.get("classifier_id") != self._policy.classifier_id or ruleset.get("classifier_version") != self._policy.classifier_version:
            raise SortPolicyError("CLASSIFIER_BINDING_MISMATCH")
        if ruleset.get("matching") != "EXACT_TARGET_VALUE" or not isinstance(ruleset.get("rules"), list):
            raise SortPolicyError("RULESET_SCHEMA_UNSUPPORTED")
        for rule in ruleset["rules"]:
            if not isinstance(rule, dict) or not isinstance(rule.get("target_value"), str):
                raise SortPolicyError("CLASSIFICATION_RULE_INVALID")
            ids = rule.get("class_ids")
            if not isinstance(ids, list) or not ids or any(x not in class_ids for x in ids):
                raise SortPolicyError("RULE_REFERENCES_UNKNOWN_OR_INACTIVE_CLASS")
            ctx = rule.get("context_equals", {})
            if not isinstance(ctx, dict):
                raise SortPolicyError("RULE_CONTEXT_INVALID")

    def classify(self, request: Mapping[str, Any]) -> dict[str, Any]:
        req = self._validate_request(request)
        fingerprint = digest_object(req)
        idem_key = req["idempotency_key"]
        with self._lock:
            prior = self._idempotency.get(idem_key)
            if prior is not None:
                prior_fingerprint, prior_result = prior
                if prior_fingerprint != fingerprint:
                    raise SortIdempotencyConflict("IDEMPOTENCY_KEY_REUSED_WITH_DIFFERENT_CONTENT")
                return deepcopy(prior_result)

            result = self._classify_validated(req, fingerprint)
            self._idempotency[idem_key] = (fingerprint, deepcopy(result))
            return result

    def _validate_request(self, request: Mapping[str, Any]) -> dict[str, Any]:
        if not isinstance(request, Mapping):
            raise SortInputError("REQUEST_NOT_MAPPING")
        req = deepcopy(dict(request))
        required = {
            "arc_run_id", "claim_id", "record_hash", "record_fields", "target_value",
            "classification_request_id", "classification_scheme_id", "classification_scheme_version",
            "class_registry_digest", "classifier_id", "classifier_version", "ruleset_id",
            "ruleset_version", "context_refs", "activation_ref", "idempotency_key", "execution_profile",
        }
        optional = {"domain_assignment_ref"}
        missing = required - set(req)
        extra = set(req) - required - optional
        if missing:
            raise SortInputError("REQUEST_FIELDS_MISSING:" + ",".join(sorted(missing)))
        if extra:
            raise SortInputError("REQUEST_FIELDS_UNKNOWN:" + ",".join(sorted(extra)))
        for field in ("arc_run_id", "claim_id", "classification_request_id", "idempotency_key"):
            _nonempty(req[field], field)
        if req["execution_profile"] != EXECUTION_PROFILE:
            raise SortInputError("EXECUTION_PROFILE_NOT_SUPPORTED_BY_CANDIDATE")
        if req.get("classification_scheme_id") != self._policy.scheme_id or req.get("classification_scheme_version") != self._policy.scheme_version:
            raise SortInputError("CLASSIFICATION_SCHEME_MISMATCH")
        if req.get("classifier_id") != self._policy.classifier_id or req.get("classifier_version") != self._policy.classifier_version:
            raise SortInputError("CLASSIFIER_VERSION_MISMATCH")
        ruleset = self._policy.ruleset
        if req.get("ruleset_id") != ruleset.get("ruleset_id") or req.get("ruleset_version") != ruleset.get("ruleset_version"):
            raise SortInputError("RULESET_VERSION_MISMATCH")
        _require_sha(req.get("record_hash"), "record_hash")
        _require_sha(req.get("class_registry_digest"), "class_registry_digest")
        if req["class_registry_digest"] != self._policy.registry_digest:
            raise SortInputError("CLASS_REGISTRY_PIN_MISMATCH")

        fields = req.get("record_fields")
        if not isinstance(fields, Mapping) or tuple(fields.keys()) != CANONICAL_FIELDS:
            raise SortInputError("RECORD_FIELDS_NOT_EXACT_CANONICAL_ORDER")
        if isinstance(fields.get("SEQUENCE"), bool) or not isinstance(fields.get("SEQUENCE"), int) or fields["SEQUENCE"] <= 0:
            raise SortInputError("RECORD_SEQUENCE_INVALID")
        if isinstance(fields.get("MODE"), bool) or fields.get("MODE") not in (0, 1):
            raise SortInputError("RECORD_MODE_INVALID")
        if not isinstance(fields.get("TARGET"), str) or not fields["TARGET"]:
            raise SortInputError("RECORD_TARGET_INVALID")
        if not isinstance(req["target_value"], str) or req["target_value"] != fields["TARGET"]:
            raise SortInputError("TARGET_BINDING_MISMATCH")
        if digest_object(dict(fields)) != req["record_hash"]:
            raise SortInputError("RECORD_HASH_MISMATCH")
        if not isinstance(req["context_refs"], list):
            raise SortInputError("CONTEXT_REFS_INVALID")
        for ref in req["context_refs"]:
            if not isinstance(ref, dict):
                raise SortInputError("CONTEXT_REF_INVALID")
        activation = req["activation_ref"]
        if not isinstance(activation, dict):
            raise SortInputError("ACTIVATION_REF_INVALID")
        if activation.get("engine_id") != ENGINE_ID or activation.get("position") != POSITION or activation.get("decision") != "FIRE":
            raise SortInputError("POSITION_20_ACTIVATION_BINDING_INVALID")
        _nonempty(activation.get("activation_id"), "activation_id")
        if "domain_assignment_ref" in req and req["domain_assignment_ref"] is not None and not isinstance(req["domain_assignment_ref"], dict):
            raise SortInputError("DOMAIN_ASSIGNMENT_REF_INVALID")
        # Verify all request content is representable in the declared local JSON profile.
        canonical_bytes(req)
        return req

    def _classify_validated(self, req: dict[str, Any], fingerprint: str) -> dict[str, Any]:
        reg = self._policy.registry
        classes = {x["class_id"]: x for x in reg["classes"] if x.get("active", True) is True}
        context_map: dict[str, Any] = {}
        for ref in req["context_refs"]:
            if "key" in ref and "value" in ref:
                key = ref["key"]
                if key in context_map and context_map[key] != ref["value"]:
                    # Contradictory context references are retained as ambiguity rather than guessed.
                    context_map[key] = {"CONFLICTING_VALUES": [context_map[key], ref["value"]]}
                else:
                    context_map[key] = ref["value"]

        candidate_ids: set[str] = set()
        for rule in self._policy.ruleset["rules"]:
            if rule["target_value"] != req["target_value"]:
                continue
            conditions = rule.get("context_equals", {})
            if all(context_map.get(k) == v for k, v in conditions.items()):
                candidate_ids.update(rule["class_ids"])

        status = "UNRESOLVED"
        selected_id = None
        reasons: list[str] = []
        if len(candidate_ids) == 1:
            selected_id = next(iter(candidate_ids))
            status = "CLASSIFIED"
            reasons.append("EXACT_PINNED_TARGET_RULE_MATCH")
        elif len(candidate_ids) > 1:
            status = "AMBIGUOUS"
            reasons.append("MULTIPLE_REGISTERED_CLASSES_NO_APPROVED_TIEBREAK")
        else:
            reasons.append("NO_EXACT_REGISTERED_TARGET_RULE")

        domain_ref = req.get("domain_assignment_ref")
        if selected_id is not None and domain_ref is not None:
            allowed = domain_ref.get("allowed_class_ids")
            if allowed is not None:
                if not isinstance(allowed, list) or any(not isinstance(x, str) for x in allowed):
                    raise SortInputError("DOMAIN_ALLOWED_CLASS_IDS_INVALID")
                if selected_id not in allowed:
                    status = "CONFLICT"
                    selected_id = None
                    reasons = ["SORT_CLASS_CONFLICTS_WITH_READ_ONLY_ARC_DOMAIN_ASSIGNMENT"]

        selected = classes.get(selected_id) if selected_id else None
        payload: dict[str, Any] = {
            "classification_result_id": "sortres-" + fingerprint[:24],
            "arc_run_id": req["arc_run_id"],
            "claim_id": req["claim_id"],
            "engine_id": ENGINE_ID,
            "position": POSITION,
            "classification_request_id": req["classification_request_id"],
            "input_record_hash": req["record_hash"],
            "target_binding": {
                "field": "TARGET",
                "value_digest": digest_object(req["target_value"]),
            },
            "classification_status": status,
            "selected_class_id": selected_id,
            "selected_class_label": selected.get("canonical_label") if selected else None,
            "parent_path": self._parent_path(selected_id, classes) if selected_id else [],
            "candidate_class_ids": sorted(candidate_ids),
            "reason_codes": reasons,
            "scheme_id": self._policy.scheme_id,
            "scheme_version": self._policy.scheme_version,
            "class_registry_digest": self._policy.registry_digest,
            "classifier_id": self._policy.classifier_id,
            "classifier_version": self._policy.classifier_version,
            "ruleset_id": self._policy.ruleset.get("ruleset_id"),
            "ruleset_version": self._policy.ruleset.get("ruleset_version"),
            "ruleset_digest": self._policy.ruleset_digest,
            "feature_refs": deepcopy(req["context_refs"]),
            "domain_assignment_ref": deepcopy(domain_ref),
            "activation_ref": deepcopy(req["activation_ref"]),
            "execution_profile": EXECUTION_PROFILE,
            "canonicalization_id": CANONICALIZATION_ID,
        }
        payload["result_digest"] = digest_object(payload)
        return payload

    @staticmethod
    def _parent_path(class_id: str, classes: Mapping[str, dict[str, Any]]) -> list[str]:
        path: list[str] = []
        current = classes.get(class_id)
        seen: set[str] = set()
        while current is not None:
            cid = current["class_id"]
            if cid in seen:
                raise SortPolicyError("CLASS_HIERARCHY_CYCLE")
            seen.add(cid)
            path.append(cid)
            parent = current.get("parent_class_id")
            current = classes.get(parent) if parent else None
        return list(reversed(path))

    @staticmethod
    def verify_result(result: Mapping[str, Any]) -> bool:
        if not isinstance(result, Mapping):
            return False
        body = dict(result)
        supplied = body.pop("result_digest", None)
        if not isinstance(supplied, str) or not SHA256_RE.fullmatch(supplied):
            return False
        try:
            return digest_object(body) == supplied
        except SortError:
            return False
