"""032 CHECK — TEST_ONLY PRIME validation and seven-gate receipt-shape candidate."""
from datetime import datetime
from prime_common import ContractError, validate_record, FIELD_NAMES, valid_identifier
ENGINE_ID="032"; ENGINE_NAME="CHECK"; POSITION=32; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"
RECEIPT_FIELDS={"receipt_id","gate","claim_hash","source_artifact_hash","method_version","issuer_principal","key_id","issued_at","expires_at","revocation_status","signature"}
GATE_EXTRA={1:{"acquisition_ref"},2:{"assessment_result"},3:{"reviewer_id","independence_assessment"},4:{"quantity_policy_version","quantity_result"},5:{"cause_link_ref","cause_status"},6:{"candidate_hash","parent_claim_ref"},7:{"candidate_hash","ledger_receipt","event_chain_head","merkle_inclusion","signed_checkpoint"}}
class PrimeValidator:
    """Structural and receipt-shape checks; signature truth requires injected trust adapter."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def validate_record(self, record, *, known_sequences=()):
        row=validate_record(record)
        known=set(known_sequences)
        if row["CAUSE"]!="NONE" and row["CAUSE"] not in known: raise ContractError("CAUSE_NOT_FOUND in supplied ledger scope")
        return {"status":"PASS","record":row,"field_count":10,"field_order":list(FIELD_NAMES),"cause_validated_against_supplied_scope":True}
    def evaluate_gates(self, claim_hash, receipts, *, receipt_verifier=None, expected_candidate_hash=None):
        valid_identifier(claim_hash,"claim_hash")
        if not isinstance(receipts,(list,tuple)): raise ContractError("receipts must be a list or tuple")
        if len(receipts)!=7: return {"status":"NOT_PROVED","reason":"SEVEN_RECEIPTS_REQUIRED","gate_results":[]}
        seen=set(); gate_results=[]
        for expected,receipt in enumerate(receipts,1):
            if not isinstance(receipt,dict): raise ContractError("receipt must be an object")
            required=RECEIPT_FIELDS|GATE_EXTRA[expected]
            if not required.issubset(receipt): raise ContractError("receipt missing required gate fields")
            rid=valid_identifier(receipt["receipt_id"],"receipt_id")
            if rid in seen: raise ContractError("receipt replay/duplicate ID")
            seen.add(rid)
            if receipt["gate"]!=expected: raise ContractError("gate receipts must be sequential 1..7")
            if receipt["claim_hash"]!=claim_hash: raise ContractError("receipt claim hash mismatch")
            if expected_candidate_hash is not None and expected>=6 and receipt.get("candidate_hash")!=expected_candidate_hash: raise ContractError("candidate hash mismatch")
            if receipt["revocation_status"]!="NOT_REVOKED": raise ContractError("receipt revoked or unresolved")
            for f in ("source_artifact_hash","method_version","issuer_principal","key_id","signature"): valid_identifier(receipt[f],f)
            issued=_time(receipt["issued_at"]); expires=_time(receipt["expires_at"])
            if expires<=issued: raise ContractError("receipt expiry must follow issue time")
            gate_results.append({"gate":expected,"receipt_id":rid,"signature_status":"NOT_VERIFIED"})
        if receipt_verifier is None:
            return {"status":"NOT_PROVED","reason":"TRUSTED_SIGNATURE_AND_AUTHORITY_VERIFIER_NOT_INJECTED","gate_results":gate_results,"promotion_allowed":False}
        outcomes=[]
        for r in receipts:
            try: outcomes.append(receipt_verifier(dict(r)) is True)
            except Exception: outcomes.append(False)
        for i,ok in enumerate(outcomes): gate_results[i]["signature_status"]="PASS" if ok else "FAIL"
        passed=all(outcomes)
        return {"status":"PASS" if passed else "FAIL","reason":"ALL_SEVEN_VERIFIED" if passed else "ONE_OR_MORE_RECEIPTS_UNVERIFIED","gate_results":gate_results,"promotion_allowed":False,"promotion_authorized_by_engine":False}

def _time(value):
    if not isinstance(value,str): raise ContractError("receipt time must be ISO-8601 string")
    try: d=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: raise ContractError("invalid receipt timestamp")
    if d.tzinfo is None: raise ContractError("receipt timestamp requires timezone")
    return d
