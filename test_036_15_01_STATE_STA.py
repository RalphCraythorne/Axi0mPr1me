import unittest
from prime_common import ContractError
from loader import load_engine
META=dict(actor="operator",reason="test",policy_version="p1",occurred_at="2026-01-01T00:00:00Z")
class TestState(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.cls=load_engine().StateTracker
 def test_initial_empty(self): self.assertEqual(self.cls("r1").state,{})
 def test_add_state(self):
  s=self.cls("r1"); s.transition("x",1,**META); self.assertEqual(s.state["x"],1)
 def test_event_hash(self):
  s=self.cls("r1"); s.transition("x",1,**META); self.assertEqual(s.verify()["status"],"PASS")
 def test_chain_multiple(self):
  s=self.cls("r1"); s.transition("x",1,**META); s.transition("x",2,**META); self.assertEqual(s.verify()["event_count"],2)
 def test_state_copy(self):
  s=self.cls("r1"); s.transition("x",{"a":1},**META); out=s.state; out["x"]["a"]=2; self.assertEqual(s.state["x"]["a"],1)
 def test_events_copy(self):
  s=self.cls("r1"); s.transition("x",1,**META); out=s.events; out[0]["hash"]="bad"; self.assertEqual(s.verify()["status"],"PASS")
 def test_close(self): self.assertEqual(self.cls("r1").close()["status"],"CLOSED_TEST_ONLY")
 def test_close_prevents_transition(self):
  s=self.cls("r1"); s.close()
  with self.assertRaises(ContractError): s.transition("x",1,**META)
 def test_double_close(self):
  s=self.cls("r1"); s.close()
  with self.assertRaises(ContractError): s.close()
 def test_entry_limit(self):
  s=self.cls("r1",max_entries=1); s.transition("a",1,**META)
  with self.assertRaises(ContractError): s.transition("b",2,**META)
 def test_transition_limit(self):
  s=self.cls("r1",max_transitions=1); s.transition("a",1,**META)
  with self.assertRaises(ContractError): s.transition("a",2,**META)
 def test_byte_limit(self):
  s=self.cls("r1",max_bytes=5)
  with self.assertRaises(ContractError): s.transition("a","long value",**META)
 def test_bad_timestamp(self):
  s=self.cls("r1")
  with self.assertRaises(ContractError): s.transition("a",1,**{**META,"occurred_at":"2026-01-01"})
 def test_bad_metadata(self):
  s=self.cls("r1")
  with self.assertRaises(ContractError): s.transition("a",1,**{**META,"actor":" "})
 def test_non_json(self):
  s=self.cls("r1")
  with self.assertRaises(ContractError): s.transition("a",object(),**META)
 def test_durable_not_claimed(self): self.assertEqual(self.cls("r1").close()["durable_persistence"],"NOT_IMPLEMENTED")
