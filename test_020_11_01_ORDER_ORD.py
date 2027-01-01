import unittest
from prime_common import ContractError
from loader import load_engine

class TestOrder(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.m=load_engine()
 def test_increasing(self): self.assertEqual(self.m.SequenceEnforcer().check([1,2,8])["status"],"PASS")
 def test_empty(self): self.assertEqual(self.m.SequenceEnforcer().check([])["count"],0)
 def test_duplicate(self):
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().check([1,1])
 def test_descending(self):
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().check([2,1])
 def test_gap_allowed(self): self.m.SequenceEnforcer().check([1,3,8])
 def test_gap_rejected_contiguous(self):
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().check([1,3],contiguous=True)
 def test_prior_boundary(self): self.m.SequenceEnforcer().check([5],prior_sequence=4)
 def test_prior_reject(self):
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().check([4],prior_sequence=4)
 def test_boolean_rejected(self):
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().check([True])
 def test_zero_rejected(self):
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().check([0])
 def test_not_allocate(self): self.assertFalse(self.m.SequenceEnforcer().check([1])["allocation_performed"])
 def test_record_ordering(self):
  rows=[row(2),row(1)]; out=self.m.SequenceEnforcer().order_records(rows)
  self.assertEqual(out["sequences"],[1,2]); self.assertEqual(out["input_ordinals"],[1,0])
 def test_record_input_unchanged(self):
  rows=[row(2),row(1)]; before=repr(rows); self.m.SequenceEnforcer().order_records(rows); self.assertEqual(repr(rows),before)
 def test_bad_cause(self):
  x=row(2); x["CAUSE"]=2
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().order_records([x])
 def test_wrong_fields(self):
  x=row(1); x["EXTRA"]=1
  with self.assertRaises(ContractError): self.m.SequenceEnforcer().order_records([x])

def row(n): return dict(SEQUENCE=n,LOCATION="L",MODE=0,SOURCE="S",RELATION="is",TARGET="T",QUANTITY=1,RESULT="R",OBSERVATION="UNOBSERVED",CAUSE="NONE")
