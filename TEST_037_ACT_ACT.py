import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.037.001_ACT_ACT.py");s=importlib.util.spec_from_file_location("act_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
POL={"policy_id":"fixture-policy","version":"1","allowed_action_ids":["archive"],"scope_prefixes":["fixture://case/"]}
AUTH={"actor_ref":"fixture://actor/1","authorization_ref":"fixture://auth/1","allowed_action_ids":["archive"],"scope":"fixture://case/","expires_utc":"2027-01-01T00:00:00Z"}
REQ={"action_id":"archive","target_ref":"fixture://case/1","payload":{"reason":"test"},"idempotency_key":"id1"}
class T(unittest.TestCase):
 def setUp(self): self.e=m.ActionEngine()
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("037",16))
 def test_plan_only(self): self.assertEqual(self.e.plan(REQ,policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z")["status"],"PLANNED_NOT_EXECUTED")
 def test_no_execution(self): self.assertEqual(self.e.plan(REQ,policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z")["execution"],"NOT_PERFORMED")
 def test_expired(self):
  with self.assertRaises(m.ActError): self.e.plan(REQ,policy=POL,authorization={**AUTH,"expires_utc":"2026-01-01T00:00:00Z"},now_utc="2026-12-31T12:00:00Z")
 def test_action_not_allowed(self):
  with self.assertRaises(m.ActError): self.e.plan({**REQ,"action_id":"delete"},policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z")
 def test_scope_blocked(self):
  with self.assertRaises(m.ActError): self.e.plan({**REQ,"target_ref":"fixture://other/1"},policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z")
 def test_execution_mode_blocked(self):
  with self.assertRaises(m.ActError): self.e.plan(REQ,policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z",dry_run=False)
 def test_idempotent(self):
  a=self.e.plan(REQ,policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z"); b=self.e.plan(REQ,policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z"); self.assertEqual(a,b)
 def test_idempotency_conflict(self):
  self.e.plan(REQ,policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z")
  with self.assertRaises(m.ActError): self.e.plan({**REQ,"payload":{"reason":"different"}},policy=POL,authorization=AUTH,now_utc="2026-12-31T12:00:00Z")
 def test_offset_required(self):
  with self.assertRaises(m.ActError): self.e.plan(REQ,policy=POL,authorization={**AUTH,"expires_utc":"2027-01-01T00:00:00"},now_utc="2026-12-31T12:00:00Z")
if __name__=="__main__": unittest.main(verbosity=2)
