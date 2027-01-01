import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.029.001_WHY_CAU.py");s=importlib.util.spec_from_file_location("why_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
MODEL={"model_id":"demo","version":"1","variables":[{"id":"B","intercept":"1","parents":{"A":"2"}},{"id":"C","intercept":"0","parents":{"B":"3"}}]}
class T(unittest.TestCase):
 def setUp(self): self.e=m.CausalSim()
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("029",28))
 def test_order_and_values(self):
  x=self.e.simulate(MODEL,exogenous={"A":2}); self.assertEqual(x["values"]["C"],"15/1")
 def test_intervention(self):
  x=self.e.simulate(MODEL,exogenous={"A":2},interventions={"B":10}); self.assertEqual(x["values"]["C"],"30/1")
 def test_simulation_nonclaim(self): self.assertEqual(self.e.simulate(MODEL,exogenous={"A":1})["status"],"SIMULATION_ONLY")
 def test_cycle(self):
  bad={"model_id":"c","version":"1","variables":[{"id":"A","intercept":0,"parents":{"B":1}},{"id":"B","intercept":0,"parents":{"A":1}}]}
  with self.assertRaises(m.WhyError): self.e.simulate(bad,exogenous={})
 def test_unknown_parent(self):
  bad={"model_id":"c","version":"1","variables":[{"id":"A","intercept":0,"parents":{"Z":1}}]}
  with self.assertRaises(m.WhyError): self.e.simulate(bad,exogenous={})
 def test_unknown_intervention(self):
  with self.assertRaises(m.WhyError): self.e.simulate(MODEL,exogenous={"A":1},interventions={"Z":2})
 def test_float_rejected(self):
  with self.assertRaises(m.WhyError): self.e.simulate(MODEL,exogenous={"A":1.2})
 def test_deterministic(self): self.assertEqual(self.e.simulate(MODEL,exogenous={"A":1})["simulation_digest"],self.e.simulate(MODEL,exogenous={"A":1})["simulation_digest"])
 def test_intervention_breaks_cycle_path(self):
  cyc={"model_id":"c","version":"1","variables":[{"id":"A","intercept":0,"parents":{"B":1}},{"id":"B","intercept":0,"parents":{"A":1}}]}
  x=self.e.simulate(cyc,exogenous={},interventions={"A":1}); self.assertEqual(x["values"]["A"],"1/1"); self.assertEqual(x["values"]["B"],"1/1")
if __name__=="__main__": unittest.main(verbosity=2)
