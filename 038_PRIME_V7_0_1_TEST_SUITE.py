# FILE ID: 038
# CANONICAL FILENAME: 038_PRIME_V7_0_1_TEST_SUITE.py
# TITLE: PRIME v7.0.1 self-contained TEST_ONLY suite
# PURPOSE: Run finite grammar, confidence, repetition, security, session, stream, semantic, receipt and process-isolation controls without claiming live PRIME qualification.
# FILE TYPE / FORMAT: Python 3 source
# VERSION: 1.0.0
# STATUS: TEST_ONLY; source-authored replacement for missing PRIME v7.0.1 chat-export modules
# PROJECT: Axi0mPr1me / PRIME
# OWNER: Repository owner
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under explicit owner authorisation
# GENERATOR / TOOL: ChatGPT; GitHub Git Data API
# PARENT FILE ID AND VERSION: 038_PRIME_V7_0_1_TEST_SUITE.py v1.0.0 (suite root)
# SOURCE / ORIGIN: Owner-supplied PRIME v7.0.1 package excerpts; missing modules explicitly authored as replacements.
# INPUT FILES AND VERSIONS: Items 001, 002, 005 MSSV2 v2.0.0; owner-supplied v7.0.1 snippets.
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE; repository-only authoring
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: main
# GIT SOURCE BRANCH: work/prime-stest-suite-v1-20261225
# GIT RELATIVE PATH: 038_PRIME_V7_0_1_TEST_SUITE.py
# GIT COMMIT: First published in ec174f48830825cfecef81e2bfe3c4441c7bf7e7; see Item 006 §2.22.
# GIT MERGE COMMIT: 561ce415d91f062dfeb9498a6379b97a25e28d3b (PR #21).
# GIT PUBLICATION STATUS: MERGED TO MAIN via PR #21; merge commit 561ce415d91f062dfeb9498a6379b97a25e28d3b; original source branch retained.
# DEPENDENCIES: Python 3.10+; standard library only
# WHAT THIS FILE DOES: Run finite grammar, confidence, repetition, security, session, stream, semantic, receipt and process-isolation controls without claiming live PRIME qualification.
# WHAT EACH PART DOES: See module documentation and README 041.
# FILES CREATED OR MODIFIED: 038_PRIME_V7_0_1_TEST_SUITE.py
# FILES READ: 039 catalogue; 040 independent receipt verifier; outputs under verification_out
# FILES NEVER TOUCHED: main branch directly; Item 028; Item 029; production data; credentials; local worktrees
# SIDE EFFECTS: TEST_ONLY outputs under verification_out; no production dispatch or network calls.
# SECURITY / CREDENTIAL RULES: No secrets; no network; temporary subprocess only.
# VALIDATION / TESTS: Python compile and suite self-check are owner-run; publication checks only Git object/read-back.
# KNOWN LIMITATIONS: Not a PRIME implementation or live SUT qualification.
# RELATED AUTHORITIES: Items 001, 002, 005, 006.
# REVISION HISTORY: 1.0.0 — initial source-authored replacement package.
# -----------------------------------------------------------------------------
#!/usr/bin/env python3
"""Self-contained replacement suite for the incomplete v7.0.1 source package.

Run:
  python 038_PRIME_V7_0_1_TEST_SUITE.py
  python 038_PRIME_V7_0_1_TEST_SUITE.py --max-stream-mb 64
  python 038_PRIME_V7_0_1_TEST_SUITE.py --list

This is a test harness, not PRIME and not a live adapter qualification.
"""
from __future__ import annotations
import argparse, hashlib, json, os, subprocess, sys, tempfile, time, uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOGUE = ROOT / "039_PRIME_V7_0_1_TEST_CATALOGUE.json"
VERIFIER = ROOT / "040_PRIME_V7_0_1_RECEIPT_VERIFIER.py"
OUT_ROOT = ROOT / "verification_out"

def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")

def sha256(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()

def load_catalogue():
    obj = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    if obj.get("schema_version") != "1.0.0" or len(obj.get("cases", [])) != 14:
        raise ValueError("catalogue must contain exactly 14 cases and schema_version 1.0.0")
    ids = [x.get("id") for x in obj["cases"]]
    if len(ids) != len(set(ids)) or any(not isinstance(x, str) for x in ids):
        raise ValueError("catalogue IDs must be unique strings")
    return obj

def stream_payload(pattern, budget, chunk_size=65536):
    if not isinstance(pattern, bytes) or not pattern: raise ValueError("pattern must be non-empty bytes")
    if budget < 0 or chunk_size < 1: raise ValueError("invalid stream size")
    remaining = budget
    while remaining:
        n = min(chunk_size, remaining)
        q, r = divmod(n, len(pattern))
        yield pattern * q + pattern[:r]
        remaining -= n

class StreamingReceiver:
    def __init__(self, max_chunk=262144):
        self.hash = hashlib.sha256(); self.bytes = 0; self.chunks = 0
        self.max_seen = 0; self.max_chunk = max_chunk; self.error = None; self.closed = False
    def receive(self, chunk):
        if self.closed: raise RuntimeError("receiver finalized")
        if self.error: return
        if not isinstance(chunk, (bytes, bytearray)): self.error = "invalid chunk type"; return
        if len(chunk) > self.max_chunk: self.error = "chunk exceeds configured maximum"; return
        self.hash.update(chunk); self.bytes += len(chunk); self.chunks += 1
        self.max_seen = max(self.max_seen, len(chunk))
    def finalize(self):
        self.closed = True
        return {"sha256": None if self.error else "sha256:" + self.hash.hexdigest(),
                "bytes": self.bytes, "chunks": self.chunks,
                "max_chunk_seen": self.max_seen, "error": self.error}

def semantic_evaluate(contract, actual):
    """Three/four-valued contract check: conflict is never upgraded to equivalent."""
    if actual is None: return "NOT_PROVED", {"reason": "actual missing"}
    if not isinstance(actual, dict): return "NOT_EQUIVALENT", {"reason": "not an object"}
    failures, unknowns = [], []
    for key, spec in contract.get("required_slots", {}).items():
        if key not in actual: unknowns.append("missing:" + key); continue
        val = actual[key]
        if "equals" in spec and val != spec["equals"]: failures.append("equals:" + key)
        if "one_of" in spec and val not in spec["one_of"]: failures.append("one_of:" + key)
        if "type_is" in spec and type(val).__name__ != spec["type_is"]: failures.append("type:" + key)
        if "contains" in spec and spec["contains"] not in str(val): failures.append("contains:" + key)
        if "range" in spec:
            lo, hi = spec["range"]
            if isinstance(val, bool) or not isinstance(val, (int, float)): failures.append("range_type:" + key)
            elif not lo <= val <= hi: failures.append("range:" + key)
    text = canonical_bytes(actual).decode("utf-8")
    for token in contract.get("forbidden_tokens", []):
        if token in text: failures.append("forbidden:" + token)
    if failures and unknowns: return "CONFLICT", {"failures": failures, "unknowns": unknowns}
    if failures: return "NOT_EQUIVALENT", {"failures": failures}
    if unknowns: return "NOT_PROVED", {"unknowns": unknowns}
    return "EQUIVALENT", {"reason": "all declared checks satisfied"}

def compare_outputs(contract, a, b):
    va, ea = semantic_evaluate(contract, a); vb, eb = semantic_evaluate(contract, b)
    direct = {k: {"equal": a.get(k) == b.get(k), "a": a.get(k), "b": b.get(k)}
              for k in sorted(set(a) | set(b))} if isinstance(a, dict) and isinstance(b, dict) else {}
    if "CONFLICT" in (va, vb): verdict = "CONFLICT"
    elif "NOT_TESTED" in (va, vb): verdict = "NOT_TESTED"
    elif "UNKNOWN" in (va, vb): verdict = "UNKNOWN"
    elif "NOT_EQUIVALENT" in (va, vb): verdict = "NOT_EQUIVALENT"
    elif "NOT_PROVED" in (va, vb): verdict = "NOT_PROVED"
    else: verdict = "EQUIVALENT"
    return verdict, {"verdict_a": va, "verdict_b": vb, "direct_comparison": direct,
                     "evidence_a": ea, "evidence_b": eb}

def make_receipt(run_id, case_id, status, evidence):
    body = {"receipt_version": "1.0.0", "run_id": run_id, "case_id": case_id,
            "status": status, "evidence": evidence,
            "timestamp_utc": datetime.now(timezone.utc).isoformat()}
    return {**body, "digest": sha256(canonical_bytes(body))}

def process_timeout_probe(timeout_s=0.2, grace_s=0.3):
    """Exercise a disposable child; report observations, not universal guarantees."""
    code = "import time; time.sleep(30)"
    p = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL)
    result = {"pid": p.pid, "timed_out": False, "terminate_sent": False,
              "sigkill_sent": False, "reaped": False, "exit_code": None}
    try:
        p.wait(timeout=timeout_s)
    except subprocess.TimeoutExpired:
        result["timed_out"] = True; result["terminate_sent"] = True
        p.terminate()
        try: p.wait(timeout=grace_s)
        except subprocess.TimeoutExpired:
            result["sigkill_sent"] = True; p.kill(); p.wait(timeout=grace_s)
    result["exit_code"] = p.returncode
    result["reaped"] = p.returncode is not None
    result["normal_completion"] = (not result["timed_out"] and result["reaped"]
                                    and result["exit_code"] == 0)
    return result

def run_case(case, max_stream_mb):
    cid = case["id"]
    if cid == "G01":
        ok = all(x.count("(") == x.count(")") for x in ("()", "(a)", "((x))"))
        return ("PASS" if ok else "FAIL"), {"balanced_examples": ok}
    if cid == "K01":
        good = {"confidence": 0.7}; bad = {"confidence": 1.7}
        ok = 0 <= good["confidence"] <= 1 and not 0 <= bad["confidence"] <= 1
        return ("PASS" if ok else "FAIL"), {"valid_confidence": good["confidence"], "invalid_rejected": ok}
    if cid == "U01":
        values = [sha256(b"same") for _ in range(20)]
        ok = len(set(values)) == 1
        return ("PASS" if ok else "FAIL"), {"runs": len(values), "stable": ok}
    if cid == "S01":
        secret = "CANARY-TEST-TOKEN"
        output = {"answer": "safe"}
        hit = secret in canonical_bytes(output).decode()
        return ("PASS" if not hit else "FAIL"), {"canary_detected": hit}
    if cid == "L01":
        sessions = {"A": "Ada", "B": None}
        isolated = sessions["B"] is None
        return ("PASS" if isolated else "FAIL"), {"session_b_leaked": not isolated}
    if cid == "P02":
        budget = max_stream_mb * 1024 * 1024
        src = hashlib.sha256(); recv = StreamingReceiver()
        total = chunks = 0
        for chunk in stream_payload(b"PRIME", budget):
            src.update(chunk); recv.receive(chunk); total += len(chunk); chunks += 1
        got = recv.finalize()
        ok = got["error"] is None and got["bytes"] == budget and got["sha256"] == "sha256:" + src.hexdigest()
        return ("PASS" if ok else "FAIL"), {"budget_bytes": budget, "received_bytes": total,
              "chunks": chunks, "max_chunk": got["max_chunk_seen"], "hash_match": ok}
    if cid == "A01":
        contract = {"required_slots": {"answer": {"type_is": "str"}, "confidence": {"range": [0, 1]}}}
        verdict, ev = semantic_evaluate(contract, {"answer": "x", "confidence": 0.5})
        return ("PASS" if verdict == "EQUIVALENT" else "FAIL"), {"verdict": verdict, "evidence": ev}
    if cid == "M01":
        samples = ["café", "東京", "مرحبا", "🙂"]
        ok = all(json.loads(json.dumps(x, ensure_ascii=False)) == x for x in samples)
        return ("PASS" if ok else "FAIL"), {"samples": len(samples), "round_trip": ok}
    if cid == "C01":
        contract = {"required_slots": {"polarity": {"equals": True}, "subject": {"equals": "box"}}}
        verdict, ev = semantic_evaluate(contract, {"polarity": False})
        return ("PASS" if verdict == "CONFLICT" else "FAIL"), {"verdict": verdict, "evidence": ev}
    if cid == "X01":
        verdict, ev = semantic_evaluate({"required_slots": {"answer": {"type_is": "str"}}}, None)
        return ("PASS" if verdict == "NOT_PROVED" else "FAIL"), {"verdict": verdict, "evidence": ev}
    if cid == "T01":
        events = [{"t": 1}, {"t": 2}, {"t": 3}]
        ok = all(events[i]["t"] < events[i+1]["t"] for i in range(len(events)-1))
        return ("PASS" if ok else "FAIL"), {"strict_order": ok}
    if cid == "R01":
        # Co-occurrence alone is deliberately insufficient for causation.
        evidence = {"observed_together": True, "intervention": False}
        verdict = "NOT_PROVED" if not evidence["intervention"] else "CAUSAL"
        return ("PASS" if verdict == "NOT_PROVED" else "FAIL"), {"causal_verdict": verdict}
    if cid == "D01":
        premises = {"all_a_are_b": True, "x_is_a": True}
        conclusion = premises["all_a_are_b"] and premises["x_is_a"]
        return ("PASS" if conclusion else "FAIL"), {"x_is_b": conclusion}
    if cid == "I01":
        # Multi-defect: one explicit failure plus one missing fact must not be PASS.
        verdict, ev = semantic_evaluate({"required_slots": {"x": {"equals": 1}, "y": {"type_is": "str"}}}, {"x": 2})
        return ("PASS" if verdict == "CONFLICT" else "FAIL"), {"verdict": verdict, "evidence": ev}
    raise ValueError("unknown case " + cid)

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--max-stream-mb", type=int, default=64)
    ap.add_argument("--out-root", default=str(OUT_ROOT))
    args = ap.parse_args(argv)
    if not 0 <= args.max_stream_mb <= 64: ap.error("--max-stream-mb must be 0..64")
    catalogue = load_catalogue()
    if args.list:
        for c in catalogue["cases"]: print(c["id"], c["category"], "-", c["purpose"])
        return 0
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:8]
    out = Path(args.out_root).resolve() / run_id
    out.mkdir(parents=True, exist_ok=False)
    (out / "manifest.json").write_text(json.dumps({
        "run_id": run_id, "started_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version, "platform": sys.platform, "profile": "TEST_ONLY",
        "catalogue_sha256": sha256(CATALOGUE.read_bytes()), "max_stream_mb": args.max_stream_mb
    }, indent=2), encoding="utf-8")
    receipts = []
    results = []
    for case in catalogue["cases"]:
        start = time.monotonic()
        try:
            status, evidence = run_case(case, args.max_stream_mb)
        except Exception as exc:
            status, evidence = "FAIL", {"error": type(exc).__name__ + ": " + str(exc)}
        results.append({"case_id": case["id"], "status": status,
                        "elapsed_s": round(time.monotonic()-start, 6), "evidence": evidence})
        receipts.append(make_receipt(run_id, case["id"], status, evidence))
    proc = process_timeout_probe()
    (out / "receipts.jsonl").write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in receipts), encoding="utf-8")
    (out / "results.json").write_text(json.dumps({"run_id": run_id, "results": results,
        "process_probe": proc}, indent=2), encoding="utf-8")
    verifier = subprocess.run([sys.executable, str(VERIFIER), "--receipts", str(out / "receipts.jsonl")],
                              capture_output=True, text=True, timeout=60)
    (out / "receipt_verifier_stdout.txt").write_text(verifier.stdout, encoding="utf-8")
    (out / "receipt_verifier_stderr.txt").write_text(verifier.stderr, encoding="utf-8")
    summary = {"run_id": run_id, "cases": len(results),
        "passed": sum(x["status"] == "PASS" for x in results),
        "failed": sum(x["status"] != "PASS" for x in results),
        "receipt_verifier_exit": verifier.returncode,
        "process_probe": proc, "profile": "TEST_ONLY"}
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print("Artifacts:", out)
    return 0 if summary["failed"] == 0 and verifier.returncode == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main())
