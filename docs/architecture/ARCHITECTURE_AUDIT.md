# AZH — архитектурный аудит этапа 2

**Документ:** AZH-ARCH-AUDIT  
**Версия:** 0.1.0  
**Дата:** 2026-12-17  
**Статус:** Предварительный аудит первого draft; этап 2 не принят

## 1. Итог

Первый draft содержит системные границы, 12 предлагаемых модулей, концептуальную модель знаний, редакционный и импортный потоки, шесть Mermaid-диаграмм, 20 FR, 15 NFR, ADR-001..015 и матрицу трассировки.

Комплект пока не готов к архитектурной приёмке. Причины: недостаточно определены владение данными и контракты модулей; модель знаний требует точной семантики; трассировка неполна; статусы Approved/Proposed/Open требуют нормализации; несколько проектных документов содержат устаревший статус этапа 1; часть открытых решений не имеет критериев закрытия.

Программирование не начинать.

## 2. Проверка комплектности

| Область | Результат | Замечание |
|---|---|---|
| System context и границы | Частично | Акторы и внешние системы названы; trust boundaries не размечены по потокам |
| Логические слои | Соответствует как baseline | Модульный монолит и направление зависимостей описаны |
| Доменные модули | Частично | Ответственности названы, но ownership данных и контракты не определены |
| Модель знаний | Частично | Требуется разграничить узлы, claims, evidence, sources, relations и provenance |
| Редакционный процесс | Частично | Нет полной матрицы переходов, ролей, appeal, correction/retraction |
| Импорт | Частично | Не определены atomicity, rollback, idempotency и partial failure |
| Поиск | Частично | Не определены ACL filtering, freshness, deletion и reindex semantics |
| AI | Частично | Нужны permission inheritance, data minimization и prompt-injection boundaries |
| Security/privacy | Частично | Нет threat model и abuse cases |
| Deployment/operations | Частично | Topology и network exposure открыты |
| Диаграммы | Частично | Шесть диаграмм есть; не хватает module ownership, sequence и trust-boundary views |
| Requirements | Частично | 20 FR и 15 NFR; ряд критериев недостаточно проверяем |
| ADR | Частично | Часть статусов смешивает утверждённый принцип и предложенную реализацию |
| Traceability | Частично | Групповые диапазоны и неполные связи; нет полного evidence mapping |

## 3. Findings

### ARCH-FND-001 — Владение данными и модульные контракты недостаточно определены
**Severity:** High · **Status:** Open

Для каждого модуля отсутствуют формальные owned entities, команды/запросы, публичные application ports, события, инварианты, транзакционные границы, правила доступа к данным других модулей и запрет циклических зависимостей.

**Риск:** модульный монолит останется каталогом папок, а не архитектурой с enforceable boundaries.

**Исправление:** Module Contract Matrix и dependency rules. Модуль не читает и не изменяет таблицы другого модуля напрямую; взаимодействие через явные application contracts. Не вводить event bus как обязательную инфраструктуру без доказанной необходимости.

### ARCH-FND-002 — Концептуальная модель знаний требует точной семантики
**Severity:** High · **Status:** Open

Девять типов узлов утверждены, однако Claim, Hypothesis, Argument, Evidence и Source используются как будто это отдельные физические сущности или подтипы. Нельзя подменять утверждённую таксономию дополнительными типами узлов.

Нужно разделить: узел графа (один из девяти типов); утверждение/гипотезу как предметный объект внутри утверждённой группы; аргумент и доказательство внутри типа «Аргументы и доказательства»; источник/исследование как утверждённый тип; Relation как самостоятельную запись связи; provenance и rationale как метаданные или связанные записи научного аппарата.

**Исправление:** концептуальная ER-модель и словарь терминов с cardinality, lifecycle и примерами. Физическую схему оставить этапу 3.

### ARCH-FND-003 — Трассировка требований неполна
**Severity:** High · **Status:** Open

Матрица группирует FR-001..010 и NFR-003..006 диапазонами. Название Scientific Apparatus не совпадает с Epistemic & Scientific Apparatus в каталоге модулей. Нет полной цепочки: approved principle → requirement → module owner → interface/dependency → stage → acceptance evidence.

**Исправление:** одна строка на каждое FR/NFR и единые имена модулей.

### ARCH-FND-004 — Нормализация статусов Approved / Proposed / Open
**Severity:** High · **Status:** Open

FR-001 имеет Proposed, хотя принцип устойчивых ID отражён как утверждённый. FR-002 может формулировать сильнее утверждённый принцип единой базы. FR-012..014 и FR-018 полезны, но остаются Proposed. ADR-005 корректно отделяет принцип единой базы от выбора канонического формата контента. ADR-006/007 должны различать Approved principle/scope и Proposed mechanics.

**Исправление:** ввести decision_status и requirement_maturity; технический критерий не становится утверждённым автоматически из-за утверждения общего принципа.

### ARCH-FND-005 — ADR не фиксируют полный decision record
**Severity:** Medium/High · **Status:** Open

Для Proposed/Open ADR отсутствует единый шаблон с альтернативами, последствиями, trade-offs, зависимостями, критериями пересмотра и точным вопросом владельцу.

**Исправление:** полноценные записи ADR и ADR-016 по модульным границам. Не закрывать ADR-009..015 без анализа и явного решения.

### ARCH-FND-006 — Локальный режим и сетевые границы недостаточно связаны
**Severity:** High · **Status:** Open

В проверенном наборе AZH документов конкретное решение о deployment topology не подтверждено; нельзя переносить operational decisions других проектов. ADR-012 корректно оставлен Open. Нужно выбрать local/private-only, private network/VPN или публичный сайт с защищённой административной зоной; определить backup location и outbound connections.

**Исправление:** варианты deployment и trust-boundary diagrams; затем решение владельца. Не считать Docker или облако утверждёнными.

### ARCH-FND-007 — Редакционный workflow неполон
**Severity:** Medium/High · **Status:** Open

Не определены resubmission, withdraw, reject, appeal, correction/retraction, conflict of interest, reviewer anonymity, version freeze и emergency unpublish.

**Исправление:** state-transition matrix и permissions matrix с audit events.

### ARCH-FND-008 — Импорт и производные представления требуют инвариантов
**Severity:** Medium/High · **Status:** Open

Не определены atomicity, rollback, retry/idempotency, duplicate resolution, partial failure, malware scanning, archive bomb limits, encoding и import manifest. Для поисковых/HTML-проекций нет rebuild/stale-state semantics.

**Исправление:** import state machine, error taxonomy, commit boundary, recovery behavior и projection/index rebuild contract.

### ARCH-FND-009 — Требования к качеству недостаточно измеримы
**Severity:** Medium · **Status:** Open

Нет baseline-процедуры и методики выбора SLO. WCAG 2.2 AA предложен, но ADR-014 открыт. Нет threat model и security acceptance checklist.

**Исправление:** определить методику и пороги до реализации; не придумывать SLO без workload assumptions.

### ARCH-FND-010 — Согласованность проектных статусов нарушена
**Severity:** Medium · **Status:** Open

DEFECT_REGISTER.md утверждает, что этап 1 остаётся In Progress. BACKLOG.md содержит устаревшие статусы этапа 1 и AZH-AUD-010 Ready for owner acceptance. Это противоречит STAGE_01_ACCEPTANCE.md, ROADMAP.md и PROJECT_STATE.md.

**Исправление:** синхронизировать статусы, не меняя статусы findings и не объявляя их исправленными.

### ARCH-FND-011 — Нет единого управления версиями документов
**Severity:** Medium · **Status:** Open

PROJECT_STATE.md содержит повторную нумерацию разделов; DEFECT_REGISTER.md — повторный раздел 6 и устаревший текст о статусе этапа. Требуется единая версия, дата, статус, change log и проверка внутренних ссылок.

**Исправление:** нормализовать структуру ключевых документов.

## 4. Рекомендованная модульная декомпозиция

Предлагается сохранить 12 логических модулей как рабочую гипотезу:

1. Identity & Access — аккаунты, роли, permissions, сессии.
2. Knowledge Core — канонические ID, registry сущностей, lifecycle, merge, версии.
3. Content Management — книги, главы, статьи, content revisions.
4. Epistemic & Scientific Apparatus — claims/hypotheses, аргументы, доказательства, источники, citations, evidence assessment.
5. Graph & Relations — relation type registry, relation lifecycle, validation, graph projections.
6. Editorial Workflow — submissions, reviews, assignments, decisions, publication gate.
7. Import & Data Quality — ingestion, staging, mapping, validation, reconciliation, import report.
8. Search & Discovery — indexing, query, facets, ranking, ACL-aware filtering.
9. Learning — learning paths, steps, progress, curated sequences.
10. AI Assistance — AI jobs, tool permissions, suggestions, review, provenance.
11. Public Experience — public read models, navigation, accessible graph/search/content views.
12. Administration & Audit — controlled taxonomies/settings, audit events, operational admin functions.

Предлагаемые правила ownership:
- Knowledge Core владеет identity/lifecycle сущностей, но не предметным содержимым.
- Content Management владеет телом и версиями контента.
- Epistemic & Scientific Apparatus владеет научными объектами и их семантикой.
- Graph & Relations владеет отношениями и справочником типов, но не сущностями-концами.
- Editorial Workflow владеет submission/review/decision; публикация вызывает операции владельца контента/сущности.
- Search & Discovery владеет только производными индексами.
- Public Experience — read-only потребитель публичных read models.
- AI Assistance не имеет обходного доступа к БД и не публикует самостоятельно.
- Administration & Audit не получает научных полномочий только из-за системной роли.
- Learning владеет учебными маршрутами, ссылаясь на канонические сущности.

## 5. Рекомендуемые решения владельца

1. Утвердить или изменить 12 модулей и их ответственность (ADR-016).
2. Утвердить module ownership и запрет прямого cross-module table access.
3. Утвердить концептуальную семантику графовых узлов и отношений без физической схемы.
4. Выбрать deployment/network access direction (ADR-012).
5. Утвердить принцип канонического контента либо отложить формат (ADR-005).
6. Утвердить разделение технического администрирования и научной публикации (ADR-010).
7. Утвердить методику измерения SLO/RPO/RTO, оставив численные значения до получения baseline.
8. Утвердить accessibility target (ADR-014) и AI data governance (ADR-015), либо отложить с блокирующими ограничениями.

## 6. Обязательные исправления до повторного аудита

- [ ] Устранить устаревшие статусы этапа 1.
- [ ] Нормализовать Approved / Proposed / Open.
- [ ] Добавить module ownership и module contract matrix.
- [ ] Уточнить словарь node / claim / argument / evidence / source / relation / provenance.
- [ ] Построить построчную FR/NFR traceability.
- [ ] Добавить sequence/data-flow диаграммы для editorial, import, graph, search indexing и AI suggestion.
- [ ] Добавить trust-boundary/security diagram.
- [ ] Детализировать редакционные состояния и права.
- [ ] Уточнить import failure/recovery semantics.
- [ ] Привести ADR к полноценному шаблону; создать ADR-016.
- [ ] Проверить ссылки, разделы, версии и change log.

## 7. Результат

Архитектурный draft не принят. Это не отказ от предложенной архитектуры, а перечень конкретных исправлений и решений. Владелец рассматривает OWNER_DECISIONS.md; затем спецификация и ADR обновляются и проходят повторный аудит. До закрытия этапа 2 программирование не начинать.


## Дополнение 2026-12-17 — решение владельца

Владелец принял DEC-01..DEC-12, включая модульные границы, ownership, семантику графа, канонический контент как принцип, separation of duties, методику качества, WCAG 2.2 AA, AI governance, import process и политику выбора поиска. DEC-05 принят с уточнением: целевая модель — публичная платформа (C), локальное размещение допустимо на этапе разработки и ранней эксплуатации.

Это закрывает блок ожидания решений владельца, но **не закрывает автоматически ARCH-FND-001..011**. Findings остаются открытыми до документальной проработки, согласования спецификаций и повторной проверки. В частности, требуется детализация контрактов, модели данных (без преждевременной физической схемы), построчной трассировки, trust boundaries, редакционных переходов, import recovery, измеримых NFR и согласованности документов. Этап 2 остаётся In Progress; программирование не начинать.
