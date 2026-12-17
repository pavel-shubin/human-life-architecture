# AZH — матрица архитектурной трассировки

**Версия:** 0.1.0-draft  
**Дата:** 2026-12-17  
**Статус:** Рабочий артефакт этапа 2

## 1. Утверждённые принципы → архитектурные решения

| Принцип / пакет | Отражение в архитектуре | Документ / ADR | Следующая проверка |
|---|---|---|---|
| Граф знаний: 9 типов узлов | Каноническая типизация сущностей и UI-фильтры | SPEC §2, §7; ADR-004 | Этап 3: schema + constraints |
| 8 групп отношений | Управляемый relation registry и универсальная relation модель | SPEC §7; ADR-002/004 | Этап 3: типы концов и семантика |
| Расширение типов без изменения кода | Административный справочник relation types | SPEC §7.3; FR-005 | Этапы 3, 5, 8, 9 |
| Споры и доказательства | Claims, arguments, evidence, source provenance | SPEC §7.5; FR-006/007 | Этапы 3, 7, 8 |
| Три графовых представления | Проекции одного dataset | SPEC §7.6; ADR-002; FR-008 | Этап 8 |
| Единая база знаний | Стабильные IDs, версии, deduplication | SPEC §7; ADR-003 | Этап 3 |
| Контент и редакционный цикл | Content Management + Editorial Workflow | SPEC §8; ADR-005/006 | Этапы 6, 9 |
| ZIP-импорт | Quarantine/staging/preview/apply/report | SPEC §9; ADR-007 | Этап 10 |
| ИИ — помощник | Human review; no autonomous publication | SPEC §11; ADR-008/015 | Этап 14 |
| Модульный монолит | Доменные модули в одном deployable | SPEC §5–6; ADR-001 | Этапы 4–5 |
| 16 этапов и контроль приёмки | Stage gates, evidence, ADR and reports | ROADMAP; SPEC §21 | Все этапы |

## 2. Требования → модули

| Требования | Основной модуль | Зависимости |
|---|---|---|
| FR-001..010 | Knowledge Core; Graph & Relations; Scientific Apparatus | Identity, Editorial, Audit |
| FR-011..012 | Editorial Workflow; Content Management; Public Experience | Identity & Access, Search |
| FR-013..014 | Import & Data Quality | Knowledge Core, Content, Audit |
| FR-015 | Search & Discovery | Knowledge Core, Content, Identity |
| FR-016 | Graph & Relations; Public Experience | Knowledge Core |
| FR-017 | AI Assistance | Identity, Knowledge Core, Audit |
| FR-018 | Administration & Audit | Все модули через события/порты |
| FR-019 | Content Management; Knowledge Core | Search, Public Experience |
| FR-020 | Learning | Content, Knowledge Core, Search |
| NFR-001 | Все доменные модули | Application / Infrastructure boundaries |
| NFR-003..006 | Identity & Access; Administration & Audit | Все защищённые use cases |
| NFR-007..008 | Public Experience; Graph & Relations | UI components and semantic alternatives |
| NFR-009..013 | Infrastructure & Operations (логическая ответственность) | Runtime, DB, storage, jobs |
| NFR-014..015 | AI Assistance; Knowledge Core; Audit | Privacy and provenance policies |

## 3. Findings этапа 1 → целевая архитектура и этапы

| Finding | Архитектурное следствие | Этапы обработки | Не означает |
|---|---|---|---|
| AZH-DEF-001: все статьи открывают одну статью | Устойчивый article ID, маршрутизация по ID, direct URL и not-found | 5, 6, 12, регрессия 15 | Не исправлено в прототипе |
| AZH-DEF-002: выбор главы не влияет на содержимое | Канонический chapter ID и resolver | 3, 6, 12, 15 | Не подтверждено как runtime fix |
| AZH-DEF-003: риск неполного Markdown export | Каноническая модель и round-trip acceptance | 3, 6, 15 | Не отменяется пользовательским smoke test |
| AZH-DEF-004: Markdown/HTML дублируются | Один источник контента, версии и rebuildable projections | 3, 6 | Не означает, что данные прототипа уже мигрированы |
| AZH-DEF-005: риск небезопасного HTML draft insertion | Серверная валидация, sanitizer, safe rendering, security tests | 5, 6, 15 | XSS не считается воспроизведённым |
| AZH-DEF-006: неполная URL/history routing | Route contract, deep links, browser history | 5, 12, 15 | Не исправлено |
| AZH-DEF-007: ограниченный поиск | Единый индекс и поиск по сущностям/контенту | 11, 15 | Не реализовано |
| AZH-DEF-008: крупные монолитные файлы | Модульные границы и dependency rules | 5, 15 | Не требует микросервисов |
| AZH-DEF-009: несогласованные версии | Version policy для app/content/schema/import packages | 3, 6, 10, 15 | Не исправлено в прототипе |
| AZH-SCOPE-001: граф — заглушка | Полноценные узлы, типы отношений, фильтры и проекции | 3, 8, 12, 15 | Не дефект ранее работавшей функции |
| AZH-SCOPE-002: обучение — заглушка | LearningPath/Step и учебные сценарии | 3, 13, 15 | Не реализовано |
| AZH-SCOPE-003: исследования — статические карточки | Research/source records, relations, discovery and interaction | 6, 7, 11, 12, 15 | Не реализовано |

## 4. Архитектурные риски → контроль

| Риск | Контроль | Связанные требования |
|---|---|---|
| RSK-001: принять прототип за готовую платформу | Явное разделение prototype/target; stage gates | Все |
| RSK-002: потеря данных при миграции | Канонический формат, import preview, round-trip tests | FR-013/019, NFR-002 |
| RSK-003: нестабильные/дублирующиеся ID | Stable ID, unique constraints, merge audit | FR-001/010 |
| RSK-004: неопределённые permissions | RBAC matrix, deny-by-default, editorial separation | NFR-003/004 |
| RSK-005: неполная эпистемическая трассировка | Provenance, relation rationale, source/evidence links | FR-006/007 |
| RSK-006: неизвестные runtime/accessibility/security defects | Automated + manual test strategy, threat model | NFR-003/007/008 |
| RSK-007: преждевременный выбор стека | ADR-009 open; compatibility/technology review | NFR-009/013 |
| RSK-008: backup/recovery/observability gaps | Operational ADR, restore drills, SLO/RPO/RTO | NFR-011/012 |

## 5. Непокрытые решения и владельческие входы

| ID | Решение | Почему важно | Статус |
|---|---|---|---|
| OPEN-001 | Целевая среда и network exposure | Влияет на threat model, deployment, TLS и доступ | Open |
| OPEN-002 | Точный технологический стек и версии | Влияет на runtime, DX, support и совместимость | Open |
| OPEN-003 | Канонический формат контента | Влияет на editor, round-trip, versioning и migration | Open |
| OPEN-004 | Auth/session и permissions matrix | Определяет все границы доступа | Open |
| OPEN-005 | Эпистемические статусы и измерения evidence/consensus | Необходимо для непротиворечивой модели знания | Open |
| OPEN-006 | Численные workload/SLO/RPO/RTO | Необходимы для измеримой эксплуатации | Open |
| OPEN-007 | Целевой accessibility standard | Основа проверяемой приёмки UX | Open |
| OPEN-008 | AI data policy/providers | Определяет privacy и допустимые интеграции | Open |
| OPEN-009 | Search languages/ranking | Влияет на движок и качество поиска | Open |
| OPEN-010 | Media/file storage and retention | Влияет на backup, import и lifecycle | Open |

## 6. Проверка полноты

- [x] Утверждённые девять типов узлов и восемь групп отношений отражены.
- [x] Approved / Proposed / Open разделены в архитектурной спецификации и ADR.
- [x] Все известные AZH-DEF-001..009 и AZH-SCOPE-001..003 связаны с этапами.
- [x] FR/NFR связаны с модулями.
- [ ] Проверить исходные полные тексты всех пяти архитектурных пакетов и сверить формулировки.
- [ ] Утвердить границы доменных модулей.
- [ ] Закрыть или перенести с обоснованием OPEN-001..010.
- [ ] Выполнить независимый архитектурный аудит.
- [ ] Подготовить финальный пакет приёмки этапа 2.

---
Эта матрица не является доказательством исправления findings прототипа и не разрешает начало реализации.


## Дополнение 2026-12-17 — трассировка принятых решений владельца

| Решение | Архитектурное требование | Основные владельцы-модули | Этапы | Проверяемое свидетельство |
|---|---|---|---|---|
| DEC-01/02 | 12 модулей, ownership данных, явные contracts, запрет cross-module table access | Все модули; Architecture governance | 2, 3, 5, 15 | Module contract matrix, dependency tests, contract tests |
| DEC-03 | 9 типов узлов, 8 групп отношений; без новых верхнеуровневых типов | Knowledge Core, Epistemic & Scientific Apparatus, Graph & Relations | 2, 3, 7, 8 | Glossary, conceptual model, schema constraints, graph tests |
| DEC-04 | Один канонический версионируемый источник контента | Content Management, Knowledge Core | 2, 3, 6 | Format decision record, round-trip tests, revision integrity tests |
| DEC-05 | Публичная целевая платформа; локальное начальное размещение; защищённые внутренние зоны | Identity & Access, Public Experience, Administration & Audit, Infrastructure | 2, 4, 12, 15, 16 | Deployment profiles, trust-boundary diagrams, network/security tests |
| DEC-06 | Separation of duties для технических и научно-редакционных полномочий | Identity & Access, Editorial Workflow, Administration & Audit | 2, 5, 9, 15 | Permission matrix, transition tests, audit trail |
| DEC-07 | Измерение SLO/RPO/RTO после baseline и практическое восстановление | Infrastructure & Operations, Administration & Audit | 2, 4, 15, 16 | Baseline report, backup/restore evidence, SLO report |
| DEC-08 | WCAG 2.2 AA, доступная альтернатива графу | Public Experience, Graph & Relations, Learning | 2, 5, 8, 12, 15 | Automated/manual accessibility evidence |
| DEC-09 | AI allowlist, запрет внешней передачи по умолчанию, human approval | AI Assistance, Identity & Access, Administration & Audit | 2, 14, 15 | Policy tests, permission tests, provenance/audit evidence |
| DEC-10 | Контролируемый идемпотентный ZIP-import с восстановлением | Import & Data Quality, Knowledge Core, Content Management | 2, 6, 10, 15 | Import state-machine tests, retry/rollback/reconciliation evidence |
| DEC-11 | Поисковый движок выбирается после тестов; индекс производный | Search & Discovery, Knowledge Core, Identity & Access | 2, 11, 15 | Language relevance benchmark, ACL tests, reindex tests |
| DEC-12 | Утверждённой базой считать только подтверждённое содержание пяти пакетов | Architecture governance | 2, all dependent stages | Source inventory and decision traceability |

Принятые решения являются архитектурными ограничениями. Конкретные реализации и критерии свидетельств уточняются в соответствующих спецификациях; это дополнение не означает, что проверки будущих этапов уже выполнены.
