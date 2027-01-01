"""PRIME Engine 029 WHY (CAU), position 28 — TEST_ONLY candidate."""
from __future__ import annotations
from fractions import Fraction
import hashlib,json
from typing import Any,Mapping
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="029","WHY","CAU",28
ENGINE_CLASS,IMPLEMENTATION_CLASS="SKILL","CausalSim"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
class WhyError(ValueError): pass

def _num(v):
    if type(v) is bool or type(v) is float: raise WhyError("causal model numeric values must be exact integers/decimal strings")
    if type(v) is int: return Fraction(v)
    if isinstance(v,str):
        try: return Fraction(v)
        except Exception as e: raise WhyError(f"invalid exact number: {v!r}") from e
    raise WhyError("numeric value must be int or exact rational/decimal string")
def _canon(v): return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
def _fraction_text(f): return f"{f.numerator}/{f.denominator}"
class CausalSim:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def simulate(self, model: Mapping[str,Any], *, exogenous: Mapping[str,Any], interventions: Mapping[str,Any] | None=None) -> dict:
        if not isinstance(model,Mapping) or set(model)!={"model_id","version","variables"}: raise WhyError("model requires model_id, version and variables")
        if not all(isinstance(model[k],str) and model[k] for k in ("model_id","version")): raise WhyError("model identity required")
        if not isinstance(model["variables"],(list,tuple)) or not model["variables"]: raise WhyError("variables must be a non-empty sequence")
        if not isinstance(exogenous,Mapping): raise WhyError("exogenous values must be a mapping")
        interventions={} if interventions is None else interventions
        if not isinstance(interventions,Mapping): raise WhyError("interventions must be a mapping")
        equations={}
        for v in model["variables"]:
            if not isinstance(v,Mapping) or set(v)!={"id","intercept","parents"}: raise WhyError("each variable needs id, intercept and parents")
            vid=v["id"]
            if not isinstance(vid,str) or not vid or vid in equations: raise WhyError("variable IDs must be unique")
            if not isinstance(v["parents"],Mapping) or any(not isinstance(p,str) or not p for p in v["parents"]): raise WhyError("parents must map variable IDs to coefficients")
            equations[vid]={"intercept":_num(v["intercept"]),"parents":{p:_num(c) for p,c in v["parents"].items()}}
        known=set(equations)|set(exogenous)
        for vid,e in equations.items():
            for p in e["parents"]:
                if p not in known: raise WhyError(f"unknown parent {p!r} for {vid}")
                if p==vid: raise WhyError("self-cycle detected")
        if set(interventions)-set(equations): raise WhyError("intervention target is not a model variable")
        # Deterministic topological order. An intervention breaks incoming edges for that variable.
        pending=set(equations); done=set(exogenous); order=[]
        while pending:
            ready=sorted(v for v in pending if v in interventions or set(equations[v]["parents"]) <= done)
            if not ready: raise WhyError("cycle or unresolved parent dependency")
            for vid in ready: pending.remove(vid); done.add(vid); order.append(vid)
        vals={k:_num(v) for k,v in exogenous.items()}
        for vid in order:
            if vid in interventions: vals[vid]=_num(interventions[vid]); continue
            e=equations[vid]
            vals[vid]=e["intercept"]+sum((coef*vals[parent] for parent,coef in e["parents"].items()),Fraction(0))
        body={"schema":"PRIME-WHY-SIMULATION/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"model_id":model["model_id"],"model_version":model["version"],"model_digest":_hash(model),"topological_order":order,"exogenous":{k:_fraction_text(_num(v)) for k,v in sorted(exogenous.items())},"interventions":{k:_fraction_text(_num(v)) for k,v in sorted(interventions.items())},"values":{k:_fraction_text(v) for k,v in sorted(vals.items())},"status":"SIMULATION_ONLY","non_claim":"DOES_NOT_DISCOVER_CAUSAL_STRUCTURE_OR_PROVE_REAL_WORLD_CAUSATION"}
        return {**body,"simulation_digest":_hash(body)}
