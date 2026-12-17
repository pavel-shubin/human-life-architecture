# AZH — пакет приёмки этапа 2 «Архитектурная спецификация»

**Документ:** AZH-STAGE-02-ACCEPTANCE  
**Версия:** 1.0.0  
**Дата:** 2026-12-17  
**Статус:** Accepted — 2026-12-17  
**Решение владельца:** Принято. Пользователь подтвердил: «Да, принимаю».

## 1. Предмет приёмки

Предъявляется архитектурный комплект AZH 1.0.0, подготовленный на основании утверждённых решений DEC-01..DEC-12 и прошедший повторный документарный аудит. Этап 2 охватывает целевую архитектуру, доменные границы, концептуальную модель, системные потоки, требования, security/deployment design, ADR и критерии будущей проверки.

Этап 2 не включает production implementation, физическую схему БД, миграции, окончательный технологический стек или runtime deployment.

## 2. Результаты

- Определены system scope, actors, public/private surfaces, логические слои и границы.
- Зафиксированы 12 логических модулей модульного монолита и их ownership/contracts.
- Сохранены 9 утверждённых типов узлов и 8 групп отношений; описана семантика claims, hypotheses, arguments, evidence, sources, citations, relations, rationale и provenance.
- Описан принцип одного канонического версионируемого источника контента и производных представлений; конкретный формат оставлен для сравнительной проверки.
- Специфицирован редакционный lifecycle, полномочия, COI, appeal, reviewer confidentiality, correction/retraction и emergency unpublish.
- Специфицирован ZIP import: quarantine, validation, staging, preview, explicit approval, idempotent apply, reconciliation и report.
- Описаны graph projections, search/index lifecycle, public read models и AI suggestion flow.
- Целевой deployment — публичная платформа (C); локальное размещение допустимо на этапах разработки и ранней эксплуатации; local profile не публикуется в Интернет по умолчанию.
- Приняты WCAG 2.2 AA, separation of duties, AI allowlist/human approval и baseline-first методика SLO/RPO/RTO.
- Сформированы 25 FR и 20 NFR; все требования имеют построчную трассировку к владельцам модулей, этапам и verification evidence.
- ADR-001..016 актуализированы; DEC-01..DEC-12 приняты владельцем.
- Повторный аудит ARCH-FND-001..011 выполнен; findings имеют disposition в ARCHITECTURE_AUDIT.md.

## 3. Комплект предъявляемых документов

| Документ | Назначение |
|---|---|
| ARCHITECTURE_SPECIFICATION.md | Верхнеуровневая архитектура и диаграммы |
| MODULE_CONTRACTS.md | Владение данными, контракты, зависимости, инварианты |
| DOMAIN_MODEL.md | Словарь и концептуальная модель |
| WORKFLOWS.md | Редакционный, импортный, графовый, поисковый и AI-процессы |
| SECURITY_DEPLOYMENT.md | Deployment profiles, trust boundaries, threat model |
| REQUIREMENTS.md | 25 FR и 20 NFR |
| TRACEABILITY.md | Построчная трассировка, findings и риски |
| QUALITY_AND_ACCEPTANCE.md | Проверки качества и exit criteria |
| ADR/README.md | Реестр ADR-001..016 и открытые технические детали |
| OWNER_DECISIONS.md | Решения DEC-01..DEC-12 |
| ARCHITECTURE_AUDIT.md | Повторный документарный аудит |

## 4. Свидетельства проверки

| Критерий | Результат | Evidence |
|---|---|---|
| A2-01 System context, actors, trust boundaries | Passed — document/model review | ARCHITECTURE_SPECIFICATION; SECURITY_DEPLOYMENT |
| A2-02 12 module contracts | Passed — document review | MODULE_CONTRACTS |
| A2-03 Domain vocabulary and graph semantics | Passed — conceptual model review | DOMAIN_MODEL; ADR-004 |
| A2-04 Editorial/import workflows | Passed — state/sequence review | WORKFLOWS |
| A2-05 Search/graph/public/AI consistency | Passed — sequence/policy review | WORKFLOWS; SECURITY_DEPLOYMENT |
| A2-06 FR/NFR traceability | Passed — structural check | 25/25 FR and 20/20 NFR mapped in TRACEABILITY |
| A2-07 Owner decisions and ADR statuses | Passed — document review | OWNER_DECISIONS; ADR/README |
| A2-08 Audit findings disposition | Passed — repeat audit | ARCHITECTURE_AUDIT |
| A2-09 Project docs and links consistency | Passed — read-back/static check | HANDOFF; PROJECT_STATE; BACKLOG; ROADMAP; architecture links |
| A2-10 Explicit owner acceptance | Passed | Explicit owner acceptance received 2026-12-17 |

## 5. Остаточные ограничения и открытые решения

Следующие вопросы намеренно перенесены на соответствующие этапы и не скрываются при приёмке:
- конкретный технологический стек и версии — ADR-009, этапы 3–4;
- формат канонического контента — ADR-005, этапы 3/6;
- identity provider, MFA/session и детальная permissions matrix — ADR-010, этапы 4/5/9;
- поисковый движок — ADR-011, этап 11;
- численные SLO/RPO/RTO, backup provider/location — ADR-013, этапы 4/15/16;
- физическая схема данных и точные API payloads — этапы 3/5;
- численные import limits и malware scanner — этап 10;
- privacy/retention/legal policy — этапы 3/4/16.

Полные оригинальные тексты пяти исходных архитектурных пакетов не обнаружены в текущем дереве GitLab. В архитектуре использовано подтверждённое содержание; реконструкция не выдаётся за оригинал.

## 6. Что приёмка этапа 2 означает и чего не означает

Приёмка подтверждает, что целевая архитектура и её проектные ограничения достаточно определены для перехода к этапу 3 «Модель данных» в установленном порядке.

Приёмка НЕ означает:
- что production-система реализована;
- что физическая схема БД или технологический стек окончательно выбраны;
- что security/accessibility/performance tests уже выполнены на целевой системе;
- что исходные дефекты прототипа AZH-DEF-001..009 исправлены;
- что Planned scope gaps AZH-SCOPE-001..003 реализованы;
- что публичный deployment запущен.

## 7. Решение владельца

**Решение владельца:** «Да, принимаю» — получено 2026-12-17. Этап 2 принят.

До получения решения:
- этап 2 имеет статус Accepted;
- активирован этап 3 «Модель данных»;
- production implementation по-прежнему не начинается до завершения необходимого проектирования и соответствующих проверок.

