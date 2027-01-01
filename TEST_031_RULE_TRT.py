import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.031.001_RULE_TRT.py");s=importlib.util.spec_from_file_location("rule_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class T(unittest.TestCase):
 def setUp(self): self.e=m.TruthTable()
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("031",31))
 def test_not(self): self.assertEqual(self.e.apply("r","NOT",["TRUE"],mode=0)["value"],"FALSE")
 def test_and(self): self.assertEqual(self.e.apply("r","AND",["TRUE","TRUE"],mode=0)["value"],"TRUE")
 def test_or(self): self.assertEqual(self.e.apply("r","OR",["FALSE","TRUE"],mode=0)["value"],"TRUE")
 def test_implies(self): self.assertEqual(self.e.apply("r","IMPLIES",["TRUE","FALSE"],mode=0)["value"],"FALSE")
 def test_mode1_unknown(self): self.assertEqual(self.e.apply("r","AND",["UNKNOWN","TRUE"],mode=1)["value"],"UNKNOWN")
 def test_kleene_false_and_unknown(self): self.assertEqual(self.e.apply("r","AND",["FALSE","UNKNOWN"],mode=1)["value"],"FALSE")
 def test_mode0_unknown_rejected(self):
  with self.assertRaises(m.RuleError): self.e.apply("r","AND",["UNKNOWN","TRUE"],mode=0)
 def test_bool_mode_rejected(self):
  with self.assertRaises(m.RuleError): self.e.apply("r","AND",["TRUE","TRUE"],mode=True)
 def test_bad_arity(self):
  with self.assertRaises(m.RuleError): self.e.apply("r","NOT",["TRUE","FALSE"],mode=0)
if __name__=="__main__": unittest.main(verbosity=2)
