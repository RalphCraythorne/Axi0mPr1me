"""PRIME Engine 039 KNOW (KNW), position 39 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib,json
from copy import deepcopy
from typing import Any,Mapping
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="039","KNOW","KNW",39
ENGINE_CLASS,IMPLEMENTATION_CLASS="ORC","KnowledgeStore"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
class KnowError(ValueError): pass

def _canon(v): return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()
def _finite(v):
    if v is None or type(v) in (str,bool,int): return v
    if type(v) is float:
        import math
        if math.isfinite(v): return v
        raise KnowError("non-finite value")
    if isinstance(v,list): return [_finite(x) for x in v]
    if isinstance(v,dict) and all(isinstance(k,str) for k in v): return {k:_finite(x) for k,x in sorted(v.items())}
    raise KnowError("knowledge content must be finite JSON")
class KnowledgeStore:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def __init__(self): self._events=[]; self._items={}
    def append(self, *, knowledge_id: str, content: Any, source_ref: str, qualification_ref: str, input_status: str="QUALIFIED_TEST_FIXTURE", supersedes: str|None=None) -> dict:
        for k,v in (("knowledge_id",knowledge_id),("source_ref",source_ref),("qualification_ref",qualification_ref)):
            if not isinstance(v,str) or not v: raise KnowError(f"{k} required")
        if input_status!="QUALIFIED_TEST_FIXTURE": raise KnowError("only explicitly labelled TEST_ONLY qualified fixtures can be added")
        if knowledge_id in self._items: raise KnowError("knowledge IDs are append-only and cannot be reused")
        if supersedes is not None and (not isinstance(supersedes,str) or supersedes not in self._items): raise KnowError("supersedes must reference an existing knowledge item")
        val=_finite(content)
        prior=self._events[-1]["event_digest"] if self._events else "GENESIS"
        body={"schema":"PRIME-KNOWLEDGE-EVENT/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"event_index":len(self._events)+1,"previous_event_digest":prior,"knowledge_id":knowledge_id,"content":val,"content_digest":_hash(val),"source_ref":source_ref,"qualification_ref":qualification_ref,"input_status":input_status,"supersedes":supersedes,"operation":"APPEND_VERSION_ONLY"}
        event={**body,"event_digest":_hash(body)}
        self._events.append(event); self._items[knowledge_id]=event
        return deepcopy(event)
    def get(self, knowledge_id: str) -> dict:
        if knowledge_id not in self._items: raise KnowError("knowledge item not found")
        return deepcopy(self._items[knowledge_id])
    def history(self) -> list[dict]: return deepcopy(self._events)
    def snapshot(self) -> dict:
        body={"schema":"PRIME-KNOWLEDGE-SNAPSHOT/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"event_count":len(self._events),"head_digest":self._events[-1]["event_digest"] if self._events else "GENESIS","items":{k:deepcopy(v) for k,v in sorted(self._items.items())}}
        return {**body,"snapshot_digest":_hash(body)}
    def verify(self) -> bool:
        previous="GENESIS"
        for i,e in enumerate(self._events,1):
            if e["event_index"]!=i or e["previous_event_digest"]!=previous: return False
            body={k:v for k,v in e.items() if k!="event_digest"}
            if _hash(body)!=e["event_digest"] or _hash(e["content"])!=e["content_digest"]: return False
            previous=e["event_digest"]
        return True
