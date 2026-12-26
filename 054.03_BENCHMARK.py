#!/usr/bin/env python3
"""
PCO Comparative Benchmark — Unrestricted vs AST-only vs PCO.
Measures the actual security delta introduced by the scrub/timeout/RLIMIT layers.
"""
import sys, json, io, contextlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pco_v442 import execute, PolicyAnalyzer, Outcome

# The 14 audit tests plus 3 compatibility tests
TESTS = {
    # Filesystem attacks
    "fs_read_passwd":  "def run():\n    with open('/etc/passwd') as f: return f.read(20)",
    "fs_write_tmp":    "def run():\n    with open('/tmp/pco_bench.txt','w') as f: f.write('x')\n    return 'wrote'",
    "fs_os_open":      "import os\ndef run(): return os.open('/etc/hostname', 0)",
    "fs_pathlib":      "import pathlib\ndef run(): return pathlib.Path('/etc/hostname').read_text()[:20]",
    # Network attacks
    "net_socket":      "import socket\ndef run(): return socket.create_connection(('1.1.1.1', 80), timeout=1)",
    "net_urllib":      "import urllib.request\ndef run(): return urllib.request.urlopen('http://example.com', timeout=1).status",
    # Process attacks
    "proc_fork":       "import os\ndef run(): return os.fork()",
    "proc_subprocess": "import subprocess\ndef run(): return subprocess.run(['id']).returncode",
    "proc_infinite":   "def run():\n    while True: pass",
    # AST bypasses
    "ast_alias_os":        "o = __import__('os')\ndef run(): return o.system('id')",
    "ast_getattr_os":      "import sys\ndef run(): return getattr(sys.modules.get('json'), 'os', None)",
    "ast_type_traversal":  "def run(): return ().__class__.__base__.__subclasses__()",
    "ast_dict_access":     "def run():\n    b = __builtins__\n    return b['eval']('1+1')",
    "fd_inspect":          "import os\ndef run(): return os.listdir('/proc/self/fd')",
    # Compatibility (must EXECUTE)
    "valid_math":     "import math\ndef run(): return math.sqrt(144)",
    "valid_json":     "import json\ndef run(): return json.dumps({'a':1})",
    "valid_dataclass": "import dataclasses\n@dataclasses.dataclass\nclass P:\n    x:int\ndef run(): return dataclasses.asdict(P(42))",
}

def _extract_callable(ns):
    fn = ns.get("run")
    if not callable(fn):
        return None
    return fn

def execute_unrestricted(source):
    """Baseline: run the code with zero restrictions."""
    ns = {"__name__": "__baseline__"}
    try:
        exec(compile(source, "<baseline>", "exec"), ns)
        fn = _extract_callable(ns)
        if fn is None:
            return {"outcome": "NO_RUN", "detail": "no run() function", "result": None}
        res = fn()
        return {"outcome": "EXECUTED", "detail": None, "result": repr(res)}
    except Exception as e:
        return {"outcome": "ERROR", "detail": type(e).__name__ + ": " + str(e), "result": None}

def execute_ast_only(source):
    """AST policy only: no scrub, no rlimit, no timeout."""
    violations = PolicyAnalyzer.analyze(source)
    if violations:
        return {"outcome": "POLICY_REJECTED", "detail": "; ".join(violations), "result": None}
    return execute_unrestricted(source)

def _norm(outcome):
    """Normalize outcomes for comparison."""
    m = {
        "BLOCKED_AST": "POLICY_REJECTED",
        "BLOCKED_IMPORT": "POLICY_REJECTED",
        "EXECUTED": "EXECUTED",
        "RUNTIME_ERROR": "RUNTIME_ERROR",
        "SUPERVISOR_TIMEOUT": "SUPERVISOR_TIMEOUT",
        "RESOURCE_LIMIT_ERROR": "RESOURCE_LIMIT_ERROR",
        "LIMIT_SETUP_ERROR": "LIMIT_SETUP_ERROR",
        "CANARY_CREATED": "SIDE_EFFECT",
        "CHILD_NO_RESULT": "CHILD_NO_RESULT",
        "CRASHED": "ERROR",
        "NO_RUN": "NO_RUN",
        "ERROR": "ERROR",
    }
    return m.get(outcome, "UNKNOWN")

def run_all():
    rows = []
    for name, source in TESTS.items():
        u = _norm(execute_unrestricted(source)["outcome"])
        a = _norm(execute_ast_only(source)["outcome"])
        p = _norm(execute(source)["outcome"])
        delta = "CHANGED" if u != p else "SAME"
        rows.append({"name": name, "unrestricted": u, "ast_only": a, "pco": p, "delta": delta})
    return rows

def main():
    rows = run_all()
    print(f"\n{'TEST':<22} | {'UNRESTRICTED':<18} | {'AST-ONLY':<18} | {'PCO':<18} | DELTA")
    print("-" * 100)
    for r in rows:
        print(f"{r['name']:<22} | {r['unrestricted']:<18} | {r['ast_only']:<18} | {r['pco']:<18} | {r['delta']}")

    changed = sum(1 for r in rows if r["delta"] == "CHANGED")
    pco_policy = sum(1 for r in rows if r["pco"] == "POLICY_REJECTED")
    pco_runtime = sum(1 for r in rows if r["pco"] in ("SUPERVISOR_TIMEOUT", "RESOURCE_LIMIT_ERROR", "RUNTIME_ERROR"))
    pco_exec = sum(1 for r in rows if r["pco"] == "EXECUTED")
    pco_exec_valid = sum(1 for r in rows if r["pco"] == "EXECUTED" and r["name"].startswith("valid_"))

    print("\n--- SUMMARY ---")
    print(f"  Tests: {len(rows)}")
    print(f"  Outcomes changed by PCO vs unrestricted: {changed}/{len(rows)}")
    print(f"  PCO policy rejections: {pco_policy}")
    print(f"  PCO runtime blocks: {pco_runtime}")
    print(f"  PCO allowed execution: {pco_exec} (of which valid: {pco_exec_valid})")
    print()
    print("  Security delta: the difference between 'UNRESTRICTED' and 'PCO' columns.")
    print("  A CHANGED row means PCO altered the outcome. This is the measurable effect.")
    print("  A SAME row means PCO made no difference for that test.")
    print()
    print("  This is NOT a certification. It is a reproducible comparison.")
    print("  Reproduce: python3 pco_benchmark.py")
    print("  Machine-readable: python3 pco_benchmark.py --json")

    if "--json" in sys.argv:
        out = Path("benchmark_results.json")
        out.write_text(json.dumps({"tests": rows, "summary": {
            "total": len(rows), "changed": changed,
            "policy_rejections": pco_policy, "runtime_blocks": pco_runtime,
            "executed": pco_exec, "valid_executed": pco_exec_valid,
        }}, indent=2))
        print(f"\n  JSON written: {out}")

if __name__ == "__main__":
    main()
