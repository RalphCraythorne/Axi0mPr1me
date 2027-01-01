"""TEST_ONLY candidate for PRIME canonical engine 004 / firing position 04 (SPLIT).

This module is an isolated, in-memory conformance candidate. It is not an ARC adapter,
production registry client, durable store, or ratified Item007 implementation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import base64
import hashlib
import json
from typing import Any, Dict, List, Mapping, Optional, Tuple


CANONICAL_ENGINE_ID = 4
CANONICAL_STEP_NO = 4
ENGINE_NAME = "SPLIT"
ENGINE_ACRONYM = "SPL"
ENGINE_CLASS = "SPINE"
IMPLEMENTATION_VERSION = "0.1.0-TEST_ONLY"
EXECUTION_PROFILE = "TEST_ONLY"
TEN_FIELD_RECORD_FIELDS = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION",
    "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)


class SplitContractError(ValueError):
    """Fail-closed input or integrity error using an existing generic MSSV error."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


@dataclass(frozen=True)
class SplitProfile:
    """Pinned TEST_ONLY segmentation profile fixture.

    `approval_ref` is a synthetic fixture reference, not a trusted production signature.
    Boundary modes are deliberately explicit:
      * DELIMITER: split only on the exact declared byte delimiter.
      * ATOMIC: the profile explicitly asserts that the whole parent is one PART.
      * HOLD: profile cannot establish safe boundaries; preserve the whole parent.
    """

    profile_id: str
    version: str
    grammar_id: str
    grammar_version: str
    media_type: str
    encoding: Optional[str]
    boundary_mode: str
    approved: bool
    approval_ref: str
    delimiter: Optional[bytes] = None
    allow_empty_input: bool = False
    max_input_bytes: int = 1_048_576


@dataclass(frozen=True)
class SplitRequest:
    arc_run_id: str
    input_id: str
    parent_artifact_id: str
    parent_bytes: bytes
    parent_sha256: str
    parent_byte_length: int
    raw_artifact_id: str
    raw_sha256: str
    conversion_ref: str
    media_type: str
    encoding: Optional[str]
    profile: SplitProfile
    ruleset_id: str
    ruleset_version: str
    execution_profile: str
    authority_context: str
    run_binding: Mapping[str, Any]
    idempotency_key: str


@dataclass(frozen=True)
class Segment:
    kind: str
    segment_ordinal: int
    start_byte: int
    end_byte: int
    content_b64: str
    sha256: str
    part_ordinal: Optional[int] = None
    part_ref: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class SplitResult:
    status: str
    hold_reason: Optional[str]
    parent_artifact_id: str
    parent_sha256: str
    parent_byte_length: int
    raw_artifact_id: str
    raw_sha256: str
    conversion_ref: str
    arc_run_id: str
    input_id: str
    canonical_engine_id: int
    canonical_step_no: int
    engine_class: str
    implementation_version: str
    profile_id: str
    profile_version: str
    grammar_id: str
    grammar_version: str
    ruleset_id: str
    ruleset_version: str
    segments: Tuple[Segment, ...]
    reconstructed_sha256: str
    byte_for_byte_match: bool
    manifest_hash: str
    request_hash: str
    result_hash: str
    execution_profile: str
    execution_timestamp: str
    evidence_limits: Tuple[str, ...]

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["segments"] = [s.to_dict() if isinstance(s, Segment) else s for s in self.segments]
        data["evidence_limits"] = list(self.evidence_limits)
        return data


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_json_bytes(value: Any) -> bytes:
    """TEST_ONLY canonical JSON fixture; not a ratified production serialization."""
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def _require_text(value: Any, label: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise SplitContractError("STEP_PRECONDITION_FAILED", f"{label} is missing or empty")


def _valid_sha256(value: str, label: str) -> None:
    if not isinstance(value, str) or len(value) != 64:
        raise SplitContractError("STEP_PRECONDITION_FAILED", f"{label} must be a 64-character SHA-256 hex digest")
    try:
        int(value, 16)
    except ValueError as exc:
        raise SplitContractError("STEP_PRECONDITION_FAILED", f"{label} is not hexadecimal") from exc


def _profile_descriptor(profile: SplitProfile) -> Dict[str, Any]:
    return {
        "profile_id": profile.profile_id,
        "version": profile.version,
        "grammar_id": profile.grammar_id,
        "grammar_version": profile.grammar_version,
        "media_type": profile.media_type,
        "encoding": profile.encoding,
        "boundary_mode": profile.boundary_mode,
        "delimiter_b64": base64.b64encode(profile.delimiter).decode("ascii") if profile.delimiter is not None else None,
        "allow_empty_input": profile.allow_empty_input,
        "max_input_bytes": profile.max_input_bytes,
    }


class SplitEngine:
    """Deterministic TEST_ONLY splitter for exact-byte fixtures.

    No filesystem access is performed. Parent bytes are supplied directly by the caller.
    Idempotency state is process-memory only and is not durable.
    """

    def __init__(self) -> None:
        self._idempotency: Dict[Tuple[str, str, str, str, str], Tuple[str, SplitResult]] = {}

    def split(self, request: SplitRequest) -> SplitResult:
        self._validate_request(request)
        profile = request.profile
        cache_key = (
            request.idempotency_key, profile.profile_id, profile.version,
            profile.grammar_id, profile.grammar_version,
        )
        request_hash = self._request_hash(request)
        cached = self._idempotency.get(cache_key)
        if cached is not None:
            cached_hash, cached_result = cached
            if cached_hash != request_hash:
                raise SplitContractError(
                    "IDEMPOTENCY_CONFLICT",
                    "The same idempotency key/profile/grammar was reused with different request content",
                )
            return cached_result

        status = "RESOLVED"
        hold_reason: Optional[str] = None
        parent = request.parent_bytes

        if profile.encoding and profile.encoding.lower().replace("_", "-") in ("utf-8", "utf8"):
            try:
                parent.decode("utf-8", errors="strict")
            except UnicodeDecodeError:
                status = "HELD"
                hold_reason = "INVALID_UTF8_PRESERVED_AS_ORIGINAL_BYTES"

        if status == "HELD" or profile.boundary_mode == "HOLD":
            if status != "HELD":
                status = "HELD"
                hold_reason = "PROFILE_EXPLICITLY_HOLDS_BOUNDARY"
            segments = self._preserve_whole_parent(parent)
        elif profile.boundary_mode == "ATOMIC":
            segments = self._one_part(parent, request)
        elif profile.boundary_mode == "DELIMITER":
            segments = self._split_on_delimiter(parent, request)
            if not any(segment.kind == "PART" for segment in segments):
                status = "HELD"
                hold_reason = "NO_NONEMPTY_PART_BOUNDARY_RESULT"
                segments = self._preserve_whole_parent(parent)
        else:  # Defensive; _validate_request already checks this.
            raise SplitContractError("ENGINE_CONTRACT_VIOLATION", "Unsupported boundary mode")

        reconstructed = self.reconstruct(segments)
        byte_match = reconstructed == parent
        reconstructed_hash = _sha256(reconstructed)
        if not byte_match or reconstructed_hash != request.parent_sha256:
            raise SplitContractError("ENGINE_CONTRACT_VIOLATION", "Reconstruction invariant failed")

        manifest = {
            "manifest_format": "TEST_ONLY_SPLIT_MANIFEST_V1",
            "parent_artifact_id": request.parent_artifact_id,
            "parent_sha256": request.parent_sha256,
            "parent_byte_length": request.parent_byte_length,
            "raw_artifact_id": request.raw_artifact_id,
            "raw_sha256": request.raw_sha256,
            "conversion_ref": request.conversion_ref,
            "arc_run_id": request.arc_run_id,
            "input_id": request.input_id,
            "profile": _profile_descriptor(profile),
            "ruleset_id": request.ruleset_id,
            "ruleset_version": request.ruleset_version,
            "segments": [segment.to_dict() for segment in segments],
            "reconstructed_sha256": reconstructed_hash,
            "byte_for_byte_match": byte_match,
            "status": status,
            "hold_reason": hold_reason,
        }
        manifest_hash = _sha256(_canonical_json_bytes(manifest))
        result_hash = _sha256(_canonical_json_bytes({
            "manifest_hash": manifest_hash,
            "request_hash": request_hash,
            "implementation_version": IMPLEMENTATION_VERSION,
            "engine_id": CANONICAL_ENGINE_ID,
            "step_no": CANONICAL_STEP_NO,
        }))

        result = SplitResult(
            status=status,
            hold_reason=hold_reason,
            parent_artifact_id=request.parent_artifact_id,
            parent_sha256=request.parent_sha256,
            parent_byte_length=request.parent_byte_length,
            raw_artifact_id=request.raw_artifact_id,
            raw_sha256=request.raw_sha256,
            conversion_ref=request.conversion_ref,
            arc_run_id=request.arc_run_id,
            input_id=request.input_id,
            canonical_engine_id=CANONICAL_ENGINE_ID,
            canonical_step_no=CANONICAL_STEP_NO,
            engine_class=ENGINE_CLASS,
            implementation_version=IMPLEMENTATION_VERSION,
            profile_id=profile.profile_id,
            profile_version=profile.version,
            grammar_id=profile.grammar_id,
            grammar_version=profile.grammar_version,
            ruleset_id=request.ruleset_id,
            ruleset_version=request.ruleset_version,
            segments=tuple(segments),
            reconstructed_sha256=reconstructed_hash,
            byte_for_byte_match=byte_match,
            manifest_hash=manifest_hash,
            request_hash=request_hash,
            result_hash=result_hash,
            execution_profile=EXECUTION_PROFILE,
            execution_timestamp=datetime.now(timezone.utc).isoformat(),
            evidence_limits=(
                "TEST_ONLY_SYNTHETIC_PROFILE_APPROVAL_NOT_AUTHENTICATED",
                "RAW_ARTIFACT_AND_CONVERT_RECEIPT_REFERENCES_CARRIED_NOT_EXTERNALLY_VERIFIED",
                "IDEMPOTENCY_CACHE_IS_PROCESS_MEMORY_ONLY_NOT_DURABLE",
                "NO_ARC_DISPATCH_EVENT_OR_LEDGER_INTEGRATION",
                "MANIFEST_SERIALIZATION_AND_PART_REFERENCES_ARE_TEST_ONLY_NOT_RATIFIED",
                "READ_HANDOFF_FOR_MULTIPLE_OR_HELD_PARTS_NOT_QUALIFIED",
            ),
        )
        self._idempotency[cache_key] = (request_hash, result)
        return result

    @staticmethod
    def reconstruct(segments: Tuple[Segment, ...] | List[Segment]) -> bytes:
        ordered = sorted(segments, key=lambda item: item.segment_ordinal)
        return b"".join(base64.b64decode(item.content_b64, validate=True) for item in ordered)

    @staticmethod
    def _validate_request(request: SplitRequest) -> None:
        if not isinstance(request, SplitRequest):
            raise SplitContractError("STEP_PRECONDITION_FAILED", "request must be a SplitRequest")
        if request.execution_profile != "TEST_ONLY":
            raise SplitContractError("STEP_PRECONDITION_FAILED", "This candidate accepts TEST_ONLY only")
        for value, label in (
            (request.arc_run_id, "arc_run_id"),
            (request.input_id, "input_id"),
            (request.parent_artifact_id, "parent_artifact_id"),
            (request.raw_artifact_id, "raw_artifact_id"),
            (request.conversion_ref, "conversion_ref"),
            (request.ruleset_id, "ruleset_id"),
            (request.ruleset_version, "ruleset_version"),
            (request.authority_context, "authority_context"),
            (request.idempotency_key, "idempotency_key"),
        ):
            _require_text(value, label)
        if not isinstance(request.parent_bytes, bytes):
            raise SplitContractError("STEP_PRECONDITION_FAILED", "parent_bytes must be bytes")
        if request.parent_byte_length != len(request.parent_bytes):
            raise SplitContractError("ENGINE_CONTRACT_VIOLATION", "Parent byte length mismatch")
        _valid_sha256(request.parent_sha256, "parent_sha256")
        if _sha256(request.parent_bytes) != request.parent_sha256:
            raise SplitContractError("ENGINE_CONTRACT_VIOLATION", "Parent SHA-256 mismatch")
        _valid_sha256(request.raw_sha256, "raw_sha256")
        if not isinstance(request.media_type, str) or not request.media_type.strip():
            raise SplitContractError("STEP_PRECONDITION_FAILED", "media_type is missing")
        if request.encoding is not None and not isinstance(request.encoding, str):
            raise SplitContractError("STEP_PRECONDITION_FAILED", "encoding must be text or None")

        binding = request.run_binding
        if not isinstance(binding, Mapping):
            raise SplitContractError("ENGINE_BINDING_MISSING", "run_binding must be a mapping")
        if binding.get("canonical_engine_id") != CANONICAL_ENGINE_ID:
            raise SplitContractError("ENGINE_ID_MISMATCH", "Expected canonical engine ID 004")
        if binding.get("canonical_step_no") != CANONICAL_STEP_NO:
            raise SplitContractError("STEP_OUT_OF_ORDER", "Expected canonical firing position 04")
        if binding.get("class") != ENGINE_CLASS:
            raise SplitContractError("ENGINE_CONTRACT_VIOLATION", "Expected class SPINE")
        if not binding.get("implementation_version"):
            raise SplitContractError("ENGINE_VERSION_UNPINNED", "Implementation version is not pinned")

        profile = request.profile
        if not isinstance(profile, SplitProfile):
            raise SplitContractError("STEP_PRECONDITION_FAILED", "profile must be a SplitProfile")
        for value, label in (
            (profile.profile_id, "split_profile_id"),
            (profile.version, "split_profile_version"),
            (profile.grammar_id, "grammar_id"),
            (profile.grammar_version, "grammar_version"),
            (profile.approval_ref, "profile approval reference"),
        ):
            _require_text(value, label)
        if not profile.approved:
            raise SplitContractError("STEP_PRECONDITION_FAILED", "Segmentation profile is not approved")
        if profile.media_type != request.media_type or profile.encoding != request.encoding:
            raise SplitContractError("STEP_PRECONDITION_FAILED", "Request media type/encoding does not match pinned profile")
        if profile.boundary_mode not in ("DELIMITER", "ATOMIC", "HOLD"):
            raise SplitContractError("ENGINE_CONTRACT_VIOLATION", "Unknown boundary mode")
        if profile.boundary_mode == "DELIMITER" and (not isinstance(profile.delimiter, bytes) or len(profile.delimiter) == 0):
            raise SplitContractError("STEP_PRECONDITION_FAILED", "DELIMITER profile requires non-empty delimiter bytes")
        if profile.boundary_mode != "DELIMITER" and profile.delimiter is not None:
            raise SplitContractError("ENGINE_CONTRACT_VIOLATION", "Only DELIMITER profile may declare delimiter bytes")
        if not isinstance(profile.max_input_bytes, int) or isinstance(profile.max_input_bytes, bool) or profile.max_input_bytes < 0:
            raise SplitContractError("STEP_PRECONDITION_FAILED", "max_input_bytes must be a non-negative integer")
        if len(request.parent_bytes) > profile.max_input_bytes:
            raise SplitContractError("STEP_PRECONDITION_FAILED", "Parent exceeds profile input limit")
        if len(request.parent_bytes) == 0 and not profile.allow_empty_input:
            raise SplitContractError("STEP_PRECONDITION_FAILED", "Empty parent requires an explicit profile representation")

    @staticmethod
    def _request_hash(request: SplitRequest) -> str:
        payload = {
            "arc_run_id": request.arc_run_id,
            "input_id": request.input_id,
            "parent_artifact_id": request.parent_artifact_id,
            "parent_sha256": request.parent_sha256,
            "parent_byte_length": request.parent_byte_length,
            "raw_artifact_id": request.raw_artifact_id,
            "raw_sha256": request.raw_sha256,
            "conversion_ref": request.conversion_ref,
            "media_type": request.media_type,
            "encoding": request.encoding,
            "profile": _profile_descriptor(request.profile),
            "ruleset_id": request.ruleset_id,
            "ruleset_version": request.ruleset_version,
            "authority_context": request.authority_context,
            "run_binding": dict(request.run_binding),
            "execution_profile": request.execution_profile,
            "parent_bytes_b64": base64.b64encode(request.parent_bytes).decode("ascii"),
        }
        return _sha256(_canonical_json_bytes(payload))

    @staticmethod
    def _make_segment(kind: str, ordinal: int, start: int, end: int, data: bytes,
                      part_ordinal: Optional[int] = None, part_ref: Optional[str] = None) -> Segment:
        return Segment(
            kind=kind,
            segment_ordinal=ordinal,
            start_byte=start,
            end_byte=end,
            content_b64=base64.b64encode(data).decode("ascii"),
            sha256=_sha256(data),
            part_ordinal=part_ordinal,
            part_ref=part_ref,
        )

    def _part_segment(self, data: bytes, start: int, end: int, segment_ordinal: int,
                      part_ordinal: int, request: SplitRequest) -> Segment:
        # Explicitly TEST_ONLY identifier. The contract leaves production part-reference
        # construction open for Item009 ratification.
        ref_input = {
            "parent_artifact_id": request.parent_artifact_id,
            "parent_sha256": request.parent_sha256,
            "profile_id": request.profile.profile_id,
            "profile_version": request.profile.version,
            "grammar_id": request.profile.grammar_id,
            "grammar_version": request.profile.grammar_version,
            "part_ordinal": part_ordinal,
            "start_byte": start,
            "end_byte": end,
            "part_sha256": _sha256(data),
        }
        part_ref = "TESTONLY-PART-" + _sha256(_canonical_json_bytes(ref_input))
        return self._make_segment("PART", segment_ordinal, start, end, data, part_ordinal, part_ref)

    def _one_part(self, parent: bytes, request: SplitRequest) -> List[Segment]:
        if not parent:
            # A zero-length PART is emitted only because the profile explicitly allows it.
            return [self._part_segment(parent, 0, 0, 0, 1, request)]
        return [self._part_segment(parent, 0, len(parent), 0, 1, request)]

    def _preserve_whole_parent(self, parent: bytes) -> List[Segment]:
        return [self._make_segment("PRESERVED", 0, 0, len(parent), parent)]

    def _split_on_delimiter(self, parent: bytes, request: SplitRequest) -> List[Segment]:
        delimiter = request.profile.delimiter
        assert isinstance(delimiter, bytes) and delimiter
        segments: List[Segment] = []
        cursor = 0
        next_segment_ordinal = 0
        part_ordinal = 0
        while True:
            found = parent.find(delimiter, cursor)
            if found < 0:
                if cursor < len(parent):
                    chunk = parent[cursor:]
                    part_ordinal += 1
                    segments.append(self._part_segment(
                        chunk, cursor, len(parent), next_segment_ordinal, part_ordinal, request,
                    ))
                break
            if found > cursor:
                chunk = parent[cursor:found]
                part_ordinal += 1
                segments.append(self._part_segment(
                    chunk, cursor, found, next_segment_ordinal, part_ordinal, request,
                ))
                next_segment_ordinal += 1
            delimiter_end = found + len(delimiter)
            delim_bytes = parent[found:delimiter_end]
            segments.append(self._make_segment(
                "PRESERVED", next_segment_ordinal, found, delimiter_end, delim_bytes,
            ))
            next_segment_ordinal += 1
            cursor = delimiter_end
        if not segments and not parent:
            return self._one_part(parent, request)
        # Re-number defensively as a contiguous sequence; ordering remains source order.
        return [
            Segment(
                kind=s.kind,
                segment_ordinal=index,
                start_byte=s.start_byte,
                end_byte=s.end_byte,
                content_b64=s.content_b64,
                sha256=s.sha256,
                part_ordinal=s.part_ordinal,
                part_ref=s.part_ref,
            )
            for index, s in enumerate(segments)
        ]
