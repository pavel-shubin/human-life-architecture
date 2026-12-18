# HLA — каталог доменных событий и Outbox/Inbox contracts

**Документ:** HLA-PHYSICAL-EVENT-CONTRACTS  
**Версия:** 1.1.6  
**Дата:** 2026-12-18  
**Статус:** Draft — candidate producer/consumer inventory; event contracts not yet approved  
**Основание:** MODULE_CONTRACTS.md 1.0.6; WORKFLOWS.md 1.0.5; PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.3; PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5.

## 1. Границы и гарантии

- A domain event is emitted by the owning module only after its local aggregate command succeeds and only when an explicitly approved transition/event/producer/consumer edge applies. A transition without an approved edge emits no event.
- Aggregate mutation, immutable version/history append and an applicable producer-local outbox insert commit in one local transaction. If no approved event edge applies, no outbox event is inserted. Failure of a required outbox insert rolls back that aggregate command.
- Consumer-local inbox dedup marker and consumer-local effect commit atomically.
- Delivery is at-least-once. No exactly-once or distributed transaction claim.
- Event ID is stable and unique; consumers deduplicate by producer + event_id. Aggregate version is monotonic within aggregate. operation_id and correlation_id link orchestrations.
- Event payload contains stable references and version/snapshot tokens, not duplicated canonical domain bodies. Consumer resolves through owner contracts where needed.
- Retry, backoff, poison-message quarantine and retention values remain Open until operational baseline and ADR decisions. No numeric values are invented.
- ops is not a domain event owner and does not own a centralized outbox/inbox. Outbox tables belong only to producer modules that emit events; inbox tables belong only to actual consumers.
- Administration & Audit owns canonical audit_event records. Owner modules preserve domain provenance/lifecycle. Audit delivery failure must not silently erase a committed privileged operation; exact durable integration pattern remains to be specified per module.

## 2. Candidate event envelope

| Field | Meaning | Required |
|---|---|---|
| event_id | Stable unique event identity | Yes |
| event_type | Registered versioned event code | Yes |
| schema_version | Payload schema version | Yes |
| producer_module | Owning module code | Yes |
| aggregate_kind / aggregate_ref | Stable aggregate identity | Yes |
| aggregate_version | Monotonic aggregate version at event commit | Yes |
| operation_id | Idempotent command/orchestration identity | Yes for command-derived events |
| correlation_id / causation_id | Workflow correlation and triggering event/command | Yes where applicable |
| occurred_at / recorded_at | Domain occurrence and durable record time | Yes |
| actor_kind / actor_ref | User/service/system actor | Required for actor-attributable actions; system actor otherwise |
| payload | Minimal event-specific immutable data and typed refs | Yes, schema-validated |
| snapshot_ref / checksum | Exact snapshot when event semantics depend on mutable source | Conditional |

Event payloads must not carry secrets, credentials, unrestricted personal data or canonical content bodies unless a separately approved data contract requires it. Consumer authorization and visibility checks remain mandatory.

## 3. Candidate producer/consumer inventory

| Producer module | Candidate event contract | Aggregate / atomic write | Candidate consumers | Purpose / notes |
|---|---|---|---|---|
| Identity & Access | iam.account.status_changed | user_account + state history + outbox | Editorial, Search, Public, Learning, AI, Import | Re-evaluate access; deindex/restrict where required. Exact privacy-safe payload. |
| Identity & Access | iam.permission.grant_changed | access_grant / policy_assignment + outbox | Editorial, Search, Public, Learning, AI, Import, Administration & Audit | Async invalidation/re-evaluation signal only; it is never the authorization enforcement boundary. Exact event schema/edge remains open. |
| Identity & Access | iam.session.revoked | user_session + outbox | Application/session gateway, Administration & Audit | Immediate subsequent request denial; may be handled synchronously rather than broad domain fan-out. |
| Knowledge Core | knowledge.entity.registered | knowledge_entity + initial entity_version + outbox | Content, Science, Graph, Editorial, Import, Search, Learning, AI, Public | Canonical identity available. |
| Knowledge Core | knowledge.entity.versioned | entity_version + entity lifecycle metadata + outbox | Content, Science, Graph, Editorial, Search, Learning, AI, Public | Stable ID with new canonical version; exact consumers depend on changed fields. |
| Knowledge Core | knowledge.entity.alias_changed | entity_alias + outbox | Search, Public, Content, Graph, Learning | Route/term resolution refresh; distinguish canonical alias from public route alias. |
| Knowledge Core | knowledge.entity.merge_committed | merge_operation + source/target entity versions + outbox | Content, Science, Graph, Editorial, Import, Search, Learning, AI, Public, Administration & Audit | Trigger owner-specific reference reconciliation; never silently rewrite historical refs. |
| Knowledge Core | knowledge.entity.retired | retire_operation + lifecycle transition + outbox | Content, Science, Graph, Editorial, Search, Learning, AI, Public | Eligibility/visibility re-evaluation; history remains resolvable. |
| Content Management | content.revision.created | content_item/content_revision + outbox | Editorial, Science, Import, Search, AI | New immutable revision identity; no public exposure by event alone. |
| Content Management | content.revision.frozen | content_revision freeze/checksum + outbox | Editorial, Import, Search, Public, AI | Freeze snapshot and checksum; publication still requires Editorial command. |
| Content Management | content.item.lifecycle_changed | content_item lifecycle history + outbox | Editorial, Search, Public, Learning, AI | Availability/visibility changes; policy-aware consumers. |
| Scientific Apparatus | science.profile.changed | profile/record version + provenance + outbox | Knowledge Core (resolver coordination only), Graph, Editorial, Search, AI, Public | K-04/K-08 slot changes remain owner-enforced; event does not mutate canonical identity. |
| Scientific Apparatus | science.assessment.recorded | assessment snapshot + outbox | Graph, Editorial, Search, AI, Public | Exact method/version/scope and provenance refs required. |
| Scientific Apparatus | science.citation.changed | citation/locator version + outbox | Search, Content, AI, Public | Citation graph/search projections; owner-local records remain canonical. |
| Graph & Relations | graph.relation.created | relation + relation_version + outbox | Search, Public, AI, Editorial | Relation projection and review workflows. |
| Graph & Relations | graph.relation.versioned | relation_version + rationale/provenance + outbox | Search, Public, AI, Editorial | Monotonic relation version; type and endpoints snapshot-bound. |
| Graph & Relations | graph.relation.retired | relation lifecycle transition + outbox | Search, Public, AI, Editorial | Invalidate projections; retain historical versions. |
| Editorial Workflow | editorial.submission.state_changed | submission + transition history + outbox | Content, Administration & Audit, authorized workflow participants | Workflow notification and durable orchestration. |
| Editorial Workflow | editorial.decision.recorded | editorial_decision + exact snapshot + outbox | Content, Administration & Audit, Search, Public | Decision is not itself public publication unless decision code and command authorize publish. |
| Editorial Workflow | editorial.publication.published | publication_event + exact target revision/snapshot + outbox | Content, Search, Public, Graph, Learning, Administration & Audit | Public projection only after committed publication event. |
| Editorial Workflow | editorial.publication.visibility_changed | publication_event + visibility transition + outbox | Search, Public, Graph, Learning, Administration & Audit | Unpublish/emergency unpublish; fail-closed invalidation. |
| Editorial Workflow | editorial.publication.corrected_or_retracted | publication_event + notice + target snapshot + outbox | Content, Search, Public, Graph, Learning, Administration & Audit | Preserve prior publication history and public notice. |
| Import & Data Quality | ingest.job.state_changed | import_job + transition history + outbox | Administration & Audit, operator notification/orchestrator | Operational import workflow; canonical entity changes are emitted by owning modules, not importer. |
| Import & Data Quality | ingest.reconciliation.required | reconciliation_result / operation state + outbox | Import orchestrator, Administration & Audit | Partial apply requires explicit recovery; does not claim domain mutation. |
| Search & Discovery | search.indexing.completed_or_failed | indexing_job + attempt state + outbox if downstream consumer exists | Administration & Audit, Infrastructure & Operations | Emit only if a real consumer needs it; avoid pointless event chain. |
| Learning | learning.path.versioned_or_published | learning_path version/state + outbox | Public, Search, AI, Editorial | Public/search exposure requires publication eligibility. |
| Learning | learning.progress.recorded | progress event + current progress update + outbox only if consumer exists | Learning analytics/authorized user views, Administration & Audit where privileged | User-scoped/private by default; minimize event payload and fan-out. |
| AI Assistance | ai.suggestion.created | suggestion + provenance + outbox only if consumer exists | AI review workflow, Administration & Audit | Suggestion is noncanonical and cannot mutate target. |
| AI Assistance | ai.suggestion.decided | human decision + outbox | AI Assistance, target owner command orchestrator, Administration & Audit | Acceptance triggers separately authorized owner command; rejection does not write target. |
| Public Experience | public.projection.updated_or_invalidated | projection build/version state + outbox only if consumer exists | Sitemap/cache adapters, Infrastructure & Operations | Derived projection event; never a canonical domain event. |
| Administration & Audit | admin.audit_event.appended | audit_event append + outbox only if a registered consumer exists | Security/operations monitoring | Avoid recursive audit-of-audit loops; audit persistence remains authoritative. |

## 4. Candidate module-local outbox/inbox placement

| Module | Producer outbox candidate | Consumer inbox candidate | Current justification |
|---|---|---|---|
| Identity & Access | Yes — account/grant/session events | Yes — permission-sensitive consumers if async delivery selected | IAM changes can invalidate multiple module decisions. |
| Knowledge Core | Yes — entity/alias/merge/retire events | Yes — consumes owner commands/resolution results only if asynchronous coordination is required | Canonical identity and merge fan-out. |
| Content Management | Yes — revision/freeze/lifecycle events | Yes — Editorial, Search, Public, AI if they consume asynchronously | Revision/projection/publication coordination. |
| Scientific Apparatus | Yes — profile/assessment/citation events | Conditional — only for explicit incoming workflow events | Scientific provenance and search/graph consumers. |
| Graph & Relations | Yes — relation lifecycle/version events | Conditional — explicit Knowledge Core/IAM invalidation consumers only | Relation projections and endpoint eligibility. |
| Editorial Workflow | Yes — submission/decision/publication events | Yes — Content, Search, Public and audit integration | Publication is a privileged cross-module workflow. |
| Import & Data Quality | Yes — import state/reconciliation events | Yes — receives owner-module apply acknowledgements if async orchestration used | Import apply is multi-owner and resumable. |
| Search & Discovery | Conditional — job outcome events only when consumed | Yes — receives source change/invalidation events | Search is a projection consumer; avoid unnecessary outbox. |
| Learning | Conditional — path/progress events only when consumed | Yes — receives content/entity publication or invalidation events | Public learning routes and progress eligibility. |
| AI Assistance | Conditional — suggestion/job events only when consumed | Yes — receives approved context-change/invalidation events if needed | AI is noncanonical; minimize event surface and sensitive payload. |
| Public Experience | Conditional — projection state events only when consumed | Yes — receives publication/source invalidation events | Public read models must fail closed on visibility changes. |
| Administration & Audit | Yes — only if a separate audit-event consumer is registered | Yes — receives privileged owner audit facts/events | Audit is a canonical sink; avoid event recursion. |

The Yes/Conditional entries above describe candidate placement only, not an approved deployment decision. Outbox/inbox tables are not to be added mechanically to all modules. Final placement is derived from approved event edges and implementation transport. ops remains limited to migration history, backup catalog and health snapshots.

## 5. Mandatory delivery and recovery semantics

1. Producer transaction: authorize → validate → mutate aggregate → append version/lifecycle/provenance → conditionally insert an outbox event only for an explicitly approved edge → commit. Without an approved edge, no event is emitted.
2. Publisher: claim committed outbox rows; deliver at least once; record delivery attempt without changing canonical event payload.
3. Consumer transaction: insert unique inbox dedup key → validate event schema/producer/aggregate version → apply local idempotent effect → commit inbox marker and effect together.
4. Duplicate event: acknowledge without repeating effect.
5. Stale aggregate version: ignore or reconcile according to consumer contract; never overwrite a newer projection.
6. Version gap: request replay or rebuild from canonical owner query; do not fabricate missing state.
7. Poison/invalid event: quarantine and audit; no infinite retry loop.
8. Consumer failure: retry with bounded operational policy; numeric limits remain Open pending baseline.
9. External side effect: use a separate idempotency key and reconciliation; no atomicity claim across external systems.
10. Merge/retire/unpublish/permission revocation: consumers must preserve historical refs and apply fail-closed visibility/eligibility behavior.

## 6. Required unresolved items

| ID | Open item | Why it blocks final event contracts |
|---|---|---|
| EVT-OPEN-001 | Exact domain commands and transition names for each event | Candidate event names must match owner contracts and lifecycle matrix. |
| EVT-OPEN-002 | Exact event payload schema and schema evolution compatibility | Prevents ambiguous or over-broad payloads. |
| EVT-OPEN-003 | Final producer/consumer edges and whether each edge is async | Avoids boilerplate outbox/inbox tables and unnecessary fan-out. |
| EVT-OPEN-004 | Durable audit integration and failure semantics | Ensure privileged operation and audit cannot silently diverge. |
| EVT-OPEN-005 | Merge impact/reconciliation commands for each consuming module | Merge cannot be treated as a generic redirect event. |
| EVT-OPEN-006 | IAM revocation propagation and synchronous enforcement boundary | Async propagation alone may leave stale authorization. |
| EVT-OPEN-007 | Retry/backoff/poison queue/retention/partitioning values | Require operations baseline and privacy/legal review. |
| EVT-OPEN-008 | Transport ordering guarantees and replay mechanism | Must be selected after ADR-009 and infrastructure design. |

### 3.1 IAM-02 authorization and invalidation boundary — owner decision 2026-12-18

- Grant revocation, account/session disablement, validity expiry and Retired policy disablement are enforced synchronously at the Identity & Access authorization boundary for every subsequent protected request. Superseded does not invalidate already-active assignments pinned to that exact policy version; Retired makes the policy non-effective immediately even if an assignment record remains Active.
- Outbox events and downstream cache/projection invalidation are asynchronous optimization/notification mechanisms only; delayed delivery MUST NOT preserve authorization.
- Consumers re-check current authorization for each protected operation. Cached effective permissions are advisory and cannot override current grant, policy, assignment, account, session, resource lifecycle or visibility state.
- Domain workflow approval does not create an IAM grant/assignment. Only explicit IAM owner commands mutate IAM-owned aggregates.
- IAM-02-OPEN-06 is owner-approved: Superseded blocks new assignments while preserving existing pinned assignments; Retired disables the policy immediately and authorization fails closed until explicit replacement/revocation.
- This owner decision narrows the security invariant but does not close EVT-OPEN-006: exact synchronous request boundary, cache consistency strategy, event payloads, producer/consumer edges, ordering and failure/recovery semantics still require implementation-level contract and verification.

## 7. Audit disposition

PM-AUD-009 remains Partially Addressed, not closed. This inventory identifies candidate producers, consumers and local transaction boundaries, but the event names, schemas, producer/consumer edges and delivery policy require contract reconciliation and owner review. No runtime event bus, outbox/inbox tables, DDL or migrations exist. ADR-009 remains Open; no transport or database implementation is selected.

## 8. Corrective operation context and transition atomicity

`PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 is the common design reference for operation_id, correlation_id, causation_id, actor_kind/ref, occurred_at/recorded_at, command/event code, schema_version, aggregate identity/version, reason/decision and conditional provenance references. Event schema_version, aggregate_version and source snapshot/version are separate axes. The event envelope carries only the minimal immutable payload; canonical bodies remain in owner modules.

Producer transaction is explicitly: authorize → validate → mutate aggregate → append owner-local version/provenance/transition → insert producer-local outbox → commit. Consumer transaction is: insert unique inbox marker → validate producer/schema/aggregate version → apply local idempotent effect and any local reconciliation record → commit. At-least-once delivery and idempotent replay remain the guarantee; no exactly-once or distributed transaction claim is made.

## 9. Knowledge Core merge event and consumer acknowledgements

`knowledge.entity.merge_committed` must carry merge_operation_id, source and target stable refs, pinned before/after versions, decision reference/checksum, reason, actor/time, canonical resolution version and an immutable impact manifest keyed by registered consumer module/field-contract families. It must not instruct consumers to perform blind reference rewrites.

Each consumer uses an owner command and records its own reconciliation outcome (preserved, retargeted in a new version, review-required, invalidated, or policy-approved not-applicable), linked to merge_operation_id and resulting local aggregate version. Knowledge Core may track acknowledgement status as orchestration metadata only; it never writes consumer-owned data. Merge remains NeedsReconciliation until every mandatory consumer family has a terminal outcome or an explicitly approved exception. Historical references/snapshots are immutable.

EVT-OPEN-001..008 remain unresolved for exact command names, payload schemas, final producer/consumer edges, durable audit failure behavior, merge reconciliation command details, IAM synchronous enforcement, operational retry/retention and transport/replay. PM-AUD-009 remains Partially Addressed.

## 10. Owner-approved transition and merge semantics — 2026-12-17

CD-OPEN-001, CD-OPEN-003, CD-OPEN-005, CD-OPEN-006, CD-OPEN-007 and CD-OPEN-010 are Accepted by owner. Each stateful aggregate emits state-change facts from its owning module; transition history is stored in one of twelve module-local ledgers, not in a global history table. State machine vocabulary is aggregate-specific. Operation/actor/time context is required; provenance, reason, decision and checksums are conditional on semantics. Merge has no direct unmerge; repair is a compensating operation. Knowledge Core may track per-consumer/reference-family reconciliation status as orchestration metadata only. Consumer effects remain consumer-owned.

Merge operation completion requires terminal dispositions for all mandatory consumer families or an explicit owner-approved exception. The producer emits merge_committed only after its local atomic commit; each consumer acknowledgement is idempotent and tied to a local aggregate version. No blind rewrite command is carried by the event. At-least-once delivery remains the guarantee.

The exact producer/consumer edge inventory, event names/payload schemas, audit sink failure semantics, retry/replay and transport policies remain EVT-OPEN-001..008. CD approval does not close EVT gates; PM-AUD-009 remains Partially Addressed. No event transport/runtime tests were run.


## 11. Lifecycle transition-to-event alignment — 2026-12-18

[PHYSICAL_LIFECYCLE_STATE_MACHINES.md](PHYSICAL_LIFECYCLE_STATE_MACHINES.md) 0.1.0 now supplies candidate owner-module transition codes and aggregate states for the 12 module-local ledgers. Event names in this document remain candidate domain facts and must be reconciled against the transition allowlists before EVT-OPEN-001 can close.

Rules:
- Emit an event only after the owning aggregate command commits its local state, version and transition history.
- A transition does not automatically imply an event: emit only where a registered consumer has a defined need and the event schema/edge is approved.
- A single transition may produce more than one event only where separate consumer contracts and idempotency semantics are explicit.
- Event schema_version, aggregate_version and transition context schema version remain separate version axes.
- Consumer effects are owner-local; merge acknowledgements are receipts, not permission to mutate consumer-owned records.
- IAM revocation remains synchronously enforced at the authorization boundary; asynchronous events only invalidate downstream projections/caches.

EVT-OPEN-001..008 remain open. The lifecycle matrix does not approve event schemas, transport, retries, replay, retention or durable audit failure behavior. PM-AUD-009 remains Partially Addressed.


## 12. Lifecycle crosswalk constraints — 2026-12-18

The aggregate crosswalk in `PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md` 0.1.0 identified unresolved transition/event prerequisites. No event mapping is promoted to approved by that review. In particular, transition codes must first be normalized for editorial return-to-author/appeal/emergency publication, import retry/reconciliation, merge/retire completion, AI job/provider/tool outcomes and projection rebuild attempts.

EVT-OPEN-001..008 remain open. Events remain opt-in per approved producer/consumer contract; no event is inferred solely from a state transition. No transport, payload schema, retry policy or runtime delivery test is approved by this update.


## 9. IAM-03 accepted design boundary — 2026-12-18

The owner accepted IAM-03-OPEN-01..05. Credential rotation is performed by separate old/new aggregate transitions in one local IAM transaction after external secret provisioning, sharing operation/correlation identity. Confirmed compromise synchronously revokes all active sessions for the affected user at the IAM authorization/session boundary. This decision does **not** define a new domain event, producer/consumer edge, event payload or transport guarantee. Existing event contracts remain subject to EVT-OPEN-001..008; in particular EVT-OPEN-006 cache consistency and downstream invalidation details remain open. No asynchronous event may substitute for immediate IAM enforcement. Secret material remains excluded from all event payloads.



## 13. LSM-XW-006 operation event and receipt boundary — 2026-12-18

The merge/retire operation contract does not add event types or make every state transition an event. Existing producer/consumer event candidates remain opt-in pending EVT-OPEN-001..008 and owner-edge reconciliation.

- Knowledge Core emits an applicable merge-committed or entity-retired fact only after the corresponding local transaction commits. The producer-local aggregate mutation, transition/version and outbox record are atomic.
- The immutable impact manifest pins mandatory consumer/reference families and registry version. A consumer receives at-least-once delivery, validates producer/schema/operation/version/authorization, then commits its inbox deduplication marker, local owner effect and durable owner-local receipt in one local transaction.
- The receipt is returned/exposed through the consumer contract and is authoritative for that consumer's effect. Knowledge Core may summarize merge receipts in merge_consumer_status; retirement uses the same owner-local receipt principle without a dedicated retire status/receipt table. Knowledge Core never writes consumer-owned state.
- Acknowledgement/replay uses a stable idempotency identity. Duplicate event or acknowledgement returns the existing result without repeating the local effect. A timeout/unknown result is NeedsReconciliation, not evidence of failure.
- The operation remains NeedsReconciliation until all mandatory manifest families have valid terminal dispositions or explicit owner-approved exceptions. ReviewRequired requires a separately tracked review obligation; NotApplicableApproved requires explicit decision evidence.
- Failed is terminal only after controlled reconciliation proves terminal unrecoverability. There is no Failed→Applying event/command. Post-Failed or post-Completed correction is a separate compensating operation; no cross-module rollback is emitted.

No new event name, payload schema, transport, receipt table, or exactly-once guarantee is approved. Event edge/schema review and runtime delivery/replay tests remain open.



## 14. Media asset event and cache invalidation boundary — LSM-XW-007 (2026-12-18)

Scan assessment, rights decision, asset lifecycle and derived availability are separate facts. Any event emitted for a committed scan/rights/lifecycle change carries the asset identity/version, checksum identity where scan-related, decision/assessment version, actor/provenance, occurred/recorded timestamps, correlation/causation and policy version as applicable. Exact event names and payload schemas remain subject to EVT-OPEN reconciliation; this section does not approve new event names.

A consumer must invalidate or version out contextual availability/projections when a dependency changes: scan result becomes Failed/Stale/Error; checksum changes; rights are Restricted/Denied/Revoked/Expired or otherwise revised; lifecycle becomes Retired; storage verification fails; applicable hold/policy/context registry changes. Rights revocation and confirmed security threat require immediate fail-closed serving behavior; asynchronous projection cleanup is not permission to continue serving. Each owner updates its own projection/cache; no cross-module writes.

Availability cache keys, if implemented, must include asset byte identity, scan result/policy version, rights decision version, lifecycle version, storage verification version, typed use-context fingerprint and policy version. Cross-context reuse is forbidden. No exactly-once delivery or synchronous global invalidation is assumed; serving performs a current authoritative eligibility check or uses a bounded, version-validated result. Event names, transport and synchronous cache boundary remain open under EVT-OPEN-006.

## 15. P-01 event boundaries — LSM-XW-008..010 (2026-12-18)

Event payload schemas and exact synchronous cache boundary are not fully approved; EVT-OPEN-006 remains open. Content freeze event is emitted only after exact revision freeze and immutable snapshot token commit; it identifies item, revision/version, checksum, locale and token. Consumers pin exact snapshot. Content retirement signals ineligibility for new work, not an editorial unpublish command; Editorial performs its own authorized action. Scientific events identify exact record/version and method/scope; Evidence–Claim events pin both endpoint versions; no event asserts truth/publication. Source verification means identity/provenance only. Graph events identify taxonomy/group/type versions; new relations require Active group/type; deprecation does not rewrite existing relations. Relation revision pins endpoint snapshots and exact type/group version. Owner-local outbox/effect atomicity and at-least-once idempotent inbox remain; no distributed transaction/exactly-once. Authorization/visibility rechecked synchronously; cache boundary remains EVT-OPEN-006.



## 16. P-02 Editorial event contract alignment — 2026-12-18

The owner-approved LSM-XW-011..013 lifecycle contracts require the existing Editorial event families to preserve the following semantic distinctions. This section does not approve new event schemas or imply an event for every transition.

- Submission state change event references the committed submission identity, canonical machine state, aggregate version and transition/provenance context. Resubmission references the new review-cycle/snapshot identity; consumers must not substitute a latest revision.
- Decision-recorded event distinguishes editorial decision from appeal decision outcome. Appeal outcome is one of Uphold/ReopenReview/Remand and never itself means publication.
- Publication-published event is emitted only after a committed publication_event bound to the exact frozen revision/snapshot and current authorization/eligibility checks. Republish emits a new publication event; it does not mutate the earlier event.
- Visibility-changed event covers ordinary and emergency unpublish. Emergency suppression requires durable owner commit/audit and fail-closed public behavior; the event carries safe reason/actor/operation and exact publication/snapshot references, not confidential reviewer content.
- Corrected/retracted events preserve prior event and notice history. Failed publication attempts emit no publication-published event. A retry uses a new attempt identity.

Producer-local aggregate mutation, transition and outbox record remain atomic; consumers use inbox idempotency and owner-local projection invalidation/rebuild. At-least-once delivery only; no exactly-once/distributed transaction assertion. Event payload schemas, transport, retries, synchronous cache invalidation and durable audit failure behavior remain subject to EVT-OPEN-001..008, particularly EVT-OPEN-006. No new event type is approved by this addendum.

## 17. P-03 Import apply and owner receipt event boundary

The accepted P-03 contract preserves the existing event boundary; it does not approve a new event type or payload schema.

- ingest.job.state_changed may communicate committed Import job transitions, including Applying, NeedsReconciliation, Applied and Reported, to registered consumers. ingest.reconciliation.required may signal that owner outcomes require reconciliation. These events do not assert that a domain mutation occurred.
- A durable owner receipt is authoritative at the owning module. It may be returned synchronously by the owner command contract; if an asynchronous response is required, it must use an explicitly approved owner-produced event/inbox path and stable correlation/idempotency identity. No new event name, transport or central receipt store is authorized here.
- Import must not infer success from command dispatch, timeout, transport acknowledgement or event delivery. It reconciles against the owner's durable outcome and exact command/target/version evidence.
- Producer-local state/receipt/outbox atomicity and consumer-local inbox/effect atomicity remain required where an approved asynchronous path is used. Delivery is at-least-once; duplicate receipts are idempotently recognized; mismatched or stale receipts fail closed.
- The Import module emits its own job/reconciliation state only after its local commit. Owner modules remain the sole producers of their canonical domain change facts.

No new event schema or delivery guarantee is approved. EVT-OPEN-001..008 remain open; in particular exact asynchronous transport/cache/visibility guarantees are not changed by P-03.

## P-04 event/recovery contract refinement

- Search source-change and ACL/visibility invalidation signals remain advisory inputs; Search pins source/config/visibility watermarks and rejects stale/out-of-order results. Job resume emits no duplicate canonical event for already confirmed work. Config rollback is a new version activation event, not a mutation of a Superseded version.
- Learning path version/state changes cause consumers to re-evaluate eligibility for the exact path version. No event implies a cascade update to learning_step lifecycle or mutation/deletion of learner progress history.
- AI job events and provider/tool invocation outcomes are distinct facts. Tool results use the existing ai_tool_invocation owner record; provider-call evidence remains owner-local pending field-level mapping. Unknown outcomes require reconciliation before retry. A cancellation request does not imply a provider/tool side effect was cancelled; terminal job cancellation requires confirmed no-effect/cancelled evidence. No event authorizes canonical domain writes or bypasses human approval.
- Public projection build completion is attempt/version-specific. A stale/invalidated attempt cannot replace a newer current projection. Visibility-restrictive changes must invalidate serving synchronously at the enforcement boundary; exact cache/transport guarantees remain EVT-OPEN-006.
- Administration governance completion is driven by the owner module's durable receipt, not by Admin's dispatch acknowledgement. Unknown outcomes remain reconcilable; same-key retry is idempotent. audit_event remains append-only.

No new event schema or delivery guarantee is approved. Existing outbox/inbox ownership and at-least-once semantics remain unchanged; EVT-OPEN-001..008 stay open.

## P-05 — cross-cutting event contract rules

Owner accepted P-05-01..06, option A. Event production remains opt-in per transition code and explicitly approved producer/consumer edge. Each eventual edge must identify the producer, consumer, triggering transition, sync/async mode, event name, schema version, minimal payload, identity/version/snapshot references, authorization/visibility revalidation and failure/recovery semantics. A transition with no approved edge emits no event; event delivery does not grant permission or replace an authoritative owner command.

Existing producer-local outbox and consumer-local inbox/effect atomicity, at-least-once delivery and idempotent replay remain applicable where an approved asynchronous edge exists. No exactly-once, distributed transaction, universal event-per-transition or automatic fan-out is implied. Event schema version, aggregate version and source snapshot revision are distinct.

Payloads must be minimized and exclude secrets. Do not include unnecessary personal data, full context snapshots or credentials. No retention duration, payload retention policy or erasure exception is introduced; LDM-OPEN-011 and operational policy remain gates. EVT-OPEN-001..008 remain open for exact event names/schemas/edges, durable audit failure, IAM synchronous boundary, transport ordering/replay and operational retry values. No event schema or new table is approved.

## 18. P-06 — candidate event and consumer-edge reconciliation

The candidate inventory contains **31 distinct event names** and **141 candidate producer/consumer assignments**. These are design candidates, not approved event schemas or production subscriptions. The consumer list in §3 is a candidate edge inventory only; each edge still requires exact transition code, producer, consumer, sync/async mode, minimum payload, schema version, ordering/replay and failure semantics.

EVT-OPEN-001..008 remain open. In particular, candidate consumer assignments do not imply authorization to subscribe, and event delivery never replaces synchronous owner-side authorization or owner command execution. Event applicability remains None unless and until a transition/event/producer/consumer edge is explicitly approved. Once approved, only that edge may cause a producer-local outbox insert; no universal event-per-transition rule applies.

The 12 module outbox/inbox rows in §4 are placement candidates, not a decision to create tables. No new event schema, outbox/inbox table, transport, retry value, retention duration or cross-module write is approved by this reconciliation. LDM-OPEN-011 remains a separate privacy/legal gate.

## P-06 transition profile alignment — 2026-12-18

All 306 normalized lifecycle codes have an explicit event applicability value in PHYSICAL_LIFECYCLE_STATE_MACHINES.md §20.1. Every current value is NotApplicable because no event/producer/consumer edge has yet been explicitly approved. The 31 candidate event names and 141 candidate consumer assignments remain candidates only; EVT-OPEN-001..008 remain open. Event becomes Required/Conditional only after owner approval of the exact transition/event/producer/consumer edge and schema. No event schema or edge is approved by this update.
