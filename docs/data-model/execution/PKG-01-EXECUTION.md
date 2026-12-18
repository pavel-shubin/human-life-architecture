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


## Evidence checkpoint 001 — synthetic content stress (2026-12-19)

- Workflow: [HLA Package 1 synthetic stress evidence](https://github.com/shubinlabs/human-life-architecture/actions/runs/50399627091), successful on commit `be0fbd47441c1f70eafff3a630f93f4eb610f14c`.
- Environment: GitHub-hosted Ubuntu; Python 3.13.18; Mistune 3.2.1; Bleach 4.1.0; PyYAML 6.0.3.
- Executed: 5 synthetic F-02..F-06 fixture boundary checks; 256 deterministic generated Markdown parser cases; 17 hostile/edge HTML and URL sanitizer cases. **278 assertions passed, 0 failed.** Machine result retained as Actions artifact `hla-package-01-1`.
- The first run exposed that Bleach's default policy retained a protocol-relative URL. The probe was tightened with an explicit attribute policy rejecting `//host` URLs; the corrected run passed.
- Limits: component/parser/sanitizer evidence only; not a complete A/B/C serializer round-trip, production renderer integration, XSS certification, full grammar fuzzing, long migration/backward-compatibility suite or editorial diff/merge study. F-01 remains excluded.
- Disposition: IN_PROGRESS. ADR-005 and P07-G01 remain Open; no canonical content format selected.


## Evidence checkpoint 002 — A/B/C editorial diff/merge comparison (2026-12-19)

- Workflow: [Package 1 editorial diff and merge evidence](https://github.com/shubinlabs/human-life-architecture/actions/runs/50401207777), SUCCESS; commit `6adb663fee7b2a04a7f95ce3d8158587b767f70d`.
- Executed deterministic serialized-view diffs for title-only and body-only edits across candidates A/B/C using synthetic F-02. Candidate A title/body edits changed 2/3 serialized lines; B changed 2/2; C changed 2/2. Full diff line counts and SHA-256 values are in Actions artifact `hla-package-01-editorial-1`.
- Three merge-conformance assertions per candidate passed (9/9): non-overlapping logical edits to metadata.title and body preserve both changes after round-trip; same-field concurrent title edits are classified as conflict, not silently resolved.
- Scope is a deterministic file-format diff and logical-path merge test double, not human usability research or a production collaborative merge engine. One fixture and two edit types are not representative of the full corpus.
- Disposition: additional partial evidence only. A/B/C remain unselected; F-01 excluded; ADR-005/P07-G01 Open. Migration-chain/backward-compatibility and broader diff/merge evidence remain open.
