# AZH — логическая модель данных

**Документ:** AZH-LOGICAL-DATA-MODEL  
**Версия:** 0.1.0  
**Дата:** 2026-12-17  
**Статус:** Draft — первая логическая модель, требует проверки aggregate boundaries, cardinalities и ссылочной целостности  
**Основание:** ENTITY_CATALOG.md 1.0.0; DATA_MODEL_AUDIT.md 0.2.0; MODULE_CONTRACTS.md 1.0.0; DOMAIN_MODEL.md 1.0.0; REQUIREMENTS.md 1.0.0; принятые DEC-01..DEC-12.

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
  KNOWLEDGE_ENTITY ||--o{ CITATION_SOURCE_REF : cited_source
  CONTENT_REVISION ||--o{ CITATION : cited_in
  CITATION ||--o{ SOURCE_LOCATOR : locates
  CITATION ||--|| CITATION_SOURCE_REF : references
  EVIDENCE_RECORD ||--o{ EVIDENCE_ASSESSMENT : assessed
~~~

Примечания:
- KNOWLEDGE_ENTITY в диаграмме означает один из K-01..K-09; profile links ограничены допустимым node type.
- CITATION_SOURCE_REF — логический reference на canonical K-07, а не отдельная сущность Source.
- Evidence Record может не иметь связи с KNOWLEDGE_ENTITY; если оно представлено graph node, ссылка идёт на K-08.
- Claim/Hypothesis/Argument profiles не создают новых top-level node types.

### 4.2 Identity, editorial publication and public projections

~~~mermaid
erDiagram
  USER_ACCOUNT ||--o{ EXTERNAL_IDENTITY : links
  USER_ACCOUNT ||--o{ USER_SESSION : owns
  USER_ACCOUNT ||--o{ ACCESS_GRANT : receives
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
  AUDIT_EVENT }o--|| USER_ACCOUNT : actor
~~~

Audit Event is append-only and records actions across modules; the diagram does not imply that modules own or write to Administration & Audit storage directly. Import and AI use owning-module commands/contracts.

## 6. Cross-module reference map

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

## 11. Open decisions for next logical review

| ID | Question | Proposed handling |
|---|---|---|
| LDM-OPEN-001 | Can one K-04 have both Claim and Hypothesis profiles? | Validate semantics; do not assume mutual exclusion from class model. |
| LDM-OPEN-002 | Can one K-08 have multiple Argument/Evidence profiles? | Determine cardinality and whether subtype discriminator is required. |
| LDM-OPEN-003 | Argument premise/conclusion and Evidence-to-Claim associations | Define explicit association records and n:m constraints after scientific domain review. |
| LDM-OPEN-004 | Can a Citation target multiple sources or citing objects? | Baseline is one source + one citing target; test against bibliographic requirements. |
| LDM-OPEN-005 | Temporal validity / bitemporal model for claims and relations | Define based on historical and scientific use cases. |
| LDM-OPEN-006 | Content hierarchy: Knowledge Entity vs Content structural node | Keep separate; define canonical mapping and allowed hierarchy node types. |
| LDM-OPEN-007 | Submission target polymorphism and exact snapshot model | Define target contract for content revision and non-content entities. |
| LDM-OPEN-008 | User identity uniqueness, membership and organization scope | ADR-010 / product confirmation; membership remains optional. |
| LDM-OPEN-009 | Progress history vs current-state record | Choose event history vs current state after learning workflow review. |
| LDM-OPEN-010 | Citation, route, username and grant uniqueness scopes | Resolve in identity/content/search policy review. |
| LDM-OPEN-011 | Exact audit/provenance retention and privacy erasure | Resolve with privacy/legal policy on assigned stage. |
| LDM-OPEN-012 | Aggregate boundary for Media Asset and localization | Validate round-trip/editor workflow and asset reuse. |
| LDM-OPEN-013 | Whether evidence is a single observation or composite evidence package | Define domain semantics before physical schema. |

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

1. Review this logical model against the 12 module contracts and 25 FR/20 NFR.
2. Resolve or explicitly disposition LDM-OPEN-001..013.
3. Add ER diagrams and data dictionary for each aggregate and relationship.
4. Conduct logical model audit for normalization, cardinality, identity, privacy and cross-module integrity.
5. Only after logical review, prepare the PostgreSQL physical model candidate and migration/test design.
6. Do not create SQL DDL or production migrations in this document revision.
