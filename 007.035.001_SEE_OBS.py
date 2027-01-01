"""PRIME Engine 035 SEE (OBS), position 14 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib,json
from typing import Any
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="035","SEE","OBS",14
ENGINE_CLASS,IMPLEMENTATION_CLASS="SKILL","ObservationLog"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
UNOBSERVED="UNOBSERVED"
class SeeError(ValueError): pass

def _canon(v): return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
def _json_value(v):
    if v is None or type(v) in (str,bool,int): return v
    if type(v) is float:
        import math
        if math.isfinite(v): return v
        raise SeeError("non-finite observation value")
    if isinstance(v,list): return [_json_value(x) for x in v]
    if isinstance(v,dict) and all(isinstance(k,str) for k in v): return {k:_json_value(x) for k,x in v.items()}
    raise SeeError("observation value must be finite JSON")
class ObservationLog:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def observe(self, *, observation_id: str, source_ref: str, method_id: str, method_version: str, observed_value: Any, evidence_bytes: bytes | None) -> dict:
        for name,value in (("observation_id",observation_id),("source_ref",source_ref),("method_id",method_id),("method_version",method_version)):
            if not isinstance(value,str) or not value: raise SeeError(f"{name} required")
        if observed_value==UNOBSERVED:
            if evidence_bytes is not None: raise SeeError("UNOBSERVED cannot carry measured evidence bytes")
            value=UNOBSERVED; state="UNOBSERVED"; evidence=None
        else:
            if not isinstance(evidence_bytes,bytes) or not evidence_bytes: raise SeeError("observed values require non-empty exact evidence bytes")
            value=_json_value(observed_value); state="OBSERVED"
            evidence={"byte_length":len(evidence_bytes),"sha256":hashlib.sha256(evidence_bytes).hexdigest()}
        body={"schema":"PRIME-SEE-OBSERVATION/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"observation_id":observation_id,"source_ref":source_ref,"method":{"method_id":method_id,"version":method_version},"observation":{"state":state,"value":value},"evidence":evidence,"non_claim":"SOURCE_AUTHENTICITY_AND_METHOD_VALIDITY_NOT_ESTABLISHED_BY_HASH"}
        return {**body,"observation_digest":_hash(body)}
