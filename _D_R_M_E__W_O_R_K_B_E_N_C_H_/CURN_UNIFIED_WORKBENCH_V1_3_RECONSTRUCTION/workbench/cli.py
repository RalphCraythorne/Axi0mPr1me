from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from .governance import initialise, status, require_approval
from .catalog import inventory, ast_catalog
from .ledger import append_event, verify_ledger
from .contracts import create_contract
from .runners import run_contract
from .research import save_research_prompt
from .matrix import create_matrix, load_matrix
from .troubleshooter import hypotheses

DEFAULT_ROOT = Path.home() / "CURN_UNIFIED_WORKBENCH"

def _print(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False, default=str))

def build_parser():
    p = argparse.ArgumentParser(prog="0start1.py", description="CURN Unified Workbench V1.3 reconstruction")
    p.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="Workbench data root")
    sub = p.add_subparsers(dest="command")
    sub.add_parser("init", help="Create workbench directories and default governance policy")
    sub.add_parser("status", help="Show root and governance status")
    inv = sub.add_parser("inventory", help="Read-only file inventory")
    inv.add_argument("path", type=Path); inv.add_argument("--output", type=Path)
    astp = sub.add_parser("ast", help="Static Python AST catalog; does not import modules")
    astp.add_argument("path", type=Path); astp.add_argument("--output-jsonl", type=Path)
    ct = sub.add_parser("contract", help="Create a capability contract")
    ct.add_argument("--name", required=True); ct.add_argument("--description", required=True)
    ct.add_argument("--entrypoint", required=True); ct.add_argument("--expected", required=True)
    ct.add_argument("--output", type=Path, required=True)
    run = sub.add_parser("test-contract", help="Validate a contract; execution requires --execute")
    run.add_argument("contract", type=Path); run.add_argument("--project", type=Path, required=True)
    run.add_argument("--report", type=Path); run.add_argument("--execute", action="store_true")
    run.add_argument("--approve", action="store_true"); run.add_argument("--timeout", type=int, default=30)
    led = sub.add_parser("ledger"); led.add_argument("action", choices=["append", "verify"])
    led.add_argument("--type", default="USER_EVENT"); led.add_argument("--details", default="{}")
    prom = sub.add_parser("promote", help="Copy candidate to approved_build after explicit approval")
    prom.add_argument("candidate", type=Path); prom.add_argument("--approve", action="store_true")
    rp = sub.add_parser("research-prompt"); rp.add_argument("question"); rp.add_argument("--context", default="")
    tr = sub.add_parser("diagnose"); tr.add_argument("error")
    mx = sub.add_parser("matrix"); mx.add_argument("action", choices=["create", "show"])
    mx.add_argument("--file", type=Path, required=True); mx.add_argument("--json", default="[]")
    return p

def main(argv=None):
    args = build_parser().parse_args(argv)
    root = args.root.expanduser().resolve()
    try:
        if args.command == "init": _print(initialise(root))
        elif args.command == "status": _print(status(root))
        elif args.command == "inventory":
            result = inventory(args.path, args.output)
            _print({k:v for k,v in result.items() if k != "records"})
        elif args.command == "ast":
            result = ast_catalog(args.path, args.output_jsonl)
            _print({k:v for k,v in result.items() if k != "records"})
        elif args.command == "contract":
            _print(create_contract(args.output, args.name, args.description, args.entrypoint, args.expected))
        elif args.command == "test-contract":
            if args.execute: require_approval(args.approve, "candidate test execution")
            report = args.report or (root / "evaluations" / "contract-runs.jsonl")
            _print(run_contract(args.contract, args.project, report, args.timeout, args.execute))
        elif args.command == "ledger":
            if args.action == "verify": _print(verify_ledger(root))
            else: _print(append_event(root, args.type, json.loads(args.details)))
        elif args.command == "promote":
            require_approval(args.approve, "promotion")
            import shutil
            src = args.candidate.resolve()
            if not src.is_dir(): raise ValueError("candidate must be a directory")
            dest = root / "approved_build" / src.name
            if dest.exists(): raise FileExistsError(f"destination already exists: {dest}")
            shutil.copytree(src, dest, symlinks=False)
            _print({"status": "COPIED_TO_APPROVED_BUILD", "source": str(src), "destination": str(dest),
                    "warning": "Copy only; this command does not establish correctness or security."})
        elif args.command == "research-prompt":
            _print({"path": str(save_research_prompt(root, args.question, args.context))})
        elif args.command == "diagnose": _print(hypotheses(args.error))
        elif args.command == "matrix":
            if args.action == "create": _print(create_matrix(args.file, json.loads(args.json)))
            else: _print(load_matrix(args.file))
        else:
            return interactive(root)
        return 0
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2

def interactive(root: Path):
    initialise(root)
    menu = [
        ("1", "Initialise / show governance", lambda: _print(status(root))),
        ("2", "Inventory a directory", lambda: _interactive_inventory()),
        ("3", "Static Python AST catalogue", lambda: _interactive_ast()),
        ("4", "Verify evidence ledger", lambda: _print(verify_ledger(root))),
        ("5", "Append ledger event", lambda: _interactive_ledger(root)),
        ("6", "Create research prompt", lambda: _interactive_research(root)),
        ("7", "Diagnose error (hypotheses only)", lambda: _interactive_diagnose()),
        ("8", "Create decomposition matrix", lambda: _interactive_matrix()),
        ("0", "Exit", None)
    ]
    while True:
        print("\nCURN UNIFIED WORKBENCH V1.3 — RECONSTRUCTION")
        for n, label, _ in menu: print(f"{n}. {label}")
        choice = input("Select: ").strip()
        if choice == "0": return 0
        action = next((a for n, _, a in menu if n == choice), None)
        if action:
            try: action()
            except Exception as exc: print(f"ERROR: {type(exc).__name__}: {exc}")
        else: print("Invalid selection.")

def _interactive_inventory():
    p = Path(input("Directory to inventory: ").strip()).expanduser()
    r = inventory(p); _print({k:v for k,v in r.items() if k != "records"})
def _interactive_ast():
    p = Path(input("Directory containing Python files: ").strip()).expanduser()
    out = Path(input("JSONL output path (blank = no file): ").strip()).expanduser()
    r = ast_catalog(p, out if str(out) != "." else None)
    _print({k:v for k,v in r.items() if k != "records"})
def _interactive_ledger(root):
    kind = input("Event type: ").strip() or "USER_EVENT"
    detail = input("Details (JSON object): ").strip() or "{}"
    _print(append_event(root, kind, json.loads(detail)))
def _interactive_research(root):
    q = input("Research question: ").strip()
    c = input("Context (optional): ").strip()
    _print({"path": str(save_research_prompt(root, q, c))})
def _interactive_diagnose():
    _print(hypotheses(input("Paste error text: ")))
def _interactive_matrix():
    p = Path(input("Output JSON path: ").strip()).expanduser()
    raw = input('Items JSON (e.g. [{"id":"A","claim":"..."}]): ').strip() or "[]"
    _print(create_matrix(p, json.loads(raw)))
