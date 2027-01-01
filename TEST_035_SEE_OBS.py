import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.035.001_SEE_OBS.py");s=importlib.util.spec_from_file_location("see_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class T(unittest.TestCase):
 def setUp(self): self.e=m.ObservationLog(); self.base=dict(observation_id="o1",source_ref="fixture://source/1",method_id="visual-count",method_version="1")
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("035",14))
 def test_observe_zero(self):
  x=self.e.observe(**self.base,observed_value=0,evidence_bytes=b"image-bytes"); self.assertEqual(x["observation"]["state"],"OBSERVED"); self.assertEqual(x["observation"]["value"],0)
 def test_unobserved_sentinel(self):
  x=self.e.observe(**self.base,observed_value="UNOBSERVED",evidence_bytes=None); self.assertEqual(x["observation"]["state"],"UNOBSERVED")
 def test_unobserved_not_zero(self):
  a=self.e.observe(**self.base,observed_value=0,evidence_bytes=b"e"); b=self.e.observe(**{**self.base,"observation_id":"o2"},observed_value="UNOBSERVED",evidence_bytes=None); self.assertNotEqual(a["observation"],b["observation"])
 def test_hash_actual_bytes(self):
  x=self.e.observe(**self.base,observed_value="seen",evidence_bytes=b"abc"); self.assertEqual(x["evidence"]["sha256"],"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
 def test_requires_bytes(self):
  with self.assertRaises(m.SeeError): self.e.observe(**self.base,observed_value=1,evidence_bytes=None)
 def test_unobserved_with_evidence_rejected(self):
  with self.assertRaises(m.SeeError): self.e.observe(**self.base,observed_value="UNOBSERVED",evidence_bytes=b"x")
 def test_empty_bytes_rejected(self):
  with self.assertRaises(m.SeeError): self.e.observe(**self.base,observed_value=1,evidence_bytes=b"")
 def test_source_required(self):
  with self.assertRaises(m.SeeError): self.e.observe(**{**self.base,"source_ref":""},observed_value=1,evidence_bytes=b"x")
 def test_digest(self): self.assertEqual(len(self.e.observe(**self.base,observed_value=1,evidence_bytes=b"x")["observation_digest"]),64)
 def test_bool_observation_preserved(self): self.assertIs(self.e.observe(**self.base,observed_value=False,evidence_bytes=b"x")["observation"]["value"],False)
if __name__=="__main__": unittest.main(verbosity=2)
