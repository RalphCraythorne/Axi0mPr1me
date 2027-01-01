"""PRIME WORD (canonical ID 013, firing position 06) — TEST_ONLY candidate.

This module performs exact, version-pinned vocabulary resolution over READ
(engine 009, position 05) tokens. It does not parse source input, identify
entities, define meanings, validate truth, mutate PRIME records, write a ledger,
create ARC events, access the network, or authenticate production registries.

The implementation is intentionally fail-closed. It preserves original UTF-8
source bytes and code-point spans, uses no Unicode normalization or case-folding,
and only matches canonical forms or explicitly registered aliases.

TEST_ONLY canonical JSON/digest procedures in this module are package-local
fixtures. They are NOT asserted to be the approved production canonicalizer.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from collections.abc import Mapping, Sequence
from typing import Any


CANONICAL_ENGINE_ID = "013"
CANONICAL_ENGINE_NAME = "WORD"
CANONICAL_ACRONYM = "WRD"
CANONICAL_STEP_NO = 6
ENGINE_CLASS = "SKILL"
IMPLEMENTATION_CLASS = "LexiconResolver"
IMPLEMENTATION_VERSION = "0.1.0-test-only"
EXECUTION_PROFILE = "TEST_ONLY"
UPSTREAM_ENGINE_ID = "009"
UPSTREAM_STEP_NO = 5
LEXICON_SCHEMA_ID = "AXIOMPR1ME-LEXICON-REGISTRY-SCHEMA"
TEST_ONLY_CANONICALIZATION_ID = "WORD_TEST_ONLY_JSON_CANON_V1"
LEXICAL_KINDS = frozenset({"TERM", "RELATION"})


class WordEngineError(ValueError):
    """Fail-closed engine error with a stable code field."""

    def __init__(self, error_code: str, message: str) -> None:
        super().__init__(message)
        self.error_code = error_code
        self.message = message


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _require_nonempty_string(value: object, name: str) -> str:
    if not isinstance(value, str) or value == "":
        raise WordEngineError("ENGINE_CONTRACT_VIOLATION", f"{name} must be a non-empty string")
    return value


def _canonical_json_bytes(value: object) -> bytes:
    """Package-local stable JSON representation; preserves Unicode code points."""
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8", errors="strict")
    except (TypeError, ValueError, UnicodeEncodeError) as exc:
        raise WordEngineError("ENGINE_CONTRACT_VIOLATION", f"value is not canonical-JSON serializable: {exc}") from exc


def _digest_object(value: object) -> str:
    return "sha256:" + sha256(_canonical_json_bytes(value)).hexdigest()


def _registry_digest_payload(envelope: Mapping[str, Any]) -> dict[str, Any]:
    """Canonical digest payload: envelope without digest; entries sorted by entry_id."""
    payload = {key: value for key, value in envelope.items() if key != "content_digest"}
    entries = payload.get("entries")
    if not isinstance(entries, list):
        raise WordEngineError("LEXICON_REGISTRY_INVALID", "entries must be an array")
    # Registry identity is entry_id, not list position. Stable order is used only
    # for the TEST_ONLY digest representation; matching never uses array index.
    payload["entries"] = sorted(entries, key=lambda item: item.get("entry_id", "") if isinstance(item, dict) else "")
    return payload


def calculate_registry_content_digest(envelope_without_or_with_digest: Mapping[str, Any]) -> str:
    """Return the WORD TEST_ONLY digest for a lexicon registry envelope."""
    if not isinstance(envelope_without_or_with_digest, Mapping):
        raise WordEngineError("LEXICON_REGISTRY_INVALID", "registry envelope must be a mapping")
    return _digest_object(_registry_digest_payload(envelope_without_or_with_digest))


def make_test_only_lexicon_envelope(
    *,
    registry_id: str,
    registry_version: str,
    lexicon_version: str,
    entries: Sequence[Mapping[str, Any]],
    schema_version: str = "1.0.0-test-only",
    canonicalization_id: str = TEST_ONLY_CANONICALIZATION_ID,
) -> dict[str, Any]:
    """Build a synthetic envelope for tests; never a production authority artefact."""
    raw_entries = [dict(entry) for entry in entries]
    envelope: dict[str, Any] = {
        "schema_id": LEXICON_SCHEMA_ID,
        "schema_version": schema_version,
        "registry_id": registry_id,
        "registry_version": registry_version,
        "lexicon_version": lexicon_version,
        "canonicalization_id": canonicalization_id,
        "entries": raw_entries,
    }
    envelope["content_digest"] = calculate_registry_content_digest(envelope)
    return envelope


@dataclass(frozen=True, slots=True)
class LexiconEntry:
    entry_id: str
    entry_kind: str
    canonical_value: str
    surface_forms: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        _require_nonempty_string(self.entry_id, "entry_id")
        _require_nonempty_string(self.canonical_value, "canonical_value")
        if not isinstance(self.entry_kind, str) or self.entry_kind not in LEXICAL_KINDS:
            raise WordEngineError("LEXICON_ENTRY_INVALID", "entry_kind must be TERM or RELATION")
        if isinstance(self.surface_forms, (str, bytes)) or not isinstance(self.surface_forms, tuple):
            raise WordEngineError("LEXICON_ENTRY_INVALID", "surface_forms must be an immutable tuple of strings")
        seen = {self.canonical_value}
        for form in self.surface_forms:
            _require_nonempty_string(form, "surface_forms[]")
            if form in seen:
                raise WordEngineError("LEXICON_ENTRY_DUPLICATE", "canonical value/alias is duplicated within an entry")
            seen.add(form)

    @property
    def all_surface_forms(self) -> tuple[tuple[str, str], ...]:
        return ((self.canonical_value, "EXACT_CANONICAL"),) + tuple(
            (alias, "APPROVED_ALIAS") for alias in self.surface_forms
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "entry_id": self.entry_id,
            "entry_kind": self.entry_kind,
            "canonical_value": self.canonical_value,
            "surface_forms": list(self.surface_forms),
        }


@dataclass(frozen=True, slots=True)
class LexiconRegistrySnapshot:
    registry_id: str
    registry_version: str
    lexicon_version: str
    schema_version: str
    canonicalization_id: str
    content_digest: str
    entries: tuple[LexiconEntry, ...]
    trust_state: str = "TEST_ONLY_FIXTURE"

    def __post_init__(self) -> None:
        for field_name in ("registry_id", "registry_version", "lexicon_version", "schema_version", "canonicalization_id", "content_digest"):
            _require_nonempty_string(getattr(self, field_name), field_name)
        if self.canonicalization_id != TEST_ONLY_CANONICALIZATION_ID:
            raise WordEngineError("LEXICON_CANONICALIZATION_UNSUPPORTED", "only the explicitly identified TEST_ONLY canonicalizer is supported")
        if self.trust_state != "TEST_ONLY_FIXTURE":
            raise WordEngineError("AUTHORITY_UNRESOLVED", "this candidate accepts TEST_ONLY_FIXTURE registries only")
        if not isinstance(self.entries, tuple) or not self.entries:
            raise WordEngineError("LEXICON_REGISTRY_INVALID", "entries must be a non-empty immutable tuple")
        seen: set[str] = set()
        for entry in self.entries:
            if not isinstance(entry, LexiconEntry):
                raise WordEngineError("LEXICON_REGISTRY_INVALID", "all entries must be LexiconEntry values")
            if entry.entry_id in seen:
                raise WordEngineError("LEXICON_ENTRY_DUPLICATE", f"duplicate entry_id: {entry.entry_id}")
            seen.add(entry.entry_id)

    @classmethod
    def from_envelope(
        cls,
        envelope: Mapping[str, Any],
        *,
        trust_state: str = "TEST_ONLY_FIXTURE",
    ) -> "LexiconRegistrySnapshot":
        if not isinstance(envelope, Mapping):
            raise WordEngineError("LEXICON_REGISTRY_INVALID", "registry envelope must be a mapping")
        required = {
            "schema_id", "schema_version", "registry_id", "registry_version",
            "lexicon_version", "canonicalization_id", "entries", "content_digest",
        }
        if any(not isinstance(key, str) for key in envelope.keys()):
            raise WordEngineError("LEXICON_REGISTRY_INVALID", "registry envelope keys must be strings")
        if set(envelope.keys()) != required:
            missing = sorted(required - set(envelope.keys()))
            extra = sorted(set(envelope.keys()) - required)
            raise WordEngineError("LEXICON_REGISTRY_INVALID", f"registry envelope keys invalid; missing={missing}; extra={extra}")
        if envelope.get("schema_id") != LEXICON_SCHEMA_ID:
            raise WordEngineError("LEXICON_REGISTRY_INVALID", "schema_id is not the lexicon registry schema")
        for field_name in ("schema_version", "registry_id", "registry_version", "lexicon_version", "canonicalization_id", "content_digest"):
            _require_nonempty_string(envelope.get(field_name), field_name)
        if envelope.get("canonicalization_id") != TEST_ONLY_CANONICALIZATION_ID:
            raise WordEngineError("LEXICON_CANONICALIZATION_UNSUPPORTED", "unsupported canonicalization_id")
        entries_raw = envelope.get("entries")
        if not isinstance(entries_raw, list) or not entries_raw:
            raise WordEngineError("LEXICON_REGISTRY_INVALID", "entries must be a non-empty array")
        entries: list[LexiconEntry] = []
        for index, item in enumerate(entries_raw):
            if not isinstance(item, Mapping):
                raise WordEngineError("LEXICON_ENTRY_INVALID", f"entries[{index}] must be an object")
            if any(not isinstance(key, str) for key in item.keys()):
                raise WordEngineError("LEXICON_ENTRY_INVALID", f"entries[{index}] keys must be strings")
            allowed = {"entry_id", "entry_kind", "canonical_value", "surface_forms"}
            if set(item.keys()) != allowed:
                raise WordEngineError("LEXICON_ENTRY_INVALID", f"entries[{index}] must contain exactly {sorted(allowed)}")
            aliases = item.get("surface_forms")
            if not isinstance(aliases, list) or any(not isinstance(alias, str) for alias in aliases):
                raise WordEngineError("LEXICON_ENTRY_INVALID", f"entries[{index}].surface_forms must be an array of strings")
            entries.append(LexiconEntry(
                entry_id=item.get("entry_id"),
                entry_kind=item.get("entry_kind"),
                canonical_value=item.get("canonical_value"),
                surface_forms=tuple(aliases),
            ))
        expected_digest = envelope.get("content_digest")
        actual_digest = calculate_registry_content_digest(envelope)
        if expected_digest != actual_digest:
            raise WordEngineError("LEXICON_DIGEST_MISMATCH", "registry content_digest does not match the TEST_ONLY canonical content")
        return cls(
            registry_id=envelope["registry_id"],
            registry_version=envelope["registry_version"],
            lexicon_version=envelope["lexicon_version"],
            schema_version=envelope["schema_version"],
            canonicalization_id=envelope["canonicalization_id"],
            content_digest=expected_digest,
            entries=tuple(entries),
            trust_state=trust_state,
        )

    def to_envelope(self) -> dict[str, Any]:
        return {
            "schema_id": LEXICON_SCHEMA_ID,
            "schema_version": self.schema_version,
            "registry_id": self.registry_id,
            "registry_version": self.registry_version,
            "lexicon_version": self.lexicon_version,
            "canonicalization_id": self.canonicalization_id,
            "entries": [entry.to_dict() for entry in self.entries],
            "content_digest": self.content_digest,
        }


@dataclass(frozen=True, slots=True)
class WordMatchPolicy:
    policy_id: str
    policy_version: str
    phrase_mode: str = "SINGLE_TOKEN_ONLY"
    normalization: str = "NONE"
    case_sensitive: bool = True
    punctuation: str = "BREAK"
    max_phrase_tokens: int = 1

    def __post_init__(self) -> None:
        _require_nonempty_string(self.policy_id, "policy_id")
        _require_nonempty_string(self.policy_version, "policy_version")
        if not isinstance(self.phrase_mode, str) or self.phrase_mode not in {"SINGLE_TOKEN_ONLY", "WHITESPACE_CONTIGUOUS_LONGEST"}:
            raise WordEngineError("MATCH_POLICY_UNSUPPORTED", "unsupported phrase_mode")
        if self.normalization != "NONE":
            raise WordEngineError("MATCH_POLICY_UNSUPPORTED", "this implementation does not normalize source terms")
        if self.case_sensitive is not True:
            raise WordEngineError("MATCH_POLICY_UNSUPPORTED", "case-insensitive matching is not implemented")
        if not isinstance(self.punctuation, str) or self.punctuation != "BREAK":
            raise WordEngineError("MATCH_POLICY_UNSUPPORTED", "punctuation must break phrase matching")
        if not _is_int(self.max_phrase_tokens) or self.max_phrase_tokens < 1:
            raise WordEngineError("MATCH_POLICY_INVALID", "max_phrase_tokens must be a positive integer")
        if self.phrase_mode == "SINGLE_TOKEN_ONLY" and self.max_phrase_tokens != 1:
            raise WordEngineError("MATCH_POLICY_INVALID", "SINGLE_TOKEN_ONLY requires max_phrase_tokens=1")
        if self.phrase_mode == "WHITESPACE_CONTIGUOUS_LONGEST" and self.max_phrase_tokens < 2:
            raise WordEngineError("MATCH_POLICY_INVALID", "phrase mode requires max_phrase_tokens>=2")

    @property
    def policy_digest(self) -> str:
        return _digest_object({
            "policy_id": self.policy_id,
            "policy_version": self.policy_version,
            "phrase_mode": self.phrase_mode,
            "normalization": self.normalization,
            "case_sensitive": self.case_sensitive,
            "punctuation": self.punctuation,
            "max_phrase_tokens": self.max_phrase_tokens,
        })


@dataclass(frozen=True, slots=True)
class SourceDocument:
    source_ref: str
    raw_bytes: bytes
    expected_sha256: str

    def __post_init__(self) -> None:
        _require_nonempty_string(self.source_ref, "source_ref")
        if not isinstance(self.raw_bytes, bytes):
            raise WordEngineError("SOURCE_BYTES_INVALID", "raw_bytes must be bytes")
        if not isinstance(self.expected_sha256, str) or len(self.expected_sha256) != 64:
            raise WordEngineError("SOURCE_HASH_INVALID", "expected_sha256 must be 64 lowercase hex characters")
        if any(ch not in "0123456789abcdef" for ch in self.expected_sha256):
            raise WordEngineError("SOURCE_HASH_INVALID", "expected_sha256 must be lowercase SHA-256 hex")

    @property
    def actual_sha256(self) -> str:
        return sha256(self.raw_bytes).hexdigest()

    def decode_utf8(self) -> str:
        if self.actual_sha256 != self.expected_sha256:
            raise WordEngineError("SOURCE_HASH_MISMATCH", "source bytes do not match expected SHA-256")
        try:
            return self.raw_bytes.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise WordEngineError("SOURCE_ENCODING_INVALID", "source bytes are not valid UTF-8") from exc


@dataclass(frozen=True, slots=True)
class ReadToken:
    token_id: str
    surface: str
    char_start: int
    char_end: int
    byte_start: int
    byte_end: int
    lexical_scope: str

    def __post_init__(self) -> None:
        _require_nonempty_string(self.token_id, "token_id")
        _require_nonempty_string(self.surface, "surface")
        for field_name in ("char_start", "char_end", "byte_start", "byte_end"):
            if not _is_int(getattr(self, field_name)):
                raise WordEngineError("TOKEN_SPAN_INVALID", f"{field_name} must be an integer")
        if self.char_start < 0 or self.char_end <= self.char_start:
            raise WordEngineError("TOKEN_SPAN_INVALID", "character span must be a non-empty half-open interval")
        if self.byte_start < 0 or self.byte_end <= self.byte_start:
            raise WordEngineError("TOKEN_SPAN_INVALID", "byte span must be a non-empty half-open interval")
        if not isinstance(self.lexical_scope, str) or self.lexical_scope not in LEXICAL_KINDS:
            raise WordEngineError("TOKEN_SCOPE_INVALID", "lexical_scope must be TERM or RELATION")


@dataclass(frozen=True, slots=True)
class ReadBatch:
    arc_run_id: str
    source: SourceDocument
    tokens: tuple[ReadToken, ...]
    mode: int
    upstream_engine_id: str = UPSTREAM_ENGINE_ID
    upstream_step_no: int = UPSTREAM_STEP_NO
    parser_version: str = ""

    def __post_init__(self) -> None:
        _require_nonempty_string(self.arc_run_id, "arc_run_id")
        if not isinstance(self.source, SourceDocument):
            raise WordEngineError("ENGINE_CONTRACT_VIOLATION", "source must be SourceDocument")
        if not isinstance(self.tokens, tuple) or any(not isinstance(token, ReadToken) for token in self.tokens):
            raise WordEngineError("ENGINE_CONTRACT_VIOLATION", "tokens must be an immutable tuple of ReadToken")
        if not _is_int(self.mode) or self.mode not in (0, 1):
            raise WordEngineError("FIELD_VALUE_INVALID", "MODE must be exact integer 0 or 1; bool is invalid")
        if (self.upstream_engine_id != UPSTREAM_ENGINE_ID or not _is_int(self.upstream_step_no)
                or self.upstream_step_no != UPSTREAM_STEP_NO):
            raise WordEngineError("UPSTREAM_BINDING_INVALID", "WORD requires READ ID 009 at position 05")
        _require_nonempty_string(self.parser_version, "parser_version")


@dataclass(frozen=True, slots=True)
class WordResolution:
    token_ids: tuple[str, ...]
    lexical_scope: str
    surface: str
    char_start: int
    char_end: int
    byte_start: int
    byte_end: int
    status: str
    canonical_value: str | None
    entry_id: str | None
    candidate_entry_ids: tuple[str, ...]
    matched_by: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "token_ids": list(self.token_ids),
            "lexical_scope": self.lexical_scope,
            "surface": self.surface,
            "char_span": [self.char_start, self.char_end],
            "byte_span": [self.byte_start, self.byte_end],
            "status": self.status,
            "canonical_value": self.canonical_value,
            "entry_id": self.entry_id,
            "candidate_entry_ids": list(self.candidate_entry_ids),
            "matched_by": self.matched_by,
        }


@dataclass(frozen=True, slots=True)
class WordRunResult:
    arc_run_id: str
    engine_id: str
    engine_name: str
    acronym: str
    firing_position: int
    engine_class: str
    implementation_class: str
    implementation_version: str
    mode: int
    upstream_engine_id: str
    upstream_step_no: int
    parser_version: str
    source_ref: str
    source_sha256: str
    registry_id: str
    registry_version: str
    lexicon_version: str
    registry_content_digest: str
    canonicalization_id: str
    policy_id: str
    policy_version: str
    policy_digest: str
    resolutions: tuple[WordResolution, ...]
    result_digest: str
    execution_profile: str = EXECUTION_PROFILE

    def to_dict(self, *, include_result_digest: bool = True) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "arc_run_id": self.arc_run_id,
            "engine_id": self.engine_id,
            "engine_name": self.engine_name,
            "acronym": self.acronym,
            "firing_position": self.firing_position,
            "engine_class": self.engine_class,
            "implementation_class": self.implementation_class,
            "implementation_version": self.implementation_version,
            "mode": self.mode,
            "upstream_engine_id": self.upstream_engine_id,
            "upstream_step_no": self.upstream_step_no,
            "parser_version": self.parser_version,
            "source_ref": self.source_ref,
            "source_sha256": self.source_sha256,
            "registry_id": self.registry_id,
            "registry_version": self.registry_version,
            "lexicon_version": self.lexicon_version,
            "registry_content_digest": self.registry_content_digest,
            "canonicalization_id": self.canonicalization_id,
            "policy_id": self.policy_id,
            "policy_version": self.policy_version,
            "policy_digest": self.policy_digest,
            "resolutions": [resolution.to_dict() for resolution in self.resolutions],
            "execution_profile": self.execution_profile,
        }
        if include_result_digest:
            payload["result_digest"] = self.result_digest
        return payload


class LexiconResolver:
    """WORD ID 013 / position 06 lexical resolver; in-memory TEST_ONLY only."""

    def __init__(
        self,
        registry: LexiconRegistrySnapshot,
        match_policy: WordMatchPolicy,
        *,
        execution_profile: str = EXECUTION_PROFILE,
        engine_id: str = CANONICAL_ENGINE_ID,
        firing_position: int = CANONICAL_STEP_NO,
    ) -> None:
        if execution_profile != EXECUTION_PROFILE:
            raise WordEngineError("ENGINE_PROFILE_UNSUPPORTED", "this candidate accepts TEST_ONLY only")
        if engine_id != CANONICAL_ENGINE_ID:
            raise WordEngineError("ENGINE_ID_MISMATCH", "WORD must be bound to canonical engine ID 013")
        if not _is_int(firing_position) or firing_position != CANONICAL_STEP_NO:
            raise WordEngineError("STEP_OUT_OF_ORDER", "WORD must execute at firing position 06")
        if not isinstance(registry, LexiconRegistrySnapshot):
            raise WordEngineError("LEXICON_REGISTRY_INVALID", "registry must be a validated LexiconRegistrySnapshot")
        if not isinstance(match_policy, WordMatchPolicy):
            raise WordEngineError("MATCH_POLICY_INVALID", "match_policy must be a validated WordMatchPolicy")
        self._registry = registry
        self._policy = match_policy

    @property
    def canonical_engine_id(self) -> str:
        return CANONICAL_ENGINE_ID

    @property
    def canonical_engine_name(self) -> str:
        return CANONICAL_ENGINE_NAME

    @property
    def canonical_step_no(self) -> int:
        return CANONICAL_STEP_NO

    @property
    def engine_class(self) -> str:
        return ENGINE_CLASS

    @property
    def implementation_class(self) -> str:
        return IMPLEMENTATION_CLASS

    def resolve(self, batch: ReadBatch) -> WordRunResult:
        if not isinstance(batch, ReadBatch):
            raise WordEngineError("ENGINE_CONTRACT_VIOLATION", "resolve requires a ReadBatch")
        source_text = batch.source.decode_utf8()
        if not batch.tokens:
            raise WordEngineError("INPUT_EMPTY", "READ supplied no tokens to WORD")
        self._validate_tokens(batch.tokens, source_text, batch.source.raw_bytes)
        resolutions = self._resolve_tokens(batch.tokens, source_text)
        provisional = WordRunResult(
            arc_run_id=batch.arc_run_id,
            engine_id=CANONICAL_ENGINE_ID,
            engine_name=CANONICAL_ENGINE_NAME,
            acronym=CANONICAL_ACRONYM,
            firing_position=CANONICAL_STEP_NO,
            engine_class=ENGINE_CLASS,
            implementation_class=IMPLEMENTATION_CLASS,
            implementation_version=IMPLEMENTATION_VERSION,
            mode=batch.mode,
            upstream_engine_id=batch.upstream_engine_id,
            upstream_step_no=batch.upstream_step_no,
            parser_version=batch.parser_version,
            source_ref=batch.source.source_ref,
            source_sha256=batch.source.expected_sha256,
            registry_id=self._registry.registry_id,
            registry_version=self._registry.registry_version,
            lexicon_version=self._registry.lexicon_version,
            registry_content_digest=self._registry.content_digest,
            canonicalization_id=self._registry.canonicalization_id,
            policy_id=self._policy.policy_id,
            policy_version=self._policy.policy_version,
            policy_digest=self._policy.policy_digest,
            resolutions=resolutions,
            result_digest="",
        )
        result_digest = _digest_object(provisional.to_dict(include_result_digest=False))
        return WordRunResult(**{
            **{field: getattr(provisional, field) for field in provisional.__dataclass_fields__ if field != "result_digest"},
            "result_digest": result_digest,
        })

    def _validate_tokens(self, tokens: tuple[ReadToken, ...], source_text: str, source_bytes: bytes) -> None:
        seen_ids: set[str] = set()
        previous_char_end = 0
        previous_byte_end = 0
        for token in tokens:
            if token.token_id in seen_ids:
                raise WordEngineError("TOKEN_ID_DUPLICATE", f"duplicate token_id: {token.token_id}")
            seen_ids.add(token.token_id)
            if token.char_start < previous_char_end or token.byte_start < previous_byte_end:
                raise WordEngineError("TOKEN_ORDER_INVALID", "READ tokens must be ordered and non-overlapping")
            if token.char_end > len(source_text) or token.byte_end > len(source_bytes):
                raise WordEngineError("TOKEN_SPAN_INVALID", "token span exceeds source bounds")
            expected_surface = source_text[token.char_start:token.char_end]
            if expected_surface != token.surface:
                raise WordEngineError("TOKEN_SOURCE_MISMATCH", "token surface does not equal original source character span")
            byte_start = len(source_text[:token.char_start].encode("utf-8"))
            byte_end = len(source_text[:token.char_end].encode("utf-8"))
            if (token.byte_start, token.byte_end) != (byte_start, byte_end):
                raise WordEngineError("TOKEN_SPAN_MAPPING_FAILED", "token byte span does not map to original UTF-8 code-point span")
            try:
                byte_surface = source_bytes[token.byte_start:token.byte_end].decode("utf-8", errors="strict")
            except UnicodeDecodeError as exc:
                raise WordEngineError("TOKEN_SPAN_MAPPING_FAILED", "token byte span cuts through a UTF-8 sequence") from exc
            if byte_surface != token.surface:
                raise WordEngineError("TOKEN_SOURCE_MISMATCH", "token byte span does not reproduce original surface form")
            previous_char_end = token.char_end
            previous_byte_end = token.byte_end

    def _resolve_tokens(self, tokens: tuple[ReadToken, ...], source_text: str) -> tuple[WordResolution, ...]:
        resolutions: list[WordResolution] = []
        index = 0
        max_phrase = 1 if self._policy.phrase_mode == "SINGLE_TOKEN_ONLY" else self._policy.max_phrase_tokens
        while index < len(tokens):
            token = tokens[index]
            selected: tuple[int, str, list[tuple[LexiconEntry, str]]] | None = None
            for token_count in range(min(max_phrase, len(tokens) - index), 0, -1):
                group = tokens[index:index + token_count]
                if any(item.lexical_scope != token.lexical_scope for item in group):
                    continue
                if token_count > 1:
                    gaps = [source_text[group[j].char_end:group[j + 1].char_start] for j in range(token_count - 1)]
                    if any(not gap or not gap.isspace() for gap in gaps):
                        continue
                char_start, char_end = group[0].char_start, group[-1].char_end
                surface = source_text[char_start:char_end]
                candidates: list[tuple[LexiconEntry, str]] = []
                for entry in self._registry.entries:
                    if entry.entry_kind != token.lexical_scope:
                        continue
                    for registered_surface, matched_by in entry.all_surface_forms:
                        if registered_surface == surface:
                            candidates.append((entry, matched_by))
                if candidates:
                    selected = (token_count, surface, candidates)
                    break
            if selected is None:
                resolutions.append(WordResolution(
                    token_ids=(token.token_id,), lexical_scope=token.lexical_scope,
                    surface=token.surface, char_start=token.char_start, char_end=token.char_end,
                    byte_start=token.byte_start, byte_end=token.byte_end,
                    status="UNRESOLVED", canonical_value=None, entry_id=None,
                    candidate_entry_ids=(), matched_by="NONE",
                ))
                index += 1
                continue
            token_count, surface, candidates = selected
            group = tokens[index:index + token_count]
            unique_entries: dict[str, tuple[LexiconEntry, str]] = {}
            for entry, matched_by in candidates:
                previous = unique_entries.get(entry.entry_id)
                if previous is None or matched_by == "EXACT_CANONICAL":
                    unique_entries[entry.entry_id] = (entry, matched_by)
            sorted_ids = tuple(sorted(unique_entries))
            char_start, char_end = group[0].char_start, group[-1].char_end
            byte_start, byte_end = group[0].byte_start, group[-1].byte_end
            if len(sorted_ids) > 1:
                resolutions.append(WordResolution(
                    token_ids=tuple(item.token_id for item in group), lexical_scope=token.lexical_scope,
                    surface=surface, char_start=char_start, char_end=char_end,
                    byte_start=byte_start, byte_end=byte_end, status="AMBIGUOUS",
                    canonical_value=None, entry_id=None, candidate_entry_ids=sorted_ids,
                    matched_by="AMBIGUOUS_EXACT_SURFACE",
                ))
            else:
                entry, matched_by = unique_entries[sorted_ids[0]]
                status = "EXACT_MATCH" if matched_by == "EXACT_CANONICAL" else "APPROVED_ALIAS_MATCH"
                resolutions.append(WordResolution(
                    token_ids=tuple(item.token_id for item in group), lexical_scope=token.lexical_scope,
                    surface=surface, char_start=char_start, char_end=char_end,
                    byte_start=byte_start, byte_end=byte_end, status=status,
                    canonical_value=entry.canonical_value, entry_id=entry.entry_id,
                    candidate_entry_ids=(entry.entry_id,), matched_by=matched_by,
                ))
            index += token_count
        return tuple(resolutions)


def recompute_result_digest(result: WordRunResult | Mapping[str, Any]) -> str:
    """Recompute a result digest from a result object or serialized mapping."""
    if isinstance(result, WordRunResult):
        payload = result.to_dict(include_result_digest=False)
    elif isinstance(result, Mapping):
        payload = {key: value for key, value in result.items() if key != "result_digest"}
    else:
        raise WordEngineError("ENGINE_CONTRACT_VIOLATION", "result must be WordRunResult or mapping")
    return _digest_object(payload)


__all__ = [
    "CANONICAL_ENGINE_ID", "CANONICAL_ENGINE_NAME", "CANONICAL_ACRONYM",
    "CANONICAL_STEP_NO", "ENGINE_CLASS", "IMPLEMENTATION_CLASS",
    "IMPLEMENTATION_VERSION", "EXECUTION_PROFILE", "LEXICON_SCHEMA_ID",
    "TEST_ONLY_CANONICALIZATION_ID", "WordEngineError", "LexiconEntry",
    "LexiconRegistrySnapshot", "WordMatchPolicy", "SourceDocument", "ReadToken",
    "ReadBatch", "WordResolution", "WordRunResult", "LexiconResolver",
    "make_test_only_lexicon_envelope", "calculate_registry_content_digest",
    "recompute_result_digest",
]
