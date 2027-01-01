import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.023.001_COMPARE_CMP.py");s=importlib.util.spec_from_file_location("cmp_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class T(unittest.TestCase):
 def setUp(self): self.e=m.RowComparator(); self.p={"policy_id":"EXACT_TEST","version":"1","method":"EXACT_TYPED"}
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("023",21))
 def test_equal(self): self.assertEqual(self.e.compare({"a":1},{"a":1},policy=self.p)["field_statuses"]["a"]["status"],"MATCH")
 def test_bool_not_int(self): self.assertEqual(self.e.compare(True,1,policy=self.p)["field_statuses"]["VALUE"]["status"],"DIFFERS")
 def test_missing(self): self.assertEqual(self.e.compare({"a":1},{"b":1},policy=self.p)["field_statuses"]["a"]["status"],"MISSING_RIGHT")
 def test_fields(self): self.assertEqual(len(self.e.compare({"a":1,"b":2},{"a":1,"b":3},policy=self.p,fields=["a"])["field_statuses"]),1)
 def test_tolerance(self):
  p={"policy_id":"TOL","version":"1","method":"NUMERIC_TOLERANCE","tolerance":"0.01"}
  self.assertEqual(self.e.compare("1.00","1.01",policy=p)["field_statuses"]["VALUE"]["status"],"MATCH_WITHIN_DECLARED_TOLERANCE")
 def test_tolerance_required(self):
  with self.assertRaises(m.CompareError): self.e.compare(1,2,policy={"policy_id":"x","version":"1","method":"NUMERIC_TOLERANCE"})
 def test_float_rejected(self):
  p={"policy_id":"TOL","version":"1","method":"NUMERIC_TOLERANCE","tolerance":"0"}
  with self.assertRaises(m.CompareError): self.e.compare(1.0,1.0,policy=p)
 def test_bad_policy(self):
  with self.assertRaises(m.CompareError): self.e.compare(1,1,policy={"policy_id":"x","version":"1","method":"FUZZY"})
 def test_digest(self):
  x=self.e.compare(1,1,policy=self.p); self.assertEqual(len(x["comparison_digest"]),64)
if __name__=="__main__": unittest.main(verbosity=2)
