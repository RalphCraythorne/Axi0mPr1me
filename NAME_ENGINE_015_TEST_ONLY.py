""" 
FILE ID: NOT_ALLOCATED — local TEST_ONLY candidate; no permanent Item001 ID claimed.
CANONICAL FILENAME: NAME_ENGINE_015_TEST_ONLY.py
TITLE: PRIME canonical engine 015 — NAME (NME)
PURPOSE: Resolve explicitly supplied entity mentions against a pinned TEST_ONLY registry snapshot.
FILE TYPE / FORMAT: Python 3 source module; standard library only.
VERSION: 0.1.0-test-only
STATUS: TEST_ONLY CANDIDATE — PROPOSED; NOT RATIFIED; NOT BOUND; NOT PRODUCTION QUALIFIED.
PROJECT: Axi0mPr1me / PRIME.
OWNER: Repository owner.
CREATED DATE: 2026-12-31
CREATED TIME: NOT_RECORDED
TIME ZONE: Africa/Johannesburg
CREATED BY: GPT-6 under the current user-directed build request.
GENERATOR / TOOL: ChatGPT; Python standard library.
PARENT FILE ID AND VERSION: NOT_ALLOCATED — standalone candidate built from the governing MSSV V2.0.0 crosswalk and the PRIME39 binding crosswalk.
SOURCE / ORIGIN: Library source evidence: MSSV V2.0.0 (owner-ratified; blob SHA 8a8092832c03beede824cbdabad4cafe354cb560), §17 binding crosswalk; PRIME39_ENGINE_BINDING_CROSSWALK.csv. No repository checkout or remote branch was read in this task.
INPUT FILES AND VERSIONS: Governing MSSV V2.0.0; current Library crosswalk content; this candidate's contract proposal.
ACTUAL LOCAL PATH: /mnt/data/PRIME_NAME_ENGINE_015_TEST_ONLY/NAME_ENGINE_015_TEST_ONLY.py
INTENDED GIT PATH: NOT_ALLOCATED — Item001 allocation and target tree not read back.
FILES CREATED OR MODIFIED: This candidate package only; no user repository files changed.
SIDE EFFECTS: In-memory matching and deterministic digest calculation only. No filesystem writes by the engine, network access, ledger/ARC writes or mutation of supplied records.
SECURITY / CREDENTIAL RULES: No credentials, keys, external lookups or production authority. The registry is a synthetic TEST_ONLY fixture.
VALIDATION / TESTS: See PACKAGE_STATUS.json; results are limited to the exact local test run.
KNOWN LIMITATIONS: No production registry/signature verification, fuzzy matching, entity creation, source authentication, persistent identity registry, dispatcher/ARC integration or cross-platform qualification.
RELATED AUTHORITIES: Item001, Item002, Item005 MSSV V2.0.0, Item007, Item009, ARC ORC, and approved controlled binding/registry artefacts when available.
SPECIFICATION AUTHORITY: Item005 MSSV V2.0.0 OWNER-RATIFIED; V2.1.0 remains an unratified candidate.
COMPONENT ID / RESPONSIBILITY: Canonical engine ID 015 — NAME; canonical firing position 08; class SKILL; proposed binding class EntityIdentifier.
IMPLEMENTATION SCOPE: TEST_ONLY REFERENCE CANDIDATE — does not establish canonical binding or production implementation.
REVISION HISTORY: 0.1.0-test-only — initial deterministic exact-match resolver with explicit ambiguity/conflict holds.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import json
from collections.abc import Iterable, Mapping
from typing import Any


CANONICAL_ENGINE_ID = "015"
CANONICAL_ENGINE_NAME = "NAME"
CANONICAL_ACRONYM = "NME"
CANONICAL_STEP_NO = 8
ENGINE_CLASS = "SKILL"
IMPLEMENTATION_CLASS = "EntityIdentifier"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
TEST_PROFILE = "TEST_ONLY"


class EngineError(ValueError):
    """Expected, fail-closed engine rejection using an existing MSSV error code."""

    def __init__(self, error_code: str, message: str) -> None:
        self.error_code = error_code
        super().__init__(f"{error_code}: {message}")


def _require_nonempty_text(value: Any, field_name: str) -> str:
    if not isinstance(value, str) or value == "" or value.strip() == "":
        raise EngineError("ENGINE_CONTRACT_VIOLATION", f"{field_name} must be a non-empty string")
    return value


def _freeze_string_mapping(value: Mapping[str, str] | None, field_name: str) -> tuple[tuple[str, str], ...]:
    if value is None:
        return ()
    if not isinstance(value, Mapping):
        raise EngineError("ENGINE_CONTRACT_VIOLATION", f"{field_name} must be a mapping")
    pairs: list[tuple[str, str]] = []
    for key, item in value.items():
        key_text = _require_nonempty_text(key, f"{field_name} key")
        item_text = _require_nonempty_text(item, f"{field_name}[{key_text}]")
        pairs.append((key_text, item_text))
    return tuple(sorted(pairs))


def _canonical_json_bytes(value: Any) -> bytes:
    """Stable local serialization for TEST_ONLY digests; not the PRIME record serializer."""
    try:
        text = json.dumps(
            value,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
    except (TypeError, ValueError) as exc:
        raise EngineError("ENGINE_CONTRACT_VIOLATION", f"value is not canonically serializable: {exc}") from exc
    return text.encode("utf-8")


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True, slots=True)
class EntityEntry:
    """A row in a pinned entity registry snapshot; not an entity-creation command."""

    entity_id: str
    canonical_name: str
    aliases: tuple[str, ...] = ()
    entity_type: str = "UNSPECIFIED"
    qualifiers: tuple[tuple[str, str], ...] | Mapping[str, str] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        _require_nonempty_text(self.entity_id, "entity_id")
        _require_nonempty_text(self.canonical_name, "canonical_name")
        _require_nonempty_text(self.entity_type, "entity_type")

        if isinstance(self.aliases, (str, bytes)):
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "aliases must be a sequence of complete strings")
        try:
            aliases = tuple(self.aliases)
        except TypeError as exc:
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "aliases must be iterable") from exc
        seen: set[str] = {self.canonical_name}
        for alias in aliases:
            _require_nonempty_text(alias, "alias")
            if alias in seen:
                raise EngineError("ENGINE_CONTRACT_VIOLATION", "an entity entry contains a duplicate canonical name/alias")
            seen.add(alias)
        object.__setattr__(self, "aliases", aliases)

        if isinstance(self.qualifiers, Mapping):
            frozen = _freeze_string_mapping(self.qualifiers, "qualifiers")
        else:
            try:
                frozen = tuple(sorted(tuple(pair) for pair in self.qualifiers))
            except (TypeError, ValueError) as exc:
                raise EngineError("ENGINE_CONTRACT_VIOLATION", "qualifiers must be key/value pairs") from exc
            for pair in frozen:
                if len(pair) != 2:
                    raise EngineError("ENGINE_CONTRACT_VIOLATION", "qualifier entries must contain exactly two values")
                _require_nonempty_text(pair[0], "qualifier key")
                _require_nonempty_text(pair[1], "qualifier value")
            if len({pair[0] for pair in frozen}) != len(frozen):
                raise EngineError("ENGINE_CONTRACT_VIOLATION", "duplicate qualifier keys are not permitted")
        object.__setattr__(self, "qualifiers", frozen)

    def to_dict(self) -> dict[str, Any]:
        return {
            "entity_id": self.entity_id,
            "canonical_name": self.canonical_name,
            "aliases": sorted(self.aliases),
            "entity_type": self.entity_type,
            "qualifiers": {key: value for key, value in self.qualifiers},
        }

    def accepts_exact_name(self, surface_text: str) -> tuple[bool, str | None]:
        if surface_text == self.canonical_name:
            return True, "EXACT_CANONICAL_NAME"
        if surface_text in self.aliases:
            return True, "EXACT_REGISTERED_ALIAS"
        return False, None


@dataclass(frozen=True, slots=True)
class EntityRegistrySnapshot:
    """Immutable registry snapshot supplied by the caller; this candidate never fetches it."""

    registry_id: str
    registry_version: str
    snapshot_ref: str
    entries: tuple[EntityEntry, ...]
    approval_state: str = "TEST_ONLY_FIXTURE"

    def __post_init__(self) -> None:
        _require_nonempty_text(self.registry_id, "registry_id")
        _require_nonempty_text(self.registry_version, "registry_version")
        _require_nonempty_text(self.snapshot_ref, "snapshot_ref")
        _require_nonempty_text(self.approval_state, "approval_state")
        try:
            entries = tuple(self.entries)
        except TypeError as exc:
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "registry entries must be iterable") from exc
        if not entries:
            raise EngineError("AUTHORITY_UNRESOLVED", "entity registry snapshot contains no entries")
        if not all(isinstance(entry, EntityEntry) for entry in entries):
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "registry entries must be EntityEntry values")
        ids = [entry.entity_id for entry in entries]
        if len(ids) != len(set(ids)):
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "registry entity IDs must be unique")
        object.__setattr__(self, "entries", entries)

    def to_dict(self) -> dict[str, Any]:
        return {
            "registry_id": self.registry_id,
            "registry_version": self.registry_version,
            "snapshot_ref": self.snapshot_ref,
            "approval_state": self.approval_state,
            "entries": [entry.to_dict() for entry in sorted(self.entries, key=lambda row: row.entity_id)],
        }

    @property
    def content_digest(self) -> str:
        return _sha256_hex(_canonical_json_bytes(self.to_dict()))

    @property
    def by_id(self) -> dict[str, EntityEntry]:
        return {entry.entity_id: entry for entry in self.entries}


@dataclass(frozen=True, slots=True)
class EntityMention:
    """An upstream NAME input with provenance carried through unchanged."""

    mention_id: str
    surface_text: str
    source_ref: str
    source_span: tuple[int, int] | None = None
    context: tuple[tuple[str, str], ...] | Mapping[str, str] = field(default_factory=tuple)
    explicit_entity_id: str | None = None

    def __post_init__(self) -> None:
        _require_nonempty_text(self.mention_id, "mention_id")
        _require_nonempty_text(self.surface_text, "surface_text")
        _require_nonempty_text(self.source_ref, "source_ref")
        if self.source_span is not None:
            if (
                not isinstance(self.source_span, tuple)
                or len(self.source_span) != 2
                or not all(isinstance(value, int) and not isinstance(value, bool) for value in self.source_span)
                or self.source_span[0] < 0
                or self.source_span[1] <= self.source_span[0]
            ):
                raise EngineError("ENGINE_CONTRACT_VIOLATION", "source_span must be a non-empty (start, end) integer tuple")
        if self.explicit_entity_id is not None:
            _require_nonempty_text(self.explicit_entity_id, "explicit_entity_id")
        if isinstance(self.context, Mapping):
            frozen = _freeze_string_mapping(self.context, "context")
        else:
            try:
                frozen = tuple(sorted(tuple(pair) for pair in self.context))
            except (TypeError, ValueError) as exc:
                raise EngineError("ENGINE_CONTRACT_VIOLATION", "context must be key/value pairs") from exc
            for pair in frozen:
                if len(pair) != 2:
                    raise EngineError("ENGINE_CONTRACT_VIOLATION", "context entries must contain exactly two values")
                _require_nonempty_text(pair[0], "context key")
                _require_nonempty_text(pair[1], "context value")
            if len({pair[0] for pair in frozen}) != len(frozen):
                raise EngineError("ENGINE_CONTRACT_VIOLATION", "duplicate context keys are not permitted")
        object.__setattr__(self, "context", frozen)

    def to_dict(self) -> dict[str, Any]:
        return {
            "mention_id": self.mention_id,
            "surface_text": self.surface_text,
            "source_ref": self.source_ref,
            "source_span": list(self.source_span) if self.source_span is not None else None,
            "context": {key: value for key, value in self.context},
            "explicit_entity_id": self.explicit_entity_id,
        }


@dataclass(frozen=True, slots=True)
class EntityResolution:
    mention_id: str
    status: str
    entity_id: str | None
    candidate_entity_ids: tuple[str, ...]
    matched_by: str | None
    reason: str
    source_ref: str
    source_span: tuple[int, int] | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "mention_id": self.mention_id,
            "status": self.status,
            "entity_id": self.entity_id,
            "candidate_entity_ids": list(self.candidate_entity_ids),
            "matched_by": self.matched_by,
            "reason": self.reason,
            "source_ref": self.source_ref,
            "source_span": list(self.source_span) if self.source_span is not None else None,
        }


@dataclass(frozen=True, slots=True)
class IdentificationResult:
    canonical_engine_id: str
    canonical_engine_name: str
    canonical_step_no: int
    engine_class: str
    implementation_class: str
    implementation_version: str
    execution_profile: str
    registry_id: str
    registry_version: str
    registry_snapshot_ref: str
    registry_content_digest: str
    resolutions: tuple[EntityResolution, ...]
    result_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical_engine_id": self.canonical_engine_id,
            "canonical_engine_name": self.canonical_engine_name,
            "canonical_step_no": self.canonical_step_no,
            "engine_class": self.engine_class,
            "implementation_class": self.implementation_class,
            "implementation_version": self.implementation_version,
            "execution_profile": self.execution_profile,
            "registry_id": self.registry_id,
            "registry_version": self.registry_version,
            "registry_snapshot_ref": self.registry_snapshot_ref,
            "registry_content_digest": self.registry_content_digest,
            "resolutions": [resolution.to_dict() for resolution in self.resolutions],
            "result_digest": self.result_digest,
        }


class EntityIdentifier:
    """Canonical ID 015 / position 08 candidate; exact-match and hold-first behaviour."""

    canonical_engine_id = CANONICAL_ENGINE_ID
    canonical_engine_name = CANONICAL_ENGINE_NAME
    canonical_step_no = CANONICAL_STEP_NO
    engine_class = ENGINE_CLASS
    implementation_class = IMPLEMENTATION_CLASS
    implementation_version = IMPLEMENTATION_VERSION

    def __init__(
        self,
        registry: EntityRegistrySnapshot,
        *,
        execution_profile: str = TEST_PROFILE,
        engine_id: str = CANONICAL_ENGINE_ID,
        step_no: int = CANONICAL_STEP_NO,
    ) -> None:
        if engine_id != CANONICAL_ENGINE_ID:
            raise EngineError("ENGINE_ID_MISMATCH", "NAME must be bound to canonical engine ID 015")
        if step_no != CANONICAL_STEP_NO:
            raise EngineError("STEP_OUT_OF_ORDER", "NAME must execute at canonical firing position 08")
        if execution_profile != TEST_PROFILE:
            raise EngineError(
                "ENGINE_CONTRACT_VIOLATION",
                "this candidate is TEST_ONLY and cannot be instantiated as DRY_RUN or PRODUCTION",
            )
        if not isinstance(registry, EntityRegistrySnapshot):
            raise EngineError("AUTHORITY_UNRESOLVED", "a pinned entity registry snapshot is required")
        if registry.approval_state != "TEST_ONLY_FIXTURE":
            raise EngineError(
                "AUTHORITY_UNRESOLVED",
                "only the explicitly labelled synthetic TEST_ONLY_FIXTURE registry is accepted",
            )
        self._registry = registry
        self._by_id = registry.by_id

    @staticmethod
    def _context_compatible(entry: EntityEntry, context: tuple[tuple[str, str], ...]) -> bool:
        provided = dict(context)
        for key, expected_value in entry.qualifiers:
            if key in provided and provided[key] != expected_value:
                return False
        return True

    def _resolve(self, mention: EntityMention) -> EntityResolution:
        exact_matches: list[tuple[EntityEntry, str]] = []
        for entry in self._registry.entries:
            matched, matched_by = entry.accepts_exact_name(mention.surface_text)
            if matched and self._context_compatible(entry, mention.context):
                assert matched_by is not None
                exact_matches.append((entry, matched_by))

        if mention.explicit_entity_id is not None:
            explicit = self._by_id.get(mention.explicit_entity_id)
            if explicit is None:
                return EntityResolution(
                    mention_id=mention.mention_id,
                    status="CONFLICT",
                    entity_id=None,
                    candidate_entity_ids=tuple(sorted(entry.entity_id for entry, _ in exact_matches)),
                    matched_by=None,
                    reason="EXPLICIT_ID_NOT_IN_PINNED_REGISTRY",
                    source_ref=mention.source_ref,
                    source_span=mention.source_span,
                )
            accepted, matched_by = explicit.accepts_exact_name(mention.surface_text)
            if not accepted or not self._context_compatible(explicit, mention.context):
                return EntityResolution(
                    mention_id=mention.mention_id,
                    status="CONFLICT",
                    entity_id=None,
                    candidate_entity_ids=tuple(sorted({entry.entity_id for entry, _ in exact_matches} | {explicit.entity_id})),
                    matched_by=None,
                    reason="EXPLICIT_ID_CONFLICTS_WITH_NAME_OR_CONTEXT",
                    source_ref=mention.source_ref,
                    source_span=mention.source_span,
                )
            return EntityResolution(
                mention_id=mention.mention_id,
                status="RESOLVED",
                entity_id=explicit.entity_id,
                candidate_entity_ids=(explicit.entity_id,),
                matched_by="EXPLICIT_ID_AND_" + str(matched_by),
                reason="EXPLICIT_ID_CROSS_CHECKED_AGAINST_PINNED_REGISTRY",
                source_ref=mention.source_ref,
                source_span=mention.source_span,
            )

        unique: dict[str, tuple[EntityEntry, str]] = {entry.entity_id: (entry, matched_by) for entry, matched_by in exact_matches}
        candidates = tuple(sorted(unique))
        if not candidates:
            return EntityResolution(
                mention_id=mention.mention_id,
                status="UNRESOLVED",
                entity_id=None,
                candidate_entity_ids=(),
                matched_by=None,
                reason="NO_EXACT_REGISTERED_NAME_OR_ALIAS_MATCH",
                source_ref=mention.source_ref,
                source_span=mention.source_span,
            )
        if len(candidates) > 1:
            return EntityResolution(
                mention_id=mention.mention_id,
                status="AMBIGUOUS",
                entity_id=None,
                candidate_entity_ids=candidates,
                matched_by=None,
                reason="MULTIPLE_EXACT_REGISTRY_MATCHES_REMAIN",
                source_ref=mention.source_ref,
                source_span=mention.source_span,
            )

        entry, matched_by = unique[candidates[0]]
        return EntityResolution(
            mention_id=mention.mention_id,
            status="RESOLVED",
            entity_id=entry.entity_id,
            candidate_entity_ids=(entry.entity_id,),
            matched_by=matched_by,
            reason="ONE_EXACT_REGISTERED_MATCH",
            source_ref=mention.source_ref,
            source_span=mention.source_span,
        )

    def identify(self, mentions: Iterable[EntityMention]) -> IdentificationResult:
        if isinstance(mentions, (str, bytes)):
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "mentions must be an iterable of EntityMention values")
        try:
            mention_list = tuple(mentions)
        except TypeError as exc:
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "mentions must be iterable") from exc
        if not mention_list:
            raise EngineError("INPUT_EMPTY", "NAME requires at least one mention")
        if not all(isinstance(mention, EntityMention) for mention in mention_list):
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "all NAME inputs must be EntityMention values")
        mention_ids = [mention.mention_id for mention in mention_list]
        if len(mention_ids) != len(set(mention_ids)):
            raise EngineError("ENGINE_CONTRACT_VIOLATION", "mention_id values must be unique within one invocation")

        resolutions = tuple(self._resolve(mention) for mention in mention_list)
        material = {
            "canonical_engine_id": CANONICAL_ENGINE_ID,
            "canonical_engine_name": CANONICAL_ENGINE_NAME,
            "canonical_step_no": CANONICAL_STEP_NO,
            "engine_class": ENGINE_CLASS,
            "implementation_class": IMPLEMENTATION_CLASS,
            "implementation_version": IMPLEMENTATION_VERSION,
            "execution_profile": TEST_PROFILE,
            "registry_id": self._registry.registry_id,
            "registry_version": self._registry.registry_version,
            "registry_snapshot_ref": self._registry.snapshot_ref,
            "registry_content_digest": self._registry.content_digest,
            "resolutions": [resolution.to_dict() for resolution in resolutions],
        }
        digest = _sha256_hex(_canonical_json_bytes(material))
        return IdentificationResult(
            canonical_engine_id=CANONICAL_ENGINE_ID,
            canonical_engine_name=CANONICAL_ENGINE_NAME,
            canonical_step_no=CANONICAL_STEP_NO,
            engine_class=ENGINE_CLASS,
            implementation_class=IMPLEMENTATION_CLASS,
            implementation_version=IMPLEMENTATION_VERSION,
            execution_profile=TEST_PROFILE,
            registry_id=self._registry.registry_id,
            registry_version=self._registry.registry_version,
            registry_snapshot_ref=self._registry.snapshot_ref,
            registry_content_digest=self._registry.content_digest,
            resolutions=resolutions,
            result_digest=digest,
        )


__all__ = [
    "CANONICAL_ENGINE_ID",
    "CANONICAL_ENGINE_NAME",
    "CANONICAL_ACRONYM",
    "CANONICAL_STEP_NO",
    "ENGINE_CLASS",
    "IMPLEMENTATION_CLASS",
    "IMPLEMENTATION_VERSION",
    "TEST_PROFILE",
    "EngineError",
    "EntityEntry",
    "EntityRegistrySnapshot",
    "EntityMention",
    "EntityResolution",
    "IdentificationResult",
    "EntityIdentifier",
]
