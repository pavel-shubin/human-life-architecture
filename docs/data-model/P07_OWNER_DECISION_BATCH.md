# AZH — P-07.5 consolidated owner decision batch

**Version:** 0.1.1  
**Date:** 2026-12-18  
**Status:** Prepared — no new architecture decision assumed  
**Package:** P-07.5 Unified Evidence Closure & Physical Model Re-Audit  
**Evidence baseline:** PHYSICAL_MODEL_AUDIT.md 1.11.1 / PHYSICAL_MODEL_REVIEW_REPORT.md 1.2.25 — NOT PASSED

## 1. Purpose

This document consolidates the remaining owner decisions and external gates across WS-1..WS-6. It is a decision register, not an approval. The owner may accept the recommended package disposition as a whole or amend individual rows independently.

## 2. Current evidence and decision readiness

| ID | Area | Latest evidence | Decision readiness | Recommended disposition |
|---|---|---|---|---|
| OD-01 | ADR-005 canonical content format | Run 002: 15/15 synthetic A/B/C round-trips; parser/sanitizer 29/29; bounded component probe 420/420. No serializer-linked fuzz/security matrix, migration chain or editorial ergonomics evidence yet. | Not ready to select A/B/C. | Keep ADR-005 Open; continue serializer-linked hostile/malformed/deterministic/migration tests; keep F-01 excluded. |
| OD-02 | ADR-009 database engine | SQLite synthetic probes 8/8 + 6/6. PostgreSQL binaries/runtime/client/drivers and container runtime unavailable; no cross-engine validation. | Not ready to select engine. | Keep PostgreSQL as candidate only; defer engine choice until full candidate-model and concurrency validation. |
| OD-03 | ADR-010 authorization matrix | Accepted IAM-02 baseline 23/23 + supplementary boundary 12/12 = 35/35 in pure-function test harness. Four initial fail-open test-double defects were corrected and retained as historical evidence. | Matrix/provider decisions remain open; no production enforcement. | Preserve accepted deny-by-default, exact-version, scope and deny-overrides rules; do not infer action × capability × role × scope, IdP/session/MFA, COI/SoD or emergency policy. |
| OD-04 | Typed-reference resolver | 8/31 fields exercised with generic owner-adapter test doubles: 100/100 Pass. Remaining 23 fields blocked from this executable subset. Exact module-code catalogue not present in reviewed contract. | Partially ready; exact remaining policies and module-code registry needed. | Keep the 23 fields blocked; approve no inferred target kinds; supply/approve exact module-code registry before positive module-scope test. |
| OD-05 | Event contracts EVT-OPEN-001..008 | Decision batch P07_EVENT_OWNER_DECISION_BATCH.md 0.1.2 reconciles 31 candidate event families / 141 candidate consumer assignments. | Ready for owner review of candidate events/edges; not ready for schema approval without exact command/transition mapping. | Review each event/edge individually; approve/amend/reject/defer; do not blanket-approve all 141 candidates. |
| OD-06 | ADR-011 workload/search/ACL | Parameterized synthetic correctness smoke 19/19 Pass. No performance benchmark, EXPLAIN, representative workload baseline or engine selected. | Owner input needed before benchmark baseline. | Approve workload dimensions and representative distributions/volumes/concurrency before numeric SLOs or search-engine comparison; do not treat smoke counts as baseline. |
| OD-07 | LDM-OPEN-011 privacy/legal | Privacy data inventory is preparation only; no qualified legal review or jurisdiction/retention/erasure policy. | Blocked by qualified external review and owner policy. | Obtain qualified legal review and then explicitly approve lawful basis, data minimization, retention, erasure and legal-hold policy. Do not infer. |
| OD-08 | Physical-model acceptance | Integrated audit 1.11.1 and review 1.2.25 remain NOT PASSED; multiple independent gates remain open. | Not ready for acceptance. | Do not accept physical model or authorize SQL/DDL/migrations. Re-audit after evidence closure; prepare a separate acceptance package only after Passed audit. |

## 3. Recommended package disposition

**Recommended default:** accept no new unresolved architecture choices at this checkpoint; continue P-07.5 evidence work under the already approved contracts; keep each independent gate open until its own criteria are met.

This package-level disposition can be accepted as one choice. Each OD-01..OD-08 row remains independently amendable; accepting the package does not select A/B/C, select a database/search engine, create a permissions matrix, approve event schemas/edges, establish workload SLOs, decide legal policy or accept the physical model.

## 4. Explicit constraints

- No new tables or columns.
- No event schemas, types, subscriptions or edges promoted from candidate to approved.
- No role/capability mappings, identity provider, session/MFA, COI/SoD or emergency-access policy invented.
- No numeric workload baseline, SLO, retention or retry values invented.
- No legal basis, jurisdictional conclusion, retention/erasure or legal-hold rule inferred.
- No SQL, DDL, ORM schema or migrations before Passed audit and separate explicit physical-model acceptance.
- No gate closes by this decision batch.

## 5. Next execution after owner review

Continue unblocked WS-1..WS-6 work. Resume decision-dependent vectors only after the relevant owner/external input is recorded and read back. Preserve the initial failing IAM test-double run and corrected run as separate evidence artifacts. Re-run the integrated physical audit only after the next evidence synchronization checkpoint.


## P-07.5 consolidated owner decision batch — 2026-12-18

Created P07_OWNER_DECISION_BATCH.md 0.1.0 consolidating OD-01..OD-08: ADR-005 format; ADR-009 engine; ADR-010 authorization matrix; remaining typed-reference policies; EVT-OPEN-001..008; ADR-011 workload baseline; LDM-OPEN-011 privacy/legal; and separate physical-model acceptance. Recommended package disposition is to continue evidence work under already approved contracts and keep all unresolved gates open. The owner may accept this package-level disposition or amend individual rows. No architecture decision is assumed or approved by the batch.
