# Axi0mPr1me supporting documentation

The active owner-ratified specification on main is Axi0mPr1me_MASTER_SPECIFICATION.md, version 1.0.1.

The current documentation review candidate proposes v1.0.2. It adds cross-repository lineage reconciliation, the 30-workstream register, a static 39-engine candidate crosswalk and separate semantic-interpretation/evidence-adjudication contracts.

These supporting documents do not qualify or integrate runtime code. Source code is not part of this documentation-only change.

| Document | Purpose |
|---|---|
| SOURCE_INTEGRATION_REVIEW.md | Reconciles source lineages, code candidates, exact test evidence, limitations and adoption decisions. |
| SOURCE_REPOSITORY_REGISTER.csv | Pinned repository/branch heads and source dispositions. |
| WORKSTREAM_INTEGRATION_REGISTER.md | The 30 ACTION workstream snapshot and dependency-led disposition. |
| CANONICAL_ENGINE_CANDIDATE_BINDINGS.csv | Static 39-to-68 candidate mapping by canonical engine ID and separate firing position. |
| SEMANTIC_INTERPRETATION_AND_EVIDENCE_ADJUDICATION.md | Separate Stage A and Stage B contracts with a shared claim/provenance model. |

Status vocabulary: PASS applies only to the named test and exact environment; NOT_TESTED means not run; NOT_PROVED means evidence does not establish the claim; PARTIAL means some defined scope succeeded; NOT_AVAILABLE means a required artifact/authority is missing; CONFLICT means material sources disagree. No status is promoted by file presence or test count alone.