"""Shared TEST_ONLY PRIME contract helpers. Not a canonical firing engine."""
from __future__ import annotations
import copy, hashlib, json, math
from collections.abc import Mapping

FIELD_NAMES = ("SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET", "QUANTITY", "RESULT", "OBSERVATION", "CAUSE")

class ContractError(ValueError):
    """Input or contract failure."""

class IntegrityError(RuntimeError):
    """Integrity failure; caller must fail closed."""

def validate_json(value, depth=0, max_depth=64):
    if depth > max_depth:
        raise ContractError("JSON nesting exceeds limit")
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ContractError("non-finite numeric value")
        return
    if isinstance(value, list):
        for item in value: validate_json(item, depth+1, max_depth)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str): raise ContractError("JSON object keys must be strings")
            validate_json(item, depth+1, max_depth)
        return
    raise ContractError("unsupported JSON value: " + type(value).__name__)

def canonical_json(value):
    validate_json(value)
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)

def sha256_bytes(raw): return hashlib.sha256(raw).hexdigest()
def digest(value): return sha256_bytes(canonical_json(value).encode("utf-8"))
def clone(value): return copy.deepcopy(value)

def validate_record(record, *, exact_order=True):
    if not isinstance(record, Mapping): raise ContractError("record must be a mapping")
    keys=tuple(record.keys())
    if len(keys)!=10 or set(keys)!=set(FIELD_NAMES): raise ContractError("record must contain exactly the ten PRIME fields")
    if exact_order and keys!=FIELD_NAMES: raise ContractError("record fields are not in canonical order")
    seq=record["SEQUENCE"]
    if isinstance(seq,bool) or not isinstance(seq,int) or seq<=0: raise ContractError("SEQUENCE must be a positive integer")
    mode=record["MODE"]
    if isinstance(mode,bool) or not isinstance(mode,int) or mode not in (0,1): raise ContractError("MODE must be integer 0 or 1")
    rel=record["RELATION"]
    if not isinstance(rel,str) or not rel or rel!=rel.strip(): raise ContractError("RELATION must be a non-empty unpadded token")
    cause=record["CAUSE"]
    if cause!="NONE":
        if isinstance(cause,bool) or not isinstance(cause,int) or cause<=0 or cause>=seq:
            raise ContractError("CAUSE must be NONE or a positive earlier SEQUENCE")
    body=dict(record)
    validate_json(body)
    return body

def valid_identifier(value, label="identifier"):
    if not isinstance(value,str) or not value or value!=value.strip():
        raise ContractError(label + " must be a non-empty unpadded string")
    if len(value)>256: raise ContractError(label + " exceeds 256 characters")
    return value
