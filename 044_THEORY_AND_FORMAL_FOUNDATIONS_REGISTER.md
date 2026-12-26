FILE ID: 044
CANONICAL FILENAME: 044_THEORY_AND_FORMAL_FOUNDATIONS_REGISTER.md
TITLE: Theory and formal foundations source register
PURPOSE: Register Theory source families, exact source identities, counts, provenance gaps and validation states without promoting unverified statements to PRIME knowledge.
FILE TYPE / FORMAT: Markdown register
VERSION: 1.0.0
STATUS: ACTIVE — INVENTORY ONLY; SCIENTIFIC VALIDATION NOT_DONE
PROJECT: Axi0mPr1me / PRIME
OWNER: Repository owner
CREATED DATE: 2026-12-26
CREATED TIME: NOT_RECORDED
TIME ZONE: Africa/Johannesburg
CREATED BY: OpenAI ChatGPT GPT-6 under owner-directed repository consolidation
GENERATOR / TOOL: GitHub repository connector; source tree/file read-back
PARENT FILE ID AND VERSION: Item 001; Item 002 v1.4.0; Item 005 V2.0.0
SOURCE / ORIGIN: RalphCraythorne/CURN main Theory CSV collection
INPUT FILES AND VERSIONS: CURN main commit 00230b807aa5a0120fa5c522d75b031f7db8ecba; five CSV blobs listed in §2
LOCAL ABSOLUTE PATH: NOT_AVAILABLE — remote Git file
GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
GIT BRANCH: work/axiomprime/044-theory-one-register-phase-only-20261226
GIT RELATIVE PATH: 044_THEORY_AND_FORMAL_FOUNDATIONS_REGISTER.md
GIT COMMIT: PENDING — exact commit recorded by CHG-038 and Item 006 after publication
GIT PUBLICATION STATUS: PENDING PR review and merge
DEPENDENCIES: Items 001, 002 and 005 V2.0.0; source repository RalphCraythorne/CURN
WHAT THIS FILE DOES: Registers theoretical/formal source data and states what is and is not verified.
WHAT EACH PART DOES: §1 purpose and epistemic boundary; §2 pinned files and row counts; §3 quality issues; §4 ingestion gates; §5 PRIME integration boundary.
FILES CREATED OR MODIFIED: 044_THEORY_AND_FORMAL_FOUNDATIONS_REGISTER.md and CHG-038 companion records
FILES READ: Five CURN Theory CSVs; CURN tree; CURN importer; Items 001, 002, 005 and 010
FILES NEVER TOUCHED: CURN source files; source databases; local Z: files; production PRIME runtime; credentials or keys
SIDE EFFECTS: Adds a source register only. No Theory data is copied, executed or imported.
SECURITY / CREDENTIAL RULES: No secrets or private keys copied. Source import blocked pending 289-finding Gitleaks triage, full Git-history scan, provenance and licence review.
VALIDATION / TESTS: Git tree/file read-back; row counts and source blob identities recorded. Scientific correctness NOT_TESTED.
KNOWN LIMITATIONS: Inventory counts do not validate scientific truth, formula correctness, derivations, licence rights or completeness.
RELATED AUTHORITIES: Items 001, 002, 005, 006, 009, 010 and 045.
SPECIFICATION AUTHORITY: Owner-ratified PRIME MSSV V2.0.0; Theory is source knowledge, not a new canonical engine.
MSSV DOCUMENT / PATH: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
MSSV VERSION / STATUS: 2.0.0 / OWNER-RATIFIED
MSSV SOURCE REF / COMMIT: origin/main / dcff4cea284f018d1bb856d5b3dffdcb5e14b845
MSSV SOURCE BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
MSSV REQUIREMENT REFERENCES: §§6–7 and 10–11; domain/knowledge and reasoning support; §19 source provenance; §23 phase sequencing
COMPONENT ID / RESPONSIBILITY: DOCUMENT-044 — Theory source catalogue; not a runtime component.
IMPLEMENTATION SCOPE: INVENTORY ONLY; NOT A SCIENTIFIC VALIDATION
REVISION HISTORY: 1.0.0 — initial pinned Theory source register, 2026-12-26

# 044 — Theory and formal foundations

## 1. Purpose and status

Theory belongs in the main PRIME document register. This item is the first-class source catalogue for physical laws, principles, theses, equations, models, mathematical theorems, statistics and information theory.

**Status: INVENTORIED / NOT SCIENTIFICALLY VALIDATED / NOT IMPORTED INTO PRIME.**

This is a source inventory, not a claim that each entry is true, current, complete, correctly formulated or licensed for redistribution. Source statements remain attributed claims until reviewed against primary/authoritative references and their validity conditions. The register distinguishes laws, theorems, conjectures, hypotheses, theses, models, equations and statistical concepts; they are not interchangeable epistemic categories.

The Theory collection is not a separate engine, project or branch. It is source knowledge that, after clearance and validation, may be represented as versioned data within PRIME's internal domain/knowledge package and linked to evidence/provenance records.

## 2. Pinned source inventory

**Source repository:** `RalphCraythorne/CURN`  
**Source branch:** `main`  
**Source commit:** `00230b807aa5a0120fa5c522d75b031f7db8ecba`  
**Raw record total:** 79 rows across the five pinned CSVs.  
**Distinct names:** 78, because “Bayes' Theorem” appears in two source files. The 79 count is raw rows, not a deduplicated or validated catalogue.

| Source file | Data rows (header excluded) | Git blob SHA | Source scope |
|---|---:|---|---|
| `01_physical_laws-1.csv` | 37 | `be0f7c7be0e322953413f9fa37cd8073625fb41f` | Physical laws, mechanics, fields, heat, fluids, optics and cosmology |
| `02_principles_and_theses-1.csv` | 7 | `ddbadb651b41130e20e853062e3393712a398628` | Quantum, equilibrium, optics, equivalence, computability and cosmological principles/theses |
| `03_equations_and_models-1.csv` | 13 | `dcb8d2a8626ef6c23b159ec3fffa32ab0787f092` | Relativity, field equations, quantum equations, thermodynamics, chemistry and structural models |
| `04_mathematical_theorems-1.csv` | 17 | `4e275450b055f9da873201258255a8871d2e4585` | Geometry, number theory, calculus, algebra, analysis, logic and conjecture entries |
| `06_statistics_and_information_theory.csv` | 5 | `df14e27d9ae7412b9afe06bd5db449f689cda881` | Entropy, queueing, game theory, distributions and Bayesian statistics |

All five files use a 13-column CSV schema: `Name, Type, Discoverer, Year, Domain, Inputs, Outputs, Units, Conditions, Assumptions, Limitations, Formula, References`. This is a source schema observation, not an approved PRIME data schema.

### Related legacy source

CURN also contains `knowledge/physical_laws.csv` (Git blob `965bf7a15e82d08c609b0a728c29327a44a04311`). It has two rows overlapping the larger physical-laws source (Newton's Second Law and Universal Gravitation). Treat it as a legacy/source variant, not two additional unique Theory entries. Its schema differs from the 13-column CSV.

## 3. Known source-quality and completeness issues

1. **Duplicate:** Bayes' Theorem appears in both `04_mathematical_theorems-1.csv` and `06_statistics_and_information_theory.csv`. Do not delete either original row. Any later deduplication must preserve both source occurrences and their provenance.
2. **Epistemic category:** `04_mathematical_theorems-1.csv` includes the Riemann Hypothesis, explicitly labelled an unproven conjecture. A conjecture must not be represented as a proven theorem.
3. **Thesis versus theorem:** Church–Turing is a thesis, not a mathematical theorem proven inside the formal system. Preserve its source category and limits.
4. **Mixed record types:** The CSVs include laws, principles, equations, models, rules, concepts and theorem/conjecture records. A future PRIME knowledge schema must carry epistemic kind explicitly.
5. **Importer mismatch:** CURN's `curn_universal_importer.py` references unsuffixed `01_physical_laws.csv` through `04_mathematical_theorems.csv` names and `05_materials_and_fatigue.csv`; the current CURN main tree contains the first four names with `-1` suffixes and does not contain `05_materials_and_fatigue.csv`. The importer has not been executed or validated in this review.
6. **No proof by inclusion:** Presence in a CSV or reference field does not prove a formula, derivation, historical attribution, unit, range of validity or scientific consensus.
7. **Licence and rights:** Source-repository rights and each entry's redistribution status have not been established by this register.

## 4. Required validation before ingestion

Each candidate record must be reviewed for exact source occurrence and digest; name/type; statement/formula; symbol definitions; units/dimensions; assumptions; domain and scope; preconditions; validity range; known exceptions/counterexamples; derivation/proof status; reference quality; date/version; licence/redistribution status; duplicate/synonym relation; independent review; and a regression/known-answer test where executable.

A record must retain original source bytes and source path. Any normalized PRIME record must link to the exact source row/record occurrence, transformation version and digest. Deduplication must preserve aliases and every original occurrence.

Use explicit evidence states: `SOURCE_ONLY`, `NOT_REVIEWED`, `NOT_VERIFIED`, `CONFLICT`, `PROVEN_WITHIN_STATED_ASSUMPTIONS`, `EMPIRICALLY_SUPPORTED_WITH_SCOPE`, `CONJECTURE`, `THESIS`, `MODEL`, `SUPERSEDED`, and `REJECTED_WITH_REASON`. Do not promote a source assertion to MODE 1 by source import or parser alone.

## 5. Security, provenance and integration gate

The owner reports that Gitleaks 8.30.1 scanned approximately 1.15 GB of the 2026-12-26 unified source folder and returned **289 findings** with exit code 1. The report contents are not available in this repository review. Those hits remain unclassified. A full pushed-history scan is also outstanding.

Therefore:
- no source CSV, source dump, code, configuration or embedded credential-bearing file is copied from the affected corpus into PRIME under this change;
- classify all 289 findings locally using the redacted report and rotate/revoke confirmed active credentials before repository cleanup;
- scan all pushed Git history, then re-scan the cleaned candidate source;
- verify source commit/tree/blob, licence, authorship/rights and byte hashes before import;
- only then create a phase-scoped migration PR with an exact source manifest and requirement-to-module/test/evidence trace.

## 6. Integration destination

Theory is a knowledge/data source for the single PRIME application. Its future destination is the internal domain/knowledge package and associated provenance/evidence stores. It does not create a `theory/*` branch, a separate engine family or a second project. The implementation package path will be determined and recorded in the active phase branch; no target source path is claimed to exist yet.

**Current disposition: 79 raw rows inventoried; 78 distinct names before reviewed deduplication; 0 rows scientifically validated; 0 rows imported into Axi0mPr1me.**
