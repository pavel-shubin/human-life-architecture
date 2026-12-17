# AZH — повторный аудит каталога сущностей

**Документ:** AZH-DATA-MODEL-AUDIT  
**Версия:** 0.2.0  
**Дата:** 2026-12-17  
**Статус:** Passed — каталог 0.2.0 согласован с требованиями и контрактами на уровне инвентаризации; разрешён переход к логической модели  
**Проверяемые документы:** `ENTITY_CATALOG.md` 1.0.0; `REQUIREMENTS.md` 1.0.0; `TRACEABILITY.md` 1.0.0; `MODULE_CONTRACTS.md` 1.0.0; `DOMAIN_MODEL.md` 1.0.0.

## 1. Итог повторной проверки

После устранения DM-AUD-001..008 выполнена повторная документарная сверка.

- 25/25 функциональных требований учтены; Partial blockers не осталось.
- 20/20 нефункциональных требований имеют явное место обеспечения: в доменной модели, module contract, инфраструктурном ограничении или проверяемом критерии.
- Все 12 доменных модулей имеют однозначное владение каноническими записями в каталоге.
- 101 каталожная запись имеет класс K/D/V/R/P; дублирующего ID нет.
- Сохраняются ровно девять типов графовых узлов и восемь групп отношений.
- O-03 удалён как дубль P-08; Source identity и scientific profiles разведены.
- Catalog 0.2.0 готов к переходу к логической модели.

**Ограничение:** Passed означает согласованность проектной инвентаризации и ownership, а не наличие runtime-реализации, SQL-схемы, API или фактическое выполнение NFR. Кардинальности, optionality, уникальность, ссылочная целостность и aggregate boundaries подлежат явному определению в `LOGICAL_DATA_MODEL.md`.

## 2. FR coverage — 25/25

| ID | Отражение в каталоге/контрактах | Итог |
|---|---|---|
| FR-001 | K-01..K-09; стабильный ID и identity invariants Knowledge Core | Covered |
| FR-002 | K-01..K-09; единый canonical identity registry Knowledge Core | Covered |
| FR-003 | K-01..K-09; фиксированная девятитипная таксономия | Covered |
| FR-004 | G-01, G-05; восемь групп и relation type registry Graph & Relations | Covered |
| FR-005 | G-01/G-05; доменное владение Graph & Relations, delegated governance port Administration & Audit | Covered |
| FR-006 | G-03/G-04 и P-07; rationale/provenance с ownership у соответствующего агрегата | Covered |
| FR-007 | G-01..G-05; семантика логических/дискуссионных отношений отделена от epistemic status | Covered |
| FR-008 | G-06; перестраиваемые graph projections | Covered |
| FR-009 | G-02, P-01/P-09; версии и история отношений/сущностей у owning module | Covered |
| FR-010 | P-03..P-06; aliases, duplicate candidates, merge/retire с историей | Covered |
| FR-011 | E-01..E-09; editorial workflow и permission-gated transitions | Covered |
| FR-012 | E-06; authoritative publication visibility, IAM ACL, безопасные U/F/G projections | Covered |
| FR-013 | M-01..M-10; quarantine → validate → stage → preview → approve → apply → reconcile/report | Covered |
| FR-014 | M-01..M-10; immutable preview binding, fingerprint, approval, idempotency/reconciliation invariants | Covered |
| FR-015 | F-01..F-05; производный индекс, ACL/visibility-aware; engine remains Open | Covered |
| FR-016 | K-01..K-09 и G-06; фильтрация девяти типов как query/projection behavior | Covered |
| FR-017 | A-01..A-08; suggestion, validation, human decision, owning-module command | Covered |
| FR-018 | P-08; единственная canonical append-only Audit Event запись | Covered |
| FR-019 | C-01..C-09; один канонический версионируемый источник контента и derived render | Covered |
| FR-020 | L-01..L-06; learning paths/steps/progress с canonical references | Covered |
| FR-021 | I-01..I-10; roles, permissions, grants, scopes, effective access policy | Covered |
| FR-022 | I-03..I-10 и E-02/E-05; технические и научно-редакционные полномочия разделены | Covered |
| FR-023 | E-05..E-08; correction/retraction/withdrawal/emergency unpublish с историей и audit | Covered |
| FR-024 | U-01..U-04 плюс K-identity/P-03; stable routes, aliases, direct URL/history/not-found contract | Covered |
| FR-025 | A-05..A-08 и P-08; AI provenance и human decision actor/outcome | Covered |

**Итог FR:** 25 Covered, 0 Partial, 0 Uncovered.

## 3. NFR coverage — 20/20

NFR не превращаются автоматически в доменные сущности. Сквозные требования покрываются архитектурными инвариантами, инфраструктурными механизмами и тестами.

| ID | Отражение/механизм | Итог |
|---|---|---|
| NFR-001 | 12 модульных ownership boundaries и запрет cross-module persistence access | Cross-cutting — covered |
| NFR-002 | K/G/C/S/P: canonical references, relation endpoints, content revisions, citations | Covered |
| NFR-003 | I-03..I-10; deny-by-default и server-side authorization | Covered |
| NFR-004 | E-06 visibility decision + IAM ACL + fail-closed U/F/G/cache/export projections | Covered |
| NFR-005 | M-01..M-10; quarantine/staging/validation; numeric limits/scanner — этап 10 | Covered |
| NFR-006 | P-08 append-only audit events и audit-of-audit | Covered |
| NFR-007 | G-06 и Public Experience accessible list/table alternative | Cross-cutting — covered |
| NFR-008 | Public Experience accessibility criteria и тесты интерфейса | Cross-cutting — covered |
| NFR-009 | Infrastructure & Operations workload baseline, metrics и SLO targets после измерений | Cross-cutting — covered; numeric targets Open |
| NFR-010 | Модульный монолит и ADR gate для service split | Cross-cutting — covered |
| NFR-011 | Infrastructure & Operations backup/restore, restore drill, RPO/RTO | Cross-cutting — covered; numeric targets Open |
| NFR-012 | O-05 как инфраструктурная observability, не доменная запись Administration & Audit | Cross-cutting — covered |
| NFR-013 | Local profile portability и configuration constraints | Cross-cutting — covered |
| NFR-014 | A-02/A-03 allowlist и Identity & Access; outbound default-deny | Covered |
| NFR-015 | P-07, G-04 и владельческие provenance components для import/merge/publication/relation changes | Covered |
| NFR-016 | Deployment profiles Infrastructure & Operations; публичная целевая платформа | Cross-cutting — covered |
| NFR-017 | Local profile loopback-only и privileged endpoint network policy | Cross-cutting — covered |
| NFR-018 | C-09, G-06, F-01..F-05, U-01..U-04 — version-aware rebuildable projections | Covered |
| NFR-019 | A-01..A-08, IAM and P-08; no direct DB access, permission inheritance, human approval | Covered |
| NFR-020 | 12 module contracts, architecture/contract tests на этапе 5/15 | Cross-cutting — covered |

**Итог NFR:** 20/20 учтены; 9 покрываются конкретными предметными записями/процессами, 11 — сквозными архитектурными и инфраструктурными механизмами. Численные цели NFR-009/NFR-011 остаются Open по принятому решению и не блокируют логическую ER-модель.

## 4. Ownership — все 12 модулей

| Модуль | Каноническое владение по каталогу | Проверка |
|---|---|---|
| Identity & Access | I-01..I-10; access roles/permissions/scopes/policies | Pass |
| Knowledge Core | K-01..K-09; P-01..P-06; canonical identity, aliases, merge/retire | Pass |
| Content Management | C-01..C-09 | Pass |
| Epistemic & Scientific Apparatus | S-01..S-11; scientific profiles/records; no canonical K-04/K-07/K-08 identity | Pass |
| Graph & Relations | G-01..G-06; relation types and eight groups | Pass |
| Editorial Workflow | E-01..E-09; publication visibility decision | Pass |
| Import & Data Quality | M-01..M-10 | Pass |
| Search & Discovery | F-01..F-05; derived index/config/jobs | Pass |
| Learning | L-01..L-06 | Pass |
| AI Assistance | A-01..A-08; scenario/model allowlist | Pass |
| Public Experience | U-01..U-04; derived public views/routes | Pass |
| Administration & Audit | P-08; O-01/O-04; delegated governance/audit ports | Pass |

Infrastructure & Operations остаётся сквозной технической ответственностью, не 13-м доменным модулем. O-05 observability/backup/restore records относятся к инфраструктурной области и не дают Administration & Audit владение чужими operational stores.

## 5. Диспозиция DM-AUD-001..008

| Finding | Исправление | Результат |
|---|---|---|
| DM-AUD-001 — Class K/D/V/R/P отсутствовал построчно | Добавлена колонка Class для всех 101 строк; значения предварительные, не равны решению о таблицах | Resolved |
| DM-AUD-002 — G-05 ownership conflict | G-01/G-05 принадлежат Graph & Relations; Administration & Audit — только delegated governance | Resolved |
| DM-AUD-003 — P-08/O-03 duplicate | P-08 — единственная Audit Event запись; O-03 удалён | Resolved |
| DM-AUD-004 — Source identity split | K-07 — canonical Source identity; S-06 — scientific profile reference; registerSource orchestrated via Knowledge Core | Resolved |
| DM-AUD-005 — Claim/Argument/Evidence ambiguity | K-04/K-08 — canonical graph identities; S-01..S-04 — scientific records/profiles with explicit optional canonical references | Resolved |
| DM-AUD-006 — Provenance/lifecycle storage ambiguity | P-07/P-09/P-10 — aggregate-owned components; G-04 — Graph-owned relation provenance; P-08 — central audit event | Resolved |
| DM-AUD-007 — Reference data ownership | Domain dictionaries owned by semantic domain modules; Administration & Audit only governance ports | Resolved |
| DM-AUD-008 — Visibility/routes/operations boundaries | E-06 publication visibility; IAM ACL; Public Experience resolver; O-05 Infrastructure & Operations | Resolved |

## 6. Structural validation of catalog 1.0.0

Проверки после read-back из GitLab `main`:

- 101 строки каталога распознаны; каждая содержит ровно один класс из K/D/V/R/P.
- 13 таблиц каталога имеют согласованную колонку Class.
- Duplicate catalog IDs: 0.
- O-03: отсутствует.
- G-01..G-06: Graph & Relations; G-05 включён.
- S-06: Scientific source profile; canonical reference K-07.
- P-08: единственная Audit Event запись.
- O-05: Infrastructure & Operations, не доменный модуль.
- Все 12 модулей присутствуют в ownership summary.
- MODULE_CONTRACTS синхронизирован по Source profile/orchestration, relation registry/groups и delegated governance.
- Девять node types и восемь relation groups не расширены.

Это структурная и документарная проверка; она не заменяет проверку cardinality, normalization, referential constraints или runtime.

## 7. Разрешение на следующий артефакт

**Статус: Ready for logical data model.**

Каталог 1.0.0 прошёл повторную проверку и может быть зафиксирован как baseline версии 1.0.0. Следующий артефакт — `docs/data-model/LOGICAL_DATA_MODEL.md`, который должен определить:

1. агрегаты и entity boundaries по каждому owning module;
2. связи, cardinalities, optionality и participation constraints;
3. canonical references между модулями без cross-module table ownership;
4. uniqueness, identity resolution, aliases, merge/retire;
5. content/relation/entity/profile versioning и temporal validity;
6. provenance, audit, lifecycle and retention boundaries;
7. publication visibility vs IAM authorization vs public projections;
8. import orchestration and idempotency boundaries;
9. candidate keys, referential integrity and deletion/update semantics;
10. unresolved decisions and traceability to FR/NFR.

Не создавать SQL, PostgreSQL DDL или миграции на этом шаге. Физическая модель-кандидат будет отдельным последующим результатом этапа 3 после аудита логической модели.
