# P-07 workload corpus and ACL correctness smoke

**Run:** P07-WORKLOAD-ACL-CORRECTNESS-001  
**Status:** PASS — 19/19 correctness assertions  
**Environment:** Python 3.13.5; in-memory synthetic corpus; no DB/search engine  
**Seed:** 20261218

## Parameterized smoke corpus

| Dataset | Run parameter |
|---|---:|
| Entities | 40 |
| Relations | 50 |
| Search documents | 100 |
| Users | 8 |
| Public-eligible documents returned | 9 |

Corpus SHA-256: `107c6692a587af80efb84b10265f321ef43069377912f16dd1a8d4422b385d17`.

The generator requires explicit counts and seed. These values are a bounded correctness fixture only, not a representative workload baseline, SLO or benchmark assumption.

## ACL correctness oracles

- Public projection permits only the five owner-approved source kinds and current, Published, Public state.
- Draft, Retracted, Private, Restricted, stale, unknown and malformed public records are denied.
- Protected access delegates to an explicit owner-boundary decision; absent, false or unknown authorization denies. No role/capability policy is invented.
- Same seed and parameters reproduce the same corpus.

**Result: 19/19 Pass, 0 Fail.**

## Limitations

No latency/throughput benchmark, EXPLAIN capture, database/search engine, ACL matrix, production authorization or query-plan evidence. ADR-011 remains Open; PM-AUD-008 remains Partially Addressed.
