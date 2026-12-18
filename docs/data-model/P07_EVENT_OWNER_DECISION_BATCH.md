# AZH — P-07 consolidated event owner decision batch

**Version:** 0.1.0  
**Date:** 2026-12-18  
**Status:** Prepared for owner review — no event schema or edge approved  
**Source:** PHYSICAL_EVENT_CONTRACTS.md 1.1.6; P07_EVENT_GATE_RECONCILIATION.md 0.1.0  
**Evidence boundary:** candidate inventory only

## 1. Purpose

This is the consolidated decision-ready inventory for EVT-OPEN-001..008. It gathers the current candidate event contracts and candidate consumers into one review artifact. It does not approve events, producer/consumer subscriptions, payload schemas, transport, retry policy or outbox/inbox structures.

## 2. Candidate event inventory

Candidate event families: **32**. Candidate producer/consumer assignments represented in the source inventory: **142**. These are not approved edges.

| # | Candidate event | Candidate producer | Aggregate / atomic write candidate | Candidate consumers | Disposition |
|---:|---|---|---|---|---|
| 1 | `Candidate event contract` | Producer module | Aggregate / atomic write | Candidate consumers | Candidate only; owner mapping required |
| 2 | `iam.account.status_changed` | Identity & Access | user_account + state history + outbox | Editorial, Search, Public, Learning, AI, Import | Candidate only; owner mapping required |
| 3 | `iam.permission.grant_changed` | Identity & Access | access_grant / policy_assignment + outbox | Editorial, Search, Public, Learning, AI, Import, Administration & Audit | Candidate only; owner mapping required |
| 4 | `iam.session.revoked` | Identity & Access | user_session + outbox | Application/session gateway, Administration & Audit | Candidate only; owner mapping required |
| 5 | `knowledge.entity.registered` | Knowledge Core | knowledge_entity + initial entity_version + outbox | Content, Science, Graph, Editorial, Import, Search, Learning, AI, Public | Candidate only; owner mapping required |
| 6 | `knowledge.entity.versioned` | Knowledge Core | entity_version + entity lifecycle metadata + outbox | Content, Science, Graph, Editorial, Search, Learning, AI, Public | Candidate only; owner mapping required |
| 7 | `knowledge.entity.alias_changed` | Knowledge Core | entity_alias + outbox | Search, Public, Content, Graph, Learning | Candidate only; owner mapping required |
| 8 | `knowledge.entity.merge_committed` | Knowledge Core | merge_operation + source/target entity versions + outbox | Content, Science, Graph, Editorial, Import, Search, Learning, AI, Public, Administration & Audit | Candidate only; owner mapping required |
| 9 | `knowledge.entity.retired` | Knowledge Core | retire_operation + lifecycle transition + outbox | Content, Science, Graph, Editorial, Search, Learning, AI, Public | Candidate only; owner mapping required |
| 10 | `content.revision.created` | Content Management | content_item/content_revision + outbox | Editorial, Science, Import, Search, AI | Candidate only; owner mapping required |
| 11 | `content.revision.frozen` | Content Management | content_revision freeze/checksum + outbox | Editorial, Import, Search, Public, AI | Candidate only; owner mapping required |
| 12 | `content.item.lifecycle_changed` | Content Management | content_item lifecycle history + outbox | Editorial, Search, Public, Learning, AI | Candidate only; owner mapping required |
| 13 | `science.profile.changed` | Scientific Apparatus | profile/record version + provenance + outbox | Knowledge Core (resolver coordination only), Graph, Editorial, Search, AI, Public | Candidate only; owner mapping required |
| 14 | `science.assessment.recorded` | Scientific Apparatus | assessment snapshot + outbox | Graph, Editorial, Search, AI, Public | Candidate only; owner mapping required |
| 15 | `science.citation.changed` | Scientific Apparatus | citation/locator version + outbox | Search, Content, AI, Public | Candidate only; owner mapping required |
| 16 | `graph.relation.created` | Graph & Relations | relation + relation_version + outbox | Search, Public, AI, Editorial | Candidate only; owner mapping required |
| 17 | `graph.relation.versioned` | Graph & Relations | relation_version + rationale/provenance + outbox | Search, Public, AI, Editorial | Candidate only; owner mapping required |
| 18 | `graph.relation.retired` | Graph & Relations | relation lifecycle transition + outbox | Search, Public, AI, Editorial | Candidate only; owner mapping required |
| 19 | `editorial.submission.state_changed` | Editorial Workflow | submission + transition history + outbox | Content, Administration & Audit, authorized workflow participants | Candidate only; owner mapping required |
| 20 | `editorial.decision.recorded` | Editorial Workflow | editorial_decision + exact snapshot + outbox | Content, Administration & Audit, Search, Public | Candidate only; owner mapping required |
| 21 | `editorial.publication.published` | Editorial Workflow | publication_event + exact target revision/snapshot + outbox | Content, Search, Public, Graph, Learning, Administration & Audit | Candidate only; owner mapping required |
| 22 | `editorial.publication.visibility_changed` | Editorial Workflow | publication_event + visibility transition + outbox | Search, Public, Graph, Learning, Administration & Audit | Candidate only; owner mapping required |
| 23 | `editorial.publication.corrected_or_retracted` | Editorial Workflow | publication_event + notice + target snapshot + outbox | Content, Search, Public, Graph, Learning, Administration & Audit | Candidate only; owner mapping required |
| 24 | `ingest.job.state_changed` | Import & Data Quality | import_job + transition history + outbox | Administration & Audit, operator notification/orchestrator | Candidate only; owner mapping required |
| 25 | `ingest.reconciliation.required` | Import & Data Quality | reconciliation_result / operation state + outbox | Import orchestrator, Administration & Audit | Candidate only; owner mapping required |
| 26 | `search.indexing.completed_or_failed` | Search & Discovery | indexing_job + attempt state + outbox if downstream consumer exists | Administration & Audit, Infrastructure & Operations | Candidate only; owner mapping required |
| 27 | `learning.path.versioned_or_published` | Learning | learning_path version/state + outbox | Public, Search, AI, Editorial | Candidate only; owner mapping required |
| 28 | `learning.progress.recorded` | Learning | progress event + current progress update + outbox only if consumer exists | Learning analytics/authorized user views, Administration & Audit where privileged | Candidate only; owner mapping required |
| 29 | `ai.suggestion.created` | AI Assistance | suggestion + provenance + outbox only if consumer exists | AI review workflow, Administration & Audit | Candidate only; owner mapping required |
| 30 | `ai.suggestion.decided` | AI Assistance | human decision + outbox | AI Assistance, target owner command orchestrator, Administration & Audit | Candidate only; owner mapping required |
| 31 | `public.projection.updated_or_invalidated` | Public Experience | projection build/version state + outbox only if consumer exists | Sitemap/cache adapters, Infrastructure & Operations | Candidate only; owner mapping required |
| 32 | `admin.audit_event.appended` | Administration & Audit | audit_event append + outbox only if a registered consumer exists | Security/operations monitoring | Candidate only; owner mapping required |

## 3. Consolidated owner decisions

Each gate is independently selectable or amendable. A package-level response may accept the recommended direction for all gates, while individual event families/edges can still be edited.

| Gate | Decision required | Recommended review disposition | Not implied |
|---|---|---|---|
| EVT-OPEN-001 | Map selected event families to exact owner command + lifecycle transition + aggregate identity/version. | Approve only explicit mappings supported by the owner command/transition registry; leave unmapped transitions without events. | No one-event-per-transition rule; no new transitions. |
| EVT-OPEN-002 | Define payload fields, schema versioning, compatibility and privacy minimization for each selected event. | Minimal versioned envelope; event-specific payload only when a named consumer requires it; owner review before approval. | No final schema, sensitive fields or retention. |
| EVT-OPEN-003 | Select exact producer → consumer edges, purpose, sync/async mode, ordering and failure contract. | Review every edge individually; do not blanket-approve the 142 candidates. | Candidate consumer list is not a subscription. |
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
- Candidate event families: 32; candidate consumer assignments: 142.
- Lifecycle event applicability remains NotApplicable until explicit edge approval.
- No event schema, event type, subscription, outbox/inbox table, SQL/DDL or migration is approved by this decision batch.
- PM-AUD-009 remains Partially Addressed; physical audit remains NOT PASSED.
