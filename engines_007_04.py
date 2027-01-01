"""Item 007.04 - canonical engine implementations (TEST_ONLY lexical baseline).

Each function implements ONE canonical engine identity. Engines read and write the run context only.
Engines that have no implementation here are reported as not implemented by the dispatcher; the
dispatcher never treats a missing implementation as a pass.
"""
import hashlib
import re
from dataclasses import dataclass, field
from decimal import Decimal

from . import reasoning_007_03 as rz
from .record_model_007_02 import (UNRESOLVED, UNSPECIFIED, UNOBSERVED, NO_CAUSE, canonical_bytes,
                                  commit_candidate, make_candidate, record_hash, validate_record)


class EngineFailure(Exception):
    def __init__(self, code, message=""):
        super().__init__(code + (": " + message if message else ""))
        self.code = code


@dataclass
class RunContext:
    request: dict
    ledger: object
    clock: object
    art: object
    data: dict = field(default_factory=dict)


def _sel(ctx):
    return ctx.data.get("evidence_selected", [])


def _stances(ctx):
    return ctx.data.get("stances", [])


def _tally(ctx):
    s = sum(1 for x in _stances(ctx) if x["stance"] == "SUPPORTS")
    r = sum(1 for x in _stances(ctx) if x["stance"] == "REFUTES")
    return s, r


# ---- SPINES ----------------------------------------------------------------------------------
def e001_receive(ctx, art):
    claim = ctx.request.get("claim")
    docs = ctx.request.get("evidence_docs", [])
    if type(claim) is not str or not claim.strip():
        raise EngineFailure("INPUT-INVALID", "claim must be a non-empty string")
    if not isinstance(docs, list) or any(not isinstance(d, dict) or type(d.get("text")) is not str
                                         or type(d.get("url", "")) is not str for d in docs):
        raise EngineFailure("INPUT-INVALID", "evidence_docs must be a list of {url,text}")
    ctx.data["raw_claim"] = claim
    ctx.data["raw_docs"] = docs
    return {"raw_claim_sha256": rz.sha256_text(claim), "documents": len(docs)}


def e002_register(ctx, art):
    h = ctx.data["request_sha256"]
    ctx.data["input_id"] = "IN-" + h[:16]
    return {"input_id": ctx.data["input_id"], "run_id": ctx.data["run_id"], "arrival": ctx.clock()}


def e003_convert(ctx, art):
    ctx.data["derived_claim"] = rz.normalise_text(ctx.data["raw_claim"])
    return {"raw_preserved": True, "derived_claim": ctx.data["derived_claim"]}


def e004_split(ctx, art):
    units = rz.split_units(ctx.data["derived_claim"])
    if not units:
        raise EngineFailure("SPLIT-EMPTY")
    ctx.data["units"] = units
    if len(units) > 1:
        ctx.data["hold_reason"] = "MULTI_CLAIM_RUN_NOT_IMPLEMENTED"
    return {"units": units, "held": len(units) > 1}


def e014_pack(ctx, art):
    claim = ctx.data["derived_claim"]
    vocab = set(art.lexicon["relation_vocabulary"])
    m = re.search(r"\b(" + "|".join(sorted(vocab, key=len, reverse=True)) + r")\b", claim, flags=re.I)
    source = relation = target = UNRESOLVED
    raw_relation = None
    if m:
        before, after = claim[:m.start()].strip(), claim[m.end():].strip()
        raw_relation = m.group(1)
        relation = raw_relation.casefold() if raw_relation.casefold() in vocab else UNRESOLVED
        source = before if before else UNRESOLVED
        target = after if after else UNRESOLVED
    nums = rz.numbers(claim)
    quantity = format(nums[0], "f") if nums else UNSPECIFIED
    if quantity != UNSPECIFIED and "." in quantity:
        quantity = quantity.rstrip("0").rstrip(".")
    ctx.data["candidate"] = make_candidate(ctx.data["location"], 0, source, relation, target,
                                           quantity, claim, UNOBSERVED, NO_CAUSE)
    return {"candidate": dict(ctx.data["candidate"]), "raw_relation": raw_relation}


# ---- SKILLS (mandatory understanding path) ---------------------------------------------------
def e009_read(ctx, art):
    claim = ctx.data["derived_claim"]
    ctx.data["tokens"] = rz.words(claim)
    return {"tokens": ctx.data["tokens"], "numbers": [str(n) for n in rz.numbers(claim)]}


def e013_word(ctx, art):
    feats = rz.claim_features(ctx.data["derived_claim"], art.lexicon)
    ctx.data["claim_feats"] = feats
    known = set(art.lexicon["stopwords"]) | set(art.lexicon["negation_words"])
    ctx.data["terms"] = [{"token": t, "known": t in known} for t in ctx.data["tokens"]]
    return {"content_stems": feats["stems"], "negated": feats["negated"],
            "unknown_terms_retained": sum(1 for t in ctx.data["terms"] if not t["known"])}


def e011_define(ctx, art):
    ctx.data["definitions"] = {s: "UNRESOLVED" for s in ctx.data["claim_feats"]["stems"]}
    return {"definitions_unresolved": len(ctx.data["definitions"]),
            "note": "no definition registry is available; all retained as unresolved"}


def e015_name(ctx, art):
    stop = set(art.lexicon["stopwords"])
    ents = []
    for m in re.finditer(r"\b[A-Z][\w'\u2019-]*(?:\s+[A-Z][\w'\u2019-]*)*", ctx.data["derived_claim"]):
        parts = [p for p in m.group(0).split()]
        while parts and parts[0].casefold() in stop:
            parts.pop(0)
        if parts:
            ents.append(" ".join(parts))
    ctx.data["entities"] = ents
    return {"entities": ents, "unresolved": not ents}


def e010_place(ctx, art):
    loc = ctx.request.get("location")
    ctx.data["location"] = loc if type(loc) is str and loc.strip() else UNRESOLVED
    return {"location": ctx.data["location"]}


def e020_order(ctx, art):
    seq = ctx.ledger.allocate_sequence()
    rec = commit_candidate(ctx.data["candidate"], seq)
    ctx.data["record"] = rec
    return {"sequence": seq, "record_hash": record_hash(rec)}


def e036_state(ctx, art):
    ctx.data["state"] = "MODE0_CANDIDATE_PACKED"
    return {"state": ctx.data["state"], "mode": ctx.data["record"]["MODE"]}


# ---- SKILLS (evidence path) ------------------------------------------------------------------
def e035_see(ctx, art):
    feats = ctx.data["claim_feats"]
    cands = []
    for di, d in enumerate(ctx.data["raw_docs"]):
        dsha = rz.sha256_text(d["text"])
        for si, sent in enumerate(s for s in rz.split_units(d["text"]) if len(rz.words(s)) >= 3):
            ov = rz.overlap(feats["stems"], sent, art.lexicon)
            if ov > 0:
                cands.append((-ov, di, si, {"doc_index": di, "sentence_index": si, "url": d.get("url", ""),
                                            "doc_sha256": dsha, "text": sent,
                                            "overlap": "%d/%d" % (ov.numerator, ov.denominator)}))
    cands.sort(key=lambda c: (c[0], c[1], c[2]))
    ctx.data["evidence_selected"] = [c[3] for c in cands[:art.rules["top_k"]]]
    return {"selected": len(ctx.data["evidence_selected"]), "candidates": len(cands)}


def e006_trace(ctx, art):
    chain = [{"url": e["url"], "doc_sha256": e["doc_sha256"], "sentence_index": e["sentence_index"]}
             for e in _sel(ctx)]
    ctx.data["provenance"] = chain
    return {"provenance": chain}


def e007_link(ctx, art):
    rh = record_hash(ctx.data["record"])
    links = []
    for e in _sel(ctx):
        lid = "LNK-" + hashlib.sha256(("%s|%s|%d" % (rh, e["doc_sha256"], e["sentence_index"])).encode()).hexdigest()[:16]
        links.append({"link_id": lid, "record_hash": rh, "doc_sha256": e["doc_sha256"],
                      "sentence_index": e["sentence_index"], "kind": "EVIDENCE_OVERLAP_STRUCTURAL",
                      "verification": "STRUCTURAL_ONLY_NOT_PROMOTABLE"})
    ctx.data["links"] = links
    return {"links": links}


def e023_compare(ctx, art):
    out = []
    for e in _sel(ctx):
        c = rz.classify_sentence(ctx.data["claim_feats"], e["text"], art.lexicon, art.rules)
        c.update({"doc_index": e["doc_index"], "sentence_index": e["sentence_index"]})
        out.append(c)
    ctx.data["stances"] = out
    return {"stances": out}


def e024_differ(ctx, art):
    cl = set(ctx.data["claim_feats"]["stems"])
    diffs = []
    for e in _sel(ctx):
        s = set(rz.content_stems(e["text"], art.lexicon))
        diffs.append({"doc_index": e["doc_index"], "sentence_index": e["sentence_index"],
                      "claim_terms_absent": sorted(cl - s)})
    ctx.data["differences"] = diffs
    return {"differences": diffs}


def e027_calculate(ctx, art):
    cn = [Decimal(n) for n in ctx.data["claim_feats"]["numbers"]]
    out = []
    for e in _sel(ctx):
        sn = rz.numbers(e["text"])
        if sn:
            d = min(abs(a - b) for a in cn for b in sn)
            out.append({"doc_index": e["doc_index"], "sentence_index": e["sentence_index"],
                        "min_abs_difference": format(d, "f")})
    ctx.data["calculations"] = out
    return {"calculations": out}


def e030_conclude(ctx, art):
    s, r = _tally(ctx)
    n = len(_stances(ctx)) - s - r
    ctx.data["candidate_conclusion"] = {"supports": s, "refutes": r, "neutral": n}
    return {"candidate_conclusion": ctx.data["candidate_conclusion"],
            "status": "MODE0_CANDIDATE_UNVERIFIED"}


def e008_prove(ctx, art):
    s, r = _tally(ctx)
    urls = {e["url"] for e, st in zip(_sel(ctx), _stances(ctx)) if st["stance"] != "NEUTRAL"}
    ctx.data["proof"] = {"non_neutral": s + r, "distinct_sources": len(urls),
                         "sufficient": (s + r) >= art.rules["min_evidence"]}
    return {"proof": ctx.data["proof"],
            "note": "structural overlap only; does not establish truth or source independence"}


def e031_rule(ctx, art):
    s, r = _tally(ctx)
    proof = ctx.data.get("proof", {"sufficient": False})
    if ctx.data.get("hold_reason"):
        verdict = "HELD"
    elif not proof["sufficient"]:
        verdict = "INSUFFICIENT"
    elif s and r:
        verdict = "CONFLICT"
    elif s:
        verdict = "SUPPORTS"
    else:
        verdict = "REFUTES"
    ctx.data["assessment"] = verdict
    return {"rule_id": art.rules["rule_id"], "assessment": verdict, "mode": 0,
            "promotion": "NOT_PERFORMED_NO_SIGNED_ARTEFACTS"}


def e032_check(ctx, art):
    rec = validate_record(ctx.data["record"])
    if rec["MODE"] != 0:
        raise EngineFailure("CHECK-MODE", "only MODE 0 is permitted in this build")
    a = ctx.data.get("assessment")
    s, r = _tally(ctx)
    if a not in ("SUPPORTS", "REFUTES", "CONFLICT", "INSUFFICIENT", "HELD"):
        raise EngineFailure("CHECK-ASSESSMENT")
    if a in ("SUPPORTS", "REFUTES", "CONFLICT"):
        if not ctx.data.get("proof", {}).get("sufficient") or not ctx.data.get("links"):
            raise EngineFailure("CHECK-UNSUPPORTED", "verdict without sufficient linked evidence")
    if (a == "CONFLICT") != bool(s and r and not ctx.data.get("hold_reason")):
        raise EngineFailure("CHECK-CONFLICT-INCONSISTENT")
    if a == "HELD" and not ctx.data.get("hold_reason"):
        raise EngineFailure("CHECK-HOLD-REASON")
    return {"check": "PASS", "assessment": a}


def _same_triple(ctx):
    rec = ctx.data["record"]
    if rec["SOURCE"] == UNRESOLVED:
        return []
    return [p for p in ctx.ledger.records()
            if (p["SOURCE"], p["RELATION"], p["TARGET"]) == (rec["SOURCE"], rec["RELATION"], rec["TARGET"])
            and p["SEQUENCE"] != rec["SEQUENCE"]]


def e033_agree(ctx, art):
    rec = ctx.data["record"]
    res = [{"sequence": p["SEQUENCE"], "same_result": p["RESULT"] == rec["RESULT"]} for p in _same_triple(ctx)]
    ctx.data["agreements"] = res
    return {"agreements": res}


def e034_clash(ctx, art):
    s, r = _tally(ctx)
    conflicts = []
    if s and r:
        conflicts.append({"type": "EVIDENCE_POLARITY_CONFLICT", "supports": s, "refutes": r})
    rec = ctx.data["record"]
    for p in _same_triple(ctx):
        if p["RESULT"] != rec["RESULT"]:
            conflicts.append({"type": "RECORD_RESULT_CONFLICT", "other_sequence": p["SEQUENCE"]})
    ctx.data["conflicts"] = conflicts
    return {"conflicts": conflicts}


def e038_log(ctx, art):
    row = ctx.ledger.append_record(ctx.data["record"])
    back = ctx.ledger.read_back(row["row_no"])
    if record_hash(back["payload"]["record"]) != record_hash(ctx.data["record"]):
        raise EngineFailure("LOG-READBACK")
    ctx.data["ledger_row"] = row["row_no"]
    return {"row_no": row["row_no"], "row_hash": row["row_hash"]}


IMPLEMENTATIONS = {
    "001": e001_receive, "002": e002_register, "003": e003_convert, "004": e004_split, "006": e006_trace,
    "007": e007_link, "008": e008_prove, "009": e009_read, "010": e010_place, "011": e011_define,
    "013": e013_word, "014": e014_pack, "015": e015_name, "020": e020_order, "023": e023_compare,
    "024": e024_differ, "027": e027_calculate, "030": e030_conclude, "031": e031_rule, "032": e032_check,
    "033": e033_agree, "034": e034_clash, "035": e035_see, "036": e036_state, "038": e038_log,
}

# Trigger for each CONDITIONAL engine. Each returns True when the engine must fire.
TRIGGERS = {
    "006": lambda c: bool(_sel(c)) and any(e["url"] for e in _sel(c)),
    "007": lambda c: bool(_sel(c)),
    "016": lambda c: False,
    "023": lambda c: bool(_sel(c)),
    "024": lambda c: bool(_stances(c)),
    "012": lambda c: False,
    "027": lambda c: bool(c.data["claim_feats"]["numbers"]) and any(rz.numbers(e["text"]) for e in _sel(c)),
    "025": lambda c: False,
    "030": lambda c: bool(c.request.get("options", {}).get("require_conclusion", True)),
    "008": lambda c: bool(_sel(c)),
    "033": lambda c: bool(_same_triple(c)),
    "034": lambda c: bool(all(_tally(c))) or any(p["RESULT"] != c.data["record"]["RESULT"] for p in _same_triple(c)),
    "035": lambda c: bool(c.data.get("raw_docs")),
    "039": lambda c: False,
}
SKIP_REASON_OVERRIDE = {"039": "SKIP-NOT-ELIGIBLE-MODE0"}
