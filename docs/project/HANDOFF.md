# HLA — передача контекста

**Версия:** 1.3.64  
**Актуально на:** 2026-12-19  
**Репозиторий:** shubinlabs/human-life-architecture · branch main
**Активная рабочая ветка:** `stage-03/p07-next-evidence-gates`

## Обязательный протокол

В начале сессии читать HANDOFF.md → PROJECT_STATE.md → ROADMAP.md, затем только относящиеся к задаче спецификации. В процессе фиксировать решения, изменения, проверки и дефекты в GitHub. В конце обновлять PROJECT_STATE.md, HANDOFF.md, WORK_LOG.md и CHAT_LOG.md. Не считать запись успешной без read-back.

## Текущая точка

- Этап 1 «Аудит проекта» — **Accepted 2026-12-17** с сохранёнными ограничениями и findings.
- Этап 2 «Архитектурная спецификация» — **Accepted 2026-12-17**; явная приёмка владельца получена.
- Этап 3 «Модель данных» — **In Progress**; logical model Accepted; P-01..P-06 owner decisions приняты и синхронизированы на design level; P-07 active. Physical model Draft; physical audit 1.11.7 NOT PASSED.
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
- `PHYSICAL_MODEL_AUDIT.md` 1.11.7 **NOT PASSED**; `PHYSICAL_MODEL_REVIEW_REPORT.md` 1.2.31 **NOT PASSED**; owner acceptance not requested.
- `P07_EVIDENCE_GATE_REGISTER.md` 0.6.5; `ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.4.0; `ADR-005_COMPARISON_RUN_002.md` 0.1.0; ADR-005 harness and results committed; SQLite and IAM invariant probes, event reconciliation and workload/ACL protocol recorded.
- `PHYSICAL_CORRECTIVE_DESIGN.md` 0.7.3; CD-OPEN-001..010 and P-01..P-04 contracts incorporated.
- `IAM_ACCESS_CONTROL_MODEL.md` 0.3.3; common authorization boundary; ADR-010 exact matrix remains open.

- P07_OWNER_DECISION_BATCH.md 0.1.1 — consolidated owner review OD-01..OD-08; no new decision assumed.

## P-07.5 текущие evidence-артефакты

- `P07_UNIFIED_EXECUTION_PACKAGE.md` 0.1.8 — единый execution envelope; шесть потоков.
- `P07_EVIDENCE_GATE_REGISTER.md` 0.6.5 — P07-G08 Passed at documentation/render scope; remaining independent gates Open/Deferred as applicable.
- `P07_5_EXECUTION_CHECKPOINT_003.md` — GitHub Actions run 13, artifact read-back и evidence limits.
- WS-1: corpus 51 assertions; component 420/420; parser/security 29/29; serializer-linked renderer/sanitizer 87/87; ADR-005 0.4.2 remains Open.
- WS-2: `P07_TYPED_REFERENCE_RESOLVER_TESTDOUBLE_PROBE.md`; 8/31 fields, 100/100 test-double assertions; resolver policy boundary 88/88; 23 fields blocked.
- WS-3: `P07_IAM_BOUNDARY_PROBE.md` (initial 8/12 fail retained) and `P07_IAM_BOUNDARY_PROBE_002.md` (baseline 23/23 + boundary 12/12 Pass); test-double only.
- WS-4: `P07_EVENT_OWNER_DECISION_BATCH.md` 0.1.2; 31 candidate events / 141 candidate edges; EVT-OPEN-001..008 Open.
- WS-5: `P07_WORKLOAD_ACL_CORRECTNESS_001.md`; 19/19 correctness assertions; no performance baseline.
- WS-6: SQLite probes 8/8 + 6/6; Mermaid rendering passed 9/9; PostgreSQL full-model validation and cross-engine comparison remain blocked.
- Physical audit `PHYSICAL_MODEL_AUDIT.md` 1.11.7 and review report 1.2.31 — **NOT PASSED**.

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

**P-07.5 Unified Evidence Closure & Physical Model Re-Audit — Active.** Six workstreams are coordinated; independent evidence and owner-decision gates remain separate.

Latest confirmed evidence:
- **WS-1 ADR-005:** corpus run 002 = 15/15 A/B/C synthetic fixture round-trips / 51 assertions; parser/security = 29/29; component probe = 420/420; serializer-linked renderer/sanitizer probe = 87/87. All are bounded synthetic checks, not fuzz coverage or XSS certification. F-01 excluded; A/B/C not selected; ADR-005 0.4.2 Open.
- **WS-2 resolver:** 8/31 fields exercised through generic owner-adapter test doubles, 100/100 Pass; resolver policy-boundary probe 88/88 over the same eight approved policies; remaining 23 fields blocked; production resolvers unverified.
- **WS-3 IAM:** accepted baseline 23/23 plus supplementary boundary 12/12 = 35/35 pure-function checks Pass after test-double correction. ADR-010 full matrix, IdP/session/MFA, COI/SoD, emergency access and runtime enforcement remain Open.
- **WS-4 events:** owner decision batch prepared; 31 candidate event families / 141 candidate producer-consumer assignments. EVT-OPEN-001..008 remain Open; no schemas/edges approved.
- **WS-5 workload/ACL:** parameterized synthetic corpus smoke 19/19 Pass. Not a representative workload baseline, performance benchmark, EXPLAIN or SLO.
- **WS-6 DB/ER:** SQLite synthetic probes 8/8 + 6/6. PostgreSQL binaries/server/client/drivers and Docker/Podman unavailable; Mermaid rendering passed 9/9. Full PostgreSQL schema validation and cross-engine comparison remain blocked.
- LDM-OPEN-011 remains Deferred; no qualified legal review or privacy/retention/erasure policy.
- Current audit 1.11.7 and review report 1.2.31 remain **NOT PASSED**. Stage 3 In Progress; physical model not accepted; no SQL/DDL/migrations.

Next: continue the independent blocked workstreams — PostgreSQL/full-model constraints, production owner resolver/full IAM matrix, exact event owner decisions, approved workload baseline and privacy/legal review. Then perform integrated PM-AUD-001..012 re-audit. P-07.5 checkpoint 003 records the successful GitHub Actions execution and the focused delta review. Do not infer unresolved policy or close gates without evidence.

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

Current state: P07_EVIDENCE_GATE_REGISTER 0.4.4; ADR-005 fixture manifest 0.4.0; audit 1.10.0 NOT PASSED; review report 1.2.13 NOT PASSED; PROJECT_STATE 1.1.33. No independent gate closed. Outstanding: broader ADR-005 fuzz/security/migration/editorial ergonomics evidence; PostgreSQL and full HLA constraint validation; full ADR-010 permission matrix/resolver; EVT-OPEN-001..008; workload/ACL baseline; Mermaid render; legal review and owner-approved privacy policy. Stage 3 In Progress; no SQL/DDL/migrations; no physical-model acceptance.


Additional P-07.3 artifacts:
- `P07_IAM_INVARIANT_PROBE.md` 0.1.0; pure-function accepted IAM-02 checks 23/23 Pass, but no complete permission matrix or runtime authorization boundary.
- `P07_EVENT_GATE_RECONCILIATION.md` 0.1.1; EVT-OPEN-001..008 remain Open; 31 candidate events / 141 candidate consumer assignments; all 306 lifecycle event applicability values remain NotApplicable.
- `P07_WORKLOAD_ACL_BENCHMARK_PROTOCOL.md` 0.1.2; workload and ACL scenarios specified, no benchmark run or numeric targets selected.
- `P07_SQLITE_CONSTRAINT_PROBE.md` 0.1.0; SQLite 3.46.1 synthetic probe 8/8 Pass; no full HLA schema or PostgreSQL comparison.


## P-07.3 / P-07.4 checkpoint — 2026-12-18

Текущие версии: P07_EVIDENCE_GATE_REGISTER 0.4.8; PHYSICAL_MODEL_AUDIT 1.10.1 NOT PASSED; P07_DATABASE_SEARCH_TECH_EVIDENCE 0.2.0; P07_SQLITE_EXTENDED_PROBE 0.1.0. SQLite extended synthetic probe 6/6 Pass on Python 3.13.5 / SQLite 3.46.1. PostgreSQL binaries, container runtime and PostgreSQL drivers unavailable; no PostgreSQL comparison. Test source and machine result committed/read-back confirmed. This is not HLA full-schema validation. Next: extend ADR-005 parser/property/security/migration coverage; build field-specific resolver contract harness strictly from 31 approved registry rows and accepted TR/IAM invariants; continue event mapping without schema/edge invention; prepare workload fixture only after owner-approved scale/concurrency assumptions; render Mermaid only if renderer becomes available. Preserve owner decision gates. Stage 3 In Progress; audit NOT PASSED; no DDL/SQL/migrations or physical acceptance.


## P-07.4 resolver test-plan checkpoint — 2026-12-18

Новый артефакт `docs/data-model/P07_TYPED_REFERENCE_RESOLVER_TEST_PLAN.md` 0.1.0 покрывает все 31 поля Typed Reference Registry и задаёт 20 общих conformance vectors. Это только test design; реальные owner adapters/resolvers не запускались. IAM capability inventory 0.1.1 дополнен границами ADR-010. Актуальные статусы: gate register 0.4.9; physical audit 1.10.2 NOT PASSED; review report 1.2.16 NOT PASSED; Stage 3 In Progress. Следующий шаг — реализовать изолированные test doubles только для полностью owner-approved finite policies; не подставлять guessed allowlists для полей, где registry сохраняет candidate sets. Затем запускать per-field vectors и синхронизировать machine results. No DDL/SQL/migrations.


## P-07.3 ADR-005 supplementary test checkpoint — 2026-12-18

ADR-005 0.4.2 now records supplementary parser/sanitizer probe 29/29 (16 parser edge samples, 12 hostile HTML/URL cases, 1 SafeLoader rejection). Harness source/result/report are committed. This is not serializer-linked security/fuzz/migration evidence. Continue with property/fuzz tests, metadata/schema validation and serializer round-trip extension; preserve F-01 exclusion pending provenance/permission. Current gate register 0.5.0; physical audit 1.10.3 NOT PASSED; review 1.2.17 NOT PASSED. Resolver test plan covers 31 fields/20 vectors but has not been executed. SQLite extended probe 6/6; PostgreSQL unavailable. No gate closed; Stage 3 In Progress; no DDL/SQL/migrations or physical acceptance.


## ## P-07.5 — единый пакет исполнения и точка продолжения

Единый пакет: `docs/data-model/P07_UNIFIED_EXECUTION_PACKAGE.md` 0.1.0. Он объединяет шесть workstreams: ADR-005 content serializer/property/fuzz/security/migration evidence; typed-reference resolver doubles и vectors для 31 полей; IAM authorization evidence; EVT-OPEN-001..008 reconciliation; workload/search/ACL corpus and benchmark readiness; DB constraint/ER/Mermaid/engine validation. Выполнять независимые задачи параллельно, где нет зависимостей; вести общий evidence index, machine results, read-back и единый integrated re-audit. P-07 approval позволяет проверки в пределах уже утверждённых контрактов, но не заменяет owner decisions.

Актуальный baseline: ADR-005 0.4.1; parser/sanitizer probe 29/29; A/B/C corpus run 002 15/15 round-trips / 51 assertions; SQLite synthetic probes 8/8 + 6/6; resolver plan 31/31 fields, 20 vectors (не исполнен); P07_EVIDENCE_GATE_REGISTER 0.5.1; PHYSICAL_MODEL_AUDIT 1.10.4 NOT PASSED; PHYSICAL_MODEL_REVIEW_REPORT 1.2.18 NOT PASSED. PostgreSQL runtime отсутствовал в последней проверке; workload assumptions не утверждены; LDM-OPEN-011 Deferred. EVT-OPEN-001..008 и ADR-005/009/010/011 остаются Open.

Продолжать P-07.5 без отдельного запроса на каждый поток. Когда возникают решения владельца — готовить один пакетный decision batch с возможностью принять/изменить отдельные пункты. Не угадывать allowlists, permission matrix, event schemas/edges, workload/SLO, engine или legal policy. При внешнем блокере зафиксировать resumption condition и продолжать независимые потоки. После завершения доступных проверок выполнить integrated re-audit; если NOT PASSED, продолжить corrective P-07.5.x в том же пакете.

Этап 3 In Progress; physical model Draft; отдельная приёмка не подготовлена. SQL/DDL/migrations запрещены до Passed audit и отдельной явной приёмки физической модели.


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

WS-1: bounded deterministic ADR-005 component probe passed 420/420 assertions (200 generated Markdown parser cases + 20 hostile sanitizer cases; seed 20261218; Python 3.13.5, Mistune 3.2.1, Bleach 4.1.0). Component-level only: no A/B/C serializer linkage, renderer integration, XSS certification, migration-chain or editorial ergonomics evidence. F-01 excluded; format not selected; ADR-005 Open.

WS-6: environment recheck found no PostgreSQL server/client/binaries, Docker/Podman, Mermaid CLI, Hypothesis or PostgreSQL drivers. PostgreSQL full-model validation, cross-engine comparison and Mermaid render remain blocked.

WS-2 resolver test doubles, WS-3 additional IAM boundary tests, WS-4 event owner-decision reconciliation and WS-5 corpus/ACL correctness oracles remain to execute. EVT-OPEN-001..008 and LDM-OPEN-011 remain open/deferred. No owner policy, schema, event edge, permission mapping, workload baseline or engine choice inferred.

Audit 1.10.5 and review report 1.2.19 remain NOT PASSED. Stage 3 In Progress; no gate closed; no physical-model acceptance; no SQL/DDL/migrations.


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

## P-07.5 continuation — 2026-12-19


## P-07.5 execution checkpoint 002 — 2026-12-19

- Added `adr005-harness/serializer_linked_probe.py`: deterministic A/B/C serializer → deserializer → Mistune renderer → Bleach sanitizer matrix over F-02..F-06 plus ten hostile Markdown payloads, safe-link retention and unknown-version rejection. This is test design committed to GitLab; it has **not executed**.
- Added `p07-resolver/resolver_policy_boundary_probe.py`: additional fail-closed and cross-field-isolation vectors over the same eight explicitly approved finite policies. No new resolver field or target kind was added; resolver coverage remains 8/31 and 23 fields remain blocked. This probe has **not executed**.
- Added the `p07-evidence` Python 3.13 CI job to run existing serializer, component, parser, resolver, IAM and workload/ACL probes and retain machine artifacts.
- Commit: `62f4858a6ec7a36d21e26678ad5f0bfc7ff08eee`. GitLab push pipeline `3219823364` failed before job creation; pipeline reports no jobs. An explicit pipeline creation attempt was rejected because GitLab requires identity verification to run CI jobs. Therefore no new assertion count, test pass, or execution result is claimed.
- Static GitLab read-back confirmed the committed CI definition and both new scripts. Runtime execution and generated machine results remain blocked pending GitLab identity verification.
- IAM and workload/ACL remain at their previously verified evidence: IAM 35/35 pure-function assertions; workload/ACL 19/19 synthetic correctness assertions. These were not re-executed in this checkpoint.
- ADR-005, resolver, IAM, workload/ACL and all other independent gates remain Open. Physical audit remains NOT PASSED; Stage 3 In Progress. No owner decision, production schema, SQL/DDL or migration was created.

Next action: complete the migrated GitHub Actions P-07.5 evidence workflow, inspect all machine outputs, then update the gate register/audit and perform final read-back. Do not claim P-07.5 closure before execution and audit.


## Checkpoint 002 amendment — machine-result persistence

- Follow-up commit `ed7aef79a0f412445860b5b5553d1e306d575178` updates the resolver, IAM and workload/ACL probes to write machine-readable JSON on execution: `typed-resolver-run-002.json`, `iam-boundary-run-002.json`, and `workload-acl-run-002.json`. The CI artifact list now retains these outputs alongside serializer-linked and resolver-policy-boundary results.
- This is an artifact-persistence improvement only. No probe has executed; the GitLab push pipeline `3219826874` again failed before job creation (zero jobs). Identity verification remains the execution blocker.
- All independent gates remain Open; no results are promoted.


## 2026-12-19 — HLA naming normalization

- Canonical project name: **HLA — Human Life Architecture**.
- Current searchable text, project-facing identifiers and references use HLA across both active repository branches.
- Historical Git commits and the binary preview ZIP remain archival artifacts; neither was rewritten. Project stage and evidence status are unchanged.


## 2026-12-19 — Переход на GitHub как основную платформу

- Канонический репозиторий: https://github.com/shubinlabs/human-life-architecture; default branch: main; репозиторий Public.
- Подтверждены ветки main и docs/author-visual-library-1.0; Git-история main продолжает перенесённую историю HLA.
- GitHub Pages workflow Deploy HLA to GitHub Pages выполнен успешно (run 1, все шаги Pass).
- P-07.5 evidence workflow .github/workflows/evidence.yml выполнен успешно: run 13, HEAD 466bbb28ca2d83a1807a46db3871a4bb78f9b115; artifact hla-p07-evidence-13 скачан и проверен. См. P07_5_EXECUTION_CHECKPOINT_003.md.
- Ветки GitHub на момент проверки не защищены (protected=false); branch protection/ruleset требуется настроить отдельно.
- GitLab считается историческим источником/архивом, а не основной платформой разработки.


## 2026-12-19 — GitHub migration and P-07.5 evidence run

- Canonical repository: https://github.com/shubinlabs/human-life-architecture; default branch main; visibility Public. GitHub API identifies the owner namespace shubinlabs as account type User (not Organization); repository URL and permissions are working.
- Confirmed branches: main and docs/author-visual-library-1.0. The main history continues the imported HLA history. Main currently contains the GitHub Actions migration and documentation synchronization.
- Published site: https://shubinlabs.github.io/human-life-architecture/. GitHub Pages deployment workflow completed successfully; deployment environment URL was confirmed from the successful run.
- Migrated the P-07.5 evidence job to .github/workflows/evidence.yml. Successful run: https://github.com/shubinlabs/human-life-architecture/actions/runs/50388991634 (run 13, head 466bbb28ca2d83a1807a46db3871a4bb78f9b115). Machine artifact: hla-p07-evidence-13, artifact ID 17267243520; downloaded and read back.
- Evidence results: ADR-005 corpus 51 assertions Pass; component probe 420/420; parser/security probe 29/29; serializer-linked ADR-005 87/87; typed resolver test doubles 100/100 over 8/31 fields; resolver policy boundary 88/88 over the same eight approved policies; IAM supplementary boundary 12/12 plus the previously verified 23/23 baseline (35/35 combined); workload/ACL correctness 19/19.
- Two harness defects were corrected before the successful run: the serializer-linked probe no longer treats inert escaped source text as active HTML; the typed resolver module is now import-safe so the resolver boundary probe actually executes and persists its JSON output. The successful artifact contains all six configured machine-result files.
- Scope limits remain: synthetic fixtures and test doubles only; no production resolver/runtime authorization, complete permissions matrix, DB engine/full schema, event approvals, performance baseline, privacy/legal policy or XSS certification. 23 typed-reference fields remain blocked. No evidence gate is closed by this CI run; physical audit remains NOT PASSED; Stage 3 remains In Progress; no SQL/DDL/migrations.
- Branch metadata reports protected=false for both branches. Configure main branch protection/ruleset and required status checks as a repository administration task.
- GitLab remains historical/archival; GitHub is the canonical development and CI/CD platform.


## 2026-12-19 — P-07.5 evidence delta review

- Added P07_5_EXECUTION_CHECKPOINT_003.md for the successful GitHub Actions run 13 and verified six-file artifact.
- Updated P07_EVIDENCE_GATE_REGISTER.md to 0.6.2 and P07_UNIFIED_EXECUTION_PACKAGE.md to 0.1.7.
- Focused delta review updated PHYSICAL_MODEL_AUDIT.md to 1.11.3 and PHYSICAL_MODEL_REVIEW_REPORT.md to 1.2.27. PM-AUD-002, PM-AUD-008 and PM-AUD-011 remain Partially Addressed; no finding or independent gate was promoted to Passed.
- Overall physical audit remains NOT PASSED; Stage 3 remains In Progress. Next: continue blocked independent workstreams, then perform integrated PM-AUD-001..012 re-audit. No SQL/DDL/migrations or physical-model acceptance.


## 2026-12-19 — Визуальная правка главной страницы

Первоначальная правка была опубликована через GitHub Pages, но пользователь не увидел результата. Усилено правило слоёв: `.hero { isolation: isolate; }`, `.hero-art { position: relative; z-index: 4; }`, `.hero-bottomline { z-index: 2; }`. В `index.html` добавлен cache-busting query `?v=20261219-2`. Новый deployment необходимо проверить.


## 2026-12-19 — GitHub account rename and branch governance

- GitHub login changed from pavel-shubin to shubinlabs; authenticated profile confirms the same account ID 52544144. This is a username change on the same User account, not a transfer to another account or an organization migration.
- Canonical repository remains https://github.com/shubinlabs/human-life-architecture; canonical public site: https://shubinlabs.github.io/human-life-architecture/.
- Current references use shubinlabs. Historical pavel-shubin references are retained only where they document the former GitLab/GitHub path or migration history; do not rewrite historical commits or logs.
- Branch policy: one stage-<number>/<work-package> branch per project stage, based on main; independent corrections from parallel chats use separate chat-fixes/<topic> branches based on the active stage branch and PR back into that stage branch; independent project-wide corrections use chat-fixes/<topic> based on main and PR into main; maintenance uses maintenance/<topic>. Completed stage branches merge to main only by reviewed Pull Request after checks, audit and acceptance as applicable.
- Created stage-03/mermaid-er-audit for the active Stage 3 work package and maintenance/github-account-rename-v2 for this synchronization. GitHub reports existing branches as unprotected; main ruleset/branch protection and required checks remain a configuration action, not yet enforced.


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


## 2026-12-19 — Package 0 accepted by owner; Packages 1–6 launched

- Owner acceptance recorded: user confirmed they are the sole project participant and explicitly authorized proceeding without an independent reviewer. PR #8 had no reviews; no review was fabricated.
- PR #8 merged (squash) into `main`: https://github.com/shubinlabs/human-life-architecture/pull/8. Merge commit and current main SHA at verification: `2699d609f1de2bdc0a4d25e7aec5e76bb798f36c`.
- Six isolated work branches from that baseline: `stage-03/package-01-content`, `stage-03/package-02-identity-auth`, `stage-03/package-03-lifecycle-events`, `stage-03/package-04-database-integrity`, `stage-03/package-05-workload-search-acl`, `stage-03/package-06-privacy-retention`.
- Packages 1, 2, 4 and 6 start independently. Package 3 is restricted to event inventory/reconciliation until Package 2 authorization and Package 6 privacy decisions are available. Package 5 is restricted to generator/correctness-oracle preparation until Package 2 contracts and owner-approved workload/engine inputs are available.
- Initial merge-commit Actions checks were still queued/in progress at first read; do not record them as passed until final check-run read-back.
- Stage 3 remains In Progress; physical model remains Draft; physical audit remains NOT PASSED. Production SQL/DDL/ORM schema/migrations/provisioning remain prohibited. No engine/content/identity/event/workload/legal policy is selected by inference.


## 2026-12-19 — Package 1 property/migration evidence checkpoint

 
## Evidence checkpoint 003 — deterministic property and migration probe (2026-12-19)

- Workflow: [HLA Package 1 property and migration evidence](https://github.com/shubinlabs/human-life-architecture/actions/runs/50403036163), **SUCCESS** on exact head `f8b249aff612764c518dcd64dd0eed34a59a1929`.
- Environment: GitHub-hosted Ubuntu; Python 3.13.18; pinned dependencies from `adr005-harness/requirements.txt`.
- Executed **962/962 assertions**: 128 deterministic synthetic F-02-derived documents × A/B/C (384 semantic round-trip assertions + 384 deterministic-encoding assertions); 64 illustrative v1→v3 migration chains with reverse migration, JSON import/export and staged-import rollback (192 assertions); two rejection checks for unknown schema version and lossy downgrade.
- Machine-readable artifact: `hla-package-01-property-migration-2` (artifact ID `17273172002`); corpus SHA-256 `38e57dbcf26cd4dbd91c225f3254a3001bf5b4cfecab95d279dc32c50b28c603`.
- Scope limits: F-02 synthetic seed only; F-01 excluded. Migration chain is an illustrative in-memory envelope, not a production migration engine or compatibility guarantee; rollback checks source snapshot isolation, not database transaction behavior. No format selected.
- Disposition: additional bounded evidence only. ADR-005 / P07-G01 remain **Open** pending broader corpus/security/migration evidence and explicit owner decision.

- Work branch: `stage-03/package-01-property-migration-002`; PR creation follows documentation synchronization. Do not mark P07-G01 Passed or select A/B/C from this bounded synthetic result.
- Current Stage 3 controls remain unchanged: physical model Draft; physical audit NOT PASSED; no production SQL/DDL/ORM schema/migrations/provisioning; physical-model acceptance not prepared.


## 2026-12-19 — Prototype v0.6.1: author portrait gallery

- Replaced the ten author-gallery SVG references with direct image-file URLs for Public Domain / CC0 portraits from Wikimedia Commons: Aristotle, Plato, Confucius, Augustine, Thomas Aquinas, René Descartes, John Locke, David Hume, Charles Darwin and Epictetus.
- Recorded each source page, direct asset URL, rights status and descriptive note in `prototype/v0.6.1/content/authors/author-images-main.json` (manifest 1.1.0). Ancient authors are represented by later historical/artistic depictions, not verified likenesses.
- Updated gallery copy and image loading policy; retained the responsive portrait layout: large image area separate from card text, separate profile image column, stacked layout on narrow screens, and distinct popover portrait area. CSS cache key bumped to `20261219-5`.
- Main commit: `98c50eb615fb57775d3520153e3c1972f1a30deb`.
- GitHub Pages deployment: [run 50406216027](https://github.com/shubinlabs/human-life-architecture/actions/runs/50406216027) — SUCCESS. HLA evidence checks: [run 50406216074](https://github.com/shubinlabs/human-life-architecture/actions/runs/50406216074) — SUCCESS.
- Scope note: image files are currently served from Wikimedia's direct static image host rather than mirrored into the Git repository; this avoids the previous Commons page/redirect URLs but leaves image delivery dependent on Wikimedia availability. Visual rendering on the live page still needs owner confirmation.
- This prototype update does not change Stage 3 status, physical-model audit status, or any Stage 3 evidence gate.


## 2026-12-19 — PR #23: разрешение конфликта с актуальным main

- Пользователь разрешил merge PR #23 после проверок deployment и публикации.
- Первая попытка merge была отклонена GitHub из-за конфликтов: `main` продвинулся после создания PR и получил обновление галереи портретов.
- Ветка `chat-fixes/homepage-article-entry` обновляется переносом кнопки `data-article="01-02"` поверх актуального `main`; актуальная версия `renderers.js` взята из `main`, чтобы сохранить недавние изменения портретной галереи.
- `PROJECT_STATE.md`, `HANDOFF.md`, `WORK_LOG.md`, `CHAT_LOG.md` дополнены на основе актуальных версий `main`, чтобы не перезаписывать свежую документацию.
- Следующие действия: read-back и проверки; проверить mergeability PR #23, затем выполнить merge по уже полученному разрешению пользователя; дождаться GitHub Pages workflow и проверить фактическую публикацию.


## 2026-12-19 — Завершение PR #23 и публикация

- PR #23 успешно влит в `main`; merge commit: `57621322530b1bea239667e21d99eb4772d80392`.
- После merge `main` дополнительно продвинулся commit `d560793b7edd1dc0123fea4822ba710f76e924f1` (обновление галереи авторов); read-back подтвердил, что CTA «Читать статью» с `data-article="01-02"` сохранилась.
- GitHub Pages workflow `Deploy HLA to GitHub Pages`, run `50407633526`, завершился **SUCCESS**. Job `deploy`: checkout, configure, prepare, upload artifact и Deploy — все SUCCESS. Логи: `Reported success!`; URL окружения: https://shubinlabs.github.io/human-life-architecture/.
- Artifact `github-pages` ID `17275072950` содержит `src/ui/renderers.js`, `src/app.js`, статью `01-02` и её данные. Это подтверждает, что сборка публикации содержит файлы приложения и статьи. Прямой визуальный браузерный fetch в текущей сессии недоступен; попросить владельца проверить отображение в браузере, если требуется пиксельная приёмка.
- HLA evidence checks и Mermaid checks на merge commit были отменены конкурентными pushes; не считать их успешными. Последующий Pages deploy на актуальном main успешен.


## 2026-12-19 — Главная: каталог читаемых статей и кликабельная обложка

- Исправляется навигация с главной: вместо единственной ссылки на `01-02` выводятся две читаемые статьи главы 01 (`01-01` и `01-02`) отдельными компактными карточками. Переходы используют штатный article navigation.
- Обложка книги в hero становится кнопкой перехода к оглавлению книги 01 (`data-book="01"`). Декоративные орбиты исключены из accessibility tree; для обложки добавлены label и focus-visible.
- Hero перестраивается с учётом высоты списка статей и мобильной ширины; обложка центрируется и не перекрывает контент.
- Рабочая ветка: `fix/home-article-discovery-and-cover-link`. PR, проверки и Pages deployment — ожидаются. Не считать задачу опубликованной до merge и успешного deploy. Попросить владельца подтвердить визуальное отображение после публикации.
- Stage 3 остаётся In Progress; physical model Draft; physical audit NOT PASSED. Эта UI-задача не меняет архитектурные/evidence статусы.


## 2026-12-19 — PR #27 merged and GitHub Pages published

- Пользователь одобрил пакетное изменение главной страницы; PR [#27](https://github.com/shubinlabs/human-life-architecture/pull/27) успешно влит в `main` merge commit `0a8748725416ed819b402e1bde4787c9febff082`.
- GitHub Actions на merge SHA: Mermaid validation run [50408971138](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971138) (при последней проверке ещё выполнялся); evidence checks run [50408971145](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971145) — SUCCESS; Pages deploy run [50408971182](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971182) — SUCCESS, все шаги deploy завершены успешно.
- Pages artifact `github-pages` ID `17275069137`, 116,968 bytes. Архив artifact был скачан и проверен: содержит `index.html`, `styles.css`, `src/ui/renderers.js`, `src/app.js`, article data и markdown для `01-01` и `01-02`; renderer содержит карточки статей и `data-book="01"`, CSS — стили карточек и интерактивной обложки.
- GitHub Pages deployment job сообщил `Reported success!` и environment URL https://shubinlabs.github.io/human-life-architecture/ . Прямой внешний браузерный fetch через доступный web-инструмент вернул Internal Error; следовательно, успешная публикация и содержимое опубликованного артефакта подтверждены, но живое визуальное отображение на стороне браузера пользователя не подтверждено. Требуется пользовательская визуальная приёмка (обновить страницу без кеша и проверить обе статьи и обложку).
- В `main` выполнен read-back renderer и CSS: изменения PR присутствуют. Этап 3, физическая модель и evidence gates по смыслу UI-задачи не меняются.


## 2026-12-19 — Проверка каталога авторов прототипа

- В прототипе v0.6.1 — 43 уникальные карточки; статья 01.2 содержит 39 уникальных ссылочных ID, все разрешаются. Дубликатов нет, обязательные поля заполнены. Галерея использует весь массив без фильтра по наличию портрета.
- Манифест 1.2.0 содержит 19 источников Public Domain/CC0 с 19 привязками к `author_id`. У изображений сохранены ссылки на оригинальные страницы и юрисдикционные оговорки. Изображение Конфуция с конфликтующим CC BY-SA 4.0 исключено; неподтверждённые портреты остаются инициалами.
- Итоговый кодовый SHA: `cdde19cd3abba9336f5855cf98f70d1ac4b135a2`. GitHub Pages deploy [50410232072](https://github.com/shubinlabs/human-life-architecture/actions/runs/50410232072) SUCCESS, artifact `17276671672`, environment URL https://shubinlabs.github.io/human-life-architecture/. Evidence checks [50410232006](https://github.com/shubinlabs/human-life-architecture/actions/runs/50410232006) SUCCESS. Внешний web-fetch не смог загрузить страницу; визуальная приёмка галереи в браузере владельца остаётся открытой.
- Stage 3 остаётся In Progress; physical model Draft; physical audit NOT PASSED. UI-прототип не меняет эти статусы.

## 2026-12-19 — Главная: компактная высота первого экрана (PR #31)

- Подготовлена корректировка hero-блока главной: desktop/tablet используют viewport-aware высоту и компактные внутренние отступы; мобильная версия сохраняет естественную высоту, но уменьшает карточки статей и кликабельную обложку. Обе карточки статей, переход с обложки к оглавлению книги 01, адаптивность и keyboard focus states сохранены.
- CSS cache key повышен до `20261219-7`. Для низких desktop/tablet viewport минимальная высота hero ограничена доступной высотой экрана, чтобы min-height не отменял viewport constraint.
- Кодовые commits исходной ветки: CSS `ac3a0a3b7c7cde5487db1e3fe9c2abd97953d3a2`, HTML/cache key `2a535f60dcc0a4937fe07dfd9dde3ae97101f3ec`; актуальная ветка `chat-fixes/homepage-hero-viewport-fit-v2`, PR [#31](https://github.com/shubinlabs/human-life-architecture/pull/31). После синхронизации HLA Mermaid validation run [50410977180](https://github.com/shubinlabs/human-life-architecture/actions/runs/50410977180) завершился SUCCESS: проверка ER-view coverage и рендер всех Mermaid-блоков прошли; artifact `hla-mermaid-rendered-347` (49,220 bytes, SHA-256 `eaf85dc7a6aa3c4b9dfad22acfe5247e081e864d04bd0c3f66f4fa5e15049fe3`). Это Mermaid CI, не browser/website test. Pages deployment и браузерная визуальная приёмка остаются после merge.
- Это UI-корректировка и не меняет Stage 3: In Progress; physical model Draft; physical audit NOT PASSED; independent evidence gates остаются без изменений.


## 2026-12-19 — PR #31 merged: homepage viewport fit published

- Пользователь разрешил merge PR [#31](https://github.com/shubinlabs/human-life-architecture/pull/31). GitHub подтвердил успешное объединение; merge commit [870f178a7247578ce3828653cc3fd2332f449837](https://github.com/shubinlabs/human-life-architecture/commit/870f178a7247578ce3828653cc3fd2332f449837). Read-back `main` подтвердил, что HEAD совпадает с merge commit.
- На merge SHA `870f178a7247578ce3828653cc3fd2332f449837` успешно завершились все три workflow: HLA Mermaid validation [run #357](https://github.com/shubinlabs/human-life-architecture/actions/runs/50411512171) — SUCCESS; HLA evidence checks [run #126](https://github.com/shubinlabs/human-life-architecture/actions/runs/50411512065) — SUCCESS; Deploy HLA to GitHub Pages [run #127](https://github.com/shubinlabs/human-life-architecture/actions/runs/50411512058) — SUCCESS. Pages job: все 8 шагов, включая Prepare website, Upload artifact и Deploy, завершились успешно.
- GitHub Pages artifact `github-pages` ID `17277348236`, размер 119,516 bytes, SHA-256 `a494a0f9277eb2744cd40c7c472c9714117fe2f4436698d5e3dd5ea4475c76b3`. Опубликованный сайт: https://shubinlabs.github.io/human-life-architecture/ . Доступные проверки подтверждают успешный deploy и созданный Pages artifact; содержимое архива отдельно не распаковывалось, а live browser rendering не подтверждался. Требуется визуальная приёмка владельца после hard refresh.
- Read-back `main` подтвердил CSS `styles.css` с viewport-aware hero и ограниченным min-height для коротких экранов, а также `index.html` с cache key `20261219-7`. Все четыре PCS-файла обновляются этим итогом; UI-задача не меняет статус Stage 3, physical model, physical audit или independent evidence gates.


## 2026-12-19 — PR #32 merged: homepage hero original height restored

- По явному разрешению владельца объединён PR [#32](https://github.com/shubinlabs/human-life-architecture/pull/32), merge commit [6289a87c402f9dc946157f37c0091f88f40e8d2a](https://github.com/shubinlabs/human-life-architecture/commit/6289a87c402f9dc946157f37c0091f88f40e8d2a). PR закрыт с merged=true; read-back ветки main подтвердил совпадение HEAD с merge commit.
- В `prototype/v0.6.1/styles.css` восстановлена исходная минимальная высота hero 560px, `height:auto` позволяет блоку расширяться по содержимому и не обрезать карточки статей; сохранены responsive overrides. `prototype/v0.6.1/index.html` использует CSS cache key `20261219-8`. Read-back main подтвердил CSS blob `7e991eb72ad2b083c27e4593b328f6bff7bd5be9` и HTML blob `659f63461b1431bfa56865efd166f0a41ae0f33a`.
- На merge SHA `6289a87c402f9dc946157f37c0091f88f40e8d2a` HLA Mermaid validation [run #387](https://github.com/shubinlabs/human-life-architecture/actions/runs/50413707693) — SUCCESS; HLA evidence checks [run #131](https://github.com/shubinlabs/human-life-architecture/actions/runs/50413707702) — SUCCESS; Deploy HLA to GitHub Pages [run #132](https://github.com/shubinlabs/human-life-architecture/actions/runs/50413707883) — SUCCESS. Pages artifact `github-pages` ID `17277844402`, 119,450 bytes. Опубликованный сайт: https://shubinlabs.github.io/human-life-architecture/ . Успешный Pages job и артефакт подтверждены; live browser rendering не подтверждён, требуется визуальная приёмка владельца после hard refresh.
- Эта UI-корректировка не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — PR #36 merged: homepage articles moved to upper-left; hero composition restored

- По явному разрешению владельца объединён PR [#36](https://github.com/shubinlabs/human-life-architecture/pull/36), merge commit [5429d71e29cdce84ef4c2e11b6e91298b49c24bd](https://github.com/shubinlabs/human-life-architecture/commit/5429d71e29cdce84ef4c2e11b6e91298b49c24bd). GitHub read-back подтвердил PR state=closed, merged=true; ветка main HEAD совпадает с merge commit.
- В homepage renderer блок доступных статей перемещён в верхний левый слот hero; hero-copy расположен ниже, изображение книги — справа, нижняя строка hero восстановлена. В responsive layout сохранён порядок для мобильных экранов. CSS cache key обновлён до `20261219-9` для обхода браузерного кеша. PR содержит три файла: `prototype/v0.6.1/src/ui/renderers.js`, `prototype/v0.6.1/styles.css`, `prototype/v0.6.1/index.html`.
- Визуальная проверка по решению владельца пропущена. На момент PCS read-back HLA Mermaid validation и HLA evidence checks запущены (in_progress), Deploy HLA to GitHub Pages поставлен в очередь (queued); успешный deployment и фактическое отображение на live-сайте пока не подтверждены. Предыдущий Mermaid run SUCCESS относился к предыдущей проверке и не заменяет проверки merge commit.
- Эта UI-корректировка не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или независимые evidence gates.


## 2026-12-19 — PR #37 merged: restore original homepage hero composition

- По явному разрешению владельца объединён corrective PR [#37](https://github.com/shubinlabs/human-life-architecture/pull/37), merge commit [48801e4160be9ac6328208f6616b9af2681e27d5](https://github.com/shubinlabs/human-life-architecture/commit/48801e4160be9ac6328208f6616b9af2681e27d5). GitHub read-back подтвердил main HEAD = merge commit.
- Из prototype/v0.6.1/styles.css удалён заключительный CSS override-блок PR #36, который менял сетку hero, позиционирование книги и нижней строки. Существующие базовые правила двухколоночной композиции сохранены. Блок доступных статей помещён внутрь .hero-copy перед kicker/заголовком: он остаётся в левом верхнем углу контентной колонки, а книга и нижняя строка возвращаются к позициям, заданным исходными правилами CSS. Cache key обновлён до 20261219-10.
- Read-back трёх файлов main подтверждён: override-блок отсутствует; исходное правило grid 1.35fr / .65fr присутствует; articles section находится внутри .hero-copy; stylesheet URL использует 20261219-10.
- Визуальная проверка в браузере не выполнялась. Для merge commit запущены GitHub Actions: HLA Mermaid validation #421, HLA evidence checks #138 и Deploy HLA to GitHub Pages #139; при последней проверке все три были queued, успешное завершение и обновлённая публикация ещё не подтверждены. После завершения deploy требуется hard refresh и визуальная приёмка владельца.
- Корректировка hero не меняет общий статус Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или оставшиеся independent evidence gates.


## 2026-12-19 — PR #38 merged: move available articles to the left side of the homepage hero

- По явному разрешению владельца объединён corrective PR [#38](https://github.com/shubinlabs/human-life-architecture/pull/38), squash merge commit [011bb0391bf49d4491d3426061a4efaa3250e824](https://github.com/shubinlabs/human-life-architecture/commit/011bb0391bf49d4491d3426061a4efaa3250e824). PR изменил только `prototype/v0.6.1/src/ui/renderers.js`, `prototype/v0.6.1/styles.css` и `prototype/v0.6.1/index.html`.
- Секция `home-articles` вынесена из `.hero-copy` в отдельный grid slot слева над основным текстом; `.hero-copy` остаётся в левой колонке ниже, `.hero-art` занимает правую колонку на высоту двух строк, `.hero-bottomline` не изменён. Для мобильной ширины сохранён естественный одноколоночный порядок. CSS cache key обновлён до `20261219-11`.
- GitHub read-back feature branch перед merge подтвердил единственный блок статей, расположение перед `.hero-copy`, сохранение book art и bottomline; diff относительно main содержал только три указанных файла (13 additions, 4 deletions). Merge подтверждён GitHub; требуется read-back main и проверки workflow.
- Визуальная проверка в браузере не выполнялась; live deployment не считается подтверждённым до проверки Actions и опубликованной страницы.
- Эта локальная UI-корректировка не меняет общий статус Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или оставшиеся independent evidence gates.


## 2026-12-19 — PR #39 merged: homepage hero book left, articles below, introduction right

- По прямому разрешению владельца объединён PR #39 (https://github.com/shubinlabs/human-life-architecture/pull/39), squash merge commit fc5f617062b4f9c07a08956f859bb9cb55d8e353 (https://github.com/shubinlabs/human-life-architecture/commit/fc5f617062b4f9c07a08956f859bb9cb55d8e353).
- В prototype/v0.6.1/src/ui/renderers.js порядок DOM-блоков hero изменён на: книга, доступные статьи, основной текст. В styles.css книга и статьи размещены в левой колонке (книга сверху, статьи ниже), заголовок/описание/кнопка — в правой колонке на высоту обеих левых секций. Нижняя строка сохранена; на узких экранах элементы складываются в одноколоночный поток. Cache key в index.html обновлён до 20261219-12.
- PR изменил только три файла прототипа: renderers.js, styles.css, index.html; GitHub read-back feature branch подтвердил единственную секцию статей, порядок блоков и CSS placement. PR merge подтвердил GitHub. Browser visual verification не выполнялась; live Pages deployment и CI на merge SHA требуют отдельной проверки.
- Эта UI-корректировка не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — PR #40 merged: slightly reduce homepage hero right column

- По прямому разрешению владельца объединён PR [#40](https://github.com/shubinlabs/human-life-architecture/pull/40), squash merge commit [18ec387d3c1ddc5337a337253083bb394d889224](https://github.com/shubinlabs/human-life-architecture/commit/18ec387d3c1ddc5337a337253083bb394d889224). GitHub подтвердил merged=true.
- В `prototype/v0.6.1/styles.css` уменьшена ширина правого hero-copy с 700px до 660px, заголовок — до адаптивного clamp(40px, 4.7vw, 60px), описание — с 18px до 17px. Изменён только CSS; существующая композиция и мобильная раскладка не менялись. Cache key не обновлялся.
- Read-back main после merge подтверждает наличие правил .hero-copy { max-width: 660px; }, .hero h1 { font-size: clamp(40px, 4.7vw, 60px); } и .hero-copy > p { font-size: 17px; }.
- CSS cache key в index.html обновлён до `20261219-13`, чтобы браузер запросил новую таблицу стилей.
- Browser visual verification не выполнялась. Статус GitHub Pages deployment и CI проверяется отдельно; до подтверждения workflow не заявлять о завершённой публикации.
- Эта UI-корректировка не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — PR #41 merged: make homepage hero right column visibly more compact

- После обратной связи пользователя, что PR #40 визуально не дал заметной разницы, скорректирован масштаб правой колонки Hero. PR [#41](https://github.com/shubinlabs/human-life-architecture/pull/41) merged в `main`; merge commit [26151aacda9c510333c00dd6e92f6877246269ad](https://github.com/shubinlabs/human-life-architecture/commit/26151aacda9c510333c00dd6e92f6877246269ad).
- В `prototype/v0.6.1/styles.css`: max-width правого блока 580px, заголовок `clamp(38px, 4.2vw, 54px)`, описание 16px. Это более заметное уменьшение, чем PR #40; мобильные специфические правила заголовка сохранены.
- В `prototype/v0.6.1/index.html` обновлён stylesheet cache key до `20261219-14`.
- Browser visual verification не выполнялась. GitHub Actions / Pages deployment status проверяется; до успешного workflow не считать live deployment подтверждённым.
- Изменение относится только к UI и не меняет Stage 3 status, physical model, physical audit или independent evidence gates.


## 2026-12-19 — Homepage hero: right-align introduction and move article links below

- По запросу владельца композиция первого экрана изменена: обложка книги остаётся в левой колонке; вводный блок занимает верхнюю часть правой колонки и прижимается к её правому краю; блок доступных статей перемещён непосредственно под вводный блок в правой колонке. На мобильных экранах порядок: книга → вводный блок → доступные статьи.
- Изменён только CSS layout в `prototype/v0.6.1/styles.css`; HTML-структура и содержимое карточек не менялись. CSS cache key повышен до `20261219-15` в `prototype/v0.6.1/index.html`.
- PR #43; после merge проверить read-back файлов и GitHub Actions. Визуальная проверка браузера не выполнялась; публикацию считать подтверждённой только после успешного Pages deployment.
- Изменение относится только к UI и не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — Library book cards: stronger editorial hierarchy

- По запросу владельца обновлено отображение карточек книг только на вкладке «Библиотека», без перестройки страницы и без изменения общей дизайн-системы HLA. Сохранены существующие карточки, сетка, цветовые переменные, скругления и hover-поведение; усилены внутренние отступы и визуальная иерархия, номер книги оформлен как крупный сдержанный графический акцент, названия стали выразительнее, описания получили больше воздуха, внизу добавлена структурная строка с количеством частей и глав.
- На главной странице превью-карточки не получают дополнительную строку метаданных: параметр включён только для библиотеки. Добавлены адаптивные размеры для планшетов и мобильных экранов. Обновлён CSS cache key в index.html до 20261219-16.
- PR и merge выполняются по прямому разрешению владельца; после merge обязательны read-back файлов, GitHub Actions и проверка фактического Pages deployment. Визуальная проверка в браузере не заявляется.
- Изменение ограничено UI библиотеки и не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — Article and chapter navigation

- В прототипе HLA добавлена навигация чтения: внизу доступных статей размещены переходы к предыдущей/следующей доступной статье и возврат к содержанию главы; внизу страниц глав — переходы к соседним главам, возврат к оглавлению книги и список глав текущей части.
- Маршрутизация использует существующие `data-article`, `data-chapter` и `data-book` обработчики. Название текущей главы в хлебных крошках и заголовке теперь соответствует выбранному пункту. Для материалов в разработке переходы обозначены как недоступные; пустые страницы статей не открываются.
- Доступными для чтения остаются только статьи 01-01 и 01-02; навигация между ними не предполагает готовность статей 01-03/01-04. Соседние главы доступны как структура, их содержимое остаётся помеченным «В разработке».
- Обновлён CSS cache key до `20261219-17`. Изменения ограничены навигацией прототипа; Stage 3 остаётся In Progress, physical model Draft, physical audit NOT PASSED, independent evidence gates без изменений.
- Feature branch: `ui/article-chapter-navigation-01`. После PR/merge выполнить read-back, проверки GitHub Actions и подтвердить Pages deployment; визуальная проверка в браузере отдельно не заявляется.


## 2026-12-19 — Article top navigation and breadcrumbs

- В начало обеих доступных статей добавлена компактная навигация: интерактивные хлебные крошки «Книга 01 → Глава 01 → Статья», отдельный возврат к содержанию главы и компактные переходы к предыдущей/следующей доступной статье. Внизу статьи сохранена прежняя навигация и кнопка возврата к главе.
- Хлебные крошки используют существующие обработчики `data-book`, `data-chapter` и `data-article`; недоступные соседние статьи показаны неактивными. Добавлены адаптивные стили в рамках существующих цветовых переменных и компонентов.
- CSS cache key обновлён до `20261219-18`. Изменение ограничено чтением статей; Stage 3 остаётся In Progress, physical model Draft, physical audit NOT PASSED, independent evidence gates без изменений.


## 2026-12-19 — PR #46 merged: article top navigation and breadcrumbs

- PR [#46](https://github.com/shubinlabs/human-life-architecture/pull/46) объединён в `main` squash commit `e39f5411fa71cbb850363f42166d3e5fb0d878a0`. Read-back `main` подтвердил новые хлебные крошки и компактную верхнюю навигацию в `renderers.js`, стили в `styles.css`, cache key `20261219-18` в `index.html`.
- Обновлены и записаны PCS документы. На момент записи все три Actions workflow для merge SHA находились в очереди: Mermaid validation run `50425910563`, GitHub Pages deploy run `50425910639`, evidence checks run `50425910642`. Публикация ещё не подтверждена; дождаться завершения deploy и проверить deployment job.
- Изменение UI не меняет Stage 3 (In Progress), physical model (Draft), physical audit (NOT PASSED) или independent evidence gates.


## 2026-12-19 — Author catalogue view modes and open portrait additions

- Каталог авторов получил переключатель между крупным режимом (по умолчанию, прежний текущий вид) и компактными миниатюрами. Выбор сохраняется в localStorage под ключом hla-author-view; при недоступности хранилища переключение работает в текущей сессии.
- Компактный режим: более плотная адаптивная сетка, уменьшенные изображения, скрыты расширенные описания и подписи; крупный режим сохраняет прежнюю компоновку. Кнопки имеют aria-pressed и работают через общую делегированную обработку кликов.
- Коллекция увеличена с 19 до 22 портретов. Добавлены Симона де Бовуар (CC0 1.0, 1955), Ибн Рушд (авторская передача в Public Domain worldwide, 323×326) и Поль Рикёр (CC0 1.0, 1999, 1786×2500). Manifest version 1.3.0; все 22 asset mappings согласованы с runtime-данными.
- Михаил Бахтин не добавлен из-за территориально ограниченного PD Russia статуса без подтверждения для США. Ошибочно найденное фото таблички Fonds Ricœur не использовано как портрет.
- Проверки на commit 6976dd8684eac33a1b3c1bb8e577f333ff5f6268: 43 автора / 43 уникальных ID; 22 портрета; 22 записи манифеста; 0 mismatch; app.js и content.js syntax PASS; оба режима рендерят по 43 карточки; CSS brace balance 0. GitHub Actions: Mermaid validation run 50428013706 pending, evidence checks 50428013645 queued, Pages deploy 50428013719 queued (на момент фиксации PCS).
- Изменение ограничено библиотекой авторов; Stage 3, physical model, audit status и evidence gates не менялись.


- Follow-up integrity correction: the PCS documentation commit initially used a stale base tree and reverted the comma separating new portrait map entries. The syntax issue was corrected in commit 4d46d05e338f3c6416e96476251e66b9c144a960. Final read-back confirms content.js parses; 43 unique author IDs, 22 portrait records, 0 manifest/runtime mismatches, both display modes render 43 cards, app.js syntax passes, CSS brace balance is 0. Fresh Actions runs for the final code commit: evidence 50428121640, Pages deploy 50428121670, Mermaid validation 50428121620 (queued/pending at the time of this note).


## 2026-12-19 — Focus Mode immersive reading zoom (PR #49)

- По прямому решению пользователя изменения внесены сразу через GitHub, без локального этапа. PR [#49](https://github.com/shubinlabs/human-life-architecture/pull/49) squash-merged в `main`; merge commit `7ba0c43f29386a9bd645cd8f41648437c372fcf7`.
- В `prototype/v0.6.1/styles.css` режим `reading-focus-mode` раскрывает `.article-main` поверх интерфейса на 90% viewport (inset 5vh/5vw), затемняет и размывает фон, блокирует прокрутку страницы и увеличивает типографику. Текущая настройка базового размера шрифта сохраняется.
- В `prototype/v0.6.1/src/ui/reader-settings.js` добавлен выход по Escape и клику вне `.article-main`; Escape сначала закрывает открытую панель настроек, а при следующем нажатии выходит из Focus Mode. Выход сохраняет настройки и возвращает фокус кнопке режима. В `index.html` обновлён CSS cache key до `20261219-22`.
- Read-back из `main` подтвердил все три файла и их содержимое. На merge SHA запущены GitHub Actions: Mermaid validation run `50429047870`, evidence checks run `50429047890`, GitHub Pages deploy run `50429047946`; на момент записи все выполнялись. Публикация не считается подтверждённой до успешного завершения Pages deployment.
- Браузерная визуальная проверка пользователем ещё не выполнена. Изменение ограничено режимом чтения; Stage 3 остаётся In Progress, physical model Draft, physical audit NOT PASSED, independent evidence gates без изменений.


- Follow-up: PR [#50](https://github.com/shubinlabs/human-life-architecture/pull/50) squash-merged в `main`, commit `2bcec017d8d1948bbdc7b30584d548f1ebae4c6c`. Уточнён приоритет Escape: сначала закрывается открытая панель настроек чтения, затем следующее нажатие закрывает Focus Mode. Read-back кода и PCS выполнен; deployment после этого follow-up merge отдельно проверяется.

## 2026-12-19 — Уплотнение миниатюр и пополнение библиотеки портретов

- В компактном режиме каталога авторов увеличена плотность сетки: 6 колонок на широких экранах, 5 до 1120 px, 4 до 900 px, 3 до 760 px, 2 до 480 px и 1 на очень узких экранах. Уменьшены карточные отступы и миниатюры, сохранены крупный режим и адаптивная читаемость имён.
- Добавлены 4 проверенных изображения к ранее не имевшим портретов авторам: Конфуций (публикация 1905 года, PD-US), Мэн-цзы (PD-Art с указанием статуса репродукции в США), Нагарджуна (авторское worldwide PD release; фотография статуи, не прижизненный портрет), Марк Аврелий (CC0; фотография античного бюста). У каждого изображения сохранены источник, URL и точное описание типа изображения.
- Манифест обновлён до 1.4.0: 26 assets, 26 уникальных author_id. В каталоге остаются 17 авторов без изображения: для найденных кандидатов не подтверждён требуемый PD/CC0 статус одновременно для США и страны происхождения либо это неподходящие/неверифицированные изображения. Не ослаблялась прежняя политика лицензирования; CC BY/CC BY-SA и юрисдикционно неполные кандидаты не добавлялись.
- Изменение ограничено каталогом авторов, CSS и манифестом изображений. Stage 3, physical model, audit status и evidence gates не менялись.


## 2026-12-19 — Focus Mode sizing refinement (80% viewport)

- По запросу пользователя Focus Mode изменён: карточка чтения занимает 80% ширины и 80% высоты viewport (отступы 10% по каждой стороне). Типографика статьи увеличивается в 1.25 раза относительно выбранного размера чтения; пропорционально увеличены лид-абзац и заголовки. Выход по Escape и клику вне карточки сохранён.
- Обновлён CSS cache key до `20261219-24`. Изменение ограничено Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются.
- Кодовая правка выполняется напрямую в GitHub; после merge требуется подтвердить GitHub Actions и Pages deployment. Визуальная браузерная приёмка владельца остаётся отдельной.


## 2026-12-19 — Focus Mode stronger zoom and taller panel

- По следующей просьбе пользователя увеличена высота панели Focus Mode: `inset: 2vh 10vw`, то есть около 96% высоты viewport при сохранении ширины 80% и небольших верхнего/нижнего отступов.
- Масштаб типографики статьи увеличен с 1.25× до 1.5× относительно выбранного размера чтения; соответствующим образом масштабированы лид-абзац и заголовки. Существующие выход по Escape и клику вне панели сохранены.
- CSS cache key обновлён до `20261219-25`. Изменение касается только представления Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются. После merge проверяются GitHub Actions и Pages deployment; визуальная приёмка владельца остаётся отдельной.


## 2026-12-19 — Focus Mode typography doubled

- По запросу пользователя размер всего текста в Focus Mode увеличен ещё вдвое: коэффициент основного текста изменён с 1.5× на 3× относительно выбранного размера чтения; лид-абзац и h3 также увеличены вдвое, h2 — с пропорциональным удвоением диапазона clamp (до 128px максимум). Размер панели сохранён: 80% ширины и 96% высоты viewport.
- Сохранены прокрутка внутри панели, затемнение фона, выход по Escape и клику вне панели. CSS cache key обновлён до `20261219-26`.
- Изменение ограничено типографикой Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются. Требуется визуальная приёмка владельца.


## 2026-12-19 — Focus Mode typography reduced to 2x

- По обратной связи пользователя размер текста в Focus Mode уменьшен в 1.5 раза: основной коэффициент изменён с 3× на 2× относительно выбранного размера чтения. Лид-абзац и h3 также приведены к коэффициенту 2×; h2 пропорционально уменьшен (clamp 53–85px с вычисляемой средней величиной).
- Геометрия панели сохранена: 80% ширины и 96% высоты viewport (`inset: 2vh 10vw`). Затемнение, внутренняя прокрутка, выход по Escape и клику вне панели не менялись. CSS cache key обновлён до `20261219-27`.
- Изменение касается только типографики Focus Mode; Stage 3 остаётся In Progress, physical model — Draft, physical audit — NOT PASSED, independent evidence gates без изменений. Публикацию считать подтверждённой только после успешного GitHub Pages deployment; визуальная приёмка владельца остаётся отдельной.


## 2026-12-19 — Focus Mode typography fine-tuned to 1.75x

- По обратной связи пользователя типографика Focus Mode ещё немного уменьшена: коэффициент основного текста, лид-абзаца и h3 изменён с 2× на 1.75× относительно выбранного размера чтения; h2 уменьшен пропорционально (clamp 47–75px).
- Геометрия панели сохранена: 80% ширины и 96% высоты viewport (`inset: 2vh 10vw`). Существующие затемнение, внутренняя прокрутка, выход по Escape и клику вне панели не менялись. CSS cache key обновлён до `20261219-28`.
- Изменение ограничено типографикой Focus Mode; статусы Stage 3, physical model, physical audit и independent evidence gates не меняются. Публикация требует подтверждённого Pages deployment; визуальная приёмка владельца остаётся отдельной.


## 2026-12-19 — Author portrait licensing expansion and attribution

- По явному разрешению владельца каталога расширена политика изображений: Public Domain, CC0, CC BY и CC BY-SA. Для CC-лицензированных файлов зафиксированы автор, источник, точная лицензия и ссылка на её условия.
- Добавлены 4 проверенных изображения: Чарльз Тейлор (CC BY-SA 4.0), Морис Мерло-Понти (CC BY 3.0), Майкл Томаселло (CC BY-SA 3.0 Germany; Wikimedia VRT подтвердил разрешение на свободное использование) и аль-Фараби (фотография памятника, CC BY-SA 4.0). Тип памятника не выдаётся за прижизненный портрет.
- В профиле автора отображается атрибуция: автор изображения, ссылка на источник и точная лицензия. Манифест обновлён до 1.5.0. Итого 30 изображений на 43 автора; 13 авторов пока без проверенного изображения. Неизвестные и ограниченные по юрисдикции варианты не добавлялись.
- Изменения ограничены каталогом авторов и отображением атрибуции; статусы Stage 3 и остальные evidence gates не меняются.


## 2026-12-19 — Visible image credits in author cards

- Атрибуция CC BY/CC BY-SA теперь видна не только в полном профиле, но и непосредственно в карточке автора: имя автора изображения и точная лицензия. Полные ссылки на источник и текст лицензии остаются в профиле автора.
- Обновлён CSS cache key до `20261219-28`. Остальные части HLA не затрагивались.


## 2026-12-19 — Chronological author catalogue

- Каталог авторов разбит на пять историко-хронологических периодов: Античность, Средние века, Раннее Новое время, XIX век и XX–XXI века.
- Внутри каждого периода авторы с изображениями расположены по году рождения; авторы без изображения перемещены в конец соответствующего периода и также упорядочены по году рождения. Для Лао-цзы и Нагарджуны использованы приблизительные традиционные датировки.
- Общее количество авторов и изображения не менялись. Обновлён CSS cache key до `20261219-29`. Stage 3 и остальные evidence gates не затрагивались.


## 2026-12-19 — Confucius portrait and refined no-image placeholders

- Заменено изображение Конфуция на гравированный портрет из издания *Confucius Sinarum Philosophus* (1687). Wikimedia Commons указывает Public Domain Mark 1.0 и подтверждает общественное достояние в США (публикация до 1931 года); источник и статус лицензии внесены в манифест.
- Заглушки авторов без изображения обновлены: вместо инициалов в карточках и профилях отображается лаконичный стилизованный силуэт на мягком тематическом фоне с небольшими цветовыми вариациями. Сами записи авторов и состав библиотеки не менялись.
- Обновлён CSS cache key до `20261219-30`. Stage 3 и остальные evidence gates не затрагивались.


## Текущая работа — прямая загрузка статей в PDF

- PR: https://github.com/shubinlabs/human-life-architecture/pull/56 · ветка feature/article-pdf-download.
- Реализация: PDFMake 0.2.20, A4, Roboto/VFS для кириллицы, кнопки на обеих доступных статьях, экспорт актуального DOM включая несохранённые правки редактора.
- Ветка синхронизирована с main `62a8d3cc91acb72c63ea84907af15eae20a90899`; изменения каталога авторов и все девять коммитов main сохранены. Проверки после синхронизации выполняются отдельно; браузерная проверка PDF ещё не проводилась.
- Не менять статусы Stage 3, physical model, physical audit и evidence gates.


## Завершение — загрузка статей в PDF (2026-12-19)

- PR #56 merged в `main`: https://github.com/shubinlabs/human-life-architecture/pull/56 · squash commit `49d924d9572d1f7797c60e49404d5181a1c7a039`.
- Синхронизация сохранила все девять коммитов main, обновления каталога авторов, портрет Конфуция и заглушки. PDF-кнопки и генератор опубликованы.
- Проверки: Mermaid validation PR #56 #50433046151 — SUCCESS; HLA evidence checks #50433143413 — SUCCESS; GitHub Pages deployment #50433143231 — SUCCESS.
- Браузерное скачивание PDF не проверено в подключённом окружении; нужна ручная проверка поведения/рендеринга. Stage 3 / physical model / physical audit / evidence gates не затрагивались.


## 2026-12-19 — Expanded author detail window

- Окно подробной информации об авторе расширено до 1120 px на широких экранах и перестроено в две колонки: крупное изображение слева, биография, идеи и труды справа. Изображение отображается целиком через `object-fit: contain`, без обрезки; высота окна адаптируется к экрану.
- На мобильных устройствах содержимое складывается в одну колонку, портрет сохраняет пропорции и полностью помещается в доступную область. Окно центрируется в viewport, а не привязывается к карточке-триггеру.
- Изменены `styles.css`, `src/ui/author-popover.js`, cache-busting версии CSS/модуля в `index.html`. Публикация выполняется напрямую в `main` по явному разрешению пользователя; проверить CI и Pages deployment после commit.


- CSS cascade follow-up: explicit `#popoverPortrait img` overrides guarantee `object-fit: contain` against the legacy ID selector, including the mobile layout; stylesheet cache key advanced to `20261219-32`.


## 2026-12-19 — Homepage book-card cleanup

- На главной странице устранён вызов `Array.map(bookCard)`, который передавал индекс и сам массив в параметры `bookCard`; массив воспринимался как `showStructure=true`, поэтому первые четыре карточки ошибочно показывали «5 частей · 25 глав».
- Для первых четырёх карточек явно отключено отображение структуры. В библиотеке счётчики частей и глав сохранены. Обновлены cache-busting параметры приложения и renderer module.
- Изменение ограничено представлением главной страницы; состав книг, описания, страницы книг и статусы Stage 3/evidence gates не менялись. Проверки и Pages deployment выполняются через PR.


## 2026-12-19 — Homepage book-card cleanup: merged and published

- PR #58 squash-merged в `main`; merge commit `be7000a721a18bb806497b2ae5cd1ece8e221a14`. Исправление скрывает счётчики «5 частей · 25 глав» у первых четырёх карточек на главной; счётчики полной библиотеки сохранены.
- После merge подтверждены успешные GitHub Actions на том же commit: Mermaid validation run #50434514269 — SUCCESS; HLA evidence checks run #50434514193 — SUCCESS; GitHub Pages deployment run #50434514162 — SUCCESS.
- Изменение затрагивает только отображение главной страницы. Состав книг, описания, страницы книг и статусы Stage 3 / physical model / physical audit / evidence gates не менялись.
- PCS readback после merge и публикации выполнен для всех четырёх документов.


## 2026-12-19 — Author library compact thumbnails

- В режиме «Миниатюры» карточки авторов уплотнены и выровнены по сетке: пять колонок на широком экране с адаптацией до одной колонки на узких экранах; портреты уменьшены до 44×52 px.
- При сохранении компактной высоты карточка показывает имя, годы и область деятельности, а также короткий двухстрочный фрагмент описания. Служебная атрибуция изображения и подпись действия скрыты только в миниатюрном режиме; полные сведения остаются доступны в подробной карточке автора.
- Изменён только CSS миниатюр и cache-busting key в index.html (20261219-33); структура каталога, данные авторов и полноразмерное окно автора не менялись. Прямое обновление main выполнено по явному разрешению пользователя. Проверить Actions и Pages deployment для итогового commit.


## 2026-12-19 — Author thumbnails: corrective implementation

- При проверке замечания пользователя обнаружено, что предыдущий commit `9289c6ae5fbec05a4fe721c13c160cc75e56377b` обновил cache key, но не содержал CSS-правил компактного режима: `.author-grid-compact` отсутствовал, поэтому миниатюры визуально оставались крупными.
- Исправление внесено непосредственно в CSS селекторы фактической разметки `.author-grid.author-grid-compact` и `.author-card`: 5/4/3/2/1 колонок по ширине экрана, карточка от 86 px, портрет 44×52 px, ограничение имени/лет/описания по строкам; служебная атрибуция и действие скрыты только в компактном режиме.
- `prototype/v0.6.1/index.html` обновлён на cache key `20261219-34`. Большой режим, окно автора, данные и состав каталога не затронуты.
- Исправление опубликовано в `main`; требуется подтвердить Pages deployment и остальные Actions на итоговом commit. Не считать визуальную приёмку пользователя выполненной до его проверки.
