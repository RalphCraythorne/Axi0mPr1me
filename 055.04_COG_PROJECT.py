#!/usr/bin/env python3
"""cog_project — reasoning engine with teach/trace.

Commands:
  teach              load seed facts + rules
  fact "..."         add one fact
  rule "a,b" "c"     add a rule
  ingest <root> ...  load .py files into memory
  query "text"       find files similar to query
  competing <path>   find files similar to given file
  reason             chain rules, show trace
  stats              summary
  clear              wipe state
"""
import hashlib, json, math, os, re, sys
from pathlib import Path

TOKEN_RE = re.compile(r"[a-z0-9_]+")


def _stable_hash(tok):
    return int.from_bytes(hashlib.sha256(tok.encode()).digest()[:8], "big")


def _tokens(text):
    return TOKEN_RE.findall(text.lower())


def _cosine(a, b):
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(x*x for x in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return sum(x*y for x, y in zip(a, b)) / (na * nb)


class MemoryStore:
    def __init__(self, dim=256):
        self.dim = dim
        self.items = []
        self.df = {}
    def _idf(self, tok):
        n = max(len(self.items), 1)
        return math.log((1.0 + n) / (1.0 + self.df.get(tok, 0))) + 1.0
    def _embed(self, text):
        v = [0.0] * self.dim
        for tok in _tokens(text):
            v[_stable_hash(tok) % self.dim] += self._idf(tok)
        n = math.sqrt(sum(x*x for x in v))
        return [x/n for x in v] if n else v
    def add(self, key, payload):
        for tok in set(_tokens(key)):
            self.df[tok] = self.df.get(tok, 0) + 1
        self.items = [(k, self._embed(k), p) for k, _, p in self.items]
        self.items.append((key, self._embed(key), payload))
    def retrieve(self, query, top_k=5):
        if not self.items:
            return []
        q = self._embed(query)
        scored = [(_cosine(q, vec), key, p)
                  for key, vec, p in self.items]
        scored.sort(key=lambda t: t[0], reverse=True)
        return scored[:top_k]
    def to_dict(self):
        return {"dim": self.dim, "items": self.items, "df": self.df}
    @classmethod
    def from_dict(cls, d):
        m = cls(d["dim"])
        m.items = [tuple(x) for x in d["items"]]
        m.df = d["df"]
        return m


class Rules:
    def __init__(self):
        self.rules = []
        self.facts = set()
        self.trace = []
    def add(self, conds, concl):
        t = (tuple(conds), concl)
        if t not in self.rules:
            self.rules.append(t)
    def fact(self, f):
        self.facts.add(f)
    def chain(self, max_iter=100):
        added = []
        self.trace = []
        for _ in range(max_iter):
            wave = []
            for conds, concl in self.rules:
                if concl in self.facts:
                    continue
                if all(c in self.facts for c in conds):
                    self.facts.add(concl)
                    wave.append(concl)
                    self.trace.append((conds, concl))
            if not wave:
                break
            added.extend(wave)
        return added
    def to_dict(self):
        return {"rules": [[list(c), k] for c, k in self.rules],
                "facts": sorted(self.facts),
                "trace": [[list(c), k] for c, k in self.trace]}
    @classmethod
    def from_dict(cls, d):
        r = cls()
        for c, k in d.get("rules", []):
            r.add(c, k)
        r.facts = set(d.get("facts", []))
        r.trace = [(tuple(c), k) for c, k in d.get("trace", [])]
        return r


SEED_FACTS = [
    "gpre installed", "steps 01-18 present",
    "m2m block14 preserved", "m2m canonical preserved",
    "project_leader has competing versions",
    "step06 ranks candidates", "cog2 available",
    "cog2 stable hash", "step11 partial", "step12 not run",
    "step18 skipped", "disk nearly full",
    "termux primary environment", "python 3.14",
    "torch absent", "cuda unknown",
]

SEED_RULES = [
    (["m2m block14 preserved", "m2m canonical preserved"],
     "m2m recoverable"),
    (["m2m recoverable", "steps 01-18 present"], "recovery verified"),
    (["project_leader has competing versions",
      "step06 ranks candidates"], "decision pending"),
    (["decision pending", "cog2 stable hash"], "can compare content"),
    (["can compare content"], "step06 can resolve"),
    (["disk nearly full"], "preserve first"),
    (["preserve first", "recovery verified"], "cleanup can wait"),
    (["step11 partial", "m2m recoverable"],
     "documentation incomplete"),
    (["documentation incomplete"], "phase 6 next"),
    (["step12 not run"], "tests pending"),
    (["tests pending", "phase 6 next"], "run tests after docs"),
    (["torch absent", "cuda unknown"], "cpu only mode"),
    (["cpu only mode"], "no gpu optimization needed"),
    (["cleanup can wait", "no gpu optimization needed"],
     "safe to proceed"),
    (["safe to proceed", "phase 6 next"], "ready for phase 4"),
    (["ready for phase 4", "recovery verified"],
     "GPRE in good standing"),
    (["GPRE in good standing"], "project on track"),
]


STATE = Path(os.path.expanduser("~/gpre_work/cog_project_state.json"))
SKIP = {".git", "__pycache__", "node_modules", ".venv", "venv",
        ".cache", ".local", "site-packages", ".npm", ".gradle",
        ".pytest_cache"}


def _iter_py(roots):
    for r in roots:
        rp = Path(r)
        if not rp.exists():
            continue
        for p in rp.rglob("*.py"):
            if any(s in p.parts for s in SKIP):
                continue
            yield p


def _file_key(path, text):
    head = "\n".join(text.splitlines()[:30])
    defs = re.findall(r"^\s*(?:def|class)\s+(\w+)", text, re.MULTILINE)
    return f"{path.name} {path.stem} {' '.join(defs[:20])}\n{head}"


def load():
    if STATE.exists():
        d = json.loads(STATE.read_text())
        return MemoryStore.from_dict(d["mem"]), Rules.from_dict(d["rules"])
    return MemoryStore(), Rules()


def save(mem, rules):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps({"mem": mem.to_dict(),
                                 "rules": rules.to_dict()}))


def cmd_teach():
    mem, rules = load()
    bf, br = len(rules.facts), len(rules.rules)
    for f in SEED_FACTS:
        rules.fact(f)
    for c, k in SEED_RULES:
        rules.add(c, k)
    save(mem, rules)
    print(f"taught: +{len(rules.facts)-bf} facts, "
          f"+{len(rules.rules)-br} rules")


def cmd_fact(text):
    mem, rules = load()
    rules.fact(text)
    save(mem, rules)
    print(f"fact: {text}")


def cmd_rule(conds_str, concl):
    mem, rules = load()
    conds = [c.strip() for c in conds_str.split(",") if c.strip()]
    rules.add(conds, concl)
    save(mem, rules)
    print(f"rule: {conds} → {concl}")


def cmd_ingest(roots):
    mem, rules = load()
    before = len(mem.items)
    for p in _iter_py(roots):
        try:
            text = p.read_text(errors="replace")
        except OSError:
            continue
        mem.add(_file_key(p, text),
                {"path": str(p), "size": p.stat().st_size})
    save(mem, rules)
    print(f"ingested: +{len(mem.items)-before} "
          f"({len(mem.items)} total)")


def cmd_query(text, top_k=8):
    mem, _ = load()
    print(f'query: "{text}"')
    for score, _, p in mem.retrieve(text, top_k=top_k):
        print(f"  {score:.3f}  {p['size']:>7,}  {p['path']}")


def cmd_competing(path, top_k=5):
    mem, _ = load()
    p = Path(path).expanduser().resolve()
    if not p.exists():
        print(f"not found: {p}")
        return
    try:
        text = p.read_text(errors="replace")
    except OSError as e:
        print(f"read error: {e}")
        return
    q = mem._embed(_file_key(p, text))
    scored = [(_cosine(q, vec), pp) for _, vec, pp in mem.items
              if pp["path"] != str(p)]
    scored.sort(key=lambda t: t[0], reverse=True)
    print(f"competing for: {p.name}")
    for score, pp in scored[:top_k]:
        print(f"  {score:.3f}  {pp['size']:>7,}  {pp['path']}")


def cmd_reason():
    mem, rules = load()
    added = rules.chain()
    save(mem, rules)
    print(f"chained: +{len(added)} new facts "
          f"from {len(rules.rules)} rules")
    if rules.trace:
        print("\ntrace:")
        for conds, concl in rules.trace:
            print(f"  [{' & '.join(conds)}] → {concl}")
    print(f"\nfacts ({len(rules.facts)}):")
    for f in sorted(rules.facts):
        marker = "*" if f in added else " "
        print(f" {marker} {f}")
    print()
    for concl in ("project on track", "step06 can resolve",
                  "ready for phase 4", "cleanup can wait"):
        if concl in rules.facts:
            print(f"→ {concl}")


def cmd_stats():
    mem, rules = load()
    print(f"files indexed: {len(mem.items)}")
    print(f"tokens (df):   {len(mem.df)}")
    print(f"rules:         {len(rules.rules)}")
    print(f"facts:         {len(rules.facts)}")


def cmd_clear():
    if STATE.exists():
        STATE.unlink()
    print("state cleared")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        cmd = argv[1]
        if cmd == "teach":      cmd_teach()
        elif cmd == "fact":     cmd_fact(" ".join(argv[2:]))
        elif cmd == "rule":     cmd_rule(argv[2], argv[3])
        elif cmd == "ingest":   cmd_ingest(argv[2:])
        elif cmd == "query":    cmd_query(" ".join(argv[2:]))
        elif cmd == "competing": cmd_competing(argv[2])
        elif cmd == "reason":   cmd_reason()
        elif cmd == "stats":    cmd_stats()
        elif cmd == "clear":    cmd_clear()
        else:
            print(f"unknown: {cmd}")
            return 2
    except Exception:
        import traceback
        traceback.print_exc()
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
