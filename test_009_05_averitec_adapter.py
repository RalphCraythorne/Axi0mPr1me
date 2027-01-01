import json, pathlib, sys, tempfile, shutil, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import io, contextlib
from prime import averitec_adapter_012_02 as ad
from prime import averitec_cli_012_03 as cli
from prime.artefact_loader_013_20 import load_artefacts

SAMPLE = json.loads((ROOT / "012_INPUT_REASONING_WORKBENCH" / "012.10_SAMPLE_CLAIMS_SYNTHETIC.json").read_text(encoding="utf-8"))
FIXED = lambda: "1970-01-01T00:00:00Z"


class TestAdapter(unittest.TestCase):
    def test_regression_on_synthetic_claims(self):
        sub, rec, fail = ad.predict(SAMPLE, clock=FIXED)
        self.assertEqual(fail, [])
        self.assertEqual([s["pred_label"] for s in sub],
                         ["Supported", "Refuted", "Supported", "Refuted", "Not Enough Evidence",
                          "Conflicting Evidence/Cherry-picking", "Not Enough Evidence", "Not Enough Evidence"])
        self.assertEqual(ad.validate_submission(sub), [])

    def test_gold_fields_never_reach_prime(self):
        item = dict(SAMPLE[0], label="Refuted", justification="SECRET", questions=[{"question": "SECRET"}])
        seen = []
        def runner(req, **kw):
            seen.append(req)
            from prime.arc_orchestrator_008_02 import run
            return run(req, **kw)
        a, _, _ = ad.predict([item], runner=runner, clock=FIXED)
        self.assertEqual(set(seen[0]), {"claim", "location", "evidence_docs"})
        self.assertNotIn("SECRET", json.dumps(seen[0]))
        b, _, _ = ad.predict([SAMPLE[0]], clock=FIXED)
        self.assertEqual(a, b)

    def test_adapter_has_no_verdict_logic(self):
        def runner(req, **kw):
            from prime.arc_orchestrator_008_02 import run
            r = run(req, **kw); r["assessment"] = "REFUTES"; return r
        sub, _, _ = ad.predict([SAMPLE[0]], runner=runner, clock=FIXED)
        self.assertEqual(sub[0]["pred_label"], "Refuted")

    def test_failed_prime_run_is_not_exported(self):
        def runner(req, **kw):
            return {"status": "FAILED", "assessment": None, "mode": 0, "test_only": True, "errors": []}
        sub, rec, fail = ad.predict([SAMPLE[0]], runner=runner, clock=FIXED)
        self.assertEqual(sub, []); self.assertEqual(len(fail), 1)

    def test_deterministic_submission(self):
        a = json.dumps(ad.predict(SAMPLE, clock=FIXED)[0], sort_keys=True)
        b = json.dumps(ad.predict(SAMPLE, clock=FIXED)[0], sort_keys=True)
        self.assertEqual(a, b)

    def test_cli_run_and_validate(self):
        import tempfile
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            out, rec = tmp / "s.json", tmp / "r.json"
            with contextlib.redirect_stdout(io.StringIO()):
                code = cli.main(["run", "--input", str(ROOT / "012_INPUT_REASONING_WORKBENCH" / "012.10_SAMPLE_CLAIMS_SYNTHETIC.json"),
                                 "--output", str(out), "--receipts", str(rec), "--fixed-clock"])
                self.assertEqual(code, 0)
                self.assertEqual(cli.main(["validate", "--input", str(out)]), 0)
            r = json.loads(rec.read_text(encoding="utf-8"))
            self.assertEqual(r["benchmark_score"], "NOT_CALCULATED")
        finally:
            import shutil; shutil.rmtree(tmp)

    def test_invalid_submission_detected(self):
        self.assertTrue(ad.validate_submission([{"claim_id": 1, "claim": "x", "pred_label": "Maybe", "evidence": []}]))


if __name__ == "__main__":
    unittest.main()
