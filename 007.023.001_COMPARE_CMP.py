"""PRIME Engine 023 COMPARE (CMP), position 21 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib, json
from decimal import Decimal, InvalidOperation
from typing import Any, Mapping, Sequence
ENGINE_ID, ENGINE_NAME, ENGINE_ACRONYM, STEP_NO = "023", "COMPARE", "CMP", 21
ENGINE_CLASS, IMPLEMENTATION_CLASS = "SKILL", "RowComparator"
PROFILE, VERSION, MSSV_VERSION = "TEST_ONLY", "0.1.0-test-only", "2.0.0"
FIELDS=("SEQUENCE","LOCATION","MODE","SOURCE","RELATION","TARGET","QUANTITY","RESULT","OBSERVATION","CAUSE")
class CompareError(ValueError): pass

def _canon(v): return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False)
def _digest(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
def _typed_equal(a,b): return type(a) is type(b) and _canon(a)==_canon(b)
def _decimal(v):
    if type(v) is bool or type(v) is float: raise CompareError("numeric tolerance requires exact int/string/Decimal values; floats/bools are rejected")
    try: d=Decimal(str(v))
    except (InvalidOperation,ValueError) as e: raise CompareError("invalid decimal value") from e
    if not d.is_finite(): raise CompareError("non-finite decimal")
    return d

class RowComparator:
    canonical_engine_id, canonical_engine_name, canonical_step_no = ENGINE_ID, ENGINE_NAME, STEP_NO
    engine_class, implementation_class = ENGINE_CLASS, IMPLEMENTATION_CLASS
    def compare(self, left: Any, right: Any, *, policy: Mapping[str,Any], fields: Sequence[str] | None=None, left_ref: str="left", right_ref: str="right") -> dict:
        if not isinstance(policy,Mapping): raise CompareError("a predeclared policy is required")
        method=policy.get("method")
        if method not in ("EXACT_TYPED","NUMERIC_TOLERANCE"): raise CompareError("unsupported comparison method")
        policy_id, version=policy.get("policy_id"),policy.get("version")
        if not isinstance(policy_id,str) or not policy_id or not isinstance(version,str) or not version: raise CompareError("policy ID/version required")
        if isinstance(left,Mapping) and isinstance(right,Mapping):
            keys=list(fields) if fields is not None else sorted(set(left)|set(right))
            if len(set(keys))!=len(keys) or any(not isinstance(k,str) for k in keys): raise CompareError("field selection must be unique strings")
            pairs=[(k,left.get(k,_MISSING),right.get(k,_MISSING)) for k in keys]
        else:
            if fields is not None: raise CompareError("fields selection applies only to object comparisons")
            pairs=[("VALUE",left,right)]
        statuses={};
        for key,a,b in pairs:
            if a is _MISSING or b is _MISSING: status="MISSING_LEFT" if a is _MISSING else "MISSING_RIGHT"
            elif method=="EXACT_TYPED": status="MATCH" if _typed_equal(a,b) else "DIFFERS"
            else:
                if "tolerance" not in policy: raise CompareError("tolerance must be declared before comparison")
                tol=_decimal(policy["tolerance"])
                if tol<0: raise CompareError("tolerance cannot be negative")
                delta=abs(_decimal(a)-_decimal(b)); status="MATCH_WITHIN_DECLARED_TOLERANCE" if delta<=tol else "DIFFERS"
            statuses[key]={"status":status,"left":None if a is _MISSING else a,"right":None if b is _MISSING else b}
        counts={k:sum(1 for v in statuses.values() if v["status"]==k) for k in ("MATCH","MATCH_WITHIN_DECLARED_TOLERANCE","DIFFERS","MISSING_LEFT","MISSING_RIGHT")}
        body={"schema":"PRIME-COMPARE-RESULT/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"left_ref":left_ref,"right_ref":right_ref,"policy":{"policy_id":policy_id,"version":version,"method":method,"tolerance":policy.get("tolerance")},"field_statuses":statuses,"summary":counts,"interpretation":"COMPARISON_ONLY_NOT_A_TRUTH_VERDICT"}
        return {**body,"comparison_digest":_digest(body)}

class _Missing: pass
_MISSING=_Missing()
