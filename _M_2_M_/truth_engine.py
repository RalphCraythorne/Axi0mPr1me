#!/usr/bin/env python3
"""
Truth AGI — Cognitive Reasoning Engine (corpus-grounded truth verification).

A standalone reasoning layer for the "truth AGI" project. It ingests the
extracted corpus (branched-context conversation + attachments), indexes
every text record with provenance, parses asserted claims (e.g. the
morphology True/False worksheet and the Levels 1-200 benchmark), and
answers truth queries WITHOUT ever promoting an asserted claim to verified
truth on its own.

Design mirrors the project's 16x7 architecture at the phase level: the
ingestion pipeline runs the seven operational phases
INGEST -> REDUCE -> CLASSIFY -> COMMIT -> INTERPRET -> TEST -> OBSERVE.

Truth semantics (deliberately conservative):
  - VERIFIED   : a human/explicit review has confirmed the claim.
  - ASSERTED   : a source in the corpus states it; still unverified.
  - UNKNOWN    : no matching claim found. Missing != false.
  - DISPUTED   : two sources assert conflicting verdicts for one statement.
  - Contradictions are only reported when propositions actually conflict.

Standard library only (no NumPy) so it runs in Termux/Python 3 as-is.

Usage:
    python3 truth_engine.py build [corpus_dir]
    python3 truth_engine.py query "statement to check"
    python3 truth_engine.py audit
    python3 truth_engine.py report
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from dataclasses import dataclass, field, asdict
from enum import Enum
from pathlib import Path
from typing import Optional

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CORPUS = os.path.join(HERE, "corpus")
KNOWLEDGE_DIR = os.path.join(HERE, "knowledge")

PHASES = ["INGEST", "REDUCE", "CLASSIFY", "COMMIT", "INTERPRET", "TEST", "OBSERVE"]


# ----------------------------------------------------------------------------
# Phase 1: INGEST — raw corpus files + provenance manifest
# ----------------------------------------------------------------------------

class Verdict(str, Enum):
    TRUE = "true"
    FALSE = "false"
    UNKNOWN = "unknown"
    DISPUTED = "disputed"


@dataclass
class Provenance:
    source: str          # corpus file / original path
    role: str            # user | assistant | benchmark | design_doc
    locator: str         # turn / level / section identifier
    sha256: str          # hash of the source the text came from


@dataclass
class Claim:
    claim_id: str
    statement: str
    provenance: list      # list of Provenance dicts
    assertions: dict      # party -> {"verdict": ..., "correction": ...}
    status: str = "unverified"          # unverified | verified | disputed
    flags: list = field(default_factory=list)
    review_notes: list = field(default_factory=list)

    @property
    def asserted_verdict(self) -> Verdict:
        """Deterministic aggregation: a conflict needs BOTH true and false;
        unknown assertions never create or break a verdict."""
        verdicts = {v.get("verdict") for v in self.assertions.values()}
        if {"true", "false"} <= verdicts:
            return Verdict.DISPUTED
        if "true" in verdicts:
            return Verdict.TRUE
        if "false" in verdicts:
            return Verdict.FALSE
        return Verdict.UNKNOWN


@dataclass
class Record:
    record_id: str
    kind: str            # conversation_turn | level_challenge | design_section
    title: str
    text: str
    provenance: dict


# ----------------------------------------------------------------------------
# Phase 2: REDUCE — text normalisation & segmentation helpers
# ----------------------------------------------------------------------------

def normalize(text: str) -> str:
    """Lossy normalisation — RETRIEVAL ONLY, never truth identity.

    Strips punctuation/case so 'x < 3' and 'x > 3' both become 'x 3'; that is
    fine for scoring candidates but must never decide a verdict."""
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"[^a-z0-9 ]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def canonical(text: str) -> str:
    """Truth identity — whitespace collapse ONLY.

    No Unicode compatibility normalisation (NFKC would merge 'x²' and
    'x2'), no case folding, no punctuation stripping. Operators, signs,
    digits and case are preserved, so distinct propositions stay distinct.
    Verdicts, contradiction grouping and rule matching use this."""
    return " ".join(text.split())


def similarity(a: str, b: str) -> float:
    """Token overlap coefficient between two normalised statements.

    Overlap (intersection / smaller set) is used instead of Jaccard so a
    short paraphrase still matches a longer recorded statement without the
    length difference alone dragging the score below threshold."""
    wa, wb = set(normalize(a).split()), set(normalize(b).split())
    if not wa or not wb:
        return 0.0
    return len(wa & wb) / min(len(wa), len(wb))


# ----------------------------------------------------------------------------
# Phase 3/4: CLASSIFY + COMMIT — corpus files -> typed records
# ----------------------------------------------------------------------------

LEVEL_RE = re.compile(r"^Level\s+(\d+)\s+\$\$(.+?)\$\$\s*:\s*(.*)$", re.M)
TURN_RE = re.compile(r"^=== TURN (\d+) \| ROLE: (USER|ASSISTANT) ===$", re.M)


class KnowledgeStore:
    """Holds records, claims and inference rules; keeps retrieval, evidence
    assessment and inference distinct."""

    def __init__(self) -> None:
        self.records: list[Record] = []
        self.claims: list[Claim] = []
        self.rules: list[dict] = []   # {"premise":..., "conclusion":..., "source":...}
        self.log: list[str] = []

    def _log(self, phase: str, msg: str) -> None:
        self.log.append(f"[{phase}] {msg}")

    # -- INGEST / CLASSIFY / COMMIT ----------------------------------------
    def load_corpus(self, corpus_dir: str) -> None:
        self._log("INGEST", f"Scanning corpus directory: {corpus_dir}")
        manifest_path = os.path.join(corpus_dir, "provenance_manifest.json")
        manifest = {}
        if os.path.isfile(manifest_path):
            with open(manifest_path, "r", encoding="utf-8") as fh:
                manifest = json.load(fh)
        src_hash = {}
        for src in manifest.get("sources", []):
            src_hash[os.path.basename(src.get("corpus_path", ""))] = src.get("sha256", "")

        for name in sorted(os.listdir(corpus_dir)):
            if not name.endswith(".txt"):
                continue
            path = os.path.join(corpus_dir, name)
            text = Path(path).read_text(encoding="utf-8")
            sha = src_hash.get(name, "")
            if name.startswith("conversation_turns"):
                self._index_conversation(name, text, sha)
            elif name.startswith("levels_benchmark"):
                self._index_levels(name, text, sha)
            elif name.startswith("engine_design"):
                self._index_design(name, text, sha)
        self._log("CLASSIFY", f"Indexed {len(self.records)} records "
                              f"({sum(1 for r in self.records if r.kind=='level_challenge')} challenges, "
                              f"{sum(1 for r in self.records if r.kind=='conversation_turn')} turns, "
                              f"{sum(1 for r in self.records if r.kind=='design_section')} design sections)")
        self._log("COMMIT", f"Knowledge store committed: {len(self.records)} records, "
                            f"{len(self.claims)} claims, {len(self.rules)} rules")

    def _index_conversation(self, name: str, text: str, sha: str) -> None:
        parts = TURN_RE.split(text)
        # parts: [pre, num, role, body, num, role, body, ...]
        for i in range(1, len(parts) - 2, 3):
            num, role, body = parts[i], parts[i + 1], parts[i + 2]
            rid = f"conv-{num}-{role.lower()}"
            self.records.append(Record(rid, "conversation_turn", f"Turn {num} ({role})", body.strip(),
                                      {"source": name, "role": role.lower(), "locator": f"turn {num}", "sha256": sha}))
        self._parse_morphology_claims()

    # -- Phase 5: INTERPRET — parse asserted claims from the morphology session
    TF_ITEM_RE = re.compile(r"^(\d{1,2})\.\s+(.+)$")
    VERDICT_RE = re.compile(r"^(?P<stmt>.*?)\s*\b(?P<verdict>True|False)\b(?P<rest>.*)$", re.S)

    def _parse_morphology_claims(self) -> None:
        user_text = assistant_text = ""
        user_prov = assistant_prov = None
        for r in self.records:
            if r.kind != "conversation_turn":
                continue
            if r.provenance["role"] == "user":
                user_text, user_prov = r.text, r.provenance
            elif r.provenance["role"] == "assistant":
                assistant_text, assistant_prov = r.text, r.provenance

        user_items = self._parse_tf_section(user_text.split("Questions:")[0])
        assistant_items = self._parse_tf_section(
            self._section(assistant_text, "True/False corrections", "##"))

        for num in sorted(user_items.keys() | assistant_items.keys()):
            u = user_items.get(num, {})
            a = assistant_items.get(num, {})
            statement = u.get("statement") or a.get("statement") or ""
            if not statement:
                continue
            assertions = {}
            if u:
                assertions["user"] = {"verdict": u["verdict"], "correction": u["correction"]}
            if a:
                assertions["assistant"] = {"verdict": a["verdict"], "correction": a["correction"]}
            provenance = []
            if u and user_prov:
                provenance.append({
                    "source": user_prov["source"],
                    "source_sha256": user_prov.get("sha256", ""),
                    "role": "user",
                    "locator": f"{user_prov.get('locator', 'turn')}, worksheet item {num}",
                })
            if a and assistant_prov:
                provenance.append({
                    "source": assistant_prov["source"],
                    "source_sha256": assistant_prov.get("sha256", ""),
                    "role": "assistant",
                    "locator": f"{assistant_prov.get('locator', 'turn')}, worksheet item {num}",
                })
            claim = Claim(
                claim_id=f"morph-tf-{num:02d}",
                statement=statement.strip(" .→"),
                provenance=provenance,
                assertions=assertions,
            )
            claim.flags, claim.review_notes = self._review(claim)
            if claim.asserted_verdict == Verdict.DISPUTED:
                claim.status = "disputed"
            self.claims.append(claim)
        self._log("INTERPRET", f"Parsed {len(self.claims)} asserted claims from the "
                              f"morphology True/False worksheet (all status=unverified)")

    @staticmethod
    def _section(text: str, start_marker: str, end_marker: str) -> str:
        try:
            i = text.index(start_marker)
        except ValueError:
            return ""
        j = text.find(end_marker, i + len(start_marker))
        return text[i:j] if j != -1 else text[i:]

    @classmethod
    def _parse_tf_section(cls, section: str) -> dict:
        items: dict[int, dict] = {}
        blocks = re.split(r"\n(?=\d{1,2}\.\s)", section)
        for block in blocks:
            m = cls.TF_ITEM_RE.match(block.strip())
            if not m:
                continue
            num = int(m.group(1))
            body = m.group(2).strip()
            if num > 10:  # question sections start at 1 again; TF worksheet is 1-10
                continue
            v = cls.VERDICT_RE.search(body)
            if not v:
                continue
            # assistant format: "**False.** correction text"
            if body.lstrip().startswith("**"):
                am = re.match(r"^\*\*(True|False)\.\*\*\s*(.*)$", body, re.S)
                if am:
                    items[num] = {"statement": v.group("stmt"),
                                  "verdict": am.group(1).lower(),
                                  "correction": am.group(2).strip()}
                    continue
            items[num] = {
                "statement": v.group("stmt").strip(" .→,"),
                "verdict": v.group("verdict").lower(),
                "correction": v.group("rest").lstrip("→,. ").strip(),
            }
        return items

    # Review notes are recorded SEPARATELY from verdicts; they never rewrite
    # the extracted text and never promote a claim to verified.
    @staticmethod
    def _review(claim: Claim) -> tuple[list, list]:
        flags, notes = [], []
        a = claim.assertions.get("assistant", {})
        correction = (a.get("correction") or "").lower()
        if a.get("verdict") == "false" and "more heavily on morphological decomposition" in correction \
                and "lexical storage" in correction:
            flags.append("verdict_correction_tension")
            notes.append("Extractor note: the assistant verdict says False, but the correction text "
                         "argues L2 learners DO rely more on morphological decomposition, which "
                         "supports the original statement. Flagged for review; not corrected in place.")
        if claim.claim_id == "morph-tf-02":
            flags.append("terminology_precision")
            notes.append("Extractor note: standard terminology uses 'grammatical' rather than "
                         "'minor' aspects (tense, number, case). Recorded for review.")
        return flags, notes

    def _index_levels(self, name: str, text: str, sha: str) -> None:
        count = 0
        for m in LEVEL_RE.finditer(text):
            num, title, body = int(m.group(1)), m.group(2).strip(), m.group(3).strip()
            self.records.append(Record(
                f"level-{num:03d}", "level_challenge", f"Level {num}: {title}",
                body, {"source": name, "role": "benchmark", "locator": f"level {num}", "sha256": sha}))
            count += 1
        self._log("REDUCE", f"Segmented {count} level challenges from the benchmark")

    def _index_design(self, name: str, text: str, sha: str) -> None:
        sections = re.split(r"\n(?=#{1,3} )", text)
        kept = 0
        for sec in sections:
            header = sec.strip().splitlines()[0][:120] if sec.strip() else ""
            if len(sec.strip()) < 80:
                continue
            kept += 1
            self.records.append(Record(
                f"design-{kept:03d}", "design_section", header.lstrip("# "),
                sec.strip(), {"source": name, "role": "design_doc", "locator": header[:60], "sha256": sha}))
        self._log("REDUCE", f"Segmented {kept} design-doc sections")

    # -- Phase 6: TEST — consistency checking --------------------------------
    def consistency_report(self) -> dict:
        contradictions = []
        # Within-claim conflicts: one claim whose asserting parties disagree.
        # A conflict requires BOTH true and false (unknown is not a verdict).
        for c in self.claims:
            verdicts = {v.get("verdict") for v in c.assertions.values()}
            if {"true", "false"} <= verdicts:
                contradictions.append({
                    "statement": c.statement,
                    "claims": [c.claim_id],
                    "verdicts": sorted(v for v in verdicts if v),
                    "within_claim": True,
                })
        # Between-claim conflicts: different claims for the same proposition.
        # Uses canonical (whitespace-collapse only) identity so that distinct
        # propositions are never falsely merged. A conflict requires BOTH
        # true and false among the aggregated verdicts — different-from-unknown
        # is not a contradiction.
        seen: dict[str, list[Claim]] = {}
        for c in self.claims:
            key = canonical(c.statement)
            seen.setdefault(key, []).append(c)
        for key, group in seen.items():
            if len(group) > 1:
                verdicts: set[str] = set()
                for c in group:
                    for v in c.assertions.values():
                        verdicts.add(v.get("verdict"))
                if {"true", "false"} <= verdicts:
                    contradictions.append({
                        "statement": group[0].statement,
                        "claims": [c.claim_id for c in group],
                        "verdicts": sorted(v for v in verdicts if v),
                    })
        flagged = [c.claim_id for c in self.claims if c.flags]
        unverified = sum(1 for c in self.claims if c.status == "unverified")
        report = {
            "claims_total": len(self.claims),
            "unverified": unverified,
            "verified": sum(1 for c in self.claims if c.status == "verified"),
            "disputed": sum(1 for c in self.claims if c.status == "disputed"),
            "contradictions": contradictions,
            "flagged_for_review": flagged,
        }
        self._log("TEST", f"Consistency check: {len(contradictions)} contradictions, "
                         f"{len(flagged)} claim(s) flagged for review")
        return report

    # -- Phase 7: OBSERVE — query answering ----------------------------------
    # Retrieval is never a verdict: a verdict is returned ONLY for an exact
    # proposition match. Paraphrases and negations return UNKNOWN together
    # with labelled candidates.

    def find_claim(self, statement: str, threshold: float = 0.6) -> Optional[Claim]:
        """Retrieval only — best fuzzy candidate. Never used alone to decide truth."""
        best, best_score = None, 0.0
        for c in self.claims:
            score = similarity(statement, c.statement)
            if score > best_score:
                best, best_score = c, score
        if best and best_score >= threshold:
            return best
        return None

    def _candidates(self, statement: str, limit: int = 3) -> list[dict]:
        scored = sorted(
            ((similarity(statement, c.statement), c) for c in self.claims),
            key=lambda t: t[0], reverse=True,
        )
        return [{"claim_id": c.claim_id, "statement": c.statement, "score": round(s, 3)}
                for s, c in scored[:limit] if s >= 0.2]

    @staticmethod
    def _aggregate(claims: list[Claim]) -> Verdict:
        """Aggregate every asserting party across all exact-matching claims."""
        verdicts: set[str] = set()
        for c in claims:
            verdicts |= {v.get("verdict") for v in c.assertions.values()}
        if {"true", "false"} <= verdicts:
            return Verdict.DISPUTED
        if "true" in verdicts:
            return Verdict.TRUE
        if "false" in verdicts:
            return Verdict.FALSE
        return Verdict.UNKNOWN

    NEGATION_TOKENS = {"not", "no", "never", "cannot", "cant", "dont", "doesnt", "isnt", "arent"}

    def _negation_relative(self, statement: str) -> Optional[Claim]:
        """Return the claim this statement is an explicit negation of (if any)."""
        stripped = " ".join(
            w for w in normalize(statement).split() if w not in self.NEGATION_TOKENS)
        for c in self.claims:
            if stripped and normalize(c.statement) == stripped:
                return c
        return None

    def asserted(self, statement: str) -> dict:
        """What the corpus ASSERTS (not what is verified)."""
        exact = [c for c in self.claims if canonical(c.statement) == canonical(statement)]
        if exact:
            verdict = self._aggregate(exact)
            return {
                "verdict": verdict.value,
                "claim_ids": [c.claim_id for c in exact],
                "status": "disputed" if verdict is Verdict.DISPUTED else exact[0].status,
                "assertions": {c.claim_id: c.assertions for c in exact},
                "provenance": {c.claim_id: c.provenance for c in exact},
            }
        result = {
            "verdict": Verdict.UNKNOWN.value,
            "detail": ("No exact proposition match. Missing != false; fuzzy "
                       "matches are retrieval candidates only, not verdicts."),
        }
        neg = self._negation_relative(statement)
        if neg is not None:
            result["negation_note"] = (
                f"Statement appears to be a negation of claim {neg.claim_id} "
                f"(asserted {neg.asserted_verdict.value}). Automatic verdict "
                f"inversion is NOT performed; verify manually.")
        cands = self._candidates(statement)
        if cands:
            result["candidates"] = cands
        return result

    def verified(self, statement: str) -> dict:
        """Only returns TRUE/FALSE from VERIFIED claims — unverified assertions
        are reported separately and can never supply a verified verdict."""
        exact = [c for c in self.claims if canonical(c.statement) == canonical(statement)]
        if not exact:
            return {"verdict": Verdict.UNKNOWN.value,
                    "detail": "No exact proposition match in corpus."}
        verified_set = [c for c in exact if c.status == "verified"]
        unverified_ids = [c.claim_id for c in exact if c.status != "verified"]
        if not verified_set:
            result = {"verdict": Verdict.UNKNOWN.value,
                      "detail": f"Claim(s) {unverified_ids} exist but are not verified. "
                                "An assertion is not proof; refusing to promote it."}
            return result
        result = {"verdict": self._aggregate(verified_set).value,
                  "claim_ids": [c.claim_id for c in verified_set]}
        if unverified_ids:
            result["unverified_assertions_ignored"] = unverified_ids
        return result

    # -- Inference: modus ponens over verified claims + rules -----------------
    def add_rule(self, premise: str, conclusion: str, source: str = "manual") -> None:
        self.rules.append({"premise": premise, "conclusion": conclusion, "source": source})

    def infer(self, statement: str) -> dict:
        """Forward-chain modus ponens. Premises must be VERIFIED, never merely
        asserted. ALL matching rules are examined before concluding unknown —
        the result must not depend on rule order."""
        matched = [r for r in self.rules
                   if canonical(r["conclusion"]) == canonical(statement)]
        if not matched:
            return {"verdict": Verdict.UNKNOWN.value, "detail": "No applicable rule."}
        pending = []
        for rule in matched:
            prem = self.verified(rule["premise"])
            if prem["verdict"] == Verdict.TRUE.value:
                return {"verdict": Verdict.TRUE.value,
                        "chain": f"{rule['premise']} -> {rule['conclusion']}",
                        "rule_source": rule["source"]}
            pending.append(f"premise '{rule['premise']}' not verified")
        return {"verdict": Verdict.UNKNOWN.value,
                "detail": "Rule(s) matched but no premise is verified: "
                         + "; ".join(pending)}


# ----------------------------------------------------------------------------
# Engine facade: runs the seven-phase pipeline over the corpus
# ----------------------------------------------------------------------------

class TruthEngine:
    def __init__(self, corpus_dir: str = DEFAULT_CORPUS) -> None:
        self.corpus_dir = corpus_dir
        self.store = KnowledgeStore()

    def build(self) -> dict:
        self.store.load_corpus(self.corpus_dir)
        consistency = self.store.consistency_report()
        return {"phases": PHASES, "records": len(self.store.records),
                "claims": len(self.store.claims), "consistency": consistency}

    def query(self, statement: str) -> dict:
        return {"asserted": self.store.asserted(statement),
                "verified": self.store.verified(statement),
                "inferred": self.store.infer(statement)}

    def save_knowledge(self) -> str:
        os.makedirs(KNOWLEDGE_DIR, exist_ok=True)
        claims_path = os.path.join(KNOWLEDGE_DIR, "claims.json")
        with open(claims_path, "w", encoding="utf-8") as fh:
            json.dump([asdict(c) for c in self.store.claims], fh, indent=2)
        records_path = os.path.join(KNOWLEDGE_DIR, "records_index.json")
        with open(records_path, "w", encoding="utf-8") as fh:
            json.dump([{ "record_id": r.record_id, "kind": r.kind, "title": r.title,
                         "provenance": r.provenance,
                         "text_chars": len(r.text)} for r in self.store.records], fh, indent=2)
        return claims_path

    def report(self) -> str:
        consistency = self.store.consistency_report()
        lines = [
            "# Truth AGI Engine — Knowledge Report",
            "",
            f"- Corpus records indexed: {len(self.store.records)}",
            f"  - Level challenges: {sum(1 for r in self.store.records if r.kind=='level_challenge')}",
            f"  - Conversation turns: {sum(1 for r in self.store.records if r.kind=='conversation_turn')}",
            f"  - Design-doc sections: {sum(1 for r in self.store.records if r.kind=='design_section')}",
            f"- Claims parsed: {consistency['claims_total']} "
            f"(unverified: {consistency['unverified']}, disputed: {consistency['disputed']})",
            f"- Contradictions detected: {len(consistency['contradictions'])}",
            f"- Claims flagged for review: {len(consistency['flagged_for_review'])}",
            "",
            "## Asserted claims (morphology worksheet)",
            "",
            "| ID | Asserted verdict | Status | Flags |",
            "|---|---|---|---|",
        ]
        for c in self.store.claims:
            lines.append(f"| {c.claim_id} | {c.asserted_verdict.value} | {c.status} "
                        f"| {', '.join(c.flags) or '-'} |")
        if consistency["flagged_for_review"]:
            lines += ["", "## Review notes (recorded separately; never rewrite the corpus)"]
            for c in self.store.claims:
                for note in c.review_notes:
                    lines.append(f"- **{c.claim_id}**: {note}")
        lines += ["", "## Engine log (7-phase pipeline)", ""]
        lines += [f"- {entry}" for entry in self.store.log]
        return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description="Truth AGI cognitive reasoning engine")
    ap.add_argument("command", choices=["build", "query", "audit", "report"])
    ap.add_argument("statement", nargs="?", default=None)
    ap.add_argument("--corpus", default=DEFAULT_CORPUS)
    args = ap.parse_args()

    if args.command == "build":
        if not os.path.isdir(args.corpus):
            sys.exit(f"Corpus not found at {args.corpus}. Run extract_corpus.py first.")
        engine = TruthEngine(args.corpus)
        result = engine.build()
        claims_path = engine.save_knowledge()
        print(f"[OBSERVE] Pipeline complete: {result['records']} records, "
              f"{result['claims']} claims indexed.")
        print(f"[OBSERVE] Claims written to {claims_path}")
        c = result["consistency"]
        print(f"[TEST]    Contradictions: {len(c['contradictions'])}; "
              f"flagged for review: {c['flagged_for_review'] or 'none'}")
    elif args.command in ("query", "audit", "report"):
        if not os.path.isdir(args.corpus):
            sys.exit(f"Corpus not found at {args.corpus}. Run extract_corpus.py first.")
        engine = TruthEngine(args.corpus)
        engine.build()
        if args.command == "query":
            if not args.statement:
                sys.exit("query requires a statement, e.g. "
                         "truth_engine.py query \"Morphology is the study of word sound\"")
            print(json.dumps(engine.query(args.statement), indent=2))
        elif args.command == "audit":
            c = engine.store.consistency_report()
            print(json.dumps(c, indent=2))
        else:
            out = os.path.join(HERE, "knowledge_report.md")
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(engine.report())
            print(engine.report())
            print(f"\n[OBSERVE] Report written to {out}")


if __name__ == "__main__":
    main()
