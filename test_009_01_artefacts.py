import json, pathlib, sys, tempfile, shutil, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from prime.artefact_loader_013_20 import ArtefactError, load_artefacts

ORDER = "001 002 003 004 009 013 011 015 010 014 020 022 021 035 036 037 006 007 005 016 023 024 012 027 025 026 028 029 030 008 031 032 033 034 038 017 018 019 039".split()
CRIT = "M M M M M M M M M M M O O C M O C C O C C C C C C O O O C C M M C C M O O O C".split()


class TestArtefacts(unittest.TestCase):
    def test_loads_and_verifies(self):
        art = load_artefacts()
        self.assertTrue(art.verify())
        self.assertEqual(art.approval_state, "UNSIGNED_TEST_ONLY")

    def test_39_engines_39_positions(self):
        art = load_artefacts()
        self.assertEqual(len(art.engines), 39)
        self.assertEqual([o["engine_id"] for o in art.firing_order], ORDER)
        self.assertEqual(sorted(ORDER), sorted(art.engines))
        classes = [e["class"] for e in art.engines.values()]
        self.assertEqual((classes.count("SPINE"), classes.count("SKILL"), classes.count("ORC")), (6, 29, 4))

    def test_criticality_matches_baseline(self):
        art = load_artefacts()
        got = {"MANDATORY": "M", "CONDITIONAL": "C", "OPTIONAL": "O"}
        self.assertEqual([got[art.criticality[i]] for i in range(1, 40)], CRIT)

    def test_mandatory_positions_named_in_spec(self):
        art = load_artefacts()
        mand = {art.engines[o["engine_id"]]["name"] for o in art.firing_order if art.criticality[o["step"]] == "MANDATORY"}
        self.assertEqual(mand, {"RECEIVE", "REGISTER", "CONVERT", "SPLIT", "READ", "WORD", "DEFINE", "NAME", "PLACE",
                                "PACK", "ORDER", "STATE", "RULE", "CHECK", "LOG"})

    def test_tamper_fails_closed(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            d = tmp / "art"
            shutil.copytree(ROOT / "013_CONTROLLED_ARTEFACTS", d)
            p = d / "013.06_RULES.json"
            p.write_text(p.read_text(encoding="utf-8").replace('"top_k": 5', '"top_k": 6'), encoding="utf-8")
            with self.assertRaises(ArtefactError):
                load_artefacts(d)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
