"""036 STATE — TEST_ONLY bounded in-memory append-only transition tracker."""
from datetime import datetime
from prime_common import ContractError, canonical_json, digest, valid_identifier, validate_json, clone
ENGINE_ID="036"; ENGINE_NAME="STATE"; POSITION=15; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"
GENESIS="GENESIS"
class StateTracker:
    """Single-run bounded working state; hash-chains each transition; no durable persistence."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def __init__(self, run_id, *, max_entries=128, max_bytes=65536, max_transitions=256):
        self.run_id=valid_identifier(run_id,"run_id")
        for n,v in (("max_entries",max_entries),("max_bytes",max_bytes),("max_transitions",max_transitions)):
            if isinstance(v,bool) or not isinstance(v,int) or v<1: raise ContractError(n+" must be positive integer")
        self.max_entries=max_entries; self.max_bytes=max_bytes; self.max_transitions=max_transitions
        self._state={}; self._events=[]; self._closed=False
    @property
    def state(self): return clone(self._state)
    @property
    def events(self): return clone(self._events)
    def transition(self, key, value, *, actor, reason, policy_version, occurred_at):
        if self._closed: raise ContractError("run state is closed")
        valid_identifier(key,"state key"); valid_identifier(actor,"actor"); valid_identifier(reason,"reason"); valid_identifier(policy_version,"policy_version")
        _timestamp(occurred_at); validate_json(value)
        if key not in self._state and len(self._state)>=self.max_entries: raise ContractError("state entry limit exceeded")
        candidate=clone(self._state); candidate[key]=clone(value)
        if len(canonical_json(candidate).encode("utf-8"))>self.max_bytes: raise ContractError("state byte limit exceeded")
        if len(self._events)>=self.max_transitions: raise ContractError("transition limit exceeded")
        previous=self._events[-1]["hash"] if self._events else GENESIS
        event={"seq":len(self._events)+1,"run_id":self.run_id,"key":key,"before_hash":digest(self._state.get(key,{"__ABSENT__":True})),"after_hash":digest(value),"actor":actor,"reason":reason,"policy_version":policy_version,"occurred_at":occurred_at,"prev_hash":previous}
        event["hash"]=digest(event); self._events.append(event); self._state=candidate
        return clone(event)
    def verify(self):
        previous=GENESIS
        for index,event in enumerate(self._events,1):
            if event["seq"]!=index or event["prev_hash"]!=previous: return {"status":"FAIL","event":index}
            body={k:v for k,v in event.items() if k!="hash"}
            if digest(body)!=event["hash"]: return {"status":"FAIL","event":index}
            previous=event["hash"]
        return {"status":"PASS","event_count":len(self._events),"head":previous,"state_hash":digest(self._state)}
    def close(self):
        if self._closed: raise ContractError("run state already closed")
        verify=self.verify()
        if verify["status"]!="PASS": raise ContractError("state transition chain invalid")
        self._closed=True
        return {"status":"CLOSED_TEST_ONLY","run_id":self.run_id,"state":self.state,"state_hash":verify["state_hash"],"event_count":len(self._events),"event_head":verify["head"],"durable_persistence":"NOT_IMPLEMENTED"}
def _timestamp(value):
    if not isinstance(value,str): raise ContractError("occurred_at must be an ISO-8601 string")
    try: d=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: raise ContractError("invalid occurred_at")
    if d.tzinfo is None: raise ContractError("occurred_at requires timezone")
