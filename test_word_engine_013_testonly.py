"""Package-local TEST_ONLY conformance-style tests for canonical WORD 013."""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("prime_word_engine_013_candidate", HERE / "WORD_ENGINE_013_TEST_ONLY.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load WORD_ENGINE_013_TEST_ONLY.py")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

LexiconEntry = MODULE.LexiconEntry
LexiconRegistrySnapshot = MODULE.LexiconRegistrySnapshot
WordMatchPolicy = MODULE.WordMatchPolicy
SourceDocument = MODULE.SourceDocument
ReadToken = MODULE.ReadToken
ReadBatch = MODULE.ReadBatch
LexiconResolver = MODULE.LexiconResolver
WordEngineError = MODULE.WordEngineError
make_test_only_lexicon_envelope = MODULE.make_test_only_lexicon_envelope
calculate_registry_content_digest = MODULE.calculate_registry_content_digest
recompute_result_digest = MODULE.recompute_result_digest


def registry(entries=None, *, version="LEX-V1", registry_version="REG-V1", schema_version="1.0.0-test-only"):
    if entries is None:
        entries = [
            {"entry_id": "REL:HAS", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": ["has", "possesses"]},
            {"entry_id": "REL:LOCATED_IN", "entry_kind": "RELATION", "canonical_value": "LOCATED_IN", "surface_forms": ["is located in"]},
            {"entry_id": "TERM:WEATHER", "entry_kind": "TERM", "canonical_value": "WEATHER", "surface_forms": ["climate"]},
        ]
    envelope = make_test_only_lexicon_envelope(
        registry_id="TEST-LEXICON-001",
        registry_version=registry_version,
        lexicon_version=version,
        entries=entries,
        schema_version=schema_version,
    )
    return LexiconRegistrySnapshot.from_envelope(envelope)


def policy(*, phrase_mode="SINGLE_TOKEN_ONLY", max_phrase_tokens=1, policy_id="POLICY-EXACT-001"):
    return WordMatchPolicy(
        policy_id=policy_id,
        policy_version="1.0-test-only",
        phrase_mode=phrase_mode,
        normalization="NONE",
        case_sensitive=True,
        punctuation="BREAK",
        max_phrase_tokens=max_phrase_tokens,
    )


def token(source: str, token_id: str, surface: str, start: int, scope="RELATION") -> ReadToken:
    end = start + len(surface)
    return ReadToken(
        token_id=token_id,
        surface=surface,
        char_start=start,
        char_end=end,
        byte_start=len(source[:start].encode("utf-8")),
        byte_end=len(source[:end].encode("utf-8")),
        lexical_scope=scope,
    )


def batch(source: str, token_specs, *, mode=0, run_id="ARC-TEST-001", upstream_engine_id="009", upstream_step_no=5):
    raw = source.encode("utf-8")
    tokens = tuple(token(source, *item) for item in token_specs)
    return ReadBatch(
        arc_run_id=run_id,
        source=SourceDocument("TEST-SOURCE-001", raw, hashlib.sha256(raw).hexdigest()),
        tokens=tokens,
        mode=mode,
        upstream_engine_id=upstream_engine_id,
        upstream_step_no=upstream_step_no,
        parser_version="READ-TEST-1",
    )


class WordEngineIdentityTests(unittest.TestCase):
    def setUp(self):
        self.engine = LexiconResolver(registry(), policy())

    def test_canonical_identity_position_class_and_binding(self):
        self.assertEqual(self.engine.canonical_engine_id, "013")
        self.assertEqual(self.engine.canonical_engine_name, "WORD")
        self.assertEqual(self.engine.canonical_step_no, 6)
        self.assertEqual(self.engine.engine_class, "SKILL")
        self.assertEqual(self.engine.implementation_class, "LexiconResolver")

    def test_relation_field_scope_is_word_eligible(self):
        result = self.engine.resolve(batch("A has B", [("t1", "has", 2)]))
        self.assertEqual(result.resolutions[0].lexical_scope, "RELATION")
        self.assertEqual(result.resolutions[0].canonical_value, "HAS")

    def test_term_scope_is_resolved_only_against_term_entries(self):
        result = self.engine.resolve(batch("climate", [("t1", "climate", 0, "TERM")]))
        self.assertEqual(result.resolutions[0].canonical_value, "WEATHER")

    def test_relation_entry_does_not_match_term_scope(self):
        result = self.engine.resolve(batch("has", [("t1", "has", 0, "TERM")]))
        self.assertEqual(result.resolutions[0].status, "UNRESOLVED")

    def test_unknown_relation_is_unresolved_not_defaulted(self):
        result = self.engine.resolve(batch("owns", [("t1", "owns", 0)]))
        self.assertEqual(result.resolutions[0].status, "UNRESOLVED")
        self.assertIsNone(result.resolutions[0].canonical_value)
        self.assertIsNone(result.resolutions[0].entry_id)


class WordExactMatchingTests(unittest.TestCase):
    def setUp(self):
        self.engine = LexiconResolver(registry(), policy())

    def test_exact_canonical_relation(self):
        result = self.engine.resolve(batch("HAS", [("t1", "HAS", 0)]))
        row = result.resolutions[0]
        self.assertEqual((row.status, row.entry_id, row.canonical_value, row.matched_by),
                         ("EXACT_MATCH", "REL:HAS", "HAS", "EXACT_CANONICAL"))

    def test_explicit_alias_relation(self):
        result = self.engine.resolve(batch("possesses", [("t1", "possesses", 0)]))
        row = result.resolutions[0]
        self.assertEqual((row.status, row.canonical_value, row.matched_by),
                         ("APPROVED_ALIAS_MATCH", "HAS", "APPROVED_ALIAS"))

    def test_case_mismatch_does_not_casefold(self):
        result = self.engine.resolve(batch("Possesses", [("t1", "Possesses", 0)]))
        self.assertEqual(result.resolutions[0].status, "UNRESOLVED")

    def test_whitespace_is_not_trimmed(self):
        result = self.engine.resolve(batch(" possesses", [("t1", "possesses", 1)]))
        self.assertEqual(result.resolutions[0].status, "APPROVED_ALIAS_MATCH")
        # Leading whitespace belongs to the source, not to the token; the token
        # still matches exactly the span READ identified.

    def test_no_fuzzy_or_substring_matching(self):
        result = self.engine.resolve(batch("possess", [("t1", "possess", 0)]))
        self.assertEqual(result.resolutions[0].status, "UNRESOLVED")

    def test_no_unicode_normalization_or_deaccenting(self):
        entries = [{"entry_id": "TERM:CAFE", "entry_kind": "TERM", "canonical_value": "Café", "surface_forms": []}]
        engine = LexiconResolver(registry(entries), policy())
        decomposed = "Cafe\u0301"
        result = engine.resolve(batch(decomposed, [("t1", decomposed, 0, "TERM")]))
        self.assertEqual(result.resolutions[0].status, "UNRESOLVED")
        self.assertEqual(result.resolutions[0].surface, decomposed)

    def test_unicode_source_is_preserved_exactly(self):
        source = "Café has tea"
        result = self.engine.resolve(batch(source, [("t1", "has", source.index("has"))]))
        row = result.resolutions[0]
        self.assertEqual(row.surface, "has")
        self.assertEqual(row.char_span if hasattr(row, "char_span") else (row.char_start, row.char_end), (5, 8))

    def test_mode_zero_is_passed_through(self):
        result = self.engine.resolve(batch("has", [("t1", "has", 0)], mode=0))
        self.assertEqual(result.mode, 0)

    def test_mode_one_is_passed_through_without_promotion(self):
        result = self.engine.resolve(batch("has", [("t1", "has", 0)], mode=1))
        self.assertEqual(result.mode, 1)
        self.assertEqual(result.execution_profile, "TEST_ONLY")

    def test_result_contains_registry_and_policy_pins(self):
        result = self.engine.resolve(batch("has", [("t1", "has", 0)]))
        self.assertEqual(result.registry_id, "TEST-LEXICON-001")
        self.assertEqual(result.registry_version, "REG-V1")
        self.assertEqual(result.lexicon_version, "LEX-V1")
        self.assertTrue(result.registry_content_digest.startswith("sha256:"))
        self.assertEqual(result.policy_id, "POLICY-EXACT-001")
        self.assertTrue(result.policy_digest.startswith("sha256:"))

    def test_result_digest_recomputes(self):
        result = self.engine.resolve(batch("has", [("t1", "has", 0)]))
        self.assertEqual(result.result_digest, recompute_result_digest(result))

    def test_identical_run_is_deterministic(self):
        input_batch = batch("has", [("t1", "has", 0)])
        self.assertEqual(self.engine.resolve(input_batch), self.engine.resolve(input_batch))

    def test_record_is_not_modified_or_returned(self):
        input_batch = batch("has", [("t1", "has", 0)])
        before = (input_batch.source.raw_bytes, input_batch.tokens, input_batch.mode)
        result = self.engine.resolve(input_batch)
        self.assertEqual((input_batch.source.raw_bytes, input_batch.tokens, input_batch.mode), before)
        self.assertNotIn("SEQUENCE", result.to_dict())


class WordPhraseMatchingTests(unittest.TestCase):
    def setUp(self):
        entries = [
            {"entry_id": "REL:IN", "entry_kind": "RELATION", "canonical_value": "IN", "surface_forms": []},
            {"entry_id": "REL:LOCATED", "entry_kind": "RELATION", "canonical_value": "LOCATED_IN", "surface_forms": ["is located in"]},
            {"entry_id": "REL:NEW", "entry_kind": "RELATION", "canonical_value": "NEW", "surface_forms": []},
            {"entry_id": "REL:NEW_YORK", "entry_kind": "RELATION", "canonical_value": "NEW_YORK", "surface_forms": ["New York"]},
        ]
        self.engine = LexiconResolver(
            registry(entries),
            policy(phrase_mode="WHITESPACE_CONTIGUOUS_LONGEST", max_phrase_tokens=4),
        )

    def test_longest_registered_phrase_is_selected(self):
        source = "New York"
        result = self.engine.resolve(batch(source, [
            ("t1", "New", 0), ("t2", "York", 4),
        ]))
        row = result.resolutions[0]
        self.assertEqual(row.token_ids, ("t1", "t2"))
        self.assertEqual(row.canonical_value, "NEW_YORK")
        self.assertEqual(len(result.resolutions), 1)

    def test_punctuation_breaks_phrase_match(self):
        source = "New, York"
        result = self.engine.resolve(batch(source, [
            ("t1", "New", 0), ("t2", "York", 5),
        ]))
        self.assertEqual([row.status for row in result.resolutions], ["UNRESOLVED", "UNRESOLVED"])

    def test_different_scope_breaks_phrase_match(self):
        source = "New York"
        result = self.engine.resolve(batch(source, [
            ("t1", "New", 0, "RELATION"), ("t2", "York", 4, "TERM"),
        ]))
        self.assertEqual(len(result.resolutions), 2)
        self.assertTrue(all(row.status == "UNRESOLVED" for row in result.resolutions))

    def test_phrase_ambiguity_is_preserved(self):
        entries = [
            {"entry_id": "REL:A", "entry_kind": "RELATION", "canonical_value": "LOCATED_IN", "surface_forms": ["is located in"]},
            {"entry_id": "REL:B", "entry_kind": "RELATION", "canonical_value": "SITUATED_IN", "surface_forms": ["is located in"]},
        ]
        engine = LexiconResolver(registry(entries), policy(phrase_mode="WHITESPACE_CONTIGUOUS_LONGEST", max_phrase_tokens=4))
        source = "is located in"
        result = engine.resolve(batch(source, [("t1", "is", 0), ("t2", "located", 3), ("t3", "in", 11)]))
        row = result.resolutions[0]
        self.assertEqual(row.status, "AMBIGUOUS")
        self.assertIsNone(row.entry_id)
        self.assertEqual(row.candidate_entry_ids, ("REL:A", "REL:B"))

    def test_single_token_policy_does_not_match_phrases(self):
        entries = [{"entry_id": "REL:PHRASE", "entry_kind": "RELATION", "canonical_value": "LOCATED_IN", "surface_forms": ["is located in"]}]
        engine = LexiconResolver(registry(entries), policy())
        source = "is located in"
        result = engine.resolve(batch(source, [("t1", "is", 0), ("t2", "located", 3), ("t3", "in", 11)]))
        self.assertEqual([row.status for row in result.resolutions], ["UNRESOLVED", "UNRESOLVED", "UNRESOLVED"])


class WordSourceSpanAndInputTests(unittest.TestCase):
    def setUp(self):
        self.engine = LexiconResolver(registry(), policy())

    def test_multibyte_prefix_byte_span_maps_to_original(self):
        source = "🙂 Café has tea"
        start = source.index("has")
        tok = token(source, "t1", "has", start)
        self.assertGreater(tok.byte_start, tok.char_start)
        result = self.engine.resolve(ReadBatch("ARC-1", SourceDocument("SRC", source.encode(), hashlib.sha256(source.encode()).hexdigest()), (tok,), 0, parser_version="READ-TEST-1"))
        row = result.resolutions[0]
        self.assertEqual(source[row.char_start:row.char_end], row.surface)
        self.assertEqual(source.encode()[row.byte_start:row.byte_end].decode(), row.surface)

    def test_wrong_byte_span_rejected(self):
        source = "🙂 has"
        good = token(source, "t1", "has", 2)
        bad = ReadToken(good.token_id, good.surface, good.char_start, good.char_end, good.byte_start - 1, good.byte_end - 1, good.lexical_scope)
        b = ReadBatch("ARC-1", SourceDocument("SRC", source.encode(), hashlib.sha256(source.encode()).hexdigest()), (bad,), 0, parser_version="READ-TEST-1")
        with self.assertRaises(WordEngineError) as caught:
            self.engine.resolve(b)
        self.assertEqual(caught.exception.error_code, "TOKEN_SPAN_MAPPING_FAILED")

    def test_wrong_character_span_or_surface_rejected(self):
        source = "has"
        wrong = ReadToken("t1", "HAS", 0, 3, 0, 3, "RELATION")
        b = ReadBatch("ARC-1", SourceDocument("SRC", source.encode(), hashlib.sha256(source.encode()).hexdigest()), (wrong,), 0, parser_version="READ-TEST-1")
        with self.assertRaises(WordEngineError) as caught:
            self.engine.resolve(b)
        self.assertEqual(caught.exception.error_code, "TOKEN_SOURCE_MISMATCH")

    def test_source_hash_mismatch_rejected(self):
        b = ReadBatch("ARC-1", SourceDocument("SRC", b"has", "0" * 64), (ReadToken("t1", "has", 0, 3, 0, 3, "RELATION"),), 0, parser_version="READ-TEST-1")
        with self.assertRaises(WordEngineError) as caught:
            self.engine.resolve(b)
        self.assertEqual(caught.exception.error_code, "SOURCE_HASH_MISMATCH")

    def test_invalid_utf8_rejected(self):
        raw = b"has\xff"
        b = ReadBatch("ARC-1", SourceDocument("SRC", raw, hashlib.sha256(raw).hexdigest()), (ReadToken("t1", "has", 0, 3, 0, 3, "RELATION"),), 0, parser_version="READ-TEST-1")
        with self.assertRaises(WordEngineError) as caught:
            self.engine.resolve(b)
        self.assertEqual(caught.exception.error_code, "SOURCE_ENCODING_INVALID")

    def test_wrong_upstream_engine_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            batch("has", [("t1", "has", 0)], upstream_engine_id="013")
        self.assertEqual(caught.exception.error_code, "UPSTREAM_BINDING_INVALID")

    def test_wrong_upstream_position_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            batch("has", [("t1", "has", 0)], upstream_step_no=6)
        self.assertEqual(caught.exception.error_code, "UPSTREAM_BINDING_INVALID")

    def test_duplicate_token_id_rejected(self):
        source = "has has"
        tokens = (token(source, "same", "has", 0), token(source, "same", "has", 4))
        b = ReadBatch("ARC-1", SourceDocument("SRC", source.encode(), hashlib.sha256(source.encode()).hexdigest()), tokens, 0, parser_version="READ-TEST-1")
        with self.assertRaises(WordEngineError) as caught:
            self.engine.resolve(b)
        self.assertEqual(caught.exception.error_code, "TOKEN_ID_DUPLICATE")

    def test_overlapping_tokens_rejected(self):
        source = "has has"
        tokens = (token(source, "t1", "has", 0), token(source, "t2", "has", 2))
        b = ReadBatch("ARC-1", SourceDocument("SRC", source.encode(), hashlib.sha256(source.encode()).hexdigest()), tokens, 0, parser_version="READ-TEST-1")
        with self.assertRaises(WordEngineError) as caught:
            self.engine.resolve(b)
        self.assertEqual(caught.exception.error_code, "TOKEN_ORDER_INVALID")

    def test_empty_read_token_batch_rejected(self):
        source = ""
        b = ReadBatch("ARC-1", SourceDocument("SRC", b"", hashlib.sha256(b"").hexdigest()), (), 0, parser_version="READ-TEST-1")
        with self.assertRaises(WordEngineError) as caught:
            self.engine.resolve(b)
        self.assertEqual(caught.exception.error_code, "INPUT_EMPTY")

    def test_missing_read_parser_version_rejected(self):
        source = "has"
        with self.assertRaises(WordEngineError) as caught:
            ReadBatch("ARC-1", SourceDocument("SRC", source.encode(), hashlib.sha256(source.encode()).hexdigest()),
                      (token(source, "t1", "has", 0),), 0)
        self.assertEqual(caught.exception.error_code, "ENGINE_CONTRACT_VIOLATION")

    def test_boolean_mode_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            batch("has", [("t1", "has", 0)], mode=True)
        self.assertEqual(caught.exception.error_code, "FIELD_VALUE_INVALID")

    def test_mode_outside_zero_or_one_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            batch("has", [("t1", "has", 0)], mode=2)
        self.assertEqual(caught.exception.error_code, "FIELD_VALUE_INVALID")


class WordRegistryAndPolicyTests(unittest.TestCase):
    def test_registry_requires_distinct_lexicon_version(self):
        envelope = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=[
            {"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": []}
        ])
        del envelope["lexicon_version"]
        with self.assertRaises(WordEngineError) as caught:
            LexiconRegistrySnapshot.from_envelope(envelope)
        self.assertEqual(caught.exception.error_code, "LEXICON_REGISTRY_INVALID")

    def test_registry_digest_mismatch_rejected(self):
        envelope = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=[
            {"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": []}
        ])
        envelope["entries"][0]["canonical_value"] = "OWNS"
        with self.assertRaises(WordEngineError) as caught:
            LexiconRegistrySnapshot.from_envelope(envelope)
        self.assertEqual(caught.exception.error_code, "LEXICON_DIGEST_MISMATCH")

    def test_registry_unknown_top_level_field_rejected(self):
        envelope = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=[
            {"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": []}
        ])
        envelope["approval_state"] = "APPROVED"
        with self.assertRaises(WordEngineError) as caught:
            LexiconRegistrySnapshot.from_envelope(envelope)
        self.assertEqual(caught.exception.error_code, "LEXICON_REGISTRY_INVALID")

    def test_registry_duplicate_entry_ids_rejected(self):
        entries = [
            {"entry_id": "DUP", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": []},
            {"entry_id": "DUP", "entry_kind": "RELATION", "canonical_value": "OWNS", "surface_forms": []},
        ]
        with self.assertRaises(WordEngineError) as caught:
            registry(entries)
        self.assertEqual(caught.exception.error_code, "LEXICON_ENTRY_DUPLICATE")

    def test_registry_aliases_must_be_array_not_string(self):
        envelope = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=[
            {"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": "has"}
        ])
        with self.assertRaises(WordEngineError) as caught:
            LexiconRegistrySnapshot.from_envelope(envelope)
        self.assertEqual(caught.exception.error_code, "LEXICON_ENTRY_INVALID")

    def test_registry_entry_rejects_implicit_extra_fields(self):
        envelope = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=[
            {"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": [], "synonym": "owns"}
        ])
        with self.assertRaises(WordEngineError) as caught:
            LexiconRegistrySnapshot.from_envelope(envelope)
        self.assertEqual(caught.exception.error_code, "LEXICON_ENTRY_INVALID")

    def test_duplicate_alias_within_entry_rejected(self):
        entries = [{"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": ["has", "has"]}]
        with self.assertRaises(WordEngineError) as caught:
            registry(entries)
        self.assertEqual(caught.exception.error_code, "LEXICON_ENTRY_DUPLICATE")

    def test_conflicting_surface_across_entries_is_ambiguous(self):
        entries = [
            {"entry_id": "A", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": ["links"]},
            {"entry_id": "B", "entry_kind": "RELATION", "canonical_value": "LINKS_TO", "surface_forms": ["links"]},
        ]
        engine = LexiconResolver(registry(entries), policy())
        row = engine.resolve(batch("links", [("t1", "links", 0)])).resolutions[0]
        self.assertEqual(row.status, "AMBIGUOUS")
        self.assertEqual(row.candidate_entry_ids, ("A", "B"))
        self.assertIsNone(row.canonical_value)

    def test_registry_entry_order_does_not_change_content_digest(self):
        entries = [
            {"entry_id": "B", "entry_kind": "RELATION", "canonical_value": "OWNS", "surface_forms": []},
            {"entry_id": "A", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": []},
        ]
        first = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=entries)
        second = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=list(reversed(entries)))
        self.assertEqual(first["content_digest"], second["content_digest"])

    def test_registry_order_does_not_change_resolution(self):
        entries = [
            {"entry_id": "B", "entry_kind": "RELATION", "canonical_value": "OWNS", "surface_forms": []},
            {"entry_id": "A", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": ["has"]},
        ]
        a = LexiconResolver(registry(entries), policy()).resolve(batch("has", [("t1", "has", 0)]))
        b = LexiconResolver(registry(list(reversed(entries))), policy()).resolve(batch("has", [("t1", "has", 0)]))
        self.assertEqual(a.resolutions, b.resolutions)

    def test_untrusted_registry_state_rejected(self):
        envelope = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=[
            {"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": []}
        ])
        with self.assertRaises(WordEngineError) as caught:
            LexiconRegistrySnapshot.from_envelope(envelope, trust_state="APPROVED_PRODUCTION")
        self.assertEqual(caught.exception.error_code, "AUTHORITY_UNRESOLVED")

    def test_unsupported_canonicalizer_rejected(self):
        entries = [{"entry_id": "E1", "entry_kind": "RELATION", "canonical_value": "HAS", "surface_forms": []}]
        envelope = make_test_only_lexicon_envelope(registry_id="R", registry_version="RV", lexicon_version="LV", entries=entries, canonicalization_id="JCS-RFC8785")
        with self.assertRaises(WordEngineError) as caught:
            LexiconRegistrySnapshot.from_envelope(envelope)
        self.assertEqual(caught.exception.error_code, "LEXICON_CANONICALIZATION_UNSUPPORTED")

    def test_non_test_only_profile_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            LexiconResolver(registry(), policy(), execution_profile="PRODUCTION")
        self.assertEqual(caught.exception.error_code, "ENGINE_PROFILE_UNSUPPORTED")

    def test_wrong_engine_id_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            LexiconResolver(registry(), policy(), engine_id="015")
        self.assertEqual(caught.exception.error_code, "ENGINE_ID_MISMATCH")

    def test_wrong_firing_position_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            LexiconResolver(registry(), policy(), firing_position=15)
        self.assertEqual(caught.exception.error_code, "STEP_OUT_OF_ORDER")

    def test_case_insensitive_policy_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            WordMatchPolicy("P", "1", case_sensitive=False)
        self.assertEqual(caught.exception.error_code, "MATCH_POLICY_UNSUPPORTED")

    def test_normalization_policy_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            WordMatchPolicy("P", "1", normalization="NFKC")
        self.assertEqual(caught.exception.error_code, "MATCH_POLICY_UNSUPPORTED")

    def test_unsupported_punctuation_policy_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            WordMatchPolicy("P", "1", punctuation="IGNORE")
        self.assertEqual(caught.exception.error_code, "MATCH_POLICY_UNSUPPORTED")

    def test_boolean_phrase_limit_rejected(self):
        with self.assertRaises(WordEngineError) as caught:
            WordMatchPolicy("P", "1", phrase_mode="WHITESPACE_CONTIGUOUS_LONGEST", max_phrase_tokens=True)
        self.assertEqual(caught.exception.error_code, "MATCH_POLICY_INVALID")


if __name__ == "__main__":
    unittest.main(verbosity=2)
