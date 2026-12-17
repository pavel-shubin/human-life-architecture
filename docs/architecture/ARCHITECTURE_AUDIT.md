# AZH — повторный архитектурный аудит этапа 2

**Документ:** AZH-ARCH-AUDIT  
**Версия:** 1.0.0  
**Дата:** 2026-12-17  
**Статус:** Повторный документарный аудит выполнен; комплект готов к рассмотрению владельцем. Приёмка этапа 2 ещё не получена.

## 1. Объект и метод проверки

Проверены документы ветки main:
- ARCHITECTURE_SPECIFICATION.md
- MODULE_CONTRACTS.md
- DOMAIN_MODEL.md
- WORKFLOWS.md
- SECURITY_DEPLOYMENT.md
- REQUIREMENTS.md
- TRACEABILITY.md
- QUALITY_AND_ACCEPTANCE.md
- ADR/README.md
- OWNER_DECISIONS.md
- HANDOFF.md, PROJECT_STATE.md, BACKLOG.md, ROADMAP.md
- DEFECT_REGISTER.md

Методы: чтение актуальных версий из GitLab; сверка принятых DEC/ADR; проверка полноты module contracts; сопоставление требований и трассировки; проверка внутренних Markdown-ссылок в архитектурном комплекте; проверка дублирующихся заголовков и устаревших статусов; контроль разделения design evidence и runtime evidence.

Это документарный архитектурный аудит. Он не является независимым security penetration test, runtime test, WCAG certification, нагрузочным тестом или проверкой production deployment.

## 2. Итог

**Результат:** архитектурный комплект существенно доработан и готов к рассмотрению владельцем на этапе 2.

Созданы/обновлены:
- 12 принятых логических модулей и module contracts;
- концептуальная модель с девятью типами узлов, восемью группами отношений, словарём и ER-диаграммой;
- редакционный workflow, включая appeal, COI, reviewer confidentiality, correction/retraction и emergency unpublish;
- ZIP import lifecycle, quarantine, validation, staging, preview, approval, idempotency, reconciliation и reporting;
- graph/search/AI flows и sequence diagrams;
- deployment profiles (Local Development, Local Integration, Private Preview, Public Production), trust-boundary diagram и initial threat model;
- 25 функциональных и 20 нефункциональных требований;
- построчная трассировка каждого FR/NFR к модулю, этапам и verification evidence;
- ADR-001..016 с согласованными статусами и описанием открытых технических деталей;
- критерии этапа 2 и quality verification strategy.

DEC-01..DEC-12 приняты владельцем. DEC-05 реализован в документах как целевая публичная платформа (C) и допустимое локальное начальное размещение. ADR-016 Accepted.

## 3. Результаты автоматизированных/структурных проверок документов

| Проверка | Результат |
|---|---|
| Доступность 15 основных документов через GitLab read-back | Passed |
| Количество функциональных требований | 25 |
| FR, имеющие строку трассировки | 25/25 |
| Количество нефункциональных требований | 20 |
| NFR, имеющие строку трассировки | 20/20 |
| Принятые DEC в реестре | 12/12 |
| ADR в реестре | 16 |
| Принятые доменные модули в contracts | 12/12 |
| Внутренние Markdown-ссылки в архитектурных документах | 0 broken links |
| Повторяющиеся заголовки в проверенном комплекте | Не обнаружены |
| Устаревшие фразы о pending owner decisions / ADR-016 Proposed в актуальных project/architecture files | Не обнаружены |

Подсчёты относятся к документам, прочитанным из GitLab main после обновления. Они не доказывают runtime поведение системы.

## 4. Findings ARCH-FND-001..011 — disposition

| Finding | Исходная проблема | Результат повторного аудита | Статус для этапа 2 |
|---|---|---|---|
| ARCH-FND-001 | Неопределённые ownership и module contracts | MODULE_CONTRACTS.md содержит owned data, logical commands/queries, dependencies, prohibited operations, invariants, transaction and contract-test policy для 12 модулей. Физические DTO/API/schema остаются последующим этапам | **Resolved at architecture level** |
| ARCH-FND-002 | Неоднозначная семантика графовых объектов | DOMAIN_MODEL.md разграничивает node, claim/hypothesis, argument, evidence, source, citation, relation, rationale, provenance и статусы; добавлены cardinalities и ER view | **Resolved at conceptual level** |
| ARCH-FND-003 | Неполная FR/NFR traceability | TRACEABILITY.md содержит отдельную строку для каждого из 25 FR и 20 NFR, владельца, этап и evidence | **Resolved** |
| ARCH-FND-004 | Смешение Approved/Proposed/Open | REQUIREMENTS, ADR и верхнеуровневая спецификация согласованы; принятый принцип не превращает техническую деталь в утверждённую реализацию | **Resolved** |
| ARCH-FND-005 | Неполные ADR | ADR-009..015 дополнены контекстом, решением, альтернативами, критериями/последствиями; ADR-012 и ADR-016 содержат решения владельца | **Resolved for stage 2** |
| ARCH-FND-006 | Неопределённые deployment/trust boundaries | SECURITY_DEPLOYMENT.md задаёт local/public profiles, trust boundaries, data zones, threat model и security controls | **Resolved at architecture level** |
| ARCH-FND-007 | Неполный editorial workflow | WORKFLOWS.md описывает lifecycle, roles, permission matrix, appeal, COI, reviewer confidentiality, correction/retraction и emergency unpublish | **Resolved at design level; policy details deferred** |
| ARCH-FND-008 | Неопределённые import/recovery semantics | WORKFLOWS.md задаёт quarantine, limits, staging, immutable preview, approval, idempotent apply, reconciliation, compensation и report | **Resolved at design level; numeric limits deferred** |
| ARCH-FND-009 | Недостаточно измеримые quality requirements | QUALITY_AND_ACCEPTANCE.md определяет workload measurement, p50/p95/p99, restore drill, WCAG 2.2 AA и security evidence strategy | **Resolved as methodology; targets deferred to baseline** |
| ARCH-FND-010 | Несогласованные project statuses | HANDOFF, PROJECT_STATE, BACKLOG, ROADMAP и DEFECT_REGISTER согласованы: stage 1 Accepted, stage 2 In Progress | **Resolved** |
| ARCH-FND-011 | Недостаточное versioning/duplicate headings | Ключевые architecture/project state documents имеют version/date; проверенные документы не содержат повторяющихся заголовков; logs сохраняют хронологию | **Resolved for current package** |

Resolved at architecture level означает, что finding получил достаточное проектное решение на этапе 2. Это не означает, что соответствующая функция реализована или runtime-tested.

## 5. Остаточные решения и задачи последующих этапов

| Область | Открытая деталь | Этап/условие закрытия |
|---|---|---|
| Technology stack | Framework/runtime/library versions | ADR-009; сравнительная оценка до реализации |
| Canonical content format | Markdown vs structured blocks vs hybrid | ADR-005; этапы 3/6, round-trip/editor comparison |
| Identity provider, MFA, session | Конкретный provider и session policy | ADR-010; этапы 4/5 |
| Detailed permissions | Полная resource/action matrix и review model | Этапы 5/9 |
| Epistemic vocabulary | Конкретные enum values и assessment methodology | Этапы 3/7 |
| Search engine | PostgreSQL FTS или отдельный engine | ADR-011; этап 11, language/workload benchmark |
| SLO/RPO/RTO | Численные значения | ADR-013; baseline на этапах 4/15 |
| Deployment provider | Hosting, ingress, backup location, keys | Этапы 4/16 |
| Import limits | Численные archive limits, scanner/provider | Этапы 4/10 |
| Privacy/retention | Сроки хранения, legal policy, deletion | Этапы 3/4/16 |

Каждая открытая деталь имеет причину, условие выбора и этап закрытия. Она не отменяет принятых владельцем архитектурных принципов.

## 6. Ограничения и риски

1. Полные оригинальные тексты пяти исходных архитектурных пакетов не обнаружены в текущем GitLab tree. Подтверждённое содержание сохранено; реконструкция не выдаётся за оригинал.
2. Концептуальная ER-модель не является физической схемой БД.
3. Module contracts — logical contracts; конкретные payload schemas, API and package layout определяются на этапах 3/5.
4. Threat model является начальной проектной моделью, не penetration test.
5. WCAG 2.2 AA — утверждённая цель, не подтверждение текущей сертификации.
6. Local/public deployment profiles описаны концептуально; runtime ports, firewall, hosting и backup не развёрнуты.
7. Никакие прототипные дефекты AZH-DEF-001..009 и scope gaps AZH-SCOPE-001..003 не исправлены этим архитектурным этапом.

## 7. Рекомендация по этапу

**Рекомендация:** представить комплект владельцу для приёмки этапа 2 с перечисленными ограничениями и открытыми решениями.

Этап 2 не помечается Accepted до явного решения владельца. До этого не начинать этап 3 и production implementation.

