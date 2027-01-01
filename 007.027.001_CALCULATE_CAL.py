"""PRIME Engine 027 CALCULATE (CAL), position 24 — TEST_ONLY candidate."""
from __future__ import annotations
from decimal import Decimal, localcontext, ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_DOWN, ROUND_UP
from fractions import Fraction
import hashlib,json
from typing import Any,Mapping
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="027","CALCULATE","CAL",24
ENGINE_CLASS,IMPLEMENTATION_CLASS="SKILL","AggregationCalc"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
_ROUND={"HALF_EVEN":ROUND_HALF_EVEN,"HALF_UP":ROUND_HALF_UP,"DOWN":ROUND_DOWN,"UP":ROUND_UP}
class CalculateError(ValueError): pass

def _fraction(v):
    if type(v) is bool or type(v) is float: raise CalculateError("bool and binary float operands are rejected")
    if type(v) is int: return Fraction(v,1)
    if isinstance(v,str):
        try: return Fraction(Decimal(v))
        except Exception as e: raise CalculateError("operand must be an exact integer or decimal string") from e
    if isinstance(v,Mapping) and set(v)=={"numerator","denominator"} and type(v["numerator"]) is int and type(v["denominator"]) is int and v["denominator"]!=0:
        return Fraction(v["numerator"],v["denominator"])
    raise CalculateError("operand must be int, decimal string or rational mapping")
def _canon(v): return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
class AggregationCalc:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def calculate(self, request: Mapping[str,Any]) -> dict:
        if not isinstance(request,Mapping) or set(request)!={"request_id","operator","left","right","left_unit","right_unit","rounding","arithmetic_model"}: raise CalculateError("request keys do not match contract")
        if not isinstance(request["request_id"],str) or not request["request_id"]: raise CalculateError("request_id required")
        op=request["operator"]
        if op not in ("+","-","*","/"): raise CalculateError("only + - * / are permitted")
        a,b=_fraction(request["left"]),_fraction(request["right"])
        if max(a.numerator.bit_length(),a.denominator.bit_length(),b.numerator.bit_length(),b.denominator.bit_length())>4096: raise CalculateError("operand exceeds size limit")
        lu,ru=request["left_unit"],request["right_unit"]
        if not isinstance(lu,str) or not lu or not isinstance(ru,str) or not ru: raise CalculateError("unit IDs required")
        if op in ("+","-") and lu!=ru: raise CalculateError("addition/subtraction require identical unit IDs; no implicit conversion")
        if op=="+": result=a+b; unit=lu
        elif op=="-": result=a-b; unit=lu
        elif op=="*": result=a*b; unit=f"({lu})*({ru})"
        else:
            if b==0: raise CalculateError("division by zero")
            result=a/b; unit=f"({lu})/({ru})"
        if max(result.numerator.bit_length(),result.denominator.bit_length())>8192: raise CalculateError("result exceeds size limit")
        rounding=request["rounding"]
        if not isinstance(rounding,Mapping): raise CalculateError("rounding declaration required")
        if rounding=={"mode":"NONE","precision":"EXACT"}: rounded=None
        elif set(rounding)=={"mode","precision"} and rounding["mode"] in _ROUND and type(rounding["precision"]) is int and 0<=rounding["precision"]<=18:
            with localcontext() as ctx:
                ctx.prec=50
                dec=Decimal(result.numerator)/Decimal(result.denominator)
                quantum=Decimal(1).scaleb(-rounding["precision"])
                rounded=format(dec.quantize(quantum,rounding=_ROUND[rounding["mode"]]),"f")
        else: raise CalculateError("invalid or undeclared rounding mode/precision")
        body={"schema":"PRIME-CALCULATION/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"request_id":request["request_id"],"operator":op,"left":{"exact":f"{a.numerator}/{a.denominator}","unit":lu},"right":{"exact":f"{b.numerator}/{b.denominator}","unit":ru},"result":{"numerator":result.numerator,"denominator":result.denominator,"unit":unit,"rounded":rounded},"rounding":dict(rounding),"arithmetic_model":request["arithmetic_model"],"interpretation":"COMPUTED_VALUE_NOT_A_TRUTH_OR_REAL_WORLD_VERDICT"}
        return {**body,"result_digest":_hash(body)}
