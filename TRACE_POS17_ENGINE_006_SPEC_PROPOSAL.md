# PRIME Engine 006 — TRACE (TRC)

**Status:** `PROPOSED_NOT_RATIFIED` / TEST_ONLY implementation candidate  
**Normative baseline:** owner-ratified MSSV V2.0.0; the master specification identifies TRACE as the exact-source/provenance-lineage engine  
**Canonical engine ID:** `006`  
**Canonical name:** `TRACE`  
**Filename alias:** `TRC`  
**Firing position:** `17`  
**Class:** `SKILL`  
**Proposed implementation class:** `ProvenanceRecorder`  
**Proposed Item 007 implementation path:** `007.26_POS17_TRACE_TRC.py`  
**Item 009 contract/test allocation:** NOT_VERIFIED HERE — do not infer an Item 009 number  
**Implementation profile:** `TEST_ONLY`  
**Candidate version:** `0.1.1-test-only`

---

## 1. Identity and canonical position

TRACE has immutable canonical identity `006` and firing position `17`. Those are separate identifiers. TRACE is one of the 29 SKILLS. It is not a SPINE, ORC, ARC controller, LOG replacement or additional firing position.

The adjacent canonical positions are:

| Position | Engine ID | Engine | TRACE relationship |
|---:|---:|---|---|
| 16 | 037 | ACT | Supplies an action/result reference when relevant. |
| **17** | **006** | **TRACE** | **Follows source and provenance lineage.** |
| 18 | 007 | LINK | Validates dependency, evidence and cause links under its own contract. |
| 19 | 005 | CHANGE | May create a new version/supersession representation without rewriting history. |

The MSSV-aligned field mapping makes TRACE applicable to `SEQUENCE` and `SOURCE`. That is eligibility, not a command to run on every claim. Approved domain activation and preconditions control invocation.

## 2. Purpose

TRACE follows an explicitly supplied provenance graph from one root node. It produces a deterministic trace manifest identifying the reachable nodes and registered provenance links, with exact content/link hashes and their stable reference identifiers.

The graph is a representation of source/provenance lineage. TRACE does not infer missing edges, create a source relationship, or decide that a source is authoritative merely because it appears in the graph.

### 2.1 Core responsibilities

TRACE MUST:

1. Accept an explicit root node/reference.
2. Accept a bounded set of graph nodes and link edges.
3. Verify the exact SHA-256 of every supplied node's `content_bytes` against its declared `content_sha256`.
4. Verify the exact SHA-256 of every supplied link's `link_bytes` against its declared `link_sha256`.
5. Resolve edge endpoints against stable `node_id` values.
6. Resolve link kinds by stable `entry_id` in a pinned registry snapshot.
7. Verify that each edge is bound to the same registry ID and version used by the trace.
8. Traverse only edges whose registered `relation_class` is exactly `PROVENANCE`.
9. Sort outgoing provenance edges deterministically by `link_id`.
10. Detect cycles in the reachable provenance subgraph.
11. Enforce declared node, edge, depth and total-byte limits.
12. Return exact reachable node and edge references, hashes, counts and an immutable trace-manifest digest.
13. State explicitly which trust, truth and causal assessments were not performed.

`node_id` is the stable source-log/artifact reference token supplied by the caller. `content_sha256` binds that reference to the exact bytes supplied in this TEST_ONLY request. The external storage/log adapter must resolve the reference against the authoritative store for production use; this package does not query or authenticate an external store.

## 3. TRACE versus LINK, PROVE and LOG

| Engine | Responsibility | TRACE boundary |
|---|---|---|
| TRACE (006), position 17 | Follow source/provenance lineage | Enumerates reachable nodes and registered provenance links; recomputes supplied node/link byte hashes. |
| LINK (007), position 18 | Validate dependency, evidence and cause links | Owns semantic link/CAUSE validation, earlier-sequence checks and promotion Gate 5. |
| PROVE (008), position 30 | Capture/assess evidence against an exact claim | Owns evidence acquisition/receipt and promotion Gate 1. |
| CHECK (032), position 32 | Match, independence and amount validation | Owns promotion Gates 2–4. |
| LOG (038), position 35 | Durable append-only commit and integrity evidence | Owns canonical ledger/event persistence, read-back and promotion Gate 7. |

TRACE MUST NOT authenticate source identity, validate signatures, verify trusted-key status, prove custody, decide causal truth, decide claim truth, award a promotion gate, modify a record or commit a ledger event. A digest match proves only that the supplied bytes match the supplied expected digest under SHA-256; it does not prove authenticity or authority.

## 4. Ten-field record boundary

The canonical PRIME record remains exactly ten fields in this order:

`SEQUENCE, LOCATION, MODE, SOURCE, RELATION, TARGET, QUANTITY, RESULT, OBSERVATION, CAUSE`.

TRACE does not add provenance fields to the canonical record. Node references, link references, hashes, link-kind registry data, traversal order, trace ID, implementation version, limits, timestamps and verification findings remain external metadata/manifest fields.

TRACE does not change MODE 0 or MODE 1 and cannot promote a MODE 0 record. It is not one of the seven promotion gates.

## 5. Input contract

The candidate `ProvenanceRecorder.trace(request)` accepts exactly these top-level request keys:

- `trace_id`
- `root_node_id`
- `nodes`
- `edges`
- `link_kind_registry`
- `limits`

### 5.1 Nodes

Each node contains:

- `node_id`: non-empty stable source-log/artifact reference;
- `node_kind`: non-empty declared kind;
- `content_bytes`: exact bytes for that referenced object;
- `content_sha256`: lowercase 64-character SHA-256 hex digest of those exact bytes;
- `sequence`: optional for non-record nodes; required positive integer for `node_kind == "RECORD"`.

A node ID is unique within the submitted graph. Node bytes are not decoded, normalized, rewritten or executed. The candidate stores byte length and digest in the trace manifest, not the full source bytes.

### 5.2 Edges

Each edge contains exactly:

- `link_id`: unique immutable link reference;
- `source_node_id`: existing source node;
- `target_node_id`: existing target node;
- `link_kind_id`: stable ID in the pinned link-kind registry;
- `registry_id` and `registry_version`: exact pinned registry identity;
- `link_bytes`: exact bytes of the link representation;
- `link_sha256`: lowercase SHA-256 digest of those exact link bytes.

Both endpoints must exist in the submitted node set. Duplicate link IDs, missing endpoints, unregistered/disabled link kinds and registry version mismatches are rejected.

### 5.3 Link-kind registry

The registry envelope contains exactly `schema_id`, `schema_version`, `registry_id`, `registry_version`, `canonicalization_id`, `entries` and `content_digest`.

Each entry contains exactly `entry_id`, `relation_class` and boolean `enabled`. The registry digest is calculated over the envelope excluding `content_digest` using this candidate's deterministic UTF-8 JSON representation (sorted object keys, compact separators, no non-finite values). Entry-array order is part of the supplied registry representation and is not silently rewritten.

The digest check detects inconsistency between the supplied registry body and its digest. It does not validate a signature, owner, approval, key, revocation status or production authority. The output explicitly marks signature approval as `NOT_VERIFIED_BY_TRACE`.

### 5.4 Limits

`limits` contains exactly four integer values:

| Limit | Meaning |
|---|---|
| `max_nodes` | Positive maximum number of supplied nodes. |
| `max_edges` | Non-negative maximum number of supplied edges. |
| `max_depth` | Non-negative maximum provenance traversal depth from the root (root depth is zero). |
| `max_total_bytes` | Non-negative maximum sum of all supplied node and link byte lengths. |

Booleans are not integers for these inputs. The byte budget applies to all supplied nodes and edges, including unreachable nodes/edges, so irrelevant material cannot bypass the declared input budget.

## 6. Traversal semantics

1. Build adjacency only from edges whose registered `relation_class` is `PROVENANCE`.
2. Sort each node's outgoing provenance edges by `link_id` using deterministic string order.
3. Run depth-first traversal from `root_node_id`.
4. Emit each node the first time it is visited.
5. Emit the link ID when its outgoing edge is traversed.
6. If an edge reaches an active node, reject with `TRACE_CYCLE_DETECTED`.
7. If an edge reaches a completed node, retain that edge in traversal order but do not re-emit the target node.
8. Reject when the next node depth would exceed `max_depth`.
9. Exclude unreachable nodes and non-PROVENANCE edges from the output manifest.

The implementation uses iterative DFS, not recursive Python calls, so a deep graph within declared limits does not depend on the interpreter recursion limit.

## 7. Output contract

Successful execution returns:

- `trace_manifest`: manifest with schema/version, trace ID, canonical engine ID/name/position, implementation version, TEST_ONLY profile, registry ID/version/digest, root node ID, deterministic node/edge traversal order, reachable node/edge summaries, explicit lineage-reference arrays, counts, check dispositions and side-effect declarations;
- `trace_sha256`: SHA-256 of the manifest's candidate canonical JSON bytes;
- `slot_outcome`: `FIRED`.

The manifest MUST declare:

- node/link hash checks: `PASS`;
- registry resolution and endpoint resolution: `PASS` for the bounded supplied inputs;
- source/log reference and provenance-link reference bindings: preserved as IDs plus hashes;
- signature authenticity: `NOT_ASSESSED_BY_TRACE`;
- truth assessment: `NOT_PERFORMED`;
- causal assessment: `NOT_PERFORMED_BY_TRACE`;
- record mutation, ledger write, event persistence and promotion: `NOT_PERFORMED`.

The output digest is a TEST_ONLY reproducibility/integrity digest. It is not a digital signature, trusted checkpoint, canonical record hash or proof of production source authenticity.

## 8. Determinism and immutability

For identical request bytes/values and pinned registry data, the same traversal order and manifest digest must result. The implementation does not mutate the supplied request, nodes, edges or registry.

The registry and graph are read-only inputs. The candidate has no file-system, network, ledger, event-store, ARC-controller, signing-key or production side effects.

## 9. Errors

The candidate uses these error codes:

- `TRACE_INPUT_INVALID`
- `TRACE_REGISTRY_UNPINNED`
- `TRACE_REGISTRY_DIGEST_MISMATCH`
- `TRACE_NODE_HASH_MISMATCH`
- `TRACE_EDGE_HASH_MISMATCH`
- `TRACE_DUPLICATE_NODE`
- `TRACE_ENDPOINT_NOT_FOUND`
- `TRACE_LINK_KIND_UNKNOWN`
- `TRACE_ROOT_NOT_FOUND`
- `TRACE_CYCLE_DETECTED`
- `TRACE_LIMIT_EXCEEDED`

These implementation error identifiers are not claimed to be registered in the master error catalogue. Item 009 must allocate/map them before formal contract ratification. Unknown errors remain fail-closed.

## 10. ARC boundary

TRACE is canonical position 17. This candidate returns `slot_outcome = FIRED` only after successful trace execution. It does not itself emit/persist an ARC event or decide whether a domain profile must FIRE or SKIP. The controller must bind the result to ARC run/position 17 and record exactly one run-level outcome. A skipped, failed or aborted position remains represented in its original slot.

The actual signed criticality table and activation matrix govern production invocation; neither is embedded or inferred by this package.

## 11. Security and production exclusions

This candidate treats node/link bytes as untrusted data and never executes them. It applies strict key sets, SHA-256 verification, endpoint resolution, pinned registry ID/version checks, duplicate-ID rejection, cycle detection and explicit resource limits.

The candidate does NOT provide:

- external source-log retrieval or authority authentication;
- cryptographic signature verification or trusted-key/revocation checks;
- creator identity authentication;
- link semantic/cause validation (LINK's responsibility);
- evidence receipt creation or claim-match assessment (PROVE/CHECK responsibilities);
- durable idempotency or concurrent persistent writes;
- append-only event/ledger persistence or independent read-back (LOG responsibility);
- live dispatcher/ARC integration;
- production registry approval or external checkpoint anchoring.

These capabilities remain `NOT_TESTED`, `NOT_PROVED` or `NOT_QUALIFIED`. They must not be represented as complete because local tests pass.

## 12. Conformance test scope

The package-local `unittest` suite covers canonical identity, position, source/log and link reference preservation, deterministic traversal order, provenance-only traversal, non-provenance exclusion, convergent graph behaviour, cycles, deep traversal, duplicate identifiers, missing endpoints, node/link hash mismatches, registry digest/pin/entry failures, root failures, strict request/limit schema, boolean numeric rejection, all four limits, input immutability, and explicit non-assessment/side-effect declarations.

The test module is not an Item 009-allocated conformance file and its execution does not ratify the proposed contract.

## 13. Allocation and status

The prior Library build uses implementation filename `007.26_POS17_TRACE_TRC.py`, following the firing-position-based proposed Item 007 sequence. The current Item 001 register/path and permanent Item 007 branch are not re-read in this build; therefore the filename remains a proposed allocation, not a proved formal reservation. No Item 009 contract or test number is invented.

**Disposition:** standalone TEST_ONLY candidate built and locally tested. Item 009 contract ratification, Item 001 allocation/read-back, live binding manifest approval, dispatcher integration, canonical ARC persistence/read-back, Windows verification and production qualification remain open.
