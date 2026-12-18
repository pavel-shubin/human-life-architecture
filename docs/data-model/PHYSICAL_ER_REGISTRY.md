# AZH — исчерпывающий реестр ER-объектов и связей

**Документ:** AZH-PHYSICAL-ER-REGISTRY  
**Версия:** 0.4.2  
**Дата:** 2026-12-17  
**Статус:** Draft — exhaustive static inventory assembled from current candidate model; not DB-verified  
**Основание:** PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_INTEGRITY_MATRIX.md 0.5.0; PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5; MODULE_CONTRACTS.md 1.0.6.

## 1. Принятое представление

По решению владельца используется компактная система обзорных тематических ER views плюс исчерпывающий реестр таблиц и связей. Обзорные Mermaid views остаются читабельными и не обязаны визуально содержать каждую таблицу; этот реестр является полным статическим crosswalk по кандидатному inventory. Он не заменяет физическую модель и не доказывает корректность DDL.

Три обзорных представления:
1. Knowledge, Scientific Profiles and Graph.
2. Content and Publication Structure.
3. Workflow, Import, IAM, Learning and AI.

Для каждой таблицы указан ровно один основной класс: local FK-bearing; typed refs without local FK; both; root/registry/projection/independent. Дополнительные typed refs в таблицах с локальными FK не теряются: класс `Local FK + typed refs`.

## 2. Полный реестр кандидатных таблиц

Итого: **104/104** таблиц из PHYSICAL_DATA_MODEL.md 0.18.5 (90 base + 14 owner-approved corrective structures). Условные module-local outbox/inbox structures не включены в 90, поскольку их создание зависит от утверждённых event contracts; ops migration_history, backup_catalog и health_snapshot включены.

| Table | Owning module | Reference class | Candidate key/reference summary |
|---|---|---|---|
| iam.user_account | Identity & Access | Root / registry / projection / independent | id, status_code, created_at, disabled_at |
| iam.external_identity | Identity & Access | Local FK-bearing | id, user_id FK, issuer, subject, linked_at |
| iam.credential_reference | Identity & Access | Local FK-bearing | id, user_id FK, credential_kind, secret_ref, status_code |
| iam.user_session | Identity & Access | Local FK-bearing | id, user_id FK, issued_at, expires_at, revoked_at, session_fingerprint |
| iam.role | Identity & Access | Root / registry / projection / independent | id, code, version_no, label, configuration_state, created_at, created_by |
| iam.permission | Identity & Access | Root / registry / projection / independent | id, code, version_no, description, configuration_state, created_at, created_by |
| iam.role_permission | Identity & Access | Local FK-bearing | role_id FK, permission_id FK, role_version_no, permission_version_no |
| iam.access_grant | Identity & Access | Typed refs, no local FK identified | id, subject_kind/ref, target_kind/ref, target_version_no, scope_kind/ref, grantor actor, valid_from, valid_until, revoked_at, grant_state, created_at, operation_id |
| iam.access_policy | Identity & Access | Root / registry / projection / independent | id, policy_code, version_no, rules_schema_version, rules_payload, policy_state, created_at/by, activated_at/by |
| iam.policy_assignment | Identity & Access | Local FK-bearing | id, policy_id FK, policy_version_no, scope_kind/ref, priority, valid_from, valid_until, assignment_state, assigned_by, created_at, revoked_at, operation_id |
| knowledge.knowledge_entity | Knowledge Core | Root / registry / projection / independent | id, public_id, node_type_code, lifecycle_state, created_at, retired_at |
| knowledge.entity_version | Knowledge Core | Local FK-bearing | id, entity_id FK, version_no, snapshot_payload, checksum, actor, recorded_at |
| knowledge.external_identifier | Knowledge Core | Local FK-bearing | id, entity_id FK, namespace, provider, identifier_value, verification_state |
| knowledge.entity_alias | Knowledge Core | Local FK-bearing | id, entity_id FK, namespace, normalized_value, locale, alias_state |
| knowledge.duplicate_candidate | Knowledge Core | Local FK-bearing | id, entity_a_id FK, entity_b_id FK, status, confidence, evidence_ref, detected_at |
| knowledge.merge_operation | Knowledge Core | Local FK-bearing | id, source_entity_id FK, target_entity_id FK, decision_ref, actor, recorded_at |
| knowledge.retire_operation | Knowledge Core | Local FK-bearing | id, entity_id FK, reason, actor, recorded_at, effective_at |
| content.content_item | Content Management | Root / registry / projection / independent | id, public_id, content_kind, lifecycle_state, source_locale |
| content.content_revision | Content Management | Local FK-bearing | id, content_id FK, locale, revision_no, author_actor, recorded_at, freeze_state, checksum, frozen_at |
| content.content_body | Content Management | Local FK-bearing | revision_id PK/FK, format_code, format_version, payload, payload_checksum |
| content.content_element | Content Management | Local FK-bearing | id, revision_id FK, parent_element_id self-FK, ordinal, element_type, payload |
| content.content_entity_binding | Content Management | Local FK + typed refs | id, content_id FK, entity_ref (Knowledge Core), binding_role, context |
| content.publication_hierarchy_node | Content Management | Local FK-bearing | id, content_id FK, parent_node_id self-FK, sibling_order, structural_kind |
| content.media_asset | Content Management | Root / registry / projection / independent | id, checksum_algorithm, checksum_value, media_kind, rights_status (versioned decision), source_ref, scan_status (checksum/policy-bound assessment), storage_ref, lifecycle_state (Active/Retired) |
| content.content_asset_reference | Content Management | Local FK-bearing | id, revision_id FK, asset_id FK, usage_role, ordinal |
| content.localization_lineage | Content Management | Local FK-bearing | id, content_id FK, locale, source_locale, state_code |
| content.render_projection | Content Management | Local FK-bearing | id, revision_id FK, renderer_name/version, source_checksum, output_checksum, storage_ref, generated_at |
| science.claim_profile | Epistemic & Scientific Apparatus | Typed refs, no local FK identified | id, knowledge_entity_ref, profile_version, claim_scope, state_code, recorded_at |
| science.hypothesis_profile | Epistemic & Scientific Apparatus | Typed refs, no local FK identified | id, knowledge_entity_ref, profile_version, test_conditions, predictions, state_code, recorded_at |
| science.scientific_profile_slot | Epistemic & Scientific Apparatus | Typed refs, no local FK identified | knowledge_entity_ref, profile_kind, profile_id |
| science.argument_record | Epistemic & Scientific Apparatus | Typed refs, no local FK identified | id, knowledge_entity_ref nullable (K-08 ref), argument_kind, completeness_state, version_no |
| science.argument_component | Epistemic & Scientific Apparatus | Local FK + typed refs | id, argument_id FK, ordinal, role_code, claim_profile_ref, rationale, provenance_ref |
| science.evidence_record | Epistemic & Scientific Apparatus | Typed refs, no local FK identified | id, knowledge_entity_ref nullable (K-08 ref), evidence_kind, scope_text, version_no |
| science.evidence_component | Epistemic & Scientific Apparatus | Local FK-bearing | id, evidence_id FK, ordinal, role_code, description, provenance_payload, locator_payload |
| science.evidence_claim_association | Epistemic & Scientific Apparatus | Local FK + typed refs | id, evidence_id FK, claim_profile_ref, influence_kind, rationale, provenance_payload, recorded_at, valid_from/to, version_no |
| science.evidence_assessment | Epistemic & Scientific Apparatus | Local FK-bearing | id, evidence_id FK, method_version_ref, scope_kind, component_id nullable composite FK, assessor_actor, result_payload, rationale, assessed_at |
| science.source_profile | Epistemic & Scientific Apparatus | Root / registry / projection / independent | id, source_entity_ref (K-07), source_role, classification, profile_version |
| science.citation | Epistemic & Scientific Apparatus | Typed refs, no local FK identified | id, source_entity_ref (K-07), target_kind, target_ref, target_snapshot_ref, context, recorded_at |
| science.source_locator | Epistemic & Scientific Apparatus | Local FK-bearing | id, citation_id FK, locator_kind, locator_value, edition_ref, ordinal |
| science.epistemic_assessment | Epistemic & Scientific Apparatus | Root / registry / projection / independent | id, claim_entity_ref, method_version_ref, assessor_actor, result_payload, rationale, recorded_at |
| science.support_consensus_assessment | Epistemic & Scientific Apparatus | Root / registry / projection / independent | id, scope_kind, scope_ref, method_version_ref, result_payload, sample_payload, recorded_at |
| science.assessment_method | Epistemic & Scientific Apparatus | Root / registry / projection / independent | id, method_code, version_no, criteria_payload, state_code |
| graph.relation_group | Graph & Relations | Root / registry / projection / independent | id, group_code, label, definition, version_no, state_code |
| graph.relation_type | Graph & Relations | Local FK-bearing | id, group_id FK, type_code, directionality, source_type_set, target_type_set, self_loop_allowed, version_no, state_code |
| graph.relation | Graph & Relations | Local FK + typed refs | id, public_id, source_entity_ref, target_entity_ref, relation_type_id FK, state_code, version_no, recorded_at |
| graph.relation_version | Graph & Relations | Local FK-bearing | id, relation_id FK, version_no, source_ref, target_ref, type_id FK, state_code, actor, recorded_at |
| graph.relation_rationale | Graph & Relations | Local FK-bearing | id, relation_version_id FK, author_actor, rationale_text, recorded_at |
| graph.relation_provenance | Graph & Relations | Local FK-bearing | id, relation_version_id FK, provenance_kind, source_ref, method_ref, actor, recorded_at |
| graph.graph_projection | Graph & Relations | Root / registry / projection / independent | id, projection_version, filter_spec, source_watermark, state_code, generated_at, storage_ref |
| editorial.submission | Editorial Workflow | Typed refs, no local FK identified | id, target_kind, target_ref, snapshot_ref, submitter_actor, state_code, cycle_no, submitted_at |
| editorial.submission_target_snapshot | Editorial Workflow | Local FK-bearing | submission_id PK/FK, target_kind, target_ref, snapshot_token, snapshot_checksum, captured_at |
| editorial.editorial_assignment | Editorial Workflow | Local FK-bearing | id, submission_id FK, reviewer_actor, assignment_role, state_code, assigned_at |
| editorial.review | Editorial Workflow | Local FK-bearing | id, assignment_id FK, snapshot_token, outcome, rationale, recorded_at |
| editorial.coi_declaration | Editorial Workflow | Local FK-bearing | id, submission_id FK, actor_ref, conflict_state, rationale, recorded_at |
| editorial.editorial_decision | Editorial Workflow | Local FK-bearing | id, submission_id FK, snapshot_token, decision_code, actor_ref, rationale, recorded_at |
| editorial.publication_event | Editorial Workflow | Typed refs, no local FK identified | id, target_kind/ref, revision_ref, event_kind, visibility_state, actor_ref, rationale, recorded_at |
| editorial.appeal | Editorial Workflow | Local FK-bearing | id, decision_id FK, appellant_actor, rationale, state_code, recorded_at |
| editorial.publication_notice | Editorial Workflow | Local FK-bearing | id, publication_event_id FK, notice_kind, content_ref, locale, published_at |
| editorial.publication_schedule | Editorial Workflow | Local FK + typed refs | id, submission_id FK, target_revision_ref, action_code, planned_at, state_code, outcome_ref |
| ingest.import_job | Import & Data Quality | Root / registry / projection / independent | id, operation_id, initiator_actor, state_code, created_at, finished_at |
| ingest.import_manifest | Import & Data Quality | Local FK-bearing | import_job_id PK/FK, schema_version, package_fingerprint, manifest_payload |
| ingest.quarantine_object | Import & Data Quality | Local FK-bearing | id, import_job_id FK, object_ref, checksum, media_type, scan_state |
| ingest.staging_record | Import & Data Quality | Local FK-bearing | id, import_job_id FK, record_kind, external_key, payload, validation_state |
| ingest.validation_result | Import & Data Quality | Local FK-bearing | id, import_job_id FK, staging_record_id nullable FK, phase_code, result_code, details_payload, recorded_at |
| ingest.data_quality_issue | Import & Data Quality | Local FK-bearing | id, import_job_id FK, staging_record_id nullable FK, severity, issue_code, details_payload, state_code |
| ingest.import_preview | Import & Data Quality | Local FK-bearing | id, import_job_id FK, staging_fingerprint, preview_version, expires_at, state_code |
| ingest.import_approval | Import & Data Quality | Local FK-bearing | id, preview_id FK, approver_actor, approval_state, approved_at, approval_fingerprint |
| ingest.reconciliation_result | Import & Data Quality | Local FK + typed refs | id, import_job_id FK, record_ref, outcome_code, target_kind/ref, details_payload, recorded_at |
| ingest.import_report | Import & Data Quality | Local FK-bearing | id, import_job_id FK, report_version, summary_payload, metrics_payload, generated_at, storage_ref nullable |
| search.search_document | Search & Discovery | Typed refs, no local FK identified | id, source_kind/ref/version, visibility_class, locale, title, body_text, metadata, indexed_at |
| search.indexing_job | Search & Discovery | Typed refs, no local FK identified | id, source_kind/ref/version, state_code, attempts, scheduled_at, completed_at |
| search.search_config_version | Search & Discovery | Root / registry / projection / independent | id, config_code, version_no, config_payload, active_from |
| learning.learning_path | Learning | Root / registry / projection / independent | id, public_id, title, state_code, version_no, created_at |
| learning.learning_step | Learning | Local FK + typed refs | id, path_id FK, ordinal, target_kind/ref, required_flag, state_code |
| learning.learning_progress | Learning | Typed refs, no local FK identified | id, user_ref, path_ref, step_ref, current_state, updated_at |
| learning.learning_progress_event | Learning | Root / registry / projection / independent | id, user_ref, path_ref, step_ref, event_code, result_payload, recorded_at |
| ai.ai_scenario | AI Assistance | Root / registry / projection / independent | id, scenario_code, version_no, allowed_data_classes, provider_policy, state_code |
| ai.ai_job | AI Assistance | Typed refs, no local FK identified | id, scenario_ref, requester_actor, state_code, started_at, finished_at, operation_id |
| ai.ai_tool_invocation | AI Assistance | Local FK + typed refs | id, job_id FK, tool_code, input_fingerprint, result_ref, state_code, invoked_at |
| ai.ai_suggestion | AI Assistance | Local FK + typed refs | id, job_id FK, target_kind/ref, suggestion_payload, provenance_payload, state_code, created_at |
| ai.ai_review_outcome | AI Assistance | Local FK-bearing | id, suggestion_id FK, reviewer_actor, decision_code, rationale, decided_at |
| public_view.public_page_projection | Public Experience | Typed refs, no local FK identified | id, source_kind/ref/version, locale, route_key, payload, visibility_version, generated_at |
| public_view.public_route_alias | Public Experience | Typed refs, no local FK identified | id, route_key, target_kind/ref, locale, redirect_state |
| public_view.sitemap_entry | Public Experience | Root / registry / projection / independent | id, route_key, locale, lastmod, visibility_version |
| admin.audit_event | Administration & Audit | Typed refs, no local FK identified | id, event_code, actor_kind/ref, subject_kind/ref, operation_id, correlation_id, payload, recorded_at |
| admin.governance_request | Administration & Audit | Typed refs, no local FK identified | id, domain_code, target_kind/ref, requested_action, requester_actor, state_code, decision_actor, decided_at |
| admin.admin_setting | Administration & Audit | Root / registry / projection / independent | id, setting_key, value_schema_version, value_payload, classification, changed_by, changed_at |
| ops.migration_history | Infrastructure & Operations | Root / registry / projection / independent | Schema migration ledger |
| ops.backup_catalog | Infrastructure & Operations | Root / registry / projection / independent | Backup metadata and restore verification |
| ops.health_snapshot | Infrastructure & Operations | Root / registry / projection / independent | Operational health snapshots |

## 3. Локальные FK-кандидаты

Из PHYSICAL_INTEGRITY_MATRIX.md 0.5.0 извлечено **60** локальных FK constraint rows (57 simple + 3 composite). Их 63 column memberships соответствуют 60 уникальным FK child columns. Точный crosswalk приведён в PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1.

| ID | Schema | Child table.column(s) | Parent table.key | Nullability | ON DELETE candidate | ON UPDATE | Deferrability | Reason / additional rule |
|---|---|---|---|---|---|---|---|---|
| FK-001 | iam | external_identity.user_id | user_account.id | NO | RESTRICT | NO ACTION | IMMEDIATE | identity history retained |
| FK-002 | iam | credential_reference.user_id | user_account.id | NO | RESTRICT | NO ACTION | IMMEDIATE | credential ref revoked, not cascaded |
| FK-003 | iam | user_session.user_id | user_account.id | NO | RESTRICT | NO ACTION | IMMEDIATE | sessions revoked explicitly |
| FK-004 | iam | role_permission.role_id | role.id | NO | RESTRICT | NO ACTION | IMMEDIATE | role/permission lifecycle explicit |
| FK-005 | iam | role_permission.permission_id | permission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | preserve grant history |
| FK-006 | iam | policy_assignment.policy_id | access_policy.id | NO | RESTRICT | NO ACTION | IMMEDIATE | assignment references immutable policy version |
| FK-007 | knowledge | entity_version.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable entity history |
| FK-008 | knowledge | external_identifier.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | deactivate identifier; do not cascade |
| FK-009 | knowledge | entity_alias.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | aliases/redirects preserved |
| FK-010 | knowledge | duplicate_candidate.entity_a_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | pair must reference two extant identities |
| FK-011 | knowledge | duplicate_candidate.entity_b_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | CHECK A <> B; canonical pair order |
| FK-012 | knowledge | merge_operation.source_entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | merge is a recorded operation, not deletion |
| FK-013 | knowledge | merge_operation.target_entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | target must remain resolvable |
| FK-014 | knowledge | retire_operation.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | retire preserves canonical identity |
| FK-015 | content | content_revision.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | revisions retained; freeze immutable |
| FK-016 | content | content_body.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | one body per revision; PK=FK |
| FK-017 | content | content_element.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | child belongs to one revision |
| FK-018 | content | content_element(parent_element_id,revision_id) | content_element(id,revision_id) | YES parent only | RESTRICT | NO ACTION | IMMEDIATE | composite same-revision parent; root uses NULL parent |
| FK-019 | content | content_entity_binding.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | binding owned by content aggregate |
| FK-020 | content | publication_hierarchy_node.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | hierarchy references canonical content |
| FK-021 | content | publication_hierarchy_node(parent_node_id,content_id) | publication_hierarchy_node(id,content_id) | YES parent only | RESTRICT | NO ACTION | IMMEDIATE | parent in same content scope; no cycles |
| FK-022 | content | content_asset_reference.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | exact revision association |
| FK-023 | content | content_asset_reference.asset_id | media_asset.id | NO | RESTRICT | NO ACTION | IMMEDIATE | reusable asset lifecycle managed explicitly |
| FK-024 | content | localization_lineage.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | locale lineage belongs to content |
| FK-025 | content | render_projection.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | projection may be purged/rebuilt by projection policy |
| FK-026 | science | argument_component.argument_id | argument_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | component owned by argument |
| FK-027 | science | evidence_component.evidence_id | evidence_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | component owned by Evidence |
| FK-028 | science | evidence_claim_association.evidence_id | evidence_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | association preserves Evidence history |
| FK-029 | science | evidence_assessment.evidence_id | evidence_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | assessment history retained |
| FK-030 | science | evidence_assessment(component_id,evidence_id) | evidence_component(id,evidence_id) | component conditional | RESTRICT | NO ACTION | IMMEDIATE | prevents cross-Evidence component reference |
| FK-031 | science | source_locator.citation_id | citation.id | NO | RESTRICT | NO ACTION | IMMEDIATE | locator belongs to citation |
| FK-032 | graph | relation_type.group_id | relation_group.id | NO | RESTRICT | NO ACTION | IMMEDIATE | group codes are controlled taxonomy |
| FK-033 | graph | relation.relation_type_id | relation_type.id | NO | RESTRICT | NO ACTION | IMMEDIATE | canonical relation type |
| FK-034 | graph | relation_version.relation_id | relation.id | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable relation history |
| FK-035 | graph | relation_version.type_id | relation_type.id | NO | RESTRICT | NO ACTION | IMMEDIATE | exact historical type retained |
| FK-036 | graph | relation_rationale.relation_version_id | relation_version.id | NO | RESTRICT | NO ACTION | IMMEDIATE | rationale tied to exact version |
| FK-037 | graph | relation_provenance.relation_version_id | relation_version.id | NO | RESTRICT | NO ACTION | IMMEDIATE | provenance tied to exact version |
| FK-038 | editorial | submission_target_snapshot.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | one immutable target snapshot |
| FK-039 | editorial | editorial_assignment.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | assignment history retained |
| FK-040 | editorial | review.assignment_id | editorial_assignment.id | NO | RESTRICT | NO ACTION | IMMEDIATE | review tied to assignment |
| FK-041 | editorial | coi_declaration.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | COI record retained |
| FK-042 | editorial | editorial_decision.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | decision history retained |
| FK-043 | editorial | publication_notice.publication_event_id | publication_event.id | NO | RESTRICT | NO ACTION | IMMEDIATE | notice references event |
| FK-044 | editorial | appeal.decision_id | editorial_decision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | appeal references decision |
| FK-045 | editorial | publication_schedule.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | schedule lifecycle explicit |
| FK-046 | ingest | import_manifest.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | one manifest per job |
| FK-047 | ingest | quarantine_object.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | quarantine lifecycle explicit |
| FK-048 | ingest | staging_record.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | staging retained for reconciliation |
| FK-049 | ingest | validation_result.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | result history retained |
| FK-050 | ingest | validation_result.staging_record_id | staging_record.id | YES | RESTRICT | NO ACTION | IMMEDIATE | job-level result may have no single record |
| FK-051 | ingest | data_quality_issue.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | issue history retained |
| FK-052 | ingest | data_quality_issue.staging_record_id | staging_record.id | YES | RESTRICT | NO ACTION | IMMEDIATE | job-level issue may have no single record |
| FK-053 | ingest | import_preview.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | preview version history |
| FK-054 | ingest | import_approval.preview_id | import_preview.id | NO | RESTRICT | NO ACTION | IMMEDIATE | approval binds exact preview fingerprint |
| FK-055 | ingest | reconciliation_result.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | reconciliation history |
| FK-056 | ingest | import_report.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable report version |
| FK-057 | learning | learning_step.path_id | learning_path.id | NO | RESTRICT | NO ACTION | IMMEDIATE | ordered path aggregate |
| FK-058 | ai | ai_tool_invocation.job_id | ai_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | invocation history retained |
| FK-059 | ai | ai_suggestion.job_id | ai_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | suggestion tied to job |
| FK-060 | ai | ai_review_outcome.suggestion_id | ai_suggestion.id | NO | RESTRICT | NO ACTION | IMMEDIATE | human decision retained |

## 4. Полиморфные и межмодульные typed references

Включено **31** field-specific reference contracts из PHYSICAL_TYPED_REFERENCE_REGISTRY.md 0.4.5. Восемь TR-OPEN-001..008 — отдельные owner decisions, не записи field registry; все восемь решений приняты на уровне design. Каждый контракт сохраняет собственный конечный набор типов и owner resolver; поля не объединяются в универсальную ссылку. Resolver evidence и runtime contract tests остаются открытыми.

| ID | Consumer field | Candidate finite target kinds | Owner resolver | Snapshot/version | Status |
|---|---|---|---|---|---|
| TR-001 | content.content_entity_binding.entity_ref | knowledge_entity (K-01..K-09) | Knowledge Core | Optional entity version when binding is revision-specific; binding belongs to content revision scope | Candidate — narrow |
| TR-002 | science.scientific_profile_slot.knowledge_entity_ref | knowledge_entity restricted to K-04/K-08 according to node_family | Knowledge Core | Current canonical type at command commit; slot version local | Candidate — constrained by XOR |
| TR-003 | science.claim_profile.knowledge_entity_ref | knowledge_entity restricted to K-04 | Knowledge Core | Stable entity ref; profile_version local | Candidate — constrained |
| TR-004 | science.hypothesis_profile.knowledge_entity_ref | knowledge_entity restricted to K-04 | Knowledge Core | Stable entity ref; profile_version local | Candidate — constrained |
| TR-005 | science.argument_record.knowledge_entity_ref | knowledge_entity restricted to K-08 | Knowledge Core | Stable entity ref; record version local | Candidate — optional |
| TR-006 | science.evidence_record.knowledge_entity_ref | knowledge_entity restricted to K-08 | Knowledge Core | Stable entity ref; record version local | Candidate — optional |
| TR-007 | science.argument_component.claim_profile_ref | claim_profile | Scientific Apparatus | Exact profile version required for immutable argument version | Candidate — owner-local resolver |
| TR-008 | science.evidence_claim_association.claim_profile_ref | claim_profile | Scientific Apparatus | Exact claim profile/version snapshot required | Candidate — owner-local resolver |
| TR-009 | science.citation.source_entity_ref | knowledge_entity restricted to K-07 | Knowledge Core | Stable source identity; source profile version separately addressable | Candidate — constrained |
| TR-010 | science.citation.target_kind/ref | exactly knowledge_entity, content_revision, relation_version, publication_event | respective owner: Knowledge Core, Content, Graph, Editorial | Snapshot/version required for mutable targets; immutable event/revision IDs are version-bound | Owner-approved finite allowlist; resolver evidence pending |
| TR-011 | graph.relation.source_entity_ref / target_entity_ref | knowledge_entity (K-01..K-09, then relation_type endpoint restrictions) | Knowledge Core | Stable identity; validate node type and lifecycle at relation command; relation_version stores endpoint snapshot refs | Candidate — constrained by relation type |
| TR-012 | editorial.submission.target_kind/ref | exact finite set retained from prior candidate row; separate from publication allowlist; no expansion | respective owning module | Mandatory owner-issued immutable snapshot token/checksum at submission | Owner-approved finite allowlist; resolver evidence pending |
| TR-013 | editorial.publication_event.target_kind/ref | exact finite set retained from prior candidate row; Learning direct publication only learning_path | respective owning module | Mandatory exact published snapshot/version and visibility decision | Owner-approved finite allowlist; resolver evidence pending |
| TR-014 | editorial.publication_schedule.target_revision_ref | content_revision | Content Management | Exact frozen revision ID/checksum | Candidate — narrow |
| TR-015 | learning.learning_step.target_kind/ref | knowledge_entity, content_revision | Knowledge Core / Content | Pin target version when path version is published; current availability rechecked at read | Candidate — excludes undefined Learning Activity target |
| TR-016 | learning.learning_progress.path_ref | learning_path | Learning | Path version at progress event; stable path identity in current summary | Candidate — owner-local |
| TR-017 | learning.learning_progress.step_ref | learning_step | Learning | Step version/path version captured by progress event | Candidate — owner-local |
| TR-018 | iam.access_grant.subject_kind/ref | user_account only; service_principal excluded pending IAM-owned identity registry | Identity & Access | Principal identity stable; grant validity interval recorded | Owner-approved finite allowlist; resolver evidence pending |
| TR-019 | iam.access_grant.target_kind/ref | role, permission | Identity & Access | Role/policy version where grant semantics depend on it | Constrained by approved Role XOR Permission invariant |
| TR-020 | iam.access_grant.scope_kind/ref and iam.policy_assignment.scope_kind/ref | exactly global, module, resource | IAM scope resolver + relevant owner resolver | global => NULL; module => registered module code; resource => stable typed ref | Owner-approved taxonomy; resolver evidence pending |
| TR-021 | ai.ai_job.scenario_ref | ai_scenario | AI Assistance | Exact scenario version | Candidate — owner-local |
| TR-022 | ai.ai_suggestion.target_kind/ref | exactly the nine finite kinds listed in PHYSICAL_TYPED_REFERENCE_REGISTRY.md §11 | respective owner | Exact context snapshot and source versions required; acceptance re-resolves and reauthorizes | Owner-approved finite allowlist; owner command required |
| TR-023 | ai.ai_tool_invocation.result_ref | registered tool-result artifact kinds only | owning tool adapter / AI Assistance | Tool version, invocation ID and result checksum | Open — result artifact model not fully catalogued |
| TR-024 | search.search_document.source_kind/ref/version | knowledge_entity, content_revision, relation, learning_path, publication_event | source owner | Mandatory source version + visibility watermark | Candidate — align to indexable/publicable set |
| TR-025 | search.indexing_job.source_kind/ref/version | same finite source kinds as search document | source owner | Mandatory monotonic source version | Candidate — must match search_document |
| TR-026 | public_view.public_page_projection.source_kind/ref/version | content_revision, knowledge_entity, relation, learning_path, publication_event | source owner | Mandatory source version, publication snapshot and visibility version | Candidate — public projection only |
| TR-027 | public_view.public_route_alias.target_kind/ref | content_revision, knowledge_entity, learning_path | respective owner | Current canonical route resolver; redirect history retained | Candidate — distinct from entity_alias |
| TR-028 | ingest.reconciliation_result.target_kind/ref | knowledge_entity, content_item, content_revision, relation, claim_profile, hypothesis_profile, argument_record, evidence_record, learning_path | respective owner | Import record fingerprint + owner operation result | Candidate — limited to importer-supported types |
| TR-029 | admin.audit_event.actor_kind/ref | user_account, system_process; service_principal excluded pending IAM identity registry | IAM / system-process resolver | Immutable actor identity snapshot | Owner-approved actor-kind policy; resolver evidence pending |
| TR-030 | admin.audit_event.subject_kind/ref | exactly the 50 registered aggregate kinds across the 12 modules; no arbitrary table/column names | aggregate owner registry | Stable opaque aggregate ID; event-time display snapshot optional | Owner-approved finite allowlist; resolver evidence pending |
| TR-031 | admin.governance_request.target_kind/ref | relation_type, relation_group, assessment_method, role, permission, ai_scenario | Graph, Science, IAM, AI owners | Target version and requested change snapshot | Candidate — delegated governance only; admin never writes target tables |

## 5. Сверка с Integrity Matrix typed/no-direct-FK rows

Ниже приведены все typed/no-direct-FK строки матрицы 0.5.0. Они являются дополнительным crosswalk по enforcement, а не новыми локальными FK. Поля, уже представленные в разделе 4, могут пересекаться по смыслу.

| Owning schema | Matrix reference | Resolver / target | Classification note |
|---|---|---|---|
| admin | governance_request (local target refs) | owner registry resolver | n/a | no FK | n/a | n/a | typed reference, owner contract |,| admin | audit_event target refs | registered owner resolver | n/a | no FK | n/a | n/a | immutable event survives target retirement |,| science | scientific_profile_slot.profile_id | subtype row selected by profile_kind | NO | no direct FK | n/a | deferred trigger/resolver | cross-table XOR; validated by deferred constraint trigger |,| science | claim_profile.knowledge_entity_ref | Knowledge Core entity | NO | no FK | n/a | resolver | K-04 type checked by Knowledge Core |,| science | hypothesis_profile.knowledge_entity_ref | Knowledge Core entity | NO | no FK | n/a | resolver | K-04 type checked by Knowledge Core |,| science | argument_record.knowledge_entity_ref | Knowledge Core entity | YES | no FK | n/a | resolver | optional K-08 primary association |,| science | evidence_record.knowledge_entity_ref | Knowledge Core entity | YES | no FK | n/a | resolver | optional K-08 primary association |,| learning | learning_progress.path_ref | Learning Path owner record | NO | no FK | n/a | owner resolver | path_ref is a typed reference in current model |,| learning | learning_progress_event.path_ref | Learning Path owner record | NO | no FK | n/a | owner resolver | path_ref is typed reference; no local FK |

## 6. Правила чтения ER views и реестра

- Сплошные связи в Mermaid ER views означают только локальные FK-кандидаты в пределах owning schema.
- Межмодульные typed references не рисуются как физические FK; они перечислены в разделе 4 с resolver и target allowlist.
- Концептуальные ассоциации между модулями не должны трактоваться как DB-enforced referential constraints.
- Составные FK представлены одной relationship row с полным набором child/parent columns; для column-level audit их нужно развернуть в отдельный member list.
- Self-FK не означает разрешение циклов: cycle prevention/locking/transaction semantics остаются в enforcement design.
- Наличие таблицы в реестре не подтверждает полноту её атрибутов, индексов, constraints, lifecycle или retention policy.
- Исторические версии и aliases не переназначаются автоматически при merge; точные последствия определяются owner contracts.

## 7. Статическая проверка покрытия

| Проверка | Результат | Ограничение |
|---|---:|---|
| Кандидатные таблицы физической модели в реестре | 104 (90 prior + 14 corrective addendum; static read-back pending) | Name-level extraction from section 4; no DB catalog |
| Уникальные local-FK candidate relationship rows | 60/60 | Relationship-row count, not FK-column count |
| Field-specific typed-reference contracts | 40/40 | Candidate allowlists, not owner-approved |
| Typed/no-direct-FK rows in integrity matrix | 9/9 | Enforcement crosswalk; overlaps typed registry |
| Duplicate table IDs | 0 | Checked by exact schema.table key |
| Duplicate local-FK row keys | 0 | Checked by exact schema + child field expression |

Не выполнено: Mermaid rendering; DB catalog comparison; SQL compilation; runtime referential-integrity and concurrency tests.

## 8. Open gates

- PM-AUD-006: local FK relationship rows now inventoried, but FK-column/member reconciliation remains open.
- PM-AUD-012: complete static table and candidate relationship crosswalk is assembled; Mermaid renderer validation and owner contract review remain. Compact ER decision is recorded, not a substitute for technical validation.
- PM-AUD-002: typed reference sets remain candidate pending TR-OPEN-001..008.
- ADR-009 remains Open; PostgreSQL is only a candidate. No DDL/migrations.
- ADR-005 remains Open; canonical content payload format unresolved.
- LDM-OPEN-011 privacy/legal retention and erasure gate remains deferred.

## 9. Change log

- 0.1.0 — accepted compact ER-view approach; assembled all 104 candidate tables, 60 local-FK relationship rows, field-specific typed reference contracts and integrity-matrix typed-reference crosswalk.
- 0.2.0 — reconciled 60 local-FK constraints / 63 memberships / 60 distinct columns; canonicalized Evidence assessment component field as component_id.
- 0.3.0 — added 14 owner-approved corrective structures (12 owner-local transition ledgers + 2 Knowledge Core merge support tables); total candidate inventory 104.

## 10. FK column-level crosswalk

See `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1 for the complete 60-column inventory-to-matrix crosswalk. The canonical Evidence assessment field is `science.evidence_assessment.component_id` (nullable, conditionally required), participating in composite FK `(component_id,evidence_id)` to `evidence_component(id,evidence_id)`.

The matrix has 60 local FK constraint rows (57 simple, 3 composite), representing 63 column memberships and 60 distinct physical child columns. The expanded matrix column set equals the physical inventory column set: 0 missing, 0 extra. This is static documentary reconciliation only; no database catalog or DDL validation.


## 11. Owner-approved corrective inventory addendum — 2026-12-17

Owner-approved CD-OPEN-001..010 are materialized as 14 additional candidate tables in PHYSICAL_DATA_MODEL.md 0.18.5 and detailed in PHYSICAL_DATA_DICTIONARY.md 0.13.5. They are not catalog entities and do not change the 101/101 catalog mapping.

| Schema.table | Owner | Candidate field list (exactly as PDM) | Constraints | Purpose |
|---|---|---|---|---|
| `iam.state_transition` | Identity & Access | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local state history for identity, credential, grant, policy and session lifecycle. |
| `knowledge.state_transition` | Knowledge Core | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local canonical identity, alias, duplicate, merge and retirement history. |
| `content.state_transition` | Content Management | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local content, revision, asset, rights/scan and localization transitions. |
| `science.state_transition` | Epistemic & Scientific Apparatus | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local scientific record and method lifecycle; assessments/citations remain immutable versioned facts where specified. |
| `graph.state_transition` | Graph & Relations | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local relation taxonomy and relation lifecycle. |
| `editorial.state_transition` | Editorial Workflow | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local editorial workflow transitions; reviews and publication events remain immutable records. |
| `ingest.state_transition` | Import & Data Quality | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local import and validation workflow transitions. |
| `search.state_transition` | Search & Discovery | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local indexing job and search configuration activation transitions. |
| `learning.state_transition` | Learning | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local learning path/step lifecycle; learner activity remains append-oriented. |
| `ai.state_transition` | AI Assistance | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local AI scenario/job/suggestion lifecycle; human decisions remain immutable. |
| `public_view.state_transition` | Public Experience | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local public projection and route lifecycle; derived projections remain rebuildable. |
| `admin.state_transition` | Administration & Audit | transition_id, aggregate_kind, aggregate_ref, from_state, to_state, transition_code, operation_id, correlation_id, causation_id, actor_kind, actor_ref, occurred_at, recorded_at, reason_code, reason_text, decision_ref, aggregate_version_after, context_schema_version, context_snapshot_ref, context_checksum | Finite aggregate_kind CHECK; UNIQUE(aggregate_kind,aggregate_ref,aggregate_version_after); append-only; no cross-module FK. | Owner-local governance request and administrative setting transitions; audit_event remains append-only canonical audit. |
| `knowledge.entity_resolution` | Knowledge Core | resolution_id, source_entity_id, target_entity_id, merge_operation_id, resolution_version, resolution_state, activated_at, recorded_at, actor_kind, actor_ref | Local FKs to Knowledge Core entities/merge operation; source != target; UNIQUE(source_entity_id,resolution_version); at most one active resolution per source; append-only history; resolver enforces same-type and cycle safety. | Immutable source→target canonical resolution history; distinct from entity_alias, external_identifier and public_route_alias. |
| `knowledge.merge_consumer_status` | Knowledge Core | merge_operation_id, consumer_module, reference_family, registry_version, status, disposition, acknowledgement_operation_id, resulting_aggregate_ref, resulting_aggregate_version, last_error_code, updated_at | PK/unique(merge_operation_id,consumer_module,reference_family); Knowledge Core orchestration metadata only; status changes also recorded in knowledge.state_transition. | Current orchestration receipt/status per merge operation, consumer module and typed-reference family; no consumer data writes. |

Each state_transition ledger has the common field contract in PHYSICAL_DATA_DICTIONARY.md §12.1 and a finite module-specific aggregate_kind allowlist in PHYSICAL_DATA_MODEL.md §21.1. The two Knowledge Core tables have detailed fields in dictionary §12.2. The total candidate inventory is now 104 tables (90 prior + 14 corrective structures). This addendum is a static source crosswalk; P-06 exact source-to-registry ID and field-summary verification is recorded in §§12–13.


## 12. Exact 104-table source-to-registry reconciliation — verified 2026-12-18

A static parser compared the candidate physical inventory against the ER registry and lifecycle/provenance matrix:
- PDM inventory: 90 prior entries (87 domain + 3 ops) + 14 corrective structures = 104 unique schema.table IDs.
- ER registry: 90 prior entries + 14 corrective entries = 104 unique schema.table IDs.
- Lifecycle/provenance matrix: 90 prior rows + 14 corrective rows = 104 unique schema.table IDs.
- PDM ↔ ER registry: 104/104 IDs match; missing=0, extra=0, duplicate=0.
- PDM ↔ lifecycle matrix: 104/104 IDs match; missing=0, extra=0, duplicate=0.
- Field-list comparison: prior inventory/registry entries 90/90 exact; corrective structures 14/14 exact; total 104/104 exact field-list matches for all entries where the inventory exposes a field list.

This closes documentary source-to-registry table and field-list reconciliation. It does not close PM-AUD-005 by itself: aggregate-specific state machine transitions, field-by-field provenance requirements, lifecycle eligibility, resolver behavior, merge consumer contract details, privacy/legal gates and runtime enforcement still require further design/verification. No DB/DDL/runtime validation was performed.

## 13. P-06 — source inventory and typed-reference normalization (2026-12-18)

Read-back comparison confirms 90/90 base schema.table IDs and 14/14 corrective IDs, for 104/104 total candidate structures. All 87 domain-table key/reference summaries in this registry have been synchronized to the current PDM inventory; the three ops-owned summaries remain purpose descriptions because PDM does not define domain fields for them. The 14 corrective field lists match the PDM exactly.

The field-specific typed-reference registry contains **31** candidate reference fields (TR-001..TR-031). The eight TR-OPEN-001..008 policy questions are not reference-field rows and are maintained separately in PHYSICAL_TYPED_REFERENCE_REGISTRY.md §4. This corrects the former inflated count of 40, which had incorrectly included the eight open decisions and a malformed header row as if they were field contracts.

Owner target-kind decisions TR-OPEN-001..008 are recorded in PHYSICAL_TYPED_REFERENCE_REGISTRY.md §11 and are closed at design level. All 31 resolver implementations and contract tests remain pending. This registry is not Approved. No new physical table, column, FK or target kind is authorized by this normalization.

## 14. P-06 typed-reference owner-decision synchronization — 2026-12-18

The 31-row table in §4 is aligned with owner decisions TR-OPEN-001..008. Earlier statements describing all target sets or the eight questions as unresolved are superseded by this section and PHYSICAL_TYPED_REFERENCE_REGISTRY.md §11. The owner-approved target-kind policies are design-level only; resolver implementation, authorization/visibility checks and executable tests remain open. No physical structures are added.
