import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).with_name("007.027.001_CALCULATE_CAL.py");s=importlib.util.spec_from_file_location("calc_candidate",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def req(op="+",a="1.25",b="2.75",lu="m",ru="m",rounding=None): return {"request_id":"r1","operator":op,"left":a,"right":b,"left_unit":lu,"right_unit":ru,"rounding":rounding or {"mode":"NONE","precision":"EXACT"},"arithmetic_model":{"id":"EXACT_RATIONAL","version":"1"}}
class T(unittest.TestCase):
 def setUp(self): self.e=m.AggregationCalc()
 def test_identity(self): self.assertEqual((self.e.canonical_engine_id,self.e.canonical_step_no),("027",24))
 def test_add_exact(self): self.assertEqual(self.e.calculate(req())["result"]["numerator"],4)
 def test_subtract(self): self.assertEqual(self.e.calculate(req("-"))["result"]["numerator"],-3)
 def test_multiply(self): self.assertEqual(self.e.calculate(req("*"))["result"]["numerator"],55)
 def test_divide(self): self.assertEqual(self.e.calculate(req("/","1","4"))["result"]["exact"] if "exact" in self.e.calculate(req("/","1","4"))["result"] else self.e.calculate(req("/","1","4"))["result"]["numerator"],1)
 def test_zero_division(self):
  with self.assertRaises(m.CalculateError): self.e.calculate(req("/","1","0"))
 def test_unit_mismatch(self):
  with self.assertRaises(m.CalculateError): self.e.calculate(req("+","1","2","m","s"))
 def test_float_rejected(self):
  with self.assertRaises(m.CalculateError): self.e.calculate(req("+",1.2,"2"))
 def test_bool_rejected(self):
  with self.assertRaises(m.CalculateError): self.e.calculate(req("+",True,"2"))
 def test_operator_rejected(self):
  with self.assertRaises(m.CalculateError): self.e.calculate(req("**","2","10"))
 def test_rounding(self):
  x=self.e.calculate(req("/","1","3","1","1",{"mode":"HALF_UP","precision":2})); self.assertEqual(x["result"]["rounded"],"0.33")
if __name__=="__main__": unittest.main(verbosity=2)
