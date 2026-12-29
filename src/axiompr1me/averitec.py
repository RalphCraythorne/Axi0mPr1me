# FILE ID: 012.18
# CANONICAL PATH: src/axiompr1me/averitec.py
# OWNER: Item 012 — item/012-input-reasoning-workbench
# PURPOSE: Strict offline AVeriTeC dataset, rights-manifest, prediction and evaluation adapter.
# STATUS: STAGE I REMEDIATION CANDIDATE; baseline run 52537999352 found three defects; exact-head retest pending.
# AUTHORITY: Item 003.01 MSSV V2.0.0; Items 002.02–002.04; Item 006.07 Stage H.
# SPECIFICATION AUTHORITY: Item003.01 MSSV V2.0.0
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0003; REQ-0014; REQ-0035; REQ-0045; REQ-0065; REQ-0066; REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-AVERITEC-EVALUATION-ADAPTER — Item012; offline evaluation only; no claim-verdict authority
# IMPLEMENTATION_SCOPE: EVALUATION_ONLY; no production runtime writes, VERIFIED1 promotion, network retrieval or external model calls
# INPUTS/OUTPUTS: External JSON dataset, manifest and predictions; evaluation receipt and human-review CSV.
# DEPENDENCIES: Python 3.11+ standard library only. No network or model calls.
# CREATED: 2026-12-29; Africa/Johannesburg.
# TESTS: tests/test_averitec_adapter.py and Item010.06 Stage I harness; baseline run 52537999352 FAIL; remediation retest pending; PRIME runtime NOT_TESTED.
# -----------------------------------------------------------------------------
"""Bounded, offline AVeriTeC dataset and prediction validation.

This module does not retrieve evidence, infer claim truth, or invoke an LLM.
It validates externally produced predictions and creates transparent evaluation
receipts. Evidence checks are structural only; semantic adequacy remains a
human/official-evaluator decision.
"""
from __future__ import annotations

import csv
import hashlib
import ipaddress
import json
import os
import re
import shutil
import tempfile
from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlsplit

DATASET_ID = "AVeriTeC"
SOURCE_REPOSITORY = "MichSchli/AVeriTeC"
SOURCE_URL = "https://github.com/MichSchli/AVeriTeC"
LICENSE_ID = "CC-BY-NC-4.0"
USE_RESTRICTION = "NON_COMMERCIAL_ONLY"
MAX_DATASET_BYTES = 512 * 1024 * 1024
MAX_PREDICTIONS_BYTES = 128 * 1024 * 1024
MAX_QUESTIONS_PER_CLAIM = 100
MAX_EVIDENCE_ITEMS = 10
LABELS = (
    "Supported",
    "Refuted",
    "Not Enough Evidence",
    "Conflicting Evidence/Cherrypicking",
)
_LABEL_LOOKUP = {label.casefold(): label for label in LABELS}
_LABEL_LOOKUP.update({
    "conflicting evidence/cherry-picking": LABELS[3],
    "conflicting evidence/cherry picking": LABELS[3],
    "conflicting evidence/cherrypicking": LABELS[3],
})
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_GIT_SHA_RE = re.compile(r"^[0-9a-f]{40}$")


class AVeriTeCError(ValueError):
    """Input or contract violation; callers should fail closed."""


def _reject_constant(value: str) -> None:
    raise AVeriTeCError(f"non-standard JSON numeric constant is forbidden: {value}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise AVeriTeCError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def _read_json_artifact(path: str | Path, *, max_bytes: int) -> tuple[Any, str, int]:
    file_path = Path(path)
    try:
        before = file_path.stat().st_size
        if before <= 0:
            raise AVeriTeCError(f"input file is empty: {file_path}")
        if before > max_bytes:
            raise AVeriTeCError(f"input exceeds size limit ({before} > {max_bytes} bytes)")
        raw = file_path.read_bytes()
        after = file_path.stat().st_size
    except AVeriTeCError:
        raise
    except OSError as exc:
        raise AVeriTeCError(f"cannot read input file: {file_path}") from exc
    if len(raw) != before or after != len(raw):
        raise AVeriTeCError(f"input changed while being read: {file_path}")
    if not raw or len(raw) > max_bytes:
        raise AVeriTeCError(f"input size is invalid: {file_path}")
    try:
        text = raw.decode("utf-8", errors="strict")
        document = json.loads(
            text,
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise AVeriTeCError(f"cannot parse strict UTF-8 JSON: {file_path}: {exc}") from exc
    return document, hashlib.sha256(raw).hexdigest(), len(raw)


def strict_json_load(path: str | Path, *, max_bytes: int) -> Any:
    return _read_json_artifact(path, max_bytes=max_bytes)[0]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def discover_repository_root() -> Path:
    candidates = (Path.cwd().resolve(), Path(__file__).resolve())
    for candidate in candidates:
        for parent in (candidate, *candidate.parents):
            if (parent / ".git").exists():
                return parent
    return Path(__file__).resolve().parents[2]


def ensure_external_to_repository(path: str | Path, repository_root: str | Path) -> Path:
    candidate = Path(path).resolve(strict=False)
    root = Path(repository_root).resolve(strict=True)
    try:
        candidate.relative_to(root)
    except ValueError:
        return candidate
    raise AVeriTeCError(
        f"BLOCKED: dataset, predictions, manifests and receipts must remain outside "
        f"the Git repository: {candidate}"
    )


def canonical_label(value: Any) -> str:
    if not isinstance(value, str):
        raise AVeriTeCError("verdict label must be a string")
    label = _LABEL_LOOKUP.get(value.strip().casefold())
    if label is None:
        raise AVeriTeCError(f"unsupported AVeriTeC verdict label: {value!r}")
    return label


def _extract_claims(document: Any) -> list[dict[str, Any]]:
    if isinstance(document, list):
        claims = document
    elif isinstance(document, dict):
        candidates = [document.get(key) for key in ("data", "claims", "examples")]
        claims = next((value for value in candidates if isinstance(value, list)), None)
        if claims is None:
            raise AVeriTeCError(
                "dataset object must contain a list under data, claims, or examples"
            )
    else:
        raise AVeriTeCError(
            "dataset root must be a JSON array or an object containing a claims array"
        )
    if not claims:
        raise AVeriTeCError("dataset contains no claims")
    if not all(isinstance(claim, dict) for claim in claims):
        raise AVeriTeCError("every dataset claim must be a JSON object")
    return claims


@dataclass(frozen=True)
class Dataset:
    path: Path
    sha256: str
    size_bytes: int
    claims: tuple[dict[str, Any], ...]
    claim_ids: tuple[str, ...]
    data_quality_warnings: tuple[str, ...] = ()


def create_manifest(
    dataset: Dataset,
    *,
    split: str,
    dataset_release: str,
    source_commit: str,
) -> dict[str, Any]:
    if split not in {"train", "dev", "test"}:
        raise AVeriTeCError("split must be one of: train, dev, test")
    if not isinstance(dataset_release, str) or not dataset_release.strip():
        raise AVeriTeCError("dataset_release must be a non-empty explicit identifier")
    if not isinstance(source_commit, str) or not _GIT_SHA_RE.fullmatch(source_commit):
        raise AVeriTeCError(
            "source_commit must be a full 40-character lowercase Git commit SHA"
        )
    return {
        "schema_id": "AXIOMPRIME-AVERITEC-DATASET-MANIFEST",
        "schema_version": "1.0.0",
        "dataset_id": DATASET_ID,
        "dataset_release": dataset_release.strip(),
        "split": split,
        "source_repository": SOURCE_REPOSITORY,
        "source_url": SOURCE_URL,
        "source_commit": source_commit,
        "source_commit_verification": "SOURCE_COMMIT_PINNED; FILE_GIT_BLOB_SHA1_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED",
        "source_path": f"data/{split}{dataset.path.suffix or '.json'}",
        "license": LICENSE_ID,
        "use_restriction": USE_RESTRICTION,
        "dataset_filename": dataset.path.name,
        "dataset_size_bytes": dataset.size_bytes,
        "dataset_file_sha256": dataset.sha256,
        "claim_count": len(dataset.claims),
        "data_quality_warning_count": len(dataset.data_quality_warnings),
        "data_quality_warnings": list(dataset.data_quality_warnings),
        "created_at_utc": _utc_now(),
        "dataset_storage": "EXTERNAL_TO_GIT",
    }


def validate_manifest(
    dataset: Dataset,
    manifest_path: str | Path,
    *,
    accept_noncommercial: bool,
) -> dict[str, Any]:
    if not accept_noncommercial:
        raise AVeriTeCError(
            "BLOCKED: explicit acceptance of the CC BY-NC 4.0 non-commercial restriction is required"
        )
    manifest = strict_json_load(manifest_path, max_bytes=1024 * 1024)
    if not isinstance(manifest, dict):
        raise AVeriTeCError("dataset manifest root must be an object")
    required = {
        "schema_id": "AXIOMPRIME-AVERITEC-DATASET-MANIFEST",
        "schema_version": "1.0.0",
        "dataset_id": DATASET_ID,
        "source_repository": SOURCE_REPOSITORY,
        "source_url": SOURCE_URL,
        "source_commit_verification": "SOURCE_COMMIT_PINNED; FILE_GIT_BLOB_SHA1_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED",
        "license": LICENSE_ID,
        "use_restriction": USE_RESTRICTION,
        "dataset_storage": "EXTERNAL_TO_GIT",
    }
    for key, expected in required.items():
        if manifest.get(key) != expected:
            raise AVeriTeCError(f"manifest field {key!r} must equal {expected!r}")
    if manifest.get("split") not in {"train", "dev", "test"}:
        raise AVeriTeCError("manifest split must be train, dev, or test")
    if manifest.get("source_path") != f"data/{manifest['split']}{dataset.path.suffix or '.json'}":
        raise AVeriTeCError("manifest source_path does not match the declared split")
    if (
        not isinstance(manifest.get("dataset_release"), str)
        or not manifest["dataset_release"].strip()
    ):
        raise AVeriTeCError("manifest dataset_release is missing")
    if (
        not isinstance(manifest.get("source_commit"), str)
        or not _GIT_SHA_RE.fullmatch(manifest["source_commit"])
    ):
        raise AVeriTeCError("manifest source_commit must be a full Git commit SHA")
    expected_hash = manifest.get("dataset_file_sha256")
    if not isinstance(expected_hash, str) or not _SHA256_RE.fullmatch(expected_hash):
        raise AVeriTeCError(
            "manifest dataset_file_sha256 must be a lowercase SHA-256 digest"
        )
    if expected_hash != dataset.sha256:
        raise AVeriTeCError("dataset SHA-256 does not match the manifest")
    if manifest.get("dataset_size_bytes") != dataset.size_bytes:
        raise AVeriTeCError("dataset byte size does not match the manifest")
    if manifest.get("claim_count") != len(dataset.claims):
        raise AVeriTeCError("dataset claim count does not match the manifest")
    if manifest.get("data_quality_warning_count") != len(dataset.data_quality_warnings):
        raise AVeriTeCError("dataset data-quality warning count does not match the manifest")
    if manifest.get("data_quality_warnings") != list(dataset.data_quality_warnings):
        raise AVeriTeCError("dataset data-quality warnings do not match the manifest")
    if manifest.get("dataset_filename") != dataset.path.name:
        raise AVeriTeCError("dataset filename does not match the manifest")
    return manifest


def _valid_http_url(value: Any) -> bool:
    """Accept syntactically valid HTTPS URLs with public host addresses only.

    This is structural validation: it does not resolve DNS or fetch links.
    """
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = urlsplit(value.strip())
        if parsed.scheme != "https" or not parsed.hostname:
            return False
        if parsed.username is not None or parsed.password is not None:
            return False
        _ = parsed.port
        host = parsed.hostname.rstrip(".").casefold()
        if not host or host == "localhost" or host.endswith(
            (".localhost", ".local", ".internal", ".test")
        ):
            return False
        try:
            address = ipaddress.ip_address(host)
        except ValueError:
            try:
                ascii_host = host.encode("idna").decode("ascii")
            except UnicodeError:
                return False
            if "." not in ascii_host:
                return False
            labels = ascii_host.split(".")
            label_pattern = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
            if any(not label_pattern.fullmatch(label) for label in labels):
                return False
            if labels[-1].isdecimal():
                return False
        else:
            if not address.is_global:
                return False
        return True
    except ValueError:
        return False


def evidence_structure_status(prediction: dict[str, Any]) -> tuple[bool, str]:
    evidence = prediction.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        return False, "MISSING_EVIDENCE"
    if len(evidence) > MAX_EVIDENCE_ITEMS:
        return False, "TOO_MANY_EVIDENCE_ITEMS"
    for index, item in enumerate(evidence):
        if not isinstance(item, dict):
            return False, f"EVIDENCE_ITEM_{index}_NOT_OBJECT"
        if not isinstance(item.get("question"), str) or not item["question"].strip():
            return False, f"EVIDENCE_ITEM_{index}_QUESTION_MISSING"
        if not isinstance(item.get("answer"), str) or not item["answer"].strip():
            return False, f"EVIDENCE_ITEM_{index}_ANSWER_MISSING"
        if not _valid_http_url(item.get("url")):
            return False, f"EVIDENCE_ITEM_{index}_URL_INVALID"
    return True, "STRUCTURALLY_COMPLETE_NOT_SEMANTICALLY_ASSESSED"


def load_predictions(
    path: str | Path, dataset: Dataset
) -> tuple[list[dict[str, Any]], str]:
    source = Path(path)
    document, prediction_hash, _ = _read_json_artifact(
        source, max_bytes=MAX_PREDICTIONS_BYTES
    )
    if not isinstance(document, list) or not document:
        raise AVeriTeCError("predictions must be a non-empty JSON array")
    if len(document) != len(dataset.claims):
        raise AVeriTeCError(
            f"prediction count {len(document)} does not match reference count {len(dataset.claims)}"
        )
    normalized: list[dict[str, Any]] = []
    for index, item in enumerate(document):
        if not isinstance(item, dict):
            raise AVeriTeCError(f"prediction at index {index} must be an object")
        reference_has_id = "claim_id" in dataset.claims[index]
        prediction_id = item.get("claim_id")
        if reference_has_id and prediction_id is None:
            raise AVeriTeCError(
                f"prediction at index {index} is missing required claim_id"
            )
        if prediction_id is not None and str(prediction_id) != dataset.claim_ids[index]:
            raise AVeriTeCError(f"prediction claim_id mismatch at index {index}")
        label_value = item.get("pred_label", item.get("label"))
        normalized.append({**item, "pred_label": canonical_label(label_value)})
    return normalized, prediction_hash


def evaluate(
    dataset: Dataset,
    predictions: list[dict[str, Any]],
    predictions_sha256: str,
    manifest: dict[str, Any],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    confusion = {gold: {pred: 0 for pred in LABELS} for gold in LABELS}
    correct = 0
    evidence_structural = 0
    joint = 0
    rows: list[dict[str, Any]] = []
    for index, (reference, prediction) in enumerate(
        zip(dataset.claims, predictions, strict=True)
    ):
        claim_text = reference.get("claim")
        if not isinstance(claim_text, str) or not claim_text.strip():
            raise AVeriTeCError(f"cannot score blank claim {dataset.claim_ids[index]}")
        gold = canonical_label(reference["label"])
        predicted = canonical_label(prediction["pred_label"])
        label_ok = gold == predicted
        evidence_ok, evidence_status = evidence_structure_status(prediction)
        correct += int(label_ok)
        evidence_structural += int(evidence_ok)
        joint += int(label_ok and evidence_ok)
        confusion[gold][predicted] += 1
        evidence = (
            prediction.get("evidence")
            if isinstance(prediction.get("evidence"), list)
            else []
        )
        evidence_urls = [
            item.get("url", "") for item in evidence if isinstance(item, dict)
        ]
        rows.append({
            "claim_index": index,
            "claim_id": dataset.claim_ids[index],
            "claim": reference["claim"],
            "reference_label": gold,
            "predicted_label": predicted,
            "label_correct": label_ok,
            "evidence_structure": evidence_status,
            "evidence_urls": " | ".join(str(url) for url in evidence_urls),
            "evidence_json": json.dumps(
                evidence, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            ),
        })
    total = len(dataset.claims)
    report = {
        "schema_id": "AXIOMPRIME-AVERITEC-EVALUATION-RECEIPT",
        "schema_version": "1.0.0",
        "status": "EVALUATION_COMPLETE_STRUCTURAL_EVIDENCE_ONLY",
        "created_at_utc": _utc_now(),
        "dataset": {
            "dataset_id": DATASET_ID,
            "dataset_release": manifest["dataset_release"],
            "split": manifest["split"],
            "source_repository": manifest["source_repository"],
            "source_commit": manifest["source_commit"],
            "source_commit_verification": manifest["source_commit_verification"],
            "license": manifest["license"],
            "use_restriction": manifest["use_restriction"],
            "sha256": dataset.sha256,
            "size_bytes": dataset.size_bytes,
            "claim_count": total,
        },
        "alignment": (
            "CLAIM_ID"
            if all("claim_id" in claim for claim in dataset.claims)
            else "POSITIONAL_ORDER"
        ),
        "predictions": {"sha256": predictions_sha256, "count": len(predictions)},
        "metrics": {
            "label_correct": correct,
            "label_accuracy": correct / total,
            "evidence_structurally_complete": evidence_structural,
            "evidence_structural_coverage": evidence_structural / total,
            "joint_label_correct_and_evidence_structurally_complete": joint,
            "joint_structural_rate": joint / total,
            "confusion_matrix_reference_rows_prediction_columns": confusion,
        },
        "evidence_semantic_adequacy": "NOT_ASSESSED",
        "official_averitec_score": "NOT_CALCULATED",
        "limits": [
            "Structural evidence checks do not establish relevance, authenticity, temporal validity, sufficiency, or semantic adequacy.",
            "The joint_structural_rate is an internal diagnostic, not the official AVeriTeC score.",
            "No claim-verdict reasoning is performed by this adapter.",
            "No external model or network retrieval is invoked.",
        ],
    }
    return report, rows


def write_evaluation(
    output_dir: str | Path,
    report: dict[str, Any],
    rows: Iterable[dict[str, Any]],
) -> tuple[Path, Path]:
    """Publish receipt and review CSV together through one directory rename."""
    target = Path(output_dir)
    if os.path.lexists(target):
        raise AVeriTeCError(
            f"refusing to write into an existing output directory: {target}"
        )
    parent = target.parent
    parent.mkdir(parents=True, exist_ok=True)
    lock_path = parent / f".{target.name}.publish.lock"
    try:
        lock_fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise AVeriTeCError(
            f"evaluation output publication is already locked: {lock_path}"
        ) from exc

    stage: Path | None = None
    try:
        if os.path.lexists(target):
            raise AVeriTeCError(
                f"refusing to write into an existing output directory: {target}"
            )
        stage = Path(tempfile.mkdtemp(prefix=f".{target.name}.stage-", dir=str(parent)))
        staged_report = stage / "averitec_evaluation_receipt.json"
        staged_review = stage / "averitec_human_evidence_review.csv"
        with staged_report.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(
                report, handle, ensure_ascii=False, sort_keys=True, indent=2,
                allow_nan=False
            )
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        with staged_review.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=[
                    "claim_index", "claim_id", "claim", "reference_label",
                    "predicted_label", "label_correct", "evidence_structure",
                    "evidence_urls", "evidence_json",
                ],
                extrasaction="raise",
            )
            writer.writeheader()
            writer.writerows(rows)
            stream.flush()
            os.fsync(stream.fileno())
        if os.path.lexists(target):
            raise AVeriTeCError(
                f"refusing to write into an existing output directory: {target}"
            )
        os.rename(stage, target)
        stage = None
    except Exception:
        if stage is not None:
            shutil.rmtree(stage, ignore_errors=True)
        raise
    finally:
        os.close(lock_fd)
        lock_path.unlink(missing_ok=True)
    return (
        target / "averitec_evaluation_receipt.json",
        target / "averitec_human_evidence_review.csv",
    )


# ---------------------------------------------------------------------------
# FORMAT COMPATIBILITY LAYER — AVeriTeC 2023 JSON and FEVER 2025 JSONL
# The original functions above are retained for traceability; these final
# definitions harden the public API used by the CLI.
# ---------------------------------------------------------------------------

_LABEL_LOOKUP.update({
    "not enough info": "Not Enough Evidence",
    "not enough evidence": "Not Enough Evidence",
    "conflicting evidence/cherry-picking": "Conflicting Evidence/Cherrypicking",
    "conflicting evidence/cherry picking": "Conflicting Evidence/Cherrypicking",
})


def _load_json_or_jsonl(path: str | Path, *, max_bytes: int) -> tuple[Any, str, int]:
    file_path = Path(path)
    try:
        raw = file_path.read_bytes()
    except OSError as exc:
        raise AVeriTeCError(f"cannot read input file: {file_path}") from exc
    if not raw:
        raise AVeriTeCError(f"input file is empty: {file_path}")
    if len(raw) > max_bytes:
        raise AVeriTeCError(
            f"input exceeds size limit ({len(raw)} > {max_bytes} bytes)"
        )
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise AVeriTeCError(f"input is not strict UTF-8: {file_path}") from exc

    def parse_one(value: str, line_number: int | None = None) -> Any:
        try:
            return json.loads(
                value,
                object_pairs_hook=_unique_object,
                parse_constant=_reject_constant,
            )
        except (json.JSONDecodeError, AVeriTeCError) as exc:
            where = f" at line {line_number}" if line_number is not None else ""
            raise AVeriTeCError(
                f"invalid strict JSON{where} in {file_path}: {exc}"
            ) from exc

    try:
        document = parse_one(text)
    except AVeriTeCError as whole_error:
        records = []
        for line_number, line in enumerate(text.splitlines(), start=1):
            if not line.strip():
                continue
            records.append(parse_one(line, line_number))
        if not records:
            raise whole_error
        if not all(isinstance(record, dict) for record in records):
            raise AVeriTeCError("JSONL input must contain one JSON object per non-empty line")
        document = records

    if isinstance(document, dict) and "claim" in document:
        document = [document]
    return document, hashlib.sha256(raw).hexdigest(), len(raw)


def load_dataset(path: str | Path) -> Dataset:
    source = Path(path)
    document, content_hash, content_size = _load_json_or_jsonl(
        source, max_bytes=MAX_DATASET_BYTES
    )
    raw_claims = _extract_claims(document)
    id_presence = ["claim_id" in item for item in raw_claims]
    if any(id_presence) and not all(id_presence):
        raise AVeriTeCError(
            "dataset must either provide claim_id for every claim or omit it for every claim"
        )
    label_presence = [
        "label" in item and item.get("label") not in (None, "")
        for item in raw_claims
    ]
    if any(label_presence) and not all(label_presence):
        raise AVeriTeCError(
            "dataset must either provide labels for every claim or omit labels for every claim"
        )

    claims: list[dict[str, Any]] = []
    claim_ids: list[str] = []
    data_quality_warnings: list[str] = []
    for index, item in enumerate(raw_claims):
        claim_text = item.get("claim")
        if not isinstance(claim_text, str):
            raise AVeriTeCError(f"claim at index {index}: claim text must be a string")
        if not claim_text.strip():
            data_quality_warnings.append(f"BLANK_CLAIM_TEXT:claim_index={index}")
        if label_presence[index]:
            canonical_label(item.get("label"))

        questions = item.get("questions", [])
        if questions is None:
            questions = []
        if not isinstance(questions, list):
            raise AVeriTeCError(f"claim at index {index}: questions must be an array")
        if len(questions) > MAX_QUESTIONS_PER_CLAIM:
            raise AVeriTeCError(f"claim at index {index}: too many questions")
        for question_index, question in enumerate(questions):
            if not isinstance(question, dict):
                raise AVeriTeCError(
                    f"claim at index {index}: question {question_index} must be an object"
                )
            question_text = question.get("question")
            if not isinstance(question_text, str):
                raise AVeriTeCError(
                    f"claim at index {index}: question {question_index} text must be a string"
                )
            if not question_text.strip():
                data_quality_warnings.append(
                    f"BLANK_QUESTION_TEXT:claim_index={index}:question_index={question_index}"
                )
            answers = question.get("answers", [])
            if answers is None:
                answers = []
            if isinstance(answers, dict):
                answers = [answers]
            if not isinstance(answers, list):
                raise AVeriTeCError(
                    f"claim at index {index}: question {question_index} answers must be an array"
                )
            for answer_index, answer in enumerate(answers):
                if isinstance(answer, str):
                    if not answer.strip():
                        raise AVeriTeCError(
                            f"claim at index {index}: question {question_index} answer {answer_index} is empty"
                        )
                elif isinstance(answer, dict):
                    answer_text = answer.get("answer")
                    if not isinstance(answer_text, str) or not answer_text.strip():
                        raise AVeriTeCError(
                            f"claim at index {index}: question {question_index} answer {answer_index} has no answer text"
                        )
                else:
                    raise AVeriTeCError(
                        f"claim at index {index}: question {question_index} answer {answer_index} must be text or an object"
                    )

        if "claim_id" in item:
            claim_id = item["claim_id"]
            if (
                not isinstance(claim_id, (str, int))
                or isinstance(claim_id, bool)
                or not str(claim_id).strip()
            ):
                raise AVeriTeCError(
                    f"claim at index {index}: claim_id must be a non-empty string or integer"
                )
        else:
            claim_id = str(index)
        claim_id = str(claim_id)
        if claim_id in claim_ids:
            raise AVeriTeCError(f"duplicate claim_id: {claim_id!r}")
        claim_ids.append(claim_id)
        claims.append(item)

    return Dataset(
        source,
        content_hash,
        content_size,
        tuple(claims),
        tuple(claim_ids),
        tuple(data_quality_warnings),
    )


def load_predictions(
    path: str | Path, dataset: Dataset
) -> tuple[list[dict[str, Any]], str]:
    source = Path(path)
    document, prediction_hash, _ = _load_json_or_jsonl(
        source, max_bytes=MAX_PREDICTIONS_BYTES
    )
    if isinstance(document, dict):
        candidates = document.get("predictions")
        if isinstance(candidates, list):
            document = candidates
        elif "claim" in document:
            document = [document]
    if not isinstance(document, list) or not document:
        raise AVeriTeCError("predictions must be a non-empty JSON array or JSONL file")
    if len(document) != len(dataset.claims):
        raise AVeriTeCError(
            f"prediction count {len(document)} does not match reference count {len(dataset.claims)}"
        )

    normalized: list[dict[str, Any]] = []
    for index, item in enumerate(document):
        if not isinstance(item, dict):
            raise AVeriTeCError(f"prediction at index {index} must be an object")
        reference = dataset.claims[index]
        reference_has_id = "claim_id" in reference
        prediction_id = item.get("claim_id")
        if reference_has_id and prediction_id is None:
            raise AVeriTeCError(
                f"prediction at index {index} is missing required claim_id"
            )
        if prediction_id is not None and str(prediction_id) != dataset.claim_ids[index]:
            raise AVeriTeCError(f"prediction claim_id mismatch at index {index}")
        prediction_claim = item.get("claim")
        if prediction_claim is not None and prediction_claim != reference["claim"]:
            raise AVeriTeCError(f"prediction claim text mismatch at index {index}")
        label_value = item.get("pred_label", item.get("label"))
        normalized.append({**item, "pred_label": canonical_label(label_value)})
    return normalized, prediction_hash


def evidence_structure_status(prediction: dict[str, Any]) -> tuple[bool, str]:
    evidence = prediction.get("evidence")
    if isinstance(evidence, list):
        if not evidence:
            return False, "MISSING_EVIDENCE"
        if len(evidence) > MAX_EVIDENCE_ITEMS:
            return False, "TOO_MANY_EVIDENCE_ITEMS"
        task_2025 = "claim_id" in prediction
        for index, item in enumerate(evidence):
            if not isinstance(item, dict):
                return False, f"EVIDENCE_ITEM_{index}_NOT_OBJECT"
            question = item.get("question")
            answer = item.get("answer")
            if question is not None and (
                not isinstance(question, str) or not question.strip()
            ):
                return False, f"EVIDENCE_ITEM_{index}_QUESTION_INVALID"
            if not isinstance(answer, str) or not answer.strip():
                return False, f"EVIDENCE_ITEM_{index}_ANSWER_MISSING"
            if not _valid_http_url(item.get("url")):
                return False, f"EVIDENCE_ITEM_{index}_URL_INVALID"
            if task_2025 and (
                not isinstance(item.get("scraped_text"), str)
                or not item["scraped_text"].strip()
            ):
                return False, f"EVIDENCE_ITEM_{index}_SCRAPED_TEXT_MISSING"
        return True, (
            "FEVER_2025_SUBMISSION_STRUCTURE_COMPLETE_NOT_SEMANTICALLY_ASSESSED"
            if task_2025
            else "STRUCTURALLY_COMPLETE_NOT_SEMANTICALLY_ASSESSED"
        )

    questions = prediction.get("questions")
    if isinstance(questions, list) and questions:
        if len(questions) > MAX_QUESTIONS_PER_CLAIM:
            return False, "TOO_MANY_QUESTIONS"
        evidence_count = 0
        for question_index, question in enumerate(questions):
            if not isinstance(question, dict):
                return False, f"QUESTION_{question_index}_NOT_OBJECT"
            question_text = question.get("question")
            if not isinstance(question_text, str) or not question_text.strip():
                return False, f"QUESTION_{question_index}_TEXT_MISSING"
            answers = question.get("answers", [])
            if isinstance(answers, dict):
                answers = [answers]
            if not isinstance(answers, list):
                return False, f"QUESTION_{question_index}_ANSWERS_INVALID"
            for answer_index, answer in enumerate(answers):
                if isinstance(answer, str):
                    answer_text = answer
                    answer_url = None
                    cached_url = None
                elif isinstance(answer, dict):
                    answer_text = answer.get("answer")
                    answer_url = answer.get("source_url")
                    cached_url = answer.get("cached_source_url")
                else:
                    return False, f"QUESTION_{question_index}_ANSWER_{answer_index}_INVALID"
                if not isinstance(answer_text, str) or not answer_text.strip():
                    return False, f"QUESTION_{question_index}_ANSWER_{answer_index}_TEXT_MISSING"
                if not (_valid_http_url(answer_url) or _valid_http_url(cached_url)):
                    return False, f"QUESTION_{question_index}_ANSWER_{answer_index}_URL_MISSING_OR_INVALID"
                evidence_count += 1
        if evidence_count == 0:
            return False, "NO_QUESTION_ANSWER_EVIDENCE"
        return True, "AVeriteC_2023_QA_STRUCTURE_COMPLETE_NOT_SEMANTICALLY_ASSESSED"

    string_evidence = prediction.get("string_evidence")
    if isinstance(string_evidence, list) and string_evidence:
        if all(isinstance(value, str) and value.strip() for value in string_evidence):
            return True, "TEXT_ONLY_EVIDENCE_NOT_URL_VERIFIED"
        return False, "STRING_EVIDENCE_INVALID"

    return False, "MISSING_EVIDENCE"


def write_fever2025_submission(
    dataset: Dataset,
    predictions: list[dict[str, Any]],
    output_path: str | Path,
) -> Path:
    """Write the FEVER 2025 competition CSV projection.

    The competition's public submission contract is exactly id,claim,evi,label.
    The evi field uses question<TAB><TAB><LF>answer pairs, separated by
    <TAB><TAB><LF><LF>, as consumed by the published competition metric.
    Full URL/scraped_text evidence remains in the source prediction artifact;
    this CSV projection is not a replacement for that provenance record.
    """
    target = Path(output_path)
    if target.exists():
        raise AVeriTeCError(f"refusing to overwrite existing submission file: {target}")
    if len(predictions) != len(dataset.claims):
        raise AVeriTeCError("submission prediction count does not match dataset count")
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.name + ".tmp")
    if temporary.exists():
        raise AVeriTeCError(f"refusing to overwrite temporary submission file: {temporary}")

    try:
        with temporary.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=["id", "claim", "evi", "label"],
                extrasaction="raise",
                lineterminator="\n",
            )
            writer.writeheader()
            for index, (reference, prediction) in enumerate(
                zip(dataset.claims, predictions, strict=True)
            ):
                if not isinstance(prediction, dict):
                    raise AVeriTeCError(f"prediction at index {index} must be an object")
                claim_id = prediction.get("claim_id", dataset.claim_ids[index])
                if str(claim_id) != dataset.claim_ids[index]:
                    raise AVeriTeCError(f"submission claim_id mismatch at index {index}")
                if not isinstance(reference.get("claim"), str) or not reference["claim"].strip():
                    raise AVeriTeCError(
                        f"cannot export blank claim {dataset.claim_ids[index]}"
                    )
                claim_text = prediction.get("claim", reference["claim"])
                if claim_text != reference["claim"]:
                    raise AVeriTeCError(f"submission claim text mismatch at index {index}")
                label = canonical_label(
                    prediction.get("pred_label", prediction.get("label"))
                )

                pairs: list[str] = []
                evidence = prediction.get("evidence")
                if isinstance(evidence, list):
                    for evidence_index, item in enumerate(evidence):
                        if not isinstance(item, dict):
                            raise AVeriTeCError(
                                f"prediction {index} evidence {evidence_index} must be an object"
                            )
                        question = item.get("question")
                        answer = item.get("answer")
                        if not isinstance(question, str) or not question.strip():
                            raise AVeriTeCError(
                                f"prediction {index} evidence {evidence_index} has no question"
                            )
                        if not isinstance(answer, str) or not answer.strip():
                            raise AVeriTeCError(
                                f"prediction {index} evidence {evidence_index} has no answer"
                            )
                        if not _valid_http_url(item.get("url")):
                            raise AVeriTeCError(
                                f"prediction {index} evidence {evidence_index} has no valid URL"
                            )
                        if (
                            not isinstance(item.get("scraped_text"), str)
                            or not item["scraped_text"].strip()
                        ):
                            raise AVeriTeCError(
                                f"prediction {index} evidence {evidence_index} has no scraped_text"
                            )
                        pairs.append(question.strip() + "\t\t\n" + answer.strip())
                else:
                    questions = prediction.get("questions")
                    if not isinstance(questions, list) or not questions:
                        raise AVeriTeCError(
                            f"prediction at index {index} requires evidence or questions"
                        )
                    for question_index, question in enumerate(questions):
                        if not isinstance(question, dict):
                            raise AVeriTeCError(
                                f"prediction {index} question {question_index} must be an object"
                            )
                        question_text = question.get("question")
                        if not isinstance(question_text, str) or not question_text.strip():
                            raise AVeriTeCError(
                                f"prediction {index} question {question_index} has no text"
                            )
                        answers = question.get("answers", [])
                        if isinstance(answers, dict):
                            answers = [answers]
                        if not isinstance(answers, list) or not answers:
                            raise AVeriTeCError(
                                f"prediction {index} question {question_index} has no answers"
                            )
                        for answer in answers:
                            if not isinstance(answer, dict):
                                raise AVeriTeCError(
                                    f"prediction {index} question {question_index} answer must be an object"
                                )
                            answer_text = answer.get("answer")
                            if not isinstance(answer_text, str) or not answer_text.strip():
                                raise AVeriTeCError(
                                    f"prediction {index} question {question_index} has an empty answer"
                                )
                            pairs.append(
                                question_text.strip() + "\t\t\n" + answer_text.strip()
                            )

                if not pairs:
                    raise AVeriTeCError(f"prediction at index {index} contains no QA evidence")
                writer.writerow({
                    "id": claim_id,
                    "claim": reference["claim"],
                    "evi": "\t\t\n\n".join(pairs),
                    "label": label,
                })
        os.replace(temporary, target)
    except Exception:
        try:
            temporary.unlink(missing_ok=True)
        except OSError:
            pass
        raise
    return target


_evaluate_labelled_reference_dataset = evaluate


def evaluate(
    dataset: Dataset,
    predictions: list[dict[str, Any]],
    predictions_hash: str,
    manifest: dict[str, Any],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    split = str(manifest.get("split", "")).strip().casefold()
    split = split.replace("_", "-").replace(" ", "-")
    if split in {"test", "blind", "blind-test", "blindtest"}:
        raise AVeriTeCError(
            "blind/test split is not scoreable; use export-2025 to create a submission, not evaluate to calculate accuracy"
        )
    if not all(
        "label" in claim and claim.get("label") not in (None, "")
        for claim in dataset.claims
    ):
        raise AVeriTeCError(
            "reference dataset is unlabelled; use export-2025 to create a submission, not evaluate to calculate accuracy"
        )
    if any(warning.startswith("BLANK_CLAIM_TEXT:") for warning in dataset.data_quality_warnings):
        raise AVeriTeCError(
            "reference dataset contains a blank claim; evaluation is blocked until the official source record is corrected or excluded by an organiser-approved rule"
        )
    report, rows = _evaluate_labelled_reference_dataset(
        dataset, predictions, predictions_hash, manifest
    )
    report["dataset_quality_warning_count"] = len(dataset.data_quality_warnings)
    report["dataset_quality_warnings"] = list(dataset.data_quality_warnings)
    return report, rows


PRIME_RECORD_FIELDS = (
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
_PRIME_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_PRIME_LINK_REQUIRED = (
    "link_id",
    "source_record_sequence",
    "source_record_hash",
    "target_evidence_receipt_id",
    "source_artifact_hash",
    "link_kind",
    "direction",
    "relationship_semantics",
    "creator_principal",
    "created_at_utc",
    "authenticated_signature",
    "schema_version",
    "registry_version",
    "verification_status",
    "verification_evidence",
    "revocation_state",
)
_PRIME_VERIFICATION_STATES = {"TRUE", "FALSE", "UNKNOWN", "CONFLICT", "NOT_TESTED"}


def validate_prime_record_bundle(
    bundle_path: str | Path,
    dataset: Dataset,
    predictions: list[dict[str, Any]],
) -> dict[str, Any]:
    """Validate a separate MSSV V2.0.0 ten-field record/evidence-link bundle.

    This is structural validation only. It does not recompute the canonical
    record hash, verify signatures, resolve controlled registries, independently
    read source artifacts, or authorize MODE 1/VERIFIED1 promotion.
    """
    bundle_file = Path(bundle_path)
    try:
        before = bundle_file.stat().st_size
        if before <= 0 or before > MAX_PREDICTIONS_BYTES:
            raise AVeriTeCError("PRIME record bundle has an invalid size")
        raw = bundle_file.read_bytes()
        after = bundle_file.stat().st_size
        if len(raw) != before or after != len(raw):
            raise AVeriTeCError("PRIME record bundle changed while being read")
        document = json.loads(
            raw.decode("utf-8", errors="strict"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
            parse_float=Decimal,
        )
    except AVeriTeCError:
        raise
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise AVeriTeCError(f"cannot read strict PRIME record bundle: {bundle_file}") from exc

    if not isinstance(document, dict):
        raise AVeriTeCError("PRIME record bundle root must be an object")
    if document.get("schema_id") != "AXIOMPRIME-PRIME-RECORD-BUNDLE":
        raise AVeriTeCError("unsupported PRIME record bundle schema_id")
    if document.get("schema_version") != "1.0.0":
        raise AVeriTeCError("unsupported PRIME record bundle schema_version")
    if document.get("mssv_version") != "V2.0.0":
        raise AVeriTeCError("PRIME record bundle must identify ratified MSSV V2.0.0")
    records = document.get("records")
    if not isinstance(records, list) or not records:
        raise AVeriTeCError("PRIME record bundle requires a non-empty records array")

    prediction_evidence: dict[str, dict[str, str]] = {}
    prediction_ids: set[str] = set()
    for prediction in predictions:
        if not isinstance(prediction, dict):
            raise AVeriTeCError("prediction collection contains a non-object")
        claim_id = str(prediction.get("claim_id", ""))
        if not claim_id or claim_id in prediction_ids:
            raise AVeriTeCError("predictions require unique claim_id values for PRIME record binding")
        prediction_ids.add(claim_id)
        evidence = prediction.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            raise AVeriTeCError(
                f"prediction {claim_id} requires receipt-bound evidence for PRIME record validation"
            )
        receipt_map: dict[str, str] = {}
        for evidence_index, item in enumerate(evidence):
            if not isinstance(item, dict):
                raise AVeriTeCError(
                    f"prediction {claim_id} evidence {evidence_index} must be an object"
                )
            receipt_id = item.get("evidence_receipt_id")
            artifact_hash = item.get("source_artifact_sha256")
            if not isinstance(receipt_id, str) or not receipt_id.strip():
                raise AVeriTeCError(
                    f"prediction {claim_id} evidence {evidence_index} has no evidence_receipt_id"
                )
            if not isinstance(artifact_hash, str) or not _PRIME_SHA256_RE.fullmatch(artifact_hash):
                raise AVeriTeCError(
                    f"prediction {claim_id} evidence {evidence_index} has invalid source_artifact_sha256"
                )
            if receipt_id in receipt_map:
                raise AVeriTeCError(f"prediction {claim_id} has duplicate evidence receipt IDs")
            receipt_map[receipt_id] = artifact_hash
        prediction_evidence[claim_id] = receipt_map

    dataset_ids = set(dataset.claim_ids)
    if prediction_ids != dataset_ids:
        raise AVeriTeCError("PRIME record validation predictions do not exactly cover dataset claim IDs")

    seen_sequences: set[int] = set()
    seen_link_ids: set[str] = set()
    covered_claims: set[str] = set()
    mode1_count = 0
    record_hashes: set[str] = set()

    for index, entry in enumerate(records):
        if not isinstance(entry, dict):
            raise AVeriTeCError(f"PRIME record entry {index} must be an object")
        record = entry.get("record")
        metadata = entry.get("metadata")
        if not isinstance(record, dict) or not isinstance(metadata, dict):
            raise AVeriTeCError(f"PRIME record entry {index} requires separate record and metadata objects")
        if tuple(record.keys()) != PRIME_RECORD_FIELDS:
            raise AVeriTeCError(
                f"PRIME record entry {index} must contain exactly ten fields in canonical order"
            )

        sequence = record["SEQUENCE"]
        if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence <= 0:
            raise AVeriTeCError(f"PRIME record entry {index} has invalid SEQUENCE")
        if seen_sequences and sequence <= max(seen_sequences):
            raise AVeriTeCError("PRIME SEQUENCE values must be strictly increasing within the bundle")
        mode = record["MODE"]
        if isinstance(mode, bool) or not isinstance(mode, int) or mode not in (0, 1):
            raise AVeriTeCError(f"PRIME record {sequence} has invalid MODE")
        if mode == 1:
            mode1_count += 1
            raise AVeriTeCError(
                f"PRIME record {sequence} is MODE 1; adapter cannot admit reality/promotion without seven-gate verification"
            )

        for field in ("LOCATION", "SOURCE", "RELATION", "TARGET", "RESULT"):
            value = record[field]
            if not isinstance(value, str) or not value.strip():
                raise AVeriTeCError(f"PRIME record {sequence} field {field} must be a non-empty string")

        quantity = record["QUANTITY"]
        if quantity != "NOT_APPLICABLE":
            if isinstance(quantity, bool) or not isinstance(quantity, (int, Decimal)):
                raise AVeriTeCError(
                    f"PRIME record {sequence} QUANTITY must be integer, canonical decimal or NOT_APPLICABLE"
                )
            if isinstance(quantity, Decimal) and not quantity.is_finite():
                raise AVeriTeCError(f"PRIME record {sequence} QUANTITY must be finite")
            quantity_metadata = metadata.get("quantity_metadata")
            if not isinstance(quantity_metadata, dict):
                raise AVeriTeCError(
                    f"PRIME record {sequence} numeric QUANTITY requires external quantity_metadata"
                )
            for key in ("quantity_kind", "unit_id", "policy_version"):
                if not isinstance(quantity_metadata.get(key), str) or not quantity_metadata[key].strip():
                    raise AVeriTeCError(
                        f"PRIME record {sequence} quantity_metadata requires {key}"
                    )

        observation = record["OBSERVATION"]
        if not isinstance(observation, str) or (
            observation != "UNOBSERVED" and not observation.strip()
        ):
            raise AVeriTeCError(
                f"PRIME record {sequence} OBSERVATION must be a value or exact UNOBSERVED sentinel"
            )

        cause = record["CAUSE"]
        if cause != "NONE":
            if isinstance(cause, bool) or not isinstance(cause, int):
                raise AVeriTeCError(f"PRIME record {sequence} CAUSE must be NONE or an earlier SEQUENCE")
            if cause >= sequence or cause not in seen_sequences:
                raise AVeriTeCError(
                    f"PRIME record {sequence} CAUSE must resolve to an earlier record in this bundle"
                )

        claim_id = metadata.get("claim_id")
        if not isinstance(claim_id, str) or claim_id not in dataset_ids:
            raise AVeriTeCError(f"PRIME record {sequence} metadata.claim_id is not in the dataset")
        if claim_id not in prediction_evidence:
            raise AVeriTeCError(f"PRIME record {sequence} has no matching prediction")
        record_hash = metadata.get("record_hash")
        if not isinstance(record_hash, str) or not _PRIME_SHA256_RE.fullmatch(record_hash):
            raise AVeriTeCError(f"PRIME record {sequence} metadata.record_hash must be SHA-256 hex")
        if record_hash in record_hashes:
            raise AVeriTeCError(f"duplicate PRIME record_hash in bundle: {record_hash}")
        if metadata.get("schema_version") != "V2.0.0":
            raise AVeriTeCError(f"PRIME record {sequence} metadata schema_version must be V2.0.0")

        registry_versions = metadata.get("registry_versions")
        if not isinstance(registry_versions, dict):
            raise AVeriTeCError(f"PRIME record {sequence} requires external registry_versions")
        for registry_name in ("location", "relation", "link_kind"):
            version = registry_versions.get(registry_name)
            if not isinstance(version, str) or not version.strip():
                raise AVeriTeCError(
                    f"PRIME record {sequence} registry_versions requires {registry_name}"
                )

        links = metadata.get("evidence_links")
        if not isinstance(links, list) or not links:
            raise AVeriTeCError(f"PRIME record {sequence} requires separate evidence_links")
        receipt_map = prediction_evidence[claim_id]
        for link_index, link in enumerate(links):
            if not isinstance(link, dict):
                raise AVeriTeCError(
                    f"PRIME record {sequence} evidence link {link_index} must be an object"
                )
            missing = [key for key in _PRIME_LINK_REQUIRED if key not in link]
            if missing:
                raise AVeriTeCError(
                    f"PRIME record {sequence} evidence link {link_index} missing fields: {', '.join(missing)}"
                )
            link_id = link["link_id"]
            if not isinstance(link_id, str) or not link_id.strip() or link_id in seen_link_ids:
                raise AVeriTeCError(f"PRIME record {sequence} evidence link has invalid/duplicate link_id")
            seen_link_ids.add(link_id)
            source_sequence = link["source_record_sequence"]
            if isinstance(source_sequence, bool) or not isinstance(source_sequence, int) or source_sequence != sequence:
                raise AVeriTeCError(f"PRIME evidence link {link_id} source sequence mismatch")
            if link["source_record_hash"] != record_hash:
                raise AVeriTeCError(f"PRIME evidence link {link_id} source record hash mismatch")
            receipt_id = link["target_evidence_receipt_id"]
            artifact_hash = link["source_artifact_hash"]
            if not isinstance(receipt_id, str) or receipt_id not in receipt_map:
                raise AVeriTeCError(f"PRIME evidence link {link_id} target receipt is not bound to prediction")
            if not isinstance(artifact_hash, str) or not _PRIME_SHA256_RE.fullmatch(artifact_hash):
                raise AVeriTeCError(f"PRIME evidence link {link_id} source artifact hash is invalid")
            if receipt_map[receipt_id] != artifact_hash:
                raise AVeriTeCError(f"PRIME evidence link {link_id} source artifact hash mismatch")

            for key in (
                "link_kind",
                "direction",
                "relationship_semantics",
                "creator_principal",
                "authenticated_signature",
                "schema_version",
                "registry_version",
                "revocation_state",
            ):
                if not isinstance(link[key], str) or not link[key].strip():
                    raise AVeriTeCError(f"PRIME evidence link {link_id} requires non-empty {key}")
            if not isinstance(link["verification_status"], str) or link["verification_status"] not in _PRIME_VERIFICATION_STATES:
                raise AVeriTeCError(f"PRIME evidence link {link_id} has invalid verification_status")
            if link["schema_version"] != metadata["schema_version"]:
                raise AVeriTeCError(f"PRIME evidence link {link_id} schema_version mismatch")
            if link["registry_version"] != registry_versions["link_kind"]:
                raise AVeriTeCError(f"PRIME evidence link {link_id} registry_version mismatch")
            verification_evidence = link["verification_evidence"]
            if not (
                isinstance(verification_evidence, str) and verification_evidence.strip()
                or isinstance(verification_evidence, (list, dict)) and verification_evidence
            ):
                raise AVeriTeCError(f"PRIME evidence link {link_id} requires verification_evidence")
            if not isinstance(link["created_at_utc"], str):
                raise AVeriTeCError(f"PRIME evidence link {link_id} created_at_utc must be a string")
            try:
                created_at = datetime.fromisoformat(link["created_at_utc"].replace("Z", "+00:00"))
            except ValueError as exc:
                raise AVeriTeCError(
                    f"PRIME evidence link {link_id} created_at_utc is not ISO-8601"
                ) from exc
            if created_at.tzinfo is None or created_at.utcoffset() != timedelta(0):
                raise AVeriTeCError(
                    f"PRIME evidence link {link_id} created_at_utc must be UTC with an explicit timezone"
                )

        seen_sequences.add(sequence)
        covered_claims.add(claim_id)
        record_hashes.add(record_hash)

    missing_claims = sorted(dataset_ids - covered_claims)
    if missing_claims:
        raise AVeriTeCError(
            "PRIME record bundle does not cover every dataset claim_id: " + ", ".join(missing_claims[:10])
        )

    return {
        "status": "PASS_STRUCTURAL_ONLY",
        "record_count": len(records),
        "claim_count": len(covered_claims),
        "mode1_record_count": mode1_count,
        "unique_record_hash_count": len(record_hashes),
        "relation_registry_verification": "NOT_TESTED",
        "link_kind_registry_verification": "NOT_TESTED",
        "record_hash_recomputation": "NOT_TESTED",
        "signature_verification": "NOT_TESTED",
        "source_artifact_independent_readback": "NOT_TESTED",
        "mode1_promotion": "BLOCKED",
        "verified1": "NOT_QUALIFIED",
        "production_qualification": "NOT_QUALIFIED",
    }
