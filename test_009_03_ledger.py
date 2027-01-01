import json, pathlib, sys, tempfile, shutil, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from prime.ledger_011_02 import Ledger, LedgerError
from prime.record_model_007_02 import commit_candidate, make_candidate


def rec(seq):
    return commit_candidate(make_candidate("FR", 0, "s", "is", "t", "UNSPECIFIED", "s is t %d" % seq), seq)


class TestLedger(unittest.TestCase):
    def test_chain_verifies(self):
        L = Ledger(); L.append_record(rec(L.allocate_sequence())); L.append("EVENT", {"event": "x"})
        self.assertEqual(L.verify_chain(), (True, "OK"))

    def test_sequence_must_increase(self):
        L = Ledger(); L.append_record(rec(1))
        with self.assertRaises(LedgerError):
            L.append_record(rec(1))

    def test_tamper_detected(self):
        L = Ledger(); L.append_record(rec(1)); L.append("EVENT", {"event": "x"})
        L.rows[1]["payload"]["event"] = "y"
        self.assertFalse(L.verify_chain()[0])

    def test_record_payload_tamper_detected(self):
        L = Ledger(); L.append_record(rec(1))
        L.rows[0]["payload"]["record"]["RESULT"] = "changed"
        self.assertFalse(L.verify_chain()[0])

    def test_read_back(self):
        L = Ledger(); row = L.append_record(rec(1))
        self.assertEqual(L.read_back(row["row_no"])["row_hash"], row["row_hash"])


if __name__ == "__main__":
    unittest.main()
