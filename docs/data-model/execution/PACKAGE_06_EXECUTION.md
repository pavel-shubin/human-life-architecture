# Package 6 — Privacy, retention and erasure

**Status:** IN_PROGRESS  
**Gate / traceability:** P07-G06; LDM-OPEN-011  
**Baseline:** Package 0 merge `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c`  
**Branch:** `stage-03/package-06-privacy-retention`

## Execution scope
1. Build traceable inventory of data classes, purposes, subjects, actors, processing locations, access paths, replicas, backups and derived projections.
2. Identify potentially applicable jurisdictions and the need for qualified legal review; do not infer legal basis or retention period.
3. Prepare decision-ready alternatives for retention triggers, erasure, exceptions, legal holds, audit retention, backup expiry and derived-copy cleanup.
4. Map approved rules to model entities, lifecycle transitions, events, audit records, search projections and backup/restore behavior.
5. Record unresolved legal questions, required evidence and resumption conditions.

## Current blockers / owner gates
Qualified legal reviewer and applicable jurisdictional facts; explicit owner approval of retention/erasure policy.

## Evidence discipline
- Record pinned environment, versions, commands, exit codes, raw machine-readable output and a human-readable interpretation.
- Separate design evidence, synthetic tests, test doubles, real adapters and runtime evidence.
- A blocked/unavailable runtime is not a pass.
- Do not close the gate or infer owner decisions from candidate inventories.
- No production SQL, DDL, ORM schema, migrations or provisioning. The physical model remains Draft and the physical audit remains NOT PASSED.

## Completion record
Pending execution. Update this section with evidence IDs, exact commands, results, audit disposition and source read-back; do not mark COMPLETE until all package acceptance criteria are met or a bounded disposition is explicitly accepted.
