# Package 04 — Database engine, physical constraints and ER integrity

**Status:** IN_PROGRESS — execution queue launched; evidence work not yet claimed complete.  
**Baseline:** HLA `main` at `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c` (Package 0 merged).  
**Gate trace:** P07-G02 / P07-G07 / ADR-009  
**Dependencies:** Independent after Package 0. PostgreSQL full validation requires an isolated PostgreSQL runtime; engine choice remains an owner decision.

## Execution queue
1. [ ] Prepare an isolated, disposable candidate-schema validation harness from the accepted physical model; test-only, never production DDL.
2. [ ] Validate candidate local FK/composite constraints, subtype XOR, same-revision parent references, hierarchy uniqueness/cycle prevention and transaction semantics.
3. [ ] Add concurrent-writer and merge/reconciliation cases.
4. [ ] Provision or locate isolated PostgreSQL CI/test runtime; if unavailable, record a blocker rather than a pass.
5. [ ] Compare engines against integrity, portability, security, operations, backup, migrations and licensing; ADR-009 stays Open.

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


## Evidence checkpoint 001 — disposable SQLite candidate constraints (2026-12-19)

- Workflow: [HLA Package 4 disposable SQLite candidate constraints](https://github.com/shubinlabs/human-life-architecture/actions/runs/50399467260), successful on commit `278b546595b1e1ab8300db2c5dad8f99fc8d80c9`.
- Environment: GitHub-hosted Ubuntu; Python 3.13.18; SQLite 3.46.1; in-memory disposable synthetic schema; foreign-key enforcement enabled.
- **13/13 assertions passed** across same-revision composite parent references, missing/cross-revision parent rejection, RESTRICT behavior, same-content hierarchy references, multi-level cycle rejection, valid reparenting, K-04/K-08 subtype-slot family/kind checks, one-primary-slot uniqueness and duplicate-candidate self-pair rejection. Machine result retained as Actions artifact `hla-package-04-1`.
- Limits: selected synthetic constraints only, not the complete HLA schema. PostgreSQL and cross-engine validation remain unavailable/unexecuted; no engine selected. This is test-only SQL in an in-memory schema, not production DDL/migration.
- Disposition: IN_PROGRESS. ADR-009, P07-G02 and P07-G07 remain Open.
