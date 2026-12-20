# Axi0mPr1me — Semantic Interpretation and Evidence Adjudication

**Document version:** 1.0.0  
**Status:** Proposed subsystem contract for the Axi0mPr1me v1.0.2 documentation review  
**Implementation status:** NOT_IMPLEMENTED / NOT_ASSESSED in Axi0mPr1me  
**Authority:** Subordinate to the Master Specification; no new engine IDs or PRIME record fields are introduced.

## 1. Purpose and separation

The subsystem provides traceable conversion of source passages into comparable candidate claims, followed by a separate evidence comparison stage.

- **Stage A: Semantic Interpretation** asks what claim or claims a passage could express, with what grammatical, logical, temporal, attribution and discourse scope.
- **Stage B: Evidence Adjudication** asks how independently acquired source records relate to those already interpreted claims: support, contradiction, refinement, different sense/scope, ambiguity or insufficient evidence.

Stage A does not adjudicate truth. Stage B does not re-parse or rewrite Stage A claims. A later authority/promotion layer controls any MODE 0 to MODE 1 decision. Neither semantic similarity, number of sources nor Stage B convergence grants VERIFIED1.

This split is mandatory. A parser must not manufacture agreement by normalizing away differences; a source-counting mechanism must not claim to prove truth.

## 2. Shared claim/provenance envelope

A canonical claim envelope is external metadata linked to the exact ten-field candidate/record. It is not an eleventh record field.

Required identity and meaning data include: stable claim ID; record reference where committed; subject/predicate/object aligned with SOURCE/RELATION/TARGET; polarity and negation scope; modality; quantifier scope; hedge/frequency markers; domain/sense; temporal and conditional scope; attribution; raw source digest and exact span; parser, lexicon, ontology and normalization versions; alternative interpretations; unresolved flags; upstream source-lineage references; and transformation/review history.

Original source bytes are immutable. Normalized text, parsed tokens, dependency graphs, claim forms and compressed representations are derived artifacts, each with its own version and digest. They must be linked to, not substituted for, the raw source.

## 3. Stage A — Semantic Interpretation

Stage A performs these operations in order:

1. **Capture and segment:** preserve original bytes; identify document structure, sentence/clause boundaries, quotations, headings, lists, tables and code/data regions. Record exact offsets.
2. **Syntactic analysis:** identify tokens, lemmas, parts of speech, dependency/constituency structure, predicate-argument roles, clause nesting, coordination, subordination and voice.
3. **Lexical resolution:** resolve candidate lemmas, synonyms, multiword expressions and senses against pinned versioned lexicons. Never map a polysemous term to one sense without evidence.
4. **Entity and reference resolution:** identify entities, names, descriptions, pronouns and coreference candidates. Preserve multiple plausible antecedents; no forced guess when material ambiguity remains.
5. **Compositional semantics:** construct predicate/argument representations while preserving agent, patient, experiencer, instrument, location, time, comparison and beneficiary roles.
6. **Scope and operator preservation:** retain negation, quantifiers, modality, conditionals, counterfactuals, frequency, degree, attribution, tense/aspect, uncertainty and comparison method. Words such as not, may, often, only, at least, unless and most are meaning-bearing operators.
7. **Discourse relations:** preserve contrast, cause, result, concession, elaboration, sequence, explanation, quotation, reported speech and rhetorical relations between clauses and paragraphs.
8. **Claim candidates:** generate one or more atomic candidate claims and links among them. An atomic claim is the smallest proposition that can be assessed without losing its logical scope; it is not necessarily one sentence or one verb-object triple.
9. **Quality and abstention:** emit ambiguity/unresolved flags where grammar, reference, context or world knowledge is insufficient. A candidate is not a truth verdict.

A Stage A implementation may combine deterministic parsers, approved lexicons, controlled ontologies and separately identified model-assisted suggestions. Model outputs are always marked as candidate interpretations unless the applicable review contract explicitly resolves them. No parser claims complete understanding of unrestricted language.

## 4. Stage B — Evidence Adjudication

Stage B accepts immutable Stage A claim records and independently acquired evidence records. It compares claims only after checking whether their scope and sense are alignable.

Minimum pairwise relations: SUPPORTS / COMPATIBLE_SUPPORT; CONTRADICTS; REFINES / NARROWS_SCOPE; DIFFERENT_SENSE; INCOMPATIBLE_SCOPE; AMBIGUOUS_ALIGNMENT; UNALIGNED; and INSUFFICIENT_EVIDENCE.

A pair can be unaligned without contradicting. Two claims can be compatible without entailing one another. A narrower proposition does not automatically support a broader universal proposition. An affirmative claim and a negation only contradict when subject, predicate, sense, time and other material scope overlap.

### 4.1 Source independence

Independence is a provenance relation, not a count of URLs. Record original publisher/author/institution, primary versus secondary source status, upstream citations/shared datasets, quoted/syndicated material, mirrors/summaries/translations, common data collection sources where known, acquisition method and trust level.

If upstream lineage cannot be established, source independence is NOT_PROVED. Different domains, authors or web addresses do not automatically mean independent evidence. Missing lineage data is not evidence of independence.

### 4.2 Convergence and conflict

A report may identify evidence convergence for a defined proposition, sense and scope. It must state source set, independence assessment, evidence quality, counter-evidence, date/freshness, limitations and comparison rules. A numerical quorum is used only when a domain-specific policy defines it. The default is not three citations equals verified.

Direct disagreement is retained as CONTESTED. Different senses or scopes are partitioned, not averaged. Missing evidence is INSUFFICIENT_EVIDENCE, not FALSE. A single-source statement remains attributed/ASSERTED unless the relevant verification gates pass.

### 4.3 Output contract

A Stage B report contains subject claim ID, interpretation ID, comparison policy and ontology/lexicon versions, aligned and non-aligned claim IDs, relation for each comparison, supporting/contradicting/refining/unresolved evidence references, lineage graph and independence state, counter-evidence, verdict status and rationale, input digests, deterministic report digest, and reviewer/authority references if human adjudication occurred.

The output is an evidence-assessment record. It is not a self-authenticating signature, truth proof, source publisher attestation or MODE 1 promotion.

## 5. Required verdict vocabulary

| Result | Meaning |
|---|---|
| EVIDENCE_CONVERGENCE | Compatible support across a stated evidence set and policy; not proof of truth by itself. |
| CONTESTED | Material contradictory evidence on compatible scope. |
| SPLIT_SENSE | Claims concern different lexical/domain senses. |
| INCOMPATIBLE_SCOPE | Different time, condition, quantifier, modality or comparison scope. |
| REFINEMENT | A claim narrows or adds detail without contradicting the broader claim. |
| AMBIGUOUS_ALIGNMENT | Multiple interpretations prevent safe claim pairing. |
| INDEPENDENCE_NOT_PROVED | Source diversity cannot be established from available provenance. |
| INSUFFICIENT_EVIDENCE | Evidence does not meet the applicable sufficiency rule. |
| NOT_ADJUDICATED | No valid comparison was performed. |

These states do not replace TRUE/FALSE/UNKNOWN/CONFLICT, PASS/FAIL/NOT_TESTED or ARC COMPLETE/PARTIAL/FAILED/UNSEALED.

## 6. Candidate source reuse and known limitations

| Source | Reusable idea | Limitation / disposition |
|---|---|---|
| M2M Truth AGI prototype | ASSERTED distinct from VERIFIED; exact proposition identity; similarity retrieval never a verdict; missing=UNKNOWN; no automatic negation inversion. | Narrow corpus and limited structured claims. Reuse epistemic rules, not parser as general semantic engine. |
| tRaXiOm reasoning r4 | Bounded deduction, induction, unranked abduction, proposal-only analogy, declared causal models, temporal intervals and 2D spatial relations. | 57 focused tests per Python 3.10–3.13 job; not general natural language; persistence, source authenticity, ARC and MODE 1 not proved. |
| AB0UT KNW semantic backend | Exact-span and structured-field matching with conservative refusal on unsupported patterns. | Narrow deterministic rule adapter; not general entailment or publisher/source authentication. |
| AVeriTeC adapter | Strict input/output boundary, explicit backend, abstention, evidence payload requirements and time/size limits. | Adapter is not itself a verifier; current blind benchmark remains blocked. |
| tRaXiOm semantic_reasoner prototype | Demonstrates simple morphology, shallow role labelling, triples and closed-world inference. | Hand-built small lexicon and shallow parser; not suitable as semantic core. |
| AB0UT DEC decomposition | Basic text chunking and source preservation patterns. | Punctuation segmentation only; not semantic atomic claim decomposition. |
| Entropy interpreter | Read-only AST explanation of Python source code. | Code explainer, not natural-language semantic interpreter. |

## 7. Minimum acceptance suite

Tests must include active/passive voice and role preservation; explicit/embedded/scoped negation; quantifier differences; modality/frequency differences; conditional/counterfactual/causal/temporal/comparative scope; multiple coreference antecedents; polysemy and domain sense; quotations/attribution distinct from author endorsement; compound decomposition preserving discourse relations; paraphrase candidates remaining unadjudicated until aligned; shared upstream citations and syndicated sources; independent support, contradiction and refinement; insufficient evidence and abstention; raw span/hash/parser/transform lineage; deterministic replay under pinned rule/lexicon/ontology versions; and refusal to promote from similarity, source count or convergence alone.

A PASS proves only the named behaviour in the tested environment. General unrestricted-language understanding remains NOT_PROVED.