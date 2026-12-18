# Package 4 — Database engine, physical constraints and ER integrity

**Status:** IN_PROGRESS  
**Gate / traceability:** P07-G02 / ADR-009; P07-G07; PM-AUD-001/003/006/007/012  
**Baseline:** Package 0 merge `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c`  
**Branch:** `stage-03/package-04-database-integrity`

## Execution scope
1. Reconcile the candidate physical model, dictionary, FK registry, integrity matrix and audit findings; preserve Draft status.
2. Prepare a disposable TEST-ONLY validation harness; no production schema, DDL, migrations or provisioning.
3. Specify tests for local/composite FKs, uniqueness/partial indexes, subtype XOR, same-revision references, hierarchy rules, cycles, delete/update, deferrability, transaction atomicity and concurrent writers.
4. Run full candidate suite on PostgreSQL only when an isolated runtime is available; compare only equivalent semantics with existing SQLite probes.
5. Reuse existing Mermaid/ER evidence unless its source changes.

## Current blockers / owner gates
PostgreSQL server/client/driver and isolated runtime availability; ADR-009 engine decision remains owner-controlled.

## Evidence discipline
- Record pinned environment, versions, commands, exit codes, raw machine-readable output and a human-readable interpretation.
- Separate design evidence, synthetic tests, test doubles, real adapters and runtime evidence.
- A blocked/unavailable runtime is not a pass.
- Do not close the gate or infer owner decisions from candidate inventories.
- No production SQL, DDL, ORM schema, migrations or provisioning. The physical model remains Draft and the physical audit remains NOT PASSED.

## Completion record
Pending execution. Update this section with evidence IDs, exact commands, results, audit disposition and source read-back; do not mark COMPLETE until all package acceptance criteria are met or a bounded disposition is explicitly accepted.
