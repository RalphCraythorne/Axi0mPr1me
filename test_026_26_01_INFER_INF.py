import unittest
from prime_common import ContractError
from loader import load_engine
R=lambda rid,p,c,d=[]:{"rule_id":rid,"premises":p,"conclusion":c,"defeaters":d}
class TestInfer(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.i=load_engine().DefeasibleInference()
 def test_one_rule(self): self.assertEqual(self.i.infer(["a"],[R("r1",["a"],"b")],ruleset_version="v1")["conclusion"],"b")
 def test_mode0(self): self.assertEqual(self.i.infer(["a"],[R("r1",["a"],"b")],ruleset_version="v1")["mode"],0)
 def test_defeater(self): self.assertEqual(self.i.infer(["a","x"],[R("r1",["a"],"b",["x"])],ruleset_version="v1")["status"],"NO_INFERENCE")
 def test_defeater_recorded(self): self.assertEqual(self.i.infer(["a","x"],[R("r1",["a"],"b",["x"])],ruleset_version="v1")["rule_outcomes"][0]["status"],"DEFEATED")
 def test_rule_not_triggered(self): self.assertEqual(self.i.infer([], [R("r1",["a"],"b")],ruleset_version="v1")["status"],"NO_INFERENCE")
 def test_conflicting_rules_retained(self):
  x=self.i.infer(["a"],[R("r1",["a"],"b"),R("r2",["a"],"c")],ruleset_version="v1"); self.assertEqual(x["status"],"CONFLICT"); self.assertEqual(len(x["candidate_conclusions"]),2)
 def test_duplicate_rule_rejected(self):
  with self.assertRaises(ContractError): self.i.infer(["a"],[R("r",["a"],"b"),R("r",["a"],"c")],ruleset_version="v1")
 def test_bad_shape_rejected(self):
  with self.assertRaises(ContractError): self.i.infer(["a"],[{"rule_id":"r"}],ruleset_version="v1")
 def test_bad_premise_type(self):
  with self.assertRaises(ContractError): self.i.infer(["a"],[R("r",[1],"b")],ruleset_version="v1")
 def test_bad_conclusion(self):
  with self.assertRaises(ContractError): self.i.infer(["a"],[R("r",["a"],"")],ruleset_version="v1")
 def test_no_priority_guess(self): self.assertEqual(self.i.infer(["a"],[R("a",["a"],"x"),R("b",["a"],"y")],ruleset_version="v1")["precedence_policy"],"NOT_DEFINED")
 def test_rules_sorted(self):
  x=self.i.infer(["a"],[R("z",["a"],"z"),R("a",["a"],"a")],ruleset_version="v1"); self.assertEqual([r["rule_id"] for r in x["rule_outcomes"]],["a","z"])
 def test_all_defeated(self): self.assertEqual(self.i.infer(["a","d"],[R("r",["a"],"b",["d"])],ruleset_version="v1")["status"],"NO_INFERENCE")
 def test_empty_rules(self): self.assertEqual(self.i.infer(["a"],[],ruleset_version="v1")["status"],"NO_INFERENCE")
