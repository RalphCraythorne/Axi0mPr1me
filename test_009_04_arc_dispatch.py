import json, pathlib, sys, tempfile, shutil, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import json
from prime import engines_007_04 as eng
from prime.arc_orchestrator_008_02 import run
from prime.artefact_loader_013_20 import load_artefacts
from prime.ledger_011_02 import Ledger

REQ = {"claim": "The Eiffel Tower is 330 metres tall.", "location": "FR",
       "evidence_docs": [{"url": "https://example.org/e", "text": "The Eiffel Tower is 330 metres tall including its antennas."}]}


class TestARC(unittest.TestCase):
    def setUp(self):
        self.art = load_artefacts()

    def test_all_39_positions_once_in_order(self):
        r = run(REQ, art=self.art)
        self.assertEqual(r["status"], "COMPLETED")
        self.assertEqual([s["step"] for s in r["slots"]], list(range(1, 40)))
        self.assertEqual([s["engine_id"] for s in r["slots"]], [o["engine_id"] for o in self.art.firing_order])

    def test_open_and_close_events_bracket_the_run(self):
        L = Ledger(); run(REQ, ledger=L, art=self.art)
        ev = [r["payload"].get("event") for r in L.rows if r["kind"] == "EVENT"]
        self.assertEqual(ev[0], "OPEN"); self.assertEqual(ev[-1], "CLOSE_AND_VERIFY")
        self.assertEqual(ev.count("SLOT"), 39)

    def test_mandatory_all_fire_and_skips_have_registered_reasons(self):
        r = run(REQ, art=self.art)
        for s in r["slots"]:
            if s["criticality"] == "MANDATORY":
                self.assertEqual(s["outcome"], "FIRED", s)
            if s["outcome"] == "SKIPPED":
                self.assertIn(s["reason_code"], self.art.skip_reasons)

    def test_triggered_conditional_engines_fire(self):
        r = run(REQ, art=self.art)
        by = {s["engine_name"]: s["outcome"] for s in r["slots"]}
        for n in ("SEE", "TRACE", "LINK", "COMPARE", "DIFFER", "CALCULATE", "CONCLUDE", "PROVE"):
            self.assertEqual(by[n], "FIRED", n)
        self.assertEqual(by["KNOW"], "SKIPPED")

    def test_output_is_mode0_test_only(self):
        r = run(REQ, art=self.art)
        self.assertEqual(r["mode"], 0); self.assertTrue(r["test_only"])
        self.assertEqual(r["record"]["MODE"], 0)
        self.assertEqual(len(r["record"]), 10)

    def test_mandatory_failure_fails_closed(self):
        impls = dict(eng.IMPLEMENTATIONS)
        def boom(ctx, art): raise eng.EngineFailure("FORCED")
        impls["013"] = boom
        r = run(REQ, art=self.art, impls=impls)
        self.assertEqual(r["status"], "FAILED"); self.assertIsNone(r["assessment"])
        outcomes = [s["outcome"] for s in r["slots"]]
        self.assertEqual(outcomes[5], "FAILED")
        self.assertTrue(all(o == "ABORTED" for o in outcomes[6:]))
        self.assertEqual(len(outcomes), 39)

    def test_missing_implementation_is_failure_not_pass(self):
        impls = dict(eng.IMPLEMENTATIONS); del impls["020"]
        r = run(REQ, art=self.art, impls=impls)
        self.assertEqual(r["status"], "FAILED")
        self.assertEqual([s for s in r["slots"] if s["outcome"] == "FAILED"][0]["reason_code"], "ENGINE-NOT-IMPLEMENTED")

    def test_requested_optional_engine_without_implementation_is_partial(self):
        req = dict(REQ, options={"optional_engines": ["MAP"]})
        r = run(req, art=self.art)
        self.assertEqual(r["status"], "PARTIAL")
        self.assertEqual(r["assessment"], "SUPPORTS")

    def test_untrustworthy_close_is_unsealed(self):
        impls = dict(eng.IMPLEMENTATIONS)
        real = impls["038"]
        def tamper(ctx, art):
            out = real(ctx, art)
            ctx.ledger.rows[0]["payload"]["event"] = "TAMPERED"
            return out
        impls["038"] = tamper
        r = run(REQ, art=self.art, impls=impls)
        self.assertEqual(r["status"], "UNSEALED"); self.assertIsNone(r["assessment"])

    def test_invalid_input_fails_at_receive(self):
        r = run({"claim": "", "evidence_docs": []}, art=self.art)
        self.assertEqual(r["status"], "FAILED")
        self.assertEqual(r["slots"][0]["reason_code"], "INPUT-INVALID")

    def test_deterministic_with_fixed_clock(self):
        a = json.dumps(run(REQ, art=self.art), sort_keys=True)
        b = json.dumps(run(REQ, art=self.art), sort_keys=True)
        self.assertEqual(a, b)

    def test_repeat_claim_triggers_agree(self):
        L = Ledger(); run(REQ, ledger=L, art=self.art); r = run(REQ, ledger=L, art=self.art)
        by = {s["engine_name"]: s["outcome"] for s in r["slots"]}
        self.assertEqual(by["AGREE"], "FIRED")

    def test_compound_input_is_held(self):
        r = run({"claim": "A is B. C is D.", "evidence_docs": []}, art=self.art)
        self.assertEqual(r["assessment"], "HELD")


if __name__ == "__main__":
    unittest.main()
