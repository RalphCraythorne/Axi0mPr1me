""" 
FILE ID: NOT_ALLOCATED — local TEST_ONLY conformance-style test module.
CANONICAL FILENAME: test_name_engine_015_testonly.py
TITLE: PRIME engine 015 NAME — TEST_ONLY conformance tests
PURPOSE: Exercise exact identity resolution, hold/conflict cases, determinism and profile boundaries.
VERSION: 0.1.0-test-only
STATUS: TEST_ONLY — NOT AN ITEM009-ALLOCATED OR RATIFIED TEST FILE.
SPECIFICATION AUTHORITY: Item005 MSSV V2.0.0 OWNER-RATIFIED; crosswalk binding proposal.
IMPLEMENTATION UNDER TEST: NAME_ENGINE_015_TEST_ONLY.py; SHA-256 recorded in PACKAGE_STATUS.json.
CREATED DATE: 2026-12-31; Africa/Johannesburg.
SIDE EFFECTS: unittest only; temp-free and network-free.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("prime_name_engine_015_candidate", HERE / "NAME_ENGINE_015_TEST_ONLY.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load NAME_ENGINE_015_TEST_ONLY.py")
MODULE = importlib.util.module_from_spec(SPEC)
import sys
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

EntityEntry = MODULE.EntityEntry
EntityRegistrySnapshot = MODULE.EntityRegistrySnapshot
EntityMention = MODULE.EntityMention
EntityIdentifier = MODULE.EntityIdentifier
EngineError = MODULE.EngineError


def fixture_registry(*, entries=None, version="v1"):
    if entries is None:
        entries = (
            EntityEntry("ORG:ACME", "Acme Corporation", aliases=("Acme", "ACME"), entity_type="ORGANISATION", qualifiers={"country": "ZA"}),
            EntityEntry("PERS:001", "Jordan Lee", aliases=("J. Lee",), entity_type="PERSON", qualifiers={"country": "ZA"}),
            EntityEntry("PERS:002", "Jordan Lee", aliases=("J. Lee",), entity_type="PERSON", qualifiers={"country": "US"}),
            EntityEntry("LOC:CPT", "Cape Town", aliases=("Mother City",), entity_type="PLACE", qualifiers={"country": "ZA"}),
        )
    return EntityRegistrySnapshot("TEST-ENTITY-REGISTRY", version, f"fixture://registry/{version}", tuple(entries))


def mention(name, *, mention_id="m-1", source_ref="fixture://source/s-1", source_span=(0, 5), context=None, explicit=None):
    return EntityMention(
        mention_id=mention_id,
        surface_text=name,
        source_ref=source_ref,
        source_span=source_span,
        context=context or {},
        explicit_entity_id=explicit,
    )


class NameEngineIdentityTests(unittest.TestCase):
    def test_canonical_identity_and_position(self):
        engine = EntityIdentifier(fixture_registry())
        self.assertEqual(engine.canonical_engine_id, "015")
        self.assertEqual(engine.canonical_engine_name, "NAME")
        self.assertEqual(engine.canonical_step_no, 8)
        self.assertEqual(engine.engine_class, "SKILL")
        self.assertEqual(engine.implementation_class, "EntityIdentifier")

    def test_exact_canonical_name_resolves(self):
        result = EntityIdentifier(fixture_registry()).identify([mention("Acme Corporation")])
        row = result.resolutions[0]
        self.assertEqual((row.status, row.entity_id, row.matched_by), ("RESOLVED", "ORG:ACME", "EXACT_CANONICAL_NAME"))

    def test_exact_alias_resolves(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Acme")]).resolutions[0]
        self.assertEqual((row.status, row.entity_id, row.matched_by), ("RESOLVED", "ORG:ACME", "EXACT_REGISTERED_ALIAS"))

    def test_explicit_id_cross_checked_with_canonical_name(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Acme Corporation", explicit="ORG:ACME")]).resolutions[0]
        self.assertEqual(row.status, "RESOLVED")
        self.assertEqual(row.entity_id, "ORG:ACME")
        self.assertTrue(row.matched_by.startswith("EXPLICIT_ID_AND_"))

    def test_explicit_id_cross_checked_with_alias(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Acme", explicit="ORG:ACME")]).resolutions[0]
        self.assertEqual(row.status, "RESOLVED")
        self.assertEqual(row.entity_id, "ORG:ACME")

    def test_same_name_without_context_is_ambiguous(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Jordan Lee")]).resolutions[0]
        self.assertEqual(row.status, "AMBIGUOUS")
        self.assertIsNone(row.entity_id)
        self.assertEqual(row.candidate_entity_ids, ("PERS:001", "PERS:002"))

    def test_context_disambiguates_registered_candidates(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Jordan Lee", context={"country": "ZA"})]).resolutions[0]
        self.assertEqual((row.status, row.entity_id), ("RESOLVED", "PERS:001"))

    def test_alias_collision_remains_ambiguous(self):
        registry = fixture_registry(entries=(
            EntityEntry("X:1", "First Entity", aliases=("Common Label",)),
            EntityEntry("X:2", "Second Entity", aliases=("Common Label",)),
        ))
        row = EntityIdentifier(registry).identify([mention("Common Label")]).resolutions[0]
        self.assertEqual(row.status, "AMBIGUOUS")
        self.assertEqual(row.candidate_entity_ids, ("X:1", "X:2"))

    def test_context_that_conflicts_with_all_candidates_is_unresolved(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Jordan Lee", context={"country": "CA"})]).resolutions[0]
        self.assertEqual(row.status, "UNRESOLVED")
        self.assertIsNone(row.entity_id)

    def test_unknown_text_is_unresolved_and_not_created(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Unregistered Individual")]).resolutions[0]
        self.assertEqual(row.status, "UNRESOLVED")
        self.assertIsNone(row.entity_id)
        self.assertEqual(row.candidate_entity_ids, ())

    def test_unknown_explicit_id_is_conflict(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Acme", explicit="ORG:MISSING")]).resolutions[0]
        self.assertEqual(row.status, "CONFLICT")
        self.assertIsNone(row.entity_id)

    def test_explicit_id_name_mismatch_is_conflict(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Cape Town", explicit="ORG:ACME")]).resolutions[0]
        self.assertEqual(row.status, "CONFLICT")
        self.assertIsNone(row.entity_id)

    def test_explicit_id_context_mismatch_is_conflict(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Jordan Lee", context={"country": "ZA"}, explicit="PERS:002")]).resolutions[0]
        self.assertEqual(row.status, "CONFLICT")
        self.assertIsNone(row.entity_id)


class NameEngineDeterminismAndIntegrityTests(unittest.TestCase):
    def test_registry_order_does_not_change_digest(self):
        entries = fixture_registry().entries
        first = fixture_registry(entries=entries)
        second = fixture_registry(entries=tuple(reversed(entries)))
        self.assertEqual(first.content_digest, second.content_digest)

    def test_identification_digest_is_repeatable(self):
        registry = fixture_registry()
        engine = EntityIdentifier(registry)
        inputs = [mention("Acme", mention_id="one"), mention("Jordan Lee", mention_id="two", context={"country": "US"})]
        self.assertEqual(engine.identify(inputs).result_digest, engine.identify(inputs).result_digest)

    def test_registry_version_is_bound_into_result_digest(self):
        inputs = [mention("Acme")]
        first = EntityIdentifier(fixture_registry(version="v1")).identify(inputs)
        second = EntityIdentifier(fixture_registry(version="v2")).identify(inputs)
        self.assertNotEqual(first.result_digest, second.result_digest)

    def test_result_digest_recomputes(self):
        result = EntityIdentifier(fixture_registry()).identify([mention("Acme")])
        import hashlib
        import json
        material = result.to_dict()
        supplied = material.pop("result_digest")
        payload = json.dumps(
            material,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        # Result digest is over the result material before the digest field is attached.
        # The implementation also binds registry metadata and resolutions exactly as returned.
        expected = hashlib.sha256(payload).hexdigest()
        self.assertEqual(supplied, expected)

    def test_input_order_is_preserved(self):
        result = EntityIdentifier(fixture_registry()).identify([
            mention("Acme", mention_id="first"),
            mention("Cape Town", mention_id="second"),
        ])
        self.assertEqual([row.mention_id for row in result.resolutions], ["first", "second"])

    def test_candidate_ids_are_sorted(self):
        registry = fixture_registry(entries=(
            EntityEntry("Z:9", "Shared"),
            EntityEntry("A:1", "Shared"),
        ))
        row = EntityIdentifier(registry).identify([mention("Shared")]).resolutions[0]
        self.assertEqual(row.candidate_entity_ids, ("A:1", "Z:9"))

    def test_source_lineage_is_carried_through(self):
        row = EntityIdentifier(fixture_registry()).identify([
            mention("Acme", source_ref="raw://sha256/abc", source_span=(12, 16))
        ]).resolutions[0]
        self.assertEqual(row.source_ref, "raw://sha256/abc")
        self.assertEqual(row.source_span, (12, 16))

    def test_original_mention_is_not_mutated(self):
        value = mention("Acme", context={"country": "ZA"})
        before = value.to_dict()
        EntityIdentifier(fixture_registry()).identify([value])
        self.assertEqual(value.to_dict(), before)

    def test_case_mismatch_does_not_silently_fold(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("acme")]).resolutions[0]
        self.assertEqual(row.status, "UNRESOLVED")

    def test_whitespace_mismatch_does_not_silently_trim(self):
        row = EntityIdentifier(fixture_registry()).identify([mention(" Acme")]).resolutions[0]
        self.assertEqual(row.status, "UNRESOLVED")

    def test_no_substring_or_fuzzy_match(self):
        row = EntityIdentifier(fixture_registry()).identify([mention("Acme Corp")]).resolutions[0]
        self.assertEqual(row.status, "UNRESOLVED")

    def test_unicode_is_preserved_without_normalization(self):
        composed = "Caf\u00e9"
        decomposed = "Cafe\u0301"
        registry = fixture_registry(entries=(EntityEntry("X:CAFE", composed),))
        row = EntityIdentifier(registry).identify([mention(decomposed)]).resolutions[0]
        self.assertEqual(row.status, "UNRESOLVED")
        self.assertEqual(mention(decomposed).surface_text, decomposed)


class NameEngineFailClosedTests(unittest.TestCase):
    def test_empty_mentions_uses_registered_input_empty_error(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry()).identify([])
        self.assertEqual(caught.exception.error_code, "INPUT_EMPTY")

    def test_duplicate_mention_ids_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry()).identify([mention("Acme", mention_id="same"), mention("Cape Town", mention_id="same")])
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_non_mention_input_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry()).identify([{"text": "Acme"}])
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_duplicate_registry_ids_rejected(self):
        with self.assertRaises(EngineError) as caught:
            fixture_registry(entries=(EntityEntry("DUP", "One"), EntityEntry("DUP", "Two")))
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_duplicate_alias_in_same_entry_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityEntry("X:1", "Canonical", aliases=("Alias", "Alias"))
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_unapproved_registry_not_accepted(self):
        registry = EntityRegistrySnapshot("R", "v1", "fixture://r", (EntityEntry("X:1", "X"),), approval_state="UNAPPROVED")
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(registry)
        self.assertEqual(caught.exception.error_code, "AUTHORITY_UNRESOLVED")

    def test_production_profile_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry(), execution_profile="PRODUCTION")
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_dry_run_profile_not_claimed_or_accepted(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry(), execution_profile="DRY_RUN")
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_wrong_engine_id_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry(), engine_id="014")
        self.assertEqual(caught.exception.error_code, "ENGINE_ID_MISMATCH")

    def test_wrong_step_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry(), step_no=15)
        self.assertEqual(caught.exception.error_code, "STEP_OUT_OF_ORDER")

    def test_registry_without_entries_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityRegistrySnapshot("R", "v1", "fixture://r", ())
        self.assertEqual(caught.exception.error_code, "AUTHORITY_UNRESOLVED")

    def test_bad_source_span_rejected(self):
        with self.assertRaises(EngineError) as caught:
            mention("Acme", source_span=(4, 4))
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_missing_source_reference_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityMention("m", "Acme", "")
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_noniterable_mentions_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityIdentifier(fixture_registry()).identify(None)
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")


    def test_aliases_must_be_a_sequence_not_a_string(self):
        with self.assertRaises(EngineError) as caught:
            EntityEntry("X:1", "Canonical", aliases="Alias")
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_noniterable_registry_entries_rejected(self):
        with self.assertRaises(EngineError) as caught:
            EntityRegistrySnapshot("R", "v1", "fixture://r", None)
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

if __name__ == "__main__":
    unittest.main(verbosity=2)
