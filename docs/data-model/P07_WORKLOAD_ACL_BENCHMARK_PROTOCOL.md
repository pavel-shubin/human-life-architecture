# HLA — P-07 workload and ACL benchmark protocol

**Version:** 0.2.0  
**Date:** 2026-12-19  
**Status:** Owner-approved synthetic growth-profile baseline; engine-backed performance benchmark remains blocked pending DB/search and environment selection  
**Related gates:** ADR-011, ADR-009, ADR-010, P07-G04, PM-AUD-008, NFR-009

## 1. Purpose and evidence boundary

This protocol turns the existing candidate index-to-query map into a reproducible benchmark plan. It does not claim measured performance, choose indexes, define numeric SLOs, or approve a search engine. The product owner approved the first synthetic growth-profile baseline on 2026-12-19. This does not select a DB/search engine, pin an execution environment, establish numeric SLOs or authorize production capacity claims.

Authoritative query families are taken from PHYSICAL_ER_VIEWS.md §5. The current map is a candidate workload catalogue, not a measurement result.

## 2. Workload families

| Family | Query / operation | Expected shape | Primary correctness checks |
|---|---|---|---|
| Knowledge lookup | Public ID, alias, external identifier | Point read; collision/redirect cases | Stable identity, lifecycle, exact alias normalization |
| Knowledge browse | Node type + lifecycle | Filtered list, pagination | No retired/hidden leakage; deterministic ordering |
| Version/provenance | Entity and relation history | Ordered range read | Immutable history, pinned versions |
| Content | Revision by locale; hierarchy siblings; nested element traversal | Point + recursive reads | Same-revision parent, order/nesting, visibility |
| Media | Reverse asset references and current eligibility | Fan-out read | Rights/scan/lifecycle fail-closed behavior |
| Science | Claim/evidence assessment history; argument components | Aggregate load | Version-pinned provenance and ordered components |
| Graph | Outgoing/incoming adjacency and relation history | Bounded traversal | Endpoint eligibility, relation type/version, no cross-owner writes |
| Editorial | Queue by state/time; assignment/review history | Queue and timeline | Assignment ACL, reviewer confidentiality, COI boundary |
| Import | Recent jobs, staging dedupe, issue triage | Dashboard + idempotent write | Same-key retry, no replay of completed effects |
| Search | Text retrieval with locale and visibility filters | Full-text + facets | ACL filtering, freshness, deindex and stale-result rejection |
| Learning | User/path/step progress | User-scoped point and range reads | Private-by-default progress, no cross-user leakage |
| AI | Job status and suggestions by target | Queue and filtered review | Owner authorization, no autonomous canonical writes |
| Audit | Subject timeline and operation/actor lookup | Append + ordered reads | Restricted access, append-only behavior |
| Operations | Health snapshots by component/time | Time-series range | No personal-data leakage, bounded retention policy remains open |

## 3. ACL and visibility scenarios

All cases must be run against the actual owner-module authorization boundary when it exists. The pure-function IAM probe is not a substitute.

1. Public projection: only current published/visible state is served; draft/review records never leak.
2. Authenticated but ungranted actor: protected resource denied.
3. Global, module and resource scope: exact match succeeds only where the approved matrix permits; wrong or unknown scope fails closed.
4. Exact version: stale role/permission/policy versions do not silently float to latest.
5. Deny-overrides-allow: a matching deny wins regardless of priority.
6. Revocation: next protected request denies immediately even if a projection/cache has not yet consumed an invalidation event.
7. Account/session disablement and validity expiry: same synchronous deny property.
8. Resource visibility/lifecycle change: serving/query paths re-check current owner eligibility; stale index results are filtered or rejected.
9. Editorial confidentiality and COI: only explicitly assigned/eligible reviewers can read/review; conflict blocks the action.
10. Learning progress: one learner cannot read another learner's private progress.
11. AI context: retrieval uses the requesting actor's effective access; provider/tool context cannot widen it.
12. Audit: only approved audit readers see restricted actor/subject details.

Unresolved capability/role cells remain Open; no synthetic role assignment should be treated as normative.

## 4. Owner-approved synthetic growth-profile baseline and environment parameters

Owner decision (2026-12-19): growing public platform; approve this first synthetic profile:

| Dataset / load parameter | Approved value | Evidence boundary |
|---|---:|---|
| Canonical entities | 100,000 | Synthetic corpus fixture |
| Relations | 1,000,000 | Synthetic corpus fixture |
| Content revisions | 250,000 | Approved target count; not yet represented as full revision objects by current generator |
| Search documents | 100,000 | Synthetic corpus fixture |
| Registered test actors | 10,000 | Synthetic actors only; no real IAM role matrix |
| Concurrent requests | 100 sustained / 500 burst | Approved target for later engine-backed load-driver runs |
| Repeats | 5 cold + 5 warm | Approved later run protocol |
| Reported metrics | p50/p95/p99, throughput, errors, CPU/RAM/I/O and query plans | Numeric acceptance thresholds remain unset |

A deterministic in-memory corpus generation run is now authorized. The generator now materializes entities, relations, 250,000 content revision records, search documents and synthetic actors. It validates revision counts, entity references and revision numbering/locales. It still does not model a representative read/write mix, realistic relation skew, or execute concurrent request traffic. Those remain explicit harness extensions, not assumed coverage.

Before any DB/search performance run, still pin engine versions/configuration, CPU/RAM/storage, schema fixture, search analyzer/index configuration and run seed. ADR-009 and search-engine selection remain open.

## 4A. Additional dataset and environment parameters still requiring evidence

Before performance runs, record and approve:
- Candidate DB/search versions and configuration; CPU, RAM, storage type and filesystem.
- Entity counts by node type/lifecycle; content revisions, locales, block counts and nesting depth.
- Relation counts and degree distribution; hot/cold entity and adjacency skew.
- Editorial queue sizes and assignment/review history depth.
- Import batch sizes, staging rows and issue distributions.
- Search corpus language mix, document length, tokenization, synonyms, query mix and update frequency.
- Learner/progress cardinalities; AI job/suggestion queue sizes; audit events per subject/operation.
- Public vs protected read proportions and ACL/visibility-change frequency.
- Concurrency profiles, connection-pool limits, read/write mix and burst duration.

No numeric volume or target is invented in this protocol.

## 5. Measurement procedure

For each candidate engine/search configuration:
1. Pin hardware/runtime, DB/search versions, schema fixture version and generator seed.
2. Generate deterministic synthetic data with declared distributions and no real personal data.
3. Validate semantic correctness and ACL outcomes before measuring latency.
4. Run cold-start and warm-cache phases separately.
5. Execute point reads, list/filter, history, recursive traversal, search, queue, write/idempotency and revocation scenarios.
6. Capture p50/p95/p99 latency, throughput, error rate, CPU/RAM, disk I/O, index size, cache hit rate, lock waits and connection utilization.
7. Capture explain plans and relevant buffer/row estimates for each critical query family.
8. Repeat runs and record variance; compare the same workload against each candidate.
9. Inject ACL revocation/visibility changes during active cached/indexed reads and measure correctness first, propagation second.
10. Retain raw machine results, environment manifest, scripts, seeds and query plans.

## 6. Acceptance and open decisions

- ADR-011 requires language relevance and ACL correctness as hard gates, not performance-only scoring.
- ADR-009 engine selection requires integrity, concurrency, portability, operations and backup/restore evidence in addition to workload.
- ADR-010 must supply an owner-approved action/capability/role/scope baseline before real ACL benchmarks can be interpreted.
- Dataset scale is owner-approved for the first synthetic profile. Numeric SLO/p95/p99 acceptance thresholds still require explicit owner decision after measured engine-backed runs.
- PM-AUD-008 remains Partially Addressed; P07-G04 remains Open.
- No benchmark was executed by this protocol; no index, engine, schema or numeric SLO is selected.


## P-07.5 WS-5 workload/ACL correctness smoke — 2026-12-18

- Added parameterized synthetic generator `p07-workload/synthetic_workload_generator.py`, machine result `workload-acl-run-001.json` and report `P07_WORKLOAD_ACL_CORRECTNESS_001.md`.
- Executed with explicit smoke parameters: 40 entities, 50 relations, 100 search documents, 8 users, seed 20261218; Python 3.13.5; no DB/search engine.
- Deterministic corpus SHA-256: `fdf059bc610fdbbd4bab483f9fd9f0b222be2099da5d77e4b492c90e6e8cee5b`.
- ACL correctness: **19/19 Pass**. Public serving requires one of the five owner-approved source kinds plus current + Published + Public state. Draft/retracted/private/restricted/stale/unknown/malformed cases deny. Protected access requires explicit owner-boundary allow; no role/capability mapping is modeled.
- This is a bounded correctness smoke only, not a representative workload baseline, benchmark, EXPLAIN or SLO. No engine selected; ADR-011 remains Open; PM-AUD-008 remains Partially Addressed.


## P-07.5 WS-5 owner-approved growth profile checkpoint — 2026-12-19

- Owner explicitly approved the growing-public-platform synthetic baseline: 100,000 entities; 1,000,000 relations; 250,000 content revisions (target count); 100,000 search documents; 10,000 test actors; 100 sustained / 500 burst concurrency; five cold and five warm repeats; p50/p95/p99, throughput, errors and resource reporting.
- This approval authorizes deterministic synthetic corpus generation and harness preparation. It does not establish SLOs, measured traffic, production capacity, DB/search selection or engine-backed performance evidence.
- The streaming generator added in `p07-workload/growing_public_profile_generator.py` emits all five approved datasets (including 250,000 content revisions) to deterministic gzip JSONL without retaining the full corpus in memory. The current run is corpus generation only; realistic production skew, concurrency driver, DB/search execution and EXPLAIN capture remain separate work/dependencies.


## 7. Owner-approved growth-profile corpus generation — 2026-12-19

- The owner approved the six numerical dimensions listed in §4 for the first synthetic benchmark.
- The streaming generator writes a deterministic gzip-compressed JSONL corpus without retaining the 1.46 million records in memory; it records the logical uncompressed SHA-256, counts, seed, Python version and output size. A miniature same-seed determinism self-test runs before the full corpus.
- GitHub Actions validates exact dataset counts, executes the miniature determinism self-test, then uploads the corpus and machine manifest as an artifact. Entity/relation/search-document references are generated from bounded index ranges by construction.
- This run is data-generation/readiness evidence only. No DB/search engine, EXPLAIN plan, concurrent request benchmark, latency result or production capacity claim is implied.


## 8. First approved synthetic growth-corpus execution — 2026-12-19

- GitHub Actions: [run 50426057069](https://github.com/shubinlabs/human-life-architecture/actions/runs/50426057069) — completed / success on commit `35258d4814940d5d8379fc71ce2ec734a6ea6e06`.
- Result: `P07-SYNTHETIC-GROWTH-CORPUS-001`, PASS; seed `20261219`; Python `3.13.18`; 1,460,000 records: 100,000 entities; 1,000,000 relations; 250,000 content revisions; 100,000 search documents; 10,000 synthetic actors.
- Logical uncompressed JSONL SHA-256: `ec74df05b47bf1f2f3b68412dfcfeb32ca857f69ba2786d2247ec3afd7c72461`. Compressed corpus size: 16,278,224 bytes.
- Determinism self-test: PASS; same-seed miniature fixture SHA-256 `f1b3f8e27f91fb4c68681110826e334aeb306b79aeec744ec2f74a6beb6a802c`.
- Artifact: [hla-growing-public-profile-001](https://github.com/shubinlabs/human-life-architecture/actions/runs/50426057069/artifacts/17284425060), ID `17284425060`, ZIP SHA-256 `f7bff83c77fae84bfca20f5d2feae9e363fc060758d391cca77a0f48686e6f46`, 15,440,657 bytes, retained until 2027-01-02.
- Artifact read-back: downloaded ZIP contained the gzip corpus and JSON manifest; decompression yielded exactly 1,460,000 JSONL rows and independently recomputed logical SHA-256 matched the manifest.
- This is corpus generation and artifact integrity evidence only. No DB/search engine, concurrency driver, EXPLAIN, latency/throughput measurement, production IAM authorization or SLO acceptance was exercised. P07-G04 remains Open.


## P-07.5 WS-5 generator coverage update — 2026-12-19

- Generator revision adds the approved 250,000 content revision records, each linked to a generated canonical entity and carrying deterministic revision number, locale and state fields.
- Added assertions for revision count, referential integrity and supported revision numbering/locale. Large-corpus hashing now uses incremental JSON encoding, and determinism is checked on a bounded sample to avoid duplicating the full approved corpus in memory.
- No claim is made that this in-memory generator simulates real DB/search request latency, concurrency, hot-key skew, query plans or production IAM authorization.


## 9. Owner-approved two-engine benchmark scope — 2026-12-19

The product owner approved a controlled comparison of **PostgreSQL FTS + OpenSearch**. This approves the benchmark candidates only; it does not select an engine, approve ADR-009/ADR-011 implementation details, or close P07-G04.

Implementation added on the integrated PR #42 branch:
- `p07-workload/search_engine_benchmark.py`: disposable synthetic search workload with 100,000 documents, identical locale/query catalogue for both candidates, PostgreSQL GIN-backed FTS and OpenSearch index, public/current/Published filtering checks, warm latency samples and a bounded concurrency smoke using independent PostgreSQL connections.
- `.github/workflows/package-05-search-benchmark.yml`: isolated GitHub Actions services (PostgreSQL 17 and OpenSearch 2.19.1), synthetic-only data, machine-readable result artifact. No production database, credentials, HLA physical schema or real user data are used.
- Initial workflow run: [50429297662](https://github.com/shubinlabs/human-life-architecture/actions/runs/50429297662), exact head `cebe3ccc9d9028cea775aae00c00d018da67d0e4`. Outcome and artifact must be read back before any measurements are treated as evidence.

Initial harness boundary:
- This first execution is a 100k-document adapter/operability smoke with 100 sequential warm samples and 100 requests across 20 workers. It is deliberately below the approved later target of 100 sustained / 500 burst concurrency and five cold + five warm repetitions.
- Synthetic search text is generated deterministically and is not representative editorial/scientific content. The PostgreSQL configuration is `simple`; Russian morphology, language relevance, synonyms, typo tolerance and production ranking quality are not evaluated.
- ACL checks verify the harness's explicit public/current filters only. They do not exercise the real owner-module authorization boundary, revocation propagation, or production IAM adapters.
- Numeric SLOs remain unset. Results are environment-specific and cannot by themselves select an engine.

Next benchmark increments, conditional on the smoke passing:
1. Preserve the same corpus/query catalogue and capture full run metadata, explain plans, index sizes and resource observations.
2. Add representative multilingual relevance fixtures and owner-approved relevance judgments before scoring language quality.
3. Expand to the approved 100 sustained / 500 burst profile, five cold + five warm repeats, with per-engine resource and error reporting.
4. Add write/update/delete/rebuild and revocation/freshness scenarios; require zero ACL leakage as a hard correctness gate.
5. Keep all measurements synthetic and disposable. No production DDL, migration, provisioning, physical-model acceptance or engine selection is authorized by this benchmark approval.

### First verified PostgreSQL FTS + OpenSearch smoke — 2026-12-19

- The first container-success run [50429510829](https://github.com/shubinlabs/human-life-architecture/actions/runs/50429510829) uploaded artifact 17284478872, but its initial synthetic generator coupled locale and publication state; its measurements are superseded and must not be used for comparative conclusions.
- Corrected the generator to vary locale, publication state and visibility independently. Added fail-fast checks for OpenSearch bulk-item errors, exact 100,000-document counts in both engines, and non-empty eligible query results for all six queries across en/ru/de.
- Corrected exact-head run [50433215982](https://github.com/shubinlabs/human-life-architecture/actions/runs/50433215982) completed/success on `34a5ba8c43504d28c8f432024790f83d737ffbb2`; both PostgreSQL 17 and OpenSearch 2.19.1 containers initialized successfully, benchmark and artifact upload steps passed.
- Verified result artifact [p07-search-engine-benchmark-001 / 17286931994](https://github.com/shubinlabs/human-life-architecture/actions/runs/50433215982/artifacts/17286931994), 932 bytes; uploaded ZIP SHA-256 `d6ddaec6989954a6991fb1702d39a12e17c99d60fab7150c15998806ba5b20f1`.
- Result: 100,000 documents loaded in each engine; all six locale/query cases returned 20 eligible hits from each engine; 0 observed public/current/Published filter leaks. Exact result-set parity is not asserted.
- Warm 100-request latency (ms): PostgreSQL FTS p50 1.159 / p95 1.313 / p99 1.490; OpenSearch p50 5.377 / p95 9.119 / p99 11.078. 20-worker / 100-request concurrency smoke elapsed: PostgreSQL 0.134 s; OpenSearch 0.213 s.
- This is a small, environment-specific synthetic smoke only. It does not test the approved 100 sustained / 500 burst profile, five cold + five warm repeats, representative relevance, Russian morphology, EXPLAIN/resource behavior, production ACL adapters, write/revocation freshness or SLOs; it does not select an engine.
- P07-G04 remains OPEN. The next benchmark increment must build on this corrected baseline and add the remaining approved dimensions; no production SQL/DDL/migrations, physical-model acceptance, merge or deployment is authorized.

### Expanded engine-backed benchmark harness — approved 100/500 profile

The corrected smoke harness has been extended to implement the approved next measurement profile:
- Five cold repeats: restart both disposable service containers before each repeat, wait for health checks, reconnect PostgreSQL, and record the first request latency for each of the six locale/query cases. This resets engine process caches but does not explicitly purge the host page cache; results must be labelled service-restart cold, not hardware-cold.
- Five warm repeats: after each cold sample, execute 100 sequential requests per engine; report aggregate p50/p95/p99, mean, min and max across 500 requests per engine.
- Sustained profile: 100 concurrent workers × 10 requests each (1,000 requests per engine).
- Burst profile: 500 concurrent workers × 1 request each (500 requests per engine). PostgreSQL disposable CI service is initialized with capacity for 600 connections; the CI job timeout is extended to 90 minutes.
- Per-profile metrics: successful requests, errors and representative error samples, elapsed time, throughput and p50/p95/p99 latency.
- Additional diagnostics: PostgreSQL table/GIN index size and EXPLAIN ANALYZE BUFFERS plan; OpenSearch document/store/search/indexing counters and node JVM/CPU/thread-pool observations; one-second Docker CPU/memory sampling.
- Corpus remains 100,000 synthetic search documents with the same query/filter contract. No production data, credentials, schema, ACL adapter, or deployment is used.
- Caveats: container restarts do not purge the host page cache; PostgreSQL uses `simple` text configuration; no relevance judgments, Russian morphology, production IAM/ACL adapter, write/revocation freshness or numeric SLO is implied. Engine choice remains open.
- The harness status reports PASS only when all concurrency requests complete without errors; PARTIAL reports observed load errors without inventing an SLO. P07-G04 remains open pending review of the actual artifact and remaining correctness/relevance work.

### PostgreSQL connection-capacity implementation note

PostgreSQL `initdb` does not support a `--max-connections` argument. The benchmark now sets `max_connections=600` with `ALTER SYSTEM` in autocommit mode, then restarts the disposable PostgreSQL service and waits for health before loading the benchmark corpus. This setting is CI-only and is not a production recommendation.

### First full 100/500 benchmark profile passed — 2026-12-19

- Full-profile run [50434689005](https://github.com/shubinlabs/human-life-architecture/actions/runs/50434689005) completed/success on exact benchmark code head `32af0b3966ace906744a9645ecaad9d88dc8b75e`; JSON artifact [p07-search-engine-benchmark-001 / 17286724883](https://github.com/shubinlabs/human-life-architecture/actions/runs/50434689005/artifacts/17286724883), 2,676 bytes; ZIP SHA-256 `a2524018e6f57c9859b8ccb93f211d904ea136b601c62bc058b6944d6821c940`.
- Both engines indexed 100,000 documents. Six en/ru/de queries returned 20 eligible hits each in both engines; 0 observed public/current/Published filter leaks; document counts remained stable.
- Five service-restart cold repeats (30 first-query samples per engine): PostgreSQL p50/p95/p99 2.748/3.744/3.837 ms; OpenSearch 15.352/51.137/51.187 ms. Host page cache was not purged.
- Five warm repeats (500 requests per engine): PostgreSQL p50/p95/p99 1.375/2.121/2.276 ms; OpenSearch 6.222/10.984/12.710 ms.
- Sustained 100 workers × 10 requests (1,000 per engine): PostgreSQL 1,000/1,000 successes, 0 errors, 1,066.62 req/s, p50/p95/p99 40.757/93.979/112.461 ms; OpenSearch 1,000/1,000, 0 errors, 567.73 req/s, 161.338/272.730/339.572 ms.
- Burst 500 workers × 1 request (500 per engine): PostgreSQL 500/500, 0 errors, 208.94 req/s, p50/p95/p99 313.861/626.248/851.733 ms; OpenSearch 500/500, 0 errors, 600.20 req/s, 419.164/688.544/723.288 ms.
- Diagnostics: PostgreSQL table 21,741,568 bytes and GIN index 10,608,640 bytes; EXPLAIN ANALYZE used the GIN bitmap index scan (1.82 ms in this sample). OpenSearch index store 7,279,900 bytes; JVM heap used 292,623,216 / 1,073,741,824 bytes; search thread-pool rejected=0. Docker samples: max CPU 345.69% OpenSearch / 6.96% PostgreSQL; max memory percent 9.44% / 0.26%; no sampling errors.
- Interpretation boundary: run 002 is a successful full-profile operability result, not an engine decision. It used urllib request connections for OpenSearch and reused PostgreSQL connections, so per-request latency is not perfectly apples-to-apples; the burst throughput also includes client connection setup. The host page cache was not purged.
- A refinement series followed: run [50435285303](https://github.com/shubinlabs/human-life-architecture/actions/runs/50435285303) exposed a namespace collision in the persistent HTTP client; run [50435495021](https://github.com/shubinlabs/human-life-architecture/actions/runs/50435495021) exposed stale keep-alive sockets as BrokenPipe. The client was updated to retry a stale socket once and artifact naming/version advanced to 005.
- Latest refinement run [50435895365](https://github.com/shubinlabs/human-life-architecture/actions/runs/50435895365) was in progress at last read-back; no 005 result is claimed. Use run 002 as the verified full-profile evidence until 005 is read back.
- P07-G04 remains OPEN. Synthetic-only scope; no production ACL adapters, write/revocation freshness, representative relevance judgments, Russian morphology, full entity/relation/revision/actor load, or numeric SLO. No engine selection, production DDL, physical-model acceptance, merge or deployment.