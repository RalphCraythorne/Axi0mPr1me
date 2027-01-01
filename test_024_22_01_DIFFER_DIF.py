import unittest
from prime_common import ContractError
from loader import load_engine
class TestDiffer(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=load_engine().StructuralDiff()
 def test_equal(self): self.assertEqual(self.d.compare({"a":1},{"a":1})["change_count"],0)
 def test_add(self): self.assertEqual(self.d.compare({}, {"a":1})["changes"][0]["kind"],"ADDED")
 def test_remove(self): self.assertEqual(self.d.compare({"a":1},{})["changes"][0]["kind"],"REMOVED")
 def test_value_change(self): self.assertEqual(self.d.compare(1,2)["changes"][0]["kind"],"VALUE_CHANGED")
 def test_type_change(self): self.assertEqual(self.d.compare(1,True)["changes"][0]["kind"],"TYPE_CHANGED")
 def test_nested_path(self): self.assertEqual(self.d.compare({"a":{"b":1}},{"a":{"b":2}})["changes"][0]["path"],"/a/b")
 def test_pointer_escape(self): self.assertEqual(self.d.compare({"a/b":1},{"a/b":2})["changes"][0]["path"],"/a~1b")
 def test_array_add(self): self.assertEqual(self.d.compare([1],[1,2])["changes"][0]["path"],"/1")
 def test_array_remove(self): self.assertEqual(self.d.compare([1,2],[1])["changes"][0]["kind"],"REMOVED")
 def test_array_order_matters(self): self.assertEqual(self.d.compare([1,2],[2,1])["change_count"],2)
 def test_missing_vs_null(self): self.assertFalse(self.d.compare({}, {"x":None})["changes"][0]["before_present"])
 def test_null_vs_value(self): self.assertEqual(self.d.compare(None,0)["changes"][0]["kind"],"TYPE_CHANGED")
 def test_bool_not_int(self): self.assertEqual(self.d.compare(True,1)["changes"][0]["kind"],"TYPE_CHANGED")
 def test_input_unmodified(self):
  a={"x":[1]}; b={"x":[2]}; self.d.compare(a,b); self.assertEqual(a,{"x":[1]})
 def test_nonfinite_rejected(self):
  with self.assertRaises(ContractError): self.d.compare(float("nan"),1)
 def test_unsupported_rejected(self):
  with self.assertRaises(ContractError): self.d.compare({"x":object()},{})
