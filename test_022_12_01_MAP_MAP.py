import unittest
from prime_common import ContractError
from loader import load_engine

def row(n): return dict(SEQUENCE=n,LOCATION="L",MODE=0,SOURCE=str(n),RELATION="is",TARGET="T",QUANTITY=1,RESULT="R",OBSERVATION="UNOBSERVED",CAUSE="NONE")
class TestMap(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.m=load_engine()
 def test_empty_graph(self): self.assertFalse(self.m.GraphOps().build([])["has_cycle"])
 def test_nodes_sorted(self): self.assertEqual([x["sequence"] for x in self.m.GraphOps().build([row(2),row(1)])["nodes"]],[1,2])
 def test_edge(self): self.assertEqual(len(self.m.GraphOps().build([row(1),row(2)],[edge(1,2)])["edges"]),1)
 def test_missing_endpoint(self):
  with self.assertRaises(ContractError): self.m.GraphOps().build([row(1)],[edge(1,2)])
 def test_duplicate_node(self):
  with self.assertRaises(ContractError): self.m.GraphOps().build([row(1),row(1)])
 def test_duplicate_edge(self):
  with self.assertRaises(ContractError): self.m.GraphOps().build([row(1),row(2)],[edge(1,2),edge(1,2)])
 def test_unknown_kind(self):
  with self.assertRaises(ContractError): self.m.GraphOps().build([row(1),row(2)],[edge(1,2,"MADE_UP")])
 def test_adjacency_sorted(self):
  g=self.m.GraphOps().build([row(1),row(2),row(3)],[edge(1,3),edge(1,2)]); self.assertEqual(g["adjacency"]["1"],[2,3])
 def test_reachable_true(self):
  g=self.m.GraphOps().build([row(1),row(2)],[edge(1,2)]); self.assertTrue(self.m.GraphOps().reachable(g,1,2))
 def test_reachable_false(self):
  g=self.m.GraphOps().build([row(1),row(2)],[]); self.assertFalse(self.m.GraphOps().reachable(g,1,2))
 def test_unknown_reach_node(self):
  g=self.m.GraphOps().build([row(1)]);
  with self.assertRaises(ContractError): self.m.GraphOps().reachable(g,1,2)
 def test_cycle_reported(self):
  g=self.m.GraphOps().build([row(1),row(2)],[edge(1,2),edge(2,1)]); self.assertTrue(g["has_cycle"])
 def test_dag_reported(self):
  g=self.m.GraphOps().build([row(1),row(2)],[edge(1,2)]); self.assertTrue(g["acyclic"])
 def test_input_unchanged(self):
  rs=[row(1),row(2)]; es=[edge(1,2)]; before=repr((rs,es)); self.m.GraphOps().build(rs,es); self.assertEqual(repr((rs,es)),before)
 def test_edge_requires_exact_shape(self):
  with self.assertRaises(ContractError): self.m.GraphOps().build([row(1)],[{"from_sequence":1,"to_sequence":1,"kind":"OTHER","extra":1}])
def edge(a,b,k="DEPENDENCY"): return {"from_sequence":a,"to_sequence":b,"kind":k}
