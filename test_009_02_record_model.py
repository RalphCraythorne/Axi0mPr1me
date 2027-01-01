import json, pathlib, sys, tempfile, shutil, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from prime.record_model_007_02 import (FIELDS, RecordError, canonical_bytes, commit_candidate, make_candidate,
                                       record_hash, validate_record)


def good(seq=5):
    return {"SEQUENCE": seq, "LOCATION": "FR", "MODE": 0, "SOURCE": "Paris", "RELATION": "is",
            "TARGET": "capital", "QUANTITY": "UNSPECIFIED", "RESULT": "Paris is a capital",
            "OBSERVATION": "UNOBSERVED", "CAUSE": "NONE"}


class TestRecord(unittest.TestCase):
    def test_exactly_ten_fields_in_order(self):
        self.assertEqual(len(FIELDS), 10)
        b = canonical_bytes(good()).decode("utf-8")
        positions = [b.index('"%s"' % f) for f in FIELDS]
        self.assertEqual(positions, sorted(positions))

    def test_eleventh_field_rejected(self):
        r = good(); r["VERDICT"] = "x"
        with self.assertRaises(RecordError):
            validate_record(r)

    def test_missing_field_rejected(self):
        r = good(); del r["CAUSE"]
        with self.assertRaises(RecordError):
            validate_record(r)

    def test_mode_must_be_integer_0_or_1(self):
        for bad in (True, "0", 2, None, 0.0):
            r = good(); r["MODE"] = bad
            with self.assertRaises(RecordError):
                validate_record(r)

    def test_cause_must_be_none_or_earlier_sequence(self):
        r = good(5); r["CAUSE"] = 5
        with self.assertRaises(RecordError):
            validate_record(r)
        r["CAUSE"] = 4
        validate_record(r)

    def test_quantity_is_decimal_text_not_float(self):
        r = good(); r["QUANTITY"] = 3.5
        with self.assertRaises(RecordError):
            validate_record(r)
        r["QUANTITY"] = "-12.5"
        validate_record(r)

    def test_deterministic_hash_and_nfc(self):
        a, b = good(), good()
        a["RESULT"] = "caf\u00e9"; b["RESULT"] = "cafe\u0301"
        self.assertEqual(record_hash(a), record_hash(b))

    def test_candidate_has_no_sequence_until_committed(self):
        c = make_candidate("FR", 0, "a", "is", "b", "UNSPECIFIED", "a is b")
        self.assertIsNone(c["SEQUENCE"])
        self.assertEqual(commit_candidate(c, 1)["SEQUENCE"], 1)


if __name__ == "__main__":
    unittest.main()
