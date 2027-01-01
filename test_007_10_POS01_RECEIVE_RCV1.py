from __future__ import annotations

import hashlib
import io
import tempfile
import unittest
from pathlib import Path

import importlib.util
import sys

MODULE_PATH = Path(__file__).with_name("007.10_POS01_RECEIVE_RCV.py")
_spec = importlib.util.spec_from_file_location("prime_receive_007_10", MODULE_PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError("Cannot load RECEIVE implementation")
receive = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = receive
_spec.loader.exec_module(receive)


class ReceiveEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.store = receive.RawArtifactStore(self.root / "raw-store")
        self.engine = receive.ReceiveEngine(self.store)

    def test_canonical_identity_and_fired_outcome(self) -> None:
        result = self.engine.receive_bytes(b"hello")
        self.assertEqual(result.canonical_engine_id, "001")
        self.assertEqual(result.canonical_step_no, 1)
        self.assertEqual(result.engine_name, "RECEIVE")
        self.assertEqual(result.engine_class, "SPINE")
        self.assertEqual(result.outcome, "FIRED")
        self.assertEqual(result.execution_profile, "TEST_ONLY")

    def test_exact_bytes_and_sha256_are_preserved(self) -> None:
        original = b"first\r\nsecond\n\x00\xff\x80"
        result = self.engine.receive_bytes(original, media_type="application/octet-stream")
        self.assertEqual(self.store.read_verified(result.artifact_ref), original)
        self.assertEqual(result.raw_bytes_sha256, hashlib.sha256(original).hexdigest())
        self.assertEqual(result.byte_length, len(original))

    def test_line_endings_are_not_normalized(self) -> None:
        original = b"a\r\nb\rc\n"
        result = self.engine.receive_bytes(original, media_type="text/plain", declared_encoding="utf-8")
        self.assertEqual(self.store.read_verified(result.artifact_ref), original)
        self.assertEqual(result.character_chain_status, "DEFERRED_UNTIL_REGISTER_SUPPLIES_INPUT_ID")

    def test_invalid_utf8_is_preserved_without_replacement(self) -> None:
        original = b"valid\xff\xfeinvalid"
        result = self.engine.receive_bytes(original, media_type="text/plain", declared_encoding="utf-8")
        self.assertEqual(self.store.read_verified(result.artifact_ref), original)
        self.assertNotIn(b"\xef\xbf\xbd", self.store.read_verified(result.artifact_ref))

    def test_text_input_is_rejected_without_implicit_encoding(self) -> None:
        with self.assertRaises(receive.ReceiveInputError):
            self.engine.receive_bytes("do not silently encode")  # type: ignore[arg-type]

    def test_empty_byte_input_is_valid_and_preserved(self) -> None:
        result = self.engine.receive_bytes(b"")
        self.assertEqual(result.byte_length, 0)
        self.assertEqual(self.store.read_verified(result.artifact_ref), b"")
        self.assertEqual(result.raw_bytes_sha256, hashlib.sha256(b"").hexdigest())

    def test_binary_stream_capture(self) -> None:
        original = b"stream\x00bytes\r\n"
        result = self.engine.receive_stream(io.BytesIO(original), chunk_size=3)
        self.assertEqual(self.store.read_verified(result.artifact_ref), original)

    def test_file_capture_uses_binary_read(self) -> None:
        original = b"file\r\nbytes\x00\xff"
        source = self.root / "input.bin"
        source.write_bytes(original)
        result = self.engine.receive_file(source)
        self.assertEqual(self.store.read_verified(result.artifact_ref), original)

    def test_same_idempotency_key_and_bytes_returns_original_result(self) -> None:
        first = self.engine.receive_bytes(
            b"same", media_type="text/plain", declared_encoding="utf-8", idempotency_key="k-1"
        )
        replay = self.engine.receive_bytes(
            b"same", media_type="application/octet-stream", idempotency_key="k-1"
        )
        self.assertTrue(replay.idempotent_replay)
        self.assertEqual(replay.raw_bytes_sha256, first.raw_bytes_sha256)
        self.assertEqual(replay.request_hash, first.request_hash)
        # Idempotency returns the original metadata/result, not a replacement.
        self.assertEqual(replay.media_type, "text/plain")
        self.assertEqual(replay.declared_encoding, "utf-8")

    def test_idempotency_survives_store_reopen(self) -> None:
        first = self.engine.receive_bytes(b"persisted", idempotency_key="persistent-key")
        reopened_store = receive.RawArtifactStore(self.root / "raw-store")
        reopened_engine = receive.ReceiveEngine(reopened_store)
        replay = reopened_engine.receive_bytes(b"persisted", idempotency_key="persistent-key")
        self.assertTrue(replay.idempotent_replay)
        self.assertEqual(replay.artifact_ref, first.artifact_ref)

    def test_reused_idempotency_key_with_different_bytes_fails(self) -> None:
        self.engine.receive_bytes(b"first", idempotency_key="one-key")
        with self.assertRaises(receive.IdempotencyConflictError):
            self.engine.receive_bytes(b"second", idempotency_key="one-key")

    def test_readback_detects_tampered_raw_artifact(self) -> None:
        result = self.engine.receive_bytes(b"tamper-check")
        path = self.store.object_path(result.raw_bytes_sha256)
        path.chmod(0o600)
        path.write_bytes(b"tampered")
        with self.assertRaises(receive.ArtifactIntegrityError):
            self.store.read_verified(result.artifact_ref)

    def test_size_limit_fails_before_capture(self) -> None:
        limited = receive.ReceiveEngine(self.store, max_bytes=3)
        with self.assertRaises(receive.ReceiveInputError):
            limited.receive_bytes(b"four")
        self.assertFalse(any((self.root / "raw-store" / "objects").rglob("*.raw")))

    def test_character_chain_is_deterministic_and_bound_to_ids(self) -> None:
        original = "A€\n".encode("utf-8")
        chain = receive.build_character_chain(
            original, declared_encoding="utf-8", run_id="RUN-1", input_id="INPUT-1"
        )
        self.assertEqual(chain.count, 3)
        self.assertTrue(receive.verify_character_chain(
            original, chain, declared_encoding="utf-8", run_id="RUN-1", input_id="INPUT-1"
        ))
        self.assertFalse(receive.verify_character_chain(
            original, chain, declared_encoding="utf-8", run_id="RUN-2", input_id="INPUT-1"
        ))

    def test_character_chain_never_uses_replacement_decoding(self) -> None:
        with self.assertRaises(receive.CharacterChainError):
            receive.build_character_chain(
                b"bad\xff", declared_encoding="utf-8", run_id="R", input_id="I"
            )

    def test_character_chain_requires_declared_encoding(self) -> None:
        with self.assertRaises(receive.CharacterChainError):
            receive.build_character_chain(
                b"text", declared_encoding="", run_id="R", input_id="I"
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
