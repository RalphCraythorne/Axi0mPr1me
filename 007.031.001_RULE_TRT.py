"""PRIME Engine 031 RULE (TRT), position 31 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib,json
from typing import Any,Sequence
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="031","RULE","TRT",31
ENGINE_CLASS,IMPLEMENTATION_CLASS="SKILL","TruthTable"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
class RuleError(ValueError): pass
VALUES=frozenset({"TRUE","FALSE","UNKNOWN"})

def _canon(v): return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
def _neg(x): return {"TRUE":"FALSE","FALSE":"TRUE","UNKNOWN":"UNKNOWN"}[x]
def _and(a,b): return "FALSE" if "FALSE" in (a,b) else ("TRUE" if a==b=="TRUE" else "UNKNOWN")
def _or(a,b): return "TRUE" if "TRUE" in (a,b) else ("FALSE" if a==b=="FALSE" else "UNKNOWN")
class TruthTable:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def apply(self, rule_id: str, operator: str, operands: Sequence[str], *, mode: int, rule_version: str="1") -> dict:
        if type(mode) is not int or mode not in (0,1): raise RuleError("MODE must be integer 0 or 1; bool/string are not accepted")
        if not isinstance(rule_id,str) or not rule_id or not isinstance(rule_version,str) or not rule_version: raise RuleError("rule ID/version required")
        if not isinstance(operands,(list,tuple)) or not operands or any(x not in VALUES for x in operands): raise RuleError("operands must be non-empty TRUE/FALSE/UNKNOWN sequence")
        if mode==0 and "UNKNOWN" in operands: raise RuleError("MODE 0 classical rules require TRUE/FALSE only")
        if operator=="NOT" and len(operands)==1: value=_neg(operands[0])
        elif operator in ("AND","OR") and len(operands)>=2:
            fn=_and if operator=="AND" else _or
            value=operands[0]
            for x in operands[1:]: value=fn(value,x)
        elif operator in ("XOR","IFF") and len(operands)==2:
            if "UNKNOWN" in operands: value="UNKNOWN"
            else:
                same=operands[0]==operands[1]; value=("FALSE" if same else "TRUE") if operator=="XOR" else ("TRUE" if same else "FALSE")
        elif operator=="IMPLIES" and len(operands)==2: value=_or(_neg(operands[0]),operands[1])
        else: raise RuleError("unsupported operator or arity")
        body={"schema":"PRIME-RULE-APPLICATION/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"rule_id":rule_id,"rule_version":rule_version,"operator":operator,"operands":list(operands),"mode":mode,"truth_domain":["TRUE","FALSE"] if mode==0 else ["TRUE","FALSE","UNKNOWN"],"value":value,"interpretation":"RULE_APPLICATION_NOT_EVIDENCE_OR_VERDICT"}
        return {**body,"application_digest":_hash(body)}
