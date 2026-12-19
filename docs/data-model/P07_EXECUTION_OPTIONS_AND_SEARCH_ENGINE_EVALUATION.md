# HLA — P-07 execution options and search-engine evaluation brief

**Version:** 0.1.0  
**Date:** 2026-12-19  
**Status:** Decision support only; no engine, technology stack, legal policy, event schema, physical model or gate status is changed by this document.  
**Scope:** Package 5 search/ACL benchmark options and executable paths for the remaining P-07 evidence packages and dependent gates.  
**Canonical execution:** HLA PR #42 integrated Stage 3 branch.

## 1. Executive recommendation

1. **Package 5:** run a controlled two-candidate benchmark: PostgreSQL Full Text Search (FTS) as the in-database baseline and OpenSearch as the dedicated-search challenger. Keep Meilisearch as an optional third candidate only if product owners prioritize typo-tolerant, low-operations search enough to justify an additional test. Do not select a search engine or hybrid architecture before evidence and explicit owner decision.
2. **Package 2 / P07-G09:** convert the 11 approved synthetic defaults into module-owner contract requests, then implement adapters only after each module owner supplies source-backed command/query and resolver contracts. Continue test-only work in the meantime.
3. **Package 6 / P07-G06:** keep legal conclusions and retention/erasure implementation blocked as directed. Continue source inventory preparation and privacy-safe technical controls without inferring actual data flows or legal basis.
4. **Other dependent gates:** continue independent documentary/property/constraint/event reconciliation work in parallel, but do not invent owner decisions, event edges, role mappings or production physical implementation.
5. **P07-G10/G11:** conduct the final audit only after evidence reconciliation; G11 acceptance remains a separate explicit owner decision after G10 passes.

This is an execution recommendation, not a change to ADR-009, ADR-010, ADR-011 or any gate.

## 2. Package 5 — search engine comparison

### 2.1 Candidate set

| Candidate | What it is | Advantages to test | Main risks / limits | Role in the benchmark |
|---|---|---|---|---|
| A. PostgreSQL FTS | Search vectors, language configurations, ranking and GIN/GiST indexes in the accepted PostgreSQL storage candidate | One primary data platform; fewer moving parts; transactional updates; straightforward joins and ACL predicates; GIN is PostgreSQL's preferred full-text index for regular search | Search CPU competes with transactional workloads; ranking, facets and typo behavior may need custom work/extensions; language quality must be measured per HLA language; scale-out and independent search tuning are more constrained | Mandatory baseline |
| B. OpenSearch | Dedicated distributed search/index service | Rich query DSL, filters, aggregations/facets, independent indexing/search capacity and document-level security features | Separate service and operational burden; eventual index freshness; mapping/analyzer complexity; cluster sizing, backups, upgrades and security integration; DLS is not a substitute for HLA owner authorization | Primary challenger |
| C. Meilisearch (optional) | Dedicated search service focused on user-facing full-text relevance and typo tolerance | Simple search API and ranking controls; built-in typo tolerance can improve forgiving discovery; lower conceptual setup than a full analytics/search cluster | Typo tolerance can create false positives in massive or multilingual datasets; validate morphology, language-specific behavior, facets, ACL filters, deletion/rebuild and operational controls; may be less suitable for complex query/aggregation needs | Optional challenger if search UX simplicity/typo tolerance is a top product requirement |
| D. Hybrid PostgreSQL + dedicated index | PostgreSQL remains source of truth; OpenSearch or Meilisearch is a derived, rebuildable index | Separates transactional and search workloads; permits richer search without changing canonical ownership; can scale search independently | Highest consistency and operational complexity; asynchronous freshness, deletion propagation, ACL leakage, replay/rebuild and dual-system observability must be solved | Architectural fallback, not a starting assumption |

### 2.2 ADR fit and security boundary

- ADR-002 accepts PostgreSQL as the initial unified graph store; it does **not** select PostgreSQL FTS as the final search engine.
- ADR-009 remains Open. The search comparison must not be used to silently approve the complete application stack or deployment topology.
- ADR-011 accepts the evaluation policy, not an engine. Any index remains derived, version-aware, ACL-aware, deindexable and rebuildable.
- The canonical owner modules remain authoritative for visibility and authorization. Search filters must be generated from a trusted server-side authorization decision or a rigorously verified projection. A search engine's own document-level security is defense-in-depth, not the HLA authorization source of truth.
- OpenSearch documentation notes that document-level security limits read visibility but does not generally restrict write operations; the HLA integration must separately constrain indexing/update/delete privileges and enforce owner authorization before results are disclosed.
- No candidate may expose stale, hidden, retracted, private or revoked content. Unknown ACL state, resolver timeout, stale index version or failed revocation propagation must fail closed.

### 2.3 Decision matrix (qualitative hypotheses, to be measured)

| Criterion from ADR-009/011 | PostgreSQL FTS | OpenSearch | Meilisearch | Hybrid |
|---|---|---|---|---|
| Local-first / low initial operations | Strong hypothesis | Weaker; extra service | Medium; extra service but simpler setup hypothesis | Weakest |
| Search feature depth / query composition | Medium | Strong hypothesis | Medium | Strong, with integration cost |
| Facets / aggregations | SQL can provide them; measure query cost | Strong native aggregation model | Validate required facet semantics | Strong, but cross-system complexity |
| Multilingual morphology | Per-language PostgreSQL configurations; test Russian/English and any other owner-approved languages | Analyzer/plugin/configuration dependent; test every target language | Tokenization and typo behavior require language-specific validation | Depends on selected engine |
| Typo tolerance | Not a native core FTS strength; extensions/custom logic may be considered separately | Configurable query/analyzer strategies; test exact requirements | Built-in configurable typo tolerance | Depends on selected engine |
| ACL filtering | SQL predicates can join authoritative visibility/access data | Filter clauses and optional DLS; still needs HLA owner checks | Filterable attributes; still needs HLA owner checks | Hardest consistency problem |
| Freshness / revocation | Transactional visibility checks can be current if queries use source tables | Derived index lag must be measured | Derived index lag must be measured | Highest risk |
| Rebuild / deletion | Rebuild index from source tables | Explicit reindex pipeline and tombstone/deletion verification | Explicit reindex pipeline and deletion verification | Must prove replay, full rebuild and convergence |
| Operational / resource cost | Fewer services, but shared DB resource contention | Additional cluster, shard and lifecycle operations | Additional service, simpler operational profile hypothesis | Highest combined cost |
| Portability / lock-in | SQL-standard surface plus PostgreSQL-specific FTS | Search DSL and mappings are engine-specific | API/ranking semantics are engine-specific | Application adapter can help, but index semantics still differ |

### 2.4 Proposed benchmark design

Use the already owner-approved synthetic growth profile. Do not alter its approved volumes:

- 100,000 canonical entities
- 1,000,000 relations
- 250,000 content revisions
- 100,000 search documents
- 10,000 synthetic actors
- intended later load: 100 sustained / 500 burst concurrency
- five cold and five warm repeats
- report p50/p95/p99, throughput, errors and resource use

Before the engine-backed run, pin a disposable benchmark environment manifest: exact engine/version, OS/container image, CPU, RAM, storage, configuration, seed, generator version, index mappings/configurations and schema fixture. This is a benchmark environment only, not production provisioning.

**Workload slices to execute identically on each candidate:**

1. Exact identifier and title lookup.
2. Full-text queries by each owner-approved language; include morphology, stemming/tokenization, phrase and multi-term queries.
3. Mixed-language and Unicode queries, only for languages actually in HLA's approved content scope.
4. Typo/no-typo pairs, synonyms and ranking relevance judged against a labelled query-result set.
5. Type, status, date and taxonomy filters; facets/aggregations where the UI requires them.
6. Public-only queries; protected queries with explicit synthetic authorization fixtures; denied, stale, retracted and revoked targets.
7. Index create/update/delete, deindexing, rebuild and post-rebuild convergence.
8. Sustained and burst concurrency, including simultaneous content updates and ACL changes.
9. Failure cases: unavailable index, delayed update, stale version, resolver timeout, partial rebuild, retry and duplicate delivery.

**Metrics:**

- p50 / p95 / p99 latency per query class and per authorization class;
- throughput, timeout/error rate and rejected requests;
- CPU, memory, disk I/O, storage/index size and database contention;
- indexing throughput, freshness lag, delete/revocation propagation time and rebuild duration;
- result quality: precision@k / recall@k or a documented human-labelled relevance score;
- ACL leakage: expected-deny records returned must be exactly zero;
- reproducibility: raw result files, environment manifest, seed, run command and artifact hashes.

Do not create numeric acceptance thresholds from guesses. The owner-approved profile specifies measurement shape, not SLO values. Establish a measured baseline, then submit explicit threshold recommendations for owner approval.

### 2.5 Recommended execution sequence

**Phase 1 — mandatory baseline:** PostgreSQL FTS. Test language configurations, GIN index, ranking, SQL filters/facets, update/delete, ACL joins and DB resource contention.

**Phase 2 — primary challenger:** OpenSearch on the same corpus and query mix. Test analyzers, query DSL, filters/aggregations, indexing lag, DLS only as defense-in-depth, and the full HLA authorization wrapper.

**Phase 3 — optional challenger:** Meilisearch only if Phase 1/2 leave a product-relevant gap around typo tolerance, search simplicity or operational cost. Do not add it merely to increase the number of engines tested.

**Phase 4 — hybrid evaluation:** only if PostgreSQL FTS fails measured search needs and a dedicated engine demonstrates a meaningful benefit. Test outbox/CDC or another approved indexing mechanism only after event/owner contracts authorize it. Until then, a deterministic benchmark-only bulk index build is sufficient.

**Decision output:** a scorecard with measured evidence, trade-offs, operational cost, security/revocation behavior and a recommendation. Product owner explicitly selects the engine; ADR-011 and the relevant ADR-009 component are updated only after approval.

## 3. Remaining packages and gates — execution options

### 3.1 Package 2 / P07-G09 — typed references, owner contracts and adapters

**Current boundary:** all 11 product-owner defaults are approved for synthetic conformance tests only; 34/34 new synthetic assertions passed. This does not approve module-owned APIs/contracts or production adapters. Production adapters verified: 0; module-owner contracts verified: 0.

| Option | Execution | Advantages | Cost / blocker | Recommendation |
|---|---|---|---|---|
| A. Synthetic-only continuation | Expand negative/property tests and fixture coverage; keep every owner contract marked pending | Immediately executable; improves fail-closed confidence | Cannot close G09 or prove runtime integration | Continue in parallel |
| B. Owner-contract closure by module | Send each of the 11 field-specific contract requests to the responsible module owner; obtain exact resolver/command/query, identity/version, lifecycle/visibility, authorization and error semantics; then implement adapter and contract tests | Produces real source-backed evidence and a path to G09 | Requires named accountable owners and explicit responses | Preferred closure path |
| C. Defer unresolved fields | Keep the 11 rows explicitly blocked; close only already approved, independently testable subsets | Avoids invented contracts | G09 remains open; cross-module features remain constrained | Use only where owners are unavailable |

**Execution steps:** (1) preserve the current synthetic oracle; (2) create one response packet per owner domain, bundling related fields; (3) record APPROVE/AMEND/REJECT/DEFER; (4) implement exact contract tests; (5) add production adapter only when the owning module implementation exists; (6) verify fail-closed runtime behavior and cross-module access boundaries.

**Acceptance:** 31/31 typed-reference dispositions explicit; all 11 rows have source-backed module-owner contracts or named blockers; production adapters and visibility checks are verified separately. Do not infer that 34/34 synthetic tests closes G09.

### 3.2 Package 6 / P07-G06 — data inventory, privacy and legal

**Current boundary:** 12 domains × 9 candidate locations = 108 UNASSESSED pairs; no source-backed flow map, accountable data-owner mapping, qualified legal review or owner-approved retention/erasure policy. Owner direction is to preserve legal issues as blockers while independent technical work continues.

| Option | Execution | Advantages | Cost / blocker | Recommendation |
|---|---|---|---|---|
| A. Safe technical continuation | Maintain UNKNOWN/UNASSESSED inventory; minimize payloads; avoid new personal-data fields/locations; keep external AI transfer off by default; quarantine imports; preserve access controls; design deletion hooks without enabling automatic deletion | Executable without legal assumptions | Does not close G06 | Continue now |
| B. Data-owner fact-finding | For each of 12 domains, obtain named owner, source systems, data categories, purposes, recipients, locations, copies, backups, search/cache/AI paths and deletion routes; attach source evidence | Establishes facts needed for legal analysis | Requires accountable data owners and system evidence | Preferred next external-input step |
| C. Qualified legal review and policy | Once facts and jurisdictions are confirmed, obtain qualified counsel's advice; then owner approves lawful basis, retention, erasure, exceptions, legal hold, audit retention and backup expiry | Creates defensible policy and closure path | Cannot start meaningfully without facts/counsel; owner approval required | Sequence after B |
| D. Keep legal stream blocked | Continue independent technical work; leave all legal conclusions and dependent jobs disabled/deferred | Respects current owner instruction | G06 remains Deferred/Open | Mandatory fallback if B/C unavailable |

**Acceptance:** source-backed domain/location/flow inventory; named accountable owners; jurisdiction-specific qualified legal review; explicit owner-approved policy; testable lifecycle and derived-copy cleanup. No retention/deletion automation before approval.

### 3.3 Package 5 / P07-G04 — workload, search and ACL performance

**Current boundary:** approved synthetic corpus exists and was read back; 22/22 in-memory ACL/revision correctness assertions passed. No DB/search engine-backed benchmark, EXPLAIN, concurrent request measurements or numeric SLO exists.

| Option | Execution | Advantages | Cost / blocker |
|---|---|---|---|
| A. Harness readiness only | Build identical adapters, query catalogue, labelled relevance set, EXPLAIN capture and metrics output without committing to an engine | Safe and immediately executable | Does not satisfy performance gate |
| B. PostgreSQL FTS baseline | Use a pinned disposable PostgreSQL benchmark environment and run the approved workload | Tests the lowest-complexity candidate aligned with ADR-002 | Requires engine environment and owner approval to treat it as candidate baseline |
| C. PostgreSQL vs OpenSearch comparison | Execute identical corpus, queries, ACL wrappers, concurrency and measurement protocol on both | Strongest decision evidence for ADR-011 | More implementation/operations effort |
| D. Hybrid | Evaluate only after B/C demonstrate a measurable need for independent search | May separate transactional and search load | More consistency and operations complexity |

**Recommendation:** A in parallel with B, then C. Keep numeric SLO approval after measurement. P07-G04 remains Open until the required evidence and owner acceptance exist.

### 3.4 ADR-005 / P07-G01 — canonical content representation

**Current boundary:** Option D scope decision is accepted; A/B/C representation choice remains open; F-01 provenance/permission remains unresolved. Existing parser/sanitizer and serializer evidence is bounded and synthetic.

| Option | Execution | Advantages | Cost / blocker |
|---|---|---|---|
| A. Expand property/fuzz and hostile-content tests | Add grammar/property corpus, parser limits, sanitizer integration, deterministic round-trips, malformed metadata and Unicode/adversarial cases | Independent technical progress | F-01 and migration/editorial evidence remain |
| B. Migration/backward-compatibility suite | Test interrupted/repeated migrations, version chains, export/import and native-original byte preservation | Reduces format lock-in risk | Requires stable candidate serializers and fixtures |
| C. Editorial ergonomics evaluation | Run representative author/editor tasks against A/B/C with repeatable scoring | Adds human workflow evidence | Requires owner-approved scenarios and reviewers |
| D. Decide format now | Select a candidate before remaining evidence | Fast | Not recommended; violates evidence-first ADR and F-01 boundary |

**Recommendation:** A + B in parallel; prepare C; defer format selection until F-01 provenance/permission is resolved and evidence is complete. No production payload format or DDL is selected here.

### 3.5 ADR-010 / P07-G03 — identity and authorization

**Current boundary:** accepted IAM-02 invariants and synthetic tests exist; complete action × capability × role × scope matrix, IdP/session/MFA, SoD/COI, emergency access, owner adapters and runtime enforcement remain open.

| Option | Execution | Advantages | Cost / blocker |
|---|---|---|---|
| A. Accepted-invariant test expansion | Extend exact-version, expiry, revocation, deny-overrides-allow, scope and cache-race tests using test doubles | Safe, independent progress | Still not runtime evidence |
| B. Owner-authored permission matrix | Each module owner maps actions/resources/capabilities and SoD/COI constraints; Identity & Access consolidates and approves | Establishes real authorization contract | Requires named owners and explicit owner decisions |
| C. Runtime adapter integration | Implement server-side owner resolvers, audit persistence, revocation and session enforcement after contracts and runtime exist | Required for production evidence | Depends on B and actual module implementations |
| D. Select IdP/session/MFA | Evaluate providers against threat model and deployment profile | Resolves provider decision | Must not precede threat model and owner choice |

**Recommendation:** A and B in parallel; C only after B; D after threat-model and deployment inputs. Do not create role/capability mappings by inference.

### 3.6 Package 3 / P07-G05 — event contracts

**Current boundary:** 8 event decision areas remain open; 31 candidate event families and 141 candidate producer/consumer assignments are not approved.

| Option | Execution | Advantages | Cost / blocker |
|---|---|---|---|
| A. Owner decision reconciliation | For each EVT-OPEN-001..008, map candidate events to exact owner commands, transitions, aggregate identity/version, producer/consumer and sync/async requirement | Safest path to approved event boundaries | Requires module-owner responses |
| B. Contract-test preparation | Prepare idempotency, duplicate, reorder, replay, retry, poison and outage tests for only explicitly approved edges | Parallelizable once individual contracts are approved | No execution until schema/edge/transport exists |
| C. Blanket approval of candidate edges | Accept all 141 candidate assignments | Fastest on paper | Rejected: candidate inventory is not evidence and may create unnecessary coupling |

**Recommendation:** A first, then B per approved edge. Do not infer one event per lifecycle transition. Retention/retry behavior remains linked to Package 6; transport choice remains linked to ADR-009.

### 3.7 Package 4 / P07-G02 and G07 — database and constraint evidence

**Current boundary:** selected SQLite/PostgreSQL synthetic probes passed; full candidate model, all relationships, concurrency and engine comparison remain incomplete. PR #29 remains open/unmerged under prior owner instruction.

| Option | Execution | Advantages | Cost / blocker |
|---|---|---|---|
| A. Complete static constraint inventory | Reconcile all candidate FK/composite/subtype/hierarchy/delete/deferrability constraints to model and ER registry | Safe and useful now | Static evidence only |
| B. Expand isolated candidate-engine probes | Extend disposable synthetic fixture tests for integrity, transactions, concurrency and engine differences | More evidence without production schema | Must remain explicitly candidate-only |
| C. Full candidate schema validation | Validate complete candidate model in disposable engines after engine and audit prerequisites are approved | Stronger G02/G07 evidence | Do not create production DDL or merge PR #29 without separate authorization |

**Recommendation:** A + bounded B now; C only after required engine and physical-model authorization. No production schema/migration/provisioning.

### 3.8 P07-G08 — Mermaid and ER documentation

**Status:** Passed at documentary/render scope. Latest exact-head workflow rendered 9/9 blocks and validated ER-view coverage. Re-run only when diagrams or registry change. This does not prove database relationships.

### 3.9 P07-G10 / P07-G11 — final audit and physical acceptance

| Step | Execution | Entry condition | Output |
|---|---|---|---|
| G10 audit preparation | Reconcile current normative versions, all PM-AUD-001..012 findings, package evidence and explicit blockers | Evidence streams updated and exact versions read back | Fresh audit with each finding Passed / Partially Addressed / Deferred / Open and evidence |
| G10 pass decision | Independent audit finds no blocking unresolved finding | All blocking gates satisfied | P07-G10 Passed |
| G11 acceptance package | Prepare exact physical model, dictionary, constraints, contracts, test evidence, limitations and migration implications | G10 Passed | Decision-ready acceptance package |
| G11 owner acceptance | Owner explicitly accepts exact version and scope | Complete package and explicit owner review | P07-G11 Passed / physical model accepted |

**Hard stop:** do not generate production SQL/DDL, ORM schema, migrations, provisioning or deploy physical implementation before G10 passes and separate explicit G11 acceptance.

## 4. Dependency-aware execution order

| Track | Can start now | Waits for | Parallelism |
|---|---|---|---|
| Search benchmark harness and query catalogue | Yes | Engine pin for actual measurements | Parallel with Package 2, Package 6 facts, ADR-005 tests |
| PostgreSQL FTS baseline | Environment design can start | Owner decision on benchmark engine/environment | Parallel once pinned |
| OpenSearch comparison | Test plan and adapter design can start | Owner decision and disposable environment | After baseline environment agreed |
| Package 2 owner contracts | Request pack and synthetic tests | Named module owners and exact contracts | Parallel across owner domains |
| Package 6 technical safeguards | Yes | None for non-policy-dependent work | Parallel |
| Package 6 legal policy | No | Source-backed flows, jurisdictions, counsel, owner approval | Sequential after fact-finding |
| ADR-005 property/migration tests | Yes | F-01 provenance/permission for that fixture; format decision | Parallel |
| IAM permission matrix | Template and invariant tests | Module-owner decisions | Parallel with Package 2 |
| Event contracts | Candidate reconciliation | Owner commands/decisions and Package 6 constraints | Per approved event family |
| Full DB validation | Static inventory and synthetic probes | Engine decision and physical-model authorization | Partially parallel |
| G10/G11 | Evidence reconciliation only | All blocking gates; then explicit owner acceptance | Final sequential stages |

## 5. Consolidated recommended path

**Now (independent execution):**
- Prepare PostgreSQL FTS vs OpenSearch benchmark harness and identical query catalogue.
- Continue Package 2's synthetic negative/property tests and issue 11 owner-contract requests grouped by module domain.
- Continue Package 6's factual inventory template and safe technical controls; keep all 108 rows UNASSESSED until evidence exists.
- Expand ADR-005 property/fuzz and migration/backward-compatibility tests, keeping F-01 excluded until provenance/permission is confirmed.
- Complete static DB constraint inventory and bounded synthetic tests.
- Reconcile event decisions one owner-approved family at a time.

**After owner inputs:**
- Pin benchmark environment and execute PostgreSQL FTS baseline; run OpenSearch challenger.
- Implement Package 2 production adapters only from actual module contracts.
- Complete permission matrix and runtime IAM integration.
- Approve event contracts and run failure/replay tests for approved edges.
- Conduct Package 6 legal review and owner-approved retention/erasure policy only after data facts are confirmed.

**Final sequence:**
- Reconcile all evidence and blockers.
- Fresh P07-G10 audit.
- Only if G10 passes, prepare G11 package.
- Obtain separate explicit physical-model acceptance.

## 6. Owner decisions still required

1. **Search benchmark candidate scope:** approve the recommended two-candidate baseline (PostgreSQL FTS + OpenSearch), with Meilisearch optional only if a defined product requirement justifies it. This is approval to benchmark, not to select an engine.
2. **Benchmark language/query mix:** confirm the actual languages and representative search scenarios to test; do not assume synthetic locale distribution is production traffic.
3. **Benchmark environment:** approve disposable resource profile and exact environment pinning after the test design is agreed.
4. **Package 2:** nominate/confirm accountable owners for the 11 module contract responses; product-owner defaults remain synthetic-only.
5. **Package 6:** nominate accountable data owners for 12 domains when available; legal determinations remain blocked pending qualified counsel and source facts.
6. **Event contracts:** approve/reject/defer individual event families and exact producer/consumer edges; no blanket approval of 141 candidates.
7. **ADR-005:** resolve F-01 provenance/permission before including that fixture in canonical format evidence; select format only after full evidence.

## 7. Evidence references

- [ADR registry — ADR-009/010/011/013](../architecture/ADR/README.md)
- [P-07 integrated closure plan](P07_INTEGRATED_CLOSURE_PLAN.md)
- [P-07 unified execution package](P07_UNIFIED_EXECUTION_PACKAGE.md)
- [Package 2 owner decision batch](P07_OWNER_DECISION_BATCH_002.md)
- [Package 5 workload protocol](P07_WORKLOAD_ACL_BENCHMARK_PROTOCOL.md)
- [Package 5 approved growth profile](P07_WORKLOAD_GROWTH_PROFILE_001.md)
- [P-07 evidence gate register](P07_EVIDENCE_GATE_REGISTER.md)

External technical references:
- [PostgreSQL text search indexes](https://www.postgresql.org/docs/current/textsearch-indexes.html)
- [PostgreSQL text search controls and ranking](https://www.postgresql.org/docs/current/textsearch-controls.html)
- [OpenSearch document-level security](https://docs.opensearch.org/latest/security/access-control/document-level-security/)
- [OpenSearch filters](https://docs.opensearch.org/latest/search-plugins/filter-search/)
- [OpenSearch aggregations](https://docs.opensearch.org/latest/opensearch/aggregations/)
- [Meilisearch typo tolerance](https://www.meilisearch.com/docs/capabilities/full_text_search/relevancy/typo_tolerance_settings)

## 8. Non-authorization statement

This brief does not select PostgreSQL FTS, OpenSearch, Meilisearch or a hybrid; does not approve ADR-009/ADR-011; does not create a production permission matrix, event schema, privacy/legal policy or content format; does not close any P-07 gate; does not authorize SQL/DDL/ORM/migrations/provisioning, physical-model acceptance, main merge or deployment.
