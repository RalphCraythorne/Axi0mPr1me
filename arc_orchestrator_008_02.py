"""Item 008.02 - ARC ORC controller: OPEN, dispatch 39 positions, CLOSE-AND-VERIFY. TEST_ONLY."""
import hashlib
import json

from . import dispatcher_007_05 as disp
from . import reasoning_007_03 as rz
from .artefact_loader_013_20 import ArtefactError, load_artefacts
from .engines_007_04 import RunContext
from .ledger_011_02 import Ledger, canon
from .record_model_007_02 import record_hash

ASSESSMENTS = ("SUPPORTS", "REFUTES", "CONFLICT", "INSUFFICIENT", "HELD")


def _fixed_clock():
    return "1970-01-01T00:00:00Z"


def verify_close(art, slots, ledger, ctx):
    errs = []
    if len(slots) != 39:
        errs.append("expected 39 slots, got %d" % len(slots))
    for i, (s, e) in enumerate(zip(slots, art.firing_order), 1):
        if s["step"] != i or s["engine_id"] != e["engine_id"]:
            errs.append("slot %d does not match the fixed firing order" % i)
        if s["outcome"] not in ("FIRED", "SKIPPED", "FAILED", "ABORTED"):
            errs.append("slot %d has an invalid outcome" % i)
        if s["outcome"] == "SKIPPED":
            if s["reason_code"] not in art.skip_reasons:
                errs.append("slot %d skip reason is not registered" % i)
            if s["criticality"] == "MANDATORY":
                errs.append("slot %d is MANDATORY but SKIPPED" % i)
    ok, msg = ledger.verify_chain()
    if not ok:
        errs.append("ledger: " + msg)
    row = ctx.data.get("ledger_row")
    if row:
        back = ledger.read_back(row)
        if record_hash(back["payload"]["record"]) != record_hash(ctx.data["record"]):
            errs.append("ledger read-back mismatch")
    try:
        art.verify()
    except ArtefactError as exc:
        errs.append(str(exc))
    return errs


def run(request, ledger=None, art=None, clock=None, impls=None, triggers=None):
    art = art or load_artefacts()
    ledger = ledger if ledger is not None else Ledger()
    clock = clock or _fixed_clock
    try:
        req_sha = hashlib.sha256(canon(request).encode("utf-8")).hexdigest()
    except Exception:
        return {"status": "FAILED", "assessment": None, "reason": "OPEN-INVALID-REQUEST", "mode": 0,
                "test_only": True, "slots": []}
    run_id = "RUN-" + req_sha[:16]
    ctx = RunContext(request=request, ledger=ledger, clock=clock, art=art,
                     data={"run_id": run_id, "request_sha256": req_sha, "location": "UNRESOLVED"})
    ledger.append("EVENT", {"event": "OPEN", "run_id": run_id, "time": clock(),
                            "manifest_digest": art.manifest_digest, "approval_state": art.approval_state})
    slots = disp.dispatch(ctx, art, impls, triggers)
    errs = verify_close(art, slots, ledger, ctx)
    failed = [s for s in slots if s["outcome"] == "FAILED" and not s["optional_failure"]]
    if errs:
        status = "UNSEALED"
    elif failed:
        status = "FAILED"
    elif any(s["optional_failure"] for s in slots):
        status = "PARTIAL"
    else:
        status = "COMPLETED"
    ledger.append("EVENT", {"event": "CLOSE_AND_VERIFY", "run_id": run_id, "time": clock(), "status": status,
                            "errors": errs, "slots_hash": hashlib.sha256(canon(slots).encode()).hexdigest()})
    d = ctx.data
    assessment = d.get("assessment") if status in ("COMPLETED", "PARTIAL") else None
    return {"run_id": run_id, "status": status, "assessment": assessment, "errors": errs, "mode": 0,
            "test_only": True, "approval_state": art.approval_state, "hold_reason": d.get("hold_reason"),
            "record": d.get("record"), "record_hash": record_hash(d["record"]) if d.get("record") else None,
            "evidence_selected": d.get("evidence_selected", []), "stances": d.get("stances", []),
            "conflicts": d.get("conflicts", []), "conclusion": d.get("candidate_conclusion"),
            "slots": slots, "ledger_rows": len(ledger.rows)}
