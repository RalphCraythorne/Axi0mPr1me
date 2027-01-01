"""PRIME engine 001 — RECEIVE, firing position 01 (SPINE).

MSSV authority: V2.0.0 OWNER-RATIFIED, §§3.1, 4, 4.2–4.4, 12.1–12.2.
File identity: proposed Item 007.10.
Execution profile: TEST_ONLY. This module is not a production binding.

RECEIVE captures exact original bytes. It does not decode, normalize, parse,
register, split, construct PRIME records, assign SEQUENCE, or assess truth.
"""

from __future__ import annotations

import codecs
import hashlib
import os
import sqlite3
import stat
from contextlib import contextmanager
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from typing import BinaryIO, Iterator

ENGINE_ID = "001"
ENGINE_NAME = "RECEIVE"
STEP_NO = 1
ENGINE_CLASS = "SPINE"
ENGINE_ACRONYM = "RCV"  # Filename alias only; not a canonical identity.
IMPLEMENTATION_VERSION = "0.1.1"
MSSV_VERSION = "2.0.0"
EXECUTION_PROFILE = "TEST_ONLY"

_RAW_DOMAIN = b"AXI0MPR1ME-RECEIVE-RAW-v1\0"
_REQUEST_DOMAIN = b"AXI0MPR1ME-RECEIVE-REQUEST-v1\0"
_RESULT_DOMAIN = b"AXI0MPR1ME-RECEIVE-RESULT-v1\0"
_CHARACTER_DOMAIN = b"AXI0MPR1ME-CHAR-v1\0"
_ZERO_HASH = bytes(32)


class ReceiveError(Exception):
    """Base class for RECEIVE failures."""


class ReceiveInputError(ReceiveError):
    """The supplied input or declared metadata is invalid."""


class ArtifactIntegrityError(ReceiveError):
    """A stored object does not match its content-addressed identity."""


class IdempotencyConflictError(ReceiveError):
    """An idempotency key was reused with different original bytes."""


class CharacterChainError(ReceiveError):
    """A requested character chain cannot be built without guessing/repair."""


@dataclass(frozen=True)
class ReceiveReceipt:
    """Execution result metadata; never part of the ten-field PRIME record."""

    canonical_engine_id: str
    canonical_step_no: int
    engine_name: str
    engine_class: str
    implementation_version: str
    mssv_version: str
    execution_profile: str
    outcome: str
    artifact_ref: str
    raw_bytes_sha256: str
    byte_length: int
    media_type: str | None
    declared_encoding: str | None
    request_hash: str
    result_hash: str
    before_state_hash: str
    after_state_hash: str
    idempotency_key_sha256: str | None
    idempotent_replay: bool
    character_chain_status: str


@dataclass(frozen=True)
class CharacterChainEntry:
    """One entry in the MSSV character-integrity chain."""

    index: int
    code_point: int
    utf8_bytes_hex: str
    previous_hash: str
    current_hash: str


@dataclass(frozen=True)
class CharacterChainSummary:
    count: int
    root_sha256: str
    entries: tuple[CharacterChainEntry, ...]


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _frame(value: bytes) -> bytes:
    """Unambiguous four-byte-length-prefixed byte string."""
    if len(value) > 0xFFFFFFFF:
        raise ReceiveInputError("FRAMED_VALUE_TOO_LARGE")
    return len(value).to_bytes(4, "big") + value


def _metadata_bytes(value: str | None) -> bytes:
    return b"\x00" if value is None else b"\x01" + value.encode("utf-8", errors="strict")


def _validate_optional_text(name: str, value: str | None) -> None:
    if value is not None and (not isinstance(value, str) or not value.strip()):
        raise ReceiveInputError(f"{name.upper()}_MUST_BE_NONEMPTY_TEXT_OR_NONE")


class RawArtifactStore:
    """Content-addressed, no-overwrite store for exact raw byte objects."""

    def __init__(self, root: str | os.PathLike[str]) -> None:
        self.root = Path(root)
        self.objects = self.root / "objects"
        self.objects.mkdir(parents=True, exist_ok=True)
        self.index_path = self.root / "receive_idempotency.sqlite3"
        self._initialize_index()

    @contextmanager
    def _connection(self, *, isolation_level: str | None = "") -> Iterator[sqlite3.Connection]:
        db = sqlite3.connect(
            self.index_path, timeout=30, isolation_level=isolation_level
        )
        try:
            yield db
        finally:
            db.close()

    def _initialize_index(self) -> None:
        with self._connection() as db:
            db.execute("PRAGMA synchronous=FULL")
            db.executescript(
                """
                CREATE TABLE IF NOT EXISTS receive_idempotency (
                    key_sha256 TEXT PRIMARY KEY CHECK(length(key_sha256) = 64),
                    raw_sha256 TEXT NOT NULL CHECK(length(raw_sha256) = 64),
                    receipt_json TEXT NOT NULL
                );
                CREATE TRIGGER IF NOT EXISTS receive_idempotency_no_update
                BEFORE UPDATE ON receive_idempotency
                BEGIN SELECT RAISE(ABORT, 'RECEIVE_IDEMPOTENCY_APPEND_ONLY'); END;
                CREATE TRIGGER IF NOT EXISTS receive_idempotency_no_delete
                BEFORE DELETE ON receive_idempotency
                BEGIN SELECT RAISE(ABORT, 'RECEIVE_IDEMPOTENCY_APPEND_ONLY'); END;
                """
            )

    def object_path(self, raw_sha256: str) -> Path:
        if len(raw_sha256) != 64 or any(c not in "0123456789abcdef" for c in raw_sha256):
            raise ReceiveInputError("INVALID_SHA256_OBJECT_ID")
        return self.objects / raw_sha256[:2] / f"{raw_sha256}.raw"

    def put(self, raw_bytes: bytes) -> tuple[str, str]:
        digest = _sha256(raw_bytes)
        destination = self.object_path(digest)
        destination.parent.mkdir(parents=True, exist_ok=True)

        try:
            # Exclusive creation prevents this engine from overwriting an object.
            with destination.open("xb") as handle:
                handle.write(raw_bytes)
                handle.flush()
                os.fsync(handle.fileno())
            try:
                destination.chmod(stat.S_IREAD)
            except OSError:
                # No-overwrite plus read-back hashing remains the actual control.
                pass
        except FileExistsError:
            existing = destination.read_bytes()
            if existing != raw_bytes or _sha256(existing) != digest:
                raise ArtifactIntegrityError("EXISTING_CONTENT_ADDRESSED_OBJECT_MISMATCH")

        # Read-after-write verification is mandatory before reporting FIRED.
        stored = destination.read_bytes()
        if len(stored) != len(raw_bytes) or _sha256(stored) != digest:
            raise ArtifactIntegrityError("RAW_ARTIFACT_READBACK_MISMATCH")
        return f"sha256:{digest}", digest

    def read_verified(self, artifact_ref: str) -> bytes:
        if not isinstance(artifact_ref, str) or not artifact_ref.startswith("sha256:"):
            raise ReceiveInputError("INVALID_ARTIFACT_REFERENCE")
        digest = artifact_ref[7:]
        path = self.object_path(digest)
        try:
            raw = path.read_bytes()
        except OSError as exc:
            raise ArtifactIntegrityError("RAW_ARTIFACT_UNAVAILABLE") from exc
        if _sha256(raw) != digest:
            raise ArtifactIntegrityError("RAW_ARTIFACT_HASH_MISMATCH")
        return raw

    def resolve_idempotency(
        self, key_sha256: str, raw_sha256: str
    ) -> dict[str, object] | None:
        with self._connection() as db:
            row = db.execute(
                "SELECT raw_sha256, receipt_json FROM receive_idempotency WHERE key_sha256 = ?",
                (key_sha256,),
            ).fetchone()
        if row is None:
            return None
        if row[0] != raw_sha256:
            raise IdempotencyConflictError(
                "IDEMPOTENCY_KEY_REUSED_WITH_DIFFERENT_RAW_BYTES"
            )
        import json

        return json.loads(row[1])

    def record_idempotency(
        self, key_sha256: str, raw_sha256: str, receipt: ReceiveReceipt
    ) -> tuple[dict[str, object], bool]:
        import json

        receipt_json = json.dumps(
            asdict(receipt), sort_keys=True, separators=(",", ":"), ensure_ascii=False
        )
        with self._connection(isolation_level=None) as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT raw_sha256, receipt_json FROM receive_idempotency WHERE key_sha256 = ?",
                (key_sha256,),
            ).fetchone()
            if row is not None:
                if row[0] != raw_sha256:
                    db.rollback()
                    raise IdempotencyConflictError(
                        "IDEMPOTENCY_KEY_REUSED_WITH_DIFFERENT_RAW_BYTES"
                    )
                db.commit()
                return json.loads(row[1]), True
            db.execute(
                "INSERT INTO receive_idempotency(key_sha256, raw_sha256, receipt_json) VALUES (?, ?, ?)",
                (key_sha256, raw_sha256, receipt_json),
            )
            db.commit()
        return asdict(receipt), False


class ReceiveEngine:
    """Canonical RECEIVE engine (ID 001, position 01, SPINE)."""

    canonical_engine_id = ENGINE_ID
    canonical_step_no = STEP_NO
    engine_name = ENGINE_NAME
    engine_class = ENGINE_CLASS
    implementation_version = IMPLEMENTATION_VERSION
    execution_profile = EXECUTION_PROFILE

    def __init__(
        self,
        store: RawArtifactStore,
        *,
        max_bytes: int | None = None,
    ) -> None:
        if max_bytes is not None and (type(max_bytes) is not int or max_bytes < 0):
            raise ReceiveInputError("MAX_BYTES_MUST_BE_NONNEGATIVE_INTEGER_OR_NONE")
        self.store = store
        self.max_bytes = max_bytes

    def receive_bytes(
        self,
        raw_bytes: bytes,
        *,
        media_type: str | None = None,
        declared_encoding: str | None = None,
        idempotency_key: str | None = None,
    ) -> ReceiveReceipt:
        if not isinstance(raw_bytes, bytes):
            raise ReceiveInputError(
                "RAW_INPUT_MUST_BE_BYTES; TEXT_ENCODING_MUST_BE_EXPLICITLY_PERFORMED_UPSTREAM"
            )
        _validate_optional_text("media_type", media_type)
        _validate_optional_text("declared_encoding", declared_encoding)
        if idempotency_key is not None and (
            not isinstance(idempotency_key, str) or not idempotency_key
        ):
            raise ReceiveInputError("IDEMPOTENCY_KEY_MUST_BE_NONEMPTY_TEXT_OR_NONE")
        if self.max_bytes is not None and len(raw_bytes) > self.max_bytes:
            raise ReceiveInputError("RAW_INPUT_EXCEEDS_CONFIGURED_MAX_BYTES")

        digest = _sha256(raw_bytes)
        key_hash = _sha256(idempotency_key.encode("utf-8")) if idempotency_key is not None else None
        if key_hash is not None:
            prior = self.store.resolve_idempotency(key_hash, digest)
            if prior is not None:
                prior_receipt = ReceiveReceipt(**prior)
                stored = self.store.read_verified(prior_receipt.artifact_ref)
                if stored != raw_bytes:
                    raise ArtifactIntegrityError("IDEMPOTENT_ARTIFACT_BYTES_DO_NOT_MATCH_REQUEST")
                return replace(prior_receipt, idempotent_replay=True)

        artifact_ref, stored_digest = self.store.put(raw_bytes)
        if stored_digest != digest:
            raise ArtifactIntegrityError("RAW_ARTIFACT_DIGEST_CHANGED_DURING_CAPTURE")
        media_bytes = _metadata_bytes(media_type)
        encoding_bytes = _metadata_bytes(declared_encoding)
        request_hash = _sha256(_REQUEST_DOMAIN + bytes.fromhex(digest) + _frame(media_bytes) + _frame(encoding_bytes))
        before_state_hash = _sha256(_RAW_DOMAIN + b"NO_PRIOR_RAW_ARTIFACT\0")
        after_state_hash = _sha256(_RESULT_DOMAIN + bytes.fromhex(digest) + len(raw_bytes).to_bytes(8, "big"))
        result_hash = _sha256(
            _RESULT_DOMAIN
            + bytes.fromhex(request_hash)
            + _frame(artifact_ref.encode("ascii"))
            + len(raw_bytes).to_bytes(8, "big")
            + bytes.fromhex(after_state_hash)
        )
        if media_type is not None and media_type.lower().startswith("text/"):
            chain_status = (
                "DEFERRED_UNTIL_REGISTER_SUPPLIES_INPUT_ID"
                if declared_encoding is not None
                else "NOT_BUILT_DECLARED_ENCODING_REQUIRED"
            )
        elif declared_encoding is not None:
            chain_status = "DEFERRED_UNTIL_REGISTER_SUPPLIES_INPUT_ID"
        else:
            chain_status = "NOT_APPLICABLE_OR_NOT_DECLARED_AS_TEXT"

        receipt = ReceiveReceipt(
            canonical_engine_id=ENGINE_ID,
            canonical_step_no=STEP_NO,
            engine_name=ENGINE_NAME,
            engine_class=ENGINE_CLASS,
            implementation_version=IMPLEMENTATION_VERSION,
            mssv_version=MSSV_VERSION,
            execution_profile=EXECUTION_PROFILE,
            outcome="FIRED",
            artifact_ref=artifact_ref,
            raw_bytes_sha256=digest,
            byte_length=len(raw_bytes),
            media_type=media_type,
            declared_encoding=declared_encoding,
            request_hash=request_hash,
            result_hash=result_hash,
            before_state_hash=before_state_hash,
            after_state_hash=after_state_hash,
            idempotency_key_sha256=key_hash,
            idempotent_replay=False,
            character_chain_status=chain_status,
        )
        if key_hash is not None:
            stored, replayed = self.store.record_idempotency(key_hash, digest, receipt)
            stored_receipt = ReceiveReceipt(**stored)
            existing = self.store.read_verified(stored_receipt.artifact_ref)
            if existing != raw_bytes:
                raise ArtifactIntegrityError("IDEMPOTENT_ARTIFACT_BYTES_DO_NOT_MATCH_REQUEST")
            return replace(stored_receipt, idempotent_replay=replayed)
        return receipt

    def receive_stream(
        self,
        stream: BinaryIO,
        *,
        media_type: str | None = None,
        declared_encoding: str | None = None,
        idempotency_key: str | None = None,
        chunk_size: int = 1024 * 1024,
    ) -> ReceiveReceipt:
        if type(chunk_size) is not int or chunk_size <= 0:
            raise ReceiveInputError("CHUNK_SIZE_MUST_BE_POSITIVE_INTEGER")
        chunks = bytearray()
        while True:
            chunk = stream.read(chunk_size)
            if not isinstance(chunk, bytes):
                raise ReceiveInputError("BINARY_STREAM_READ_MUST_RETURN_BYTES")
            if not chunk:
                break
            chunks.extend(chunk)
            if self.max_bytes is not None and len(chunks) > self.max_bytes:
                raise ReceiveInputError("RAW_INPUT_EXCEEDS_CONFIGURED_MAX_BYTES")
        return self.receive_bytes(
            bytes(chunks),
            media_type=media_type,
            declared_encoding=declared_encoding,
            idempotency_key=idempotency_key,
        )

    def receive_file(
        self,
        path: str | os.PathLike[str],
        *,
        media_type: str | None = None,
        declared_encoding: str | None = None,
        idempotency_key: str | None = None,
    ) -> ReceiveReceipt:
        with Path(path).open("rb") as handle:
            return self.receive_stream(
                handle,
                media_type=media_type,
                declared_encoding=declared_encoding,
                idempotency_key=idempotency_key,
            )


def build_character_chain(
    raw_bytes: bytes,
    *,
    declared_encoding: str,
    run_id: str,
    input_id: str,
) -> CharacterChainSummary:
    """Build the §12.2 chain after REGISTER supplies run_id and input_id.

    No encoding is guessed and no replacement decoding is performed. A
    Unicode decoding error raises CharacterChainError; the original bytes
    remain preserved by RECEIVE.
    """
    if not isinstance(raw_bytes, bytes):
        raise CharacterChainError("CHARACTER_CHAIN_INPUT_MUST_BE_BYTES")
    for name, value in (("declared_encoding", declared_encoding), ("run_id", run_id), ("input_id", input_id)):
        if not isinstance(value, str) or not value:
            raise CharacterChainError(f"{name.upper()}_REQUIRED")
    try:
        codec_name = codecs.lookup(declared_encoding).name
        text = raw_bytes.decode(codec_name, errors="strict")
    except (LookupError, UnicodeDecodeError) as exc:
        raise CharacterChainError("DECLARED_ENCODING_CANNOT_DECODE_RAW_BYTES_STRICTLY") from exc

    run_bytes = run_id.encode("utf-8", errors="strict")
    input_bytes = input_id.encode("utf-8", errors="strict")
    previous = _ZERO_HASH
    entries: list[CharacterChainEntry] = []
    for index, character in enumerate(text):
        code_point = ord(character)
        if 0xD800 <= code_point <= 0xDFFF:
            raise CharacterChainError("NON_SCALAR_UNICODE_VALUE_REJECTED")
        utf8_bytes = character.encode("utf-8", errors="strict")
        preimage = (
            _CHARACTER_DOMAIN
            + _frame(run_bytes)
            + _frame(input_bytes)
            + index.to_bytes(8, "big")
            + code_point.to_bytes(4, "big")
            + _frame(utf8_bytes)
            + previous
        )
        current = hashlib.sha256(preimage).digest()
        entries.append(
            CharacterChainEntry(
                index=index,
                code_point=code_point,
                utf8_bytes_hex=utf8_bytes.hex(),
                previous_hash=previous.hex(),
                current_hash=current.hex(),
            )
        )
        previous = current

    if entries:
        root = previous.hex()
    else:
        root = _sha256(
            _CHARACTER_DOMAIN + b"EMPTY\0" + _frame(run_bytes) + _frame(input_bytes)
        )
    return CharacterChainSummary(len(entries), root, tuple(entries))


def verify_character_chain(
    raw_bytes: bytes,
    summary: CharacterChainSummary,
    *,
    declared_encoding: str,
    run_id: str,
    input_id: str,
) -> bool:
    """Independently recompute a character chain and compare every entry."""
    expected = build_character_chain(
        raw_bytes,
        declared_encoding=declared_encoding,
        run_id=run_id,
        input_id=input_id,
    )
    return expected == summary
