# PRIME Engine 012 — OPERATE (OPR)

**Package status:** TEST_ONLY implementation candidate; not ratified, not registered and not production-qualified.  
**Governing authority:** owner-ratified Item 005 MSSV V2.0.0 only.  
**Build date:** 2026-12-31 (Africa/Johannesburg).  
**Minimum intended Python:** 3.11+.  
**Implementation owner:** Item 007 — PRIME Runtime Core.  
**Contract and conformance-test owner:** Item 009 — Semantic Tester.

## 1. Canonical identity

| Property | Value |
|---|---|
| Canonical engine ID | `012` |
| Engine | `OPERATE` |
| Acronym | `OPR` (filename alias only) |
| Firing position | `23` |
| Class | `SKILL` |
| Proposed implementation file | `007.32_POS23_OPERATE_OPR.py` |
| Proposed binding class | `RestrictedArithmetic` |
| Proposed Item 007 path | `007_PRIME_RUNTIME_CORE/007.32_POS23_OPERATE_OPR.py` |
| Item 007 allocation status | PROPOSED; formal Item 001 reservation NOT_VERIFIED |
| Item 009 contract/test IDs | NOT_ALLOCATED_OR_NOT_VERIFIED; no IDs invented |

Engine ID and firing position are separate permanent properties. OPERATE is engine `012`; it is not engine `023` COMPARE. It occupies position 23, after ACT (037, position 16) and before CALCULATE (027, position 24).

## 2. Governing requirement and responsibility

MSSV V2.0.0 §7.1 separates two responsibilities:

- **OPERATE (012, position 23):** applies one explicitly named, permitted operator.
- **CALCULATE (027, position 24):** evaluates that operator using the declared arithmetic model.

The primitive operators are exactly `+`, `-`, `*` and `/`. Exponentiation, modulo, unit conversion, aggregation and domain-specific operations require separately declared, versioned rules. Exact decimal/rational arithmetic is required where appropriate. Binary floating point is not authoritative for financial, measurement or evidential quantities. Division by zero, overflow, invalid dimensions, missing operands, unsupported operators and non-finite values fail closed. Rounding mode and precision must be declared before calculation and recorded in external metadata. Unit conversion requires a pinned conversion table and compatible dimensions.

The canonical field mapping makes OPERATE relevant to `RELATION` and `QUANTITY`. This candidate requires the selected operator to be bound to the input record's `RELATION` field and both numeric operands to be bound to `QUANTITY` field references.

## 3. Strict boundary: OPERATE does not calculate

This package intentionally does **not** compute `+`, `-`, `*` or `/`. It validates and binds the operator and its exact operands into a deterministic operation-application plan for CALCULATE. The returned plan states:

- `responsible_engine_id = 027`;
- `responsible_step_no = 24`;
- `result_state = NOT_EVALUATED`;
- `result_value = null`.

The `null` above is a value in the separate operation-result envelope, not a PRIME record field or a substitute for a missing observation. No numeric result is fabricated. CALCULATE owns evaluation and its numeric result.

OPERATE does not mutate any of the ten PRIME record fields, change MODE, award a verdict, infer truth, promote MODE 0 to MODE 1, satisfy a promotion gate or append to a ledger.

## 4. Request contract implemented by this candidate

The `RestrictedArithmetic.apply(request)` method accepts one mapping with this exact top-level key set:

```json
{
  "request_id": "REQ-TEST-0001",
  "idempotency_key": "IDEMP-TEST-0001",
  "input_record": {
    "sequence": 10,
    "record_hash": "<64 lowercase hex characters>",
    "mode": 0
  },
  "operator": "+",
  "operator_source": {
    "sequence": 10,
    "record_hash": "<same input record hash>",
    "field": "RELATION"
  },
  "left": {
    "value": "2.50",
    "unit_id": "m",
    "source": {
      "sequence": 8,
      "record_hash": "<64 lowercase hex characters>",
      "field": "QUANTITY"
    }
  },
  "right": {
    "value": "1.25",
    "unit_id": "m",
    "source": {
      "sequence": 9,
      "record_hash": "<64 lowercase hex characters>",
      "field": "QUANTITY"
    }
  },
  "arithmetic_model": {"model_id": "EXACT_RATIONAL", "version": "1"},
  "ruleset": {"ruleset_id": "PRIMITIVE_OPERATORS", "version": "1"},
  "rounding": {"mode": "NONE", "precision": "EXACT"}
}
```

All identifiers and hashes are synthetic in this example. The engine validates the shape and syntax of source references; it does not query a real ledger to resolve or authenticate them. The caller/approved runtime adapter must verify the actual source record bytes, field values and source hashes before production dispatch.

## 5. Exact numeric and dimension behaviour

Accepted exact input forms are:

- Python integers;
- finite `Decimal` values;
- finite decimal strings;
- `Fraction` values;
- rational mappings with integer `numerator` and non-zero integer `denominator`.

Booleans, binary floats, NaN, infinities, malformed decimal strings and zero rational denominators are rejected. Configurable lexical and integer-bit limits prevent unbounded numeric inputs. OPERATE estimates the maximum exact result size and rejects operations that exceed the configured budget; it does not calculate the numeric result.

Unit IDs must resolve in a pinned, versioned TEST_ONLY registry. The registry identifies each unit's dimension vector. Rules:

1. `+` and `-` require matching dimensions **and the same unit ID**. Different unit IDs are rejected; no implicit conversion occurs.
2. `*` adds dimension exponents and emits a derived unit expression.
3. `/` subtracts dimension exponents and emits a derived unit expression.
4. Exact zero divisors fail closed before the CALCULATE handoff.
5. Unit conversion is not implemented. It would require an approved pinned conversion table, compatible dimensions and a separately reviewed contract.

This implementation's unit registry is a local synthetic fixture; it is not the controlled production ontology/unit registry.

## 6. Rounding declaration

A rounding declaration is mandatory in every request. Exact/no-rounding is explicitly represented as:

```json
{"mode": "NONE", "precision": "EXACT"}
```

An explicit rounding mode must carry a decimal precision from 0 to 100. OPERATE validates and passes this declaration to CALCULATE; it does not round any value.

## 7. Output contract

A successful call returns a deterministic `PRIME-OPERATE-APPLICATION` envelope containing:

- engine ID/name, position, class and candidate implementation version;
- request ID, idempotency key, request hash and application ID;
- exact input-record identity and MODE;
- operator and its `RELATION` source reference;
- both exact rational operands, units, dimension vectors and `QUANTITY` source references;
- arithmetic-model and ruleset IDs/versions;
- unit-registry ID/version/digest and TEST_ONLY fixture label;
- CALCULATE handoff position and `NOT_EVALUATED` result state;
- derived result dimensions/unit expression;
- explicit rounding declaration;
- MODE-preservation/no-promotion indicators;
- application digest and explicit non-claims.

The local digest uses deterministic Python JSON serialization with domain separation. It is not RFC 8785/JCS, a digital signature, an issuer identity, a trusted registry attestation, or a production result hash.

## 8. Errors and fail-closed behaviour

Typed errors include unsupported operator, missing/invalid operand, malformed exact value, non-finite input, numeric/size budget exceeded, unknown unit, unit mismatch, dimension mismatch, zero divisor, invalid source reference, invalid rounding policy and canonicalization failure. No fallback to floating point, operator guessing, unit guessing, default operand, silent coercion or placeholder result occurs.

## 9. Execution profile and side effects

- Execution profile is permanently `TEST_ONLY` in this candidate.
- Standard library only; no package installation required.
- No network, filesystem writes, database, sequence allocator, ledger, ARC, dispatcher, cryptographic key, production registry or external service access.
- No arithmetic evaluation; no result record; no mutation of PRIME records.
- Source-reference resolution and authentication: NOT_IMPLEMENTED.
- Idempotency key is bound into the request/application digest only; replay deduplication is NOT_IMPLEMENTED.
- Application digest is a local integrity check only; no signature or authority proof exists.

## 10. Test coverage and run command

The local `unittest` suite covers identity/position, operator allow-list, exact integer/decimal/rational parsing, negative and zero values, boolean/float/non-finite rejection, malformed/missing operands, size limits, operator-source and operand-field binding, historical/future source sequence checks, unit and dimension compatibility, dimension algebra, zero division, rounding declarations, required model/ruleset versions, MODE preservation, strict schemas, deterministic request/application hashes and tamper detection.

Run from this package directory:

```powershell
py -3.11 -W error::ResourceWarning -m unittest discover -s tests -p "test_*.py" -v
```

No dependency installation is required.

## 11. Decisions required from Item 009 / controlled artefacts

Before contract ratification or production qualification, Item 009 and the relevant controlled-artefact owners must settle at least:

1. Exact request/result schema and the canonical serialization implementation.
2. Binding between the operator token and the actual input record `RELATION` value.
3. Rules for operand provenance, historical record resolution and authentication.
4. Exact unit registry schema, base-unit model, conversion table and unit-conversion permission.
5. Decimal/rational storage, maximum precision/size and overflow policy.
6. Rounding vocabulary, precision meaning and CALCULATE handoff semantics.
7. Error/status-code mapping and per-claim/ARC event representation.
8. Idempotency, concurrency, replay, persistence and read-back requirements.
9. Binding to CALCULATE (027, position 24) and the approved 39-engine binding manifest.
10. Windows/POSIX test environments, independent conformance evidence and production qualification gates.

No Item 009 file IDs are proposed in this package. Item 001 allocation must be checked before any numbered contract/test files are created.

## 12. Qualification summary

| Deliverable | Status |
|---|---|
| Canonical identity `012`, position `23`, class `SKILL` | DEFINED by MSSV V2.0.0 |
| Proposed Item 007 source file | CREATED in this local TEST_ONLY package; Item 001 allocation NOT_VERIFIED |
| `RestrictedArithmetic` class | Implemented candidate; controlled binding NOT_PROVED |
| Primitive operator validation | Implemented and locally tested |
| Exact operand representation | Implemented and locally tested |
| Rounding declaration validation | Implemented and locally tested; rounding delegated to CALCULATE |
| Unit/dimension checks | TEST_ONLY fixture behaviour implemented; production unit registry NOT_PROVED |
| CALCULATE evaluation | NOT_IMPLEMENTED here; remains engine 027 responsibility |
| Item 009 contract/test allocation and ratification | NOT_DONE / NOT_VERIFIED |
| ARC, ledger and dispatcher integration | NOT_TESTED |
| Windows-host run | NOT_TESTED |
| Production qualification | NOT_QUALIFIED |
