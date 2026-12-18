# Package 5 — Workload, search and ACL performance

**Status:** IN_PROGRESS — PREPARATION ONLY  
**Gate / traceability:** P07-G04 / ADR-011; PM-AUD-008  
**Baseline:** Package 0 merge `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c`  
**Branch:** `stage-03/package-05-workload-search-acl`

## Execution scope
1. Prepare deterministic synthetic corpus generator with fixed seeds and query/ACL scenario catalogue from approved query/index and visibility/IAM contracts.
2. Prepare ACL correctness oracle and expected-result matrix for public/protected search, visibility transitions, revocation and leakage boundaries.
3. Do not finalize ACL semantics before Package 2 authorization contracts.
4. Prepare benchmark protocol; do not report performance or p50/p95/p99 until owner-approved workload profile and pinned engine exist.

## Current blockers / owner gates
Package 2 authorization contracts; owner-approved volumes/query mix/concurrency/language/access profile/targets; pinned runnable engine.

## Evidence discipline
- Record pinned environment, versions, commands, exit codes, raw machine-readable output and a human-readable interpretation.
- Separate design evidence, synthetic tests, test doubles, real adapters and runtime evidence.
- A blocked/unavailable runtime is not a pass.
- Do not close the gate or infer owner decisions from candidate inventories.
- No production SQL, DDL, ORM schema, migrations or provisioning. The physical model remains Draft and the physical audit remains NOT PASSED.

## Completion record
Pending execution. Update this section with evidence IDs, exact commands, results, audit disposition and source read-back; do not mark COMPLETE until all package acceptance criteria are met or a bounded disposition is explicitly accepted.
