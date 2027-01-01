"""038 LOG — TEST_ONLY locked JSONL append ledger with hash-chain and local Merkle checkpoint."""
from contextlib import contextmanager
from pathlib import Path
import hashlib, json, os, tempfile
from prime_common import ContractError, IntegrityError, canonical_json, digest, validate_json, valid_identifier
ENGINE_ID="038"; ENGINE_NAME="LOG"; POSITION=35; ENGINE_CLASS="SPINE"; VERSION="0.1.0-test-only"
GENESIS="GENESIS"

@contextmanager
def _file_lock(path):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    with open(path,"a+b") as handle:
        handle.seek(0,os.SEEK_END)
        if handle.tell()==0: handle.write(b"\0"); handle.flush()
        handle.seek(0)
        if os.name=="nt":
            import msvcrt
            msvcrt.locking(handle.fileno(),msvcrt.LK_LOCK,1)
            try: yield
            finally:
                handle.seek(0); msvcrt.locking(handle.fileno(),msvcrt.LK_UNLCK,1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(),fcntl.LOCK_EX)
            try: yield
            finally: fcntl.flock(handle.fileno(),fcntl.LOCK_UN)

def _merkle(hashes):
    if not hashes: return hashlib.sha256(b"").hexdigest()
    level=[bytes.fromhex(h) for h in hashes]
    while len(level)>1:
        if len(level)%2: level.append(level[-1])
        level=[hashlib.sha256(level[i]+level[i+1]).digest() for i in range(0,len(level),2)]
    return level[0].hex()

class AppendLedger:
    """Append-only local TEST_ONLY event ledger; no production ledger integration."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def __init__(self,path):
        self.path=Path(path); self.lock_path=self.path.with_suffix(self.path.suffix+".lock")
        self.path.parent.mkdir(parents=True,exist_ok=True)
    def _read_unlocked(self):
        if not self.path.exists(): return []
        raw=self.path.read_bytes()
        if raw and not raw.endswith(b"\n"): raise IntegrityError("partial final JSONL line")
        events=[]
        for line_no,line in enumerate(raw.splitlines(),1):
            try: event=json.loads(line.decode("utf-8"))
            except Exception as exc: raise IntegrityError("invalid JSONL line %d"%line_no) from exc
            events.append(event)
        return events
    @staticmethod
    def _verify_events(events):
        previous=GENESIS
        for seq,event in enumerate(events,1):
            if not isinstance(event,dict): raise IntegrityError("event is not object")
            if event.get("seq")!=seq or event.get("prev_hash")!=previous: raise IntegrityError("sequence or previous hash mismatch")
            supplied=event.get("hash"); body={k:v for k,v in event.items() if k!="hash"}
            if digest(body)!=supplied: raise IntegrityError("event hash mismatch")
            previous=supplied
        return previous
    def append(self,event_type,payload):
        valid_identifier(event_type,"event_type"); validate_json(payload)
        with _file_lock(self.lock_path):
            current=self._read_unlocked(); previous=self._verify_events(current)
            event={"seq":len(current)+1,"event_type":event_type,"payload":payload,"prev_hash":previous}
            event["hash"]=digest(event)
            line=(canonical_json(event)+"\n").encode("utf-8")
            with open(self.path,"ab") as out:
                out.write(line); out.flush(); os.fsync(out.fileno())
            reread=self._read_unlocked(); head=self._verify_events(reread)
            if len(reread)!=event["seq"] or reread[-1]!=event or head!=event["hash"]: raise IntegrityError("append read-back mismatch")
            return dict(event)
    def read_all(self):
        with _file_lock(self.lock_path):
            events=self._read_unlocked(); self._verify_events(events); return events
    def verify(self):
        events=self.read_all(); head=self._verify_events(events)
        return {"status":"PASS","event_count":len(events),"head":head,"merkle_root":_merkle([e["hash"] for e in events])}
    def write_checkpoint(self,checkpoint_id):
        valid_identifier(checkpoint_id,"checkpoint_id")
        with _file_lock(self.lock_path):
            events=self._read_unlocked(); head=self._verify_events(events)
            body={"checkpoint_id":checkpoint_id,"event_count":len(events),"event_head":head,"merkle_root":_merkle([e["hash"] for e in events]),"signature_status":"NOT_SIGNED","external_anchor":"NOT_CONFIGURED"}
            body["checkpoint_digest"]=digest(body)
            dest=self.path.parent/(self.path.name+".checkpoint."+checkpoint_id+".json")
            if dest.exists(): raise ContractError("checkpoint ID already exists; checkpoints are append-only")
            fd,tmp=tempfile.mkstemp(prefix=".checkpoint-",dir=str(self.path.parent))
            try:
                with os.fdopen(fd,"wb") as out:
                    out.write((canonical_json(body)+"\n").encode("utf-8")); out.flush(); os.fsync(out.fileno())
                os.replace(tmp,dest)
                check=json.loads(dest.read_text(encoding="utf-8"))
                supplied=check.pop("checkpoint_digest")
                if digest(check)!=supplied: raise IntegrityError("checkpoint read-back digest mismatch")
            finally:
                if os.path.exists(tmp): os.unlink(tmp)
            return {**body,"path":str(dest)}
