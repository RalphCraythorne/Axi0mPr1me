"""Item 013.20 - controlled-artefact loader. Fails closed on any digest or structure defect."""
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path


class ArtefactError(Exception):
    pass


def _canon(o):
    return json.dumps(o, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


@dataclass(frozen=True)
class Artefacts:
    directory: Path
    engines: dict
    firing_order: list
    criticality: dict
    skip_reasons: dict
    lexicon: dict
    rules: dict
    file_digests: dict
    manifest_digest: str
    approval_state: str

    def verify(self):
        for name, digest in self.file_digests.items():
            actual = hashlib.sha256((self.directory / name).read_bytes()).hexdigest()
            if actual != digest:
                raise ArtefactError("digest mismatch: " + name)
        return True


def _load(directory, name):
    doc = json.loads((directory / name).read_text(encoding="utf-8"))
    if hashlib.sha256(_canon(doc["entries"]).encode("utf-8")).hexdigest() != doc["content_digest"]:
        raise ArtefactError("content_digest mismatch: " + name)
    return doc


def default_directory():
    return Path(__file__).resolve().parents[2] / "013_CONTROLLED_ARTEFACTS"


def load_artefacts(directory=None):
    directory = Path(directory) if directory else default_directory()
    try:
        manifest = _load(directory, "013.15_MANIFEST.json")
        digests = {}
        for e in manifest["entries"]:
            actual = hashlib.sha256((directory / e["file"]).read_bytes()).hexdigest()
            if actual != e["sha256"]:
                raise ArtefactError("file digest mismatch: " + e["file"])
            digests[e["file"]] = actual
        eng = _load(directory, "013.01_ENGINE_REGISTRY.json")["entries"]
        order = _load(directory, "013.02_FIRING_ORDER.json")["entries"]
        crit = _load(directory, "013.03_CRITICALITY_TABLE.json")["entries"]
        skips = _load(directory, "013.04_SKIP_REASONS.json")["entries"]
        lex = _load(directory, "013.05_LEXICON.json")["entries"][0]["lexicon"]
        rules = _load(directory, "013.06_RULES.json")["entries"][0]["rules"]
    except ArtefactError:
        raise
    except Exception as exc:
        raise ArtefactError("artefact load failed: %s" % exc)
    engines = {e["engine_id"]: {"name": e["name"], "class": e["class"]} for e in eng}
    if len(engines) != 39 or len(eng) != 39:
        raise ArtefactError("expected 39 unique engine identities")
    counts = {}
    for e in engines.values():
        counts[e["class"]] = counts.get(e["class"], 0) + 1
    if counts != {"SPINE": 6, "SKILL": 29, "ORC": 4}:
        raise ArtefactError("engine class counts must be 6/29/4, got %r" % counts)
    order = sorted(order, key=lambda o: o["step"])
    if [o["step"] for o in order] != list(range(1, 40)):
        raise ArtefactError("firing order must cover steps 1-39")
    if sorted(o["engine_id"] for o in order) != sorted(engines):
        raise ArtefactError("firing order is not a bijection onto the 39 engines")
    critical = {c["step"]: c["criticality"] for c in crit}
    if sorted(critical) != list(range(1, 40)):
        raise ArtefactError("criticality table must cover steps 1-39")
    approval = "UNSIGNED_TEST_ONLY"
    return Artefacts(directory, engines, order, critical, {s["entry_id"]: s for s in skips},
                     lex, rules, digests, manifest["content_digest"], approval)
