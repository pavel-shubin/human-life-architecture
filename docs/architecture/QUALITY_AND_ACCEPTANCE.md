# AZH — качество, проверяемость и критерии приёмки архитектуры

**Документ:** AZH-QUALITY-ACCEPTANCE · **Версия:** 1.0.0 · **Дата:** 2026-12-17  
**Статус:** Критерии архитектурного этапа 2 и базовая стратегия проверки.

## 1. Принципы

Требование проверяемо, если задан метод проверки и ожидаемый результат. Неподтверждённая проверка не получает Passed. Численные SLO не назначаются без workload/resource baseline. Архитектурное решение, реализация и runtime evidence — разные уровни доказательства. Этап 2 проверяет полноту архитектуры, а не работающий production-код.

## 2. Классы доказательств

| Код | Evidence | Пример |
|---|---|---|
| DOC | Документальная проверка | ADR, domain model, module contract, traceability |
| STATIC | Статическая проверка | Согласованность ссылок, статусов и ID |
| MODEL | Проверка модели | ER/state/sequence diagrams, invariants, cardinality |
| TEST-DESIGN | Спецификация тестов | Test cases, negative cases, acceptance criteria |
| RUNTIME | Выполнение системы | Integration, security, performance, accessibility tests |
| OWNER | Решение/приёмка владельца | Explicit approval in decision log |

DOC/MODEL/TEST-DESIGN могут закрыть архитектурные критерии этапа 2, но не заменяют RUNTIME проверки последующих этапов.

## 3. Критерии этапа 2

| ID | Критерий | Evidence |
|---|---|---|
| A2-01 | System context, scope, actors and trust boundaries defined | SPEC + SECURITY_DEPLOYMENT |
| A2-02 | 12 modules have ownership, contracts, dependencies and prohibited operations | MODULE_CONTRACTS |
| A2-03 | Domain vocabulary and graph semantics preserve approved taxonomy | DOMAIN_MODEL + ADR-004 |
| A2-04 | Editorial/import workflows define states, roles, failure and recovery | WORKFLOWS |
| A2-05 | Search, graph, public read models and AI flows have consistency/security rules | WORKFLOWS + SECURITY_DEPLOYMENT |
| A2-06 | Every FR/NFR has module owner, stage and verification evidence | REQUIREMENTS + TRACEABILITY |
| A2-07 | Owner decisions and ADR statuses reconciled | OWNER_DECISIONS + ADR |
| A2-08 | No unresolved high-severity architectural finding without disposition | ARCHITECTURE_AUDIT + backlog |
| A2-09 | Project documents, versions, statuses and links consistent | Project docs audit |
| A2-10 | Explicit owner acceptance | STAGE_02_ACCEPTANCE |

## 4. Verification matrix

| Область | Design verification now | Runtime verification later |
|---|---|---|
| Identity/permissions | Roles, action/resource matrix, deny-by-default, separation of duties | Negative auth tests, session/MFA, privilege escalation |
| Knowledge identity | Stable ID, alias/merge, version invariants | Unique constraints, concurrency, merge/restore |
| Graph | 9 types, 8 relation groups, endpoint constraints, projection semantics | Schema, graph query, accessibility, scale |
| Content | Canonical source, revision and publication snapshot | Round-trip, migration, render safety |
| Editorial | State transitions, authority, audit and COI controls | Workflow/permission tests |
| Import | Quarantine, limits, staging, idempotency, recovery | Malformed archives, retry, rollback, partial failures |
| Search | ACL, stale index, deindex, rebuild semantics | Relevance/language/latency and access tests |
| AI | Allowlist, minimization, permission inheritance, human confirmation | Prompt injection, data leakage, action authorization |
| Accessibility | WCAG 2.2 AA target and graph alternative | Automated + manual WCAG evaluation |
| Operations | Local/public profiles, backup and SLO methodology | Load, restore, monitoring, incident drills |

## 5. Методики измерения

### Performance
Представительные сценарии: public content page, entity lookup, search, graph neighborhood, editor save, import preview/apply, index update. Измеряются p50/p95/p99, throughput, CPU, memory, DB utilization, index lag и error rate. Baseline фиксируется на определённом оборудовании и dataset; численные цели утверждаются после baseline.

### Reliability and recovery
Классы критичности данных задают основу RPO/RTO. Проверяются backup restore, integrity checks, recovery interrupted import, index rebuild и deployment rollback. Успешный backup без restore test недостаточен.

### Accessibility
WCAG 2.2 AA — целевой стандарт. Проверяются keyboard-only, focus order/visibility, semantics/names, contrast, zoom/reflow, errors, reduced motion, screen-reader workflows и graph alternative list/table. Автоматизированные проверки дополняются ручными.

### Security
Threat model и abuse cases до реализации; code/dependency scanning, authz negative tests, input/file boundary tests, audit protection, AI policy tests и независимая проверка до public launch.

### Portability
Документируются environment variables, persistent volumes, network ports, migrations, backup/restore, startup/shutdown и supported runtime. Сначала проверяется local profile, затем public deployment без фундаментальной переработки архитектуры.

## 6. Stage 2 exit checklist

- [ ] DEC и ADR согласованы во всех документах.
- [ ] Все 12 module contracts содержат ownership, commands/queries, dependencies, invariants и prohibited access.
- [ ] Domain model содержит vocabulary, cardinalities, versioning, provenance и graph semantics.
- [ ] Editorial workflow включает переходы, полномочия, withdrawal/rejection, corrections/retractions и emergency unpublish.
- [ ] Import workflow включает quarantine, limits, commit boundary, idempotency, reconciliation и report.
- [ ] Search/index lifecycle и public/private isolation определены.
- [ ] AI flow enforces allowlist, minimization, permission inheritance и human approval.
- [ ] Deployment profiles/trust boundaries соответствуют public target и local initial placement.
- [ ] Каждое FR/NFR имеет owner module, stage и verification evidence.
- [ ] Все findings закрыты либо имеют явно принятую disposition с ответственным этапом.
- [ ] Ссылки, версии, даты и project handoff согласованы.
- [ ] Повторный архитектурный аудит выполнен.
- [ ] Владелец явно принял этап 2.

## 7. Stage 2 non-goals

Нет production implementation/schema migrations; нет окончательного выбора стека/provider без ADR и проверки; нет численных performance promises без baseline; нет утверждения, что runtime security/accessibility/performance/backup уже проверены; нет перехода к этапу 3 до явной приёмки.
