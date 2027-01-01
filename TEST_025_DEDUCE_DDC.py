import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.025.001_DEDUCE_DDC.py");s=importlib.util.spec_from_file_location("deduce_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class T(unittest.TestCase):
 def setUp(self): self.e=m.SoundDeduction(); self.p=[{"premise_id":"p1","atom":"A","source_ref":"fixture://p1"}]; self.r=[{"rule_id":"r1","if":["A"],"then":"B"},{"rule_id":"r2","if":["B"],"then":"C"}]
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("025",25))
 def test_forward_chain(self): self.assertEqual(self.e.derive(self.p,self.r)["known_atoms"],["A","B","C"])
 def test_derivation_provenance(self): self.assertEqual(self.e.derive(self.p,self.r)["derived"][0]["rule_id"],"r1")
 def test_no_unsupported_conclusion(self): self.assertEqual(self.e.derive(self.p,[{"rule_id":"r","if":["Z"],"then":"Q"}])["known_atoms"],["A"])
 def test_saturation(self): self.assertTrue(self.e.derive(self.p,self.r)["saturated"])
 def test_step_bound(self):
  x=self.e.derive(self.p,self.r,max_steps=1); self.assertFalse(x["saturated"]); self.assertEqual(x["pending_rule_ids"],["r2"])
 def test_invalid_rule(self):
  with self.assertRaises(m.DeduceError): self.e.derive(self.p,[{"rule_id":"bad","if":[],"then":"X"}])
 def test_duplicate_rule_id(self):
  with self.assertRaises(m.DeduceError): self.e.derive(self.p,[self.r[0],self.r[0]])
 def test_duplicate_premise_atom(self):
  with self.assertRaises(m.DeduceError): self.e.derive(self.p+self.p,self.r)
 def test_no_premise_provenance(self):
  with self.assertRaises(m.DeduceError): self.e.derive([{"premise_id":"p","atom":"A"}],[])
 def test_mode_zero_derivation(self): self.assertEqual(self.e.derive(self.p,self.r)["mode"],0)
if __name__=="__main__": unittest.main(verbosity=2)
