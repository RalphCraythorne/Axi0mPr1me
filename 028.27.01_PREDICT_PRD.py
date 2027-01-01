"""028 PREDICT — TEST_ONLY explicitly uncalibrated linear forecast candidate."""
from decimal import Decimal, InvalidOperation, localcontext
from prime_common import ContractError, valid_identifier
ENGINE_ID="028"; ENGINE_NAME="PREDICT"; POSITION=27; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"

def _decimal(v,label):
    if isinstance(v,bool): raise ContractError(label+" must be a finite decimal")
    try: d=Decimal(str(v))
    except (InvalidOperation,ValueError,TypeError): raise ContractError(label+" must be a finite decimal")
    if not d.is_finite(): raise ContractError(label+" must be finite")
    if len(d.as_tuple().digits)>128 or abs(d.adjusted())>1000: raise ContractError(label+" exceeds numeric bounds")
    return d

def _fmt(d):
    s=format(d.normalize(),"f")
    return "0" if s in ("-0","-0.0","") else s
class Predictor:
    """Uses caller-pinned linear coefficients; does not train or calibrate a model."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def predict(self, x, *, slope, intercept, model_version, input_snapshot_ref):
        valid_identifier(model_version,"model_version"); valid_identifier(input_snapshot_ref,"input_snapshot_ref")
        dx=_decimal(x,"x"); ds=_decimal(slope,"slope"); di=_decimal(intercept,"intercept")
        with localcontext() as ctx:
            ctx.prec=128
            y=ds*dx+di
        return {"status":"PREDICTION_MODE0","mode":0,"x":_fmt(dx),"prediction":_fmt(y),"model_version":model_version,"input_snapshot_ref":input_snapshot_ref,"model_type":"LINEAR_COEFFICIENTS","training_status":"NOT_TRAINED_BY_ENGINE","calibration_status":"UNCALIBRATED","uncertainty":"NOT_ESTIMATED","truth_promotion":"PROHIBITED"}
