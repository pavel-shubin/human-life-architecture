# AZH — построчная сверка FK по отдельным столбцам

**Документ:** AZH-PHYSICAL-FK-COLUMN-RECONCILIATION  
**Версия:** 0.1.1  
**Дата:** 2026-12-17  
**Статус:** Draft — static source-to-matrix reconciliation; no database/DDL execution  
**Источники:** PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_INTEGRITY_MATRIX.md 0.5.0; PHYSICAL_DATA_DICTIONARY.md 0.13.7.

## 1. Итог сверки

**Статический результат: PASS — inventory-to-matrix column-set reconciliation.** Все локальные FK child columns, явно объявленные в физическом inventory после исправления имени component column, представлены в integrity matrix; лишних child columns в матрице нет.

| Единица учёта | Количество | Пояснение |
|---|---:|---|
| FK constraint rows in matrix | 60 | 57 simple + 3 composite |
| FK column memberships | 63 | Количество вхождений столбцов во все FK constraints; повторное участие одного столбца учитывается повторно |
| Distinct physical FK child columns | 60 | Уникальные schema.table.column |
| Distinct columns in expanded matrix | 60 | После раскрытия composite child members |
| Missing inventory columns in matrix | 0 | Expected 0 |
| Extra matrix columns absent from inventory | 0 | Expected 0 |
| Duplicate FK column declarations in inventory | 0 | Expected 0 |

### 1.1 Найденное и исправленное расхождение

В исходном inventory поле `science.evidence_assessment.component_ref` не совпадало с `component_id` в Data Dictionary и composite FK definition. Каноническое имя приведено к `component_id` в PHYSICAL_DATA_MODEL.md 0.5.0. Это nullable local column: NULL для whole-Evidence scope; NOT NULL для component scope. Оно участвует в composite FK вместе с `evidence_id`.

Исторический счётчик 59 FK-marked columns не учитывал этот composite FK member как явно помеченный FK column. После явного объявления `component_id` физический inventory содержит 60 distinct FK child columns.

## 2. Правила подсчёта

1. Simple FK constraint row с одним child column даёт одно column membership.
2. Composite FK row разворачивается на все child columns, даже если часть этих столбцов уже участвует в другом FK.
3. Для distinct physical column count каждый schema.table.column учитывается один раз.
4. PK/FK column считается FK child column и отдельно помечается по типу.
5. Self-FK columns входят в тот же подсчёт; self-reference не исключается.
6. Nullable FK column входит в подсчёт, если на него объявлен local FK.
7. Typed references без local FK не входят в local FK column count.
8. Composite FK membership count не является числом физических столбцов.

## 3. Реестр FK constraints — все строки матрицы

| ID | Child columns | Parent key | Constraint class | Nullability | ON DELETE | ON UPDATE | Deferrability | Rule |
|---|---|---|---|---|---|---|---|---|
| FK-001 | ops.external_identity(user_id) | user_account.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | identity history retained |
| FK-002 | ops.credential_reference(user_id) | user_account.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | credential ref revoked, not cascaded |
| FK-003 | ops.user_session(user_id) | user_account.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | sessions revoked explicitly |
| FK-004 | ops.role_permission(role_id) | role.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | role/permission lifecycle explicit |
| FK-005 | ops.role_permission(permission_id) | permission.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | preserve grant history |
| FK-006 | ops.policy_assignment(policy_id) | access_policy.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | assignment references immutable policy version |
| FK-007 | ops.entity_version(entity_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable entity history |
| FK-008 | ops.external_identifier(entity_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | deactivate identifier; do not cascade |
| FK-009 | ops.entity_alias(entity_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | aliases/redirects preserved |
| FK-010 | ops.duplicate_candidate(entity_a_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | pair must reference two extant identities |
| FK-011 | ops.duplicate_candidate(entity_b_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | CHECK A <> B; canonical pair order |
| FK-012 | ops.merge_operation(source_entity_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | merge is a recorded operation, not deletion |
| FK-013 | ops.merge_operation(target_entity_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | target must remain resolvable |
| FK-014 | ops.retire_operation(entity_id) | knowledge_entity.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | retire preserves canonical identity |
| FK-015 | ops.content_revision(content_id) | content_item.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | revisions retained; freeze immutable |
| FK-016 | ops.content_body(revision_id) | content_revision.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | one body per revision; PK=FK |
| FK-017 | ops.content_element(revision_id) | content_revision.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | child belongs to one revision |
| FK-018 | ops.content_element(parent_element_id, revision_id) | content_element(id,revision_id) | composite | YES parent only | RESTRICT | NO ACTION | IMMEDIATE | composite same-revision parent; root uses NULL parent |
| FK-019 | ops.content_entity_binding(content_id) | content_item.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | binding owned by content aggregate |
| FK-020 | ops.publication_hierarchy_node(content_id) | content_item.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | hierarchy references canonical content |
| FK-021 | ops.publication_hierarchy_node(parent_node_id, content_id) | publication_hierarchy_node(id,content_id) | composite | YES parent only | RESTRICT | NO ACTION | IMMEDIATE | parent in same content scope; no cycles |
| FK-022 | ops.content_asset_reference(revision_id) | content_revision.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | exact revision association |
| FK-023 | ops.content_asset_reference(asset_id) | media_asset.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | reusable asset lifecycle managed explicitly |
| FK-024 | ops.localization_lineage(content_id) | content_item.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | locale lineage belongs to content |
| FK-025 | ops.render_projection(revision_id) | content_revision.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | projection may be purged/rebuilt by projection policy |
| FK-026 | ops.argument_component(argument_id) | argument_record.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | component owned by argument |
| FK-027 | ops.evidence_component(evidence_id) | evidence_record.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | component owned by Evidence |
| FK-028 | ops.evidence_claim_association(evidence_id) | evidence_record.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | association preserves Evidence history |
| FK-029 | ops.evidence_assessment(evidence_id) | evidence_record.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | assessment history retained |
| FK-030 | ops.evidence_assessment(component_id, evidence_id) | evidence_component(id,evidence_id) | composite | component conditional | RESTRICT | NO ACTION | IMMEDIATE | prevents cross-Evidence component reference |
| FK-031 | ops.source_locator(citation_id) | citation.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | locator belongs to citation |
| FK-032 | ops.relation_type(group_id) | relation_group.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | group codes are controlled taxonomy |
| FK-033 | ops.relation(relation_type_id) | relation_type.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | canonical relation type |
| FK-034 | ops.relation_version(relation_id) | relation.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable relation history |
| FK-035 | ops.relation_version(type_id) | relation_type.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | exact historical type retained |
| FK-036 | ops.relation_rationale(relation_version_id) | relation_version.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | rationale tied to exact version |
| FK-037 | ops.relation_provenance(relation_version_id) | relation_version.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | provenance tied to exact version |
| FK-038 | ops.submission_target_snapshot(submission_id) | submission.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | one immutable target snapshot |
| FK-039 | ops.editorial_assignment(submission_id) | submission.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | assignment history retained |
| FK-040 | ops.review(assignment_id) | editorial_assignment.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | review tied to assignment |
| FK-041 | ops.coi_declaration(submission_id) | submission.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | COI record retained |
| FK-042 | ops.editorial_decision(submission_id) | submission.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | decision history retained |
| FK-043 | ops.publication_notice(publication_event_id) | publication_event.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | notice references event |
| FK-044 | ops.appeal(decision_id) | editorial_decision.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | appeal references decision |
| FK-045 | ops.publication_schedule(submission_id) | submission.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | schedule lifecycle explicit |
| FK-046 | ops.import_manifest(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | one manifest per job |
| FK-047 | ops.quarantine_object(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | quarantine lifecycle explicit |
| FK-048 | ops.staging_record(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | staging retained for reconciliation |
| FK-049 | ops.validation_result(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | result history retained |
| FK-050 | ops.validation_result(staging_record_id) | staging_record.id | simple | YES | RESTRICT | NO ACTION | IMMEDIATE | job-level result may have no single record |
| FK-051 | ops.data_quality_issue(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | issue history retained |
| FK-052 | ops.data_quality_issue(staging_record_id) | staging_record.id | simple | YES | RESTRICT | NO ACTION | IMMEDIATE | job-level issue may have no single record |
| FK-053 | ops.import_preview(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | preview version history |
| FK-054 | ops.import_approval(preview_id) | import_preview.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | approval binds exact preview fingerprint |
| FK-055 | ops.reconciliation_result(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | reconciliation history |
| FK-056 | ops.import_report(import_job_id) | import_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable report version |
| FK-057 | ops.learning_step(path_id) | learning_path.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | ordered path aggregate |
| FK-058 | ops.ai_tool_invocation(job_id) | ai_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | invocation history retained |
| FK-059 | ops.ai_suggestion(job_id) | ai_job.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | suggestion tied to job |
| FK-060 | ops.ai_review_outcome(suggestion_id) | ai_suggestion.id | simple | NO | RESTRICT | NO ACTION | IMMEDIATE | human decision retained |

## 4. Реестр уникальных FK child columns — все столбцы inventory

| Child column | Inventory declaration | Matrix constraint IDs | Parent key(s) |
|---|---|---|---|
| ai.ai_review_outcome.suggestion_id | fk | FK-060 | ai_suggestion.id |
| ai.ai_suggestion.job_id | fk | FK-059 | ai_job.id |
| ai.ai_tool_invocation.job_id | fk | FK-058 | ai_job.id |
| content.content_asset_reference.asset_id | fk | FK-023 | media_asset.id |
| content.content_asset_reference.revision_id | fk | FK-022 | content_revision.id |
| content.content_body.revision_id | pk/fk | FK-016 | content_revision.id |
| content.content_element.parent_element_id | self-fk | FK-018 | content_element(id,revision_id) |
| content.content_element.revision_id | fk | FK-017, FK-018 | content_revision.id; content_element(id,revision_id) |
| content.content_entity_binding.content_id | fk | FK-019 | content_item.id |
| content.content_revision.content_id | fk | FK-015 | content_item.id |
| content.localization_lineage.content_id | fk | FK-024 | content_item.id |
| content.publication_hierarchy_node.content_id | fk | FK-020, FK-021 | content_item.id; publication_hierarchy_node(id,content_id) |
| content.publication_hierarchy_node.parent_node_id | self-fk | FK-021 | publication_hierarchy_node(id,content_id) |
| content.render_projection.revision_id | fk | FK-025 | content_revision.id |
| editorial.appeal.decision_id | fk | FK-044 | editorial_decision.id |
| editorial.coi_declaration.submission_id | fk | FK-041 | submission.id |
| editorial.editorial_assignment.submission_id | fk | FK-039 | submission.id |
| editorial.editorial_decision.submission_id | fk | FK-042 | submission.id |
| editorial.publication_notice.publication_event_id | fk | FK-043 | publication_event.id |
| editorial.publication_schedule.submission_id | fk | FK-045 | submission.id |
| editorial.review.assignment_id | fk | FK-040 | editorial_assignment.id |
| editorial.submission_target_snapshot.submission_id | pk/fk | FK-038 | submission.id |
| graph.relation.relation_type_id | fk | FK-033 | relation_type.id |
| graph.relation_provenance.relation_version_id | fk | FK-037 | relation_version.id |
| graph.relation_rationale.relation_version_id | fk | FK-036 | relation_version.id |
| graph.relation_type.group_id | fk | FK-032 | relation_group.id |
| graph.relation_version.relation_id | fk | FK-034 | relation.id |
| graph.relation_version.type_id | fk | FK-035 | relation_type.id |
| iam.credential_reference.user_id | fk | FK-002 | user_account.id |
| iam.external_identity.user_id | fk | FK-001 | user_account.id |
| iam.policy_assignment.policy_id | fk | FK-006 | access_policy.id |
| iam.role_permission.permission_id | fk | FK-005 | permission.id |
| iam.role_permission.role_id | fk | FK-004 | role.id |
| iam.user_session.user_id | fk | FK-003 | user_account.id |
| ingest.data_quality_issue.import_job_id | fk | FK-051 | import_job.id |
| ingest.data_quality_issue.staging_record_id | nullable fk | FK-052 | staging_record.id |
| ingest.import_approval.preview_id | fk | FK-054 | import_preview.id |
| ingest.import_manifest.import_job_id | pk/fk | FK-046 | import_job.id |
| ingest.import_preview.import_job_id | fk | FK-053 | import_job.id |
| ingest.import_report.import_job_id | fk | FK-056 | import_job.id |
| ingest.quarantine_object.import_job_id | fk | FK-047 | import_job.id |
| ingest.reconciliation_result.import_job_id | fk | FK-055 | import_job.id |
| ingest.staging_record.import_job_id | fk | FK-048 | import_job.id |
| ingest.validation_result.import_job_id | fk | FK-049 | import_job.id |
| ingest.validation_result.staging_record_id | nullable fk | FK-050 | staging_record.id |
| knowledge.duplicate_candidate.entity_a_id | fk | FK-010 | knowledge_entity.id |
| knowledge.duplicate_candidate.entity_b_id | fk | FK-011 | knowledge_entity.id |
| knowledge.entity_alias.entity_id | fk | FK-009 | knowledge_entity.id |
| knowledge.entity_version.entity_id | fk | FK-007 | knowledge_entity.id |
| knowledge.external_identifier.entity_id | fk | FK-008 | knowledge_entity.id |
| knowledge.merge_operation.source_entity_id | fk | FK-012 | knowledge_entity.id |
| knowledge.merge_operation.target_entity_id | fk | FK-013 | knowledge_entity.id |
| knowledge.retire_operation.entity_id | fk | FK-014 | knowledge_entity.id |
| learning.learning_step.path_id | fk | FK-057 | learning_path.id |
| science.argument_component.argument_id | fk | FK-026 | argument_record.id |
| science.evidence_assessment.component_id | nullable composite fk | FK-030 | evidence_component(id,evidence_id) |
| science.evidence_assessment.evidence_id | fk | FK-029, FK-030 | evidence_record.id; evidence_component(id,evidence_id) |
| science.evidence_claim_association.evidence_id | fk | FK-028 | evidence_record.id |
| science.evidence_component.evidence_id | fk | FK-027 | evidence_record.id |
| science.source_locator.citation_id | fk | FK-031 | citation.id |

## 5. Особые случаи

### PK/FK

| Column | Role |
|---|---|
| content.content_body.revision_id | PK + FK → content_revision.id |
| editorial.submission_target_snapshot.submission_id | PK + FK → submission.id |
| ingest.import_manifest.import_job_id | PK + FK → import_job.id |

### Self-FK, включённые в составные ограничения

| Child columns | Parent key | Additional constraint |
|---|---|---|
| content.content_element.parent_element_id, revision_id | content_element(id, revision_id) | parent belongs to same revision; root parent is NULL |
| content.publication_hierarchy_node.parent_node_id, content_id | publication_hierarchy_node(id, content_id) | parent belongs to same content scope; cycles separately prohibited |

### Nullable FK columns

- ingest.validation_result.staging_record_id — nullable; job-level validation may have no single record.
- ingest.data_quality_issue.staging_record_id — nullable; job-level issue may have no single record.
- science.evidence_assessment.component_id — conditional nullable; null for whole-Evidence assessment, required for component scope.

### Column reused in more than one FK constraint

- content.content_element.revision_id — direct FK to content_revision.id and member of same-revision composite self-FK.
- content.publication_hierarchy_node.content_id — direct FK to content_item.id and member of same-content composite self-FK.
- science.evidence_assessment.evidence_id — direct FK to evidence_record.id and member of component ownership composite FK.

## 6. Explicit reconciliation checks

- Model FK child-column set equals expanded matrix FK child-column set: **PASS**.
- Matrix FK constraint row IDs: unique by sequential generation from the 60 local-FK rows.
- Every composite child column is present in the physical inventory: **PASS**.
- Every PK/FK and self-FK declaration is represented in matrix: **PASS**.
- Typed/no-direct-FK rows are excluded from local FK child-column reconciliation; they remain in PHYSICAL_INTEGRITY_MATRIX.md sections 2–3 and PHYSICAL_ER_REGISTRY.md.

## 7. Ограничения

This is a static textual reconciliation of candidate documents, not validation against a live database catalog. It does not prove that future DDL compiles, that chosen FK actions are supported by the selected engine, or that constraints work under concurrent transactions. ADR-009 remains Open. No SQL, DDL, migrations, database or runtime tests were created or run. Privacy/legal retention gate remains unchanged.

## 8. Change log

- 0.1.1 — source reference aligned to PHYSICAL_INTEGRITY_MATRIX.md 0.5.0; expanded all 60 local-FK matrix rows to 63 column memberships and reconciled the 60 distinct FK child columns against physical inventory; corrected Evidence assessment component column naming.
