from pathlib import Path
import importlib.util, sys
CANDIDATE=Path(__file__).resolve().parents[1]/"candidate"
if str(CANDIDATE) not in sys.path: sys.path.insert(0,str(CANDIDATE))
def load_engine():
    files=[p for p in CANDIDATE.glob("*.py") if p.name!="prime_common.py"]
    if len(files)!=1: raise RuntimeError("expected exactly one candidate implementation")
    spec=importlib.util.spec_from_file_location("candidate_engine",files[0])
    module=importlib.util.module_from_spec(spec); sys.modules[spec.name]=module; spec.loader.exec_module(module)
    return module
