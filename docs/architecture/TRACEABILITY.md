# HLA — матрица архитектурной трассировки

**Версия:** 1.0.0 · **Дата:** 2026-12-17  
**Статус:** Построчная трассировка требований и решений владельца.

## 1. Принципы → архитектура

| Принцип / решение | Архитектурное отражение | Документ / ADR | Проверяемое свидетельство |
|---|---|---|---|
| 9 типов узлов | Canonical typed entities и UI filters | DOMAIN_MODEL; ADR-004 | Model/schema constraints; graph tests |
| 8 групп отношений | Relation registry и универсальная relation model | DOMAIN_MODEL; ADR-002/004 | Registry validation and endpoint tests |
| Расширяемые relation types | Admin-managed controlled vocabulary | MODULE_CONTRACTS; FR-005 | Permission and type-validation tests |
| Разногласия/доказательства | Claims, arguments, evidence, provenance | DOMAIN_MODEL; WORKFLOWS | Evidence and relation integrity tests |
| 3 графовых представления | Проекции одной модели | WORKFLOWS; FR-008 | Projection equivalence and filter tests |
| Единая база знаний | Stable IDs, versions, deduplication | MODULE_CONTRACTS; ADR-003 | ID/merge/history tests |
| Канонический контент | Один versioned source, rebuildable outputs | ADR-005; FR-019 | Round-trip and projection rebuild |
| Editorial gate | State machine, roles, publication snapshot | WORKFLOWS; ADR-006/010 | Transition, permission and audit tests |
| ZIP import | Quarantine → validate → stage → preview → approve → apply → report | WORKFLOWS; ADR-007 | Archive safety, idempotency and recovery tests |
| AI assistance | Allowlist, least privilege, human approval | WORKFLOWS; SECURITY_DEPLOYMENT; ADR-008/015 | AI policy and permission tests |
| Public target/local start | Deployment profiles and trust boundaries | SECURITY_DEPLOYMENT; ADR-012 | Local exposure and public deployment tests |
| 12 module monolith | Ownership and explicit contracts | MODULE_CONTRACTS; ADR-016 | Architecture and contract tests |
| 16 stage governance | Stage gates and evidence | ROADMAP; QUALITY_AND_ACCEPTANCE | Acceptance packages and owner approvals |

## 2. Каждое функциональное требование → владелец, этап, evidence

| ID | Primary owner | Stage(s) | Verification evidence |
|---|---|---|---|
| FR-001 | Knowledge Core | 3, 5 | Stable ID rename/move and route tests |
| FR-002 | Knowledge Core | 3, 5 | Canonical registry, duplicate resolution and merge audit tests |
| FR-003 | Knowledge Core | 3, 8 | Nine-type registry and validation tests |
| FR-004 | Graph & Relations | 3, 8 | Eight-group registry and relation type tests |
| FR-005 | Administration & Audit; Graph & Relations | 5, 8 | Admin permission and endpoint constraint tests |
| FR-006 | Graph & Relations; Scientific Apparatus | 7, 8 | Published relation rationale/provenance tests |
| FR-007 | Scientific Apparatus; Graph & Relations | 7, 8 | Distinct contradiction/alternative/complementarity semantics |
| FR-008 | Graph & Relations | 8 | Same source dataset, separate projection tests |
| FR-009 | Knowledge Core; Graph & Relations | 3, 8 | Entity/relation version history tests |
| FR-010 | Knowledge Core | 3, 5 | Duplicate candidate, confirmed merge and alias resolution |
| FR-011 | Editorial Workflow | 9 | State transition and permission matrix tests |
| FR-012 | Public Experience; Editorial; Identity | 5, 9, 12 | Anonymous negative tests across API/search/facets/cache/graph |
| FR-013 | Import & Data Quality | 10 | Quarantine, preview, approval and report tests |
| FR-014 | Import & Data Quality | 10 | Fingerprint, idempotent retry, reconciliation and recovery tests |
| FR-015 | Search & Discovery | 11 | Relevance, language, filter, ACL and reindex benchmark |
| FR-016 | Graph & Relations; Public Experience | 8, 12 | Independent toggling of all nine node types |
| FR-017 | AI Assistance | 14 | No-write without approval; no autonomous publication |
| FR-018 | Administration & Audit | 5, 9, 14 | Audit completeness, access and tamper-resistance tests |
| FR-019 | Content Management | 3, 6 | Canonical revision, round-trip and deterministic rebuild |
| FR-020 | Learning | 13 | Path ordering, linked content and user-scoped progress |
| FR-021 | Identity & Access | 5 | Server-side authorization and deny-by-default tests |
| FR-022 | Identity & Access; Editorial | 5, 9 | System admin cannot publish absent editorial grant |
| FR-023 | Editorial Workflow | 9 | Correction/retraction/withdrawal/emergency state and audit tests |
| FR-024 | Public Experience | 5, 12 | Direct URL, refresh, back/forward, not-found tests |
| FR-025 | AI Assistance; Administration & Audit | 14 | Suggestion provenance and human decision records |

## 3. Каждое нефункциональное требование → владелец, этап, evidence

| ID | Primary owner | Stage(s) | Verification evidence |
|---|---|---|---|
| NFR-001 | Architecture governance | 2, 5 | Module map and architecture tests |
| NFR-002 | Knowledge Core; Content; Graph | 3, 15 | Referential integrity, revision and relation tests |
| NFR-003 | Identity & Access | 5, 15 | Authz negative tests and deny-by-default review |
| NFR-004 | Public Experience; Search; Editorial | 5, 11, 12, 15 | Draft leakage tests across all public surfaces |
| NFR-005 | Import & Data Quality | 10, 15 | Archive traversal/limit/validation tests |
| NFR-006 | Administration & Audit | 5, 15 | Audit append-only, completeness and access tests |
| NFR-007 | Public Experience; Graph | 5, 8, 12, 15 | WCAG 2.2 AA manual/automated evidence and graph alternative |
| NFR-008 | Public Experience | 5, 12, 15 | Keyboard, focus, contrast, reflow, labels and screen-reader tests |
| NFR-009 | Infrastructure & Operations | 4, 15 | Workload baseline, p95/p99 report and target comparison |
| NFR-010 | Architecture governance | 4, 5 | ADR review for any service split |
| NFR-011 | Infrastructure & Operations | 4, 15, 16 | Restore drill and measured RPO/RTO |
| NFR-012 | Infrastructure & Operations | 4, 15 | Health/logs/metrics and alert tests |
| NFR-013 | Infrastructure & Operations | 4, 15 | Reproducible local setup and portability test |
| NFR-014 | AI Assistance; Identity | 14, 15 | Default-deny outbound AI and allowlist tests |
| NFR-015 | Knowledge; Import; Editorial; Graph | 3, 7, 9, 10 | Provenance completeness tests |
| NFR-016 | Infrastructure; Public Experience | 4, 12, 16 | Local and public deployment profile validation |
| NFR-017 | Infrastructure & Operations | 4, 15 | Port/interface exposure scan and network policy tests |
| NFR-018 | Search; Graph; Content | 6, 8, 11 | Rebuild, stale-version and projection consistency tests |
| NFR-019 | AI Assistance; Identity | 14, 15 | No direct DB credentials, permission inheritance and human approval |
| NFR-020 | Architecture governance | 5, 15 | Automated dependency rule and contract test suite |

## 4. Этап 1 findings → архитектурные меры

| Finding | Архитектурное следствие | Этапы | Ограничение |
|---|---|---|---|
| HLA-DEF-001: все статьи открывают одну статью | Stable article ID, route resolver, direct URL/not-found | 5, 6, 12, 15 | Не исправлено в прототипе |
| HLA-DEF-002: выбор главы не влияет на содержимое | Canonical chapter ID и resolver | 3, 6, 12, 15 | Отдельный runtime тест не подтверждён |
| HLA-DEF-003: риск неполного Markdown export | Canonical content model и round-trip | 3, 6, 15 | Не означает фактическую потерю данных |
| HLA-DEF-004: Markdown/HTML дублируются | Один source, versioned projections | 3, 6 | Не означает, что миграция выполнена |
| HLA-DEF-005: риск небезопасного HTML insertion | Sanitize-before-render, CSP, security tests | 5, 6, 15 | XSS не воспроизведён |
| HLA-DEF-006: неполная URL/history | Route contract, deep links, browser history | 5, 12, 15 | Не исправлено |
| HLA-DEF-007: ограниченный поиск | Unified typed index and search | 11, 15 | Не реализовано |
| HLA-DEF-008: крупные монолитные файлы | Domain module boundaries and dependency tests | 5, 15 | Не требует микросервисов |
| HLA-DEF-009: несогласованные версии | App/content/schema/import version policy | 3, 6, 10, 15 | Не исправлено в прототипе |
| HLA-SCOPE-001: граф-заглушка | Полноценный граф и фильтры | 3, 8, 12, 15 | Planned scope |
| HLA-SCOPE-002: обучение-заглушка | Learning paths, steps and progress | 3, 13, 15 | Planned scope |
| HLA-SCOPE-003: исследования-карточки | Research/source records and workflows | 6, 7, 11, 12, 15 | Planned scope |

## 5. Риски и контроль

| Риск | Контроль | Требования |
|---|---|---|
| Прототип принят за готовую платформу | Явно разделять baseline/target и stage gates | All |
| Потеря данных при миграции | Canonical content, import preview, round-trip | FR-013/019; NFR-002 |
| Нестабильные/дублирующиеся ID | Stable ID, unique constraints, merge audit | FR-001/002/010 |
| Неопределённые permissions | RBAC/permissions matrix, deny-by-default, separation | FR-021/022; NFR-003/004 |
| Неполная эпистемическая трассировка | Provenance, rationale, source/evidence links | FR-006/007; NFR-015 |
| Runtime/accessibility/security дефекты | Automated + manual test strategy | NFR-003/007/008 |
| Преждевременный выбор стека | ADR-009 open until evaluation | NFR-009/013 |
| Backup/recovery gaps | Restore drills, measured SLO/RPO/RTO | NFR-011/012 |

## 6. Статус открытых технических решений

| Область | Статус | Условие закрытия |
|---|---|---|
| Technology stack | Open (ADR-009) | Compatibility, local-first, security, maintainability evaluation |
| Canonical content format | Open (ADR-005 format) | Editor, round-trip, structure, links, migration comparison |
| Identity provider/session/MFA | Open (ADR-010 detail) | Threat model, deployment profile and usability review |
| Search engine | Open (ADR-011 engine) | Language relevance, ACL and workload benchmark |
| Numeric SLO/RPO/RTO | Open (ADR-013 values) | Workload/resource baseline and recovery tests |
| Hosting/provider | Open | Deployment and cost/operations review; public target remains accepted |
| Epistemic enum values | Open detail | Scientific semantics review and test examples |

## 7. Ограничения evidence

Архитектурные диаграммы и требования являются проектными свидетельствами, не runtime proof. Этап 1 accepted с сохранением дефектов/ограничений прототипа. Будущие security, accessibility, performance, import, backup и recovery проверки остаются задачами соответствующих этапов.

