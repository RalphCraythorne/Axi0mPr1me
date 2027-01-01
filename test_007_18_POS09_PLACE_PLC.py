"""Conformance-style tests for PRIME Engine 010 PLACE TEST_ONLY candidate."""
from __future__ import annotations

import copy
import importlib.util
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parent
MODULE_PATH = HERE / "007.18_POS09_PLACE_PLC.py"
SPEC = importlib.util.spec_from_file_location("place_pos09", MODULE_PATH)
place = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(place)


def entry(entry_id, canonical, *, aliases=None, location_type="CITY", parent=None, qualifiers=None):
    return {
        "entry_id": entry_id,
        "canonical_value": canonical,
        "aliases": list(aliases or []),
        "location_type": location_type,
        "parent_location_id": parent,
        "qualifiers": dict(qualifiers or {}),
    }


def build_registry(entries=None, **overrides):
    registry = place.make_test_registry(
        registry_id="REG-LOC-TEST-01",
        registry_version="1.0.0-test",
        snapshot_ref="fixture://location-registry/01",
        entries=copy.deepcopy(entries if entries is not None else default_entries()),
    )
    registry.update(overrides)
    if "content_digest" not in overrides:
        registry["content_digest"] = place.compute_registry_digest(registry)
    return registry


def default_entries():
    return [
        entry("LOC-WORLD", "World", location_type="CONTINENT"),
        entry("LOC-ZA", "South Africa", aliases=["RSA"], location_type="COUNTRY", parent="LOC-WORLD", qualifiers={"country_id": "LOC-ZA"}),
        entry("LOC-ZA-WC", "Western Cape", location_type="ADMIN1", parent="LOC-ZA", qualifiers={"country_id": "LOC-ZA", "admin1_id": "LOC-ZA-WC"}),
        entry("LOC-ZA-CPT", "Cape Town", aliases=["Kaapstad"], location_type="CITY", parent="LOC-ZA-WC", qualifiers={"country_id": "LOC-ZA", "admin1_id": "LOC-ZA-WC"}),
        entry("LOC-FR", "France", location_type="COUNTRY", parent="LOC-WORLD", qualifiers={"country_id": "LOC-FR"}),
        entry("LOC-US", "United States", aliases=["USA"], location_type="COUNTRY", parent="LOC-WORLD", qualifiers={"country_id": "LOC-US"}),
        entry("LOC-PARIS-FR", "Paris", location_type="CITY", parent="LOC-FR", qualifiers={"country_id": "LOC-FR", "admin1_id": "LOC-ILE-DE-FRANCE"}),
        entry("LOC-PARIS-US", "Paris", location_type="CITY", parent="LOC-US", qualifiers={"country_id": "LOC-US", "admin1_id": "LOC-TX"}),
    ]


def mention(surface, *, mention_id="M1", source_ref="SRC-1", source_span=None, context=None, explicit_id=None):
    value = {"mention_id": mention_id, "surface_text": surface, "source_ref": source_ref}
    if source_span is not None:
        value["source_span"] = source_span
    if context is not None:
        value["context"] = context
    if explicit_id is not None:
        value["explicit_location_id"] = explicit_id
    return value


def request(mentions=None, registry=None, **overrides):
    value = {
        "canonical_engine_id": 10,
        "canonical_step_no": 9,
        "profile": "TEST_ONLY",
        "mentions": copy.deepcopy(mentions if mentions is not None else [mention("Cape Town")]),
        "registry": copy.deepcopy(registry if registry is not None else build_registry()),
    }
    value.update(overrides)
    return value


class TestPlaceIdentityAndContract(unittest.TestCase):
    def setUp(self):
        self.engine = place.LocationResolver()

    def test_001_canonical_identity(self):
        self.assertEqual(place.CANONICAL_ENGINE_ID, 10)
        self.assertEqual(place.CANONICAL_STEP_NO, 9)
        self.assertEqual(place.ENGINE_NAME, "PLACE")
        self.assertEqual(place.ENGINE_CLASS, "SKILL")

    def test_002_binding_class(self):
        self.assertEqual(place.IMPLEMENTATION_CLASS, "LocationResolver")
        self.assertEqual(self.engine.NAME, "PLACE")

    def test_003_wrong_engine_id_rejected(self):
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(canonical_engine_id=9))
        self.assertEqual(ctx.exception.code, "ENGINE_ID_MISMATCH")

    def test_004_wrong_position_rejected(self):
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(canonical_step_no=10))
        self.assertEqual(ctx.exception.code, "STEP_OUT_OF_ORDER")

    def test_005_non_test_profile_rejected(self):
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(profile="PRODUCTION"))
        self.assertEqual(ctx.exception.code, "ENGINE_CONTRACT_VIOLATION")

    def test_006_empty_mentions_uses_mssv_error(self):
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(mentions=[]))
        self.assertEqual(ctx.exception.code, "INPUT_EMPTY")

    def test_007_unknown_request_field_rejected(self):
        payload = request()
        payload["write_ledger"] = True
        with self.assertRaises(place.PlaceError):
            self.engine.execute(payload)

    def test_008_duplicate_mention_ids_rejected(self):
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(mentions=[mention("Cape Town", mention_id="X"), mention("Paris", mention_id="X")]))

    def test_009_missing_source_reference_rejected(self):
        value = mention("Cape Town")
        value.pop("source_ref")
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(mentions=[value]))

    def test_010_empty_surface_rejected(self):
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(mentions=[mention("")]))


class TestPlaceResolution(unittest.TestCase):
    def setUp(self):
        self.engine = place.LocationResolver()

    def resolve(self, m, registry=None):
        return self.engine.execute(request([m], registry)).get("resolutions", [])[0]

    def test_011_unique_canonical_location_resolves(self):
        result = self.resolve(mention("Cape Town"))
        self.assertEqual(result["status"], "RESOLVED")
        self.assertEqual(result["location_id"], "LOC-ZA-CPT")
        self.assertEqual(result["canonical_location_value"], "Cape Town")

    def test_012_registered_alias_resolves_exactly(self):
        result = self.resolve(mention("Kaapstad"))
        self.assertEqual(result["status"], "RESOLVED")
        self.assertEqual(result["matched_by"], "REGISTERED_ALIAS")

    def test_013_duplicate_city_name_is_ambiguous(self):
        result = self.resolve(mention("Paris"))
        self.assertEqual(result["status"], "AMBIGUOUS")
        self.assertIsNone(result["location_id"])
        self.assertEqual(result["candidate_location_ids"], ["LOC-PARIS-FR", "LOC-PARIS-US"])

    def test_014_context_disambiguates_duplicate_name(self):
        result = self.resolve(mention("Paris", context={"country_id": "LOC-FR"}))
        self.assertEqual(result["status"], "RESOLVED")
        self.assertEqual(result["location_id"], "LOC-PARIS-FR")

    def test_015_explicit_id_crosscheck_disambiguates(self):
        result = self.resolve(mention("Paris", explicit_id="LOC-PARIS-US"))
        self.assertEqual(result["status"], "RESOLVED")
        self.assertEqual(result["location_id"], "LOC-PARIS-US")
        self.assertTrue(result["matched_by"].startswith("EXPLICIT_ID_CROSSCHECK:"))

    def test_016_no_exact_match_unresolved(self):
        result = self.resolve(mention("Cape Town South Africa"))
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertIsNone(result["location_id"])
        self.assertEqual(result["reason"], "NO_EXACT_MATCH")

    def test_017_case_change_does_not_match(self):
        result = self.resolve(mention("cape town"))
        self.assertEqual(result["status"], "UNRESOLVED")

    def test_018_substring_does_not_match(self):
        result = self.resolve(mention("Town"))
        self.assertEqual(result["status"], "UNRESOLVED")

    def test_019_whitespace_is_not_trimmed(self):
        result = self.resolve(mention(" Cape Town "))
        self.assertEqual(result["status"], "UNRESOLVED")

    def test_020_unicode_is_not_normalized(self):
        entries = default_entries() + [entry("LOC-CAFE", "Café", location_type="LOCALITY")]
        registry = build_registry(entries)
        decomposed = "Cafe\u0301"
        result = self.resolve(mention(decomposed), registry)
        self.assertEqual(result["status"], "UNRESOLVED")

    def test_021_context_contradiction_does_not_resolve(self):
        result = self.resolve(mention("Cape Town", context={"country_id": "LOC-US"}))
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["reason"], "CONTEXT_CONTRADICTION")
        self.assertIsNone(result["location_id"])

    def test_022_missing_registry_qualifier_does_not_become_match(self):
        entries = [entry("LOC-PORT", "Portland", location_type="CITY", qualifiers={})]
        result = self.resolve(mention("Portland", context={"country_id": "LOC-US"}), build_registry(entries))
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["reason"], "CONTEXT_NOT_DECLARED")
        self.assertEqual(result["missing_context_keys"], ["country_id"])

    def test_023_explicit_id_not_found_is_conflict(self):
        result = self.resolve(mention("Cape Town", explicit_id="LOC-NOT-THERE"))
        self.assertEqual(result["status"], "CONFLICT")
        self.assertEqual(result["reason"], "EXPLICIT_ID_NOT_FOUND")

    def test_024_explicit_id_wrong_name_is_conflict(self):
        result = self.resolve(mention("Johannesburg", explicit_id="LOC-ZA-CPT"))
        self.assertEqual(result["status"], "CONFLICT")
        self.assertEqual(result["reason"], "EXPLICIT_ID_NAME_MISMATCH")

    def test_025_explicit_id_context_mismatch_is_conflict(self):
        result = self.resolve(mention("Cape Town", context={"country_id": "LOC-US"}, explicit_id="LOC-ZA-CPT"))
        self.assertEqual(result["status"], "CONFLICT")
        self.assertEqual(result["reason"], "EXPLICIT_ID_CONTEXT_CONFLICT")

    def test_026_explicit_id_missing_context_metadata_unresolved(self):
        entries = [entry("LOC-PORT", "Portland", location_type="CITY", qualifiers={})]
        result = self.resolve(mention("Portland", context={"country_id": "LOC-US"}, explicit_id="LOC-PORT"), build_registry(entries))
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["reason"], "EXPLICIT_ID_CONTEXT_NOT_DECLARED")

    def test_027_multiple_mentions_preserve_order(self):
        results = self.engine.execute(request([mention("Cape Town", mention_id="A"), mention("Paris", mention_id="B")]))
        self.assertEqual([r["mention_id"] for r in results["resolutions"]], ["A", "B"])

    def test_028_source_reference_and_span_preserved(self):
        span = {"unit": "CODEPOINT", "start": 12, "end": 21, "source_digest": "a" * 64}
        result = self.resolve(mention("Cape Town", source_ref="RAW:001", source_span=span))
        self.assertEqual(result["source_ref"], "RAW:001")
        self.assertEqual(result["source_span"], span)

    def test_029_context_is_preserved_without_enrichment(self):
        context = {"country_id": "LOC-ZA"}
        result = self.resolve(mention("Cape Town", context=context))
        self.assertEqual(result["context"], context)
        self.assertEqual(result["context_status"], "EXPLICIT")
        self.assertNotIn("inferred_country", result["context"])

    def test_030_source_span_not_mutated(self):
        span = {"unit": "BYTE", "start": 0, "end": 9}
        original = mention("Cape Town", source_span=span)
        before = copy.deepcopy(original)
        self.resolve(original)
        self.assertEqual(original, before)


class TestPlaceRegistryIntegrity(unittest.TestCase):
    def setUp(self):
        self.engine = place.LocationResolver()

    def execute_with_registry(self, registry):
        return self.engine.execute(request(registry=registry))

    def test_031_registry_digest_bound_into_output(self):
        registry = build_registry()
        result = self.engine.execute(request(registry=registry))
        self.assertEqual(result["registry_binding"]["content_digest"], registry["content_digest"])

    def test_032_registry_row_order_does_not_change_digest_or_output(self):
        first = build_registry()
        second_entries = list(reversed(default_entries()))
        second = build_registry(second_entries)
        self.assertEqual(first["content_digest"], second["content_digest"])
        a = self.engine.execute(request(registry=first))
        b = self.engine.execute(request(registry=second))
        self.assertEqual(a["output_digest"], b["output_digest"])

    def test_033_alias_order_does_not_change_digest(self):
        entries_a = default_entries()
        entries_b = default_entries()
        entries_b[1]["aliases"] = list(reversed(entries_b[1]["aliases"]))
        self.assertEqual(build_registry(entries_a)["content_digest"], build_registry(entries_b)["content_digest"])

    def test_034_registry_tamper_fails_digest(self):
        registry = build_registry()
        registry["entries"][0]["canonical_value"] = "Not World"
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(registry=registry))
        self.assertEqual(ctx.exception.code, "ENGINE_CONTRACT_VIOLATION")

    def test_035_production_registry_rejected(self):
        registry = build_registry()
        registry["approval_state"] = "APPROVED"
        registry["content_digest"] = place.compute_registry_digest(registry)
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(registry=registry))
        self.assertEqual(ctx.exception.code, "AUTHORITY_UNRESOLVED")

    def test_036_unknown_schema_version_rejected(self):
        registry = build_registry()
        registry["schema_version"] = "9.9"
        registry["content_digest"] = place.compute_registry_digest(registry)
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(registry=registry))
        self.assertEqual(ctx.exception.code, "AUTHORITY_UNRESOLVED")

    def test_037_duplicate_entry_id_rejected(self):
        entries = default_entries()
        entries.append(copy.deepcopy(entries[0]))
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(registry=build_registry(entries)))

    def test_038_unknown_parent_rejected(self):
        entries = [entry("LOC-X", "X", parent="MISSING")]
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(registry=build_registry(entries)))

    def test_039_parent_cycle_rejected(self):
        entries = [
            entry("LOC-A", "A", parent="LOC-B"),
            entry("LOC-B", "B", parent="LOC-A"),
        ]
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(registry=build_registry(entries)))

    def test_040_non_nfc_registry_value_rejected(self):
        entries = [entry("LOC-E", "Cafe\u0301")]
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(registry=build_registry(entries)))

    def test_041_duplicate_alias_inside_entry_rejected(self):
        entries = [entry("LOC-X", "X", aliases=["Alias", "Alias"])]
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request(registry=build_registry(entries)))

    def test_042_unregistered_unknown_context_not_guessed(self):
        result = self.engine.execute(request([mention("Cape Town", context={"jurisdiction": "J-1"})]))["resolutions"][0]
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["missing_context_keys"], ["jurisdiction"])


class TestPlaceDeterminismAndBoundaries(unittest.TestCase):
    def setUp(self):
        self.engine = place.LocationResolver()

    def test_043_same_pinned_inputs_same_output(self):
        payload = request([mention("Cape Town"), mention("Paris", mention_id="M2")])
        first = self.engine.execute(copy.deepcopy(payload))
        second = self.engine.execute(copy.deepcopy(payload))
        self.assertEqual(first, second)

    def test_044_output_digest_recomputes(self):
        output = self.engine.execute(request())
        digest = output.pop("output_digest")
        actual = place._sha256_hex(place._canonical_json_bytes(output))
        self.assertEqual(digest, actual)

    def test_045_no_record_fields_are_written(self):
        result = self.engine.execute(request())
        self.assertNotIn("record", result)
        self.assertNotIn("SEQUENCE", result)
        self.assertNotIn("MODE", result)

    def test_046_no_truth_or_source_authenticity_claim(self):
        result = self.engine.execute(request())
        self.assertEqual(result["claims"]["truth_assessment"], "NOT_PERFORMED")
        self.assertEqual(result["claims"]["source_authenticity"], "NOT_ASSESSED")

    def test_047_no_context_inference(self):
        result = self.engine.execute(request())["resolutions"][0]
        self.assertEqual(result["context"], {})
        self.assertEqual(result["context_status"], "NOT_SUPPLIED")

    def test_048_binary_float_rejected(self):
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request([mention("Cape Town", source_span={"start": 0.5})]))

    def test_049_non_json_span_rejected(self):
        with self.assertRaises(place.PlaceError):
            self.engine.execute(request([mention("Cape Town", source_span=object())]))

    def test_050_registry_alias_collision_remains_ambiguous(self):
        entries = default_entries() + [entry("LOC-CAPE-ALIAS", "Another Place", aliases=["Kaapstad"])]
        result = self.engine.execute(request([mention("Kaapstad")], build_registry(entries)))["resolutions"][0]
        self.assertEqual(result["status"], "AMBIGUOUS")
        self.assertEqual(result["candidate_location_ids"], ["LOC-CAPE-ALIAS", "LOC-ZA-CPT"])

    def test_051_unhashable_location_type_rejected_as_contract_error(self):
        entries = [entry("LOC-X", "X")]
        entries[0]["location_type"] = ["CITY"]
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(registry=build_registry(entries)))
        self.assertEqual(ctx.exception.code, "ENGINE_CONTRACT_VIOLATION")

    def test_052_mention_count_limit_is_enforced(self):
        mentions = [mention("Cape Town", mention_id=f"M-{i}") for i in range(place.MAX_MENTIONS_PER_CALL + 1)]
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(mentions))
        self.assertEqual(ctx.exception.code, "ENGINE_CONTRACT_VIOLATION")

    def test_053_registry_entry_limit_is_enforced(self):
        entries = [entry(f"LOC-{i}", f"Location {i}") for i in range(place.MAX_REGISTRY_ENTRIES + 1)]
        # Limit is checked before per-entry traversal; digest generation is still fixture work.
        registry = {
            "schema_id": place.REGISTRY_SCHEMA_ID,
            "schema_version": place.REGISTRY_SCHEMA_VERSION,
            "registry_id": "REG-LIMIT",
            "registry_version": "1",
            "canonicalization_id": place.REGISTRY_CANONICALIZATION_ID,
            "snapshot_ref": "fixture://limit",
            "approval_state": "TEST_ONLY_FIXTURE",
            "entries": entries,
        }
        registry["content_digest"] = place.compute_registry_digest(registry)
        with self.assertRaises(place.PlaceError) as ctx:
            self.engine.execute(request(registry=registry))
        self.assertEqual(ctx.exception.code, "ENGINE_CONTRACT_VIOLATION")


if __name__ == "__main__":
    unittest.main(verbosity=2)
