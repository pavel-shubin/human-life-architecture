# AZH — архитектурные требования

**Документ:** AZH-ARCH-REQ · **Версия:** 1.0.0 · **Дата:** 2026-12-17  
**Статус:** Базовый каталог требований этапа 2; статусы решений согласованы с DEC-01..DEC-12.

Статусы: **Approved** — прямо утверждённый принцип/ограничение; **Proposed** — архитектурное требование, подлежащее проверке и приёмке этапа 2; **Open** — конкретный вариант/значение намеренно отложено. Approved principle не означает, что реализация уже существует.

## 1. Функциональные требования

| ID | Требование | Владелец | Этап реализации | Критерий проверки | Статус |
|---|---|---|---|---|---|
| FR-001 | Каждая каноническая сущность имеет стабильный уникальный ID | Knowledge Core | 3, 5 | Rename/move не меняет ID; URL не зависит от title | Approved principle |
| FR-002 | Единый канонический реестр сущностей | Knowledge Core | 3, 5 | Identity разрешается централизованно; duplicates требуют решения | Approved principle |
| FR-003 | Поддержать девять утверждённых типов узлов | Knowledge Core | 3, 8 | Все девять типов валидируются и доступны для фильтрации | Approved |
| FR-004 | Поддержать восемь групп отношений | Graph & Relations | 3, 8 | Каждое отношение ссылается на зарегистрированный тип и группу | Approved |
| FR-005 | Расширять конкретные типы отношений через административный справочник без изменения кода | Administration & Audit; Graph & Relations | 5, 8 | Authorized editor adds/deactivates type; endpoint rules validated | Approved |
| FR-006 | Сохранять основания и provenance отношений/интерпретаций | Graph & Relations; Scientific Apparatus | 7, 8 | Published interpretive relation exposes author, rationale and source where applicable | Approved |
| FR-007 | Различать прямое противоречие, альтернативное объяснение и комплементарность | Scientific Apparatus; Graph & Relations | 7, 8 | Семантики имеют разные controlled relation types/representations | Approved |
| FR-008 | Строить обычный, дискуссионный и доказательный графы из одной модели | Graph & Relations | 8 | Одна каноническая relation set даёт разные проекции | Approved |
| FR-009 | Версионировать сущности и отношения | Knowledge Core; Graph & Relations | 3, 8 | Изменение создаёт историю; предыдущая версия доступна согласно policy | Approved principle |
| FR-010 | Поддержать контролируемую дедупликацию | Knowledge Core | 3, 5 | Candidate duplicates показаны; merge только после подтверждения и audit | Approved principle |
| FR-011 | Контент проходит редакционный цикл | Editorial Workflow | 9 | State transitions разрешены только при соответствующих permissions и условиях | Approved principle |
| FR-012 | Публичная публикация отделена от draft/review | Public Experience; Editorial Workflow; Identity & Access | 5, 9, 12 | Anonymous requests, search, facets, cache и graph не раскрывают private state | Proposed |
| FR-013 | ZIP-импорт имеет quarantine, validation, staging, preview, explicit approval и отчёт | Import & Data Quality | 10 | До apply видны counts/conflicts/errors; apply требует явного permission | Approved process direction |
| FR-014 | Повтор импорта безопасен и идемпотентен; partial failure восстанавливаем | Import & Data Quality | 10 | Fingerprint и operation IDs исключают тихой повтор; reconciliation фиксирует partial apply | Approved process direction |
| FR-015 | Единый поиск охватывает разрешённый контент и сущности | Search & Discovery | 11 | Поиск по типам/статусам; ACL фильтрация; reindex/deindex работают | Proposed |
| FR-016 | Пользователь фильтрует все девять типов узлов | Graph & Relations; Public Experience | 8, 12 | Каждый тип независимо включается/выключается | Approved |
| FR-017 | ИИ создаёт предложения, но не публикует и не изменяет канонические данные автономно | AI Assistance | 14 | Без human acceptance нет canonical write/publication | Approved |
| FR-018 | Административные, редакционные и научные действия аудируются | Administration & Audit | 5, 9, 14 | Critical event содержит actor, action, target, time, outcome и reason | Proposed |
| FR-019 | Контент имеет один канонический версионируемый источник; представления производны | Content Management | 3, 6 | Rebuild reproduces HTML/search view from same revision; round-trip test | Approved principle |
| FR-020 | Поддержать образовательные маршруты и прогресс | Learning | 13 | Path contains ordered steps and user-scoped progress | Approved scope; details Proposed |
| FR-021 | Управлять доступом на уровне действия, ресурса, состояния и назначения | Identity & Access | 5 | Server-side authorization; deny-by-default; negative tests | Proposed |
| FR-022 | Разделить технические и научно-редакционные полномочия | Identity & Access; Editorial Workflow | 5, 9 | System administrator cannot publish without separate editorial grant | Approved principle |
| FR-023 | Поддержать correction, retraction, withdrawal и emergency unpublish с историей | Editorial Workflow | 9 | Transitions require permissions, reason and audit; old revision remains traceable | Proposed |
| FR-024 | Public Experience supports stable routes, direct URLs and browser history | Public Experience | 5, 12 | Direct open, refresh, back/forward, not-found and canonical entity resolution | Proposed |
| FR-025 | Все AI suggestions сохраняют provenance и human decision | AI Assistance; Administration & Audit | 14 | Suggestion links context/source/model/scenario and accept/reject actor | Approved principle |

## 2. Нефункциональные требования

| ID | Область | Требование / критерий | Владелец | Этап | Статус |
|---|---|---|---|---|---|
| NFR-001 | Архитектура | Модульный монолит с 12 логическими модулями и документированными границами | Architecture governance | 2, 5 | Approved |
| NFR-002 | Целостность | Сущности, relations, revisions и citations сохраняют ссылочную целостность | Knowledge Core; Content; Graph | 3, 15 | Proposed |
| NFR-003 | Безопасность | Deny-by-default и server-side authorization | Identity & Access | 5, 15 | Proposed |
| NFR-004 | Изоляция | Draft/review/private данные не раскрываются public API, search, facets, cache, export | Public Experience; Search; Editorial | 5, 11, 12, 15 | Proposed |
| NFR-005 | Импорт | Quarantine, archive limits, safe paths, validation и staging | Import & Data Quality | 10, 15 | Approved process direction |
| NFR-006 | Аудит | Privileged operations имеют защищённый append-oriented audit trail | Administration & Audit | 5, 15 | Proposed |
| NFR-007 | Доступность | Целевой стандарт WCAG 2.2 AA; граф имеет list/table alternative | Public Experience; Graph | 5, 8, 12, 15 | Approved |
| NFR-008 | Доступность | Keyboard operation, visible focus, semantics/labels, contrast, reflow, error handling | Public Experience | 5, 12, 15 | Proposed |
| NFR-009 | Производительность | Latency/throughput targets устанавливаются после workload baseline | Infrastructure & Operations | 4, 15 | Open numeric targets |
| NFR-010 | Масштабирование | Стартовый deployment — модульный монолит; service split только по ADR и измеримому основанию | Architecture governance | 4, 5 | Approved principle |
| NFR-011 | Восстановление | Backup/restore, RPO/RTO определены и практически проверены до запуска | Infrastructure & Operations | 4, 15, 16 | Proposed; numeric targets Open |
| NFR-012 | Наблюдаемость | Health, structured logs, metrics, errors and projection lag доступны операторам | Infrastructure & Operations | 4, 15 | Proposed |
| NFR-013 | Переносимость | Local profile переносим; конфигурация не зависит от абсолютных локальных путей | Infrastructure & Operations | 4, 15 | Proposed |
| NFR-014 | Приватность/ИИ | Внешняя передача данных ИИ выключена по умолчанию и возможна только по allowlist | AI Assistance; Identity & Access | 14, 15 | Approved |
| NFR-015 | Качество данных | Import, merge, publication и relation changes имеют provenance | Knowledge Core; Import; Editorial; Graph | 3, 7, 9, 10 | Proposed |
| NFR-016 | Развёртывание | Цель — публичная платформа; разработка/ранняя эксплуатация могут быть локальными | Infrastructure; Identity; Public Experience | 4, 12, 16 | Approved |
| NFR-017 | Сетевые границы | Local profile loopback-only by default; privileged endpoints never exposed as public surface | Infrastructure & Operations | 4, 15 | Proposed |
| NFR-018 | Проекции | Search/graph/HTML/public read models rebuildable and version-aware | Search; Graph; Content | 6, 8, 11 | Proposed |
| NFR-019 | AI security | Model has no direct DB access; tool calls inherit user permissions; human approval before write | AI Assistance; Identity & Access | 14, 15 | Approved |
| NFR-020 | Качество архитектуры | Межмодульные зависимости и contract invariants проверяются автоматизированными architecture/contract tests | Architecture governance | 5, 15 | Proposed |

## 3. Открытые количественные и технические параметры

Не установлены: MAU/DAU и concurrent sessions; число entities/relations/documents/media; ZIP limits; p50/p95/p99 latency; throughput; index lag; availability/maintenance windows; численные RPO/RTO; audit retention; exact search languages/morphology/ranking; hosting/identity provider; конкретный content format; окончательный technology stack. Численные значения определяются после workload baseline и отдельной проверки.

## 4. Проверка и стадии

Этап 2 утверждает требования, архитектурные владельцы, методики и evidence. Этап 3 фиксирует физическую модель и ID/version invariants. Этап 4 — инфраструктуру, deployment, backup, observability и baseline. Этап 5 — core, authorization, audit и module enforcement. Этапы 6–14 реализуют функциональные области. Этап 15 даёт системное runtime evidence. Этап 16 — production readiness и запуск.

