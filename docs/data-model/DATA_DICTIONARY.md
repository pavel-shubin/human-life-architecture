# AZH — логический словарь данных

**Документ:** AZH-DATA-DICTIONARY  
**Версия:** 0.2.0  
**Дата:** 2026-12-17  
**Статус:** Updated logical dictionary — owner decisions incorporated — логический словарь, не физическая схема  
**Основание:** ENTITY_CATALOG.md 1.0.0; MODULE_CONTRACTS.md 1.0.1; LOGICAL_DATA_MODEL.md 0.2.0 (после внесения audit corrections).

## 1. Назначение

Словарь определяет смысл основных логических записей, обязательные атрибуты, ссылки, ограничения и владельцев. Он не задаёт SQL-типы, имена колонок, ORM-модели или отдельную таблицу на каждый объект. Обязательность атрибутов ниже относится к логическому контракту; техническое представление будет выбрано после завершения логического gate.

Общие правила:
- Все самостоятельные агрегаты имеют стабильный внутренний ID, владельца, lifecycle и audit/provenance согласно типу записи.
- Время создания/изменения и версия фиксируются там, где запись изменяема; immutable snapshots не перезаписываются.
- Межмодульная ссылка — typed stable ID, разрешаемый через контракт владельца; не подразумевает cross-module FK.
- Поля с пометкой «условно» обязательны при соответствующем сценарии.
- Секреты, бинарные файлы и provider credentials не хранятся как открытые значения в доменных записях.

## 2. Общие логические компоненты

| Компонент | Логические атрибуты | Правило |
|---|---|---|
| Stable Identity | id, kind/type, created_at | ID неизменяем, не зависит от title/slug, не переиспользуется |
| Version Reference | version_id/number, created_at, actor_id, change_reason, checksum/token (где применимо) | Frozen versions immutable |
| Actor Reference | actor_kind, actor_id | User, service principal или system actor; nullable только для явно анонимного/внешнего события по policy |
| Provenance | source_ref, method_ref, actor_ref, recorded_at, rationale/context | Владелец агрегата хранит собственную provenance |
| Lifecycle | state, state_changed_at, reason, supersedes/redirect_ref (если применимо) | Не смешивается с editorial/public visibility |
| Temporal Scope | valid_from, valid_to (optional), recorded_at | Valid time только при предметной применимости; recorded time сохраняется всегда |
| Visibility Reference | publication_state_ref, visibility_scope | Не является IAM grant; authoritative publication state принадлежит Editorial Workflow |
| Operation Context | operation_id, correlation_id, idempotency_key, outcome | Для orchestration/retry/reconciliation |

## 3. Словарь по 12 модулям

### 3.1 Identity & Access

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| User Account (I-01) | user_id, lifecycle_state, created_at | 1 — 0..N External Identity, Session, Credential Reference | Stable internal ID; email не является canonical identity |
| External Identity | identity_id, user_id, issuer, subject | N — 1 User | Unique (issuer, subject); один внешний subject не связывается с несколькими активными users |
| Session | session_id, user_id, issued_at, expires_at, status | N — 1 User | Revoked/expired session не авторизует запрос |
| Credential Reference | credential_ref_id, user_id, credential_kind, secret_reference | N — 1 User | Секрет вынесен в secure secret store |
| Role / Permission | role_id / permission_id, code, version/state | Role N — M Permission | Permission controlled vocabulary, owner IAM |
| Grant | grant_id, subject_ref, grant_target_kind, grant_target_id, scope_ref, granted_by, validity, status | Один subject; Role XOR Permission target | No self-grant; equivalent active grants deduplicated; deny precedence |
| Access Policy | policy_id, version, rules_ref, state | Evaluates applicable grants/requests | Effective authorization is computed; Grant не обязан иметь ровно одну Policy |
| Membership (optional) | membership_id, user_id, organization_ref, status | User 1 — 0..N Membership | Не включать без подтверждения organization/group domain |

### 3.2 Knowledge Core

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Knowledge Entity (K-01..K-09) | entity_id, node_type, lifecycle_state, created_at | One node type; 1 — 1..N Entity Versions | Nine types only; stable ID |
| Entity Version (P-01) | version_id, entity_id, version_number, snapshot/change_ref, actor, recorded_at | N — 1 Entity | Immutable version; exact representation Open |
| External Identifier (P-02) | external_id, entity_id, namespace/provider, identifier_value, verification_state | N — 1 Entity | Unique namespace/provider + value where provider guarantees uniqueness |
| Alias/Redirect (P-03) | alias_id, entity_id, namespace, value, locale, status | N — 1 Entity | Resolves to one canonical ID; no loops; route scope uniqueness |
| Duplicate Candidate (P-04) | candidate_id, entity_a, entity_b, detected_at, status, evidence | Exactly two distinct entities | Candidate != confirmed duplicate |
| Merge Operation (P-05) | operation_id, source_id, target_id, decision, actor, recorded_at | One source → one target baseline | Preserve aliases, references, provenance and history |
| Retire Operation (P-06) | operation_id, entity_id, reason, actor, recorded_at | Entity 1 — 0..N history | Retire doesn't erase identity |

### 3.3 Content Management

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Content Item (C-01) | content_id, content_kind, lifecycle_state, source_locale | 1 — 1..N Revision; 1 — 0..N Entity Binding; 1 — 0..N locale lineages | One canonical versioned content source |
| Content Revision (C-02) | revision_id, content_id, locale, revision_number, author, recorded_at, freeze_state, checksum | N — 1 Content Item/locale lineage | Immutable after freeze; publication pins exact revision |
| Canonical Body (C-03) | body_payload, body_format_version | Exactly 1 per revision | Format remains ADR-005 Open; deterministic render/round-trip |
| Content Element (C-04) | element_id/order, element_type, payload, parent_element_ref | 0..N per body | Stable order and valid nesting; exact element set Open |
| Entity Binding (C-05) | binding_id, content_id, entity_id, binding_role, context | Content Item 1 — 0..N | Explicit mapping; no implicit identity equivalence |
| Publication Hierarchy (C-06) | node_id, content_id, parent_node_ref, order, structural_kind | Parent 0..1; children 0..N | One node → one Content Item; no cycles; sibling order unique |
| Media Asset (C-07) | asset_id, checksum, media_kind, rights/source, scan_state, storage_ref, lifecycle | Reusable by 0..N revisions | Metadata owned by Content; binary bytes behind storage port |
| Localization (C-08) | locale, source_locale_ref, lineage_state | Content Item 1 — 0..N locales | One active lineage per (content, locale); own revision chain |
| Render Projection (C-09) | projection_id, revision_id, renderer_version, checksum, generated_at | Revision 1 — 0..N | Disposable/rebuildable; never canonical |

### 3.4 Epistemic & Scientific Apparatus

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Claim Profile (S-01) | profile_id, K-04 entity_ref, claim_scope, profile_version, state | K-04 1 — 0..1 under owner-confirmed subtype rule | No second Knowledge identity |
| Hypothesis Profile (S-02) | profile_id, K-04 entity_ref, test_conditions, predictions, profile_version | K-04 1 — 0..1; mutually exclusive with Claim if approved | LDM-OPEN-001 requires owner decision |
| Argument Record (S-03) | argument_id, optional K-08 ref, argument_kind, state, version | K-08 1 — 0..1 primary Argument profile | Scientific record may exist without graph node |
| Evidence Record (S-04) | evidence_id, optional K-08 ref, evidence_kind, scope, provenance | K-08 1 — 0..1 primary Evidence profile | One assessable unit; composite components per LDM-OPEN-013 |
| Argument Component | component_id, argument_id, role, target_claim_ref, ordinal, rationale | Argument 1 — 1..N components | Complete argument has >=1 premise and >=1 conclusion; owner confirmation LDM-OPEN-003 |
| Evidence–Claim Association | association_id, evidence_ref, claim_ref, influence_kind, rationale, provenance, temporal_scope | Evidence ↔ Claim 0..N | supports/challenges/qualifies; owner confirmation LDM-OPEN-003 |
| Evidence Assessment (S-05) | assessment_id, evidence_id, method_version, assessor, assessed_at, result, rationale | Evidence 1 — 0..N | Immutable assessment; method version pinned |
| Source Profile (S-06) | profile_id, K-07 entity_ref, source_role, classification, assessment_refs | K-07 1 — 0..1 | Does not own Source identity |
| Citation (S-07) | citation_id, source_K07_ref, citing_target_kind/id, target_snapshot_ref, context | Exactly 1 source + 1 citing target | Multiple sources/targets use multiple Citation records |
| Source Locator (S-08) | locator_kind, locator_value, source_edition_ref (conditional) | Citation 1 — 0..N | Value object; page/range/section/time/anchor as applicable |
| Epistemic Assessment (S-09) | assessment_id, K-04 ref, method_version, assessor, recorded_at, result, rationale | K-04 1 — 0..N | Immutable result/history |
| Support/Consensus Assessment (S-10) | assessment_id, claim/scope ref, method_version, scope/sample, result | Scope 0..N | Separate from evidence quality and editorial state |
| Assessment Method (S-11) | method_id, version, criteria_ref, effective_state | Each assessment → exactly one method version | Domain-owned controlled vocabulary |

### 3.5 Graph & Relations

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Relation Type (G-01) | type_id/code, group_id, direction, allowed_source_types, allowed_target_types, self_loop_policy, version/state | Type 1 — 0..N Relations; each Type → exactly 1 Group | Graph owns type/group registry |
| Relation (G-02) | relation_id, source_entity_id, target_entity_id, type_id, state, created_by, recorded_at | Exactly 1 source + 1 target + 1 type | Endpoint type constraints; self-loop only if allowed |
| Rationale (G-03) | rationale_id, relation_version, author, recorded_at, rationale_content | Relation 1 — 0..N | Pinned to relation version |
| Relation Provenance (G-04) | provenance_id, relation_version, source_ref, method_ref, actor, recorded_at | Relation 1 — 0..N | Owned by Graph |
| Relation Group (G-05) | group_id/code, label, definition | Group 1 — 0..N Types | Exactly eight approved groups |
| Graph Projection (G-06) | projection_id, source_version, filter_spec, generated_at, status | Projection covers 0..N nodes/relations | Rebuildable |

### 3.6 Editorial Workflow

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Submission (E-01) | submission_id, target_kind/id, target_snapshot_ref, submitted_by, state, submitted_at | Exactly 1 typed target + exact snapshot; 1 — 0..N assignments/reviews/decisions | Target must expose snapshot contract |
| Assignment (E-02) | assignment_id, submission_id, reviewer_actor_ref, role_scope, assigned_at, state | Submission 1 — 0..N | COI before reviewer access |
| Review (E-03) | review_id, assignment_id, snapshot_ref, reviewer, rationale, outcome, recorded_at | Assignment 1 — 0..N | Review pinned to exact snapshot |
| COI Declaration (E-04) | declaration_id, submission_id, actor, conflict_state, rationale, recorded_at | Submission 1 — 0..N | Decision precedes reviewer access |
| Editorial Decision (E-05) | decision_id, submission_id, snapshot_ref, actor, outcome, rationale, recorded_at | Submission 1 — 0..N | One current terminal decision per workflow cycle |
| Publication Event (E-06) | event_id, target_ref, target_snapshot_ref, event_kind, actor, reason, occurred_at, visibility_state | Target 1 — 0..N events | Authoritative visibility; corrections/retractions preserve history |
| Appeal (E-07) | appeal_id, decision_id, appellant_actor, rationale, recorded_at, state | Decision 1 — 0..N | Independent review policy |
| Notice (E-08) | notice_id, publication_event_id, target_ref, content_ref, issued_at | Event 1 — 0..N | Current/historical target references |
| Schedule (E-09) | schedule_id, submission_id, target_snapshot_ref, planned_action, due_at, state | Submission 1 — 0..N | Cancellation/result audited |

### 3.7 Import & Data Quality

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Import Job (M-01) | job_id, initiator, profile, operation_id, state, timestamps | 1 — exactly 1 Manifest; 0..N quarantine/staging/preview/issues/reconciliation | Orchestration aggregate |
| Manifest (M-02) | manifest_id, job_id, package_version, declared_items, fingerprint | Job 1 — 1 Manifest | Immutable after validation |
| Quarantine Object (M-03) | object_id, job_id, checksum, size, media_type, scan_state, storage_ref | Job 1 — 0..N | Isolated before parse/apply |
| Staging Record (M-04) | staging_id, job_id, target_kind, normalized_payload_ref, state | Job 1 — 0..N | Temporary, validated before apply |
| Validation Result (M-05) | result_id, job_id, phase, target_ref, severity, outcome, details | Job 1 — 1..N | Each result belongs to job and optional staging target |
| Data Quality Issue (M-06) | issue_id, job_id, issue_kind, target_ref, severity, resolution_state | Job 1 — 0..N | No silent overwrite |
| Preview (M-07) | preview_id, job_id, fingerprint, staging_snapshot, generated_at | Job 1 — 0..N | Immutable; change invalidates approval |
| Apply Approval (M-08) | approval_id, preview_id, actor, decision, recorded_at | Preview 1 — 0..N | Apply only for exact preview version |
| Reconciliation Result (M-09) | result_id, job_id, operation_id, expected, actual, outcome | Job 1 — 0..N | Partial apply explicit |
| Import Report (M-10) | report_id, job_id, summary, metrics, generated_at | Job 1 — 1..N | Durable result references |

### 3.8 Search & Discovery

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Index Document (F-01) | doc_id, source_kind/id, source_version, visibility_ref, ACL metadata, indexed_at | One source version → 0..N projections | Disposable; access revalidated |
| Index Version (F-02) | index_version_id, schema_version, analyzer_config_ref, created_at | 1 — 0..N docs | Engine/analyzer Open |
| Indexing Job (F-03) | job_id, operation_id, source_change_refs, state, outcome | Job processes 1..N changes | Idempotent; out-of-order guarded |
| Ranking Configuration (F-04) | config_id, version, language_rules_ref, ranking_rules_ref | Versioned | One effective config per query |
| Sync State (F-05) | partition_ref, checkpoint, lag, error_state, updated_at | Per source/index partition | Partition key physical design Open |

### 3.9 Learning

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Learning Path (L-01) | path_id, title, purpose, audience, state, version | 1 — 1..N Steps | Curated path, no duplicated source content |
| Step (L-02) | step_id, path_id, ordinal, step_kind, target_ref, completion_rule | Path 1 — 1..N; target 0..1 | No cycles in prerequisites |
| Ordering/Prerequisite Rule (L-03) | rule_id, path_id, from_step, to_step, condition | Path 1 — 0..N | Directed acyclic prerequisites baseline |
| Current Progress (L-04) | progress_id, user_id, path_id, step_id, current_state, updated_at | Unique (user,path,step) | Private by default |
| Progress Event / Action Result (L-05) | event_id, progress_id, event_kind, outcome, occurred_at, context_ref | Progress 1 — 0..N | Append-only history; retention policy applies |
| Curatorial Binding (L-06) | binding_id, path_id, target_ref, role, context | Path 1 — 0..N | Explicit canonical reference |

### 3.10 AI Assistance

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| AI Job (A-01) | job_id, actor, scenario_version, provider_config_ref, purpose, status, timestamps | 1 — 0..N Tool Invocation/Suggestion | Allowed scenario/provider only |
| AI Scenario (A-02) | scenario_id, version, allowed_context, data_class_policy, state | Job → exactly 1 approved scenario version | Default deny outbound |
| Provider/Model Reference (A-03) | provider_ref, model_ref, config_version, secret_ref | Job → 0..1 when model invoked | No secrets in domain record |
| Tool Invocation (A-04) | invocation_id, job_id, tool_ref, permission_context, outcome, timestamps | Job 1 — 0..N | No direct DB/filesystem |
| Suggestion (A-05) | suggestion_id, job_id, payload_ref, context_refs, state, created_at | Job 1 — 0..N | Suggestion not canonical write |
| Validation Result (A-06) | validation_id, suggestion_id, policy/schema refs, outcome | Suggestion 1 — 0..N | Untrusted output validated |
| Human Decision (A-07) | decision_id, suggestion_id, actor, outcome, reason, recorded_at | Suggestion 1 — 0..N | Fresh auth before owner command |
| AI Provenance (A-08) | provenance_id, job_id, model/version, template_ref, retrieval_refs, policy_version, trace_id | Job 1 — exactly 1 | No autonomous publication |

### 3.11 Public Experience

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Public Read Model (U-01) | projection_id, target_ref, source_version, visibility_version, generated_at | Target 1 — 0..N projections | Public-only and rebuildable |
| Navigation Item (U-02) | nav_id, target_ref, parent_ref, ordinal, locale | Parent 0..1; children 0..N | Unique order within parent/scope |
| Sitemap Entry (U-03) | entry_id, canonical_route, target_ref, locale, generated_at | Route → one public target | Alias resolver; unique site/locale/path |
| Page Composition (U-04) | composition_id, ordered_projection_refs, generated_at | 1..N projections | No private target |

### 3.12 Administration & Audit / cross-cutting

| Запись | Обязательные логические атрибуты | Связи / кардинальности | Инварианты |
|---|---|---|---|
| Audit Event (P-08) | event_id, actor_kind/id, action, target_kind/id, occurred_at, outcome, reason, correlation_id, operation_id | Actor ref 0..1 where anonymous external event allowed; target typed ref | Append-oriented; access itself audited |
| Administrative Setting (O-01) | setting_id, key, value_ref, scope, version, changed_by, changed_at | Owner-specific validation port | Changes versioned/audited |
| Audit Access Request (O-04) | request_id, requester, scope, purpose, decision, decided_by, timestamps | 1 requester; 0..N decisions | Access to audit protected |
| Operational Health Record (O-05) | check_id, component_ref, check_kind, outcome, measured_at, metrics_ref | Infrastructure & Operations | Cross-cutting, not 13th domain module |

## 4. Relationship dictionary — обязательные кардинальности

| Связь | Cardinality | Обязательное ограничение |
|---|---|---|
| Entity → Entity Version | 1 : 1..N | Entity имеет хотя бы одну зарегистрированную version |
| Entity → Alias / External Identifier | 1 : 0..N | Namespace uniqueness; alias resolves to one target |
| Relation → Source/Target/Type | 1 : exactly 1 each | Endpoints canonical; type permits endpoint node types |
| Relation Type → Group | N : exactly 1 | Exactly eight approved groups |
| Content Item → Revision per locale | 1 : 1..N | One active lineage per locale |
| Revision → Canonical Body | 1 : exactly 1 | Frozen revision immutable |
| Content Item → Entity Binding | 1 : 0..N | Explicit binding only |
| Content Item → Publication Hierarchy Node | 1 : 0..N | Each hierarchy node maps to exactly one Content Item |
| K-04 → Claim/Hypothesis | 1 : 0..1 primary subtype | Exact exclusivity requires owner decision LDM-OPEN-001 |
| K-08 → Argument/Evidence | 1 : 0..1 primary subtype | XOR baseline |
| Argument → Components | 1 : 1..N | Complete argument has premise and conclusion |
| Evidence ↔ Claim | 0..N : 0..N | Explicit association with influence kind |
| Source → Citation | 1 : 0..N | Each Citation has exactly one Source K-07 |
| Citation → Citing Target | N : exactly 1 | Multiple targets → multiple Citation records |
| Submission → Target Snapshot | 1 : exactly 1 | Typed target and immutable snapshot |
| User → Current Progress | 1 : 0..N | Unique (user,path,step) |
| Current Progress → Progress Events | 1 : 0..N | Append-only |
| Import Job → Manifest | 1 : exactly 1 | Immutable after validation |
| Preview → Apply Approval | 1 : 0..N | Approval pins exact preview fingerprint |
| AI Job → AI Provenance | 1 : exactly 1 | Model/scenario/context/policy trace |

## 5. Controlled values and status dimensions

The following are separate dimensions; they must not be collapsed into one status field:
- Knowledge lifecycle (active/retired/merged).
- Editorial workflow state (submitted/review/decision cycle).
- Publication visibility (public/unpublished/withdrawn/retracted as applicable).
- IAM authorization (effective permission for actor/resource/action).
- Epistemic status (claim/hypothesis assessment, method-bound).
- Evidence assessment (quality/relevance/limitations).
- Support/consensus assessment.
- Import lifecycle (quarantine/validate/stage/preview/approve/apply/reconcile).
- AI suggestion state (proposed/validated/accepted/rejected/edited).
- Projection/index synchronization state.

Exact enum codes and localized labels are physical/contract design tasks; no enum codes are fixed here.

## 6. Открытые и отложенные решения

- LDM-OPEN-001: Resolved — owner confirmed 2026-12-17; Claim XOR Hypothesis.
- LDM-OPEN-003: Resolved — owner confirmed 2026-12-17; Argument Components and Evidence–Claim Association.
- LDM-OPEN-013: Resolved — owner confirmed 2026-12-17; one assessable Evidence unit with ordered components.
- Privacy/legal retention periods, legal bases and erasure exceptions — deferred policy gate; no periods invented.
- ADR-005 content representation, ADR-009 technology stack, ADR-010 identity provider/session/MFA details, ADR-011 search engine and ADR-013 numeric SLO/RPO/RTO remain Open as already accepted.


## 7. Подтверждённые научные структуры и атрибуты (2026-12-17)

Этот раздел является нормативным дополнением к предыдущим словарным записям. Владельцем подтверждены LDM-OPEN-001/003/013.

### 7.1 Claim/Hypothesis Profile (Scientific Apparatus; K-04 reference)

| Атрибут | Обязательность | Семантика / ограничение |
|---|---|---|
| profile_id | Required | Stable ID профиля |
| knowledge_entity_id | Required | Ровно одна K-04 из Knowledge Core |
| subtype | Required | Claim XOR Hypothesis; один профиль на K-04 |
| profile_version | Required | Монотонная версия; история классификации сохраняется |
| recorded_at | Required | Время регистрации версии |
| rationale/provenance | Required by applicable change | Обоснование и происхождение утверждения/классификации |

### 7.2 Argument Record и Argument Component

| Сущность / атрибут | Обязательность | Семантика / ограничение |
|---|---|---|
| Argument Record | Required | Научная запись Scientific Apparatus; может ссылаться на K-08 profile |
| component_id | Required | Stable identity компонента |
| argument_id | Required | Ровно один Argument Record |
| ordinal | Required | Порядок; уникален внутри Argument |
| role | Required | Premise или Conclusion |
| claim_profile_ref | Required | Ровно один K-04 Claim/Hypothesis profile |
| rationale | Required | Контекст роли компонента |
| provenance | Required | Источник/происхождение компонента |
| completeness | Required | draft/incomplete либо complete |
| complete invariant | Conditional | Для complete: минимум одна Premise и одна Conclusion |

### 7.3 Evidence Record, Evidence Component и Assessment

| Сущность / атрибут | Обязательность | Семантика / ограничение |
|---|---|---|
| Evidence Record | Required | Одна assessable unit; Scientific Apparatus |
| evidence_id | Required | Stable ID записи |
| knowledge_entity_ref | Optional | Если задана, ровно одна canonical K-08 |
| Evidence Component | Optional 0..N | Упорядоченная часть составного Evidence |
| component_id / ordinal | Required when component exists | Stable ID; ordinal уникален внутри Evidence |
| component_role | Required when component exists | Тип/роль части в контексте Evidence |
| component_provenance | Required when component exists | Независимая provenance компонента |
| source_locator | Optional | Typed locator на источник/издание/фрагмент |
| Evidence Assessment | Optional 0..N | Неизменяемая оценка с method/version, assessor, time, rationale |
| assessment_scope | Required | whole_evidence либо конкретный component_id |

### 7.4 Evidence–Claim Association

| Атрибут | Обязательность | Семантика / ограничение |
|---|---|---|
| association_id | Required | Stable ID |
| evidence_id | Required | Ровно одна Evidence Record |
| claim_profile_id | Required | Ровно один K-04 Claim/Hypothesis profile |
| influence_kind | Required | supports / challenges / qualifies |
| rationale | Required | Обоснование связи |
| provenance | Required | Источники/происхождение связи |
| recorded_at | Required | Время фиксации |
| valid_time_scope | Optional | Только при предметно заданном периоде применимости |
| association_version | Required | Изменения создают новую версию |

### 7.5 Ограничения целостности

- K-04 допускает максимум один профиль суммарно: Claim XOR Hypothesis.
- Complete Argument содержит не менее одной Premise и одной Conclusion; ordinal компонентов уникален в рамках Argument.
- Argument Component адресует ровно один K-04 profile.
- Evidence Component принадлежит ровно одному Evidence Record; ordinal уникален в пределах родительской записи.
- Evidence Assessment адресует либо Evidence целиком, либо ровно один принадлежащий ему component.
- Evidence–Claim Association адресует ровно одну Evidence Record и ровно один K-04 profile.
- Все изменения компонентов, association и assessments сохраняют version/provenance history.
- Эти структуры принадлежат Scientific Apparatus и не создают новые graph node types или relation groups.

## 8. Статус открытых решений

- LDM-OPEN-001 — Resolved (owner confirmed 2026-12-17).
- LDM-OPEN-003 — Resolved (owner confirmed 2026-12-17).
- LDM-OPEN-013 — Resolved (owner confirmed 2026-12-17).
- LDM-OPEN-011 privacy/legal retention policy — Deferred with mandatory gate; сроки и legal basis не выдумываются.
- ADR-005, ADR-009, ADR-010, ADR-011, ADR-013 остаются Open в рамках ранее принятых архитектурных решений.
