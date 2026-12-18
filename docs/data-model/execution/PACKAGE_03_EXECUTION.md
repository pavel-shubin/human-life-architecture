# Package 3 — Lifecycle and event reconciliation

**Status:** IN_PROGRESS — BOUNDED RECONCILIATION ONLY  
**Gate / traceability:** P07-G05; EVT-OPEN-001..008; PM-AUD-005/009  
**Baseline:** Package 0 merge `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c`  
**Branch:** `stage-03/package-03-lifecycle-events`

## Execution scope
1. Reuse accepted aggregate kinds, transition profiles, lifecycle crosswalks and current inventories; do not redesign state machines.
2. Reconcile the 31 candidate event families and 141 producer/consumer assignments to existing owner commands, transitions, aggregate identity/version and module contracts.
3. Prepare per-event/per-edge owner decision matrix with accept/reject/defer slots; do not infer approval.
4. Map known Package 6 privacy/retention dependencies and Package 2 authorization dependencies.

## Current blockers / owner gates
Final schemas, payload semantics and executable edge tests wait for exact owner-approved mappings plus Package 2 authorization and Package 6 privacy decisions.

## Evidence discipline
- Record pinned environment, versions, commands, exit codes, raw machine-readable output and a human-readable interpretation.
- Separate design evidence, synthetic tests, test doubles, real adapters and runtime evidence.
- A blocked/unavailable runtime is not a pass.
- Do not close the gate or infer owner decisions from candidate inventories.
- No production SQL, DDL, ORM schema, migrations or provisioning. The physical model remains Draft and the physical audit remains NOT PASSED.

## Completion record
Pending execution. Update this section with evidence IDs, exact commands, results, audit disposition and source read-back; do not mark COMPLETE until all package acceptance criteria are met or a bounded disposition is explicitly accepted.
