# AZH — аудит каталога сущностей по требованиям и контрактам модулей

**Документ:** AZH-DATA-MODEL-AUDIT  
**Версия:** 0.1.0  
**Дата:** 2026-12-17  
**Статус:** Draft — документарная сверка выполнена; замечания требуют внесения в каталог до фиксации версии 1.0.0  
**Источники:** `ENTITY_CATALOG.md` 0.1.0; `REQUIREMENTS.md` 1.0.0; `TRACEABILITY.md` 1.0.0; `MODULE_CONTRACTS.md` 1.0.0; `DOMAIN_MODEL.md` 1.0.0.

## 1. Результат

Проверены все **25 FR**, все **20 NFR** и ownership всех **12 модулей**.

- Все 25 FR имеют потенциальное отражение в каталоге через сущности, записи, проекции или инварианты. Это не означает, что все требования покрыты однозначно: выявлены частичные покрытия и семантические неоднозначности.
- NFR не следует механически превращать в доменные сущности. Для 12 NFR достаточно архитектурных/процессных ограничений и тестовых свидетельств; для остальных в каталоге есть предметные записи или операционные кандидаты.
- Все 12 модулей представлены в сводке ownership, однако несколько назначений расходятся с MODULE_CONTRACTS или допускают двойное владение.
- Каталог пока не готов к фиксации 1.0.0 и к построению окончательной логической ER-модели без устранения замечаний DM-AUD-001..008.

Проверка документарная. Она не подтверждает runtime-поведение, реализацию таблиц, API, безопасность или выполнение NFR.

## 2. Проверка функциональных требований — 25/25

Статусы:
- **Covered** — каталог отражает требуемую предметную область и владеющий модуль достаточно ясно.
- **Partial** — сущности присутствуют, но не хватает явной семантики, владельца или инварианта.
- **Cross-cutting** — требование должно быть закреплено как инвариант/контракт/тест, а не обязательно отдельная сущность.

| ID | Покрытие в каталоге | Оценка | Что требуется учесть |
|---|---|---|---|
| FR-001 | K-01..K-09; P-01; общие характеристики | Covered | Стабильный ID — инвариант Knowledge Core; не выводить ID из title/slug. |
| FR-002 | K-01..K-09; раздел о едином реестре | Covered | Централизованное разрешение identity; отдельный реестр не должен создавать вторую identity. |
| FR-003 | K-01..K-09 | Covered | Сохранить ровно девять типов; фильтрация — поведение Graph/Public, не новый тип данных. |
| FR-004 | G-01, G-02, G-05 | Covered | Проверка группы и endpoint constraints в Graph contract. |
| FR-005 | G-01, G-05, O-02 | Partial | Развести владельца relation registry и административное управление справочником; см. DM-AUD-002. |
| FR-006 | G-03, G-04, S-04, S-07, P-07 | Partial | Уточнить, что provenance/rationale — данные отношения или встроенные value objects, без конкурирующих копий. |
| FR-007 | S-01..S-10; G-01/G-02 | Partial | Явно различить contradiction, alternative explanation и complementarity как семантику/типы отношений; не смешивать с эпистемическим статусом. |
| FR-008 | G-02, G-06 | Covered | Три графа — перестраиваемые проекции одной канонической relation set. |
| FR-009 | P-01, G-02, C-02 | Covered | История relation и entity должна быть явной; не ограничивать версионирование только сущностями. |
| FR-010 | P-03..P-06 | Covered | Merge/retire сохраняют исходные ID, aliases, ссылки и audit. |
| FR-011 | E-01..E-09 | Covered | Workflow transitions и опубликованная ревизия должны оставаться инвариантами Editorial Workflow. |
| FR-012 | E-01/E-05/E-06; U-01; F-01; I-10 | Partial | Явно определить visibility/publication state и распространение ACL в проекции, facets, cache, graph и export. Не считать editorial state эквивалентом visibility. |
| FR-013 | M-01..M-10 | Covered | Каталог соответствует quarantine → validate → stage → preview → approval → apply → reconcile/report. |
| FR-014 | M-01, M-03, M-07..M-10 | Covered | Fingerprint, immutable preview, approval binding, operation ID, idempotency и reconciliation должны быть инвариантами Import. |
| FR-015 | F-01..F-05; I-10 | Covered | Индекс — производный, version-aware и ACL-filtered; search engine остаётся Open. |
| FR-016 | K-01..K-09; G-06 | Partial | Девять типов есть, но фильтры и их поведение не выделены как явный контракт/проекция; не добавлять отдельные graph node types. |
| FR-017 | A-01..A-08 | Covered | Suggestion не является canonical write; принятие вызывает команду owning module с повторной авторизацией. |
| FR-018 | P-08; O-03 | Partial | Одна каноническая audit event сущность продублирована под двумя ID; см. DM-AUD-003. |
| FR-019 | C-01..C-09 | Covered | C-03/C-04 могут быть value objects; один канонический source и воспроизводимые проекции. |
| FR-020 | L-01..L-06 | Covered | Прогресс user-scoped/private; маршрут ссылается на канонический контент, не копирует его. |
| FR-021 | I-03..I-10 | Covered | Scope и effective permissions требуют точной модели, но доменная область представлена. |
| FR-022 | I-03/I-05/I-10; E-02/E-05 | Covered | Разделение technical admin и editorial/scientific grants — независимый permission invariant. |
| FR-023 | E-05..E-09 | Covered | Correction, retraction, withdrawal и emergency unpublish — разные исходы/события с историей и audit. |
| FR-024 | U-01..U-04; P-03; K-identity | Partial | Стабильный route resolver и not-found — контракт Public Experience; маршрут не должен зависеть от title. |
| FR-025 | A-05..A-08; P-08 | Covered | Сохранять context/source/model/scenario и human decision actor/outcome. |

**Итог FR:** 17 Covered, 8 Partial; 0 требований без отражения. Частичное покрытие — это не отсутствие функции, а недостаточная однозначность каталога/контракта для логического моделирования.

## 3. Проверка нефункциональных требований — 20/20

NFR классифицированы по характеру. Отсутствие отдельной доменной сущности для архитектурного или качественного требования не считается пробелом, если требование обеспечивается инвариантом, инфраструктурной конфигурацией и проверяемым свидетельством.

| ID | Категория | Связанные записи/области каталога | Оценка |
|---|---|---|---|
| NFR-001 | Архитектура | 12 module ownership boundaries | Cross-cutting; сущность не нужна. |
| NFR-002 | Целостность | K, G, C, S, citations, P-01/P-07 | Covered conceptually; ограничения и FK/cardinality определить в ER-модели. |
| NFR-003 | Безопасность | I-03..I-10; A-01..A-08 | Covered conceptually; deny-by-default — authorization invariant. |
| NFR-004 | Изоляция | E, U-01, F-01, G-06, I-10 | Partial; visibility/ACL propagation и cache/export boundaries нужно явно формализовать. |
| NFR-005 | Импорт | M-01..M-10 | Covered; лимиты и scanner остаются параметрами этапа 10. |
| NFR-006 | Аудит | P-08/O-03 | Partial; единая audit event модель, append-only и доступ — DM-AUD-003. |
| NFR-007 | Доступность | G-06; U-01/U-04 | Cross-cutting; list/table alternative и паритет действий — UI contract/test, не доменная сущность. |
| NFR-008 | Доступность | Public Experience | Cross-cutting; keyboard/focus/contrast/reflow/labels — критерии интерфейса и тестов. |
| NFR-009 | Производительность | F-05, O-05 и инфраструктурная observability | Cross-cutting; baseline и численные цели после измерений. |
| NFR-010 | Масштабирование | 12 модулей | Cross-cutting; модульный монолит и ADR gate, сущность не нужна. |
| NFR-011 | Восстановление | O-05 и инфраструктурные backup/restore records | Partial; каталог не моделирует backup set/restore drill, но эти объекты могут оставаться инфраструктурными, а не доменными. |
| NFR-012 | Наблюдаемость | O-05 | Partial; O-05 слишком общий, конкретные health/log/metric данные принадлежат Infrastructure & Operations, не доменному модулю. |
| NFR-013 | Переносимость | O-01 и deployment configuration | Cross-cutting; конфигурация и тест воспроизводимого local profile, не предметная сущность. |
| NFR-014 | Приватность/ИИ | A-02/A-03; I-10 | Covered conceptually; allowlist и outbound default-deny — policy invariant. |
| NFR-015 | Качество данных | P-07, S-04..S-10, G-04, M, E | Partial; provenance должна быть обязательным шаблоном/компонентом соответствующих агрегатов, а не дублируемым универсальным владельцем. |
| NFR-016 | Развёртывание | O-01 / deployment profiles | Cross-cutting; целевые профили описаны в архитектуре, не требуют доменной сущности. |
| NFR-017 | Сетевые границы | O-01 / Infrastructure & Operations | Cross-cutting; loopback-only и exposure policy — инфраструктурные настройки и тесты. |
| NFR-018 | Проекции | C-09, G-06, F-01..F-05, U-01 | Covered; rebuildable/version-aware projection contract. |
| NFR-019 | AI security | A-01..A-08; I-10; P-08 | Covered conceptually; no direct DB access, inherited permissions и human approval — invariants. |
| NFR-020 | Качество архитектуры | 12 module contracts | Cross-cutting; автоматические architecture/contract tests, не отдельная бизнес-сущность. |

**Итог NFR:** 7 Covered, 6 Partial, 7 Cross-cutting без требования отдельной доменной сущности. Числа отражают документарную оценку покрытия каталога, не статус реализации или тестирования.

## 4. Сверка владения по 12 модулям

| Модуль | Контракт MODULE_CONTRACTS | Каталог | Результат |
|---|---|---|---|
| Identity & Access | Users, credentials, roles, permissions, memberships, sessions, grants | I-01..I-10 | Согласовано; I-06 Membership остаётся Open и необязательной. |
| Knowledge Core | Canonical identity, stable IDs, type registry, aliases, lifecycle, duplicates, merge/retire | K-01..K-09; P-01..P-06 | В целом согласовано; K-07/S-06 и K-08/S-03/S-04 требуют явного разделения identity и профиля. |
| Content Management | Content item/body/revisions/metadata/hierarchy/rendering source | C-01..C-09 | Согласовано; C-03/C-04/C-08/C-09 классифицировать как value object/record/projection. |
| Epistemic & Scientific Apparatus | Claims/hypotheses profiles, arguments, evidence, sources, citations, assessment rationale | S-01..S-11 | Частично согласовано; Source ownership и связь S-06 с K-07 неоднозначны. |
| Graph & Relations | Relations, relation type registry/groups, endpoint validation, versions, graph projection definitions | G-01..G-06 | G-05 owner расходится: каталог назначает Administration & Audit, контракт — Graph & Relations. Исправить. |
| Editorial Workflow | Submissions, assignments, reviews, decisions, publication lifecycle, COI | E-01..E-09 | Согласовано; publication/visibility semantics должны быть разделены. |
| Import & Data Quality | Jobs, manifests, fingerprints, quarantine, staging, issues, reconciliation | M-01..M-10 | Согласовано. |
| Search & Discovery | Search docs, index versions, ranking config, jobs, lag | F-01..F-05 | Согласовано; только производные записи. |
| Learning | Paths, steps, curation, progress | L-01..L-06 | Согласовано. |
| AI Assistance | Jobs, allowlist references, tool calls, suggestions, outcomes, provenance | A-01..A-08 | Согласовано; A-02 governance через Administration, но policy execution у AI. |
| Public Experience | Public view models, navigation, page composition | U-01..U-04 | Согласовано; исключительно производные записи. |
| Administration & Audit | Audit events, operational settings, governed taxonomy, audit access policy | P-08; O-01..O-05; O-02 | Частично согласовано: дублирование audit; O-02 ownership не должен означать владение всеми доменными словарями. |

## 5. Замечания и требуемые исправления

### DM-AUD-001 — Не назначен класс K/D/V/R/P для каждой строки каталога
**Приоритет:** High.  
В начале каталога определены пять классов, но строки сущностей не маркируют класс последовательно. Это не позволяет понять, что является агрегатом/записью, вложенным value object, справочником или проекцией.

**Действие:** добавить колонку Class к каждому каталожному ID и назначить класс предварительно. Не считать класс автоматическим решением о таблице.

### DM-AUD-002 — Несогласованное владение relation registry/group
**Приоритет:** High.  
MODULE_CONTRACTS относит relation type registry и groups к Graph & Relations и предоставляет Administration & Audit команду administerRelationTypes. ENTITY_CATALOG назначает G-05 (группа отношений) Administration & Audit, а G-01 одновременно Graph & Relations / governed by Administration.

**Предлагаемое разрешение:** Graph & Relations — единственный владелец G-01 и G-05, endpoint/type invariants и lifecycle. Administration & Audit предоставляет делегированное governance/administration permission и audit, но не пишет напрямую в хранилище Graph. Требуется согласовать в каталоге.

### DM-AUD-003 — Дублируется каноническая audit event
**Приоритет:** High.  
P-08 и O-03 описывают одно и то же событие аудита и оба отнесены к Administration & Audit.

**Предлагаемое разрешение:** оставить P-08 как единственную каноническую запись Audit Event; O-03 удалить из списка самостоятельных сущностей либо сделать явным alias на P-08. Audit append-only, query access и audit-of-audit остаются инвариантами Administration & Audit.

### DM-AUD-004 — Двойная идентичность Source
**Приоритет:** High.  
K-07 — канонический узел «Источник или исследование» под Knowledge Core. S-06 — «Источник научного аппарата» под Scientific Apparatus; описание запрещает вторую identity, но MODULE_CONTRACTS одновременно называет sources owned data Scientific Apparatus и команду registerSource.

**Предлагаемое разрешение:** Knowledge Core владеет canonical source identity (K-07). Scientific & Epistemic Apparatus владеет научным профилем/оценками/отношениями использования источника и Citation (S-06/S-07), ссылающимися на K-07. Команда registerSource должна быть уточнена как orchestration/команда регистрации canonical identity через Knowledge Core плюс создание scientific profile в Scientific Apparatus, либо разделена на две команды. Один source ID.

### DM-AUD-005 — Не разведены canonical node и scientific records для Claim/Argument/Evidence
**Приоритет:** High.  
K-04 и K-08 — узлы графа под Knowledge Core; S-01..S-05 — научные профили/записи под Scientific Apparatus. Каталог говорит о различии, но не определяет ссылочную связь и lifecycle.

**Действие:** в логической модели представить K-04/K-08 как identity-bearing node records, а S-01..S-05 — как профиль/научные записи, ссылающиеся на каноническую identity, если такая node identity существует. Evidence может быть научной записью без graph node. Claim/Hypothesis и Argument/Evidence не превращать в новые верхнеуровневые типы.

### DM-AUD-006 — Неоднозначность provenance и lifecycle cross-cutting записей
**Приоритет:** High.  
P-07, P-09, P-10 заявлены с владельцем «владелец соответствующей записи», а G-04 отдельно содержит provenance relation. Это правильно как принцип, но не задаёт самостоятельную модель хранения.

**Действие:** считать provenance/state history/retention marker встроенными компонентами или подчинёнными записями соответствующего owning aggregate, а не общими таблицами с произвольной записью всех модулей. G-04 — специализированная provenance relation, связанная с G-02. Общая audit event P-08 принадлежит Administration & Audit.

### DM-AUD-007 — Управляемые справочники и методики оценки имеют неоднозначного владельца
**Приоритет:** Medium.  
O-02 допускает Administration & Audit или доменного владельца; S-11 — Administration & Audit совместно с научным владельцем политики. Контракт запрещает Administration обходить доменные инварианты и определяет governed taxonomy administration ports.

**Действие:** каждый справочник хранится у доменного владельца, который обеспечивает его семантические инварианты; Administration & Audit предоставляет governance permissions, аудит и общие процедуры изменения. Для S-11 научная семантика принадлежит Scientific Apparatus, а административное утверждение/управление версиями политики — через governance port. Не создавать универсальный центральный справочник всех доменов.

### DM-AUD-008 — Visibility, route и operational records недостаточно отделены от доменных данных
**Приоритет:** Medium.  
FR-012/NFR-004 требуют изоляции draft/review/private данных во всех публичных поверхностях; FR-024 требует стабильных маршрутов. U-01/F-01/G-06 покрывают проекции, но не определено, где живут publication visibility policy и route resolution. O-05 смешивает доменную диагностику и Infrastructure & Operations.

**Действие:** visibility/publication state остаётся в owning workflow/policy contracts и безопасных проекциях, не отдельным дублирующим статусом. Route resolution использует стабильную canonical identity/alias и Public Experience route contract. O-05 ограничить операционной диагностикой; инфраструктурные health/metrics/logs/backup не превращать в доменные сущности без отдельной потребности.

## 6. Предварительное распределение классов

Это классификация-кандидат для следующей редакции каталога, не решение о физической таблице.

- **K:** K-01..K-09.
- **D:** G-02; C-01/C-02; S-01..S-07/S-09/S-10; E-01..E-09; I-01..I-07; M-01..M-10; L-01/L-04/L-05; A-01/A-04..A-07.
- **V:** G-03/G-04; C-03/C-04/C-05/C-08; S-08; P-07/P-09/P-10; I-08/I-09; L-02/L-03/L-06; A-08.
- **R:** G-01/G-05; S-11; I-03/I-04/I-10; A-02/A-03; O-02; часть O-01.
- **P:** G-06; C-09; P-08; F-01..F-05; U-01..U-04; O-05.
- **Open / уточнить:** P-01..P-06 — отдельные доменные записи либо части Knowledge Core aggregate; I-06 — включать только после подтверждения membership use case; O-01/O-04 — уточнить границу конфигурации и запроса аудита.

Классификация намеренно не фиксирует таблицы: некоторые D могут стать вложенными компонентами, а некоторые V/R могут требовать отдельного хранения из-за версионирования/управления.

## 7. Готовность к логической ER-модели

**Статус: Not Ready for baseline ER.**

До начала базовой ER-модели необходимо:
1. Внести DM-AUD-001..008 в ENTITY_CATALOG и отразить однозначное ownership.
2. Устранить двойную identity Source и определить ссылки scientific profiles на Knowledge Core.
3. Развести Claim/Hypothesis/Argument/Evidence как canonical node identity vs scientific records.
4. Устранить P-08/O-03 duplication и определить cross-cutting provenance/lifecycle representation.
5. Разделить domain-owned reference data и Administration governance.
6. Зафиксировать visibility/route/projection invariants и определить границу operational observability.
7. Повторно прогнать FR/NFR coverage и ownership review; целевой результат — 25/25 без Partial blocker, все 12 модулей имеют однозначное ownership.

После выполнения допускается создать `LOGICAL_DATA_MODEL.md`: сущности и агрегаты, cardinalities, optionality, uniqueness, referential integrity, lifecycle/versioning, cross-module references и транзакционные границы. SQL, migrations и production implementation остаются вне текущего шага.
