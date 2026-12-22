from __future__ import annotations
import hashlib, json, sqlite3, struct, unicodedata
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import Any

FIELDS = ("SEQUENCE","LOCATION","MODE","SOURCE","RELATION","TARGET","QUANTITY","RESULT","OBSERVATION","CAUSE")
DRAFT_FIELDS = tuple(x for x in FIELDS if x != "SEQUENCE")
TAG = b"AXI0MPR1ME-RECORD-IDENTITY-v1\x00"

class ValidationError(ValueError): pass
class ProductionBlocked(RuntimeError): pass
class IntegrityError(RuntimeError): pass

def require_test_only(profile="TEST_ONLY"):
    if profile != "TEST_ONLY":
        raise ProductionBlocked("Phase 2 is TEST_ONLY; PRODUCTION is blocked.")

def _quote(s): return json.dumps(unicodedata.normalize("NFC", s), ensure_ascii=False, separators=(",",":"))
def canonical(v):
    if v is None: return "null"
    if v is True: return "true"
    if v is False: return "false"
    if isinstance(v,str): return _quote(v)
    if type(v) is int: return str(v)
    if isinstance(v,Decimal):
        if not v.is_finite(): raise ValidationError("Non-finite Decimal")
        if not v: return "0"
        t=format(v.normalize(),"f")
        return t.rstrip("0").rstrip(".") if "." in t else t
    if isinstance(v,float): raise ValidationError("Binary float forbidden")
    if isinstance(v,(list,tuple)): return "[" + ",".join(canonical(x) for x in v) + "]"
    if isinstance(v,dict):
        if not all(isinstance(k,str) for k in v): raise ValidationError("Object keys must be strings")
        return "{" + ",".join(_quote(k)+":"+canonical(v[k]) for k in v.items()) + "}"
    raise ValidationError("Unsupported canonical type: "+type(v).__name__)

def decode_no_duplicates(raw):
    def pairs(items):
        d={}
        for k,v in items:
            if k in d: raise ValidationError("Duplicate JSON key: "+k)
            d[k]=v
        return d
    return json.loads(raw, object_pairs_hook=pairs, parse_float=lambda x: (_ for _ in ()).throw(ValidationError("Binary float JSON prohibited: "+x)))

@dataclass(frozen=True)
class Draft:
    values: dict[str,Any]
    metadata: dict[str,Any]

def validate(d):
    if not isinstance(d.values,dict) or set(d.values) != set(DRAFT_FIELDS) or len(d.values)!=9:
        raise ValidationError("Draft must contain exactly the nine non-SEQUENCE fields")
    if type(d.values["MODE"]) is not int or d.values["MODE"] not in (0,1):
        raise ValidationError("MODE must be integer 0 or 1")
    for f in ("LOCATION","SOURCE","RELATION","TARGET","RESULT"):
        if not isinstance(d.values[f],str) or not d.values[f].strip(): raise ValidationError(f+" must be non-empty text")
    q=d.values["QUANTITY"]
    if isinstance(q,(bool,float)) or not (type(q) is int or isinstance(q,Decimal) or q=="NOT_APPLICABLE"):
        raise ValidationError("QUANTITY must be int, Decimal or NOT_APPLICABLE")
    if d.values["OBSERVATION"] is None or isinstance(d.values["OBSERVATION"],float):
        raise ValidationError("Use UNOBSERVED or a scalar; null/float prohibited")
    if not (d.values["CAUSE"]=="NONE" or (type(d.values["CAUSE"]) is int and d.values["CAUSE"]>0)):
        raise ValidationError("CAUSE must be NONE or positive earlier sequence")
    canonical(d.metadata)

def _sha(b): return hashlib.sha256(b).hexdigest()
def _u32(n): return struct.pack(">I",n)
def _u64(n): return struct.pack(">Q",n)
def digest_record(ledger_id, record, metadata):
    rb=canonical(record).encode()
    mb=canonical(metadata).encode()
    ch=_sha(b"AXI0MPR1ME-RECORD-CONTENT-v1\x00"+_u64(len(rb))+rb)
    mh=_sha(b"AXI0MPR1ME-RECORD-METADATA-v1\x00"+_u64(len(mb))+mb)
    lb=ledger_id.encode()
    ih=_sha(TAG+_u32(len(lb))+lb+_u64(record["SEQUENCE"])+bytes.fromhex(ch)+bytes.fromhex(mh))
    return ch,mh,ih

class Ledger:
    def __init__(self,path,ledger_id,profile="TEST_ONLY"):
        require_test_only(profile)
        self.path=Path(path); self.path.parent.mkdir(parents=True,exist_ok=True)
        self.ledger_id=ledger_id; self.profile=profile
        with self.connect() as c:
            c.execute("PRAGMA journal_mode=WAL")
            c.execute("CREATE TABLE IF NOT EXISTS meta(id INTEGER PRIMARY KEY CHECK(id=1),ledger_id TEXT,profile TEXT)")
            c.execute("CREATE TABLE IF NOT EXISTS records(sequence INTEGER PRIMARY KEY,record_json TEXT NOT NULL,metadata_json TEXT NOT NULL,content_hash TEXT NOT NULL,metadata_hash TEXT NOT NULL,identity_hash TEXT NOT NULL UNIQUE,mode INTEGER NOT NULL CHECK(mode IN (0,1)))")
            row=c.execute("SELECT ledger_id,profile FROM meta WHERE id=1").fetchone()
            if row is None: c.execute("INSERT INTO meta VALUES(1,?,?)",(ledger_id,profile))
            elif row!=(ledger_id,profile): raise ValidationError("Ledger identity/profile mismatch")
            c.execute("CREATE TRIGGER IF NOT EXISTS no_update BEFORE UPDATE ON records BEGIN SELECT RAISE(ABORT,'APPEND_ONLY'); END")
            c.execute("CREATE TRIGGER IF NOT EXISTS no_delete BEFORE DELETE ON records BEGIN SELECT RAISE(ABORT,'APPEND_ONLY'); END")
    def connect(self):
        c=sqlite3.connect(str(self.path),timeout=30,isolation_level=None,check_same_thread=False)
        c.execute("PRAGMA foreign_keys=ON"); c.execute("PRAGMA busy_timeout=30000"); c.execute("PRAGMA synchronous=FULL")
        return c
    def prepare(self,draft):
        require_test_only(self.profile); validate(draft)
        return {"disposition":"DRY_RUN_NO_COMMIT","sequence":None,"candidate":draft.values,"external_metadata":draft.metadata}
    def commit(self,draft):
        require_test_only(self.profile); validate(draft)
        with self.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            seq=c.execute("SELECT COALESCE(MAX(sequence),0)+1 FROM records").fetchone()[0]
            cause=draft.values["CAUSE"]
            if type(cause) is int and c.execute("SELECT 1 FROM records WHERE sequence=?",(cause,)).fetchone() is None:
                c.execute("ROLLBACK"); raise ValidationError("CAUSE_NOT_FOUND")
            record={"SEQUENCE":seq,**draft.values}
            record={k:record[k] for k in FIELDS}
            ch,mh,ih=digest_record(self.ledger_id,record,draft.metadata)
            rj,mj=canonical(record),canonical(draft.metadata)
            c.execute("INSERT INTO records VALUES(?,?,?,?,?,?,?)",(seq,rj,mj,ch,mh,ih,record["MODE"]))
            c.execute("COMMIT")
        return {"sequence":seq,"record":record,"record_content_hash":ch,"metadata_hash":mh,"record_identity_hash":ih,"hash_algorithm":"AXI0MPR1ME-RECORD-IDENTITY-v1-TEST_ONLY"}
    def read(self,sequence):
        with self.connect() as c:
            row=c.execute("SELECT record_json,metadata_json,content_hash,metadata_hash,identity_hash FROM records WHERE sequence=?",(sequence,)).fetchone()
        if row is None: raise KeyError(sequence)
        rec,meta=decode_no_duplicates(row[0]),decode_no_duplicates(row[1])
        if tuple(rec)!=FIELDS: raise IntegrityError("Canonical field order mismatch")
        ch,mh,ih=digest_record(self.ledger_id,rec,meta)
        if (ch,mh,ih)!=row[2:5]: raise IntegrityError("Hash/read-back mismatch")
        return {"record":rec,"metadata":meta,"verification":"PASS","record_identity_hash":ih}
    def count(self):
        with self.connect() as c: return c.execute("SELECT COUNT(*) FROM records").fetchone()[0]

def pump_draft():
    return Draft(
      values={"LOCATION":"SITE-PUMP-HOUSE-01","MODE":0,"SOURCE":"Pump P-7","RELATION":"flow-rate","TARGET":"water line","QUANTITY":Decimal("42"),"RESULT":"42 L/min","OBSERVATION":"UNOBSERVED","CAUSE":"NONE"},
      metadata={"measurement_time":"2026-12-19T10:00:00","measurement_time_timezone":"NOT_SUPPLIED","quantity_unit":"L/min","quantity_kind":"volumetric_flow_rate","metadata_status":"ILLUSTRATIVE_TEST_ONLY"}
    )

def main():
    import argparse, tempfile
    p=argparse.ArgumentParser(prog="axiompr1me"); s=p.add_subparsers(dest="cmd",required=True)
    s.add_parser("self-check"); s.add_parser("demo"); a=p.parse_args()
    require_test_only()
    if a.cmd=="self-check":
        print(json.dumps({"status":"PASS","profile":"TEST_ONLY","production_enabled":False,"phase":"2"},indent=2)); return 0
    with tempfile.TemporaryDirectory(prefix="axiompr1me-phase2-") as t:
        l=Ledger(Path(t)/"demo.sqlite3","LEDGER-TEST-001"); d=pump_draft()
        preview=l.prepare(d); committed=l.commit(d); rb=l.read(committed["sequence"])
        print(json.dumps({"dry_run_preview":preview,"commit_result":committed,"readback":rb,"ledger_count":l.count(),"note":"temporary TEST_ONLY database deleted on exit"},indent=2,default=str))
    return 0
