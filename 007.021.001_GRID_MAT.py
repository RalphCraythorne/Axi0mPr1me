"""PRIME Engine 021 GRID (MAT), position 13 — TEST_ONLY candidate."""
from __future__ import annotations
import hashlib, json, math
from typing import Any, Mapping, Sequence

ENGINE_ID, ENGINE_NAME, ENGINE_ACRONYM, STEP_NO = "021", "GRID", "MAT", 13
ENGINE_CLASS, IMPLEMENTATION_CLASS = "SKILL", "MatrixOps"
PROFILE, VERSION, MSSV_VERSION = "TEST_ONLY", "0.1.0-test-only", "2.0.0"
FIELDS = ("SEQUENCE","LOCATION","MODE","SOURCE","RELATION","TARGET","QUANTITY","RESULT","OBSERVATION","CAUSE")

class GridError(ValueError): pass

def _finite_json(v: Any, path: str = "value") -> Any:
    if v is None or type(v) in (str, bool, int): return v
    if type(v) is float:
        if not math.isfinite(v): raise GridError(f"{path}: non-finite float")
        return v
    if isinstance(v, list): return [_finite_json(x, f"{path}[{i}]") for i,x in enumerate(v)]
    if isinstance(v, dict):
        if any(not isinstance(k,str) for k in v): raise GridError(f"{path}: object keys must be strings")
        return {k:_finite_json(v[k], f"{path}.{k}") for k in sorted(v)}
    raise GridError(f"{path}: unsupported cell type {type(v).__name__}")

def _canonical(v: Any) -> bytes:
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",",":"), allow_nan=False).encode("utf-8")

def _hash(v: Any) -> str: return hashlib.sha256(_canonical(v)).hexdigest()

class MatrixOps:
    canonical_engine_id, canonical_engine_name, canonical_step_no = ENGINE_ID, ENGINE_NAME, STEP_NO
    engine_class, implementation_class = ENGINE_CLASS, IMPLEMENTATION_CLASS
    def build(self, rows: Sequence[Sequence[Any]], *, row_ids: Sequence[str] | None=None, column_ids: Sequence[str] | None=None) -> dict:
        if isinstance(rows,(str,bytes)) or not isinstance(rows,(list,tuple)) or not rows: raise GridError("rows must be a non-empty sequence")
        if any(isinstance(r,(str,bytes)) or not isinstance(r,(list,tuple)) for r in rows): raise GridError("each row must be a sequence")
        width=len(rows[0])
        if width < 1 or any(len(r)!=width for r in rows): raise GridError("matrix must be rectangular and non-empty")
        cells=[[_finite_json(x, f"cells[{i}][{j}]") for j,x in enumerate(r)] for i,r in enumerate(rows)]
        rids=list(row_ids) if row_ids is not None else [f"R{i+1:04d}" for i in range(len(cells))]
        cids=list(column_ids) if column_ids is not None else [f"C{j+1:04d}" for j in range(width)]
        if len(rids)!=len(cells) or len(cids)!=width: raise GridError("header count does not match matrix dimensions")
        if any(not isinstance(x,str) or not x for x in rids+cids): raise GridError("header IDs must be non-empty strings")
        if len(set(rids))!=len(rids) or len(set(cids))!=len(cids): raise GridError("header IDs must be unique")
        body={"schema":"PRIME-GRID-MATRIX/1","engine_id":ENGINE_ID,"step_no":STEP_NO,"row_ids":rids,"column_ids":cids,"cells":cells,"dimensions":{"rows":len(cells),"columns":width},"profile":PROFILE}
        return {**body,"matrix_digest":_hash(body)}
    def verify(self, matrix: Mapping[str,Any]) -> bool:
        if not isinstance(matrix,Mapping): raise GridError("matrix must be a mapping")
        required={"schema","engine_id","step_no","row_ids","column_ids","cells","dimensions","profile","matrix_digest"}
        if set(matrix)!=required: raise GridError("matrix keys mismatch")
        body={k:matrix[k] for k in matrix if k!="matrix_digest"}
        if matrix["schema"]!="PRIME-GRID-MATRIX/1" or matrix["engine_id"]!=ENGINE_ID or matrix["step_no"]!=STEP_NO or matrix["profile"]!=PROFILE: raise GridError("matrix identity/profile mismatch")
        cells=matrix["cells"]
        if not isinstance(cells,list) or not cells or not isinstance(cells[0],list): raise GridError("invalid cells")
        if any(not isinstance(r,list) or len(r)!=len(cells[0]) for r in cells): raise GridError("non-rectangular matrix")
        if matrix["dimensions"]!={"rows":len(cells),"columns":len(cells[0])}: raise GridError("dimension mismatch")
        if _hash(body)!=matrix["matrix_digest"]: raise GridError("matrix digest mismatch")
        return True
    def dimensions(self, matrix: Mapping[str,Any]) -> dict:
        self.verify(matrix); return dict(matrix["dimensions"])
    def transpose(self, matrix: Mapping[str,Any]) -> dict:
        self.verify(matrix); cells=matrix["cells"]
        return self.build([list(col) for col in zip(*cells)], row_ids=matrix["column_ids"], column_ids=matrix["row_ids"])
    def cell(self, matrix: Mapping[str,Any], row: int, column: int) -> Any:
        self.verify(matrix)
        if type(row) is not int or type(column) is not int: raise GridError("row/column indices must be integers")
        try: return matrix["cells"][row][column]
        except IndexError as e: raise GridError("cell index out of range") from e
