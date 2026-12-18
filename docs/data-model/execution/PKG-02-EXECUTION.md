# Package 02 — Identity, authorization and typed-reference integrity

**Status:** IN_PROGRESS — execution queue launched; evidence work not yet claimed complete.  
**Baseline:** HLA `main` at `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c` (Package 0 merged).  
**Gate trace:** P07-G03 / P07-G09 / ADR-010  
**Dependencies:** Independent after Package 0; provides authorization and owner-boundary contracts to Packages 3 and 5.

## Execution queue
1. [ ] Complete action × resource × scope × subject × state × context permission matrix from accepted contracts only.
2. [ ] Classify all 31 typed-reference fields; resolve the 23 currently blocked fields only through exact owner contracts or named blockers.
3. [ ] Implement real owner adapters only where owner contracts exist; keep test doubles explicitly labeled.
4. [ ] Test deny-by-default, scope, SoD/COI, emergency access, exact-version references, revocation, session expiry and cache races.
5. [ ] Persist and verify authorization audit evidence and failure-path behavior.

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
