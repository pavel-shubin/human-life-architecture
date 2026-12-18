# AZH — физическая модель данных (PostgreSQL candidate)

**Документ:** AZH-PHYSICAL-DATA-MODEL  
**Версия:** 0.18.9  
**Дата:** 2026-12-18  
**Статус:** Draft — initial physical candidate for review; not approved as final technology stack  
**Основание:** LOGICAL_DATA_MODEL.md 0.3.0 (Accepted by owner); DATA_DICTIONARY.md 0.2.0; ENTITY_CATALOG.md 1.0.0; MODULE_CONTRACTS.md 1.0.6; REQUIREMENTS.md 1.0.0; TRACEABILITY.md 1.0.0; DEC-01..DEC-12; ADR-005/009/010/011/013.

## 1. Назначение и статус

Документ переводит принятую логическую модель в кандидат физической организации реляционного хранилища. PostgreSQL используется как кандидат, поскольку он присутствует в предварительном архитектурном стеке, но ADR-009 остаётся Open. Документ не утверждает окончательный технологический стек, его версию, hosting или production deployment.

В область входят: схемы модулей, таблицы, ключи, типы данных-кандидаты, локальные внешние ключи, уникальность, проверки, индексы, транзакционные границы, жизненный цикл данных и миграционный подход.

Не входят: исполняемый DDL, ORM entities, migration scripts, production provisioning, конкретный identity provider, численные retention/SLO/RPO/RTO, окончательный content serialization format.

Это физический проектный baseline для review. До его аудита и отдельной приёмки не создавать SQL/DDL и миграции.

## 2. Физические принципы

1. Один PostgreSQL database candidate, отдельная schema на каждый доменный модуль; schema boundary усиливает, но не заменяет application contracts.
2. Только owning module получает право записи в свои таблицы. Cross-module reads — через application contracts или согласованные read models.
3. Межмодульные references хранятся как typed stable IDs без cross-schema foreign keys. Владелец ссылки валидирует их через публичный contract и поддерживает reconciliation.
4. Внутримодульные FK, unique/check constraints и транзакции обязательны там, где они выражают инварианты агрегата.
5. Внутренние PK — UUID candidate. Публичные stable IDs отделены от PK и не должны раскрывать последовательность или содержать смысл.
6. Исторические/версионные записи immutable; изменения состояния фиксируются новыми версиями или append-oriented events.
7. Search, graph, render и public projections хранятся отдельно как rebuildable data и не становятся источником истины.
8. Время хранится в UTC (timestamptz candidate); valid-time и recorded-time не смешиваются.
9. JSONB допускается для ограниченных структурированных payloads и snapshots, но не для обхода нормализации, ссылочной целостности или индексации ключевых полей.
10. Secrets, raw credentials, provider tokens и private keys в доменных таблицах не хранятся.
11. Retention/erasure не реализуется до согласования privacy/legal policy (LDM-OPEN-011).
12. Любая таблица имеет owner module, lifecycle, data classification, write path и retention disposition.

## 3. Namespaces и общие типы

| PostgreSQL schema candidate | Owning module |
|---|---|
| iam | Identity & Access |
| knowledge | Knowledge Core |
| content | Content Management |
| science | Epistemic & Scientific Apparatus |
| graph | Graph & Relations |
| editorial | Editorial Workflow |
| ingest | Import & Data Quality |
| search | Search & Discovery |
| learning | Learning |
| ai | AI Assistance |
| public_view | Public Experience |
| admin | Administration & Audit |
| ops | Infrastructure & Operations (cross-cutting, not a 13th domain module) |

### 3.1 Type conventions

| Logical type | PostgreSQL candidate | Notes |
|---|---|---|
| Internal primary key | uuid | UUID version/generation open until ADR-009 |
| External stable ID | text/varchar with validation | Stable and non-semantic |
| Short code | varchar(n) | Controlled registry |
| Human text | text | Length limits in validation policy |
| Locale | varchar(35) | BCP 47 validation and normalization |
| UTC timestamp | timestamptz | Display timezone is presentation concern |
| Calendar date | date | Only for date-only semantics |
| Boolean | boolean | Avoid implicit tri-state |
| Counter/ordinal | integer/bigint | Nonnegative CHECK; unique within parent |
| Exact decimal | numeric(p,s) | Never float for exact quantities |
| Structured payload | jsonb | Only schema-versioned and validated |
| Binary/checksum | bytea for small values; object storage for large binaries | Media bytes behind storage port |
| State | varchar + owner lookup table or CHECK | PostgreSQL ENUM choice remains open |
| Actor reference | actor_kind + actor_id | User/service/system; no User-only FK |
| Cross-module reference | typed *_ref | No FK across module schemas |

### 3.2 Common columns

Use only where relevant:
- id uuid primary key;
- created_at timestamptz not null;
- created_by_kind and created_by_id for required actors;
- recorded_at timestamptz not null for append/version records;
- valid_from and valid_to only for valid-time semantics;
- version_no integer not null for aggregate version sequences;
- state_code referencing module-owned dictionary or CHECK;
- metadata jsonb only for non-authoritative extension metadata.

Do not add updated_at to immutable history tables. Use it only for mutable current-state projections or operational records.

## 4. Module table inventory

All listed FKs are within the owning schema. References to other modules are typed stable IDs without FK. Table names are candidates.

### 4.1 Identity & Access — iam

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| user_account | id, status_code, created_at, disabled_at | Optional normalized handle unique when enabled; status index |
| external_identity | id, user_id FK, issuer, subject, linked_at | UNIQUE(issuer, subject); index(user_id) |
| credential_reference | id, user_id FK, credential_kind, secret_ref, status_code | Secret reference only; never secret material |
| user_session | id, user_id FK, issued_at, expires_at, revoked_at, session_fingerprint | Unique fingerprint; index(user_id, expires_at); no raw session secret |
| role | id, code, version_no, label, configuration_state, created_at, created_by | UNIQUE(code,version_no); immutable version row; no independent lifecycle aggregate |
| permission | id, code, version_no, description, configuration_state, created_at, created_by | UNIQUE(code,version_no); immutable version row; no independent lifecycle aggregate |
| role_permission | role_id FK, permission_id FK, role_version_no, permission_version_no | Composite keys pin one role version to explicit permission versions; immutable composition per role version |
| access_grant | id, subject_kind/ref, target_kind/ref, target_version_no, scope_kind/ref, grantor actor, valid_from, valid_until, revoked_at, grant_state, created_at, operation_id | Role XOR Permission; exact target version; scope allowlist global/module/resource; valid_from inclusive, valid_until exclusive; expiry checked synchronously; pending/suspended/revoked/expired do not authorize; idempotent operation key |
| access_policy | id, policy_code, version_no, rules_schema_version, rules_payload, policy_state, created_at/by, activated_at/by | UNIQUE(policy_code,version_no); immutable after activation; schema-validated declarative rules; deny-overrides-allow; exact version assigned; controlled activation audit |
| policy_assignment | id, policy_id FK, policy_version_no, scope_kind/ref, priority, valid_from, valid_until, assignment_state, assigned_by, created_at, revoked_at, operation_id | Exact policy version; scope allowlist global/module/resource; validity interval; assignment applies constraints, never grants a permission; idempotent operation key |

`role` and `permission` are versioned configuration catalogs, not lifecycle aggregates. A code identifies the logical catalog entry; each row is an immutable version. Prior versions remain addressable and are not rewritten. `role_permission` belongs to a specific role version and records explicit permission versions. Membership is excluded; organization/group scope remains Deferred. Grant target is Role XOR Permission.

**Approved IAM-02 semantics:** grants pin exact role/permission versions; policy assignments pin exact policy versions; no silent version drift. Scope is finite: global (NULL ref), module (registered module code), resource (typed owner reference). valid_from is inclusive, valid_until exclusive, NULL valid_until means no scheduled end, and expiry is enforced at every authorization request rather than by a scheduler. Domain approvals do not implicitly create grants or assignments. Policy evaluation is deny-overrides-allow; all mandatory constraints must pass; priority cannot override deny. `Superseded` prevents new assignments but preserves existing exact-version assignments; `Retired` immediately disables the policy for all requests and fails closed until explicit replacement/revocation. No automatic reassignment.

### 4.2 Knowledge Core — knowledge

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| knowledge_entity | id, public_id, node_type_code, lifecycle_state, created_at, retired_at | UNIQUE(public_id); CHECK node_type_code K-01..K-09; CHECK lifecycle_state Active/Protected/Retired/Merged; retired_at iff Retired; index(node_type_code,lifecycle_state) |
| entity_version | id, entity_id FK, version_no, snapshot_payload, checksum, actor, recorded_at | UNIQUE(entity_id,version_no); immutable; history index |
| external_identifier | id, entity_id FK, namespace, provider, identifier_value, verification_state | Unique namespace/provider/value where provider guarantees uniqueness |
| entity_alias | id, entity_id FK, namespace, normalized_value, locale, alias_state | Active route uniqueness; index(entity_id); redirect loop checked by resolver |
| duplicate_candidate | id, entity_a_id FK, entity_b_id FK, status, confidence, evidence_ref, detected_at | CHECK A <> B; canonical pair ordering; unique active pair |
| merge_operation | id, source_entity_id FK, target_entity_id FK, decision_ref, actor, recorded_at | CHECK source <> target; indexes on both |
| retire_operation | id, entity_id FK, reason, actor, recorded_at, effective_at | index(entity_id,recorded_at DESC) |

### 4.3 Content Management — content

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| content_item | id, public_id, content_kind, lifecycle_state, source_locale | UNIQUE(public_id); indexes(kind,state) |
| content_revision | id, content_id FK, locale, revision_no, author_actor, recorded_at, freeze_state, checksum, frozen_at | UNIQUE(content_id,locale,revision_no); immutable after freeze |
| content_body | revision_id PK/FK, format_code, format_version, payload, payload_checksum | Exactly one body per revision; payload physical type unresolved ADR-005 |
| content_element | id, revision_id FK, parent_element_id self-FK, ordinal, element_type, payload | UNIQUE(revision_id,parent,ordinal); parent must belong to same revision |
| content_entity_binding | id, content_id FK, entity_ref (Knowledge Core), binding_role, context | UNIQUE(content_id,entity_ref,binding_role); index(entity_ref) |
| publication_hierarchy_node | id, content_id FK, parent_node_id self-FK, sibling_order, structural_kind | Unique sibling order; no cycles |
| media_asset | id, checksum_algorithm, checksum_value, media_kind, rights_status (versioned decision), source_ref, scan_status (checksum/policy-bound assessment), storage_ref, lifecycle_state (Active/Retired) | Unique checksum subject to rights/tenant policy; availability derived per use context, not stored globally |
| content_asset_reference | id, revision_id FK, asset_id FK, usage_role, ordinal | UNIQUE(revision_id,ordinal); index(asset_id) |
| localization_lineage | id, content_id FK, locale, source_locale, state_code | One active lineage per content+locale via partial unique index |
| render_projection | id, revision_id FK, renderer_name/version, source_checksum, output_checksum, storage_ref, generated_at | Unique revision+renderer+version+source checksum; rebuildable |

The physical type of content_body.payload remains Open pending ADR-005 comparison (Markdown, structured JSON blocks, hybrid). Do not choose JSONB-only or Markdown-only prematurely.

### 4.4 Epistemic & Scientific Apparatus — science

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| claim_profile | id, knowledge_entity_ref, profile_version, claim_scope, state_code, recorded_at | Unique K-04 reference; owner XOR invariant |
| hypothesis_profile | id, knowledge_entity_ref, profile_version, test_conditions, predictions, state_code, recorded_at | Unique K-04 reference; owner XOR invariant |
| scientific_profile_slot | knowledge_entity_ref, profile_kind, profile_id | One slot per K-04; profile kind Claim XOR Hypothesis |
| argument_record | id, knowledge_entity_ref nullable (K-08 ref), argument_kind, completeness_state, version_no | Partial unique primary K-08 association |
| argument_component | id, argument_id FK, ordinal, role_code, claim_profile_ref, rationale, provenance_ref | UNIQUE(argument_id,ordinal); role premise/conclusion |
| evidence_record | id, knowledge_entity_ref nullable (K-08 ref), evidence_kind, scope_text, version_no | Partial unique primary K-08 association |
| evidence_component | id, evidence_id FK, ordinal, role_code, description, provenance_payload, locator_payload | UNIQUE(evidence_id,ordinal) |
| evidence_claim_association | id, evidence_id FK, claim_profile_ref, influence_kind, rationale, provenance_payload, recorded_at, valid_from/to, version_no | CHECK supports/challenges/qualifies; endpoint indexes |
| evidence_assessment | id, evidence_id FK, method_version_ref, scope_kind, component_id nullable composite FK, assessor_actor, result_payload, rationale, assessed_at | CHECK whole/component; component required iff component scope; composite FK (component_id,evidence_id) prevents cross-Evidence component reference |
| source_profile | id, source_entity_ref (K-07), source_role, classification, profile_version | UNIQUE(source_entity_ref) |
| citation | id, source_entity_ref (K-07), target_kind, target_ref, target_snapshot_ref, context, recorded_at | Exactly one source and one target; indexes source and typed target |
| source_locator | id, citation_id FK, locator_kind, locator_value, edition_ref, ordinal | index(citation_id,ordinal) |
| epistemic_assessment | id, claim_entity_ref, method_version_ref, assessor_actor, result_payload, rationale, recorded_at | index(claim_entity_ref,recorded_at DESC) |
| support_consensus_assessment | id, scope_kind, scope_ref, method_version_ref, result_payload, sample_payload, recorded_at | index(scope_kind,scope_ref,recorded_at DESC) |
| assessment_method | id, method_code, version_no, criteria_payload, state_code | UNIQUE(method_code,version_no) |

K-04 XOR: one authoritative scientific_profile_slot per K-04; profile row must match slot kind/ID in same local transaction. Enforce with composite candidate keys/FKs where feasible, otherwise deferred constraint trigger. Knowledge Core reference remains external; validate K-04 type through contract.

K-08 primary profile XOR: same slot pattern scoped to K-08 with Argument or Evidence subtype. Scientific records may exist without graph nodes.

Complete Argument requires at least one Premise and one Conclusion. Validate on transition to complete in aggregate command and, if feasible, deferred trigger.

Evidence assessment component scope must reference a component of the same Evidence. Use composite FK (component_id,evidence_id).

### 4.5 Graph & Relations — graph

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| relation_group | id, group_code, label, definition, version_no, state_code | Exactly eight approved codes; UNIQUE(group_code,version_no) |
| relation_type | id, group_id FK, type_code, directionality, source_type_set, target_type_set, self_loop_allowed, version_no, state_code | UNIQUE(type_code,version_no); index(group_id) |
| relation | id, public_id, source_entity_ref, target_entity_ref, relation_type_id FK, state_code, version_no, recorded_at | Index(source,type), (target,type); endpoint validation through contract |
| relation_version | id, relation_id FK, version_no, source_ref, target_ref, type_id FK, state_code, actor, recorded_at | UNIQUE(relation_id,version_no); immutable |
| relation_rationale | id, relation_version_id FK, author_actor, rationale_text, recorded_at | index(relation_version_id) |
| relation_provenance | id, relation_version_id FK, provenance_kind, source_ref, method_ref, actor, recorded_at | index(relation_version_id) |
| graph_projection | id, projection_version, filter_spec, source_watermark, state_code, generated_at, storage_ref | Rebuildable; unique projection version/filter hash |

### 4.6 Editorial Workflow — editorial

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| submission | id, target_kind, target_ref, snapshot_ref, submitter_actor, state_code, cycle_no, submitted_at | Typed target allowlist; snapshot immutable |
| submission_target_snapshot | submission_id PK/FK, target_kind, target_ref, snapshot_token, snapshot_checksum, captured_at | Exactly one snapshot per submission |
| editorial_assignment | id, submission_id FK, reviewer_actor, assignment_role, state_code, assigned_at | index(submission_id,state_code), reviewer |
| review | id, assignment_id FK, snapshot_token, outcome, rationale, recorded_at | index(assignment_id,recorded_at) |
| coi_declaration | id, submission_id FK, actor_ref, conflict_state, rationale, recorded_at | index(submission_id,actor_ref) |
| editorial_decision | id, submission_id FK, snapshot_token, decision_code, actor_ref, rationale, recorded_at | index(submission_id,recorded_at DESC) |
| publication_event | id, target_kind/ref, revision_ref, event_kind, visibility_state, actor_ref, rationale, recorded_at | Append-only; index(target,recorded_at DESC) |
| appeal | id, decision_id FK, appellant_actor, rationale, state_code, recorded_at | index(decision_id) |
| publication_notice | id, publication_event_id FK, notice_kind, content_ref, locale, published_at | index(publication_event_id) |
| publication_schedule | id, submission_id FK, target_revision_ref, action_code, planned_at, state_code, outcome_ref | index(state_code,planned_at) |

Polymorphic targets are typed references, not arbitrary unvalidated IDs. Each target kind must be allowlisted and expose an owner-provided snapshot contract.

### 4.7 Import & Data Quality — ingest

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| import_job | id, operation_id, initiator_actor, state_code, created_at, finished_at | UNIQUE(operation_id); index(state,created_at) |
| import_manifest | import_job_id PK/FK, schema_version, package_fingerprint, manifest_payload | Fingerprint and schema version policy |
| quarantine_object | id, import_job_id FK, object_ref, checksum, media_type, scan_state | index(job,scan_state); bytes external |
| staging_record | id, import_job_id FK, record_kind, external_key, payload, validation_state | UNIQUE(job,kind,external_key) |
| validation_result | id, import_job_id FK, staging_record_id nullable FK, phase_code, result_code, details_payload, recorded_at | index(job,phase) |
| data_quality_issue | id, import_job_id FK, staging_record_id nullable FK, severity, issue_code, details_payload, state_code | index(job,state,severity) |
| import_preview | id, import_job_id FK, staging_fingerprint, preview_version, expires_at, state_code | UNIQUE(job,preview_version) |
| import_approval | id, preview_id FK, approver_actor, approval_state, approved_at, approval_fingerprint | index(preview,state) |
| reconciliation_result | id, import_job_id FK, record_ref, outcome_code, target_kind/ref, details_payload, recorded_at | index(job,outcome) |
| import_report | id, import_job_id FK, report_version, summary_payload, metrics_payload, generated_at, storage_ref nullable | UNIQUE(import_job_id,report_version); immutable report snapshot; large export behind storage port |

Quarantine bytes stay outside PostgreSQL behind storage port. Apply is idempotent by operation ID and exact preview fingerprint.

### 4.8 Search & Discovery — search

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| search_document | id, source_kind/ref/version, visibility_class, locale, title, body_text, metadata, indexed_at | UNIQUE(source_kind,source_ref,source_version,locale); GIN/FTS candidate only |
| indexing_job | id, source_kind/ref/version, state_code, attempts, scheduled_at, completed_at | index(state,scheduled_at) |
| search_config_version | id, config_code, version_no, config_payload, active_from | UNIQUE(config_code,version_no) |

Search documents are rebuildable. ACL and publication visibility must be applied at query time or through versioned access-aware projections. FTS remains candidate pending language and workload benchmark.

### 4.9 Learning — learning

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| learning_path | id, public_id, title, state_code, version_no, created_at | UNIQUE(public_id) |
| learning_step | id, path_id FK, ordinal, target_kind/ref, required_flag, state_code | UNIQUE(path_id,ordinal); typed target allowlist |
| learning_progress | id, user_ref, path_ref, step_ref, current_state, updated_at | UNIQUE(user_ref,path_ref,step_ref) |
| learning_progress_event | id, user_ref, path_ref, step_ref, event_code, result_payload, recorded_at | index(user_ref,path_ref,recorded_at DESC) |

User/content references are external stable IDs; no cross-schema FK. Progress history is append-oriented; retention remains subject to privacy/legal policy.

### 4.10 AI Assistance — ai

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| ai_scenario | id, scenario_code, version_no, allowed_data_classes, provider_policy, state_code | UNIQUE(scenario_code,version_no) |
| ai_job | id, scenario_ref, requester_actor, state_code, started_at, finished_at, operation_id | UNIQUE(operation_id); index(state,started_at) |
| ai_tool_invocation | id, job_id FK, tool_code, input_fingerprint, result_ref, state_code, invoked_at | index(job,invoked_at) |
| ai_suggestion | id, job_id FK, target_kind/ref, suggestion_payload, provenance_payload, state_code, created_at | index(target,state) |
| ai_review_outcome | id, suggestion_id FK, reviewer_actor, decision_code, rationale, decided_at | index(suggestion_id,decided_at) |

Provider secrets are external secret-store references. AI cannot write directly to domain tables; accepted suggestions invoke owning-module commands.

### 4.11 Public Experience — public_view

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| public_page_projection | id, source_kind/ref/version, locale, route_key, payload, visibility_version, generated_at | UNIQUE(route_key,locale); rebuildable |
| public_route_alias | id, route_key, target_kind/ref, locale, redirect_state | UNIQUE(route_key,locale); resolver prevents loops |
| sitemap_entry | id, route_key, locale, lastmod, visibility_version | UNIQUE(route_key,locale) |

Public projections are derived, rebuildable and fail closed on stale/missing visibility.

### 4.12 Administration & Audit — admin

| Table candidate | Key columns / references | Constraints and indexes |
|---|---|---|
| audit_event | id, event_code, actor_kind/ref, subject_kind/ref, operation_id, correlation_id, payload, recorded_at | Append-only; indexes subject/time, operation, actor/time |
| governance_request | id, domain_code, target_kind/ref, requested_action, requester_actor, state_code, decision_actor, decided_at | index(domain,state,created_at) |
| admin_setting | id, setting_key, value_schema_version, value_payload, classification, changed_by, changed_at | UNIQUE(setting_key); audit every change |

Audit actor is typed; no User-only FK. Audit payloads must not copy secrets or unrestricted personal data.

### 4.13 Infrastructure & Operations — ops (cross-cutting)

| Candidate | Purpose | Constraint |
|---|---|---|
| module-local outbox_event (only for event-producing modules) | Reliable publication of committed module events | Owned by producer schema; inserted in same local transaction as aggregate mutation |
| module-local inbox_deduplication (only for event-consuming modules) | Idempotent message handling | Owned by consumer schema; unique producer/event ID; marker and local side effect commit atomically |
| migration_history | Schema migration ledger | Deployment tooling-owned, not domain data |
| backup_catalog | Backup metadata and restore verification | Infrastructure-only; backup bytes external |
| health_snapshot | Operational health snapshots | Retention/partitioning after workload baseline |

ops is not a thirteenth domain module. Centralized cross-module outbox writes are prohibited.

## 5. Critical constraints and enforcement

| Invariant | Candidate enforcement |
|---|---|
| Node type exactly K-01..K-09 | CHECK in knowledge.knowledge_entity |
| Unique stable public identity | UNIQUE(public_id) |
| Revision number unique per content+locale | UNIQUE(content_id,locale,revision_no) |
| Exactly one body per revision | PK/FK content_body.revision_id |
| Frozen revision immutable | Application command + restricted DB privileges; trigger candidate |
| No cross-module FK | Architecture/CI schema contract test |
| K-04 Claim XOR Hypothesis | Single subtype slot per K-04; composite key/FK or deferred trigger |
| K-08 Argument XOR Evidence | Same subtype-slot strategy scoped to K-08 |
| Complete Argument has Premise and Conclusion | Aggregate transition validation; deferred trigger candidate |
| Evidence assessment component belongs to same Evidence | Composite FK(component_id,evidence_id) |
| Citation exactly one source and target | NOT NULL typed columns + allowlisted target resolver |
| Relation endpoints satisfy type | Graph command validation and contract tests |
| No hierarchy cycles | Recursive validation in owning command with concurrency-safe locking |
| One active localization per content+locale | Partial UNIQUE index |
| One active equivalent grant | Partial unique index over normalized subject/target/scope |
| Import approval bound to preview | Immutable approval fingerprint and composite constraint |
| Public projection cannot expose stale private state | Visibility watermark/version check; fail-closed query |
| Audit append-only | DB role privileges, no UPDATE/DELETE; audit-of-audit |
| Valid-time interval well formed | CHECK(valid_to IS NULL OR valid_to > valid_from) |
| Ordered components unique | UNIQUE(parent_id,ordinal) |

RLS, exclusion constraints, deferred triggers and partial indexes are candidates, not assumed defaults. RLS is defense-in-depth, not replacement for application authorization.

## 6. Indexing strategy

- PK and local FK: B-tree by default.
- Knowledge: (node_type_code,lifecycle_state), alias normalized lookup, external identifier composite key.
- Content: (content_id,locale,revision_no DESC), hierarchy (parent_node_id,sibling_order), media checksum.
- Science: K-04/K-08 profile refs, (evidence_id,assessed_at DESC), claim ref, citation source/target, method/version.
- Graph: (source_entity_ref,type_id), (target_entity_ref,type_id), relation type/group.
- Editorial: (target_kind,target_ref,snapshot_ref), (submission_id,recorded_at DESC), reviewer queues.
- Import: (state_code,created_at), (import_job_id,phase_code), package fingerprint and preview version.
- Search: GIN/tsvector only after Russian/English/multilingual relevance, ACL filtering and workload tests.
- Learning: unique current progress tuple; history (user_ref,path_ref,recorded_at DESC).
- AI: (state_code,started_at), suggestion target/state.
- Public: unique route+locale; visibility and source version.
- Audit: (subject_kind,subject_ref,recorded_at DESC), operation_id, actor/time.

Every non-unique index must map to a query or measured workload. Avoid speculative indexes.

## 7. Partitioning, scale and retention

Do not partition initially without measured volume and maintenance evidence. Later candidates: audit_event, progress_event, relation_version, evidence_assessment, indexing_job, import validation/reconciliation records. Partitioning key and unique identity implications require workload design.

Do not TTL/delete personal, scientific, editorial or audit records until privacy/legal policy defines legal basis, duration, legal hold, erasure and audit exceptions. Media/quarantine binaries remain external with checksums, scanning and lifecycle metadata. Backup scope includes DB, object storage references and key recovery; numeric RPO/RTO remain ADR-013 Open.

## 8. Transaction and concurrency model

- A command is transactional within one owning module aggregate.
- Cross-module workflows use operation_id, idempotency, module-local outbox/inbox or orchestration state, audit and compensating actions; no distributed transaction.
- Ordered tree updates require aggregate locking or optimistic/serializable concurrency to prevent duplicate ordinals and cycles.
- Version number allocation must be concurrency-safe.
- Import apply binds immutable package fingerprint and preview snapshot; approval invalidates if either changes.
- Evidence/profile changes and K-04/K-08 XOR use owning-module transactions with Knowledge Core validation.
- Audit append uses reliable local event/outbox flow; exact atomicity must preserve module ownership.

## 9. Canonical content representation — ADR-005 Open

Compare Markdown with constrained metadata, structured JSON blocks, and hybrid envelope. Evaluation: lossless round-trip, stable block IDs/order, nested structure, citations/links, author markers, localization, import/export, migration, editor ergonomics, diff/merge, validation and safe rendering. Until comparison passes, content_body.payload is abstract with format_code and format_version; physical payload type is not finalized. HTML is derived.

## 10. Identity and permissions — ADR-010 Open details

IAM stores accounts, external identities, sessions, credential references, versioned role/permission catalogs, direct grants and policy versions/assignments. IAM-02-OPEN-01..06 are accepted and detailed in IAM_ACCESS_CONTROL_MODEL.md 0.3.0. The exact action-to-capability-to-role/scope permissions matrix, delegation, COI, emergency access, MFA/step-up, service-principal identity, identity provider and token/session cryptography remain open. IAM-03 credential rotation decisions IAM-03-OPEN-01..05 are accepted and reconciled at design level; provider-specific and implementation gates remain open. secret_ref points to separate secret manager. This is a design contract, not an implementation.

## 11. Privacy and lifecycle gate — LDM-OPEN-011

Retention, legal basis, user erasure, anonymization, legal hold, backup expiry and audit exceptions remain unresolved. No numeric retention or cascade-delete is assigned. A privacy/legal decision is required before erasure or retention jobs. Impact analysis must include search/public projections, backups, import staging, AI jobs and audit records.

## 12. Migration and schema evolution

1. Version each module schema independently while coordinating compatible release boundaries.
2. Prefer expand → migrate/backfill → verify → contract; avoid destructive one-shot migrations.
3. Each migration records owner, preconditions, lock/availability analysis, rollback or forward-fix, backup and verification.
4. Backfills are idempotent, resumable and observable.
5. Never silently discard canonical content, aliases, provenance, audit, relation history or publication snapshots.
6. Cross-module ID migration requires orchestration and reconciliation.
7. Schema version differs from application, content schema and import package versions.
8. Test empty DB, previous supported schema, interrupted migration and recovery.
9. Migration ledger is deployment-owned; each module owns its schema evolution contract.
10. No production DDL until candidate passes audit and owner acceptance.

## 13. Open physical design questions

| ID | Question | Disposition |
|---|---|---|
| PDM-OPEN-001 | ADR-009 final DB engine/version and driver | PostgreSQL candidate; evaluate portability/security/operations |
| PDM-OPEN-002 | UUID version/generation and public ID encoding | Candidate UUID; finalize before implementation |
| PDM-OPEN-003 | Content body physical type and serialization | ADR-005 comparison; no premature choice |
| PDM-OPEN-004 | Exact K-04/K-08 XOR enforcement | Subtype slot + deferred trigger candidate; DDL review |
| PDM-OPEN-005 | Typed-reference registry for polymorphic targets | Define per-module allowlists and resolver tests |
| PDM-OPEN-006 | Bitemporal coverage and temporal indexes | Apply only to explicitly temporal domains |
| PDM-OPEN-007 | Partitioning/retention/erasure | Privacy/legal gate + workload baseline |
| PDM-OPEN-008 | RLS and tenant model | Tenant/org scope not approved; defer |
| PDM-OPEN-009 | Event/outbox/inbox placement | Module-local pattern pending implementation design |
| PDM-OPEN-010 | Binary/object storage and key recovery | Storage adapter and ADR-013 review |
| PDM-OPEN-011 | Full permissions matrix, MFA/session provider | ADR-010 security design |
| PDM-OPEN-012 | FTS language configuration and indexing | ADR-011 language/ACL/workload benchmark |
| PDM-OPEN-013 | Final table naming and column bounds | Finalize before DDL |
| PDM-OPEN-014 | Physical dictionary coverage and ER diagrams | Complete mapping and audit before acceptance |

## 14. Acceptance criteria

- 12 module schemas and ownership match contracts; no cross-module FK/direct table ownership.
- Every logical aggregate maps to table, embedded value object, projection, storage port or explicit deferred disposition.
- Critical invariants have named enforcement layer.
- PK/FK, candidate keys, nullability, delete/update behavior and indexes specified.
- K-04/K-08 XOR, Argument completeness, Evidence component scope and provenance preserved.
- Content remains format-neutral pending ADR-005.
- IAM secrets external; actor refs support user/service/system.
- Projections rebuildable and visibility-safe.
- Privacy/legal gate explicit; no invented retention.
- Migration approach testable and recoverable.
- Open decisions and ADR traceability explicit.
- No production DDL/migration represented as implemented.

## 15. Evidence limitations

This is a proposed physical design, not a running database. No PostgreSQL instance, DDL, query plans, migration execution, concurrency test, security test or performance benchmark was run. Final table constraints must be verified with generated DDL and DB tests after physical model acceptance.


## 16. Inventory reconciliation addendum — 2026-12-17

The physical dictionary mapping identified M-10 (Import Report) as a catalog entry absent from the initial table inventory. Candidate table `ingest.import_report` is now included under Import & Data Quality. It is a versioned immutable report snapshot associated with one import job; detailed metric vocabulary and retention remain open. The report does not replace individual validation, issue or reconciliation records.

The physical dictionary is `docs/data-model/PHYSICAL_DATA_DICTIONARY.md` 0.1.0 Draft and maps 101/101 catalog entries. This mapping is a design artifact, not proof of implemented structures.

Critical integrity clarifications are documented in the physical dictionary: K-04/K-08 subtype slot pattern, content element same-revision composite ownership, root/non-root sibling uniqueness alternatives, and Evidence component ownership. Exact database-specific enforcement remains subject to audit and later DDL tests.

No SQL/DDL, migrations or runtime database tests have been created.


## 17. Event ownership and subtype enforcement addendum — 2026-12-17

The detailed constraint and transaction design is in PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.0.

- K-04/K-08 use one authoritative science.scientific_profile_slot per canonical entity, with constrained family→kind mapping and unique profile ID. Deferred cross-table validation verifies exactly one matching subtype and owner-resolved canonical node type; transaction-scoped lock + unique slot key protect concurrent changes. Exact trigger syntax remains DB-engine-dependent.
- Typed polymorphic references use finite field-specific allowlists and owner resolvers; unknown kind, missing target, stale snapshot, unauthorized target or resolver failure fails closed. They are not cross-schema FKs.
- Outbox is producer-module-owned; inbox deduplication is consumer-module-owned. Aggregate mutation and outbox insertion share one local transaction; consumer inbox marker and local effect share one consumer transaction. Delivery is at-least-once with idempotent handling, not exactly-once.
- ops is not the owner of domain outbox/inbox. It retains migration_history, backup_catalog and health_snapshot. Module-local event tables exist only where an event contract requires them.
- No SQL/DDL/migrations or database tests were created.


## 18. ER registry cross-reference — 2026-12-17

The owner approved three compact thematic ER overview views plus an exhaustive static registry. See:
- `PHYSICAL_ER_VIEWS.md` 0.2.0 for the three overview diagrams;
- `PHYSICAL_ER_COVERAGE.md` 0.2.0 for coverage semantics;
- `PHYSICAL_ER_REGISTRY.md` 0.1.0 for the complete 90-table inventory, local-FK relationship rows and field-specific typed-reference crosswalk.

The registry is derived from this candidate inventory and supporting matrices; it is not executable DDL or a database catalog export. The 22/90 diagram node count is intentional overview scope; the registry enumerates 90/90 tables. FK column/member reconciliation and Mermaid renderer validation remain open. ADR-009 remains Open; no SQL/DDL/migrations are authorized.


## 19. FK column-level reconciliation — 2026-12-17

A strict comparison against PHYSICAL_INTEGRITY_MATRIX.md 0.5.0 identified a naming inconsistency in the Evidence assessment component reference. The physical inventory used `component_ref`, while PHYSICAL_DATA_DICTIONARY.md and the composite FK definition used `component_id`. The canonical local column name is now `component_id`, nullable for whole-Evidence scope and required for component scope. It participates in composite FK `(component_id,evidence_id) → evidence_component(id,evidence_id)`.

The reconciled inventory has 60 distinct local-FK child columns. This includes the three PK/FK columns, two self-FK columns, and the conditional `science.evidence_assessment.component_id`. Composite FK members are counted as column memberships, not additional physical columns. See `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1 for the complete crosswalk.

This is a candidate-model/documentation correction only. ADR-009 remains Open; no SQL/DDL/migrations or database execution.


## 20. Corrective design — provenance, lifecycle, merge and versioning

`PHYSICAL_CORRECTIVE_DESIGN.md` 0.2.0 records owner approval of CD-OPEN-001..010. The approved principles are materialized in this inventory addendum §21: twelve owner-local transition ledgers, Knowledge Core entity resolution and merge-consumer status, extended merge operation fields, and operation/provenance/version overlays. This is still a candidate physical model; it does not select the final DB engine or authorize DDL.

The logical envelope is a value object/contract, not a global table. Transition history remains module-local and aggregate-owner controlled; Administration & Audit remains the canonical audit sink, not the owner of domain history. Knowledge Core merge is a durable, idempotent owner command with pinned source/target versions, explicit impact manifest and consumer reconciliation. Historical cross-module references and snapshots are never silently rewritten. Current mutable references may change only through their owning module command and a new version.

The inventory now includes the 14 approved corrective structures and is statically reconciled 104/104 against the ER registry and lifecycle matrix. PM-AUD-005 remains Partially Addressed because aggregate-specific state machines, provenance applicability, typed/event contracts and runtime enforcement still require work. PostgreSQL remains a candidate (ADR-009 Open); ADR-005 and LDM-OPEN-011 remain Open/Deferred. No SQL/DDL/migrations are created.

## 21. Owner-approved corrective structures — inventory addendum (2026-12-17)

Owner-approved design decisions CD-OPEN-001..010 are recorded in PHYSICAL_CORRECTIVE_DESIGN.md 0.2.0. This addendum materializes the corresponding candidate structures in the authoritative physical inventory. It does not authorize DDL and does not select PostgreSQL as the final engine.

### 21.1 Owner-local transition ledgers

Each domain schema that owns stateful aggregates receives its own `<schema>.state_transition` table. These are twelve distinct module-owned structures, not a shared/global table. Each table has a finite CHECK allowlist of aggregate_kind limited to the owning module, opaque stable aggregate_ref, and owner-command validation that resolves the aggregate within that same module. No cross-module FK is introduced. No generic state enum is introduced; from_state/to_state are constrained by the aggregate-specific state machine and transition_code registry.

| Candidate table | Owner | Candidate field list | Finite aggregate_kind allowlist | Purpose |
|---|---|---|---|---|
| `iam.state_transition` | Identity & Access | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | user_account, credential_reference, access_grant, access_policy, policy_assignment, user_session | Owner-local state history for identity, credential, grant, policy and session lifecycle. |
| `knowledge.state_transition` | Knowledge Core | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | knowledge_entity, entity_alias, external_identifier, duplicate_candidate, merge_operation, retire_operation, merge_consumer_status | Owner-local canonical identity, alias, duplicate, merge and retirement history. |
| `content.state_transition` | Content Management | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | content_item, content_revision, media_asset, content_asset_reference, localization_lineage | Owner-local content, revision, asset, rights/scan and localization transitions. |
| `science.state_transition` | Epistemic & Scientific Apparatus | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | claim_profile, hypothesis_profile, argument_record, evidence_record, evidence_claim_association, source_profile, assessment_method | Owner-local scientific record and method lifecycle; assessments/citations remain immutable versioned facts where specified. |
| `graph.state_transition` | Graph & Relations | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | relation_group, relation_type, relation | Owner-local relation taxonomy and relation lifecycle. |
| `editorial.state_transition` | Editorial Workflow | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | submission, editorial_assignment, appeal, publication_schedule | Owner-local editorial workflow transitions; reviews and publication events remain immutable records. |
| `ingest.state_transition` | Import & Data Quality | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | import_job, quarantine_object, staging_record, import_preview, import_approval, data_quality_issue | Owner-local import and validation workflow transitions. |
| `search.state_transition` | Search & Discovery | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | indexing_job, search_config_version | Owner-local indexing job and search configuration activation transitions. |
| `learning.state_transition` | Learning | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | learning_path, learning_step | Owner-local learning path/step lifecycle; learner activity remains append-oriented. |
| `ai.state_transition` | AI Assistance | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | ai_scenario, ai_job, ai_suggestion | Owner-local AI scenario/job/suggestion lifecycle; human decisions remain immutable. |
| `public_view.state_transition` | Public Experience | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | public_page_projection, public_route_alias, sitemap_entry | Owner-local public projection and route lifecycle; derived projections remain rebuildable. |
| `admin.state_transition` | Administration & Audit | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | governance_request, admin_setting | Owner-local governance request and administrative setting transitions; audit_event remains append-only canonical audit. |

Common candidate columns for each owner-local ledger:
- `transition_id` PK; `aggregate_kind`, `aggregate_ref`; `from_state` nullable only for initial creation; `to_state`; `transition_code`.
- `operation_id` required; `correlation_id` required for multi-step workflow; `causation_id` required for causally derived transition.
- `actor_kind`, `actor_ref` required, including registered system actor for background processing.
- `occurred_at`, `recorded_at` required UTC timestamps; they are not interchangeable.
- `reason_code/reason_text` required for privileged, terminal, merge, retire, revoke, retract and exception transitions; `decision_ref` where a formal decision is involved.
- `aggregate_version_after` required and monotonic per aggregate; optional `context_schema_version`, `context_snapshot_ref` and `context_checksum` only where reproducibility requires them.

Candidate constraints: PK(transition_id); finite module-specific aggregate_kind CHECK; UNIQUE(aggregate_kind, aggregate_ref, aggregate_version_after); append-only privileges; no updated_at. Each owner command commits current-state projection, transition row and aggregate version in one local transaction. A producer-local outbox event is included in that same transaction only when an explicitly approved event contract applies to the transition; no event is inferred from a state change. State transition records are not a replacement for admin.audit_event; the latter remains central audit.

### 21.2 Knowledge Core merge structures

| Candidate table | Key fields | Constraints / ownership |
|---|---|---|
| `knowledge.entity_resolution` | resolution_id, source_entity_id, target_entity_id, merge_operation_id, resolution_version, resolution_state, activated_at, recorded_at, actor_kind, actor_ref | Local FKs to Knowledge Core entities/merge operation; source != target; UNIQUE(source_entity_id,resolution_version); at most one active resolution per source; append-only resolution history. Exact same-node-type check and cycle prevention occur in Knowledge Core command/resolver. Distinct from entity_alias, external_identifier and public_route_alias. |
| `knowledge.merge_consumer_status` | merge_operation_id, consumer_module, reference_family, registry_version, status, disposition, acknowledgement_operation_id, resulting_aggregate_ref, resulting_aggregate_version, last_error_code, updated_at | PK/unique(merge_operation_id,consumer_module,reference_family); Knowledge Core orchestration metadata only; no consumer-owned fields are mutated. Current status projection; changes are also recorded in knowledge.state_transition. |

Existing `knowledge.merge_operation` is extended with operation_id (unique idempotency key), correlation_id, causation_id, source/target versions before and after, source/target node type, decision_ref/snapshot/checksum, reason_code, actor_kind/ref, state_code, impact_manifest_ref/checksum, registry_version, canonical_resolution_version, created_at, committed_at and completed_at. Source and target node types must match by default. No direct unmerge; repair uses a new compensating operation. Merge eligibility fails closed for published, retracted, protected, legally held or policy-unclear entities.

### 21.3 Version, snapshot and provenance field overlays

The common operation context is a logical contract, not a new shared table. Add/normalize these fields on owner-owned records as applicable:
- Knowledge: entity_version carries operation/correlation/causation IDs, actor identity, occurred_at, recorded_at and checksum; merge pins source/target version before/after; entity_resolution carries resolution_version.
- Content: content_revision carries operation_id, actor, recorded_at, revision_no, format_code/format_version, body checksum and freeze state; frozen body/elements/assets/bindings are immutable for that revision. ADR-005 still controls body payload representation.
- Science: claim/hypothesis/argument/evidence/profile/association records carry monotonic owner version and operation/actor/time context; assessments and citations pin exact method/source/target versions and snapshots; corrections append a new assessment/version.
- Editorial: submission_target_snapshot is immutable and contains target identity, exact source version tokens, snapshot checksum and capture time; review/decision/appeal/publication records pin that snapshot and their operation/actor/time context.
- AI: ai_job/ai_suggestion/ai_provenance pin scenario/policy, model/provider, prompt/template, tool, retrieval manifest, source aggregate versions, permission decision watermark, locale/parameters and checksums as applicable. Context manifest is immutable and data-minimized; accepted suggestions re-resolve and reauthorize.
- Other stateful records use owner-local transition ledger and aggregate_version; no universal bitemporal fields or retention rules are introduced.

### 21.4 Transaction and event constraints

Owner command transaction: authorize → validate → update aggregate/current projection → append immutable version/provenance/transition → conditionally insert producer-local outbox only for an explicitly approved event edge → commit. Consumer transaction: unique inbox marker → validate schema/producer/version → apply owner-local effect and reconciliation record → commit. At-least-once delivery; idempotent replay; no distributed transaction or exactly-once guarantee. Transitions without an approved event edge emit no event. Merge Completed requires terminal disposition for every mandatory consumer family or explicit owner-approved exception. Historical references/snapshots are never rewritten; current retarget requires owner command and new aggregate version.

**Inventory delta:** 12 owner-local state_transition tables + 2 Knowledge Core merge-support tables = 14 additional candidate tables. The previous 90-table inventory becomes 104 candidate tables. This delta must be reflected in ER registry and lifecycle/provenance reconciliation before claiming source-to-registry completeness. No SQL/DDL/migrations are created.


### 21.5 Aggregate lifecycle state-machine cross-reference — 2026-12-18

The normative candidate state vocabulary, transition allowlists, logical capability keys, guards, aggregate-specific terminality, replay/reversibility, provenance applicability and future contract-test criteria are specified in [PHYSICAL_LIFECYCLE_STATE_MACHINES.md](PHYSICAL_LIFECYCLE_STATE_MACHINES.md) 0.10.5. This document is the detailed lifecycle design companion to the owner-local ledger structures above.

The 12 state_transition tables remain module-local. The state-machine document does not add tables or alter the 104-table inventory. IAM-02-OPEN-01..06 are accepted design constraints; ADR-010, TR-OPEN-001..008, EVT-OPEN-001..008, LDM-OPEN-011 and other owner reviews remain open. IAM-03 credential rotation is accepted at design level; provider-specific provisioning and runtime evidence remain open. Capability names and transitions remain Draft candidates. No DDL or migration is authorized.


### 21.6 Lifecycle crosswalk and future contract-test baseline — 2026-12-18

See [PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md](PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md) 0.11.6 for the 50/50 aggregate crosswalk against the physical dictionary, module contracts and workflows, remaining findings, and future owner-module contract-test suite IDs. The crosswalk does not change table inventory or authorize DDL. Ambiguous transitions remain blocked from executable specification until the relevant owner decision/contract is resolved.


## 22. IAM-03 accepted credential-rotation contract — 2026-12-18

IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0 is the accepted owner decision baseline. The `iam.credential_reference` aggregate remains a distinct credential identity; no additional physical columns or tables are approved by this decision. Existing fields remain `id`, `user_id`, `credential_kind`, `secret_ref`, `status_code`; `secret_ref` is opaque external-secret-manager reference only.

- Compromised rotation addresses an exact old credential ID and requires its current state to be `Compromised`; that state is already non-authenticating.
- After external secret provisioning, one local IAM transaction commits old `Compromised → Revoked` and new `∅ → PendingVerification` as two separate `iam.state_transition` facts sharing `operation_id` and `correlation_id`. No distributed transaction is assumed.
- New credential is non-authenticating until proof-of-control; success is `PendingVerification → Active`; transient failure leaves state unchanged; definitive failure or challenge expiry is `PendingVerification → Revoked` with reason code. Retry creates a new aggregate.
- Confirmed compromise revokes every active session of the affected user. Enforcement is synchronous at the IAM boundary; no credential-to-session FK or inferred association is introduced.
- Multiple Active credentials of one kind are allowed; rotation does not mutate sibling credentials.
- No secret material may enter IAM storage, transition history, audit, logs or event payloads. No new event type or schema is implied.

This addendum does not add candidate tables/columns and does not change the 104-table inventory. Provider-specific proof, provisioning/reconciliation, retry/TTL, service-principal identity, exact event/cache boundary and privacy/legal rules remain open. No DDL or tests are authorized or claimed.


### 21.4 Knowledge Entity lifecycle — owner decision LSM-XW-004 (2026-12-18)

The canonical knowledge.knowledge_entity.lifecycle_state allowlist is exactly Active, Protected, Retired, Merged. Retiring is not an entity state: progress is represented only by the separate knowledge.retire_operation. No new table or lifecycle column is introduced.

| Transition | Preconditions and atomic effects |
|---|---|
| register ∅ → Active | Fixed K-01..K-09 node type; stable IDs; actor and creation provenance. |
| protect Active → Protected | Authorized protection decision, non-empty reason code, expected entity version; append transition evidence. |
| unprotect Protected → Active | Only after the protection basis is formally released/expired by its owning authority; verify current version and record release decision/reason. A still-effective legal/safety hold cannot be bypassed. |
| retire Active → Retired | Only after a retire operation has passed approval, policy/hold checks and mandatory consumer disposition gate. In the same Knowledge Core transaction, complete the operation, set retired_at, append the entity transition/version and commit the producer-local outbox fact where an approved event contract applies. |
| merge_source Active → Merged | Only in the same local transaction that commits the approved merge, activates one canonical entity_resolution row and records source/target versions and impact manifest. Source and target must be distinct, same node type by default; target must be canonical and Active. |

Protected entities cannot be merged or retired. They must first be explicitly unprotected by the authority that imposed the protection, and all independent legal/privacy/safety holds must be clear. Retired and Merged are terminal entity states; no direct restore or unmerge. A correction requires a new, separately authorized compensating operation and must not rewrite historical resolution/transition facts.

During retire_operation Applying or NeedsReconciliation, the entity lifecycle remains Active. Knowledge Core commands and resolvers must detect the in-flight operation and fail closed for conflicting mutation, new binding/publication and other operations that could invalidate its pinned impact manifest. This operational lock is derived from the owner-local operation record; it is not a fifth lifecycle state. The exact retire-operation terminal/recovery edges and receipt taxonomy remain LSM-XW-006.

retired_at is non-NULL if and only if lifecycle_state = Retired; it remains NULL for Active, Protected and Merged. Merged entities are resolved through the active entity_resolution record, never through alias fields. Resolver output preserves requested ID separately from canonical resolved ID and includes lifecycle/resolution status and resolution version. Historical reads by requested ID remain possible subject to authorization/privacy policy; new references to Retired or Merged source IDs are rejected or canonicalized only through the registered field-specific resolver. Protected and policy-unclear entities fail closed for public exposure and new external bindings.

This is a documentary design contract only. No DDL, trigger, runtime lock, resolver implementation or contract test has been executed.


## 21.5 Knowledge identity adjuncts — owner decision LSM-XW-005 (2026-12-18)

The three Knowledge Core adjunct aggregates remain distinct from canonical knowledge_entity identity and from one another. They do not perform entity merge and do not establish public URL routing.

- entity_alias states: PendingReview, Active, Rejected, Retired. Creation enters PendingReview; approval enters Active; rejection enters Rejected; withdrawal of Active enters Retired. Rejected and Retired are terminal; a renewed proposal creates a new alias ID. An Active alias is unique by namespace + normalized_value + locale. Normalization is deterministic, namespace-specific and versioned. Collision fails closed for review; no arbitrary winner. Alias target must be an eligible canonical entity. Public route aliases remain owned by public_view.
- external_identifier states: PendingVerification, Active, Rejected, Revoked. Registration enters PendingVerification; verified proof/authoritative provider confirmation enters Active; definitive failure enters Rejected; withdrawal of Active enters Revoked. Rejected and Revoked are terminal; retry creates a new aggregate. Identity key is namespace + provider + normalized identifier value. Uniqueness is enforced only where the provider's documented scope guarantees it, and must cover PendingVerification as well as Active to prevent races. Where uniqueness is not guaranteed, multiple records may exist but ambiguous resolution fails closed. Matching external identifiers never triggers merge.
- duplicate_candidate states: Open, UnderReview, Confirmed, Dismissed, Superseded. Canonical pair ordering is required and endpoints must be distinct. At most one non-terminal active candidate per unordered pair. Evidence and compared entity versions are pinned in an immutable snapshot. Confirmed records a review conclusion only; it is not merge authorization. Confirmed, Dismissed and Superseded are terminal. Reassessment creates a new candidate with optional supersedes_candidate_id; prior evidence and decisions are not rewritten.

All commands require Knowledge Core ownership, authorization, expected-version checks, idempotency and append-only transition/provenance evidence. No cross-module FK or direct consumer writes are introduced. No additional table or field is implied except the explicitly identified supersedes_candidate_id relationship, whose physical field materialization remains subject to field-level audit; do not add it silently to the inventory. This is a documentary owner-approved design, not DDL or executed tests.



## 23. LSM-XW-006 — merge/retire operation, receipt and recovery contract (2026-12-18)

Owner accepted two choices: (A) retirement uses the same owner-local durable receipt principle as merge, with no dedicated retire-receipt table; (A) Failed is terminal, with recoverable work remaining in NeedsReconciliation and compensation required after Failed.

### 23.1 Operation state machine

Both `knowledge.merge_operation` and `knowledge.retire_operation` use the operation-state vocabulary: Proposed, Approved, Applying, NeedsReconciliation, Completed, Rejected, Cancelled, Failed. Their legal edges are operation-specific and enumerated in PHYSICAL_LIFECYCLE_STATE_MACHINES.md §12. Failed is terminal. There is no Failed→Applying retry edge.

- Proposed may be rejected or cancelled; Approved may be cancelled only before any consumer-side effect is committed.
- Applying may complete only after all required local producer effects and mandatory consumer dispositions are durably accounted for. A partial or uncertain outcome moves to NeedsReconciliation.
- NeedsReconciliation may resume to Applying after current versions, authorization, manifest/registry version and already-recorded receipts are revalidated. Resume reprocesses only missing or explicitly retryable effects.
- Failed is permitted only after a controlled reconciliation attempt establishes a terminally unrecoverable operation outcome and records the reason/evidence. It cannot conceal unknown or unaccounted partial effects. After Failed, correction is a separately authorized compensating operation with its own operation_id, provenance and history.
- Completed, Rejected, Cancelled and Failed are terminal. Completed merge is never undone by direct source restoration; completed retire is never silently reversed. A correction uses a new compensating operation.

### 23.2 Receipt and completion contract

The immutable impact manifest pins the mandatory consumer modules and reference-contract families plus the registry/contract version used. Every mandatory family must produce a durable owner-local receipt with one explicit disposition: Preserved, RetargetedInNewVersion, ReviewRequired, Invalidated or NotApplicableApproved. ReviewRequired is a technical disposition only when a separately tracked review obligation has an owner, status and auditable follow-up; it is not equivalent to successful retargeting. NotApplicableApproved requires an explicit policy/authority decision. Blocked, Failed, missing, stale or ambiguous receipts are nonterminal and keep the operation in NeedsReconciliation.

Receipts are written by the owning consumer module, never by Knowledge Core into consumer tables. The durable receipt uses the consumer's existing owner-local reconciliation/inbox/aggregate-history mechanisms; no dedicated retire receipt table and no new global receipt table are introduced. The consumer contract exposes a stable receipt identity, operation identity, consumer/reference-family identity, registry version, disposition, acknowledgement operation identity, resulting local aggregate version where applicable, recorded time and safe failure code. Exact physical storage fields are subject to field-level reconciliation; this decision does not silently add columns or tables.

For merge, `knowledge.merge_consumer_status` remains Knowledge Core orchestration metadata keyed by merge operation + consumer module + reference family. It summarizes the owner receipt and does not replace it or mutate consumer data. For retire, no analogous dedicated status table is introduced: Knowledge Core evaluates owner-local receipts through the consumer contracts against the pinned retire impact manifest. The operation cannot complete while any mandatory receipt is absent, nonterminal, stale or inconsistent.

Merge Completed requires: source redirect/resolution and source lifecycle transition committed atomically by Knowledge Core; each mandatory consumer family has a durable terminal receipt or a recorded owner-approved exception; all ReviewRequired obligations remain separately tracked; no unresolved consumer error or stale-version conflict remains.

Retire Completed requires: no active protection or independent blocking hold; mandatory consumer dispositions durably receipted; no unresolved reconciliation; and one Knowledge Core local transaction atomically setting entity Active→Retired, setting retired_at, completing retire_operation and appending transition/version/provenance plus any applicable producer-local outbox event. Until this transaction commits, the entity remains Active and operation-derived locked while Applying/NeedsReconciliation.

### 23.3 Idempotency, retries and cancellation

- Stable operation_id is the idempotency key. Same ID + same canonical payload returns the existing operation/result without duplicate transitions, versions, receipts or events. Same ID + different payload is rejected as an idempotency conflict.
- Each consumer acknowledgement has a stable acknowledgement operation identity. Duplicate delivery/replay returns the existing receipt and must not duplicate local effects.
- Consumer inbox marker and local effect/receipt commit atomically in that consumer's local transaction. Producer aggregate mutation, immutable transition/version and producer-local outbox insert commit atomically in the producer's local transaction.
- Delivery is at-least-once. No distributed transaction or exactly-once guarantee is claimed.
- A transient failure, timeout or uncertain commit is not Failed; it is NeedsReconciliation until the consumer outcome is queried/replayed safely. Retry uses pinned manifest/registry version and current owner versions; stale/changed inputs require explicit revalidation or a new operation rather than silent manifest drift.
- Cancellation is allowed only before any irreversible consumer effect. Once a consumer effect may have committed, cancellation is rejected and reconciliation must account for it. No blanket rollback across modules.
- If a completed operation is later found incorrect, use a separately authorized compensating operation; preserve original receipts, transitions and snapshots.

This section is a documentary contract. It adds no table and approves no unreviewed physical columns. Database-specific enforcement, event schemas/edges, runtime receipt storage, retries and tests remain unexecuted; ADR-009 remains Open and DDL/migrations remain prohibited.



## 24. LSM-XW-007 — media asset safety, rights and contextual availability (2026-12-18)

The former single media_asset lifecycle is decomposed into four orthogonal concerns. Candidate field names below are logical semantics, not approval to add physical columns without field-level reconciliation:

- `scan_status`: technical scan outcome for a specific immutable byte identity (checksum algorithm + checksum value) and scanner/policy version.
- `rights_status`: rights decision and its evidence/version, independent of scan outcome.
- `availability_state`: derived decision for a particular use context; it is not an independently writable lifecycle field and is not a global property of the asset.
- `lifecycle_state`: asset existence/operational lifecycle only: Active or Retired.

### 24.1 Independent scan dimension

Allowed scan statuses: Pending, Scanning, Passed, Failed, Error, Stale. Initial receipt creates Pending; a scan attempt enters Scanning; a conclusive clean result creates Passed; a conclusive unsafe/policy-violating result creates Failed; an inconclusive/technical failure creates Error; changed bytes or changed applicable scan policy invalidates the previous result as Stale. A new attempt may start from Pending, Error or Stale; Failed may be rescanned only as a new explicitly authorized assessment/version, never by overwriting the failed result. Scan results are immutable facts tied to exact checksum and scanner/policy version. A checksum change creates a new byte identity and requires a fresh scan. No scan result is inferred from missing scanner, timeout or unavailable service. Only current Passed can satisfy the safety gate; every other state fails closed.

### 24.2 Independent rights dimension

Allowed rights statuses: Unknown, PendingReview, Granted, Restricted, Denied, Revoked, Expired. Unknown→PendingReview; PendingReview→Granted/Restricted/Denied; Granted↔Restricted only through a new versioned, evidenced rights decision; Granted/Restricted→Revoked or Expired; Denied/Revoked/Expired are terminal for that decision version. Reconsideration creates a new rights decision/version with new evidence; it does not rewrite historical decisions. A current decision must identify its evidence/provenance, decision authority, applicable scope, validity interval where one exists, and policy/contract version. The decision is evaluated against the requested use context. Restricted is not a global yes/no: it allows only contexts meeting all recorded limitations. Missing, contradictory, expired or unverifiable evidence fails closed. Scanner outcome never grants or revokes rights.

### 24.3 Contextual derived availability

Availability is evaluated for a specific `use_context`, not globally. The context is supplied by the requesting workflow and resolved against an approved finite context/policy registry; it must at minimum distinguish intended use/purpose and any rights dimensions applicable to that asset (for example audience, territory, channel, transformation, and time window). These are evaluation inputs, not silently approved columns. No free-form context string may bypass policy evaluation.

Derived availability states:
- Available — current scan is Passed; asset lifecycle is Active; storage object is verified retrievable; current rights decision permits the exact context without additional restrictions; no blocking security, policy or takedown hold exists.
- Restricted — all hard gates pass and rights allow the exact context only subject to explicit enforceable conditions; the caller can satisfy and receives those conditions. It is not equivalent to unrestricted Available.
- Pending — a required scan, rights review, storage verification or policy decision is incomplete or indeterminate.
- Unavailable — a hard gate denies the requested context: scan Failed/Stale/Error, rights Denied/Revoked/Expired or scope mismatch, asset Retired, object missing/corrupt, or blocking hold.

Precedence is fail-closed: any hard deny/hold → Unavailable; otherwise any unresolved required input → Pending; otherwise conditional rights → Restricted; otherwise → Available. A hard deny takes precedence over a pending input. Availability is a derived decision result with evaluated-at time, context/policy version and source-version references; it must be recomputed when any dependency changes. It must not be cached or reused across materially different contexts. Cache keys, if later used, include asset byte identity, scan result/policy version, rights decision/version, lifecycle version, storage verification version, use-context fingerprint and policy version. Cache invalidation is required on every dependency change.

### 24.4 Lifecycle and reference interaction

media_asset lifecycle is Active or Retired only. Retire is terminal for that asset identity; re-ingest creates a new asset identity/version rather than reactivating a retired object. Quarantine is an ingestion/storage handling condition, not a rights state or asset lifecycle state; an asset with Pending scan is unavailable for use. Rejected/Revoked are not media_asset lifecycle states.

content_asset_reference remains a revision-scoped binding with Pending, Active, Invalidated, Removed. Activation is evaluated for the reference's actual usage_role and requesting/publication context; asset-level eligibility alone does not prove the particular reference is allowed. An Active reference becoming unavailable does not rewrite frozen content history: serving/rendering/publication must re-evaluate availability and fail closed; affected projections are invalidated/rebuilt by their owners. A reference may be explicitly invalidated through Content Management workflow with provenance. Removed remains terminal/history-preserving.

### 24.5 Revocation, changed bytes and incident handling

Revoking rights immediately makes every context relying on the revoked decision Unavailable; it does not wait for a rescan. A newly identified security threat invalidates availability immediately and marks the applicable scan result Failed/Stale according to whether the exact bytes were conclusively unsafe or the prior assessment no longer applies. Changed bytes always create a new checksum-bound scan assessment; previous scan history remains. Rights and scan histories are not deleted. Asset storage failure/missing object is Unavailable regardless of scan/rights. Reinstatement after a terminal rights decision requires a new decision/version with evidence; a new scan assessment likewise receives a new immutable assessment identity.

### 24.6 Physical-model boundary

The current candidate row `media_asset(id, checksum_algorithm, checksum_value, media_kind, rights_state, source_ref, scan_state, storage_ref, lifecycle_state)` is semantically superseded: `rights_state` and `scan_state` are normalized to the logical dimensions above; `lifecycle_state` is constrained to Active/Retired; contextual `availability_state` is derived and is not persisted as a single global field. This design does not approve new tables, columns, context registry schema or scan/rights evidence table shapes. Existing source_ref/provenance and owner-local version/transition records must be reconciled before physical field materialization. No DDL/migrations are authorized. Future tests CT-CONT-03 and CT-CONT-04 are specified in lifecycle matrix; none executed.

## 25. P-01 owner-approved contracts — LSM-XW-008..010 (2026-12-18)

**Normative precedence:** for LSM-XW-008..010, this owner-approved addendum supersedes any conflicting earlier candidate lifecycle/semantic wording in this document and its crosswalks. Historical text is not an alternate active contract.

Design-only; 104-table inventory unchanged; no new tables/columns or DDL approved.

**Content (XW-008).** content_item lifecycle is Draft/Active/Retired; Retired is terminal and blocks new edits/revisions/publication authorization. content_revision alone owns Draft/Validated/Frozen/Superseded/Withdrawn. Frozen is immutable, cannot be thawed/reopened; corrections create a new revision ID. One active working line per content+locale; stale concurrent edits fail version guard; no branch/merge model. Freeze commits an immutable token bound to exact revision ID/version, checksum, locale and required reference manifest. Editorial, AI and Import pin the exact token. Publication binds exact Frozen revision and editorial decision; Editorial Workflow alone owns publish/unpublish/retract. Retiring an item does not fabricate an editorial decision or silently rewrite existing publication; projections fail closed on ineligibility.

**Science (XW-009).** Lifecycle, epistemic assessment, evidence quality, consensus/support and editorial publication are independent dimensions. Argument states Draft/Complete/Superseded/Withdrawn; Complete requires at least one Premise and one Conclusion and means structural completeness only. Evidence states Draft/Validated/Superseded/Withdrawn; Validated means structural/provenance checks, not truth. Evidence assessment is separate, immutable, method-pinned, versioned and Evidence-scoped. Evidence–Claim association is independent/versioned (Proposed/Active/Challenged/Superseded/Withdrawn), pins both eligible endpoint versions and has no implicit cascade. Source Profile Verified means identity/provenance only, not reliability; use restrictions are separate scoped policy decisions; no trust score. K-04 XOR remains scientific_profile_slot; K-07 identity remains Knowledge Core-owned. Corrections append versions/facts.

**Graph (XW-010).** Fixed eight-group baseline. Add/remove/rename/redefine requires explicit owner decision and new taxonomy version. Graph is sole taxonomy owner/executor; Administration & Audit can only initiate delegated governance. relation_group/relation_type use Draft/Active/Deprecated/Retired. New relations require Active group/type. Semantic changes create immutable type versions; existing relations pin exact type/group version. Deprecated/Retired blocks new use but does not rewrite, invalidate or mass-transition existing relations. Migration is a separately authorized, audited relation revision with endpoint validation and rationale.

All consumers pin exact snapshots; owner-local at-least-once/idempotent event processing remains. No distributed transaction/exactly-once claim. LDM-OPEN-011 remains Deferred. Exact snapshot/lineage, association/assessment and taxonomy-version field mapping remains open; no DDL/migrations.



## 26. P-02 owner-approved Editorial Workflow contracts — LSM-XW-011..013 (2026-12-18)

**Normative precedence.** This owner-approved addendum is authoritative for Editorial Workflow submission, appeal and publication semantics. It supersedes conflicting candidate transition wording in §3.6 and earlier crosswalk descriptions. The existing editorial aggregate inventory is retained; this addendum does not approve a new table or column.

### 26.1 Submission lifecycle and canonical codes (LSM-XW-011)

Canonical machine codes remain: Draft, Submitted, InTriage, InReview, ChangesRequested, Resubmitted, Approved, Scheduled, Published, Corrected, Retracted, Rejected, Withdrawn, Unpublished. Human display labels are separate presentation strings; e.g. InTriage displays “In Triage”, InReview displays “In Review”. Display labels are not persisted state codes and may be localized without changing the contract.

Allowed transitions: create → Draft; submit Draft→Submitted; triage Submitted/Resubmitted→InTriage; start_review InTriage→InReview; request_changes InTriage/InReview→ChangesRequested; resubmit ChangesRequested→Resubmitted; approve InReview→Approved; reject InTriage/InReview→Rejected; schedule Approved→Scheduled; publish Approved/Scheduled→Published; correct Published→Corrected; publish_corrected Corrected→Published with a new immutable publication snapshot/event; retract Published/Corrected/Unpublished→Retracted; unpublish Published/Corrected→Unpublished; republish Unpublished→Published only through a new explicit authorized publication action and new publication event/snapshot; withdraw Draft/Submitted/InTriage/ChangesRequested/Approved/Scheduled→Withdrawn where policy permits. No unlisted edge is legal. Rejected, Withdrawn and Retracted are terminal; Unpublished is nonterminal only for the explicit republish path.

Return-to-author from triage or review uses ChangesRequested, requires reason/instructions and preserves the current submission/cycle history. Resubmission reuses the same submission identity but starts a new review cycle, pins a new exact frozen revision/snapshot and invalidates all stale review/decision eligibility for the prior cycle. A single active working line per content+locale remains a Content contract; Editorial never thaws a Frozen revision. Stale submitted snapshot or revision is rejected.

Assignment retains Proposed/Active/Completed/Revoked/ConflictBlocked. Reassignment creates a new assignment identity; revoked/completed/conflict-blocked assignments are not reopened. Reviewer eligibility and COI are checked before any restricted material access and again before a decision; conflicts block access unless a separately authorized, reasoned and audited exception applies. Reviewer cannot publish. Review confidentiality follows the selected review policy, which remains open and is not selected here.

### 26.2 Appeal lifecycle and outcomes (LSM-XW-012)

Appeal states remain Submitted, AdmissibilityReview, AcceptedForReview, RejectedAsInadmissible, Decided, Withdrawn. Legal edges: create/submit→Submitted; triage→AdmissibilityReview; admit→AcceptedForReview; reject_inadmissible Submitted/AdmissibilityReview→RejectedAsInadmissible; decide AcceptedForReview→Decided; withdraw Submitted/AdmissibilityReview→Withdrawn. RejectedAsInadmissible, Decided and Withdrawn are terminal. One appeal is permitted for a specific immutable editorial decision version; a later distinct decision may be appealed separately. A terminal appeal is never reopened or overwritten.

Every Decided appeal records exactly one immutable outcome: Uphold, ReopenReview or Remand, together with decision actor, rationale, time, pinned original decision version and grounds/evidence snapshot. Uphold leaves the original decision unchanged. ReopenReview creates a new review cycle with fresh assignments and applicable COI/eligibility checks. Remand returns the case to an authorized editor for a fresh reasoned decision; it does not itself reopen reviewer access unless the editor separately starts a review cycle. Neither outcome directly publishes, unpublishes or alters the original decision. Appeal review is independent of the original decision-maker where practicable; any exception is explicit and audited.

The outcome is a required decision attribute of the existing appeal decision record/contract. No separate appeal_outcome table or speculative column is approved; exact field-level representation is deferred to reconciliation.

### 26.3 Publication attempts, republish and emergency unpublish (LSM-XW-013)

Each publication_schedule aggregate represents one immutable execution attempt identity. A retry after Failed creates a new publication_schedule attempt identity linked through operation/correlation context to the failed attempt; it never reopens or overwrites the Failed attempt. States remain Draft, Scheduled, Cancelled, Executed, Failed. Failed and Cancelled are terminal for that attempt. Execution revalidates authorization, approved decision, exact Frozen revision/snapshot, target eligibility, current rights/visibility policy and idempotency. Failed execution emits no publication event and exposes no content.

Republish is a new explicit authorized action from submission Unpublished to Published, bound to a new publication_event and exact eligible snapshot. It does not reactivate or rewrite the prior publication event. It is forbidden for Retracted submissions and requires current policy/eligibility checks. Ordinary unpublish and emergency unpublish both fail closed for public visibility; historical publication events remain append-only.

Emergency unpublish is a distinct privileged operation using the existing Editorial owner boundary and dedicated capability (exact permission key remains ADR-010). It immediately requests/commits canonical visibility suppression and emits the visibility-change event with reason, actor, timestamp, operation identity and durable audit evidence. A mandatory post-incident editorial review obligation must be recorded and resolved by a separate reasoned outcome; it does not automatically restore publication. System administrators may perform technical service isolation only, not acquire editorial authority by implication. If canonical suppression cannot be confirmed, public serving must fail closed at the relevant authorization/projection boundary; the exact synchronous event/cache contract remains EVT-OPEN-006.

### 26.4 Ownership, snapshots and physical boundary

Editorial Workflow owns submission, review, assignment, appeal, decision, schedule attempt, publication event and publication notice. Content Management owns content item/revision and freeze token. Each review/decision/publication pins the exact immutable submission snapshot and content revision token; no “latest” substitution is permitted. Public, Search, Graph and Learning consume committed owner events and rebuild/invalidate their own projections; they do not write Editorial records. Event delivery remains owner-local outbox/inbox, at-least-once and idempotent; this addendum does not approve new event schemas or exactly-once delivery.

No new table, physical column, global attempt registry, appeal registry, history store or cross-module FK is approved. Candidate outcome, attempt-linkage and emergency-review metadata must be mapped to existing owner-local records through field-level reconciliation before physical materialization. The 104-table candidate inventory is unchanged. Design-only; no DDL, SQL, migration or runtime test was performed.

## 27. P-03 Import & Data Quality — owner-approved lifecycle and reconciliation contract

Owner accepted all five P-03 decisions (2026-12-18), options A throughout. This is a design-level contract only; it does not add physical structures or authorize DDL.

- Stable operation identity and resume: retry resumes the existing import_job; import_job_id and operation_id remain unchanged. Resume starts from the last durably confirmed checkpoint. An owner operation with a confirmed receipt is never replayed. Only an unconfirmed command may be retried, and only with its original stable idempotency key and unchanged command payload/target/snapshot.
- Cancellation/rejection boundary: Cancelled and Rejected are reachable only before the first transition into Applying. Once Applying has begun, cancellation/rejection is forbidden. An operator stop request halts dispatch of additional commands at the orchestration boundary and moves/keeps the job in NeedsReconciliation; already dispatched commands must be resolved by receipts. No global rollback is implied. Any compensation is a separate owner-authorized domain operation, never an importer-side delete/reversal.
- Owner-local durable receipts: each owning module records its own durable command outcome in its own persistence boundary (for example, its operation history/inbox/aggregate history); Import & Data Quality does not write to owner tables and no central receipt registry/table is introduced. Receipt dispositions are Applied, Skipped, Rejected, Conflict, NeedsReview, or NotApplicableApproved. A receipt is tied to the stable operation/idempotency key, owner command/aggregate, exact target and relevant version/snapshot, and outcome evidence. Import stores only the reconciliation summary/result needed to account for each dispatched command.
- Staging recovery: a staging record with uncertain outcome remains ReconciliationRequired. A matching Applied receipt resolves it to Applied; a matching final Skipped disposition resolves it to Skipped. If the owner confirms that no effect occurred and the command remains eligible, retry the same command with the same idempotency key; do not create a new key or reset the record to an earlier validation state. Unknown/missing/conflicting receipts keep it ReconciliationRequired. Rejected, Conflict and NeedsReview require explicit owner/operator resolution and evidence before a final record disposition is assigned. Historical receipts/results are append-only.
- Reported completion gate: Reported is allowed only when every staging record has a final accounted disposition, every dispatched owner command has a matching durable owner receipt or an explicitly approved not-applicable disposition, no unresolved ReconciliationRequired record or open conflict remains, the package/manifest fingerprint and approval snapshot match, and the immutable report snapshot contains applied/skipped/failed/conflicted totals, warnings, mappings and provenance. Skipped and Failed may be final outcomes if explicitly accounted and reflected in the report; they do not imply silent success.

No new table, column, event schema, global registry or cross-module FK is approved. Exact receipt evidence mapping to existing owner-local fields remains part of field-level reconciliation. Future CT-ING tests are specified in the crosswalk and have not been executed.

## P-04 — Search, Learning, AI, Public and Administration lifecycle contracts

Owner decision: all five P-04 recommendations A accepted. These are design-level contracts; they do not authorize new physical structures or imply runtime verification.

- Search: an indexing job in CompletedWithErrors resumes the same logical job and pinned source/config/visibility/ACL watermarks. Only unconfirmed work is retried; confirmed indexed/deindexed effects are not replayed. A stale or out-of-order result cannot replace a newer version. Search configuration versions are immutable after activation; rollback is a new validated version activation, never reopening a Superseded version.
- Learning: a learning_path version is the availability boundary for all its steps. Suspended or Retired path versions are unavailable as a whole; no automatic state transition is applied to learning_step rows. Retiring a Suspended path is allowed. Explicit path reinstatement/republication is required before steps can be served again. Learner progress/events remain historically bound and are not erased or rewritten by path lifecycle changes; privacy/retention remains gated by LDM-OPEN-011.
- AI: ai_job transitions are enumerated in the lifecycle contract. Provider and tool invocation outcomes are tracked independently from the parent job; tool outcomes use the existing ai_tool_invocation owner record, while provider-call evidence remains owner-local pending field-level mapping. Outcome classes are Pending, Succeeded, FailedRetryable, FailedTerminal, Cancelled and Unknown/NeedsReconciliation. Retries target only confirmed no-effect or retryable invocations and reuse the same idempotency key. An in-flight cancel request is not proof of no side effect; job cancellation is terminal only after confirmed cancellation/no effect. Unknown invocation outcomes require reconciliation. No retry may duplicate a confirmed side effect. Provider/data-class allowlists, permission-filtered context, separate tool authorization, human decision and prohibition on canonical writes remain mandatory.
- Public: each projection/sitemap rebuild is a new logical build attempt/version. Stale, Invalidated and Failed projections are not served; a new build is enqueued from the current canonical source and visibility watermark. Redirected and Rejected route aliases are terminal. Disabled routes may return to Active only after fresh route-uniqueness, redirect-loop, target-publication and visibility checks. No stale route or projection may bypass visibility.
- Administration: governance execution is delegated to the owning module and is confirmed only by that module's durable receipt. A matching applied receipt completes the request; confirmed no-effect may be retried with the same idempotency key; unknown/mismatched outcomes remain NeedsReconciliation. Rejected is terminal; terminal owner failure is not silently retried. audit_event remains append-only.

No new tables, columns, global receipt registry, cross-module FK, event schema or direct cross-module write is approved. Physical mapping of invocation outcomes, build attempts and receipts remains subject to field-level reconciliation.

## 28. P-05 — cross-cutting lifecycle contracts

Owner accepted all six recommended P-05 decisions A on 2026-12-18. This section establishes design rules only; it does not approve new tables, columns, event schemas, permissions or runtime behavior.

### 28.1 Common transition envelope and deterministic field applicability (LSM-XW-020)
- Every transition record identifies its owner-local aggregate (aggregate_kind, stable aggregate_ref), transition code, actor kind/ref, occurrence/recording timestamps and resulting aggregate version or the approved immutable-fact identity/revision.
- operation_id is required for commands with side effects, retries, multi-step work or reconciliation. It is the stable idempotency identity; same identity plus same canonical payload returns the existing outcome, while changed payload is an idempotency conflict.
- correlation_id is required when a transition participates in a multi-step workflow or cross-module orchestration. causation_id is required when the transition is derived from a specific command/event/transition; it is absent only when there is no causal predecessor.
- reason_code/text, decision_ref, and context_snapshot_ref are conditional by transition class. The authoritative transition registry must declare each as Required, Optional or NotApplicable for every transition code; terminal, privileged, exception, merge/retire/revoke/retract transitions require an explicit reason; formal adjudication requires decision_ref; snapshot-bound decisions require exact snapshot reference.
- Event applicability is independently declared for each transition code as Required, Conditional or None. No event is inferred merely because a transition exists.
- No null/default placeholder may conceal a missing required value. Conditional NotApplicable values are omitted, not fabricated.

### 28.2 Authorization boundary (LSM-XW-021)
- Every protected command is authorized server-side at the owning module boundary against action, capability, principal, exact resource, resource lifecycle/visibility, assignment validity and scope.
- Default is deny; any applicable deny overrides allow; all mandatory constraints must pass. Cached effective permissions are advisory and cannot override revocation, expiry, policy retirement or current resource-state checks.
- Self-grant, self-escalation and self-approval are prohibited. Separation of Duties and Conflict of Interest are explicit guards for sensitive workflows; the requester/beneficiary cannot approve their own privileged outcome.
- Emergency access is a distinct, time-bounded, reasoned and audited grant requiring step-up authentication and post-use review. Technical administration does not imply domain authority.
- Exact action-to-capability-to-role/scope assignments, delegation and identity-provider/MFA policy remain subject to ADR-010. Candidate capability labels are not production permissions.

### 28.3 Typed inter-module references (LSM-XW-022)
- Every reference field must resolve through its field-specific allowlist: permitted target_kind(s), owning module/resolver, exact identity/version or snapshot semantics, and lifecycle, visibility and authorization guards.
- Resolver validation is performed by the target owner. Unknown kind, wrong subtype, unresolved or stale target, ambiguous identity, unavailable resolver or insufficient permission fails closed.
- Historical references retain requested identity and event-time snapshot. Canonical resolution may be returned separately; consumer storage is never silently rewritten. Current mutable references change only through the owning module command with new version/provenance.
- Candidate registry rows do not become approved allowlists by inclusion in this common contract. TR-OPEN-001..008 owner policy decisions were accepted in P-06 §30; owner resolver implementation and contract-test evidence remain open.

### 28.4 Event and consumer-edge contract (LSM-XW-023)
- Event production is opt-in and declared per transition/event/producer/consumer edge. Each edge states whether delivery is synchronous or asynchronous, the purpose, minimum payload, schema version and consumer-side validation.
- A transition without an approved event edge emits no domain event. A consumer is not entitled to subscribe merely because an event is technically available.
- Event payloads carry stable identity and only the minimum data needed; consumers re-resolve current authorization and visibility at their enforcement boundary.
- Existing producer-local outbox and consumer-local inbox/effect atomicity, at-least-once delivery and idempotent replay remain design constraints where an approved async edge exists. No exactly-once or distributed transaction guarantee is implied.
- Exact names, schemas, edges, ordering, replay, retries, poison handling, durable audit failure and synchronous invalidation remain under EVT-OPEN-001..008 and infrastructure review.

### 28.5 Version and provenance ownership (LSM-XW-024)
- Each mutable aggregate has one owning module responsible for monotonic aggregate_version and expected-version concurrency checks. A committed state transition records aggregate_version_after.
- Immutable facts use their stable fact ID and approved revision/snapshot identity; do not invent a mutable aggregate version for an immutable fact.
- Child records pin the exact parent version/snapshot when their meaning depends on it. Historical snapshots are immutable; latest substitution is forbidden for historical decisions.
- Derived projections own a generation/build identity and source watermark; a projection is current only when its source and visibility watermarks match the authoritative source.
- Event schema version, aggregate version, fact revision and source snapshot version are distinct dimensions and must not be conflated. Per-aggregate field mapping and increment rules remain subject to P-06 reconciliation.

### 28.6 Privacy, retention and legal hold boundary (LSM-XW-025)
- No retention duration, erasure deadline, anonymization rule, legal-hold rule or exception is inferred or introduced by this contract. LDM-OPEN-011 remains a blocking privacy/legal gate.
- Operational expiry (for example, quarantine or temporary workflow expiry) is distinct from personal-data retention and legal deletion.
- Events, audit records, transition contexts and snapshots must minimize personal data and exclude secrets. Append-only integrity does not itself authorize indefinite personal-data retention.
- Any future erasure/retention exception must be explicitly grounded in approved privacy/legal policy and mapped to affected aggregates, projections, backups and audit records.

No new physical structure, event schema, cross-module FK or direct cross-module write is approved. These rules require field-level mapping and future contract tests; they do not constitute physical-model acceptance.

## 29. P-06 — final static reconciliation checkpoint (2026-12-18)

Static reconciliation against the current source documents confirms:
- Base inventory: 90/90 table IDs in PDM and ER Registry (87 domain-owned + 3 ops-owned); 14/14 corrective structures in PDM, ER Registry and lifecycle/provenance reconciliation; total **104/104** unique candidate schema.table IDs.
- Seven stale base key/reference summaries in ER Registry were synchronized to the authoritative PDM inventory: iam.role, iam.permission, iam.role_permission, iam.access_grant, iam.access_policy, iam.policy_assignment and content.media_asset. The 14 corrective field lists match exactly.
- Catalog mapping: **101/101** Entity Catalog IDs appear in the physical dictionary mapping.
- Aggregate coverage: **50/50** aggregate kinds match across the twelve PDM owner-local allowlists, lifecycle state machines, aggregate crosswalk and future aggregate test suites.
- The lifecycle matrix contains **296 transition edges** across 50 aggregate kinds. Five code-normalization ambiguities remain: media_asset create/ingest; import_job partial/uncertain apply; ai_suggestion accept/reject; governance_request approve/reject; staging_record confirmed owner receipt vs confirmed no-effect. These are not silently assigned final transition codes.
- Typed references: 31 field-specific candidate entries are present; the eight TR-OPEN decisions remain separate owner gates. Event inventory: 31 candidate events and 141 candidate producer/consumer assignments; the eight EVT-OPEN decisions remain open and candidate edges are not approved production contracts.
- Per-transition field applicability still requires the final normalized transition-code registry and explicit Required/Optional/NotApplicable profiles. No physical fields or tables are added by this checkpoint.

The P-05 event rule is normative: outbox insertion is conditional on an explicitly approved event edge. No event is inferred from every lifecycle transition. ADR-009, ADR-005, ADR-010, EVT-OPEN-001..008 and LDM-OPEN-011 remain independent gates. TR-OPEN-001..008 owner decisions are accepted at design level; resolver implementation and evidence remain open. This is static design reconciliation only; no Mermaid renderer, DDL, database catalog, runtime or executable contract tests were run. Overall physical audit remains NOT PASSED and the model remains Draft.

## 30. P-06 owner decisions — normalized lifecycle codes and typed-reference allowlists

This section supersedes the pre-decision static checkpoint in §29. Owner accepted all 13 recommended P-06 decisions A on 2026-12-18. The five transition-code ambiguities are split into stable aggregate-scoped commands and documented with exact semantic edges and per-code Required/Optional/NotApplicable profiles in PHYSICAL_LIFECYCLE_STATE_MACHINES.md §20. The normalized registry contains 306 codes across 50 aggregate kinds (the prior 296-edge baseline plus ten explicit command splits/additions).

Typed-reference decisions: citation targets are exactly knowledge_entity, content_revision, relation_version and publication_event; Submission and Publication allowlists remain separate and finite; only learning_path is directly publishable; service_principal is disallowed pending IAM-owned identity registry; AI suggestions retain the finite nine-kind allowlist and require owner commands; audit subjects are restricted to the 50 registered aggregate kinds; Search/Public use the five finite source kinds and public projections expose only current published/visible state; system_process is a registered actor kind and tool results are opaque adapter-owned artifact refs keyed by tool/invocation/checksum. Arbitrary URL/path/artifact targets and unregistered service principals are excluded.

These decisions close the owner-decision portion of TR-OPEN-001..008 at design level. Resolver implementations, contract tests, event schemas/edges, ADR-005/009/010 and privacy/legal LDM-OPEN-011 remain independent gates. No physical table/column/FK/event schema is added; no SQL/DDL/migrations are authorized.

## 31. P-06 typed-reference consistency follow-up — 2026-12-18

The owner-approved target-kind policies in PHYSICAL_TYPED_REFERENCE_REGISTRY.md §11 are synchronized with PHYSICAL_ER_REGISTRY.md §4 and PHYSICAL_ENFORCEMENT_DESIGN.md §2. TR-OPEN-001..008 are no longer open owner decisions. The 31 owner resolver implementations, authorization/visibility enforcement and executable contract tests remain independent evidence gates. Service principals remain excluded pending IAM-owned identity registry. No physical structure or DDL is added.

## 32. ADR-005 decision package reference — 2026-12-18

The decision framework and candidate comparison for canonical content representation are maintained in [ADR-005-CANONICAL-CONTENT-REPRESENTATION.md](../architecture/ADR/ADR-005-CANONICAL-CONTENT-REPRESENTATION.md) 0.1.0. It is a proposal only. `content_body.payload` remains format-neutral; no option is selected, no serializer/round-trip evidence is claimed, and no physical payload type or DDL is authorized.
