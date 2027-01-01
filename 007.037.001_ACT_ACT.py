"""PRIME Engine 037 ACT, position 16 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib,json
from datetime import datetime,timezone
from typing import Any,Mapping
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="037","ACT","ACT",16
ENGINE_CLASS,IMPLEMENTATION_CLASS="SKILL","ActionEngine"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
class ActError(ValueError): pass

def _canon(v): return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
def _finite(v):
    if v is None or type(v) in (str,bool,int): return v
    if type(v) is float:
        import math
        if math.isfinite(v): return v
        raise ActError("non-finite payload number")
    if isinstance(v,list): return [_finite(x) for x in v]
    if isinstance(v,dict) and all(isinstance(k,str) for k in v): return {k:_finite(x) for k,x in sorted(v.items())}
    raise ActError("payload must be finite JSON")
class ActionEngine:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def __init__(self): self._plans={}
    def plan(self, request: Mapping[str,Any], *, policy: Mapping[str,Any], authorization: Mapping[str,Any], now_utc: str, dry_run: bool=True) -> dict:
        if not isinstance(request,Mapping) or set(request)!={"action_id","target_ref","payload","idempotency_key"}: raise ActError("request keys mismatch")
        if not isinstance(policy,Mapping) or set(policy)!={"policy_id","version","allowed_action_ids","scope_prefixes"}: raise ActError("policy keys mismatch")
        if not isinstance(authorization,Mapping) or set(authorization)!={"actor_ref","authorization_ref","allowed_action_ids","scope","expires_utc"}: raise ActError("authorization keys mismatch")
        aid,target,key=request["action_id"],request["target_ref"],request["idempotency_key"]
        if any(not isinstance(x,str) or not x for x in (aid,target,key)): raise ActError("action, target and idempotency references required")
        if type(dry_run) is not bool or not dry_run: raise ActError("TEST_ONLY candidate permits dry-run planning only; execution is blocked")
        allowed=policy["allowed_action_ids"]
        if not isinstance(allowed,list) or aid not in allowed or aid not in authorization["allowed_action_ids"]: raise ActError("action not allowed by both policy and authorization")
        prefixes=policy["scope_prefixes"]
        if not isinstance(prefixes,list) or not any(target.startswith(p) for p in prefixes if isinstance(p,str)): raise ActError("target outside policy scope")
        if not isinstance(authorization["scope"],str) or not target.startswith(authorization["scope"]): raise ActError("target outside authorization scope")
        for k in ("actor_ref","authorization_ref","expires_utc"):
            if not isinstance(authorization[k],str) or not authorization[k]: raise ActError(f"{k} required")
        try:
            expiry=datetime.fromisoformat(authorization["expires_utc"].replace("Z","+00:00")); now=datetime.fromisoformat(now_utc.replace("Z","+00:00"))
            if expiry.tzinfo is None or now.tzinfo is None: raise ValueError()
        except ValueError as e: raise ActError("now and expiry must be offset-aware ISO-8601 timestamps") from e
        if now>=expiry: raise ActError("authorization expired")
        payload=_finite(request["payload"])
        body={"schema":"PRIME-ACTION-PLAN/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"action_id":aid,"target_ref":target,"payload":payload,"idempotency_key":key,"policy":{"policy_id":policy["policy_id"],"version":policy["version"]},"authorization":{"actor_ref":authorization["actor_ref"],"authorization_ref":authorization["authorization_ref"],"expires_utc":authorization["expires_utc"]},"dry_run":True,"status":"PLANNED_NOT_EXECUTED","execution":"NOT_PERFORMED"}
        digest=_hash(body); plan={**body,"plan_digest":digest}
        prior=self._plans.get(key)
        if prior is not None:
            if prior["plan_digest"]!=digest: raise ActError("idempotency key reused with different action bytes")
            return prior
        self._plans[key]=plan
        return plan
