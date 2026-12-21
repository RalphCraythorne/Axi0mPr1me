import json, tempfile, unittest
from pathlib import Path
from workbench.governance import initialise
from workbench.ledger import append_event, verify_ledger
from workbench.catalog import ast_catalog, inventory
from workbench.contracts import create_contract, validate_contract
from workbench.troubleshooter import hypotheses
from workbench.matrix import create_matrix

class WorkbenchTests(unittest.TestCase):
    def test_initialise_is_repeatable(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            first = initialise(root); second = initialise(root)
            self.assertTrue((root / "state" / "governance.json").exists())
            self.assertEqual(second["created"], [])

    def test_ledger_chain(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); initialise(root)
            append_event(root, "TEST", {"x": 1})
            append_event(root, "TEST", {"x": 2})
            self.assertTrue(verify_ledger(root)["valid"])

    def test_ledger_detects_tamper(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); initialise(root)
            append_event(root, "TEST", {"x": 1})
            p = root / "evidence" / "ledger.jsonl"
            row = json.loads(p.read_text()); row["details"]["x"] = 9
            p.write_text(json.dumps(row) + "\n")
            self.assertFalse(verify_ledger(root)["valid"])

    def test_ast_parse_and_syntax_error(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); (root / "ok.py").write_text("def f(x): return x\n")
            (root / "bad.py").write_text("def broken(:\n")
            result = ast_catalog(root)
            self.assertEqual(result["status"], "PARTIAL")
            self.assertEqual(len(result["syntax_errors"]), 1)

    def test_inventory_hashes(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); (root / "a.txt").write_text("abc")
            result = inventory(root)
            self.assertEqual(result["files"], 1)
            self.assertIsNotNone(result["records"][0]["sha256"])

    def test_contract_validation(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "contract.json"
            create_contract(p, "cap", "description", "pkg:run", "returns 1")
            self.assertTrue(validate_contract(p)[0])

    def test_diagnosis_is_not_root_cause_claim(self):
        result = hypotheses("SQL query failed because title column missing")
        self.assertEqual(result["status"], "HYPOTHESES_ONLY")
        self.assertFalse(result["root_cause_verified"])

    def test_missing_source_is_blocked(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "matrix.json"
            result = create_matrix(p, [{"id": "A", "claim": "unknown"}])
            self.assertEqual(result["items"][0]["status"], "BLOCKED_SOURCE_TEXT")

if __name__ == "__main__":
    unittest.main()
