# HLA — дорожная карта и контроль этапов

**Версия:** 1.0.48  
**Дата:** 2026-12-19

Порядок этапов утверждён и не меняется без обоснования и согласования. Каждый этап проходит цикл: планирование → реализация → проверка → аудит → отчёт → приёмка. Переход к следующему этапу — после успешной проверки и приёмки текущего.

| № | Этап | Краткий результат | Статус |
|---:|---|---|---|
| 1 | Аудит проекта | Проверенное исходное состояние, дефекты, риски, baseline и приёмка | Accepted (2026-12-17) |
| 2 | Архитектурная спецификация | Полная согласованная целевая архитектура, требования, диаграммы, ADR и критерии | Accepted (2026-12-17) |
| 3 | Модель данных | Проверенная доменная и физическая модель данных | In Progress — проектирование начато после приёмки этапа 2 |
| 4 | Инфраструктура | Воспроизводимая среда разработки и развёртывания | Planned |
| 5 | Ядро приложения | Базовая структура приложения и сквозные технические контракты | Planned |
| 6 | Контентная система | Каноническая модель и управление контентом | Planned |
| 7 | Научный аппарат | Источники, цитирование, доказательства и научные связи | Planned |
| 8 | Граф знаний | Узлы, типизированные связи, визуализация и операции с графом | Planned |
| 9 | Редакционная система | Роли, workflow, рецензирование и публикация | Planned |
| 10 | Импорт | Проверяемый импорт контента и метаданных | Planned |
| 11 | Поиск | Единый поиск по сущностям и контенту | Planned |
| 12 | Публичный интерфейс | Пользовательский интерфейс и навигация | Planned |
| 13 | Образовательные модули | Образовательные маршруты и учебные функции | Planned |
| 14 | ИИ-интеграции | Контролируемые ИИ-помощники и интеграции | Planned |
| 15 | Комплексное тестирование | Сквозные, нагрузочные, security и acceptance проверки | Planned |
| 16 | Запуск | Приёмка релиза и ввод в эксплуатацию | Planned |

## Контроль этапов

1. Планирование.
2. Реализация.
3. Проверка.
4. Аудит.
5. Отчёт.
6. Приёмка.

Этап не закрывается без проверки критериев и достаточных свидетельств. Фундаментальные решения и необратимые действия согласуются с владельцем. После успешной приёмки работа автоматически продолжается со следующего этапа, если не требуется отдельное решение владельца.

Подробные критерии уточняются в соответствующей спецификации до начала реализации. Этап 2 принят владельцем 2026-12-17; этап 3 активирован. Этап 3 должен завершиться проектированием, проверкой и явной приёмкой до перехода к этапу 4.


## Контрольная точка этапа 3 — 2026-12-17

Каталог сущностей сверён с 25 FR, 20 NFR и 12 module contracts; отчёт `docs/data-model/DATA_MODEL_AUDIT.md` 0.1.0 Draft. Обнаружены DM-AUD-001..008. Этап 3 остаётся In Progress; логическая ER-модель ещё не начата и заблокирована до устранения ownership/semantic gaps. Следующий результат — согласованный `ENTITY_CATALOG.md` и повторный аудит.

## Контрольная точка этапа 3 — 2026-12-17

Каталог сущностей 1.0.0 прошёл повторную проверку: 25 FR, 20 NFR, ownership 12 модулей; findings DM-AUD-001..008 закрыты документарно. Создан `DATA_MODEL_AUDIT.md` 0.2.0 Passed и начат `LOGICAL_DATA_MODEL.md` 0.1.0 Draft. Этап 3 остаётся In Progress; следующий gate — аудит логической модели и разрешение LDM-OPEN-001..013. Физическая модель/DDL/миграции до прохождения этого gate не создаются.

## Контрольная точка этапа 3 — логическая модель, 2026-12-17

Проведён consistency review логической модели против 12 module contracts, 25 FR и 20 NFR. Созданы LOGICAL_MODEL_AUDIT.md 0.2.0 (Conditional Pass), DATA_DICTIONARY.md 0.1.0 и LOGICAL_MODEL_ACCEPTANCE.md 0.2.0. LOGICAL_DATA_MODEL.md обновлён до 0.2.0 с corrective changes и исправленными ER views. Этап 3 остаётся In Progress. Финальная приёмка логической модели ожидает подтверждения LDM-OPEN-001/003/013 и повторного read-back. Физическая модель и DDL заблокированы до этой приёмки.


## Контрольная точка этапа 3 — повторный аудит и готовность логической модели, 2026-12-17

Владелец подтвердил LDM-OPEN-001/003/013. LOGICAL_DATA_MODEL 0.3.0 и DATA_DICTIONARY 0.2.0 обновлены; LOGICAL_MODEL_AUDIT 0.3.0 Passed; LOGICAL_MODEL_ACCEPTANCE 0.3.0 Ready for owner acceptance. Проверены 12/12 module boundaries, 25/25 FR, 20/20 NFR; 9 node types и 8 relation groups сохранены. LDM-OPEN-011 остаётся privacy/legal deferred gate. Проверка документарная/статическая; Mermaid renderer и runtime/DB проверки не выполнялись. SQL/DDL/миграции не создавались. Этап 3 остаётся In Progress; требуется явная приёмка логической модели владельцем перед физическим моделированием.


## Контрольная точка этапа 3 — логическая модель принята, физическая модель начата, 2026-12-17

Владелец принял LOGICAL_DATA_MODEL 0.3.0; LOGICAL_MODEL_ACCEPTANCE 0.4.0 Accepted. Созданы PHYSICAL_DATA_MODEL 0.1.0 (PostgreSQL candidate; ADR-009 Open) и PHYSICAL_MODEL_AUDIT 0.1.0 Draft. PM-AUD-001..012 требуют проработки. Следующий результат — физический словарь и детальная проверка физического отображения 101 каталожной записи, ограничений и требований. SQL/DDL/миграции пока не создавать.


## Контрольная точка этапа 3 — физический словарь, 2026-12-17

Создан PHYSICAL_DATA_DICTIONARY.md 0.1.0 Draft; mapping 101/101 catalog IDs подтверждён read-back. PHYSICAL_DATA_MODEL.md обновлён до 0.2.0 (добавлен M-10 import report); PHYSICAL_MODEL_AUDIT.md 0.2.0 фиксирует статусы PM-AUD-001..012. PM-AUD-004 закрыт на уровне mapping; PM-AUD-001/002/003/005 частично адресованы; остальные открыты/deferred. Этап 3 остаётся In Progress. Следующие deliverables: per-FK action/deferrability matrix, row-level FR/NFR physical traceability, ER views, index-query map и повторный аудит. SQL/DDL/миграции не создавались.


## Контрольная точка этапа 3 — FK matrix, traceability and ER views, 2026-12-17

Созданы PHYSICAL_TRACEABILITY.md 0.1.0 (25/25 FR, 20/20 NFR), PHYSICAL_INTEGRITY_MATRIX.md 0.1.0 и PHYSICAL_ER_VIEWS.md 0.1.0 с candidate index-to-query map. PM-AUD-007 закрыт документарно; PM-AUD-006/008/012 частично адресованы. Renderer и DB/workload tests не выполнялись. Этап 3 остаётся In Progress; физический аудит Draft. DDL/миграции не создавались.


## Контрольная точка этапа 3 — enforcement и consistency, 2026-12-17

Создан PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.0; физическая модель 0.3.0; FK matrix 0.3.0; ER coverage 0.1.0. Статически сопоставлены 59 FK-marked columns; три overview ER views содержат 22/90 таблиц. Аудит 0.3.0 остаётся Draft / review required; PM-AUD-001/002/003/005/006/008/009/012 частично адресованы, PM-AUD-007 документарно закрыт, PM-AUD-010 deferred, PM-AUD-011 Open. Этап 3 In Progress; DDL/миграции не создавались.


## Контрольная точка этапа 3 — четвёртый цикл, 2026-12-17

Созданы первые Draft-артефакты для provenance/lifecycle reconciliation, field-specific typed reference registry и event/Outbox/Inbox inventory. Сверка provenance/lifecycle пока выполнена на уровне 12 модулей, а не каждого aggregate/table. Typed allowlists и event contracts остаются кандидатными и требуют разрешения открытых вопросов и owner/contract review. PHYSICAL_MODEL_AUDIT.md 0.5.0 — NOT PASSED; PM-AUD-002/005/009 partially addressed, PM-AUD-012 remains open/partial (22/90 tables in overview diagrams; complete relationship registry and renderer validation pending). Этап 3 In Progress. ADR-009/ADR-005 Open; LDM-OPEN-011 privacy/legal gate remains. SQL/DDL/migrations запрещены до Passed audit и отдельной явной приёмки.


Дополнительная контрольная точка: повторная проверка integrity matrix обнаружила семь дублирующихся строк, которые удалены в версии 0.4.0. Остаётся расхождение между 60 local-FK candidate relationship rows и ранее заявленными 59 FK-marked columns; требуется строгая column-level сверка. PM-AUD-006 остаётся partially addressed, этап 3 In Progress, аудит NOT PASSED.


## Контрольная точка этапа 3 — ER registry, 2026-12-17

Владелец согласовал компактные тематические ER views + исчерпывающий реестр. Создан PHYSICAL_ER_REGISTRY.md 0.1.0: 90/90 candidate tables, 60 local-FK relationship rows, 40 field-specific typed-reference contracts, 9 typed/no-direct-FK crosswalk rows. 22/90 diagram nodes remain intentional overview coverage; full static table inventory is 90/90. Static uniqueness checks passed (90 table IDs, 60 FK row IDs, 40 typed-reference IDs). PHYSICAL_ER_COVERAGE.md 0.2.0; PHYSICAL_ER_VIEWS.md 0.2.0; PHYSICAL_MODEL_AUDIT.md 0.7.0 — NOT PASSED. PM-AUD-012 Partially Addressed; Mermaid renderer validation pending. PM-AUD-006 Partially Addressed; 60 relationship rows vs historical 59 FK-marked columns need column/member reconciliation. Этап 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred; no SQL/DDL/migrations.


## Контрольная точка этапа 3 — FK column-level reconciliation, 2026-12-17

Завершена статическая сверка локальных FK между physical inventory и integrity matrix. Реестр: 60 constraints (57 simple + 3 composite), 63 column memberships, 60 distinct child columns. После раскрытия composite members множества столбцов inventory и matrix совпадают: 0 missing, 0 extra, 0 duplicate. Исправлено имя `science.evidence_assessment.component_id` (nullable composite FK) в PHYSICAL_DATA_MODEL.md 0.5.0. Создан PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1. PM-AUD-006 addressed at static/documentary level; engine-specific DB/DDL validation remains open. PHYSICAL_MODEL_AUDIT.md 0.8.0 — NOT PASSED. Stage 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred; no SQL/DDL/migrations.


## Контрольная точка этапа 3 — provenance/lifecycle row coverage, 2026-12-17

PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.2.1 расширяет module-first pass 0.1.0 до 90/90 записей физического ER-реестра: 87 доменных таблиц + 3 ops-owned таблицы. Каждая строка получила отдельный disposition по provenance, lifecycle, versioning, alias/merge. LPR-001..008 сохранены.

PM-AUD-005 остаётся Partially Addressed: coverage gap закрыт документарно, но source physical inventory/dictionary ещё не содержит полной owner-local provenance envelope, transition ledgers, immutable version contracts, alias resolver history и merge consumer reconciliation. PHYSICAL_MODEL_AUDIT.md 0.9.1 / NOT PASSED; PHYSICAL_MODEL_REVIEW_REPORT.md 0.4.1 / NOT PASSED. Stage 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 Deferred; no SQL/DDL/migrations.


Дополнительная static verification: 87/87 доменных table IDs и field-list text совпадают между PHYSICAL_DATA_MODEL.md 0.5.0 и PHYSICAL_ER_REGISTRY.md 0.2.0; 3 ops-owned tables доводят registry до 90. Lifecycle matrix совпадает с 90/90 registry IDs, без missing/extra/duplicates. PM-AUD-005 остаётся Partially Addressed; это не снимает overall NOT PASSED.


## Контрольная точка этапа 3 — корректирующее проектирование PM-AUD-005, 2026-12-17

Подготовлен интегрированный Draft `PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 для operation envelope, owner-local transition history, Knowledge Core merge, межмодульных ссылок, domain versioning и event contracts. Связанные physical artifacts и audit/review reports обновлены. Это design proposal, не owner-approved physical baseline. PM-AUD-005 remains Partially Addressed; overall physical audit NOT PASSED. Следующий gate — owner review CD-OPEN-001..010, затем материализация одобренных структур в inventory/dictionary и повторная registry reconciliation. Этап 3 In Progress; SQL/DDL/migrations запрещены до Passed audit и отдельной приёмки.

## Контрольная точка этапа 3 — одобрение CD-OPEN и материализация корректирующей модели, 2026-12-17

Владелец явно одобрил CD-OPEN-001..010. PHYSICAL_CORRECTIVE_DESIGN.md обновлён до 0.2.0. PHYSICAL_DATA_MODEL.md 0.7.0 содержит 12 owner-local state_transition ledgers и 2 Knowledge Core merge-support tables; PHYSICAL_DATA_DICTIONARY.md 0.3.0 описывает поля; PHYSICAL_ER_REGISTRY.md 0.3.0 и PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.4.0 расширены на 14 структур (ожидаемый inventory 104); PHYSICAL_ER_COVERAGE.md 0.4.0 отражает 22/104 compact overview nodes. Typed-reference registry 0.3.0 и event contracts 0.3.0 учитывают одобренные принципы.

PM-AUD-005 remains Partially Addressed; overall physical audit NOT PASSED. Следующий gate — точная 104-row/field-list/source-to-registry reconciliation, per-aggregate state machine/provenance completion, TR/EVT contract closure and repeat audit. Этап 3 In Progress. ADR-005/ADR-009/ADR-010 Open; LDM-OPEN-011 Deferred. SQL/DDL/migrations запрещены до Passed audit и отдельной явной приёмки.


## Контрольная точка этапа 3 — точная сверка 104 таблиц, 2026-12-17

Статическая сверка завершена: PDM 0.7.0, ER registry 0.4.0 и lifecycle matrix 0.5.0 содержат одинаковые 104 schema.table IDs (missing=0, extra=0, duplicate=0); field lists PDM↔registry совпадают 104/104 (mismatch=0). Это закрывает документарную сверку inventory, но не PM-AUD-005 целиком. Остаются per-aggregate state machines, provenance applicability, Knowledge Core resolver/merge tests, TR/EVT contracts, privacy/legal gate и полный аудит. Этап 3 In Progress; общий аудит NOT PASSED; DDL запрещён.


## Контрольная точка этапа 3 — aggregate lifecycle state machines, 2026-12-18

Создан `PHYSICAL_LIFECYCLE_STATE_MACHINES.md` 0.1.0 Draft с candidate aggregate state machines для 12/12 модулей. Для каждого aggregate kind заданы состояния, разрешённые переходы, logical capability keys, guards, actor/reason/decision requirements, version/idempotency rules, terminality/reversibility и provenance applicability. Определены cross-module consumer invariants и будущие contract-test criteria.

Синхронизированы PDM 0.8.0, physical dictionary 0.4.0, lifecycle reconciliation 0.6.0, event contracts 0.4.0 и physical audit 1.3.0. PM-AUD-005 продвинут до candidate aggregate-level coverage, но остаётся Partially Addressed. Требуются owner/contract crosswalk, ADR-010 permissions, TR/EVT closure, resolver/merge tests and privacy/legal gate. Общий физический аудит NOT PASSED; этап 3 In Progress. 104-table inventory unchanged. SQL/DDL/migrations не создавались.

## Контрольная точка этапа 3 — strict lifecycle crosswalk and contract-test design, 2026-12-18

Создан `PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md` 0.1.0. Проверены 12/12 owner-local allowlists и 50/50 aggregate kinds между PDM §21.1 и lifecycle matrix. Структурное покрытие полное, но field/semantic/workflow alignment частичен: выявлено 25 findings LSM-XW-001..025. Подготовлены 50 aggregate-level future test suites и 16 cross-cutting suites; тесты не запускались.

Lifecycle matrix 0.2.0; PDM 0.9.0; lifecycle/provenance reconciliation 0.7.0; event contracts 0.5.0; physical audit 1.4.0. PM-AUD-005 remains Partially Addressed; overall physical audit NOT PASSED; Stage 3 In Progress. Следующий шаг — разрешить findings по зависимостям, получить owner decisions, закрыть ADR-010/TR/EVT contracts and privacy/legal gate, затем повторить аудит. DDL запрещён до Passed + explicit owner acceptance.


## План выполнения этапа 3 — рабочая декомпозиция (2026-12-18)

### Где мы находимся

Этап 3 остаётся **In Progress**. Логическая модель принята владельцем; физическая модель Draft, полный аудит **NOT PASSED**. P-01..P-05 owner decisions приняты и синхронизированы на уровне design. P-06 статически подтвердил 101/101 catalog mappings; 104/104 candidate table IDs (90 base + 14 corrective); 12/12 owner-local ledgers; 50/50 aggregate kinds. Lifecycle matrix содержит 296 transition edges; 31 typed-reference fields и 31 candidate event names (141 candidate consumer assignments) сверены. В crosswalk 79 unique future test IDs; ни один не исполнялся.

Все LSM-XW-001..025 адресованы на уровне принятых owner design decisions, но не являются runtime-verified. Текущие P-06 blockers: пять неоднозначных transition-code labels; TR-OPEN-001..008; EVT-OPEN-001..008; per-code field applicability; ADR-009/005/010 и LDM-OPEN-011. PM-AUD-005 остаётся Partially Addressed.

### Рабочие пакеты и порядок

| Пакет | Область | Findings | Требуемый результат |
|---|---|---|---|
| 3A | Knowledge Core identity, lifecycle, aliases, merge/retire | LSM-XW-004..006 | Канонические состояния Knowledge Entity; согласованные alias/external identifier/duplicate candidate contracts; строгие merge/retire state machines и критерии завершения consumer reconciliation |
| 3B | Content и media | LSM-XW-007..008 | Разделение scan outcome, rights decision и availability; правила связи content item, revision, freeze и publication snapshots |
| 3C | Scientific Apparatus и Graph | LSM-XW-009..010 | Состояния научных записей и association eligibility без смешения с editorial/publication; governance и versioning восьми групп отношений |
| 3D | Editorial workflow | LSM-XW-011..013 | Канонические state codes, appeal outcomes, return/resubmission, publication attempts, republish и emergency unpublish |
| 3E | Import & Data Quality | LSM-XW-014 | Точные retry/cancel/reject/reconciliation edges и отчётность по всем owner command receipts |
| 3F | Search, Learning, AI, Public Experience, Administration | LSM-XW-015..019 | Явные retry/rebuild/recovery paths, version guards, provider/tool separation и governance failure semantics |
| 3G | Сквозные контракты | LSM-XW-020..025 | Правила полей provenance/version, capability authorization, typed references, event mapping и privacy/retention boundaries |
| 3H | Нормализация и проверка | Связанные findings и PM-AUD-001..012 | Единые реестры state/transition codes, field requirements, typed-reference allowlists, event producer/consumer contracts; производные test vectors; повторная статическая сверка и полный audit |

### Правило выполнения каждого пакета

Для каждого пакета выполнять один и тот же короткий цикл:
1. Сверить физические поля и словарь с module contracts и workflows.
2. Выписать конкретные противоречия/неопределённости; не заполнять пробелы предположениями.
3. Предложить владельцу только те решения, которые действительно меняют доменные инварианты или необратимое поведение; показывать варианты с кнопками.
4. После решения синхронизировать source model, dictionary, lifecycle matrix, crosswalk и связанные contracts.
5. Обновить будущие contract-test criteria и выполнить документарную сверку/read-back.
6. Зафиксировать disposition finding: Addressed at design level, Deferred with explicit gate или Open. Не объявлять runtime test Passed.

### Ближайшая работа: P-06 / пакет 3H — финальная нормализация

P-01..P-05 уже приняты и синхронизированы на уровне design. Продолжить P-06:
- нормализовать пять неоднозначных transition-code случаев, не подменяя owner decision предположением;
- получить owner decisions по TR-OPEN-001..008 и завершить field-specific target allowlists;
- сверить 31 typed-reference field с resolver/version/snapshot/visibility/authorization requirements;
- оставить 31 event name и 141 candidate consumer assignments в статусе candidate до решения EVT-OPEN-001..008; event emission только по явно approved edge;
- завершить per-transition Required/Optional/NotApplicable profiles и повторно сверить provenance/version applicability;
- повторить аудит PM-AUD-001..012 и оформить отдельный acceptance package только при Passed.

Пока PM-AUD-001/002/003/005 не закрыты или не получили согласованный bounded disposition, физический аудит не может быть объявлен Passed.

### Критерии выхода из этапа 3

Этап 3 можно предъявлять к приёмке только когда:
- все 50 aggregate state machines имеют согласованные state codes, transitions, guards, owner commands, fields и workflow references;
- 25 LSM-XW findings закрыты, либо имеют явно согласованный и ограниченный deferred disposition без скрытого блокирования;
- 104 candidate table/field inventories и все реестры имеют точную документарную согласованность;
- PM-AUD-001..012 имеют обоснованный disposition и физический аудит получает **Passed**; privacy/legal gate LDM-OPEN-011 и другие deferred items не замалчиваются и имеют явный согласованный порядок/границу;
- будущие test vectors определены; все проверки, которые можно выполнить без DDL, выполнены и задокументированы; ограничения статической проверки перечислены;
- выпущен пакет приёмки физической модели и получена отдельная явная приёмка владельца.

До выполнения этих критериев SQL/DDL/migrations и production implementation физической схемы не начинать.

### Контроль длительности и защита от бесконечного проектирования

Не возвращаться к повторной полной инвентаризации 104 таблиц, если не изменился источник. Пакеты 3A–3G (P-01..P-05) считать принятыми на уровне design; работать только с остатками P-06/3H, фиксировать новые расхождения и проверять связанные артефакты точечно. После закрытия каждого пакета сразу переходить к следующему без дополнительного запроса «Дальше». Если вопрос не блокирует целостность модели, безопасности или критерии аудита, записывать его как ограниченный deferred item с владельцем и этапом закрытия, а не расширять бесконечно текущий пакет.

## P-06 checkpoint — 2026-12-18

Статическая сверка обнаружила и устранила документарные несогласованности: семь устаревших key/reference summaries синхронизированы в ER Registry; неверный подсчёт 40 typed-reference contracts исправлен на 31 field-specific entries плюс восемь отдельных TR-OPEN decisions; producer-local outbox insertion явно сделан conditional on approved event edge. Проверены 104/104 table IDs, 101/101 catalog mappings, 50/50 aggregate kinds, 296 transition edges, 31 typed references, 31 candidate events/141 candidate consumer assignments и 79 future test IDs.

Пять transition-code ambiguities и owner policy gates остаются открытыми. Audit 1.8.5 NOT PASSED; review 1.2.5 NOT PASSED. P-06 In Progress; этап 3 In Progress. No DDL/SQL/migrations/runtime or executable tests.

## P-06 checkpoint update — 2026-12-18

P-06 owner decision set is accepted in full (13/13). Transition normalization and 306 per-code field profiles are synchronized. Eight typed-reference policy questions are resolved at design level. Repeat physical audit remains NOT PASSED due independent DB/runtime/resolver/test/event/workload/content-format/privacy gates. Stage 3 remains In Progress; no DDL/SQL/migrations.

## P-06 typed-reference cross-document cleanup — 2026-12-18

TR-OPEN-001..008 owner decisions have been accepted at design level and synchronized across the typed-reference, ER, enforcement, lifecycle, crosswalk and IAM documents. They are not active owner-decision blockers; resolver implementation/evidence remains part of PM-AUD-002. Remaining independent gates: ADR-005 content format/round-trip; ADR-009 database/constraints; ADR-010 authorization matrix; ADR-011 workload/ACL baseline; EVT-OPEN-001..008; LDM-OPEN-011; resolver/runtime tests; Mermaid and DB relationship validation. Stage 3 remains In Progress and no DDL/SQL/migrations are authorized.

## ADR-005 evidence preparation — 2026-12-18

A decision-ready ADR-005 comparison package has been prepared. Next sequence: clarify article Markdown policy scope; implement isolated candidate serializers/round-trip harness without production storage changes; run common fixture corpus and safe-rendering/schema-evolution checks; obtain owner decision; synchronize approved format. Until then ADR-005 and PM-AUD-011 remain Open, content_body payload type remains abstract, and Stage 3 remains In Progress.


## P-07 approved — 2026-12-18

Владелец утвердил единый пакет P-07 для закрытия независимых evidence gates. Создан P07_EVIDENCE_GATE_REGISTER.md 0.4.1; первичная инвентаризация и readiness выполняются. ADR-005 prototype run 001 выявил дефект A и подтвердил ограниченный round-trip B/C на одной синтетической модели; ADR-005/PM-AUD-011 остаются Open. Database, Mermaid, workload/ACL, authorization, event transport и privacy/legal gates не закрыты. Physical audit 1.9.3 NOT PASSED; Stage 3 In Progress; физическая модель не принята. SQL/DDL/migrations запрещены до Passed audit и отдельной явной приёмки.

P-07.1 documentary reconciliation: ADR registry 1.2.1 and IAM access model 0.3.3 were aligned to existing owner decisions; current physical artifact source-reference headers were reconciled/read back. No architecture or technology choice was made; audit remains NOT PASSED.

P-07 checkpoint: gate register 0.4.1; physical audit 1.9.3 NOT PASSED; review report 1.2.9 NOT PASSED. Source-reference header reconciliation read-back completed. Independent DB, Mermaid, authorization, event, workload and privacy/legal evidence remains outstanding; Stage 3 In Progress.

## P-07.3 execution checkpoint — 2026-12-18

ADR-005 corpus run 002 completed: 15/15 A/B/C round-trips across synthetic F-02..F-06, 51 assertions, 0 failures. Option A prototype now preserves exact Markdown body; F-03 includes nested paragraph coverage. Reproducible harness and machine results committed. PM-AUD-011 Partially Addressed; ADR-005 remains Open.

SQLite 3.46.1 in-memory synthetic constraint probe: 8/8 selected engine-behavior checks passed. This is not complete HLA DB validation; ADR-009 and P07-G07 remain Open. Physical audit 1.9.4 remains NOT PASSED; Stage 3 In Progress; no SQL/DDL/migrations or physical acceptance.


## P-07.3 parallel workstreams checkpoint — 2026-12-18

ADR-010 accepted-invariant probe: 23/23 pure-function checks passed; full permission matrix/runtime boundary remain open. Event gate reconciliation created; EVT-OPEN-001..008 remain Open, 31 candidate events/141 candidate consumer assignments and 306 NotApplicable transition profiles unchanged. Workload/ACL benchmark protocol created; no benchmark run. LDM-OPEN-011 remains Deferred.

Physical audit 1.10.0 and review report 1.2.15 remain NOT PASSED. Stage 3 In Progress; no independent gate closed; no SQL/DDL/migrations or physical-model acceptance.


## P-07.3 / P-07.4 runtime capability checkpoint — 2026-12-18

SQLite extended probe 6/6 Pass on SQLite 3.46.1 (synthetic engine behavior only); combined with earlier SQLite probe 8/8. PostgreSQL unavailable in current environment; no cross-engine validation. FTS5 Cyrillic exact-token smoke passed but no language relevance/ACL/workload benchmark. ADR-009/011 remain Open. Resolver, event and workload gates remain open. Audit 1.10.1 NOT PASSED; Stage 3 In Progress; no SQL/DDL/migrations or physical acceptance.


## P-07.4 resolver evidence design — 2026-12-18

Подготовлен тест-план typed-reference resolver: 31/31 registry fields и 20 fail-closed/positive vectors. Реальные resolver adapters и permissions matrix не исполнены; ADR-010 и PM-AUD-002 остаются open/partial. SQLite extended synthetic checks 6/6 Pass, PostgreSQL недоступен. Gate register 0.4.9; audit 1.10.2 NOT PASSED; review 1.2.16 NOT PASSED. Stage 3 In Progress; no DDL/SQL/migrations.


## P-07.3 ADR-005 supplementary probe — 2026-12-18

ADR-005 parser/sanitizer component probe 29/29 Pass (16 parser cases, 12 hostile HTML/URL cases, 1 SafeLoader case); no A/B/C serializer execution or fuzz/XSS/migration certification. ADR-005 0.4.1 remains Open. Typed-reference resolver plan 31/31 fields and 20 vectors is design only. SQLite extended probe 6/6; PostgreSQL unavailable. Audit 1.10.3 NOT PASSED; review 1.2.17 NOT PASSED; Stage 3 In Progress; no DDL/SQL/migrations.


## ## P-07.5 unified evidence execution — 2026-12-18

Все оставшиеся P-07.3/P-07.4 и последующие зависимые проверки объединены в один пакет `P07_UNIFIED_EXECUTION_PACKAGE.md` 0.1.0 с шестью параллельными workstreams и единым integrated re-audit. Независимые owner gates сохраняются. Текущий audit 1.10.4 NOT PASSED; review 1.2.18 NOT PASSED; Stage 3 In Progress. Никаких gate closures или физических schema решений этим планом не сделано.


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

## Контрольная точка этапа 3 — P-07.5, 2026-12-19

Добавлены исполняемые serializer-linked ADR-005 и resolver policy-boundary probes и CI job для повторного запуска ADR-005, resolver, IAM и workload/ACL проверок. GitLab pipeline завершился до создания jobs из-за обязательной identity verification; новые probes не исполнены. Этап 3 остаётся In Progress, физический аудит NOT PASSED, независимые gates Open. Следующий шаг — пройти identity verification, выполнить CI и только затем обновить disposition по фактическим machine-readable результатам.


## 2026-12-19 — Переход на GitHub

Каноническое место разработки: https://github.com/shubinlabs/human-life-architecture, ветка main. GitHub Pages deployment подтверждён. P-07.5 evidence CI run 13 завершился success; artifact hla-p07-evidence-13 скачан и проверен. Результаты: ADR-005 corpus 51; component 420/420; parser/security 29/29; serializer-linked 87/87; resolver test doubles 100/100 (8/31 fields); resolver boundary 88/88; IAM 23/23 + supplementary 12/12; workload/ACL 19/19. P07_EVIDENCE_GATE_REGISTER 0.6.2 и P07_UNIFIED_EXECUTION_PACKAGE 0.1.7 обновлены; checkpoint 003 создан. Фокусный delta review обновил PHYSICAL_MODEL_AUDIT 1.11.3 и PHYSICAL_MODEL_REVIEW_REPORT 1.2.27. Это synthetic/test-double evidence, не production validation; независимые gates остаются Open, physical audit NOT PASSED, Stage 3 In Progress. Следующий шаг — продолжить независимые блокированные workstreams и затем выполнить integrated PM-AUD-001..012 re-audit. Защита main не настроена (protected=false).


## P-07.5 evidence delta — 2026-12-19

GitHub Actions run 13 успешно завершён; machine artifact скачан и проверен. P07_5_EXECUTION_CHECKPOINT_003.md фиксирует точные результаты и ограничения. P07_EVIDENCE_GATE_REGISTER 0.6.2 и execution package 0.1.7 синхронизированы. Фокусный delta review обновил PM-AUD-002/008/011, сохранив Partially Addressed и общий verdict NOT PASSED. Следующая работа: PostgreSQL/full-model constraint evidence, Mermaid rendering passed 9/9 and ER node/edge coverage reconciled; remaining work includes production owner resolver/full IAM matrix, exact event decisions, approved workload baseline и privacy/legal review; затем интегрированный аудит всех PM-AUD-001..012. Никаких gate closures, SQL/DDL/migrations или physical acceptance.


## GitHub branch governance — 2026-12-19

- Canonical GitHub account login: shubinlabs (same account previously named pavel-shubin; account ID 52544144). Canonical repository: https://github.com/shubinlabs/human-life-architecture; public site: https://shubinlabs.github.io/human-life-architecture/.
- Each stage/work package is developed in its own stage-<number>/<work-package> branch based on main.
- Independent corrections from parallel chats use separate chat-fixes/<topic> branches based on the active stage branch and PR back into that stage branch. Independent project-wide corrections use a separate chat-fixes/<topic> based on main and PR into main; maintenance changes use maintenance/<topic>.
- A completed stage is integrated into main only through a Pull Request after applicable checks, audit, read-back and acceptance. No direct working commits to main.
- GitHub currently reports branch protection disabled; enabling a ruleset for main and required status checks is still pending and must not be represented as already enforced.
- Initial active Stage 3 task branch: stage-03/mermaid-er-audit.


## P-07.5 WS-6 Mermaid rendering and ER coverage — 2026-12-19

- Active Stage 3 branch: stage-03/mermaid-er-audit-v4.
- GitHub Actions workflow: HLA Mermaid validation, run 16; run URL: https://github.com/shubinlabs/human-life-architecture/actions/runs/50391986371; conclusion: success.
- Pinned renderer: Mermaid CLI 11.4.2; GitHub-hosted Ubuntu/Node.js 22/Python 3.13; Puppeteer configured with no-sandbox flags for the hosted runner.
- Rendered 9/9 fenced Mermaid blocks successfully: six architecture diagrams and three physical ER views. SVG artifact: hla-mermaid-rendered-16 (artifact ID 17268252467; 49,220 bytes), uploaded and available in the workflow run.
- ER coverage check passed: 3 ER views, 56 relationship lines, 63 unique diagram entities, 104 registry tables, 63/63 exact entity-to-registry matches, 41 tables intentionally omitted from compact overview nodes.
- Static edge crosswalk: 60 local-FK constraint rows / 58 unique parent-child table pairs; six conceptual typed-reference associations are explicitly distinguished from FKs; nine unique FK pairs are intentionally not drawn in the compact views and are listed in PHYSICAL_ER_VIEWS.md / PHYSICAL_ER_COVERAGE.md.
- P07-G08 Passed at documentation/render scope; PM-AUD-012 Passed at bounded documentary/render scope. This does not validate database constraints or production relationships.
- PostgreSQL/DDL/runtime referential-integrity validation remains unrun; ADR-009 remains Open. Overall physical audit remains NOT PASSED; other independent evidence gates remain open/deferred. No SQL/DDL/migrations or physical-model acceptance.


## 2026-12-19 — HLA branch handoff after Mermaid/ER closure

- PR #4 (GitHub account rename and branch governance) merged into main: https://github.com/shubinlabs/human-life-architecture/pull/4.
- PR #7 (Mermaid rendering and ER coverage) merged into main: https://github.com/shubinlabs/human-life-architecture/pull/7.
- Canonical GitHub identity remains the same account ID 52544144, now named shubinlabs. Canonical repository and Pages URLs use shubinlabs.
- Active Stage 3 continuation branch: stage-03/p07-next-evidence-gates, created from the post-merge main.
- P07-G08 and PM-AUD-012 are Passed at bounded documentary/render scope. Run 36 revalidated the latest PR branch: 9/9 Mermaid blocks rendered; ER node mapping 63/63; 104 registry tables; artifact hla-mermaid-rendered-36 uploaded.
- Next executable workstream: P07-G01 expanded property/fuzz testing plus migration/backward-compatibility and editorial diff/merge evidence using only synthetic fixtures F-02..F-06. F-01 remains excluded until provenance/permission is confirmed. Do not select a canonical content format; ADR-005 remains Open.
- After executable P07-G01 work, continue other unblocked evidence workstreams, preserve unresolved owner decisions as blockers, then run the integrated PM-AUD-001..012 re-audit.
- Other gates remain open/deferred; physical audit remains NOT PASSED; Stage 3 remains In Progress. No SQL/DDL/migrations or physical-model acceptance.


## 2026-12-19 — Package 1 property/migration evidence

 
## Evidence checkpoint 003 — deterministic property and migration probe (2026-12-19)

- Workflow: [HLA Package 1 property and migration evidence](https://github.com/shubinlabs/human-life-architecture/actions/runs/50403036163), **SUCCESS** on exact head `f8b249aff612764c518dcd64dd0eed34a59a1929`.
- Environment: GitHub-hosted Ubuntu; Python 3.13.18; pinned dependencies from `adr005-harness/requirements.txt`.
- Executed **962/962 assertions**: 128 deterministic synthetic F-02-derived documents × A/B/C (384 semantic round-trip assertions + 384 deterministic-encoding assertions); 64 illustrative v1→v3 migration chains with reverse migration, JSON import/export and staged-import rollback (192 assertions); two rejection checks for unknown schema version and lossy downgrade.
- Machine-readable artifact: `hla-package-01-property-migration-2` (artifact ID `17273172002`); corpus SHA-256 `38e57dbcf26cd4dbd91c225f3254a3001bf5b4cfecab95d279dc32c50b28c603`.
- Scope limits: F-02 synthetic seed only; F-01 excluded. Migration chain is an illustrative in-memory envelope, not a production migration engine or compatibility guarantee; rollback checks source snapshot isolation, not database transaction behavior. No format selected.
- Disposition: additional bounded evidence only. ADR-005 / P07-G01 remain **Open** pending broader corpus/security/migration evidence and explicit owner decision.

- Next Package 1 work remains broader generated grammar/security coverage, migration compatibility against defined candidate evolution requirements, representative diff/merge scenarios and owner decision. Continue independent Packages 2, 3, 4, 5 and 6 within their dependency boundaries.
