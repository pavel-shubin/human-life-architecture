# HLA — SQLite extended isolated probe 001

**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Executed synthetic engine-behavior probe — 6/6 Pass  
**Related:** ADR-009, P07-G02, P07-G07, PM-AUD-001/003/008

## Environment

- Python 3.13.5
- SQLite runtime 3.46.1
- FTS5 compile capability present
- PostgreSQL server/client, Docker/Podman and PostgreSQL Python drivers unavailable in the execution environment.

## Results

| Check | Result | Evidence |
|---|---|---|
| SQLX-01 hierarchy cycle guard | Pass | Recursive descendant guard rejected a cycle; valid reparent accepted |
| SQLX-02 deferred NO ACTION timing | Pass | Unresolved reference rejected at transaction commit |
| SQLX-03 RESTRICT timing | Pass | Parent delete rejected immediately despite deferred declaration |
| SQLX-04 concurrent writer serialization | Pass | Second BEGIN IMMEDIATE surfaced writer contention while first transaction held the write lock |
| SQLX-05 FTS5 Cyrillic token smoke | Pass | FTS5 available; exact Cyrillic token lookup returned one hit |
| SQLX-06 savepoint rollback | Pass | Nested write rolled back while outer transaction remained |

**Total:** 6 passed, 0 failed.

## Limits

All checks use small synthetic in-memory or temporary-file schemas. The hierarchy trigger is a probe pattern, not an approved HLA enforcement design. The FTS5 check is only a token lookup smoke test; it does not establish Russian morphology, relevance, ranking, ACL filtering or performance. The concurrency probe demonstrates SQLite writer serialization, not production throughput or multi-user suitability.

No PostgreSQL engine was available, so no cross-engine comparison was executed. This result does not validate all HLA candidate constraints, select SQLite, close ADR-009/P07-G07, or authorize SQL/DDL/migrations. Physical audit remains NOT PASSED.
