import hashlib
import importlib.util
import pathlib
import sys
import unittest

PATH = pathlib.Path(__file__).with_name("007.14_POS05_READ_REA.py")
spec = importlib.util.spec_from_file_location("prime_read_rea", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)

class ReadEngineTests(unittest.TestCase):
    def setUp(self):
        self.engine = mod.ReadEngine()
        self.raw = "Café has 12 items. 東京!".encode("utf-8")
        self.source_hash = hashlib.sha256(b"upstream-converted-artifact").hexdigest()

    def test_metadata_identity(self):
        self.assertEqual((self.engine.canonical_step_no, self.engine.canonical_engine_id,
                          self.engine.engine_name, self.engine.engine_class), (5, "009", "READ", "SKILL"))

    def test_reads_words_numbers_and_punctuation(self):
        result = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        kinds = [t.token_type for t in result.tokens]
        self.assertIn("WORD", kinds); self.assertIn("NUMBER", kinds); self.assertIn("PUNCTUATION", kinds)
        self.assertEqual(result.token_count, len(result.tokens))

    def test_whitespace_preserved_as_tokens(self):
        r = self.engine.read_bytes(b"a  b\nc", source_sha256=self.source_hash)
        self.assertEqual([t.text for t in r.tokens], ["a", "  ", "b", "\n", "c"])

    def test_unicode_byte_and_codepoint_offsets(self):
        r = self.engine.read_bytes("é x".encode(), source_sha256=self.source_hash)
        self.assertEqual((r.tokens[0].start_codepoint, r.tokens[0].end_codepoint), (0, 1))
        self.assertEqual((r.tokens[0].start_utf8_byte, r.tokens[0].end_utf8_byte), (0, 2))

    def test_result_verifies(self):
        r = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        self.assertTrue(self.engine.verify_result(r))

    def test_result_tamper_detected(self):
        from dataclasses import replace
        r = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        bad = replace(r, token_count=r.token_count + 1)
        self.assertFalse(self.engine.verify_result(bad))

    def test_deterministic(self):
        a = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        b = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        self.assertEqual(a.to_json_bytes(), b.to_json_bytes())

    def test_invalid_utf8_rejected(self):
        with self.assertRaises(mod.ReadInputError):
            self.engine.read_bytes(b"\xff", source_sha256=self.source_hash)

    def test_non_nfc_rejected(self):
        with self.assertRaises(mod.ReadInputError):
            self.engine.read_bytes("e\u0301".encode(), source_sha256=self.source_hash)

    def test_unknown_parser_profile_rejected(self):
        with self.assertRaises(mod.ReadInputError):
            self.engine.read_bytes(self.raw, source_sha256=self.source_hash, parser_profile_id="AUTO")

    def test_bad_source_hash_rejected(self):
        with self.assertRaises(mod.ReadInputError):
            self.engine.read_bytes(self.raw, source_sha256="not-a-hash")

    def test_non_bytes_rejected(self):
        with self.assertRaises(mod.ReadInputError):
            self.engine.read_bytes("hello", source_sha256=self.source_hash)

    def test_nul_rejected(self):
        with self.assertRaises(mod.ReadInputError):
            self.engine.read_bytes(b"a\x00b", source_sha256=self.source_hash)

    def test_empty_input(self):
        r = self.engine.read_bytes(b"", source_sha256=self.source_hash)
        self.assertEqual(r.token_count, 0); self.assertTrue(self.engine.verify_result(r))

    def test_token_offsets_are_contiguous(self):
        r = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        for left, right in zip(r.tokens, r.tokens[1:]):
            self.assertEqual(left.end_codepoint, right.start_codepoint)
            self.assertEqual(left.end_utf8_byte, right.start_utf8_byte)

    def test_token_numbers_monotonic(self):
        r = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        self.assertEqual([x.token_no for x in r.tokens], list(range(1, r.token_count + 1)))

    def test_source_hash_bound_into_result(self):
        a = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        b = self.engine.read_bytes(self.raw, source_sha256="0" * 64)
        self.assertNotEqual(a.result_sha256, b.result_sha256)

    def test_text_hash_is_actual_input_hash(self):
        r = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        self.assertEqual(r.text_sha256, hashlib.sha256(self.raw).hexdigest())

    def test_json_roundtrip_shape(self):
        r = self.engine.read_bytes(self.raw, source_sha256=self.source_hash)
        data = __import__("json").loads(r.to_json_bytes())
        self.assertEqual(data["token_count"], len(data["tokens"]))
        self.assertEqual(data["parser_profile_id"], mod.PARSER_PROFILE_ID)

    def test_whole_punctuation_tokens(self):
        r = self.engine.read_bytes(b"?!...", source_sha256=self.source_hash)
        self.assertEqual([x.text for x in r.tokens], ["?", "!", ".", ".", "."])

    def test_underscores_and_apostrophes_in_words(self):
        r = self.engine.read_bytes("don't user_name".encode(), source_sha256=self.source_hash)
        words = [x.text for x in r.tokens if x.token_type == "WORD"]
        self.assertEqual(words, ["don't", "user_name"])

if __name__ == "__main__":
    unittest.main()
