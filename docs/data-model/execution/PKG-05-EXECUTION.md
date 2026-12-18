# Package 05 — Workload, search and ACL performance

**Status:** IN_PROGRESS — execution queue launched; evidence work not yet claimed complete.  
**Baseline:** HLA `main` at `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c` (Package 0 merged).  
**Gate trace:** P07-G04 / ADR-011 / PM-AUD-008  
**Dependencies:** Start generator/oracle prep now. ACL depends on Package 2; benchmarking depends on owner-approved workload assumptions and a pinned engine.

## Execution queue
1. [ ] Prepare deterministic synthetic corpus generator, fixed seeds and query/ACL scenario catalogue from approved contracts.
2. [ ] Build ACL correctness oracle for public/protected search, visibility transitions, revocation and leakage boundaries.
3. [ ] Integrate Package 2 authorization contracts when available; verify fail-closed behavior and scope isolation.
4. [ ] Obtain explicit owner approval for volumes, query mix, concurrency, language distribution and measurable targets before benchmarking.
5. [ ] Capture EXPLAIN and p50/p95/p99 only with approved workload and pinned engine; ADR-011 remains Open.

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


## Evidence checkpoint 001 — ACL Cartesian and revocation matrix (2026-12-19)

- Workflow: [HLA Package 5 ACL correctness matrix](https://github.com/shubinlabs/human-life-architecture/actions/runs/50399631658), successful on commit `4260f4aeba8b9b5765a9e88a956a6ec87d309030`.
- Executed **821/821 assertions**: 800 public-eligibility combinations (source kind × publication state × visibility × currentness), 16 protected owner-boundary combinations and 5 revocation/staleness sequence cases. Machine result retained as Actions artifact `hla-package-05-1`.
- The first run exposed that the existing workload generator executed its CLI at import time. It was made import-safe without changing the oracle; the corrected run passed.
- Limits: synthetic correctness only. Protected authorization remains delegated to an explicit owner-boundary decision; no role/capability matrix, production resolver, database/search engine, EXPLAIN, latency benchmark or SLO was tested. Dataset volumes remain unapproved.
- Disposition: IN_PROGRESS. ADR-011 and P07-G04 remain Open; no workload baseline or engine selected.
