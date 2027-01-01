import unittest
from prime_common import ContractError
from loader import load_engine
from datetime import datetime, timezone, timedelta

def row(n=2,cause="NONE"):
 return dict(SEQUENCE=n,LOCATION="L",MODE=0,SOURCE="S",RELATION="is",TARGET="T",QUANTITY=1,RESULT="R",OBSERVATION="UNOBSERVED",CAUSE=cause)
def receipts(claim="abc"):
 out=[]
 extras={1:{"acquisition_ref":"acq"},2:{"assessment_result":"MATCH"},3:{"reviewer_id":"rev","independence_assessment":"INDEPENDENT"},4:{"quantity_policy_version":"q1","quantity_result":"PASS"},5:{"cause_link_ref":"link","cause_status":"PASS"},6:{"candidate_hash":"cand","parent_claim_ref":"claim"},7:{"candidate_hash":"cand","ledger_receipt":"led","event_chain_head":"head","merkle_inclusion":"proof","signed_checkpoint":"checkpoint"}}
 for i in range(1,8):
  d={"receipt_id":f"r{i}","gate":i,"claim_hash":claim,"source_artifact_hash":"sha","method_version":"m1","issuer_principal":"issuer","key_id":"key","issued_at":"2026-01-01T00:00:00Z","expires_at":"2027-01-01T00:00:00Z","revocation_status":"NOT_REVOKED","signature":"sig"}; d.update(extras[i]); out.append(d)
 return out
class TestCheck(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.v=load_engine().PrimeValidator()
 def test_valid_record(self): self.assertEqual(self.v.validate_record(row())["status"],"PASS")
 def test_cause_known(self): self.v.validate_record(row(cause=1),known_sequences=[1])
 def test_cause_missing(self):
  with self.assertRaises(ContractError): self.v.validate_record(row(cause=1),known_sequences=[])
 def test_extra_field(self):
  r=row(); r["EXTRA"]=1
  with self.assertRaises(ContractError): self.v.validate_record(r)
 def test_wrong_field_order(self):
  r=row(); r=dict(reversed(list(r.items())))
  with self.assertRaises(ContractError): self.v.validate_record(r)
 def test_bool_mode(self):
  r=row(); r["MODE"]=True
  with self.assertRaises(ContractError): self.v.validate_record(r)
 def test_seven_missing_not_proved(self): self.assertEqual(self.v.evaluate_gates("abc",[])["status"],"NOT_PROVED")
 def test_no_verifier_not_proved(self): self.assertEqual(self.v.evaluate_gates("abc",receipts())["status"],"NOT_PROVED")
 def test_verifier_all_pass(self): self.assertEqual(self.v.evaluate_gates("abc",receipts(),receipt_verifier=lambda r:True)["status"],"PASS")
 def test_verifier_fail(self): self.assertEqual(self.v.evaluate_gates("abc",receipts(),receipt_verifier=lambda r:r["gate"]!=4)["status"],"FAIL")
 def test_duplicate_receipt(self):
  r=receipts(); r[1]["receipt_id"]=r[0]["receipt_id"]
  with self.assertRaises(ContractError): self.v.evaluate_gates("abc",r)
 def test_wrong_gate_order(self):
  r=receipts(); r[0],r[1]=r[1],r[0]
  with self.assertRaises(ContractError): self.v.evaluate_gates("abc",r)
 def test_wrong_claim(self):
  r=receipts(); r[0]["claim_hash"]="other"
  with self.assertRaises(ContractError): self.v.evaluate_gates("abc",r)
 def test_expired_order(self):
  r=receipts(); r[0]["expires_at"]="2025-01-01T00:00:00Z"
  with self.assertRaises(ContractError): self.v.evaluate_gates("abc",r)
 def test_naive_timestamp(self):
  r=receipts(); r[0]["issued_at"]="2026-01-01T00:00:00"
  with self.assertRaises(ContractError): self.v.evaluate_gates("abc",r)
 def test_revoked(self):
  r=receipts(); r[0]["revocation_status"]="REVOKED"
  with self.assertRaises(ContractError): self.v.evaluate_gates("abc",r)
 def test_candidate_hash_mismatch(self):
  with self.assertRaises(ContractError): self.v.evaluate_gates("abc",receipts(),expected_candidate_hash="different")
 def test_never_authorizes_promotion(self): self.assertFalse(self.v.evaluate_gates("abc",receipts(),receipt_verifier=lambda r:True)["promotion_allowed"])
