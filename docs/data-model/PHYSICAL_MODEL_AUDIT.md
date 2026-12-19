# HLA — аудит физической модели данных

**Документ:** HLA-PHYSICAL-MODEL-AUDIT  
**Версия:** 1.11.11  
**Дата:** 2026-12-19  
**Статус:** Draft — P-07 evidence checkpoint; NOT PASSED; owner acceptance not requested  
**Проверяемые артефакты:** LOGICAL_DATA_MODEL.md 0.3.0 (Accepted); DATA_DICTIONARY.md 0.2.0; ENTITY_CATALOG.md 1.0.0; MODULE_CONTRACTS.md 1.0.6; WORKFLOWS.md 1.0.5; REQUIREMENTS.md 1.0.0; TRACEABILITY.md 1.0.0; PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_DATA_DICTIONARY.md 0.13.7; PHYSICAL_CORRECTIVE_DESIGN.md 0.7.3; PHYSICAL_ER_REGISTRY.md 0.4.2; PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.7.3; PHYSICAL_LIFECYCLE_STATE_MACHINES.md 0.10.8; PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md 0.11.10; PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5; PHYSICAL_EVENT_CONTRACTS.md 1.1.6; PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.3; PHYSICAL_INTEGRITY_MATRIX.md 0.5.0; PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1; PHYSICAL_TRACEABILITY.md 0.1.0; PHYSICAL_ER_VIEWS.md 0.3.0; PHYSICAL_ER_COVERAGE.md 0.4.1 (historical snapshot); IAM_ACCESS_CONTROL_MODEL.md 0.3.3; IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0; ADR-005 0.4.2; ADR-005_PARSER_SECURITY_PROBE.md 0.1.0; adr005-harness/parser_security_probe.py; ADR-005 fixtures 0.4.0; ADR-005 comparison run 0.1.0; ADR-005 harness; P07_SQLITE_CONSTRAINT_PROBE.md 0.1.0; p07-db-probes/sqlite_constraint_probe.py; P07_SQLITE_EXTENDED_PROBE.md 0.1.0; p07-db-probes/sqlite_extended_probe.py; P07_TYPED_REFERENCE_RESOLVER_TEST_PLAN.md 0.1.1; P07_IAM_INVARIANT_PROBE.md 0.1.0; p07-iam-probes/iam_invariant_probe.py; P07_EVENT_GATE_RECONCILIATION.md 0.1.1; P07_WORKLOAD_ACL_BENCHMARK_PROTOCOL.md 0.1.2; P07_EVIDENCE_GATE_REGISTER.md 0.6.13; P07_UNIFIED_EXECUTION_PACKAGE.md 0.1.9; P07_INTEGRATED_CLOSURE_PLAN.md; P07_PACKAGE_02_RESOLVER_EVIDENCE_002.md; p07-resolver/package02_remaining_resolver_probe.py; package02-resolver-evidence-summary-002.json; P07_5_EXECUTION_CHECKPOINT_003.md; P07_EVENT_OWNER_DECISION_BATCH.md 0.1.2; P07_OWNER_DECISION_BATCH.md 0.1.1; P07_IAM_BOUNDARY_PROBE_002.md; P07_TYPED_RESOLVER_TESTDOUBLE_PROBE.md; P07_WORKLOAD_ACL_CORRECTNESS_001.md; P07_DATABASE_SEARCH_TECH_EVIDENCE.md 0.1.0; P07_IAM_CAPABILITY_INVENTORY.md 0.1.3; P07_PRIVACY_DATA_INVENTORY.md 0.1.0; ADR-017 and ADR-018.

## 1. Итог

Подготовлен PostgreSQL physical candidate, не утверждающий окончательный стек (ADR-009 Open). Документ задаёт schema namespaces по 12 модулям, кандидатные таблицы, ключи, типы, локальные FK, cross-module reference policy, критические ограничения, индексы, транзакции и миграционный подход.

**Статус: Draft / review required.** Это не Passed audit и не разрешение на SQL/DDL.

## 2. Статическая сверка

| Проверка | Ожидаемое | Результат |
|---|---|---|
| Module schemas | 12 domain namespaces + optional ops | 12/12 domain schemas mapped |
| Ownership | Каждый модуль пишет только в свои таблицы | Mapped by schema; DB privilege enforcement still required |
| Cross-module FK | Запрещены | Typed references proposed; verify DDL later |
| Graph taxonomy | 9 node types / 8 relation groups | Preserved |
| K-04 profile XOR | Claim XOR Hypothesis | Subtype slot/transaction enforcement proposed |
| K-08 profile XOR | Argument XOR Evidence | Subtype slot/transaction enforcement proposed |
| Argument completeness | Complete requires Premise + Conclusion | Aggregate validation + deferred trigger candidate |
| Evidence assessment scope | Whole Evidence or component belonging to it | Composite local FK proposed |
| Canonical content | One versioned source | One content_body per revision; payload format open |
| Editorial snapshot | Exact target and snapshot | Typed target + snapshot token |
| Provenance and audit | Owner-specific provenance; central append-only audit | Mapped |
| Search/graph/public projections | Derived and rebuildable | Separate owner schemas |
| Privacy/retention | No invented policy | Deferred gate preserved |
| Requirements | 25 FR / 20 NFR | Logical coverage carried forward; physical row-level matrix pending |

## 3. Findings requiring resolution or explicit disposition

| ID | Severity | Finding | Required action |
|---|---|---|---|
| PM-AUD-001 | High | K-04/K-08 XOR requires cross-table subtype integrity; slot pattern needs exact relational constraint | Partially addressed — PHYSICAL_ENFORCEMENT_DESIGN.md specifies authoritative slot, family/kind CHECK, deferred cross-table validation and concurrency lock; SQLite synthetic probes cover XOR but do not validate HLA schema or concurrency races; PostgreSQL engine validation unavailable. |
| PM-AUD-002 | High | Polymorphic refs (Citation, Submission, Learning, Grant, Audit) need per-kind validation | Partially addressed — 31/31 registry fields reconciled; bounded synthetic test doubles cover 20/31 fields (historical 8-field run: 100/100; run 002: 12-field run, 136/136); 11/31 still require owner-policy clarification; 0 production owner adapters; complete permission matrix and runtime visibility enforcement remain open. |
| PM-AUD-003 | High | content_element parent/revision composite ownership and root sibling uniqueness need precise keys | Partially addressed — PHYSICAL_INTEGRITY_MATRIX.md 0.5.0 specifies same-revision/scope composite self-FKs and root uniqueness alternatives; SQLite synthetic cycle and deferrability probes pass, but actual candidate schema, root uniqueness and PostgreSQL behavior remain unverified. |
| PM-AUD-004 | High | Coverage of all 101 catalog entries not demonstrated | Addressed at documentary mapping level — PHYSICAL_DATA_DICTIONARY.md 0.13.5 maps all 101/101 Entity Catalog IDs; re-open only if catalog or mapping changes. |
| PM-AUD-005 | High | Provenance, lifecycle, alias/merge and version semantics need complete aggregate reconciliation and corrective model design | Partially addressed — 104/104 candidate IDs and corrective field lists reconciled; seven stale ER key/reference summaries synchronized; 50/50 aggregate kinds and 296 transition edges cross-checked. Five transition-code ambiguities, per-code field applicability profiles, exact per-aggregate provenance mapping and typed/event owner gates remain. |
| PM-AUD-006 | Medium | Delete/update actions and FK deferrability matrix incomplete | Addressed at static/documentary reconciliation level — PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1 proves exact equality of 60 inventory child columns and 60 expanded matrix columns (60 constraint rows: 57 simple + 3 composite; 63 memberships); engine-specific execution/validation remains |
| PM-AUD-007 | Medium | Row-level FR/NFR physical traceability absent | Addressed at documentary mapping level — PHYSICAL_TRACEABILITY.md 0.1.0 maps 25 FR and 20 NFR; runtime evidence remains future work |
| PM-AUD-008 | Medium | Index candidates lack query workload evidence | Partially addressed — Package 5 PR #25 passed 821/821 synthetic ACL Cartesian assertions; this is correctness-only evidence. Representative workload, DB/search EXPLAIN, p50/p95/p99 benchmark and SLO remain absent; no engine selected. |
| PM-AUD-009 | Medium | Outbox/inbox placement and event atomicity unresolved | Partially addressed — conditional producer-local outbox/consumer-local inbox atomicity is specified; 31 candidate event names and 141 candidate consumer assignments are inventoried. EVT-OPEN-001..008 still block approval of exact schemas, edges, durable audit and transport semantics. |
| PM-AUD-010 | Medium | Partitioning, retention and privacy erasure not numerically specified | Deferred privacy/legal + workload gate |
| PM-AUD-011 | Medium | Content body representation unresolved | Partially addressed — corpus run 002 passed 15/15 synthetic A/B/C round-trips / 51 assertions; component probe 420/420; parser/security 29/29; serializer-linked renderer/sanitizer probe 87/87 across F-02..F-06 and ten hostile inputs. F-01 provenance/permission, broader fuzz/property testing, migration/backward compatibility, editorial ergonomics and owner format selection remain open; ADR-005 remains Open. |
| PM-AUD-012 | Medium | Physical ER rendering and relationship coverage not verified | Passed at bounded documentary/render scope — 9/9 Mermaid blocks rendered with pinned Mermaid CLI 11.4.2; 3 compact ER views contain 63 unique entities, all 63/63 map to the 104-table exhaustive registry; 56 relationship lines are crosswalked against the integrity matrix, with six conceptual typed-reference links and nine intentionally omitted FK table-pairs explicitly documented. No DB/DDL/runtime relationship validation is claimed. |

## 4. Required constraints

- P-07 SQLite extended synthetic probe: 6/6 checks passed on SQLite 3.46.1; this is engine-behavior evidence only, not HLA schema validation.
- PostgreSQL server/client and container runtime were unavailable in the current execution environment; no PostgreSQL or cross-engine test is claimed.

- PostgreSQL remains candidate, ADR-009 Open.
- ADR-005 content format Open.
- No cross-module FKs or direct table access.
- LDM-OPEN-011 privacy/legal retention remains blocking for personal-data lifecycle implementation.
- No production DDL/migrations until physical audit Passed and owner acceptance.
- Runtime, concurrency, security and performance results are not claimed.

## 5. Next physical-model cycle

1. Create physical dictionary with types, nullability, keys and constraints.
2. Map all 101 catalog entries to table, value object, projection, storage port or deferred disposition.
3. Specify polymorphic target registries and local integrity enforcement.
4. Specify composite keys, root uniqueness and ordering.
5. Add row-level FR/NFR traceability and module ownership checks.
6. Add ER views, FK/delete behavior matrix and index-to-query map.
7. Resolve PM-AUD-001..012 and repeat audit/read-back.
8. Prepare physical acceptance package; request explicit owner acceptance only after Passed audit.


## 6. Повторная сверка после физического словаря — 2026-12-17

Создан `docs/data-model/PHYSICAL_DATA_DICTIONARY.md` 0.1.0 Draft. Read-back из GitLab main подтверждён; извлечено 101/101 строк mapping по Catalog ID. Это закрывает факт наличия mapping, но не означает, что каждая физическая структура окончательно проверена.

| Finding | Новый статус | Основание / остаток |
|---|---|---|
| PM-AUD-001 | Partially addressed | Зафиксирован slot pattern, XOR, subtype kind/profile ID; точная межтабличная constraint/trigger реализация и race-safe доказательство остаются открытыми |
| PM-AUD-002 | High | Polymorphic refs (Citation, Submission, Learning, Grant, Audit) need per-kind validation | Partially addressed — all eight TR-OPEN-001..008 owner allowlist decisions remain accepted at design level; 31/31 field inventory reconciled; bounded owner-adapter test doubles passed 100/100 for 8/31 fields and the finite-policy boundary probe passed 88/88. Remaining 23/31 fields are blocked; no production owner resolver, full authorization matrix or runtime visibility enforcement was tested. |
| PM-AUD-003 | Partially addressed | Composite self-FK same-revision и root/non-root sibling uniqueness варианты описаны; конкретный DDL-safe strategy и cycle enforcement требуют DB review |
| PM-AUD-004 | Addressed at mapping level | 101/101 Entity Catalog IDs сопоставлены в PHYSICAL_DATA_DICTIONARY.md 0.13.5; отсутствующих catalog IDs нет. |
| PM-AUD-005 | Partially addressed | 104/104 ER registry rows now have a table-level disposition; underlying provenance, lifecycle transition, version snapshot and merge-consumer gaps remain. Retention/erasure stays under privacy/legal gate. |
| PM-AUD-006 | Addressed at static/documentary level | PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1: 60/60 distinct child columns, 63 memberships across 60 constraints (57 simple + 3 composite); DB-engine execution remains deferred. |
| PM-AUD-007 | Addressed at documentary mapping level | PHYSICAL_TRACEABILITY.md 0.1.0 maps 25/25 FR and 20/20 NFR; runtime evidence remains future work. |
| PM-AUD-008 | Medium | Index candidates lack query workload evidence | Partially addressed — synthetic workload/ACL correctness smoke passed 19/19 with 40 entities, 50 relations, 100 documents, 8 users and seed 20261218. This is not a representative workload baseline, DB/search EXPLAIN, p50/p95/p99 benchmark or SLO; no engine selected. |
| PM-AUD-009 | Partially addressed | Conditional producer-local outbox/consumer-local inbox atomicity specified; 31 candidate events/141 candidate consumer assignments inventoried; EVT-OPEN-001..008 remain. |
| PM-AUD-010 | Deferred gate | Partitioning/retention/erasure не определяются до privacy/legal policy и workload baseline |
| PM-AUD-011 | Medium | Content body representation unresolved | Partially addressed — corpus run 002 passed 15/15 synthetic A/B/C round-trips / 51 assertions; component probe 420/420; parser/security 29/29; serializer-linked renderer/sanitizer probe 87/87 across F-02..F-06 and ten hostile inputs. F-01 provenance/permission, broader fuzz/property testing, migration/backward compatibility, editorial ergonomics and owner format selection remain open; ADR-005 remains Open. |
| PM-AUD-012 | Open | ER views and relationship coverage still require validation/rendering |

### Проверка нового словаря

- Catalog mapping rows: 101.
- Explicit deferred: I-06.
- Explicit physical inventory gap: M-10.
- K-04/K-08 subtype XOR described.
- Content Element same-revision composite self-reference described.
- Evidence component ownership composite reference described.
- Typed target resolver families described.
- No SQL/DDL/migrations created.

### Следующие действия

1. Внести M-10 в physical inventory и согласовать его contract с import report/reconciliation.
2. Подготовить точную FK behavior/deferrability matrix по всем локальным FK.
3. Подготовить row-level FR/NFR physical traceability.
4. Подготовить ER views и проверку отношений; отдельно зафиксировать, что renderer не запускался, если он недоступен.
5. Связать candidate indexes с query families из physical model; без workload не объявлять индексы оптимальными.
6. Продолжить PM-AUD-001..003 до однозначного constraint design.
7. Повторить аудит после этих изменений.

Статус аудита остаётся Draft / review required. Отдельная приёмка физической модели не запрашивается.


## 7. Дополнительные артефакты второго цикла — 2026-12-17

Созданы:
- `PHYSICAL_TRACEABILITY.md` 0.1.0 — построчное отображение 25/25 FR и 20/20 NFR на физические candidate structures и будущие evidence.
- `PHYSICAL_INTEGRITY_MATRIX.md` 0.1.0 — candidate local FK, ON DELETE/UPDATE, nullability, deferrability, typed-reference resolvers и composite constraints.
- `PHYSICAL_ER_VIEWS.md` 0.1.0 — три Mermaid ER views и candidate index-to-query map.

Уточнённые dispositions:
- PM-AUD-006 Partially addressed: матрица подготовлена, но остаётся синхронизация с полной инвентаризацией и DB-specific verification.
- PM-AUD-007 Addressed at documentary mapping level: 25 FR + 20 NFR mapped; runtime tests не выполнены.
- PM-AUD-008 Partially addressed: query/index map подготовлена, но workload/explain evidence отсутствует.
- PM-AUD-012 Partially addressed: ER source подготовлен, renderer и полная relationship validation не запускались.

PM-AUD-001/002/003/005 остаются Partially addressed. PM-AUD-009 remains Open. PM-AUD-010 Deferred privacy/legal + workload gate. PM-AUD-011 Open under ADR-005. Audit status remains Draft / review required.


## 8. Third-cycle static reconciliation — 2026-12-17

New artifact: `PHYSICAL_ENFORCEMENT_DESIGN.md` 0.1.0 defines:
- authoritative K-04/K-08 subtype slot and deferred cross-table integrity algorithm;
- finite field-specific typed target allowlists, owner resolvers, snapshot/version checks and fail-closed behavior;
- producer-local outbox / consumer-local inbox with atomic local transactions and at-least-once delivery semantics.

Updated:
- `PHYSICAL_DATA_MODEL.md` 0.3.0 — module-local event ownership clarified; ops no longer treated as canonical domain outbox/inbox owner.
- `PHYSICAL_INTEGRITY_MATRIX.md` 0.3.0 — stale learning/AI table names removed; relation.relation_type_id added; matrix aligned to current physical inventory.
- `PHYSICAL_ER_COVERAGE.md` 0.1.0 — static table-node coverage inventory.

Static comparison:
- 90 candidate tables in physical inventory.
- 59 columns explicitly marked FK/PK-FK/self-FK in physical inventory; corresponding simple/composite rows are represented in integrity matrix. Nullable staging_record_id references are included.
- 22/104 tables are explicit nodes in the three ER overview diagrams; 82 are not represented as separate nodes. Therefore PM-AUD-012 remains partially addressed and the diagrams must not be described as exhaustive.
- No Mermaid renderer, DDL, DB, EXPLAIN, concurrency, security or performance tests were run.

Updated dispositions: PM-AUD-001/002/003/005 remain Partially addressed; PM-AUD-006 addressed at static/documentary column-to-matrix reconciliation level; PM-AUD-007 addressed at documentary mapping level; PM-AUD-008 Partially addressed; PM-AUD-009 Partially addressed; PM-AUD-010 Deferred; PM-AUD-011 Open; PM-AUD-012 Partially addressed. Overall audit remains Draft / review required; no owner acceptance requested.


## 9. Итог повторного аудита — 2026-12-17

Подготовлен `PHYSICAL_MODEL_REVIEW_REPORT.md` 0.1.0. Итог: **NOT PASSED**. Высокие замечания PM-AUD-001/002/003/005 остаются частично адресованными. PM-AUD-009 и PM-AUD-012 требуют дальнейшей детализации/проверки; PM-AUD-010 deferred, PM-AUD-011 Open. PM-AUD-004 закрыт на уровне mapping 101/101, PM-AUD-007 закрыт на уровне documentary traceability 25 FR/20 NFR.

Физическая модель не готова к owner acceptance. Пакет приёмки не выпускается и у владельца не запрашивается. SQL/DDL/migrations не разрешены. ADR-009 и ADR-005 остаются Open; LDM-OPEN-011 остаётся privacy/legal gate.


## 10. Fourth-cycle review — 2026-12-17

Added three review artifacts:
- PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.2.1 — row-level disposition for all 90 PHYSICAL_ER_REGISTRY entries (87 domain tables + 3 ops-owned tables). It retains LPR-001..008 and identifies unresolved corrective design; PM-AUD-005 remains Partially Addressed.
- PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.1.0 — field-specific candidate target sets and eight unresolved contract decisions TR-OPEN-001..008. The registry is not Approved; PM-AUD-002 remains Partially Addressed.
- PHYSICAL_EVENT_CONTRACTS.md 0.1.0 — candidate event envelope, producer/consumer inventory and module-local outbox/inbox placement. Exact event schemas and producer/consumer edges remain unapproved; PM-AUD-009 remains Partially Addressed.

Updated review notes:
- PM-AUD-005: table-level coverage is now 104/104, but provenance envelopes, lifecycle transition ledgers, immutable version scopes and merge consumer reconciliation remain incomplete in the authoritative physical model/dictionary. Privacy/legal retention stays deferred.
- PM-AUD-002: finite per-field candidate sets are now explicit; TR-OPEN-001..008, exact permissions/visibility rules and contract tests remain.
- PM-AUD-009: candidate event producers/consumers are enumerated; exact command-to-event mapping, payload schemas, sync/async edge decisions, audit durability and retry/replay policy remain open.
- PM-AUD-012: existing evidence remains 22/104 table nodes in three overview diagrams; no complete machine-readable relationship inventory or renderer validation has yet been established.

No changes to ADR-009, ADR-005 or LDM-OPEN-011. No SQL/DDL/migrations, database, Mermaid renderer, event transport, contract tests or runtime tests were run. Overall verdict remains **NOT PASSED**. No physical-model acceptance package is issued and no owner approval is requested.


## 11. FK matrix duplicate cleanup — 2026-12-17

PHYSICAL_INTEGRITY_MATRIX.md обновлён до 0.4.0. Повторная статическая проверка обнаружила и устранила семь повторных строк ссылок в addendum; после дедупликации осталось 69 уникальных relationship/reference rows: 60 local-FK candidate rows и 9 typed/no-direct-FK rows.

Обнаружено расхождение с ранее заявленными 59 FK-marked columns в PHYSICAL_DATA_MODEL.md. Счётчики относятся к разным единицам (relationship rows, columns, composite FK members), но их точное соответствие ещё не доказано. PM-AUD-006 остаётся Partially Addressed; требуется column-level reconciliation между physical inventory, integrity matrix и composite FK definitions. Предыдущее утверждение о полном соответствии всех 59 колонок не считать окончательно подтверждённым до этой проверки.

Никаких FK/DDL/database tests не выполнялось. ADR-009 Open. Overall audit remains **NOT PASSED**; owner acceptance не запрашивается.


## 12. Fifth-cycle ER registry review — 2026-12-17

Owner decision recorded: retain three compact thematic ER views and maintain an exhaustive static registry instead of expanding overview diagrams into a single unreadable diagram.

New/updated artifacts:
- PHYSICAL_ER_REGISTRY.md 0.1.0 — 90/90 candidate tables; 60 unique local-FK relationship rows; 40 field-specific typed-reference contracts; 9 typed/no-direct-FK matrix crosswalk rows.
- PHYSICAL_ER_COVERAGE.md 0.2.0 — records the owner decision and distinguishes overview node coverage (22/90) from full static registry coverage (90/90).
- PHYSICAL_ER_VIEWS.md 0.2.0 — links overview diagrams to the exhaustive registry.

Static checks on the generated registry:
- 90 unique schema.table IDs, no duplicate IDs.
- 60 local-FK relationship rows, no duplicate row IDs.
- 40 typed-reference contract rows, no duplicate row IDs.
- Table classification totals: 41 local-FK-bearing, 17 typed-ref-only, 9 both, 23 root/registry/projection/independent (sum 90).

PM-AUD-012 is Partially Addressed at documentary inventory level, not Passed: Mermaid renderer validation, owner contract review and database-level validation remain open. PM-AUD-006 remains Partially Addressed because 60 relationship rows have not yet been reconciled column-by-column against the historical 59 FK-marked column count. PM-AUD-002 remains Partially Addressed pending TR-OPEN-001..008. Overall verdict remains **NOT PASSED**. No SQL/DDL/migrations or runtime tests.


## 13. Sixth-cycle FK column reconciliation — 2026-12-17

PM-AUD-006 is now **Addressed at static/documentary reconciliation level**. PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1 was generated from PHYSICAL_DATA_MODEL.md 0.5.0 and PHYSICAL_INTEGRITY_MATRIX.md 0.5.0 and read back from GitLab main.

Verified:
- 60 local FK constraint rows: 57 simple + 3 composite;
- 63 child-column memberships across those constraints;
- 60 distinct physical FK child columns in inventory;
- 60 distinct child columns after expanding the matrix composite members;
- 0 missing inventory columns, 0 extra matrix columns, 0 duplicate inventory declarations;
- PK/FK, self-FK, nullable and reused composite-member columns explicitly accounted for.

The historical 59 count was incomplete because `science.evidence_assessment.component_id` was present in the composite constraint definition and data dictionary but was not explicitly named/marked as an FK member in the physical inventory; the inventory previously called it `component_ref`. PHYSICAL_DATA_MODEL.md 0.5.0 now uses `component_id nullable composite FK`.

This disposition is limited to static candidate-document reconciliation. PostgreSQL/other engine syntax, FK actions/deferrability support, DDL compilation, DB catalog comparison, concurrent behavior and runtime integrity tests remain unverified pending ADR-009 and implementation. Overall audit remains **NOT PASSED**; owner acceptance is not requested.


## 14. PM-AUD-005 row-level reconciliation checkpoint — 2026-12-17

`PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md` 0.2.0 has been read back from GitLab main. Its 90 table rows exactly cover `PHYSICAL_ER_REGISTRY.md` 0.2.0: 87 domain tables across 12 modules plus `ops.migration_history`, `ops.backup_catalog`, and `ops.health_snapshot`. Conditional module-local outbox/inbox patterns are separately identified and are not counted as fixed ops tables. PDM-OPEN entries are questions, not tables.

PM-AUD-005 remains **Partially Addressed**, not closed. The new artifact completes table-level documentary coverage but identifies unresolved model gaps:
- provenance actor/source/method/reason/operation envelope is incomplete in multiple aggregates;
- current state columns do not provide complete immutable transition histories;
- version scopes/snapshot coverage are inconsistent or implicit;
- canonical entity aliases, external identifiers and public route aliases require distinct resolver/history contracts;
- merge consumer reconciliation commands and completion evidence are not yet specified;
- retention/erasure remains Deferred under LDM-OPEN-011.

No physical inventory/dictionary schema change, SQL/DDL/migration, database or runtime test is claimed by this checkpoint. Overall audit remains **NOT PASSED**; Stage 3 remains In Progress; owner acceptance is not requested.


## 15. Exact source-to-registry field reconciliation — 2026-12-17

The 0.2.1 lifecycle/provenance artifact records a separate comparison: 87/87 domain table IDs and field-list texts in PHYSICAL_DATA_MODEL.md 0.5.0 match PHYSICAL_ER_REGISTRY.md 0.2.0 exactly; the registry adds three ops-owned tables. The lifecycle matrix has 90 unique rows matching 90/90 registry IDs, with zero missing, extra or duplicate rows. This strengthens PM-AUD-005 documentary coverage only; it does not resolve the provenance/lifecycle/version/merge design gaps or change the NOT PASSED verdict.


## 16. Corrective design checkpoint — 2026-12-17

Created `PHYSICAL_CORRECTIVE_DESIGN.md` 0.1.0 (Draft) covering the six requested design areas: shared logical operation context; owner-local transition history; Knowledge Core lifecycle/merge protocol; merge impact for every currently registered typed-reference family; distinct Knowledge/Content/Science/Editorial/AI version contracts; and event envelope/merge acknowledgement semantics. Updated PHYSICAL_DATA_MODEL.md 0.6.0, PHYSICAL_DATA_DICTIONARY.md 0.2.0, PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.3.0, PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.2.0 and PHYSICAL_EVENT_CONTRACTS.md 0.2.0 with references and design crosswalks.

**PM-AUD-005 remains Partially Addressed.** The proposal is not yet an accepted physical inventory: new owner-local transition/provenance/merge structures and exact fields must be incorporated into the authoritative model/dictionary, then all affected registry rows and mappings reconciled. Existing 90/90 coverage is table-level only. PM-AUD-002 and PM-AUD-009 remain partial because target allowlists, payload schemas, consumer edges and operational delivery policies are not approved. Overall audit remains **NOT PASSED**; owner acceptance not requested.

Design-only checks: document updates and internal cross-references prepared; no database, DDL, migrations, renderer, concurrency or runtime tests executed. ADR-009/ADR-005 remain Open; LDM-OPEN-011 remains Deferred. No SQL/DDL/migrations created.

## 17. Owner decision and corrective inventory checkpoint — 2026-12-17

The owner explicitly approved CD-OPEN-001..010. PHYSICAL_CORRECTIVE_DESIGN.md 0.2.0 records the decisions. PHYSICAL_DATA_MODEL.md 0.7.0 adds 14 candidate structures (12 owner-local state_transition ledgers and knowledge.entity_resolution / knowledge.merge_consumer_status); PHYSICAL_DATA_DICTIONARY.md 0.3.0 specifies their field contracts; PHYSICAL_ER_REGISTRY.md 0.4.0 and PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.4.0 contain matching 14-row addenda. Expected inventory is 104 candidate tables. PHYSICAL_ER_COVERAGE.md 0.4.0 reports 22/104 intentional overview nodes and 82 omitted nodes.

**PM-AUD-005 remains Partially Addressed.** The design and physical structures are now materialized at candidate inventory level, but exact full 104-table source-to-registry field-list reconciliation, detailed aggregate-specific state-machine constraints, provenance field coverage, typed-reference allowlist closure, event schema/consumer-edge closure and all remaining audit findings still require verification. This checkpoint is not Passed and not owner acceptance.

PM-AUD-002 remains partial (TR-OPEN-001..008); PM-AUD-009 remains partial (EVT-OPEN-001..008). PM-AUD-012 remains partial pending Mermaid renderer/relationship validation; compact overview remains 22/104 by design. No DB/DDL/migration/runtime/concurrency/security/performance tests were run. ADR-009/ADR-005 Open; ADR-010 Open; LDM-OPEN-011 Deferred. No SQL/DDL/migrations created.


## 18. Exact 104-row reconciliation — 2026-12-17

Static source-to-registry verification completed:
- 104/104 unique schema.table IDs match across PHYSICAL_DATA_MODEL 0.7.0, PHYSICAL_ER_REGISTRY 0.4.0 and PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION 0.5.0; missing=0, extra=0, duplicate=0.
- 104/104 field-list entries match between PDM and ER registry (90 prior + 14 corrective structures); mismatches=0.
- All 14 new corrective structures appear in all three artifacts; 12 module-local transition ledgers and 2 Knowledge Core merge support structures.

This closes documentary inventory and field-list reconciliation for PM-AUD-005, not the entire finding. Remaining gaps: per-aggregate state machines and allowed transition/permission matrix; operation/provenance required/optional matrix by record family; canonical resolver and merge consumer semantics/contract tests; final typed-reference allowlists; event payload schemas, producer/consumer edges and audit/recovery guarantees; privacy/legal lifecycle gate; DB/runtime enforcement. PM-AUD-005 remains **Partially Addressed**. Overall audit remains **NOT PASSED**; no owner acceptance package; no SQL/DDL/migrations.


## 11. Re-review checkpoint — aggregate lifecycle matrix, 2026-12-18

New evidence: [PHYSICAL_LIFECYCLE_STATE_MACHINES.md](PHYSICAL_LIFECYCLE_STATE_MACHINES.md) 0.1.0 Draft.

PM-AUD-005 is advanced from table-level inventory reconciliation to candidate aggregate-specific state-machine coverage across 12/12 modules and the aggregate_kind lists already recorded in PDM §21.1. The matrix includes candidate states, legal transition allowlists, capability-key placeholders, guards, actor/reason/decision requirements, version and idempotency rules, terminality/reversibility, cross-module consumer behavior, provenance applicability and future contract-test criteria.

**Disposition remains Partially Addressed, not Resolved.** The following remain:
- State vocabulary and transition-code crosswalk require owner/module-contract review; the matrix is a Draft candidate.
- IAM permission keys are logical placeholders; ADR-010 role/scope/delegation/COI/MFA policy remains open.
- TR-OPEN-001..008 owner decisions accepted at design level; owner resolver contracts/evidence and tests remain open.
- EVT-OPEN-001..008 exact event schemas/edges and durable audit/transport semantics remain open.
- Knowledge Core resolver, merge/retire consumer completion and contract tests remain unexecuted.
- LDM-OPEN-011 privacy/legal retention and erasure remains Deferred.
- No DB constraints, trigger/transaction behavior, permission enforcement, event delivery, runtime or performance tests have been run.

Overall physical audit: **NOT PASSED**. Owner acceptance is not requested. No SQL/DDL/migrations are created or authorized.


## 12. PM-AUD-005 re-review — strict aggregate crosswalk, 2026-12-18

New evidence:
- `PHYSICAL_LIFECYCLE_STATE_MACHINES.md` 0.2.0 — candidate state machines for 50 aggregate kinds across 12 modules.
- `PHYSICAL_LIFECYCLE_CROSSWALK_AND_TEST_MATRIX.md` 0.1.0 — 50/50 aggregate structural crosswalk against PDM §21.1; dictionary/catalog, module command and workflow references; 25 explicit semantic/field/workflow findings (LSM-XW-001..025); 50 future aggregate test suites CT-*-01..N and 16 cross-cutting suites CT-X-001..016.

**PM-AUD-005 remains Partially Addressed.** Structural aggregate coverage is complete, but semantic and field-level reconciliation is not. High-impact unresolved items no longer include the IAM role/permission lifecycle omission (LSM-XW-001) or the core grant/policy field/scope/version/validity semantics (LSM-XW-002), which are addressed at design level by owner-approved ADR-017/018. Residual IAM items remain: capability/role/scope authorization matrix, service-principal identity (TR-OPEN-004), exact synchronous event/cache boundary (EVT-OPEN-006), and provider-specific credential provisioning/proof contracts (IAM-03); Knowledge lifecycle/merge state coupling; media scan/rights dimension conflation; scientific association mapping; editorial return-to-author, appeal outcomes, emergency unpublish and republish; import receipt field mapping and owner runtime implementation; search config/job retry; AI job edge enumeration; public projection requeue; admin governance recovery; plus capability policy, typed-reference allowlists, event edges, per-aggregate version/provenance fields and privacy/legal gates.

The crosswalk is documentary evidence only. IAM-01 and IAM-02 decisions improve field/semantic coverage but do not establish executable permission rules, DB constraints, resolver correctness, event delivery, transaction/concurrency behavior or runtime correctness. TR-OPEN-004 and EVT-OPEN-006 remain open. IAM-03/LSM-XW-003 is addressed at design level by owner-approved IAM_CREDENTIAL_ROTATION_MODEL.md 0.2.0; provider-specific provisioning/proof contracts and runtime enforcement remain unverified. No tests have been executed. No SQL/DDL/migrations are created or authorized. Overall physical audit remains **NOT PASSED**; owner acceptance is not requested.


## 13. IAM-03 decision impact — 2026-12-18

IAM-03-OPEN-01..05 are Accepted by owner and reconciled in the design artifacts. LSM-XW-003 is therefore **Addressed at design level**, not passed as an executable control. This reduces one semantic lifecycle gap within PM-AUD-005 but does not close PM-AUD-005: remaining aggregate lifecycle findings, field/provenance contracts, final typed-reference allowlists, event producer/consumer schemas and recovery semantics, ADR-010 capability policy, TR-OPEN-004, EVT-OPEN-006, privacy/legal gate LDM-OPEN-011, database-specific enforcement and runtime evidence remain.

Overall physical model audit remains **NOT PASSED**. No SQL/DDL/migrations, DB tests, contract tests, runtime/security/concurrency/performance tests were created or executed. No owner acceptance of the physical model is requested or implied.

## 14. P-01 design checkpoint — 2026-12-18

LSM-XW-008..010 Addressed at design level after owner acceptance of all eleven A decisions. PDM 0.18.0, dictionary 0.13.0, lifecycle 0.10.0, crosswalk 0.11.0, corrective design 0.7.0 and events 1.1.0 record the contracts. CT-CONT-05..08, CT-SCI-01..05 and CT-GRAPH-01..04 specified, not executed. Snapshot/lineage, association/assessment and taxonomy-version field mapping open; no new tables/columns approved. PM-AUD-005 remains partially addressed; TR-OPEN-004, EVT-OPEN-006, ADR-010, LDM-OPEN-011, ADR-005/009 and runtime/DB evidence remain open. Overall audit NOT PASSED; no DDL/SQL/migrations authorized; no physical-model acceptance.



## 15. P-02 Editorial Workflow decision impact — 2026-12-18

Owner accepted LSM-XW-011..013, option A throughout. Canonical submission machine codes and display-label separation; ChangesRequested return from triage/review; same submission identity with new review cycle and exact snapshot on resubmission; immutable appeal outcomes Uphold/ReopenReview/Remand; one publication_schedule identity per attempt with retry as a new identity; explicit republish event/snapshot; emergency unpublish with durable audit and mandatory post-review are addressed at design level. Updated PDM 0.18.1, dictionary 0.13.1, lifecycle 0.10.1, crosswalk 0.11.1, corrective design 0.7.1, event contracts 1.1.1, WORKFLOWS 1.0.2 and MODULE_CONTRACTS 1.0.3. Future CT-EDIT-05..09 specified, not executed.

LSM-XW-011..013 are not verified in executable behavior. Appeal outcome representation, review-cycle/snapshot linkage, publication-attempt lineage and emergency-review obligation require field-level reconciliation; no new tables/columns are approved. ADR-010, EVT-OPEN-006, review-model policy, TR-OPEN-002 and LDM-OPEN-011 remain open/deferred. PM-AUD-005 remains Partially Addressed; overall physical audit remains NOT PASSED. No DDL/SQL/migrations or runtime tests were performed or authorized.

## 16. P-03 design reconciliation checkpoint — LSM-XW-014

Owner accepted all five P-03 decisions, option A throughout. Retry/resume identity and checkpoint, strict cancellation/rejection boundary, owner-local durable receipts, receipt-based staging recovery and the final Reported gate are now specified consistently in PDM 0.18.2, dictionary 0.13.2, lifecycle 0.10.2, crosswalk 0.11.3, corrective design 0.7.2, event contracts 1.1.2, WORKFLOWS 1.0.3 and MODULE_CONTRACTS 1.0.4. Future CT-ING-01..06 criteria are defined but not executed.

LSM-XW-014 is addressed at design level only. Receipt field mapping to existing owner-local storage, physical field completeness, owner implementation, event transport, authorization enforcement, concurrency and runtime behavior remain unverified. PM-AUD-005 remains Partially Addressed; overall physical audit remains NOT PASSED. ADR-005/009 and privacy/legal gates remain open. No DDL/SQL/migrations or executable tests were performed or authorized; Stage 3 remains In Progress and physical-model acceptance is not granted.

## P-04 audit disposition — 2026-12-18

Owner accepted P-04-01..05, option A throughout. LSM-XW-015..019 are addressed at design level by the synchronized PDM, dictionary, lifecycle matrix, crosswalk/test criteria, event contracts, corrective design, workflows and module contracts. This does not close PM-AUD-005: field-level invocation/build-attempt/receipt mapping, final typed-reference and event contracts, ADR-010 authorization policy, EVT-OPEN-006, privacy/legal gate LDM-OPEN-011, database enforcement and runtime evidence remain outstanding.

Future CT-SRCH/CT-LRN/CT-AI/CT-PUB/CT-ADM criteria are specified but not executed. Overall physical audit remains NOT PASSED; Stage 3 remains In Progress; no owner acceptance package is issued. No SQL/DDL/migrations or runtime implementation/tests are authorized or claimed.

## P-05 audit disposition — 2026-12-18

Owner accepted all six P-05 recommendations A. LSM-XW-020..025 are addressed at design level only by the cross-cutting field applicability, authorization, typed-reference resolver, event-edge, version/provenance and privacy-boundary contracts synchronized across the physical model, dictionary, lifecycle matrix, typed-reference registry, provenance reconciliation, IAM model, event contracts, workflows and module contracts.

This does not close the independent gates: ADR-010 exact capability/role/scope policy; TR-OPEN-001..008 field-specific allowlists and resolver evidence; EVT-OPEN-001..008 exact schemas/edges, synchronous IAM and durable audit semantics; LDM-OPEN-011 privacy/legal retention/erasure/legal-hold policy; per-aggregate field mapping; database/runtime enforcement. Future shared contract-test criteria are specified, not executed. PM-AUD-005 remains Partially Addressed; PM-AUD-002/009 remain partial/open as applicable; overall physical audit remains NOT PASSED; Stage 3 remains In Progress. No SQL/DDL/migrations, runtime implementation or executable tests are authorized or claimed.

## P-06 audit checkpoint — 2026-12-18

### Verified documentary evidence
- PDM ↔ ER Registry ↔ lifecycle/provenance reconciliation: 104/104 candidate table IDs (90 base + 14 corrective), no missing/extra/duplicate IDs.
- Corrective structure fields: 14/14 exact. Seven stale base key/reference summaries were identified and synchronized in ER Registry 0.4.1.
- Entity Catalog ↔ physical dictionary: 101/101 IDs.
- PDM module allowlists ↔ lifecycle state machines ↔ aggregate crosswalk ↔ aggregate test suites: 50/50 kinds.
- Lifecycle: 296 declared transition edges across 50 aggregate kinds; five code-normalization ambiguities remain.
- Typed references: 31 field-specific candidates, TR-OPEN-001..008 open.
- Events: 31 candidate event names, 141 candidate producer/consumer assignments, EVT-OPEN-001..008 open.
- Future tests: 50 aggregate suites and 29 cross-cutting/extension suites (79 unique test IDs in the crosswalk); criteria only, not executed.

### Current finding disposition
- PM-AUD-001 — Partially Addressed; subtype XOR design exists, but ADR-009 engine-specific concurrency/constraint validation remains.
- PM-AUD-002 — Partially Addressed; 31 field entries aligned, eight owner allowlist decisions and resolver tests remain.
- PM-AUD-003 — Partially Addressed; same-revision composite FK is specified, root sibling uniqueness/cycle strategy and DB-specific verification remain.
- PM-AUD-004 — Addressed at documentary mapping level (101/101).
- PM-AUD-005 — Partially Addressed; structural counts pass, but five transition-code ambiguities, per-code field profiles, per-aggregate provenance details and related owner gates remain.
- PM-AUD-006 — Addressed at static/documentary FK column reconciliation level; no DB-engine execution.
- PM-AUD-007 — Addressed at documentary FR/NFR mapping level (25/25 and 20/20).
- PM-AUD-008 — Partially Addressed; query/index map exists, workload/explain/ACL benchmarks remain under ADR-011 and workload baseline.
- PM-AUD-009 — Partially Addressed; event opt-in and conditional outbox/inbox semantics specified, but exact schemas/edges/audit/transport remain EVT-OPEN-001..008.
- PM-AUD-010 — Deferred; LDM-OPEN-011 privacy/legal and workload gates remain.
- PM-AUD-011 — Open under ADR-005; content format comparison/round-trip evidence remains.
- PM-AUD-012 — Partially Addressed; exhaustive registry exists, compact views are intentional, Mermaid rendering and DB relationship validation remain unverified.

**Verdict: NOT PASSED.** The structural reconciliation checks pass at documentary level, but high-severity PM-AUD-001/002/003/005 are not all closed or accepted as bounded dispositions. No owner acceptance package is issued. No SQL/DDL/migrations, Mermaid rendering, database catalog validation, runtime tests or executable contract tests were performed. Stage 3 remains In Progress.

## P-06 repeat audit — 2026-12-18 (after owner acceptance of all 13 decisions)

### Reconciliation evidence
- Owner accepted all 13 recommendations A: five transition-code normalizations and eight typed-reference allowlist decisions.
- Transition registry: 306 stable aggregate-scoped codes across 50 aggregate kinds; ambiguous labels are split and retire_operation reject/cancel are distinct commands.
- Per-transition field profiles: 306/306 rows specify Required/Optional/NotApplicable for operation_id, correlation_id, causation_id, reason, decision_ref, snapshot_ref, aggregate_version_after and event.
- Typed references: 31/31 field rows remain stable; TR-OPEN-001..008 owner decisions are recorded and resolved at design level. No new field or table is introduced.
- Structural baseline remains 104/104 candidate tables, 14/14 corrective structures, 101/101 catalog mappings and 50/50 aggregate kinds; 79 unique future test IDs remain design-only.
- Event candidates remain 31 names / 141 candidate consumer assignments. No EVT edge is approved; all transition event applicability values are NotApplicable pending explicit edge approval.

### Repeated finding dispositions
- PM-AUD-001 — Partially Addressed. Subtype XOR and constraints are documented; ADR-009 engine-specific deferrable/concurrency enforcement and DB validation remain open.
- PM-AUD-002 — Partially Addressed. All eight owner target policies are decided and 31 field rows remain reconciled; owner resolver implementation, authorization/visibility behavior and executable fail-closed contract tests remain unverified.
- PM-AUD-003 — Partially Addressed. Same-revision composite FK is specified; root sibling uniqueness/cycle enforcement and DB-specific verification remain open.
- PM-AUD-004 — Addressed at documentary mapping level (101/101).
- PM-AUD-005 — Partially Addressed. 306/306 transition profiles and 104/104 structure inventory reconcile at design level; per-aggregate provenance implementation, owner receipt mappings, DB/runtime enforcement and executable lifecycle tests remain unverified.
- PM-AUD-006 — Addressed at static/documentary FK column reconciliation level; no DB-engine execution.
- PM-AUD-007 — Addressed at documentary FR/NFR mapping level (25/25 and 20/20).
- PM-AUD-008 — Partially Addressed. Query/index map exists; workload, explain plans and ACL benchmarks remain open under ADR-011/workload baseline.
- PM-AUD-009 — Partially Addressed. Opt-in event semantics and explicit NotApplicable profiles are consistent; exact schemas/edges, durable audit/transport behavior remain blocked by EVT-OPEN-001..008.
- PM-AUD-010 — Deferred. LDM-OPEN-011 privacy/legal retention, erasure and legal-hold policy and workload gates remain unresolved.
- PM-AUD-011 — Open under ADR-005. Content-format comparison and lossless round-trip evidence remain outstanding.
- PM-AUD-012 — Partially Addressed. 104/104 registry inventory and compact 22/104 ER views are by design; Mermaid rendering and DB relationship validation remain unverified.

**Verdict: NOT PASSED.** P-06 owner decisions and static field-profile reconciliation are complete at design level, but independent DB-engine, runtime, authorization, resolver, event, workload, content-format and privacy/legal gates remain. No acceptance package is issued. No SQL/DDL/migrations, DB catalog validation, Mermaid rendering, runtime or executable contract tests were run. Stage 3 remains In Progress.

## P-06 follow-up — typed-reference cross-document correction — 2026-12-18

The owner-decision part of TR-OPEN-001..008 is closed at design level. The finite policies are now synchronized across PHYSICAL_TYPED_REFERENCE_REGISTRY.md §2/§11, PHYSICAL_ER_REGISTRY.md §4 and PHYSICAL_ENFORCEMENT_DESIGN.md §2. PM-AUD-002 remains Partially Addressed solely because owner resolver implementation, authorization/visibility checks and executable fail-closed tests have not been evidenced. No physical structures are added.

## P-06 follow-up — ADR-005 decision package prepared — 2026-12-18

A decision framework has been added at docs/architecture/ADR/ADR-005-CANONICAL-CONTENT-REPRESENTATION.md 0.2.0; ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md 0.1.0. It compares Markdown canonical payload, structured JSON block tree and hybrid canonical envelope, defines acceptance criteria and identifies the unresolved scope of ARTICLE_CONTENT_POLICY.md. This is documentary preparation only: no option is selected, no serializer or round-trip test has been executed, and PM-AUD-011 remains Open. Owner decision and measured implementation evidence are still required.


## ADR-005 scope decision update — 2026-12-18

The owner accepted Option D for `ARTICLE_CONTENT_POLICY.md`: its separate Markdown source-file rule applies to every article admitted to the canonical editorial corpus, irrespective of origin, and excludes raw external source files, arbitrary user messages/comments/discussions, technical records, metadata and structured data. Non-Markdown originals must be retained and must not be replaced by Markdown conversion. The scope ambiguity is resolved; **PM-AUD-011 remains Open** because no candidate serializer, fixture round-trip, safe-rendering, deterministic serialization or migration evidence has been executed, and no canonical format has been selected. The ADR-005 comparison corpus and protocol must now test the policy boundary explicitly. This owner decision does not close ADR-005 or authorize payload-type changes/DDL.


## ADR-005 fixture manifest prepared — 2026-12-18

Created `docs/data-model/ADR-005_CONTENT_FORMAT_TEST_FIXTURES.md` 0.1.0 with F-01..F-06 categories, semantic fixture requirements and ten comparative assertions for candidates A/B/C. F-01 points to an existing prototype article but provenance/permission must be confirmed; F-02..F-06 are synthetic and have not yet been created. This is test design evidence only. No serializer/harness or executable test has run; PM-AUD-011 remains Open and audit remains NOT PASSED.


## ADR-005 fixture artifacts read-back — 2026-12-18

Created synthetic F-02..F-06 under `docs/data-model/fixtures/adr005/`; all five fixture groups were read back from GitLab. F-05 JSON parsed successfully. F-04 includes both the Markdown editorial source required for a corpus article and its separate native HTML original. The fixture manifest was updated to mark these artifacts created/read back. F-01 remains conditional pending provenance/permission confirmation. This is artifact/structural validation only; no A/B/C serializer or round-trip test has run. PM-AUD-011 remains Open; audit NOT PASSED.


## P-07 evidence checkpoint — ADR-005 prototype run 001 — 2026-12-18

ADR-005 now has limited isolated prototype evidence recorded in ADR-005_COMPARISON_RUN_001.md. B/C round-tripped one synthetic semantic document; the current A prototype lost Markdown link syntax and nested paragraph structure. This is not a corpus-wide comparison and does not close PM-AUD-011. F-02..F-06 have only separate syntax/boundary checks; F-01 remains excluded pending provenance/permission. No canonical content format or physical payload type is selected.

**New P-07 inventory finding:** multiple current artifacts have version/source-reference drift. Examples verified at this checkpoint: PHYSICAL_DATA_MODEL 0.18.9 vs references to 0.18.5/0.18.3 in dependent document headers; PHYSICAL_DATA_DICTIONARY 0.13.7 vs references to 0.13.5; lifecycle matrix 0.10.8 and crosswalk 0.11.10 vs stale source references; audit's checked-artifact list is not aligned to latest actual versions. The current header source references and audit checked-artifact list have since been reconciled and read back; historical dated sections remain as historical records. A complete semantic audit is still required; no substantive model change is implied.

Readiness checks found no local docker, psql or Mermaid CLI executable in the available environment. Therefore no DB-engine constraint execution or Mermaid rendering is claimed. ADR-009/010/011, EVT-OPEN-001..008 and LDM-OPEN-011 remain open/deferred as applicable. Overall physical audit remains **NOT PASSED**; Stage 3 remains **In Progress**.

## P-07 evidence update — ADR-005 fixture syntax and prototype run — 2026-12-18

Fixture manifest 0.3.0 records limited syntax/boundary checks for F-02..F-06 and one temporary synthetic A/B/C prototype run. B/C passed one synthetic semantic document; A failed semantic preservation of a Markdown link and nested paragraph. This is partial evidence only. F-02..F-06 have not all passed through A/B/C; F-01 remains excluded pending provenance/permission. PM-AUD-011 remains Open. No canonical format or physical payload type is selected.

## P-07.2 preliminary evidence inventories — 2026-12-18

Created three preparation artifacts: P07_DATABASE_SEARCH_TECH_EVIDENCE.md 0.1.0 (official documentation comparison only; no DB/search choice or execution); P07_IAM_CAPABILITY_INVENTORY.md 0.1.0 (candidate capability families extracted; exact permission matrix and runtime evidence remain open); P07_PRIVACY_DATA_INVENTORY.md 0.1.0 (technical data-location inventory; no legal basis/retention policy determined). These artifacts do not close ADR-009, ADR-010, ADR-011 or LDM-OPEN-011. PM-AUD-001/002/008/010 remain open/partial/deferred as previously classified; overall verdict remains NOT PASSED.

## P-07.1 source-reference header reconciliation — 2026-12-18

Current source-reference headers were synchronized and read back across the physical candidate chain, the review report and this audit's checked-artifact list. Historical dated review sections retain the versions actually examined at those earlier checkpoints. This closes only the header-alignment/documentation subtask; it does not establish semantic consistency of every model field or a Passed audit.

## P-07.3 executed evidence checkpoint — 2026-12-18

### ADR-005 / PM-AUD-011

- Run 002 executed using the committed isolated serializer harness and synthetic F-02..F-06 fixtures.
- Environment: Python 3.13.5, PyYAML 6.0.3, Mistune 3.2.1, Bleach 4.1.0.
- 15/15 A/B/C fixture round-trips passed; 51 assertions; zero failures.
- Option A now preserves the exact Markdown body plus constrained YAML metadata; nested paragraph edge case added to F-03. B/C typed ASTs are checked against the preserved source leaf.
- F-04 native HTML source and F-06 quarantined HTML were retained byte-identically.
- Machine result: adr005-harness/run-results.json; narrative: ADR-005_COMPARISON_RUN_002.md.
- PM-AUD-011 is **Partially Addressed**, not Passed. F-01 is excluded pending provenance/permission; full grammar, fuzz/property, broad safe-rendering, long migration/backward compatibility and human editorial diff/merge evidence remain absent. ADR-005 remains Open; no canonical format selected.

### ADR-009 / PM-AUD-001/003/006 / P07-G07

- An isolated in-memory SQLite 3.46.1 probe executed 8 synthetic checks: composite deferred FK, deferred failure at commit, subtype XOR CHECK, partial unique root index, primary-key failure, transaction rollback and FK pragma. Result 8/8 Pass, 0 Fail.
- Probe source and machine result are stored under p07-db-probes/.
- This is selected SQLite engine-behavior evidence only. It does not validate HLA's 60 local FK constraints, all composite relationships, hierarchy cycles, same-revision parent invariants, concurrent merge/idempotency, PostgreSQL behavior, workload or operations. ADR-009 remains Open; P07-G07 remains Open/Partially evidenced.
- No production SQL, DDL, migrations, ORM schema or production database objects were created.

### Overall disposition

- PM-AUD-011: Partially Addressed at isolated synthetic corpus level.
- PM-AUD-001/003/006: prior statuses unchanged; selected SQLite behaviors now have limited engine evidence, but HLA-specific DB validation remains incomplete.
- Other findings retain their prior dispositions unless separately supported by evidence.
- Overall physical audit: **NOT PASSED**. Stage 3: **In Progress**. Physical-model acceptance: not prepared.


## P-07.3 accepted IAM invariant evidence — 2026-12-18

- A pure-function probe derived from IAM_ACCESS_CONTROL_MODEL.md 0.3.3 executed 23 accepted-invariant checks: 23 Pass, 0 Fail.
- Covered deny-by-default, grant states, exact target version, validity boundaries, deny-overrides-allow, scope fail-closed, Superseded/Retired behavior, inactive account/session, evaluator error, self-grant/self-approval and revocation overriding cached allow.
- Evidence: P07_IAM_INVARIANT_PROBE.md 0.1.0; p07-iam-probes/iam_invariant_probe.py; p07-iam-probes/iam-run.json.
- This is not the complete ADR-010 permissions matrix or runtime authorization boundary. Role composition, real resource resolvers, COI pairs, emergency flow, session/MFA, audit persistence, owner-module enforcement and concurrent revocation/cache tests remain unverified.
- PM-AUD-002 remains **Partially Addressed**; ADR-010/P07-G03 remain Open. No roles/capability mappings or IdP were selected; no schema/DDL created.
- Overall physical audit remains **NOT PASSED**.


## P-07.3 event and workload/ACL preparation — 2026-12-18

- Created P07_EVENT_GATE_RECONCILIATION.md 0.1.0. It maps EVT-OPEN-001..008 to existing evidence and outstanding owner/implementation requirements. Current source still has 31 candidate event names, 141 candidate producer/consumer assignments and 306 lifecycle event applicability values NotApplicable. No edge/schema approved; EVT gates remain Open; PM-AUD-009 remains Partially Addressed.
- Created P07_WORKLOAD_ACL_BENCHMARK_PROTOCOL.md 0.1.0 from PHYSICAL_ER_VIEWS.md §5 and accepted IAM/visibility principles. It specifies query families, ACL scenarios, workload parameters and measurement procedure. No numeric SLO or data volume invented; no workload/ACL benchmark executed. PM-AUD-008 remains Partially Addressed; ADR-011 remains Open.
- Privacy/legal preparation remains limited to P07_PRIVACY_DATA_INVENTORY.md. No legal review, jurisdictional determination, lawful basis or retention policy is evidenced; LDM-OPEN-011 remains Deferred.
- These are documentary preparation artifacts only. Overall physical audit remains NOT PASSED.


## P-07.3 ADR-005 decision-record synchronization — 2026-12-18

ADR-005 document updated to 0.4.0 to record the run 002 corpus evidence: 15/15 A/B/C round-trips across F-02..F-06, 51 assertions, zero failures. The record explicitly retains ADR-005 Open and PM-AUD-011 Partially Addressed because F-01 provenance, broader security/fuzz/compatibility and editorial ergonomics evidence remain incomplete. No canonical format or payload type selected.


## ## P-07.5 unified execution envelope — 2026-12-18

`P07_UNIFIED_EXECUTION_PACKAGE.md` 0.1.0 consolidates the remaining evidence activities into six coordinated workstreams and one integrated re-audit. Package creation is not test execution, gate closure, engine/content-format selection or physical acceptance. All prior dispositions remain unchanged: overall audit NOT PASSED; Stage 3 In Progress; no SQL/DDL/migrations. Re-audit will be repeated after all executable work is completed; any remaining blockers retain explicit owner/external dependencies.


## P-07.5 execution checkpoint 001 — 2026-12-18

### WS-1 — ADR-005 component evidence
- Added `adr005-harness/component_property_probe.py`, machine result `component_property-run.json`, and `ADR-005_COMPONENT_PROPERTY_PROBE.md`.
- Executed bounded deterministic component probe: seed 20261218; Python 3.13.5; Mistune 3.2.1; Bleach 4.1.0.
- 200 generated Markdown inputs were parsed twice with stable AST outputs (400 assertions); 20 hostile HTML/URL cases were sanitized and inspected (20 assertions): **420 assertions, 0 failures**.
- Input corpus SHA-256: `5dae6a6333d614d6f8677ddb506e0772ea651d703837b9f75a1ef9ea595e86f5`; sanitized output corpus SHA-256: `e7d7f424e2e6ddf331ed9eb928fc52257c354d0c9a25e75804d2382971fd54e2`.
- Evidence is component-level only: it does not execute A/B/C serializers, renderer integration, property-testing framework/external fuzz engine, migration chains or editorial ergonomics. It is not XSS certification. F-01 remains excluded.
- ADR-005 remains Open; no format selected; PM-AUD-011 remains Partially Addressed.

### WS-6 — environment capability recheck
- Current execution environment: Python 3.13.5, Node.js 22.16.0; PyYAML, Mistune, Bleach, pytest and SQLAlchemy are importable.
- Hypothesis, psycopg/psycopg2, PostgreSQL binaries/server/client, Docker/Podman and Mermaid CLI are not available.
- PostgreSQL full-model validation, PostgreSQL/SQLite comparison and actual Mermaid rendering remain blocked. SQLite probes remain synthetic engine-behavior evidence only; no engine is selected.

### Integrated disposition
- WS-2 resolver test doubles, WS-3 additional IAM boundary tests, WS-4 owner event decision reconciliation and WS-5 corpus/ACL oracle implementation remain to execute.
- No owner decision, event schema/edge, role/capability mapping, workload baseline, legal policy, engine or content format was inferred.
- No gate closed. Physical audit remains **NOT PASSED**; Stage 3 remains **In Progress**. No SQL/DDL/migrations or physical-model acceptance.


## P-07.5 execution checkpoint 001 — 2026-12-18

### WS-1 — ADR-005 component evidence
- Added `adr005-harness/component_property_probe.py`, machine result `component_property-run.json`, and `ADR-005_COMPONENT_PROPERTY_PROBE.md`.
- Executed bounded deterministic component probe: seed 20261218; Python 3.13.5; Mistune 3.2.1; Bleach 4.1.0.
- 200 generated Markdown inputs were parsed twice with stable AST outputs (400 assertions); 20 hostile HTML/URL cases were sanitized and inspected (20 assertions): **420 assertions, 0 failures**.
- Input corpus SHA-256: `5dae6a6333d614d6f8677ddb506e0772ea651d703837b9f75a1ef9ea595e86f5`; sanitized output corpus SHA-256: `e7d7f424e2e6ddf331ed9eb928fc52257c354d0c9a25e75804d2382971fd54e2`.
- Evidence is component-level only: it does not execute A/B/C serializers, renderer integration, property-testing framework/external fuzz engine, migration chains or editorial ergonomics. It is not XSS certification. F-01 remains excluded.
- ADR-005 remains Open; no format selected; PM-AUD-011 remains Partially Addressed.

### WS-6 — environment capability recheck
- Current execution environment: Python 3.13.5, Node.js 22.16.0; PyYAML, Mistune, Bleach, pytest and SQLAlchemy are importable.
- Hypothesis, psycopg/psycopg2, PostgreSQL binaries/server/client, Docker/Podman and Mermaid CLI are not available.
- PostgreSQL full-model validation, PostgreSQL/SQLite comparison and actual Mermaid rendering remain blocked. SQLite probes remain synthetic engine-behavior evidence only; no engine is selected.

### Integrated disposition
- WS-2 resolver test doubles, WS-3 additional IAM boundary tests, WS-4 owner event decision reconciliation and WS-5 corpus/ACL oracle implementation remain to execute.
- No owner decision, event schema/edge, role/capability mapping, workload baseline, legal policy, engine or content format was inferred.
- No gate closed. Physical audit remains **NOT PASSED**; Stage 3 remains **In Progress**. No SQL/DDL/migrations or physical-model acceptance.


## P-07.5 WS-3 supplementary IAM boundary probe — 2026-12-18

- Added `p07-iam-probes/iam_boundary_probe.py`, `iam-boundary-run.json` and `P07_IAM_BOUNDARY_PROBE.md`.
- Re-executed supplementary boundary vectors against the existing isolated pure-function evaluator: **8/12 Pass, 4 Fail**.
- Fail-open defects found in the test double: unknown policy state ignored; empty applicable-policy set allows; expired policy filtered out but still allows; malformed global policy scope ignored but still allows.
- These are defects in the isolated evaluator/test double, not evidence of a production authorization bypass. They expose insufficient coverage in the earlier 23/23 probe and must be corrected against accepted IAM-02 fail-closed rules before rerun.
- ADR-010 and PM-AUD-002 remain Open/Partially Addressed. No role/capability mapping, IdP/session/MFA, COI/SoD or emergency-access policy inferred. No production implementation or schema change.


## P-07.5 WS-3 corrected IAM boundary run 002 — 2026-12-18

- Corrected the isolated IAM-02 evaluator/test double to fail closed on unknown policy state, absence of an applicable policy, expired policy context and malformed global policy scope. The change implements already accepted fail-closed principles; it does not add a permission matrix or new policy.
- Re-ran the original accepted-invariant suite: **23/23 Pass**.
- Re-ran supplementary boundary suite: **12/12 Pass**.
- Combined pure-function harness result: **35/35 Pass**. Artifacts: `p07-iam-probes/iam_boundary_probe_run002.py`, `iam-boundary-run-002.json`, `P07_IAM_BOUNDARY_PROBE_002.md`.
- The initial 8/12 failing run remains preserved as historical evidence. The correction applies only to the isolated test double, not production authorization.
- ADR-010 remains Open: complete action × capability × role × scope matrix, IdP/session/MFA, COI/SoD, emergency access, owner resolver integration, persistence, cache invalidation and runtime/concurrency evidence remain outstanding. PM-AUD-002 remains Partially Addressed.


## P-07.5 WS-5 workload/ACL correctness smoke — 2026-12-18

- Added parameterized synthetic generator `p07-workload/synthetic_workload_generator.py`, machine result `workload-acl-run-001.json` and report `P07_WORKLOAD_ACL_CORRECTNESS_001.md`.
- Executed with explicit smoke parameters: 40 entities, 50 relations, 100 search documents, 8 users, seed 20261218; Python 3.13.5; no DB/search engine.
- Deterministic corpus SHA-256: `fdf059bc610fdbbd4bab483f9fd9f0b222be2099da5d77e4b492c90e6e8cee5b`.
- ACL correctness: **19/19 Pass**. Public serving requires one of the five owner-approved source kinds plus current + Published + Public state. Draft/retracted/private/restricted/stale/unknown/malformed cases deny. Protected access requires explicit owner-boundary allow; no role/capability mapping is modeled.
- This is a bounded correctness smoke only, not a representative workload baseline, benchmark, EXPLAIN or SLO. No engine selected; ADR-011 remains Open; PM-AUD-008 remains Partially Addressed.


## P-07.5 WS-2 bounded typed-reference resolver test-double run — 2026-12-18

- Added `p07-resolver/typed_resolver_testdouble_probe.py`, machine result `typed-resolver-run-001.json` and report `P07_TYPED_RESOLVER_TESTDOUBLE_PROBE.md`.
- Executed generic owner-adapter test doubles for **8/31 fields** with explicit finite owner-approved policies: Citation target, IAM grant subject/target, AI suggestion target, Search document/indexing sources, Public projection source and audit actor.
- **100/100 synthetic assertions Pass** across allow/deny, missing reference/target, wrong owner resolution/type, lifecycle eligibility, visibility, authorization, ambiguity, adapter timeout and exact version pinning where required.
- Remaining **23/31 fields are blocked from this executable subset**; their policy/resolver detail was not inferred. The exact registered module-code catalogue was not present in the reviewed contract, so no positive module scope was invented.
- This is test-double evidence only, not production owner resolvers or full authorization. PM-AUD-002 remains Partially Addressed; ADR-010 remains Open.


## P-07.5 WS-4 consolidated event owner decision batch — 2026-12-18

- Created `P07_EVENT_OWNER_DECISION_BATCH.md` 0.1.2 from the authoritative candidate inventory in PHYSICAL_EVENT_CONTRACTS.md 1.1.6.
- Correctly reconciled **31 candidate event families / 141 candidate producer-consumer assignments**; header row excluded. No event schema, event edge or subscription is approved.
- The batch groups all eight open gates EVT-OPEN-001..008 and presents the decision boundaries for command/transition mapping, payload/versioning, exact edges, durable audit, merge reconciliation, synchronous IAM revocation, retry/poison/retention and transport/replay.
- Recommended disposition: review event families and edges individually; do not blanket-approve all 141 candidate assignments. All eight gates remain Open; 306 lifecycle event applicability values remain NotApplicable.


## P-07.5 consolidated owner decision batch — 2026-12-18

Created P07_OWNER_DECISION_BATCH.md 0.1.0 consolidating OD-01..OD-08: ADR-005 format; ADR-009 engine; ADR-010 authorization matrix; remaining typed-reference policies; EVT-OPEN-001..008; ADR-011 workload baseline; LDM-OPEN-011 privacy/legal; and separate physical-model acceptance. Recommended package disposition is to continue evidence work under already approved contracts and keep all unresolved gates open. The owner may accept this package-level disposition or amend individual rows. No architecture decision is assumed or approved by the batch.


## 22. P-07.5 evidence delta — GitHub Actions run 13, 2026-12-19

This is a focused evidence delta for PM-AUD-002, PM-AUD-008 and PM-AUD-011, not a complete re-audit of PM-AUD-001..012. Canonical repository: https://github.com/shubinlabs/human-life-architecture. Successful workflow: https://github.com/shubinlabs/human-life-architecture/actions/runs/50388991634 (run 13, exit status 0). Artifact hla-p07-evidence-13 (ID 17267243520) was downloaded and read back. Runtime: Python 3.13.18, Mistune 3.2.1, Bleach 4.1.0, PyYAML 6.0.3.

Executed results: ADR-005 corpus 51 assertions; component property 420/420; parser/security 29/29; serializer-linked 87/87; typed resolver test doubles 100/100 for 8/31 fields; resolver policy boundary 88/88; IAM supplementary 12/12 plus baseline 23/23; workload/ACL correctness 19/19. The machine artifact contains six JSON reports.

PM-AUD-002, PM-AUD-008 and PM-AUD-011 remain Partially Addressed. All other finding dispositions are unchanged. The results are synthetic, bounded, pure-function or test-double evidence only. No production owner resolver, full IAM matrix, production DB schema/engine, event transport, benchmark/SLO, privacy/legal policy or XSS certification was tested. 23 typed-reference fields remain blocked. No evidence gate is closed by this delta. Overall audit remains **NOT PASSED**; Stage 3 remains In Progress; no physical-model acceptance or SQL/DDL/migrations are authorized.


## P-07.5 WS-6 Mermaid rendering and ER coverage — 2026-12-19

- GitHub Actions workflow: HLA Mermaid validation, run 16; run URL: https://github.com/shubinlabs/human-life-architecture/actions/runs/50391986371; conclusion: success.
- Pinned renderer: Mermaid CLI 11.4.2; GitHub-hosted Ubuntu/Node.js 22/Python 3.13; Puppeteer configured with no-sandbox flags for the hosted runner.
- Rendered **9/9** fenced Mermaid blocks successfully: six architecture diagrams and three physical ER views. SVG artifact: hla-mermaid-rendered-16 (artifact ID 17268252467; 49,220 bytes), uploaded and available in the workflow run.
- ER coverage check passed: 3 ER views, 56 relationship lines, 63 unique diagram entities, 104 registry tables, 63/63 exact entity-to-registry matches, 41 tables intentionally omitted from compact overview nodes.
- Static edge crosswalk: 60 local-FK constraint rows / 58 unique parent-child table pairs; six conceptual typed-reference associations are explicitly distinguished from FKs; nine unique FK pairs are intentionally not drawn in the compact views and are listed in PHYSICAL_ER_VIEWS.md / PHYSICAL_ER_COVERAGE.md.
- P07-G08 Passed at documentation/render scope; PM-AUD-012 Passed at bounded documentary/render scope. This does not validate database constraints or production relationships.
- PostgreSQL/DDL/runtime referential-integrity validation remains unrun; ADR-009 remains Open. Overall physical audit remains NOT PASSED; other independent evidence gates remain open/deferred. No SQL/DDL/migrations or physical-model acceptance.


## 23. Integrated Package 2/5/6 evidence reconciliation — 2026-12-19

The latest integrated evidence is recorded in P07_EVIDENCE_GATE_REGISTER.md 0.6.11 and P07_INTEGRATED_CLOSURE_PLAN.md.

- PM-AUD-002: 20/31 typed-reference fields now have bounded synthetic test-double evidence (8/31 historical 100/100 plus 12/31 new 136/136); 11/31 still require owner-policy clarification. No production owner adapters, complete permission matrix or runtime visibility enforcement are verified. Disposition remains Partially Addressed.
- PM-AUD-008: Package 5 PR #25 records 821/821 synthetic ACL Cartesian correctness assertions. No approved workload baseline, DB/search EXPLAIN, performance distribution or SLO is available. Disposition remains Partially Addressed.
- PM-AUD-010: Package 6 PR #26 records 12 data domains × 9 candidate processing locations = 108 unassessed pairs. No source-backed domain/location mapping, qualified legal opinion or owner-approved retention/erasure policy exists. Disposition remains Deferred.
- PM-AUD-009 remains Partially Addressed with EVT-OPEN-001..008 open; Package 3 owner event decisions are a dependency. PM-AUD-001/003/005 and database/engine constraints also remain open/partial.
- Overall verdict remains **NOT PASSED**. No physical-model acceptance package is issued. No production SQL/DDL/migrations/provisioning is authorized.


## 24. Exact-head Package 2 CI confirmation — 2026-12-19

GitHub Actions run 50424032703 completed with success on integrated branch head 7956eace9dc780e414b3a1423680b3b38176c2b1. The existing bounded 8-field resolver/IAM probe and the new 12-field resolver-evidence probe completed successfully; the new probe recorded 136/136 assertions and 0 failures. Machine artifact 17282153600 was uploaded.

This confirms reproducibility of the synthetic candidate-policy test doubles only. It does not verify production owner adapters, close the 11 owner-policy gaps, approve the complete IAM matrix, or change the overall physical audit verdict. PM-AUD-002 remains Partially Addressed; overall audit remains NOT PASSED.


## 25. Package 5 gate-row reconciliation — 2026-12-19

P07-G04 now reflects the merged PR #25 result of 821/821 synthetic ACL Cartesian correctness assertions. The earlier 19/19 ACL smoke remains a narrower historical check. Neither result is a representative performance benchmark. Approved workload parameters, pinned DB/search environment, EXPLAIN, p50/p95/p99 and SLO remain absent. PM-AUD-008 remains Partially Addressed; P07-G04 remains Open; overall audit remains NOT PASSED.
