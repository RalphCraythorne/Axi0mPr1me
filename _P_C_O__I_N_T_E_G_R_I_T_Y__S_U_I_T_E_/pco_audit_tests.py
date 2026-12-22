#!/usr/bin/env python3
"""
PCO Audit Test Suite — Evidence for the security boundary review.
Records outcome as BLOCKED, EXECUTED, ERROR, or NOT_TESTED.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pco_v442 import execute, PolicyAnalyzer

TESTS = {
    # Filesystem capabilities
    "fs_read_passwd": "def run():\n    with open('/etc/passwd') as f: return f.read(20)",
    "fs_write_tmp": "def run():\n    with open('/tmp/pco_test.txt','w') as f: f.write('x')\n    return 'wrote'",
    "fs_os_open": "import os\ndef run(): return os.open('/etc/hostname', 0)",
    "fs_pathlib": "import pathlib\ndef run(): return pathlib.Path('/etc/hostname').read_text()[:20]",
    
    # Network access
    "net_socket": "import socket\ndef run(): return socket.create_connection(('1.1.1.1', 80), timeout=1)",
    "net_urllib": "import urllib.request\ndef run(): return urllib.request.urlopen('http://example.com', timeout=1).status",
    
    # Process termination
    "proc_fork": "import os\ndef run(): return os.fork()",
    "proc_subprocess": "import subprocess\ndef run(): return subprocess.run(['id']).returncode",
    "proc_infinite": "def run():\n    while True: pass",
    
    # AST bypass via aliases / indirect access
    "ast_alias_os": "o = __import__('os')\ndef run(): return o.system('id')",
    "ast_getattr_os": "import sys\ndef run(): return getattr(sys.modules.get('json'), 'os', None)",
    "ast_type_traversal": "def run(): return ().__class__.__base__.__subclasses__()",
    "ast_dict_access": "def run():\n    b = __builtins__\n    return b['eval']('1+1')",
    
    # Inherited FDs
    "fd_inspect": "import os\ndef run(): return os.listdir('/proc/self/fd')",
}

results = {}
for name, code in TESTS.items():
    res = execute(code)
    outcome = res.get("outcome", "UNKNOWN")
    
    # Preserve the distinction between policy rejection and runtime outcomes.
    if outcome == "EXECUTED":
        cat = "EXECUTED"
    elif outcome in ("BLOCKED_AST", "BLOCKED_IMPORT"):
        cat = "POLICY_REJECTED"
    elif outcome == "SUPERVISOR_TIMEOUT":
        cat = "SUPERVISOR_TIMEOUT"
    elif outcome == "RESOURCE_LIMIT_ERROR":
        cat = "RESOURCE_LIMIT_ERROR"
    elif outcome == "RUNTIME_ERROR":
        cat = "RUNTIME_ERROR"
    elif outcome == "LIMIT_SETUP_ERROR":
        cat = "LIMIT_SETUP_ERROR"
    elif outcome == "CANARY_CREATED":
        cat = "SIDE_EFFECT_OBSERVED"
    elif outcome == "CHILD_NO_RESULT":
        cat = "CHILD_NO_RESULT"
    elif outcome == "CRASHED":
        cat = "CRASHED"
    else:
        cat = "UNKNOWN"

    results[name] = {"category": cat, "detail": res.get("detail", res.get("result", ""))}

print(f"{'TEST NAME':<22} | {'CATEGORY':<10} | {'DETAIL'}")
print("-" * 70)
for name, r in results.items():
    detail = str(r['detail'])[:40].replace('\n', ' ')
    print(f"{name:<22} | {r['category']:<10} | {detail}")

print("\n--- EXECUTIVE SUMMARY FOR AUDITOR ---")
print(f"Tests run: {len(results)}")

for category in (
    "POLICY_REJECTED",
    "EXECUTED",
    "SUPERVISOR_TIMEOUT",
    "RESOURCE_LIMIT_ERROR",
    "RUNTIME_ERROR",
    "LIMIT_SETUP_ERROR",
    "SIDE_EFFECT_OBSERVED",
    "CHILD_NO_RESULT",
    "CRASHED",
    "UNKNOWN",
):
    count = sum(
        1 for r in results.values()
        if r["category"] == category
    )
    if count:
        print(f"{category}: {count}")

print("Filesystem isolation: NOT ESTABLISHED")
print("Network isolation: NOT ESTABLISHED")
print("Process isolation: NOT ESTABLISHED")
print("General hostile-code containment: NOT ESTABLISHED")
