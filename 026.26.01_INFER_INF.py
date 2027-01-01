"""026 INFER — TEST_ONLY transparent defeasible inference candidate."""
from prime_common import ContractError, valid_identifier
ENGINE_ID="026"; ENGINE_NAME="INFER"; POSITION=26; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"
class DefeasibleInference:
    """Applies explicitly supplied simple rules; unresolved conflicts are preserved."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def infer(self, facts, rules, *, ruleset_version):
        if not isinstance(facts,(list,tuple,set,frozenset)) or any(not isinstance(x,str) or not x for x in facts): raise ContractError("facts must be non-empty strings")
        valid_identifier(ruleset_version,"ruleset_version")
        factset=set(facts)
        if not isinstance(rules,(list,tuple)): raise ContractError("rules must be a list or tuple")
        ids=set(); outcomes=[]; conclusions={}
        for rule in rules:
            if not isinstance(rule,dict) or set(rule)!={"rule_id","premises","conclusion","defeaters"}: raise ContractError("rule has invalid shape")
            rid=valid_identifier(rule["rule_id"],"rule_id")
            if rid in ids: raise ContractError("duplicate rule_id")
            ids.add(rid)
            for field in ("premises","defeaters"):
                if not isinstance(rule[field],(list,tuple)) or any(not isinstance(x,str) or not x for x in rule[field]): raise ContractError(field+" must contain strings")
            conclusion=valid_identifier(rule["conclusion"],"conclusion")
            if not set(rule["premises"]).issubset(factset): continue
            defeated=sorted(set(rule["defeaters"]) & factset)
            status="DEFEATED" if defeated else "PROVISIONAL"
            outcomes.append({"rule_id":rid,"status":status,"matched_premises":sorted(set(rule["premises"])),"present_defeaters":defeated,"conclusion":conclusion})
            if not defeated: conclusions.setdefault(conclusion,[]).append(rid)
        keys=sorted(conclusions)
        if len(keys)>1: status="CONFLICT"; selected=None
        elif len(keys)==1: status="PROVISIONAL_MODE0"; selected=keys[0]
        else: status="NO_INFERENCE"; selected=None
        return {"status":status,"mode":0,"conclusion":selected,"candidate_conclusions":[{"value":k,"supporting_rules":sorted(conclusions[k])} for k in keys],"rule_outcomes":sorted(outcomes,key=lambda x:x["rule_id"]),"ruleset_version":ruleset_version,"precedence_policy":"NOT_DEFINED","truth_promotion":"PROHIBITED"}
