"""022 MAP — TEST_ONLY deterministic typed graph candidate."""
from collections import deque
from prime_common import ContractError, validate_record, digest
ENGINE_ID="022"; ENGINE_NAME="MAP"; POSITION=12; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"

class GraphOps:
    """Builds immutable-style graph projections; does not infer truth or mutate records."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    ALLOWED_EDGE_KINDS={"CAUSE","DEPENDENCY","PROVENANCE","EVIDENCE","STRUCTURAL","OTHER"}
    def build(self, records, edges=()):
        if not isinstance(records,(list,tuple)): raise ContractError("records must be a list or tuple")
        rows=[validate_record(r) for r in records]
        ids=[r["SEQUENCE"] for r in rows]
        if len(ids)!=len(set(ids)): raise ContractError("duplicate node sequence")
        nodes={r["SEQUENCE"]:{"sequence":r["SEQUENCE"],"record_hash":digest(r)} for r in rows}
        if not isinstance(edges,(list,tuple)): raise ContractError("edges must be a list or tuple")
        parsed=[]; seen=set()
        for edge in edges:
            if not isinstance(edge,dict) or set(edge)!={"from_sequence","to_sequence","kind"}: raise ContractError("edge requires from_sequence, to_sequence, kind")
            a,b,k=edge["from_sequence"],edge["to_sequence"],edge["kind"]
            if isinstance(a,bool) or not isinstance(a,int) or isinstance(b,bool) or not isinstance(b,int): raise ContractError("edge endpoints must be integers")
            if a not in nodes or b not in nodes: raise ContractError("edge endpoint missing")
            if not isinstance(k,str) or k not in self.ALLOWED_EDGE_KINDS: raise ContractError("unsupported edge kind")
            item=(a,b,k)
            if item in seen: raise ContractError("duplicate edge")
            seen.add(item); parsed.append({"from_sequence":a,"to_sequence":b,"kind":k})
        parsed.sort(key=lambda e:(e["from_sequence"],e["to_sequence"],e["kind"]))
        adjacency={n:[] for n in nodes}
        for e in parsed: adjacency[e["from_sequence"]].append(e["to_sequence"])
        for k in adjacency: adjacency[k].sort()
        cycle=self._cycle(adjacency)
        return {"status":"PASS","nodes":[nodes[n] for n in sorted(nodes)],"edges":parsed,"adjacency":{str(k):v for k,v in sorted(adjacency.items())},"has_cycle":cycle,"acyclic":not cycle}
    def reachable(self, graph, source, target):
        adjacency={int(k):v for k,v in graph["adjacency"].items()}
        if source not in adjacency or target not in adjacency: raise ContractError("unknown graph node")
        queue=deque([source]); seen=set()
        while queue:
            n=queue.popleft()
            if n==target: return True
            if n in seen: continue
            seen.add(n); queue.extend(x for x in adjacency[n] if x not in seen)
        return False
    @staticmethod
    def _cycle(adjacency):
        colour={n:0 for n in adjacency}
        def visit(n):
            colour[n]=1
            for child in adjacency[n]:
                if colour[child]==1: return True
                if colour[child]==0 and visit(child): return True
            colour[n]=2; return False
        return any(colour[n]==0 and visit(n) for n in sorted(adjacency))
