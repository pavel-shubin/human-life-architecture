# HLA — бэклог

**Версия:** 1.0.55  
**Дата:** 2026-12-18

## Этап 1 — аудит проекта

| ID | Задача | Приоритет | Статус |
|---|---|---|---|
| HLA-AUD-001 | Проверить навигацию четырёх статей первой главы | High | Done — дефект HLA-DEF-001 подтверждён, не исправлен |
| HLA-AUD-002 | Проверить темы и навигацию | High | Done — пользователь сообщил успешную проверку |
| HLA-AUD-003 | Проверить карточки авторов, Escape и focus | High | Done — пользовательская проверка успешна; формальный WCAG audit не заявлен |
| HLA-AUD-004 | Проверить настройки чтения/persistence | High | Done — пользовательская проверка успешна |
| HLA-AUD-005 | Проверить редактор/сохранение/export | High | Done по пользовательскому результату; round-trip риски сохранены |
| HLA-AUD-006 | Проверить keyboard navigation/accessibility | High | Done по пользовательскому результату; формальная сертификация не заявлена |
| HLA-AUD-007 | Проверить безопасность локального черновика | High | Done по пользовательскому результату; независимый penetration test не заявлен |
| HLA-AUD-008 | Сформировать реестр findings/evidence | High | Accepted |
| HLA-AUD-009 | Сохранить оригинальный ZIP и импортировать дерево | High | Verified in GitLab; byte-identical comparison не выполнен |
| HLA-AUD-010 | Подготовить отчёт и принять этап 1 | High | Accepted 2026-12-17 |

Этап 1 принят с ограничениями. См. docs/audit/DEFECT_REGISTER.md и docs/audit/STAGE_01_ACCEPTANCE.md.

## Этап 2 — архитектурная спецификация

| ID | Задача | Приоритет | Статус |
|---|---|---|---|
| HLA-ARCH-001 | Сверить подтверждённую базу пяти архитектурных пакетов | High | Partially verified — подробные оригиналы не обнаружены; реконструкция не выдаётся за оригинал |
| HLA-ARCH-002 | Определить цели, границы, акторов и внешние взаимодействия | High | Draft complete; re-audit |
| HLA-ARCH-003 | Сформировать FR/NFR и критерии проверки | High | 25 FR / 20 NFR; row-level traceability; re-audit |
| HLA-ARCH-004 | Определить слои, 12 модулей, ownership и contracts | High | Draft complete; re-audit |
| HLA-ARCH-005 | Описать deployment, security, data and integration views | High | Draft complete; re-audit |
| HLA-ARCH-006 | Устранить/диспозиционировать ARCH-FND-001..011 | High | Re-audit in progress |
| HLA-ARCH-007 | Подготовить ADR и open decision register | High | ADR-001..016 reconciled; some technical details Open |
| HLA-ARCH-008 | Повторный аудит, отчёт и пакет приёмки | High | In Progress |

### Артефакты этапа 2

- docs/architecture/ARCHITECTURE_SPECIFICATION.md
- docs/architecture/MODULE_CONTRACTS.md
- docs/architecture/DOMAIN_MODEL.md
- docs/architecture/WORKFLOWS.md
- docs/architecture/SECURITY_DEPLOYMENT.md
- docs/architecture/REQUIREMENTS.md
- docs/architecture/TRACEABILITY.md
- docs/architecture/QUALITY_AND_ACCEPTANCE.md
- docs/architecture/ADR/README.md
- docs/architecture/ARCHITECTURE_AUDIT.md
- docs/architecture/OWNER_DECISIONS.md

### Критерии завершения

См. docs/architecture/QUALITY_AND_ACCEPTANCE.md. Все high findings должны быть закрыты документально или иметь явную владельческую disposition с ответственным этапом; повторный аудит должен подтвердить полноту и согласованность; требуется явная приёмка владельца.

## Последующие этапы

Этапы 3–16 сохраняют порядок из docs/project/ROADMAP.md. Реализация не начинается до приёмки этапа 2.


## Обновление 2026-12-17 — повторный аудит и пакет приёмки

- Архитектурный комплект 1.0.0 сформирован: 12 модулей/contracts; domain model; editorial/import/search/graph/AI workflows; deployment/trust boundaries; 25 FR и 20 NFR; полная трассировка; ADR-001..016.
- Повторный документарный аудит выполнен; ARCH-FND-001..011 получили disposition в ARCHITECTURE_AUDIT.md.
- Создан docs/architecture/STAGE_02_ACCEPTANCE.md — Ready for owner acceptance.
- HLA-ARCH-008: Ready for owner acceptance; ожидается явная приёмка.
- Этап 2 не переводится в Accepted автоматически. Этап 3/программирование не начинать до решения владельца.


## Обновление 2026-12-17 — приёмка этапа 2 и старт этапа 3

- Этап 2 принят владельцем; пакет `docs/architecture/STAGE_02_ACCEPTANCE.md` обновлён до Accepted.
- Архитектурные задачи этапа 2 закрыты как проектный этап; открытые технические решения остаются назначенными соответствующим этапам.
- Активирован этап 3 «Модель данных».
- Новые задачи этапа 3: инвентаризация доменных сущностей; логическая ER-модель; физическая модель-кандидат; модульное владение таблицами и контракты; ограничения целостности и индексы; версии/provenance/audit; сравнение формата канонического контента; миграции; тестовые сценарии; аудит и пакет приёмки.
- Production implementation не начинается до завершения необходимого проектирования и проверок.


## Обновление 2026-12-17 — каталог доменных сущностей

- Создан `docs/data-model/ENTITY_CATALOG.md` версии 0.1.0 Draft.
- Следующие задачи: сверить каталог с 25 FR/20 NFR и 12 module contracts; устранить неоднозначности Knowledge Entity/Claim/Source/Argument/Evidence/Citation; уточнить aggregate boundaries и ownership; затем подготовить логическую ER-модель.
- Физические таблицы, SQL и миграции не создавать до завершения логического моделирования и проверки.


## Этап 3 — аудит каталога и ownership

| ID | Задача | Приоритет | Статус |
|---|---|---|---|
| HLA-DM-001 | Проверить ENTITY_CATALOG против 25 FR | High | Done — 17 Covered, 8 Partial; findings в DATA_MODEL_AUDIT.md |
| HLA-DM-002 | Проверить ENTITY_CATALOG против 20 NFR | High | Done — 7 Covered, 6 Partial, 7 Cross-cutting |
| HLA-DM-003 | Сверить ownership с 12 module contracts | High | Done — выявлены несогласованности DM-AUD-002..007 |
| HLA-DM-004 | Назначить каждой каталожной записи класс K/D/V/R/P | High | Done — 101/101 rows classified |
| HLA-DM-005 | Устранить Source / Claim / Argument / Evidence identity ambiguities | High | Done — canonical identities and scientific profiles separated |
| HLA-DM-006 | Устранить audit/provenance/reference-data ownership conflicts | High | Done — P-08 canonical; provenance and dictionaries owner-bound |
| HLA-DM-007 | Уточнить visibility, route и operational boundaries | Medium | Done — visibility, IAM ACL, routes and Infrastructure & Operations separated |
| HLA-DM-008 | Повторить FR/NFR и ownership audit; принять каталог 1.0.0 | High | Done — DATA_MODEL_AUDIT.md 0.2.0 Passed |
| HLA-DM-009 | Создать LOGICAL_DATA_MODEL.md после прохождения аудита | High | Done — LOGICAL_DATA_MODEL.md 0.1.0 Draft |


## Этап 3 — логическая модель

| ID | Задача | Приоритет | Статус |
|---|---|---|---|
| HLA-DM-010 | Зафиксировать ENTITY_CATALOG.md 1.0.0 после повторного аудита | High | Done — DATA_MODEL_AUDIT.md 0.2.0 Passed |
| HLA-DM-011 | Согласовать ownership clarifications в MODULE_CONTRACTS.md | High | Done — версия 1.0.1, read-back подтверждён |
| HLA-DM-012 | Создать первую логическую модель и ER diagrams | High | Done — LOGICAL_DATA_MODEL.md 0.1.0 Draft |
| HLA-DM-013 | Проверить logical model против 12 module contracts и 25 FR/20 NFR | High | Done — 12/12 ownership, 25/25 FR, 20/20 NFR mapped; findings in LOGICAL_MODEL_AUDIT.md |
| HLA-DM-014 | Разрешить/disposition LDM-OPEN-001..013 | High | Done — 001/003/013 confirmed by owner; 011 deferred with privacy/legal gate |
| HLA-DM-015 | Выполнить logical model audit, cardinality/integrity review | High | Done — LOGICAL_MODEL_AUDIT.md 0.3.0 Passed (documentary/static) |
| HLA-DM-016 | Подготовить словарь данных и финальные ER views | High | Done — DATA_DICTIONARY.md 0.2.0; ER views statically reconciled; renderer not run |
| HLA-DM-017 | Подготовить физическую модель-кандидат после принятия логической модели | High | Blocked by HLA-DM-013..016 |
| HLA-DM-018 | Подготовить migration/test design после физической модели | High | Blocked by HLA-DM-017 |


### Обновление этапа 3 — logical model review

- Созданы LOGICAL_MODEL_AUDIT.md 0.2.0, DATA_DICTIONARY.md 0.1.0, LOGICAL_MODEL_ACCEPTANCE.md 0.2.0.
- LOGICAL_DATA_MODEL.md обновлён до 0.2.0; LMA-001..014 corrective changes документированы.
- HLA-DM-013 завершена документарно.
- HLA-DM-014..016 остаются In Progress до подтверждения LDM-OPEN-001/003/013 и повторного аудита.
- HLA-DM-017/018 заблокированы до приёмки логической модели.


### Обновление 2026-12-17 — решения владельца и повторный аудит

- HLA-DM-014 — Done: LDM-OPEN-001/003/013 подтверждены; LDM-OPEN-011 deferred с privacy/legal gate.
- HLA-DM-015 — Done: LOGICAL_MODEL_AUDIT.md 0.3.0 Passed (documentary/static).
- HLA-DM-016 — Done: DATA_DICTIONARY.md 0.2.0; диаграммы согласованы статически с текстом.
- HLA-DM-017 — Blocked до явной приёмки логической модели.
- HLA-DM-018 — Blocked до утверждения физической модели.


### HLA-DM-019..024 — физическая модель

| ID | Задача | Priority | Status |
|---|---|---|---|
| HLA-DM-019 | Подготовить физический словарь данных (типы, nullability, keys, constraints) | High | In Progress — PHYSICAL_DATA_DICTIONARY.md 0.1.0 Draft; critical structures specified, exhaustive per-column detail remains |
| HLA-DM-020 | Сопоставить 101 каталожную запись с таблицами/value objects/projections/storage ports/deferred | High | Done at mapping level — 101/101 mapped in PHYSICAL_DATA_DICTIONARY.md; detailed audit continues |
| HLA-DM-021 | Уточнить polymorphic target registries и integrity enforcement | High | In Progress — target families/resolver rules drafted; exact allowlists and tests remain |
| HLA-DM-022 | Подготовить FK/delete/update/deferrability matrix и composite/root constraints | High | In Progress — PHYSICAL_INTEGRITY_MATRIX.md 0.1.0 created; reconcile inventory and validate DB-specific behavior |
| HLA-DM-023 | Подготовить row-level FR/NFR traceability, ER views и index-to-query map | High | In Progress — PHYSICAL_TRACEABILITY.md 0.1.0, PHYSICAL_ER_VIEWS.md 0.1.0 created; renderer/workload validation pending |
| HLA-DM-024 | Повторный аудит физической модели и пакет приёмки | High | Blocked by HLA-DM-019..023 |


## Обновление физической модели — 2026-12-17

- Создан PHYSICAL_DATA_DICTIONARY.md 0.1.0 Draft.
- Mapping 101/101 catalog IDs выполнен; I-06 Deferred; M-10 выявлен как отсутствующий элемент исходного physical inventory и добавлен в PHYSICAL_DATA_MODEL.md 0.2.0.
- PHYSICAL_DATA_MODEL.md обновлён до 0.2.0; PHYSICAL_MODEL_AUDIT.md до 0.2.0.
- PM-AUD-004 закрыт на уровне mapping; PM-AUD-001/002/003/005 частично проработаны, но не закрыты полностью.
- PM-AUD-006/007/008/009/012 остаются открытыми; PM-AUD-010 и PM-AUD-011 сохраняют deferred/open gates.
- SQL/DDL/миграции не создавались. Физическая модель не принята.


Второй цикл физической модели: создана PHYSICAL_TRACEABILITY.md (25/25 FR, 20/20 NFR), PHYSICAL_INTEGRITY_MATRIX.md (candidate local FK behavior and composite constraints), PHYSICAL_ER_VIEWS.md (Mermaid source + index-to-query map). PM-AUD-007 закрыт на уровне документарного mapping; PM-AUD-006/008/012 частично адресованы. Mermaid renderer, DB и workload tests не выполнялись.


## Третий цикл физической модели — 2026-12-17

- HLA-DM-021: In Progress — PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.0 задаёт slot XOR и typed target resolver pattern; финальные allowlists и DB tests остаются.
- HLA-DM-022: In Progress — PHYSICAL_INTEGRITY_MATRIX.md 0.3.0 сверена со всеми 59 FK-marked columns; DB-engine-specific enforcement и final root-index strategy остаются.
- HLA-DM-023: In Progress — PHYSICAL_TRACEABILITY.md 0.1.0; PHYSICAL_ER_COVERAGE.md 0.1.0 показывает 22/90 table nodes в обзорных ER views; 68 таблиц пока не визуализированы.
- HLA-DM-024: Blocked — PM-AUD-001..012 не закрыты; audit 0.3.0 Draft / review required.
- Event atomicity: producer-local outbox + consumer-local inbox design описан; event contracts и module placement inventory требуют уточнения.
- SQL/DDL/migrations не создавались.


## Повторный аудит физической модели — 2026-12-17

- HLA-DM-024: Blocked — PHYSICAL_MODEL_REVIEW_REPORT.md 0.1.0 verdict NOT PASSED; owner acceptance package not issued.
- Blocking high findings PM-AUD-001/002/003/005 remain partially addressed.
- PM-AUD-009 and PM-AUD-012 require further closure; PM-AUD-010 deferred; PM-AUD-011 open.
- No SQL/DDL/migrations until Passed audit + explicit owner acceptance.


## Четвёртый цикл физической модели — 2026-12-17

- HLA-DM-021: In Progress — создан PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.1.0 с field-specific candidate allowlists; TR-OPEN-001..008 остаются открытыми, final approval отсутствует.
- HLA-DM-022: In Progress — PHYSICAL_INTEGRITY_MATRIX.md 0.3.0 содержит статическую сверку 59 FK-marked columns; machine-generated exhaustive verification и DB-specific enforcement остаются.
- HLA-DM-023: In Progress — PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.2.1 covers 90/90 ER registry rows; PHYSICAL_EVENT_CONTRACTS.md 0.1.0 remains candidate; ER overview remains 22/90 by owner-approved compact design, full registry coverage 90/90; Mermaid renderer validation pending.
- HLA-DM-024: Blocked — PHYSICAL_MODEL_AUDIT.md 0.5.0 remains NOT PASSED; no acceptance package.
- LPR-001..008, TR-OPEN-001..008 and EVT-OPEN-001..008 are tracked in the new review artifacts.
- Stage 3 remains In Progress. ADR-009/ADR-005 remain Open; LDM-OPEN-011 remains deferred.
- No SQL/DDL/migrations or runtime infrastructure were created.


- HLA-DM-022 уточнение: In Progress — PHYSICAL_INTEGRITY_MATRIX.md 0.4.0 дедуплицирована (7 duplicate rows removed); 69 unique relationship/reference rows, 60 local-FK candidate rows, 9 typed/no-direct-FK rows. Reconcile these counts with 59 previously reported FK-marked columns at column level; do not claim completeness yet.


## Пятый цикл физической модели — ER registry, 2026-12-17

- HLA-DM-023: In Progress — владелец согласовал три компактных тематических ER views + исчерпывающий статический реестр.
- Создан PHYSICAL_ER_REGISTRY.md 0.1.0: 90/90 таблиц; 60 local-FK relationship rows; 40 field-specific typed-reference contracts; 9 typed/no-direct-FK crosswalk rows.
- PHYSICAL_ER_COVERAGE.md 0.2.0 и PHYSICAL_ER_VIEWS.md 0.2.0 обновлены; 22/90 node coverage в overview diagrams — intentional, полное inventory coverage — 90/90.
- Статические проверки: 90 unique schema.table IDs; 60 unique FK row IDs; 40 unique typed-reference row IDs; table classes 41/17/9/23, sum 90.
- PM-AUD-012 Partially Addressed, не Passed: Mermaid renderer/DB validation не выполнены.
- PM-AUD-006 остаётся Partially Addressed: 60 relationship rows не reconciled column-by-column с историческим 59 FK-marked columns.
- Этап 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred; SQL/DDL/migrations запрещены до Passed audit и явной приёмки.


## Шестой цикл физической модели — FK column reconciliation, 2026-12-17

- HLA-DM-022: Static/documentary FK column reconciliation **Done**. PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1 proves exact set equality: 60 distinct inventory child columns = 60 expanded matrix columns; 0 missing/extra/duplicate. 60 constraints (57 simple + 3 composite), 63 memberships.
- Physical inventory correction: `science.evidence_assessment.component_id` explicitly marked nullable composite FK; previous `component_ref` naming was inconsistent with dictionary/matrix.
- PM-AUD-006 addressed at static/documentary level. DB-engine syntax, FK action/deferrability execution, DDL compile and runtime tests remain deferred until ADR-009 and implementation.
- PM-AUD-006 does not make overall audit Passed. Stage 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred; no SQL/DDL/migrations.


## Седьмой цикл — lifecycle/provenance row coverage, 2026-12-17

- HLA-DM-025: Table-level provenance/lifecycle/versioning/alias-merge reconciliation coverage complete for 90/90 PHYSICAL_ER_REGISTRY entries; artifact PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.2.1.
- This does not close PM-AUD-005. Remaining corrective design: shared owner-local operation/history envelope; complete state-transition ledgers; immutable version/snapshot scope; canonical alias/external identifier/public route resolver history; idempotent merge reconciliation commands per consumer.
- PM-AUD-005 remains Partially Addressed; PHYSICAL_MODEL_AUDIT.md 0.9.1 and review report 0.4.1 remain NOT PASSED.
- ADR-009/ADR-005 Open; LDM-OPEN-011 Deferred; no SQL/DDL/migrations.


- Дополнительная проверка HLA-DM-025: 87/87 domain table IDs и field lists совпадают между physical inventory и ER registry; 3 ops-owned tables дополняют реестр до 90; lifecycle reconciliation 90/90, missing/extra/duplicate = 0. PM-AUD-005 всё ещё Partially Addressed.


## Корректирующее проектирование PM-AUD-005 — 2026-12-17

- [x] Создать интегрированный Draft `PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 по envelope, owner-local history, Knowledge Core merge, cross-module references, domain versioning и event contracts.
- [x] Связать corrective proposal с PDM, physical dictionary, lifecycle reconciliation, typed-reference registry и event contracts.
- [x] Обновить audit/review reports; сохранить PM-AUD-005 Partially Addressed и overall NOT PASSED.
- [x] Получить owner approval CD-OPEN-001..010; все десять принципов Accepted 2026-12-17.
- [x] Материализовать 12 owner-local state_transition ledgers и 2 Knowledge Core merge structures в PDM 0.7.0 и dictionary 0.3.0.
- [x] Добавить 14 corrective structures в ER registry 0.3.0, lifecycle reconciliation 0.4.0 и обновить ER coverage до 104 таблиц; точная полная сверка ещё ожидается.
- [ ] Уточнить per-field merge policies и permissions/publishability/citeability allowlists; закрыть соответствующие TR-OPEN items.
- [ ] Уточнить event payload schemas, producer/consumer edges, audit integration and recovery; закрыть соответствующие EVT-OPEN items.
- [ ] Повторить PM-AUD-005 и полный physical audit; acceptance/DDL остаются заблокированы до Passed + explicit owner acceptance.

## Owner approval and corrective inventory checkpoint — 2026-12-17

- [x] CD-OPEN-001..010 Accepted by owner; PHYSICAL_CORRECTIVE_DESIGN.md 0.2.0.
- [x] 12 module-local state_transition ledgers + knowledge.entity_resolution + knowledge.merge_consumer_status added to PDM 0.7.0.
- [x] Dictionary 0.3.0 documents common transition fields, merge tables and version/snapshot/provenance overlays.
- [x] ER registry 0.3.0 and lifecycle reconciliation 0.4.0 updated with 14 additional structures; expected total 104 candidate tables.
- [x] ER coverage 0.4.0 updated to 22/104 overview nodes; compact-view choice retained.
- [x] Typed-reference and event contract documents updated to apply accepted principles; TR-OPEN-001..008 and EVT-OPEN-001..008 remain open.
- [x] Run exact 104 schema.table ID and field-list equality checks across PDM, ER registry and lifecycle reconciliation; result 104/104 IDs and field lists, missing/extra/duplicate/mismatch = 0.
- [ ] Complete per-aggregate state machine/transition permissions and provenance required/optional matrix.
- [ ] Close typed-reference allowlists and event payload/producer-consumer contracts; repeat PM-AUD-005 and full physical audit.
- [ ] Physical model owner acceptance and DDL remain blocked until audit Passed and separate explicit acceptance.


## Exact 104-table reconciliation — 2026-12-17

- [x] PDM 0.7.0, ER registry 0.4.0 and lifecycle matrix 0.5.0 contain identical 104 schema.table IDs; missing=0, extra=0, duplicate=0.
- [x] PDM↔ER registry field lists match 104/104 (90 prior + 14 corrective); mismatch=0.
- [ ] Complete per-aggregate state machines, allowed transitions and permissions.
- [ ] Complete provenance required/optional/N/A matrix by aggregate/record family and verify snapshot/version references.
- [ ] Validate Knowledge Core same-type resolver, cycle safety, merge preconditions and per-consumer idempotent reconciliation contract.
- [ ] Close TR-OPEN-001..008 and EVT-OPEN-001..008 against module contracts and exact fields.
- [ ] Re-run PM-AUD-005 and full physical audit; no DDL until Passed and explicit physical model acceptance.


## Обновление 2026-12-18 — lifecycle state-machine design

| ID | Задача | Приоритет | Статус |
|---|---|---|---|
| HLA-DM-031 | Разработать candidate aggregate lifecycle state machines для всех 12 модулей — см. docs/data-model/PHYSICAL_LIFECYCLE_STATE_MACHINES.md 0.2.0 | High | Draft 0.2.0; 50/50 aggregate kinds structurally present |
| HLA-DM-032 | Сверить aggregate kinds, состояния и transition codes с physical dictionary, module contracts и workflows | High | Выполнен structural crosswalk 50/50; 25 semantic findings LSM-XW-001..025 Open |
| HLA-DM-033 | Уточнить IAM capability/COI/scope policy по ADR-010 | High | Open |
| HLA-DM-034 | Согласовать transition-to-event mapping и typed-reference guards (EVT/TR open items) | High | Open |
| HLA-DM-035 | Подготовить contract-test cases для каждого разрешённого/запрещённого перехода | High | Test design 50 aggregate suites + 16 cross-cutting suites; execution blocked by unresolved contracts |
| HLA-DM-036 | Повторить PM-AUD-005 и полный physical audit | High | Blocked by HLA-DM-032..035 and privacy/legal gate |

PM-AUD-005 remains Partially Addressed; overall physical audit NOT PASSED. No DDL/migrations.

## Обновление 2026-12-18 — lifecycle crosswalk and test matrix

| ID | Задача | Приоритет | Статус |
|---|---|---|---|
| HLA-DM-037 | Разрешить LSM-XW-001..025 и обновить dictionary/state machines/workflows crosswalk | High | Open |
| HLA-DM-038 | Зафиксировать canonical state/transition codes, field requirements, version/provenance and error taxonomy | High | Blocked by HLA-DM-037 and ADR-010 |
| HLA-DM-039 | Согласовать TR-OPEN-001..008 and EVT-OPEN-001..008 against final transition registry | High | Open |
| HLA-DM-040 | Freeze 50 aggregate contract suites and derive executable positive/negative test vectors | High | Design prepared; execution blocked until implementation and contracts |
| HLA-DM-041 | Repeat PM-AUD-005 and full physical audit after all gates | High | Blocked |

PM-AUD-005 remains Partially Addressed; no DDL/migrations.


## 2026-12-18 — IAM decisions

- [x] IAM-01: owner selected versioned configuration catalogs for roles/permissions; ADR-017 accepted and model docs synchronized at documentary level.
- [x] IAM-02-OPEN-01..06: owner accepted; ADR-018 and canonical design documents synchronized; LSM-XW-002 addressed at design level.
- [x] IAM-03-OPEN-01..05: all five owner decisions accepted; IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0; LSM-XW-003 addressed at design level.
- [ ] Resolve service-principal identity under TR-OPEN-004 and synchronous event/cache implementation boundary under EVT-OPEN-006.
- [x] Reconcile IAM-03 credential field semantics, lifecycle transitions, crosswalk and future contract-test criteria; tests remain unexecuted. No DDL before Passed audit + explicit owner acceptance.


## IAM-03 owner acceptance — 2026-12-18

- [x] Получить явное принятие IAM-03-OPEN-01..05; IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0 Accepted design baseline.
- [x] Синхронизировать PDM 0.13.0, dictionary 0.8.0, lifecycle state machines 0.5.0, crosswalk 0.5.0, event contracts 0.8.0, audit 1.7.0 and review report 1.1.0.
- [x] LSM-XW-003 addressed at design level; future contract-test criteria updated (not executed).
- [ ] Continue LSM-XW-004..025 and reconcile exact field/workflow/permission contracts.
- [ ] Close remaining typed-reference/event contracts and separate ADR-010, TR-OPEN-004, EVT-OPEN-006, LDM-OPEN-011 gates.
- [ ] Repeat PM-AUD-005/full physical audit; DDL remains blocked until Passed + separate explicit physical-model acceptance.


## 2026-12-18 — LSM-XW-004 Knowledge Entity lifecycle

- [x] Получено явное owner decision: вариант C — Active, Protected, Retired, Merged; Retiring только в retire_operation.
- [x] Синхронизированы PDM 0.14.0, dictionary 0.9.0, lifecycle state machines 0.6.0, crosswalk 0.6.0 и corrective design 0.3.0.
- [x] LSM-XW-004 Addressed at design level; CT-KNOW-01 расширен позитивными/негативными критериями, но тесты не исполнялись.
- [ ] LSM-XW-005 — alias/external_identifier/duplicate_candidate state, uniqueness and verification contracts.
- [ ] LSM-XW-006 — merge/retire operation states, mandatory consumer receipts, Failed recovery and completion guards.
- [ ] После 3A повторить field-level reconciliation и disposition соответствующих audit findings; общий physical audit остаётся NOT PASSED. No DDL/migrations.



## 2026-12-18 — LSM-XW-005 accepted; LSM-XW-006 next

- [x] Owner accepted entity_alias lifecycle/uniqueness: PendingReview, Active, Rejected, Retired; deterministic namespace-specific normalization; Active uniqueness namespace+normalized_value+locale; terminal rejection/retirement.
- [x] Owner accepted external_identifier lifecycle/uniqueness: PendingVerification, Active, Rejected, Revoked; provider-scoped uniqueness where guaranteed, reservation across pending/active, evidence-backed verification, ambiguity fail-closed.
- [x] Owner accepted duplicate_candidate lifecycle: Open, UnderReview, Confirmed, Dismissed, Superseded; canonical pair, one non-terminal candidate per pair, pinned evidence/versions; Confirmed does not authorize merge.
- [x] Updated PDM 0.15.0, dictionary 0.10.0, lifecycle state machines 0.7.0, crosswalk 0.7.0, corrective design 0.4.0; CT-KNOW-02..04 future criteria added, not executed.
- [ ] LSM-XW-006 — define merge/retire operation state machines, mandatory consumer receipts, completion gates, retry/recovery and idempotency.
- [ ] Reconcile physical fields (normalization version, provider uniqueness scope, evidence snapshot, successor link) before adding any fields to the 104-table inventory.
- [ ] Repeat PM-AUD-005/full physical audit; no DDL/migrations until Passed + explicit physical-model acceptance.



## 2026-12-18 — LSM-XW-006 accepted; LSM-XW-007 next

- [x] Owner accepted owner-local durable receipts for retirement; no dedicated retire-receipt table or global receipt store.
- [x] Owner accepted Failed as terminal; recovery stays in NeedsReconciliation before Failed; post-Failed correction requires a compensating operation.
- [x] Synchronized PDM 0.16.0, dictionary 0.11.0, lifecycle state machines 0.8.0, crosswalk 0.9.1, event contracts 0.9.0, corrective design 0.5.0.
- [x] Defined merge/retire state edges, mandatory consumer/reference-family dispositions, completion gates, operation/ack idempotency, retry, cancellation and compensation.
- [x] Expanded future CT-KNOW-05..07. Tests not executed; exact receipt field mapping remains subject to field-level reconciliation.
- [ ] LSM-XW-007 — reconcile media asset scan status, rights status and derived availability; do not collapse independent dimensions without explicit contract.
- [ ] Repeat PM-AUD-005/full physical audit; no DDL/migrations until Passed + explicit physical-model acceptance.



## 2026-12-18 — LSM-XW-007 accepted; LSM-XW-008 next

- [x] Owner selected contextual availability (A): evaluate availability for a specific typed use_context, not as a global media_asset flag.
- [x] Separated scan_status, rights_status, asset lifecycle_state and derived availability_state; defined states, transitions, version/evidence binding and fail-closed precedence.
- [x] Defined rights revocation, changed checksum/security threat, storage loss, content_asset_reference activation/serving and cache/projection invalidation behavior.
- [x] Synchronized PDM 0.17.0, dictionary 0.12.0, lifecycle 0.9.0, crosswalk 0.10.0, corrective design 0.6.0 and event contracts 1.0.0.
- [x] Expanded future CT-CONT-03/04; tests not executed. No new tables/columns/context-registry schema approved; field mapping remains open.
- [ ] LSM-XW-008 — define content_item/content_revision freeze ownership, coupling, reopen/new revision/branch and retire/publication snapshot behavior.
- [ ] Repeat PM-AUD-005/full physical audit; no DDL/migrations until Passed + explicit physical-model acceptance.

## 2026-12-18 — P-01 accepted; P-02 next

- [x] Owner accepted all 11 P-01 decisions, option A.
- [x] Reconciled revision-owned immutable freeze, new-revision correction, single working line, exact snapshot pinning and Editorial-owned publication withdrawal.
- [x] Separated scientific lifecycle/epistemic/evidence/consensus/editorial; structural-only Argument Complete; independent Evidence–Claim; identity-only Source Verified.
- [x] Fixed eight-group Graph taxonomy, Graph ownership, immutable type versions and non-cascading deprecation.
- [x] Updated PDM 0.18.0, dictionary 0.13.0, lifecycle 0.10.0, crosswalk 0.11.0, corrective 0.7.0, events 1.1.0, audit 1.8.0, review 1.2.0.
- [x] Added future CT-CONT-05..08, CT-SCI-01..05, CT-GRAPH-01..04; not executed; no new tables/columns.
- [ ] P-02 — LSM-XW-011..013: editorial state codes, appeal outcomes, return/resubmission, publication attempts, republish and emergency unpublish.
- [ ] Field-level mapping for snapshot/lineage, science association/assessment and taxonomy version pins.
- [ ] Repeat PM-AUD-005/full physical audit; no DDL/migrations until Passed + explicit physical-model acceptance.



## 2026-12-18 — P-02 accepted; P-03 next

- [x] Owner accepted all eleven P-02 decisions, option A throughout.
- [x] LSM-XW-011: canonical submission codes/display labels; triage/review return via ChangesRequested; resubmission retains submission identity but creates a new review cycle and exact frozen snapshot; assignments are not reopened.
- [x] LSM-XW-012: immutable appeal outcomes Uphold/ReopenReview/Remand; distinct effects; no direct publication; terminal appeal and one appeal per decision version.
- [x] LSM-XW-013: one publication_schedule identity per attempt; retry as new attempt; explicit republish event/snapshot; emergency unpublish with durable audit and mandatory post-review.
- [x] Updated PDM 0.18.1, dictionary 0.13.1, lifecycle 0.10.1, crosswalk 0.11.1, corrective 0.7.1, events 1.1.1, WORKFLOWS 1.0.2 and MODULE_CONTRACTS 1.0.3; audit/review dispositions recorded.
- [x] Added future CT-EDIT-05..09; tests not executed. No new tables/columns approved.
- [ ] Field-level reconciliation: appeal outcome representation, review-cycle/snapshot linkage, attempt lineage, emergency-review obligation.
- [ ] Resolve remaining independent gates: ADR-010, EVT-OPEN-006, review-model policy, TR-OPEN-002, LDM-OPEN-011.
- [ ] P-03 — Import lifecycle/reconciliation LSM-XW-014.
- [ ] Repeat PM-AUD-005/full physical audit; no DDL/migrations until Passed + explicit physical-model acceptance.



## 2026-12-18 — P-03 partial decision

- [x] P03-01 accepted, option A: resume the existing import_job; preserve import_job_id and operation_id; resume from last confirmed checkpoint; do not replay completed owner operations; retry only unconfirmed idempotent owner commands.
- [ ] P03-02 cancellation/rejection boundary.
- [ ] P03-03 owner-local vs centralized receipts.
- [ ] P03-04 staging_record ReconciliationRequired recovery.
- [ ] P03-05 Reported completion gate.
- [ ] Complete P-03 contract, synchronize specifications and future CT-ING tests, read-back, then reassess LSM-XW-014.

## 2026-12-18 — P-03 accepted; P-04 next

- [x] P03-01 — retry/resume preserves import_job_id and operation_id; resumes from last confirmed checkpoint; confirmed owner operations are not replayed; unconfirmed commands retry with the same idempotency key.
- [x] P03-02 — cancel/reject only before Applying; after boundary, stop dispatch and reconcile all in-flight/uncertain commands; no global rollback.
- [x] P03-03 — durable receipts are owner-local; Import stores only its own reconciliation summary; no central receipt registry or foreign writes.
- [x] P03-04 — ReconciliationRequired resolves only with matching owner evidence; confirmed no-effect permits same-key retry; unknown results remain unresolved.
- [x] P03-05 — Reported gate requires final accounting, no open reconciliation/conflicts, exact fingerprint/preview and complete immutable report.
- [x] Synchronized PDM/dictionary/lifecycle/crosswalk/corrective/events/workflows/module contracts and audit/review disposition; read-back and cross-document checks completed.
- [x] P-04 — LSM-XW-015..019 owner decisions accepted (all A); design contracts synchronized and read-back verified.
- [x] P-05 — LSM-XW-020..025: all six recommended option A decisions accepted; cross-cutting contracts synchronized and read-back verified.
- [ ] P-06 — final registry/field/test reconciliation, resolve owner gates, repeat physical audit; owner acceptance only if audit Passed.

- [x] P-04 — LSM-XW-015..019 owner decisions accepted (all A); design contracts synchronized and read-back verified.
- [x] P-05 — LSM-XW-020..025: all six recommended option A decisions accepted, synchronized and read-back verified.
- [ ] P-06 — final registry/field/test reconciliation, repeat physical audit and separate owner acceptance.

## 2026-12-18 — P-05 accepted; P-06 next

- [x] P-05 — LSM-XW-020..025: all six recommended option A decisions accepted; cross-cutting contracts synchronized and read-back verified.
- [ ] P-06 — final reconciliation of aggregate registries, fields, typed references, event edges, test criteria and independent gates; repeat physical audit and issue separate owner-acceptance package only if Passed.
- [ ] Execute future CT-XC-01..06 and all relevant aggregate suites only after implementation/test harness is authorized and available; currently design criteria only.
- [ ] Resolve independent ADR-010, TR-OPEN-001..008, EVT-OPEN-001..008 and LDM-OPEN-011 gates with required owner decisions/evidence.

## 2026-12-18 — P-06 static reconciliation checkpoint

- [x] Confirm 90/90 base candidate table IDs across PDM and ER Registry.
- [x] Confirm 14/14 corrective structure IDs across PDM, ER Registry and lifecycle/provenance reconciliation; total 104/104.
- [x] Reconcile 101/101 Entity Catalog IDs in physical dictionary.
- [x] Confirm 12/12 owner-local ledgers and 50/50 aggregate kinds across PDM, lifecycle, crosswalk and aggregate test suites.
- [x] Identify seven stale base key/reference summaries and synchronize ER Registry 0.4.1 to current PDM inventory.
- [x] Normalize typed-reference count: 31 field-specific entries; eight TR-OPEN decisions are separate gates, not field rows.
- [x] Inventory 31 candidate event names and 141 candidate producer/consumer assignments; preserve EVT-OPEN-001..008.
- [x] Count 79 unique future CT identifiers (50 aggregate + 29 cross-cutting/extension); no tests executed.
- [x] Identify 296 transition edges and five transition-code ambiguities across 50 aggregates.
- [ ] Obtain owner decisions for five transition-code ambiguities and TR-OPEN-001..008.
- [ ] Complete per-transition Required/Optional/NotApplicable field profiles after transition-code normalization.
- [ ] Resolve or explicitly defer EVT-OPEN-001..008 with owner/stage/acceptance boundary.
- [ ] Repeat audit PM-AUD-001..012 after owner decisions; current audit 1.8.5 remains NOT PASSED.
- [ ] Issue physical-model acceptance package only after Passed audit; no DDL/SQL/migrations before separate owner acceptance.

## P-06 owner decision completion — 2026-12-18

- [x] Owner acceptance: all 13 recommendations A.
- [x] Normalize five ambiguous transition-code cases; split retire_operation reject/cancel.
- [x] Complete 306/306 per-transition applicability profiles.
- [x] Resolve TR-OPEN-001..008 at design level; preserve 31 reference-field rows.
- [x] Synchronize cross-document contracts and repeat static audit.
- [ ] Execute lifecycle/resolver contract tests and database-specific validation after technology/security gates.
- [ ] Resolve EVT-OPEN-001..008 and approve exact event schemas/edges.
- [ ] Close ADR-005/009/010/011 and LDM-OPEN-011 with required evidence/approvals.
- [ ] Mermaid render/relationship validation; workload/explain/ACL benchmarks; content round-trip evidence.
- [ ] Physical audit Passed and separate explicit owner acceptance (required before SQL/DDL/migrations).

## P-06 cross-document cleanup — 2026-12-18

- [x] Synchronize owner-approved TR-OPEN-001..008 policies across Typed Reference Registry, ER Registry and Enforcement Design.
- [x] Correct lifecycle/crosswalk/IAM/audit statements that incorrectly continued to label owner decisions as open.
- [ ] Implement and execute the 31 owner resolver contract tests with authorization/visibility, stale/ambiguous/missing/timeout fail-closed cases after runtime harness and owner APIs are available.
- [ ] Complete independent ADR-005/009/010/011, EVT-OPEN-001..008 and LDM-OPEN-011 gates with evidence/owner approvals.
- [ ] Complete Mermaid render, DB relationship validation, workload/explain/ACL benchmarks and content round-trip evidence.
- [ ] Repeat physical audit; issue separate acceptance package only if Passed.

## ADR-005 — evidence package prepared — 2026-12-18

- [x] Prepare owner decision framework comparing Markdown, structured JSON block tree and hybrid canonical envelope.
- [x] Define round-trip fixture coverage, semantic-equivalence checks, safety, schema migration and acceptance criteria.
- [ ] Confirm whether ARTICLE_CONTENT_POLICY.md applies to all platform content or only project-authored articles.
- [ ] Owner selects canonical representation after isolated serializer/round-trip evidence.
- [ ] Execute comparative round-trip, deterministic serialization, migration and safe-rendering tests; record measured evidence.
- [ ] Close ADR-005 only after owner approval and cross-document synchronization; PM-AUD-011 remains Open until then.


## ADR-005 — scope decision accepted; evidence work — 2026-12-18

- [x] Owner approves Option D: Markdown source-file rule applies to all articles in the canonical editorial corpus regardless of origin.
- [x] Scope exclusions and retention of native non-Markdown originals recorded in ARTICLE_CONTENT_POLICY.md and ADR-005.
- [ ] Prepare versioned fixture manifest with HLA-authored, imported/editorially accepted, externally authored/editorially processed articles, native non-Markdown originals and non-article boundary controls.
- [ ] Define executable semantic-equivalence assertions for IDs/order/nesting/citations/author markers/links/localization/media/metadata and source-original preservation.
- [ ] Build isolated serializers/harness for A/B/C and execute round-trip, deterministic serialization, safe-rendering, malformed/unknown-version and schema-migration tests.
- [ ] Record measured comparison and defects; owner selects canonical representation only after evidence review. PM-AUD-011 remains Open until then.

- [x] Create ADR-005 fixture manifest and comparative assertions: `docs/data-model/ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.1.0.
- [ ] Confirm provenance/permission for F-01 existing prototype article; create synthetic F-02..F-06; implement isolated A/B/C serializers/harness and execute the defined tests.

- [x] Создать синтетические F-02..F-06; read-back всех файлов пройден, JSON F-05 разобран успешно.
- [x] Для F-04 подготовить пару Markdown editorial source + сохранённый native HTML original.
- [ ] Подтвердить provenance/разрешение F-01; выполнить семантическую валидацию фикстур; создать isolated A/B/C serializer harness и запустить сравнение.


## P-07 — единый evidence package (2026-12-18)

- [x] Утвердить P-07 и создать evidence gate register; read-back пройден.
- [x] Провести первичную readiness-инвентаризацию инструментов и окружения.
- [x] Выполнить ограниченный ADR-005 prototype run 001; зафиксировать B/C pass на одной synthetic model и A semantic-loss defect.
- [ ] Исправить A parser/serializer; выполнить все F-02..F-06 через A/B/C; подтвердить F-01 provenance/permission или исключить из корпуса.
- [x] Сверить и исправить актуальные version/source-reference headers между PDM, dictionary, ER registry, lifecycle, event, integrity, traceability и audit artifacts; read-back пройден. Исторические dated sections сохранены; полная семантическая сверка остаётся отдельной задачей.
- [ ] Подготовить/выполнить isolated DB constraint validation после обоснованного test-engine decision; не создавать production DDL/migrations.
- [ ] Получить pinned Mermaid renderer и проверить все нормативные ER diagrams.
- [ ] Разработать и проверить полную authorization matrix, owner resolvers и visibility fail-closed tests.
- [ ] Разрешить EVT-OPEN-001..008 через owner/contract review; выполнить transport/idempotency/replay tests после утверждения схем и edges.
- [ ] Установить workload/ACL baseline и выполнить повторяемые benchmarks.
- [ ] Получить privacy/legal evidence и owner-approved LDM-OPEN-011 policy; не придумывать сроки или основания.
- [ ] Повторить PM-AUD-001..012; подготовить отдельный acceptance package только при Passed audit.
- [x] Reconcile ADR registry status and IAM-03 owner-decision references; update ADR README 1.2.1 and IAM access model 0.3.3; read-back passed.
- [x] Reconcile current source-reference headers across physical candidate artifacts and audit source list; read-back passed.
- [ ] Normalize the audit's historical repeated finding blocks and run a fresh, evidence-based PM-AUD-001..012 audit after all P-07 gates.
- [x] Reconcile current physical source-reference headers and audit/review checked-artifact versions; read-back completed.
- [x] Prepare preliminary DB/search technology evidence, IAM capability inventory and privacy data inventory.
- [ ] Execute full evidence gates and rerun physical audit; do not request physical acceptance unless audit Passed.
- [x] Build reproducible isolated ADR-005 A/B/C harness with pinned dependencies and run F-02..F-06 corpus.
- [x] Correct Option A prototype to preserve exact Markdown body and add nested paragraph fixture coverage.
- [x] Record 15/15 corpus round-trips and 51 assertions; keep ADR-005 Open pending broader security/fuzz/migration/editorial evidence.
- [x] Execute isolated SQLite engine-behavior probe (8/8 synthetic checks); record limitations.
- [ ] Execute PostgreSQL comparison and full HLA-specific DB constraint/relationship tests.
- [ ] Complete ADR-010 permission matrix and executable resolver/security tests.
- [ ] Reconcile EVT-OPEN-001..008 without inventing unapproved schemas/edges.
- [ ] Establish workload/ACL baseline and execute repeatable benchmarks.
- [ ] Render Mermaid ER artifacts with a pinned renderer.
- [ ] Obtain legal review and owner-approved policy for LDM-OPEN-011.

- [x] Execute pure-function probe for accepted IAM-02 invariants (23/23 Pass); keep ADR-010 Open.
- [x] Reconcile EVT-OPEN-001..008 against current event/lifecycle evidence without approving schemas or edges.
- [x] Prepare workload/ACL benchmark protocol from candidate query map; no benchmark or numeric target invented.
- [ ] Complete owner-approved action × capability × role × scope matrix and real resolver/security tests.
- [ ] Obtain approved workload/data scale assumptions and execute repeatable DB/search/ACL benchmarks.
- [ ] Resolve EVT owner contracts and execute event failure/replay tests after exact edges are approved.


## P-07.3 / P-07.4 checkpoint — 2026-12-18

- [x] Execute additional SQLite synthetic probes: hierarchy cycle guard, deferred NO ACTION vs immediate RESTRICT, two-writer contention, FTS5 Cyrillic exact-token smoke, savepoint rollback (6/6 Pass); preserve limitation that this is not HLA full-schema validation.
- [ ] Execute PostgreSQL comparison and full HLA-specific DB constraint/relationship tests when isolated PostgreSQL environment is available.
- [ ] Extend ADR-005 parser grammar, property/fuzz, hostile-content, malformed metadata and long migration/backward-compatibility tests; F-01 remains excluded pending provenance/permission.
- [ ] Build and execute field-specific typed-reference resolver/authorization conformance tests for all 31 registry rows, retaining owner-approved finite allowlists and fail-closed rules; do not invent unresolved contracts.
- [ ] Continue EVT-OPEN-001..008 owner-command/transition reconciliation; no event schemas or producer/consumer edges without approval.
- [ ] Obtain owner-approved workload volumes/concurrency before generating benchmark corpus or selecting numeric SLOs; then execute DB/search/ACL benchmarks.
- [ ] Run Mermaid renderer/ER coverage validation when a pinned renderer is available.
- [ ] Obtain qualified legal review and explicit owner policy for LDM-OPEN-011.


## P-07.4 resolver test design checkpoint — 2026-12-18

- [x] Reconcile all 31 field-specific typed-reference registry entries into a dedicated resolver conformance test plan; define 20 positive/negative vectors (design only).
- [ ] Implement isolated test doubles for approved finite allowlists; keep candidate-only field policies blocked rather than guessed.
- [ ] Execute per-field resolver, visibility, version/snapshot, lifecycle and authorization vectors; retain machine-readable results.
- [ ] Complete owner-approved action × capability × role × scope matrix and real authorization-boundary tests under ADR-010.


## P-07.3 ADR-005 supplementary test checkpoint — 2026-12-18

- [x] Execute supplementary Markdown parser edge corpus (16/16), hostile HTML/URL sanitizer matrix (12/12), and PyYAML SafeLoader constructor rejection (1/1); total 29/29 component checks Pass.
- [ ] Extend these tests into the A/B/C serializer harness, add property/fuzz tests and malformed metadata/schema/version matrix.
- [ ] Add long migration/backward-compatibility chain and editorial diff/merge ergonomics study; keep F-01 excluded pending provenance/permission.


## ## P-07.5 unified execution package — consolidated backlog

- [ ] WS-1 ADR-005: serializer-linked property/fuzz, malformed metadata, hostile-content/rendering, deterministic round-trip, migration/backward-compatibility and editorial ergonomics evidence.
- [ ] WS-2 Resolver: implement test doubles for approved finite field policies; execute applicable vectors across all 31 registry fields; preserve blocked candidate-only policies.
- [ ] WS-3 IAM: extend executable tests for accepted IAM-02 invariants; prepare owner decision batch for unresolved action/capability/role/scope, COI/SoD, emergency access and IdP/session/MFA.
- [ ] WS-4 Events: reconcile EVT-OPEN-001..008 to owner commands/transitions and exact edges; obtain approvals before schemas/subscriptions or failure/replay execution.
- [ ] WS-5 Workload/ACL: build parameterized synthetic corpus and correctness/ACL oracles; benchmark only after owner-approved volume/concurrency and pinned engine.
- [ ] WS-6 DB/ER: execute full DB constraint/relationship validation when PostgreSQL is available; run pinned Mermaid renderer and reconcile diagram coverage.
- [ ] Consolidate all actionable owner decisions into one decision batch while retaining independent choices.
- [ ] Synchronize all evidence/specs, read back, and run integrated physical-model re-audit; keep corrective P-07.5.x iterations in this package until Passed or explicitly blocked.
- [ ] Only after Passed audit prepare separate physical-model acceptance; no SQL/DDL/migrations before explicit acceptance.


## P-07.5 execution checkpoint 001 — 2026-12-18

### WS-1 — ADR-005 component evidence
- Added `adr005-harness/component_property_probe.py`, machine result `component_property-run.json`, and `ADR-005_COMPONENT_PROPERTY_PROBE.md`.
- Executed bounded deterministic component probe: seed 20261218; Python 3.13.5; Mistune 3.2.1; Bleach 4.1.0.
- 200 generated Markdown inputs were parsed twice with stable AST outputs (400 assertions); 20 hostile HTML/URL cases were sanitized and inspected (20 assertions): **420 assertions, 0 failures**.
- Input corpus SHA-256: `5dae6a6333d614d6f8677ddb506e0772ea651d703837b9f75a1ef9ea595e86f5`; sanitized output corpus SHA-256: `e7d7f424e2e6ddf331ed9eb928fc52257c354d0c9a25e75804d2382971fd54e2`.
- Evidence is component-level only: it does not execute A/B/C serializers, renderer integration, property-testing framework/external fuzz engine, migration chains or editorial ergonomics. It is not XSS certification. F-01 remains excluded.
- ADR-005 remains Open; no format selected; PM-AUD-011 remains Partially Addressed.

### WS-6 — environment capability recheck
- Current execution environment: Python 3.13.5, Node.js 22.16.0; PyYAML, Mistune, Bleach, pytest and SQLAlchemy are importable.
- Hypothesis, psycopg/psycopg2, PostgreSQL binaries/server/client, Docker/Podman and Mermaid CLI are not available.
- PostgreSQL full-model validation, PostgreSQL/SQLite comparison and actual Mermaid rendering remain blocked. SQLite probes remain synthetic engine-behavior evidence only; no engine is selected.

### Integrated disposition
- WS-2 resolver test doubles, WS-3 additional IAM boundary tests, WS-4 owner event decision reconciliation and WS-5 corpus/ACL oracle implementation remain to execute.
- No owner decision, event schema/edge, role/capability mapping, workload baseline, legal policy, engine or content format was inferred.
- No gate closed. Physical audit remains **NOT PASSED**; Stage 3 remains **In Progress**. No SQL/DDL/migrations or physical-model acceptance.


## P-07.5 execution checkpoint 001 — 2026-12-18

- WS-1 component probe: 420/420 assertions Pass (200 deterministic generated Markdown parser cases + 20 hostile sanitizer cases); seed 20261218; Python 3.13.5 / Mistune 3.2.1 / Bleach 4.1.0. Not serializer-linked, renderer-integrated or XSS certification; A/B/C remain unselected and F-01 excluded.
- WS-6 capability check: PostgreSQL binaries/server/client, Docker/Podman, Mermaid CLI, Hypothesis and PostgreSQL drivers unavailable. PostgreSQL full-model validation, cross-engine comparison and Mermaid render blocked.
- WS-2/WS-3/WS-4/WS-5 remain active; resolver test doubles, additional IAM boundary tests, event decision reconciliation and synthetic corpus/ACL correctness oracles remain to execute.
- No owner decision or policy inferred; no gate closed. Physical audit 1.10.5 and review report 1.2.19 NOT PASSED; Stage 3 In Progress; no physical acceptance or SQL/DDL/migrations.


## P-07.5 WS-3 supplementary IAM boundary probe — 2026-12-18

The additional pure-function boundary probe returned 8/12 Pass and 4 Fail. The isolated evaluator/test double fails open when policy state is unknown, no applicable policy exists, the policy is expired, or global policy scope is malformed. This is a test-double conformance defect, not evidence of a production bypass. Correct against already accepted IAM-02 fail-closed rules and rerun. ADR-010 / PM-AUD-002 remain open; no permission matrix or provider decision inferred.


## P-07.5 WS-3 corrected IAM boundary run 002 — 2026-12-18

The isolated IAM-02 evaluator/test double was corrected to fail closed on unknown policy state, missing applicable policy, expired policy context and malformed global policy scope. The baseline 23 checks and supplementary 12 boundary checks now pass: **35/35 combined**. The initial 8/12 failure is retained as historical evidence. This is pure-function test-harness evidence only, not production authorization. ADR-010 remains Open; PM-AUD-002 remains Partially Addressed pending full permission matrix, owner resolvers and runtime enforcement evidence.


## P-07.5 WS-5 workload/ACL correctness smoke — 2026-12-18

Parameterized synthetic generator and ACL oracle executed: 40 entities, 50 relations, 100 search documents, 8 users, seed 20261218; corpus SHA-256 `fdf059bc610fdbbd4bab483f9fd9f0b222be2099da5d77e4b492c90e6e8cee5b`; 19/19 correctness assertions Pass. Public results enforce the five approved source kinds and current + Published + Public; protected access delegates to explicit owner-boundary allow. This is correctness smoke only, not workload baseline, performance benchmark, EXPLAIN or SLO. ADR-011 Open; PM-AUD-008 Partially Addressed.


## P-07.5 WS-2 typed-reference resolver test-double run — 2026-12-18

Generic owner-adapter test doubles executed for 8/31 fields with explicit finite owner-approved policies: 100/100 assertions Pass. Remaining 23 fields remain blocked from this executable subset; no policy was inferred. Exact registered module-code values were not available in the reviewed contract, so no positive module scope was invented. This is test-double evidence only; production resolvers and full authorization remain unverified. PM-AUD-002 Partially Addressed; ADR-010 Open.


## P-07.5 WS-4 event owner decision batch — 2026-12-18

Prepared `P07_EVENT_OWNER_DECISION_BATCH.md` 0.1.2 with 31 candidate event families and 141 candidate producer-consumer assignments reconciled from PHYSICAL_EVENT_CONTRACTS.md. It groups EVT-OPEN-001..008 into one decision-ready review. No schemas/edges/subscriptions approved; all eight gates remain Open; event applicability remains NotApplicable. Recommended review is per event/edge, not blanket approval of all 141 candidates.


## P-07.5 consolidated owner decision batch — 2026-12-18

Prepared P07_OWNER_DECISION_BATCH.md 0.1.1 with OD-01..OD-08: ADR-005 format, ADR-009 engine, ADR-010 matrix, remaining resolver policies, event gates, workload baseline, LDM-OPEN-011 privacy/legal and separate physical-model acceptance. Recommended package disposition: continue evidence work under already approved contracts and keep unresolved gates open. Package-level disposition can be accepted together or amended row-by-row. No new architecture choice is approved by the batch.
