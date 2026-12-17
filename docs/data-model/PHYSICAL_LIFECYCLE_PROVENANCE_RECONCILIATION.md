# AZH — построчная сверка provenance, lifecycle, aliases, merge и versioning

**Документ:** AZH-PHYSICAL-LIFECYCLE-PROVENANCE-RECONCILIATION  
**Версия:** 0.1.0  
**Дата:** 2026-12-17  
**Статус:** Draft — first reconciliation pass; not an acceptance artifact  
**Основание:** PHYSICAL_DATA_MODEL.md 0.3.0; PHYSICAL_DATA_DICTIONARY.md 0.1.0; PHYSICAL_INTEGRITY_MATRIX.md 0.3.0; LOGICAL_DATA_MODEL.md 0.3.0; MODULE_CONTRACTS.md 1.0.1; REQUIREMENTS.md 1.0.0; WORKFLOWS.md 1.0.0.

## 1. Назначение и границы

Документ начинает построчную сверку пяти сквозных аспектов по всем 12 доменным модулям: provenance, lifecycle, aliases, merge и versioning. Он отделяет подтверждённые решения от пробелов физического отображения. Это статический анализ документов, не проверка БД или runtime.

Aliases и merge не являются универсальными функциями каждого модуля: канонические entity aliases и entity merge принадлежат Knowledge Core. Route aliases принадлежат Public Experience и не должны смешиваться с aliases канонических сущностей. Для остальных модулей проверяется явная неприменимость либо наличие собственного эквивалентного процесса.

Privacy/legal gate LDM-OPEN-011 остаётся открытым. Этот документ не определяет retention, erasure, anonymization, legal hold, backup expiry или каскадное удаление. ADR-009 и ADR-005 остаются Open. SQL/DDL/migrations не создаются.

## 2. Нормативные правила сверки

1. Канонический aggregate owner хранит собственные provenance и lifecycle records; централизованный audit не подменяет предметную историю.
2. Actor references должны различать user/service/system и сохранять стабильную идентичность субъекта действия.
3. Provenance описывает происхождение/основание конкретной записи или версии; audit описывает факт действия. Эти записи связаны, но не взаимозаменяемы.
4. Version number scoped to aggregate and allocated concurrency-safely. Immutable history rows не перезаписываются.
5. State transition хранит from/to, actor, occurred/recorded time и reason, когда переход влияет на полномочия, достоверность, публикацию или доступность данных.
6. Valid time и recorded time различаются там, где модель поддерживает ретроспективную/временную семантику; не добавлять bitemporal поля механически ко всем таблицам.
7. Stable IDs не меняются при rename, move, merge или reclassification.
8. Merge — подтверждаемая доменная операция, не DELETE и не автоматическая дедупликация; исходный ID и его ссылки остаются разрешимыми.
9. Cross-module refs разрешаются владельцем через contract; никакой прямой cross-schema FK или silent retargeting.
10. Derived projections сохраняют source identity/version/visibility watermark и перестраиваются из канонического источника.
11. Retention/erasure поведение остаётся Deferred до privacy/legal decision.

## 3. Сверка по 12 модулям

| Модуль / owning schema | Provenance: текущее отображение и необходимая сверка | Lifecycle: текущее отображение и необходимая сверка | Versioning | Aliases / merge |
|---|---|---|---|---|
| Identity & Access / iam | user/service actor, grantor, credential/session issuer и policy change должны быть трассируемы; admin.audit_event — отдельный cross-cutting audit, не замена IAM history. Не хватает явной модели истории изменения ролей, permissions, grants и policy assignments. | account/session/grant/policy states обозначены, но полный transition history и причины revoke/disable не определены. | role/access_policy имеют version_no; immutable policy snapshot и правила изменения grants требуют явной спецификации. Session versioning не требуется без предметного основания. | Canonical entity alias/merge неприменимы. Subject/target/scope references — typed identity refs, не aliases. |
| Knowledge Core / knowledge | Основной владелец canonical identity, entity history, external identifiers, duplicate evidence, merge decision и retirement reason. Нужна явная связь entity_version snapshot с provenance basis и операциями rename/reclassify/merge/retire. | knowledge_entity.lifecycle_state + retire_operation присутствуют; transition history отдельной таблицей пока не названа. Требуется определить допустимые переходы, resolver behavior для retired/merged entities и сохранение исторических ссылок. | entity_version UNIQUE(entity_id, version_no), immutable snapshot/checksum; concurrency-safe allocation и coverage полей snapshot требуют проверки. | entity_alias — canonical aliases/redirects; merge_operation — source→target, source != target, decision/actor/time. Нужны uniqueness, alias chain/cycle resolution, canonical target resolution, conflict policy и audit/provenance. |
| Content Management / content | content_revision author/time/checksum и content_asset rights/source/scan отражены; provenance конкретного body/element/binding и происхождение импортированного/локализованного материала требует детализации. | content_item lifecycle и revision freeze_state есть; полный state machine content/revision, supersession/withdrawal и связи с editorial publication state должны быть разделены. | content_revision scoped by content+locale+revision_no; immutable after freeze. content_body payload зависит от ADR-005. Renderer output — rebuildable projection, привязанный к source checksum. | Entity alias/merge неприменимы. Перемещение/переименование главы — структурная операция, не entity merge; route alias — Public Experience. |
| Epistemic & Scientific Apparatus / science | Evidence/citation provenance, assessment method/version, assessor, rationale и source locator частично отражены. Требуется row-level contract для provenance на argument/evidence components, evidence-claim associations, assessments и source profile; отсутствие locator должно быть явным. | claim/hypothesis/argument/evidence/profile/assessment states требуют разделения и явных transition semantics; нельзя смешивать epistemic status, evidence quality, consensus и editorial state. | Profile version, assessment method version, evidence/argument record version и association version отражены неравномерно; immutable assessment snapshots и exact referenced method version должны быть проверены. | Canonical aliases/merge неприменимы; Source identity принадлежит Knowledge Core, S-06 — только профиль. Переезд/слияние источника выполняется через Knowledge Core. |
| Graph & Relations / graph | relation_provenance и rationale привязаны к relation_version; требуется точный перечень provenance kinds, actor/method/source semantics и endpoint snapshot policy. | relation state/retirement и relation type state есть; lifecycle transition history и endpoint invalidation/revalidation при изменении canonical entity требуют уточнения. | relation_version immutable, scoped by relation/version; relation_type versioning и snapshot of type semantics need explicit consistency rule. | Canonical aliases/merge неприменимы. Endpoint refs должны продолжать разрешаться после entity alias/merge через Knowledge Core; relation records не переписываются молча. |
| Editorial Workflow / editorial | submission snapshot, review, decision rationale, actor, publication_event и notice дают provenance цепочки решения. Нужна единая связь всех этапов с точной content/entity revision, policy/assignment snapshot и audit correlation. | Workflow states описаны в WORKFLOWS; физические таблицы не показывают полную state-transition ledger для submission, assignment, publication, appeal и schedule. | Snapshot token/checksum фиксируется; resubmission — новый snapshot; publication event указывает точную revision. Нужны version semantics для decision/notice/schedule только если они редактируемы. | Entity alias/merge неприменимы. Merge цели submission должен блокироваться или проходить явную reconciliation; не перенаправлять snapshot задним числом. |
| Import & Data Quality / ingest | Package fingerprint, manifest, validation, approval, reconciliation и import_report формируют provenance импорта. Требуется связать каждую применённую domain command с import_job/record/operation ID и результатом owner command. | Import job state machine задан; staging/preview/approval/apply/reconciliation/report records отражены. Полная история переходов и retry attempts / terminal outcome ещё не выделены явно. | Manifest schema version, preview_version, report_version присутствуют; import package/schema version нельзя смешивать с application/schema/content version. | Canonical aliases/merge не принадлежат importer. Import может предлагать duplicate candidates, но merge только через Knowledge Core command с отдельным подтверждением. |
| Search & Discovery / search | search_document source_kind/ref/version, visibility и locale дают source lineage; требуется index operation ID, source event/version, rebuild generation и invalidation reason для диагностики. | indexing_job state/attempts/schedule отражены; deindex/rebuild/lag lifecycle и tombstone visibility handling требуют точной схемы. | search_config_version и source_version есть; out-of-order updates должны отбрасываться по monotonic source version. Индекс — disposable projection. | Aliases могут индексироваться как поисковые terms, но canonical alias resolution принадлежит Knowledge Core; merge не меняет canonical identity индекса без owner event. |
| Learning / learning | learning path/step target refs и progress events отражают контекст; provenance изменения path/step, curator, source snapshot и user progress action нуждается в явной фиксации. | path/step lifecycle и progress states существуют частично; удаление/скрытие target должно fail-closed и не раскрывать progress metadata. | learning_path.version_no есть; step snapshot/path version при записи progress не определён достаточно явно. Progress event append-only, current progress — проекция/сводка. | Entity alias/merge неприменимы; target resolution через owner contracts. При merge target resolver может canonicalize future reads, но historical progress должен сохранять первоначальный stable target ref/snapshot. |
| AI Assistance / ai | ai_job, scenario, tool invocation, suggestion provenance и human decision отражены в каталоге/контрактах; нужно зафиксировать точные context refs + versions, model/provider/scenario/prompt/template/tool versions, data-class policy decision и human decision linkage. | Job/suggestion/validation/review outcome states требуют отдельной lifecycle history; rejected/expired suggestions не должны становиться canonical writes. | scenario version и tool version отражены; model/prompt/template/context versions должны быть provenance fields, не только свободный payload. Suggestion versioning semantics требуют определения. | Aliases/merge неприменимы. AI может предложить merge, но только Knowledge Core owner command и отдельное human approval могут выполнить его. |
| Public Experience / public_view | Projection source refs/version, publication snapshot, visibility version и generation time отражены; нужно сохранять projection build ID, source watermark и причины invalidation. | Projection lifecycle (building/active/stale/invalidated) и route alias redirect states требуют точной схемы; public reads fail-closed на stale private state. | Projection version/source version и composition version должны быть раздельны; route alias resolution versioned only if behavior changes. | public_route_alias — URL/route redirect, не canonical entity_alias. Merge entity может породить/обновить route mapping только по событию Knowledge Core + policy, не меняя исторический target silently. |
| Administration & Audit / admin | admin.audit_event — централизованная append-only запись actor/action/subject/outcome/reason/correlation; audit target refs должны быть retirement-safe. Не переносить сюда owner provenance/lifecycle. | Governance request lifecycle и audit access request lifecycle требуют явных переходов; audit event immutable. | Admin settings имеют schema version; audit event schema version/payload compatibility и governance decision versioning требуют фиксации. | Canonical aliases/merge неприменимы. Admin governance не вправе напрямую изменять alias registry или merge entities; делегирует Knowledge Core. |

## 4. Поперечные пробелы и необходимые corrective actions

| ID | Finding | Severity | Требуемое действие | Gate |
|---|---|---|---|---|
| LPR-001 | Не для каждого агрегата явно определено, какие поля provenance обязательны, optional или not applicable. | High | Составить aggregate-by-aggregate provenance field matrix: actor, source/context, method, source version/snapshot, rationale, recorded/valid time, operation/correlation ID. | PM-AUD-005 |
| LPR-002 | Lifecycle state и transition history неравномерно представлены; наличие state column не доказывает сохранение переходов. | High | Для каждого stateful aggregate перечислить states, commands, actor/permission, reason, event/history record и terminal/reopen rules; явно отметить derived state. | PM-AUD-005 |
| LPR-003 | Version semantics неодинаковы и местами не связаны с immutable snapshot или owner aggregate. | High | Определить version scope, monotonic allocation, immutable fields, snapshot checksum and referenced-version rules for each versioned aggregate. | PM-AUD-005 |
| LPR-004 | Entity alias, public route alias и external identifier нуждаются в чётком разграничении и resolver contract. | High | Утвердить owner-specific namespaces, uniqueness, normalization, redirect chain/cycle behavior, merge conflict handling and historical resolution. | PM-AUD-005 |
| LPR-005 | Merge operation описана на уровне Knowledge Core, но полный эффект для external typed references, graph, content bindings, citations, editorial snapshots, search/public projections и learning history не специфицирован. | High | Создать merge impact/reconciliation matrix; preserve source ID and historical refs; prohibit silent rewrite; require idempotent owner commands and audit. | PM-AUD-005 |
| LPR-006 | Retire/withdraw/unpublish/disable/revoke/expire/merge имеют разные семантики, но lifecycle vocabularies могут быть ошибочно объединены. | Medium | Разделить domain state machines и определить resolver/public visibility behavior for each terminal state. | PM-AUD-005 |
| LPR-007 | Central audit и owner-local provenance/lifecycle records не имеют общей обязательной correlation envelope. | Medium | Определить shared logical envelope (event/operation/correlation IDs, actor kind/ref, occurred/recorded time) without centralizing domain ownership. | PM-AUD-005 |
| LPR-008 | Privacy/legal retention and erasure affect all lifecycle and projection paths. | Deferred | Оставить policy and numeric durations unresolved; выполнить impact analysis после отдельного legal/privacy decision. | LDM-OPEN-011 |

## 5. Уточнения, которые считаются подтверждёнными

- Knowledge Core owns canonical entity identity, aliases, duplicate candidates, merge and retire records.
- Stable entity IDs survive rename, move, merge and reclassification.
- Merge preserves source IDs as aliases/redirects and does not lose references.
- Content has one canonical versioned source; HTML/search/public renderings are derived.
- Frozen/published content revisions remain immutable.
- Science owns scientific profiles/assessments/provenance; canonical Source identity K-07 remains in Knowledge Core.
- Graph owns relation types, eight relation groups, relation versions and relation provenance.
- Editorial decisions and publication events preserve exact revision/snapshot and rationale.
- Import is staged, fingerprint-bound, idempotent and does not publish.
- Search/graph/public projections are derived and rebuildable.
- AI output remains suggestion until human acceptance and owner command.
- Administration & Audit owns canonical append-only audit events; owner modules retain their provenance and lifecycle data.

## 6. Не подтверждено / не закрыто

- Complete row-level provenance field inventory for every aggregate/table.
- Complete lifecycle transition ledgers and state-machine-to-table mapping.
- All versioned aggregate scopes, immutable snapshots and concurrency rules.
- Full alias resolver/redirect cycle/conflict behavior.
- Full merge impact matrix across all typed-reference consumers and projections.
- Shared correlation envelope and event contract details.
- Privacy/legal retention, erasure, anonymization and legal-hold policy.
- Database-specific enforcement, trigger behavior and concurrency tests.

## 7. Следующие шаги

1. Expand this draft into a row-by-row matrix keyed by each physical aggregate/table, not only module.
2. Reconcile merge impact against the final typed-reference allowlists and each owner contract.
3. Link lifecycle transitions to the event inventory for Outbox/Inbox; do not invent events before owner commands and state transitions are enumerated.
4. Update PHYSICAL_DATA_MODEL, dictionary, integrity matrix and audit dispositions only after each change is cross-checked.
5. Re-audit PM-AUD-001–012. Overall status remains NOT PASSED until every blocking finding has objective evidence.

**Запрет:** этот документ не разрешает SQL/DDL/migrations и не является приёмкой физической модели.
