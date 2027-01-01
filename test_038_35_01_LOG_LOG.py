import unittest, tempfile, threading
from pathlib import Path
from prime_common import ContractError, IntegrityError
from loader import load_engine
class TestLog(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.L=load_engine().AppendLedger
 def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.path=Path(self.tmp.name)/"events.jsonl"; self.ledger=self.L(self.path)
 def tearDown(self): self.tmp.cleanup()
 def test_empty_verify(self): self.assertEqual(self.ledger.verify()["status"],"PASS")
 def test_append(self): self.assertEqual(self.ledger.append("Added",{"x":1})["seq"],1)
 def test_chain(self): self.ledger.append("A",{}); self.ledger.append("B",{}); self.assertEqual(self.ledger.verify()["event_count"],2)
 def test_prev_hash(self):
  a=self.ledger.append("A",{}); b=self.ledger.append("B",{}); self.assertEqual(b["prev_hash"],a["hash"])
 def test_readback(self): self.ledger.append("A",{"x":1}); self.assertEqual(self.ledger.read_all()[0]["payload"],{"x":1})
 def test_payload_immutable_external(self):
  p={"x":[1]}; self.ledger.append("A",p); p["x"].append(2); self.assertEqual(self.ledger.read_all()[0]["payload"],{"x":[1]})
 def test_event_type_validation(self):
  with self.assertRaises(ContractError): self.ledger.append(" ",{})
 def test_json_validation(self):
  with self.assertRaises(ContractError): self.ledger.append("A",{"bad":float("nan")})
 def test_tamper_detected(self):
  self.ledger.append("A",{}); self.path.write_text('{"tampered":true}\\n',encoding="utf-8")
  with self.assertRaises(IntegrityError): self.ledger.verify()
 def test_partial_line_detected(self):
  self.path.write_bytes(b'{"partial":true}')
  with self.assertRaises(IntegrityError): self.ledger.verify()
 def test_duplicate_append_sequence_no(self): self.ledger.append("A",{}); self.ledger.append("B",{}); self.assertEqual([e["seq"] for e in self.ledger.read_all()],[1,2])
 def test_concurrent_threads(self):
  errors=[]
  def worker(i):
   try: self.ledger.append("T",{"i":i})
   except Exception as e: errors.append(e)
  threads=[threading.Thread(target=worker,args=(i,)) for i in range(16)]
  [t.start() for t in threads]; [t.join() for t in threads]
  self.assertEqual(errors,[]); self.assertEqual(self.ledger.verify()["event_count"],16)
 def test_merkle_root_present(self): self.ledger.append("A",{}); self.assertEqual(len(self.ledger.verify()["merkle_root"]),64)
 def test_checkpoint_written(self): self.ledger.append("A",{}); cp=self.ledger.write_checkpoint("cp1"); self.assertTrue(Path(cp["path"]).exists())
 def test_checkpoint_unsigned(self): self.ledger.append("A",{}); self.assertEqual(self.ledger.write_checkpoint("cp1")["signature_status"],"NOT_SIGNED")
 def test_checkpoint_external_anchor_absent(self): self.assertEqual(self.ledger.write_checkpoint("cp1")["external_anchor"],"NOT_CONFIGURED")
 def test_checkpoint_append_only(self):
  self.ledger.write_checkpoint("cp1")
  with self.assertRaises(ContractError): self.ledger.write_checkpoint("cp1")
 def test_checkpoint_digest(self):
  cp=self.ledger.write_checkpoint("cp1"); import json
  v=json.loads(Path(cp["path"]).read_text()); h=v.pop("checkpoint_digest"); from prime_common import digest; self.assertEqual(digest(v),h)
