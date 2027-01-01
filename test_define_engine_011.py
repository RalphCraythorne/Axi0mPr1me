from __future__ import annotations

import copy
import unittest

from DEFINE_ENGINE_011_TEST_ONLY import (
    CANONICAL_ENGINE_ID,
    CANONICAL_ENGINE_NAME,
    ENGINE_CLASS,
    FIRING_POSITION,
    DefinitionRegistry,
    DefinitionRegistryError,
)

AS_OF = "2026-12-31T12:00:00Z"


def entry(
    definition_id="DEF-BANK-GLOBAL-1",
    term_id="TERM-BANK",
    term_text="bank",
    meaning="A financial institution.",
    version="1.0.0",
    language="en",
    scope="GLOBAL",
    approval="APPROVED",
    start="2020-01-01T00:00:00Z",
    end=None,
    supersedes=None,
):
    return {
        "definition_id": definition_id,
        "term_id": term_id,
        "term_text": term_text,
        "meaning": meaning,
        "definition_version": version,
        "language": language,
        "scope_id": scope,
        "approval_state": approval,
        "effective_from": start,
        "effective_to": end,
        "supersedes_definition_id": supersedes,
    }


def snapshot(entries=None):
    return {
        "registry_id": "TEST-DEFINE-REGISTRY",
        "registry_version": "0.1.0",
        "snapshot_status": "TEST_ONLY_FIXTURE",
        "entries": list(entries if entries is not None else [entry()]),
    }


def request(**overrides):
    result = {
        "term_text": "bank",
        "term_id": "TERM-BANK",
        "language": "en",
        "as_of": AS_OF,
        "source_ref": "WORD-TOKEN-0001",
        "mode": 0,
    }
    result.update(overrides)
    return result


class DefineEngineIdentityTests(unittest.TestCase):
    def test_canonical_identity_and_position(self):
        self.assertEqual(CANONICAL_ENGINE_ID, "011")
        self.assertEqual(CANONICAL_ENGINE_NAME, "DEFINE")
        self.assertEqual(FIRING_POSITION, 7)
        self.assertEqual(ENGINE_CLASS, "SKILL")

    def test_describe_marks_test_only_and_read_only(self):
        engine = DefinitionRegistry(snapshot())
        meta = engine.describe()
        self.assertFalse(meta["field_mutation"])
        self.assertFalse(meta["registry_mutation"])
        self.assertFalse(meta["production_qualified"])
        self.assertEqual(meta["execution_profile"], "TEST_ONLY")

    def test_definition_registry_is_read_only_interface(self):
        engine = DefinitionRegistry(snapshot())
        self.assertFalse(hasattr(engine, "define"))
        self.assertFalse(hasattr(engine, "approve"))
        self.assertFalse(hasattr(engine, "revoke"))
        self.assertFalse(hasattr(engine, "write"))


class DefineResolutionTests(unittest.TestCase):
    def setUp(self):
        self.engine = DefinitionRegistry(snapshot())

    def test_exact_approved_version_resolves(self):
        result = self.engine.execute(request())
        self.assertEqual(result["arc_slot_outcome"], "FIRED")
        self.assertEqual(result["resolution_status"], "RESOLVED")
        self.assertEqual(result["definition"]["definition_id"], "DEF-BANK-GLOBAL-1")
        self.assertEqual(result["definition"]["meaning"], "A financial institution.")

    def test_exact_term_id_and_text_are_both_bound(self):
        result = self.engine.execute(request(term_text="Bank"))
        self.assertEqual(result["resolution_status"], "UNRESOLVED")
        self.assertEqual(result["reason_code"], "NO_DEFINITION_FOR_EXACT_TERM")

    def test_unknown_term_is_unresolved_not_fabricated(self):
        result = self.engine.execute(request(term_id="TERM-UNKNOWN", term_text="unknown"))
        self.assertEqual(result["resolution_status"], "UNRESOLVED")
        self.assertIsNone(result["definition"])
        self.assertEqual(result["candidate_definition_ids"], [])

    def test_term_id_text_mismatch_does_not_fall_back(self):
        result = self.engine.execute(request(term_id="TERM-OTHER"))
        self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_unapproved_candidate_is_not_resolved(self):
        engine = DefinitionRegistry(snapshot([entry(approval="CANDIDATE")]))
        result = engine.execute(request())
        self.assertEqual(result["resolution_status"], "UNRESOLVED")
        self.assertEqual(result["reason_code"], "NO_APPROVED_ACTIVE_DEFINITION")

    def test_rejected_revoked_and_superseded_entries_are_not_resolved(self):
        for state in ("REJECTED", "REVOKED", "SUPERSEDED"):
            with self.subTest(state=state):
                engine = DefinitionRegistry(snapshot([entry(approval=state)]))
                result = engine.execute(request())
                self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_future_definition_is_not_active(self):
        engine = DefinitionRegistry(snapshot([entry(start="2027-01-01T00:00:00Z")]))
        result = engine.execute(request())
        self.assertEqual(result["resolution_status"], "UNRESOLVED")
        self.assertEqual(result["reason_code"], "NO_DEFINITION_ACTIVE_AT_AS_OF")

    def test_expired_definition_is_not_active(self):
        engine = DefinitionRegistry(snapshot([entry(end="2026-01-01T00:00:00Z")]))
        result = engine.execute(request())
        self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_effective_interval_is_start_inclusive_end_exclusive(self):
        engine = DefinitionRegistry(snapshot([entry(start="2026-01-01T00:00:00Z", end=AS_OF)]))
        result = engine.execute(request())
        self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_domain_specific_entry_not_guessed_before_domain_assignment(self):
        engine = DefinitionRegistry(snapshot([entry(scope="DOM-001")]))
        result = engine.execute(request())
        self.assertEqual(result["resolution_status"], "UNRESOLVED")
        self.assertEqual(result["reason_code"], "NO_DEFINITION_FOR_SCOPE")

    def test_explicit_domain_selects_only_matching_domain_entry(self):
        engine = DefinitionRegistry(snapshot([entry(scope="DOM-001")]))
        result = engine.execute(request(domain_id="DOM-001"))
        self.assertEqual(result["resolution_status"], "RESOLVED")

    def test_nonmatching_domain_is_unresolved(self):
        engine = DefinitionRegistry(snapshot([entry(scope="DOM-001")]))
        result = engine.execute(request(domain_id="DOM-002"))
        self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_global_and_domain_entries_are_ambiguous_without_precedence(self):
        engine = DefinitionRegistry(snapshot([
            entry(definition_id="DEF-GLOBAL", scope="GLOBAL"),
            entry(definition_id="DEF-DOM", scope="DOM-001", meaning="An area of land."),
        ]))
        result = engine.execute(request(domain_id="DOM-001"))
        self.assertEqual(result["resolution_status"], "AMBIGUOUS")
        self.assertEqual(result["candidate_definition_ids"], ["DEF-DOM", "DEF-GLOBAL"])
        self.assertIsNone(result["definition"])

    def test_multiple_active_approved_definitions_same_scope_are_conflict(self):
        engine = DefinitionRegistry(snapshot([
            entry(definition_id="DEF-1"),
            entry(definition_id="DEF-2", version="2.0.0", meaning="Another meaning."),
        ]))
        result = engine.execute(request())
        self.assertEqual(result["resolution_status"], "CONFLICT")
        self.assertEqual(result["reason_code"], "OVERLAPPING_APPROVED_VERSIONS")

    def test_language_is_exact(self):
        result = self.engine.execute(request(language="EN"))
        self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_no_casefold_or_whitespace_rewrite(self):
        for text in ("Bank", " bank", "bank ", "BANK"):
            with self.subTest(text=text):
                result = self.engine.execute(request(term_text=text))
                self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_unicode_is_not_normalized(self):
        composed = "café"
        decomposed = "cafe\u0301"
        engine = DefinitionRegistry(snapshot([entry(
            definition_id="DEF-CAFE", term_id="TERM-CAFE", term_text=composed,
            meaning="A coffee-serving establishment.",
        )]))
        result = engine.execute(request(term_id="TERM-CAFE", term_text=decomposed))
        self.assertEqual(result["resolution_status"], "UNRESOLVED")

    def test_mode_is_echoed_without_promotion(self):
        for mode in (0, 1):
            with self.subTest(mode=mode):
                result = self.engine.execute(request(mode=mode))
                self.assertEqual(result["receipt"]["query"]["mode"], mode)
                self.assertEqual(result["receipt"]["mode_effect"], "NO_CHANGE")

    def test_mode_boolean_is_rejected(self):
        result = self.engine.execute(request(mode=True))
        self.assertEqual(result["arc_slot_outcome"], "FAILED")
        self.assertEqual(result["resolution_status"], "INVALID")

    def test_missing_required_request_field_fails_mandatory_slot(self):
        bad = request()
        del bad["as_of"]
        result = self.engine.execute(bad)
        self.assertEqual(result["arc_slot_outcome"], "FAILED")
        self.assertEqual(result["reason_code"], "INVALID_DEFINE_REQUEST")

    def test_unsupported_request_field_fails_closed(self):
        result = self.engine.execute(request(meaning="should not be accepted"))
        self.assertEqual(result["arc_slot_outcome"], "FAILED")

    def test_unpinned_time_fails_closed(self):
        result = self.engine.execute(request(as_of="2026-12-31T12:00:00"))
        self.assertEqual(result["arc_slot_outcome"], "FAILED")


class DefineRegistryIntegrityTests(unittest.TestCase):
    def test_expected_snapshot_digest_passes(self):
        snap = snapshot()
        import DEFINE_ENGINE_011_TEST_ONLY as module
        expected = module._sha256(snap)
        engine = DefinitionRegistry(snap, expected_snapshot_sha256=expected)
        self.assertEqual(engine.snapshot_sha256, expected)

    def test_expected_snapshot_digest_mismatch_fails(self):
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snapshot(), expected_snapshot_sha256="0" * 64)

    def test_duplicate_definition_id_fails(self):
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snapshot([entry(), entry()]))

    def test_unapproved_snapshot_status_fails(self):
        snap = snapshot()
        snap["snapshot_status"] = "PRODUCTION_APPROVED"
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snap)

    def test_unknown_snapshot_key_fails(self):
        snap = snapshot()
        snap["signature_verified"] = True
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snap)

    def test_missing_entry_field_fails(self):
        raw = entry()
        del raw["meaning"]
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snapshot([raw]))

    def test_unknown_entry_field_fails(self):
        raw = entry()
        raw["is_true"] = True
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snapshot([raw]))

    def test_naive_registry_timestamp_fails(self):
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snapshot([entry(start="2020-01-01T00:00:00")]))

    def test_bad_effective_interval_fails(self):
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snapshot([entry(
                start="2025-01-01T00:00:00Z", end="2024-01-01T00:00:00Z"
            )]))

    def test_float_in_registry_fails(self):
        snap = snapshot()
        snap["entries"][0]["meaning"] = 1.5
        with self.assertRaises(DefinitionRegistryError):
            DefinitionRegistry(snap)

    def test_input_snapshot_is_not_mutated(self):
        snap = snapshot()
        before = copy.deepcopy(snap)
        engine = DefinitionRegistry(snap)
        engine.execute(request())
        self.assertEqual(snap, before)

    def test_output_is_deterministic(self):
        engine = DefinitionRegistry(snapshot())
        first = engine.execute(request())
        second = engine.execute(request())
        self.assertEqual(first, second)

    def test_source_reference_is_bound_in_receipt(self):
        engine = DefinitionRegistry(snapshot())
        result = engine.execute(request(source_ref="READ-TOKEN-91"))
        self.assertEqual(result["receipt"]["query"]["source_ref"], "READ-TOKEN-91")

    def test_ten_field_record_and_registry_are_not_written(self):
        engine = DefinitionRegistry(snapshot())
        result = engine.execute(request())
        self.assertEqual(result["receipt"]["ten_field_record_effect"], "NONE")
        self.assertEqual(result["receipt"]["registry_write_effect"], "NONE")
        self.assertEqual(result["receipt"]["mode_effect"], "NO_CHANGE")

    def test_digest_is_not_claimed_as_signature_or_authority(self):
        engine = DefinitionRegistry(snapshot())
        result = engine.execute(request())
        self.assertEqual(
            result["receipt"]["authority_statement"],
            "TEST_ONLY_FIXTURE_DECLARATION_NOT_AUTHENTICATED",
        )
        self.assertEqual(result["receipt"]["registry_trust"], "TEST_ONLY_FIXTURE_NOT_AUTHENTICATED")


if __name__ == "__main__":
    unittest.main(verbosity=2)
