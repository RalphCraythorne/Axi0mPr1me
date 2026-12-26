# FILE ID: NOT_NUMBERED — package test module
# CANONICAL FILENAME: test_phase2.py
# TITLE: Phase 2 TEST_ONLY unit tests
# PURPOSE: Define regression tests for draft validation, canonical serialization, SQLite append/read-back and TEST_ONLY isolation.
# FILE TYPE / FORMAT: Python 3 test source
# VERSION: 0.2.1
# STATUS: TEST_ONLY — 17/17 TESTS PASS ON WINDOWS AND UBUNTU IN RUN 51998575248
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
# GIT BRANCH: phase/02-record-ledger (active Phase 2 delivery)
# GIT RELATIVE PATH: phase2-testonly/tests/test_phase2.py
# GIT COMMIT: Corrected test oracle committed at 49ac22af0ade6baa85909bc4cb1a762f8687f3d8; hosted validation evidence recorded in Item 006 §2.30.2.
# GIT PUBLICATION STATUS: Published and read-back verified on phase/02-record-ledger under CHG-037.
# DEPENDENCIES: Python 3.11.9 in CI; pytest 8.4.2 from the hash-locked TEST_ONLY dependency file; standard library fixtures
# WHAT THIS FILE DOES: Specify regression checks for deterministic object serialization and the Phase 2 ledger contracts.
# WHAT EACH PART DOES: Existing draft/ledger tests; new mapping-order and NFC-key-collision regression tests.
# FILES CREATED OR MODIFIED: phase2-testonly/tests/test_phase2.py; phase2-testonly/src/axiompr1me/core.py (read only); phase2-testonly/requirements-test.txt
# FILES READ: core.py; pyproject.toml; Item 002; Item 005
# FILES NEVER TOUCHED: Item 005; Item 028; Item 029; main; production data; local worktrees
# SIDE EFFECTS: No local execution; no tests run; no production data or main-branch changes.
# SECURITY / CREDENTIAL RULES: TEST_ONLY only; no credentials, network calls, production keys or production dispatch.
# VALIDATION / TESTS: GitHub Actions run 51998575248 — 17/17 PASS on Windows Server 2022 and Ubuntu 24.04; self-check and temporary SQLite demo PASS on both.
# KNOWN LIMITATIONS: TEST_ONLY evidence only; hash framing and full Phase 2 schema remain unratified/unqualified; durable ARC event/hash chain remains NOT_IMPLEMENTED.
# RELATED AUTHORITIES: Items 001, 002, 005, 006, 009; Phase 2 companion documents.
# SPECIFICATION AUTHORITY: Item 005 V2.0.0 owner-ratified; test module is TEST_ONLY.
# MSSV DOCUMENT / PATH: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main@2642eb61b8599bfcfff69d2db7953f4c8bb52301
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: Item 005 §23 Phase 2; §23.1 record, sequence, append-only ledger, read-back and integrity verification
# COMPONENT_ID_AND_RESPONSIBILITY: PRIME-PHASE2-TESTONLY — test oracle for canonical record and metadata hash separation
# IMPLEMENTATION_SCOPE: TEST_ONLY
# MSSV VERSION / STATUS: V2.0.0 / OWNER-RATIFIED
# MSSV SOURCE REF / COMMIT: main / 2642eb61b8599bfcfff69d2db7953f4c8bb52301
# MSSV SOURCE BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV REQUIREMENT REFERENCES: §23 Phase 2; §23.1 record/sequence/hash/read-back acceptance.
# COMPONENT ID / RESPONSIBILITY: PRIME-PHASE2-TESTONLY — test oracle for record and metadata digest separation.
# IMPLEMENTATION SCOPE: TEST_ONLY
# REVISION HISTORY: 0.2.1 — correction of a sequence-sensitive test assertion; 17/17 TEST_ONLY tests pass on two hosted OS runners.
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
    digest_record,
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
    draft = pump_draft()
    committed = ledger.commit(draft)

    # Hold the exact ten-field record (including SEQUENCE) constant.
    # Only the external metadata changes between digest calculations.
    changed_metadata = dict(draft.metadata)
    changed_metadata["measurement_time"] = "2026-12-19T10:01:00"

    first = digest_record("L", committed["record"], draft.metadata)
    second = digest_record("L", committed["record"], changed_metadata)

    assert first[0] == second[0]
    assert first[1] != second[1]
    assert first[2] != second[2]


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
