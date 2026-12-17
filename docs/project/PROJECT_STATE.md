# AZH — текущее состояние проекта

**Версия документа:** 1.0.0  
**Дата актуализации:** 2026-12-17  
**Репозиторий:** pavel-shubin/human-life-architecture  
**Ветка:** main

## 1. Статус

| Параметр | Состояние |
|---|---|
| Проект | Архитектура человеческой жизни (AZH) |
| Этап 1 — аудит проекта | Accepted 2026-12-17; findings прототипа сохранены |
| Этап 2 — архитектурная спецификация | Accepted 2026-12-17; явная приёмка владельца получена |
| Этап 3 — модель данных | In Progress; выполнена проверка каталога по требованиям и контрактам; логическая модель ещё не начата |
| Этапы 4–16 | Planned |
| Целевая production-система | Не реализована; программирование не начиналось |
| GitLab | main; документы обновляются с read-back |

## 2. Принятые решения владельца

DEC-01..DEC-12 приняты 2026-12-17. DEC-05: целевая модель — публичная научно-образовательная платформа (C) с защищёнными административной и редакционной зонами; разработка и ранняя эксплуатация могут проходить локально, local profile не публикуется в Интернет по умолчанию.

ADR-016 Accepted. Приняты 12 модулей, ownership и contracts; 9 типов узлов и 8 групп отношений; принцип единого канонического версионируемого контента; separation of duties; методика baseline-first для SLO/RPO/RTO; WCAG 2.2 AA; AI allowlist/human approval; контролируемый ZIP import; поиск выбирается после тестов; достоверность пяти исходных пакетов ограничена доступными подтверждёнными формулировками.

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

1. Сформировать инвентаризацию доменных сущностей, атрибутов, идентификаторов и жизненных циклов по принятой архитектуре.
2. Построить логическую модель: сущности, связи, кардинальности, обязательность, уникальность и ограничения целостности.
3. Разработать физическую модель PostgreSQL как кандидата, не фиксируя окончательный стек до проверки ADR-009.
4. Спроектировать владение таблицами 12 модулей, межмодульные контракты и правила транзакций без прямого cross-module table access.
5. Детализировать версии, provenance, аудит, soft delete/retention, статусы и временные характеристики данных.
6. Сравнить варианты канонического хранения контента и проверить round-trip, структуру, миграции и редактирование (ADR-005).
7. Разработать ER-диаграммы, словарь данных, индексы, ограничения, миграционный подход и тестовые сценарии.
8. Провести независимую проверку модели на полноту, нормализацию, целостность, безопасность, расширяемость и трассировку требований.
9. Подготовить отчёт и пакет приёмки этапа 3; не переходить к инфраструктуре до проверки и явной приёмки.

## 7. Результат первого шага этапа 3 — каталог сущностей

Создан `docs/data-model/ENTITY_CATALOG.md` версии 0.1.0 (Draft). Каталог разделяет девять канонических типов узлов, графовые отношения, контент, научный аппарат, provenance/versioning, редакционный процесс, identity/access, import, search, learning, AI, public projections и administration/audit. Отдельно отмечены value objects, справочники, производные записи и неподтверждённые продуктовые области. Каталог не является схемой таблиц; требуется сверка с требованиями и уточнение aggregate boundaries/ownership перед логической моделью.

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