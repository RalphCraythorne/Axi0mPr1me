import unittest
from prime_common import ContractError
from loader import load_engine
class TestPredict(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.p=load_engine().Predictor()
 def runp(self,**kw): return self.p.predict(kw.pop("x",3),slope=kw.pop("slope",2),intercept=kw.pop("intercept",1),model_version=kw.pop("model_version","m1"),input_snapshot_ref=kw.pop("input_snapshot_ref","snap1"))
 def test_linear(self): self.assertEqual(self.runp()["prediction"],"7")
 def test_mode0(self): self.assertEqual(self.runp()["mode"],0)
 def test_uncalibrated(self): self.assertEqual(self.runp()["calibration_status"],"UNCALIBRATED")
 def test_not_trained(self): self.assertEqual(self.runp()["training_status"],"NOT_TRAINED_BY_ENGINE")
 def test_negative_slope(self): self.assertEqual(self.runp(slope=-2)["prediction"],"-5")
 def test_decimal_exact(self): self.assertEqual(self.runp(x="0.1",slope="0.2",intercept="0.3")["prediction"],"0.32")
 def test_zero(self): self.assertEqual(self.runp(x=0,slope=5,intercept=0)["prediction"],"0")
 def test_decimal_string_output(self): self.assertIsInstance(self.runp()["prediction"],str)
 def test_bool_rejected(self):
  with self.assertRaises(ContractError): self.runp(x=True)
 def test_nan_rejected(self):
  with self.assertRaises(ContractError): self.runp(x="NaN")
 def test_infinity_rejected(self):
  with self.assertRaises(ContractError): self.runp(slope="Infinity")
 def test_model_version_required(self):
  with self.assertRaises(ContractError): self.runp(model_version=" ")
 def test_snapshot_required(self):
  with self.assertRaises(ContractError): self.runp(input_snapshot_ref="")
 def test_no_calibration_claim(self): self.assertEqual(self.runp()["uncertainty"],"NOT_ESTIMATED")
 def test_truth_promotion_blocked(self): self.assertEqual(self.runp()["truth_promotion"],"PROHIBITED")
