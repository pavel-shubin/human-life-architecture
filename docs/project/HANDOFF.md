# HLA — передача контекста

**Версия:** 1.3.17  
**Актуально на:** 2026-12-18  
**Репозиторий:** pavel-shubin/human-life-architecture · branch main

## Обязательный протокол

В начале сессии читать HANDOFF.md → PROJECT_STATE.md → ROADMAP.md, затем только относящиеся к задаче спецификации. В процессе фиксировать решения, изменения, проверки и дефекты в GitLab. В конце обновлять PROJECT_STATE.md, HANDOFF.md, WORK_LOG.md и CHAT_LOG.md. Не считать запись успешной без read-back.

## Текущая точка

- Этап 1 «Аудит проекта» — **Accepted 2026-12-17** с сохранёнными ограничениями и findings.
- Этап 2 «Архитектурная спецификация» — **Accepted 2026-12-17**; явная приёмка владельца получена.
- Этап 3 «Модель данных» — **In Progress**; logical model Accepted; P-01..P-06 owner decisions приняты и синхронизированы на design level; P-07 active. Physical model Draft; physical audit 1.9.4 NOT PASSED.
- Все решения владельца DEC-01..DEC-12 — **Accepted**.
- ADR-016, ADR-017 и ADR-018 — **Accepted**; ADR-017 фиксирует versioned role/permission catalogs, ADR-018 — IAM-02-OPEN-01..06, включая Superseded/Retired semantics.
- Программирование production-системы не начиналось. Этап 2 принят; этап 3 активен.

## Принятые архитектурные ограничения

1. Модульный монолит, 12 логических модулей.
2. Каждый модуль владеет своими данными и инвариантами; взаимодействие через явные application contracts; прямой cross-module table access и циклические зависимости запрещены.
3. Девять утверждённых типов узлов и восемь групп отношений сохраняются.
4. Один канонический версионируемый источник контента; формат хранения остаётся Open до сравнительной проверки.
5. Целевая модель — публичная научно-образовательная платформа с защищёнными административной и редакционной зонами. На этапе разработки и ранней эксплуатации допустимо локальное размещение; local profile не открывается в Интернет по умолчанию.
6. Разделены технические и научно-редакционные полномочия.
7. WCAG 2.2 AA — целевой стандарт.
8. Внешняя передача данных ИИ выключена по умолчанию; allowlist и human approval обязательны; автономная публикация запрещена.
9. ZIP-import — quarantine → validate → stage → preview → approve → apply → reconcile/report; импорт не публикует.
10. Search/graph/HTML/public read models — производные и перестраиваемые; search engine выбирается после тестов.
11. SLO/RPO/RTO — после workload baseline; backup подтверждается restore drill.

## Артефакты этапа 3

- `ENTITY_CATALOG.md` 1.0.0 Baseline; `DATA_MODEL_AUDIT.md` 0.2.0 Passed.
- `LOGICAL_DATA_MODEL.md` 0.3.0 Accepted; `LOGICAL_MODEL_ACCEPTANCE.md` 0.4.0 Accepted; logical audit 0.3.0 Passed (documentary/static).
- `PHYSICAL_DATA_MODEL.md` 0.18.9 Draft; 104 candidate tables; PostgreSQL candidate only, ADR-009 Open.
- `PHYSICAL_DATA_DICTIONARY.md` 0.13.7 Draft; 101/101 catalog mappings.
- `PHYSICAL_ER_REGISTRY.md` 0.4.2 Draft; 104/104 table IDs; 31 field-specific typed-reference entries.
- `PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md` 0.7.3 Draft; 104/104 candidate IDs.
- `PHYSICAL_LIFECYCLE_STATE_MACHINES.md` 0.10.8 Draft; 50 aggregate kinds, 306 normalized transition codes.
- `PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md` 0.11.10 Draft; 50/50 aggregate suites; future CTs are not assumed executed.
- `PHYSICAL_TYPED_REFERENCE_REGISTRY.md` 0.4.5 Draft; 31 field entries; owner decisions accepted at design level; resolver tests remain open.
- `PHYSICAL_EVENT_CONTRACTS.md` 1.1.6 Draft; 31 candidate event names, 141 candidate producer/consumer assignments; EVT-OPEN-001..008 remain.
- `PHYSICAL_ENFORCEMENT_DESIGN.md` 0.1.3 Draft; conditional event/outbox atomicity; no executable DDL.
- `PHYSICAL_INTEGRITY_MATRIX.md` 0.5.0 Draft; 60 local FK constraints, 63 memberships, 60 distinct child columns.
- `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1; 60/60 distinct child columns reconciled statically.
- `PHYSICAL_MODEL_AUDIT.md` 1.9.9 **NOT PASSED**; `PHYSICAL_MODEL_REVIEW_REPORT.md` 1.2.14 **NOT PASSED**; owner acceptance not requested.
- `P07_EVIDENCE_GATE_REGISTER.md` 0.4.6; `ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.4.0; `ADR-005_COMPARISON_RUN_002.md` 0.1.0; ADR-005 harness and results committed; SQLite and IAM invariant probes, event reconciliation and workload/ACL protocol recorded.
- `PHYSICAL_CORRECTIVE_DESIGN.md` 0.7.3; CD-OPEN-001..010 and P-01..P-04 contracts incorporated.
- `IAM_ACCESS_CONTROL_MODEL.md` 0.3.3; common authorization boundary; ADR-010 exact matrix remains open.

## Архитектурные документы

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

## Открытые технические решения

ADR-009 — конкретный стек; ADR-005 — формат канонического контента; ADR-010 — identity provider/session/MFA и полная permissions matrix; ADR-011 — поисковый движок; ADR-013 — численные SLO/RPO/RTO и backup provider/location; hosting/network implementation. Эти вопросы не блокируют архитектурный baseline, если спецификация явно фиксирует критерии выбора и этап закрытия.

## Точка продолжения

P-07.3 active. ADR-005 corpus run 002 completed: F-02..F-06 × A/B/C = 15/15 round-trips Pass, 51 assertions, zero failures. Option A preserves the exact Markdown body with constrained YAML metadata; F-03 covers nested paragraph structure. F-01 remains excluded pending provenance/permission. ADR-005 remains Open pending broader grammar, security/fuzz, migration/backward-compatibility and editorial ergonomics evidence.

SQLite 3.46.1 isolated in-memory probe passed 8/8 synthetic engine-behavior checks. This does not validate the full HLA candidate model and does not select SQLite. Continue P-07.3 with independent DB, authorization/resolver, event, workload/ACL, Mermaid and privacy/legal workstreams. Keep all owner-decision boundaries intact.

Physical audit 1.9.4 remains NOT PASSED; Stage 3 In Progress. Physical-model acceptance package is not ready. SQL/DDL/migrations remain prohibited until Passed audit and separate explicit owner acceptance.

## Ограничения достоверности

- Полные оригинальные тексты пяти утверждённых архитектурных пакетов не обнаружены в текущем дереве; использовать только подтверждённое содержание и не называть реконструкцию оригиналом.
- Ручные проверки прототипа и их ограничения описаны в docs/audit/DEFECT_REGISTER.md.
- Наличие архитектурного контроля в документе не означает, что он уже реализован или runtime-tested.


## Обновление 2026-12-17 — повторный аудит и пакет приёмки этапа 2

Архитектурный комплект 1.0.0 доработан: MODULE_CONTRACTS, DOMAIN_MODEL, WORKFLOWS, SECURITY_DEPLOYMENT, REQUIREMENTS (25 FR/20 NFR), TRACEABILITY (25/25 и 20/20), QUALITY_AND_ACCEPTANCE, ADR-001..016. Повторный документарный аудит выполнен; disposition ARCH-FND-001..011 зафиксирован в ARCHITECTURE_AUDIT.md. Подготовлен docs/architecture/STAGE_02_ACCEPTANCE.md со статусом Ready for owner acceptance.

Текущий статус: этап 2 ожидает явной приёмки владельца. Не начинать этап 3/production implementation. Остаточные технические решения и ограничения перечислены в пакете приёмки.


## 2026-12-17 — Приёмка этапа 2 и запуск этапа 3

Владелец явно принял этап 2 («Да, принимаю»). Этап 2 переведён в Accepted; пакет docs/architecture/STAGE_02_ACCEPTANCE.md обновлён. Активирован этап 3 «Модель данных». Следующая работа — проектирование логической и физической моделей, правил владения данными, целостности, версионирования, provenance, канонического контента, миграций и проверок. Production implementation не начинать преждевременно.


## 2026-12-17 — Проверка каталога по требованиям и module contracts

Создан `docs/data-model/DATA_MODEL_AUDIT.md` 0.1.0 Draft. Сверены 25 FR, 20 NFR и все 12 module contracts. FR: 17 Covered / 8 Partial; NFR: 7 Covered / 6 Partial / 7 Cross-cutting. Findings DM-AUD-001..008 перечислены в отчёте. Главные несогласованности: Class K/D/V/R/P не проставлен по строкам; G-05 назначен Administration & Audit в каталоге, но Graph & Relations в контракте; P-08/O-03 дублируют Audit Event; K-07/S-06 допускают двойную identity Source; scientific profiles Claim/Argument/Evidence требуют явных ссылок на canonical node; provenance/lifecycle и reference-data governance требуют границ хранения; visibility/routes/operational observability требуют уточнения.

**Точка продолжения:** не создавать LOGICAL_DATA_MODEL.md до исправления DM-AUD-001..008 и повторной проверки. Начать с обновления ENTITY_CATALOG.md, согласовав его с MODULE_CONTRACTS.md; затем повторить FR/NFR и ownership audit. Не создавать SQL/миграции и не начинать production implementation.

## 2026-12-17 — Каталог принят как baseline; создана логическая модель

`ENTITY_CATALOG.md` зафиксирован как 1.0.0 Baseline. Повторный аудит `DATA_MODEL_AUDIT.md` 0.2.0 Passed: 25/25 FR Covered; 20/20 NFR учтены (9 покрыты предметными записями/процессами, 11 сквозными механизмами); 12/12 module ownership Pass; DM-AUD-001..008 Resolved. Каталог содержит 101 классифицированную запись K/D/V/R/P, duplicate IDs = 0, O-03 удалён. `MODULE_CONTRACTS.md` обновлён до 1.0.1.

Создан `docs/data-model/LOGICAL_DATA_MODEL.md` 0.1.0 Draft. Содержит aggregate boundaries 12 модулей, связи/cardinalities, cross-module references, identity/uniqueness/integrity, lifecycle/versioning, provenance/audit/retention, visibility vs IAM ACL, transaction/orchestration boundaries и 3 Mermaid ER diagrams.

**Точка продолжения:** проверить LOGICAL_DATA_MODEL.md против 12 contracts, 25 FR/20 NFR; проверить ER-diagrams, cardinalities, optionality, identity/profile boundaries, transaction and lifecycle constraints. Разрешить или явно disposition LDM-OPEN-001..013. Подготовить `LOGICAL_MODEL_AUDIT.md`. Физическую модель-кандидат и миграции не начинать до логического аудита. SQL/DDL и production implementation не создавать.

## 2026-12-17 — Logical model audit checkpoint

Проверены LOGICAL_DATA_MODEL 0.1.0, ENTITY_CATALOG 1.0.0, DATA_MODEL_AUDIT 0.2.0, MODULE_CONTRACTS 1.0.1, REQUIREMENTS и TRACEABILITY. Выполнены corrective updates: LOGICAL_DATA_MODEL 0.2.0; LOGICAL_MODEL_AUDIT 0.2.0; DATA_DICTIONARY 0.1.0; LOGICAL_MODEL_ACCEPTANCE 0.2.0. Модель отражает 12 module ownership boundaries, 25 FR и 20 NFR; девять типов узлов и восемь групп отношений сохранены. Статус — Conditional Pass, не финальная приёмка.

**Точка продолжения:** получить подтверждение владельца по трём рекомендациям LDM-OPEN-001 (Claim/Hypothesis profile XOR), LDM-OPEN-003 (Argument components и Evidence–Claim associations), LDM-OPEN-013 (atomic/composite Evidence). После ответа внести итоговые формулировки, повторить consistency/read-back, закрыть пакет логической модели на Ready for owner acceptance. Privacy/legal retention policy имеет отдельный gate; сроки не назначать. SQL/DDL/миграции и физическую модель не начинать до явной приёмки логической модели.


## 2026-12-17 — Подтверждение решений владельца и повторный аудит логической модели

Владелец подтвердил LDM-OPEN-001 (Claim XOR Hypothesis), LDM-OPEN-003 (Argument Components и Evidence–Claim Association), LDM-OPEN-013 (атомарность Evidence и компонентная структура). Подтверждение внесено в модель и словарь.

- LOGICAL_DATA_MODEL.md 0.3.0 — решения нормативно зафиксированы; готова к приёмке владельцем.
- DATA_DICTIONARY.md 0.2.0 — добавлены логические атрибуты, cardinalities и invariants научных записей.
- LOGICAL_MODEL_AUDIT.md 0.3.0 — повторный аудит Passed на документарном/статическом уровне.
- LOGICAL_MODEL_ACCEPTANCE.md 0.3.0 — Ready for owner acceptance; отдельная явная приёмка ещё не получена.
- 12/12 module boundaries, 25/25 FR, 20/20 NFR; девять типов узлов и восемь групп отношений сохранены.
- LDM-OPEN-011 privacy/legal retention policy остаётся deferred с обязательным gate; сроки и правовые основания не назначены.
- Mermaid диаграммы проверены статически, Mermaid renderer не запускался. Runtime/DB/security/WCAG tests не заявляются.
- SQL/DDL, физическая схема и миграции не создавались.

**Следующий шаг:** получить явную приёмку логической модели от владельца. До этого не переходить к физической модели и не создавать SQL/DDL/миграции.


## 2026-12-17 — Приёмка логической модели и запуск физического проектирования

Владелец явно принял LOGICAL_DATA_MODEL 0.3.0 («Принимаю. Создавай физическую модель»). LOGICAL_MODEL_ACCEPTANCE обновлён до 0.4.0; LMA-ACC-13 Accepted. Созданы PHYSICAL_DATA_MODEL.md 0.1.0 и PHYSICAL_MODEL_AUDIT.md 0.1.0 Draft. PostgreSQL остаётся кандидатом, ADR-009 Open. Начальный аудит выявил PM-AUD-001..012. Следующая работа — физический словарь, mapping 101 catalog entries, exact keys/FK/check/delete semantics, typed target registry, ER views, index-query map, row-level FR/NFR traceability. LDM-OPEN-011 privacy/legal gate сохраняется. SQL/DDL/миграции не создавались.


## 2026-12-17 — Физический словарь и mapping каталога

Создан `docs/data-model/PHYSICAL_DATA_DICTIONARY.md` 0.1.0 Draft: типовой профиль физических типов, 101/101 mapping каталожных записей, critical field contracts, typed target registry families, delete/update/version policy. В исходном inventory обнаружен пропуск M-10 Import Report; кандидат `ingest.import_report` добавлен в PHYSICAL_DATA_MODEL.md 0.2.0. PHYSICAL_MODEL_AUDIT.md обновлён до 0.2.0: PM-AUD-004 закрыт на уровне mapping; PM-AUD-001/002/003/005 частично адресованы; остальные findings остаются open/deferred. HLA-DM-019 In Progress; DM-020 done at mapping level; DM-021/022 In Progress; DM-023 Open; DM-024 blocked. Следующий шаг — complete FK behavior/deferrability matrix, row-level FR/NFR physical traceability, ER views, index-to-query map и дальнейшая детализация critical constraints. SQL/DDL/миграции не создавать до Passed audit и отдельной приёмки физической модели.


## 2026-12-17 — FK matrix, physical traceability and ER views

Созданы `PHYSICAL_TRACEABILITY.md` 0.1.0 (25/25 FR и 20/20 NFR mapped), `PHYSICAL_INTEGRITY_MATRIX.md` 0.1.0 (local FK behavior, delete/update/deferrability, typed refs, composite constraints) и `PHYSICAL_ER_VIEWS.md` 0.1.0 (три Mermaid ER views, candidate index-to-query map). PHYSICAL_MODEL_AUDIT.md обновлён: PM-AUD-007 addressed at documentary mapping level; PM-AUD-006/008/012 partially addressed. Renderer, DB, EXPLAIN, concurrency/security/performance tests не выполнялись. Следующий шаг — проверить полную полноту FK matrix относительно всех candidate tables, разрешить PM-AUD-001/002/003, выбрать module-local outbox/inbox disposition, затем повторить consistency audit. Этап 3 In Progress; DDL запрещён до Passed audit и owner acceptance.


## 2026-12-17 — Третий цикл физической модели: enforcement и consistency

Создан `PHYSICAL_ENFORCEMENT_DESIGN.md` 0.1.0: K-04/K-08 authoritative slot XOR, deferred cross-table enforcement/concurrency lock, field-specific typed target allowlists/owner resolvers, producer-local outbox + consumer-local inbox atomicity (at-least-once). PHYSICAL_DATA_MODEL.md обновлён до 0.3.0; ops оставлен для migration/backup/health, доменные outbox/inbox — module-local conditional structures. PHYSICAL_INTEGRITY_MATRIX.md обновлён до 0.3.0: stale learning/AI names corrected, relation.relation_type_id added, current inventory aligned; static check found all 59 FK-marked columns represented (including composite self-FKs and nullable staging refs). Created PHYSICAL_ER_COVERAGE.md 0.1.0: 22/90 tables represented in three overview diagrams, 68 omitted; PM-AUD-012 remains partial. PHYSICAL_MODEL_AUDIT.md updated to 0.3.0; all findings still not Passed. Next: reconcile lifecycle/provenance row-by-row; finish final target-kind allowlists against contracts; enumerate event-producing/consuming modules from actual event contracts; expand ER views or obtain owner decision on compact views + authoritative machine-readable inventory; rerun audit. No SQL/DDL/migrations or runtime tests. Stage 3 In Progress.


## 2026-12-17 — Повторный аудит физической модели: NOT PASSED

Подготовлен `PHYSICAL_MODEL_REVIEW_REPORT.md` 0.1.0; `PHYSICAL_MODEL_AUDIT.md` обновлён до 0.4.0. Verdict NOT PASSED. PM-AUD-001/002/003/005 High остаются partially addressed; PM-AUD-009/012 требуют дальнейшего закрытия; PM-AUD-010 deferred; PM-AUD-011 Open. Owner acceptance package не выпускается и approval не запрашивается. Следующая работа: row-level lifecycle/provenance reconciliation, окончательные allowlists по контрактам, event-contract producer/consumer inventory, решение/доработка ER coverage и renderer check. Этап 3 In Progress. No DDL/SQL/migrations.


## 2026-12-17 — Четвёртый цикл физической модели

Текущая точка:
- Этап 3 In Progress; логическая модель принята, физическая модель 0.3.0 Draft.
- PHYSICAL_MODEL_AUDIT.md 0.5.0 — NOT PASSED; owner acceptance package не выпускается.
- Первый проход provenance/lifecycle/aliases/merge/versioning охватывает 12 модулей, но ещё не каждую физическую таблицу/aggregate; LPR-001..008 открыты.
- PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.1.0 содержит candidate field-specific allowlists; TR-OPEN-001..008 открыты, финальные наборы не утверждены.
- PHYSICAL_EVENT_CONTRACTS.md 0.1.0 содержит candidate producers/consumers; EVT-OPEN-001..008 открыты, точные event schemas и async edges не утверждены.
- ER coverage остаётся 22/90 table nodes; требуется полный relationship inventory и проверка Mermaid renderer либо явное owner decision по компактной системе.
- PM-AUD-001..012 должны быть повторно проверены; ADR-009 и ADR-005 Open; LDM-OPEN-011 privacy/legal gate не снят.
- No SQL/DDL/migrations. Не создавать до Passed audit и отдельной явной приёмки физической модели.

Следующие действия: aggregate/table-level provenance and lifecycle matrix; resolve typed-reference open decisions against contracts/permissions; finalize producer-consumer event edges and payload schemas; prepare exhaustive ER table/FK/typed-reference inventory and validate rendering; final audit.


## 2026-12-17 — FK matrix correction

PHYSICAL_INTEGRITY_MATRIX.md 0.5.0 was deduplicated after a machine scan found seven repeated relationship rows. Current unique row counts: 69 relationship/reference rows, 60 local-FK candidate rows, 9 typed/no-direct-FK rows. This does not yet reconcile with the previously reported 59 FK-marked columns; column-level/composite-FK reconciliation remains open and PM-AUD-006 is Partially Addressed. PHYSICAL_MODEL_AUDIT.md is 0.6.0, NOT PASSED. Do not claim exhaustive FK coverage yet. Stage 3 remains In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred; no SQL/DDL/migrations.


## 2026-12-17 — Пятое обновление физической модели: ER registry

Владелец согласовал три компактных тематических ER views + исчерпывающий статический реестр. Текущие артефакты:
- PHYSICAL_ER_VIEWS.md 0.2.0 — три обзорных диаграммы, 22/90 nodes intentionally.
- PHYSICAL_ER_COVERAGE.md 0.2.0 — owner decision and coverage semantics.
- PHYSICAL_ER_REGISTRY.md 0.1.0 — 90/90 candidate tables, 60 local-FK relationship rows, 40 field-specific typed-reference contracts, 9 typed/no-direct-FK matrix crosswalk rows.
- Static uniqueness checks: 90 table IDs, 60 FK row IDs, 40 typed-ref IDs; no duplicates. Table classification 41 local-FK-bearing, 17 typed-ref-only, 9 both, 23 root/registry/projection/independent.
- PHYSICAL_MODEL_AUDIT.md 0.7.0 and PHYSICAL_MODEL_REVIEW_REPORT.md 0.2.0 remain NOT PASSED. PM-AUD-012 partially addressed, Mermaid renderer not run; PM-AUD-006 partially addressed, FK column/member reconciliation pending.
- Stage 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred. No SQL/DDL/migrations.

Next: reconcile FK relationship rows to physical FK columns and composite members; complete aggregate/table-level provenance/lifecycle/merge/version reconciliation; resolve typed-reference and event contract open items; obtain/execute Mermaid validation; repeat PM-AUD-001..012 audit. No DDL before Passed audit and explicit owner acceptance.


## 2026-12-17 — Шестой цикл: FK column-level reconciliation

- PHYSICAL_DATA_MODEL.md 0.5.0: evidence_assessment component field standardized as nullable `component_id composite FK`, consistent with dictionary and matrix.
- PHYSICAL_INTEGRITY_MATRIX.md 0.5.0: 60 local FK constraint rows (57 simple + 3 composite), 63 column memberships, 60 distinct child columns.
- PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1: static crosswalk; model/matrix sets match exactly, 0 missing, 0 extra, 0 duplicate declarations.
- Special cases included: 3 PK/FK, 2 self-FK columns, 3 nullable/conditional local FK columns, shared composite-member columns.
- PM-AUD-006 addressed at static/documentary reconciliation level; engine-specific FK semantics, DDL compilation and DB/runtime tests remain open.
- PHYSICAL_ER_REGISTRY.md 0.2.0; PHYSICAL_ER_VIEWS.md 0.3.0; PHYSICAL_ER_COVERAGE.md 0.3.0; PHYSICAL_MODEL_AUDIT.md 0.8.0; PHYSICAL_MODEL_REVIEW_REPORT.md 0.3.0.
- Overall audit remains NOT PASSED; Stage 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred; no SQL/DDL/migrations.


## 2026-12-17 — Седьмой цикл: aggregate/table-level lifecycle and provenance reconciliation

- PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.2.0 expands the 0.1.0 module-first pass to 90/90 PHYSICAL_ER_REGISTRY rows: 87 domain tables + 3 ops-owned tables.
- Each row has a role and provenance, lifecycle, versioning, alias/merge disposition. Conditional producer-local outbox and consumer-local inbox patterns are assessed separately; they are not fixed ops tables.
- LPR-001..008 retained. Table-level coverage is complete, but missing provenance envelopes, transition ledgers, version snapshot contracts, alias resolver history and merge consumer reconciliation remain.
- PM-AUD-005 remains Partially Addressed; PHYSICAL_MODEL_AUDIT.md 0.9.0 and PHYSICAL_MODEL_REVIEW_REPORT.md 0.4.0 remain NOT PASSED.
- ADR-009/ADR-005 Open; LDM-OPEN-011 Deferred; Stage 3 In Progress. No SQL/DDL/migrations or owner acceptance.
- Next: define shared logical operation/history envelope; Knowledge Core alias/merge completion semantics; per-consumer merge commands against typed-ref registry; normalize Science/Content/Editorial/AI provenance/version; align state machines with event contracts.


## 2026-12-17 — Дополнительная проверка source-to-registry

PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.2.1 фиксирует строгую сверку: 87/87 domain table IDs и field lists совпадают между PHYSICAL_DATA_MODEL.md 0.5.0 и PHYSICAL_ER_REGISTRY.md 0.2.0; плюс 3 ops-owned tables. Матрица содержит 90/90 уникальных registry rows, missing/extra/duplicates = 0. PM-AUD-005 остаётся Partially Addressed из-за неустранённых design gaps; audit NOT PASSED.


## 2026-12-17 — Корректирующее проектирование PM-AUD-005

Создан `docs/data-model/PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 Draft — интегрированная proposal по operation/actor/provenance/correlation envelope, owner-local transition history, Knowledge Core lifecycle/merge, межмодульным typed-reference последствиям, версиям Knowledge/Content/Science/Editorial/AI и event contracts.

Связанные документы обновлены: PHYSICAL_DATA_MODEL 0.6.0; PHYSICAL_DATA_DICTIONARY 0.2.0; PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION 0.3.0; PHYSICAL_TYPED_REFERENCE_REGISTRY 0.2.0; PHYSICAL_EVENT_CONTRACTS 0.2.0; PHYSICAL_MODEL_AUDIT 1.0.0; PHYSICAL_MODEL_REVIEW_REPORT 0.5.0.

Статус: design proposal drafted, owner review pending. PM-AUD-005 remains Partially Addressed; physical audit NOT PASSED; no acceptance package. 90/90 remains table-level coverage only. No SQL/DDL/migrations. ADR-009/ADR-005 Open; LDM-OPEN-011 Deferred.

**Точка продолжения:** owner review CD-OPEN-001..010; затем внесение согласованных структур/полей в physical inventory/dictionary, синхронизация ER registry и повторная проверка PM-AUD-005. Не начинать DDL.

## 2026-12-17 — Принятие CD-OPEN-001..010 и корректирующая материализация

Владелец ответил «да», что зафиксировано как Accepted для CD-OPEN-001..010 в PHYSICAL_CORRECTIVE_DESIGN.md 0.2.0. В PDM 0.7.0 добавлены 12 owner-local state_transition ledgers и 2 Knowledge Core merge tables; dictionary 0.3.0 описывает поля; ER registry 0.3.0 и lifecycle reconciliation 0.4.0 получили 14-row addenda; ER coverage 0.4.0 — 22/104 overview nodes. Typed refs 0.3.0 и events 0.3.0 обновлены в части принятых принципов.

Проверено наличие 14/14 новых table IDs в PDM/registry/lifecycle addenda и наличие 12 module-local ledgers. Полная 104-row/field-list reconciliation ещё не завершена. PM-AUD-005 remains Partially Addressed; audit NOT PASSED; no owner acceptance package. No SQL/DDL/migrations.

**Точка продолжения:** exact 104-table and field-list reconciliation; aggregate-specific state machine and provenance detail; final typed-reference/event crosswalk; repeat audit. DDL remains prohibited.


## 2026-12-17 — Точная сверка 104 таблиц завершена

PDM 0.7.0, ER registry 0.4.0 и lifecycle matrix 0.5.0 синхронизированы: 104/104 schema.table IDs, missing=0, extra=0, duplicate=0; PDM↔registry field lists 104/104 exact, mismatches=0. Статическая проверка подтверждена повторным чтением GitLab main. PM-AUD-005 остаётся Partially Addressed по семантическим пробелам; общий audit 1.2.0 NOT PASSED. Следующий шаг — aggregate-specific state machines, provenance applicability, resolver/merge contract tests, TR/EVT closure and repeat audit. DDL не создавать.


## Обновление 2026-12-18 — матрица lifecycle агрегатов

- Создан `docs/data-model/PHYSICAL_LIFECYCLE_STATE_MACHINES.md` 0.1.0 Draft: candidate state machines for aggregate kinds across 12/12 modules.
- PDM 0.8.0; dictionary 0.4.0; lifecycle reconciliation 0.6.0; event contracts 0.4.0; audit 1.3.0.
- PM-AUD-005 remains Partially Addressed; overall physical audit NOT PASSED. Matrix is documentary candidate, not owner-approved implementation baseline.
- No SQL/DDL/migrations; ADR-005/009/010 Open; TR-OPEN-001..008 and EVT-OPEN-001..008 Open; LDM-OPEN-011 Deferred.

**Точка продолжения:** провести crosswalk всех aggregate kinds/states/transitions с физическим словарём, module contracts и workflows; разрешить неоднозначные состояния/переходы и связать только обоснованные transitions с approved event/typed-reference contracts. Затем повторить аудит PM-AUD-005. DDL запрещён до Passed audit и отдельной явной приёмки.

## Обновление 2026-12-18 — strict lifecycle crosswalk

- `PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md` 0.1.0: 50/50 aggregate kinds structurally matched; 25 findings LSM-XW-001..025; 50 aggregate test suites + 16 cross-cutting suites designed.
- PDM 0.9.0; lifecycle matrix 0.2.0; lifecycle reconciliation 0.7.0; event contracts 0.5.0; physical audit 1.4.0.
- PM-AUD-005 remains Partially Addressed; overall audit NOT PASSED. No tests executed, no DDL/migrations.
- Next: resolve the 25 crosswalk findings in dependency order, obtain explicit owner decisions where required, then freeze state/transition registry and derive executable test vectors. ADR-010, TR/EVT open items and LDM-OPEN-011 remain gates.


## Текущий рабочий блок — IAM-02

- IAM-01 принят: вариант B. См. docs/architecture/ADR/ADR-017-IAM-VERSIONED-ROLE-PERMISSION-CATALOGS.md.
- PDM 0.11.0; physical dictionary 0.6.0; lifecycle state machines 0.3.0; lifecycle crosswalk 0.3.0; typed refs 0.4.0; event contracts 0.6.0; module contracts 1.0.2; workflows 1.0.1; physical audit 1.5.0 NOT PASSED. LSM-XW-001 addressed at design level.
- IAM-02 полностью согласован на уровне owner decisions IAM-02-OPEN-01..06; LSM-XW-002 addressed at design level. ADR-018 и связанные документы синхронизированы.
- IAM-03: см. docs/data-model/IAM_CREDENTIAL_ROTATION_MODEL.md 0.1.0. Предложены отдельные transitions старого Compromised→Revoked и нового ∅→PendingVerification, связанные operation_id/correlation_id; подготовлены пять owner decisions IAM-03-OPEN-01..05.
- Следующий шаг: продолжить LSM-XW-004..025 и связанные field/typed-reference/event contracts; LSM-XW-003 addressed at design level.
- Physical audit NOT PASSED; SQL/DDL/migrations запрещены до Passed audit + отдельной явной приёмки.


## Следующий шаг

- IAM-03-OPEN-01..05 accepted; see IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0.
- Не закрывать TR-OPEN-004 (service_principal), EVT-OPEN-006 (точная sync/cache boundary), ADR-010 capability/role matrix и LDM-OPEN-011 privacy/legal retention без отдельных решений/проверок.
- Этап 3 In Progress; physical audit 1.6.0 NOT PASSED; SQL/DDL/migrations запрещены.


## Обновление 2026-12-18 — IAM-03 принят владельцем

Владелец принял все пять решений IAM-03. IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0 — Accepted design baseline. PDM 0.13.0, physical dictionary 0.8.0, lifecycle state machines 0.5.0, lifecycle crosswalk 0.5.0, event contracts 0.8.0, physical audit 1.7.0 и review report 1.1.0 синхронизированы. LSM-XW-003 Addressed at design level. PM-AUD-005 остаётся Partially Addressed, общий физический аудит NOT PASSED. Не создавать SQL/DDL/migrations до Passed audit и отдельной явной приёмки физической модели.

Следующая точка: продолжить LSM-XW-004..025 в согласованной очередности, затем повторить field/typed-reference/event reconciliation и PM-AUD-005. TR-OPEN-004, EVT-OPEN-006, ADR-010 и LDM-OPEN-011 остаются отдельными gates.


## Обновление 2026-12-18 — LSM-XW-004 принят владельцем

Владелец выбрал вариант C: knowledge_entity states = Active, Protected, Retired, Merged; Retiring существует только в retire_operation. Синхронизированы PDM 0.14.0, dictionary 0.9.0, lifecycle state machines 0.6.0, crosswalk 0.6.0, corrective design 0.3.0 и project registers. LSM-XW-004 Addressed at design level. Следующий шаг — LSM-XW-005, затем LSM-XW-006. Операционные retry/receipt детали не закрыты; PM-AUD-005 remains Partially Addressed, overall physical audit NOT PASSED. No DDL/runtime/tests.



## Current continuation — LSM-XW-006

LSM-XW-005 is owner-accepted and addressed at design level. Current data-model versions: PDM 0.15.0; dictionary 0.10.0; lifecycle state machines 0.7.0; crosswalk 0.7.0; corrective design 0.4.0. Future suites CT-KNOW-02..04 added (not executed). Next inspect exact LSM-XW-006 crosswalk row and relevant merge/retire operation, consumer receipt, event and module workflow contracts. Resolve state transitions, mandatory receipt dispositions, partial failure, retry/idempotency, cancellation and recovery. Do not infer exactly-once or distributed transactions. Physical audit remains NOT PASSED; SQL/DDL/migrations prohibited.



## Обновление 2026-12-18 — LSM-XW-006 принят владельцем

LSM-XW-006 Addressed at design level. Решения: owner-local durable receipts для retire без отдельной таблицы; Failed terminal, восстановление только через NeedsReconciliation до Failed, после Failed — compensating operation. Спецификации: PDM 0.16.0 §23; dictionary 0.11.0 §4.9; lifecycle state machines 0.8.0 §12; crosswalk 0.9.1 §13; event contracts 0.9.0 §13; corrective design 0.5.0 §9. Будущие CT-KNOW-05..07 детализированы, не запускались.

Receipt storage остаётся owner-local через существующие reconciliation/inbox/aggregate-history механизмы; нет новой retire receipt table/global receipt table. Точное field mapping не утверждено и требует отдельной сверки. No new physical fields approved. Не заявлять runtime/DB enforcement или тестовый evidence. Physical audit NOT PASSED; DDL/migrations запрещены. Следующий шаг — LSM-XW-007 (media asset: scan, rights and availability dimensions).



## Обновление 2026-12-18 — LSM-XW-007 принят владельцем

LSM-XW-007 Addressed at design level. Владелец выбрал contextual availability (A): вычисление для конкретного typed use_context, без единого глобального availability флага. Документы: PDM 0.17.0 §24; dictionary 0.12.0 §4.10; lifecycle 0.9.0 §13; crosswalk 0.10.0 §14 и CT-CONT-03/04; corrective design 0.6.0 §10; event contracts 1.0.0 §14.

Независимые измерения: scan_status Pending/Scanning/Passed/Failed/Error/Stale, checksum/scanner-policy bound; rights_status Unknown/PendingReview/Granted/Restricted/Denied/Revoked/Expired, versioned/evidenced/scope-bound; lifecycle Active/Retired; availability derived per use_context as Available/Restricted/Pending/Unavailable with fail-closed precedence. content_asset_reference activation and serving are usage-context-specific. No new table/column/context schema approved; exact physical mapping deferred to field-level reconciliation. CT-CONT-03/04 not executed. Physical audit NOT PASSED; DDL/migrations prohibited. Next: LSM-XW-008 (content item/revision freeze ownership and coupling).

## Текущая рабочая точка — после P-01 (2026-12-18)

P-01 принят полностью: LSM-XW-008..010, все 11 решений — A. Синхронизированы PDM 0.18.0, dictionary 0.13.0, lifecycle 0.10.0, crosswalk 0.11.0, corrective design 0.7.0, events 1.1.0, audit 1.8.0, review 1.2.0 и проектные регистры. Read-back/сверка выполнены. Frozen только у content_revision, immutable/no thaw; correction=new revision; одна активная линия content+locale; exact freeze token; Editorial owns unpublish/retract. Scientific lifecycle отделён от epistemic/evidence/consensus/editorial; Complete структурный; Evidence–Claim независима; Source Verified identity/provenance only. Graph сохраняет фиксированную восьмёрку; Graph owns taxonomy; type versions immutable; deprecation не переписывает relations. CT-CONT-05..08, CT-SCI-01..05, CT-GRAPH-01..04 определены, не выполнялись. Новых таблиц/полей нет; field mapping открыт. Следующий пакет P-02: LSM-XW-011..013. Перед работой читать crosswalk, editorial sections PDM/dictionary/lifecycle, WORKFLOWS, MODULE_CONTRACTS и event contracts. DDL/migrations запрещены до Passed audit и отдельной приёмки.



## Текущая рабочая точка — после P-02 (2026-12-18)

P-02 принят полностью: LSM-XW-011..013, все 11 решений — A. Design contracts synchronized: PDM 0.18.1 §26; dictionary 0.13.1 §4.12; lifecycle 0.10.1 §16; crosswalk 0.11.1 §16; corrective design 0.7.1 §12; events 1.1.1 §16; WORKFLOWS 1.0.2 §1.6; MODULE_CONTRACTS 1.0.3. Future CT-EDIT-05..09 specified, not executed.

Ключевые правила: canonical submission machine codes; return из triage/review через ChangesRequested; resubmission сохраняет submission ID, но создаёт новый review cycle и pin нового Frozen snapshot; appeal outcomes Uphold/ReopenReview/Remand immutable; один publication_schedule ID на attempt, retry — новый ID; republish создаёт новый publication_event/snapshot; emergency unpublish — отдельная привилегированная fail-closed операция с durable audit и mandatory post-review. Новых таблиц/колонок не утверждено. Field mapping outcome/cycle/snapshot/attempt/post-review остаётся открытым.

Статический read-back и междокументная сверка выполнены для затронутых документов; no DDL/SQL/migrations/runtime tests. LSM-XW-011..013 Addressed at design level. PM-AUD-005 Partially Addressed; overall physical audit NOT PASSED; Stage 3 In Progress. ADR-010, EVT-OPEN-006, review-model policy, TR-OPEN-002, LDM-OPEN-011 remain open/deferred. Следующий пакет: P-03 Import (LSM-XW-014), затем P-04 (015–019), P-05 (020–025), P-06 final reconciliation/audit. DDL/migrations запрещены до Passed audit и отдельной приёмки.



## P-03 checkpoint — 2026-12-18

P03-01 accepted, option A: retry resumes the existing import_job with the same import_job_id and operation_id, from the last confirmed checkpoint. Completed owner operations are not replayed; retry only unconfirmed idempotent commands. Partial apply remains NeedsReconciliation until owner receipts/results are reconciled. P03-02, P03-03, P03-04 and P03-05 are still awaiting owner decisions. Do not mark LSM-XW-014 addressed or synchronize a final contract until all decisions and cross-document checks are complete. No DDL/SQL/migrations/runtime tests. Stage 3 In Progress; physical audit NOT PASSED.

## Текущая рабочая точка — после P-03 (2026-12-18)

P-03 принят владельцем полностью: P03-01..05, все варианты A. Согласованы retry/resume с сохранением import_job_id и operation_id, последняя подтверждённая контрольная точка, запрет повторного выполнения подтверждённых owner operations; cancel/reject только до Applying; после начала применения — остановка дальнейшей отправки команд и reconciliation уже отправленных операций. Каждый модуль-владелец хранит собственный durable receipt; Import & Data Quality сохраняет только собственную сводку reconciliation. ReconciliationRequired разрешается только по совпадающему owner receipt; при подтверждённом отсутствии эффекта допускается повтор той же команды с прежним idempotency key. Reported требует окончательной сверки всех записей и команд, отсутствия открытых конфликтов/reconciliation, точной привязки fingerprint/preview и полного immutable report.

Синхронизированы PDM 0.18.2, dictionary 0.13.2, lifecycle 0.10.2, crosswalk 0.11.3, corrective design 0.7.2, events 1.1.2, WORKFLOWS 1.0.3, MODULE_CONTRACTS 1.0.4, audit 1.8.2 и review 1.2.2. CT-ING-01..06 определены как будущие критерии, не исполнялись. LSM-XW-014 addressed at design level only. Receipt field mapping и owner implementation остаются открытыми; PM-AUD-005 Partially Addressed; physical audit NOT PASSED; Stage 3 In Progress. Следующий пакет — P-04 (LSM-XW-015..019), затем P-05 (020..025), P-06 — финальная сверка и аудит. SQL/DDL/migrations запрещены до Passed audit и отдельной приёмки физической модели.

## 2026-12-18 — P-04 accepted and synchronized

Owner accepted P04-01..05, all recommended option A. Search: resume same job and retry only unconfirmed work; rollback by new immutable config version. Learning: exact path version gates step availability; no automatic step-state cascade; explicit reinstatement; progress history preserved. AI: finite ai_job edge list; provider/tool invocation outcomes separate; same-key retry only with safe evidence; unknown outcome reconciles. Public: new logical build attempt/version; stale projections never serve; Redirected/Rejected terminal; Disabled reactivation requires fresh route/visibility checks. Administration: durable owner receipt required; unknown outcome reconciles; safe retry preserves idempotency key; audit_event append-only.

Synchronized PDM 0.18.3, dictionary 0.13.3, lifecycle 0.10.3, crosswalk 0.11.4, events 1.1.3, corrective design 0.7.3, WORKFLOWS 1.0.4, MODULE_CONTRACTS 1.0.5, audit 1.8.3 and review 1.2.3. GitLab read-back and cross-document checks completed successfully after synchronization. CT criteria are future-only, not executed. LSM-XW-015..019 addressed at design level only; PM-AUD-005 Partially Addressed; physical audit NOT PASSED; Stage 3 In Progress. ADR-005/009 and privacy/legal gates remain open. No DDL/SQL/migrations or physical-model acceptance. Next package P-05 (LSM-XW-020..025), then P-06.

## 2026-12-18 — P-05 accepted and synchronized

Owner accepted all six P-05 decisions A. LSM-XW-020..025 addressed at design level: deterministic per-transition field applicability; server-side owner-boundary authorization with deny-overrides-allow, SoD/COI and bounded emergency access; field-specific typed-reference resolver/fail-closed rules; opt-in event edges; owner-controlled aggregate version/fact revision/projection watermark distinctions; privacy minimization with no invented retention/erasure/legal-hold policy.

Synchronized PDM 0.18.4, dictionary 0.13.4, lifecycle 0.10.4, crosswalk 0.11.5, typed-reference registry 0.4.1, provenance reconciliation 0.7.1, event contracts 1.1.4, IAM model 0.3.1, WORKFLOWS 1.0.5, MODULE_CONTRACTS 1.0.6, audit 1.8.4 and review 1.2.4. GitLab read-back completed for all 17 affected documents; version markers, all six finding dispositions and CT-XC-01..06 were checked. Cross-document consistency checks passed. CT-XC-01..06 are future criteria only, not executed. ADR-010, TR-OPEN-001..008, EVT-OPEN-001..008 and LDM-OPEN-011 remain independent gates. PM-AUD-005 Partially Addressed; audit NOT PASSED; Stage 3 In Progress. No DDL/SQL/migrations or physical-model acceptance. Next: P-06 final reconciliation and repeat audit.

## 2026-12-18 — P-06 static reconciliation checkpoint

P-06 verified the 104-table ID set (90 base + 14 corrective), 101/101 catalog mapping, 12 owner-local ledgers, 50/50 aggregate kinds and 296 lifecycle edges. Seven stale base key/reference summaries were synchronized in ER Registry 0.4.1. The former ER Registry count of 40 typed references was corrected to 31 field-specific entries; eight TR-OPEN decisions remain separate. Event inventory has 31 candidate event names and 141 candidate consumer assignments; EVT-OPEN-001..008 remain open. The crosswalk has 79 unique future CT IDs; none executed.

Five transition-code ambiguities remain: media_asset create/ingest; import_job partial/uncertain apply; ai_suggestion accept/reject; governance_request approve/reject; staging_record confirmed owner receipt vs confirmed no-effect. Per-transition field profiles remain incomplete pending normalization. Audit 1.8.5 and review 1.2.5 are NOT PASSED; PM-AUD-005 Partially Addressed; Stage 3 In Progress. No SQL/DDL/migrations/runtime tests or physical-model acceptance.

## Continuation after P-06 owner acceptance — 2026-12-18

Owner accepted all 13 P-06 recommendations A. Synchronization completed for lifecycle codes, 306 per-transition field profiles, eight typed-reference allowlist decisions and project registers. Repeat audit is NOT PASSED. Continue by closing independent evidence gates: ADR-009 DB/constraint validation, ADR-005 content format/round-trip, ADR-010 authorization policy, ADR-011 workload/ACL benchmarks, EVT-OPEN-001..008 event contracts, LDM-OPEN-011 privacy/legal, resolver/runtime tests and Mermaid/DB relationship validation. Do not create SQL/DDL/migrations until audit Passed and separate explicit physical-model acceptance. Stage 3 remains In Progress.

Read first: this HANDOFF.md and PROJECT_STATE.md; then use only the specification needed for the next evidence gate. P-06 decision set itself does not need to be re-approved.

## Continuation after typed-reference cross-document cleanup — 2026-12-18

Cross-document contradictions left by P-06 are being reconciled. Owner decisions TR-OPEN-001..008 are synchronized across Typed Reference Registry 0.4.5, ER Registry 0.4.2, Enforcement Design 0.1.3, Lifecycle State Machines 0.10.8, Crosswalk 0.11.10, IAM model 0.3.2, PDM 0.18.8 and Audit 1.8.7. Owner decisions are closed at design level; 31 resolver implementations, authorization/visibility verification and executable tests remain open. ADR-005/009/010/011, EVT-OPEN-001..008 and LDM-OPEN-011 remain separate gates. Next: finish static cross-document/read-back validation, then prepare evidence plan and proceed with gates that can be completed without new owner policy decisions. No DDL/SQL/migrations until audit Passed and separate physical-model acceptance.

## ADR-005 continuation — 2026-12-18

ADR-005 decision package created at `docs/architecture/ADR/ADR-005-CANONICAL-CONTENT-REPRESENTATION.md` 0.1.0. It compares Markdown, structured JSON block tree and hybrid canonical envelope; defines fixture corpus, round-trip, safety, diff/migration tests and acceptance criteria. No format is selected and no test evidence is claimed. Before building isolated serializers, obtain owner clarification whether ARTICLE_CONTENT_POLICY.md applies to all platform-managed content or only project-authored articles. ADR-005 and PM-AUD-011 remain Open. Keep `content_body.payload` format-neutral; no DDL/SQL/migrations.


## ADR-005 scope decision — 2026-12-18 (latest continuation)

Owner approved Option D. ARTICLE_CONTENT_POLICY.md now applies the separate Markdown source-file rule to all articles admitted to the canonical HLA editorial corpus, regardless of origin. It excludes raw external source files, arbitrary user messages/comments/discussions, technical records, metadata and structured data. Native non-Markdown originals must be retained and not replaced by Markdown conversion.

The policy-scope question is resolved, but ADR-005 remains OPEN and PM-AUD-011 remains Open: no canonical A/B/C format is selected, serializers and comparative round-trip tests have not been implemented or executed, and no physical payload type is selected. Next: prepare a fixture manifest and test protocol covering HLA-authored, imported/editorially accepted and external/editorially processed articles, native non-Markdown originals, and non-article content as a boundary control; then run isolated A/B/C comparison. Record measured evidence and defects. Do not create SQL/DDL/migrations. Stage 3 remains In Progress and physical-model acceptance is a separate owner decision even after a Passed audit.


## ADR-005 fixture protocol — 2026-12-18

Prepared `docs/data-model/ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.1.0. It defines F-01..F-06, policy-boundary cases and ten comparative assertions for A/B/C. F-01 is an existing prototype article pending provenance/permission confirmation; F-02..F-06 are synthetic fixtures still to be created. The root `ARTICLE_CONTENT_POLICY.md` is normative; the copy under `prototype/v0.6.1/` is a historical snapshot. Next: validate F-01 provenance, create synthetic fixtures, then implement isolated serializers/harness and execute comparisons. No tests have run; ADR-005 and PM-AUD-011 remain open.


## ADR-005 fixture artifacts — 2026-12-18

Synthetic fixtures F-02..F-06 have been created under `docs/data-model/fixtures/adr005/` and read back successfully. F-05 JSON parsing passed. F-04 pairs the required Markdown editorial source with a separately retained native HTML original. F-01 remains conditional pending provenance/permission confirmation. Next: verify fixture semantics and prepare isolated A/B/C serializer harness; no comparative tests have run. ADR-005/PM-AUD-011 remain open.


## P-07 — текущая точка передачи, 2026-12-18

Владелец утвердил P-07 — комплексное закрытие независимых evidence gates одним пакетом. Инвентаризация зафиксирована в docs/data-model/P07_EVIDENCE_GATE_REGISTER.md 0.4.1 (read-back пройден). Stage 3 остаётся In Progress; физический аудит 1.9.3 NOT PASSED; физическая модель Draft; никакой отдельной приёмки модели нет.

ADR-005 run 001: docs/data-model/ADR-005_COMPARISON_RUN_001.md. Ограниченный synthetic prototype: B/C round-trip pass на одной модели; A prototype теряет Markdown link syntax и nested paragraph. F-02..F-06 прошли только отдельные syntax/boundary checks; full corpus serializer tests не выполнены; F-01 исключена до provenance/permission. ADR-005 и PM-AUD-011 Open.

Среда: Python 3.13.5 / Node 22.16.0; PyYAML, Mistune, Bleach, pytest доступны. docker, psql, Mermaid CLI не обнаружены. Поэтому DB engine constraints, Mermaid render, workload/ACL benchmarks не выполнены. Текущие source-reference headers физических артефактов и audit checked-artifact list синхронизированы/read-back; исторические dated sections остаются историческими.

Следующий шаг: продолжить P-07.3 — исправить Option A serializer и выполнить corpus-wide A/B/C tests; параллельно развивать DB constraint, full ADR-010 matrix/resolver, EVT edge, workload/ACL и privacy/legal evidence workstreams. LDM-OPEN-011 не закрывать без юридического основания и owner-approved policy. Никакого SQL/DDL/migrations до Passed audit и отдельной явной приёмки физической модели.

P-07.1 update: ADR/README.md 1.2.1 is the authoritative ADR registry; ADR-009/010/011 are sections, not missing records. ADR-018 IAM-02-OPEN-06 stale Open status was corrected to Accepted. IAM_ACCESS_CONTROL_MODEL.md 0.3.3 now aligns IAM-03-OPEN-01..05 with accepted IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0. Current source-reference headers for the physical candidate chain were synchronized and read back. This does not close ADR-010 or any runtime evidence gate.

P-07 latest artifacts: P07_EVIDENCE_GATE_REGISTER.md 0.4.1; P07_DATABASE_SEARCH_TECH_EVIDENCE.md 0.1.0; P07_IAM_CAPABILITY_INVENTORY.md 0.1.0; P07_PRIVACY_DATA_INVENTORY.md 0.1.0; ADR-005_COMPARISON_RUN_001.md 0.2.0; fixture manifest 0.3.0; ADR README 1.2.1; IAM_ACCESS_CONTROL_MODEL.md 0.3.3; PHYSICAL_MODEL_AUDIT.md 1.9.3 NOT PASSED; PHYSICAL_MODEL_REVIEW_REPORT.md 1.2.9 NOT PASSED. Current physical source-reference headers and audit source list have been read-back aligned. Remaining: repair Option A and full corpus A/B/C tests; DB engine and constraint evidence; Mermaid renderer; full ADR-010 matrix and executable resolver/security tests; event contracts; workload/ACL baseline; legal review/policy for LDM-OPEN-011. No SQL/DDL/migrations; Stage 3 In Progress.

## 2026-12-18 — P-07.3 current handoff

P-07.3 ADR-005 corpus run 002 completed: all five synthetic fixtures F-02..F-06 passed through A/B/C (15/15 round-trips, 51 assertions, zero failures). A now preserves the exact Markdown body with constrained YAML metadata; F-03 includes a nested paragraph edge case. Reproducible harness, pinned requirements, README and machine results are committed under docs/data-model/adr005-harness; run report is ADR-005_COMPARISON_RUN_002.md. F-01 remains excluded pending provenance/permission. ADR-005 remains Open; PM-AUD-011 Partially Addressed.

SQLite 3.46.1 isolated in-memory probe passed 8/8 synthetic checks (deferred composite FK, deferred failure, XOR CHECK, partial unique root, duplicate-key rejection, rollback, FK pragma). Evidence: P07_SQLITE_CONSTRAINT_PROBE.md and p07-db-probes/. This does not validate the complete HLA model or select SQLite; ADR-009/P07-G07 remain Open.

Current state: P07_EVIDENCE_GATE_REGISTER 0.4.4; ADR-005 fixture manifest 0.4.0; audit 1.9.9 NOT PASSED; review report 1.2.13 NOT PASSED; PROJECT_STATE 1.1.33. No independent gate closed. Outstanding: broader ADR-005 fuzz/security/migration/editorial ergonomics evidence; PostgreSQL and full HLA constraint validation; full ADR-010 permission matrix/resolver; EVT-OPEN-001..008; workload/ACL baseline; Mermaid render; legal review and owner-approved privacy policy. Stage 3 In Progress; no SQL/DDL/migrations; no physical-model acceptance.


Additional P-07.3 artifacts:
- `P07_IAM_INVARIANT_PROBE.md` 0.1.0; pure-function accepted IAM-02 checks 23/23 Pass, but no complete permission matrix or runtime authorization boundary.
- `P07_EVENT_GATE_RECONCILIATION.md` 0.1.0; EVT-OPEN-001..008 remain Open; 31 candidate events / 141 candidate consumer assignments; all 306 lifecycle event applicability values remain NotApplicable.
- `P07_WORKLOAD_ACL_BENCHMARK_PROTOCOL.md` 0.1.0; workload and ACL scenarios specified, no benchmark run or numeric targets selected.
- `P07_SQLITE_CONSTRAINT_PROBE.md` 0.1.0; SQLite 3.46.1 synthetic probe 8/8 Pass; no full HLA schema or PostgreSQL comparison.


## 2026-12-18 — HLA Author Visual Library 1.0 handoff

A parallel editorial/content workstream was started on branch `docs/author-visual-library-1.0`.

Artifacts:
- `docs/content/AUTHOR_VISUAL_LIBRARY_1.0.md` — draft standard, candidate register, metadata/display rules and acceptance gates.
- `prototype/v0.6.1/content/authors/author-images.json` — ten-record draft content manifest; JSON read-back/parse passed.

Repository inspection confirmed `prototype/v0.6.1/src/data/content.js` holds author records and `src/ui/author-popover.js` already implements the popover; the portrait slot currently displays initials. Do not assume production implementation exists: PROJECT_STATE still records Stage 3 In Progress and production implementation not started.

Image research status: no assets are approved as primary and no image binaries have been added. Kant, Darwin, Elias and Geertz have promising candidates; Scheler's PD status is jurisdiction-limited; Boas needs provenance completion; Vygotsky candidate is low-resolution; Cassirer has a Commons PD-marked candidate but remains pending provenance review; Leontiev requires an unacquired paid licence; Rubinstein remains unsourced. The manifest intentionally preserves these distinctions.

Next: continue image provenance and territorial rights verification, obtain original files only where reuse is cleared, record checksums/attribution/derivatives, then prepare a separate UI integration change with regression and accessibility checks. Do not modify the physical data model or create SQL/DDL/migrations as part of this content workstream.


## 2026-12-18 — Asset Acquisition & Verification checkpoint

Updated artifacts on `docs/author-visual-library-1.0`:
- `docs/content/AUTHOR_VISUAL_LIBRARY_1.0.md` — source/rights dispositions revised, acquisition limitation documented.
- `prototype/v0.6.1/content/authors/author-images.json` — manifest v1.0.0-draft.3, direct original URLs and per-author rights status added; every record explicitly has `downloaded: false`, null SHA-256, `is_primary: false`.

Key research changes: Vygotsky has a higher-resolution 1923 candidate (1,581x2,137); Boas is tied to Canadian Museum of History collection item 79-796; Rubinstein portrait URL is exposed by ARAN but rights are unstated; Scheler is only explicitly PD in EU and is blocked for US-facing use; Cassirer CARP provenance/rights basis remains unclear; Leontiev's TASS/Net-Film image is EUR 23 and requires explicit purchase/licence approval. Kant, Darwin, Elias and Geertz have stronger rights/source records (PD/PDM, PD/PDM, CC0, CC BY 4.0 respectively), but no binary files were downloaded.

Execution constraint: outbound network/DNS is unavailable from the repository/container workspace. No image binaries, optimized derivatives, or SHA-256 checksums were produced. Do not represent web previews or source URLs as acquired files. Continue acquisition in a permitted network-enabled environment; retain initials fallback for unresolved authors.


## 2026-12-18 — Author Visual Library implementation handoff

Latest branch: `docs/author-visual-library-1.0`; Draft MR !1 remains open.

Added:
- `docs/content/author-visual-library/ACQUISITION_PLAN.md`
- `RIGHTS_CLEARANCE_PLAN.md`
- `PERMISSION_REQUESTS.md`
- `ASSET_PIPELINE_SPEC.md`
- `ASSET_MANIFEST.schema.json`
- `INTEGRATION_CONTRACT.md`
- `ACCEPTANCE_CRITERIA.md`
- `scripts/author_visual_library.py`
- `scripts/requirements-author-visual-library.txt`
- `tests/test_author_visual_library.py`

CI now contains an MR validation job; it has not yet been run/verified in this checkpoint. Run the branch pipeline and inspect actual job logs before reporting tests as passed.

The current ten-image manifest remains unchanged as a research draft. No binaries have been acquired; no derivative files or local SHA-256 hashes exist. The processing script deliberately fails closed until a record explicitly carries cleared rights, verified acquisition, derivative/processing permission, and a rights evidence reference. Permission templates are prepared but not sent. No paid licence has been purchased.

Continue with CI execution and defect correction, then rights requests and alternatives. Keep correspondence and licence evidence in restricted storage, not a public repository. Do not modify author UI, canonical/physical data model, SQL/DDL, or migrations in this workstream. Main HLA Stage 3 remains In Progress.


CI validation is configured but GitLab blocked pipeline creation because identity verification is required before CI jobs can run. Do not claim tests passed. Owner must complete GitLab identity verification and rerun the branch pipeline. Tracking task: [Work item #1](https://gitlab.com/pavel-shubin/human-life-architecture/-/work_items/1).


Official contact routing and institutional rights guidance have been added to `PERMISSION_REQUESTS.md` and `RIGHTS_CLEARANCE_PLAN.md`. UCL Special Collections reuse requires written permission; IAS warns that archival custody does not necessarily include third-party copyright; Canadian Museum of History differentiates museum-owned and third-party rights. No requests have been sent. Derivative pipeline now embeds clean EXIF attribution/rights metadata; its tests are written but CI remains blocked by GitLab identity verification. Continue by resolving sender mailbox/identity, sending requests, and executing CI after verification.


## 2026-12-18 — Latest controlled-acquisition handoff

Manifest is `1.0.0-draft.4`: 13 candidate records across ten authors. New alternatives:
- Scheler: AKG11334, L. Lechner, c.1925, high-res commercial licence quote required.
- Boas: 1908 *Popular Science Monthly* portrait, US-PD claim only; no global clearance inferred.
- Cassirer: DLA Marbach portrait by Minya Diez-Dührkoop, publication permission required.
The 1881 Boas dissertation scan was visually inspected and rejected as a title page, not a portrait.

The CLI now includes `acquire` with a fail-closed rights/owner-approval gate, explicit `--confirm-download`, HTTPS-only redirects, size/type/dimension/source-checksum checks, local SHA-256, and a JSON receipt. Schema validation now runs against the versioned JSON Schema. The original Pages deployment job has been preserved alongside the new validation job.

CI is configured but GitLab pipeline creation is blocked by account identity verification; no tests have executed. All 13 assets remain unacquired. No permission emails have been sent; no paid licence purchased. Main HLA Stage 3 remains In Progress; no UI/model/SQL/DDL/migration changes.


## 2026-12-19 — Free-reuse-only handoff

Owner narrowed the library to assets freely reusable by anyone without individual permission, correspondence, or payment. Apply only CC0, standard CC licenses permitting commercial reuse and derivatives (e.g. CC BY / CC BY-SA), or clearly established worldwide Public Domain/PDM. Exclude territorial-only PD claims, NC/ND, research-only/educational-only restrictions, paid licenses, permission-required archives, and ambiguous rights. Do not contact archives or purchase licenses. If no qualifying portrait exists, retain initials/no-image fallback.

Decision and candidate triage: `docs/content/AUTHOR_VISUAL_LIBRARY_1.0_FREE_REUSE_POLICY.md`. Existing acquisition tooling remains gated; do not mark any asset acquired/approved until the binary is actually downloaded, hashed, visually verified, and its rights record passes the policy. No UI/design, author model, SQL/DDL/migration, or main-branch changes. Network-enabled acquisition remains the next execution dependency.


## 2026-12-19 — Free-reuse research and intake handoff

Manifest is `1.0.0-draft.5` with 15 candidate records across ten authors. Rights-cleared candidates for controlled intake: Kant (Rijksmuseum CC0 1.0 engraving RP-P-1886-A-10329), Darwin (Maull & Fox c.1854, Commons PD/PDM), Scheler (Rudolf Großmann 1925 drawing, CC BY 4.0), Elias (Rob Bogaerts/Anefo 1987, CC0 1.0), and Geertz (IAS 1992 Randall Hagadorn photograph, CC BY 4.0). Geertz's direct file endpoint still needs resolution. No files have been downloaded; all local SHA-256 values remain null and no derivative exists.

Boas candidates have territorial-only rights assertions; Vygotsky's underlying photo chain is unresolved; Cassirer remains unclear/permission-dependent; Leontiev's TASS file is paid; Rubinstein's archive and reproductions lack an open licence. Continue only with freely reusable alternatives; do not contact rights holders or pay. Keep initials fallback.

A direct HTTPS download attempt from this environment failed. Use a network-enabled runner/operator workstation with the repository's gated acquisition CLI. No UI/design, data-model, SQL/DDL/migration or main-branch changes. Draft MR remains open; CI currently has failed pipeline creation and zero jobs, so no tests are claimed as run.


## 2026-12-19 — Latest pipeline hardening handoff

The intake CLI now imports the JSON Schema validator explicitly, reports a clear missing-dependency error, and atomically persists manifest state after successful acquisition and processing. `acquire` records local SHA-256/path and acquired status; `process` records derivative outputs and leaves the asset pending human visual review. Receipt and manifest JSON newline handling was corrected. A manifest-save unit test was added and the fixture count updated to 15.

CI remains blocked: GitLab pipeline creation returns HTTP 400 requiring account identity verification; zero jobs ran. No tests are claimed as executed. The current runtime also cannot fetch external image binaries, so network-enabled execution is still required.


## 2026-12-19 — Network-enabled intake runner

Run `bash scripts/run_author_visual_library_intake.sh` from the checked-out feature branch on a network-enabled workstation/runner after installing `scripts/requirements-author-visual-library.txt`. It acquires/processes the four approved direct-URL candidates: Kant, Darwin, Scheler, Elias. It updates the manifest with original SHA-256/local paths and derivative records. Geertz is held pending IAS binary endpoint resolution. Human visual review remains mandatory; no asset becomes primary automatically. The runner has not been executed here because this environment cannot fetch external binaries.
