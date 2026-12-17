# AZH — логическая модель данных

**Документ:** AZH-LOGICAL-DATA-MODEL  
**Версия:** 0.3.0  
**Дата:** 2026-12-17  
**Статус:** Ready for owner acceptance — решения владельца LDM-OPEN-001/003/013 зафиксированы; документарный повторный аудит Passed  
**Основание:** ENTITY_CATALOG.md 1.0.0; DATA_MODEL_AUDIT.md 0.2.0; MODULE_CONTRACTS.md 1.0.1; DOMAIN_MODEL.md 1.0.0; REQUIREMENTS.md 1.0.0; принятые DEC-01..DEC-12.

## 1. Назначение и границы

Документ переводит каталог сущностей в логические агрегаты, связи, кардинальности, обязательность ссылок и границы владения. Это **логическая**, а не физическая модель.

Не фиксируются:
- SQL-таблицы, DDL, типы PostgreSQL и конкретные индексы;
- конкретный ORM, migration framework или окончательный технологический стек;
- API payloads и wire formats;
- окончательные численные SLO/RPO/RTO и retention periods;
- физическое размещение каждой value object или projection.

Слова «агрегат», «объект» и «связь» обозначают логическую ответственность и не означают обязательную отдельную таблицу.

## 2. Принципы логической модели

1. Один модуль — единственный владелец канонической записи, её инвариантов и lifecycle.
2. Межмодульные ссылки используют стабильные IDs и публичные query/command contracts. Прямые foreign keys и table access между bounded contexts не предполагаются.
3. Внутри одного модуля владелец обеспечивает referential integrity, cardinality, uniqueness и транзакционные инварианты.
4. Каноническая Knowledge Entity имеет ровно один из девяти утверждённых node types.
5. Scientific profiles не создают вторую canonical identity для K-04/K-07/K-08.
6. Relation type и relation group принадлежат Graph & Relations; каждая relation имеет один type и один canonical source/target.
7. ContentItem имеет один канонический версионируемый источник содержимого; revisions immutable after freeze; rendered HTML/search/public views производны.
8. Editorial publication decision, public visibility и IAM authorization — три разных понятия.
9. Provenance и lifecycle history принадлежат владельцу соответствующего aggregate; P-08 audit event централизованно принадлежит Administration & Audit.
10. Search, graph, public and rendered projections disposable/rebuildable and version-aware.
11. Multi-module workflows — orchestration с operation ID, idempotency, audit и reconciliation; distributed transaction не предполагается.
12. Не подтверждённые домены не вводятся без FR/NFR или отдельного решения владельца.

## 3. Модульные aggregate boundaries

### 3.1 Identity & Access

| Aggregate / record | Состав | Кардинальности и ограничения |
|---|---|---|
| User Account (I-01) | External identities, credential references, sessions, user preferences | User 1 — 0..N ExternalIdentity; User 1 — 0..N Session; User 1 — 0..N CredentialReference. External identity уникальна по (issuer, subject). |
| Role (I-03) | Role permissions and scope semantics | Role 1 — 1..N Permission references; Permission может входить в 0..N Roles. |
| Grant (I-05) | Subject, role/permission, resource scope, grantor, validity, revocation | Grant имеет ровно один subject и ровно один granted role или permission; scope может быть global или resource-bound; deny precedence. |
| Access Policy (I-10) | Effective permission rules, constraints, deny precedence | Policy versioned; один effective decision строится из применимых grants и policy constraints. |
| Membership (I-06, Open) | User-to-organization/group/workspace association | Не включать в обязательную модель до подтверждения организации/групп как продуктовой области. |

**Внутренние ограничения:** секреты не хранятся в открытом виде; credential reference не раскрывает секрет. Каждая защищённая команда повторно авторизуется сервером. Revoked session не может быть использована для последующих запросов.

### 3.2 Knowledge Core

**Aggregate root: Knowledge Entity (K-01..K-09).**

| Компонент / subordinate record | Кардинальность | Правило |
|---|---|---|
| Typed node profile | Для каждого Knowledge Entity ровно один node type; типы строго из K-01..K-09 | Один canonical identity не может одновременно принадлежать двум верхнеуровневым типам. Профильные детали могут быть отдельными extensions. |
| Entity Version (P-01) | Entity 1 — 1..N versions | Каждая версия принадлежит одной entity; версии immutable snapshots либо immutable change records (точная форма Open). |
| External Identifier (P-02) | Entity 1 — 0..N identifiers | Уникальность в пределах namespace/provider по подтверждённым правилам; один external identifier не должен однозначно разрешаться к двум активным entities. |
| Alias / Redirect (P-03) | Entity 1 — 0..N aliases; alias resolves to one canonical target | Alias/slug uniqueness в пределах route namespace; rename/merge не меняют stable ID. |
| Duplicate Candidate (P-04) | Candidate references exactly two distinct entities; entity may participate in 0..N candidates | Candidate не равен подтверждённому duplicate; автоматический merge запрещён. |
| Merge Operation (P-05) | Одна операция имеет 1 source entity и 1 target entity; entity может участвовать в 0..N historical operations | Source/target различны; операция сохраняет alias, references, provenance и decision. Multi-entity merge, если понадобится, моделируется как operation с несколькими source refs — Open. |
| Retire Operation (P-06) | Entity 0..N lifecycle operations; только одна актуальная active/retired state | Retire не уничтожает историческую identity и inbound reference history. |

**Node-specific scientific boundary:** K-04 — canonical node identity для Claim/Hypothesis; K-08 — canonical node identity для Argument/Evidence; K-07 — canonical Source identity. Scientific Apparatus расширяет их отдельными профилями, описанными ниже.

### 3.3 Content Management

**Aggregate root: Content Item (C-01).**

| Компонент / record | Кардинальность | Правило |
|---|---|---|
| Content Revision (C-02) | Content Item 1 — 1..N revisions | Revision принадлежит одному Content Item; после freeze неизменяема; публикация ссылается на конкретную revision. |
| Canonical Body (C-03) | Revision 1 — exactly 1 body | Каноническое содержимое; формат остаётся Open до ADR-005 comparison. |
| Content Structure (C-04) | Body 1 — 0..N typed elements | Порядок и вложенность детерминированы; типы блоков ограничены поддерживаемой схемой. |
| Entity Binding (C-05) | Content Item 1 — 0..N bindings; each binding → exactly 1 canonical entity | Связь Content Management → Knowledge Core по stable ID; один content item может ссылаться на несколько entities. |
| Publication Hierarchy (C-06) | Один structural node имеет 0..1 parent и 0..N children; sibling order unique within parent | Циклы запрещены; structural node не создаёт вторую Knowledge Entity identity. |
| Media Asset (C-07) | Revision/Body 0..N media refs; asset может использоваться несколькими revisions если права допускают | Checksum, source/rights and safe storage reference обязательны по policy. |
| Localization (C-08) | Content Item 1 — 0..N localized variants | Уникальность языка/locale в пределах одного content item; связь с source locale обязательна. |
| Render Projection (C-09) | Revision 1 — 0..N projections by renderer/version | Производная, пересоздаваемая; projection хранит source revision/version/checksum. |

**Content invariants:** один canonical body per revision; редактирование создаёт новую revision; frozen/published revision не изменяется. Export/import round-trip должен сохранять поддерживаемую структуру, ссылки, авторские маркеры и metadata.

### 3.4 Epistemic & Scientific Apparatus

Модуль владеет научными профилями и записями, но не canonical identity Knowledge Core.

| Record | Связь с Knowledge Core / другим record | Кардинальность и ограничение |
|---|---|---|
| Claim Profile (S-01) | References K-04 | K-04 1 — 0..1 Claim Profile; profile references exactly one canonical node. |
| Hypothesis Profile (S-02) | References K-04 | K-04 1 — 0..1 Hypothesis Profile. Claim/Hypothesis exclusivity or coexistence on one K-04 is a domain decision to validate; do not infer it from storage. |
| Argument Record (S-03) | Optional reference to K-08 | Record 0..1 canonical node link; K-08 may have 0..1 primary scientific Argument profile unless later requirement supports multiple profiles. |
| Evidence Record (S-04) | Optional reference to K-08 | Evidence may exist without a graph node; if represented as node, reference exactly one K-08. |
| Evidence Assessment (S-05) | Evidence 1 — 0..N assessments | Each assessment references exactly one Evidence record and one method version; immutable assessment result with assessor/time/rationale. |
| Source Profile (S-06) | References K-07 | K-07 1 — 0..1 scientific source profile; profile never owns bibliographic identity. |
| Citation (S-07) | References one canonical Source K-07 and one citing target (content revision or scientific record) | Citation has exactly one source; exactly one citing target; multiple citations may point to same source. Target polymorphism is logical only; concrete target types and constraints to be finalized. |
| Source Locator (S-08) | Embedded in Citation or source/evidence reference | Citation 1 — 0..N locators; locator is a value object, not independent identity. |
| Epistemic Assessment (S-09) | References one K-04 and one method/version | K-04 1 — 0..N assessments; assessments are time/version-aware. |
| Support/Consensus Assessment (S-10) | References a defined claim/scope and method | One scope may have 0..N assessments; never conflated with evidence quality or editorial status. |
| Assessment Method (S-11) | Reference data owned by Scientific Apparatus | Each assessment references exactly one method version; changes create new method version. Administration & Audit provides governance approval, not storage ownership. |

**Cross-module Source registration:** registerSource orchestration first resolves/registers K-07 through Knowledge Core, then creates S-06 in Scientific Apparatus. No direct write to Knowledge Core storage from Scientific Apparatus. Operation ID, idempotency and audit are mandatory.

**Open cardinalities:** one Evidence can support multiple Claims; one Claim may have multiple Arguments/Evidence; one Argument can contain multiple premises/conclusions. The exact n:m association records and argument-tree structure require domain review before physical modeling.

### 3.5 Graph & Relations

**Aggregate root: Relation (G-02).**

| Component / reference | Cardinality | Rule |
|---|---|---|
| Relation Type (G-01) | Each relation exactly 1 type; type may be used by 0..N relations | Type belongs to one of eight groups; endpoint node types and direction rules validated by Graph & Relations. |
| Relation Group (G-05) | Each relation type exactly 1 group; group has 0..N relation types | Exactly eight approved groups; Graph & Relations owns group taxonomy. |
| Source endpoint | Each relation exactly 1 canonical Knowledge Entity | Endpoint must resolve to active or historically valid canonical ID under relation policy. |
| Target endpoint | Each relation exactly 1 canonical Knowledge Entity | Same endpoint validation; self-loop allowed only if relation type permits. |
| Rationale (G-03) | Relation 1 — 0..N rationales | Rationale belongs to one relation/version; author and time preserved. |
| Relation Provenance (G-04) | Relation 1 — 0..N provenance components | Relation provenance is owned by Graph & Relations and references G-02. |
| Relation Version | Relation 1 — 1..N versions | Every material relation change creates a new version; history retained. |
| Graph Projection (G-06) | One projection covers 0..N nodes/relations | Projection is rebuildable and never authoritative. |

**Relation invariants:** one type per relation; one source and one target endpoint; endpoints exist; endpoint types satisfy relation type; group is derived from relation type and cannot contradict it. Any relation type/group change is versioned and governed. Administration & Audit may administer through a delegated port but cannot write to Graph storage.

### 3.6 Editorial Workflow

**Aggregate root: Submission (E-01).**

| Record | Cardinality | Rule |
|---|---|---|
| Assignment (E-02) | Submission 1 — 0..N assignments | Assignment has one reviewer/editor and role/scope; COI check precedes reviewer access. |
| Review (E-03) | Assignment 1 — 0..N reviews | Review references the exact submitted revision/snapshot; confidentiality enforced. |
| COI Declaration (E-04) | Submission 1 — 0..N declarations | Each declaration belongs to one participant/submission; conflict outcome is explicit. |
| Editorial Decision (E-05) | Submission 1 — 0..N decisions; one current terminal decision per workflow cycle | Decision references exact snapshot, actor, rationale and time. |
| Publication Event (E-06) | Target resource/revision 1 — 0..N events | Events record publish/unpublish/correction/retraction/withdrawal and authoritative public visibility state. |
| Appeal (E-07) | Decision 1 — 0..N appeals | Appeal references one decision and one appellant; review independence rules apply. |
| Notice (E-08) | Publication event 1 — 0..N notices | Notice links to current and historical public target as appropriate. |
| Schedule (E-09) | Submission/approved revision 1 — 0..N schedules | Schedule has one planned action; cancellation/result auditable. |

**Visibility and access:** Editorial Workflow owns publication decision/visibility state. Identity & Access owns resource authorization. Public Experience/Search/Graph consume visibility-filtered projections and must fail closed when visibility is missing or stale. Editorial status is not itself public visibility.

### 3.7 Import & Data Quality

**Aggregate root: Import Job (M-01).**

- Import Job 1 — exactly 1 Manifest (M-02).
- Import Job 1 — 0..N quarantined package objects (M-03), subject to archive/package policy.
- Import Job 1 — 0..N Staging Records (M-04); each staging record belongs to exactly one job.
- Import Job 1 — 1..N Validation Results (M-05) across validation phases; each result belongs to one job/staging item.
- Import Job 1 — 0..N Data Quality Issues (M-06).
- Import Job 1 — 0..N immutable Previews (M-07); each preview bound to package fingerprint and staging snapshot.
- Preview 1 — 0..N approvals (M-08) subject to authorization policy; apply requires a valid approval for the exact preview version.
- Import Job 1 — 0..N Reconciliation Results (M-09) and one or more report outputs (M-10).
- Apply operations reference durable operation ID and are idempotent. Changed package/staging invalidates prior approval. Partial apply requires reconciliation; silent success forbidden.

Import module never directly writes another module's owned records. It invokes owning-module commands through contracts and records orchestration outcomes.

### 3.8 Search & Discovery

Search owns disposable projections and indexing operations only.

- Index Document (F-01) references exactly one source entity/content revision and records source version + visibility/ACL metadata.
- Index Version (F-02) 1 — 0..N Index Documents; document stores the index schema/version.
- Indexing Job (F-03) processes 1..N source changes; each job has idempotent operation identity.
- Ranking Configuration (F-04) is versioned; each query uses one effective ranking configuration.
- Sync State (F-05) is maintained per source/index partition or projection stream; exact partition key is physical design Open.
- Search result visibility is revalidated against current access/publication policy; stale index metadata cannot grant access.
- Search engine and language analyzer remain Open until benchmark.

### 3.9 Learning

**Aggregate root: Learning Path (L-01).**

- Learning Path 1 — 1..N Steps (L-02); each step belongs to exactly one path.
- Ordering/Prerequisite Rules (L-03) belong to one path; cycles prohibited unless explicit learning semantics later allow them.
- Each step references 0..1 canonical content/entity target, resolved through public/owning contracts; no content duplication.
- User 1 — 0..N Progress records (L-04); each progress record references exactly one user, path and step.
- Candidate uniqueness: (user, path, step) identifies one current progress state; history/event model may be separate if required.
- Learning Action Result (L-05) 0..N per progress/step where supported.
- Curatorial Binding (L-06) connects one path to one canonical entity/content reference and role/context.

Progress is private by default and subject to retention/deletion policy.

### 3.10 AI Assistance

**Aggregate root: AI Job (A-01).**

- AI Job references exactly one approved scenario/profile version (A-02) and one provider/model configuration reference (A-03), if an external/local model is invoked.
- AI Job 1 — 0..N Tool Invocations (A-04).
- AI Job 1 — 0..N Suggestions (A-05).
- Suggestion 1 — 0..N Validation Results (A-06) and 0..N Human Decisions (A-07) as policy permits; each decision records one actor and outcome.
- AI Provenance (A-08) is attached to each job/suggestion and records model/version, template, retrieval context refs, policy, timestamp and trace ID.
- Context retrieval is permission-filtered; model has no direct DB/filesystem access.
- Accepting a suggestion invokes the owning module's command after fresh authorization. AI cannot publish, merge or grant permissions autonomously.

### 3.11 Public Experience

Public Experience owns projections, not authoritative domain records.

- Public Read Model (U-01) references one published canonical entity/content revision.
- Navigation Item (U-02) may have 0..1 parent and 0..N children; ordering unique within parent.
- Sitemap Entry (U-03) resolves to one canonical public route/target; aliases resolve through Knowledge Core identity contract.
- Public Page Composition (U-04) assembles 1..N public projections.
- All U records are rebuildable and filtered by authoritative E-06 visibility + IAM public policy.
- Direct URL, refresh, back/forward, alias/redirect and not-found behavior belong to Public Experience route contract.

### 3.12 Administration & Audit; Infrastructure & Operations

- Audit Event (P-08) is a canonical append-only record owned by Administration & Audit. It records actor, action, target, timestamp, outcome, reason and correlation/operation ID.
- Audit Event is not a substitute for domain history/provenance. Audit query access is itself audited.
- Administrative Setting (O-01) belongs to Administration & Audit; changes are versioned/audited and validated by setting owner/policy.
- Audit Access Request (O-04) belongs to Administration & Audit and is subject to IAM authorization.
- Domain reference data remain owned by their domain modules. Administration & Audit provides governance workflow/approval ports only.
- Operational health, metrics, structured logs, projection lag, backup/restore records (O-05) belong to Infrastructure & Operations as a cross-cutting technical responsibility, not a 13th domain module.

## 4. Сводные логические ER-диаграммы

Диаграммы показывают ключевые связи и не являются физической схемой. Связи через границы модулей — логические references по stable IDs и contracts; они не подразумевают межмодульные foreign keys.

### 4.1 Knowledge, relations, content and scientific apparatus

~~~mermaid
erDiagram
  KNOWLEDGE_ENTITY ||--|{ ENTITY_VERSION : versions
  KNOWLEDGE_ENTITY ||--o{ EXTERNAL_IDENTIFIER : identifies
  KNOWLEDGE_ENTITY ||--o{ ENTITY_ALIAS : resolves
  KNOWLEDGE_ENTITY ||--o{ RELATION : source_endpoint
  KNOWLEDGE_ENTITY ||--o{ RELATION : target_endpoint
  RELATION_TYPE ||--o{ RELATION : classifies
  RELATION_GROUP ||--o{ RELATION_TYPE : groups
  RELATION ||--o{ RELATION_RATIONALE : explains
  RELATION ||--o{ RELATION_PROVENANCE : provenance
  RELATION ||--|{ RELATION_VERSION : versions
  CONTENT_ITEM ||--|{ CONTENT_REVISION : revisions
  CONTENT_REVISION ||--|| CONTENT_BODY : contains
  CONTENT_BODY ||--o{ CONTENT_ELEMENT : structures
  CONTENT_ITEM ||--o{ CONTENT_ENTITY_BINDING : binds
  KNOWLEDGE_ENTITY ||--o{ CONTENT_ENTITY_BINDING : referenced
  CONTENT_REVISION ||--o{ RENDER_PROJECTION : renders
  KNOWLEDGE_ENTITY ||--o| CLAIM_PROFILE : profile
  KNOWLEDGE_ENTITY ||--o| HYPOTHESIS_PROFILE : profile
  KNOWLEDGE_ENTITY ||--o| ARGUMENT_PROFILE : profile
  KNOWLEDGE_ENTITY ||--o| SOURCE_PROFILE : profile
  KNOWLEDGE_ENTITY ||--o{ EPISTEMIC_ASSESSMENT : assessed
  KNOWLEDGE_ENTITY ||--o{ CITATION : canonical_source_K07
  CONTENT_REVISION ||--o{ CITATION : cited_in
  CITATION ||--o{ SOURCE_LOCATOR : locates
  
  EVIDENCE_RECORD ||--o{ EVIDENCE_ASSESSMENT : assessed
~~~

Примечания:
- KNOWLEDGE_ENTITY в диаграмме означает один из K-01..K-09; profile links ограничены допустимым node type.
- Связь Citation → Source ограничена canonical K-07; это reference, а не отдельная сущность Source.
- Evidence Record может не иметь связи с KNOWLEDGE_ENTITY; если оно представлено graph node, ссылка идёт на K-08.
- Claim/Hypothesis/Argument profiles не создают новых top-level node types.

### 4.2 Identity, editorial publication and public projections

~~~mermaid
erDiagram
  USER_ACCOUNT ||--o{ EXTERNAL_IDENTITY : links
  USER_ACCOUNT ||--o{ USER_SESSION : owns
  GRANT_SUBJECT ||--o{ ACCESS_GRANT : subject
  ROLE ||--o{ ACCESS_GRANT : granted_as
  PERMISSION ||--o{ ROLE_PERMISSION : included
  ROLE ||--o{ ROLE_PERMISSION : contains
  ACCESS_GRANT }o--|| ACCESS_POLICY : evaluated_by
  CONTENT_REVISION ||--o{ EDITORIAL_SUBMISSION : submitted
  EDITORIAL_SUBMISSION ||--o{ EDITORIAL_ASSIGNMENT : assigns
  EDITORIAL_ASSIGNMENT ||--o{ REVIEW : receives
  EDITORIAL_SUBMISSION ||--o{ EDITORIAL_DECISION : decides
  EDITORIAL_SUBMISSION ||--o{ PUBLICATION_EVENT : publishes
  EDITORIAL_DECISION ||--o{ APPEAL : appealed
  PUBLICATION_EVENT ||--o{ PUBLICATION_NOTICE : announces
  CONTENT_REVISION ||--o{ PUBLIC_READ_MODEL : projects
  PUBLIC_READ_MODEL ||--o{ SITEMAP_ENTRY : routes
  USER_ACCOUNT ||--o{ LEARNING_PROGRESS : progresses
  LEARNING_PATH ||--|{ LEARNING_STEP : contains
  LEARNING_STEP ||--o{ LEARNING_PROGRESS : tracks
~~~

Примечания:
- Editorial submission может ссылаться на иной допустимый canonical target, не только Content Revision; полиморфный target contract уточняется.
- Diagram shows conceptual relationships; user grants and editorial assignments remain separate permission scopes.
- Public Read Model exists only for a publication event/version permitted by visibility policy; IAM authorization remains separate.

### 4.3 Import, AI assistance and audit

~~~mermaid
erDiagram
  IMPORT_JOB ||--|| IMPORT_MANIFEST : describes
  IMPORT_JOB ||--o{ QUARANTINE_OBJECT : quarantines
  IMPORT_JOB ||--o{ STAGING_RECORD : stages
  IMPORT_JOB ||--o{ VALIDATION_RESULT : validates
  IMPORT_JOB ||--o{ DATA_QUALITY_ISSUE : reports
  IMPORT_JOB ||--o{ IMPORT_PREVIEW : previews
  IMPORT_PREVIEW ||--o{ APPLY_APPROVAL : approves
  IMPORT_JOB ||--o{ RECONCILIATION_RESULT : reconciles
  AI_JOB ||--o{ TOOL_INVOCATION : invokes
  AI_JOB ||--o{ AI_SUGGESTION : proposes
  AI_SUGGESTION ||--o{ AI_VALIDATION : validates
  AI_SUGGESTION ||--o{ HUMAN_DECISION : decides
  AI_JOB ||--|| AI_PROVENANCE : records
  USER_ACCOUNT o|--o{ AUDIT_EVENT : optional_user_actor
~~~

Audit Event is append-only and records actions across modules; the diagram does not imply that modules own or write to Administration & Audit storage directly. Import and AI use owning-module commands/contracts.

## 5. Cross-module reference map

| Consumer | Reference | Owning module | Access rule |
|---|---|---|---|
| Scientific Apparatus | K-04/K-07/K-08 canonical identities | Knowledge Core | Resolve/register through Knowledge Core contract |
| Content Management | K-01..K-09 entity bindings | Knowledge Core | Canonical ID validation through query/command contract |
| Graph & Relations | Source/target entity IDs | Knowledge Core | Validate endpoints through Knowledge Core contract |
| Editorial Workflow | Content item/revision and canonical entity target | Content Management / Knowledge Core | Exact revision snapshot and permission-gated commands |
| Import & Data Quality | Records of all target domains | Respective owning module | Orchestrated commands; no direct persistence |
| Search & Discovery | Entity/content/scientific/relation projections | Owning modules | Versioned events/queries and ACL/visibility revalidation |
| Learning | Content/entity references | Content Management / Knowledge Core | Stable IDs and public visibility contract |
| AI Assistance | Retrieved domain context | Owning modules | Permission-filtered query ports; minimum required context |
| Public Experience | Public read models/routes | Knowledge Core / Content / Editorial / Search / Graph | Public-only projection contracts |
| Administration & Audit | Governance requests | Domain owners | Delegated ports; owner validates invariants |

## 6. Logical cardinality summary

The following constraints are baseline candidates; any deviation requires rationale in the data model audit.

| Relationship | Baseline cardinality |
|---|---|
| Knowledge Entity → Entity Version | 1 : 1..N |
| Knowledge Entity → External Identifier | 1 : 0..N |
| Knowledge Entity → Alias | 1 : 0..N |
| Relation → Relation Type | N : 1 |
| Relation Type → Relation Group | N : 1 |
| Relation → Source Entity | N : 1 |
| Relation → Target Entity | N : 1 |
| Content Item → Revision | 1 : 1..N |
| Revision → Canonical Body | 1 : 1 |
| Content Body → Structure Elements | 1 : 0..N |
| Content Item → Entity Bindings | 1 : 0..N |
| K-04 → Claim/Hypothesis Profiles | 1 : 0..1 each (mutual exclusivity to validate) |
| K-07 → Scientific Source Profile | 1 : 0..1 |
| Source → Citations | 1 : 0..N |
| Evidence → Assessments | 1 : 0..N |
| Submission → Assignments/Reviews/Decisions | 1 : 0..N |
| Import Job → Manifest | 1 : 1 |
| Import Job → Staging/Issues/Previews | 1 : 0..N |
| Learning Path → Steps | 1 : 1..N |
| User → Progress Records | 1 : 0..N |
| AI Job → Suggestions/Tool Calls | 1 : 0..N |
| Published target → Publication Events | 1 : 0..N |

## 7. Identity, uniqueness and referential integrity rules

### 6.1 Identity
- Every canonical Knowledge Entity has a globally unique stable ID; ID is never derived from title/slug.
- IDs are never reused after retire/merge.
- Alias/redirect resolves to one canonical target; loops and ambiguous resolution are prohibited.
- External identifiers are unique within their namespace/provider according to a domain-approved uniqueness rule.
- Each module defines its own aggregate IDs and uniqueness constraints; cross-module references store stable IDs and validate through contracts.

### 6.2 Referential integrity
- Relation endpoints must resolve to canonical Knowledge Entity IDs and satisfy relation type constraints.
- Scientific profiles must reference the correct canonical node type; K-07 Source Profile only references K-07.
- Citation must reference one canonical Source K-07 and one valid citing target; locator belongs to citation/source context.
- Content bindings, learning steps, search docs and public projections reference canonical IDs/revision IDs, never titles as identity.
- Editorial publication event references an exact frozen content revision or canonical target and preserves historical reference.
- A missing/unknown cross-module target fails closed; no orphan public/search exposure.

### 6.3 Uniqueness candidates
- (namespace, external_identifier) unique for verified external identifiers where provider semantics guarantee uniqueness.
- (canonical_entity_id, alias_namespace, alias_value) unique; route uniqueness may require global locale/site scope.
- (content_item_id, revision_number) unique.
- (content_item_id, locale) unique for one active localization lineage.
- (relation_id, version_number) unique.
- (import_job_id, operation_id) unique; apply idempotency keyed by durable operation ID and preview fingerprint.
- (learning_path_id, step_order) unique; (user_id, path_id, step_id) unique for current progress state.
- Exact uniqueness scopes for usernames, citations, route paths and grants remain Open pending identity/search/legal policy.

## 8. Lifecycle, versioning and temporal semantics

- Knowledge Entity lifecycle (active/retired/merged) is separate from editorial state and publication visibility.
- Entity versions capture canonical metadata changes; content revisions capture content body and metadata snapshots; relation versions capture relation semantics/endpoints/rationale changes.
- Scientific assessments are immutable assessment events or immutable versions; reassessment appends rather than silently overwriting history.
- Editorial transitions are explicit; publication/correction/retraction events reference exact versions.
- Import previews are immutable snapshots; any change to package/staging invalidates approval.
- AI suggestions and human decisions are retained with provenance and actor.
- Valid time (when a claim/relation is considered true/applicable) and transaction time (when AZH recorded it) are distinct concepts. Exact bitemporal requirements and granularity remain Open for domain validation.
- Retention markers and tombstones are owned by the data-owning aggregate; retention policy approval is governance, not cross-module write authority.

## 9. Transaction and consistency boundaries

### Local module transaction
A command may atomically update one aggregate and its owned subordinate records, including local provenance/history/outbox intent where selected by later technical design.

### Cross-module orchestration
Cross-module workflows use an orchestrator and durable operation/correlation ID:
- Source registration: Knowledge Core canonical K-07 resolution/registration, then Scientific Apparatus S-06 profile.
- Publication: Editorial Workflow coordinates frozen Content revision, authorization and projection invalidation/publication events.
- Import apply: Import invokes owner commands for each module and records per-target outcomes; partial success enters reconciliation.
- AI suggestion acceptance: AI Assistance records decision and invokes the owning module command after fresh authorization.
- Projection rebuild: source module versions/events feed Search/Graph/Public projections; rebuild is repeatable and idempotent.

No distributed transaction or direct cross-module database write is assumed. Partial failure must be observable and reconciled; public projections must not expose partially authorized states.

## 10. Deletion, merge and retention semantics

- Canonical Knowledge Entity is retired/merged, not physically deleted where historical references exist.
- Merge keeps source IDs resolvable through alias/redirect and preserves provenance and relation/content references.
- Content revisions referenced by publication/audit/citation history are immutable and retained under policy.
- Search/graph/public projections may be deindexed/rebuilt; projection deletion does not delete canonical records.
- User/account deletion, personal data erasure, learning progress retention and audit retention require a legal/privacy policy decision; no retention period is invented here.
- Media assets are deleted only when no retained revision/citation/reference requires them and rights/policy permit.
- Audit events remain append-only at application level; access and retention are separately governed.

## 11. Disposition открытых вопросов логической модели

Ниже приведён актуальный статус после аудита. Нормативные уточнения раздела 14 имеют приоритет над исходными формулировками этого документа версии 0.1.0.

| ID | Вопрос | Disposition | Статус |
|---|---|---|---|
| LDM-OPEN-001 | Claim и Hypothesis на одном K-04 | Рекомендуется один primary subtype (Claim XOR Hypothesis); версия профиля сохраняет историю классификации. | Требуется подтверждение владельца |
| LDM-OPEN-002 | Несколько Argument/Evidence profiles на K-08 | Один primary subtype (Argument XOR Evidence); независимые научные записи без graph node допустимы. | Resolved baseline |
| LDM-OPEN-003 | Premise/Conclusion и Evidence–Claim | Ordered Argument Components; Evidence–Claim Association с supports/challenges/qualifies, rationale и provenance. | Требуется подтверждение владельца |
| LDM-OPEN-004 | Несколько источников/цитируемых объектов в Citation | Одна Citation = один K-07 Source + один citing target; множественность представляется несколькими Citation. | Resolved |
| LDM-OPEN-005 | Bitemporal model | Recorded/transaction time сохраняется; valid time optional для Claim/Relation; глобальная bitemporal модель не вводится. | Resolved baseline; granularity later |
| LDM-OPEN-006 | Иерархия контента и Knowledge Entity | Раздельные модели; structural node → один Content Item; Knowledge Entity mapping только explicit binding. | Resolved |
| LDM-OPEN-007 | Полиморфная цель Submission и snapshot | Один typed target и один immutable snapshot token; разрешены только target kinds с owner snapshot contract. | Resolved logical contract |
| LDM-OPEN-008 | User identity и Membership | ExternalIdentity unique по issuer+subject; email не identity; Membership optional; username optional/scoped. | Resolved baseline; ADR-010 details later |
| LDM-OPEN-009 | История Progress | Current state unique по user/path/step плюс append-only Progress Events. | Resolved |
| LDM-OPEN-010 | Citation/route/username/grant uniqueness | Citation не globally unique; route unique site+locale+path; username scoped if enabled; equivalent active grants deduplicated. | Resolved baseline; exact deployment scope later |
| LDM-OPEN-011 | Retention и privacy erasure | Retention class/policy ref; сроки, legal basis и erasure exceptions требуют privacy/legal policy. | Deferred with mandatory gate |
| LDM-OPEN-012 | Media Asset и Localization | Reusable Media Asset aggregate в Content Management; locale-specific revision lineage под Content Item. | Resolved |
| LDM-OPEN-013 | Atomic или composite Evidence | Рекомендуется одна assessable unit; composite Evidence содержит ordered components; assessment scope явный. | Требуется подтверждение владельца |

## 12. Validation checklist


- [ ] All 25 FR have logical entity/process mapping.
- [ ] All 20 NFR have model or cross-cutting enforcement mapping.
- [ ] Exactly 12 domain modules have explicit ownership.
- [ ] Nine graph node types and eight relation groups are unchanged.
- [ ] No cross-module table ownership or direct persistence access.
- [ ] All aggregate roots and subordinate records are identified.
- [ ] Cardinality and optionality are reviewed with domain semantics.
- [ ] Identity, uniqueness, alias, merge and retire rules are consistent.
- [ ] Content, entity, relation and assessment versioning are distinct.
- [ ] Visibility, authorization and public projections are separated.
- [ ] Provenance, audit, lifecycle and retention boundaries are explicit.
- [ ] Open decisions have owners/target stages before physical model.
- [ ] Mermaid diagrams and references are structurally valid.

## 13. Next steps

1. Получить подтверждение владельца по LDM-OPEN-001, LDM-OPEN-003 и LDM-OPEN-013.
2. Внести подтверждённые решения в модель и словарь; повторить consistency/read-back.
3. Закрыть логический audit и получить явную приёмку владельца.
4. Только после приёмки подготовить физическую модель-кандидат и migration/test design.
5. Не создавать SQL DDL и production migrations до соответствующего gate.


## 14. Нормативные уточнения после аудита 0.2.0

Этот раздел имеет приоритет над противоречащими формулировками и диаграммами разделов 3–7 версии 0.1.0. Он не меняет принятые 12 модулей, девять типов узлов или восемь групп отношений.

### 14.1 Профили K-04 и K-08

- K-04 остаётся одной canonical Knowledge Entity типа «Утверждение или гипотеза». На одну K-04 допускается не более одного primary scientific subtype profile. Вариант Claim XOR Hypothesis — рекомендуемая базовая семантика, ожидающая подтверждения владельца по LDM-OPEN-001. До подтверждения модель не разрешает два независимых профиля одновременно.
- K-08 остаётся одной canonical Knowledge Entity типа «Аргумент или доказательство». На одну K-08 допускается не более одного primary profile: Argument XOR Evidence. Это не запрещает нескольким научным Evidence/Argument records существовать без graph node или ссылаться на собственные канонические узлы по явным правилам.
- S-01..S-04 не создают новую Knowledge Entity и не меняют node_type.
- S-06 Source Profile ссылается только на K-07; K-07 identity принадлежит Knowledge Core.

### 14.2 Argument components и Evidence–Claim associations

- Argument Record содержит 1..N ordered Argument Components.
- Каждый компонент имеет роль Premise или Conclusion, ordinal, ссылку на K-04 и собственное rationale/provenance context.
- Для complete Argument рекомендуется минимум одна Premise и одна Conclusion. Draft/incomplete Argument может временно не удовлетворять этому условию; статус completeness должен быть явным.
- Evidence–Claim Association связывает ровно одну Evidence Record и ровно один Claim/Hypothesis K-04 profile; одно Evidence и один Claim могут участвовать в 0..N associations.
- Association имеет influence kind (supports, challenges, qualifies), rationale, provenance, recorded time и optional valid-time scope.
- Эти роли и ограничения являются Proposed domain semantics и требуют подтверждения владельца по LDM-OPEN-003. Они не кодируются как новые graph node types или relation groups.

### 14.3 Evidence granularity

- Базовая рекомендация: одна Evidence Record описывает одну assessable unit.
- Составное свидетельство может включать 0..N ordered Evidence Components / child Evidence records с ролью, provenance и optional locator.
- Evidence Assessment явно указывает scope: whole Evidence или конкретный component.
- Evidence Record может существовать без K-08; если представлена как K-08 node, она ссылается ровно на одну canonical identity.
- Это решение ожидает подтверждения владельца по LDM-OPEN-013.

### 14.4 Citation и locators

- Одна Citation имеет ровно один canonical Source K-07 и ровно один citing target.
- Citation может иметь 0..N Source Locators.
- Несколько источников для одного утверждения/фрагмента представлены несколькими Citation records; одна Citation не скрывает список источников.
- Несколько citing targets представлены отдельными Citation records.
- Locator — value object; если локатор зависит от издания/версии источника, он содержит typed reference на соответствующую edition/version.

### 14.5 Editorial target и snapshot

- Submission имеет ровно один typed target reference и ровно один immutable snapshot reference/token.
- Target kinds допускаются только если соответствующий owner module предоставляет version/snapshot query contract. Базовые кандидаты: Content Revision, Knowledge Entity Version и versioned scientific record.
- Review и Editorial Decision закрепляются за тем же snapshot. Новая submitted revision создаёт новый snapshot/cycle.
- Непроверяемый произвольный polymorphic target запрещён. Конкретная физическая реализация reference и resolver остаётся задачей физической модели.

### 14.6 Content hierarchy, media и localization

- Publication Hierarchy принадлежит Content Management и структурирует Content Items. Каждый hierarchy node указывает ровно на один Content Item; parent = 0..1, children = 0..N; циклы запрещены; sibling order уникален в пределах parent/scope.
- Entity Binding — отдельная явная связь Content Item → Knowledge Entity 0..N. Нельзя автоматически считать Content Item и K-02 одной identity.
- Media Asset — reusable aggregate Content Management с собственным stable ID, checksum, rights/source metadata, scan state и lifecycle. Он может быть использован в 0..N revisions при наличии прав; binary bytes обслуживаются storage port.
- Localization — отдельная locale lineage внутри Content Item. Для пары (Content Item, locale) существует не более одной active lineage; каждая lineage имеет собственную цепочку immutable revisions. Localization не является Knowledge Entity.

### 14.7 Identity, grants и audit actor

- External Identity unique по (issuer, subject); email не является canonical identity.
- Membership остаётся optional до подтверждения organization/group scope.
- Username/handle optional; если включён, нормализованное значение уникально в пределах выбранного site/tenant namespace. Это не создаёт обязательной организации.
- Grant имеет ровно один subject и ровно один grant target: Role XOR Permission; scope optional. Equivalent active grants deduplicated. Grant не обязан иметь единственную прямую ссылку на Access Policy: effective authorization вычисляется из применимых grants и policy constraints.
- Audit Event actor — Actor Reference (kind + stable ID), который может обозначать User, service principal или system actor. Он не сводится к User Account и не требует cross-module FK. Для явно анонимного события actor может быть отсутствующим только при разрешении policy.

### 14.8 Learning progress и temporal model

- Current Progress уникален по (user, path, step) и описывает текущее состояние.
- Progress Events / Learning Action Results — 0..N append-oriented history records на Progress.
- Transaction/recorded time сохраняется для каждой версии/события.
- Valid time optional и используется для Claim/Relation только при наличии предметного периода применимости. Универсальная bitemporal модель для всех сущностей не вводится.
- Exact timestamp precision, timezone representation и interval conventions остаются физическим/контрактным решением; смысл valid-time scope должен быть согласован на этапах 7/8.

### 14.9 Уникальность и retention

- (issuer, subject) — unique для External Identity.
- (namespace/provider, external identifier) — unique там, где семантика провайдера гарантирует уникальность.
- Citation не имеет глобальной уникальности по Source или target; одинаковый источник может цитироваться многократно в разных контекстах.
- Canonical route unique в пределах site + locale + normalized path.
- Username unique в пределах namespace только если функция включена.
- Активный эквивалентный Grant deduplicated по subject + grant target + scope + validity window.
- Learning current progress unique по (user, path, step).
- Retention classes/policy references могут присутствовать в логической модели; конкретные сроки, legal basis, legal holds и erasure exceptions не назначаются без privacy/legal decision. Это обязательный policy gate до физического проектирования персональных данных и production.

## 15. Исправленные логические ER views

Следующие диаграммы являются исправленными представлениями после LMA-001..013. Они показывают логические связи, а не физические foreign keys. Ограничения XOR, typed references и межмодульного доступа дополнительно задаются текстом раздела 14.

### 15.1 Knowledge, graph, content and scientific apparatus

~~~mermaid
erDiagram
  KNOWLEDGE_ENTITY ||--|{ ENTITY_VERSION : versions
  KNOWLEDGE_ENTITY ||--o{ EXTERNAL_IDENTIFIER : identifies
  KNOWLEDGE_ENTITY ||--o{ ENTITY_ALIAS : aliases
  KNOWLEDGE_ENTITY ||--o{ RELATION : source_endpoint
  KNOWLEDGE_ENTITY ||--o{ RELATION : target_endpoint
  RELATION_TYPE ||--o{ RELATION : classifies
  RELATION_GROUP ||--o{ RELATION_TYPE : groups
  RELATION ||--o{ RELATION_RATIONALE : explains
  RELATION ||--o{ RELATION_PROVENANCE : provenance
  RELATION ||--|{ RELATION_VERSION : versions

  CONTENT_ITEM ||--|{ CONTENT_REVISION : revisions
  CONTENT_REVISION ||--|| CONTENT_BODY : contains
  CONTENT_BODY ||--o{ CONTENT_ELEMENT : structures
  CONTENT_ITEM ||--o{ CONTENT_ENTITY_BINDING : binds
  KNOWLEDGE_ENTITY ||--o{ CONTENT_ENTITY_BINDING : referenced
  CONTENT_ITEM ||--o{ PUBLICATION_HIERARCHY_NODE : placed
  CONTENT_REVISION ||--o{ RENDER_PROJECTION : renders
  MEDIA_ASSET ||--o{ CONTENT_ASSET_REFERENCE : reused
  CONTENT_REVISION ||--o{ CONTENT_ASSET_REFERENCE : embeds
  CONTENT_ITEM ||--o{ LOCALIZATION_LINEAGE : localizes
  LOCALIZATION_LINEAGE ||--|{ CONTENT_REVISION : locale_revisions

  KNOWLEDGE_ENTITY ||--o| CLAIM_PROFILE : claim_profile
  KNOWLEDGE_ENTITY ||--o| HYPOTHESIS_PROFILE : hypothesis_profile
  KNOWLEDGE_ENTITY ||--o| ARGUMENT_PROFILE : argument_profile
  KNOWLEDGE_ENTITY ||--o| EVIDENCE_PROFILE : evidence_profile
  KNOWLEDGE_ENTITY ||--o| SOURCE_PROFILE : source_profile
  ARGUMENT_RECORD ||--|{ ARGUMENT_COMPONENT : components
  EVIDENCE_RECORD ||--o{ EVIDENCE_CLAIM_ASSOCIATION : supports_or_challenges
  CLAIM_PROFILE ||--o{ EVIDENCE_CLAIM_ASSOCIATION : evaluated_claim
  EVIDENCE_RECORD ||--o{ EVIDENCE_ASSESSMENT : assessed
  EVIDENCE_RECORD ||--o{ EVIDENCE_COMPONENT : composite_parts
  KNOWLEDGE_ENTITY ||--o{ EPISTEMIC_ASSESSMENT : assessed
  KNOWLEDGE_ENTITY ||--o{ CITATION : cited_source_K07
  CONTENT_REVISION ||--o{ CITATION : cited_in
  CITATION ||--o{ SOURCE_LOCATOR : locates
~~~

Ограничения:
- Profile links ограничены node type; K-04 Claim/Hypothesis XOR и K-08 Argument/Evidence XOR — Proposed owner decision.
- KNOWLEDGE_ENTITY → CITATION в отношении source означает только K-07; другой source type запрещён.
- Evidence без graph node допустим; при наличии K-08 profile он ссылается ровно на одну K-08 identity.
- Argument components и Evidence–Claim associations имеют proposed semantics до owner confirmation.

### 15.2 Identity, editorial publication and public projections

~~~mermaid
erDiagram
  USER_ACCOUNT ||--o{ EXTERNAL_IDENTITY : links
  USER_ACCOUNT ||--o{ USER_SESSION : owns
  USER_ACCOUNT ||--o{ CREDENTIAL_REFERENCE : owns
  ROLE ||--o{ ROLE_PERMISSION : contains
  PERMISSION ||--o{ ROLE_PERMISSION : included
  USER_ACCOUNT ||--o{ ACCESS_GRANT : receives
  ROLE ||--o{ ACCESS_GRANT : granted_as
  PERMISSION ||--o{ ACCESS_GRANT : granted_directly

  EDITORIAL_SUBMISSION ||--|| SUBMISSION_TARGET_SNAPSHOT : pins
  EDITORIAL_SUBMISSION ||--o{ EDITORIAL_ASSIGNMENT : assigns
  EDITORIAL_ASSIGNMENT ||--o{ REVIEW : receives
  EDITORIAL_SUBMISSION ||--o{ COI_DECLARATION : declares
  EDITORIAL_SUBMISSION ||--o{ EDITORIAL_DECISION : decides
  EDITORIAL_SUBMISSION ||--o{ PUBLICATION_EVENT : coordinates
  EDITORIAL_DECISION ||--o{ APPEAL : appealed
  PUBLICATION_EVENT ||--o{ PUBLICATION_NOTICE : announces
  CONTENT_REVISION ||--o{ PUBLIC_READ_MODEL : projects
  PUBLIC_READ_MODEL ||--o{ SITEMAP_ENTRY : routes
  USER_ACCOUNT ||--o{ CURRENT_LEARNING_PROGRESS : progresses
  LEARNING_PATH ||--|{ LEARNING_STEP : contains
  LEARNING_STEP ||--o{ CURRENT_LEARNING_PROGRESS : tracks
  CURRENT_LEARNING_PROGRESS ||--o{ PROGRESS_EVENT : history
~~~

Ограничения:
- ACCESS_GRANT связывается с Role XOR Permission, не с обоими сразу; grant subject может быть User или service principal.
- Policy evaluation — вычисление по применимым grants и policy constraints, не обязательная прямая связь Grant → одна Policy.
- Submission target/snapshot — typed reference; диаграмма не подразумевает cross-module FK.
- Publication visibility authoritative в Editorial Workflow; public read model — производная и fail-closed.
- Current progress отделён от progress history.

### 15.3 Import, AI, audit and actor references

~~~mermaid
erDiagram
  IMPORT_JOB ||--|| IMPORT_MANIFEST : describes
  IMPORT_JOB ||--o{ QUARANTINE_OBJECT : quarantines
  IMPORT_JOB ||--o{ STAGING_RECORD : stages
  IMPORT_JOB ||--|{ VALIDATION_RESULT : validates
  IMPORT_JOB ||--o{ DATA_QUALITY_ISSUE : reports
  IMPORT_JOB ||--o{ IMPORT_PREVIEW : previews
  IMPORT_PREVIEW ||--o{ APPLY_APPROVAL : approves
  IMPORT_JOB ||--o{ RECONCILIATION_RESULT : reconciles
  IMPORT_JOB ||--|{ IMPORT_REPORT : reports

  AI_JOB ||--o{ TOOL_INVOCATION : invokes
  AI_JOB ||--o{ AI_SUGGESTION : proposes
  AI_SUGGESTION ||--o{ AI_VALIDATION : validates
  AI_SUGGESTION ||--o{ HUMAN_DECISION : decides
  AI_JOB ||--|| AI_PROVENANCE : records

  LEARNING_PATH ||--|{ LEARNING_STEP : contains
  LEARNING_STEP ||--o{ CURRENT_LEARNING_PROGRESS : progress
  CURRENT_LEARNING_PROGRESS ||--o{ PROGRESS_EVENT : records

  ACTOR_REFERENCE o|--o{ AUDIT_EVENT : acts
~~~

ACTOR_REFERENCE — логический typed reference (actor kind + stable actor ID), а не отдельный владелец user/service identities. Audit Event остаётся append-oriented записью Administration & Audit; модули вызывают audit port и не пишут в его хранилище напрямую.

## 16. Изменения версии 0.2.0

- Добавлены normative resolutions и corrections LMA-001..013.
- Добавлены точные правила для Citation, Submission snapshot, Actor Reference, Grant XOR, Content hierarchy, Media Asset, Localization, Learning Progress history, temporal semantics и uniqueness.
- Добавлены исправленные ER views; диаграммы раздела 4 версии 0.1.0 считаются superseded этими views.
- LDM-OPEN-001, LDM-OPEN-003 и LDM-OPEN-013 вынесены на подтверждение владельца; retention/privacy policy явно отложена с обязательным gate.
- SQL/DDL, физические типы, индексы и миграции не создавались.


## 17. Подтверждённые решения владельца — 2026-12-17

Владелец проекта подтвердил все три предложенных решения: LDM-OPEN-001, LDM-OPEN-003 и LDM-OPEN-013. Настоящий раздел нормативен и заменяет любые более ранние формулировки «рекомендуется», «Proposed» или «ожидает подтверждения» по этим вопросам в разделах 11, 14 и 15.

### 17.1 LDM-OPEN-001 — Claim XOR Hypothesis

- Каждая K-04 имеет не более одного primary scientific profile: Claim либо Hypothesis; одновременное наличие двух профилей запрещено.
- Классификация может изменяться только как версионируемое изменение профиля/событие с сохранением истории; canonical Knowledge Entity ID не меняется.
- Profile subtype не создаёт новый верхнеуровневый node type.

### 17.2 LDM-OPEN-003 — Argument components и Evidence–Claim Association

- Argument Record содержит 1..N упорядоченных Argument Components; каждый компонент имеет ordinal и ровно одну роль: Premise или Conclusion.
- Полный (complete) Argument обязан содержать не менее одной Premise и одной Conclusion. Неполный черновик допустим только с явным состоянием completeness=draft/incomplete; он не считается complete.
- Каждый компонент ссылается на ровно одно K-04 Claim/Hypothesis profile и хранит rationale/provenance context.
- Evidence–Claim Association связывает ровно одну Evidence Record и ровно один K-04 Claim/Hypothesis profile. Каждая сторона может участвовать в 0..N associations.
- Association имеет ровно один influence kind из controlled values: supports, challenges, qualifies; rationale, provenance и recorded time обязательны; valid-time scope optional и используется только при наличии предметного периода применимости.
- Эти записи принадлежат Scientific Apparatus. Они не добавляют graph node types или relation groups и не подменяют универсальные Graph & Relations relations.

### 17.3 LDM-OPEN-013 — атомарность и составность Evidence

- Одна Evidence Record представляет одну assessable unit.
- Составное свидетельство представляется одним Evidence Record с 0..N упорядоченными Evidence Components; каждый компонент имеет stable component identity, ordinal, роль/описание и собственный provenance; при необходимости — source locator.
- Evidence Assessment обязан явно указывать scope: whole Evidence либо один конкретный component. Оценка компонента не должна автоматически трактоваться как оценка всего Evidence.
- Evidence Record может существовать без K-08; если представлена как графовый узел, она связывается ровно с одной canonical K-08 identity.

### 17.4 Согласованные cardinalities и invariants

| Связь | Кардинальность | Инвариант |
|---|---|---|
| K-04 → Claim/Hypothesis profile | 1 : 0..1 total | XOR; не более одного subtype |
| Argument → Argument Components | 1 : 1..N | ordinal уникален внутри Argument |
| Argument → Premise components | 1 : 1..N для complete Argument | Не менее одной Premise |
| Argument → Conclusion components | 1 : 1..N для complete Argument | Не менее одного Conclusion |
| Argument Component → K-04 profile | N : 1 | Ровно один Claim/Hypothesis target |
| Evidence → Evidence Components | 1 : 0..N | Порядок стабилен; provenance на компоненте |
| Evidence → Evidence Assessments | 1 : 0..N | Assessment scope explicit |
| Evidence → Claim Associations | 1 : 0..N | Каждая association имеет один Claim target |
| Claim/Hypothesis → Evidence Associations | 1 : 0..N | Каждая association имеет один Evidence target |
| Evidence–Claim Association → influence kind | N : 1 | supports/challenges/qualifies |

### 17.5 Обновлённый disposition открытых вопросов

| ID | Решение | Статус |
|---|---|---|
| LDM-OPEN-001 | Claim XOR Hypothesis на K-04 | Resolved — owner confirmed |
| LDM-OPEN-002 | Argument XOR Evidence primary profile на K-08 | Resolved baseline |
| LDM-OPEN-003 | Argument Components и Evidence–Claim Association | Resolved — owner confirmed |
| LDM-OPEN-004..010 | Как описано в разделе 11 | Resolved baseline |
| LDM-OPEN-011 | Privacy/legal retention policy | Deferred with mandatory privacy/legal gate |
| LDM-OPEN-012 | Media Asset и Localization | Resolved baseline |
| LDM-OPEN-013 | Evidence — одна assessable unit; компоненты и scope assessment | Resolved — owner confirmed |

### 17.6 Change control

Подтверждение владельца получено в чате 2026-12-17. Решения должны быть перенесены в физическую модель без ослабления указанных XOR, cardinality, ordering, completeness, provenance и assessment-scope invariants. Любое изменение требует нового документированного решения/ADR. SQL/DDL/миграции этим обновлением не создавались.
