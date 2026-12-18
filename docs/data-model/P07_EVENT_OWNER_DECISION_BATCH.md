# AZH — P-07 consolidated event owner decision batch

**Version:** 0.1.1  
**Date:** 2026-12-18  
**Status:** Prepared for owner review — no event schema or edge approved  
**Source:** PHYSICAL_EVENT_CONTRACTS.md 1.1.6; P07_EVENT_GATE_RECONCILIATION.md 0.1.0  
**Evidence boundary:** candidate inventory only

## 1. Purpose

This is the consolidated decision-ready inventory for EVT-OPEN-001..008. It gathers the current candidate event contracts and candidate consumers into one review artifact. It does not approve events, producer/consumer subscriptions, payload schemas, transport, retry policy or outbox/inbox structures.

## 2. Candidate event inventory

Candidate event families: **0**. Candidate producer/consumer assignments represented in the source inventory: **0**. These are not approved edges.

| # | Candidate event | Candidate producer | Aggregate / atomic write candidate | Candidate consumers | Disposition |
|---:|---|---|---|---|---|


## 3. Consolidated owner decisions

Each gate is independently selectable or amendable. A package-level response may accept the recommended direction for all gates, while individual event families/edges can still be edited.

| Gate | Decision required | Recommended review disposition | Not implied |
|---|---|---|---|
| EVT-OPEN-001 | Map selected event families to exact owner command + lifecycle transition + aggregate identity/version. | Approve only explicit mappings supported by the owner command/transition registry; leave unmapped transitions without events. | No one-event-per-transition rule; no new transitions. |
| EVT-OPEN-002 | Define payload fields, schema versioning, compatibility and privacy minimization for each selected event. | Minimal versioned envelope; event-specific payload only when a named consumer requires it; owner review before approval. | No final schema, sensitive fields or retention. |
| EVT-OPEN-003 | Select exact producer → consumer edges, purpose, sync/async mode, ordering and failure contract. | Review every edge individually; do not blanket-approve the 0 candidates. | Candidate consumer list is not a subscription. |
| EVT-OPEN-004 | Decide durable audit failure behavior and transaction boundary for privileged/domain operations. | Preserve owner-local domain history and durable audit requirements; define failure/recovery before enabling each edge. | No cross-module transaction or unapproved audit schema. |
| EVT-OPEN-005 | Select mandatory merge/reconciliation consumers and their completion receipts. | Require explicit owner commands, immutable receipts and idempotent reconciliation only for approved consumers. | No automatic reference rewrite or implicit consumer fan-out. |
| EVT-OPEN-006 | Confirm synchronous authorization/revocation boundary and any downstream invalidation signals. | Authorization remains synchronous at owner boundary; events may invalidate caches/projections but never grant or preserve access. | No asynchronous authorization enforcement. |
| EVT-OPEN-007 | Set retry, poison-message, retention, replay and erasure behavior. | Defer numeric retry/retention values until workload baseline and privacy/legal approval; define failure classification first. | No invented retry counts, TTLs or deletion policy. |
| EVT-OPEN-008 | Select transport, ordering guarantees, replay source and outage recovery. | Defer transport selection until ADR-009/infrastructure decisions; retain at-least-once/idempotent consumer design only as candidate principle. | No exactly-once claim or selected broker. |

## 4. Required owner response

For each candidate event family and edge, record one of:
- **Approve** — only after its exact command/transition, payload and consumer purpose are specified.
- **Amend** — change the candidate producer/consumer set or purpose, with rationale.
- **Reject** — no event/edge required.
- **Defer** — retain as a candidate with a named dependency.

A blanket approval of all candidates is not recommended. The preferred package-level default is to approve only individually justified event mappings and edges, leaving all others deferred or rejected. The owner may select/edit each row separately.

## 5. Current gate status

- EVT-OPEN-001..008: **Open**.
- Candidate event families: 0; candidate consumer assignments: 0.
- Lifecycle event applicability remains NotApplicable until explicit edge approval.
- No event schema, event type, subscription, outbox/inbox table, SQL/DDL or migration is approved by this decision batch.
- PM-AUD-009 remains Partially Addressed; physical audit remains NOT PASSED.
