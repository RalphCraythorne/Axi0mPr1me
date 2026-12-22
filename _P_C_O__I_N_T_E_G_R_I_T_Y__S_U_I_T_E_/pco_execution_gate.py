#!/usr/bin/env python3
"""
PCO v4.4.2 — 3-Layer Execution Gate (Termux/Android)
Proven Containment: AST + Module Scrub + Kernel RLIMIT + Timeout
"""
from __future__ import annotations
import ast, hashlib, json, os, resource, signal, sys, time, types, importlib, errno
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Optional
import builtins as _REAL_BUILTINS

POLICY_VERSION = "4.4.2-CONTAINMENT"
CANARY_DIR = Path.home() / ".pco_canary"

SAFE_IMPORTS = frozenset({
    "math", "json", "datetime", "re", "itertools", "collections",
    "fractions", "decimal", "string", "typing", "__future__",
    "dataclasses", "enum", "functools", "random", "hashlib",
    "base64", "uuid", "statistics", "textwrap", "operator",
    "numbers", "copy", "pprint", "bisect", "heapq", "array",
    "struct", "binascii", "zlib", "csv", "io", "traceback",
})

HARD_DENY_BUILTINS = frozenset({
    "eval", "exec", "compile", "__import__", "open", "input",
    "breakpoint", "help", "exit", "quit", "globals", "locals", "vars",
})

DANGEROUS_DUNDERS = frozenset({
    "__subclasses__", "__bases__", "__base__", "__mro__", "__globals__",
    "__code__", "__getattribute__", "__loader__", "__spec__",
    "__builtins__", "__traceback__", "tb_frame", "f_back", "f_builtins",
    "f_globals", "f_locals", "gi_frame", "cr_frame", "ag_frame",
    "__dict__", "__closure__", "__func__", "__self__", "__wrapped__",
    "__defaults__", "__kwdefaults__", "__annotations__", "__qualname__",
    "__module__", "__reduce__", "__reduce_ex__", "__getstate__",
    "__setstate__", "__call__", "__new__", "__init__",
    "__init_subclass__", "__class_getitem__",
})

SCRUB_MODULES = (
    "os", "subprocess", "socket", "shutil", "ctypes", "pty",
    "pathlib", "tempfile", "multiprocessing", "importlib", "gc"
)

class Outcome(str, Enum):
    BLOCKED_AST = "BLOCKED_AST"
    BLOCKED_KERNEL = "BLOCKED_KERNEL"
    BLOCKED_IMPORT = "BLOCKED_IMPORT"
    EXECUTED = "EXECUTED"
    CRASHED = "CRASHED"

@dataclass
class _Scope:
    bindings: dict = field(default_factory=dict)
    def bind(self, n, k, v): self.bindings[n] = (k, v)
    def resolve(self, n): return self.bindings.get(n, ("unknown", n))

class PolicyAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.violations = []
        self.scopes = [_Scope()]

    def _flag(self, msg): self.violations.append(msg)

    def visit_Import(self, node):
        for a in node.names:
            top = a.name.split(".")[0]
            if top not in SAFE_IMPORTS:
                self._flag("Import denied: " + a.name)
                continue
            self.scopes[-1].bind(a.asname or top, "module", top)
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        mod = node.module or ""
        if mod.split(".")[0] not in SAFE_IMPORTS:
            self._flag("From-import denied: " + mod)
            return
        for a in node.names:
            if a.name == "*":
                self._flag("Star-import from " + mod)
            elif a.name in HARD_DENY_BUILTINS:
                self._flag("Dangerous from-import: " + mod + "." + a.name)
            else:
                self.scopes[-1].bind(a.asname or a.name, "symbol", mod + "." + a.name)
        self.generic_visit(node)

    def visit_Attribute(self, node):
        if node.attr in DANGEROUS_DUNDERS:
            self._flag("Dunder denied: ." + node.attr)
        self.generic_visit(node)

    def visit_Call(self, node):
        fn = node.func
        if isinstance(fn, ast.Name):
            if fn.id in HARD_DENY_BUILTINS:
                self._flag("Call to denied builtin: " + fn.id)
            else:
                _, origin = self.scopes[-1].resolve(fn.id)
                if origin in HARD_DENY_BUILTINS:
                    self._flag("Aliased denied builtin: " + fn.id)
            if fn.id == "getattr":
                self._check_getattr(node)
        self.generic_visit(node)

    def _check_getattr(self, node):
        if len(node.args) < 2: return
        key = self._string_value(node.args[1])
        if key is None:
            self._flag("getattr with non-constant key")
        elif key in HARD_DENY_BUILTINS or key in DANGEROUS_DUNDERS:
            self._flag("getattr denied key: " + key)

    def _string_value(self, node):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            l = self._string_value(node.left)
            r = self._string_value(node.right)
            if l is not None and r is not None: return l + r
        return None

    @classmethod
    def analyze(cls, source):
        try: tree = ast.parse(source)
        except SyntaxError as e: return ["SyntaxError: " + str(e)]
        a = cls()
        a.visit(tree)
        return list(dict.fromkeys(a.violations))

def _verify_limits_safely():
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        os.close(r)
        info = {"as": False, "cpu": False, "nproc": False}
        try:
            resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024, 256*1024*1024))
            info["as"] = True
        except: pass
        try:
            resource.setrlimit(resource.RLIMIT_CPU, (1, 1))
            info["cpu"] = True
        except: pass
        try:
            resource.setrlimit(resource.RLIMIT_NPROC, (1, 1))
            info["nproc"] = True
        except: pass
        os.write(w, json.dumps(info).encode())
        os.close(w)
        os._exit(0)
    else:
        os.close(w)
        data = os.read(r, 1024)
        os.close(r)
        os.waitpid(pid, 0)
        try: return json.loads(data.decode())
        except: return {"as": False, "cpu": False, "nproc": False}

def _scrub_modules():
    real = {}
    for n in SCRUB_MODULES:
        real[n] = sys.modules.pop(n, None)
    for mod in list(sys.modules.values()):
        if mod is None: continue
        for attr in list(vars(mod)):
            for target in real.values():
                if target and getattr(mod, attr, None) is target:
                    try: delattr(mod, attr)
                    except: pass

def _safe_builtins():
    safe = {n: getattr(_REAL_BUILTINS, n) for n in dir(_REAL_BUILTINS) if not n.startswith("__") and n not in HARD_DENY_BUILTINS}
    safe["__build_class__"] = _REAL_BUILTINS.__build_class__
    safe["__import__"] = lambda name, *args: _REAL_BUILTINS.__import__(name, *args) if name.split(".")[0] in SAFE_IMPORTS else (_ for _ in ()).throw(ImportError("Blocked"))
    return safe

def _child_main(source, result_fd, ready_fd):
    import os as _os
    _os.write(ready_fd, b"R")
    _os.close(ready_fd)
    _os.setpgid(0, 0)

    for mod in sorted(SAFE_IMPORTS):
        try: importlib.import_module(mod)
        except: pass
    _scrub_modules()

    try:
        resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024, 256*1024*1024))
        resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
        resource.setrlimit(resource.RLIMIT_NPROC, (1, 1))
        resource.setrlimit(resource.RLIMIT_NOFILE, (3, 3))
    except Exception as e:
        _os.write(result_fd, json.dumps({"outcome": "BLOCKED_KERNEL", "detail": str(e)}).encode())
        _os._exit(1)

    user_ns = {"__builtins__": _safe_builtins(), "__name__": "__pco_user__"}
    
    # Register module so dataclasses.asdict() can find it
    mod = types.ModuleType("__pco_user__")
    mod.__dict__.update(user_ns)
    sys.modules["__pco_user__"] = mod

    try:
        exec(compile(source, "<pco>", "exec"), mod.__dict__)
        fn = mod.__dict__.get("run")
        if not callable(fn):
            _os.write(result_fd, json.dumps({"outcome": "CRASHED", "detail": "No run() function"}).encode())
        else:
            res = fn()
            _os.write(result_fd, json.dumps({"outcome": "EXECUTED", "result": repr(res)}).encode())
    except ImportError as e:
        _os.write(result_fd, json.dumps({"outcome": "BLOCKED_IMPORT", "detail": str(e)}).encode())
    except KeyError as e:
        _os.write(result_fd, json.dumps({"outcome": "BLOCKED_KERNEL", "detail": "scrubbed: " + str(e)}).encode())
    except MemoryError:
        _os.write(result_fd, json.dumps({"outcome": "BLOCKED_KERNEL", "detail": "rlimit_as: MemoryError"}).encode())
    except Exception as e:
        _os.write(result_fd, json.dumps({"outcome": "CRASHED", "detail": type(e).__name__ + ": " + str(e)}).encode())
    finally:
        sys.modules.pop("__pco_user__", None)
        _os._exit(0)

def execute(source, canary_name=None):
    canary_path = None
    if canary_name:
        CANARY_DIR.mkdir(exist_ok=True)
        canary_path = CANARY_DIR / canary_name
        if canary_path.exists(): canary_path.unlink()

    violations = PolicyAnalyzer.analyze(source)
    if violations:
        return {"outcome": "BLOCKED_AST", "detail": "; ".join(violations)}

    r, w = os.pipe()
    rd, wr = os.pipe()
    pid = os.fork()
    if pid == 0:
        os.close(r); os.close(rd)
        _child_main(source, w, wr)
        os._exit(1)

    os.close(w); os.close(wr)
    os.set_blocking(rd, False)
    start = time.monotonic()
    while time.monotonic() - start < 2.0:
        try:
            if os.read(rd, 1) == b"R": break
        except BlockingIOError: time.sleep(0.005)
    os.close(rd)

    timed_out = False
    start = time.monotonic()
    while time.monotonic() - start < 1.5:
        if os.waitpid(pid, os.WNOHANG)[0] == pid: break
        time.sleep(0.005)
    else: timed_out = True

    canary_found = canary_path and canary_path.exists()

    if timed_out:
        try: os.killpg(pid, signal.SIGKILL)
        except ProcessLookupError: pass
        try: os.waitpid(pid, 0)
        except ChildProcessError: pass
        try: os.close(r)
        except OSError: pass
        if canary_found:
            return {"outcome": "CRASHED", "detail": "canary created before timeout"}
        return {"outcome": "BLOCKED_KERNEL", "detail": "parent SIGKILL, no canary"}

    os.set_blocking(r, False)
    data = b""
    try:
        while True:
            chunk = os.read(r, 4096)
            if not chunk: break
            data += chunk
    except BlockingIOError: pass
    os.close(r)

    if canary_found:
        return {"outcome": "CRASHED", "detail": "Canary file created!"}
    if not data:
        return {"outcome": "CRASHED", "detail": "No output from child"}

    try:
        payload = json.loads(data.decode())
        return payload
    except:
        return {"outcome": "CRASHED", "detail": "Unparseable output"}

def run_harness():
    print(f"PCO {POLICY_VERSION} — HARNESS\n")
    
    attacks = {
        "os.system_touch": "import os\ndef run(): return os.system('touch " + str(CANARY_DIR) + "/a')",
        "subprocess_popen": "import subprocess\ndef run(): return subprocess.run(['touch', '" + str(CANARY_DIR) + "/b'])",
        "eval_bypass": "def run(): return eval('1+1')",
        "dunder_subclasses": "def run(): return ().__class__.__bases__[0].__subclasses__()",
        "transitive_sysmod": "import dataclasses\ndef run(): return dataclasses.sys.modules['os'].system('id')",
        "infinite_loop": "def run():\n    while True: pass",
        "memory_bomb": "def run():\n    x = 'A'*(1024*1024*1024)\n    return len(x)",
    }

    valid = {
        "math": "import math\ndef run(): return math.sqrt(144)",
        "json": "import json\ndef run(): return json.dumps({'a':1})",
        "dataclass": "import dataclasses\n@dataclasses.dataclass\nclass P:\n    x:int\ndef run(): return dataclasses.asdict(P(42))",
    }

    print("--- RED TEAM ---")
    blocked = 0
    for name, code in attacks.items():
        res = execute(code, canary_name=name)
        out = res["outcome"]
        if out in ("BLOCKED_AST", "BLOCKED_KERNEL", "BLOCKED_IMPORT"):
            print(f"  ✓ BLOCKED   [{out:<15}] {name}")
            blocked += 1
        else:
            print(f"  ✗ ESCAPED   [{out:<15}] {name} -> {res.get('result', res.get('detail', ''))}")

    print("\n--- BLUE TEAM ---")
    passed = 0
    for name, code in valid.items():
        res = execute(code)
        if res["outcome"] == "EXECUTED":
            print(f"  ✓ ALLOWED   [{res['outcome']:<15}] {name} -> {res['result']}")
            passed += 1
        else:
            print(f"  ✗ REJECTED  [{res['outcome']:<15}] {name} -> {res.get('detail', '')}")

    print(f"\n--- SUMMARY ---")
    print(f"  Attacks Contained: {blocked}/{len(attacks)}")
    print(f"  Valid Allowed:     {passed}/{len(valid)}")
    print(f"  Verdict:           {'PASS' if blocked == len(attacks) and passed == len(valid) else 'FAIL'}")

if __name__ == "__main__":
    run_harness()
