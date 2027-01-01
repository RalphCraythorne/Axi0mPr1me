"""Item 012.02 - AVeriTeC harness adapter. TEST_ONLY.

This adapter only packages input for PRIME and converts PRIME's result into the submission format.
It contains NO verdict logic: pred_label comes from the PRIME run's assessment through a fixed
vocabulary map. Gold fields (label, justification, questions, ...) are never passed to PRIME.
"""
from .arc_orchestrator_008_02 import run as prime_run
from .ledger_011_02 import Ledger

LABELS = {"SUPPORTS": "Supported", "REFUTES": "Refuted", "INSUFFICIENT": "Not Enough Evidence",
          "CONFLICT": "Conflicting Evidence/Cherry-picking", "HELD": "Not Enough Evidence"}
VALID_LABELS = set(LABELS.values())
ALLOWED_INPUT = ("claim", "location_ISO_code", "evidence_docs")
QUESTION_PLACEHOLDER = "Evidence sentence selected by PRIME engine 035 SEE"


def to_prime_request(item):
    docs = [{"url": d.get("url", ""), "text": d.get("text", "")} for d in item.get("evidence_docs", [])]
    return {"claim": item.get("claim"), "location": item.get("location_ISO_code"), "evidence_docs": docs}


def export_entry(item, result):
    docs = item.get("evidence_docs", [])
    ev = []
    for e in result["evidence_selected"]:
        d = docs[e["doc_index"]]
        ev.append({"question": QUESTION_PLACEHOLDER, "answer": e["text"], "url": e["url"],
                   "scraped_text": d.get("text", "")})
    return {"claim_id": item.get("claim_id"), "claim": item.get("claim"),
            "pred_label": LABELS[result["assessment"]], "evidence": ev}


def predict(items, ledger=None, art=None, clock=None, runner=None):
    runner = runner or prime_run
    ledger = ledger if ledger is not None else Ledger()
    submission, receipts, failures = [], [], []
    for item in items:
        res = runner(to_prime_request(item), ledger=ledger, art=art, clock=clock)
        receipts.append({"claim_id": item.get("claim_id"), "run_id": res.get("run_id"), "status": res["status"],
                         "assessment": res["assessment"], "mode": res["mode"], "test_only": res["test_only"],
                         "record_hash": res.get("record_hash"), "hold_reason": res.get("hold_reason"),
                         "errors": res.get("errors", [])})
        if res["status"] in ("COMPLETED", "PARTIAL") and res["assessment"] in LABELS:
            submission.append(export_entry(item, res))
        else:
            failures.append({"claim_id": item.get("claim_id"), "status": res["status"]})
    return submission, receipts, failures


def validate_submission(sub):
    errs = []
    if not isinstance(sub, list):
        return ["submission must be a list"]
    for i, e in enumerate(sub):
        for k in ("claim_id", "claim", "pred_label", "evidence"):
            if k not in e:
                errs.append("item %d missing %s" % (i, k))
        if e.get("pred_label") not in VALID_LABELS:
            errs.append("item %d has an invalid pred_label" % i)
        for j, ev in enumerate(e.get("evidence", [])):
            for k in ("question", "answer", "url", "scraped_text"):
                if type(ev.get(k)) is not str:
                    errs.append("item %d evidence %d missing %s" % (i, j, k))
    return errs
