"""Item 011.02 - append-only hash-chained ledger. TEST_ONLY, not qualified."""
import hashlib
import json

from .record_model_007_02 import record_hash, validate_record

GENESIS = "0" * 64


class LedgerError(Exception):
    pass


def canon(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def _row_hash(row):
    body = {k: row[k] for k in ("row_no", "kind", "payload", "prev_hash")}
    return hashlib.sha256(canon(body).encode("utf-8")).hexdigest()


class Ledger:
    def __init__(self, path=None):
        self.rows = []
        self._seq = 0
        self._last_record_seq = 0
        self.path = path

    def allocate_sequence(self):
        self._seq += 1
        return self._seq

    def append(self, kind, payload):
        prev = self.rows[-1]["row_hash"] if self.rows else GENESIS
        row = {"row_no": len(self.rows) + 1, "kind": kind,
               "payload": json.loads(canon(payload)), "prev_hash": prev}
        row["row_hash"] = _row_hash(row)
        self.rows.append(row)
        if self.path:
            with open(self.path, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(canon(row) + "\n")
        return row

    def append_record(self, rec):
        validate_record(rec)
        if rec["SEQUENCE"] <= self._last_record_seq:
            raise LedgerError("record SEQUENCE must strictly increase")
        self._last_record_seq = rec["SEQUENCE"]
        self._seq = max(self._seq, rec["SEQUENCE"])
        return self.append("RECORD", {"record": rec, "record_hash": record_hash(rec)})

    def verify_chain(self):
        prev = GENESIS
        for i, row in enumerate(self.rows, 1):
            if row["row_no"] != i or row["prev_hash"] != prev or row["row_hash"] != _row_hash(row):
                return False, "chain broken at row %d" % i
            if row["kind"] == "RECORD":
                if record_hash(row["payload"]["record"]) != row["payload"]["record_hash"]:
                    return False, "record hash mismatch at row %d" % i
            prev = row["row_hash"]
        return True, "OK"

    def read_back(self, row_no):
        if row_no < 1 or row_no > len(self.rows):
            raise LedgerError("no such row")
        return self.rows[row_no - 1]

    def records(self):
        return [r["payload"]["record"] for r in self.rows if r["kind"] == "RECORD"]
