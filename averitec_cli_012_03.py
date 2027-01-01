"""Item 012.03 - command line for the AVeriTeC adapter. TEST_ONLY.

  python -B -m prime.averitec_cli_012_03 run --input claims.json --output submission.json --receipts receipts.json
  python -B -m prime.averitec_cli_012_03 validate --input submission.json
"""
import argparse
import json
import sys
from datetime import datetime, timezone

from . import averitec_adapter_012_02 as ad


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def _save(p, obj):
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="averitec_cli_012_03")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--input", required=True)
    r.add_argument("--output", required=True)
    r.add_argument("--receipts", required=True)
    r.add_argument("--fixed-clock", action="store_true")
    v = sub.add_parser("validate")
    v.add_argument("--input", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "validate":
        errs = ad.validate_submission(_load(a.input))
        print("VALID" if not errs else "INVALID: " + "; ".join(errs))
        return 0 if not errs else 2
    clock = None if not a.fixed_clock else (lambda: "1970-01-01T00:00:00Z")
    sub_, receipts, failures = ad.predict(_load(a.input), clock=clock or _now)
    _save(a.output, sub_)
    _save(a.receipts, {"receipts": receipts, "failures": failures, "mode": 0, "test_only": True,
                       "benchmark_score": "NOT_CALCULATED"})
    print("claims=%d exported=%d failures=%d" % (len(receipts), len(sub_), len(failures)))
    return 0 if not failures else 2


if __name__ == "__main__":
    sys.exit(main())
