import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.033.001_AGREE_CNS.py");s=importlib.util.spec_from_file_location("agree_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class T(unittest.TestCase):
 def setUp(self): self.e=m.KnowledgeConsistency(); self.p={"policy_id":"exact","version":"1","method":"EXACT_TYPED"}
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("033",33))
 def test_consistent(self): self.assertEqual(self.e.assess([{"record_ref":"a","value":1},{"record_ref":"b","value":1}],policy=self.p)["state"],"CONSISTENT")
 def test_conflict_retained(self):
  x=self.e.assess([{"record_ref":"a","value":1},{"record_ref":"b","value":2}],policy=self.p); self.assertEqual(x["state"],"CONFLICTS_RETAINED"); self.assertEqual(len(x["conflicts"]),1)
 def test_bool_int_distinct(self): self.assertEqual(self.e.assess([{"record_ref":"a","value":True},{"record_ref":"b","value":1}],policy=self.p)["state"],"CONFLICTS_RETAINED")
 def test_three_pairwise(self): self.assertEqual(len(self.e.assess([{"record_ref":x,"value":1} for x in "abc"],policy=self.p)["pairwise_results"]),3)
 def test_tolerance(self):
  p={"policy_id":"tol","version":"1","method":"NUMERIC_TOLERANCE","tolerance":"0.1"}
  self.assertEqual(self.e.assess([{"record_ref":"a","value":"1.0"},{"record_ref":"b","value":"1.1"}],policy=p)["state"],"CONSISTENT")
 def test_tolerance_missing(self):
  with self.assertRaises(m.AgreeError): self.e.assess([{"record_ref":"a","value":1},{"record_ref":"b","value":2}],policy={"policy_id":"t","version":"1","method":"NUMERIC_TOLERANCE"})
 def test_duplicate_refs(self):
  with self.assertRaises(m.AgreeError): self.e.assess([{"record_ref":"a","value":1},{"record_ref":"a","value":2}],policy=self.p)
 def test_requires_two(self):
  with self.assertRaises(m.AgreeError): self.e.assess([{"record_ref":"a","value":1}],policy=self.p)
 def test_output_nonclaim(self): self.assertIn("NOT_TRUTH",self.e.assess([{"record_ref":"a","value":1},{"record_ref":"b","value":1}],policy=self.p)["interpretation"])
if __name__=="__main__": unittest.main(verbosity=2)
