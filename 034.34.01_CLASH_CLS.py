"""034 CLASH — TEST_ONLY exact-key MODE 1 conflict detector candidate."""
from collections import defaultdict
from prime_common import ContractError, validate_record, canonical_json
ENGINE_ID="034"; ENGINE_NAME="CLASH"; POSITION=34; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"
KEY_FIELDS=("LOCATION","SOURCE","RELATION","TARGET","QUANTITY")
class ConflictDetector:
    """Finds contradictory results/observations on identical exact claim keys; never resolves them."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def detect(self, records):
        if not isinstance(records,(list,tuple)): raise ContractError("records must be a list or tuple")
        groups=defaultdict(list); seen=set()
        for rec in records:
            row=validate_record(rec)
            seq=row["SEQUENCE"]
            if seq in seen: raise ContractError("duplicate sequence")
            seen.add(seq)
            if row["MODE"]==1: groups[canonical_json([row[k] for k in KEY_FIELDS])].append(row)
        conflicts=[]
        for key,rows in groups.items():
            # A divergence in RESULT or OBSERVATION is retained as a conflict; no normalization or winner selection.
            variants={(repr(r["RESULT"]),repr(r["OBSERVATION"])) for r in rows}
            if len(variants)>1:
                ordered=sorted(rows,key=lambda r:r["SEQUENCE"])
                conflicts.append({"claim_key":dict(zip(KEY_FIELDS,__import__("json").loads(key))),"record_sequences":[r["SEQUENCE"] for r in ordered],"assertions":[{"sequence":r["SEQUENCE"],"result":r["RESULT"],"observation":r["OBSERVATION"]} for r in ordered],"resolution":"NOT_PERFORMED"})
        conflicts.sort(key=lambda c:tuple(str(c["claim_key"][k]) for k in KEY_FIELDS))
        return {"status":"CONFLICT" if conflicts else "NO_CONFLICT","mode_scope":1,"conflict_count":len(conflicts),"conflicts":conflicts,"records_discarded":0,"adjudication":"NOT_PERFORMED"}
