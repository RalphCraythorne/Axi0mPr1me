import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.039.001_KNOW_KNW.py");s=importlib.util.spec_from_file_location("know_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class T(unittest.TestCase):
 def setUp(self): self.e=m.KnowledgeStore()
 def add(self,k="k1",**kw): return self.e.append(knowledge_id=k,content=kw.get("content",{"claim":"x"}),source_ref="fixture://source/1",qualification_ref="fixture://qual/1")
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("039",39))
 def test_append_and_verify(self): self.add(); self.assertTrue(self.e.verify())
 def test_append_only_duplicate_rejected(self):
  self.add()
  with self.assertRaises(m.KnowError): self.add()
 def test_requires_qualified_fixture(self):
  with self.assertRaises(m.KnowError): self.e.append(knowledge_id="x",content={},source_ref="s",qualification_ref="q",input_status="UNVERIFIED")
 def test_supersession_history(self):
  self.add(); self.e.append(knowledge_id="k2",content={"claim":"y"},source_ref="s2",qualification_ref="q2",supersedes="k1"); self.assertEqual(self.e.get("k2")["supersedes"],"k1"); self.assertEqual(len(self.e.history()),2)
 def test_old_version_preserved(self):
  first=self.add(); self.e.append(knowledge_id="k2",content={"claim":"y"},source_ref="s2",qualification_ref="q2",supersedes="k1"); self.assertEqual(self.e.get("k1"),first)
 def test_unknown_supersedes_rejected(self):
  with self.assertRaises(m.KnowError): self.e.append(knowledge_id="k2",content={},source_ref="s",qualification_ref="q",supersedes="missing")
 def test_event_chain(self):
  self.add(); second=self.e.append(knowledge_id="k2",content={},source_ref="s2",qualification_ref="q2"); self.assertEqual(second["previous_event_digest"],self.e.history()[0]["event_digest"])
 def test_snapshot_digest(self): self.add(); self.assertEqual(len(self.e.snapshot()["snapshot_digest"]),64)
 def test_retrieval_copy_isolated(self):
  self.add(); x=self.e.get("k1"); x["content"]["claim"]="tampered"; self.assertEqual(self.e.get("k1")["content"]["claim"],"x")
 def test_untrusted_nonfinite_rejected(self):
  with self.assertRaises(m.KnowError): self.add(content={"x":float("nan")})
if __name__=="__main__": unittest.main(verbosity=2)
