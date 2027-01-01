"""Item 007.05 - fixed 39-position dispatcher. TEST_ONLY.

Every position 01-39 is represented exactly once, in the fixed order, with exactly one outcome:
FIRED, SKIPPED (registered reason), FAILED or ABORTED. A missing implementation is FAILED, never a pass.
"""
import hashlib
import json

from . import engines_007_04 as eng
from .ledger_011_02 import canon


def _hash(obj):
    return hashlib.sha256(canon(obj).encode("utf-8")).hexdigest()


def _requested(ctx, name):
    return name in ctx.request.get("options", {}).get("optional_engines", [])


def dispatch(ctx, art, impls=None, triggers=None):
    impls = eng.IMPLEMENTATIONS if impls is None else impls
    triggers = eng.TRIGGERS if triggers is None else triggers
    slots, aborted = [], False
    run_id = ctx.data["run_id"]
    for entry in art.firing_order:
        step, eid = entry["step"], entry["engine_id"]
        info = art.engines[eid]
        crit = art.criticality[step]
        outcome, reason, detail, optional_failure = None, None, {}, False
        if aborted:
            outcome, reason = "ABORTED", "ABORT-PRIOR-FAILURE"
        else:
            try:
                if crit == "MANDATORY":
                    fire = True
                elif crit == "CONDITIONAL":
                    if eid not in triggers:
                        raise eng.EngineFailure("TRIGGER-MISSING", info["name"])
                    fire = bool(triggers[eid](ctx))
                    reason = eng.SKIP_REASON_OVERRIDE.get(eid, "SKIP-TRIGGER-FALSE")
                else:
                    fire = _requested(ctx, info["name"])
                    reason = "SKIP-NOT-REQUESTED"
                if fire:
                    impl = impls.get(eid)
                    if impl is None:
                        raise eng.EngineFailure("ENGINE-NOT-IMPLEMENTED", info["name"])
                    detail = impl(ctx, art)
                    outcome, reason = "FIRED", None
                else:
                    outcome = "SKIPPED"
            except eng.EngineFailure as exc:
                outcome, reason, detail = "FAILED", exc.code, {"error": str(exc)}
            except Exception as exc:
                outcome, reason, detail = "FAILED", "ENGINE-EXCEPTION", {"error": "%s: %s" % (type(exc).__name__, exc)}
            if outcome == "FAILED":
                if crit == "OPTIONAL":
                    optional_failure = True
                else:
                    aborted = True
        slot = {"step": step, "engine_id": eid, "engine_name": info["name"], "class": info["class"],
                "criticality": crit, "outcome": outcome, "reason_code": reason,
                "optional_failure": optional_failure, "detail_hash": _hash(detail)}
        ctx.ledger.append("EVENT", dict(slot, event="SLOT", run_id=run_id))
        slots.append(slot)
    return slots
