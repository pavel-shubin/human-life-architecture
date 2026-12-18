# Package 06 — Privacy, retention and erasure

**Status:** IN_PROGRESS — execution queue launched; evidence work not yet claimed complete.  
**Baseline:** HLA `main` at `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c` (Package 0 merged).  
**Gate trace:** P07-G06 / LDM-OPEN-011  
**Dependencies:** Independent after Package 0; outputs constrain Package 3 and Package 7. Legal conclusions require qualified legal review.

## Execution queue
1. [ ] Build traceable inventory of data classes, purposes, subjects, actors, processing locations, access paths, replicas, backups and derived projections.
2. [ ] Identify potentially applicable jurisdictions and required qualified legal review; do not infer legal basis or retention period.
3. [ ] Prepare decision-ready alternatives for retention triggers, erasure, exceptions, legal holds, audit retention, backup expiry and derived cleanup.
4. [ ] Map each approved rule to entities, lifecycle, events, audit, search/index projections and backup/restore behavior.
5. [ ] Keep LDM-OPEN-011 Deferred/Open until qualified review and explicit owner approval.

## Evidence discipline
- Record exact source version, environment, tool/dependency versions, commands, exit status, raw output and artifact references for every executed check.
- Distinguish documentary/static review, test design, synthetic/test-double execution and real runtime evidence.
- A blocker is not a pass; preserve open gates and explicit owner decisions.
- No new tables, columns, event types, producer/consumer edges, content format, engine, identity policy, workload targets or legal policy by inference.
- No production SQL/DDL/ORM schema/migrations/provisioning. Package 4 harnesses must remain disposable and test-only.
- Report READY / IN_PROGRESS / BLOCKED / COMPLETE; COMPLETE requires acceptance criteria or an explicit owner-reviewed bounded disposition.

## Initial checkpoint
- Work branch created from the verified Package 0 main commit.
- This file is an execution kickoff record, not evidence that tests or runtime validation have passed.
- Next action: execute queue item 1 and attach reproducible evidence; update this record and the shared evidence index.
