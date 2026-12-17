# AZH — аудит логической модели данных

**Документ:** AZH-LOGICAL-MODEL-AUDIT  
**Версия:** 0.3.0  
**Дата:** 2026-12-17  
**Статус:** Conditional Pass — corrective updates внесены в LOGICAL_DATA_MODEL.md 0.2.0; три предметных решения ожидают подтверждения владельца.  
**Объект:** `docs/data-model/LOGICAL_DATA_MODEL.md` 0.1.0, `ENTITY_CATALOG.md` 1.0.0, `DATA_MODEL_AUDIT.md` 0.2.0, `MODULE_CONTRACTS.md` 1.0.1, `REQUIREMENTS.md` 1.0.0, `TRACEABILITY.md` 1.0.0.

## 1. Итог

Проведена документарная проверка логической модели по всем 12 module contracts, 25 FR и 20 NFR. Модель сохраняет принятые 12 модулей, девять типов узлов и восемь групп отношений. Межмодульное владение в целом согласовано с контрактами: канонические записи принадлежат одному модулю, межмодульные ссылки разрешаются через контракты, а производные проекции не становятся источниками истины.

**Результат — Conditional Pass, не финальная приёмка.** Все документарные corrective actions LMA-001..014 отражены в LOGICAL_DATA_MODEL.md 0.2.0 и DATA_DICTIONARY.md 0.1.0. Остались три owner decisions: LDM-OPEN-001/003/013. Повторный read-back и структурная сверка артефактов выполняются после фиксации всего пакета. Три вопроса требуют предметного подтверждения владельца: совместимость Claim/Hypothesis, структура аргумента и гранулярность Evidence. Retention/legal policy и некоторые физические детали корректно остаются за пределами текущего решения.

Проверка является DOC/MODEL/STATIC evidence. Она не подтверждает работающую БД, SQL constraints, runtime integrity, security, performance или accessibility.

## 2. Проверка полноты и трассировки

| Область | Проверка | Результат |
|---|---|---|
| Module ownership | 12/12 модулей сверены с MODULE_CONTRACTS 1.0.1 | Pass на уровне логической ответственности |
| Functional requirements | FR-001..FR-025 сопоставлены с сущностями, связями или процессами | 25/25 покрыты на уровне модели/процесса; физические ограничения и runtime tests отложены |
| Non-functional requirements | NFR-001..NFR-020 сопоставлены с моделью или сквозным механизмом | 20/20 учтены; часть требований реализуется на этапах 4/5/10/15 |
| Graph taxonomy | Девять типов узлов и восемь групп отношений | Pass; расширений нет |
| Canonical identity | K-04/K-07/K-08 отделены от scientific profiles | Pass на уровне ownership; профильные cardinalities уточняются ниже |
| Cross-module access | Нет намерения использовать прямые cross-module writes/FKs | Pass как архитектурное правило |
| Projections | Search/Graph/Public/Render projections производные | Pass |
| Versioning/provenance | Основные владельцы и жизненные циклы указаны | Partial: temporal policy и exact snapshot требуют уточнения |
| ER diagrams | Три диаграммы сопоставлены с текстовой моделью | Findings LMA-001..006 |

## 3. Findings

### LMA-001 — ER diagram не полностью отражает научные профили и их cardinalities
**Severity:** High · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0.

В текстовой модели S-01 Claim, S-02 Hypothesis, S-03 Argument, S-04 Evidence и S-06 Source Profile имеют разные ограничения. В ER diagram отсутствует Hypothesis Profile; Evidence Record показан без полного набора связей; Source Profile не показан; generic Knowledge Entity → Citation визуально не выражает ограничение Source = K-07.

**Коррекция:** добавить все profile/record links; явно указать допустимые node types; Source Profile связывать только с K-07; Evidence может существовать без K-08, а при наличии graph identity — ссылаться ровно на один K-08.

### LMA-002 — K-04/K-08 profile optionality не равна общей cardinality
**Severity:** High · **Status:** Model updated; owner decision pending.

Ограничение «каждый Knowledge Entity имеет ровно один node type» совместимо с несколькими научными расширениями только при явно заданной семантике профилей. Текущая модель одновременно допускает по одному Claim и Hypothesis profile на K-04, не определяя совместимость. Аналогичная неоднозначность есть для Argument/Evidence на K-08.

**Коррекция:** зафиксировать discriminator/профильную cardinality. Для K-08 рекомендуется ровно один primary subtype (Argument или Evidence), а научная запись Evidence без graph node остаётся допустимой. Для K-04 требуется решение владельца по LDM-OPEN-001.

### LMA-003 — Аргументная структура и связи Evidence–Claim не моделируются явно
**Severity:** High · **Status:** Model updated with recommendation; owner decision pending.

В модели упомянуты premises, conclusions и support/contradiction, но не заданы association records, роли, порядок, cardinalities и provenance. Это оставляет FR-006/007 недостаточно конкретными.

**Коррекция:** добавить явные логические связи «Argument component» с ролью Premise/Conclusion и порядком, а также Evidence–Claim association с типом влияния (supports/challenges/qualifies), rationale, provenance и temporal context. Конкретную кардинальность и допустимые роли подтвердить владельцу (LDM-OPEN-003).

### LMA-004 — Citation target и Source locator недостаточно формализованы
**Severity:** Medium · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0.

В каталоге Citation описана как связь контента/аргумента с источником, а логическая модель допускает один источник и один citing target, но не запрещает представлять составную ссылку неявным массивом.

**Коррекция:** одна Citation = ровно один canonical Source K-07 + ровно один citing target + 0..N locators. Несколько источников или несколько citing targets представлены несколькими Citation records. Locator — value object, локатор ссылается на конкретную версию/издание источника при наличии такой идентичности.

### LMA-005 — Editorial Submission polymorphic target и snapshot не выражены в ER diagram
**Severity:** High · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0; physical representation deferred.

Текст допускает не только Content Revision, но диаграмма показывает только Content Revision → Submission. Отсутствует единый инвариант exact snapshot.

**Коррекция:** Submission имеет ровно один typed target reference и ровно один immutable target snapshot token/version. Разрешённые target kinds ограничиваются контрактом Editorial Workflow (Content Revision, versioned Knowledge Entity и versioned scientific record, если владелец предоставляет snapshot contract). Не использовать неограниченный произвольный polymorphic reference. На этапе физической модели определить безопасный resolver и ссылочную проверку.

### LMA-006 — Audit actor ошибочно упрощён до User Account
**Severity:** Medium · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0.

Audit Event может быть инициирован пользователем, системным процессом или service principal. ER diagram показывает только необязательную связь с User Account.

**Коррекция:** заменить её на Actor Reference с actor kind + stable actor ID; User Account — один из допустимых видов. Actor reference не создаёт межмодульного FK. Actor, action, target, timestamp, outcome, reason, correlation/operation ID обязательны согласно NFR-006/FR-018.

### LMA-007 — Grant/Role/Permission/Policy связи неполны
**Severity:** High · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0.

Grant выдаёт ровно одну роль ИЛИ одно permission, но диаграмма показывает только роль. Permission membership в Role отражено; исключена явная альтернативная связь Grant → Permission. Policy evaluation показан как обязательная прямая связь каждого Grant с Access Policy, что не является утверждённым правилом.

**Коррекция:** Grant содержит ровно один granted subject (User или допустимый service principal) и ровно один grant target (Role XOR Permission), optional scope reference. Effective authorization вычисляется через применимые grants и policy constraints; Grant не обязан владеть/ссылаться на единственную Policy. Подробная permission matrix остаётся ADR-010 / этап 5.

### LMA-008 — Knowledge Entity → Relation endpoints не фиксируют endpoint semantics
**Severity:** Medium · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0.

Каждая Relation имеет ровно один source и один target canonical Knowledge Entity. Один Entity может быть source/target в 0..N relations. Self-loop разрешён только для relation type, явно допускающего его. Endpoint type constraints принадлежат Graph & Relations; cross-module resolution — через Knowledge Core contract.

### LMA-009 — Content hierarchy и Knowledge Entity могут быть ошибочно слиты
**Severity:** High · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0.

Структурный узел публикации не должен автоматически создавать вторую identity или подразумевать, что каждый Content Item является K-02.

**Коррекция:** Publication Hierarchy — структура Content Management; каждый structural node ссылается ровно на один Content Item, имеет 0..1 parent и 0..N children. Привязка к Knowledge Entity — отдельная явная Entity Binding (0..N); для K-02 допускается explicit mapping, но не implicit identity equivalence. Циклы запрещены.

### LMA-010 — Learning Progress смешивает текущее состояние и историю
**Severity:** Medium · **Status:** Resolved by baseline rule.

Уникальность (user, path, step) описывает текущее состояние, но не историю попыток/переходов.

**Коррекция:** один current Progress aggregate на (user, path, step); 0..N append-only Progress Events/Action Results. Прогресс private by default. Retention/deletion policy остаётся открытой в LDM-OPEN-011.

### LMA-011 — Bitemporal wording не определяет минимальную временную модель
**Severity:** Medium · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0; detailed granularity deferred.

**Коррекция:** transaction time обязателен для истории изменения и аудита; valid time optional, применяется к утверждениям/отношениям только когда предметная семантика задаёт период применимости. Не вводить универсальную bitemporal модель для всех сущностей. Исторические версии не перезаписываются. Полная точность временных интервалов проверяется на этапах 7/8.

### LMA-012 — Identity uniqueness и membership недостаточно определены
**Severity:** Medium · **Status:** Corrected in LOGICAL_DATA_MODEL.md 0.2.0; residual product policy deferred.

**Коррекция:** внутренний User ID стабилен; ExternalIdentity уникальна по (issuer, subject); email не является каноническим ключом. Membership остаётся optional и не включается в обязательную модель без подтверждения организаций/групп. Username — optional handle; если включён, uniqueness scope задаётся deployment/site namespace и нормализованным значением. Точный UX/policy — ADR-010.

### LMA-013 — Media Asset и Localization aggregate boundaries не определены
**Severity:** Medium · **Status:** Resolved by baseline rule.

**Коррекция:** Media Asset — самостоятельный reusable aggregate Content Management, с независимым asset ID, checksum, rights/source metadata, scan state и lifecycle; binary bytes находятся за storage port и не встраиваются в модельные записи. Content Revision содержит 0..N asset references. Localization — отдельная locale lineage внутри Content Item; для пары (Content Item, locale) одна активная lineage, у каждой lineage собственные immutable revisions. Это не отдельная Knowledge Entity.

### LMA-014 — Retention, erasure и audit preservation требуют политики
**Severity:** High · **Status:** Disposition recorded with explicit privacy/legal gate.

Нельзя назначать сроки хранения или обещать абсолютное удаление до privacy/legal policy. При этом модель должна поддержать минимизацию персональных данных, retention class, legal hold/tombstone и контролируемую erasure orchestration без изменения чужих таблиц.

**Disposition:** в логической модели фиксируются retention classification и policy reference, но сроки/основания/исключения не выдумываются. Решение — privacy/legal policy review до физического проектирования персональных данных и до production; аудит append-only не означает бессрочное хранение автоматически.

### LMA-015 — Evidence atomic/composite semantics unresolved
**Severity:** High · **Status:** Model updated with recommendation; owner confirmation pending.

Каталог допускает Evidence как observation, data, material или result, но не определяет, является ли одна запись неделимой единицей оценки или контейнером нескольких компонентов.

**Рекомендация:** один Evidence Record — одна assessable unit. Если исходный материал составной, Evidence может иметь 0..N ordered Evidence Components/child Evidence records с явной ролью и provenance; оценка может относиться к целому либо к отдельному компоненту. Это не новый тип графового узла. Требуется подтверждение владельца (LDM-OPEN-013).

## 4. Disposition LDM-OPEN-001..013

| Open ID | Результат аудита / рекомендуемое решение | Статус |
|---|---|---|
| 001 Claim + Hypothesis on K-04 | Рекомендация: один primary profile subtype на K-04; Claim и Hypothesis не сосуществуют как два независимых профиля одной identity. Переход между классификациями — новая версия профиля/событие, без новой K-ID. | Owner confirmation |
| 002 Multiple Argument/Evidence profiles on K-08 | Один primary subtype на K-08 (Argument XOR Evidence); scientific records могут существовать без K-08. Несколько premises/conclusions — компоненты одного Argument, не дублирующие профили. | Proposed baseline |
| 003 Argument/Evidence associations | Ввести ordered Argument Component (Premise/Conclusion) и Evidence–Claim Association (supports/challenges/qualifies), обе версионируемые и provenance-bearing. Рекомендуемая cardinality: Argument 1..N components; не менее одной Premise и одной Conclusion для complete argument; Evidence ↔ Claim 0..N association. | Owner confirmation |
| 004 Citation multiplicity | Одна Citation = один Source + один citing target; multiple sources/targets → multiple Citation records. | Resolved |
| 005 Bitemporal model | Transaction time/history always; valid time optional for Claim/Relation only when domain-defined; no global bitemporal framework. | Resolved baseline |
| 006 Content hierarchy vs Knowledge Entity | Separate structures; structural node → one Content Item; optional explicit Entity Binding; K-02 mapping never implicit. | Resolved |
| 007 Editorial target/snapshot | One typed target + exact immutable snapshot token; only target kinds with owner snapshot contract. | Resolved logical contract |
| 008 Identity/membership | External identity key (issuer, subject); email not identity; membership optional; username optional and scoped. | Resolved baseline; policy details deferred |
| 009 Learning progress | One current state per user/path/step + append-only progress events. | Resolved |
| 010 Uniqueness scopes | Citation not globally unique by content; route unique by site/locale/path; username scoped/normalized if enabled; active equivalent grants deduplicated by subject/target/scope/validity; external ID unique by namespace/provider. | Resolved baseline; exact route deployment scope deferred |
| 011 Retention/erasure | Retention classes and policy refs in model; periods/legal bases/erasure exceptions deferred to privacy/legal review before physical model of personal data and production. | Deferred with gate |
| 012 Media/Localization | Media Asset reusable aggregate in Content Management; locale-specific revision lineage under Content Item. | Resolved |
| 013 Evidence atomic/composite | Recommendation: one Evidence Record is one assessable unit; composite evidence represented by ordered child components with independent provenance/assessment scope. | Owner confirmation |

## 5. Требуемые изменения в LOGICAL_DATA_MODEL.md

1. Согласовать K-04/K-08 profile cardinalities with the owner decisions above.
2. Добавить Argument Component and Evidence–Claim Association records and their cardinalities.
3. Correct all three Mermaid ER diagrams to match text: Hypothesis, Source Profile, Evidence, Citation, Access Grant XOR target, Submission snapshot, generic Actor Reference.
4. Formalize Content hierarchy vs entity binding.
5. Add Media Asset aggregate and locale revision lineages.
6. Separate current Learning Progress from Progress Events.
7. Define temporal baseline and uniqueness scopes.
8. Preserve explicit privacy/retention gate; no invented retention durations.

## 6. FR/NFR model coverage matrix

| Requirement | Model mapping | Audit status |
|---|---|---|
| FR-001..003 | Knowledge Entity stable identity, type registry, entity versions | Covered logically |
| FR-004..008 | Relation/type/group/rationale/provenance and graph projections | Covered logically; LMA-008 and taxonomy rules |
| FR-009..010 | Entity/relation versions, duplicate candidate, merge/alias | Covered logically |
| FR-011..012 | Submission/review/decision/publication/visibility + IAM | Covered logically; exact snapshot corrected |
| FR-013..014 | Import Job, Manifest, Staging, Preview, Approval, Reconciliation, idempotency | Covered logically |
| FR-015..016 | Search projections, ACL revalidation, node filters | Covered logically; engine/filters runtime later |
| FR-017, FR-025 | AI Job, Suggestion, Validation, Human Decision, provenance | Covered logically |
| FR-018 | Audit Event and actor/action/target/outcome/reason | Covered logically; generic actor correction |
| FR-019 | Content Item/Revision/Body/Projection and immutable canonical source | Covered logically; format Open |
| FR-020 | Learning Path/Step/current Progress/Progress Events | Covered logically |
| FR-021..022 | User/Role/Permission/Grant/Policy, separation of duties | Covered logically; detailed matrix ADR-010 |
| FR-023..024 | Editorial lifecycle/public route target and exact snapshots | Covered logically |
| NFR-001..002 | 12 modules, local ownership, canonical refs and integrity | Covered logically |
| NFR-003..004 | IAM policy, visibility/public projection fail-closed | Cross-cutting design; runtime stages 5/11/12/15 |
| NFR-005 | Import quarantine/staging/validation | Covered logically; runtime stages 10/15 |
| NFR-006 | Append-oriented audit event and protected access | Covered logically; runtime stages 5/15 |
| NFR-007..008 | Accessible graph alternative and UI semantics | Cross-cutting; UI/runtime stages 5/8/12/15 |
| NFR-009..013 | Performance, recovery, observability, portability | Cross-cutting Infrastructure & Operations; stages 4/15 |
| NFR-014, NFR-019 | AI allowlist, permission inheritance, no direct DB, human approval | Covered logically; runtime stages 14/15 |
| NFR-015 | Provenance in merge/import/publication/relation/scientific assessment | Covered logically |
| NFR-016..017 | Public/local deployment and network boundaries | Cross-cutting deployment profile; stages 4/15/16 |
| NFR-018 | Rebuildable/version-aware projections | Covered logically |
| NFR-020 | Contracts and architecture-test boundaries | Cross-cutting architecture governance; stages 5/15 |

## 7. Ограничения и условия следующего gate

- Никаких SQL/DDL, PostgreSQL types, indexes или migrations не создавалось.
- Physical model blocked until owner confirms LDM-OPEN-001/003/013 and privacy gate is explicitly assigned.
- ADR-005 content format, ADR-009 stack, ADR-010 identity implementation, ADR-011 search engine and ADR-013 numeric SLO/RPO/RTO remain open as already decided.
- Conditional Pass is not stage 3 acceptance and not runtime evidence.
- Next: owner confirmation, update logical model to 0.2.0, data dictionary and acceptance package, then repeat static/model audit.


## 8. Повторная проверка corrective actions — 2026-12-17

Read-back логической модели 0.2.0 подтверждает наличие разделов 14–16: нормативные уточнения, исправленные ER views и change log. Словарь данных 0.1.0 содержит 12 модульных разделов, relationship dictionary и controlled-value dimensions. Пакет приёмки 0.1.0 содержит критерии и owner decision register.

- LMA-001..014: документарные корректировки отражены в LDM 0.2.0 и словаре; статический consistency review — Passed на уровне текста.
- LMA-015 / LDM-OPEN-013: рекомендация внесена, но требует подтверждения владельца.
- LDM-OPEN-001 и LDM-OPEN-003: рекомендации и ограничения внесены; требуется подтверждение владельца.
- FR: 25/25 остаются отображёнными в модели/процессах.
- NFR: 20/20 остаются отображёнными в модели или сквозных механизмах.
- 12/12 module ownership boundaries согласованы с MODULE_CONTRACTS 1.0.1.
- Девять типов узлов и восемь групп отношений не изменены.
- Физическая схема, SQL/DDL, индексы и миграции не создавались.

**Ограничение:** Mermaid views проверены на согласованность с текстом статически; фактический рендерер Mermaid в этой проверке не запускался. Это не runtime/DB validation.

**Итог:** Conditional Pass до подтверждения LDM-OPEN-001, LDM-OPEN-003 и LDM-OPEN-013. После подтверждения — обновить модель/словарь, повторить read-back и закрыть пакет на Ready for owner acceptance.


## 9. Повторный аудит после подтверждения владельца — 2026-12-17

**Проверяемые версии:** LOGICAL_DATA_MODEL 0.3.0; DATA_DICTIONARY 0.2.0; ENTITY_CATALOG 1.0.0; MODULE_CONTRACTS 1.0.1; REQUIREMENTS 1.0.0; TRACEABILITY 1.0.0.

### 9.1 Owner decisions

- LDM-OPEN-001 — Resolved: K-04 имеет один primary subtype Claim XOR Hypothesis; смена subtype версионируется без смены canonical ID.
- LDM-OPEN-003 — Resolved: Argument Components с ролями Premise/Conclusion, минимум по одному каждого для complete Argument; Evidence–Claim Association с единственным Evidence, единственным K-04 profile и influence kind supports/challenges/qualifies.
- LDM-OPEN-013 — Resolved: одна Evidence Record — одна assessable unit; составные части моделируются упорядоченными Evidence Components с provenance; assessment scope явный.
- LDM-OPEN-011 остаётся Deferred с обязательным privacy/legal gate. Это не блокирует логическую модель как концептуальный baseline, но блокирует физическое проектирование retention/erasure для персональных данных и production policy.

### 9.2 Повторные проверки

| Проверка | Результат |
|---|---|
| 12 module ownership boundaries | 12/12 согласованы с MODULE_CONTRACTS 1.0.1 |
| Functional requirements | 25/25 имеют логическое или process/cross-cutting mapping |
| Non-functional requirements | 20/20 отражены в модели или сквозных механизмах |
| Graph node types | 9/9 сохранены; новые верхнеуровневые типы не добавлены |
| Relation groups | 8/8 сохранены; Evidence–Claim Association не подменяет taxonomy Graph & Relations |
| K-04 profile cardinality | XOR, максимум один subtype |
| K-08 profile cardinality | Argument XOR Evidence baseline |
| Argument components | 1..N; unique ordinal; complete requires >=1 Premise and >=1 Conclusion |
| Evidence components | 0..N; unique ordinal; independent provenance |
| Evidence assessments | 0..N; scope whole Evidence или один принадлежащий ему component |
| Evidence–Claim association | exactly 1 Evidence + exactly 1 K-04 profile; 0..N per endpoint |
| Citation | exactly 1 K-07 source + exactly 1 citing target; 0..N locators |
| Cross-module ownership | Без прямого доступа к чужим данным/таблицам |
| Versions/provenance/audit | Границы и обязательные ссылки определены логически |
| Privacy/retention | Deferred policy gate явно сохранён |
| Physical schema / SQL / DDL / migrations | Не создавались |

### 9.3 Проверка диаграмм и ограничений

- Три Mermaid ER views и текстовые инварианты сопоставлены статически.
- XOR и conditional completeness нельзя полностью выразить стандартной ER cardinality notation; они заданы нормативными ограничениями раздела 17 модели и словаря.
- Evidence–Claim Association показана как отдельная ассоциативная сущность Scientific Apparatus, не как новый graph relation group.
- Mermaid renderer в этой сессии не запускался; фактический визуальный рендер не заявляется.
- Проверка документарная: runtime, DB constraint execution, concurrency, security penetration и WCAG certification не выполнялись.

### 9.4 Findings disposition

LMA-001..015: все замечания имеют corrective disposition в модели/словаре/аудите; LMA-014 privacy/legal policy остаётся Deferred с явным gate, а не считается закрытым решением по срокам хранения. Три owner-dependent findings сняты после подтверждения владельца. Остаточных противоречий, блокирующих logical baseline, по выполненной статической проверке не выявлено.

**Итог аудита: PASSED — логическая модель готова к явной приёмке владельцем.** Физическая модель, SQL/DDL, индексы и миграции не создавались.
