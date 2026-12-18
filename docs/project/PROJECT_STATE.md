# AZH — текущее состояние проекта

**Версия документа:** 1.1.38  
**Дата актуализации:** 2026-12-18  
**Репозиторий:** pavel-shubin/human-life-architecture  
**Ветка:** main

## 1. Статус

| Параметр | Состояние |
|---|---|
| Проект | Архитектура человеческой жизни (AZH) |
| Этап 1 — аудит проекта | Accepted 2026-12-17; findings прототипа сохранены |
| Этап 2 — архитектурная спецификация | Accepted 2026-12-17; явная приёмка владельца получена |
| Этап 3 — модель данных | In Progress; logical model 0.3.0 Accepted; physical model 0.18.9 Draft (PostgreSQL candidate only); dictionary 0.13.7; lifecycle state machines 0.10.8 (50 aggregate kinds/306 normalized transition codes); crosswalk 0.11.10; P-01..P-06 owner decisions accepted at design level; physical audit 1.9.9 NOT PASSED; P-07 active — ADR-005 corpus run 002 and SQLite behavior probe executed; independent gates remain open |
| Этапы 4–16 | Planned |
| Целевая production-система | Не реализована; программирование не начиналось |
| GitLab | main; документы обновляются с read-back |

## 2. Принятые решения владельца

DEC-01..DEC-12 приняты 2026-12-17. DEC-05: целевая модель — публичная научно-образовательная платформа (C) с защищёнными административной и редакционной зонами; разработка и ранняя эксплуатация могут проходить локально, local profile не публикуется в Интернет по умолчанию.

ADR-016, ADR-017 and ADR-018 Accepted. ADR-017: roles and permissions are versioned configuration catalogs, not lifecycle aggregates. ADR-018: IAM-02-OPEN-01..06 accepted, including Superseded preserving existing exact-version assignments and Retired immediately disabling the policy fail-closed until explicit replacement/revocation. Приняты 12 модулей, ownership и contracts; 9 типов узлов и 8 групп отношений; принцип единого канонического версионируемого контента; separation of duties; методика baseline-first для SLO/RPO/RTO; WCAG 2.2 AA; AI allowlist/human approval; контролируемый ZIP import; поиск выбирается после тестов; достоверность пяти исходных пакетов ограничена доступными подтверждёнными формулировками.

## 3. Архитектурный комплект этапа 2

| Артефакт | Содержание |
|---|---|
| ARCHITECTURE_SPECIFICATION.md | Границы, слои, 12 модулей, диаграммы и сводная архитектура |
| MODULE_CONTRACTS.md | Ownership, команды/запросы, зависимости, инварианты, запреты и transaction policy |
| DOMAIN_MODEL.md | Словарь, семантика, концептуальная ER-модель, cardinalities, provenance/versioning |
| WORKFLOWS.md | Editorial workflow, permissions, appeal/COI, import recovery, graph/search/AI sequences |
| SECURITY_DEPLOYMENT.md | Public/local profiles, trust boundaries, threat model, data classes, security controls |
| REQUIREMENTS.md | 25 FR и 20 NFR с владельцами, этапами и статусами |
| TRACEABILITY.md | Построчная FR/NFR трассировка, findings и risks |
| QUALITY_AND_ACCEPTANCE.md | Классы evidence, методики измерения и критерии этапа 2 |
| ADR/README.md | ADR-001..016, принятые решения и открытые технические детали |
| ARCHITECTURE_AUDIT.md | Повторный аудит и disposition findings |
| OWNER_DECISIONS.md | DEC-01..DEC-12 |

## 4. Открытые технические решения

- ADR-009: окончательный стек и версии — после оценки local-first compatibility, security, portability, cost и maintainability.
- ADR-005: конкретный content format — после editor/round-trip/structure/migration comparison.
- ADR-010: identity provider, MFA/session implementation и детальная permissions matrix.
- ADR-011: search engine — после language relevance, ACL и workload benchmark.
- ADR-013: численные SLO/RPO/RTO и backup provider/location — после baseline.
- Hosting/network products, CSP, key management, retention/legal policy — на соответствующих этапах.

Открытые детали не означают, что целевые архитектурные принципы не приняты.

## 5. Аудит и остаточные ограничения

Первичный аудит зафиксировал ARCH-FND-001..011. В рамках комплекта 1.0.0 подготовлены module contracts, domain model, detailed workflows, trust-boundary/deployment profiles, row-level traceability, expanded ADRs and quality criteria. Повторный аудит должен определить, какие findings закрыты документально, а какие остаются открытыми/перенесёнными на этапы 3–5 и 7–15.

Этап 1 findings AZH-DEF-001..009 и AZH-SCOPE-001..003 остаются в DEFECT_REGISTER.md. Архитектурное проектирование не исправляет дефекты исходного прототипа.

## 6. Следующие действия — этап 3 «Модель данных»

**Текущий checkpoint:** P-01..P-05 приняты и синхронизированы на уровне проектных контрактов. P-06 выполняет финальную нормализацию реестров, полей, переходов и будущих тестов. Структурные проверки: 101/101 catalog mappings; 104/104 candidate table IDs (90 base + 14 corrective); 12/12 owner-local ledgers; 50/50 aggregate kinds across PDM, lifecycle, crosswalk and test suites.

Дополнительные результаты P-06: 296 transition edges across 50 aggregates; 31 field-specific typed-reference entries (восемь TR-OPEN decisions остаются открытыми); 31 candidate event names and 141 candidate consumer assignments (EVT-OPEN-001..008 remain open); 79 unique future contract-test IDs. Пять transition-code ambiguities ещё требуют owner decision. Ни один будущий тест не запускался.

**Текущий аудит:** PHYSICAL_MODEL_AUDIT.md 1.8.5 — NOT PASSED. PM-AUD-004 Addressed at documentary mapping level; PM-AUD-001/002/003/005 remain Partially Addressed; PM-AUD-009/012 remain Partially Addressed; PM-AUD-010 Deferred; PM-AUD-011 Open. Физическая модель Draft и не принята владельцем.

**Ближайшая работа — P-06:** получить owner decision по пяти неоднозначным transition-code cases и восьми TR-OPEN-001..008; уточнить per-transition Required/Optional/NotApplicable field profiles; сохранить EVT-OPEN-001..008 как явные gates до утверждения точных event schemas/edges; затем выполнить повторный статический аудит PM-AUD-001..012. Не считать аудит Passed до фактического выполнения проверок и обоснованного disposition всех findings.

ADR-009, ADR-005, ADR-010, EVT-OPEN-001..008, TR-OPEN-001..008 и LDM-OPEN-011 остаются отдельными gates. Не создавать новые таблицы/колонки/event schemas, SQL/DDL/migrations или runtime implementation до успешного физического аудита и отдельной явной приёмки модели. LDM-OPEN-011 не замалчивать.

## 7. Результат первого шага этапа 3 — каталог сущностей

Создан и после аудита зафиксирован `docs/data-model/ENTITY_CATALOG.md` версии 1.0.0 (Baseline). Каталог разделяет девять канонических типов узлов, графовые отношения, контент, научный аппарат, provenance/versioning, редакционный процесс, identity/access, import, search, learning, AI, public projections и administration/audit. Отдельно отмечены value objects, справочники, производные записи и неподтверждённые продуктовые области. Каталог не является схемой таблиц; требуется сверка с требованиями и уточнение aggregate boundaries/ownership перед логической моделью.

## 8. Ограничения evidence

Наличие требований, диаграмм и test design подтверждает архитектурную проработку, но не runtime implementation. Security, accessibility, performance, import, backup/restore и AI controls должны быть проверены на назначенных этапах. Полные оригинальные тексты пяти исходных пакетов в текущем дереве не обнаружены; не выдавать реконструкцию за оригинал.


## 9. Повторный аудит и пакет приёмки этапа 2

Архитектурный комплект 1.0.0 подготовлен. Повторный документарный аудит отражён в docs/architecture/ARCHITECTURE_AUDIT.md. ARCH-FND-001..011 получили disposition: устранены на уровне архитектурного проектирования либо явно перенесены с условиями на последующие этапы; это не runtime evidence.

Создан docs/architecture/STAGE_02_ACCEPTANCE.md — Ready for owner acceptance. Проверка read-back и структурная проверка: 25/25 FR и 20/20 NFR имеют строки трассировки; 12 модулей, 12 DEC и 16 ADR присутствуют; внутренних Markdown-ссылок в проверенном архитектурном комплекте с ошибками не обнаружено; дублирующиеся заголовки в проверенных документах не обнаружены.

**Историческая запись:** на момент подготовки пакета этап 2 имел статус Ready for owner acceptance. Владелец принял этап 2 2026-12-17; актуальный статус — Accepted. Этап 3 активирован. Production implementation не начиналась.


## 10. Аудит каталога сущностей — 2026-12-17

Создан `docs/data-model/DATA_MODEL_AUDIT.md` (0.1.0 Draft). Проверены 25/25 FR, 20/20 NFR и ownership всех 12 модулей. FR: 17 Covered, 8 Partial; NFR: 7 Covered, 6 Partial, 7 Cross-cutting (не требуют отдельной доменной сущности). Выявлены DM-AUD-001..008: отсутствие явной Class маркировки K/D/V/R/P; расхождение ownership G-05; дублирование P-08/O-03; неоднозначность Source identity K-07/S-06; границы canonical node и scientific profiles для Claim/Argument/Evidence; cross-cutting provenance/lifecycle; ownership справочников; visibility/routes/operational records.

**Текущий статус этапа 3:** каталог 0.1.0 остаётся Draft; базовая логическая ER-модель пока Not Ready. Следующий шаг — устранить DM-AUD-001..008 в каталоге и согласовать ownership с MODULE_CONTRACTS, затем повторить coverage review. SQL, миграции и production implementation не начинать.

## 11. Каталог 1.0.0 и начало логической модели — 2026-12-17

- `docs/data-model/ENTITY_CATALOG.md` зафиксирован как версия 1.0.0, Baseline после повторной проверки.
- `docs/data-model/DATA_MODEL_AUDIT.md` версия 0.2.0: 25/25 FR Covered; 20/20 NFR учтены; ownership 12/12 модулей Pass; DM-AUD-001..008 Resolved.
- Проверка каталога после read-back: 101 записи; все имеют класс K/D/V/R/P; duplicate IDs = 0; O-03 отсутствует; 13 таблиц имеют колонку Class.
- `docs/architecture/MODULE_CONTRACTS.md` обновлён до 1.0.1 для Source profile/orchestration, relation taxonomy ownership и delegated governance.
- Создан `docs/data-model/LOGICAL_DATA_MODEL.md` 0.1.0 Draft: aggregate boundaries 12 модулей, кардинальности, cross-module references, identity/integrity, versioning, provenance/audit, visibility/ACL, transaction boundaries и три сводные Mermaid ER-диаграммы.
- Логическая модель не принята: LDM-OPEN-001..013 остаются для domain review. Следующая задача — consistency review логической модели, разрешение/диспозиция Open items и отдельный аудит перед физической моделью.
- SQL/DDL/миграции и production implementation не создавались.

## 10. Этап 3 — аудит логической модели (2026-12-17)

| Артефакт | Версия | Статус |
|---|---:|---|
| ENTITY_CATALOG.md | 1.0.0 | Baseline |
| DATA_MODEL_AUDIT.md | 0.2.0 | Passed |
| LOGICAL_DATA_MODEL.md | 0.2.0 | Draft; corrective updates and ER views |
| LOGICAL_MODEL_AUDIT.md | 0.2.0 | Conditional Pass |
| DATA_DICTIONARY.md | 0.1.0 | Draft |
| LOGICAL_MODEL_ACCEPTANCE.md | 0.2.0 | Pending owner decisions |

Проверка: 12/12 module ownership boundaries согласованы; 25/25 FR и 20/20 NFR отображены в модели/сквозных механизмах; девять типов узлов и восемь групп отношений сохранены. LMA-001..014 получили документарные corrective dispositions. Mermaid ER views сверены статически с текстом; Mermaid renderer не запускался.

**Ожидается подтверждение владельца:**
- LDM-OPEN-001 — Claim и Hypothesis: один primary profile subtype на K-04 (XOR).
- LDM-OPEN-003 — ordered Premise/Conclusion components и Evidence–Claim association types.
- LDM-OPEN-013 — Evidence как одна assessable unit; composite Evidence через компоненты.

Privacy/legal retention periods, legal basis и erasure exceptions не определяются без отдельной политики; установлен gate до физического проектирования персональных данных и production. SQL/DDL/индексы/миграции не создавались.


## 11. Этап 3 — повторный аудит логической модели после решений владельца (2026-12-17)

| Артефакт | Версия | Статус |
|---|---:|---|
| ENTITY_CATALOG.md | 1.0.0 | Baseline |
| DATA_MODEL_AUDIT.md | 0.2.0 | Passed |
| LOGICAL_DATA_MODEL.md | 0.3.0 | Ready for owner acceptance |
| LOGICAL_MODEL_AUDIT.md | 0.3.0 | Passed — documentary/static |
| DATA_DICTIONARY.md | 0.2.0 | Updated; owner semantics incorporated |
| LOGICAL_MODEL_ACCEPTANCE.md | 0.3.0 | Ready for owner acceptance; explicit owner acceptance pending |

Подтверждены владельцем LDM-OPEN-001/003/013. Повторная проверка: 12/12 module boundaries; 25/25 FR; 20/20 NFR; 9 node types; 8 relation groups. K-04 Claim XOR Hypothesis; Argument Components с Premise/Conclusion и complete invariant; Evidence–Claim Association; Evidence как assessable unit с ordered components и explicit assessment scope. LDM-OPEN-011 privacy/legal policy остаётся deferred gate.

Проверка ограничена документарной/статической согласованностью. Mermaid renderer не запускался; DB/runtime/security/WCAG tests не выполнялись. SQL/DDL/physical schema/migrations не создавались.

**Текущий gate:** ожидается отдельная явная приёмка логической модели владельцем. Физическую модель до этого не начинать.


## 12. Приёмка логической модели и физический кандидат — 2026-12-17

Логическая модель 0.3.0 явно принята владельцем; LOGICAL_MODEL_ACCEPTANCE.md 0.4.0, LMA-ACC-13 Accepted. Созданы PHYSICAL_DATA_MODEL.md 0.1.0 и PHYSICAL_MODEL_AUDIT.md 0.1.0 Draft. PostgreSQL — только кандидат, ADR-009 Open. Начальный физический аудит перечисляет PM-AUD-001..012. Этап 3 In Progress. Следующий цикл: физический словарь, mapping 101 записей каталога, целостность typed refs и subtype XOR, FK/delete matrix, FR/NFR traceability, ER views, index-query map, повторный аудит. SQL/DDL/миграции не создавались. Privacy/legal gate LDM-OPEN-011 сохраняется.


## 13. Этап 3 — физический словарь и повторная сверка (2026-12-17)

| Артефакт | Версия | Статус |
|---|---:|---|
| PHYSICAL_DATA_MODEL.md | 0.2.0 | Draft — PostgreSQL candidate |
| PHYSICAL_DATA_DICTIONARY.md | 0.1.0 | Draft — 101/101 catalog IDs mapped |
| PHYSICAL_MODEL_AUDIT.md | 0.2.0 | Draft — second static review |

Mapping 101/101 выполнен. I-06 Membership явно Deferred до подтверждения organization/group domain. M-10 Import Report выявлен как пропуск в исходном physical inventory; кандидат ingest.import_report добавлен. PM-AUD-004 закрыт на уровне наличия mapping. PM-AUD-001/002/003/005 частично адресованы; точные constraints/resolvers и полная row-level reconciliation ещё требуют работы. PM-AUD-006/007/008/009/012 открыты; PM-AUD-010 deferred privacy/legal + workload gate; PM-AUD-011 остаётся Open по ADR-005.

Backlog: AZH-DM-019 In Progress; AZH-DM-020 Done at mapping level; AZH-DM-021/022 In Progress; AZH-DM-023 Open; AZH-DM-024 Blocked. Этап 3 остаётся In Progress. SQL/DDL/миграции не создавались. PostgreSQL ADR-009 и content format ADR-005 остаются Open; LDM-OPEN-011 privacy/legal gate не снят.

**Следующие работы:** завершить per-FK ON DELETE/UPDATE/deferrability matrix; row-level physical FR/NFR traceability; ER views/relationship validation; index-to-query mapping; exact subtype/typed-reference enforcement; повторный аудит. Не переходить к DDL до Passed audit и явной приёмки владельца.


## 14. Этап 3 — физическая целостность, трассировка и ER views (2026-12-17)

| Артефакт | Версия | Статус |
|---|---:|---|
| PHYSICAL_DATA_MODEL.md | 0.2.0 | Draft |
| PHYSICAL_DATA_DICTIONARY.md | 0.1.0 | Draft; 101/101 catalog IDs mapped |
| PHYSICAL_MODEL_AUDIT.md | 0.2.0 | Draft / review required |
| PHYSICAL_TRACEABILITY.md | 0.1.0 | Draft; 25/25 FR and 20/20 NFR mapped |
| PHYSICAL_INTEGRITY_MATRIX.md | 0.1.0 | Draft; candidate FK/delete/update/deferrability policy |
| PHYSICAL_ER_VIEWS.md | 0.1.0 | Draft; Mermaid source + index-to-query map |

PM-AUD-007 addressed at documentary mapping level. PM-AUD-006/008/012 partially addressed. PM-AUD-001/002/003/005 remain partially addressed; PM-AUD-009 open; PM-AUD-010 deferred; PM-AUD-011 open under ADR-005. Renderer, DB/DDL, query plans, concurrency/security/performance tests not run. Этап 3 In Progress. SQL/DDL/миграции не создавались.


## 15. Этап 3 — enforcement и consistency cycle (2026-12-17)

| Артефакт | Версия | Статус |
|---|---:|---|
| PHYSICAL_DATA_MODEL.md | 0.3.0 | Draft |
| PHYSICAL_DATA_DICTIONARY.md | 0.1.0 | Draft; 101/101 mapping |
| PHYSICAL_INTEGRITY_MATRIX.md | 0.3.0 | Draft; static reconciliation of 59 FK-marked columns |
| PHYSICAL_ENFORCEMENT_DESIGN.md | 0.1.0 | Draft; XOR, typed refs, outbox/inbox atomicity |
| PHYSICAL_TRACEABILITY.md | 0.1.0 | Draft; 25/25 FR, 20/20 NFR |
| PHYSICAL_ER_VIEWS.md | 0.1.0 | Draft; 3 overview Mermaid diagrams |
| PHYSICAL_ER_COVERAGE.md | 0.1.0 | Draft; 22/90 table nodes represented |

PHYSICAL_MODEL_AUDIT.md 0.3.0 remains Draft / review required. PM-AUD-001/002/003/005/006/008/009/012 partially addressed; PM-AUD-007 documentary mapping addressed; PM-AUD-010 deferred; PM-AUD-011 Open. No Mermaid rendering, DDL, DB, query plans, concurrency/security/performance tests. No SQL/DDL/migrations created. ADR-009 and ADR-005 remain Open; LDM-OPEN-011 privacy/legal gate remains. Stage 3 In Progress.

Next: lifecycle/provenance row reconciliation; target allowlist reconciliation against authoritative contracts; module-by-module event contract inventory; expand ER coverage or obtain owner decision on compact views; repeat audit. No physical model acceptance requested.


## 16. Повторный аудит физической модели — 2026-12-17

PHYSICAL_MODEL_AUDIT.md 0.4.0 и PHYSICAL_MODEL_REVIEW_REPORT.md 0.1.0: **NOT PASSED**. High findings PM-AUD-001/002/003/005 остаются частично адресованными. PM-AUD-009/012 требуют дальнейшей работы; PM-AUD-010 deferred; PM-AUD-011 Open. Acceptance package не выпускается, owner acceptance не запрашивается. Этап 3 остаётся In Progress. SQL/DDL/migrations запрещены до Passed audit и отдельной явной приёмки. ADR-009/005 Open; LDM-OPEN-011 privacy/legal gate сохраняется.


## 17. Четвёртый цикл физической модели — 2026-12-17

| Артефакт | Версия | Статус |
|---|---:|---|
| PHYSICAL_DATA_MODEL.md | 0.5.0 | Draft — PostgreSQL candidate, ADR-009 Open |
| PHYSICAL_DATA_DICTIONARY.md | 0.1.0 | Draft — 101/101 catalog mappings |
| PHYSICAL_INTEGRITY_MATRIX.md | 0.5.0 | Draft — 69 unique relationship/reference rows; 60 local FK constraints, 63 memberships, 60 distinct child columns; static reconciliation complete |
| PHYSICAL_ENFORCEMENT_DESIGN.md | 0.1.0 | Draft |
| PHYSICAL_TRACEABILITY.md | 0.1.0 | Draft — 25/25 FR, 20/20 NFR |
| PHYSICAL_ER_VIEWS.md | 0.1.0 | Draft — 3 overview diagrams |
| PHYSICAL_ER_COVERAGE.md | 0.1.0 | Draft — 22/90 tables shown as nodes |
| PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md | 0.2.1 | Draft — 90/90 ER registry rows covered; underlying corrective model gaps remain |
| PHYSICAL_TYPED_REFERENCE_REGISTRY.md | 0.1.0 | Draft — candidate allowlists; TR-OPEN-001..008 open |
| PHYSICAL_EVENT_CONTRACTS.md | 0.1.0 | Draft — candidate producer/consumer inventory; EVT-OPEN-001..008 open |
| PHYSICAL_MODEL_AUDIT.md | 0.8.0 | NOT PASSED; PM-AUD-006 addressed statically; no owner acceptance requested |

Fourth-cycle review:
- LPR-001..008 track provenance, lifecycle, versioning, aliases and merge gaps.
- PM-AUD-002 remains Partially Addressed; exact field allowlists and permission/publication policies are not approved.
- PM-AUD-005 remains Partially Addressed; table-level coverage is 90/90, but provenance/history/version/merge gaps remain in authoritative physical model.
- PM-AUD-009 remains Partially Addressed; candidate events exist, but exact payload schemas, delivery edges and operational retry/replay rules remain open.
- PM-AUD-012 remains open/partial: 22/90 tables represented in overview diagrams; exhaustive table/FK/typed-reference inventory and Mermaid renderer validation not completed.
- PM-AUD-001/003/006/008 retain their previous open/partial dispositions; PM-AUD-004 and PM-AUD-007 are closed only at documentary mapping level.
- No Mermaid renderer, DB, DDL, migration, event bus, contract/runtime, concurrency, security or performance tests were run.

Этап 3 remains In Progress. ADR-009 and ADR-005 remain Open. LDM-OPEN-011 privacy/legal gate remains deferred. SQL/DDL/migrations remain prohibited until the physical audit is Passed and the owner explicitly accepts the physical model.


## 18. Проверка FK matrix — 2026-12-17

PHYSICAL_INTEGRITY_MATRIX.md 0.5.0: удалены семь дублирующихся relationship rows. Текущая статическая выборка содержит 69 уникальных relationship/reference rows: 60 local-FK candidate rows и 9 typed/no-direct-FK rows. Ранее заявленные 59 FK-marked columns пока не reconciled с relationship rows и composite FK members. PM-AUD-006 остаётся Partially Addressed; exhaustive FK completeness не подтверждена. PHYSICAL_MODEL_AUDIT.md 0.6.0 — NOT PASSED. Этап 3 In Progress; ADR-009/ADR-005 Open; LDM-OPEN-011 deferred. SQL/DDL/migrations не создавались.


## 19. Пятый цикл физической модели — компактные ER views и реестр

Решение владельца: сохранить три компактных тематических ER views и обеспечить полноту исчерпывающим статическим реестром.

| Артефакт | Версия | Состояние |
|---|---:|---|
| PHYSICAL_ER_VIEWS.md | 0.3.0 | Draft — 3 compact overview diagrams |
| PHYSICAL_ER_COVERAGE.md | 0.3.0 | Draft — 22/90 diagram nodes are intentional; full inventory crosswalk is 90/90 |
| PHYSICAL_ER_REGISTRY.md | 0.2.0 | Draft — 90 tables, 60 local-FK relationship rows, 40 typed-reference contracts, 9 matrix crosswalk rows |
| PHYSICAL_MODEL_AUDIT.md | 0.8.0 | NOT PASSED |
| PHYSICAL_MODEL_REVIEW_REPORT.md | 0.3.0 | NOT PASSED |

Статическая проверка реестра:
- 90 unique schema.table IDs;
- 60 unique local-FK relationship row IDs;
- 40 unique field-specific typed-reference row IDs;
- 9 typed/no-direct-FK integrity-matrix crosswalk rows;
- no duplicate IDs;
- table classification: 41 local-FK-bearing, 17 typed-ref-only, 9 both, 23 root/registry/projection/independent; sum 90.

Ограничения:
- 60 relationship rows не равны автоматически 60 FK columns; требуется раскрыть составные FK и сопоставить members с историческим числом 59 FK-marked columns.
- Mermaid rendering не выполнен; DB/DDL/runtime validation не выполнены.
- PM-AUD-012 Partially Addressed, not Passed; PM-AUD-006 Partially Addressed.
- PM-AUD-002/005/009 and other prior open findings remain as previously documented.
- Stage 3 In Progress. ADR-009/ADR-005 Open; LDM-OPEN-011 deferred. SQL/DDL/migrations prohibited until Passed audit and separate explicit owner acceptance.


## 20. Шестой цикл — FK column-level reconciliation, 2026-12-17

Создан `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1. Результат статической сверки:
- 60 local FK constraints: 57 simple + 3 composite;
- 63 column memberships;
- 60 distinct FK child columns in physical inventory;
- 60 distinct child columns after matrix composite expansion;
- 0 missing, 0 extra, 0 duplicate FK column declarations.

Выявлено и исправлено несоответствие имени поля Evidence assessment: `component_ref` в physical inventory против `component_id` в dictionary и composite FK. PHYSICAL_DATA_MODEL.md обновлён до 0.5.0; поле `component_id` теперь явно отмечено как nullable composite FK.

PM-AUD-006 addressed at static/documentary reconciliation level. Это не DB/DDL validation: ADR-009 Open; engine-specific FK actions/deferrability, compilation and runtime tests remain open. PHYSICAL_INTEGRITY_MATRIX.md 0.5.0; PHYSICAL_ER_REGISTRY.md 0.2.0; PHYSICAL_ER_VIEWS.md 0.3.0; PHYSICAL_ER_COVERAGE.md 0.3.0; PHYSICAL_MODEL_AUDIT.md 0.9.1; PHYSICAL_MODEL_REVIEW_REPORT.md 0.4.1. Overall audit NOT PASSED; Stage 3 In Progress; ADR-005 Open; LDM-OPEN-011 deferred; no SQL/DDL/migrations.


## 21. Седьмой цикл — row-level provenance/lifecycle reconciliation, 2026-12-17

PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md обновлён до 0.2.0. Проверены все 90 записей PHYSICAL_ER_REGISTRY.md: 87 доменных таблиц в 12 модулях и 3 ops-owned таблицы. Условные module-local outbox/inbox structures разобраны отдельно; PDM-OPEN вопросы не считаются таблицами.

Для каждой записи зафиксированы aggregate role и disposition по provenance, lifecycle, versioning, alias/merge. LPR-001..008 сохранены. Это закрывает только пробел покрытия реестра; сами corrective gaps остаются открытыми.

PM-AUD-005 — Partially Addressed, не закрыт. PHYSICAL_MODEL_AUDIT.md 0.9.0; PHYSICAL_MODEL_REVIEW_REPORT.md 0.4.0; overall NOT PASSED. Этап 3 In Progress. ADR-009/ADR-005 Open; LDM-OPEN-011 Deferred. SQL/DDL/migrations не создавались, owner acceptance не запрашивалась.


## 22. Source-to-registry exact comparison — 2026-12-17

Подтверждено: 87/87 доменных таблиц и field-list text совпадают между PHYSICAL_DATA_MODEL.md 0.5.0 и PHYSICAL_ER_REGISTRY.md 0.2.0; реестр добавляет 3 ops-owned таблицы. PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.2.1 содержит 90 уникальных строк, точное совпадение с 90 registry IDs, missing=0, extra=0, duplicate=0. Это документарная полнота, не runtime validation. PM-AUD-005 остаётся Partially Addressed; overall physical audit NOT PASSED.


## 23. Этап 3 — корректирующее проектирование provenance/lifecycle/merge/versioning, 2026-12-17

Создан `docs/data-model/PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 Draft. Он охватывает общую логическую operation envelope; owner-local append-only transition history; lifecycle и idempotent merge protocol Knowledge Core; merge disposition для всех семейств typed references из текущего registry; версионирование Knowledge, Content, Science, Editorial и AI; event envelope, outbox/inbox atomicity и consumer acknowledgements.

Обновлены: PHYSICAL_DATA_MODEL.md 0.6.0; PHYSICAL_DATA_DICTIONARY.md 0.2.0; PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.3.0; PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.2.0; PHYSICAL_EVENT_CONTRACTS.md 0.2.0; PHYSICAL_MODEL_AUDIT.md 1.0.0; PHYSICAL_MODEL_REVIEW_REPORT.md 0.5.0.

Результат — интегрированный проектный Draft, а не принятое владельцем решение. PM-AUD-005 остаётся Partially Addressed: поля/owner-local структуры ещё должны быть внесены в authoritative physical inventory/dictionary, затем нужно повторить 90+ table/field/source registry reconciliation. PM-AUD-002 и PM-AUD-009 остаются partial. Overall physical audit NOT PASSED; owner acceptance не запрашивалась.

CD-OPEN-001..010 Accepted by owner 2026-12-17. TR-OPEN-001..008, EVT-OPEN-001..008, ADR-005, ADR-009, ADR-010 и LDM-OPEN-011 остаются открытыми/отложенными. SQL/DDL/migrations не создавались. Runtime, DB, concurrency, Mermaid и event delivery tests не выполнялись.

**Следующий шаг:** завершить точную 104-row/field-list/source-to-registry reconciliation; детализировать aggregate-specific state machines, provenance coverage, typed-reference allowlists и event schemas; повторно проверить PM-AUD-005 и полный physical audit.

## 24. Приёмка принципов корректирующего проектирования и материализация физической модели — 2026-12-17

Владелец явно ответил «да» на предложение принять CD-OPEN-001..010. Все десять принципов зафиксированы как Accepted в PHYSICAL_CORRECTIVE_DESIGN.md 0.2.0. Это не приёмка всей физической модели и не разрешение DDL.

Материализация:
- PHYSICAL_DATA_MODEL.md 0.7.0: добавлены 12 owner-local state_transition ledgers (по одному в каждой domain schema) и 2 Knowledge Core структуры: entity_resolution, merge_consumer_status; расширен merge_operation; определены operation/actor/time, provenance, version/snapshot overlays.
- PHYSICAL_DATA_DICTIONARY.md 0.3.0: поля, nullability, semantics and candidate constraints для переходных ledgers и merge structures.
- PHYSICAL_ER_REGISTRY.md 0.4.0: добавлены 14 candidate table entries; expected inventory 104.
- PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.5.0: добавлены dispositions для 14 structures; точная 104-row/field reconciliation ещё не подтверждена.
- PHYSICAL_ER_COVERAGE.md 0.4.0: обзорные диаграммы 22/104; 82 таблицы не отображены отдельными узлами по принятому compact-view подходу.
- PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.3.0: применены принципы same-type merge, no automatic retargeting, fail-closed eligibility; TR-OPEN-001..008 остаются.
- PHYSICAL_EVENT_CONTRACTS.md 0.3.0: отражены owner-local transitions и merge acknowledgements; EVT-OPEN-001..008 остаются.
- PHYSICAL_MODEL_AUDIT.md 1.1.0 и PHYSICAL_MODEL_REVIEW_REPORT.md 0.6.0: NOT PASSED; PM-AUD-005 Partially Addressed.

Проверка на этом checkpoint: 14/14 новых table IDs найдены в PDM, ER registry и lifecycle reconciliation addenda; по каждой из 12 схем присутствует свой state_transition ledger; две Knowledge Core merge tables присутствуют. Это проверка наличия имен, не полная 104-row/field-list equality и не DB/runtime enforcement. SQL/DDL/migrations не создавались. ADR-005/009/010 Open; LDM-OPEN-011 Deferred.

**Следующий шаг:** строгая автоматизированная сверка 104 schema.table IDs и field lists между PDM, ER registry и lifecycle matrix; затем детализировать aggregate-specific state machines и event/typed-reference crosswalk, устранить остатки PM-AUD-005 и повторить полный audit.

## 25. Точная статическая сверка 104 таблиц и field lists — 2026-12-17

Завершена автоматизированная документарная сверка:
- PDM 0.7.0: 104 уникальных schema.table IDs (87 domain + 3 ops + 14 corrective).
- ER registry 0.4.0: 104 уникальных IDs.
- Lifecycle/provenance matrix 0.5.0: 104 уникальных IDs.
- PDM ↔ ER registry: 104/104 IDs, missing=0, extra=0, duplicate=0.
- PDM ↔ lifecycle matrix: 104/104 IDs, missing=0, extra=0, duplicate=0.
- PDM ↔ ER registry field lists: 90/90 исходных записей + 14/14 corrective = 104/104 exact, mismatches=0.

Документарная сверка inventory/field lists завершена. PM-AUD-005 остаётся Partially Addressed: ещё нужны aggregate-specific state machines/allowed transitions/permissions, per-record provenance applicability, canonical resolver/merge consumer contract tests, final TR/EVT contracts, privacy/legal gate и повторный полный аудит. Общий аудит NOT PASSED; приёмка физической модели не запрашивалась. DDL запрещён.


## 2026-12-18 — Aggregate lifecycle matrix checkpoint

- Создано `docs/data-model/PHYSICAL_LIFECYCLE_STATE_MACHINES.md` 0.1.0 Draft: candidate state machines and legal transition allowlists for aggregate kinds across all 12 modules.
- Матрица фиксирует logical capability keys (не утверждённая IAM policy), guards, actor/reason/decision requirements, versioning, idempotency, terminality/reversibility, provenance, cross-module effects and future contract-test criteria.
- PDM обновлён до 0.8.0, physical dictionary до 0.4.0, lifecycle/provenance reconciliation до 0.6.0, event contracts до 0.4.0, physical audit до 1.3.0.
- PM-AUD-005 остаётся Partially Addressed; owner review, ADR-010 permissions, TR/EVT contracts, resolver/merge tests, privacy/legal gate and runtime enforcement remain open. Overall physical audit NOT PASSED.
- 12 module-local state_transition tables and 104-table inventory unchanged. No SQL/DDL/migrations or production code created.
- Следующий шаг: crosswalk aggregate/state vocabulary against full table/field contracts and workflows; review ambiguous transitions and event/typed-reference mappings; do not request physical-model acceptance until audit Passed.

## 2026-12-18 — Строгая сверка lifecycle и contract-test design

Создан `PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md` 0.1.0. Сверка подтвердила 50/50 aggregate kinds из PDM §21.1 в lifecycle matrix, 12/12 owner ledgers и неизменный inventory 104 таблиц. При этом выявлено 25 семантических/полевых/workflow findings LSM-XW-001..025.

Подготовлены 50 будущих aggregate suites CT-*-01..N и 16 cross-cutting suites CT-X-001..016. Это design criteria, не выполненные тесты. Matrix обновлена до 0.2.0; PDM 0.9.0; lifecycle reconciliation 0.7.0; event contracts 0.5.0; audit 1.4.0. PM-AUD-005 остаётся Partially Addressed, overall NOT PASSED. SQL/DDL/migrations не создавались.


## 2026-12-18 — IAM-01 accepted; IAM-02 design in progress

Владелец выбрал вариант B: iam.role и iam.permission — версионируемые configuration reference catalogs, не самостоятельные lifecycle aggregates. Решение зафиксировано в ADR-017; PDM 0.10.0, physical dictionary 0.5.0 и lifecycle crosswalk 0.2.0 обновлены. LSM-XW-001 получил disposition Addressed at design level; runtime/DB enforcement не проверялись.

IAM-02: владелец принял IAM-02-OPEN-01..05. Создан ADR-018; IAM_ACCESS_CONTROL_MODEL.md 0.2.0 и PDM 0.11.0, dictionary 0.6.0, lifecycle state machines 0.3.0, crosswalk 0.3.0, typed refs 0.4.0, event contracts 0.6.0, module contracts 1.0.2 и workflows 1.0.1 синхронизированы. LSM-XW-002 addressed at design level. Остаются IAM-02-OPEN-06, TR-OPEN-004 service-principal identity и EVT-OPEN-006 implementation boundary. Audit remains NOT PASSED; no SQL/DDL/migrations or runtime tests.


## 2026-12-18 — IAM-02 owner decisions accepted

Пользователь принял все пять IAM-02 решений: exact version pinning; scopes global/module/resource; valid_from inclusive, valid_until exclusive, NULL means no scheduled end; no implicit IAM side effect from domain workflow approval; deny-overrides-allow and all mandatory constraints. ADR-018 Accepted. LSM-XW-002 addressed at design level. Residual at that checkpoint: IAM-02-OPEN-06, TR-OPEN-004, EVT-OPEN-006. Physical audit 1.5.0 remained NOT PASSED; no DDL or tests.

## 2026-12-18 — IAM-02-OPEN-06 accepted; IAM-03 started

Пользователь принял вариант A: Superseded запрещает новые назначения, но существующие назначения точной версии продолжают действовать; Retired немедленно отключает политику, включая действующие назначения, и авторизация работает fail-closed до явной замены или отзыва. IAM-02-OPEN-06 закрыт на уровне проектного решения; IAM_ACCESS_CONTROL_MODEL.md 0.3.0, ADR-018, PDM 0.12.0, dictionary 0.7.0, lifecycle state machines 0.4.0 и crosswalk 0.4.0 синхронизированы. Создан IAM_CREDENTIAL_ROTATION_MODEL.md 0.1.0 Draft для IAM-03 с пятью предложениями владельцу. LSM-XW-003 остаётся Open до решения владельца; physical audit 1.6.0 NOT PASSED; PM-AUD-005 remains Partially Addressed. No SQL/DDL/migrations, runtime or contract tests.


## 2026-12-18 — IAM-03 owner acceptance and design reconciliation

- Пользователь явно принял все пять IAM-03 решений: (1) после внешнего provision одна локальная IAM-транзакция фиксирует отдельные old `Compromised→Revoked` и new `∅→PendingVerification` transitions с общими operation/correlation IDs; (2) PendingVerification не аутентифицирует, proof success активирует, transient failure не меняет состояние, definitive failure/expiry отзывает с reason code, retry создаёт новый aggregate; (3) воздействие ограничено точным credential ID, sibling credentials не затрагиваются; (4) при подтверждённой компрометации отзываются все активные сессии пользователя с синхронным enforcement на IAM boundary; (5) допускаются несколько Active credentials одного kind, ротация адресная.
- IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0 — Accepted design baseline. Синхронизированы PDM 0.13.0, physical dictionary 0.8.0, lifecycle state machines 0.5.0, crosswalk 0.5.0, event contracts 0.8.0, audit 1.7.0 и review report 1.1.0.
- LSM-XW-003 Addressed at design level. No new tables, columns or event types; no DDL, migrations, runtime code or tests. PM-AUD-005 remains Partially Addressed; overall physical audit NOT PASSED.
- Следующий шаг: продолжить LSM-XW-004..025, затем field/typed-reference/event reconciliation and repeat PM-AUD-005/full audit. ADR-010, TR-OPEN-004, EVT-OPEN-006 and LDM-OPEN-011 remain separate gates.


## 12. LSM-XW-004 — Knowledge Entity lifecycle owner decision (2026-12-18)

Владелец выбрал вариант C. Синхронизированы PDM 0.14.0, physical dictionary 0.9.0, lifecycle state machines 0.6.0, crosswalk 0.6.0 и corrective design 0.3.0. LSM-XW-004 Addressed at design level. Согласованы четыре entity states, Protected guards, Retired terminal semantics, atomic Active→Merged + entity_resolution, resolver output, retired_at iff Retired и operation-derived lock на время retire_operation Applying/NeedsReconciliation.

LSM-XW-006 остаётся отдельным открытым finding: точные retire/merge operation edges, mandatory consumer receipts и recovery semantics. Этап 3 In Progress; физическая модель Draft, audit NOT PASSED. DDL/SQL/migrations запрещены.


## 2026-12-18 — LSM-XW-005 accepted

Owner accepted the full entity_alias, external_identifier and duplicate_candidate state/uniqueness contract. Updated PDM 0.15.0, physical dictionary 0.10.0, lifecycle state machines 0.7.0, crosswalk 0.7.0 and corrective design 0.4.0. LSM-XW-005 addressed at design level; CT-KNOW-02..04 criteria added, not executed. No new table; speculative physical fields remain gated by field-level reconciliation. Next: LSM-XW-006 operation/receipt/recovery contracts. Physical audit remains NOT PASSED; no DDL/migrations.



## 2026-12-18 — LSM-XW-006 принят и синхронизирован

Владелец выбрал: (A) retirement использует owner-local durable receipts без отдельной receipt-таблицы; (A) Failed — терминальное состояние, восстановление возможно через NeedsReconciliation до Failed, после Failed — только отдельная compensating operation. Синхронизированы PDM 0.16.0 (§23), physical dictionary 0.11.0 (§4.9), lifecycle state machines 0.8.0 (§12), crosswalk 0.9.1 (§13 и LSM-XW-006 row), event contracts 0.9.0 (§13), corrective design 0.5.0 (§9).

Зафиксированы operation edges, mandatory consumer/reference-family receipt gate, пять dispositions, отдельный учёт ReviewRequired, authorized NotApplicableApproved, идемпотентность operation/acknowledgement, NeedsReconciliation retry, ограничения cancellation, terminal Failed и compensation. Для retire не добавлена таблица receipts; consumer остаётся владельцем receipt/effect, Knowledge Core проверяет его через owner contract. Точное физическое размещение receipt metadata оставлено на field-level reconciliation; новые поля/таблицы не утверждены.

Добавлены/расширены будущие CT-KNOW-05..07; тесты не запускались. LSM-XW-006 Addressed at design level. Этап 3 In Progress; physical audit NOT PASSED; ADR-009 Open; SQL/DDL/migrations запрещены. Следующий finding: LSM-XW-007.



## 2026-12-18 — LSM-XW-007 принят и синхронизирован

Владелец выбрал вариант A: availability_state вычисляется для конкретного контекста использования, не является глобальным флагом media_asset и не редактируется независимо. Синхронизированы PDM 0.17.0 (§24), physical dictionary 0.12.0 (§4.10), lifecycle state machines 0.9.0 (§13), crosswalk 0.10.0 (§14 и строки LSM-XW-007/CT-CONT-03/04), corrective design 0.6.0 (§10), event contracts 1.0.0 (§14).

Разделены независимые scan_status (checksum/scanner-policy bound), rights_status (versioned/evidenced scoped decision), lifecycle_state (Active/Retired) и derived availability_state по typed use_context (Available/Restricted/Pending/Unavailable). Зафиксированы fail-closed precedence, контекстные права, ревокация, изменение checksum, storage failure, reference-specific activation/serving и cache invalidation. Quarantine не является lifecycle-состоянием; rejected/revoked не являются состояниями media_asset.

Новые таблицы/колонки/context registry schema не утверждены. Точное физическое отображение evidence/version/context и scan assessment остаётся на field-level reconciliation. CT-CONT-03/04 — будущие тесты, не запускались. LSM-XW-007 Addressed at design level; этап 3 In Progress; physical audit NOT PASSED; ADR-009 Open; SQL/DDL/migrations запрещены. Следующий finding: LSM-XW-008.

## 19. P-01 accepted — 2026-12-18

Owner accepted all eleven P-01 decisions, option A throughout. Contracts synchronized: PDM 0.18.0 §25; dictionary 0.13.0 §4.11; lifecycle 0.10.0 §14; crosswalk 0.11.0 §15; corrective design 0.7.0 §11; event contracts 1.1.0 §15; audit 1.8.0; review report 1.2.0. LSM-XW-008..010 Addressed at design level. CT-CONT-05..08, CT-SCI-01..05, CT-GRAPH-01..04 specified, not executed. Inventory remains 104 candidate tables; no new tables/columns. Snapshot/lineage, scientific association/assessment and taxonomy version field mapping open. PM-AUD-005 Partially Addressed; overall audit NOT PASSED. ADR-005/009 Open; TR-OPEN-004, EVT-OPEN-006, ADR-010 and LDM-OPEN-011 remain open/deferred. No DDL/SQL/migrations or runtime tests. Stage 3 In Progress; separate physical-model acceptance required after Passed audit.

## 19. P-01 accepted — 2026-12-18

Owner accepted all eleven P-01 decisions, option A throughout. Contracts synchronized: PDM 0.18.0 §25; dictionary 0.13.0 §4.11; lifecycle 0.10.0 §14; crosswalk 0.11.0 §15; corrective design 0.7.0 §11; event contracts 1.1.0 §15; audit 1.8.0; review report 1.2.0. LSM-XW-008..010 Addressed at design level. CT-CONT-05..08, CT-SCI-01..05, CT-GRAPH-01..04 specified, not executed. Inventory remains 104 candidate tables; no new tables/columns. Snapshot/lineage, scientific association/assessment and taxonomy version field mapping remains open. PM-AUD-005 Partially Addressed; overall audit NOT PASSED. ADR-005/009 Open; TR-OPEN-004, EVT-OPEN-006, ADR-010 and LDM-OPEN-011 remain open/deferred. No DDL/SQL/migrations or runtime tests. Stage 3 In Progress; separate physical-model acceptance required after Passed audit.



## 20. P-02 accepted — 2026-12-18

Owner accepted all eleven P-02 decisions, option A throughout. LSM-XW-011..013 are Addressed at design level. Editorial contracts synchronized in PDM 0.18.1 §26; physical dictionary 0.13.1 §4.12; lifecycle state machines 0.10.1 §16; crosswalk 0.11.1 §16; corrective design 0.7.1 §12; event contracts 1.1.1 §16; WORKFLOWS 1.0.2 §1.6; MODULE_CONTRACTS 1.0.3. Future CT-EDIT-05..09 specified, not executed.

Accepted semantics: canonical submission codes; ChangesRequested return from triage/review; same submission identity with a new review cycle and exact frozen snapshot on resubmission; immutable Uphold/ReopenReview/Remand appeal outcomes; one publication_schedule aggregate per attempt with retries as new identities; explicit republish with a new publication event/snapshot; emergency unpublish with durable audit and mandatory post-review. No new tables/columns approved; appeal outcome, cycle/snapshot, attempt lineage and post-review physical mapping remain open.

ADR-010, EVT-OPEN-006, review-model policy, TR-OPEN-002 and LDM-OPEN-011 remain open/deferred. PM-AUD-005 Partially Addressed; physical audit NOT PASSED; Stage 3 In Progress; ADR-009 Open; no DDL/SQL/migrations or runtime tests. Next package: P-03 Import (LSM-XW-014).



## 21. P-03 decision checkpoint — 2026-12-18

P03-01 accepted: retry resumes the same import_job_id and operation_id from the last confirmed checkpoint. Completed owner operations are not replayed; only unconfirmed idempotent commands may be retried. Partial application remains NeedsReconciliation pending receipt reconciliation. This is one accepted decision only; P03-02..05 remain pending. LSM-XW-014 is still Open; no final P-03 contract synchronization or finding closure yet. No DDL/SQL/migrations/tests. Stage 3 In Progress; physical audit NOT PASSED.

## 22. P-03 Import package accepted and synchronized — 2026-12-18

Owner accepted P03-01..05, option A throughout. The agreed contract preserves the same import_job_id/operation_id on retry, resumes from the last confirmed checkpoint, never replays completed owner operations, and retries only unconfirmed commands with the same idempotency key. Cancel/reject is permitted only before Applying; after that boundary a stop request halts new dispatch and requires reconciliation of in-flight outcomes. Each owner persists durable receipts locally; Import stores only reconciliation summaries and performs no cross-module writes. ReconciliationRequired is resolved only with matching owner evidence; confirmed no-effect permits same-key retry; unknown outcomes remain unresolved. Reported requires all records/commands finally accounted for, no open reconciliation/conflicts, exact fingerprint/preview binding and a complete immutable report.

Design documents updated: PDM 0.18.2; dictionary 0.13.2; lifecycle state machines 0.10.2; crosswalk/test matrix 0.11.3; corrective design 0.7.2; event contracts 1.1.2; WORKFLOWS 1.0.3; MODULE_CONTRACTS 1.0.4; audit 1.8.2; review report 1.2.2. Future CT-ING-01..06 specified, not executed. LSM-XW-014 addressed at design level only.

No new tables/columns, receipt registry, cross-module FK or event schema approved. Receipt field mapping and owner runtime implementation remain open. PM-AUD-005 Partially Addressed; physical audit NOT PASSED; Stage 3 In Progress; ADR-005/009 and privacy/legal gates remain open. No SQL/DDL/migrations/runtime tests. Physical model has not been accepted.

## 23. P-04 — owner decisions and design synchronization (2026-12-18)

Owner accepted all five recommended P-04 decisions A: Search retry resumes only unconfirmed work and config rollback creates a new immutable version; Learning path version controls step availability without automatic step-state cascade and preserves progress history; AI job edges are enumerated and provider/tool outcomes are independently reconciled; Public rebuilds create new attempts, stale projections never serve and route terminality/reactivation is guarded; Administration requires durable domain-owner receipts, same-key safe retry and append-only audit.

Synchronized design documents: PDM 0.18.3; dictionary 0.13.3; lifecycle state machines 0.10.3; crosswalk/test matrix 0.11.4; event contracts 1.1.3; corrective design 0.7.3; WORKFLOWS 1.0.4; MODULE_CONTRACTS 1.0.5; audit 1.8.3; review report 1.2.3. LSM-XW-015..019 addressed at design level only. Future CT criteria specified, not executed.

No new tables/columns, event schemas, receipt registries or cross-module writes approved. Physical field mapping and runtime evidence remain open. PM-AUD-005 Partially Addressed; overall physical audit NOT PASSED; Stage 3 In Progress; ADR-005/009 and privacy/legal gates remain open. No SQL/DDL/migrations/runtime tests. Physical model not accepted. Next: P-05 (LSM-XW-020..025), then P-06 final field/registry/test reconciliation and repeat audit.

## 24. P-05 — owner decisions and design synchronization (2026-12-18)

Owner accepted all six recommended P-05 decisions A. LSM-XW-020..025 are addressed at design level: (020) deterministic per-transition Required/Optional/NotApplicable field applicability; (021) server-side owner-boundary deny-by-default/deny-overrides-allow authorization, SoD/COI and bounded emergency access; (022) field-specific typed-reference allowlists/resolvers with fail-closed behavior; (023) explicit opt-in transition/event/producer/consumer edges; (024) owner-controlled monotonic aggregate versions, immutable fact revisions and projection source watermarks; (025) privacy minimization without inventing retention/erasure/legal-hold rules.

Synchronized: PDM 0.18.4; dictionary 0.13.4; lifecycle state machines 0.10.4; lifecycle crosswalk/test matrix 0.11.5; typed reference registry 0.4.1; provenance reconciliation 0.7.1; event contracts 1.1.4; IAM access model 0.3.1; WORKFLOWS 1.0.5; MODULE_CONTRACTS 1.0.6; audit 1.8.4; review report 1.2.4. Future CT-XC-01..06 criteria specified, not executed.

Independent gates remain open: ADR-010, TR-OPEN-001..008, EVT-OPEN-001..008 and LDM-OPEN-011. Exact per-aggregate field mapping and runtime/DB evidence remain for P-06/audit. PM-AUD-005 Partially Addressed; PM-AUD-002/009 remain partial/open as applicable; overall physical audit NOT PASSED; Stage 3 In Progress. No new tables/columns/event schemas, SQL/DDL/migrations or runtime tests. Physical model not accepted. Next: P-06 final registry/field/test reconciliation and repeat audit.

## 25. P-06 — финальная статическая сверка, 2026-12-18

- Проверены 90/90 base table IDs и 14/14 corrective structure IDs: всего 104/104 без missing/extra/duplicate. 14 corrective field lists exact; семь stale base key/reference summaries синхронизированы в ER Registry 0.4.1.
- Entity Catalog ↔ physical dictionary: 101/101 IDs.
- PDM owner allowlists ↔ lifecycle state machines ↔ crosswalk ↔ aggregate test suites: 50/50 aggregate kinds.
- Lifecycle matrix: 296 transition edges, 50 aggregate kinds; пять code-normalization ambiguities выявлены и оставлены на owner decision.
- Typed-reference registry: 31 candidate fields, точно соответствуют TR-001..031; TR-OPEN-001..008 остаются открытыми.
- Event inventory: 31 candidate events, 141 candidate producer/consumer assignments; EVT-OPEN-001..008 остаются открытыми. Outbox insertion is conditional on an explicitly approved event edge.
- Future tests: 79 unique CT identifiers (50 aggregate + 29 cross-cutting/extension), all criteria-only and not executed.
- Физический аудит 1.8.5 остаётся NOT PASSED; этап 3 In Progress; физическая модель не принята. SQL/DDL/migrations и runtime tests не создавались.

## P-06 owner decisions and repeat audit — 2026-12-18

- Owner accepted all 13 recommended decisions A: five transition-code normalizations and eight typed-reference policies.
- Normalized lifecycle registry: 306 stable codes across 50 aggregate kinds; per-transition applicability profiles complete 306/306 for eight envelope dimensions.
- TR-OPEN-001..008 owner decisions resolved at design level; 31 field-specific typed-reference rows unchanged. Resolver implementation and tests remain open.
- Event inventory remains 31 candidate names / 141 candidate consumer assignments; EVT-OPEN-001..008 remain open; event applicability is NotApplicable for all current codes pending explicit edge approval.
- Repeat audit: NOT PASSED. PM-AUD-001/002/003/005/008/009/012 Partially Addressed; PM-AUD-010 Deferred; PM-AUD-011 Open; PM-AUD-004/006/007 Addressed at documentary level.
- Stage 3 remains In Progress. ADR-005/009/010, ADR-011 workload baseline, LDM-OPEN-011, Mermaid/DB/runtime/test evidence remain open. No SQL/DDL/migrations or physical-model acceptance.

## P-06 cross-document cleanup checkpoint — 2026-12-18

- Устранены противоречия после owner acceptance TR-OPEN-001..008: обновлены Typed Reference Registry 0.4.5, Enforcement Design 0.1.3, ER Registry 0.4.2, Lifecycle State Machines 0.10.8, Crosswalk 0.11.10, IAM Access Control Model 0.3.2, Physical Audit 1.8.7; PDM 0.18.8.
- Все восемь TR решений закрыты как owner decisions на design-level. 31 owner resolver implementation, authorization/visibility checks и executable tests остаются открытыми; PM-AUD-002 Partially Addressed.
- LSM-XW-022 и crosswalk summary скорректированы; service_principal исключён из активных grant subjects до IAM-owned registry.
- Сохраняются независимые gates: ADR-005, ADR-009, ADR-010, ADR-011/workload, EVT-OPEN-001..008, LDM-OPEN-011, resolver/runtime, Mermaid и DB relationship evidence.
- Stage 3 In Progress; audit NOT PASSED. No SQL/DDL/migrations or physical-model acceptance.

## ADR-005 evidence preparation — 2026-12-18

- Создан `docs/architecture/ADR/ADR-005-CANONICAL-CONTENT-REPRESENTATION.md` 0.1.0: сравнение Markdown, JSON block tree и hybrid envelope; acceptance criteria и round-trip evidence plan.
- ADR-005 остаётся OPEN: owner decision не принят, serializers и round-trip tests не реализованы/не запускались. Требуется подтвердить область действия ARTICLE_CONTENT_POLICY.md (весь платформенный контент или только проектные статьи).
- PDM 0.18.9 ссылается на proposal; payload physical type remains unresolved. PM-AUD-011 Open. Этап 3 In Progress; audit NOT PASSED; no DDL/SQL/migrations.


## ADR-005 scope decision — 2026-12-18 (latest)

- Владелец утвердил Option D: правило отдельного Markdown-файла действует для каждой статьи, принятой в канонический редакционный корпус AZH, независимо от происхождения.
- Исключены необработанные внешние исходники, произвольные сообщения/комментарии/обсуждения, технические записи, метаданные и структурированные данные. Нативный не-Markdown оригинал сохраняется и не заменяется конвертацией.
- Не выбран вариант канонического представления A/B/C. ADR-005 остаётся Open; PM-AUD-011 Open до serializer/round-trip/safe-rendering/deterministic/migration evidence.
- Следующий evidence gate: подготовить fixture manifest и test protocol для AZH-authored/imported/external editorial articles, non-Markdown source originals и non-article content; затем выполнить изолированное сравнение A/B/C. Результаты тестов пока отсутствуют.
- Физический аудит остаётся NOT PASSED; этап 3 In Progress. ADR-009/010/011, EVT-OPEN-001..008, LDM-OPEN-011 и DB/runtime/Mermaid/workload gates независимы. SQL/DDL/migrations запрещены до Passed audit и отдельной явной приёмки физической модели.

- Создан `docs/data-model/ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.1.0: F-01..F-06, семантические критерии и 10 assertions для A/B/C. F-01 — найденная статья прототипа, её provenance/разрешение требуют подтверждения; F-02..F-06 — синтетические фикстуры, ещё не созданы. Это test design, не результат тестирования.
- Корневой `ARTICLE_CONTENT_POLICY.md` определён как нормативный; копия в `prototype/v0.6.1/` — исторический снимок прототипа.

- Синтетические F-02..F-06 созданы в `docs/data-model/fixtures/adr005/` и прочитаны обратно из GitLab; F-05 прошла JSON parse. F-04 содержит Markdown editorial source и отдельный native HTML original. F-01 ожидает подтверждения provenance/разрешения. Это проверка артефактов, не serializer/round-trip tests.


## 2026-12-18 — P-07 approved and evidence execution started

Владелец утвердил P-07 как единый пакет закрытия независимых evidence gates. Создан и прочитан обратно docs/data-model/P07_EVIDENCE_GATE_REGISTER.md 0.2.0. ADR-009/010/011 подтверждены как нормативные разделы docs/architecture/ADR/README.md; отдельных файлов нет и не требуется. ADR-009 остаётся Open; ADR-010 accepted principles with exact matrix/provider Open; ADR-011 evaluation policy accepted with engine Open. Подтверждены EVT-OPEN-001..008 Open, LDM-OPEN-011 Deferred, Stage 3 In Progress и физический аудит NOT PASSED.

ADR-005: выполнен ограниченный isolated prototype run 001 на одной синтетической semantic-модели. B JSON tree и C hybrid прошли round-trip этой модели; текущий A Markdown prototype потерял Markdown link syntax и nested paragraph. F-02..F-06 отдельно прошли ограниченные syntax/boundary checks; это не полная corpus-wide сериализация. F-01 не использовалась — provenance/permission не подтверждены. Результаты: docs/data-model/ADR-005_COMPARISON_RUN_001.md; ADR-005 остаётся Open, PM-AUD-011 Open.

Readiness: Python 3.13.5, Node.js 22.16.0, PyYAML 6.0.3, Mistune 3.2.1, Bleach 4.1.0, pytest 9.0.2 доступны; docker, psql и Mermaid CLI не обнаружены. DB constraints, Mermaid rendering, workload/ACL benchmarks, full authorization matrix and event transport tests не запускались. Обнаруженный version/source-reference drift устранён на уровне актуальных заголовков/checked-artifact list и read-back подтверждён; исторические записи сохраняют свои даты и версии. Полная семантическая сверка остаётся открытой.

Ни один gate не закрыт; P-07.1 inventory и P-07.2 readiness частично выполнены; P-07.3 начат по ADR-005. Stage 3 In Progress; audit NOT PASSED; отдельная приёмка физической модели не подготовлена. SQL/DDL/migrations не создавались и остаются запрещены до Passed audit + отдельной явной приёмки.

P-07.1 cross-document reconciliation: ADR registry updated to 1.2.1 (ADR-018 IAM-02-OPEN-06 stale status corrected); IAM_ACCESS_CONTROL_MODEL updated to 0.3.3 to align its IAM-03 section with accepted IAM-03-OPEN-01..05 in IAM_CREDENTIAL_ROTATION_MODEL 0.2.0. Current physical source-reference headers were reconciled across PDM, dictionary, corrective design, ER registry, lifecycle/provenance, typed refs, events, enforcement, integrity, FK reconciliation, traceability and ER views; read-back of all 14 relevant artifact headers and audit source list passed. This is documentary synchronization only, not runtime verification.

P-07 latest checkpoint: P07_EVIDENCE_GATE_REGISTER 0.4.1; ADR README 1.2.1; ADR-005 0.3.0; fixture manifest 0.3.0; comparison run 0.2.0; IAM access model 0.3.3; physical audit 1.9.3; review report 1.2.9. Added database/search evidence, IAM capability inventory and privacy data inventory. Header source-reference alignment subtask is read-back verified; semantic audit, DB/renderer/workload/auth/event tests and legal review remain open. Stage 3 In Progress; no gate closures or physical-model acceptance.

## P-07.3 execution checkpoint — 2026-12-18

- ADR-005: reproducible harness committed under docs/data-model/adr005-harness; dependencies pinned; canonical synthetic fixtures F-02..F-06 read from docs/data-model/fixtures/adr005.
- Corpus run 002: 15/15 A/B/C fixture round-trips Pass; 51 assertions; 0 failures. F-03 includes a nested paragraph edge case. F-04 native HTML original and F-06 quarantined HTML are preserved.
- Candidate A defect corrected in the prototype by preserving exact Markdown source body with constrained YAML metadata; this does not select Option A as canonical format.
- PM-AUD-011 Partially Addressed; ADR-005 remains Open pending F-01 provenance/permission and broader grammar, fuzz/security, migration/backward-compatibility and editorial ergonomics evidence.
- SQLite 3.46.1 in-memory synthetic probe: 8/8 engine behavior checks Pass. This is not AZH full-schema validation and does not select SQLite. ADR-009/P07-G07 remain Open.
- Gate closures: none. Authorization matrix/resolver, full DB constraints, PostgreSQL comparison, event gates, workload/ACL, Mermaid and privacy/legal evidence remain outstanding.
- Physical audit 1.9.4 remains NOT PASSED; Stage 3 In Progress; physical acceptance not prepared. No production SQL/DDL/migrations.


## P-07.3 parallel workstreams checkpoint — 2026-12-18

- ADR-005: F-02..F-06 × A/B/C run 002 = 15/15 round-trips Pass, 51 assertions, 0 failures. Harness, pinned requirements, README and machine results committed. PM-AUD-011 Partially Addressed; ADR-005 Open.
- ADR-009/P07-G07: SQLite 3.46.1 isolated in-memory probe = 8/8 selected engine behavior checks Pass. No full AZH DB validation or PostgreSQL comparison; ADR-009 Open.
- ADR-010/P07-G03: pure-function probe of accepted IAM-02 invariants = 23/23 Pass. No complete permissions matrix/runtime authorization boundary; ADR-010 Open.
- EVT/P07-G05: documentary reconciliation created. 31 event names/141 producer-consumer assignments remain candidates; 306 lifecycle event applicability values remain NotApplicable; EVT-OPEN-001..008 Open.
- ADR-011/P07-G04: workload/ACL benchmark protocol created; no benchmark, dataset baseline or numeric target executed/selected.
- LDM-OPEN-011 remains Deferred; no legal review or policy closure.
- P07_EVIDENCE_GATE_REGISTER 0.4.6; PHYSICAL_MODEL_AUDIT 1.9.9 NOT PASSED; PHYSICAL_MODEL_REVIEW_REPORT 1.2.14 NOT PASSED. No gate closed; Stage 3 In Progress; physical acceptance not prepared; no SQL/DDL/migrations.


## 26. Параллельный редакционный поток — HLA Author Visual Library 1.0 (2026-12-18)

- Создана ветка `docs/author-visual-library-1.0`.
- Подготовлены `docs/content/AUTHOR_VISUAL_LIBRARY_1.0.md` и `prototype/v0.6.1/content/authors/author-images.json` (10 записей; JSON read-back/parse Pass).
- В прототипе подтверждены авторские данные в `src/data/content.js` и существующий author popover в `src/ui/author-popover.js`; portrait slot пока показывает инициалы.
- Библиотека находится в Draft/research baseline: ни один портрет не утверждён как primary; бинарные изображения не добавлены. Четыре перспективных кандидата (Kant, Darwin, Elias, Geertz), остальные имеют явные ограничения по правам, происхождению, разрешению или отсутствию источника.
- Этот поток не меняет статус основного этапа: Stage 3 In Progress; production implementation не началась. UI integration, физическая схема, SQL/DDL и миграции не выполнялись.
- Следующий шаг: закрыть provenance/licensing gates и собрать оригиналы изображений; только затем готовить отдельное изменение UI и проверки.


## 27. HLA Author Visual Library — Asset Acquisition & Verification checkpoint (2026-12-18)

- На ветке `docs/author-visual-library-1.0` обновлены стандарт и манифест до research draft 1.0.0-draft.3.
- Для большинства кандидатов уточнены прямые URL оригиналов и источники; Vygotsky получил более качественный кандидат 1923 года (1,581×2,137), Boas связан с Canadian Museum of History item 79-796, Rubinstein найден в записи АРАН, Leontiev — TASS/Net-Film EUR 23.
- Rights disposition: Kant/Darwin — Commons PD/PDM кандидаты; Elias — CC0; Geertz — CC BY 4.0; Scheler — EU-only PD, блок для US-facing use; Cassirer — CARP rights basis unresolved; Boas/Vygotsky — provenance/territorial review; Leontiev — purchase approval required; Rubinstein — permission required.
- В манифесте для всех десяти записей явно установлены `downloaded=false`, `sha256=null`, `is_primary=false`. Ни один оригинал не считается приобретённым.
- Попытка скачивания из workspace не удалась: outbound network/DNS недоступен. Бинарные файлы, derivatives и SHA-256 не созданы. Не изменены UI, физическая модель, SQL/DDL и миграции. Основной Stage 3 остаётся In Progress.


## 28. HLA Author Visual Library — implementation increment 1 (2026-12-18)

- Owner approved the complete scope for acquisition, rights clearance, alternatives, original-file intake, reproducible processing, metadata, validation, integration readiness and acceptance.
- Branch `docs/author-visual-library-1.0` / Draft MR !1: added acquisition plan, rights clearance plan, permission request templates, asset pipeline specification, manifest schema, integration contract, acceptance criteria, pipeline README, Python processing/verification script, pinned Pillow dependency, unit tests and MR CI validation job.
- CI was configured but not yet executed/verified at this checkpoint. No test pass is claimed.
- All ten image records remain research candidates; no originals or derivatives were downloaded, and local SHA-256 values remain absent. No permission requests were sent and no paid licence was purchased.
- Fail-closed processing requires explicit rights clearance, verified acquisition, derivative permission, processing permission and evidence reference.
- No UI/design integration, canonical/physical model changes, SQL/DDL/migrations or main-branch changes. Stage 3 remains In Progress.
- Next: execute CI and fix any failures; send rights requests through an authorised communication channel; resolve alternatives and permissions; acquire original bytes in a permitted network environment; calculate hashes and produce derivatives; complete technical/visual/legal acceptance before a separate UI integration decision.


- GitLab CI pipeline creation was attempted and rejected with HTTP 400: identity verification is required to run CI jobs. Job configuration exists, but no CI tests have executed. Owner action: complete GitLab identity verification, then rerun pipeline for `docs/author-visual-library-1.0`.
- Created execution tracker GitLab Work item #1: https://gitlab.com/pavel-shubin/human-life-architecture/-/work_items/1 (12 checklist items; no paid purchase or UI/model change authorised).


- Added official contact routing and source-policy findings to rights documentation (ARAN, Canadian Museum of History, IAS Archives Center, World Phenomenology Institute, Net-Film, UCL Special Collections). These findings are not rights grants. UCL's published guidance requires written permission for reuse of Special Collections images, so Darwin's UCL source record remains a direct verification gate; IAS states archive custody does not automatically convey third-party copyright; Canadian Museum guidance distinguishes museum-owned and third-party content.
- Enhanced image processing to embed a clean EXIF attribution/rights block (credit, creator where known, licence and source URL) without copying device/location metadata; test coverage added. CI execution remains blocked until GitLab identity verification is completed. No emails sent, no image binaries acquired, no paid licence purchased.


## 29. HLA Author Visual Library — alternative research and acquisition tooling

- Manifest advanced to `1.0.0-draft.4`: 13 candidate assets across 10 authors. Added Scheler AKG11334 (paid licence quote), Boas 1908 *Popular Science Monthly* portrait (US-PD-only assertion), and Cassirer DLA Marbach portrait by Minya Diez-Dührkoop (written publication permission required). `Boas1881.jpg` was visually inspected and rejected as a dissertation title page.
- Added alternative-source research record and official contact routing for AKG/DLA as well as prior archives.
- Added gated HTTPS `acquire` CLI command with explicit owner-approved acquisition status and `--confirm-download`, HTTPS-only redirects, size/type/dimension/source-checksum checks, SHA-256 and acquisition receipt.
- Manifest validation now includes JSON Schema validation; test coverage includes fail-closed acquisition, rights metadata and preservation of originals.
- Existing default-branch Pages deployment preserved; new asset validation job added as a separate CI stage. GitLab blocked pipeline creation because account identity verification is required; no tests executed.
- All 13 candidate assets remain unacquired, no permission requests sent, no paid licences purchased, no primary portraits approved. No UI, canonical/physical model, SQL/DDL/migrations, or main-branch changes. Stage 3 remains In Progress.


## 30. HLA Author Visual Library — free-reuse-only policy (2026-12-19)

- Owner approved a strict policy: only authentic images reusable by any third party without individual permission, approval, correspondence, or payment.
- Accepted: CC0 1.0; standard CC licenses that permit commercial use and derivatives (e.g. CC BY 4.0 / CC BY-SA 4.0); clearly established worldwide Public Domain/PDM. Excluded: NC/ND, research-only/educational-only restrictions, paid licenses, permission-required archives, ambiguous rights, and territory-limited PD claims.
- Permission-request campaign and paid licensing removed from scope. Authors without a qualifying image retain the initials/no-image fallback; no weakening the policy to reach ten portraits.
- Added `docs/content/AUTHOR_VISUAL_LIBRARY_1.0_FREE_REUSE_POLICY.md` and recorded preliminary candidate dispositions.
- No original binaries acquired, no local SHA-256 hashes, no primary portraits approved. No UI/design, canonical/physical model, SQL/DDL/migrations, or main-branch changes. Draft MR remains open; network-enabled asset acquisition and validation remain pending.


## 31. HLA Author Visual Library — free-reuse source research (2026-12-19)

- Manifest `1.0.0-draft.5`: 15 candidate records / ten authors. Added Kant CC0 1.0 Rijksmuseum engraving and Scheler CC BY 4.0 Rudolf Großmann 1925 drawing.
- Rights-cleared candidates for controlled intake: Kant, Darwin (PD/PDM), Scheler, Elias (CC0), and Geertz (CC BY 4.0). Geertz's direct binary endpoint remains unresolved.
- Boas, Vygotsky, Cassirer, Leontiev and Rubinstein have no accepted image in the current pass; territorial-only, unclear, permission-dependent and paid sources excluded. Preserve initials fallback.
- Added source research report and revised acquisition plan/README; test manifest count updated to 15.
- External image binary download failed in this execution environment. No original binaries, local SHA-256 hashes, derivatives, or primary-approved assets. Acquisition/processing/visual validation/final acceptance remain pending network-enabled execution.
- No UI/design, canonical/physical model, SQL/DDL/migrations, or main-branch changes. Draft MR remains open.


## 32. Author Visual Library intake tooling hardening (2026-12-19)

- Fixed missing `jsonschema` imports in manifest validation and added explicit dependency failure handling.
- Added atomic manifest persistence after acquisition and processing; local SHA-256, original path, acquisition state, derivative paths/hashes and processing state are recorded automatically.
- Corrected newline handling in manifest/receipt JSON and added a persistence test; manifest test expects 15 candidate records.
- CI execution remains blocked by GitLab identity verification (HTTP 400); no tests executed. External binary downloads remain unavailable in this runtime; no assets acquired or processed.


## 33. HLA Author Visual Library — network intake runner (2026-12-19)

- Added `scripts/run_author_visual_library_intake.sh` and documented its network-enabled execution for Kant, Darwin, Scheler and Elias. Geertz remains rights-cleared but excluded from the runner until a direct IAS binary URL is resolved.
- Runner invokes validation, gated acquisition, local SHA-256 receipt, derivative generation, manifest persistence and final validation. Assets remain pending human visual review.
- Runner not executed in current environment; no binaries, local hashes or derivatives exist. CI remains blocked by GitLab identity verification; no tests executed.
