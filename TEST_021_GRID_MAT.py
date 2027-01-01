import importlib.util, pathlib, unittest
P=pathlib.Path(__file__).with_name("007.021.001_GRID_MAT.py")
s=importlib.util.spec_from_file_location("grid_candidate",P); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class T(unittest.TestCase):
 def setUp(self): self.e=m.MatrixOps(); self.x=self.e.build([[1,2],[3,0]])
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("021",13))
 def test_dimensions(self): self.assertEqual(self.e.dimensions(self.x),{"rows":2,"columns":2})
 def test_zero_is_cell(self): self.assertEqual(self.e.cell(self.x,1,1),0)
 def test_transpose(self): self.assertEqual(self.e.transpose(self.x)["cells"],[[1,3],[2,0]])
 def test_digest(self): self.assertTrue(self.e.verify(self.x))
 def test_tamper(self):
  y=dict(self.x); y["cells"]=[[9,2],[3,0]]
  with self.assertRaises(m.GridError): self.e.verify(y)
 def test_ragged(self):
  with self.assertRaises(m.GridError): self.e.build([[1],[2,3]])
 def test_empty(self):
  with self.assertRaises(m.GridError): self.e.build([])
 def test_header_count(self):
  with self.assertRaises(m.GridError): self.e.build([[1,2]],column_ids=["a"])
 def test_duplicate_ids(self):
  with self.assertRaises(m.GridError): self.e.build([[1],[2]],row_ids=["x","x"])
 def test_float_nan(self):
  with self.assertRaises(m.GridError): self.e.build([[float("nan")]])
if __name__=="__main__": unittest.main(verbosity=2)
