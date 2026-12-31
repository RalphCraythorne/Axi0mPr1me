# FILE ID: 009.33
# CANONICAL PATH: tests/test_averitec_adapter.py
# OWNER: Item 009 — item/009-semantic-tester
# PURPOSE: Unit and negative tests for Item 012 AVeriTeC evaluation adapter.
# STATUS: IMPLEMENTATION CANDIDATE; independent review and repository CI pending.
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
# INPUTS/OUTPUTS: Synthetic temporary JSON fixtures; no real dataset or network access.
# DEPENDENCIES: Python 3.11+ standard library unittest.
# CREATED: 2026-12-29; Africa/Johannesburg.
# TESTS: 50 synthetic tests; exact-head Windows CI pending for current source pin. Ubuntu: NOT_SUPPORTED by owner decision, not tested.
# -----------------------------------------------------------------------------
from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from axiompr1me.averitec_cli import main as averitec_cli_main

from axiompr1me.averitec import (
    AVeriTeCError,
    create_manifest,
    evaluate,
    ensure_external_to_repository,
    evidence_structure_status,
    load_dataset,
    load_predictions,
    validate_manifest,
    validate_prime_record_bundle,
    write_evaluation,
    write_fever2025_submission,
)

SOURCE_COMMIT = "7c62d1ec8df3fb560d6efe2b85fa191135636f81"


class AVeriTeCAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.dataset_path = self.root / "dev.json"
        self.dataset_path.write_text(json.dumps([
            {"claim": "Claim A", "label": "Supported", "questions": []},
            {"claim": "Claim B", "label": "Refuted", "questions": []},
        ]), encoding="utf-8")
        self.dataset = load_dataset(self.dataset_path)
        self.manifest_path = self.root / "manifest.json"
        self.manifest = create_manifest(
            self.dataset,
            split="dev",
            dataset_release="test-fixture-1",
            source_commit=SOURCE_COMMIT,
        )
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")


    def _prime_record_bundle_fixture(self):
        predictions_path = self.root / "prime-record-predictions.json"
        prediction_rows = []
        records = []
        for index, claim in enumerate(self.dataset.claims):
            claim_id = self.dataset.claim_ids[index]
            receipt_id = f"receipt-{claim_id}"
            artifact_hash = (("b" if index == 0 else "d") * 64)
            prediction_rows.append({
                "claim_id": claim_id,
                "claim": claim["claim"],
                "pred_label": claim["label"],
                "evidence": [{
                    "question": "What source supports this?",
                    "answer": "A synthetic source answer.",
                    "url": "https://example.org/source",
                    "scraped_text": "Synthetic source page text.",
                    "evidence_receipt_id": receipt_id,
                    "source_artifact_sha256": artifact_hash,
                }],
            })
            sequence = index + 1
            record_hash = ("a" if index == 0 else "c") * 64
            record = {
                "SEQUENCE": sequence,
                "LOCATION": "UNRESOLVED",
                "MODE": 0,
                "SOURCE": f"Subject {index}",
                "RELATION": "RELATION_CANDIDATE",
                "TARGET": f"Target {index}",
                "QUANTITY": "NOT_APPLICABLE",
                "RESULT": f"Candidate result {index}",
                "OBSERVATION": "UNOBSERVED",
                "CAUSE": "NONE" if index == 0 else 1,
            }
            link = {
                "link_id": f"link-{claim_id}",
                "source_record_sequence": sequence,
                "source_record_hash": record_hash,
                "target_evidence_receipt_id": receipt_id,
                "source_artifact_hash": artifact_hash,
                "link_kind": "EVIDENCE",
                "direction": "RECORD_TO_EVIDENCE",
                "relationship_semantics": "SUPPORTS",
                "creator_principal": "synthetic-test-owner",
                "created_at_utc": "2026-12-29T00:00:00Z",
                "authenticated_signature": "synthetic-placeholder-not-verified",
                "schema_version": "V2.0.0",
                "registry_version": "link-reg-v1",
                "verification_status": "NOT_TESTED",
                "verification_evidence": "synthetic fixture only",
                "revocation_state": "ACTIVE",
            }
            metadata = {
                "claim_id": claim_id,
                "record_hash": record_hash,
                "schema_version": "V2.0.0",
                "registry_versions": {
                    "location": "location-reg-v1",
                    "relation": "relation-reg-v1",
                    "link_kind": "link-reg-v1",
                },
                "evidence_links": [link],
            }
            records.append({"record": record, "metadata": metadata})
        predictions_path.write_text(json.dumps(prediction_rows), encoding="utf-8")
        predictions, _ = load_predictions(predictions_path, self.dataset)
        bundle_path = self.root / "prime-record-bundle.json"
        bundle = {
            "schema_id": "AXIOMPRIME-PRIME-RECORD-BUNDLE",
            "schema_version": "1.0.0",
            "mssv_version": "V2.0.0",
            "records": records,
        }
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        return bundle_path, bundle, predictions

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_dataset_and_manifest(self):
        checked = validate_manifest(
            self.dataset, self.manifest_path, accept_noncommercial=True
        )
        self.assertEqual(checked["split"], "dev")
        self.assertEqual(len(self.dataset.claims), 2)

    def test_manifest_records_pinned_blob_without_claiming_commit_signature(self):
        self.assertEqual(
            self.manifest["source_commit_verification"],
            "SOURCE_COMMIT_PINNED; FILE_GIT_BLOB_SHA1_VERIFIED; COMMIT_SIGNATURE_NOT_VERIFIED",
        )

    def test_rights_acceptance_is_mandatory(self):
        with self.assertRaisesRegex(AVeriTeCError, "explicit acceptance"):
            validate_manifest(
                self.dataset, self.manifest_path, accept_noncommercial=False
            )

    def test_external_path_guard_rejects_repository_paths(self):
        with self.assertRaisesRegex(AVeriTeCError, "outside the Git repository"):
            ensure_external_to_repository(self.root / "inside.json", self.root)
        external = self.root.parent / "external-dataset.json"
        self.assertEqual(
            ensure_external_to_repository(external, self.root), external.resolve()
        )

    def test_manifest_hash_mismatch_fails(self):
        altered = dict(self.manifest, dataset_file_sha256="0" * 64)
        self.manifest_path.write_text(json.dumps(altered), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "SHA-256"):
            validate_manifest(
                self.dataset, self.manifest_path, accept_noncommercial=True
            )

    def test_manifest_rejects_wrong_license(self):
        altered = dict(self.manifest, license="CC-BY-4.0")
        self.manifest_path.write_text(json.dumps(altered), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "license"):
            validate_manifest(
                self.dataset, self.manifest_path, accept_noncommercial=True
            )

    def test_manifest_requires_full_commit_sha(self):
        with self.assertRaisesRegex(AVeriTeCError, "40-character"):
            create_manifest(
                self.dataset,
                split="dev",
                dataset_release="x",
                source_commit="abc",
            )

    def test_manifest_binds_source_path_to_split(self):
        altered = dict(self.manifest, source_path="data/test.json")
        self.manifest_path.write_text(json.dumps(altered), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "source_path"):
            validate_manifest(
                self.dataset, self.manifest_path, accept_noncommercial=True
            )

    def test_duplicate_json_keys_rejected(self):
        self.dataset_path.write_text(
            '[{"claim":"A","claim":"B","label":"Supported"}]', encoding="utf-8"
        )
        with self.assertRaisesRegex(AVeriTeCError, "duplicate JSON object key"):
            load_dataset(self.dataset_path)

    def test_nonfinite_json_number_rejected(self):
        self.dataset_path.write_text(
            '[{"claim":"A","label":"Supported","x":NaN}]', encoding="utf-8"
        )
        with self.assertRaisesRegex(AVeriTeCError, "non-standard JSON"):
            load_dataset(self.dataset_path)

    def test_empty_dataset_rejected(self):
        self.dataset_path.write_text("[]", encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "no claims"):
            load_dataset(self.dataset_path)

    def test_unknown_label_rejected(self):
        self.dataset_path.write_text(
            json.dumps([{"claim": "A", "label": "Maybe"}]), encoding="utf-8"
        )
        with self.assertRaisesRegex(AVeriTeCError, "unsupported"):
            load_dataset(self.dataset_path)

    def test_duplicate_claim_ids_rejected(self):
        self.dataset_path.write_text(json.dumps([
            {"claim": "A", "label": "Supported", "claim_id": "x"},
            {"claim": "B", "label": "Refuted", "claim_id": "x"},
        ]), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "duplicate claim_id"):
            load_dataset(self.dataset_path)

    def test_mixed_claim_id_presence_rejected(self):
        self.dataset_path.write_text(json.dumps([
            {"claim": "A", "label": "Supported", "claim_id": "A-1"},
            {"claim": "B", "label": "Refuted"},
        ]), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "every claim or omit it"):
            load_dataset(self.dataset_path)

    def test_prediction_count_must_match(self):
        pred = self.root / "pred.json"
        pred.write_text(json.dumps([{"pred_label": "Supported"}]), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "does not match"):
            load_predictions(pred, self.dataset)

    def test_prediction_label_is_normalized(self):
        pred = self.root / "pred.json"
        pred.write_text(json.dumps([
            {"pred_label": " supported "}, {"label": "Refuted"}
        ]), encoding="utf-8")
        values, _ = load_predictions(pred, self.dataset)
        self.assertEqual(values[0]["pred_label"], "Supported")
        self.assertEqual(values[1]["pred_label"], "Refuted")

    def test_prediction_claim_ids_are_bound_to_reference_order(self):
        self.dataset_path.write_text(json.dumps([
            {"claim": "A", "label": "Supported", "claim_id": "A-1"},
            {"claim": "B", "label": "Refuted", "claim_id": "B-2"},
        ]), encoding="utf-8")
        dataset = load_dataset(self.dataset_path)
        pred = self.root / "predictions-with-ids.json"
        pred.write_text(json.dumps([
            {"claim_id": "B-2", "pred_label": "Supported"},
            {"claim_id": "A-1", "pred_label": "Refuted"},
        ]), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "claim_id mismatch"):
            load_predictions(pred, dataset)

    def test_reference_claim_ids_require_prediction_claim_ids(self):
        self.dataset_path.write_text(json.dumps([
            {"claim": "A", "label": "Supported", "claim_id": "A-1"},
            {"claim": "B", "label": "Refuted", "claim_id": "B-2"},
        ]), encoding="utf-8")
        dataset = load_dataset(self.dataset_path)
        pred = self.root / "predictions-no-ids.json"
        pred.write_text(json.dumps([
            {"pred_label": "Supported"}, {"pred_label": "Refuted"}
        ]), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "missing required claim_id"):
            load_predictions(pred, dataset)

    def test_evidence_requires_http_url_and_text(self):
        ok, status = evidence_structure_status({"evidence": [{
            "question": "Q?", "answer": "A", "url": "https://example.org/evidence"
        }]})
        self.assertTrue(ok)
        self.assertTrue(status.startswith("STRUCTURALLY_COMPLETE"))
        ok, status = evidence_structure_status({"evidence": [{
            "question": "Q?", "answer": "A", "url": "file:///secret"
        }]})
        self.assertFalse(ok)
        self.assertIn("URL_INVALID", status)

    def test_evidence_rejects_userinfo_and_invalid_port(self):
        for url in (
            "https://user:pass@example.org/evidence",
            "https://example.org:bad/evidence",
        ):
            ok, status = evidence_structure_status({"evidence": [{
                "question": "Q", "answer": "A", "url": url
            }]})
            self.assertFalse(ok)
            self.assertIn("URL_INVALID", status)

    def test_evidence_limit_is_enforced(self):
        evidence = [
            {"question": "Q", "answer": "A", "url": "https://example.org"}
            for _ in range(11)
        ]
        ok, status = evidence_structure_status({"evidence": evidence})
        self.assertFalse(ok)
        self.assertEqual(status, "TOO_MANY_EVIDENCE_ITEMS")

    def test_evaluation_keeps_semantic_adequacy_unassessed(self):
        predictions = [
            {"pred_label": "Supported", "evidence": [{
                "question": "Q", "answer": "A", "url": "https://example.org/a"
            }]},
            {"pred_label": "Supported", "evidence": []},
        ]
        report, rows = evaluate(
            self.dataset, predictions, "a" * 64, self.manifest
        )
        self.assertEqual(report["metrics"]["label_correct"], 1)
        self.assertEqual(report["metrics"]["evidence_structurally_complete"], 1)
        self.assertEqual(report["evidence_semantic_adequacy"], "NOT_ASSESSED")
        self.assertEqual(report["official_averitec_score"], "NOT_CALCULATED")
        self.assertEqual(len(rows), 2)
        self.assertIn("question", rows[0]["evidence_json"])

    def test_output_writer_refuses_to_overwrite(self):
        predictions = [
            {"pred_label": "Supported", "evidence": [{
                "question": "Q", "answer": "A", "url": "https://example.org/a"
            }]},
            {"pred_label": "Refuted", "evidence": [{
                "question": "Q", "answer": "A", "url": "https://example.org/b"
            }]},
        ]
        report, rows = evaluate(
            self.dataset, predictions, "c" * 64, self.manifest
        )
        output = self.root / "protected-output"
        report_path, _ = write_evaluation(output, report, rows)
        original = report_path.read_bytes()
        with self.assertRaisesRegex(AVeriTeCError, "existing output directory"):
            write_evaluation(output, report, rows)
        self.assertEqual(report_path.read_bytes(), original)

    def test_output_files_are_written(self):
        predictions = [
            {"pred_label": "Supported", "evidence": [{
                "question": "Q", "answer": "A", "url": "https://example.org/a"
            }]},
            {"pred_label": "Refuted", "evidence": [{
                "question": "Q", "answer": "A", "url": "https://example.org/b"
            }]},
        ]
        report, rows = evaluate(
            self.dataset, predictions, "b" * 64, self.manifest
        )
        report_path, review_path = write_evaluation(self.root / "out", report, rows)
        self.assertTrue(report_path.is_file())
        self.assertTrue(review_path.is_file())
        self.assertEqual(
            json.loads(report_path.read_text(encoding="utf-8"))["metrics"]["label_accuracy"],
            1.0,
        )



    def test_averitec_2023_nested_question_answer_format(self):
        self.dataset_path.write_text(json.dumps([{
            "claim": "Legacy claim",
            "label": "Supported",
            "justification": "A supported claim.",
            "questions": [{
                "question": "What is the source?",
                "answers": [{
                    "answer": "The source supports the claim.",
                    "source_url": "https://example.org/source",
                    "answer_type": "Extractive",
                }],
            }],
        }]), encoding="utf-8")
        dataset = load_dataset(self.dataset_path)
        prediction_path = self.root / "legacy-predictions.json"
        prediction_path.write_text(json.dumps([{
            "label": "Supported",
            "justification": "A supported claim.",
            "questions": [{
                "question": "What is the source?",
                "answers": [{
                    "answer": "The source supports the claim.",
                    "source_url": "https://example.org/source",
                }],
            }],
        }]), encoding="utf-8")
        predictions, _ = load_predictions(prediction_path, dataset)
        self.assertEqual(predictions[0]["pred_label"], "Supported")
        self.assertEqual(
            evidence_structure_status(predictions[0]),
            (True, "AVeriteC_2023_QA_STRUCTURE_COMPLETE_NOT_SEMANTICALLY_ASSESSED"),
        )

    def test_averitec_2025_jsonl_claim_and_prediction_format(self):
        jsonl_dataset_path = self.root / "dataset.jsonl"
        jsonl_dataset_path.write_text(
            '{"claim_id":"c-1","claim":"A claim","label":"Not Enough Info"}\n',
            encoding="utf-8",
        )
        dataset = load_dataset(jsonl_dataset_path)
        self.assertEqual(dataset.claim_ids, ("c-1",))
        self.assertEqual(dataset.claims[0]["label"], "Not Enough Info")
        manifest = create_manifest(
            dataset,
            split="dev",
            dataset_release="synthetic-jsonl-fixture",
            source_commit=SOURCE_COMMIT,
        )
        self.assertEqual(manifest["source_path"], "data/dev.jsonl")
        manifest_path = self.root / "jsonl-manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        self.assertEqual(
            validate_manifest(dataset, manifest_path, accept_noncommercial=True)["split"],
            "dev",
        )
        prediction_path = self.root / "2025-predictions.jsonl"
        prediction_path.write_text(
            json.dumps({
                "claim_id": "c-1",
                "claim": "A claim",
                "pred_label": "Not Enough Evidence",
                "evidence": [{
                    "question": "What is known?",
                    "answer": "No sufficient evidence.",
                    "url": "https://example.org/source",
                    "scraped_text": "The source text.",
                }],
            }) + "\n",
            encoding="utf-8",
        )
        predictions, _ = load_predictions(prediction_path, dataset)
        self.assertEqual(predictions[0]["pred_label"], "Not Enough Evidence")
        self.assertTrue(evidence_structure_status(predictions[0])[0])
        submission_path = self.root / "submission.csv"
        written = write_fever2025_submission(dataset, predictions, submission_path)
        import csv
        with written.open("r", encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            self.assertEqual(reader.fieldnames, ["id", "claim", "evi", "label"])
            rows = list(reader)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["id"], "c-1")
        self.assertEqual(rows[0]["label"], "Not Enough Evidence")
        self.assertEqual(
            rows[0]["evi"],
            "What is known?\t\t\nNo sufficient evidence.",
        )
        with self.assertRaisesRegex(AVeriTeCError, "refusing to overwrite"):
            write_fever2025_submission(dataset, predictions, submission_path)

    def test_2025_claim_id_format_requires_scraped_text(self):
        prediction = {
            "claim_id": "c-1",
            "pred_label": "Supported",
            "evidence": [{
                "question": "Q?",
                "answer": "A.",
                "url": "https://example.org",
            }],
        }
        ok, status = evidence_structure_status(prediction)
        self.assertFalse(ok)
        self.assertIn("SCRAPED_TEXT_MISSING", status)

    def test_prediction_claim_text_must_match_reference(self):
        pred = self.root / "mismatched-claim.json"
        pred.write_text(json.dumps([
            {"claim": "Different claim", "pred_label": "Supported"},
            {"pred_label": "Refuted"},
        ]), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "claim text mismatch"):
            load_predictions(pred, self.dataset)

    def test_jsonl_rejects_duplicate_keys(self):
        self.dataset_path.write_text(
            '{"claim":"A","label":"Supported","label":"Refuted"}\n',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(AVeriTeCError, "duplicate JSON object key"):
            load_dataset(self.dataset_path)

    def test_2023_question_answer_without_text_is_rejected(self):
        self.dataset_path.write_text(json.dumps([{
            "claim": "A",
            "label": "Supported",
            "questions": [{
                "question": "Q?",
                "answers": [{"source_url": "https://example.org"}],
            }],
        }]), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "has no answer text"):
            load_dataset(self.dataset_path)




    def test_unlabelled_2025_test_split_exports_but_does_not_score(self):
        dataset_path = self.root / "unlabelled-test.jsonl"
        dataset_path.write_text(
            '{"claim_id":"test-1","claim":"Blind test claim"}\n',
            encoding="utf-8",
        )
        dataset = load_dataset(dataset_path)
        manifest = create_manifest(
            dataset,
            split="test",
            dataset_release="synthetic-unlabelled-test",
            source_commit=SOURCE_COMMIT,
        )
        manifest_path = self.root / "unlabelled.manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        validate_manifest(manifest_path=manifest_path, dataset=dataset, accept_noncommercial=True)
        prediction_path = self.root / "unlabelled-predictions.jsonl"
        prediction_path.write_text(
            json.dumps({
                "claim_id": "test-1",
                "claim": "Blind test claim",
                "pred_label": "Supported",
                "evidence": [{
                    "question": "What is the source?",
                    "answer": "A source answer.",
                    "url": "https://example.org/source",
                    "scraped_text": "Source page text.",
                }],
            }) + "\n",
            encoding="utf-8",
        )
        predictions, predictions_hash = load_predictions(prediction_path, dataset)
        submission_path = self.root / "unlabelled-submission.csv"
        write_fever2025_submission(dataset, predictions, submission_path)
        with self.assertRaisesRegex(AVeriTeCError, "blind/test split is not scoreable"):
            evaluate(dataset, predictions, predictions_hash, manifest)




    def test_official_blank_question_is_preserved_as_quality_warning(self):
        self.dataset_path.write_text(json.dumps([{
            "claim": "A source claim with a malformed question.",
            "label": "Not Enough Evidence",
            "questions": [{
                "question": "",
                "answers": [{
                    "answer": "A valid answer remains available.",
                    "source_url": "https://example.org/source",
                }],
            }],
        }]), encoding="utf-8")
        dataset = load_dataset(self.dataset_path)
        self.assertEqual(
            dataset.data_quality_warnings,
            ("BLANK_QUESTION_TEXT:claim_index=0:question_index=0",),
        )
        manifest = create_manifest(
            dataset,
            split="train",
            dataset_release="synthetic-source-quality-fixture",
            source_commit=SOURCE_COMMIT,
        )
        self.assertEqual(manifest["data_quality_warning_count"], 1)
        self.assertEqual(
            manifest["data_quality_warnings"],
            ["BLANK_QUESTION_TEXT:claim_index=0:question_index=0"],
        )
        manifest_path = self.root / "quality.manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        checked = validate_manifest(dataset, manifest_path, accept_noncommercial=True)
        self.assertEqual(checked["data_quality_warning_count"], 1)




    def test_official_blank_claim_is_preserved_but_not_scored_or_exported(self):
        self.dataset_path.write_text(json.dumps([{
            "claim": "",
            "label": "Supported",
            "questions": [],
        }]), encoding="utf-8")
        dataset = load_dataset(self.dataset_path)
        self.assertEqual(
            dataset.data_quality_warnings,
            ("BLANK_CLAIM_TEXT:claim_index=0",),
        )
        manifest = create_manifest(
            dataset,
            split="train",
            dataset_release="synthetic-blank-claim-fixture",
            source_commit=SOURCE_COMMIT,
        )
        self.assertEqual(manifest["data_quality_warning_count"], 1)
        manifest_path = self.root / "blank-claim.manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        validate_manifest(dataset, manifest_path, accept_noncommercial=True)
        prediction_path = self.root / "blank-claim-predictions.json"
        prediction_path.write_text(json.dumps([{
            "pred_label": "Supported",
            "evidence": [{
                "question": "Q?",
                "answer": "A.",
                "url": "https://example.org",
            }],
        }]), encoding="utf-8")
        predictions, predictions_hash = load_predictions(prediction_path, dataset)
        with self.assertRaisesRegex(AVeriTeCError, "blank claim"):
            write_fever2025_submission(
                dataset, predictions, self.root / "blank-claim-submission.csv"
            )
        with self.assertRaisesRegex(AVeriTeCError, "blank claim"):
            evaluate(dataset, predictions, predictions_hash, manifest)




    def test_prime_ten_field_bundle_passes_structural_only_validation(self):
        bundle_path, _, predictions = self._prime_record_bundle_fixture()
        result = validate_prime_record_bundle(bundle_path, self.dataset, predictions)
        self.assertEqual(result["status"], "PASS_STRUCTURAL_ONLY")
        self.assertEqual(result["record_count"], 2)
        self.assertEqual(result["claim_count"], 2)
        self.assertEqual(result["mode1_promotion"], "BLOCKED")
        self.assertEqual(result["signature_verification"], "NOT_TESTED")
        self.assertEqual(result["record_hash_recomputation"], "NOT_TESTED")
        self.assertEqual(result["verified1"], "NOT_QUALIFIED")

    def test_prime_record_mode_one_is_rejected_without_seven_gates(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["record"]["MODE"] = 1
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "MODE 1"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_extra_field_is_rejected(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["record"]["EXTRA"] = "forbidden"
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "exactly ten fields"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_forward_cause_is_rejected(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["record"]["CAUSE"] = 2
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "earlier record"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_link_must_match_prediction_receipt_and_hash(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["metadata"]["evidence_links"][0]["source_artifact_hash"] = "f" * 64
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "source artifact hash mismatch"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_signature_and_registry_versions_are_required_but_not_verified(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        del bundle["records"][0]["metadata"]["evidence_links"][0]["authenticated_signature"]
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "missing fields"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)



    def test_prime_record_duplicate_record_hash_is_rejected(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        duplicate_hash = bundle["records"][0]["metadata"]["record_hash"]
        bundle["records"][1]["metadata"]["record_hash"] = duplicate_hash
        bundle["records"][1]["metadata"]["evidence_links"][0]["source_record_hash"] = duplicate_hash
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "duplicate PRIME record_hash"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_bundle_must_cover_every_dataset_claim(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"].pop()
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "does not cover every dataset claim_id"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_link_timestamp_must_be_explicit_utc(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["metadata"]["evidence_links"][0]["created_at_utc"] = (
            "2026-12-29T01:00:00+01:00"
        )
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "must be UTC"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_numeric_quantity_requires_quantity_metadata(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["record"]["QUANTITY"] = 3.5
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "quantity_metadata"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_bundle_rejects_duplicate_json_keys(self):
        bundle_path = self.root / "duplicate-prime-bundle.json"
        bundle_path.write_text(
            '{"schema_id":"AXIOMPRIME-PRIME-RECORD-BUNDLE",'
            '"schema_id":"AXIOMPRIME-PRIME-RECORD-BUNDLE"}',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(AVeriTeCError, "duplicate JSON object key"):
            validate_prime_record_bundle(bundle_path, self.dataset, [])

    def test_prime_record_unknown_verification_status_is_rejected(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["metadata"]["evidence_links"][0]["verification_status"] = "MAYBE"
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "invalid verification_status"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_sequences_must_be_strictly_increasing(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][1]["record"]["SEQUENCE"] = 1
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "strictly increasing"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_evidence_link_must_reference_bound_receipt(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["metadata"]["evidence_links"][0]["target_evidence_receipt_id"] = (
            "unbound-receipt"
        )
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "not bound to prediction"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)

    def test_prime_record_hash_must_be_sha256_hex(self):
        bundle_path, bundle, predictions = self._prime_record_bundle_fixture()
        bundle["records"][0]["metadata"]["record_hash"] = "not-a-hash"
        bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError, "must be SHA-256 hex"):
            validate_prime_record_bundle(bundle_path, self.dataset, predictions)



    def test_evaluate_cli_validates_and_reports_prime_record_bundle(self):
        bundle_path, _, _ = self._prime_record_bundle_fixture()
        predictions_path = self.root / "prime-record-predictions.json"
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exit_code = averitec_cli_main([
                "evaluate",
                "--dataset", str(self.dataset_path),
                "--manifest", str(self.manifest_path),
                "--predictions", str(predictions_path),
                "--output-dir", str(self.root / "cli-evaluation"),
                "--prime-record-bundle", str(bundle_path),
                "--accept-noncommercial-license",
            ])
        self.assertEqual(exit_code, 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result["prime_record_bundle_status"], "PASS_STRUCTURAL_ONLY")
        self.assertEqual(result["verified1"], "NOT_QUALIFIED")
        self.assertTrue(Path(result["receipt"]).is_file())

    def test_export_2025_cli_validates_and_reports_prime_record_bundle(self):
        bundle_path, _, _ = self._prime_record_bundle_fixture()
        predictions_path = self.root / "prime-record-predictions.json"
        submission_path = self.root / "cli-submission.csv"
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exit_code = averitec_cli_main([
                "export-2025",
                "--dataset", str(self.dataset_path),
                "--manifest", str(self.manifest_path),
                "--predictions", str(predictions_path),
                "--output", str(submission_path),
                "--prime-record-bundle", str(bundle_path),
                "--accept-noncommercial-license",
            ])
        self.assertEqual(exit_code, 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result["prime_record_bundle"]["status"], "PASS_STRUCTURAL_ONLY")
        self.assertEqual(result["official_ev2r_score"], "NOT_CALCULATED")
        self.assertTrue(submission_path.is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
