import json, pathlib, sys, tempfile, shutil, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import re


class TestRepositoryRules(unittest.TestCase):
    def files(self):
        return [p for p in ROOT.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"]

    def test_no_init_py(self):
        self.assertEqual([p for p in self.files() if p.name == "__init__.py"], [])

    def test_every_file_carries_an_item_number(self):
        pat = re.compile(r"\d{3}[._]\d{2}")
        bad = [str(p.relative_to(ROOT)) for p in self.files()
               if p.name != "README.md" and not pat.search(p.name)]
        self.assertEqual(bad, [])

    def test_no_dataset_files_packaged(self):
        self.assertEqual([p.name for p in self.files() if p.suffix in (".ckpt", ".parquet", ".tsv", ".jsonl")], [])

    def test_namespace_package_imports_without_initialiser(self):
        import importlib
        for m in ("prime.record_model_007_02", "prime.ledger_011_02", "prime.arc_orchestrator_008_02",
                  "prime.averitec_adapter_012_02"):
            importlib.import_module(m)


if __name__ == "__main__":
    unittest.main()
