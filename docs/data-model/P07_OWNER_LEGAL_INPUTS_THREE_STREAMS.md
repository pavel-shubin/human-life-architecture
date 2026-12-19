# HLA — пакет запросов owner/legal inputs для Packages 2, 5 и 6

**Версия:** 1.0.0  
**Дата:** 2026-12-19  
**Статус:** Prepared for owner/legal consultation — не является утверждением решений  
**Базовый HLA main:** `02b5ec5e7eec3d5231ba33a06ba27498a45602fa`  
**Связанные документы:**  
- `P07_TYPED_REFERENCE_GAP_MATRIX.md` — канонический перечень 23 незакрытых typed-reference полей.
- `P07_WORKLOAD_ACL_BENCHMARK_PROTOCOL.md` — каталог workload-сценариев и методика измерений.
- `P07_PRIVACY_DATA_INVENTORY.md` — техническая инвентаризация данных и privacy/legal вопросов.
- `P07_OWNER_DECISION_BATCH.md` — общий реестр owner decisions.

## 1. Назначение и разграничение полномочий

Этот документ разделяет сбор недостающих входных данных на три независимых потока. Его можно направлять трём адресатам/группам отдельно. Ответ одного потока не заменяет решение другого.

| Поток | Адресаты | Предмет полномочий | Результат |
|---|---|---|---|
| A — Package 2: owner contracts | Владельцы модулей HLA, перечисленных ниже | Технические контракты собственных модулей, конечные allowlists, resolver API и семантика owner-owned данных | Подтверждённые field-specific owner contracts и источники |
| B — Package 5: workload / benchmark | Владелец продукта и/или технической архитектуры; владельцы эксплуатации/платформы по их компетенции | Ожидаемая нагрузка, репрезентативность сценариев, тестовая среда и критерии оценки | Утверждённый workload profile и pinned benchmark environment |
| C — Package 6: privacy / legal | Data owners по каждому домену; qualified legal counsel | Data owners подтверждают факты обработки; юрист определяет применимые правовые требования и юридические позиции | Source-backed data/location mapping и отдельное документированное legal review |

**Обязательные границы:**
- Владелец HLA или технический архитектор не подменяет qualified legal counsel и не утверждает юридическое основание обработки, юрисдикцию, сроки хранения или исключения без надлежащего юридического заключения.
- Юридическое заключение не заменяет технические решения владельцев модулей о контрактах, интерфейсах, разрешённых типах и workload.
- Data owners подтверждают фактические сведения о данных, системах, целях, потоках, местонахождении и получателях; они не должны самостоятельно выдавать неподтверждённые правовые выводы за заключение юриста.
- Неизвестные ответы остаются `UNKNOWN` или `DEFER`; отсутствие ответа не означает согласие.
- Ни один из трёх потоков сам по себе не закрывает P-07 gate.

## 2. Поток A — Package 2: 23 owner contracts

**Адресаты:** владельцы модулей Knowledge Core, Scientific Apparatus, Graph & Relations, Editorial Workflow, Learning, Identity & Access, AI Assistance, Public Experience, Import & Data Quality, Administration & Audit — только по полям, которыми соответствующий модуль владеет.

**Текущая граница доказательств:** 8/31 typed-reference полей имеют ограниченные generic test-double evidence; 23/31 остаются без field-specific owner-resolver evidence и/или требуют уточнения owner policy. Существующие test-double/IAM pure-function результаты не доказывают runtime enforcement или реальные production adapters.

### 2.1 Перечень 23 полей и ответственных owner domains

| № | Поле / поля | Owner domain | Точный запрашиваемый input |
|---:|---|---|---|
| 1 | `content.content_entity_binding.entity_ref` | Knowledge Core + Content Management | Подтвердить binding к revision-specific entity, nullable/version semantics, owner resolver response и lifecycle/visibility checks |
| 2 | `science.scientific_profile_slot.knowledge_entity_ref` | Knowledge Core + Scientific Apparatus | Подтвердить node-family → K-kind mapping, XOR/identity checks и commit-time lifecycle/visibility |
| 3 | `science.claim_profile.knowledge_entity_ref` | Knowledge Core + Scientific Apparatus | Подтвердить K-04-only target, resolver response и lifecycle/visibility |
| 4 | `science.hypothesis_profile.knowledge_entity_ref` | Knowledge Core + Scientific Apparatus | Подтвердить K-04-only target, profile version semantics и lifecycle/visibility |
| 5 | `science.argument_record.knowledge_entity_ref` | Knowledge Core + Scientific Apparatus | Подтвердить K-08-only target и optional-reference semantics |
| 6 | `science.evidence_record.knowledge_entity_ref` | Knowledge Core + Scientific Apparatus | Подтвердить K-08-only target и optional-reference semantics |
| 7 | `science.argument_component.claim_profile_ref` | Scientific Apparatus | Определить owner response shape и точное immutable claim-profile version resolution |
| 8 | `science.evidence_claim_association.claim_profile_ref` | Scientific Apparatus | Определить owner response shape и точное claim profile/version snapshot matching |
| 9 | `science.citation.source_entity_ref` | Knowledge Core + Scientific Apparatus | Подтвердить source-entity resolver; не расширять отдельно утверждённый четырёхзначный citation target allowlist |
| 10 | `graph.relation.source_entity_ref / target_entity_ref` | Graph & Relations + Knowledge Core | Предоставить точную матрицу relation_type × source-kind × target-kind, включая отрицательные комбинации |
| 11 | `editorial.submission.target_kind/ref` | Editorial Workflow + соответствующие owner modules | Подтвердить eligibility каждого candidate kind и owner-issued immutable snapshot token/checksum; не объединять с publication allowlist |
| 12 | `editorial.publication_event.target_kind/ref` | Editorial Workflow + соответствующие owner modules | Подтвердить отдельный publication allowlist, точную published snapshot/version и visibility; Learning Path остаётся единственным напрямую публикуемым Learning aggregate |
| 13 | `editorial.publication_schedule.target_revision_ref` | Content Management + Editorial Workflow | Подтвердить frozen revision ID/checksum, resolver response и stale/missing revision denial |
| 14 | `learning.learning_step.target_kind/ref` | Learning + Knowledge Core / Content Management | Подтвердить только допустимые target kinds, version pin at path publication и current availability check on read; не считать step самостоятельным publishable aggregate |
| 15 | `learning.learning_progress.path_ref` | Learning | Подтвердить owner-local path identity и версию path, фиксируемую progress event |
| 16 | `learning.learning_progress.step_ref` | Learning | Подтвердить принадлежность step конкретной path version и event-time snapshot semantics |
| 17 | `iam.access_grant.scope_kind/ref`; `iam.policy_assignment.scope_kind/ref` | Identity & Access + все module owners | Предоставить authoritative 12-module code registry; подтвердить global/module/resource branches, NULL rules и resource resolver. Organization/group/tenant остаются исключёнными |
| 18 | `ai.ai_job.scenario_ref` | AI Assistance | Подтвердить ai_scenario owner resolver, exact scenario version, retired/missing scenario behavior |
| 19 | `ai.ai_tool_invocation.result_ref` | AI Assistance + tool adapter owner | Определить opaque adapter-owned artifact lookup keyed by tool identity, invocation identity and checksum; не вводить generic URL/path resolver |
| 20 | `public_view.public_route_alias.target_kind/ref` | Public Experience + соответствующие owner modules | Подтвердить canonical route resolver, redirect-history semantics и current public/visible eligibility |
| 21 | `ingest.reconciliation_result.target_kind/ref` | Import & Data Quality + target owners | Предоставить точный importer-supported kind catalogue и fingerprint-to-owner-operation binding |
| 22 | `admin.audit_event.subject_kind/ref` | Administration & Audit + все module owners | Подтвердить маршрутизацию по ровно 50 registered aggregate kinds / 12 modules и event-time identity snapshot |
| 23 | `admin.governance_request.target_kind/ref` | Administration & Audit + owners соответствующих governance domains | Подтвердить owner command и authorization contract для relation_type, relation_group, assessment_method, role, permission, ai_scenario; Administration не пишет напрямую в owner tables |

### 2.2 Обязательный формат ответа по каждому полю

Для каждого поля владелец должен предоставить или явно отметить как неизвестное:

1. **Accountable owner:** модуль, команда/роль владельца и подтверждение полномочий отвечать за этот контракт.
2. **Allowed target kinds:** конечный allowlist с точными canonical codes; отдельно запрещённые/неизвестные значения и правило deny-by-default.
3. **Identity:** canonical ID/ref shape, namespace и правила сопоставления.
4. **Cardinality/nullability:** обязательность, optionality, uniqueness и правила составных ссылок.
5. **Version semantics:** current vs exact version, snapshot/token/checksum, pinning и поведение при изменении версии.
6. **Lifecycle/visibility:** допустимые статусы, retired/deleted/unpublished/private/stale поведение.
7. **Authorization boundary:** owner-side permission check, субъект/действие/ресурс/scope и revocation behavior.
8. **Resolver contract:** точная операция/API, request/response schema, error codes, timeout/availability semantics.
9. **Failure behavior:** missing, unknown, malformed, stale, unauthorized и unavailable owner — ожидаемый fail-closed результат.
10. **Evidence:** ссылка на нормативный owner contract/spec/API schema или принятый decision record, версия и дата.

Дополнительные общие inputs:
- authoritative registry 12 module codes;
- authoritative registry 50 aggregate kinds;
- Graph relation endpoint matrix;
- отдельные Editorial submission и publication allowlists/snapshot contracts;
- importer-supported-kind catalogue;
- Administration governance command/authorization map;
- AI tool artifact identity/lookup contract.

**Запреты:** не придумывать module codes, resolver implementations, target kinds, service-principal registry, role/capability policies или owner commands. Не расширять allowlists по аналогии. Не превращать generic test doubles в evidence реального runtime enforcement.

### 2.3 Готовый текст запроса — Package 2

> Просим владельца соответствующего HLA-модуля подтвердить только те typed-reference контракты, которые находятся в его зоне ответственности. Для каждого указанного поля предоставьте конечный allowlist, identity/cardinality/nullability, version/snapshot semantics, lifecycle/visibility, owner-side authorization boundary, точный resolver request/response и fail-closed ошибки, а также ссылку на источник и версию. Если контракт не определён или вы не уполномочены его утверждать, укажите UNKNOWN/DEFER и назовите требуемого владельца. Не расширяйте существующие allowlists и не предполагайте новые политики. Ответы других модулей не заменяют ваше подтверждение.

## 3. Поток B — Package 5: workload и benchmark approval

**Адресаты:** владелец продукта и/или технической архитектуры; владельцы платформы/эксплуатации подтверждают фактические параметры среды в пределах своих полномочий.

**Текущая граница доказательств:** 821/821 synthetic ACL correctness assertions прошли в ограниченном Cartesian harness. Это не real owner IAM integration, не representative workload, не query-plan evidence и не performance benchmark. ADR-011 workload assumptions не утверждены; ADR-009 database engine остаётся отдельным owner decision.

### 3.1 Что требуется утвердить

**A. Representative workload**
- приоритетные пользовательские сценарии и query families из `P07_WORKLOAD_ACL_BENCHMARK_PROTOCOL.md`;
- распределение операций: point reads, lists/filters, history, graph traversal, content hierarchy, search, editorial queues, import, learning, AI job review, audit;
- ожидаемые пропорции read/write, public/protected и ACL-sensitive операций;
- распределение данных: entity types/lifecycle, revisions/locales, relation degree/skew, content length/depth, editorial queues, import batch sizes, search corpus;
- языки, tokenization, query mix, update frequency и relevance expectations;
- concurrency, burst patterns, connection-pool expectations и cache assumptions;
- частота visibility changes, permission revocations и stale-index/cache scenarios.

**B. Benchmark environment — фактические значения, не предположения**
- candidate DB/search engine и точные версии (engine selection — отдельное решение ADR-009/ADR-011);
- CPU, RAM, storage/filesystem, runtime/OS/container details;
- DB/search configuration, indexes, pool limits, concurrency settings;
- schema/fixture version, generator version, deterministic seed;
- cold-cache и warm-cache test phases;
- dataset generator inputs and reproducibility manifest.

**C. Acceptance and reporting**
- какие сценарии обязательны для сравнения;
- какие correctness/ACL/relevance/freshness checks являются hard gates;
- какие метрики собирать: p50/p95/p99, throughput, error rate, CPU/RAM, I/O, index size, cache hit rate, lock waits, connection utilization;
- требования к EXPLAIN/query plans, repeated runs и variance reporting;
- численные latency/throughput SLO — только если владелец явно их задаёт с обоснованием ожидаемого использования;
- кто утверждает benchmark result и кто принимает engine/search recommendation.

### 3.2 Решения, которые нельзя подразумевать

- Не задавать численные SLO, размеры dataset, concurrency или burst rates самостоятельно.
- Не считать 821/821 correctness assertions performance evidence.
- Не начинать benchmark, требующий выбранного engine/environment, пока кандидатная среда не закреплена и ADR-009/engine decision не принят в соответствующей части.
- Не считать synthetic ACL tests подтверждением реальных owner IAM adapters.
- Не выбирать search engine только по latency: multilingual relevance, ACL correctness, freshness, index/rebuild cost и operational complexity также входят в сравнение.

### 3.3 Готовый текст запроса — Package 5

> Просим утвердить representative HLA workload profile и benchmark assumptions: приоритетные query/operation families, dataset composition/distributions, language/query mix, read/write and public/protected proportions, concurrency/burst/access-change patterns. Просим также подтвердить или поручить владельцу эксплуатации зафиксировать точную тестовую среду (DB/search versions, CPU/RAM/storage/runtime/configuration, indexes, pool limits, seed and cache phases). Укажите обязательные correctness/relevance/ACL checks, метрики и способ оценки результата. Численные SLO и engine choice должны быть явными отдельными решениями; если они пока неизвестны, укажите UNKNOWN/DEFER. Не выводите параметры из существующих synthetic correctness counts.

## 4. Поток C — Package 6: data owners и qualified legal counsel

**Адресаты:** accountable data owners по каждому домену и системам/локациям; qualified legal counsel — для самостоятельного юридического анализа.

**Текущая граница доказательств:** техническая инвентаризация содержит 12 data domains × 9 candidate processing locations = 108 crosswalk rows; 0 source-backed mappings, все 108 UNASSESSED. Это не установленная карта реальной обработки и не юридическое заключение.

### 4.1 Часть C1 — факты от data owners

По каждому из 12 доменов — Identity & Access; Editorial Workflow; Content Management; Knowledge Core; Scientific Apparatus/Graph; Import & Data Quality; Search & Discovery; Learning; AI Assistance; Public Experience; Administration & Audit; Infrastructure & Operations — назначить accountable owner и подтвердить:

- фактически существующие системы, хранилища и processing locations;
- какие категории данных реально обрабатываются и в каких записях/полях;
- purpose/business process и data subjects, если это известно владельцу;
- источники, получатели, subprocessors и внешние интеграции;
- фактические потоки между primary DB, content/object storage, search/index, graph/public projections, event/outbox, logs/audit/observability, AI providers/tools, backups/replicas/exports и local/test environments;
- географическое местонахождение и юридическое лицо/оператор соответствующей системы, подтверждённые договором, cloud/account configuration или другим source evidence;
- доступы/операторские группы, cross-border flows и известные retention/deletion mechanisms — как факты, не как правовые выводы;
- источник каждого утверждения, owner, дату проверки и уверенность/неизвестность.

Data owner не должен угадывать локацию по имени провайдера или предполагать, что регион настройки равен месту всех subprocessors/backup/AI processing.

### 4.2 Часть C2 — вопросы для qualified legal counsel

После получения фактического inventory и договоров просим квалифицированного юриста определить и документировать, где применимо:

- применимые jurisdictions и правовые режимы, исходя из подтверждённых фактов и scope;
- роли controller / joint controller / processor и распределение обязанностей;
- lawful basis / permitted purpose по категориям данных и операциям;
- требования к notice/consent, data-subject rights, access/correction/portability/objection/restriction/erasure;
- минимизацию данных и допустимость обработки специальных/чувствительных категорий и данных несовершеннолетних, если применимо;
- retention triggers и сроки по каждой категории/системе, включая accounts, sessions, editorial/review, imports, AI prompts/context, learning progress, audit, logs, backups и derived indexes;
- исключения, legal claims, research/publication integrity, security/fraud evidence и legal holds;
- допустимые anonymization/pseudonymization criteria и re-identification risk;
- international transfer mechanisms и требования к договорам/subprocessors;
- AI provider region, training/retention settings, subprocessors, deletion/attestation obligations;
- erasure/rectification propagation across primary stores, event logs, projections, search indexes, caches, exports, backups and restore/re-delete cycles;
- audit minimization and retention without undermining mandatory security/evidence obligations.

Юридическое заключение должно указывать юрисдикцию, применимые факты, дату, автора/квалификацию counsel, scope, assumptions, источники, выводы, исключения и вопросы, оставшиеся открытыми.

### 4.3 Запреты и безопасная граница

- Не выводить jurisdiction, lawful basis, controller/processor role, retention duration, erasure exception или legal hold из технической схемы.
- Не включать реальные персональные данные в synthetic benchmark corpus.
- Не активировать автоматическое удаление/retention jobs до отдельной политики, утверждённой компетентным владельцем на основании legal review.
- Не считать data-owner mapping юридическим заключением.
- Не считать legal memo заменой технической карты данных и систем.
- LDM-OPEN-011 / PM-AUD-010 / EVT-OPEN-007 остаются Deferred/Open до надлежащих доказательств и решений.

### 4.4 Готовые тексты запросов — Package 6

**Data owners:**

> Просим назначить accountable owner для вашего data domain и подтвердить фактические системы, хранилища, processing locations, категории данных, цели/процессы, источники, получателей/subprocessors, потоки, географические/юридические факты и доступные deletion/retention mechanisms. Для каждого ответа приложите проверяемый источник, дату и владельца. Если факт неизвестен или не относится к вашей компетенции, укажите UNKNOWN и назовите нужного владельца. Не делайте юридических выводов и не назначайте сроки хранения.

**Qualified legal counsel:**

> На основании приложенного source-backed data inventory, договоров и подтверждённых jurisdictional facts просим подготовить письменное юридическое заключение по применимым юрисдикциям, ролям сторон, lawful basis/purposes, правам субъектов, retention triggers/schedules, erasure/rectification, исключениям/legal holds, международным передачам, subprocessors/AI providers, backups/derived copies и audit retention. Для каждого вывода укажите фактические предпосылки, правовой источник, scope, дату, квалификацию автора, условия и unresolved questions. Не опирайтесь на неподтверждённые предположения; при недостатке фактов укажите, какие данные необходимо получить.

## 5. Единый формат регистрации ответа

Каждый ответ/решение должен быть зарегистрирован отдельно и связан с конкретным потоком и полем/вопросом:

| Поле | Требование |
|---|---|
| Decision / input ID | Уникальный стабильный ID |
| Stream | A / B / C1 / C2 |
| Package / gate | Package 2/5/6 и соответствующий ADR/P-07 gate |
| Question / field | Точный field, workload dimension или legal issue |
| Disposition | `APPROVE`, `AMEND`, `REJECT`, `DEFER`, `UNKNOWN` |
| Accountable person/role | Кто отвечает и в пределах каких полномочий |
| Factual answer / decision | Конкретный ответ, без подразумеваемых расширений |
| Evidence/source | Нормативный документ, контракт, конфигурация, юридический источник или ссылка |
| Version/date | Версия и дата источника/решения |
| Conditions | Ограничения, assumptions, expiry/review trigger |
| Remaining work | Что ещё нужно получить или проверить |

Для юридического заключения дополнительно обязательны jurisdiction, legal entity/roles, counsel identity/qualification, scope, effective date, legal sources and caveats. Для workload approval дополнительно обязательны environment manifest, dataset/generator parameters and seed.

## 6. Правила обработки ответов и дальнейшего исполнения

1. Проверить полномочия отвечающего и source evidence; не трактовать неподтверждённый ответ как approval.
2. Разнести factual inputs, technical owner decisions и legal determinations по отдельным записям.
3. Сохранить `UNKNOWN`/`DEFER` и противоречия как открытые вопросы; не заполнять пробелы выводами модели.
4. После подтверждения Package 2 contracts создать свежую ветку от актуального HLA main и реализовывать только соответствующие field-specific adapters/probes.
5. После Package 5 approval закрепить workload manifest/environment; запускать correctness и benchmark отдельно, сохраняя raw outputs, seeds, query plans и точные версии.
6. После Package 6 source-backed mapping и legal review подготовить отдельные owner-approved policy decisions и только затем проектировать проверяемые lifecycle controls.
7. Обновлять HLA evidence/registers и PCS с read-back после каждого принятого результата.
8. Gate закрывается только по собственным acceptance criteria с достаточными evidence; пакет ответов не закрывает P-07 автоматически.

## 7. Сохраняющиеся ограничения Stage 3

- Stage 3 остаётся In Progress.
- ADR-010 / P07-G03 / P07-G09 остаются Open/Partially Addressed до owner contracts и runtime evidence.
- ADR-011 / P07-G04 / PM-AUD-008 остаются Open/Partially Addressed до утверждённого workload и benchmark evidence.
- LDM-OPEN-011 / PM-AUD-010 / EVT-OPEN-007 остаются Deferred/Open до data-owner facts и qualified legal review.
- ADR-009 engine choice остаётся отдельным owner decision.
- Physical audit остаётся NOT PASSED; physical model не принят.
- Ни один P-07 gate не закрывается этим документом.
- Production SQL/DDL/ORM schema/migrations/provisioning не разрешены до Passed physical audit и отдельного явного принятия точной physical model.
- PR #29 остаётся отдельным Open/unmerged изменением; этот документ не разрешает его merge.

---
**Итоговый статус:** три запроса подготовлены и разделены по полномочиям. Никакие owner/legal решения не предполагаются, не утверждаются и не отправляются автоматически этим документом.
