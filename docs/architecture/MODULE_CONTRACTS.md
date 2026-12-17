# AZH — границы и контракты доменных модулей

**Версия:** 0.1.0-draft  
**Дата:** 2026-12-17  
**Статус:** Proposed; подлежит решению владельца DEC-01/DEC-02  
**Принцип:** один модульный монолит; модули не являются отдельными сервисами

## 1. Общие правила

1. У каждого доменного модуля есть единственный владелец своих доменных записей, инвариантов и lifecycle.
2. Другие модули не выполняют прямые записи в таблицы владельца и не обходят его application/domain operations.
3. Взаимодействие происходит через явные application commands/queries/ports. Межмодульные события применяются только там, где нужны асинхронность или устойчивое распространение изменений; event bus не является обязательным условием.
4. Presentation не обращается к хранилищу напрямую. Domain не зависит от UI, SQL, AI provider или renderer.
5. Производные индексы и read models не являются источниками истины и должны перестраиваться из канонических данных.
6. Циклические зависимости между модулями запрещены. Общие типы должны быть минимальными и не превращаться в общий изменяемый домен.
7. Транзакционная граница по умолчанию — операция одного модуля. Межмодульные процессы проектируются как orchestrated workflow с идемпотентностью и аудитом; распределённые транзакции не предполагаются.

## 2. Module Contract Matrix

| Модуль | Владеет данными | Основные операции/контракт | Зависит от | Не имеет права |
|---|---|---|---|---|
| Identity & Access | User, Role, Permission, Session, Membership | authenticate, authorize, grant/revoke, session lifecycle | — | Назначать научные решения или публиковать материалы |
| Knowledge Core | CanonicalEntity identity, stable IDs, entity lifecycle, merge records, identity-level versions | register, resolve, identify duplicate candidates, merge, retire | Identity & Access | Владеть телом статей, scientific review или graph relation semantics |
| Content Management | Book/Chapter/Article content body, content revisions, content metadata | create/edit/revise/read content, render canonical content projection | Knowledge Core, Identity & Access | Создавать дублирующие entity identities или самостоятельно публиковать без editorial gate |
| Epistemic & Scientific Apparatus | Claim/Hypothesis domain records, Argument, Evidence, Source/Citation records, assessment rationale | register claim, attach argument/evidence/source, assess support, preserve provenance | Knowledge Core, Identity & Access | Изменять relation registry или обходить editorial permissions |
| Graph & Relations | Relation, RelationType, RelationGroup configuration, relation validation and graph projections | create/update/retire relation, validate endpoints, query graph projections | Knowledge Core, Epistemic & Scientific Apparatus, Identity & Access | Создавать/удалять канонические endpoint entities или менять content body |
| Editorial Workflow | Submission, Assignment, Review, EditorialDecision, publication state machine | submit, assign, review, request changes, approve/reject, publish/unpublish decision | Identity & Access, Content Management, Knowledge Core, Epistemic & Scientific Apparatus | Менять содержание без вызова owning module; давать системному администратору научные полномочия |
| Import & Data Quality | ImportJob, ImportManifest, StagingRecord, ImportIssue, reconciliation decisions | quarantine, inspect, validate, stage, preview, reconcile, apply, report | Knowledge Core, Content Management, Epistemic & Scientific Apparatus, Graph & Relations, Editorial Workflow | Автоматически публиковать или незаметно перезаписывать канонические данные |
| Search & Discovery | SearchDocument/index metadata, query configuration, ranking configuration | index, reindex, query, facets, invalidate stale docs | Knowledge Core, Content Management, Epistemic & Scientific Apparatus, Graph & Relations, Identity & Access | Быть источником канонического содержания; возвращать результаты в обход ACL |
| Learning | LearningPath, LearningStep, curation, learner progress | create path, order steps, resolve linked entities, track progress | Knowledge Core, Content Management, Identity & Access | Дублировать содержание или менять научные сущности |
| AI Assistance | AIJob, ToolInvocation, Suggestion, AI provenance and review state | propose, extract, classify, summarize, request human approval | Identity & Access, Knowledge Core, Content Management, Epistemic & Scientific Apparatus, Audit | Иметь прямой DB write, обходить permissions, автономно merge/publish |
| Public Experience | Public read models/view models, navigation state | render public pages, accessible search/graph views | Search & Discovery, Content Management, Knowledge Core, Graph & Relations, Learning | Владеть первичными доменными записями или читать drafts |
| Administration & Audit | AuditEvent, controlled SystemSetting, administrative taxonomy governance | inspect audit, manage allowed settings, administer taxonomy permissions | Identity & Access; ports of domain modules | Подменять доменные правила или наделять техническую роль научной властью |

## 3. Принципы межмодульных потоков

- Content Management запрашивает stable entity identity у Knowledge Core; не создаёт собственный конкурирующий ID.
- Editorial Workflow управляет submission/review/decision, но изменение тела выполняет Content Management, а изменение научного объекта — соответствующий owning module.
- Graph & Relations проверяет source/target IDs через Knowledge Core и семантические ограничения профильных модулей.
- Import & Data Quality сначала пишет только в staging. После подтверждения вызывает команды owning modules; публикация остаётся отдельным редакционным действием.
- Search & Discovery получает изменения из канонических модулей и строит индекс. При сбое индекс можно перестроить; потеря индекса не означает потерю исходных данных.
- AI Assistance получает только разрешённый контекст через application ports и создаёт Suggestion. Принятие предложения инициирует обычную команду owning module с повторной авторизацией и аудитом.
- Public Experience использует опубликованные read models и не получает доступ к внутренним черновикам.
- Administration & Audit предоставляет аудит и конфигурационные сценарии, но не отменяет доменные инварианты.

## 4. Предварительные диаграммы зависимостей

```mermaid
flowchart TB
  UI[Presentation] --> APP[Application Use Cases]
  APP --> ID[Identity & Access]
  APP --> KC[Knowledge Core]
  APP --> CM[Content Management]
  APP --> ES[Epistemic & Scientific Apparatus]
  APP --> GR[Graph & Relations]
  APP --> EW[Editorial Workflow]
  APP --> IM[Import & Data Quality]
  APP --> SD[Search & Discovery]
  APP --> LE[Learning]
  APP --> AI[AI Assistance]
  APP --> AD[Administration & Audit]
  APP --> PE[Public Experience]
  INFRA[Infrastructure Adapters] -. implements ports .-> APP
```

```mermaid
flowchart LR
  IM[Import staging] -->|approved apply commands| OWN[Owning domain modules]
  OWN -->|committed changes| IDX[Search index projection]
  OWN -->|published state| PUB[Public read models]
  AI[AI suggestion] -->|human accepted command| OWN
  EW[Editorial decision] -->|publication authorization| OWN
  OWN --> AUD[Audit trail]
```

## 5. Открытые вопросы перед утверждением

- Считать ли Administration & Audit единым модулем или разделить operational administration и domain audit.
- Должен ли Knowledge Core владеть только identity/registry либо также общей entity version envelope.
- Где именно хранятся bibliographic citations: Scientific Apparatus или отдельный Reference Management subdomain.
- Как моделировать publication visibility across multiple owning modules без distributed transaction.
- Какие read models нужны публичному интерфейсу и как быстро они должны обновляться.
- Нужны ли асинхронные jobs/event outbox на старте или достаточно synchronous application orchestration.

## 6. Статус

Это предлагаемая логическая декомпозиция для DEC-01/DEC-02. Она не утверждена владельцем и не определяет физические таблицы, API endpoints, package layout или deployment units.


## Решение владельца 2026-12-17

**Статус:** 12 логических модулей и принцип ownership приняты (DEC-01/DEC-02, ADR-016 Accepted).

Модульная матрица ниже является обязательной архитектурной основой для дальнейшей детализации. Конкретные таблицы, DTO, команды, запросы, события и транзакционные границы должны быть уточнены до реализации соответствующих модулей. Прямой доступ одного модуля к таблицам другого запрещён; все зависимости выражаются через публичные application contracts. Циклические зависимости запрещены. Производные read models и поисковые индексы не являются источниками истины.

Принятие принципа не означает, что каждый низкоуровневый контракт уже полностью специфицирован или проверен. ARCH-FND-001 закрывается только после детализации контрактов и повторного аудита.
