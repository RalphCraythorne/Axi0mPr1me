"""020 ORDER — TEST_ONLY sequence ordering and validation candidate."""
from prime_common import ContractError, validate_record, clone

ENGINE_ID="020"; ENGINE_NAME="ORDER"; POSITION=11; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"

class SequenceEnforcer:
    """Validates supplied sequence order; never allocates or commits sequence IDs."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def check(self, sequences, *, prior_sequence=None, contiguous=False):
        if not isinstance(sequences,(list,tuple)): raise ContractError("sequences must be a list or tuple")
        vals=list(sequences)
        for n in vals:
            if isinstance(n,bool) or not isinstance(n,int) or n<=0: raise ContractError("sequence must be a positive integer")
        if len(set(vals))!=len(vals): raise ContractError("duplicate sequence")
        if prior_sequence is not None and (isinstance(prior_sequence,bool) or not isinstance(prior_sequence,int) or prior_sequence<0): raise ContractError("prior_sequence must be a non-negative integer")
        if any(a>=b for a,b in zip(vals,vals[1:])): raise ContractError("sequence list is not strictly increasing")
        if prior_sequence is not None and vals and vals[0]<=prior_sequence: raise ContractError("sequence does not exceed prior ledger sequence")
        if contiguous and any(b!=a+1 for a,b in zip(vals,vals[1:])): raise ContractError("sequence gap under contiguous policy")
        return {"status":"PASS","sequences":vals,"count":len(vals),"strictly_increasing":True,"prior_sequence":prior_sequence,"allocation_performed":False,"ledger_commit_performed":False}
    def order_records(self, records, *, prior_sequence=None):
        if not isinstance(records,(list,tuple)): raise ContractError("records must be a list or tuple")
        validated=[validate_record(r) for r in records]
        seqs=[r["SEQUENCE"] for r in validated]
        if len(set(seqs))!=len(seqs): raise ContractError("duplicate sequence")
        if prior_sequence is not None and any(s<=prior_sequence for s in seqs): raise ContractError("sequence does not exceed prior ledger sequence")
        indexed=sorted(enumerate(validated), key=lambda pair: pair[1]["SEQUENCE"])
        ordered=[clone(r) for _,r in indexed]
        self.check([r["SEQUENCE"] for r in ordered], prior_sequence=prior_sequence)
        return {"status":"PASS","records":ordered,"sequences":[r["SEQUENCE"] for r in ordered],"input_ordinals":[i for i,_ in indexed],"allocation_performed":False,"ledger_commit_performed":False}
