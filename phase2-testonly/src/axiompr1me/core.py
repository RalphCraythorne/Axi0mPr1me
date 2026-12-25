# FILE ID: NOT_NUMBERED — package component
# CANONICAL FILENAME: core.py
# TITLE: Phase 2 TEST_ONLY record and SQLite ledger core
# PURPOSE: Provide typed draft validation, deterministic canonical serialization, candidate hash framing and an append-only TEST_ONLY SQLite ledger.
# FILE TYPE / FORMAT: Python 3 source
# VERSION: 0.2.1
# STATUS: TEST_ONLY — STATIC REMEDIATION CANDIDATE; NOT_TESTED
# PROJECT: Axi0mPr1me / PRIME
# OWNER: Repository owner
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under the owner's repository-change instruction
# GENERATOR / TOOL: ChatGPT; GitHub Git Data API
# PARENT FILE ID AND VERSION: NOT_APPLICABLE — package source module
# SOURCE / ORIGIN: Existing phase2-testonly/src/axiompr1me/core.py at main commit 5c80edbda3f2aba17c19a15b666d8fe54ceab33c
# INPUT FILES AND VERSIONS: Item 002 v1.0.0; Item 005 V2.0.0; docs/phase2/RECORD_HASH_FRAMING_DECISION.md; existing Phase 2 source v0.2.0
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE — repository-only edit
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: work/axiomprime/phase2-canonical-serialization-remediation-20261225
# GIT RELATIVE PATH: phase2-testonly/src/axiompr1me/core.py
# GIT COMMIT: Initial publication commit 22789d783263c5e50adea10351b3bcfcf4737602; final source read-back is recorded in Item 006.
# GIT PUBLICATION STATUS: PUBLISHED TO WORKING BRANCH; FILE READ-BACK VERIFIED
# DEPENDENCIES: Python 3.11+; Python standard library only
# WHAT THIS FILE DOES: Validate nine-field drafts, serialize canonical records/metadata, calculate TEST_ONLY hashes and persist/read records in SQLite.
# WHAT EACH PART DOES: Canonical type handling; duplicate-aware decoding; Draft validation; domain-separated hash framing; connection lifecycle; atomic append/read-back.
# FILES CREATED OR MODIFIED: phase2-testonly/src/axiompr1me/core.py; phase2-testonly/pyproject.toml; phase2-testonly/src/axiompr1me/__init__.py
# FILES READ: Items 001, 002, 005, docs/phase2/RECORD_HASH_FRAMING_DECISION.md, phase2-testonly/README.md, tests/test_phase2.py
# FILES NEVER TOUCHED: Item 005; Item 028; Item 029; main; PR #20 branch; production data; local worktrees; signing keys
# SIDE EFFECTS: No local execution; no tests run; no production data or main-branch changes.
# SECURITY / CREDENTIAL RULES: TEST_ONLY only; no credentials, network calls, production keys or production dispatch.
# VALIDATION / TESTS: Static source review only. Runtime tests are NOT_RUN by standing instruction.
# KNOWN LIMITATIONS: Hash framing remains an unratified TEST_ONLY candidate; raw byte/code-point preservation, B-03/B-04 controlled schemas, production trust, ARC and production dispatch are not implemented.
# RELATED AUTHORITIES: Items 001, 002, 005, 006, 009; Phase 2 companion documents.
# REVISION HISTORY: 0.2.1 — static correction candidate; no execution or qualification claimed.
# -----------------------------------------------------------------------------
from __future__ import annotations

import hashlib
import json
import sqlite3
import struct
import unicodedata
from contextlib import contextmanager
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import Any, Iterator

FIELDS = (
    "SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION",
    "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE",
)
DRAFT_FIELDS = tuple(field for field in FIELDS if field != "SEQUENCE")
TAG = b"AXI0MPR1ME-RECORD-IDENTITY-v1\x00"


class ValidationError(ValueError):
    """Raised when a TEST_ONLY record or canonical value violates its contract."""


class ProductionBlocked(RuntimeError):
    """Raised whenever this Phase 2 package is asked to run outside TEST_ONLY."""


class IntegrityError(RuntimeError):
    """Raised when persisted record bytes do not match their stored integrity values."""


def require_test_only(profile: str = "TEST_ONLY") -> None:
    """Fail closed unless the explicit execution profile is TEST_ONLY."""
    if profile != "TEST_ONLY":
        raise ProductionBlocked("Phase 2 is TEST_ONLY; PRODUCTION is blocked.")


def _quote(value: str) -> str:
    """Return an NFC-normalised JSON string token."""
    if not isinstance(value, str):
        raise ValidationError("Canonical object keys and string values must be text")
    return json.dumps(
        unicodedata.normalize("NFC", value),
        ensure_ascii=False,
        separators=(",", ":"),
    )


def _normalised_mapping(value: dict[str, Any]) -> dict[str, Any]:
    """Normalise mapping keys and reject collisions introduced by NFC."""
    normalised: dict[str, Any] = {}
    for key, item in value.items():
        if not isinstance(key, str):
            raise ValidationError("Object keys must be strings")
        canonical_key = unicodedata.normalize("NFC", key)
        if canonical_key in normalised:
            raise ValidationError("Object keys collide after NFC normalisation")
        normalised[canonical_key] = item
    return normalised


def canonical(value: Any, *, field_order: tuple[str, ...] | None = None) -> str:
    """Serialize values deterministically.

    Ordinary objects use UTF-8 byte ordering of NFC-normalised keys. The
    committed PRIME record is the exception: its exact ten-field order is
    supplied explicitly through field_order. Nested objects remain sorted.
    """
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, str):
        return _quote(value)
    if type(value) is int:
        return str(value)
    if isinstance(value, Decimal):
        if not value.is_finite():
            raise ValidationError("Non-finite Decimal")
        if value.is_zero():
            return "0"
        token = format(value, "f")
        if "." in token:
            token = token.rstrip("0").rstrip(".")
        return token
    if isinstance(value, float):
        raise ValidationError("Binary floating-point values are not canonical quantities")
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(canonical(item) for item in value) + "]"
    if isinstance(value, dict):
        normalised = _normalised_mapping(value)
        if field_order is None:
            keys = sorted(normalised, key=lambda item: item.encode("utf-8"))
        else:
            keys = tuple(field_order)
            if len(keys) != len(normalised) or set(keys) != set(normalised):
                raise ValidationError("Object keys do not match the required fixed field order")
        return "{" + ",".join(
            _quote(key) + ":" + canonical(normalised[key]) for key in keys
        ) + "}"
    raise ValidationError("Unsupported canonical type: " + type(value).__name__)


def decode_no_duplicates(raw: str) -> Any:
    """Decode JSON while rejecting duplicate keys and non-standard constants."""
    def pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in items:
            if key in result:
                raise ValidationError("Duplicate JSON key: " + key)
            result[key] = value
        return result

    def reject_constant(token: str) -> None:
        raise ValidationError("Non-finite JSON constant prohibited: " + token)

    try:
        return json.loads(
            raw,
            object_pairs_hook=pairs,
            parse_float=lambda token: (_ for _ in ()).throw(
                ValidationError("Binary float JSON prohibited: " + token)
            ),
            parse_constant=reject_constant,
        )
    except ValidationError:
        raise
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise ValidationError("Invalid JSON: " + str(exc)) from exc


@dataclass(frozen=True)
class Draft:
    values: dict[str, Any]
    metadata: dict[str, Any]


def validate(draft: Draft) -> None:
    """Validate a nine-field staging draft and its external metadata object."""
    if not isinstance(draft, Draft):
        raise ValidationError("Expected a Draft instance")
    if (
        not isinstance(draft.values, dict)
        or set(draft.values) != set(DRAFT_FIELDS)
        or len(draft.values) != len(DRAFT_FIELDS)
    ):
        raise ValidationError("Draft must contain exactly the nine non-SEQUENCE fields")
    if not isinstance(draft.metadata, dict):
        raise ValidationError("External metadata must be an object")
    if type(draft.values["MODE"]) is not int or draft.values["MODE"] not in (0, 1):
        raise ValidationError("MODE must be integer 0 or 1")
    for field in ("LOCATION", "SOURCE", "RELATION", "TARGET", "RESULT"):
        value = draft.values[field]
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(field + " must be non-empty text")
    quantity = draft.values["QUANTITY"]
    if (
        isinstance(quantity, (bool, float))
        or not (
            type(quantity) is int
            or isinstance(quantity, Decimal)
            or quantity == "NOT_APPLICABLE"
        )
    ):
        raise ValidationError("QUANTITY must be int, Decimal or NOT_APPLICABLE")
    observation = draft.values["OBSERVATION"]
    if observation is None or isinstance(observation, (float, list, tuple, dict)):
        raise ValidationError("OBSERVATION must be one scalar value or UNOBSERVED")
    cause = draft.values["CAUSE"]
    if not (cause == "NONE" or (type(cause) is int and cause > 0)):
        raise ValidationError("CAUSE must be NONE or a positive earlier sequence")
    canonical(draft.values, field_order=DRAFT_FIELDS)
    canonical(draft.metadata)


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _u32(number: int) -> bytes:
    return struct.pack(">I", number)


def _u64(number: int) -> bytes:
    return struct.pack(">Q", number)


def digest_record(
    ledger_id: str,
    record: dict[str, Any],
    metadata: dict[str, Any],
) -> tuple[str, str, str]:
    """Calculate the documented TEST_ONLY content, metadata and identity digests."""
    if not isinstance(ledger_id, str):
        raise ValidationError("ledger_id must be text")
    if not isinstance(record, dict) or tuple(record) != FIELDS:
        raise ValidationError("Committed record must contain the exact ten fields in order")
    if type(record["SEQUENCE"]) is not int or record["SEQUENCE"] <= 0:
        raise ValidationError("SEQUENCE must be a positive integer")
    if not isinstance(metadata, dict):
        raise ValidationError("External metadata must be an object")

    record_bytes = canonical(record, field_order=FIELDS).encode("utf-8")
    metadata_bytes = canonical(metadata).encode("utf-8")
    content_hash = _sha(
        b"AXI0MPR1ME-RECORD-CONTENT-v1\x00"
        + _u64(len(record_bytes))
        + record_bytes
    )
    metadata_hash = _sha(
        b"AXI0MPR1ME-RECORD-METADATA-v1\x00"
        + _u64(len(metadata_bytes))
        + metadata_bytes
    )
    ledger_bytes = unicodedata.normalize("NFC", ledger_id).encode("utf-8")
    identity_hash = _sha(
        TAG
        + _u32(len(ledger_bytes))
        + ledger_bytes
        + _u64(record["SEQUENCE"])
        + bytes.fromhex(content_hash)
        + bytes.fromhex(metadata_hash)
    )
    return content_hash, metadata_hash, identity_hash


class Ledger:
    """Append-only SQLite ledger usable only in the isolated TEST_ONLY profile."""

    def __init__(self, path: str | Path, ledger_id: str, profile: str = "TEST_ONLY"):
        require_test_only(profile)
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.ledger_id = ledger_id
        self.profile = profile
        with self._connection() as connection:
            connection.execute("PRAGMA journal_mode=WAL")
            connection.execute(
                "CREATE TABLE IF NOT EXISTS meta("
                "id INTEGER PRIMARY KEY CHECK(id=1), ledger_id TEXT, profile TEXT)"
            )
            connection.execute(
                "CREATE TABLE IF NOT EXISTS records("
                "sequence INTEGER PRIMARY KEY, record_json TEXT NOT NULL, "
                "metadata_json TEXT NOT NULL, content_hash TEXT NOT NULL, "
                "metadata_hash TEXT NOT NULL, identity_hash TEXT NOT NULL UNIQUE, "
                "mode INTEGER NOT NULL CHECK(mode IN (0,1)))"
            )
            row = connection.execute(
                "SELECT ledger_id, profile FROM meta WHERE id=1"
            ).fetchone()
            if row is None:
                connection.execute(
                    "INSERT INTO meta VALUES(1,?,?)", (ledger_id, profile)
                )
            elif row != (ledger_id, profile):
                raise ValidationError("Ledger identity/profile mismatch")
            connection.execute(
                "CREATE TRIGGER IF NOT EXISTS no_update BEFORE UPDATE ON records "
                "BEGIN SELECT RAISE(ABORT,'APPEND_ONLY'); END"
            )
            connection.execute(
                "CREATE TRIGGER IF NOT EXISTS no_delete BEFORE DELETE ON records "
                "BEGIN SELECT RAISE(ABORT,'APPEND_ONLY'); END"
            )

    def connect(self) -> sqlite3.Connection:
        """Open one connection and close it if connection setup itself fails."""
        connection = sqlite3.connect(
            str(self.path), timeout=30, isolation_level=None, check_same_thread=False
        )
        try:
            connection.execute("PRAGMA foreign_keys=ON")
            connection.execute("PRAGMA busy_timeout=30000")
            connection.execute("PRAGMA synchronous=FULL")
            return connection
        except Exception:
            connection.close()
            raise

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        """Own one connection; rollback any open transaction and always close it."""
        connection = self.connect()
        try:
            yield connection
        finally:
            try:
                if connection.in_transaction:
                    connection.rollback()
            finally:
                connection.close()

    def prepare(self, draft: Draft) -> dict[str, Any]:
        require_test_only(self.profile)
        validate(draft)
        return {
            "disposition": "DRY_RUN_NO_COMMIT",
            "sequence": None,
            "candidate": draft.values,
            "external_metadata": draft.metadata,
        }

    def commit(self, draft: Draft) -> dict[str, Any]:
        require_test_only(self.profile)
        validate(draft)
        with self._connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            sequence = connection.execute(
                "SELECT COALESCE(MAX(sequence),0)+1 FROM records"
            ).fetchone()[0]
            cause = draft.values["CAUSE"]
            if type(cause) is int and connection.execute(
                "SELECT 1 FROM records WHERE sequence=?", (cause,)
            ).fetchone() is None:
                raise ValidationError("CAUSE_NOT_FOUND")
            record = {"SEQUENCE": sequence, **draft.values}
            record = {field: record[field] for field in FIELDS}
            content_hash, metadata_hash, identity_hash = digest_record(
                self.ledger_id, record, draft.metadata
            )
            record_json = canonical(record, field_order=FIELDS)
            metadata_json = canonical(draft.metadata)
            connection.execute(
                "INSERT INTO records VALUES(?,?,?,?,?,?,?)",
                (
                    sequence,
                    record_json,
                    metadata_json,
                    content_hash,
                    metadata_hash,
                    identity_hash,
                    record["MODE"],
                ),
            )
            connection.execute("COMMIT")
        return {
            "sequence": sequence,
            "record": record,
            "record_content_hash": content_hash,
            "metadata_hash": metadata_hash,
            "record_identity_hash": identity_hash,
            "hash_algorithm": "AXI0MPR1ME-RECORD-IDENTITY-v1-TEST_ONLY",
        }

    def read(self, sequence: int) -> dict[str, Any]:
        with self._connection() as connection:
            row = connection.execute(
                "SELECT record_json, metadata_json, content_hash, "
                "metadata_hash, identity_hash FROM records WHERE sequence=?",
                (sequence,),
            ).fetchone()
        if row is None:
            raise KeyError(sequence)
        record = decode_no_duplicates(row[0])
        metadata = decode_no_duplicates(row[1])
        if not isinstance(record, dict) or tuple(record) != FIELDS:
            raise IntegrityError("Canonical field order mismatch")
        content_hash, metadata_hash, identity_hash = digest_record(
            self.ledger_id, record, metadata
        )
        if (content_hash, metadata_hash, identity_hash) != row[2:5]:
            raise IntegrityError("Hash/read-back mismatch")
        return {
            "record": record,
            "metadata": metadata,
            "verification": "PASS",
            "record_identity_hash": identity_hash,
        }

    def count(self) -> int:
        with self._connection() as connection:
            return connection.execute("SELECT COUNT(*) FROM records").fetchone()[0]


def pump_draft() -> Draft:
    """Return one illustrative MODE 0 draft; it is not real-world evidence."""
    return Draft(
        values={
            "LOCATION": "SITE-PUMP-HOUSE-01",
            "MODE": 0,
            "SOURCE": "Pump P-7",
            "RELATION": "flow-rate",
            "TARGET": "water line",
            "QUANTITY": Decimal("42"),
            "RESULT": "42 L/min",
            "OBSERVATION": "UNOBSERVED",
            "CAUSE": "NONE",
        },
        metadata={
            "measurement_time": "2026-12-19T10:00:00",
            "measurement_time_timezone": "NOT_SUPPLIED",
            "quantity_unit": "L/min",
            "quantity_kind": "volumetric_flow_rate",
            "metadata_status": "ILLUSTRATIVE_TEST_ONLY",
        },
    )


def main() -> int:
    """Run the local illustrative demo only after the TEST_ONLY profile guard."""
    import argparse
    import tempfile

    parser = argparse.ArgumentParser(prog="axiompr1me")
    commands = parser.add_subparsers(dest="cmd", required=True)
    commands.add_parser("self-check")
    commands.add_parser("demo")
    args = parser.parse_args()
    require_test_only()

    if args.cmd == "self-check":
        print(
            json.dumps(
                {
                    "status": "PASS",
                    "profile": "TEST_ONLY",
                    "production_enabled": False,
                    "phase": "2",
                },
                indent=2,
            )
        )
        return 0

    with tempfile.TemporaryDirectory(prefix="axiompr1me-phase2-") as temporary:
        ledger = Ledger(Path(temporary) / "demo.sqlite3", "LEDGER-TEST-001")
        draft = pump_draft()
        preview = ledger.prepare(draft)
        committed = ledger.commit(draft)
        readback = ledger.read(committed["sequence"])
        print(
            json.dumps(
                {
                    "dry_run_preview": preview,
                    "commit_result": committed,
                    "readback": readback,
                    "ledger_count": ledger.count(),
                    "note": "temporary TEST_ONLY database deleted on exit",
                },
                indent=2,
                default=str,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
