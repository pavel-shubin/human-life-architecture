# AZH — реестр архитектурных решений (ADR)

**Версия:** 1.2.1  
**Дата:** 2026-12-18

ADR отделяют решения владельца от технических предложений. Accepted означает подтверждённое решение в указанной области; детали, прямо отложенные до последующих этапов, сохраняют Proposed/Open статус.

| ID | Тема | Статус | Краткое содержание |
|---|---|---|---|
| ADR-001 | Архитектурный стиль | Accepted | Модульный монолит |
| ADR-002 | Единое хранилище графа | Accepted | PostgreSQL и универсальные relations; без отдельной graph DB на старте |
| ADR-003 | Канонические сущности и ID | Accepted principle | Централизованные сущности, стабильные ID, дедупликация и версии |
| ADR-004 | Графовая таксономия | Accepted | 9 типов узлов, 8 групп отношений, расширяемый справочник типов |
| ADR-005 | Контент и представления | Accepted principle / format Open | Один канонический источник с версиями; формат выбирается после проверки |
| ADR-006 | Редакционная публикация | Accepted principle / details Proposed | Публикация под контролем назначенных редакционных полномочий |
| ADR-007 | ZIP-импорт | Accepted scope and process direction | Quarantine → validate → stage → preview → approval → apply → report |
| ADR-008 | ИИ и человеческий контроль | Accepted | ИИ — помощник, не автономный научный издатель |
| ADR-009 | Технологический стек | Open | Next.js/React/TypeScript/PostgreSQL/Markdown/JSON/PG FTS/Cytoscape/Docker — кандидаты |
| ADR-010 | Auth и permissions | Accepted principle / provider Open | Разделение технических и научно-редакционных полномочий; провайдер и детали сессий открыты |
| ADR-011 | Поиск | Accepted evaluation policy / engine Open | PostgreSQL FTS — кандидат до языковых и нагрузочных тестов |
| ADR-012 | Deployment topology | Accepted target and phased direction | Цель — публичная платформа; начальная разработка/эксплуатация локально допустима |
| ADR-013 | Backup/observability/SLO | Accepted methodology / numeric targets Open | Методика и метрики приняты; численные цели после baseline |
| ADR-014 | Accessibility target | Accepted | WCAG 2.2 AA; доступная альтернатива графу |
| ADR-015 | AI data governance | Accepted | Внешняя передача выключена по умолчанию; allowlist и человеческое подтверждение |
| ADR-016 | Доменные границы и ownership модулей | Accepted | 12 логических модулей; ownership и явные межмодульные контракты |
| ADR-017 | Версионируемые каталоги ролей и разрешений | Accepted | Роли/permissions — immutable versioned reference catalogs, не lifecycle aggregates |
| ADR-018 | IAM grants, policies и scopes | Accepted | Точные version pins, global/module/resource scopes, синхронный fail-closed enforcement; Superseded/Retired semantics приняты |

## Формат ADR

Каждый ADR содержит: контекст; решение; статус; альтернативы; последствия; риски; требования; затронутые модули; дату/автора; ссылки на связанные ADR и спецификации. Принятое решение меняется только новым ADR и при необходимости явным согласием владельца.

## ADR-012 — Целевая публичная платформа и локальный начальный deployment

**Статус:** Accepted (решение владельца от 2026-12-17).

**Контекст:** AZH предназначена для публичного научно-образовательного использования, однако начальная разработка и ранняя эксплуатация не должны требовать расходов на облачную инфраструктуру.

**Решение:** целевой deployment — публичная платформа с защищённой административной/редакционной зоной (вариант C). На этапах разработки и ранней проверки допустимо локальное размещение. Локальный deployment не меняет целевую модель доступа.

**Альтернативы:** A — исключительно локальная/private-only система; B — закрытая сеть/VPN; C — публичная платформа с защищёнными внутренними зонами. Выбран C как целевая модель, локальный режим — как начальная фаза.

**Последствия:** архитектура должна разделять публичные и привилегированные поверхности, предусматривать authentication/authorization, TLS, secrets management, audit, backup и управляемое включение внешних соединений. Локальная инсталляция не должна быть публично доступна по умолчанию. Конкретная инфраструктура и provider остаются открытыми.

## ADR-016 — Доменные границы и ownership модулей

**Статус:** Accepted (решение владельца от 2026-12-17).

**Решение:** принять 12 логических модулей: Identity & Access; Knowledge Core; Content Management; Epistemic & Scientific Apparatus; Graph & Relations; Editorial Workflow; Import & Data Quality; Search & Discovery; Learning; AI Assistance; Public Experience; Administration & Audit. Все модули входят в один модульный монолит.

Каждый модуль является владельцем своих доменных данных и инвариантов. Другие модули используют явные application contracts и не читают/изменяют таблицы владельца напрямую. Производные индексы и read models не являются источником истины. Циклические зависимости запрещены. Синхронные application ports — базовый механизм; event bus не вводится без обоснованной необходимости.

**Альтернативы:** укрупнить или разделить модули; отказаться от строгого ownership. Выбран вариант 12 модулей с ownership.

**Последствия:** нужны contract tests, архитектурные проверки зависимостей и документирование транзакционных границ. Физические таблицы, API и точные схемы остаются предметом последующих проектных этапов.

## Остальные ADR и открытые технические детали

ADR-001..008 сохраняют утверждённые принципы и scope. ADR-005 не фиксирует формат канонического контента. ADR-009 остаётся Open: предварительный стек не утверждён. ADR-010 фиксирует separation of duties, но конкретный identity provider, session model и полная permissions matrix требуют детализации. ADR-011 не выбирает поисковый движок до тестов. ADR-013 оставляет численные SLO/RPO/RTO до baseline. ADR-014 и ADR-015 приняты в соответствии с DEC-08/09.


## ADR-009 — Технологический стек

**Статус:** Open — конкретный стек не утверждён.

**Контекст:** продукт должен поддерживать локальную разработку и начальную эксплуатацию, модульный монолит, проверяемую работу с контентом и знаниями, доступность, безопасность и переносимость.

**Решение:** не утверждать конкретные технологии до сравнительной оценки. Кандидаты из раннего draft (Next.js/React/TypeScript, PostgreSQL, Markdown/JSON, PostgreSQL FTS, Cytoscape.js, Docker/Compose, CI/CD) остаются кандидатами, а не обязательным стеком.

**Альтернативы:** зафиксировать весь предварительный стек сейчас; выбирать компоненты по отдельности после требований; отложить все технические решения до этапа 4. Предпочтён поэтапный выбор по компонентам на этапах 3–4.

**Критерии оценки:** local-first compatibility, security support, portability, accessibility, maintainability, ecosystem maturity, operational complexity, licensing/cost, testability, migration path.

**Последствия:** архитектура не зависит от конкретного framework/provider; конкретные версии и совместимость фиксируются в ADR и техническом baseline до реализации.

## ADR-010 — Идентификация, полномочия и separation of duties

**Статус:** Accepted principle; identity provider, session/MFA implementation и точная permissions matrix Open.

**Контекст:** публичная платформа должна отделять анонимный доступ к опубликованным материалам от пользовательских, редакционных и административных операций.

**Решение:** deny-by-default; серверная проверка permissions на каждой защищённой операции; права учитывают action/resource/state/assignment. Техническое администрирование не даёт автоматически редакционных и научных полномочий. Рецензирование, решение и публикация разделены по полномочиям.

**Альтернативы:** единая административная роль с полным доступом; только грубая RBAC без resource checks; scoped permissions с separation of duties. Принят последний подход.

**Последствия:** требуется явная permissions matrix, проверка конфликтов интересов, аудит выдачи прав и negative authorization tests. Провайдер идентификации, MFA и session model выбираются после threat model и deployment profile.

## ADR-017 — Версионируемые каталоги ролей и разрешений

**Статус:** Accepted by owner — 2026-12-18.

**Контекст:** физическая модель содержала `iam.role` и `iam.permission` со state-полями, но без lifecycle aggregate allowlist. Необходимо различить изменение конфигурации полномочий и lifecycle пользовательских назначений.

**Решение:** `iam.role` и `iam.permission` являются версионируемыми configuration reference catalogs, а не самостоятельными lifecycle aggregates. Stable `code` идентифицирует логическую запись; каждая версия — отдельная неизменяемая запись с `(code, version_no)`. Конфигурационные состояния Draft/Active/Deprecated/Retired управляют пригодностью версии и не образуют state machine агрегата. Для каждого code одновременно активна не более одной версии. Изменение роли, включая состав разрешений, создаёт новую версию роли. Состав `role_permission` привязан к конкретной версии роли и точным версиям разрешений; не допускается неявное следование latest. Исторические версии сохраняются. Deprecated/Retired версии не используются для новых назначений, но остаются разрешимыми для истории и аудита. `access_grant` отдельно фиксирует target version; отзыв grant — отдельная команда.

**Альтернативы:** неизменяемые словари без версий; самостоятельные lifecycle aggregates ролей/permissions; выбранная версия — versioned configuration catalogs.

**Последствия:** role/permission исключены из `iam.state_transition` aggregate_kind allowlist. Требуются immutable version records, controlled activation, audit trail, explicit grant version pinning and contract tests. Это решение не выбирает identity provider и не завершает permissions matrix, scopes, delegation, MFA или policy semantics.

**Связанные документы:** PHYSICAL_DATA_MODEL.md §4.1/§21.1; PHYSICAL_DATA_DICTIONARY.md I-03/I-04; PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md LSM-XW-001; ADR-010.

## ADR-018 — IAM-02: прямые назначения, политики и области доступа

**Статус:** Accepted by owner — 2026-12-18 (IAM-02-OPEN-01..06).

**Решение:** access_grant pins exact role/permission version; policy_assignment pins exact policy version; no implicit latest. Scope taxonomy is exactly global (NULL ref), module (registered module code), resource (owner-resolved typed reference); organization/group/tenant scope excluded. valid_from inclusive, valid_until exclusive, NULL upper bound means no scheduled end; expiry checked synchronously at every authorization request. Domain workflow approval never creates IAM grant/assignment implicitly; only explicit IAM commands mutate IAM aggregates. Deny overrides allow; all applicable mandatory constraints must pass; priority cannot override deny. Policy assignment applies constraints, never grants a permission. Revocation/account/session disablement/expiry are enforced synchronously at the authorization boundary; async events only invalidate downstream projections/caches.

**Дополнительно принято владельцем (IAM-02-OPEN-06):** Superseded запрещает новые назначения, сохраняя действующие назначения, закреплённые за точной версией; Retired немедленно отключает политику для всех запросов, включая действующие назначения, и требует fail-closed до явной замены или отзыва. Автоматическое переназначение/миграция версий запрещено.

**Ограничения:** service-principal identity remains excluded pending an IAM-owned stable identity registry (TR-OPEN-004). Exact capability/role matrix, delegation, COI, emergency/MFA and EVT-OPEN-006 implementation boundary remain open. No runtime enforcement is claimed.

**Связанные документы:** IAM_ACCESS_CONTROL_MODEL.md 0.3.3; PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_DATA_DICTIONARY.md 0.13.7; PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md 0.11.10; PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5; PHYSICAL_EVENT_CONTRACTS.md 1.1.6; MODULE_CONTRACTS.md 1.0.6; WORKFLOWS.md 1.0.5.

## ADR-011 — Поисковый движок

**Статус:** Accepted evaluation policy; engine selection Open.

**Контекст:** поиск должен охватывать типизированные сущности и контент, поддерживать языки, фильтры и ACL, не становясь источником истины.

**Решение:** индекс производный, version-aware, ACL-aware, deindexable и rebuildable. PostgreSQL FTS остаётся кандидатом до языкового и нагрузочного тестирования.

**Альтернативы:** PostgreSQL FTS; отдельный поисковый движок; гибрид. Выбор выполняется по benchmark.

**Критерии:** качество морфологии/токенизации для требуемых языков, ranking, synonyms, facets, ACL filtering, index freshness, deletion, rebuild, resource/operations cost.

**Последствия:** смена поискового движка не меняет каноническую модель знаний; результаты и facets обязаны соблюдать visibility policy.

## ADR-013 — Эксплуатационные цели, backup и observability

**Статус:** Accepted methodology; numeric SLO/RPO/RTO Open до baseline.

**Контекст:** цели производительности и восстановления зависят от объёма данных, workload, оборудования и допустимого риска.

**Решение:** определить сценарии нагрузки и измерять p50/p95/p99, throughput, error rate, CPU/memory/DB utilization, index lag. Численные SLO, RPO и RTO утверждать после baseline. Backup считается проверенным только после restore drill.

**Альтернативы:** произвольные числа до измерений; отсутствие целевых показателей; baseline-first measurement. Принят baseline-first.

**Последствия:** этап 4 формирует измеримую среду; этапы 15/16 проводят нагрузочные и recovery tests. Backup location/provider остаётся открытым.

## ADR-014 — Accessibility target

**Статус:** Accepted — WCAG 2.2 AA.

**Контекст:** платформа содержит сложные графовые и научные представления, которые должны быть доступны не только визуально.

**Решение:** WCAG 2.2 AA — целевой стандарт проектирования и проверки. Граф должен иметь доступное list/table представление и клавиатурное управление.

**Альтернативы:** WCAG 2.1 AA; WCAG 2.2 AA; без формального target. Принят WCAG 2.2 AA.

**Последствия:** требования учитываются в компонентах, маршрутах и графовых интерфейсах; формальная проверка проводится на этапах 5, 8, 12 и 15. Принятие target не означает текущую сертификацию.

## ADR-015 — Управление данными ИИ

**Статус:** Accepted.

**Контекст:** ИИ может помогать с поиском, извлечением, классификацией и черновиками, но контент может включать закрытые редакционные и персональные данные.

**Решение:** внешняя передача данных выключена по умолчанию. Включение возможно только для allowlisted provider/scenario/data class с минимизацией контекста и определённой retention policy. AI использует ограниченные tools и permissions пользователя; прямой доступ к БД запрещён. Любая запись требует human approval; автономная публикация запрещена.

**Альтернативы:** разрешить внешнюю передачу по умолчанию; запретить ИИ полностью; controlled allowlist. Принят controlled allowlist.

**Последствия:** необходимы data classification, audit, prompt-injection controls, permission inheritance и тесты утечки данных. Конкретные providers остаются Open.


## ADR-018 — IAM-02: grants, policies and scopes

**Status:** Accepted by owner — IAM-02-OPEN-01..06, 2026-12-18. See [ADR-018-IAM-GRANTS-POLICIES-AND-SCOPES.md](ADR-018-IAM-GRANTS-POLICIES-AND-SCOPES.md).


## P-07 evidence scope — 2026-12-18

ADR-009, ADR-010 and ADR-011 remain normative decision sections in this registry; separate ADR files are not required for their existence. ADR-009 remains Open for component-wise technology selection; ADR-010 retains accepted security principles while the exact capability/role matrix and identity/session/MFA provider remain Open; ADR-011 retains the accepted evaluation policy while the search engine remains Open. P-07 evidence and execution status are tracked in docs/data-model/P07_EVIDENCE_GATE_REGISTER.md. No candidate technology is selected by this registry update.