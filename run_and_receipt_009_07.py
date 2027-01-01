"""Item 009.07 - run the suite programmatically and write a test receipt (no PASS without this file)."""
import argparse, hashlib, io, json, pathlib, platform, sys, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--environment", required=True)
    a = ap.parse_args()
    stream = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), pattern="test_*.py")
    res = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    files = sorted(p for p in ROOT.rglob("*") if p.is_file() and "__pycache__" not in p.parts
                   and p.name not in ("009.02_TEST_RECEIPT.json", "000.03_FILE_MANIFEST.json"))
    receipt = {
        "receipt_id": "009.02", "environment": a.environment, "python": sys.version.split()[0],
        "platform": platform.platform(), "command": "python -B -m unittest discover -s tests -p test_*.py",
        "tests_run": res.testsRun, "failures": len(res.failures), "errors": len(res.errors),
        "skipped": len(res.skipped), "result": "PASS" if res.wasSuccessful() else "FAIL",
        "scope": "TEST_ONLY lexical baseline; structure, fail-closed behaviour and synthetic regression only",
        "not_tested": ["official AVeriTeC or FEVER scores", "semantic accuracy", "MODE 1 promotion",
                       "signed controlled artefacts", "production qualification", "multi-claim runs"],
        "source_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
        "log": stream.getvalue().splitlines()[-60:],
    }
    out = ROOT / "009_SEMANTIC_TESTER" / "009.02_TEST_RECEIPT.json"
    out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(receipt["result"], res.testsRun, "tests ->", out)
    return 0 if res.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
