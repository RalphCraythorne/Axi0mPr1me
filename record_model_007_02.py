"""Item 007.02 - PRIME ten-field record model and canonical serialisation. TEST_ONLY, not qualified."""
import hashlib
import json
import re
import unicodedata

FIELDS = ("SEQUENCE", "LOCATION", "MODE", "SOURCE", "RELATION", "TARGET",
          "QUANTITY", "RESULT", "OBSERVATION", "CAUSE")
UNOBSERVED = "UNOBSERVED"
NO_CAUSE = "NONE"
UNRESOLVED = "UNRESOLVED"
UNSPECIFIED = "UNSPECIFIED"
_DECIMAL = re.compile(r"^-?(0|[1-9][0-9]*)(\.[0-9]+)?$")


class RecordError(ValueError):
    pass


def _text(name, value):
    if type(value) is not str or value == "":
        raise RecordError("%s must be a non-empty string" % name)


def validate_record(rec):
    if not isinstance(rec, dict):
        raise RecordError("record must be a mapping")
    if len(rec) != 10 or set(rec.keys()) != set(FIELDS):
        raise RecordError("record must contain exactly the ten fields, got %r" % sorted(rec.keys()))
    seq = rec["SEQUENCE"]
    if type(seq) is not int or seq < 1:
        raise RecordError("SEQUENCE must be a positive integer")
    if type(rec["MODE"]) is not int or rec["MODE"] not in (0, 1):
        raise RecordError("MODE must be integer 0 or 1")
    for name in ("LOCATION", "SOURCE", "RELATION", "TARGET", "RESULT", "OBSERVATION"):
        _text(name, rec[name])
    q = rec["QUANTITY"]
    if type(q) is not str or not (q == UNSPECIFIED or _DECIMAL.match(q)):
        raise RecordError("QUANTITY must be a canonical decimal string or UNSPECIFIED")
    c = rec["CAUSE"]
    if c != NO_CAUSE:
        if type(c) is not int or c < 1 or c >= seq:
            raise RecordError("CAUSE must be NONE or an earlier SEQUENCE")
    return rec


def _nfc(v):
    return unicodedata.normalize("NFC", v) if isinstance(v, str) else v


def canonical_bytes(rec):
    validate_record(rec)
    parts = []
    for k in FIELDS:
        parts.append(json.dumps(k) + ":" + json.dumps(_nfc(rec[k]), ensure_ascii=False, allow_nan=False))
    return ("{" + ",".join(parts) + "}").encode("utf-8")


def record_hash(rec):
    return hashlib.sha256(canonical_bytes(rec)).hexdigest()


def make_candidate(location, mode, source, relation, target, quantity, result,
                   observation=UNOBSERVED, cause=NO_CAUSE):
    return {"SEQUENCE": None, "LOCATION": location, "MODE": mode, "SOURCE": source,
            "RELATION": relation, "TARGET": target, "QUANTITY": quantity,
            "RESULT": result, "OBSERVATION": observation, "CAUSE": cause}


def commit_candidate(candidate, sequence):
    rec = dict(candidate)
    rec["SEQUENCE"] = sequence
    return validate_record(rec)
