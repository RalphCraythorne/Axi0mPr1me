# FILE ID: 012.19
# CANONICAL PATH: src/axiompr1me/averitec_cli.py
# OWNER: Item 012 — item/012-input-reasoning-workbench
# PURPOSE: CLI for AVeriTeC manifest creation, rights/integrity preflight and offline evaluation.
# STATUS: IMPLEMENTATION CANDIDATE; independent review and repository CI pending.
# AUTHORITY: Item 003.01 MSSV V2.0.0; Items 002.02–002.04; Item 006.07 Stage H.
# SPECIFICATION AUTHORITY: Item003.01 MSSV V2.0.0
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0003; REQ-0014; REQ-0035; REQ-0045; REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-AVERITEC-EVALUATION-ADAPTER — Item012; offline evaluation only; no claim-verdict authority
# IMPLEMENTATION_SCOPE: EVALUATION_ONLY; no production runtime writes, VERIFIED1 promotion, network retrieval or external model calls
# INPUTS/OUTPUTS: External JSON paths and explicit rights acceptance; machine-readable stdout.
# DEPENDENCIES: Python 3.11+ standard library; imports Item 012.18.
# CREATED: 2026-12-29; Africa/Johannesburg.
# TESTS: tests/test_averitec_adapter.py; CLI help smoke PASS; cross-platform NOT_TESTED.
# -----------------------------------------------------------------------------
"""Command-line interface for the offline AVeriTeC evaluation adapter."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .averitec import (
    AVeriTeCError,
    create_manifest,
    discover_repository_root,
    ensure_external_to_repository,
    evaluate,
    load_dataset,
    load_predictions,
    validate_manifest,
    validate_prime_record_bundle,
    write_evaluation,
    write_fever2025_submission,
)

EXIT_OK = 0
EXIT_BLOCKED = 3
EXIT_INVALID = 4


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="axiompr1me-averitec",
        allow_abbrev=False,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    manifest = sub.add_parser("create-manifest", allow_abbrev=False)
    manifest.add_argument("--dataset", required=True)
    manifest.add_argument("--output", required=True)
    manifest.add_argument("--split", required=True, choices=("train", "dev", "test"))
    manifest.add_argument("--dataset-release", required=True)
    manifest.add_argument("--source-commit", required=True)
    manifest.add_argument("--accept-noncommercial-license", action="store_true")

    validate = sub.add_parser("validate", allow_abbrev=False)
    validate.add_argument("--dataset", required=True)
    validate.add_argument("--manifest", required=True)
    validate.add_argument("--accept-noncommercial-license", action="store_true")

    run = sub.add_parser("evaluate", allow_abbrev=False)
    run.add_argument("--dataset", required=True)
    run.add_argument("--manifest", required=True)
    run.add_argument("--predictions", required=True)
    run.add_argument("--output-dir", required=True)
    run.add_argument("--prime-record-bundle")
    run.add_argument("--accept-noncommercial-license", action="store_true")

    export_2025 = sub.add_parser("export-2025", allow_abbrev=False)
    export_2025.add_argument("--dataset", required=True)
    export_2025.add_argument("--manifest", required=True)
    export_2025.add_argument("--predictions", required=True)
    export_2025.add_argument("--output", required=True)
    export_2025.add_argument("--prime-record-bundle")
    export_2025.add_argument("--accept-noncommercial-license", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        args = _parser().parse_args(argv)
        repository_root = discover_repository_root()
        ensure_external_to_repository(args.dataset, repository_root)
        if args.command == "create-manifest":
            ensure_external_to_repository(args.output, repository_root)
        else:
            ensure_external_to_repository(args.manifest, repository_root)
        if args.command in {"evaluate", "export-2025"}:
            ensure_external_to_repository(args.predictions, repository_root)
            if args.prime_record_bundle:
                ensure_external_to_repository(args.prime_record_bundle, repository_root)
        if args.command == "evaluate":
            ensure_external_to_repository(args.output_dir, repository_root)
        if args.command == "export-2025":
            ensure_external_to_repository(args.output, repository_root)
        if args.command == "create-manifest" and not args.accept_noncommercial_license:
            raise AVeriTeCError(
                "BLOCKED: explicit acceptance of the CC BY-NC 4.0 non-commercial restriction is required"
            )
        dataset = load_dataset(args.dataset)
        if args.command == "create-manifest":
            manifest = create_manifest(
                dataset,
                split=args.split,
                dataset_release=args.dataset_release,
                source_commit=args.source_commit,
            )
            output = Path(args.output)
            if output.exists():
                raise AVeriTeCError(
                    f"refusing to overwrite existing manifest: {output}"
                )
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(
                json.dumps(manifest, sort_keys=True, indent=2) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            print(json.dumps({
                "status": "MANIFEST_CREATED",
                "manifest": str(output),
                "dataset_sha256": dataset.sha256,
                "data_quality_warning_count": len(dataset.data_quality_warnings),
                "data_quality_warnings": list(dataset.data_quality_warnings),
            }, sort_keys=True))
            return EXIT_OK

        manifest = validate_manifest(
            dataset,
            args.manifest,
            accept_noncommercial=args.accept_noncommercial_license,
        )
        if args.command == "validate":
            print(json.dumps({
                "status": "PASS_DATASET_INTEGRITY_AND_RIGHTS_METADATA",
                "dataset_sha256": dataset.sha256,
                "claim_count": len(dataset.claims),
                "data_quality_warning_count": len(dataset.data_quality_warnings),
                "data_quality_warnings": list(dataset.data_quality_warnings),
                "split": manifest["split"],
                "license": manifest["license"],
                "evidence_semantics": "NOT_ASSESSED",
            }, sort_keys=True))
            return EXIT_OK

        predictions, predictions_hash = load_predictions(args.predictions, dataset)
        prime_record_report = {
            "status": "NOT_SUPPLIED",
            "mode1_promotion": "BLOCKED",
            "verified1": "NOT_QUALIFIED",
        }
        if args.prime_record_bundle:
            prime_record_report = validate_prime_record_bundle(
                args.prime_record_bundle, dataset, predictions
            )
        if args.command == "export-2025":
            output = write_fever2025_submission(dataset, predictions, args.output)
            print(json.dumps({
                "status": "FEVER_2025_SUBMISSION_CSV_CREATED",
                "output": str(output),
                "dataset_sha256": dataset.sha256,
                "predictions_sha256": predictions_hash,
                "rows": len(predictions),
                "columns": ["id", "claim", "evi", "label"],
                "official_ev2r_score": "NOT_CALCULATED",
                "prime_record_bundle": prime_record_report,
            }, sort_keys=True))
            return EXIT_OK
        report, rows = evaluate(dataset, predictions, predictions_hash, manifest)
        report["prime_record_bundle"] = prime_record_report
        report_path, review_path = write_evaluation(args.output_dir, report, rows)
        print(json.dumps({
            "status": report["status"],
            "receipt": str(report_path),
            "human_review": str(review_path),
            "label_accuracy": report["metrics"]["label_accuracy"],
            "evidence_structural_coverage": report["metrics"]["evidence_structural_coverage"],
            "evidence_semantic_adequacy": "NOT_ASSESSED",
            "prime_record_bundle_status": prime_record_report["status"],
            "verified1": "NOT_QUALIFIED",
        }, sort_keys=True))
        return EXIT_OK
    except AVeriTeCError as exc:
        message = str(exc)
        print(
            f"BLOCKED: {message}" if message.startswith("BLOCKED:") else f"INVALID: {message}",
            file=sys.stderr,
        )
        return EXIT_BLOCKED if message.startswith("BLOCKED:") else EXIT_INVALID
    except OSError as exc:
        print(f"IO_ERROR: {exc}", file=sys.stderr)
        return EXIT_INVALID


if __name__ == "__main__":
    raise SystemExit(main())
