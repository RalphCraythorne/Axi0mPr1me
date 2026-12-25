# FILE ID: NOT_NUMBERED — package test module
# CANONICAL FILENAME: test_phase2.py
# TITLE: Phase 2 TEST_ONLY unit tests
# PURPOSE: Define regression tests for draft validation, canonical serialization, SQLite append/read-back and TEST_ONLY isolation.
# FILE TYPE / FORMAT: Python 3 test source
# VERSION: 0.2.1
# STATUS: TEST_ONLY — STATIC REMEDIATION CANDIDATE; NOT_TESTED
# PROJECT: Axi0mPr1me / PRIME
# OWNER: Repository owner
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under the owner's repository-change instruction
# GENERATOR / TOOL: ChatGPT; GitHub Git Data API
# PARENT FILE ID AND VERSION: core.py v0.2.1
# SOURCE / ORIGIN: Existing phase2-testonly/tests/test_phase2.py at main commit 5c80edbda3f2aba17c19a15b666d8fe54ceab33c
# INPUT FILES AND VERSIONS: Item 002 v1.0.0; Item 005 V2.0.0; phase2-testonly/src/axiompr1me/core.py v0.2.1
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE — repository-only edit
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2
# GIT RELATIVE PATH: phase2-testonly/tests/test_phase2.py
# GIT COMMIT: Initial publication commit 2cf1bf8cdea6ab909a3a890862b8a567b7e902bc; header finalisation recorded in Item 006.
# GIT PUBLICATION STATUS: PUBLISHED TO r2 WORKING BRANCH; FILE READ-BACK VERIFIED
# DEPENDENCIES: Python 3.11+; pytest optional development dependency; standard library fixtures
# WHAT THIS FILE DOES: Specify regression checks for deterministic object serialization and the Phase 2 ledger contracts.
# WHAT EACH PART DOES: Existing draft/ledger tests; new mapping-order and NFC-key-collision regression tests.
# FILES CREATED OR MODIFIED: phase2-testonly/tests/test_phase2.py
# FILES READ: core.py; pyproject.toml; Item 002; Item 005
# FILES NEVER TOUCHED: Item 005; Item 028; Item 029; main; production data; local worktrees
# SIDE EFFECTS: No local execution; no tests run; no production data or main-branch changes.
# SECURITY / CREDENTIAL RULES: TEST_ONLY only; no credentials, network calls, production keys or production dispatch.
# VALIDATION / TESTS: Static source review only. Runtime tests are NOT_RUN by standing instruction.
# KNOWN LIMITATIONS: Tests are authored but NOT_RUN. Hash framing and full Phase 2 schema freeze remain unqualified.
# RELATED AUTHORITIES: Items 001, 002, 005, 006, 009; Phase 2 companion documents.
# REVISION HISTORY: 0.2.1 — static correction candidate; no execution or qualification claimed.
# -----------------------------------------------------------------------------
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
import json
import sqlite3

import pytest

from axiompr1me.core import (
    Draft,
    Ledger,
    pump_draft,
    FIELDS,
    DRAFT_FIELDS,
    canonical,
    validate,
    decode_no_duplicates,
    require_test_only,
    ProductionBlocked,
    ValidationError,
)


def test_staging_has_no_sequence_and_commit_assigns_it(tmp_path):
    ledger = Ledger(tmp_path / "ledger.db", "L1")
    draft = pump_draft()
    assert ledger.prepare(draft)["sequence"] is None
    assert ledger.count() == 0
    committed = ledger.commit(draft)
    assert committed["sequence"] == 1
    assert tuple(committed["record"]) == FIELDS


def test_duplicate_json_key_rejected():
    with pytest.raises(ValidationError):
        decode_no_duplicates('{"MODE":0,"MODE":1}')


def test_mode_bool_rejected():
    draft = pump_draft()
    draft.values["MODE"] = True
    with pytest.raises(ValidationError):
        validate(draft)


def test_binary_float_rejected():
    draft = pump_draft()
    draft.values["QUANTITY"] = 42.0
    with pytest.raises(ValidationError):
        validate(draft)


def test_unobserved_differs_from_zero(tmp_path):
    ledger = Ledger(tmp_path / "l.db", "L")
    unobserved = ledger.commit(pump_draft())
    draft = pump_draft()
    draft.values["OBSERVATION"] = 0
    observed_zero = ledger.commit(draft)
    assert unobserved["record"]["OBSERVATION"] == "UNOBSERVED"
    assert observed_zero["record"]["OBSERVATION"] == 0


def test_metadata_time_bound_into_identity(tmp_path):
    ledger = Ledger(tmp_path / "l.db", "L")
    first = ledger.commit(pump_draft())
    draft = pump_draft()
    draft.metadata["measurement_time"] = "2026-12-19T10:01:00"
    second = ledger.commit(draft)
    assert first["record_content_hash"] == second["record_content_hash"]
    assert first["metadata_hash"] != second["metadata_hash"]
    assert first["record_identity_hash"] != second["record_identity_hash"]


def test_cause_requires_existing_record(tmp_path):
    ledger = Ledger(tmp_path / "l.db", "L")
    draft = pump_draft()
    draft.values["CAUSE"] = 99
    with pytest.raises(ValidationError):
        ledger.commit(draft)


def test_readback_verifies(tmp_path):
    ledger = Ledger(tmp_path / "l.db", "L")
    committed = ledger.commit(pump_draft())
    assert ledger.read(committed["sequence"])["verification"] == "PASS"


def test_append_only_triggers(tmp_path):
    path = tmp_path / "l.db"
    ledger = Ledger(path, "L")
    ledger.commit(pump_draft())
    connection = sqlite3.connect(path)
    with pytest.raises(sqlite3.IntegrityError):
        connection.execute("UPDATE records SET mode=1 WHERE sequence=1")
    connection.rollback()
    with pytest.raises(sqlite3.IntegrityError):
        connection.execute("DELETE FROM records WHERE sequence=1")
    connection.close()


def test_sequence_increases_across_modes(tmp_path):
    ledger = Ledger(tmp_path / "l.db", "L")
    first = ledger.commit(pump_draft())
    draft = pump_draft()
    draft.values["MODE"] = 1
    draft.values["OBSERVATION"] = 42
    second = ledger.commit(draft)
    assert (first["sequence"], second["sequence"]) == (1, 2)


def test_concurrent_commits_unique_sequence(tmp_path):
    ledger = Ledger(tmp_path / "l.db", "L")

    def put(index):
        draft = pump_draft()
        draft.values["RESULT"] = f"claim-{index}"
        return ledger.commit(draft)["sequence"]

    with ThreadPoolExecutor(max_workers=8) as executor:
        sequences = list(executor.map(put, range(16)))
    assert sorted(sequences) == list(range(1, 17))


def test_production_profile_rejected():
    with pytest.raises(ProductionBlocked):
        require_test_only("PRODUCTION")


def test_test_key_boundary_negative_test():
    # This checks only the TEST_ONLY profile guard, not signature cryptography.
    with pytest.raises(ProductionBlocked):
        require_test_only("PRODUCTION")


def test_canonical_mapping_order_is_deterministic():
    first = {"beta": 2, "alpha": 1}
    second = {"alpha": 1, "beta": 2}
    assert canonical(first) == canonical(second)


def test_canonical_decimal_does_not_round_to_context_precision():
    value = Decimal("123456789012345678901234567890.123456789012345678901234567890")
    assert canonical(value) == "123456789012345678901234567890.12345678901234567890123456789"


def test_canonical_rejects_keys_colliding_after_nfc():
    value = {"é": 1, "e\u0301": 2}
    with pytest.raises(ValidationError):
        canonical(value)


def test_canonical_committed_record_uses_fixed_field_order():
    record = {
        "SEQUENCE": 1,
        "LOCATION": "L",
        "MODE": 0,
        "SOURCE": "S",
        "RELATION": "R",
        "TARGET": "T",
        "QUANTITY": Decimal("1"),
        "RESULT": "X",
        "OBSERVATION": "UNOBSERVED",
        "CAUSE": "NONE",
    }
    encoded = canonical(record, field_order=FIELDS)
    assert tuple(json.loads(encoded)) == FIELDS
    assert tuple(DRAFT_FIELDS) == FIELDS[1:]
