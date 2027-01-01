"""030 CONCLUDE — TEST_ONLY evidence-aware conclusion assembly candidate."""
from prime_common import ContractError, valid_identifier
ENGINE_ID="030"; ENGINE_NAME="CONCLUDE"; POSITION=29; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"
class ConclusionRegistry:
    """Assembles basis status without inventing evidence or upgrading verdict/mode."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    BASIS_STATES={"SUPPORTS","REFUTES","UNKNOWN","CONFLICT","HELD","NOT_TESTED","NOT_PROVED","FAILED"}
    def assemble(self, conclusion_id, claim_ref, bases):
        valid_identifier(conclusion_id,"conclusion_id"); valid_identifier(claim_ref,"claim_ref")
        if not isinstance(bases,(list,tuple)): raise ContractError("bases must be a list or tuple")
        ids=set(); accepted=[]
        for b in bases:
            if not isinstance(b,dict) or set(b)!={"basis_id","claim_ref","status","basis_ref"}: raise ContractError("basis has invalid shape")
            bid=valid_identifier(b["basis_id"],"basis_id"); valid_identifier(b["basis_ref"],"basis_ref")
            if bid in ids: raise ContractError("duplicate basis_id")
            ids.add(bid)
            if b["claim_ref"]!=claim_ref: raise ContractError("basis claim_ref mismatch")
            if b["status"] not in self.BASIS_STATES: raise ContractError("unsupported basis status")
            accepted.append(dict(b))
        accepted.sort(key=lambda x:x["basis_id"])
        states={b["status"] for b in accepted}
        if not accepted or "CONFLICT" in states or ("SUPPORTS" in states and "REFUTES" in states): status="CONFLICT" if "CONFLICT" in states or ("SUPPORTS" in states and "REFUTES" in states) else "UNRESOLVED"
        elif states=={"SUPPORTS"}: status="SUPPORTED_CANDIDATE_MODE0"
        elif states=={"REFUTES"}: status="REFUTED_CANDIDATE_MODE0"
        else: status="UNRESOLVED"
        return {"status":status,"conclusion_id":conclusion_id,"claim_ref":claim_ref,"mode":0,"bases":accepted,"basis_count":len(accepted),"uncertainty_retained":True,"conflict_retained":status=="CONFLICT","verdict_assigned":False,"verified1_promotion":False}
