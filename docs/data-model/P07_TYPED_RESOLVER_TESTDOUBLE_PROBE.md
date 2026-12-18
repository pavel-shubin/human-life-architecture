# Typed-reference resolver test-double probe

**Run:** P07-TYPED-RESOLVER-TESTDOUBLE-001  
**Status:** PASS — 100/100 synthetic test-double assertions  
**Environment:** Python 3.13.5; in-memory only

## Coverage

- Registry fields total: 31.
- Executed fields with explicit finite owner-approved policies: 8.
- Remaining fields not executed in this subset: 23 (policy/resolver detail not inferred).
- Assertions: 100 Pass, 0 Fail.

The executed policies cover Citation target kinds, IAM grant subject/target kinds, AI suggestion targets, Search document/indexing sources, Public projection sources and registered audit actor kinds. Tests exercise allowed/disallowed kinds, missing refs/targets, owner-resolution failure, wrong type, lifecycle eligibility, visibility, authorization, ambiguity, adapter timeout and exact version pinning where required.

Scope checks: global requires NULL ref; malformed global ref denies; resource scope requires owner resolution; unknown scope denies. The exact registered module-code catalogue was not present in the reviewed contract, so no positive module-scope code was invented.

## Evidence boundary

These are generic owner-adapter test doubles, not production owner resolvers. The other 23 registry fields remain blocked from this executable subset and must not be counted as passing. No complete permissions matrix, database/runtime, cross-module access or concurrency behavior was tested. PM-AUD-002 remains Partially Addressed.
