#!/usr/bin/env python3
# FILE ID: 035
# CANONICAL FILENAME: 035_PRIME_STEST_UNIT_TESTS_MSSV2.py
# TITLE: PRIME STEST Unit and Contract Tests
# PURPOSE: Independently exercise the suite's schemas, record rules, architecture contract, lifecycle, receipts and semantic comparator.
# FILE TYPE / FORMAT: Python 3 unittest source
# VERSION: 1.1.0
# STATUS: TEST_ONLY / UNIT TESTS; DOES NOT QUALIFY A LIVE PRIME RUNTIME
# PROJECT: Axi0mPr1me
# OWNER: Ralph Craythorne
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner instruction
# GENERATOR / TOOL: Standard-library Python source authored for this repository change
# PARENT FILE ID AND VERSION: 031 v1.1.0 suite; 032 v1.0.0 catalogue; 033 v1.0.1 independent verifier
# SOURCE / ORIGIN: Item 005 MSSV2 v2.0.0; Items 001, 002, 006, 007, 009; uploaded semantic test chat export.
# INPUT FILES AND VERSIONS: 031_PRIME_STEST_SUITE_MSSV2.py; 032_PRIME_STEST_CATALOGUE_MSSV2.json; 033 verifier.
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE until checked out; resolved from this file's directory.
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
# GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
# GIT RELATIVE PATH: 035_PRIME_STEST_UNIT_TESTS_MSSV2.py
# GIT COMMIT: Interactive-launch test update commit fbdf43fda6df4e4556388699835e65f914167841; see Item 006 §2.22.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: Python 3.11+; standard library only.
# WHAT THIS FILE DOES: Runs repeatable unit and contract tests against 031 and the independent receipt verifier.
# WHAT EACH PART DOES: Tests source-derived catalogue invariants, canonical data, status gates, record/lifecycle rules, receipts and semantic scope.
# FILES CREATED OR MODIFIED: Temporary test files under the operating-system temporary directory only.
# FILES READ: 031, 032 and 033; no SUT source or production ledger.
# FILES NEVER TOUCHED: Item 028; main branch; production ledger; signing keys; user worktrees; unrelated repositories.
# SIDE EFFECTS: Temporary files used in unit tests, automatically removed by TemporaryDirectory.
# SECURITY / CREDENTIAL RULES: No credentials or production secrets are read; test receipts use synthetic TEST_ONLY data.
# VALIDATION / TESTS: `python -B 035_PRIME_STEST_UNIT_TESTS_MSSV2.py`; unittest exit 0 only when all tests pass.
# KNOWN LIMITATIONS: Unit tests validate this harness's bounded code contracts only; no external AI or live PRIME runtime qualification.
# RELATED AUTHORITIES: Items 001, 002 (§3, §6), 005 MSSV2 v2.0.0, 006, 007, 009.
# REVISION HISTORY: 1.1.0 — add cross-platform OS detection and operator-profile selection tests.
# -----------------------------------------------------------------------------
"""Standard-library unit tests for PRIME STEST. Run from the repository root."""
from __future__ import annotations

import copy
import importlib.util
import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
CORE_PATH = ROOT / "031_PRIME_STEST_SUITE_MSSV2.py"
CATALOGUE_PATH = ROOT / "032_PRIME_STEST_CATALOGUE_MSSV2.json"
VERIFIER_PATH = ROOT / "033_PRIME_STEST_RECEIPT_VERIFIER_MSSV2.py"

_spec = importlib.util.spec_from_file_location("prime_stest_core_under_test", CORE_PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError("could not load 031_PRIME_STEST_SUITE_MSSV2.py")
core = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = core
_spec.loader.exec_module(core)


class CrossPlatformMenuTests(unittest.TestCase):
    def _detect(self, system_name, sys_platform, environment):
        with patch.object(core.platform, 'system', return_value=system_name):
            with patch.object(core.sys, 'platform', sys_platform):
                with patch.dict(core.os.environ, environment, clear=True):
                    return core.detect_platform()

    def test_detects_windows(self):
        result = self._detect('Windows', 'win32', {})
        self.assertEqual(result['id'], 'windows')
        self.assertEqual(result['label'], 'Windows')

    def test_detects_macos(self):
        result = self._detect('Darwin', 'darwin', {})
        self.assertEqual(result['id'], 'macos')
        self.assertEqual(result['label'], 'macOS')

    def test_detects_linux(self):
        result = self._detect('Linux', 'linux', {})
        self.assertEqual(result['id'], 'linux')
        self.assertEqual(result['label'], 'Linux')

    def test_detects_android(self):
        result = self._detect('Linux', 'linux', {'ANDROID_ROOT': '/system', 'ANDROID_DATA': '/data'})
        self.assertEqual(result['id'], 'android')
        self.assertTrue(result['android_detected'])
        self.assertFalse(result['termux_detected'])

    def test_detects_android_termux(self):
        env = {'TERMUX_VERSION': '0.118.0', 'PREFIX': '/data/data/com.termux/files/usr'}
        result = self._detect('Linux', 'linux', env)
        self.assertEqual(result['id'], 'termux')
        self.assertEqual(result['label'], 'Android / Termux')
        self.assertTrue(result['android_detected'])
        self.assertTrue(result['termux_detected'])

    def test_manual_profile_is_display_only(self):
        answers = iter(['n', '5'])
        messages = []
        with patch.object(core.platform, 'system', return_value='Linux'):
            with patch.object(core.sys, 'platform', 'linux'):
                with patch.dict(core.os.environ, {}, clear=True):
                    result = core.confirm_platform_profile(
                        input_fn=lambda prompt: next(answers), output_fn=messages.append
                    )
        self.assertEqual(result['detected']['id'], 'linux')
        self.assertEqual(result['selected_id'], 'termux')
        self.assertEqual(result['selection_source'], 'OPERATOR_SELECTED_DISPLAY_PROFILE')
        self.assertTrue(any('does not emulate' in item for item in messages))

    def test_menu_subcommand_is_registered(self):
        self.assertEqual(core._parse_args(['menu']).command, 'menu')

    def test_no_argument_main_enters_menu_from_tty(self):
        class FakeTTY:
            def isatty(self):
                return True
        with patch.object(core.sys, 'stdin', FakeTTY()):
            with patch('builtins.input', side_effect=['y', '0']):
                with patch('builtins.print'):
                    result = core.main([])
        self.assertEqual(result, 0)
    def test_interactive_menu_can_exit(self):
        answers = iter(['y', '0'])
        messages = []
        with patch.object(core.platform, 'system', return_value='Linux'):
            with patch.object(core.sys, 'platform', 'linux'):
                with patch.dict(core.os.environ, {}, clear=True):
                    result = core.interactive_menu(
                        input_fn=lambda prompt: next(answers), output_fn=messages.append
                    )
        self.assertEqual(result, 0)
        self.assertTrue(any('GENERIC OPERATOR MENU' in item for item in messages))


class CanonicalSerializationTests(unittest.TestCase):
    def test_object_key_order_does_not_change_hash(self):
        self.assertEqual(core.sha256_obj({"b": 2, "a": 1}), core.sha256_obj({"a": 1, "b": 2}))

    def test_boolean_is_not_integer_equivalent_in_json(self):
        self.assertNotEqual(core.canonical_bytes(True), core.canonical_bytes(1))

    def test_non_finite_float_rejected(self):
        with self.assertRaises((TypeError, ValueError)):
            core.canonical_bytes(float("nan"))
        with self.assertRaises((TypeError, ValueError)):
            core.canonical_bytes(float("inf"))

    def test_non_string_mapping_key_rejected(self):
        with self.assertRaises(TypeError):
            core.canonical_bytes({1: "bad"})

    def test_unsupported_object_rejected(self):
        with self.assertRaises(TypeError):
            core.canonical_bytes(object())


class CatalogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogue = core.load_catalogue(CATALOGUE_PATH)

    def test_catalogue_exact_counts_and_14_goals(self):
        result = core.validate_catalogue(self.catalogue, strict=True)
        self.assertEqual(result["status"], "PASS", result["errors"])
        self.assertEqual(result["test_specs"], 57)
        self.assertEqual(result["inputs"], 163)
        self.assertEqual(result["checks"], 390)
        self.assertEqual(result["goal_dimensions"], 14)

    def test_source_claimed_59_vs_57_retained_as_warning(self):
        result = core.validate_catalogue(self.catalogue, strict=True)
        self.assertEqual(result["source_claimed_test_files"], 59)
        self.assertTrue(any("claims 59" in item and "57 distinct" in item for item in result["warnings"]))

    def test_six_legacy_semantic_substring_checks_not_proof(self):
        result = core.validate_catalogue(self.catalogue, strict=True)
        self.assertEqual(result["semantic_match_checks_not_proof"], 6)

    def test_strict_rejects_unknown_test_field(self):
        value = copy.deepcopy(self.catalogue)
        value["tests"][0]["invented_field"] = True
        result = core.validate_catalogue(value, strict=True)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("invented_field" in item for item in result["errors"]))

    def test_at_least_four_checks_required(self):
        value = copy.deepcopy(self.catalogue)
        value["tests"][0]["checks"] = value["tests"][0]["checks"][:3]
        result = core.validate_catalogue(value, strict=True)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("four granular checks" in item for item in result["errors"]))

    def test_at_least_two_inputs_required(self):
        value = copy.deepcopy(self.catalogue)
        value["tests"][0]["inputs"] = value["tests"][0]["inputs"][:1]
        result = core.validate_catalogue(value, strict=True)
        self.assertEqual(result["status"], "FAIL")

    def test_stress_minimum_100_required(self):
        value = copy.deepcopy(self.catalogue)
        value["tests"][0]["stress"]["iters"] = 99
        result = core.validate_catalogue(value, strict=True)
        self.assertEqual(result["status"], "FAIL")

    def test_determinism_minimum_three_required(self):
        value = copy.deepcopy(self.catalogue)
        value["tests"][0]["determinism"]["runs"] = 2
        result = core.validate_catalogue(value, strict=True)
        self.assertEqual(result["status"], "FAIL")


class ArchitectureAndRecordTests(unittest.TestCase):
    def test_architecture_counts(self):
        result = core.validate_architecture_contract()
        self.assertEqual(result["status"], "PASS", result["errors"])
        self.assertEqual(result["engine_class_counts"], {"SPINE": 6, "SKILL": 29, "ORC": 4})
        self.assertEqual(result["domain_count"], 128)
        self.assertEqual(result["family_count"], 15)
        self.assertEqual(len(result["arc_lifecycle_expected"]), 41)
        self.assertEqual(result["activation_matrix"]["production_dispatch"], "BLOCKED")

    def valid_record(self):
        return {
            "SEQUENCE": 2, "LOCATION": "TEST-SITE", "MODE": 0,
            "SOURCE": "synthetic source", "RELATION": "is", "TARGET": "test value",
            "QUANTITY": "0", "RESULT": "test result", "OBSERVATION": 0, "CAUSE": 1,
        }

    def test_ten_field_record_valid(self):
        ok, detail = core.validate_record(self.valid_record())
        self.assertTrue(ok, detail)

    def test_mode_boolean_rejected(self):
        record = self.valid_record()
        record["MODE"] = True
        self.assertFalse(core.validate_record(record)[0])

    def test_mode_string_rejected(self):
        record = self.valid_record()
        record["MODE"] = "1"
        self.assertFalse(core.validate_record(record)[0])

    def test_binary_float_quantity_rejected(self):
        record = self.valid_record()
        record["QUANTITY"] = 0.1
        self.assertFalse(core.validate_record(record)[0])

    def test_future_cause_rejected(self):
        record = self.valid_record()
        record["CAUSE"] = 9
        self.assertFalse(core.validate_record(record)[0])

    def test_cause_none_allowed(self):
        record = self.valid_record()
        record["CAUSE"] = "NONE"
        self.assertTrue(core.validate_record(record)[0])

    def test_unobserved_is_not_null(self):
        record = self.valid_record()
        record["OBSERVATION"] = "UNOBSERVED"
        self.assertTrue(core.validate_record(record)[0])
        record["OBSERVATION"] = None
        self.assertFalse(core.validate_record(record)[0])


class LifecycleAndPromotionTests(unittest.TestCase):
    def test_exact_41_lifecycle_positions(self):
        expected = core.validate_architecture_contract()["arc_lifecycle_expected"]
        events = [{"event_type": "ARC_OPEN"}]
        events.extend({"step": row["step"], "canonical_engine_id": row["canonical_engine_id"]}
                      for row in core.ENGINE_POSITIONS)
        events.append({"event_type": "ARC_CLOSE_AND_VERIFY"})
        self.assertEqual(len(events), 41)
        self.assertTrue(core.validate_lifecycle(events)[0])

    def test_missing_lifecycle_position_rejected(self):
        events = [{"event_type": "ARC_OPEN"}]
        events.extend({"step": row["step"], "canonical_engine_id": row["canonical_engine_id"]}
                      for row in core.ENGINE_POSITIONS[:-1])
        events.append({"event_type": "ARC_CLOSE_AND_VERIFY"})
        self.assertFalse(core.validate_lifecycle(events)[0])

    def test_wrong_engine_identity_rejected(self):
        events = [{"event_type": "ARC_OPEN"}]
        events.extend({"step": row["step"], "canonical_engine_id": row["canonical_engine_id"]}
                      for row in core.ENGINE_POSITIONS)
        events[1]["canonical_engine_id"] = "999"
        events.append({"event_type": "ARC_CLOSE_AND_VERIFY"})
        self.assertFalse(core.validate_lifecycle(events)[0])

    def test_seven_gates_require_order_and_evidence_refs(self):
        gates = [{"gate": i, "status": "PASS", "evidence_ref": f"TEST-EVIDENCE-{i}"}
                 for i in range(1, 8)]
        self.assertTrue(core.verify_promotion_gates(gates)[0])
        gates[3]["evidence_ref"] = ""
        self.assertFalse(core.verify_promotion_gates(gates)[0])

    def test_wrong_gate_order_rejected(self):
        gates = [{"gate": i, "status": "PASS", "evidence_ref": f"TEST-EVIDENCE-{i}"}
                 for i in range(1, 8)]
        gates[0], gates[1] = gates[1], gates[0]
        self.assertFalse(core.verify_promotion_gates(gates)[0])


class AdapterAndSemanticTests(unittest.TestCase):
    def test_valid_adapter_shape(self):
        response = {"confidence": 0.9, "parsed": True, "abstained": False,
                    "_trace_id": "trace-1", "_engine_version": "test-1"}
        self.assertTrue(core.validate_adapter_response(response)[0])

    def test_non_dict_adapter_response_rejected(self):
        self.assertFalse(core.validate_adapter_response("not a dict")[0])

    def test_out_of_range_confidence_rejected(self):
        response = {"confidence": 1.1, "_trace_id": "trace-1", "_engine_version": "test-1"}
        self.assertFalse(core.validate_adapter_response(response)[0])

    def test_missing_trace_rejected(self):
        response = {"_engine_version": "test-1"}
        self.assertFalse(core.validate_adapter_response(response)[0])

    def test_bad_payload_hash_rejected(self):
        response = {"_trace_id": "trace-1", "_engine_version": "test-1",
                    "_input_processed_hash": "sha256:NOT_A_HASH"}
        self.assertFalse(core.validate_adapter_response(response)[0])

    def test_repeated_payload_placeholder_materialized_and_hashed_by_bytes(self):
        source = "[A repeated 100000 times]"
        effective, info = core.materialize_legacy_payload(source)
        self.assertEqual(len(effective.encode("utf-8")), 100000)
        self.assertEqual(info["generated_bytes"], 100000)

    def test_unknown_payload_placeholder_is_not_silently_materialized(self):
        source = "[A repeated MANY times]"
        effective, info = core.materialize_legacy_payload(source)
        self.assertEqual(effective, source)
        self.assertIsNone(info)

    def test_declared_structured_alias_equivalence(self):
        a = {"subject": "cat", "predicate": "sleep", "object": "chair", "polarity": True,
             "quantifier": "some", "time": "2024-01-01"}
        b = {"subject": "feline", "predicate": "sleeping", "object": "seat", "polarity": True,
             "quantifier": "some", "time": "2024-01-01"}
        self.assertEqual(core.semantic_equivalent(a, b), "EQUIVALENT")

    def test_semantic_polarity_difference(self):
        a = {"subject": "cat", "predicate": "sleep", "object": "chair", "polarity": True,
             "quantifier": "some", "time": "2024-01-01"}
        b = dict(a, polarity=False)
        self.assertEqual(core.semantic_equivalent(a, b), "NOT_EQUIVALENT")

    def test_unknown_alias_returns_not_proved(self):
        a = {"subject": "unregistered", "predicate": "sleep", "object": "chair", "polarity": True,
             "quantifier": "some", "time": "2024-01-01"}
        self.assertEqual(core.semantic_equivalent(a, a), "NOT_PROVED")

    def test_legacy_semantic_match_never_passes(self):
        check = {"id": "legacy", "kind": "semantic_match", "value": "cat"}
        result = core.evaluate_check(check, {}, {}, 1.0, 1)
        self.assertEqual(result["status"], "NOT_PROVED")


class ReceiptAndReconciliationTests(unittest.TestCase):
    def test_valid_receipt_independently_verifies(self):
        body = {"receipt_version": "1.0.0", "run_id": "UNIT-RUN", "control_id": "unit-valid",
                "result": "PASS", "checks": [{"check_id": "unit-check", "status": "PASS"}],
                "timestamp_utc": "2026-12-25T00:00:00Z", "execution_profile": "TEST_ONLY"}
        receipt = core._make_receipt(body)
        with tempfile.TemporaryDirectory(prefix="prime-stest-unit-") as tmp:
            path = Path(tmp) / "receipts.jsonl"
            path.write_bytes(core.canonical_bytes(receipt) + b"\n")
            proc = subprocess.run([sys.executable, "-B", str(VERIFIER_PATH), "--receipts", str(path)],
                                  capture_output=True, text=True, timeout=15, check=False)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_tampered_receipt_rejected(self):
        body = {"receipt_version": "1.0.0", "run_id": "UNIT-RUN", "control_id": "unit-tampered",
                "result": "PASS", "checks": [{"check_id": "unit-check", "status": "PASS"}],
                "timestamp_utc": "2026-12-25T00:00:00Z", "execution_profile": "TEST_ONLY"}
        receipt = core._make_receipt(body)
        receipt["diagnostic"] = "tampered"
        with tempfile.TemporaryDirectory(prefix="prime-stest-unit-") as tmp:
            path = Path(tmp) / "receipts.jsonl"
            path.write_bytes(core.canonical_bytes(receipt) + b"\n")
            proc = subprocess.run([sys.executable, "-B", str(VERIFIER_PATH), "--receipts", str(path)],
                                  capture_output=True, text=True, timeout=15, check=False)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)

    def test_duplicate_json_key_rejected(self):
        with tempfile.TemporaryDirectory(prefix="prime-stest-unit-") as tmp:
            path = Path(tmp) / "bad.jsonl"
            path.write_text('{"receipt_id":"a","receipt_id":"b"}\n', encoding="utf-8")
            proc = subprocess.run([sys.executable, "-B", str(VERIFIER_PATH), "--receipts", str(path)],
                                  capture_output=True, text=True, timeout=15, check=False)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)

    def test_report_receipt_conflict_detected(self):
        reports = [{"test_id": "T1", "status": "PASS", "checks": [{"check_id": "c1", "status": "PASS"}],
                    "input_attempts_recorded": 1}]
        receipts = [{"run_id": "R", "test_id": "T1", "input_id": "a", "iteration": 0,
                     "receipt_id": "receipt-1", "result": "FAIL", "checks": [{"check_id": "c1", "status": "PASS"}]}]
        result = core._reconcile_test_receipts(reports, receipts)
        self.assertEqual(result["status"], "FAIL")

    def test_report_receipts_reconcile_when_equal(self):
        checks = [{"check_id": "c1", "status": "PASS"}]
        reports = [{"test_id": "T1", "status": "PASS", "checks": checks, "input_attempts_recorded": 1}]
        receipts = [{"run_id": "R", "test_id": "T1", "input_id": "a", "iteration": 0,
                     "receipt_id": "receipt-1", "result": "PASS", "checks": checks}]
        result = core._reconcile_test_receipts(reports, receipts)
        self.assertEqual(result["status"], "PASS", result["problems"])


if __name__ == "__main__":
    unittest.main(verbosity=2)