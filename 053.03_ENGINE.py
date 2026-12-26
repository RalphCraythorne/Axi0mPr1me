"""ENGINE — multi-modal end-to-end entry point (compatibility script).

Demonstrates the complete lifecycle over multi-modal packets: ambiguous
words ("bark") resolved from parallel evidence — text, an acoustic
signal analyzed by real STFT, and externally supplied visual detections.
Uses the shared m2m package (there is exactly one engine
implementation; this file only drives it).

Usage:
    python3 engine.py                       # run the built-in demos
    python3 engine.py "The dog bark"        # reason a sentence
"""

from __future__ import annotations

import math
import sys

from m2m import ModalityPacket, OmniCognitiveEngine
from m2m.ingestion import ObjectDetection


def synthetic_wave(freq_hz: float = 850.0, seconds: float = 0.25,
                   sample_rate: float = 8000.0) -> list[float]:
    """A clean sinusoid — physical evidence, not a fabricated word."""
    n = int(seconds * sample_rate)
    return [math.sin(2 * math.pi * freq_hz * i / sample_rate) for i in range(n)]


def _run(engine: OmniCognitiveEngine, text: str,
         detections: list[ObjectDetection], wave: list[float] | None) -> None:
    packet = ModalityPacket(
        text=text, audio_samples=wave, detections=detections)
    result = engine.run_multimodal(packet)

    print(f"\n[ACOUSTIC] dominant frequency: "
          f"{result.evidence.acoustic_hz:.1f} Hz "
          f"(magnitude {result.evidence.acoustic_magnitude:.1f})"
          if result.evidence.acoustic_hz is not None else "\n[ACOUSTIC] none")
    print(f"[VISUAL] supplied detections: {result.evidence.detection_labels} "
          f"(detections are supplied, not performed)")
    print(f"[TEXT] tokens: {result.evidence.text_tokens}")
    print(f"[NOVELTY] novel items this cycle: {result.novelty or 'none'}")

    for r in result.reduced:
        print(f"[REDUCE] '{r.surface}' -> "
              f"{'+'.join(r.analysis.morphemes)}"
              + (f"  absolutes={r.absolutes}" if r.absolutes else ""))

    for pv in result.propositions:
        sense = (f" [sense: {pv.chosen_sense.chosen.sense_id}]"
                 if pv.chosen_sense else "")
        print(f"[TEST] '{pv.atom}'{sense}: {pv.verdict.basis} — "
              f"{pv.verdict.detail}")
    for update in result.ledger_updates:
        print(f"[LEDGER] {update.key}: dV={update.delta:+.4f} "
              f"-> weight {update.new_weight:.4f}")
    if result.kl_monitor:
        print(f"[KL MONITOR] {result.kl_monitor.value_bits:.4f} bits "
              f"(prior expectation vs realized outcome; adaptation "
              f"metric, not truth)")
    if result.parse_failure:
        print(f"[PARSE FAILURE] {result.parse_failure.reason}")

    matrix = engine.verify_cell_matrix(result)
    print(f"\n[CELL MATRIX] {matrix['cells_logged']}/{matrix['expected']} "
          f"cells accounted for; complete={matrix['matrix_complete']}; "
          f"consistent={matrix['records_consistent']}")
    print(f"[CELL MATRIX] executed={matrix['summary']['executed']}, "
          f"not_applicable={matrix['summary']['not_applicable']}")


def demo_multimodal() -> None:
    print("=" * 70)
    print("ENGINE demo 1: 'The dog bark' with dog-context evidence")
    print("=" * 70)
    engine = OmniCognitiveEngine()
    _run(engine, "The dog bark",
         [ObjectDetection("dog", 0.94, (10.0, 12.0, 150.0, 200.0))],
         synthetic_wave())
    print("\n[STATE]", engine.state_report())

    print()
    print("=" * 70)
    print("ENGINE demo 2: identical text 'The tree bark' — context flips")
    print("the disambiguation (cortex vs vocal sense)")
    print("=" * 70)
    engine2 = OmniCognitiveEngine()
    _run(engine2, "The tree bark",
         [ObjectDetection("tree", 0.91, (5.0, 8.0, 220.0, 260.0))],
         synthetic_wave(220.0))
    print("\n[STATE]", engine2.state_report())

    print()
    print("=" * 70)
    print("ENGINE demo 3: no context — ambiguity reported, not invented")
    print("=" * 70)
    engine3 = OmniCognitiveEngine()
    _run(engine3, "The dog bark", [], None)
    print("\n[STATE]", engine3.state_report())


def demo_sentence(sentence: str) -> None:
    print("=" * 70)
    print(f"ENGINE: text-only lifecycle — '{sentence}'")
    print("=" * 70)
    engine = OmniCognitiveEngine()
    result = engine.reason_sentence(sentence)
    for pv in result.propositions:
        print(f"[TEST] '{pv.atom}': {pv.verdict.basis} — {pv.verdict.detail}")
    if result.parse_failure:
        print(f"[PARSE FAILURE] {result.parse_failure.reason} "
              f"(unknown words: {result.parse_failure.unknown_words or 'none'})")
    print(f"[NOVELTY] {result.novelty or 'none'}")
    print(f"[GRAPH] verified edges: "
          f"{[e.to_tuple() for e in engine.lifecycle.graph.verified]}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        demo_sentence(" ".join(sys.argv[1:]))
    else:
        demo_multimodal()
