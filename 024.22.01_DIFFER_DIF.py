"""024 DIFFER — TEST_ONLY deterministic structural difference candidate."""
from prime_common import ContractError, validate_json, clone
ENGINE_ID="024"; ENGINE_NAME="DIFFER"; POSITION=22; ENGINE_CLASS="SKILL"; VERSION="0.1.0-test-only"
_MISSING=object()

def _ptr(path): return "" if not path else "/"+"/".join(str(p).replace("~","~0").replace("/","~1") for p in path)
class StructuralDiff:
    """Recursively compares JSON-compatible structures without normalizing values."""
    engine_id=ENGINE_ID; engine_name=ENGINE_NAME; position=POSITION
    def compare(self, before, after):
        validate_json(before); validate_json(after)
        changes=[]
        def walk(a,b,path):
            if type(a) is not type(b):
                changes.append({"path":_ptr(path),"kind":"TYPE_CHANGED","before_present":True,"after_present":True,"before":clone(a),"after":clone(b)}); return
            if isinstance(a,dict):
                keys=sorted(set(a)|set(b))
                for key in keys:
                    if key not in a: changes.append({"path":_ptr(path+[key]),"kind":"ADDED","before_present":False,"after_present":True,"after":clone(b[key])})
                    elif key not in b: changes.append({"path":_ptr(path+[key]),"kind":"REMOVED","before_present":True,"after_present":False,"before":clone(a[key])})
                    else: walk(a[key],b[key],path+[key])
            elif isinstance(a,list):
                for i in range(max(len(a),len(b))):
                    if i>=len(a): changes.append({"path":_ptr(path+[i]),"kind":"ADDED","before_present":False,"after_present":True,"after":clone(b[i])})
                    elif i>=len(b): changes.append({"path":_ptr(path+[i]),"kind":"REMOVED","before_present":True,"after_present":False,"before":clone(a[i])})
                    else: walk(a[i],b[i],path+[i])
            elif a!=b:
                changes.append({"path":_ptr(path),"kind":"VALUE_CHANGED","before_present":True,"after_present":True,"before":clone(a),"after":clone(b)})
        walk(before,after,[])
        return {"status":"PASS","change_count":len(changes),"changes":changes,"raw_source_spans":"NOT_EMITTED","source_bytes_modified":False}
