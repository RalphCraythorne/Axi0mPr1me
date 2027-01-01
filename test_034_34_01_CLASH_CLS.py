import unittest
from prime_common import ContractError
from loader import load_engine

def row(n,result,obs="UNOBSERVED",mode=1,source="S"):
 return dict(SEQUENCE=n,LOCATION="L",MODE=mode,SOURCE=source,RELATION="is",TARGET="T",QUANTITY=1,RESULT=result,OBSERVATION=obs,CAUSE="NONE")
class TestClash(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.c=load_engine().ConflictDetector()
 def test_empty(self): self.assertEqual(self.c.detect([])["status"],"NO_CONFLICT")
 def test_same_result(self): self.assertEqual(self.c.detect([row(1,"x"),row(2,"x")])["conflict_count"],0)
 def test_different_result(self): self.assertEqual(self.c.detect([row(1,"x"),row(2,"y")])["status"],"CONFLICT")
 def test_obs_difference(self): self.assertEqual(self.c.detect([row(1,"x","a"),row(2,"x","b")])["conflict_count"],1)
 def test_mode0_excluded(self): self.assertEqual(self.c.detect([row(1,"x",mode=0),row(2,"y",mode=0)])["status"],"NO_CONFLICT")
 def test_mode1_included(self): self.assertEqual(self.c.detect([row(1,"x"),row(2,"y")])["mode_scope"],1)
 def test_key_source_difference(self): self.assertEqual(self.c.detect([row(1,"x",source="A"),row(2,"y",source="B")])["conflict_count"],0)
 def test_case_sensitive_key(self): self.assertEqual(self.c.detect([row(1,"x",source="A"),row(2,"y",source="a")])["conflict_count"],0)
 def test_all_sequences_retained(self): self.assertEqual(self.c.detect([row(3,"x"),row(1,"y"),row(2,"z")])["conflicts"][0]["record_sequences"],[1,2,3])
 def test_no_discard(self): self.assertEqual(self.c.detect([row(1,"x"),row(2,"y")])["records_discarded"],0)
 def test_no_resolution(self): self.assertEqual(self.c.detect([row(1,"x"),row(2,"y")])["conflicts"][0]["resolution"],"NOT_PERFORMED")
 def test_duplicate_seq_rejected(self):
  with self.assertRaises(ContractError): self.c.detect([row(1,"x"),row(1,"y")])
 def test_bad_record_rejected(self):
  r=row(1,"x"); r["EXTRA"]=2
  with self.assertRaises(ContractError): self.c.detect([r])
 def test_non_mode1_not_conflict(self): self.assertEqual(self.c.detect([row(1,"x",mode=0),row(2,"y",mode=1)])["status"],"NO_CONFLICT")
 def test_claim_key_in_output(self): self.assertIn("SOURCE",self.c.detect([row(1,"x"),row(2,"y")])["conflicts"][0]["claim_key"])
