# Item 009 contract proposal — Engine 025 DEDUCE

**Status:** PROPOSED_NOT_RATIFIED. **Authority:** Item 005 MSSV V2.0.0 only. **Profile:** TEST_ONLY.

## Canonical identity

- Engine ID: `025`
- Name/acronym: `DEDUCE/DDC`
- Firing position: `25`
- Class: `SKILL`
- Candidate implementation class: `SoundDeduction`
- Proposed source filename: `007.025.001_DEDUCE_DDC.py`
- Item 007 file allocation: NOT_VERIFIED.
- Item 009 contract/test allocations: NOT_ALLOCATED / NOT_VERIFIED. No official IDs are asserted.

## Purpose

Derive only conclusions entailed by explicit premises and declared Horn rules.

## Normative constraints and candidate choices

The candidate preserves the canonical ten-field record and never adds fields to it. It operates on explicit external request/result envelopes. It validates identity and firing position, fails closed for malformed or unsupported requests, and uses deterministic local serialization for TEST_ONLY hashes. It does not assert that integrity hashes authenticate source identity, signer authority, reviewer identity, or truth.

The detailed request/result shapes, controlled registry requirements, exact semantics, error vocabulary, resource limits, idempotency, persistence, event emission and dispatcher binding remain to be ratified by Item 009 and reconciled with the real runtime adapter. Where this candidate uses a local policy, fixture, finite JSON profile or method name, that is an implementation choice only.

## Required tests before ratification

1. Identity, name, class and position are exact; wrong identity fails closed.
2. Input types, missing/extra keys, duplicate IDs and invalid values are rejected.
3. Determinism is tested against pinned request bytes and policy versions.
4. Output binds source references, policy/ruleset versions and relevant digests.
5. No in-place mutation of the ten-field record, MODE promotion, ledger commit or production side effect occurs.
6. Unknown, ambiguous, incomplete and unsupported inputs remain held/rejected rather than guessed.
7. Windows and POSIX supported-runtime tests are run against the exact approved source bytes.
8. Actual dispatcher, ARC persistence, LOG and independent read-back are tested before binding qualification.

## Non-claims

This proposal is not a ratified contract, official Item 009 test, approved Item 007 allocation, dispatcher binding, ARC evidence, production implementation or qualification decision.
