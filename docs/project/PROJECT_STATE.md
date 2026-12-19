# HLA — текущее состояние проекта

**Версия документа:** 1.1.84  
**Дата актуализации:** 2026-12-19  
**Репозиторий:** shubinlabs/human-life-architecture  
**Ветка:** main

## 1. Статус

| Параметр | Состояние |
|---|---|
| Проект | Архитектура человеческой жизни (HLA) |
| Этап 1 — аудит проекта | Accepted 2026-12-17; findings прототипа сохранены |
| Этап 2 — архитектурная спецификация | Accepted 2026-12-17; явная приёмка владельца получена |
| Этап 3 — модель данных | In Progress; logical model 0.3.0 Accepted; physical model 0.18.9 Draft (PostgreSQL candidate only); dictionary 0.13.7; lifecycle state machines 0.10.8 (50 aggregate kinds/306 normalized transition codes); crosswalk 0.11.10; P-01..P-06 owner decisions accepted at design level; physical audit 1.11.7 NOT PASSED; review report 1.2.31 NOT PASSED; P-07.5 unified execution package 0.1.8 active; P-07 evidence register 0.6.8 — six coordinated workstreams; independent gates remain open |
| Этапы 4–16 | Planned |
| Целевая production-система | Не реализована; программирование не начиналось |
| GitHub | shubinlabs/human-life-architecture; main; документы обновляются с read-back |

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

Этап 1 findings HLA-DEF-001..009 и HLA-SCOPE-001..003 остаются в DEFECT_REGISTER.md. Архитектурное проектирование не исправляет дефекты исходного прототипа.

## 6. Следующие действия — этап 3 «Модель данных»

**Текущий пакет:** P-07.5 Unified Evidence Closure & Physical Model Re-Audit — Active; package 0.1.8; evidence register 0.6.5; checkpoint 003 recorded; consolidated owner decision batch P07_OWNER_DECISION_BATCH.md 0.1.1 prepared, not approved. Все шесть потоков координируются в одном пакете; независимые evidence gates и owner decisions сохраняются.

Последние подтверждённые результаты:
- **WS-1 ADR-005:** corpus run 002 — 15/15 A/B/C synthetic round-trips / 51 assertions; parser/security — 29/29; component probe — 420/420; serializer-linked renderer/sanitizer probe — 87/87; Package 1 property/migration run 002 — 962/962 assertions (128 generated F-02-derived A/B/C models; 64 illustrative migration/import/export/rollback cases). Это ограниченные synthetic проверки, не fuzz suite и не XSS certification. F-01 excluded; format A/B/C not selected; ADR-005 0.4.2 Open.
- **WS-2 typed references:** 8/31 fields executed through generic owner-adapter test doubles, 100/100 Pass; resolver policy boundary 88/88; 23 fields remain blocked; production owner resolvers unverified.
- **WS-3 IAM:** baseline 23/23 + supplementary boundary 12/12 = 35/35 pure-function checks Pass after correction of test-double fail-open behavior. ADR-010 full matrix and runtime enforcement remain open.
- **WS-4 events:** consolidated owner decision batch prepared for 31 candidate event families / 141 candidate producer-consumer assignments; EVT-OPEN-001..008 remain Open; no schemas/edges approved.
- **WS-5 workload/ACL:** parameterized synthetic corpus correctness smoke 19/19 Pass. No workload baseline, performance benchmark, EXPLAIN or SLO.
- **WS-6 DB/ER:** SQLite synthetic probes 8/8 + 6/6; PostgreSQL/container runtime/drivers unavailable. Mermaid rendering passed 9/9; PostgreSQL full-model validation and cross-engine comparison remain blocked.
- **LDM-OPEN-011:** Deferred; no qualified legal review or owner-approved privacy/retention/erasure policy.

**Аудит:** PHYSICAL_MODEL_AUDIT.md 1.11.7 — NOT PASSED; PHYSICAL_MODEL_REVIEW_REPORT.md 1.2.31 — NOT PASSED. PM-AUD-002 remains Partially Addressed; PM-AUD-008 remains Partially Addressed; PM-AUD-009 remains Partially Addressed; PM-AUD-010 Deferred; PM-AUD-011 Partially Addressed; PM-AUD-012 Passed at bounded documentary/render scope only. No gate closed. Stage 3 In Progress; physical model Draft and not accepted. SQL/DDL/migrations prohibited until Passed audit and separate explicit owner acceptance.

**Ближайшая работа:** complete baseline synchronization and readiness for parallel evidence packages; continue independent blocked workstreams, then perform integrated PM-AUD-001..012 re-audit only after current executable evidence is reconciled and blockers are dispositioned. Current evidence delta is recorded in P07_5_EXECUTION_CHECKPOINT_003.md. Do not infer new tables/columns, content format, engine, permissions, event schemas/edges, workload targets or legal policy.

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

Backlog: HLA-DM-019 In Progress; HLA-DM-020 Done at mapping level; HLA-DM-021/022 In Progress; HLA-DM-023 Open; HLA-DM-024 Blocked. Этап 3 остаётся In Progress. SQL/DDL/миграции не создавались. PostgreSQL ADR-009 и content format ADR-005 остаются Open; LDM-OPEN-011 privacy/legal gate не снят.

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

- Владелец утвердил Option D: правило отдельного Markdown-файла действует для каждой статьи, принятой в канонический редакционный корпус HLA, независимо от происхождения.
- Исключены необработанные внешние исходники, произвольные сообщения/комментарии/обсуждения, технические записи, метаданные и структурированные данные. Нативный не-Markdown оригинал сохраняется и не заменяется конвертацией.
- Не выбран вариант канонического представления A/B/C. ADR-005 остаётся Open; PM-AUD-011 Open до serializer/round-trip/safe-rendering/deterministic/migration evidence.
- Следующий evidence gate: подготовить fixture manifest и test protocol для HLA-authored/imported/external editorial articles, non-Markdown source originals и non-article content; затем выполнить изолированное сравнение A/B/C. Результаты тестов пока отсутствуют.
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
- SQLite 3.46.1 in-memory synthetic probe: 8/8 engine behavior checks Pass. This is not HLA full-schema validation and does not select SQLite. ADR-009/P07-G07 remain Open.
- Gate closures: none. Authorization matrix/resolver, full DB constraints, PostgreSQL comparison, event gates, workload/ACL, Mermaid and privacy/legal evidence remain outstanding.
- Physical audit 1.9.4 remains NOT PASSED; Stage 3 In Progress; physical acceptance not prepared. No production SQL/DDL/migrations.


## P-07.3 parallel workstreams checkpoint — 2026-12-18

- ADR-005: F-02..F-06 × A/B/C run 002 = 15/15 round-trips Pass, 51 assertions, 0 failures. Harness, pinned requirements, README and machine results committed. PM-AUD-011 Partially Addressed; ADR-005 Open.
- ADR-009/P07-G07: SQLite 3.46.1 isolated in-memory probe = 8/8 selected engine behavior checks Pass. No full HLA DB validation or PostgreSQL comparison; ADR-009 Open.
- ADR-010/P07-G03: pure-function probe of accepted IAM-02 invariants = 23/23 Pass. No complete permissions matrix/runtime authorization boundary; ADR-010 Open.
- EVT/P07-G05: documentary reconciliation created. 31 event names/141 producer-consumer assignments remain candidates; 306 lifecycle event applicability values remain NotApplicable; EVT-OPEN-001..008 Open.
- ADR-011/P07-G04: workload/ACL benchmark protocol created; no benchmark, dataset baseline or numeric target executed/selected.
- LDM-OPEN-011 remains Deferred; no legal review or policy closure.
- P07_EVIDENCE_GATE_REGISTER 0.4.7; PHYSICAL_MODEL_AUDIT 1.10.0 NOT PASSED; PHYSICAL_MODEL_REVIEW_REPORT 1.2.15 NOT PASSED. No gate closed; Stage 3 In Progress; physical acceptance not prepared; no SQL/DDL/migrations.


## P-07.3 / P-07.4 checkpoint — 2026-12-18

P-07.3 дополнен SQLite extended probe: Python 3.13.5 / SQLite 3.46.1, 6/6 synthetic checks Pass (hierarchy cycle guard, deferred NO ACTION, immediate RESTRICT, concurrent writer serialization, FTS5 Cyrillic exact-token smoke, savepoint rollback). Результат не является валидацией полной HLA-схемы. PostgreSQL server/client, Docker/Podman и PostgreSQL drivers отсутствуют; cross-engine validation не выполнялась. Артефакты: P07_SQLITE_EXTENDED_PROBE.md 0.1.0, p07-db-probes/sqlite_extended_probe.py, sqlite-extended-run.json. P07_DATABASE_SEARCH_TECH_EVIDENCE 0.2.0; P07_EVIDENCE_GATE_REGISTER 0.4.8; PHYSICAL_MODEL_AUDIT 1.10.1 NOT PASSED. ADR-009/011 Open; no gate closed. Resolver/authorization, full ADR-005 fuzz/migration/security, event approvals, workload baselines, Mermaid and privacy/legal remain open. Stage 3 In Progress; no SQL/DDL/migrations; no physical acceptance.


## P-07.4 resolver contract test design — 2026-12-18

Создан `P07_TYPED_REFERENCE_RESOLVER_TEST_PLAN.md` 0.1.0: 31/31 field-specific typed-reference registry entries перечислены; определены общий owner-adapter contract и 20 positive/negative vectors. Это test design, не исполнение resolver. Обновлён IAM capability inventory 0.1.1. SQLite extended probe 6/6 Pass; PostgreSQL недоступен. Gate register 0.4.9; audit 1.10.2 NOT PASSED; review report 1.2.16 NOT PASSED. ADR-010 exact matrix/provider and resolver execution remain Open; no gates closed; Stage 3 In Progress; no SQL/DDL/migrations or physical acceptance.


## P-07.3 ADR-005 parser/sanitizer evidence — 2026-12-18

Дополнительный изолированный ADR-005 probe прошёл 29/29: 16 Markdown grammar/edge samples, 12 hostile HTML/URL sanitizer cases, 1 PyYAML SafeLoader rejection. Артефакты: ADR-005_PARSER_SECURITY_PROBE.md 0.1.0 и adr005-harness/parser_security_probe.py + parser-security-run.json. Это компонентные проверки, не A/B/C serializer round-trip, не fuzz/XSS certification и не migration evidence. ADR-005 обновлён до 0.4.1; P07_EVIDENCE_GATE_REGISTER 0.5.0; PHYSICAL_MODEL_AUDIT 1.10.3 NOT PASSED; PHYSICAL_MODEL_REVIEW_REPORT 1.2.17 NOT PASSED. F-01 remains excluded; no format selected; Stage 3 In Progress; no DDL/SQL/migrations.


## ## P-07.5 unified execution package — 2026-12-18

Вся оставшаяся работа P-07.3/P-07.4 и последующие зависимые действия объединены в `docs/data-model/P07_UNIFIED_EXECUTION_PACKAGE.md` 0.1.0. Пакет координирует шесть потоков: ADR-005; typed-reference resolver; IAM authorization; event reconciliation; workload/search/ACL; DB constraints/ER/engine validation. Это один управляемый цикл исполнения, но независимые evidence gates и владельческие решения сохраняются. Текущие подтверждённые статусы: ADR-005 0.4.1; SQLite probes 8/8 + 6/6 synthetic; ADR-005 parser/sanitizer 29/29 component checks; resolver plan 31 fields/20 vectors (design only); audit 1.10.4 NOT PASSED; review 1.2.18 NOT PASSED. PostgreSQL, workload assumptions and qualified legal review remain external blockers. Stage 3 In Progress; no gate closed; no SQL/DDL/migrations or physical acceptance.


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

## 7. P-07.5 execution checkpoint 002 — 2026-12-19


## P-07.5 execution checkpoint 002 — 2026-12-19

- Added `adr005-harness/serializer_linked_probe.py`: deterministic A/B/C serializer → deserializer → Mistune renderer → Bleach sanitizer matrix over F-02..F-06 plus ten hostile Markdown payloads, safe-link retention and unknown-version rejection. This is test design committed to GitLab; it has **not executed**.
- Added `p07-resolver/resolver_policy_boundary_probe.py`: additional fail-closed and cross-field-isolation vectors over the same eight explicitly approved finite policies. No new resolver field or target kind was added; resolver coverage remains 8/31 and 23 fields remain blocked. This probe has **not executed**.
- Added the `p07-evidence` Python 3.13 CI job to run existing serializer, component, parser, resolver, IAM and workload/ACL probes and retain machine artifacts.
- Commit: `62f4858a6ec7a36d21e26678ad5f0bfc7ff08eee`. GitLab push pipeline `3219823364` failed before job creation; pipeline reports no jobs. An explicit pipeline creation attempt was rejected because GitLab requires identity verification to run CI jobs. Therefore no new assertion count, test pass, or execution result is claimed.
- Static GitLab read-back confirmed the committed CI definition and both new scripts. Runtime execution and generated machine results remain blocked pending GitLab identity verification.
- IAM and workload/ACL remain at their previously verified evidence: IAM 35/35 pure-function assertions; workload/ACL 19/19 synthetic correctness assertions. These were not re-executed in this checkpoint.
- ADR-005, resolver, IAM, workload/ACL and all other independent gates remain Open. Physical audit remains NOT PASSED; Stage 3 In Progress. No owner decision, production schema, SQL/DDL or migration was created.

Pipeline could not execute jobs because GitLab identity verification is required. No new runtime evidence is accepted into project status.


## Checkpoint 002 amendment — machine-result persistence

- Follow-up commit `ed7aef79a0f412445860b5b5553d1e306d575178` updates the resolver, IAM and workload/ACL probes to write machine-readable JSON on execution: `typed-resolver-run-002.json`, `iam-boundary-run-002.json`, and `workload-acl-run-002.json`. The CI artifact list now retains these outputs alongside serializer-linked and resolver-policy-boundary results.
- This is an artifact-persistence improvement only. No probe has executed; the GitLab push pipeline `3219826874` again failed before job creation (zero jobs). Identity verification remains the execution blocker.
- All independent gates remain Open; no results are promoted.


## 2026-12-19 — HLA naming normalization

- Canonical project name: **HLA — Human Life Architecture**.
- Current searchable text, project-facing identifiers and references use HLA across both active repository branches.
- Historical Git commits and the binary preview ZIP remain archival artifacts; neither was rewritten. Project stage and evidence status are unchanged.


## 14. Переход на GitHub — 2026-12-19

- Канонический репозиторий разработки: https://github.com/shubinlabs/human-life-architecture (Public), default branch main.
- Подтверждены ветки main и docs/author-visual-library-1.0; main содержит перенесённую Git-историю и последующие GitHub-коммиты.
- GitHub Pages deployment workflow: run 1 завершён успешно, все основные шаги Pass.
- P-07.5 evidence workflow .github/workflows/evidence.yml успешно выполнен: run 8, head f78c2f11b49b426ae146b9bb416aa65147bf4357; artifact hla-p07-evidence-8 скачан и проверен.
- Обе ветки на момент проверки имели protected=false. Настройка защиты main и требуемых status checks остаётся эксплуатационной задачей.
- GitLab CI остаётся историческим; GitHub Actions становится единственным активным CI/CD контуром после подтверждения нового evidence run.


## 15. GitHub migration and P-07.5 evidence run

- Canonical repository: https://github.com/shubinlabs/human-life-architecture; default branch main; visibility Public. GitHub API identifies the owner namespace shubinlabs as account type User (not Organization); repository URL and permissions are working.
- Confirmed branches: main and docs/author-visual-library-1.0. The main history continues the imported HLA history. Main currently contains the GitHub Actions migration and documentation synchronization.
- Published site: https://shubinlabs.github.io/human-life-architecture/. GitHub Pages deployment workflow completed successfully; deployment environment URL was confirmed from the successful run.
- Migrated the P-07.5 evidence job to .github/workflows/evidence.yml. Successful run: https://github.com/shubinlabs/human-life-architecture/actions/runs/50388812194 (run 8, head f78c2f11b49b426ae146b9bb416aa65147bf4357). Machine artifact: hla-p07-evidence-8, artifact ID 17266249244; downloaded and read back.
- Evidence results: ADR-005 corpus 51 assertions Pass; component probe 420/420; parser/security probe 29/29; serializer-linked ADR-005 87/87; typed resolver test doubles 100/100 over 8/31 fields; resolver policy boundary 88/88 over the same eight approved policies; IAM supplementary boundary 12/12 plus the previously verified 23/23 baseline (35/35 combined); workload/ACL correctness 19/19.
- Two harness defects were corrected before the successful run: the serializer-linked probe no longer treats inert escaped source text as active HTML; the typed resolver module is now import-safe so the resolver boundary probe actually executes and persists its JSON output. The successful artifact contains all six configured machine-result files.
- Scope limits remain: synthetic fixtures and test doubles only; no production resolver/runtime authorization, complete permissions matrix, DB engine/full schema, event approvals, performance baseline, privacy/legal policy or XSS certification. 23 typed-reference fields remain blocked. No evidence gate is closed by this CI run; physical audit remains NOT PASSED; Stage 3 remains In Progress; no SQL/DDL/migrations.
- Branch metadata reports protected=false for both branches. Configure main branch protection/ruleset and required status checks as a repository administration task.
- GitLab remains historical/archival; GitHub is the canonical development and CI/CD platform.


## 16. P-07.5 evidence delta — 2026-12-19

- GitHub Actions run 13 completed successfully: https://github.com/shubinlabs/human-life-architecture/actions/runs/50388991634. Artifact hla-p07-evidence-13 (ID 17267243520) was downloaded and read back; six machine-readable JSON reports verified.
- Results: ADR-005 corpus 51 assertions; component 420/420; parser/security 29/29; serializer-linked 87/87; typed resolver 100/100 for 8/31 fields; resolver policy boundary 88/88; IAM 23/23 + 12/12; workload/ACL 19/19.
- P07_EVIDENCE_GATE_REGISTER.md 0.6.3; P07_UNIFIED_EXECUTION_PACKAGE.md 0.1.8; P07_5_EXECUTION_CHECKPOINT_003.md created.
- Focused evidence delta review updated PHYSICAL_MODEL_AUDIT.md 1.11.3 and PHYSICAL_MODEL_REVIEW_REPORT.md 1.2.27. PM-AUD-002, PM-AUD-008 and PM-AUD-011 remain Partially Addressed. No independent gate closed.
- Scope remains synthetic/test-double only. 23 typed-reference fields remain blocked; full IAM matrix, production owner resolvers, DB engine/full schema, event transport, benchmark/SLO, privacy/legal and Mermaid render remain open. Physical audit NOT PASSED; Stage 3 In Progress; no SQL/DDL/migrations or physical acceptance.


## 17. Визуальная корректировка главной страницы — 2026-12-19

В `prototype/v0.6.1/styles.css` повышен `z-index` контейнера `.hero-art` до `3`; декоративная `.hero-bottomline` остаётся на уровне `2`. Иллюстрация первой книги поднята на `z-index: 4`, для hero-контейнера задан `isolation: isolate`, а нижняя линия явно оставлена на `z-index: 2`. В `index.html` добавлен параметр версии CSS `?v=20261219-2`, чтобы исключить использование браузером старой таблицы стилей. GitHub Pages workflow после первого изменения завершился успешно; после усиления исправления требуется подтвердить новый deployment.


## 18. GitHub identity, canonical location and branch workflow — 2026-12-19

- GitHub account login was renamed from pavel-shubin to shubinlabs; the authenticated account ID remains 52544144. Account type is User. This is not a transfer to a different owner or an organization.
- Canonical repository: https://github.com/shubinlabs/human-life-architecture (Public); default integration branch: main. Canonical public site: https://shubinlabs.github.io/human-life-architecture/.
- Current project references and new links must use shubinlabs. Historical pavel-shubin references may remain in dated migration records and historical GitLab provenance; historical Git commits are not rewritten.
- Branch governance: per-stage/work-package stage-<number>/<work-package> based on main; independent corrections from parallel chats use separate chat-fixes/<topic> branches based on the active stage branch and PR back to that stage branch; unrelated project-wide fixes use a separate chat-fixes/<topic> based on main and PR into main; maintenance uses maintenance/<topic>. Integrate a completed stage into main only through a Pull Request after checks, audit and acceptance.
- Account/reference synchronization PR #4 is merged. Mermaid/ER audit PR #7 is merged. Active Stage 3 continuation branch: stage-03/p07-next-evidence-gates.
- GitHub API currently reports branch protection disabled (protected=false) on existing branches. Enabling main protection/ruleset and required status checks remains pending; until then the no-direct-main-commit rule is procedural, not enforced by GitHub.
- Project stage/evidence status is unchanged: Stage 3 In Progress; physical audit NOT PASSED; independent evidence gates remain open; no SQL/DDL/migrations or physical-model acceptance.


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

- Stage 3 remains In Progress; physical model remains Draft; physical audit remains NOT PASSED. No P-07 gate is closed by this checkpoint. No production SQL/DDL/ORM schema/migrations/provisioning, content-format selection or physical-model acceptance.


## 2026-12-19 — Prototype v0.6.1: author portrait gallery

- Replaced the ten author-gallery SVG references with direct image-file URLs for Public Domain / CC0 portraits from Wikimedia Commons: Aristotle, Plato, Confucius, Augustine, Thomas Aquinas, René Descartes, John Locke, David Hume, Charles Darwin and Epictetus.
- Recorded each source page, direct asset URL, rights status and descriptive note in `prototype/v0.6.1/content/authors/author-images-main.json` (manifest 1.1.0). Ancient authors are represented by later historical/artistic depictions, not verified likenesses.
- Updated gallery copy and image loading policy; retained the responsive portrait layout: large image area separate from card text, separate profile image column, stacked layout on narrow screens, and distinct popover portrait area. CSS cache key bumped to `20261219-5`.
- Main commit: `98c50eb615fb57775d3520153e3c1972f1a30deb`.
- GitHub Pages deployment: [run 50406216027](https://github.com/shubinlabs/human-life-architecture/actions/runs/50406216027) — SUCCESS. HLA evidence checks: [run 50406216074](https://github.com/shubinlabs/human-life-architecture/actions/runs/50406216074) — SUCCESS.
- Scope note: image files are currently served from Wikimedia's direct static image host rather than mirrored into the Git repository; this avoids the previous Commons page/redirect URLs but leaves image delivery dependent on Wikimedia availability. Visual rendering on the live page still needs owner confirmation.
- This prototype update does not change Stage 3 status, physical-model audit status, or any Stage 3 evidence gate.


## 2026-12-19 — Прямой переход к читаемой статье с главной

В актуальную версию `main` повторно перенесена кнопка «Читать статью» в hero-блок `prototype/v0.6.1`; она ведёт к статье `01-02` «Человек в системе научного и философского знания», доступной для чтения. Существующий переход к библиотеке сохранён. Перенос выполнен поверх актуального `main`, содержащего более новые изменения галереи портретов; они сохранены. PR #23 обновляется после обнаруженного Git merge conflict. До повторной проверки PR и merge изменение не считать опубликованным.


## 2026-12-19 — PR #23: прямая ссылка на читаемую статью опубликована

PR #23 успешно влит в `main` (merge commit `57621322530b1bea239667e21d99eb4772d80392`). Последующий актуальный `main` commit `d560793b7edd1dc0123fea4822ba710f76e924f1` содержит кнопку `data-article="01-02"` в hero главной страницы. GitHub Pages deployment run `50407633526` завершился SUCCESS; артефакт `github-pages` загружен (ID `17275072950`), шаг Deploy подтвердил `Reported success!`, environment URL: https://shubinlabs.github.io/human-life-architecture/. В workflow-артефакте присутствуют `src/ui/renderers.js`, `src/app.js` и markdown статьи 01-02. Прямая визуальная проверка сайта через браузерный fetch в этой сессии недоступна; владелец может подтвердить визуальное отображение в браузере.


## 2026-12-19 — Главная страница: доступные статьи и переход к книге 01

- В hero-блоке убрана одиночная CTA «Читать статью», которая жёстко вела только на `01-02`. Вместо неё добавлен компактный раздел «Доступные статьи» с двумя фактически читаемыми материалами главы 01: `01-01` «Понятие человека» и `01-02` «Человек в системе научного и философского знания». Переход каждой карточки использует штатный `data-article` handler.
- Иллюстрация книги в hero преобразована в доступную с клавиатуры кнопку `data-book="01"`; переход открывает страницу книги 01 с оглавлением. Добавлена видимая подсказка действия.
- Скорректированы сетка и вертикальное выравнивание hero, карточки статей, состояния hover/focus и мобильная компоновка; обложка остаётся видимой и кликабельной на узких экранах. CSS cache key уже был `20261219-6` в исходном main и сохранён.
- Изменения в ветке `fix/home-article-discovery-and-cover-link`. Подготовка PR и проверки выполняются; до merge и Pages deployment не считать опубликованными. Визуальная приёмка на реальном устройстве остаётся отдельной проверкой владельца.
- Изменение относится только к прототипу; статус Stage 3, физической модели и evidence gates не меняется.


## 2026-12-19 — PR #27 merged and GitHub Pages published

- Пользователь одобрил пакетное изменение главной страницы; PR [#27](https://github.com/shubinlabs/human-life-architecture/pull/27) успешно влит в `main` merge commit `0a8748725416ed819b402e1bde4787c9febff082`.
- GitHub Actions на merge SHA: Mermaid validation run [50408971138](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971138) (при последней проверке ещё выполнялся); evidence checks run [50408971145](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971145) — SUCCESS; Pages deploy run [50408971182](https://github.com/shubinlabs/human-life-architecture/actions/runs/50408971182) — SUCCESS, все шаги deploy завершены успешно.
- Pages artifact `github-pages` ID `17275069137`, 116,968 bytes. Архив artifact был скачан и проверен: содержит `index.html`, `styles.css`, `src/ui/renderers.js`, `src/app.js`, article data и markdown для `01-01` и `01-02`; renderer содержит карточки статей и `data-book="01"`, CSS — стили карточек и интерактивной обложки.
- GitHub Pages deployment job сообщил `Reported success!` и environment URL https://shubinlabs.github.io/human-life-architecture/ . Прямой внешний браузерный fetch через доступный web-инструмент вернул Internal Error; следовательно, успешная публикация и содержимое опубликованного артефакта подтверждены, но живое визуальное отображение на стороне браузера пользователя не подтверждено. Требуется пользовательская визуальная приёмка (обновить страницу без кеша и проверить обе статьи и обложку).
- В `main` выполнен read-back renderer и CSS: изменения PR присутствуют. Этап 3, физическая модель и evidence gates по смыслу UI-задачи не меняются.


## 2026-12-19 — Справочник авторов и открытые портреты прототипа

- Повторная проверка массива `authors` выявила смешанный формат ключей (обычные JS-ключи и JSON-ключи); исходный массив содержит 43 уникальные карточки. Временные дубли, возникшие из-за первоначального неполного подсчёта, удалены.
- Каталог отображает весь массив авторов (`libraryAuthors = authors`). Runtime-проверка текущего исходника: 43 уникальные карточки, 39 уникальных `data-author` ссылок в статье 01.2, 0 неразрешённых ссылок, 0 повторяющихся ID; обязательные поля всех карточек заполнены.
- Манифест `prototype/v0.6.1/content/authors/author-images-main.json` — версия 1.2.0, 19 портретных ассетов для 19 авторов. У каждого есть стабильный `author_id`, страница источника, URL и заявленный статус Public Domain/CC0. Портреты подключены прямыми URL Wikimedia Commons; бинарные файлы не копировались в репозиторий. Для авторов без надёжно подтверждённого открытого изображения показываются инициалы.
- Портрет Конфуция исключён: у найденного файла, несмотря на PD-статус исходной картины в Японии, структурированные данные указывают CC BY-SA 4.0 для фотографии/файла; этот вариант не соответствует принятому строгому критерию. Портреты с неясными или только региональными правами не выдаются за универсально свободные.
- Итоговая runtime-проверка: `content.js` успешно компилируется и выполняется; 43 карточки, 39 ссылок, 19 портретов; все 19 URL совпадают с манифестом; отсутствуют дубликаты и неразрешённые ссылки.
- Итоговые кодовые commits: [2fb3cc6](https://github.com/shubinlabs/human-life-architecture/commit/2fb3cc674edca64450d69d1fac1e0f368b90db8d), [a86311d](https://github.com/shubinlabs/human-life-architecture/commit/a86311da6bad68cf7d1a0ae43d514f8a978959a7), [136b102](https://github.com/shubinlabs/human-life-architecture/commit/136b102d3f93e055b44587ce2a0f7c1e40ada556), [46f45cb](https://github.com/shubinlabs/human-life-architecture/commit/46f45cbeecf282c70896af7c91a5f95dcf8b8473), [cdde19c](https://github.com/shubinlabs/human-life-architecture/commit/cdde19cd3abba9336f5855cf98f70d1ac4b135a2).
- GitHub Pages deployment для SHA `cdde19c` завершён успешно: run [50410232072](https://github.com/shubinlabs/human-life-architecture/actions/runs/50410232072), artifact `github-pages` ID `17276671672`, 119,204 bytes; job сообщил `Reported success!`; URL https://shubinlabs.github.io/human-life-architecture/. Evidence checks run [50410232006](https://github.com/shubinlabs/human-life-architecture/actions/runs/50410232006) — SUCCESS. Внешняя проверка опубликованной страницы через web-fetch возвращает Internal Error, поэтому фактический визуальный вид в браузере пользователя требует ручной приёмки.
- Это отдельная работа над прототипом; статус Stage 3, физической модели и evidence gates не меняется.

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


## 2026-12-19 — Прямая загрузка статей в PDF

- Добавлена реализация прямой загрузки PDF для обеих доступных статей прототипа v0.6.1. Экспорт сохраняет семантическую структуру статьи и использует актуальный DOM, включая несохранённые локальные правки редактора.
- Синхронизация PR #56 выполнена поверх актуального main; девять параллельных коммитов main и изменения каталога авторов сохранены. Автоматические проверки после синхронизации подлежат повторному запуску; браузерная проверка и публикация не подтверждены.
- Stage 3, physical model, physical audit и независимые evidence gates не затрагивались.


## 2026-12-19 — PDF export merged and published

- PR #56 влит в `main` squash-коммитом `49d924d9572d1f7797c60e49404d5181a1c7a039`. Функция прямой загрузки PDF для обеих доступных статей опубликована.
- Сохранены изменения каталога авторов из параллельной работы main. Mermaid validation PR #56, HLA evidence checks и GitHub Pages deployment завершились SUCCESS (runs #50433046151, #50433143413, #50433143231 соответственно).
- Браузерное создание/скачивание PDF не проверено вручную; это остаётся отдельной проверкой. Статусы Stage 3, physical model, physical audit и независимых evidence gates не изменялись.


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
