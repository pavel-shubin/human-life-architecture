# AZH — сверка покрытия физических ER views

**Документ:** AZH-PHYSICAL-ER-COVERAGE  
**Версия:** 0.1.0  
**Дата:** 2026-12-17  
**Статус:** Draft — static inventory reconciliation; Mermaid renderer not run

## 1. Результат сверки

Сверка выполнена по 90 кандидатным таблицам в PHYSICAL_DATA_MODEL.md 0.3.0 и трём Mermaid ER views в PHYSICAL_ER_VIEWS.md 0.1.0.

- Кандидатных таблиц: **90**.
- Таблиц, явно представленных узлами ER views: **22**.
- Таблиц, не представленных отдельными узлами: **68**.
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

1. Покрытие узлами составляет 22/90.
2. Перед закрытием PM-AUD-012 необходимо либо расширить ER views до полного охвата, либо принять компактные domain ER views + machine-readable table/FK inventory. Решение владельца не принято.
3. Требуется отдельная сверка каждой FK-строки, composite edge, typed reference и cardinality с физической моделью и integrity matrix.
4. Проверить Mermaid renderer после выбора доступного инструмента; рендеринг пока не заявляется.
5. Outbox/inbox — условные module-local structures, не входят в текущие 90 таблиц до подтверждения event contracts.

## 5. Change log

- 0.1.0 — initial static inventory-to-diagram node coverage check.
