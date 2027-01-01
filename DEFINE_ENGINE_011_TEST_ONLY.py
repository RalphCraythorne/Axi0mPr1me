# FILE: DEFINE_ENGINE_011_TEST_ONLY.py
# CANONICAL ENGINE: 011 DEFINE
# FIRING POSITION: 07
# CLASS: SKILL
# IMPLEMENTATION CLASS: DefinitionRegistry
# STATUS: TEST_ONLY CANDIDATE; NOT REGISTERED; NOT BOUND; NOT PRODUCTION QUALIFIED
# AUTHORITY: Owner-ratified MSSV V2.0.0; master specification crosswalk.
# ITEM007 / ITEM009 FILE IDS: NOT_ALLOCATED_OR_VERIFIED
# SCOPE: Read-only exact resolver over a caller-supplied TEST_ONLY registry snapshot.

"""PRIME canonical Engine 011 — DEFINE (position 07), TEST_ONLY candidate.

DEFINE resolves an approved, versioned meaning for a term supplied by the
upstream WORD step. This candidate is deliberately read-only and operates
against a pinned TEST_ONLY registry snapshot supplied by its caller.

It does not create, approve, edit, supersede, persist, or revoke definitions.
It does not normalize terms, perform fuzzy matching, infer a domain, identify
entities, alter any of the ten PRIME record fields, determine truth, change
MODE, create evidence, allocate SEQUENCE, write a ledger, or emit ARC events.

The package-local snapshot digest uses a deterministic TEST_ONLY serializer.
It is not RFC 8785 JCS, a signature, proof of authorship, or proof of authority.
The fixture's APPROVED value is test data only. Production trust requires the
separately controlled and authenticated registry/authority chain.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
from typing import Any, Mapping, Optional


CANONICAL_ENGINE_ID = "011"
CANONICAL_ENGINE_NAME = "DEFINE"
ENGINE_ACRONYM = "DEF"
FIRING_POSITION = 7
ENGINE_CLASS = "SKILL"
IMPLEMENTATION_CLASS = "DefinitionRegistry"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
MSSV_VERSION = "2.0.0"
MSSV_BLOB_SHA256 = "8a8092832c03beede824cbdabad4cafe354cb560"
EXECUTION_PROFILE = "TEST_ONLY"
REGISTRY_TRUST = "TEST_ONLY_FIXTURE_NOT_AUTHENTICATED"
SERIALIZATION_ID = "DEFINE-TEST-ONLY-CANON-1"

ALLOWED_APPROVAL_STATES = frozenset({
    "APPROVED", "CANDIDATE", "REJECTED", "REVOKED", "SUPERSEDED"
})


class DefinitionRegistryError(ValueError):
    """Invalid or untrustworthy registry snapshot; fail closed."""


class DefinitionInputError(ValueError):
    """Invalid DEFINE request; the mandatory engine slot must fail."""


def _json_value(value: Any, *, path: str = "$") -> Any:
    """Validate JSON-compatible data without coercing types or values."""
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        raise ValueError(f"floating-point values are forbidden at {path}")
    if isinstance(value, list):
        return [_json_value(v, path=f"{path}[{i}]") for i, v in enumerate(value)]
    if isinstance(value, tuple):
        return [_json_value(v, path=f"{path}[{i}]") for i, v in enumerate(value)]
    if isinstance(value, Mapping):
        result = {}
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"non-string JSON object key at {path}")
            result[key] = _json_value(item, path=f"{path}.{key}")
        return result
    raise ValueError(f"unsupported JSON value at {path}: {type(value).__name__}")


def _canonical_bytes(value: Any) -> bytes:
    """Package-local stable encoding; explicitly not production JCS."""
    safe = _json_value(value)
    return json.dumps(
        safe,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def _sha256(value: Any) -> str:
    return hashlib.sha256(_canonical_bytes(value)).hexdigest()


def _required_text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise DefinitionRegistryError(f"{label} must be a non-empty string")
    # Preserve exact supplied text. No trim, casefold, NFC/NFKC or rewrite.
    return value


def _parse_instant(value: Any, label: str) -> datetime:
    if not isinstance(value, str) or not value:
        raise DefinitionRegistryError(f"{label} must be an ISO-8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise DefinitionRegistryError(f"{label} is not a valid ISO-8601 timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise DefinitionRegistryError(f"{label} must include an explicit UTC offset")
    return parsed.astimezone(timezone.utc)


def _validate_mode(value: Any) -> Optional[int]:
    if value is None:
        return None
    # bool is a subclass of int in Python; reject it explicitly.
    if isinstance(value, bool) or not isinstance(value, int) or value not in (0, 1):
        raise DefinitionInputError("MODE must be exact integer 0 or 1 when supplied")
    return value


@dataclass(frozen=True)
class _Entry:
    definition_id: str
    term_id: str
    term_text: str
    meaning: str
    definition_version: str
    language: str
    scope_id: str
    approval_state: str
    effective_from: datetime
    effective_to: Optional[datetime]
    supersedes_definition_id: Optional[str]

    @classmethod
    def from_mapping(cls, raw: Any, index: int) -> "_Entry":
        if not isinstance(raw, Mapping):
            raise DefinitionRegistryError(f"entries[{index}] must be an object")
        allowed = {
            "definition_id", "term_id", "term_text", "meaning",
            "definition_version", "language", "scope_id", "approval_state",
            "effective_from", "effective_to", "supersedes_definition_id",
        }
        unknown = set(raw) - allowed
        missing = allowed_required = {
            "definition_id", "term_id", "term_text", "meaning",
            "definition_version", "language", "scope_id", "approval_state",
            "effective_from",
        } - set(raw)
        if unknown:
            raise DefinitionRegistryError(
                f"entries[{index}] contains unsupported keys: {sorted(unknown)}"
            )
        if missing:
            raise DefinitionRegistryError(
                f"entries[{index}] is missing keys: {sorted(allowed_required)}"
            )
        approval = _required_text(raw["approval_state"], f"entries[{index}].approval_state")
        if approval not in ALLOWED_APPROVAL_STATES:
            raise DefinitionRegistryError(
                f"entries[{index}].approval_state is not a registered state"
            )
        effective_from = _parse_instant(raw["effective_from"], f"entries[{index}].effective_from")
        effective_to_raw = raw.get("effective_to")
        effective_to = (
            None if effective_to_raw is None
            else _parse_instant(effective_to_raw, f"entries[{index}].effective_to")
        )
        if effective_to is not None and effective_to <= effective_from:
            raise DefinitionRegistryError(
                f"entries[{index}].effective_to must be later than effective_from"
            )
        supersedes = raw.get("supersedes_definition_id")
        if supersedes is not None:
            supersedes = _required_text(supersedes, f"entries[{index}].supersedes_definition_id")
        return cls(
            definition_id=_required_text(raw["definition_id"], f"entries[{index}].definition_id"),
            term_id=_required_text(raw["term_id"], f"entries[{index}].term_id"),
            term_text=_required_text(raw["term_text"], f"entries[{index}].term_text"),
            meaning=_required_text(raw["meaning"], f"entries[{index}].meaning"),
            definition_version=_required_text(
                raw["definition_version"], f"entries[{index}].definition_version"
            ),
            language=_required_text(raw["language"], f"entries[{index}].language"),
            scope_id=_required_text(raw["scope_id"], f"entries[{index}].scope_id"),
            approval_state=approval,
            effective_from=effective_from,
            effective_to=effective_to,
            supersedes_definition_id=supersedes,
        )

    def active_at(self, instant: datetime) -> bool:
        return self.effective_from <= instant and (
            self.effective_to is None or instant < self.effective_to
        )

    def as_result(self) -> dict[str, Any]:
        return {
            "definition_id": self.definition_id,
            "term_id": self.term_id,
            "term_text": self.term_text,
            "meaning": self.meaning,
            "definition_version": self.definition_version,
            "language": self.language,
            "scope_id": self.scope_id,
            "effective_from": self.effective_from.isoformat().replace("+00:00", "Z"),
            "effective_to": (
                self.effective_to.isoformat().replace("+00:00", "Z")
                if self.effective_to else None
            ),
            "supersedes_definition_id": self.supersedes_definition_id,
        }


@dataclass(frozen=True)
class _Request:
    term_text: str
    term_id: Optional[str]
    language: str
    as_of: datetime
    domain_id: Optional[str]
    source_ref: Optional[str]
    mode: Optional[int]

    @classmethod
    def from_mapping(cls, raw: Any) -> "_Request":
        if not isinstance(raw, Mapping):
            raise DefinitionInputError("request must be an object")
        allowed = {"term_text", "term_id", "language", "as_of", "domain_id", "source_ref", "mode"}
        unknown = set(raw) - allowed
        if unknown:
            raise DefinitionInputError(f"request contains unsupported keys: {sorted(unknown)}")
        required = {"term_text", "language", "as_of"}
        missing = required - set(raw)
        if missing:
            raise DefinitionInputError(f"request is missing keys: {sorted(missing)}")
        term_text = raw["term_text"]
        if not isinstance(term_text, str) or not term_text.strip():
            raise DefinitionInputError("term_text must be a non-empty exact string")
        term_id = raw.get("term_id")
        if term_id is not None and (not isinstance(term_id, str) or not term_id.strip()):
            raise DefinitionInputError("term_id must be a non-empty exact string when supplied")
        language = raw["language"]
        if not isinstance(language, str) or not language.strip():
            raise DefinitionInputError("language must be a non-empty exact string")
        try:
            as_of = _parse_instant(raw["as_of"], "as_of")
        except DefinitionRegistryError as exc:
            raise DefinitionInputError(str(exc)) from exc
        domain_id = raw.get("domain_id")
        if domain_id is not None and (not isinstance(domain_id, str) or not domain_id.strip()):
            raise DefinitionInputError("domain_id must be a non-empty exact string when supplied")
        source_ref = raw.get("source_ref")
        if source_ref is not None and (not isinstance(source_ref, str) or not source_ref.strip()):
            raise DefinitionInputError("source_ref must be a non-empty exact string when supplied")
        return cls(
            term_text=term_text,
            term_id=term_id,
            language=language,
            as_of=as_of,
            domain_id=domain_id,
            source_ref=source_ref,
            mode=_validate_mode(raw.get("mode")),
        )

    def as_digest_input(self) -> dict[str, Any]:
        return {
            "term_text": self.term_text,
            "term_id": self.term_id,
            "language": self.language,
            "as_of": self.as_of.isoformat().replace("+00:00", "Z"),
            "domain_id": self.domain_id,
            "source_ref": self.source_ref,
            "mode": self.mode,
        }


class DefinitionRegistry:
    """Read-only resolver over one immutable, explicitly TEST_ONLY snapshot.

    The class accepts no path, database handle, network client, writer callback,
    authority key, or production mode. Its only operation is `execute()`.
    """

    INPUTS = ("term_text", "term_id", "language", "as_of", "domain_id", "source_ref", "mode")
    OUTPUTS = ("resolution_status", "definition", "candidate_definition_ids", "receipt")

    def __init__(
        self,
        snapshot: Mapping[str, Any],
        *,
        expected_snapshot_sha256: Optional[str] = None,
    ) -> None:
        if not isinstance(snapshot, Mapping):
            raise DefinitionRegistryError("snapshot must be an object")
        allowed = {"registry_id", "registry_version", "snapshot_status", "entries"}
        unknown = set(snapshot) - allowed
        missing = allowed - set(snapshot)
        if unknown:
            raise DefinitionRegistryError(f"snapshot contains unsupported keys: {sorted(unknown)}")
        if missing:
            raise DefinitionRegistryError(f"snapshot is missing keys: {sorted(missing)}")
        if snapshot.get("snapshot_status") != "TEST_ONLY_FIXTURE":
            raise DefinitionRegistryError(
                "snapshot_status must equal TEST_ONLY_FIXTURE; production trust is not implemented"
            )
        self.registry_id = _required_text(snapshot["registry_id"], "registry_id")
        self.registry_version = _required_text(snapshot["registry_version"], "registry_version")
        entries_raw = snapshot["entries"]
        if not isinstance(entries_raw, (list, tuple)):
            raise DefinitionRegistryError("entries must be an ordered array")
        try:
            self.snapshot_sha256 = _sha256(snapshot)
        except (TypeError, ValueError) as exc:
            raise DefinitionRegistryError(
                f"snapshot contains a value outside the TEST_ONLY JSON profile: {exc}"
            ) from exc
        if expected_snapshot_sha256 is not None:
            if not isinstance(expected_snapshot_sha256, str) or len(expected_snapshot_sha256) != 64:
                raise DefinitionRegistryError("expected_snapshot_sha256 must be a 64-character hex digest")
            try:
                int(expected_snapshot_sha256, 16)
            except ValueError as exc:
                raise DefinitionRegistryError("expected_snapshot_sha256 must be hexadecimal") from exc
            if expected_snapshot_sha256.lower() != self.snapshot_sha256:
                raise DefinitionRegistryError("snapshot digest does not match expected_snapshot_sha256")
        parsed = tuple(_Entry.from_mapping(entry, i) for i, entry in enumerate(entries_raw))
        ids = [entry.definition_id for entry in parsed]
        if len(ids) != len(set(ids)):
            raise DefinitionRegistryError("duplicate definition_id values are not permitted")
        self._entries = parsed
        # Deep-copy the JSON-safe source to prevent caller mutation changing this instance.
        self._snapshot_identity = {
            "registry_id": self.registry_id,
            "registry_version": self.registry_version,
            "snapshot_sha256": self.snapshot_sha256,
        }

    @staticmethod
    def _validity_matches(entry: _Entry, request: _Request) -> bool:
        return entry.active_at(request.as_of)

    @staticmethod
    def _scope_matches(entry: _Entry, request: _Request) -> bool:
        if request.domain_id is None:
            # Domain-specific meanings are not guessed before domain assignment.
            return entry.scope_id == "GLOBAL"
        return entry.scope_id in ("GLOBAL", request.domain_id)

    def execute(self, request: Mapping[str, Any]) -> dict[str, Any]:
        """Resolve one supplied term; always reports FIRED or FAILED slot state.

        A semantic miss is a successful execution with UNRESOLVED status.
        Ambiguity and registry conflict are retained, never guessed away.
        Invalid request shape is a failed mandatory engine invocation.
        """
        try:
            query = _Request.from_mapping(request)
        except (DefinitionInputError, TypeError, ValueError) as exc:
            return self._failed(str(exc), code="INVALID_DEFINE_REQUEST")

        query_data = query.as_digest_input()
        query_digest = _sha256(query_data)
        base = {
            "engine_id": CANONICAL_ENGINE_ID,
            "engine_name": CANONICAL_ENGINE_NAME,
            "firing_position": FIRING_POSITION,
            "engine_class": ENGINE_CLASS,
            "implementation_class": IMPLEMENTATION_CLASS,
            "execution_profile": EXECUTION_PROFILE,
            "arc_slot_outcome": "FIRED",
            "resolution_status": None,
            "reason_code": None,
            "definition": None,
            "candidate_definition_ids": [],
        }

        matched_term = [
            entry for entry in self._entries
            if entry.language == query.language
            and (entry.term_id == query.term_id if query.term_id is not None else entry.term_text == query.term_text)
            and entry.term_text == query.term_text
        ]
        if not matched_term:
            return self._semantic_result(
                base, query_digest, query_data,
                status="UNRESOLVED", reason="NO_DEFINITION_FOR_EXACT_TERM",
                candidates=[], definition=None,
            )

        applicable = [entry for entry in matched_term if self._scope_matches(entry, query)]
        if not applicable:
            return self._semantic_result(
                base, query_digest, query_data,
                status="UNRESOLVED", reason="NO_DEFINITION_FOR_SCOPE",
                candidates=[], definition=None,
            )

        active = [entry for entry in applicable if self._validity_matches(entry, query)]
        if not active:
            return self._semantic_result(
                base, query_digest, query_data,
                status="UNRESOLVED", reason="NO_DEFINITION_ACTIVE_AT_AS_OF",
                candidates=[], definition=None,
            )

        approved = [entry for entry in active if entry.approval_state == "APPROVED"]
        if not approved:
            return self._semantic_result(
                base, query_digest, query_data,
                status="UNRESOLVED", reason="NO_APPROVED_ACTIVE_DEFINITION",
                candidates=sorted(entry.definition_id for entry in active),
                definition=None,
            )

        if len(approved) > 1:
            scopes = {entry.scope_id for entry in approved}
            status = "AMBIGUOUS" if len(scopes) > 1 else "CONFLICT"
            reason = "MULTIPLE_APPLICABLE_SCOPES" if status == "AMBIGUOUS" else "OVERLAPPING_APPROVED_VERSIONS"
            return self._semantic_result(
                base, query_digest, query_data,
                status=status, reason=reason,
                candidates=sorted(entry.definition_id for entry in approved),
                definition=None,
            )

        selected = approved[0]
        return self._semantic_result(
            base, query_digest, query_data,
            status="RESOLVED", reason="EXACT_APPROVED_VERSION_MATCH",
            candidates=[selected.definition_id],
            definition=selected.as_result(),
        )

    def _semantic_result(
        self,
        base: dict[str, Any],
        query_digest: str,
        query_data: dict[str, Any],
        *,
        status: str,
        reason: str,
        candidates: list[str],
        definition: Optional[dict[str, Any]],
    ) -> dict[str, Any]:
        result = dict(base)
        result.update({
            "resolution_status": status,
            "reason_code": reason,
            "definition": definition,
            "candidate_definition_ids": candidates,
        })
        receipt_body = {
            "schema": "PRIME-DEFINE-TESTONLY-RECEIPT",
            "schema_version": "1.0.0",
            "engine_id": CANONICAL_ENGINE_ID,
            "firing_position": FIRING_POSITION,
            "registry_id": self.registry_id,
            "registry_version": self.registry_version,
            "registry_snapshot_sha256": self.snapshot_sha256,
            "registry_trust": REGISTRY_TRUST,
            "serialization_id": SERIALIZATION_ID,
            "query": query_data,
            "query_sha256": query_digest,
            "resolution_status": status,
            "reason_code": reason,
            "candidate_definition_ids": candidates,
            "definition": definition,
            "mode_effect": "NO_CHANGE",
            "ten_field_record_effect": "NONE",
            "registry_write_effect": "NONE",
        }
        result["receipt"] = {
            **receipt_body,
            "result_sha256": _sha256(receipt_body),
            "authority_statement": "TEST_ONLY_FIXTURE_DECLARATION_NOT_AUTHENTICATED",
        }
        return result

    def _failed(self, message: str, *, code: str) -> dict[str, Any]:
        return {
            "engine_id": CANONICAL_ENGINE_ID,
            "engine_name": CANONICAL_ENGINE_NAME,
            "firing_position": FIRING_POSITION,
            "engine_class": ENGINE_CLASS,
            "implementation_class": IMPLEMENTATION_CLASS,
            "execution_profile": EXECUTION_PROFILE,
            "arc_slot_outcome": "FAILED",
            "resolution_status": "INVALID",
            "reason_code": code,
            "error": message,
            "definition": None,
            "candidate_definition_ids": [],
            "receipt": {
                "schema": "PRIME-DEFINE-TESTONLY-FAILURE-RECEIPT",
                "schema_version": "1.0.0",
                "engine_id": CANONICAL_ENGINE_ID,
                "firing_position": FIRING_POSITION,
                "registry_snapshot_sha256": self.snapshot_sha256,
                "error_code": code,
                "error": message,
                "registry_write_effect": "NONE",
                "ten_field_record_effect": "NONE",
                "mode_effect": "NO_CHANGE",
                "authority_statement": "TEST_ONLY_FIXTURE_DECLARATION_NOT_AUTHENTICATED",
            },
        }

    def describe(self) -> dict[str, Any]:
        """Return immutable identity/scope metadata; no mutable internals."""
        return {
            "engine_id": CANONICAL_ENGINE_ID,
            "engine_name": CANONICAL_ENGINE_NAME,
            "acronym": ENGINE_ACRONYM,
            "firing_position": FIRING_POSITION,
            "engine_class": ENGINE_CLASS,
            "implementation_class": IMPLEMENTATION_CLASS,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": EXECUTION_PROFILE,
            "registry_id": self.registry_id,
            "registry_version": self.registry_version,
            "registry_snapshot_sha256": self.snapshot_sha256,
            "registry_trust": REGISTRY_TRUST,
            "field_mutation": False,
            "registry_mutation": False,
            "production_qualified": False,
        }


__all__ = [
    "DefinitionRegistry", "DefinitionRegistryError", "DefinitionInputError",
    "CANONICAL_ENGINE_ID", "CANONICAL_ENGINE_NAME", "ENGINE_ACRONYM",
    "FIRING_POSITION", "ENGINE_CLASS", "IMPLEMENTATION_CLASS",
    "IMPLEMENTATION_VERSION", "MSSV_VERSION", "MSSV_BLOB_SHA256",
    "EXECUTION_PROFILE", "REGISTRY_TRUST", "SERIALIZATION_ID",
]
