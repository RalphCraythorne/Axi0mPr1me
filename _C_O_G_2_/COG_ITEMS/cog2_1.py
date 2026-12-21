#!/usr/bin/env python3
"""
COG — a single-file hybrid cognitive agent. Pure Python. No dependencies.

Subsystems:
  MLP     — multilayer perceptron with hand-rolled backprop + Adam
  NGRAM   — character-level stochastic sequence model
  RULES   — forward-chaining symbolic reasoner
  MEMORY  — vector store with cosine retrieval (SHA-256, IDF-weighted)
  AGENT   — perceive -> reason -> speak orchestration

Runs on Python 3.9+. Only stdlib. The self-test (cog.py test) exercises
every subsystem end-to-end; that self-test is the evidence, not this line.

Usage:
  python3 cog.py train            train MLP + NGRAM, save to ./cog_state.json
  python3 cog.py train --resume   continue training from existing state
  python3 cog.py ask "text"       single query through the agent
  python3 cog.py chat             interactive REPL
  python3 cog.py test             self-test, exit 0 on success
"""
from __future__ import annotations
import hashlib
import json
import math
import os
import random
import re
import sys
import tempfile
import time
from pathlib import Path

SCHEMA_VERSION = 1
TOKEN_RE = re.compile(r"[a-z0-9]+")

# ══════════════════════════════════════════════════════════════════════════
# 1. NUMERICAL UTILITIES
# ══════════════════════════════════════════════════════════════════════════
def relu(x):
    return x if x > 0.0 else 0.0

def relu_d(x):
    return 1.0 if x > 0.0 else 0.0

def softmax(v):
    m = max(v)
    e = [math.exp(x - m) for x in v]
    s = sum(e)
    return [x / s for x in e]

def cross_entropy(probs, target):
    return -math.log(max(probs[target], 1e-12))

def cosine(a, b):
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / (na * nb)

def _stable_hash(tok: str) -> int:
    """Deterministic token hash. Stable across processes (unlike hash())."""
    return int.from_bytes(hashlib.sha256(tok.encode()).digest()[:8], "big")

def _tokens(text: str) -> list[str]:
    """Simple word tokenizer: lowercase, keep [a-z0-9] runs."""
    return TOKEN_RE.findall(text.lower())

def _atomic_write(path: Path, content: str) -> None:
    """Write atomically: temp file in same dir + fsync + rename."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp_", suffix=".json")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

# ══════════════════════════════════════════════════════════════════════════
# 2. MLP — multilayer perceptron with backprop and Adam (state persisted)
# ══════════════════════════════════════════════════════════════════════════
class MLP:
    def __init__(self, sizes, lr=3e-3, seed=0):
        rng = random.Random(seed)
        self.sizes = list(sizes)
        self.W, self.b = [], []
        for i in range(len(sizes) - 1):
            fan_in = sizes[i]
            self.W.append([[rng.gauss(0.0, math.sqrt(2.0 / fan_in))
                            for _ in range(sizes[i + 1])]
                           for _ in range(fan_in)])
            self.b.append([0.0] * sizes[i + 1])
        self.lr = lr
        self.t = 0
        self.mW = [[[0.0] * len(W[0]) for _ in W] for W in self.W]
        self.vW = [[[0.0] * len(W[0]) for _ in W] for W in self.W]
        self.mb = [[0.0] * len(b) for b in self.b]
        self.vb = [[0.0] * len(b) for b in self.b]

    def __repr__(self):
        return f"MLP(sizes={self.sizes}, t={self.t}, lr={self.lr})"

    def forward(self, x):
        activations = [x]
        pres = []
        h = x
        L = len(self.W)
        for i in range(L):
            z = [sum(h[k] * self.W[i][k][j] for k in range(len(h))) + self.b[i][j]
                 for j in range(len(self.W[i][0]))]
            pres.append(z)
            h = [relu(v) for v in z] if i < L - 1 else z
            activations.append(h)
        return activations, pres

    def backward(self, x, y_idx):
        acts, pres = self.forward(x)
        probs = softmax(acts[-1])
        loss = cross_entropy(probs, y_idx)
        grad = probs[:]
        grad[y_idx] -= 1.0
        L = len(self.W)
        gW = [None] * L
        gb = [None] * L
        for i in reversed(range(L)):
            a_in = acts[i]
            z = pres[i]
            gz = grad if i == L - 1 else [grad[j] * relu_d(z[j])
                                          for j in range(len(z))]
            gW[i] = [[a_in[k] * gz[j] for j in range(len(gz))]
                     for k in range(len(a_in))]
            gb[i] = gz[:]
            if i > 0:
                grad = [sum(gz[j] * self.W[i][k][j] for j in range(len(gz)))
                        for k in range(len(a_in))]
        return loss, gW, gb

    def step(self, gW, gb, b1=0.9, b2=0.999, eps=1e-8):
        self.t += 1
        for i in range(len(self.W)):
            for k in range(len(self.W[i])):
                for j in range(len(self.W[i][k])):
                    g = gW[i][k][j]
                    self.mW[i][k][j] = b1 * self.mW[i][k][j] + (1 - b1) * g
                    self.vW[i][k][j] = b2 * self.vW[i][k][j] + (1 - b2) * g * g
                    mh = self.mW[i][k][j] / (1 - b1 ** self.t)
                    vh = self.vW[i][k][j] / (1 - b2 ** self.t)
                    self.W[i][k][j] -= self.lr * mh / (math.sqrt(vh) + eps)
            for j in range(len(self.b[i])):
                g = gb[i][j]
                self.mb[i][j] = b1 * self.mb[i][j] + (1 - b1) * g
                self.vb[i][j] = b2 * self.vb[i][j] + (1 - b2) * g * g
                mh = self.mb[i][j] / (1 - b1 ** self.t)
                vh = self.vb[i][j] / (1 - b2 ** self.t)
                self.b[i][j] -= self.lr * mh / (math.sqrt(vh) + eps)

    def train_epoch(self, X, y, rng=None):
        idx = list(range(len(X)))
        (rng or random).shuffle(idx)
        losses = []
        for i in idx:
            loss, gW, gb = self.backward(X[i], y[i])
            self.step(gW, gb)
            losses.append(loss)
        return sum(losses) / len(losses)

    def predict(self, x):
        acts, _ = self.forward(x)
        return softmax(acts[-1])

    def to_dict(self):
        return {
            "sizes": self.sizes, "W": self.W, "b": self.b, "lr": self.lr,
            "t": self.t, "mW": self.mW, "vW": self.vW,
            "mb": self.mb, "vb": self.vb,
        }

    @classmethod
    def from_dict(cls, d):
        m = cls(d["sizes"], lr=d["lr"])
        m.W, m.b = d["W"], d["b"]
        if "t" in d:
            m.t = d["t"]
            m.mW, m.vW = d["mW"], d["vW"]
            m.mb, m.vb = d["mb"], d["vb"]
        return m

# ══════════════════════════════════════════════════════════════════════════
# 3. NGRAM — character-level sequence model (with top-k sampling)
# ══════════════════════════════════════════════════════════════════════════
BOS, EOS = "\x02", "\x03"

class NgramModel:
    def __init__(self, order=3):
        self.order = order
        self.counts = {}

    def __repr__(self):
        return f"NgramModel(order={self.order}, contexts={len(self.counts)})"

    def train(self, text):
        s = BOS * (self.order - 1) + text + EOS
        for i in range(len(s) - self.order + 1):
            ctx = s[i:i + self.order - 1]
            nxt = s[i + self.order - 1]
            self.counts.setdefault(ctx, {})
            self.counts[ctx][nxt] = self.counts[ctx].get(nxt, 0) + 1

    def generate(self, seed=None, n=80, temp=1.0, top_k=0, rng=None):
        rng = rng or random
        temp = max(temp, 1e-6)
        if not self.counts:
            return ""
        ctx = seed[-self.order + 1:] if seed else BOS * (self.order - 1)
        if len(ctx) < self.order - 1:
            ctx = BOS * (self.order - 1 - len(ctx)) + ctx
        out = []
        for _ in range(n):
            d = self.counts.get(ctx)
            if not d:
                break
            items = sorted(d.items(), key=lambda kv: -kv[1])
            if top_k > 0:
                items = items[:top_k]
            keys = [k for k, _ in items]
            vals = [c ** (1.0 / temp) for _, c in items]
            if not all(math.isfinite(v) for v in vals):
                vals = [1.0 if c > 0 else 0.0 for _, c in items]
            total = sum(vals)
            if total == 0.0:
                break
            r = rng.random() * total
            acc = 0.0
            picked = keys[-1]
            for k, v in zip(keys, vals):
                acc += v
                if r <= acc:
                    picked = k
                    break
            if picked == EOS:
                break
            out.append(picked)
            ctx = (ctx + picked)[1:]
        return "".join(out)

    def to_dict(self):
        return {"order": self.order, "counts": self.counts}

    @classmethod
    def from_dict(cls, d):
        m = cls(d["order"])
        m.counts = d["counts"]
        return m

# ══════════════════════════════════════════════════════════════════════════
# 4. RULES — forward-chaining symbolic reasoner
# ══════════════════════════════════════════════════════════════════════════
class RuleEngine:
    def __init__(self):
        self.rules = []
        self.facts = set()

    def __repr__(self):
        return f"RuleEngine(rules={len(self.rules)}, facts={len(self.facts)})"

    def add_rule(self, conditions, conclusion):
        self.rules.append((tuple(conditions), conclusion))

    def assert_fact(self, fact):
        self.facts.add(fact)

    def forward_chain(self, max_iter=100):
        added = []
        for _ in range(max_iter):
            wave = []
            for conds, concl in self.rules:
                if concl in self.facts:
                    continue
                if all(c in self.facts for c in conds):
                    self.facts.add(concl)
                    wave.append(concl)
            if not wave:
                break
            added.extend(wave)
        return added

    def to_dict(self):
        return {"rules": [[list(c), k] for c, k in self.rules],
                "facts": list(self.facts)}

    @classmethod
    def from_dict(cls, d):
        e = cls()
        for conds, concl in d["rules"]:
            e.add_rule(conds, concl)
        e.facts = set(d["facts"])
        return e

# ══════════════════════════════════════════════════════════════════════════
# 5. MEMORY — vector store with cosine retrieval (SHA-256, IDF-weighted)
# ══════════════════════════════════════════════════════════════════════════
class MemoryStore:
    def __init__(self, dim=128):
        self.dim = dim
        self.items = []        # (key, vector, value)
        self.df = {}           # token -> document frequency

    def __repr__(self):
        return f"MemoryStore(dim={self.dim}, items={len(self.items)})"

    def _idf(self, tok):
        n = max(len(self.items), 1)
        return math.log((1.0 + n) / (1.0 + self.df.get(tok, 0))) + 1.0

    def _embed(self, text):
        v = [0.0] * self.dim
        toks = _tokens(text)
        for tok in toks:
            v[_stable_hash(tok) % self.dim] += self._idf(tok)
        n = math.sqrt(sum(x * x for x in v))
        return [x / n for x in v] if n else v

    def add(self, key, value):
        # Update df first so idf reflects this document.
        for tok in set(_tokens(key)):
            self.df[tok] = self.df.get(tok, 0) + 1
        # Re-embed existing items since idf shifted.
        self.items = [(k, self._embed(k), val) for k, _, val in self.items]
        self.items.append((key, self._embed(key), value))

    def retrieve(self, query, top_k=3):
        if not self.items:
            return []
        q = self._embed(query)
        scored = [(cosine(q, vec), key, value) for key, vec, value in self.items]
        scored.sort(key=lambda t: t[0], reverse=True)
        return scored[:top_k]

    def to_dict(self):
        return {"dim": self.dim, "items": self.items, "df": self.df}

    @classmethod
    def from_dict(cls, d):
        m = cls(d["dim"])
        m.items = [tuple(x) for x in d["items"]]
        m.df = d.get("df", {})
        return m# ══════════════════════════════════════════════════════════════════════════
# 6. FEATURIZATION for the character-class classifier
# ══════════════════════════════════════════════════════════════════════════
def classify_char(c):
    if c.islower():
        return 0
    if c.isdigit():
        return 1
    if c.isupper():
        return 2
    return 0

def featurize(s, width=5):
    s = (s + " " * width)[:width]
    v = []
    for ch in s:
        onehot = [0.0, 0.0, 0.0]
        onehot[classify_char(ch)] = 1.0
        v.extend(onehot)
    return v

CLASS_NAMES = ["lowercase-only", "digits-only", "uppercase-only"]

def make_training_set(n=400, seed=0):
    rng = random.Random(seed)
    X, y = [], []
    for _ in range(n):
        label = rng.randint(0, 2)
        if label == 0:
            s = "".join(rng.choice("abcdefghij") for _ in range(5))
        elif label == 1:
            s = "".join(rng.choice("0123456789") for _ in range(5))
        else:
            s = "".join(rng.choice("ABCDEFGHIJ") for _ in range(5))
        X.append(featurize(s))
        y.append(label)
    return X, y

# ══════════════════════════════════════════════════════════════════════════
# 7. AGENT — ties everything together
# ══════════════════════════════════════════════════════════════════════════
CORPUS = (
    "the agent reasons about the world. the agent remembers what it sees. "
    "the world is made of facts and rules. rules produce facts. facts are "
    "remembered by the agent. an agent that reasons is an agent that learns. "
    "learning is the accumulation of facts. the world responds to the agent. "
    "every query enters the memory. every answer leaves the memory. "
)

class Agent:
    def __init__(self):
        self.mlp = MLP([15, 16, 3])
        self.ngram = NgramModel(order=3)
        self.rules = RuleEngine()
        self.memory = MemoryStore(dim=128)
        self._bootstrap()

    def __repr__(self):
        return (f"Agent(mlp={self.mlp!r}, ngram={self.ngram!r}, "
                f"rules={self.rules!r}, memory={self.memory!r})")

    def _bootstrap(self):
        self.rules.add_rule(["user greets"], "reply greeting")
        self.rules.add_rule(["user asks_time"], "reply time")
        self.rules.add_rule(["user asks_name"], "reply name")
        self.rules.add_rule(["reply greeting"], "be polite")
        self.rules.add_rule(["reply name"], "be polite")
        self.rules.assert_fact("user greets")
        self.memory.add("greeting hello hi hey", "a friendly hello back")
        self.memory.add("time clock date when", "the current local time")
        self.memory.add("name identity who", "COG, a hybrid agent")

    def train(self, epochs=40, rng=None):
        rng = rng or random.Random(0)
        X, y = make_training_set()
        for ep in range(epochs):
            loss = self.mlp.train_epoch(X, y, rng=rng)
            if ep % 10 == 0 or ep == epochs - 1:
                print(f"  epoch {ep:3d}  loss {loss:.4f}")
        self.ngram.train(CORPUS)
        correct = 0
        for x, yi in zip(X, y):
            p = self.mlp.predict(x)
            if max(range(3), key=lambda i: p[i]) == yi:
                correct += 1
        return correct / len(X)

    def perceive(self, text):
        t = text.lower()
        if any(w in t for w in ("hello", "hi", "hey", "greet")):
            self.rules.assert_fact("user greets")
        if any(w in t for w in ("time", "clock", "date", "when")):
            self.rules.assert_fact("user asks_time")
        if any(w in t for w in ("name", "who", "identity")):
            self.rules.assert_fact("user asks_name")
        return t

    def reason(self):
        return self.rules.forward_chain()

    def speak(self, text):
        t = self.perceive(text)
        added = self.reason()
        retrieved = self.memory.retrieve(text, top_k=1)
        probs = self.mlp.predict(featurize(t[:5]))
        cls_idx = max(range(3), key=lambda i: probs[i])
        parts = [f"[char-class: {CLASS_NAMES[cls_idx]} {probs[cls_idx]:.2f}]"]
        if added:
            parts.append(f"[new facts: {', '.join(added)}]")
        if retrieved and retrieved[0][0] > 0.0:
            parts.append(f"[memory: {retrieved[0][2]}]")
        gen = self.ngram.generate(seed=t[-2:] if len(t) >= 2 else None,
                                  n=60, temp=0.85, top_k=5)
        if gen:
            parts.append(f"[generated: {gen}]")
        return " ".join(parts)

    def to_dict(self):
        return {
            "schema": SCHEMA_VERSION,
            "mlp": self.mlp.to_dict(),
            "ngram": self.ngram.to_dict(),
            "rules": self.rules.to_dict(),
            "memory": self.memory.to_dict(),
        }

    @classmethod
    def from_dict(cls, d):
        if d.get("schema", 0) != SCHEMA_VERSION:
            raise ValueError(
                f"state schema {d.get('schema')} != expected {SCHEMA_VERSION}; "
                f"retrain or migrate"
            )
        a = cls.__new__(cls)
        a.mlp = MLP.from_dict(d["mlp"])
        a.ngram = NgramModel.from_dict(d["ngram"])
        a.rules = RuleEngine.from_dict(d["rules"])
        a.memory = MemoryStore.from_dict(d["memory"])
        return a

# ══════════════════════════════════════════════════════════════════════════
# 8. CLI
# ══════════════════════════════════════════════════════════════════════════
STATE = Path("cog_state.json")

def _save(a):
    _atomic_write(STATE, json.dumps(a.to_dict()))

def _load():
    if STATE.exists():
        return Agent.from_dict(json.loads(STATE.read_text()))
    return Agent()

def cmd_train(resume=False):
    a = _load() if resume and STATE.exists() else Agent()
    if resume and STATE.exists():
        print(f"resuming from {STATE} (mlp.t={a.mlp.t})")
    print("training...")
    t0 = time.time()
    acc = a.train(epochs=40)
    _save(a)
    print(f"done in {time.time()-t0:.1f}s  train-accuracy {acc:.2%}  state -> {STATE}")

def cmd_ask(text):
    print(_load().speak(text))

def cmd_chat():
    a = _load()
    print("COG chat. Ctrl-D to exit.")
    while True:
        try:
            line = input("you> ").strip()
        except EOFError:
            print()
            break
        if not line:
            continue
        print("cog>", a.speak(line))

def _gradient_check():
    """Finite-difference check of the MLP analytic gradient."""
    rng = random.Random(7)
    net = MLP([4, 3, 2], lr=1e-3, seed=11)
    x = [rng.uniform(-1, 1) for _ in range(4)]
    y = 1
    _, gW, gb = net.backward(x, y)
    eps = 1e-5
    worst = 0.0
    # Check one weight in first layer
    net.W[0][0][0] += eps
    p1 = softmax(net.forward(x)[0][-1])
    l1 = cross_entropy(p1, y)
    net.W[0][0][0] -= 2 * eps
    p2 = softmax(net.forward(x)[0][-1])
    l2 = cross_entropy(p2, y)
    net.W[0][0][0] += eps
    numeric = (l1 - l2) / (2 * eps)
    analytic = gW[0][0][0]
    err = abs(numeric - analytic)
    worst = max(worst, err)
    # Check one bias in last layer
    net.b[-1][0] += eps
    p1 = softmax(net.forward(x)[0][-1])
    l1 = cross_entropy(p1, y)
    net.b[-1][0] -= 2 * eps
    p2 = softmax(net.forward(x)[0][-1])
    l2 = cross_entropy(p2, y)
    net.b[-1][0] += eps
    numeric = (l1 - l2) / (2 * eps)
    err = abs(numeric - gb[-1][0])
    worst = max(worst, err)
    return worst

def cmd_test():
    print("self-test:")
    a = Agent()

    X_test, y_test = make_training_set(200, seed=1)
    train_acc = a.train(epochs=30)
    held_correct = 0
    for x, yi in zip(X_test, y_test):
        p = a.mlp.predict(x)
        if max(range(3), key=lambda i: p[i]) == yi:
            held_correct += 1
    held_acc = held_correct / len(X_test)

    assert train_acc > 0.9, f"MLP train accuracy too low: {train_acc:.2%}"
    assert held_acc > 0.85, f"MLP held-out accuracy too low: {held_acc:.2%}"
    print(f"  MLP train {train_acc:.2%}  held-out {held_acc:.2%}  PASS")

    r = a.rules.forward_chain()
    assert "be polite" in a.rules.facts, "forward chaining failed"
    print(f"  rule engine derived {len(r)} new facts  PASS")

    gen = a.ngram.generate(seed="th", n=40, top_k=5)
    assert gen or "th" not in a.ngram.counts, \
        "ngram generated nothing despite 'th' having continuations"
    print(f"  ngram generated {len(gen)} chars  PASS")

    hits = a.memory.retrieve("hello there", top_k=1)
    assert hits and hits[0][0] > 0.0, "memory retrieval failed"
    print(f"  memory top hit sim={hits[0][0]:.3f}  PASS")

    key, vec, _ = a.memory.items[0]
    v_again = a.memory._embed(key)
    assert vec == v_again, "memory embedding unstable within process"
    print(f"  memory embedding stable  PASS")

    worst = _gradient_check()
    assert worst < 1e-3, f"gradient check failed: worst error {worst:.2e}"
    print(f"  gradient check worst err {worst:.2e}  PASS")

    print("all subsystems OK")

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "train":
        cmd_train(resume="--resume" in argv[2:])
    elif cmd == "ask":
        cmd_ask(" ".join(argv[2:]))
    elif cmd == "chat":
        cmd_chat()
    elif cmd == "test":
        cmd_test()
    else:
        print(f"unknown command: {cmd}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
