# AZH — корректирующее проектирование provenance, lifecycle, merge и versioning

**Документ:** AZH-PHYSICAL-CORRECTIVE-DESIGN  
**Версия:** 0.7.3  
**Дата:** 2026-12-18  
**Статус:** Owner-approved design principles (CD-OPEN-001..010 Accepted 2026-12-17); physical source-model materialization in progress  
**Основание:** PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_DATA_DICTIONARY.md 0.13.7; PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.7.3; PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5; PHYSICAL_EVENT_CONTRACTS.md 1.1.6; MODULE_CONTRACTS.md 1.0.6; WORKFLOWS.md 1.0.5; accepted LOGICAL_DATA_MODEL.md 0.3.0.

## 1. Назначение, статус и решения, которые не принимаются этим документом

Документ сводит в единый корректирующий проект шесть взаимозависимых областей: operation/actor/provenance/correlation envelope; owner-local state-transition history; lifecycle и merge Knowledge Core; последствия merge для typed references; версионирование научных, контентных, редакционных и AI-данных; согласование событий.

Владелец явно одобрил предложенные принципы CD-OPEN-001..010 2026-12-17. Эти решения являются утверждёнными проектными принципами для дальнейшей детализации физической модели, но не приёмкой физической модели целиком и не разрешением на DDL. Конкретные поля и структуры материализуются в PHYSICAL_DATA_MODEL/DICTIONARY и подлежат повторному статическому аудиту. ADR-009 (СУБД), ADR-005 (формат канонического контента) и LDM-OPEN-011 (privacy/legal retention and erasure) остаются Open/Deferred. Сроки хранения, legal basis и erasure exceptions здесь не устанавливаются.

Не меняются: 12 модулей и их ownership; stable identity Knowledge Core; девять типов узлов и восемь групп отношений; отсутствие cross-module table writes/FK; append-only audit ownership Administration & Audit; at-least-once event delivery; запрет автономного merge/публикации ИИ.

## 2. Общая логическая envelope

### 2.1 Operation context — логический value object, не общая таблица

Каждая значимая команда, доменное событие, переход состояния и provenance-bearing запись должна быть связана с operation context. Это общий логический контракт, а не универсальная таблица и не обязательный набор повторяющихся колонок во всех таблицах.

| Поле | Обязательность | Семантика |
|---|---|---|
| operation_id | Для каждой изменяющей команды; обязателен в event-derived workflows | Стабильный idempotency identity одной команды/операции. Повтор с тем же ID не создаёт повторный эффект. |
| correlation_id | Для сквозного workflow; может совпадать с operation_id для одиночной операции | Связывает связанные операции и события в одном бизнес-процессе. |
| causation_id | Для причинно вызванной операции/события | ID команды или события, непосредственно вызвавшего данную запись. |
| actor_kind / actor_ref | Для attributable action; system actor обязателен для фонового процесса | Кто инициировал действие: user, service principal или system process. Не использовать неразрешённые произвольные типы. |
| occurred_at | Для доменного факта/перехода | Когда действие произошло в предметном времени (UTC). |
| recorded_at | Для каждой durable history/event/provenance записи | Когда запись была зафиксирована владельцем. Не заменяет occurred_at. |
| command_code / event_code | Для command/transition/event record | Зарегистрированный код действия с версионируемым контрактом. |
| schema_version | Для сериализованного payload/event | Версия схемы payload, независимая от aggregate version и версии приложения. |
| aggregate_kind / aggregate_ref | Для aggregate-scoped operation | Точный owner-registered aggregate root, не произвольная таблица. |
| aggregate_version | Когда команда меняет версионируемый aggregate | Монотонная версия после успешной фиксации команды. |
| reason_code / reason_text | Обязателен для privileged, terminal, merge, retire, revoke, retract и exception actions; иначе по доменной необходимости | Структурированная причина плюс пояснение, где требуется. |
| decision_ref / snapshot_ref | Для решения, согласования или исторически значимого внешнего контекста | Ссылка на неизменяемое решение/снимок и checksum, если применимо. |
| source_ref / method_ref / tool_ref | Когда происхождение зависит от источника, метода или инструмента | Типизированная ссылка на источник/метод/инструмент и его точную версию. |
| source_version / checksum | Когда воспроизводимость зависит от версии входа | Закрепляет точную версию/контент; не подменяет ссылочную проверку. |

Правила:
1. operation_id создаётся на границе команды и проходит через orchestration, owner commands, outbox, inbox и audit integration.
2. Один operation_id может иметь несколько causation-linked events; event_id при этом уникален отдельно.
3. Retry использует тот же operation_id и те же immutable inputs. Новая бизнес-попытка/новое решение получает новый operation_id и явную связь с предыдущей попыткой.
4. Actor snapshot хранит тип и stable ID; отображаемое имя/роль на момент действия может быть snapshot-полем для аудита, но не заменяет identity reference.
5. Domain time и record time различаются. Valid-time (valid_from/to) вводится только там, где предметный смысл требует действия во времени; универсальная bitemporal модель не вводится.
6. Envelope не требует дублировать полный набор полей в каждой дочерней записи. Достаточно owner-local FK/ссылки на родительскую operation/history запись, если связь однозначна и неизменяема.
7. admin.audit_event остаётся централизованной audit записью; доменный owner хранит свою provenance и lifecycle history. Audit event ссылается на operation/aggregate, но не является единственным доказательством предметного состояния.

### 2.2 Provenance contract

Provenance отвечает на вопрос «на основании чего сформировано это утверждение/значение», а audit — «кто и когда совершил действие». Эти понятия не взаимозаменяемы.

Минимальный provenance assertion:
- provenance_id;
- owner aggregate kind/ref и точная aggregate version;
- provenance_kind (source, method, derivation, tool, human observation, imported material и т.п. — только из локального реестра владельца);
- typed source/method/tool reference + referenced version/snapshot, если применимо;
- actor/operation context;
- recorded_at и optional valid-time;
- checksum/locator/evidence details, если необходимы для воспроизводимости.

Provenance records принадлежат модулю-владельцу агрегата. Для простых однозначных случаев допускается компактное поле/value object внутри immutable version snapshot. Для множественных источников, изменяемой истории или независимого разрешения используется owner-local child record. Нельзя переносить provenance в admin как универсальную таблицу или записывать его напрямую из другого модуля.

## 3. Owner-local история переходов состояния

### 3.1 Единый принцип, не единая глобальная таблица

Каждый модуль хранит историю переходов только для принадлежащих ему aggregate roots. Допустим общий внутри модуля шаблон таблицы `<module>.<aggregate>_transition` либо ограниченная module-local таблица `<module>.state_transition`, если aggregate_kind имеет конечный allowlist этого модуля. Выбор физической формы остаётся за владельцем модуля и ADR-009. Глобальная `ops.state_history` или единая межмодульная таблица запрещена.

Каждая запись transition содержит:
- transition_id, aggregate_kind/ref;
- from_state и to_state (nullable from_state только при создании);
- transition_code/command_code;
- operation_id, correlation_id, causation_id;
- actor_kind/ref;
- occurred_at, recorded_at;
- reason_code/reason_text и decision_ref при применимости;
- aggregate_version_after;
- optional context/snapshot checksum с ограниченной schema_version.

Transition append-only. Текущее state в корневой записи — удобная current-state projection; authoritative history — owner-local ledger. Переход и обновление current state, новая immutable version (если требуется) и producer outbox event должны фиксироваться в одной локальной транзакции. Нельзя менять state напрямую в обход команды владельца.

### 3.2 Область применения

| Module owner | Aggregate families, для которых transition history требуется по смыслу |
|---|---|
| Identity & Access | user account, credential reference, access grant, policy assignment, session revoke (если состояние сохраняется как доменный факт) |
| Knowledge Core | knowledge entity, alias/identifier verification, duplicate candidate, merge operation, retirement |
| Content Management | content item, revision freeze/withdraw lifecycle, media rights/scan state, localization lineage |
| Scientific Apparatus | claim/hypothesis profile, argument/evidence record, evidence-claim association, assessment/method lifecycle |
| Graph & Relations | relation, relation type/group governance |
| Editorial Workflow | submission, assignment, publication/visibility, appeal |
| Import & Data Quality | import job, validation/reconciliation case, preview/apply operation |
| Search & Discovery | indexing job/config activation; derived state only |
| Learning | learning path/version publication, learning step; progress is append-only activity, not generic mutable status history |
| AI Assistance | AI job, suggestion/review decision, provider/scenario policy activation |
| Public Experience | projection build/route availability; derived lifecycle only |
| Administration & Audit | governance request and admin setting changes; audit_event remains append-only canonical audit |

Для immutable child rows без самостоятельного lifecycle отдельная transition запись не нужна: их состояние наследуется от immutable parent snapshot или фиксируется в собственном append-only event, если есть независимая семантика. Не создавать пустые ledgers ради одинаковости.

### 3.3 State vocabulary и терминальные различия

Не использовать один универсальный enum. Каждый owner задаёт конечный state machine и разрешённые переходы. Термины имеют разные последствия:
- retire — владелец прекращает обычное использование сущности, исторические ссылки сохраняются;
- withdraw — инициатор/владелец отзывает материал или submission по соответствующему workflow;
- unpublish — снимается публичная доступность, но каноническая запись и история сохраняются;
- disable — временно запрещается использование/доступ по операционной или policy причине;
- revoke — отзывается grant, credential, session или permission;
- expire — прекращается действие по времени/условию;
- supersede — новая версия/запись заменяет прежнюю для текущего использования, не удаляя историю;
- merge — две canonical identities сводятся к одной по специальному протоколу Knowledge Core;
- retract — опубликованное научное/редакционное утверждение формально отзывается с сохранением notice/history.
Ни одно из этих действий не реализуется как физическое удаление.

## 4. Knowledge Core: lifecycle и merge protocol

### 4.1 Canonical identity и lifecycle

Stable public_id и внутренний entity ID не меняются при rename, alias, reclassification, retire или merge. Knowledge Core остаётся единственным владельцем canonical identity, node type и canonical resolution.

**Owner decision LSM-XW-004 (2026-12-18):** canonical lifecycle enum is exactly Active, Protected, Retired, Merged. Variant C was selected; Retiring is not an entity state and is represented only by retire_operation. The optional Restricted candidate is not part of the enum.

- Active — canonical entity is eligible for ordinary owner-validated operations subject to authorization, visibility and policy.
- Protected — explicit protection imposed by an authorized owner/authority; blocks ordinary mutation, merge and retirement while effective. Historical/administrative reads remain permission-gated. Release requires the imposing authority to confirm that its protection basis has ended; an independent legal/privacy/safety hold cannot be bypassed.
- Retired — retirement completed; no new canonical bindings/publication or ordinary mutation; historical identity and reads remain available subject to authorization/privacy policy. retired_at is set.
- Merged — source identity is preserved, but canonical resolution points to an eligible target; no new direct references to the source. retired_at remains NULL.

Retired and Merged are terminal. There is no direct restore or unmerge; a repair is a new compensating operation with its own authorization, version and audit trail. Alias string, external identifier, public route alias and entity-to-entity resolution remain distinct.

### 4.2 Preconditions и validation

Merge разрешён только через Knowledge Core command `mergeEntities`, никогда через importer, AI, direct SQL или consumer-side rewrite. Перед commit:
1. Авторизовать actor и проверить выделенное permission; обычное администрирование не даёт автоматически права merge.
2. Проверить source != target, оба ID существуют, canonical type compatibility и отсутствие redirect cycle.
3. Проверить оба текущих aggregate version (optimistic concurrency) и зафиксировать source/target snapshots.
4. Проверить eligibility: lifecycle, protected/published state, node type rules, legal/privacy holds и открытые процессы. Неопределённость блокирует merge.
5. Зафиксировать duplicate evidence, decision_ref, reason и human approval. Duplicate candidate сам по себе не является разрешением.
6. Рассчитать downstream consumer set по зарегистрированным typed-reference fields и owner contracts.
7. Создать durable merge operation с idempotency operation_id; повтор того же operation_id возвращает прежний результат, не запускает повторное слияние.

### 4.3 Proposed merge operation state machine

`Proposed → Validating → AwaitingDecision → Approved → Committing → Committed → Reconciling → Completed`

Дополнительные исходы: `Rejected`, `Cancelled` (до commit), `Blocked`, `NeedsReconciliation`. После `Committed` операция не откатывается физическим возвратом source к Active; ошибка исправляется новой компенсирующей/repair operation с отдельным audit trail. Финальное состояние Completed означает, что каждый обязательный consumer дал terminal acknowledgement (reconciled, preserved, not-applicable, blocked-by-approved-policy) либо получил явное owner-approved exception. Нельзя считать merge завершённым только потому, что redirect записан.

### 4.4 Atomic Knowledge Core commit

В одной локальной транзакции Knowledge Core:
1. Re-check source/target versions and preconditions.
2. Append immutable source and target entity versions with merge operation context.
3. Append merge operation and source lifecycle transition to Merged.
4. Create/activate canonical redirect resolution source → target; preserve original stable ID.
5. Record the required consumer set / merge impact manifest from the approved registry version.
6. Append owner-local provenance and outbox event `knowledge.entity.merge_committed`.
7. Commit.

No cross-module transaction and no consumer data mutation occurs inside this transaction. If any local write/outbox insert fails, the Knowledge Core commit rolls back.

### 4.5 Consumer reconciliation

Каждый consumer получает event at-least-once и вызывает свой owner command:
- preserve original reference and snapshot;
- re-resolve current canonical identity;
- decide whether to retarget a current mutable reference by explicit new version;
- mark conflict/review required;
- invalidate/deactivate an ineligible derived reference;
- return idempotent acknowledgement.

Consumer stores local reconciliation record with merge_operation_id, field/aggregate identity, prior reference/snapshot, disposition, resulting aggregate version, actor/automation identity, operation/correlation IDs, reason, timestamp and error/retry state. It does not update Knowledge Core tables. Knowledge Core tracks orchestration acknowledgements only through its own merge status/receipt contract; it does not claim ownership of consumer data.

A consumer may acknowledge `preserved` without rewriting a reference where the historical/current semantics remain valid. A merge is blocked or left NeedsReconciliation if a mandatory consumer cannot establish safe semantics. Compensation must be domain-specific; no generic rollback of other modules.

### 4.6 Knowledge Core records to refine in physical inventory

Candidate fields/structures (not approved DDL):
- `knowledge.merge_operation`: operation_id unique; source/target IDs and pinned versions; decision_ref/snapshot/checksum; actor/reason; state; created/committed/completed timestamps; registry_version/impact_manifest; correlation context.
- `knowledge.merge_consumer_status` (or equivalent child): merge_operation_id, consumer_module, contract/registry version, status, acknowledgement operation_id, resulting reference count or reconciliation summary, last error code and recorded_at. This is orchestration state owned by Knowledge Core, not consumer domain data.
- `knowledge.entity_resolution` (or explicit redirect fields on canonical entity): source_entity_id unique, target_entity_id, merge_operation_id, active_from; resolver enforces one-hop/canonical terminal resolution or cycle-safe traversal. Preserve redirect history append-only; never overwrite old target without a new repair operation.
- `knowledge.entity_transition` / owner-local transition ledger: state changes including merge/retire/restore only where restoration is policy-approved.
- `knowledge.entity_alias`: add actor, operation, reason, created/recorded time and append-only alias change history; never overload it for entity-to-entity redirects.

## 5. Merge impact on typed cross-module references

### 5.1 Global rules

1. Historical reference is immutable: retain original entity_ref, original snapshot/version and event-time meaning.
2. Canonical resolution is a read-time owner contract; it may resolve source → current target but must return both requested ID and resolved canonical ID plus resolution status/version.
3. No consumer silently rewrites foreign keys or typed references.
4. A current mutable reference can be retargeted only by its owning module command, with explicit policy, authorization, new aggregate version and provenance/transition history.
5. Published/editorial/assessment/AI snapshots remain pinned to the exact original source versions. Any new current interpretation creates a new version/snapshot.
6. Consumers without safe merge semantics fail closed and report NeedsReconciliation. Search/public projections are invalidated or rebuilt; they are never authoritative.
7. Alias/redirect resolution must be cycle-safe, deterministic, observable and versioned; unresolved chains are not guessed.

### 5.2 Field-level impact matrix

| Consumer field / module | Default merge disposition | Allowed current-state action | Historical rule / gate |
|---|---|---|---|
| content.content_entity_binding.entity_ref — Content | Preserve original binding first; resolve canonical ID for current navigation. | Owner command may create a new binding/version to target if editorial/content semantics confirm equivalence; deduplicate role collisions explicitly. | Revision snapshots retain original ref. Conflict requires content/editorial review. |
| science scientific_profile_slot / claim_profile / hypothesis_profile refs — Science | Preserve K-04/K-08 canonical reference; Knowledge Core resolver reports merged status. | Do not move a scientific profile to a different node automatically. Explicit Science owner command + KC compatibility check; K-04/K-08 XOR revalidated. | Profile versions and assessment/citation snapshots remain pinned. |
| science.argument_component.claim_profile_ref and evidence_claim_association.claim_profile_ref | Preserve original claim profile and version. | Reassessment/rebinding only through Science command; record rationale and new association/version. | Argument/evidence historical assessment meaning never changes retroactively. |
| science.citation.source_entity_ref / target_kind/ref | Preserve source/target identity and target snapshot. | A new citation revision may reference canonical target if source/author confirms. | Citation snapshot keeps original endpoint and locator; never rewrite. |
| graph.relation.source_entity_ref / target_entity_ref | Preserve endpoints in prior relation versions. | Graph command may create a new relation version with canonical endpoint after endpoint-type validation; detect duplicate/self-loop/type conflict. | Relation history immutable; merge may require relation retirement or human review. |
| editorial.submission.target_kind/ref and target snapshot | Keep submitted target and snapshot unchanged. | Open submission becomes NeedsReview/Conflict or is explicitly re-targeted via a new submission snapshot and editorial decision. | Reviews/decisions remain bound to original snapshot. |
| editorial.publication_event target/revision snapshot | Preserve exact publication history and notice. | New corrected publication snapshot only through Editorial Workflow. | Never retarget historical publication event; retraction/correction policy applies. |
| ingest staging/preview entity refs | Invalidate or mark stale and revalidate against current canonical resolver. | Rebuild preview; apply only after explicit approval of changed mapping. | Import report preserves original mapping and package fingerprint. |
| search source_kind/ref/version | Invalidate stale document and reindex using owner-approved current canonical source. | Projection rebuild only; deduplicate by canonical resolution. | Search document is derived and records source watermark/version. |
| learning.learning_step.target_kind/ref | Preserve path version; mark stale/review where target merge changes learning meaning. | New Learning Path version may retarget after owner review and validation. | Existing progress remains bound to original path/step version. |
| learning.learning_progress.path_ref / step_ref | Preserve historical progress event and original IDs. | Current summary may resolve canonical identity without rewriting event. | User activity is append-oriented; privacy/retention gate applies. |
| ai.ai_job context / ai.ai_suggestion target/context | Preserve context snapshot and all original refs. | Suggestion must be revalidated; stale suggestion may be rejected/expired. Accepted suggestion re-resolves and reauthorizes target command. | Never mutate canonical target due to merge event; AI cannot merge or retarget autonomously. |
| iam.access_grant resource scope (if Knowledge entity scopes are enabled) | Preserve grant target identity; re-evaluate policy. | Explicit IAM command may issue a new grant for target or revoke source grant; no implicit privilege expansion. | Exact scope taxonomy and permission matrix remain ADR-010/open. |
| public_view.public_route_alias | Do not treat as entity_alias. | Owner route resolver may redirect to canonical route after publication/visibility check. | Preserve route history; no bypass of public visibility. |

Before PM-AUD-002 can pass, each row must be reconciled with the final typed-reference registry and exact permission/publishability allowlists. The table above does not approve unresolved TR-OPEN items.

## 6. Versioning contracts

### 6.1 General dimensions — never conflate them

- aggregate_version: monotonic version of one owner aggregate;
- entity/revision/profile/relation version: domain-specific aggregate sequence;
- snapshot_ref + checksum: immutable captured state used by another workflow;
- event schema_version: wire payload shape compatibility;
- content format/schema version: serialization contract (ADR-005);
- AI model/provider/prompt/template/policy/context versions: execution reproducibility;
- application/schema migration version: deployment concern.
These version axes are independent and must not be represented by one generic version integer.

### 6.2 Knowledge Core

- `knowledge_entity` has stable identity and current lifecycle/type; each semantically meaningful change appends `entity_version`.
- `entity_version` snapshot captures node type, canonical identity metadata, lifecycle/merge resolution state and relevant owner-approved attributes, actor, operation, occurred/recorded times, checksum.
- Alias/identifier/redirect history is separately append-only; resolver behavior version is recorded where a snapshot depends on it.
- Version allocation is concurrency-safe per entity; source and target versions are pinned during merge.

### 6.3 Content Management

- `content_item` is stable identity; content revisions are per content item + locale, immutable once frozen.
- Each revision pins canonical body format_code/format_version, body checksum, ordered stable element IDs, asset references and relevant Knowledge bindings.
- Editing a frozen revision creates a new revision; do not update its body/children in place.
- ADR-005 decides Markdown/structured/hybrid payload. This design does not choose it.
- Media asset rights/scan status has owner-local transition history; content revision pins the exact asset identity/version and rights evidence needed for publication review.
- Rendering is derived: renderer version + source revision checksum + output checksum; it never increments canonical content revision.

### 6.4 Scientific Apparatus

- Claim/Hypothesis profile versions are separate monotonic sequences attached to one K-04 slot; the slot invariant remains one authoritative subtype.
- Argument and Evidence each have aggregate version and immutable snapshots; component order/roles and all references are pinned to exact profile versions.
- Evidence–Claim associations have their own version/history and exact claim profile version.
- Evidence assessment is an immutable assessment event/snapshot with method version, assessor, scope (whole Evidence or one component), result, rationale and source version; correction is a new assessment, not overwrite.
- Citation versions pin source identity/profile version, target typed identity + target snapshot/version, locator and context.
- Assessment method and relation taxonomy are versioned reference data; assessment outputs pin the method version.

### 6.5 Editorial Workflow

- Submission cycle and submission snapshot are immutable; each resubmission creates a new snapshot/cycle.
- Review, COI declaration, editorial decision and appeal each pin submission snapshot token/checksum. New review cycle does not rewrite old reviews.
- Publication event pins exact target revision/entity/relation/scientific snapshot, decision, visibility policy version and publication notice.
- Correction/retraction/unpublish is a new publication event and/or new snapshot; prior public history remains preserved subject to privacy/legal policy.
- Editorial snapshot must include all semantically relevant cross-module versions or stable snapshot tokens, not only target_ref.

### 6.6 AI Assistance

- AI job pins scenario/policy version, requester and authorization context, prompt/template version, model/provider/version, tool versions, retrieval context manifest, source aggregate versions/snapshot checksums, locale and generation parameters needed for reproducibility.
- Context manifest is immutable and records the minimum permitted references, version tokens, visibility/ACL decision watermark and data-minimization decision; do not copy unrestricted source bodies by default.
- Suggestion is noncanonical and pins target kind/ref + target version/snapshot, output checksum, provenance and validation result.
- Human accept/reject decision is immutable and references exact suggestion/context version; acceptance re-resolves and reauthorizes before calling owner command.
- If source version, permission or canonical resolution changes before acceptance, suggestion becomes stale and must be revalidated; AI never silently applies to a new target.

## 7. Event contract reconciliation

### 7.1 Event envelope

Each event extends the common operation context with:
- event_id (stable unique event identity);
- event_type (registered, versioned code);
- producer_module;
- aggregate_kind/ref and aggregate_version;
- operation_id, correlation_id, causation_id where applicable;
- occurred_at, recorded_at;
- actor_kind/ref or registered system actor;
- schema_version;
- minimal immutable event-specific payload;
- snapshot_ref/checksum when semantics require exact state.

Producer transaction: authorize → validate → mutate aggregate → append version/provenance/transition → insert producer-local outbox → commit. Consumer transaction: insert unique inbox marker → validate producer/schema/aggregate version → apply local idempotent effect → append local reconciliation/history if required → commit. Delivery remains at-least-once. No distributed transaction/exactly-once claim.

### 7.2 Knowledge Core merge event

`knowledge.entity.merge_committed` payload must contain:
- merge_operation_id and operation_id;
- source_entity_ref + source_version_before/after;
- target_entity_ref + target_version_before/after;
- decision_ref/snapshot checksum and reason_code;
- merge registry version + immutable impact manifest (consumer modules and field-contract families, not arbitrary table names);
- canonical resolution version;
- actor and occurred/recorded timestamps.

It must not include a request for blind bulk rewrite. Consumer response is a separate owner command/acknowledgement with disposition and resulting local aggregate version. Events for `merge_reconciliation_completed` may be emitted by Knowledge Core only when its registered mandatory consumer set has terminal acknowledgements or approved exceptions.

### 7.3 Event inventory alignment

- `knowledge.entity.registered/versioned/alias_changed/merge_committed/retired` remain candidate event families; exact payload schema and transition names remain EVT-OPEN.
- State-change events for other modules must identify the owner transition/aggregate version and not duplicate canonical body.
- `science.profile.changed`, `science.assessment.recorded`, `science.citation.changed` pin exact science aggregate versions and method/source snapshots.
- `content.revision.created/frozen` pin content+locale revision and checksum; lifecycle events refer to owner-local transition.
- Editorial events pin submission/publication snapshots and decision/visibility versions.
- AI events remain suggestion/job lifecycle facts; they do not authorize target mutation.
- Search/Public events are derived projection status, not canonical domain facts.
- Audit integration failure semantics must be explicit per privileged owner command; admin audit remains canonical audit sink and owner transaction must not silently claim an audit event was persisted when it was not.

### 7.4 Required contract tests (design only)

1. Same operation_id replay does not duplicate aggregate mutation, transition, version or event.
2. Same event delivered more than once yields one consumer effect.
3. Consumer rejects unknown producer/event/schema/aggregate kind.
4. Stale aggregate version cannot overwrite a newer local projection.
5. Version gap triggers replay/rebuild/reconciliation, not guessed state.
6. Knowledge Core rejects merge cycles, source=target, stale versions, incompatible types and unauthorized actor.
7. Merge event never rewrites historical typed refs or snapshots.
8. Each typed-reference consumer returns an explicit disposition; mandatory unresolved consumers keep merge in NeedsReconciliation.
9. Relation merge reconciliation checks type/endpoint constraints and duplicate/self-loop collisions.
10. Editorial/AI snapshots remain pinned and stale suggestions/submissions require review.
11. Permission/visibility uncertainty fails closed.
12. Outbox failure rolls back owner aggregate transaction; inbox marker and local effect are atomic.
13. Provenance/transition records link to the correct owner aggregate version and operation context.
14. Version allocation under concurrent commands is monotonic and conflict-safe.

Tests are specified, not executed.

## 8. Owner decisions and remaining gates

**Owner decision:** on 2026-12-17 the owner explicitly approved the proposed principles CD-OPEN-001..010 ("да"). All ten decisions are Accepted as design principles. They authorize updating the physical inventory and dictionary, but do not constitute acceptance of the complete physical model or authorize SQL/DDL/migrations.

| ID | Accepted owner decision | Implementation consequence |
|---|---|---|
| CD-OPEN-001 | Merge reaches Completed only after every mandatory consumer family has a terminal disposition; otherwise NeedsReconciliation. | Persist required impact manifest and per-consumer reconciliation status. |
| CD-OPEN-002 | Default merge compatibility is exact same node type K-01..K-09; cross-type merge is prohibited unless a separately reviewed compatibility rule is approved. | Validate source/target node_type equality at Knowledge Core command boundary. |
| CD-OPEN-003 | No direct unmerge or restoration of the merged source. Corrections require a new compensating/repair operation with complete history. | Preserve source redirect and merge history; no destructive rollback. |
| CD-OPEN-004 | No automatic retargeting of consumer references. Every mutable reference change requires an explicit command from its owning module and a new version. | Preserve historical refs; require owner-local reconciliation and per-field policy. |
| CD-OPEN-005 | Lifecycle vocabularies remain module- and aggregate-specific; no universal state enum. | Each module constrains aggregate_kind and transition semantics in its own ledger. |
| CD-OPEN-006 | Use owner-local transition ledgers, not one global history table. A module-local ledger may cover a finite allowlist of its aggregate families. | Add one constrained state_transition structure per domain schema where stateful aggregates exist. |
| CD-OPEN-007 | Operation/actor/time context is the baseline for attributable history; source/method/tool/version/checksum/reason/decision are required conditionally by semantics. | Store common context on owner-local transitions and provenance-bearing records; no universal provenance table. |
| CD-OPEN-008 | Merge eligibility fails closed for published, retracted, protected, legally held or otherwise policy-unclear entities until the relevant owner policy authorizes it. | Knowledge Core preflight checks owner-provided eligibility; unresolved policy blocks merge. |
| CD-OPEN-009 | AI context and cross-module editorial snapshots use immutable manifests with exact source version tokens and checksums where required. | Persist immutable context/snapshot manifests; stale source/permission/canonical resolution requires revalidation. |
| CD-OPEN-010 | Knowledge Core may track consumer reconciliation receipts/status for orchestration only; consumer domain data remains consumer-owned. | Add Knowledge Core merge_consumer_status; consumer performs and records its own domain changes. |

Remaining gates are not implicitly closed: TR-OPEN-001..008, EVT-OPEN-001..008, ADR-005, ADR-009, ADR-010 and LDM-OPEN-011. These decisions do not select a database engine, canonical content format, permissions matrix or retention/erasure policy.

## 9. PM-AUD-005 disposition and implementation sequence

This design addresses the conceptual corrective gaps but does not by itself close PM-AUD-005. Required follow-through:
1. CD-OPEN-001..010 were explicitly approved by the owner on 2026-12-17 and recorded in §8.
2. Owner-approved structures and field contracts were materialized in PHYSICAL_DATA_MODEL.md 0.7.0 and PHYSICAL_DATA_DICTIONARY.md 0.3.0.
3. The ER registry and lifecycle/provenance matrix were extended; exact 104/104 table IDs and field lists were statically reconciled.
4. Complete per-field typed-reference allowlists and owner commands remain open under TR-OPEN-001..008.
5. Exact event producer/consumer edges, payload schemas, idempotency, merge acknowledgements and audit/recovery semantics remain open under EVT-OPEN-001..008.
6. Complete aggregate-specific state machines, allowed transitions/permissions and provenance required/optional applicability must be specified and checked against module contracts.
7. Re-run PM-AUD-005 and the full physical audit; no DDL until overall audit Passed and physical model separately accepted.

Current result: CD-OPEN-001..010 Accepted by owner; 14 corrective structures materialized; 104/104 table IDs and field lists statically reconciled. PM-AUD-005 remains Partially Addressed due to remaining state-machine, provenance applicability, resolver, typed-reference, event and runtime-enforcement gaps; overall physical audit remains NOT PASSED.


### 4.7 Owner decision LSM-XW-004 — exact lifecycle and guards

**Allowed entity transitions**
1. ∅ → Active (register): fixed K-01..K-09 node type, stable identity, authorized create capability and creation provenance.
2. Active → Protected (protect): authorized protection capability; non-empty reason code; expected aggregate version; decision/context reference when protection is based on a formal hold or governance decision.
3. Protected → Active (unprotect): only the authority that imposed the protection (or its explicitly authorized successor) may release it; release decision/reason and expected version are mandatory. Any still-effective independent hold keeps the operation denied.
4. Active → Retired (retire): only in the same Knowledge Core local transaction that completes an approved retire_operation after policy/hold and mandatory consumer gates pass. Set retired_at and append the entity transition/version atomically.
5. Active → Merged (merge_source): only in the same Knowledge Core local transaction that commits the approved merge and activates entity_resolution. Source and target differ; node types match by default; target is canonical Active; no cycle or active competing operation; both versions are rechecked.

No other entity transition is allowed. Protected cannot be retired or merged directly. It must be released first, and release cannot override a legal/privacy/safety hold. Retired and Merged cannot return to Active. A merge target cannot be Protected, Retired or Merged.

**Retirement without a Retiring entity state**
- Proposed/Approved retirement does not alter the entity lifecycle.
- When retire_operation enters Applying or NeedsReconciliation, Knowledge Core treats the entity as operation-locked: reject conflicting edits, merge, duplicate resolution changes, new bindings and publication-affecting mutations that could invalidate the pinned impact manifest. The entity lifecycle remains Active.
- Only successful operation completion changes Active→Retired and sets retired_at. A failed/rejected/cancelled pre-apply operation leaves entity lifecycle unchanged. Exact operation failure/retry/receipt state machine is LSM-XW-006 and is not invented here.
- The lock is enforced by Knowledge Core command/resolver checks against its own retire_operation record; it is not a new lifecycle state or cross-module lock table.

**Resolver and field semantics**
- Active: resolves to itself; eligible for new owner-validated references.
- Protected: resolves to itself but is protected; new bindings/public exposure fail closed until policy explicitly permits them. Protection is not an access grant.
- Retired: resolves to itself as historical identity; no new canonical binding/publication.
- Merged: resolves through exactly one active entity_resolution to the canonical target; resolver returns both requested source ID and resolved canonical ID, source state, resolution status and resolution version. The active target must itself be canonical Active. No cycles, chains or target redirects are accepted at merge commit.
- Historical references retain their original requested ID and snapshot. Consumers resolve current canonical identity only through their registered field-specific owner contract; no blind cross-module rewrite.
- retired_at is non-NULL iff lifecycle_state = Retired; it remains NULL for Active, Protected and Merged. Transition history records actor, reason, decision and immutable context where required.

These guards are a documentary design baseline. Exact permission-to-role mapping remains ADR-010; typed-reference allowlists remain TR-OPEN-001..008; event/cache behavior remains EVT-OPEN-001..008; privacy/legal hold/retention remains subject to LDM-OPEN-011. No DDL or runtime enforcement is implied.


## 8. LSM-XW-005 accepted identity-adjunct design (2026-12-18)

Owner accepted the proposed state/uniqueness model for entity_alias, external_identifier and duplicate_candidate. The contracts and future tests are normative at design level as recorded in PDM §21.5, dictionary §4.8, lifecycle state machines §11 and crosswalk §12. They preserve canonical entity identity, separate public routing, prohibit implicit merge, preserve terminal history and require fail-closed handling of collisions/ambiguous resolution.

No additional table is approved. Do not silently add physical columns for alias normalization version, provider uniqueness scope, evidence snapshot or supersedes_candidate_id. Reconcile each field against the 104-table inventory and owner module contracts before physical materialization. No DDL, migration or test execution is authorized or claimed.



## 9. LSM-XW-006 — accepted operation recovery and owner-local receipt contract (2026-12-18)

Owner accepted: (A) use the common owner-local durable receipt principle for retirement, with no dedicated retire receipt table; (A) Failed is terminal, recoverable work stays in NeedsReconciliation, and post-Failed correction requires compensation.

Merge and retire operations share the state vocabulary Proposed, Approved, Applying, NeedsReconciliation, Completed, Rejected, Cancelled, Failed, with explicit legal edges in the lifecycle state-machine registry. NeedsReconciliation is the only recovery state for partial/uncertain effects. Transient failures, unavailable consumers, timeouts and unknown commit outcomes must not be classified as Failed. Failed is allowed only after controlled reconciliation proves terminal unrecoverability and records safe reason/evidence. No Failed→Applying transition exists.

Every mandatory consumer/reference family in the pinned impact manifest must produce a durable receipt from its own module. Receipt disposition is Preserved, RetargetedInNewVersion, ReviewRequired, Invalidated or NotApplicableApproved. ReviewRequired requires a separately tracked owner-assigned obligation; NotApplicableApproved requires explicit authorized decision evidence. Missing, stale, ambiguous, Blocked or Failed receipt is nonterminal. Consumer writes its own effect, inbox marker and receipt atomically; Knowledge Core validates receipt and owns orchestration only. Existing owner-local reconciliation/inbox/aggregate-history mechanisms are used; no dedicated retire receipt table, shared/global receipt table or new table is introduced. Exact physical field placement remains subject to field-level reconciliation.

Merge completion requires atomic source merge/resolution plus all mandatory receipts or explicit owner-approved exceptions. Retirement completion requires all mandatory receipts, no effective protection/independent hold, and a single Knowledge Core transaction that sets entity Active→Retired, retired_at and retire_operation Completed with transition/version/provenance. In-flight Applying/NeedsReconciliation locks the entity while its lifecycle remains Active.

Stable operation_id + same payload is idempotent; same ID + different payload is rejected. Consumer acknowledgement IDs are idempotent. Producer aggregate + transition/version + outbox and consumer inbox marker + local effect + receipt are each atomic within their own local transaction. Delivery is at-least-once; no distributed transaction/exactly-once claim. Retry from NeedsReconciliation revalidates current versions/authorization and processes only missing/retryable effects. Cancel is permitted only before any consumer effect may have committed. After Failed or Completed, correction uses a new compensating operation; history and receipts remain immutable.

Future suites CT-KNOW-05..07 are expanded in the lifecycle state-machine and crosswalk documents. This closes LSM-XW-006 at design level only; no DDL, runtime behavior or tests are claimed. EVT-OPEN-001..008, TR-OPEN-001..008, ADR-009/010 and LDM-OPEN-011 remain separate gates.



## 10. LSM-XW-007 — orthogonal media safety, rights and availability (2026-12-18)

Owner selected contextual availability (option A). The former single media_asset state machine is replaced at design level by independent scan assessment, rights decision and asset lifecycle dimensions plus a derived contextual availability result.

- Scan statuses: Pending, Scanning, Passed, Failed, Error, Stale. Results immutable and bound to exact checksum and scanner/policy version; only current Passed clears safety gate. Error/timeout/missing scanner is not safe. Changed bytes/policy make old result Stale; new assessment does not overwrite history.
- Rights statuses: Unknown, PendingReview, Granted, Restricted, Denied, Revoked, Expired. Versioned/evidenced scoped decisions. Denied/Revoked/Expired terminal for that decision version; reconsideration creates a new evidenced version. Rights never inferred from scan.
- Asset lifecycle: Active/Retired. Retired terminal. Quarantine is ingestion/storage handling, not lifecycle.
- Availability is per typed use_context and is derived, not independently written or persisted as one global media_asset state. States: Available, Restricted, Pending, Unavailable. Hard deny/hold→Unavailable; otherwise missing/indeterminate required evidence→Pending; otherwise conditional permission→Restricted; otherwise Available. Hard deny wins over Pending. Restricted requires explicit enforceable limitations and a caller/context satisfying them.
- Evaluation inputs include checksum-bound current scan result, rights decision/scope, lifecycle, storage retrievability/integrity, holds, usage purpose and policy/context version. Purpose is mandatory; audience/territory/channel/transformation/time apply when specified by rights evidence. Resolve typed contexts through finite approved registry; no free-text bypass.
- Rights revocation blocks every context relying on that decision immediately; security threat and changed checksum invalidate the prior safety result; storage loss blocks availability. No rights/scan/lifecycle history is erased.
- content_asset_reference activation and serving evaluate its actual usage_role/context. No automatic blanket cascade or rewrite of frozen revision. Serving/render/publication rechecks availability; owner modules invalidate/rebuild projections.

No new tables, columns, or context-registry physical schema are approved by this decision. Existing media_asset candidate fields rights_state/scan_state are semantically superseded by rights_status/scan_status; availability_state is a derived contextual result, not a global stored column; lifecycle_state narrows to Active/Retired. Exact evidence/version/context field mapping requires field-level reconciliation before physical materialization. Future CT-CONT-03/04 defined; not executed. LSM-XW-007 Addressed at design level only.

## 11. P-01 corrective design — content, science and graph (2026-12-18)

Owner-approved A decisions: (1) Frozen belongs only to content_revision, immutable/no thaw; correction creates new revision; one active line per content+locale; exact snapshot token pins revision/version/checksum/locale/reference manifest; Editorial alone controls unpublish/retract. (2) Scientific lifecycle, epistemic/evidence/consensus and Editorial publication are independent; Argument Complete is structural Premise+Conclusion only; Evidence assessment is separate/versioned; Evidence–Claim association is independent and pins both endpoints; Source Verified is identity/provenance only, no trust score. (3) Fixed eight relation groups; taxonomy changes require owner decision/new version; Graph sole owner; relation type semantic versions immutable; deprecation/retirement blocks new use without mass rewriting.

No new tables/columns, branch registry, trust score, global assessment registry or taxonomy store approved. Reconcile snapshot/lineage, association/assessment scope and taxonomy version pins before materialization. No DDL/migrations.



## 12. P-02 — Editorial Workflow corrective contract (2026-12-18)

Owner accepted LSM-XW-011..013, option A throughout. Existing Editorial-owned aggregates remain authoritative; no parallel workflow or global registry is introduced.

- Submission state codes and legal transitions are normative in PDM §26.1 and lifecycle state machines §16. Display labels are presentation-only. Return from triage/review uses ChangesRequested. Resubmission retains submission identity, creates a new review cycle and pins a new exact frozen revision/snapshot. Assignments are not reopened.
- Appeal has immutable decision outcome Uphold/ReopenReview/Remand. Uphold leaves the original decision; ReopenReview starts a new review cycle; Remand returns the case to an authorized editor. No appeal outcome directly publishes. One appeal per immutable decision version; terminal appeal is not reopened.
- Each publication_schedule identity represents one execution attempt. Retry creates a new attempt identity; Failed/Cancelled remain terminal. Republish after Unpublished is explicit and creates a new publication event/snapshot. Retracted is terminal.
- Emergency unpublish is a distinct privileged Editorial operation with immediate fail-closed visibility suppression, reason, actor, timestamp, operation identity, durable audit and mandatory post-incident editorial review. It never auto-republishes. Exact capability key remains ADR-010; synchronous event/cache boundary remains EVT-OPEN-006.

No new table, column, global attempt/appeal registry, global history store or cross-module FK is approved. Mapping appeal outcome, review cycle/snapshot linkage, attempt lineage and post-review obligation to existing owner-local fields/mechanisms is a required field-level reconciliation task before physical materialization. This is design-only; no DDL, migration or runtime tests.

## 13. P-03 Import & Data Quality corrective contract

All five P-03 owner decisions are accepted, option A throughout. Import retry preserves the same job/operation identity and resumes from the last confirmed checkpoint; confirmed owner operations are not replayed and only unconfirmed idempotent commands may retry with the original key. Cancel/reject is allowed only before Applying; after the boundary a stop request halts new dispatch and requires reconciliation, not global rollback. Each owner persists its own durable receipt; Import stores only reconciliation summaries and never writes foreign data. Staging recovery requires matching owner evidence, with same-key retry only after confirmed no-effect. Reported requires final accounted results, no unresolved reconciliation/conflicts, exact package/preview binding and a complete immutable report.

No new tables/columns, central receipt registry, cross-module FK or event schema is approved. Exact receipt evidence/field mapping remains open. LSM-XW-014 is addressed at design level only; physical audit NOT PASSED and no DDL/migration/runtime test is authorized.

## P-04 corrective lifecycle design

The accepted Search/Learning/AI/Public/Administration decisions refine existing owner aggregates without changing module ownership. Search resumes only unconfirmed indexing work and never rewrites immutable configuration history. Learning path version availability gates steps without cascading step state or rewriting learner progress. AI job lifecycle is a finite edge list, while provider/tool invocation outcomes are independent owner-local facts; unknown effects block unsafe retry. Public rebuilds are distinct attempts and only current, visibility-valid projections are served. Administration accepts execution only from a matching domain-owner receipt and retains append-only audit history.

The design deliberately does not introduce invocation, build-attempt, receipt, or status tables/columns. Their mapping to existing approved structures is a field-level reconciliation task. No cross-module persistence access is introduced.
