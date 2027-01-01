"""PRIME Engine 033 AGREE (CNS), position 33 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib,json
from decimal import Decimal,InvalidOperation
from typing import Any,Mapping,Sequence
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="033","AGREE","CNS",33
ENGINE_CLASS,IMPLEMENTATION_CLASS="SKILL","KnowledgeConsistency"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
class AgreeError(ValueError): pass

def _canon(v): return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
def _eq(a,b): return type(a) is type(b) and _canon(a)==_canon(b)
def _dec(v):
    if type(v) in (bool,float): raise AgreeError("numeric tolerance requires exact non-bool values; float rejected")
    try: d=Decimal(str(v))
    except (InvalidOperation,ValueError) as e: raise AgreeError("invalid decimal") from e
    if not d.is_finite(): raise AgreeError("non-finite decimal")
    return d
class KnowledgeConsistency:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def assess(self, items: Sequence[Mapping[str,Any]], *, policy: Mapping[str,Any]) -> dict:
        if not isinstance(items,(list,tuple)) or len(items)<2: raise AgreeError("at least two comparison items are required")
        refs=[]
        for x in items:
            if not isinstance(x,Mapping) or set(x)!={"record_ref","value"}: raise AgreeError("each item requires record_ref and value")
            if not isinstance(x["record_ref"],str) or not x["record_ref"]: raise AgreeError("record_ref required")
            if x["record_ref"] in refs: raise AgreeError("record_ref values must be unique")
            refs.append(x["record_ref"])
        if not isinstance(policy,Mapping) or not isinstance(policy.get("policy_id"),str) or not isinstance(policy.get("version"),str): raise AgreeError("pinned policy ID/version required")
        method=policy.get("method")
        if method not in ("EXACT_TYPED","NUMERIC_TOLERANCE"): raise AgreeError("unsupported consistency policy")
        tol=None
        if method=="NUMERIC_TOLERANCE":
            if "tolerance" not in policy: raise AgreeError("predeclared tolerance required")
            tol=_dec(policy["tolerance"])
            if tol<0: raise AgreeError("negative tolerance")
        pairs=[]; conflicts=[]
        for i in range(len(items)):
            for j in range(i+1,len(items)):
                a,b=items[i]["value"],items[j]["value"]
                equal=_eq(a,b) if method=="EXACT_TYPED" else abs(_dec(a)-_dec(b))<=tol
                row={"left_ref":refs[i],"right_ref":refs[j],"status":"CONSISTENT" if equal else "CONFLICT","left_value":a,"right_value":b}
                pairs.append(row)
                if not equal: conflicts.append(row)
        state="CONSISTENT" if not conflicts else "CONFLICTS_RETAINED"
        body={"schema":"PRIME-AGREE-ASSESSMENT/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"policy":{"policy_id":policy["policy_id"],"version":policy["version"],"method":method,"tolerance":policy.get("tolerance")},"pairwise_results":pairs,"conflicts":conflicts,"state":state,"interpretation":"CONSISTENCY_ASSESSMENT_NOT_TRUTH_ADJUDICATION"}
        return {**body,"assessment_digest":_hash(body)}
