# AZH — уточнение subtype XOR, typed target registry и event atomicity

**Документ:** AZH-PHYSICAL-ENFORCEMENT-DESIGN  
**Версия:** 0.1.2  
**Дата:** 2026-12-17  
**Статус:** Draft — constraint and transaction design; no executable DDL

## 1. K-04 / K-08 subtype XOR — authoritative slot design

Knowledge Core remains sole owner of canonical identity and node type. Science stores a typed stable reference, not a cross-schema FK. The Science command resolves the entity through Knowledge Core and verifies type: K-04 permits exactly one primary Claim OR Hypothesis; K-08 permits exactly one primary Argument OR Evidence. Other node types cannot receive these primary slots. Argument/Evidence may exist without a K-08 association as allowed by the logical model.

### 1.1 Single authoritative slot

Retain science.scientific_profile_slot with candidate columns: knowledge_entity_ref NOT NULL PRIMARY KEY (one primary slot per entity); node_family constrained to K04/K08; profile_kind constrained by family (K04→Claim|Hypothesis, K08→Argument|Evidence); profile_id NOT NULL UNIQUE; created_at/by and slot_version. CHECK enforces family/kind mapping. This slot is the only authority for the primary subtype.

### 1.2 Cross-table enforcement

Subtype tables retain id PK and knowledge_entity_ref NOT NULL for primary associations; add candidate UNIQUE(id, knowledge_entity_ref). A deferred constraint trigger on slot and subtype mutations verifies at commit: (a) exactly one subtype row matches kind, profile ID and entity ref; (b) no other subtype is primary for that entity; (c) subtype table agrees with slot kind/family; (d) Knowledge Core resolver confirms K-04 or K-08; (e) detach/reclassification is one audited Science command. Acquire a transaction-scoped lock keyed by knowledge_entity_ref before changes; unique slot PK is the race barrier. Service-only validation is insufficient. Trigger syntax waits for ADR-009 database selection.

Unknown node type, missing/multiple profile, mismatch, resolver failure or conflict fails closed. Retirement does not cascade-delete scientific history.

## 2. Typed polymorphic target registries

A (target_kind,target_ref) pair is not an FK. Each consuming field has a finite allowlist and resolves through the owning module contract. No free-form kinds or arbitrary table-name resolution. Each registry entry defines stable kind code/version, owner module/resolver, accepted target types, ID namespace, snapshot semantics, visibility/authorization, lifecycle eligibility and fail-closed behavior. Registry does not own target data.

| Consumer field | Allowed target families (candidate; reconcile with FR/contracts) | Owner |
|---|---|---|
| science.citation.target_kind/ref | Knowledge Entity, Content Revision, Relation Version, Editorial Publication Event, approved research record | respective owner |
| editorial.submission.target_kind/ref | Content Item/Revision, Knowledge Entity, Relation, Scientific Profile/Assessment, approved Learning object | respective owner |
| editorial.publication_event.target_kind/ref | only publishable target types supported by editorial workflow | respective owner |
| learning.learning_step.target_kind/ref | public/eligible Content, Knowledge Entity, Learning Activity target | respective owner |
| iam.access_grant.subject_kind/ref | registered IAM principal kinds only | IAM |
| iam.access_grant.target_kind/ref | exactly Role XOR Permission; CHECK in IAM | IAM |
| iam.access_grant.scope_kind/ref | explicit IAM scope kinds only | IAM / scope owner |
| ai.ai_suggestion.target_kind/ref | allowlisted proposal targets; owner command required on acceptance | respective owner |
| admin.audit_event.actor_kind/ref | registered actor/principal kinds; immutable actor identity | IAM / service registry |
| admin.audit_event.subject_kind/ref | registered aggregate kinds; stable ID, retirement-safe | aggregate owner |

Final values must be reconciled with authoritative module contracts and FRs before implementation. Validate kind, existence, canonical identity, subtype, lifecycle and authorization. Snapshot-bound workflows persist owner-issued token/checksum and compare before commit/apply. Reconciliation reports dangling/stale refs; it never silently retargets. Cross-module refs are not cascade-deleted.

## 3. Module-local outbox/inbox and atomicity

### 3.1 Ownership

outbox_event belongs to the producing module, in the same schema/ownership boundary as its aggregate. inbox_deduplication belongs to each consuming module. ops must not own a centralized domain outbox/inbox. Candidate placement is the respective module schema; create these tables only where a module has an event contract, not as boilerplate. ops retains migration_history, backup_catalog and health_snapshot.

### 3.2 Producer transaction

One local DB transaction: authorize/validate; mutate aggregate and append version/history; if and only if an explicitly approved event edge applies, insert its immutable outbox event (event ID, aggregate ID/version, type/schema version, operation/correlation ID, occurred_at, payload/reference); commit. A transition without an approved event edge creates no outbox row. Failure of a required outbox insert rolls back the aggregate. Publisher retries after commit. Delivery is at-least-once, not exactly-once.

### 3.3 Consumer transaction

One consumer-local transaction inserts inbox dedup key (consumer, producer, event_id) with UNIQUE; duplicate is acknowledged without repeating effects; otherwise apply local projection/state change and commit marker + effect atomically. External side effects use their own idempotency key/retry/reconciliation; no distributed atomicity claim. Poison messages are quarantined and audited; retry/retention numbers remain open pending operations baseline.

### 3.4 Ordering and recovery

Events carry aggregate version and stable event ID. Consumers detect duplicates, stale versions and gaps; request replay/rebuild from canonical owner query. Per-aggregate ordering depends on selected transport; otherwise consumer enforces monotonic versions. Projections remain rebuildable/noncanonical.

## 4. Implementation gates

ADR-009 database engine remains Open; trigger/locking semantics must be revalidated after selection. Resolver contracts and permissions matrix must be reconciled before implementation. No SQL/DDL/migrations are included. Later tests: concurrent slot creation; subtype mismatch rollback; resolver fail-closed; stale snapshot rejection; producer rollback on outbox failure; duplicate delivery; consumer crash/retry; ordering/gap recovery.

## 5. P-06 event opt-in reconciliation

The producer-local outbox rule is conditional on an explicitly approved transition/event/producer/consumer edge. The presence of a candidate event name or candidate consumer in PHYSICAL_EVENT_CONTRACTS.md does not authorize an outbox insert or subscription. A transition with no approved edge records its owner-local state/provenance history without emitting a domain event. No outbox/inbox table is added mechanically. EVT-OPEN-001..008 remain open; no transport, event schema or runtime behavior is approved here.

## P-06 owner decision alignment — 2026-12-18

Enforcement design references the 306-code transition registry and per-code applicability matrix in PHYSICAL_LIFECYCLE_STATE_MACHINES.md §20. Required fields are rejected when missing; NotApplicable fields are omitted; event emission is denied unless an explicitly approved edge exists. Typed references follow the eight accepted finite allowlist decisions in PHYSICAL_TYPED_REFERENCE_REGISTRY.md §11 and remain owner-resolved/fail-closed. Design only; no runtime enforcement or tests are claimed.
