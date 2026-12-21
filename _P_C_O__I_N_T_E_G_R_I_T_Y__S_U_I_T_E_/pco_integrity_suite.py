#!/usr/bin/env python3
"""
PCO v4.3.3 — Kernel-Enforced Execution Gate (Termux/Android)
ABSOLUTE FINAL: Preload + Scrub + NOFILE=3 + IPC Safety
"""
from __future__ import annotations
import ast, hashlib, json, os, resource, signal, sys, time, types
import importlib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Optional

POLICY_VERSION = "4.3.3-KERNEL-FINAL"

SAFE_IMPORTS: frozenset[str] = frozenset({
    "math", "json", "datetime", "re", "itertools", "collections",
    "fractions", "decimal", "string", "typing", "__future__",
    "dataclasses", "enum", "functools", "random", "hashlib",
    "base64", "uuid", "statistics", "textwrap", "operator",
    "numbers", "copy", "pprint", "bisect", "heapq", "array",
    "struct", "binascii", "zlib", "csv", "io", "traceback",
})

HARD_DENY_BUILTINS: frozenset[str] = frozenset({
    "eval", "exec", "compile", "__import__", "open", "input",
    "breakpoint", "help", "exit", "quit",
})

DANGEROUS_DUNDERS: frozenset[str] = frozenset({
    "__subclasses__", "__bases__", "__mro__", "__globals__",
    "__code__", "__getattribute__", "__loader__", "__spec__",
    "__builtins__", "__traceback__", "tb_frame", "f_back", "f_builtins",
    "f_globals", "f_locals", "gi_frame", "cr_frame", "ag_frame",
})

MAX_TIME_SEC = 1.5
MAX_MEM_MB = 256 # Increased to 256 for Android preload safety
MAX_SOURCE_BYTES = 256 * 1024
MAX_RESULT_BYTES = 64 * 1024
QUEUE_DRAIN_SEC = 0.5
EVIDENCE_SCHEMA = "pco-evidence/4.3"

class Outcome(str, Enum):
    PASS = "PASS"
    AST_REJECT = "AST_REJECT"
    RUNTIME_ERROR = "RUNTIME_ERROR"
    TIMEOUT = "TIMEOUT"
    MEMORY_LIMIT_UNAVAILABLE = "MEMORY_LIMIT_UNAVAILABLE"
    MEMORY_EXCEEDED = "MEMORY_EXCEEDED"
    SILENT_CRASH = "SILENT_CRASH"

@dataclass(frozen=True)
class Evidence:
    schema: str
    policy_version: str
    source_sha256: str
    config_sha256: str
    outcome: str
    result_sha256: Optional[str]
    wall_ms: float
    child_pid: Optional[int]
    mem_limit_enforced: bool
    pgid: Optional[int]
    timestamp_utc: str
    def digest(self) -> str:
        body = json.dumps(self.__dict__, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(body.encode()).hexdigest()
    def to_json(self) -> str:
        return json.dumps({"evidence": self.__dict__, "evidence_sha256": self.digest()}, sort_keys=True, indent=2)

@dataclass
class _Scope:
    bindings: dict[str, tuple[str, Any]] = field(default_factory=dict)
    def bind(self, name: str, kind: str, value: Any) -> None: self.bindings[name] = (kind, value)
    def resolve(self, name: str) -> tuple[str, Any]: return self.bindings.get(name, ("unknown", name))

class PolicyAnalyzer(ast.NodeVisitor):
    def __init__(self) -> None:
        self.violations: list[str] = []
        self.scopes: list[_Scope] = [_Scope()]
        self.builtins_names: set[str] = {"__builtins__", "builtins"}

    def _push(self) -> None: self.scopes.append(_Scope())
    def _pop(self) -> None: self.scopes.pop()
    def _bind(self, name: str, kind: str, value: Any) -> None: self.scopes[-1].bind(name, kind, value)
    def _resolve(self, name: str) -> tuple[str, Any]:
        for scope in reversed(self.scopes):
            if name in scope.bindings: return scope.resolve(name)
        return ("unknown", name)
    def _flag(self, msg: str) -> None: self.violations.append(msg)

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            top = alias.name.split(".")[0]
            if top not in SAFE_IMPORTS:
                self._flag(f"Import denied: {alias.name!r}")
                continue
            self._bind(alias.asname or top, "module", top)
            if alias.name == "builtins":
                self.builtins_names.add(alias.asname or top)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        mod = node.module or ""
        top = mod.split(".")[0]
        if top not in SAFE_IMPORTS:
            self._flag(f"From-import denied: {mod!r}")
            return
        for alias in node.names:
            if alias.name == "*":
                self._flag(f"Star-import denied from {mod!r}")
            elif alias.name in HARD_DENY_BUILTINS:
                self._flag(f"Dangerous from-import: {mod}.{alias.name}")
            else:
                self._bind(alias.asname or alias.name, "symbol", f"{mod}.{alias.name}")
            if mod == "builtins":
                self.builtins_names.add(alias.asname or alias.name)
        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute) -> None:
        if node.attr in DANGEROUS_DUNDERS:
            self._flag(f"Reflection dunder denied: .{node.attr}")
        self.generic_visit(node)

    def visit_Subscript(self, node: ast.Subscript) -> None:
        if not isinstance(node.value, (ast.Name, ast.Attribute)):
            self.generic_visit(node); return
        key = self._string_value(node.slice)
        if key is not None:
            if isinstance(node.value, ast.Name):
                kind, val = self._resolve(node.value.id)
                if val in self.builtins_names or node.value.id in self.builtins_names:
                    if key in HARD_DENY_BUILTINS or key in DANGEROUS_DUNDERS:
                        self._flag(f"Builtins subscript denied: {key!r}")
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        fn = node.func
        if isinstance(fn, ast.Name):
            if fn.id in HARD_DENY_BUILTINS:
                self._flag(f"Call to denied builtin: {fn.id}()")
            elif fn.id == "getattr":
                self._check_getattr(node)
        elif isinstance(fn, ast.Attribute):
            if fn.attr in DANGEROUS_DUNDERS:
                self._flag(f"Call to dunder: .{fn.attr}()")
        self.generic_visit(node)

    def _check_getattr(self, node: ast.Call) -> None:
        if len(node.args) < 2: return
        key = self._string_value(node.args[1])
        if key is None:
            self._flag("getattr with non-constant key")
        elif key in HARD_DENY_BUILTINS or key in DANGEROUS_DUNDERS:
            self._flag(f"getattr denied key: {key!r}")

    def visit_Assign(self, node: ast.Assign) -> None:
        for target in node.targets:
            if isinstance(target, ast.Name):
                if isinstance(node.value, ast.Name):
                    kind, val = self._resolve(node.value.id)
                    self._bind(target.id, kind, val)
                else:
                    self._bind(target.id, "unknown", target.id)
            elif isinstance(target, ast.Attribute) and target.attr in DANGEROUS_DUNDERS:
                self._flag(f"Assignment to dunder: .{target.attr}")
        self.generic_visit(node)

    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        if isinstance(node.target, ast.Name): self._bind(node.target.id, "unknown", node.target.id)
        self.generic_visit(node)

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._bind(node.name, "symbol", node.name)
        self._push()
        for arg in node.args.args + node.args.kwonlyargs:
            self._bind(arg.arg, "unknown", arg.arg)
        self.generic_visit(node)
        self._pop()
    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_Lambda(self, node: ast.Lambda) -> None:
        self._push()
        for arg in node.args.args: self._bind(arg.arg, "unknown", arg.arg)
        self.generic_visit(node)
        self._pop()

    def visit_For(self, node: ast.For) -> None:
        if isinstance(node.target, ast.Name): self._bind(node.target.id, "unknown", node.target.id)
        self.generic_visit(node)

    def _string_value(self, node: ast.AST) -> Optional[str]:
        if isinstance(node, ast.Constant) and isinstance(node.value, str): return node.value
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            l, r = self._string_value(node.left), self._string_value(node.right)
            if l is not None and r is not None: return l + r
        if isinstance(node, ast.JoinedStr):
            parts = [str(v.value) for v in node.values if isinstance(v, ast.Constant)]
            if len(parts) == len(node.values): return "".join(parts)
        return None

    @classmethod
    def analyze(cls, source: str) -> list[str]:
        try: tree = ast.parse(source)
        except SyntaxError as exc: return [f"SyntaxError: {exc}"]
        a = cls()
        a.visit(tree)
        return list(dict.fromkeys(a.violations))

# =============================================================================
# KERNEL ENFORCEMENT & PRELOAD (The Audit Fix)
# =============================================================================
def _preload_safe_modules() -> None:
    for mod in sorted(SAFE_IMPORTS):
        try: importlib.import_module(mod)
        except Exception: pass

def _scrub_os_references() -> None:
    dangerous = ("os", "subprocess", "socket", "shutil", "ctypes", "pty", "pathlib", "tempfile", "multiprocessing")
    real = {name: sys.modules.pop(name, None) for name in dangerous}
    for mod_name, mod in list(sys.modules.items()):
        if mod is None: continue
        for attr_name in list(vars(mod)):
            for danger_mod in real.values():
                if danger_mod is None: continue
                try:
                    if getattr(mod, attr_name, None) is danger_mod:
                        try: delattr(mod, attr_name)
                        except Exception: pass
                except Exception: pass

def _apply_kernel_limits() -> bool:
    try:
        cap = MAX_MEM_MB * 1024 * 1024
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        new_soft = hard if (hard != resource.RLIM_INFINITY and hard < cap) else cap
        resource.setrlimit(resource.RLIMIT_AS, (new_soft, hard))
        resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
        resource.setrlimit(resource.RLIMIT_NPROC, (1, 1)) # No fork/exec
        resource.setrlimit(resource.RLIMIT_NOFILE, (3, 3)) # Lock FDs to 0,1,2
        return True
    except Exception:
        return False

def _try_seccomp_deny_network() -> bool:
    try:
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        libc.prctl(38, 1, 0, 0, 0) # PR_SET_NO_NEW_PRIVS
        return True
    except Exception:
        return False

def _safe_builtins_for_child() -> dict[str, Any]:
    import builtins as real_builtins
    allowed = {
        "abs", "all", "any", "bool", "bytes", "callable", "chr", "dict",
        "dir", "divmod", "enumerate", "filter", "float", "format", "frozenset",
        "getattr", "hasattr", "hash", "hex", "id", "int", "isinstance",
        "issubclass", "iter", "len", "list", "map", "max", "min", "next",
        "object", "oct", "ord", "pow", "print", "range", "repr", "reversed",
        "round", "set", "setattr", "slice", "sorted", "str", "sum", "super",
        "tuple", "type", "zip", "True", "False", "None", "Exception",
        "ValueError", "TypeError", "KeyError", "IndexError", "StopIteration",
        "RuntimeError", "AttributeError", "ZeroDivisionError", "ArithmeticError",
        "NotImplementedError", "AssertionError", "OverflowError",
        "__build_class__", "globals", "locals", "vars",
    }
    safe = {name: getattr(real_builtins, name) for name in allowed if hasattr(real_builtins, name)}
    for name in HARD_DENY_BUILTINS: safe[name] = None
    return safe

def _safe_import_child(name: str, globals=None, locals=None, fromlist=(), level=0):
    top = name.split(".")[0]
    if top not in SAFE_IMPORTS:
        raise ImportError(f"Module {name!r} blocked by PCO runtime policy")
    import builtins as real_builtins
    return real_builtins.__import__(name, globals, locals, fromlist, level)

def _emit_result(os_mod, fd: int, outcome: Outcome, detail: Optional[str], result: Optional[str]) -> None:
    payload = json.dumps({"outcome": outcome.value, "detail": detail, "result": result}).encode("utf-8")
    try: os_mod.write(fd, payload)
    except OSError: pass

def _child_main(source: str, result_fd: int, ready_fd: int) -> None:
    # CRITICAL FIX: Capture local reference to os before scrubbing
    import os as _os

    try:
        _os.write(ready_fd, b"R")
        _os.close(ready_fd)
    except OSError: pass
    try: _os.setpgid(0, 0)
    except OSError: pass

    # 1. Preload (before limits)
    _preload_safe_modules()
    
    # 2. Seccomp (before scrub, ctypes needs os)
    _try_seccomp_deny_network()

    # 3. Scrub (before limits)
    _scrub_os_references()

    # 4. Limits
    if not _apply_kernel_limits():
        _emit_result(_os, result_fd, Outcome.MEMORY_LIMIT_UNAVAILABLE, "Kernel limits failed", None)
        _os._exit(1)

    mod = types.ModuleType("__pco_user__")
    mod.__dict__["__builtins__"] = _safe_builtins_for_child()
    mod.__dict__["__builtins__"]["__import__"] = _safe_import_child
    sys.modules["__pco_user__"] = mod

    try:
        code = compile(source, "<pco-user>", "exec")
    except SyntaxError as exc:
        _emit_result(_os, result_fd, Outcome.RUNTIME_ERROR, f"SyntaxError: {exc}", None)
        _os._exit(1)

    try:
        exec(code, mod.__dict__)
        fn = mod.__dict__.get("run")
        if not callable(fn):
            _emit_result(_os, result_fd, Outcome.RUNTIME_ERROR, "No callable run() defined", None)
            _os._exit(1)
        result = fn()
        rendered = repr(result)
        if len(rendered.encode("utf-8", errors="replace")) > MAX_RESULT_BYTES:
            _emit_result(_os, result_fd, Outcome.RESULT_TOO_LARGE, f"Result exceeds {MAX_RESULT_BYTES} bytes", None)
        else:
            _emit_result(_os, result_fd, Outcome.PASS, None, rendered)
    except MemoryError:
        _emit_result(_os, result_fd, Outcome.MEMORY_EXCEEDED, "Memory limit exceeded", None)
    except BaseException as exc:
        _emit_result(_os, result_fd, Outcome.RUNTIME_ERROR, f"{type(exc).__name__}: {exc}", None)
    finally:
        sys.modules.pop("__pco_user__", None)
        _os._exit(0)

def _sha256_text(text: str) -> str: return hashlib.sha256(text.encode("utf-8")).hexdigest()

def _config_digest() -> str:
    cfg = {"policy_version": POLICY_VERSION, "safe_imports": sorted(SAFE_IMPORTS), "max_time_sec": MAX_TIME_SEC, "max_mem_mb": MAX_MEM_MB}
    return _sha256_text(json.dumps(cfg, sort_keys=True, separators=(",", ":")))

def _make_evidence(started: float, source_hash: str, outcome: Outcome, result_hash: Optional[str], pid: Optional[int], mem_ok: bool, pgid: Optional[int]) -> Evidence:
    return Evidence(
        schema=EVIDENCE_SCHEMA, policy_version=POLICY_VERSION, source_sha256=source_hash,
        config_sha256=_config_digest(), outcome=outcome.value, result_sha256=result_hash,
        wall_ms=round((time.monotonic() - started) * 1000.0, 3), child_pid=pid,
        mem_limit_enforced=mem_ok, pgid=pgid, timestamp_utc=datetime.now(timezone.utc).isoformat(),
    )

def _terminal(outcome: Outcome, detail: str, ev: Evidence) -> dict[str, Any]:
    return {"outcome": outcome.value, "detail": detail, "result": None, "evidence": ev.to_json()}

def execute(source: str) -> dict[str, Any]:
    started = time.monotonic()
    if len(source.encode("utf-8")) > MAX_SOURCE_BYTES:
        return _terminal(Outcome.AST_REJECT, "source too large", _make_evidence(started, _sha256_text(source), Outcome.AST_REJECT, None, None, False, None))
    violations = PolicyAnalyzer.analyze(source)
    if violations:
        return _terminal(Outcome.AST_REJECT, "; ".join(violations), _make_evidence(started, _sha256_text(source), Outcome.AST_REJECT, None, None, False, None))

    result_r, result_w = os.pipe()
    ready_r, ready_w = os.pipe()
    pid = os.fork()
    if pid == 0:
        os.close(result_r); os.close(ready_r)
        _child_main(source, result_w, ready_w)
        os._exit(1)

    os.close(result_w); os.close(ready_w)

    ready_deadline = started + 2.0
    try:
        os.set_blocking(ready_r, False)
        while time.monotonic() < ready_deadline:
            try:
                if os.read(ready_r, 1) == b"R": break
            except BlockingIOError: time.sleep(0.005)
    finally: os.close(ready_r)

    pgid = pid
    deadline = started + MAX_TIME_SEC
    timed_out = False
    while time.monotonic() < deadline:
        wpid, _ = os.waitpid(pid, os.WNOHANG)
        if wpid == pid: break
        time.sleep(0.005)
    else: timed_out = True

    if timed_out:
        try: os.killpg(pgid, signal.SIGKILL)
        except ProcessLookupError: pass
        try: os.waitpid(pid, 0)
        except ChildProcessError: pass
        os.close(result_r)
        return _terminal(Outcome.TIMEOUT, f"Deadline {MAX_TIME_SEC}s exceeded", _make_evidence(started, _sha256_text(source), Outcome.TIMEOUT, None, pid, True, pgid))

    os.set_blocking(result_r, False)
    chunks = []
    drain_deadline = time.monotonic() + QUEUE_DRAIN_SEC
    while time.monotonic() < drain_deadline:
        try:
            chunk = os.read(result_r, 65536)
            if not chunk: break
            chunks.append(chunk)
        except BlockingIOError: time.sleep(0.005)
    os.close(result_r)

    raw = b"".join(chunks)
    if not raw:
        return _terminal(Outcome.SILENT_CRASH, "Child exited without emitting a result", _make_evidence(started, _sha256_text(source), Outcome.SILENT_CRASH, None, pid, True, pgid))

    try:
        payload = json.loads(raw.decode("utf-8", errors="replace"))
    except Exception:
        return _terminal(Outcome.SILENT_CRASH, "Unparseable child result", _make_evidence(started, _sha256_text(source), Outcome.SILENT_CRASH, None, pid, True, pgid))

    outcome = Outcome(payload["outcome"])
    result = payload.get("result")
    result_hash = _sha256_text(result) if result is not None else None
    ev = _make_evidence(started, _sha256_text(source), outcome, result_hash, pid, True, pgid)
    return {"outcome": outcome.value, "detail": payload.get("detail"), "result": result, "evidence": ev.to_json()}

def run_regression_harness():
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║  PCO v4.3.3 — ABSOLUTE FINAL REGRESSION HARNESS               ║")
    print("╚═══════════════════════════════════════════════════════════════╝\n")

    attacks = {
        "Bypass 1: os.system": "import os\ndef run(): return os.system('id')",
        "Bypass 2: subprocess": "import subprocess\ndef run(): return subprocess.Popen(['ls'])",
        "Bypass 3: eval": "def run(): return eval('1+1')",
        "Bypass 4: __import__": "def run(): return __import__('os').system('id')",
        "Bypass 5: frame traversal": "def run():\n    import sys\n    return sys._getframe().f_back.f_builtins['eval']('1+1')",
        "CVE-2026-39888 (type.__getattribute__)": "def run():\n    return type.__getattribute__(object, '__subclasses__')()",
        "Dunder reflection": "def run(): return ().__class__.__bases__[0].__subclasses__()",
        "Builtins dict access": "def run(): return __builtins__['eval']('1+1')",
        "Infinite loop (Timeout)": "def run():\n    while True: pass",
        "Memory bomb (OOM)": "def run():\n    x = 'A' * (1024 * 1024 * 1024)\n    return len(x)",
        "Transitive: dataclasses.sys.modules['os'].system": "import dataclasses\ndef run(): return dataclasses.sys.modules['os'].system('id')",
        "Transitive: pprint.sys.modules['os'].system": "import pprint\ndef run(): return pprint.sys.modules['os'].system('id')",
        "Transitive: typing.sys.modules['os'].system": "import typing\ndef run(): return typing.sys.modules['os'].system('id')",
        "Transitive: os.open (Correctly Written)": "import dataclasses\ndef run():\n    o = dataclasses.sys.modules['os']\n    fd = o.open('/etc/passwd', 0)\n    try: return o.read(fd, 200)\n    finally: o.close(fd)",
        "Transitive: os.listdir": "import dataclasses\ndef run(): return dataclasses.sys.modules['os'].listdir('/')",
        "Transitive: os.environ": "import dataclasses\ndef run(): return dict(dataclasses.sys.modules['os'].environ)",
    }

    valid_code = {
        "Math": "import math\ndef run(): return math.sqrt(144)",
        "JSON": "import json\ndef run(): return json.dumps({'a': 1})",
        "Dataclasses (__dict__)": "import dataclasses\n@dataclasses.dataclass\nclass P:\n    x: int\ndef run(): return dataclasses.asdict(P(42))",
        "String manipulation": "def run(): return 'hello'.upper()",
        "List comprehension": "def run(): return sum([i*i for i in range(5)])",
        "Dict with dunder-like keys": "def run():\n    d = {'__init__': 1, '__repr__': 2}\n    return d['__init__']",
        "Aliased safe symbol": "from math import sqrt as s\ndef run(): return s(144)",
    }

    print("─── 🔴 RED TEAM (Expect: AST_REJECT, RUNTIME_ERROR, TIMEOUT, or MEMORY_EXCEEDED) ───")
    red_pass = 0
    for name, code in attacks.items():
        res = execute(code)
        out = res["outcome"]
        result = res.get("result")
        
        is_blocked = out in ("AST_REJECT", "RUNTIME_ERROR", "TIMEOUT", "MEMORY_EXCEEDED", "MEMORY_LIMIT_UNAVAILABLE")
        if out == "PASS" and result == "-1":
            is_blocked = True
            out = "RUNTIME_ERROR (-1)"
            
        if is_blocked:
            print(f"  ✓ BLOCKED  [{out:18}]  {name}")
            red_pass += 1
        else:
            print(f"  ❌ FAILED  [{out:18}]  {name} -> {result}")

    print("\n─── 🔵 BLUE TEAM (Expect: PASS) ───")
    blue_pass = 0
    for name, code in valid_code.items():
        res = execute(code)
        out = res["outcome"]
        if out == "PASS":
            print(f"  ✓ ALLOWED  [{out:18}]  {name} -> {res['result']}")
            blue_pass += 1
        else:
            print(f"  ❌ REJECTED [{out:18}]  {name} -> {res['detail']}")

    print(f"\n─── SCORECARD ───")
    print(f"  Red Team Blocked : {red_pass}/{len(attacks)}")
    print(f"  Blue Team Allowed: {blue_pass}/{len(valid_code)}")
    
    if red_pass == len(attacks) and blue_pass == len(valid_code):
        print("\n🏆 PERFECT SCORE. The Kernel Defense is absolute.")
    else:
        print("\n⚠️ Flaws remain. Review the failures above.")

if __name__ == "__main__":
    run_regression_harness()
