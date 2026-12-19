# HLA — P-07 preliminary database and search technology evidence

**Version:** 0.2.0  
**Date:** 2026-12-18  
**Status:** Preliminary external-document review; no engine or search product selected  
**Related gates:** ADR-009, ADR-011, PM-AUD-001/003/006/008/012

## 1. Purpose and limits

This note records a first-pass comparison of PostgreSQL and SQLite as database candidates, and PostgreSQL FTS and SQLite FTS5 as search candidates. It is not a complete ADR-009 technology-stack evaluation, does not include local runtime measurements, and does not select a production technology.

The evidence is based on official vendor documentation, not executed database tests. The HLA model remains PostgreSQL-candidate-only until the owner makes a decision.

## 2. Database engine evidence

| HLA criterion | PostgreSQL | SQLite | Implication for HLA |
|---|---|---|---|
| Relational constraints | Supports PK, UNIQUE, FK, CHECK and exclusion constraints. Deferrability is available for UNIQUE, PK, EXCLUDE and FK; CHECK and NOT NULL are not deferrable. | Supports composite and deferred foreign keys; constraint behavior and transaction semantics must be tested against the actual candidate schema. | PM-AUD-001/003 need engine-specific design; a generic statement that all constraints can be deferred is invalid. |
| Cross-row/subtype invariants | Can combine declarative constraints with transaction/trigger/locking strategies; exact race-safe enforcement still needs implementation tests. | More limited concurrency model means write serialization can simplify some races, but it does not remove the need for correct invariant design. | Neither engine is proven for HLA's XOR/merge/hierarchy invariants by this documentation review. |
| Authorization at data layer | Row-level security policies can provide command/role-specific filtering and default-deny when enabled with no matching policy. Table owners normally bypass RLS unless FORCE ROW LEVEL SECURITY is enabled; superusers/BYPASSRLS roles bypass it. | No comparable built-in PostgreSQL-style RLS feature is established by the sources reviewed here; authorization would rely primarily on application/connection boundaries and file access controls. | PostgreSQL RLS may be defense-in-depth, never a replacement for HLA's owner-boundary authorization. Owner/bypass roles require explicit threat testing. |
| Concurrent reads/writes | MVCC supports concurrent readers and writers; Serializable Snapshot Isolation is available with serialization-failure handling requirements. | WAL allows readers and a writer concurrently, but only one writer at a time; WAL requires same-host shared-memory coordination and does not work over a network filesystem. | SQLite may fit a single-host/light-write local profile; actual write concurrency and multi-user operations must be measured. PostgreSQL has a stronger documented multi-writer server model. |
| Local-first deployment | Can run as a local service/container and remain localhost-only; this is still a client/server engine. | Embedded single-file deployment and same-host WAL are naturally local-first. | Both can support local deployment in different operational shapes; portability and backup/restore need separate tests. |
| Full-text search | Configurable text-search parser and dictionaries; PostgreSQL documentation includes a Russian text-search configuration. | FTS5 virtual tables support full-text MATCH queries and rank ordering. | Both require corpus-based language/relevance tests; capability presence is not evidence of acceptable Russian morphology/ranking. |

## 3. Primary official sources

- PostgreSQL row security policies: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
- PostgreSQL constraints and deferrability: https://www.postgresql.org/docs/current/ddl-constraints.html
- PostgreSQL CREATE TABLE constraint deferrability: https://www.postgresql.org/docs/current/sql-createtable.html
- PostgreSQL transaction isolation and serialization failures: https://www.postgresql.org/docs/current/transaction-iso.html
- PostgreSQL concurrency control / MVCC: https://www.postgresql.org/docs/current/mvcc.html
- PostgreSQL text-search configuration and dictionaries: https://www.postgresql.org/docs/current/textsearch-configuration.html
- SQLite foreign keys and deferred constraints: https://www.sqlite.org/foreignkeys.html
- SQLite WAL and concurrency limits: https://www.sqlite.org/wal.html
- SQLite isolation and single-writer behavior: https://www.sqlite.org/isolation.html
- SQLite FTS5: https://www.sqlite.org/fts5.html

## 4. HLA-specific gaps before ADR-009/011 recommendation

1. Run the same isolated constraint suite on each shortlisted engine: subtype XOR, deferrable composite FK, same-revision parent, root/non-root sibling uniqueness, cycle prevention, merge locking/idempotency, rollback and concurrent conflicting commands.
2. Verify PostgreSQL RLS with table owner, FORCE RLS, superuser/BYPASSRLS, connection-pool reuse and application role separation; verify SQLite file permissions and application-level authorization boundaries if it remains shortlisted.
3. Compare backup/restore, file corruption recovery, point-in-time recovery, migration tooling, local packaging, upgrades and portability.
4. Establish realistic data volumes and multi-user write/read workloads before choosing SQLite vs PostgreSQL for the target operational profile.
5. For search, define Russian and other required language corpora, stemming/tokenization, synonyms, ranking, facets, ACL filtering, deindexing, freshness and rebuild tests; measure p50/p95/p99 and resource use.
6. Do not select a search engine based only on database-engine choice; search remains a rebuildable projection.

## 5. Preliminary disposition

- PostgreSQL remains a viable leading candidate for the full HLA relational model because the documented feature set aligns with several known requirements: deferred relational constraints, RLS as defense-in-depth, MVCC and concurrent multi-user access. This is a preliminary technical observation, not an owner decision.
- SQLite remains a candidate for a constrained local/embedded profile only if measured write concurrency, multi-user access, integrity enforcement and operations meet HLA requirements. WAL's one-writer and same-host constraints are material evaluation factors.
- PostgreSQL FTS and SQLite FTS5 both merit corpus testing; neither is selected.
- ADR-009 remains Open; ADR-011 engine remains Open. No database test engine was available in the current environment (no docker or psql executable), so no schema/constraint/benchmark tests were executed.
- No SQL, DDL, migrations, ORM schema or production technology decision is authorized by this note.


## 6. P-07.3 local runtime capability check — 2026-12-18

The isolated execution environment was rechecked:

- Python 3.13.5; SQLite runtime 3.46.1; FTS5 compile capability present.
- PostgreSQL server/client binaries, Docker/Podman and PostgreSQL Python drivers are unavailable; no PostgreSQL test or cross-engine comparison could be run.
- SQLite extended synthetic probe P07-SQLITE-EXTENDED-001 passed 6/6: hierarchy cycle guard, deferred NO ACTION commit timing, immediate RESTRICT timing, concurrent writer serialization, FTS5 Cyrillic exact-token smoke and savepoint rollback. See P07_SQLITE_EXTENDED_PROBE.md and its source/result artifacts.

This does not validate the HLA candidate schema, Russian-language search quality, workload performance or production concurrency. ADR-009 and ADR-011 remain Open; no engine is selected.
