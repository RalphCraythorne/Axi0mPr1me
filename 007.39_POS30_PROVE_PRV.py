# FILE ID: 007.39
# CANONICAL FILE: 007.39_POS30_PROVE_PRV.py
# OWNER: Item 007 — item/007-prime-runtime-core
# PURPOSE: TEST_ONLY candidate for canonical PROVE (engine ID 008, position 30).
# CLASS: SKILL
# STATUS: TEST_ONLY_CANDIDATE; NOT_PRODUCTION_QUALIFIED; BINDING_NOT_PROVED
# IMPLEMENTATION CLASS: EvidenceAttestor (proposed; controlled binding not approved)
# AUTHORITY: Ratified MSSV V2.0.0; §§3, 4, 9, 13, 16.
# SCOPE: Local synthetic evidence fixtures only. No network access, no production keys.
# CREATED: 2026-12-31; Africa/Johannesburg.
# TESTS: 009.112_POS30_PROVE_PRV_TEST.py (TEST_ONLY; run separately).
"""
This module is intentionally TEST_ONLY.

It demonstrates a narrow, auditable evidence-capture slice:
- exact claim-byte and source-artifact hashing;
- fixture-only source identity lookup;
- fixture-only EXACT_SPAN and STRUCTURED_FIELD observations;
- immutable artifact/claim/receipt files;
- a test-only HMAC receipt seal and independent local read-back;
- an idempotency key bound to the request fingerprint.

It does NOT authenticate real publishers, acquire live web sources, implement Ed25519,
verify production trust/key registries, build Merkle proofs, or integrate with ARC.
The HMAC key and registry fixtures are deliberately synthetic and MUST NOT be used
for production evidence or MODE 0 -> MODE 1 promotion.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping


ENGINE_ID = "008"
ENGINE_NAME = "PROVE"
POSITION = 30
ENGINE_CLASS = "SKILL"
ACRONYM = "PRV"
IMPLEMENTATION_CLASS = "EvidenceAttestor"
EXECUTION_PROFILE = "TEST_ONLY"
RECEIPT_SCHEMA_VERSION = "PROVE-RECEIPT-TESTONLY-1.0"
SIGNATURE_ALGORITHM = "HMAC-SHA256-TEST-ONLY"

_HEX_256 = re.compile(r"^[0-9a-f]{64}$")
_JSON_SEPARATORS = (",", ":")


class ProveError(RuntimeError):
    """Controlled TEST_ONLY failure using a V2.0.0 minimum-catalogue code."""

    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


@dataclass(frozen=True)
class ProveInput:
    arc_run_id: str
    prove_request_id: str
    idempotency_key: str

    claim_id: str
    claim_ledger_id: str | None
    claim_representation: bytes
    claim_hash: str
    claim_mode: int
    claim_span: str
    claim_sequence: int | None

    source_artifact_ref: str
    source_artifact_bytes: bytes
    expected_source_hash: str
    source_identity: str
    canonical_locator: str
    acquisition_method: str
    acquisition_time: str
    publication_time: str | None
    effective_time: str | None

    evidence_method_id: str
    evidence_method_version: str
    ruleset_version: str
    receipt_schema_version: str
    evidence_span_start: int | None = None
    evidence_span_end: int | None = None
    evidence_span_expected: bytes | None = None
    structured_field_name: str | None = None
    structured_field_expected_json: str | None = None
    sequence_refs: tuple[str, ...] = ()
    candidate_hash: str | None = None
    authority_context: str = "TEST_ONLY_AUTHORITY_CONTEXT"
    issued_at: str = "2026-12-31T00:00:00+02:00"
    execution_profile: str = "TEST_ONLY"


@dataclass(frozen=True)
class TestOnlyPolicy:
    trusted_sources: Mapping[str, Mapping[str, Any]]
    evidence_methods: Mapping[str, Mapping[str, Any]]
    issuer_principal: str
    signing_key_id: str
    signing_key: bytes
    trust_registry_version: str
    authority_registry_version: str


def canonical_json_bytes(value: Any) -> bytes:
    """Stable UTF-8 JSON encoding for TEST_ONLY receipt and request objects."""
    return json.dumps(
        value,
        sort_keys=True,
        separators=_JSON_SEPARATORS,
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def sha256_hex(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _reject_duplicate_json_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def make_test_only_policy() -> TestOnlyPolicy:
    """
    Return synthetic fixtures for isolated conformance tests.

    This is not a production trust registry or issuer identity.
    """
    return TestOnlyPolicy(
        trusted_sources={
            "SYNTHETIC_SOURCE_ALPHA": {
                "authority_classification": "TEST_FIXTURE_SOURCE_ONLY",
                "canonical_locator_prefix": "test://source/alpha/",
                "independence_group": "TEST_SOURCE_GROUP_ALPHA",
                "origin_lineage": ["TEST-ORIGIN-ALPHA-001"],
                "source_identity_status": "TEST_FIXTURE_MATCHED_NOT_REAL_AUTHENTICATION",
            }
        },
        evidence_methods={
            "EXACT_SPAN": {
                "version": "1.0.0-TEST",
                "capability": "Verify that exact bytes occur at an explicit byte span.",
                "limit": "Does not establish the truth of the proposition or general entailment.",
            },
            "STRUCTURED_FIELD": {
                "version": "1.0.0-TEST",
                "capability": "Compare one top-level JSON field with an exact expected JSON value.",
                "limit": "Does not establish source authenticity or the truth of the field value.",
            },
        },
        issuer_principal="TEST_ONLY_ISSUER_NOT_AUTHENTICATED",
        signing_key_id="TEST_ONLY_EPHEMERAL_KEY_001",
        signing_key=b"NOT_A_SECRET_TEST_ONLY_HMAC_KEY_DO_NOT_USE_IN_PRODUCTION",
        trust_registry_version="TEST_ONLY_TRUST_FIXTURE_1",
        authority_registry_version="TEST_ONLY_AUTHORITY_FIXTURE_1",
    )


class EvidenceAttestor:
    """
    TEST_ONLY implementation candidate for PROVE (008 / position 30).

    No production binding is asserted. The caller must provide an isolated
    storage root and the synthetic TEST_ONLY policy fixture.
    """

    def __init__(
        self,
        storage_root: str | os.PathLike[str],
        policy: TestOnlyPolicy | None = None,
        execution_profile: str = "TEST_ONLY",
    ) -> None:
        if execution_profile != "TEST_ONLY":
            raise ProveError(
                "APPROVAL_MISSING",
                "This candidate only permits TEST_ONLY; PRODUCTION is not implemented.",
            )
        self.storage_root = Path(storage_root).resolve()
        self.policy = policy or make_test_only_policy()
        self.execution_profile = execution_profile
        self._lock = threading.RLock()
        for child in ("artifacts", "claims", "receipts", "idempotency"):
            (self.storage_root / child).mkdir(parents=True, exist_ok=True)

    def _validate_request(self, request: ProveInput) -> tuple[dict[str, Any], str]:
        if request.execution_profile != "TEST_ONLY":
            raise ProveError("APPROVAL_MISSING", "Non-TEST_ONLY request rejected.")
        if request.claim_mode not in (0, 1):
            raise ProveError("STEP_PRECONDITION_FAILED", "claim_mode must be 0 or 1.")
        if not isinstance(request.claim_representation, bytes):
            raise ProveError("STEP_PRECONDITION_FAILED", "claim_representation must be exact bytes.")
        if not isinstance(request.source_artifact_bytes, bytes):
            raise ProveError("STEP_PRECONDITION_FAILED", "source_artifact_bytes must be exact bytes.")
        required_strings = {
            "arc_run_id": request.arc_run_id,
            "prove_request_id": request.prove_request_id,
            "idempotency_key": request.idempotency_key,
            "claim_id": request.claim_id,
            "claim_span": request.claim_span,
            "authority_context": request.authority_context,
            "source_artifact_ref": request.source_artifact_ref,
            "source_identity": request.source_identity,
            "canonical_locator": request.canonical_locator,
            "acquisition_method": request.acquisition_method,
            "acquisition_time": request.acquisition_time,
            "issued_at": request.issued_at,
            "evidence_method_id": request.evidence_method_id,
            "evidence_method_version": request.evidence_method_version,
            "ruleset_version": request.ruleset_version,
            "receipt_schema_version": request.receipt_schema_version,
        }
        for name, value in required_strings.items():
            if not isinstance(value, str) or not value.strip() or "\x00" in value:
                raise ProveError("STEP_PRECONDITION_FAILED", f"{name} is missing or invalid.")
        if request.acquisition_method != "TEST_FIXTURE_BYTES":
            raise ProveError("STEP_PRECONDITION_FAILED", "Only TEST_FIXTURE_BYTES acquisition is implemented.")
        if request.authority_context != "TEST_ONLY_AUTHORITY_CONTEXT":
            raise ProveError("APPROVAL_MISSING", "Only the explicit synthetic TEST_ONLY authority context is accepted.")
        if not _HEX_256.fullmatch(request.claim_hash or ""):
            raise ProveError("STEP_PRECONDITION_FAILED", "claim_hash must be a lowercase SHA-256 digest.")
        if not _HEX_256.fullmatch(request.expected_source_hash or ""):
            raise ProveError("EVIDENCE_MISSING", "A required expected source hash was not supplied.")
        actual_claim_hash = sha256_hex(request.claim_representation)
        if not hmac.compare_digest(actual_claim_hash, request.claim_hash):
            raise ProveError("EVIDENCE_HASH_MISMATCH", "Exact claim bytes do not match claim_hash.")
        actual_source_hash = sha256_hex(request.source_artifact_bytes)
        if not hmac.compare_digest(actual_source_hash, request.expected_source_hash):
            raise ProveError("EVIDENCE_HASH_MISMATCH", "Retrieved artifact bytes do not match expected_source_hash.")

        source = self.policy.trusted_sources.get(request.source_identity)
        if source is None:
            raise ProveError("AUTHORITY_UNRESOLVED", "Source identity is absent from the TEST_ONLY source registry.")
        prefix = str(source.get("canonical_locator_prefix", ""))
        if not prefix or not request.canonical_locator.startswith(prefix):
            raise ProveError("AUTHORITY_UNRESOLVED", "Locator does not match the TEST_ONLY source registry entry.")

        method = self.policy.evidence_methods.get(request.evidence_method_id)
        if method is None or method.get("version") != request.evidence_method_version:
            raise ProveError("EVIDENCE_METHOD_UNSUPPORTED", "Evidence method is not registered in the TEST_ONLY fixture registry.")

        if request.receipt_schema_version != RECEIPT_SCHEMA_VERSION:
            raise ProveError("POLICY_VERSION_UNAPPROVED", "Receipt schema version is not the TEST_ONLY schema.")

        method_observation = self._observe_method(request)
        request_material = {
            "arc_run_id": request.arc_run_id,
            "prove_request_id": request.prove_request_id,
            "claim_id": request.claim_id,
            "claim_hash": actual_claim_hash,
            "claim_mode": request.claim_mode,
            "claim_span": request.claim_span,
            "claim_sequence": request.claim_sequence,
            "claim_ledger_id": request.claim_ledger_id,
            "candidate_hash": request.candidate_hash,
            "source_artifact_ref": request.source_artifact_ref,
            "source_artifact_hash": actual_source_hash,
            "source_identity": request.source_identity,
            "canonical_locator": request.canonical_locator,
            "acquisition_method": request.acquisition_method,
            "acquisition_time": request.acquisition_time,
            "publication_time": request.publication_time,
            "effective_time": request.effective_time,
            "evidence_method_id": request.evidence_method_id,
            "evidence_method_version": request.evidence_method_version,
            "method_observation": method_observation,
            "ruleset_version": request.ruleset_version,
            "receipt_schema_version": request.receipt_schema_version,
            "sequence_refs": list(request.sequence_refs),
            "issued_at": request.issued_at,
            "execution_profile": request.execution_profile,
            "authority_context": request.authority_context,
            "trust_registry_version": self.policy.trust_registry_version,
            "authority_registry_version": self.policy.authority_registry_version,
            "issuer_principal": self.policy.issuer_principal,
            "signing_key_id": self.policy.signing_key_id,
        }
        request_hash = sha256_hex(canonical_json_bytes(request_material))
        return {
            "source": dict(source),
            "method": dict(method),
            "request_material": request_material,
            "request_hash": request_hash,
            "source_hash": actual_source_hash,
            "claim_hash": actual_claim_hash,
            "method_observation": method_observation,
        }, request_hash

    def _observe_method(self, request: ProveInput) -> dict[str, Any]:
        if request.evidence_method_id == "EXACT_SPAN":
            start = request.evidence_span_start
            end = request.evidence_span_end
            expected = request.evidence_span_expected
            if start is None or end is None or expected is None:
                return {
                    "observation": "SPAN_NOT_SUPPLIED",
                    "span_start": start,
                    "span_end": end,
                    "span_hash": None,
                }
            if start < 0 or end < start or end > len(request.source_artifact_bytes):
                raise ProveError("STEP_PRECONDITION_FAILED", "Evidence span is outside the exact artifact byte range.")
            actual = request.source_artifact_bytes[start:end]
            return {
                "observation": "EXACT_SPAN_PRESENT" if actual == expected else "EXACT_SPAN_MISMATCH",
                "span_start": start,
                "span_end": end,
                "span_hash": sha256_hex(actual),
                "expected_span_hash": sha256_hex(expected),
            }

        if request.evidence_method_id == "STRUCTURED_FIELD":
            if not request.structured_field_name:
                return {"observation": "FIELD_REFERENCE_NOT_SUPPLIED", "field_name": None}
            try:
                decoded = request.source_artifact_bytes.decode("utf-8", errors="strict")
                document = json.loads(decoded, object_pairs_hook=_reject_duplicate_json_keys)
                expected = json.loads(
                    request.structured_field_expected_json
                    if request.structured_field_expected_json is not None
                    else "null",
                    object_pairs_hook=_reject_duplicate_json_keys,
                )
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
                return {"observation": "STRUCTURED_ARTIFACT_UNRESOLVED", "field_name": request.structured_field_name}
            if not isinstance(document, dict) or request.structured_field_name not in document:
                return {"observation": "FIELD_NOT_FOUND", "field_name": request.structured_field_name}
            actual = document[request.structured_field_name]
            return {
                "observation": "STRUCTURED_FIELD_MATCH" if actual == expected else "STRUCTURED_FIELD_MISMATCH",
                "field_name": request.structured_field_name,
                "actual_value_hash": sha256_hex(canonical_json_bytes(actual)),
                "expected_value_hash": sha256_hex(canonical_json_bytes(expected)),
            }

        raise ProveError("EVIDENCE_METHOD_UNSUPPORTED", "No method implementation exists.")

    def _write_immutable(self, path: Path, content: bytes, error_code: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            existing = path.read_bytes()
            if not hmac.compare_digest(sha256_hex(existing), sha256_hex(content)):
                raise ProveError(error_code, f"Immutable object already exists with different bytes: {path.name}")
            return
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
        except Exception:
            # Preserve any partial object as failure evidence; never report success.
            raise

    def _sign_receipt(self, receipt_body: dict[str, Any]) -> dict[str, Any]:
        complete = dict(receipt_body)
        complete["signature_algorithm"] = SIGNATURE_ALGORITHM
        receipt_hash = sha256_hex(canonical_json_bytes(complete))
        signature = hmac.new(
            self.policy.signing_key, receipt_hash.encode("ascii"), hashlib.sha256
        ).hexdigest()
        complete["receipt_hash"] = receipt_hash
        complete["signature"] = signature
        return complete

    def verify_receipt(self, receipt_id: str) -> dict[str, Any]:
        receipt_path = self.storage_root / "receipts" / f"{receipt_id}.json"
        if not receipt_path.is_file():
            raise ProveError("EVIDENCE_MISSING", "Persisted receipt is missing.")
        try:
            receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ProveError("LOG_HASH_MISMATCH", f"Persisted receipt cannot be parsed: {exc}") from exc

        signature = receipt.get("signature")
        stored_hash = receipt.get("receipt_hash")
        if receipt.get("signature_algorithm") != SIGNATURE_ALGORITHM:
            raise ProveError("EVIDENCE_SIGNATURE_INVALID", "Unexpected TEST_ONLY signature algorithm.")
        if receipt.get("signing_key_id") != self.policy.signing_key_id:
            raise ProveError("KEY_NOT_TRUSTED", "Receipt signing key ID does not match the TEST_ONLY key registry.")
        body = {k: v for k, v in receipt.items() if k not in ("receipt_hash", "signature")}
        recomputed_hash = sha256_hex(canonical_json_bytes(body))
        if not isinstance(stored_hash, str) or not hmac.compare_digest(stored_hash, recomputed_hash):
            raise ProveError("LOG_HASH_MISMATCH", "Receipt canonical digest mismatch.")
        expected_signature = hmac.new(
            self.policy.signing_key, recomputed_hash.encode("ascii"), hashlib.sha256
        ).hexdigest()
        if not isinstance(signature, str) or not hmac.compare_digest(signature, expected_signature):
            raise ProveError("EVIDENCE_SIGNATURE_INVALID", "TEST_ONLY receipt signature is invalid.")

        artifact_rel = receipt.get("artifact_ref")
        claim_rel = receipt.get("claim_representation_ref")
        artifact_path = self.storage_root / str(artifact_rel)
        claim_path = self.storage_root / str(claim_rel)
        if not artifact_path.is_file() or not claim_path.is_file():
            raise ProveError("EVIDENCE_MISSING", "Artifact or exact claim bytes are not independently retrievable.")
        if sha256_hex(artifact_path.read_bytes()) != receipt.get("source_artifact_hash"):
            raise ProveError("EVIDENCE_HASH_MISMATCH", "Persisted artifact hash mismatch.")
        if sha256_hex(claim_path.read_bytes()) != receipt.get("claim_hash"):
            raise ProveError("EVIDENCE_HASH_MISMATCH", "Persisted claim hash mismatch.")
        return receipt

    def attest(self, request: ProveInput) -> dict[str, Any]:
        with self._lock:
            validated, request_hash = self._validate_request(request)
            idempotency_digest = sha256_hex(request.idempotency_key.encode("utf-8"))
            index_path = self.storage_root / "idempotency" / f"{idempotency_digest}.json"

            if index_path.exists():
                index = json.loads(index_path.read_text(encoding="utf-8"))
                if index.get("request_hash") != request_hash:
                    raise ProveError("IDEMPOTENCY_CONFLICT", "Idempotency key was reused with different request content.")
                receipt = self.verify_receipt(index["receipt_id"])
                return {
                    "result_status": "IDEMPOTENT_READBACK_TEST_ONLY",
                    "gate1_status": "PASS_TEST_ONLY",
                    "semantic_result": receipt["semantic_result"],
                    "receipt_id": receipt["receipt_id"],
                    "receipt_hash": receipt["receipt_hash"],
                    "receipt_signature": receipt["signature"],
                    "receipt": receipt,
                    "request_hash": request_hash,
                    "event_ref": None,
                    "arc_integration_status": "NOT_INTEGRATED",
                    "promotion_eligible": False,
                    "execution_profile": "TEST_ONLY",
                }

            request_material = validated["request_material"]
            receipt_id = "PROVE-TEST-" + sha256_hex(
                (request.idempotency_key + "|" + request_hash).encode("utf-8")
            )[:24]
            artifact_rel = f"artifacts/{validated['source_hash']}.bin"
            claim_rel = f"claims/{validated['claim_hash']}.bin"

            self._write_immutable(
                self.storage_root / artifact_rel,
                request.source_artifact_bytes,
                "EVIDENCE_HASH_MISMATCH",
            )
            self._write_immutable(
                self.storage_root / claim_rel,
                request.claim_representation,
                "EVIDENCE_HASH_MISMATCH",
            )

            source = validated["source"]
            method = validated["method"]
            receipt_body = {
                "receipt_schema_version": request.receipt_schema_version,
                "receipt_id": receipt_id,
                "arc_run_id": request.arc_run_id,
                "canonical_engine_id": ENGINE_ID,
                "canonical_step_no": POSITION,
                "engine_name": ENGINE_NAME,
                "implementation_class": IMPLEMENTATION_CLASS,
                "execution_profile": "TEST_ONLY",
                "claim_id": request.claim_id,
                "claim_ledger_id": request.claim_ledger_id,
                "claim_sequence": request.claim_sequence,
                "claim_hash": validated["claim_hash"],
                "claim_hash_basis": "SHA256_EXACT_CLAIM_BYTES_TEST_ONLY_NOT_CANONICAL_RECORD_SERIALIZATION",
                "claim_mode": request.claim_mode,
                "claim_span": request.claim_span,
                "candidate_hash": request.candidate_hash,
                "sequence_refs": list(request.sequence_refs),
                "artifact_ref": artifact_rel,
                "claim_representation_ref": claim_rel,
                "source_artifact_ref": request.source_artifact_ref,
                "source_artifact_hash": validated["source_hash"],
                "artifact_byte_length": len(request.source_artifact_bytes),
                "media_type": "application/octet-stream",
                "encoding": "NOT_ASSUMED_RAW_BYTES_PRESERVED",
                "source_identity": request.source_identity,
                "source_identity_status": source.get("source_identity_status"),
                "canonical_locator": request.canonical_locator,
                "authority_classification": source.get("authority_classification"),
                "authority_registry_version": self.policy.authority_registry_version,
                "authority_context": request.authority_context,
                "trust_registry_version": self.policy.trust_registry_version,
                "acquisition_method": request.acquisition_method,
                "acquisition_time": request.acquisition_time,
                "publication_time": request.publication_time,
                "effective_time": request.effective_time,
                "maximum_age_rule": "NOT_APPLIED_TEST_ONLY",
                "independence_group": source.get("independence_group"),
                "origin_lineage": list(source.get("origin_lineage", [])),
                "evidence_method_id": request.evidence_method_id,
                "evidence_method_version": request.evidence_method_version,
                "method_capability": method.get("capability"),
                "method_limitations": [
                    method.get("limit"),
                    "This TEST_ONLY method observation is not a Gate 2 claim-match decision.",
                    "No natural-language entailment or truth verdict is performed.",
                ],
                "method_observation": validated["method_observation"],
                "semantic_result": "INSUFFICIENT",
                "ruleset_version": request.ruleset_version,
                "issuer_principal": self.policy.issuer_principal,
                "signing_key_id": self.policy.signing_key_id,
                "issuer_authentication_status": "TEST_FIXTURE_ONLY_NOT_REAL_AUTHENTICATION",
                "signature_policy_status": "TEST_ONLY_HMAC_NOT_PRODUCTION_SIGNATURE",
                "issued_at": request.issued_at,
                "expiry_time": None,
                "revocation_state": "NOT_APPLICABLE_TEST_FIXTURE",
                "receipt_state": "TEST_ONLY_ISSUED_NOT_PROMOTION_VALID",
                "content_chain_ref": None,
                "artifact_merkle_proof": None,
                "event_ref": None,
                "arc_integration_status": "NOT_INTEGRATED",
                "request_hash": request_hash,
            }
            receipt = self._sign_receipt(receipt_body)
            receipt_path = self.storage_root / "receipts" / f"{receipt_id}.json"
            receipt_bytes = canonical_json_bytes(receipt) + b"\n"
            self._write_immutable(receipt_path, receipt_bytes, "IDEMPOTENCY_CONFLICT")

            # The local read-back validates the receipt seal and the exact stored bytes.
            verified = self.verify_receipt(receipt_id)
            index = {
                "idempotency_key_hash": idempotency_digest,
                "request_hash": request_hash,
                "receipt_id": receipt_id,
                "receipt_hash": verified["receipt_hash"],
            }
            self._write_immutable(index_path, canonical_json_bytes(index) + b"\n", "IDEMPOTENCY_CONFLICT")

            return {
                "result_status": "TEST_ONLY_RECEIPT_ISSUED",
                "gate1_status": "PASS_TEST_ONLY",
                "semantic_result": "INSUFFICIENT",
                "receipt_id": receipt_id,
                "receipt_hash": verified["receipt_hash"],
                "receipt_signature": verified["signature"],
                "receipt": verified,
                "request_hash": request_hash,
                "event_ref": None,
                "arc_integration_status": "NOT_INTEGRATED",
                "promotion_eligible": False,
                "execution_profile": "TEST_ONLY",
            }


def build_test_request(**overrides: Any) -> ProveInput:
    """Convenience fixture factory used by the allocated conformance test only."""
    artifact = b"Observation: the report states rainfall occurred on 2026-12-30.\n"
    claim = b"Rainfall occurred on 2026-12-30."
    start = artifact.index(b"rainfall occurred")
    end = start + len(b"rainfall occurred")
    values: dict[str, Any] = {
        "arc_run_id": "TEST-ARC-PROVE-0001",
        "prove_request_id": "TEST-PROVE-REQUEST-0001",
        "idempotency_key": "TEST-IDEMPOTENCY-0001",
        "claim_id": "TEST-CLAIM-0001",
        "claim_ledger_id": None,
        "claim_representation": claim,
        "claim_hash": sha256_hex(claim),
        "claim_mode": 0,
        "claim_span": "whole_claim",
        "claim_sequence": None,
        "source_artifact_ref": "TEST-ARTIFACT-0001",
        "source_artifact_bytes": artifact,
        "expected_source_hash": sha256_hex(artifact),
        "source_identity": "SYNTHETIC_SOURCE_ALPHA",
        "canonical_locator": "test://source/alpha/report-0001",
        "acquisition_method": "TEST_FIXTURE_BYTES",
        "acquisition_time": "2026-12-31T00:00:00+02:00",
        "publication_time": "2026-12-30T00:00:00+02:00",
        "effective_time": None,
        "evidence_method_id": "EXACT_SPAN",
        "evidence_method_version": "1.0.0-TEST",
        "ruleset_version": "TEST_ONLY_RULESET_1",
        "receipt_schema_version": RECEIPT_SCHEMA_VERSION,
        "evidence_span_start": start,
        "evidence_span_end": end,
        "evidence_span_expected": b"rainfall occurred",
        "structured_field_name": None,
        "structured_field_expected_json": None,
        "sequence_refs": (),
        "candidate_hash": None,
        "issued_at": "2026-12-31T00:00:00+02:00",
        "execution_profile": "TEST_ONLY",
    }
    values.update(overrides)
    return ProveInput(**values)


if __name__ == "__main__":
    print("PROVE_TEST_ONLY_CANDIDATE=READY")
    print(f"CANONICAL_ENGINE_ID={ENGINE_ID}")
    print(f"CANONICAL_POSITION={POSITION}")
    print(f"IMPLEMENTATION_CLASS={IMPLEMENTATION_CLASS}")
    print("PRODUCTION_QUALIFICATION=NOT_QUALIFIED")
