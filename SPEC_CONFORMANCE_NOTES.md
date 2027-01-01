# DEFINE 011 — build-to-spec notes

## Normative mapping

| MSSV/master-spec fact | Candidate treatment |
|---|---|
| Canonical engine ID `011`, name DEFINE | Constants and tests freeze identity. |
| Firing position `07`; position 06 WORD precedes and position 08 NAME follows | Constants and README distinguish ID from position. |
| Class `SKILL` | Constant and tests. |
| Responsibility: resolve an approved versioned definition | Exact lookup against one pinned snapshot. |
| Transition: Terms → versioned meanings | Query is based on the exact WORD term text/ID; output is a versioned meaning. |
| Position 07 MANDATORY | No SKIPPED outcome; invalid invocation is FAILED. Missing/ambiguous terms are explicit semantic outcomes after FIRED. |
| Unknown/ambiguous values are not guessed | UNRESOLVED / AMBIGUOUS / CONFLICT retained with candidate IDs. |
| Canonical controlled artefacts require owner/version/approval/signature/trust | Snapshot is TEST_ONLY and unauthenticated; no production approval is claimed. |
| Definitions must not mutate the canonical ten-field record | No record adapter or field mutation exists; receipt says `ten_field_record_effect=NONE`. |
| MODE is not inferred or changed by semantic resolution | Optional exact MODE echo; receipt states `NO_CHANGE`. |
| Domain is assigned after PACK | No domain default; before domain context only GLOBAL entries are eligible. |

## Open contract decisions (Item 009)

1. Freeze the production definition-entry schema and controlled identifier syntax.
2. Freeze term-ID and meaning-ID relationship to the upstream WORD term result.
3. Approve language-tag syntax and alias policy; this candidate deliberately performs exact matching only.
4. Define domain/scope precedence. This candidate holds simultaneous global and domain-specific matches as AMBIGUOUS.
5. Define supersession chain validation and effective-time conflict rules for the production registry.
6. Define registry signature, owner authority, approval/revocation verification and independent snapshot anchoring.
7. Freeze the normative input/output envelope, ARC event linkage, error registry and per-claim result vocabulary.
8. Allocate Item 007/009 file IDs through the current Item 001 register; none are asserted by this package.

## Status boundary

This is an implementation candidate and local synthetic test harness. It is not the Item 009 contract, does not modify Item 005, and does not qualify the 39-engine runtime.
