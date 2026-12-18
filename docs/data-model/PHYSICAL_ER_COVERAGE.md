# HLA — сверка покрытия физических ER views

**Документ:** HLA-PHYSICAL-ER-COVERAGE  
**Версия:** 0.4.1  
**Дата:** 2026-12-17  
**Статус:** Draft — compact-view decision accepted; exhaustive static registry assembled; Mermaid renderer not run

## 1. Результат сверки

Сверка выполнена по 104 кандидатным таблицам в PHYSICAL_DATA_MODEL.md 0.7.0 и трём Mermaid ER views в PHYSICAL_ER_VIEWS.md 0.3.0.

- Кандидатных таблиц: **104** (90 исходных + 14 corrective structures).
- Таблиц, явно представленных узлами ER views: **22**.
- Таблиц, не представленных отдельными узлами: **82**.
- Диаграммы являются обзорными срезами, не полной ER-схемой. Отсутствие узла не означает отсутствия таблицы в модели.
- Mermaid syntax/rendering и FK edge validation не запускались.

## 2. Представленные таблицы

- `user_account`
- `role`
- `permission`
- `access_policy`
- `knowledge_entity`
- `content_item`
- `content_revision`
- `media_asset`
- `argument_record`
- `evidence_record`
- `relation_group`
- `relation_type`
- `relation`
- `relation_version`
- `submission`
- `editorial_assignment`
- `editorial_decision`
- `import_job`
- `import_preview`
- `learning_path`
- `ai_job`
- `ai_suggestion`

## 3. Не представленные отдельными узлами таблицы

- `external_identity`
- `credential_reference`
- `user_session`
- `role_permission`
- `access_grant`
- `policy_assignment`
- `entity_version`
- `external_identifier`
- `entity_alias`
- `duplicate_candidate`
- `merge_operation`
- `retire_operation`
- `content_body`
- `content_element`
- `content_entity_binding`
- `publication_hierarchy_node`
- `content_asset_reference`
- `localization_lineage`
- `render_projection`
- `claim_profile`
- `hypothesis_profile`
- `scientific_profile_slot`
- `argument_component`
- `evidence_component`
- `evidence_claim_association`
- `evidence_assessment`
- `source_profile`
- `citation`
- `source_locator`
- `epistemic_assessment`
- `support_consensus_assessment`
- `assessment_method`
- `relation_rationale`
- `relation_provenance`
- `graph_projection`
- `submission_target_snapshot`
- `review`
- `coi_declaration`
- `publication_event`
- `appeal`
- `publication_notice`
- `publication_schedule`
- `import_manifest`
- `quarantine_object`
- `staging_record`
- `validation_result`
- `data_quality_issue`
- `import_approval`
- `reconciliation_result`
- `import_report`
- `search_document`
- `indexing_job`
- `search_config_version`
- `learning_step`
- `learning_progress`
- `learning_progress_event`
- `ai_scenario`
- `ai_tool_invocation`
- `ai_review_outcome`
- `public_page_projection`
- `public_route_alias`
- `sitemap_entry`
- `audit_event`
- `governance_request`
- `admin_setting`
- `migration_history`
- `backup_catalog`
- `health_snapshot`

## 4. Вывод и остаточные действия

1. Покрытие узлами составляет 22/104.
2. Перед закрытием PM-AUD-012 необходимо либо расширить ER views до полного охвата, либо принять компактные domain ER views + machine-readable table/FK inventory. Решение владельца не принято.
3. Требуется отдельная сверка каждой FK-строки, composite edge, typed reference и cardinality с физической моделью и integrity matrix.
4. Проверить Mermaid renderer после выбора доступного инструмента; рендеринг пока не заявляется.
5. Outbox/inbox — условные module-local structures, не входят в текущие 90 таблиц до подтверждения event contracts.

## 5. Change log

- 0.1.0 — initial static inventory-to-diagram node coverage check.


## 6. Решение владельца и исчерпывающий реестр — 2026-12-17

Владелец согласовал подход: три компактных тематических ER views сохраняются как обзорные представления, а полнота обеспечивается отдельным исчерпывающим реестром таблиц и связей.

Создан `PHYSICAL_ER_REGISTRY.md` 0.1.0:
- 104/104 candidate tables перечислены с owning module и классом ссылок;
- 60 уникальных local-FK candidate relationship rows перенесены из integrity matrix;
- 40 field-specific typed-reference contracts включены из typed-reference registry;
- 9 typed/no-direct-FK rows из integrity matrix сохранены отдельным crosswalk;
- классификация таблиц: 41 local-FK-bearing, 17 typed-ref-only, 9 with both local FK and typed refs, 23 root/registry/projection/independent.

Таким образом, 22/104 — это намеренное покрытие узлами трёх обзорных диаграмм, а не покрытие реестра. Реестр покрывает все 104 таблицы на уровне schema.table и все отношения, перечисленные в двух исходных матрицах. Он остаётся статическим candidate inventory, не доказательством полноты физических колонок или DB constraints.

Остаются:
1. column-level expansion of composite FK members и reconciliation 60 relationship rows с историческим счётчиком 59 FK-marked columns;
2. Mermaid renderer/syntax validation;
3. сверка всех typed refs с финальными owner contracts и разрешение TR-OPEN-001..008;
4. DB catalog/DDL validation после ADR-009 и отдельного gate.

PM-AUD-012 частично закрыт на уровне документарного inventory, но не Passed. PM-AUD-006 остаётся Partially Addressed. No SQL/DDL/migrations.


## 7. FK column coverage checkpoint — 2026-12-17

The ER registry is now accompanied by `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1. Static check confirms 60 local FK constraints (57 simple + 3 composite), 63 column memberships and 60 distinct child columns. Expanded matrix and physical inventory sets match exactly (0 missing, 0 extra). This resolves the previous 59-vs-60 counting ambiguity by making `science.evidence_assessment.component_id` explicit in the physical inventory.

This is documentary/static evidence only. Mermaid rendering and database/DDL validation remain unrun. PM-AUD-012 remains Partially Addressed; PM-AUD-006 is addressed at static reconciliation level.


## 8. Owner-approved corrective inventory coverage — 2026-12-17

PHYSICAL_DATA_MODEL.md 0.7.0 adds 14 owner-approved corrective structures: 12 module-local state_transition ledgers and 2 Knowledge Core merge-support tables. The overview diagrams remain intentionally compact at 22 nodes; current expected inventory is 104 tables, of which 82 are not separate diagram nodes. PHYSICAL_ER_REGISTRY.md 0.4.0 and PHYSICAL_LIFECYCLE_PROVENANCE_RECONCILIATION.md 0.5.0 carry the 14-row addendum. Mermaid renderer remains unrun; no claim of diagram completeness or rendering validation is made.


## P-07 current-version note — 2026-12-18

This coverage report preserves the historical compact-view snapshot against PHYSICAL_DATA_MODEL.md 0.7.0 and PHYSICAL_ER_VIEWS.md 0.3.0. The current candidate is PHYSICAL_DATA_MODEL.md 0.18.9 and the exhaustive registry is PHYSICAL_ER_REGISTRY.md 0.4.2. This historical report is not a current-version reconciliation and does not establish Mermaid rendering or database relationship validity. P-07 G08/G07 remain open pending pinned renderer and isolated DB evidence.