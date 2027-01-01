import unittest
from prime_common import ContractError
from loader import load_engine
B=lambda i,s,claim="c",ref=None:{"basis_id":i,"claim_ref":claim,"status":s,"basis_ref":ref or "artifact-"+i}
class TestConclude(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.c=load_engine().ConclusionRegistry()
 def test_support(self): self.assertEqual(self.c.assemble("co","c",[B("a","SUPPORTS")])["status"],"SUPPORTED_CANDIDATE_MODE0")
 def test_refute(self): self.assertEqual(self.c.assemble("co","c",[B("a","REFUTES")])["status"],"REFUTED_CANDIDATE_MODE0")
 def test_mixed_conflict(self): self.assertEqual(self.c.assemble("co","c",[B("a","SUPPORTS"),B("b","REFUTES")])["status"],"CONFLICT")
 def test_explicit_conflict(self): self.assertEqual(self.c.assemble("co","c",[B("a","CONFLICT")])["status"],"CONFLICT")
 def test_unknown_unresolved(self): self.assertEqual(self.c.assemble("co","c",[B("a","UNKNOWN")])["status"],"UNRESOLVED")
 def test_held_unresolved(self): self.assertEqual(self.c.assemble("co","c",[B("a","HELD")])["status"],"UNRESOLVED")
 def test_not_tested_unresolved(self): self.assertEqual(self.c.assemble("co","c",[B("a","NOT_TESTED")])["status"],"UNRESOLVED")
 def test_no_bases_unresolved(self): self.assertEqual(self.c.assemble("co","c",[])["status"],"UNRESOLVED")
 def test_mode0(self): self.assertEqual(self.c.assemble("co","c",[B("a","SUPPORTS")])["mode"],0)
 def test_no_verdict(self): self.assertFalse(self.c.assemble("co","c",[B("a","SUPPORTS")])["verdict_assigned"])
 def test_no_verified1(self): self.assertFalse(self.c.assemble("co","c",[B("a","SUPPORTS")])["verified1_promotion"])
 def test_sorted_bases(self): self.assertEqual([b["basis_id"] for b in self.c.assemble("co","c",[B("z","SUPPORTS"),B("a","SUPPORTS")])["bases"]],["a","z"])
 def test_duplicate_basis(self):
  with self.assertRaises(ContractError): self.c.assemble("co","c",[B("a","SUPPORTS"),B("a","SUPPORTS")])
 def test_claim_mismatch(self):
  with self.assertRaises(ContractError): self.c.assemble("co","c",[B("a","SUPPORTS",claim="other")])
 def test_unknown_status(self):
  with self.assertRaises(ContractError): self.c.assemble("co","c",[B("a","LIKELY")])
