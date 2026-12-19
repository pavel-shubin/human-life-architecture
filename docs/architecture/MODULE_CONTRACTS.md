# HLA — границы и контракты доменных модулей

**Документ:** HLA-MODULE-CONTRACTS · **Версия:** 1.0.6 · **Дата:** 2026-12-17  
**Статус:** 12 логических модулей и принцип ownership приняты DEC-01/02, ADR-016. Версия 1.0.1 уточняет Source identity/profile, relation taxonomy ownership и delegated governance; физические API и таблицы определяются на следующих этапах.

## 1. Обязательные правила

1. Каждый модуль — единственный владелец своих доменных записей, инвариантов и lifecycle.
2. Другие модули не читают/изменяют таблицы владельца напрямую; используют публичные application commands/queries/ports.
3. Presentation не обращается к persistence напрямую. Domain не зависит от UI, SQL driver, AI provider или renderer.
4. Циклические зависимости запрещены. Зависимости направляются по явно документированному графу.
5. Производные search index, graph projection, rendered HTML и public read models не являются источниками истины и перестраиваются из канонических данных.
6. Транзакция по умолчанию локальна одному модулю. Межмодульные процессы — orchestration с operation ID, idempotency, audit и compensating actions; distributed transaction не предполагается.
7. Cross-module read допустим только через публичный query contract или согласованный read model, с явной политикой доступа.
8. Все privileged commands повторно проверяют authorization на серверной стороне.

## 2. Принятые модули и контракты

| Модуль | Owned data / invariants | Commands / queries (logical) | Dependencies | Запрещено |
|---|---|---|---|---|
| Identity & Access | Users, credential references, versioned role/permission catalogs, sessions, direct grants, policy versions and assignments; deny-by-default | authenticate, revokeSession, authorize, grantPermission, revokePermission, createPolicyVersion, activatePolicyVersion, assignPolicy, revokePolicyAssignment, resolveEffectivePermissions | External identity adapter (Open) | Научные решения; публикация; выдача прав самому себе |
| Knowledge Core | Canonical entity identity, stable IDs, type registry, aliases, lifecycle, duplicate candidates, merge/retire records | registerEntity, resolveEntity, findDuplicateCandidates, mergeEntities, retireEntity, getEntityHistory | Identity & Access | Владеть content body, relation semantics, editorial decisions |
| Content Management | Content item, canonical body/revisions, metadata, chapter/article hierarchy, rendering source | createContent, reviseContent, getRevision, freezeRevision, publishRevision (only authorized editorial command), renderProjection | Knowledge Core; Identity & Access | Создавать конкурирующую identity; самостоятельная публикация вне gate |
| Epistemic & Scientific Apparatus | Scientific profiles for canonical K-04 Claim/Hypothesis and optional K-08 Argument/Evidence nodes; scientific argument/evidence records, source profiles referencing K-07, citations, assessment rationale, epistemic metadata | registerClaimProfile, attachArgument, attachEvidence, registerSource (orchestrated: resolve/register K-07 through Knowledge Core, then persist S-06 locally), addCitation, assessEvidence, getProvenance | Knowledge Core; Identity & Access | Создавать вторую canonical identity для K-04/K-07/K-08; новые top-level node types; смешение epistemic/evidence/consensus/editorial scales |
| Graph & Relations | Relations, relation type registry and the eight relation groups, endpoint validation, relation versions, graph projection definitions | createRelation, reviseRelation, validateRelation, retireRelation, queryGraph, rebuildGraphProjection, administerRelationTypes (owner-side command invoked through delegated governance) | Knowledge Core; Scientific Apparatus; Identity & Access | Создавать/удалять endpoint entity; передавать ownership relation taxonomy Administration & Audit; обходить relation type constraints |
| Editorial Workflow | Submissions, assignments, reviews, decisions, publication lifecycle, COI declarations | submit, triage, assignReviewer, recordReview, requestChanges, approve, reject, schedule, publish, unpublish, correct, retract | Identity & Access; Content Management; Knowledge Core; Scientific Apparatus; Audit port | Самостоятельно изменять чужое содержимое; делегировать научную власть системному администратору |
| Import & Data Quality | Import jobs, manifests, fingerprints, quarantine metadata, staging records, issues, reconciliation outcomes | receiveArchive, inspectArchive, validate, stage, preview, approveApply, reconcile, retry, report | Identity & Access; Knowledge Core; Content; Scientific; Graph; Editorial; Audit | Прямые записи в owned storage; silent overwrite; autonomous publication |
| Search & Discovery | Search docs, index versions, query/ranking config, indexing jobs and lag state | indexVersion, deindex, query, facets, rebuildIndex, getIndexHealth | Knowledge Core; Content; Scientific; Graph; Identity & Access | Каноническое содержимое; выдача без ACL/visibility |
| Learning | Learning paths, steps, curation, learner progress and progress privacy | createPath, orderSteps, publishPath, recordProgress, getProgress, resolveLinkedContent | Knowledge Core; Content; Identity & Access; Editorial gate | Дублировать содержимое/сущности; изменять scientific records |
| AI Assistance | AI jobs, provider/scenario allowlist references, tool invocations, suggestions, review outcomes, AI provenance | requestSuggestion, retrieveAllowedContext, validateOutput, acceptSuggestion, rejectSuggestion, auditAIJob | Identity & Access; domain query ports; Audit; approved provider adapter | Direct DB/filesystem access; permission escalation; merge/publish autonomously |
| Public Experience | Public view models, navigation and public page composition; no authoritative domain data | getPublicPage, getPublicEntity, browseGraph, searchPublic, getSitemap | Search; Content; Knowledge; Graph; Learning; public policy ports | Draft/review access; owning primary data; bypass visibility |
| Administration & Audit | Canonical append-only audit events, operational settings, audit access policy, delegated governance workflow for domain-owned taxonomies | appendAuditEvent, queryAudit, manageAllowedSettings, requestTaxonomyAdministration, reviewAccess | Identity & Access; domain administration ports | Bypass domain invariants; write directly to domain taxonomy storage; edit audit history; grant automatic scientific/editorial power |

## 3. Инварианты и правила по модулям

### Identity & Access
- Effective permission учитывает direct role/permission grants, exact pinned configuration versions, resource/module/global scope и policy constraints; конфликт правил разрешается в пользу deny.
- Grant target is Role XOR Permission; role composition is pinned to exact permission versions.
- Policy assignment is a separate IAM command and constrains authorization; it does not grant permissions.
- Grant/policy assignment versions never float silently to latest; validity expiry and revocation are enforced synchronously at the authorization boundary.
- Authorization проверяется на каждой защищённой команде и чувствительном запросе; unresolved scope/ref/policy/evaluator result means deny.
- Domain workflow approval does not implicitly create IAM grants or policy assignments.
- Отзыв сессии действует для последующих запросов.
- System admin не получает editorial/scientific role автоматически.

### Knowledge Core
- Stable ID не меняется при rename, move, merge или reclassification.
- Duplicate candidate не равен подтверждённому дубликату и не сливается автоматически.
- Merge сохраняет исходные ID как alias/redirect и не теряет references.
- Retire сохраняет исторические ссылки и provenance.

### Content Management
- Один канонический источник на content item; HTML/search docs — производные.
- Каждое изменение создаёт revision; опубликованная revision неизменяема.
- Freeze фиксирует автора, время, revision и checksum/version token.
- Round-trip сохраняет поддерживаемые метаданные, ссылки и структуру.

### Epistemic & Scientific Apparatus
- Epistemic status, evidence quality, consensus/support и editorial state — разные измерения.
- Evidence/citation provenance сохраняется; отсутствие locator явно обозначается.
- Нет автоматического truth scoring и вывода истинности из publication state.

### Graph & Relations
- У каждого relation один зарегистрированный relation type.
- Endpoints существуют и удовлетворяют ограничениям типа.
- Изменения версионируются и аудируются.
- Projection filters не меняют канонические relations.

### Editorial Workflow
- Переходы состояний явные и permission-gated.
- Submitted revision фиксируется; resubmission создаёт новый snapshot.
- Assignment и conflict-of-interest checks предшествуют доступу рецензента.
- Decision, rationale и точная опубликованная revision записываются.
- Correction/retraction сохраняют историю и notice.
- Emergency unpublish — исключительная аудируемая операция с post-review.

### Import & Data Quality
- Archive обрабатывается в quarantine до parse/apply.
- Preview привязан к immutable package fingerprint и staging snapshot.
- Изменение пакета/staging инвалидирует approval.
- Apply idempotent по import operation ID.
- Partial apply переводит job в reconciliation; silent success запрещён.
- Import не публикует.

### Search & Discovery
- Index содержит source revision и visibility metadata.
- Out-of-order event не перезаписывает новую версию.
- Неопределённость доступа трактуется fail-closed.
- Deindex и rebuild обязательны; индекс disposable/rebuildable.

### Learning
- Steps ссылаются на canonical entity/content IDs.
- Progress user-scoped и private by default.
- Скрытый/удалённый контент не раскрывается через прогресс или метаданные.

### AI Assistance
- Context retrieval permission-filtered и минимизирован.
- Внешний provider invocation требует allowlist по scenario/provider/data class.
- Output недоверенный и остаётся suggestion до human acceptance.
- Acceptance повторно авторизуется и вызывает owning-module command.
- AI не выдаёт роли, не merge, не принимает editorial decision и не публикует.

### Public Experience
- Read-only доступ к явно опубликованным public projections.
- Direct URL, refresh, back/forward и not-found поддерживаются route contract.
- Search snippets, graph, facets, caches и exports соблюдают visibility.
- Accessible list/table view предоставляет те же данные и действия.

### Administration & Audit
- Audit events append-only с точки зрения приложения; обычные пользователи не обновляют/удаляют их.
- Audit включает actor, action, target, timestamp, outcome, reason/correlation.
- Taxonomy edits выполняются владельцем соответствующего доменного справочника; Administration & Audit может инициировать/утверждать изменение через delegated governance port и фиксирует audit, но не владеет и не записывает доменные значения напрямую. Relation type registry и восемь relation groups принадлежат Graph & Relations. Научные assessment methods принадлежат Epistemic & Scientific Apparatus; access roles/permissions/policies — Identity & Access; AI scenario allowlist — AI Assistance.
- Canonical Source identity K-07 принадлежит Knowledge Core. Scientific Apparatus владеет только S-06 scientific source profile и citation/assessment records, которые ссылаются на canonical K-07. registerSource — orchestration через Knowledge Core и локальное создание профиля, не прямой cross-module write.
- K-04 и K-08 — canonical graph node identities Knowledge Core; Scientific Apparatus records S-01..S-04 могут ссылаться на эти IDs, но не создавать вторую identity. Evidence может оставаться научной записью без graph node.
- Единственная каноническая Audit Event запись принадлежит Administration & Audit. Provenance и lifecycle history хранятся владельцами соответствующих aggregates; cross-cutting representation не разрешает произвольную межмодульную запись.
- Доступ к audit query также аудируется.

## 4. Граф зависимостей

~~~mermaid
flowchart TB
  UI[Presentation] --> APP[Application orchestration]
  APP --> IAM[Identity and Access]
  APP --> KC[Knowledge Core]
  APP --> CM[Content Management]
  APP --> SA[Epistemic and Scientific Apparatus]
  APP --> GR[Graph and Relations]
  APP --> EW[Editorial Workflow]
  APP --> IM[Import and Data Quality]
  APP --> SD[Search and Discovery]
  APP --> LE[Learning]
  APP --> AI[AI Assistance]
  APP --> PE[Public Experience]
  APP --> AA[Administration and Audit]
  INF[Infrastructure adapters] -. implements ports .-> APP
~~~

Граф концептуальный. Конкретные package dependency direction и allowed edges проверяются архитектурными тестами на этапе 5. Новый цикл или прямой persistence access требует review и ADR.

## 5. Межмодульные транзакции

- Single-module command использует локальную транзакцию.
- Cross-module process использует orchestrator с durable operation ID и явными состояниями.
- Outbox/job delivery может быть выбрана на этапах 4/5; здесь технология не утверждается.
- Retryable commands идемпотентны.
- Compensating action применяется только если семантически безопасна; иначе reconciliation/manual resolution.
- Audit сохраняется при retry/compensation.
- Public projection не показывает частично применённое привилегированное состояние.

## 6. Contract testing

Каждая команда/запрос определяет input, output, permission, invariants, error taxonomy и idempotency. Contract tests проверяют владельца и ожидания потребителей. Architecture tests запрещают forbidden dependency edges и cross-module persistence access. Integration tests покрывают publication, import apply/retry, search deindex/rebuild, AI suggestion acceptance и permission revocation. Runtime tests проектируются на соответствующих этапах; не заявляются выполненными на этапе 2.



## P-02 Editorial Workflow contract refinement — 2026-12-18

Editorial Workflow remains the sole owner of submission, editorial_assignment, review, coi_declaration, editorial_decision, appeal, publication_schedule, publication_event and publication_notice. Content Management remains owner of content_item, content_revision and immutable freeze token. No cross-module table writes are permitted.

The accepted LSM-XW-011..013 contract requires: (1) canonical submission machine codes and explicit ChangesRequested return from triage/review; resubmission preserves submission identity but starts a new review cycle pinned to a new exact frozen snapshot; (2) immutable appeal outcome Uphold/ReopenReview/Remand with no direct publication side effect; (3) one publication_schedule aggregate per attempt, retries as new attempt identities, explicit republish with a new publication event/snapshot, and emergency unpublish with durable audit plus mandatory post-review. Assignment/COI checks precede reviewer access and decision. Reviewer cannot publish. Public/Search/Graph/Learning consume committed events and own projections. Exact permission matrix remains ADR-010; synchronous visibility/cache boundary remains EVT-OPEN-006. No new tables, columns or event schemas are approved by this refinement.

## P-03 Import & Data Quality owner contract — 2026-12-18

Import & Data Quality owns import_job, manifest, quarantine metadata, staging, preview, approval, reconciliation summary and report. It invokes owner commands but never writes canonical records or receipt/history data owned by another module.

- Retry resumes the same job and operation identity from the last confirmed checkpoint. Completed owner commands are not replayed; only unconfirmed commands may be retried with the same stable idempotency key and unchanged payload/target/snapshot.
- Cancel/reject is permitted only before Applying; after that boundary, a stop request halts new dispatch and requires reconciliation of every in-flight/uncertain owner command. No global rollback.
- Each owner persists its own durable receipt and returns/communicates it through its contract. Import records its own reconciliation summary; no central receipt registry.
- Receipt dispositions: Applied, Skipped, Rejected, Conflict, NeedsReview, NotApplicableApproved. Unknown or mismatched receipts fail closed.
- staging_record.ReconciliationRequired is resolved only by matching owner evidence; a confirmed no-effect may be retried with the same key. No manual Applied override.
- Reported requires final accounted dispositions for every staging record and dispatched command, no unresolved reconciliation/conflict, exact approved preview/fingerprint, and complete immutable report.
- Contract tests CT-ING-01..06 are future criteria only; they are not executed. No new physical structures or event schemas are approved.

## P-04 owner contract refinement — 2026-12-18

- Search & Discovery owns index jobs/configuration and resumes only unconfirmed indexing work; config rollback activates a new immutable version.
- Learning owns exact path-version availability; step state is not cascaded by path suspension/retirement; learner progress remains user-scoped and append-only.
- AI Assistance owns finite ai_job transitions and independently reconciles provider/tool invocation outcomes. Safe retry reuses idempotency keys; unknown effects block retry; AI cannot write canonical domain data.
- Public Experience owns rebuildable projection attempts and routes; stale/invalidated/failed projections never serve; route terminality and guarded reactivation follow the P-04 lifecycle contract.
- Administration & Audit orchestrates governance requests but domain owners execute and confirm through durable receipts. Admin never writes domain-owned records; audit_event is append-only.

No module boundary, table ownership, new physical structure or event schema is changed by this refinement.

## P-05 cross-module contract — 2026-12-18

All modules conform to the common P-05 rules: per-transition required/optional/not-applicable field profiles; server-side deny-by-default authorization at the owner boundary with deny-overrides-allow and SoD/COI guards; field-specific target-kind allowlists and owner resolvers that fail closed; explicit transition-to-event-to-consumer edges only; owner-controlled aggregate versions, immutable fact revisions and source-pinned snapshots; and privacy-minimized event/audit/transition contexts.

No module may infer permissions from technical administration, infer event emission from state change, silently retarget historical references, substitute latest for pinned snapshots, or invent retention/legal-hold rules. Exact permission mapping remains ADR-010; target allowlists remain TR-OPEN-001..008; event schemas/edges remain EVT-OPEN-001..008; privacy/legal policy remains LDM-OPEN-011. No new tables/columns/event schemas or cross-module writes are approved.
