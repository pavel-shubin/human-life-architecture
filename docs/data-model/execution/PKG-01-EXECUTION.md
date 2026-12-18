# Package 01 — Content format and safe canonical content

**Status:** IN_PROGRESS — execution queue launched; evidence work not yet claimed complete.  
**Baseline:** HLA `main` at `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c` (Package 0 merged).  
**Gate trace:** P07-G01 / ADR-005  
**Dependencies:** Independent after Package 0.

## Execution queue
1. [ ] Extend property-based/fuzz coverage for synthetic F-02..F-06 only; F-01 stays excluded pending provenance/permission.
2. [ ] Exercise nested Markdown, metadata, malformed input, serialization stability and semantic preservation.
3. [ ] Run serializer → sanitizer → renderer hostile HTML/URL cases; capture safe-output assertions.
4. [ ] Test schema evolution, migration chains, backward compatibility, import/export and rollback on synthetic versions.
5. [ ] Compare editorial diff/merge ergonomics; produce evidence-based A/B/C comparison and owner decision record.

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
