"""PRIME Engine 025 DEDUCE (DDC), position 25 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib,json
from typing import Any,Mapping,Sequence
ENGINE_ID,ENGINE_NAME,ENGINE_ACRONYM,STEP_NO="025","DEDUCE","DDC",25
ENGINE_CLASS,IMPLEMENTATION_CLASS="SKILL","SoundDeduction"
PROFILE,VERSION,MSSV_VERSION="TEST_ONLY","0.1.0-test-only","2.0.0"
class DeduceError(ValueError): pass

def _canon(v): return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False)
def _hash(v): return hashlib.sha256(_canon(v).encode()).hexdigest()

class SoundDeduction:
    canonical_engine_id,canonical_engine_name,canonical_step_no=ENGINE_ID,ENGINE_NAME,STEP_NO
    engine_class,implementation_class=ENGINE_CLASS,IMPLEMENTATION_CLASS
    def derive(self, premises: Sequence[Mapping[str,Any]], rules: Sequence[Mapping[str,Any]], *, max_steps: int=1000) -> dict:
        if type(max_steps) is not int or not 0<=max_steps<=10000: raise DeduceError("max_steps must be integer 0..10000")
        if not isinstance(premises,(list,tuple)) or not isinstance(rules,(list,tuple)): raise DeduceError("premises and rules must be sequences")
        facts={}; premise_rows=[]
        for p in premises:
            if not isinstance(p,Mapping) or set(p)!={"premise_id","atom","source_ref"}: raise DeduceError("each premise requires premise_id, atom and source_ref")
            pid,atom,src=p["premise_id"],p["atom"],p["source_ref"]
            if any(not isinstance(x,str) or not x for x in (pid,atom,src)): raise DeduceError("premise fields must be non-empty strings")
            if pid in {x["premise_id"] for x in premise_rows} or atom in facts: raise DeduceError("duplicate premise ID or atom")
            facts[atom]={"kind":"PREMISE","premise_id":pid,"source_ref":src}; premise_rows.append(dict(p))
        rule_rows=[]; seen_rule_ids=set()
        for r in rules:
            if not isinstance(r,Mapping) or set(r)!={"rule_id","if","then"}: raise DeduceError("each rule requires rule_id, if and then")
            rid,ants,con=r["rule_id"],r["if"],r["then"]
            if not isinstance(rid,str) or not rid or rid in seen_rule_ids: raise DeduceError("rule IDs must be unique non-empty strings")
            if not isinstance(ants,(list,tuple)) or not ants or any(not isinstance(a,str) or not a for a in ants) or len(set(ants))!=len(ants): raise DeduceError("rule antecedents must be unique non-empty atoms")
            if not isinstance(con,str) or not con: raise DeduceError("rule conclusion must be a non-empty atom")
            seen_rule_ids.add(rid); rule_rows.append({"rule_id":rid,"if":list(ants),"then":con})
        derived=[]; steps=0; changed=True
        while changed:
            changed=False
            for r in rule_rows:
                if all(a in facts for a in r["if"]) and r["then"] not in facts:
                    if steps>=max_steps: break
                    supporting=[facts[a] for a in r["if"]]
                    entry={"atom":r["then"],"kind":"DERIVED","rule_id":r["rule_id"],"premises":list(r["if"]),"support":supporting}
                    facts[r["then"]]=entry; derived.append(entry); steps+=1; changed=True
            if steps>=max_steps: break
        pending=[r["rule_id"] for r in rule_rows if all(a in facts for a in r["if"]) and r["then"] not in facts]
        saturated=not pending
        body={"schema":"PRIME-DEDUCE-DERIVATION/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"profile":PROFILE,"premises":premise_rows,"rules":rule_rows,"derived":derived,"known_atoms":sorted(facts),"steps":steps,"max_steps":max_steps,"saturated":saturated,"pending_rule_ids":pending,"claim_scope":"FOLLOWS_ONLY_IF_THE_SUPPLIED_PREMISES_AND_RULES_ARE_ACCEPTED_AS_VALID","mode":0}
        return {**body,"derivation_digest":_hash(body)}
