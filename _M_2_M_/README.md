# Truth AGI — Cognitive Reasoning Engine (Corpus-Grounded)

A corpus-ingestion and claim-review prototype for the truth AGI project. It
extracts **all text** from the branched-context thread (the morphology
worksheet conversation, the Levels 1–200 reasoning benchmark, and the 16×7
engine design document/code), indexes every record with provenance, parses
asserted claims, and answers truth queries — without ever promoting an
asserted claim to verified truth on its own.

Standard library only (no NumPy). Runs on Python 3 / Termux as-is.

## Layout

```
truth_agi_engine/
├── extract_corpus.py        # extracts all text + provenance manifest
├── truth_engine.py           # the engine (7-phase pipeline, queries)
├── run.sh                    # full pipeline harness
├── tests/test_truth_engine.py
├── corpus/                   # generated: extracted text + manifest
│   ├── conversation_turns.txt
│   ├── levels_benchmark.txt      (Levels 1-200 challenges)
│   ├── engine_design_and_code.txt (16x7 design doc + code)
│   └── provenance_manifest.json   (sha256, sizes, record counts)
└── knowledge/                # generated: claims.json, records_index.json
```

## The 7-phase pipeline

The ingestion pipeline mirrors the project's 16×7 architecture at the phase
level: `INGEST → REDUCE → CLASSIFY → COMMIT → INTERPRET → TEST → OBSERVE`.

1. **INGEST** — read corpus files + provenance manifest (SHA-256 per source).
2. **REDUCE** — segment into level challenges, design sections, turns.
3. **CLASSIFY** — type every record (benchmark / design_doc / conversation).
4. **COMMIT** — store records and claims in the knowledge store.
5. **INTERPRET** — parse asserted claims (morphology True/False worksheet).
6. **TEST** — consistency check: real contradictions only; review flags.
7. **OBSERVE** — reports, query answering, knowledge export.

## Truth semantics (deliberately conservative)

| Verdict   | Meaning |
|-----------|---------|
| `true/false` | the corpus **asserts** this — returned ONLY on an exact proposition match, with provenance + status |
| `unknown` | no exact match — **missing ≠ false**; paraphrases and negations get labelled retrieval candidates instead of verdicts |
| `disputed` | conflicting assertions (between claims or between parties in one claim) |

- An assertion is **not proof**: claims stay `unverified` until explicitly
  reviewed; `verified()` refuses to promote them.
- **Retrieval is never a verdict**: similarity matching only produces
  labelled `candidates`. A negated statement ("X is not …") returns
  `unknown` plus a `negation_note` — automatic verdict inversion is
  deliberately NOT performed.
- Review notes (e.g. the item-9 verdict/correction tension) are recorded
  **separately** — the corpus text is never rewritten.
- Inference is modus ponens over rules, and premises must be **verified**,
  never merely asserted.
- Contradictions are only reported when propositions actually conflict.

Only the ten True/False worksheet items become structured claims; the rest
of the worksheet answers and the Levels 1–200 challenges remain indexed
source material (retrievable records with provenance, not verdicts).

## Usage

```bash
chmod +x run.sh
./run.sh                      # extract + build + audit + tests + report + demo

# Portable: corpus/ ships with the project, so run.sh works without the
# original thread; extraction only runs when the source is present.

python3 truth_engine.py build                      # build knowledge store
python3 truth_engine.py query "Inflection is concerned with word-forms and lexemes"
python3 truth_engine.py audit                      # consistency report
python3 truth_engine.py report                     # knowledge_report.md
python3 -m unittest discover -s tests -v            # 25 tests
```

## In Python

```python
from truth_engine import TruthEngine
engine = TruthEngine("corpus")
engine.build()

# Exact proposition -> asserted verdict with provenance
engine.query("Inflection is concerned with the relationship between word-forms and lexemes")
# asserted: true (morph-tf-03, unverified, provenance incl. source SHA-256)
# verified: unknown (refuses to promote the assertion)

# Paraphrase or negation -> unknown + labelled candidates (never a verdict)
engine.query("Inflection is not concerned with the relationship between word-forms and lexemes")
# asserted: unknown, negation_note points at morph-tf-03 (no auto inversion)

# Truth identity is literal (whitespace collapse only): operators, signs and
# case are preserved, so 'x < 3' and 'x > 3' never merge into one claim.
```

To make a claim count as verified, review it explicitly:

```python
from truth_engine import Claim
engine.store.claims[0].status = "verified"   # after your own review
```

## What was extracted

| Source | Records |
|---|---|
| Conversation (1 turn, 2 roles) | 2 records, 10 asserted claims |
| Levels benchmark (Levels 1–200) | 200 challenge records |
| Engine design doc + code | 36 section records |

Claims flagged for review (recorded, not corrected in place):
- `morph-tf-02` — terminology precision note ("grammatical" vs "minor").
- `morph-tf-09` — the assistant's verdict says False, but its correction
  argues L2 learners *do* rely more on decomposition, which supports the
  original statement.
