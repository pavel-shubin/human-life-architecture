# AZH — матрица ссылочной целостности и FK behavior

**Документ:** AZH-PHYSICAL-INTEGRITY-MATRIX  
**Версия:** 0.5.0  
**Дата:** 2026-12-17  
**Статус:** Draft — candidate relational policy; not executable DDL  
**Основание:** PHYSICAL_DATA_MODEL.md 0.18.9; PHYSICAL_DATA_DICTIONARY.md 0.13.7; LOGICAL_DATA_MODEL.md 0.3.0; MODULE_CONTRACTS.md 1.0.6.

## 1. Общая политика

- Локальный FK в пределах owning schema — основной механизм ссылочной целостности.
- Cross-module reference — typed stable ID + owner resolver; cross-schema FK запрещён.
- Default delete action для канонических и исторических данных — RESTRICT/NO ACTION. Destructive cascade не является базовым поведением.
- ON UPDATE CASCADE не применяется к стабильным ID: ключи неизменяемы.
- FK immediate/non-deferrable по умолчанию. DEFERRABLE INITIALLY DEFERRED допускается только для явно описанного циклического/межтабличного инварианта после подтверждения конкретным DB engine.
- SET NULL допустим только для необязательной ссылки, потеря которой не разрушает смысл/аудит, и должен быть явно разрешён владельцем агрегата. В текущей матрице ни один такой случай не утверждён.
- Физическое удаление пользователей, источников, сущностей, публикаций и audit records не выводится из этой матрицы: LDM-OPEN-011 privacy/legal gate остаётся обязательным.

## 2. Локальные FK и candidate actions

| Owning schema | Child table.column | Parent table.key | Null | ON DELETE candidate | ON UPDATE | Deferrability | Reason / extra rule |
|---|---|---|---:|---|---|---|---|
| iam | external_identity.user_id | user_account.id | NO | RESTRICT | NO ACTION | IMMEDIATE | identity history retained |
| iam | credential_reference.user_id | user_account.id | NO | RESTRICT | NO ACTION | IMMEDIATE | credential ref revoked, not cascaded |
| iam | user_session.user_id | user_account.id | NO | RESTRICT | NO ACTION | IMMEDIATE | sessions revoked explicitly |
| iam | role_permission.role_id | role.id | NO | RESTRICT | NO ACTION | IMMEDIATE | role/permission lifecycle explicit |
| iam | role_permission.permission_id | permission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | preserve grant history |
| iam | policy_assignment.policy_id | access_policy.id | NO | RESTRICT | NO ACTION | IMMEDIATE | assignment references immutable policy version |
| knowledge | entity_version.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable entity history |
| knowledge | external_identifier.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | deactivate identifier; do not cascade |
| knowledge | entity_alias.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | aliases/redirects preserved |
| knowledge | duplicate_candidate.entity_a_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | pair must reference two extant identities |
| knowledge | duplicate_candidate.entity_b_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | CHECK A <> B; canonical pair order |
| knowledge | merge_operation.source_entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | merge is a recorded operation, not deletion |
| knowledge | merge_operation.target_entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | target must remain resolvable |
| knowledge | retire_operation.entity_id | knowledge_entity.id | NO | RESTRICT | NO ACTION | IMMEDIATE | retire preserves canonical identity |
| content | content_revision.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | revisions retained; freeze immutable |
| content | content_body.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | one body per revision; PK=FK |
| content | content_element.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | child belongs to one revision |
| content | content_element(parent_element_id,revision_id) | content_element(id,revision_id) | YES parent only | RESTRICT | NO ACTION | IMMEDIATE | composite same-revision parent; root uses NULL parent |
| content | content_entity_binding.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | binding owned by content aggregate |
| content | publication_hierarchy_node.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | hierarchy references canonical content |
| content | publication_hierarchy_node(parent_node_id,content_id) | publication_hierarchy_node(id,content_id) | YES parent only | RESTRICT | NO ACTION | IMMEDIATE | parent in same content scope; no cycles |
| content | content_asset_reference.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | exact revision association |
| content | content_asset_reference.asset_id | media_asset.id | NO | RESTRICT | NO ACTION | IMMEDIATE | reusable asset lifecycle managed explicitly |
| content | localization_lineage.content_id | content_item.id | NO | RESTRICT | NO ACTION | IMMEDIATE | locale lineage belongs to content |
| content | render_projection.revision_id | content_revision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | projection may be purged/rebuilt by projection policy |
| science | argument_component.argument_id | argument_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | component owned by argument |
| science | evidence_component.evidence_id | evidence_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | component owned by Evidence |
| science | evidence_claim_association.evidence_id | evidence_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | association preserves Evidence history |
| science | evidence_assessment.evidence_id | evidence_record.id | NO | RESTRICT | NO ACTION | IMMEDIATE | assessment history retained |
| science | evidence_assessment(component_id,evidence_id) | evidence_component(id,evidence_id) | component conditional | RESTRICT | NO ACTION | IMMEDIATE | prevents cross-Evidence component reference |
| science | source_locator.citation_id | citation.id | NO | RESTRICT | NO ACTION | IMMEDIATE | locator belongs to citation |
| graph | relation_type.group_id | relation_group.id | NO | RESTRICT | NO ACTION | IMMEDIATE | group codes are controlled taxonomy |
| graph | relation.relation_type_id | relation_type.id | NO | RESTRICT | NO ACTION | IMMEDIATE | canonical relation type |
| graph | relation_version.relation_id | relation.id | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable relation history |
| graph | relation_version.type_id | relation_type.id | NO | RESTRICT | NO ACTION | IMMEDIATE | exact historical type retained |
| graph | relation_rationale.relation_version_id | relation_version.id | NO | RESTRICT | NO ACTION | IMMEDIATE | rationale tied to exact version |
| graph | relation_provenance.relation_version_id | relation_version.id | NO | RESTRICT | NO ACTION | IMMEDIATE | provenance tied to exact version |
| editorial | submission_target_snapshot.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | one immutable target snapshot |
| editorial | editorial_assignment.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | assignment history retained |
| editorial | review.assignment_id | editorial_assignment.id | NO | RESTRICT | NO ACTION | IMMEDIATE | review tied to assignment |
| editorial | coi_declaration.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | COI record retained |
| editorial | editorial_decision.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | decision history retained |
| editorial | publication_notice.publication_event_id | publication_event.id | NO | RESTRICT | NO ACTION | IMMEDIATE | notice references event |
| editorial | appeal.decision_id | editorial_decision.id | NO | RESTRICT | NO ACTION | IMMEDIATE | appeal references decision |
| editorial | publication_schedule.submission_id | submission.id | NO | RESTRICT | NO ACTION | IMMEDIATE | schedule lifecycle explicit |
| ingest | import_manifest.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | one manifest per job |
| ingest | quarantine_object.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | quarantine lifecycle explicit |
| ingest | staging_record.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | staging retained for reconciliation |
| ingest | validation_result.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | result history retained |
| ingest | validation_result.staging_record_id | staging_record.id | YES | RESTRICT | NO ACTION | IMMEDIATE | job-level result may have no single record |
| ingest | data_quality_issue.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | issue history retained |
| ingest | data_quality_issue.staging_record_id | staging_record.id | YES | RESTRICT | NO ACTION | IMMEDIATE | job-level issue may have no single record |
| ingest | import_preview.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | preview version history |
| ingest | import_approval.preview_id | import_preview.id | NO | RESTRICT | NO ACTION | IMMEDIATE | approval binds exact preview fingerprint |
| ingest | reconciliation_result.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | reconciliation history |
| ingest | import_report.import_job_id | import_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | immutable report version |
| learning | learning_step.path_id | learning_path.id | NO | RESTRICT | NO ACTION | IMMEDIATE | ordered path aggregate |
| ai | ai_tool_invocation.job_id | ai_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | invocation history retained |
| ai | ai_suggestion.job_id | ai_job.id | NO | RESTRICT | NO ACTION | IMMEDIATE | suggestion tied to job |
| ai | ai_review_outcome.suggestion_id | ai_suggestion.id | NO | RESTRICT | NO ACTION | IMMEDIATE | human decision retained |
| admin | governance_request (local target refs) | owner registry resolver | n/a | no FK | n/a | n/a | typed reference, owner contract |
| admin | audit_event target refs | registered owner resolver | n/a | no FK | n/a | n/a | immutable event survives target retirement |

## 3. Typed references without cross-module FK

| Reference | Owner resolver | Required checks |
|---|---|---|
| content.content_entity_binding.entity_ref | Knowledge Core | existence, canonical node type, lifecycle eligibility |
| science claim/hypothesis/argument/evidence/source refs | Knowledge Core / Science owner | correct K-04/K-07/K-08 type; subtype slot/profile consistency |
| science.citation.target_kind/ref | target-owning module | allowlist, existence, exact target snapshot/version |
| graph relation endpoints | Knowledge Core | node exists, allowed node types, lifecycle/self-loop policy |
| editorial submission/publication targets | target-owning module | allowlist, snapshot token, version and scope |
| iam access_grant subject/target/scope | IAM registry/resolver | Role XOR Permission; subject/scope kind allowlist |
| learning step/progress targets | target-owning module | target exists and is eligible/visible for path |
| AI context/provenance refs | approved context owners | permission inheritance, data class, outbound transfer allowlist |
| admin audit target | registered aggregate owner | opaque stable target identity; never cascade-delete audit |

Resolver failure/timeout/unknown kind fails closed for writes. Reconciliation may flag dangling references; it must not guess or silently retarget them.

## 4. Composite and cross-row constraints

1. Content Element parent belongs to the same revision: composite self-FK on (parent_element_id, revision_id) referencing (id, revision_id).
2. Content Element sibling ordinal uniqueness applies to both root and non-root siblings. Use separate partial unique indexes or a normalized root-parent key; final implementation choice remains open.
3. Publication hierarchy parent belongs to the same content scope; prevent cycles in aggregate command/DB validation.
4. Evidence assessment component belongs to the same Evidence via composite FK (component_id,evidence_id).
5. K-04/K-08 subtype slot: one slot per canonical node; slot kind and subtype row must agree. Requires cross-table deferred validation or equivalent DB-native constraint; service-only validation is not enough under concurrent writes.
6. Complete Argument requires at least one Premise and one Conclusion at transition to complete; candidate aggregate validation + deferred database validation.
7. Access Grant target is exactly Role XOR Permission.
8. Duplicate candidate and merge operation require two distinct canonical entities; source/target pair ordering prevents duplicate inverse rows.
9. Content body is exactly one per revision; body row key equals revision FK.
10. Relation endpoints and typed refs must satisfy owner resolver contracts; no cross-schema FK.

## 5. Deferrability summary

- Immediate/non-deferrable: all simple same-schema parent-child FKs unless later proven cyclic.
- Composite self-FKs for same-revision/same-content ownership: immediate candidate; insert ordering can create parent before child or use a deferred transaction if hierarchy import requires it.
- K-04/K-08 subtype slot and Argument completeness: deferred cross-row constraint candidate; exact trigger/function semantics await database engine selection and DDL review.
- Cross-module references: no FK and therefore no FK deferrability; resolver and reconciliation contract required.
- No blanket DEFERRABLE declaration.

## 6. Limitations and open items

- This matrix is based on candidate inventory and is not generated from executable schema.
- Candidate physical inventory must be kept synchronized with dictionary and ER views.
- ON DELETE RESTRICT is a conservative candidate, not a legal retention policy. LDM-OPEN-011 still blocks erasure/retention decisions.
- Exact behavior of all nullable polymorphic refs, outbox/inbox, operational records, audit retention and projection storage remains subject to later design.
- No DB engine, DDL, migration, concurrent write test or FK execution was performed.

## 7. Change log

- 0.1.0 — initial local FK behavior, typed reference resolver policy, composite constraints and deferrability candidate matrix.


## 8. Inventory reconciliation and enforcement addendum — 2026-12-17

### 8.1 FK matrix reconciliation notes

A full table inventory comparison found the matrix's initial row set was not exhaustive and contained stale logical names from an earlier draft. In particular:
- The physical inventory uses learning_step, learning_progress and learning_progress_event. Stale sequence_rule, learning_activity_result and curated_binding rows have been removed; learning_progress and learning_progress_event use typed path references, not local path FKs.
- The physical inventory uses ai_tool_invocation; the FK row now uses this exact table name.
- relation.relation_type_id is a local FK and is now included in the row-level FK matrix.
- The matrix must classify all inventory tables, including tables with no local FK (because their references are external typed refs, roots, or independent registries). A table absent from FK rows is not implicitly forgotten.

### 8.2 Additional current-inventory FK rows

| Owning schema | Child table.column | Parent table.key | Null | ON DELETE candidate | ON UPDATE | Deferrability | Reason / extra rule |
|---|---|---|---:|---|---|---|---|
| science | scientific_profile_slot.profile_id | subtype row selected by profile_kind | NO | no direct FK | n/a | deferred trigger/resolver | cross-table XOR; validated by deferred constraint trigger |
| science | claim_profile.knowledge_entity_ref | Knowledge Core entity | NO | no FK | n/a | resolver | K-04 type checked by Knowledge Core |
| science | hypothesis_profile.knowledge_entity_ref | Knowledge Core entity | NO | no FK | n/a | resolver | K-04 type checked by Knowledge Core |
| science | argument_record.knowledge_entity_ref | Knowledge Core entity | YES | no FK | n/a | resolver | optional K-08 primary association |
| science | evidence_record.knowledge_entity_ref | Knowledge Core entity | YES | no FK | n/a | resolver | optional K-08 primary association |
| learning | learning_progress.path_ref | Learning Path owner record | NO | no FK | n/a | owner resolver | path_ref is a typed reference in current model |
| learning | learning_progress_event.path_ref | Learning Path owner record | NO | no FK | n/a | owner resolver | path_ref is typed reference; no local FK |

### 8.3 Complete inventory disposition

The current PHYSICAL_DATA_MODEL inventory is authoritative for candidate table names. Every table must be classified as one of:
1. local-FK-bearing table — all local FK columns appear in the matrix;
2. typed-reference-only table — owner resolver required, no cross-module FK;
3. root/registry/independent table — no parent FK;
4. operational table — infrastructure or module-local event policy.

This addendum corrects identified stale names and omissions but does not claim every FK has been exhaustively machine-verified. A further column-by-column reconciliation remains required before audit closure. Current candidate inventory includes 59 explicitly marked FK columns; self-FK columns are represented by composite rows; optional staging_record_id FKs are present. Typed refs are deliberately excluded from local-FK count.

### 8.4 XOR and target registry decision

Use PHYSICAL_ENFORCEMENT_DESIGN.md 0.1.0 as the current candidate enforcement design. One authoritative scientific_profile_slot per canonical entity; family/kind CHECK; profile ID unique; deferred cross-table trigger validates exactly one matching subtype, Knowledge Core node type and profile association. Transaction-scoped lock plus unique slot key prevents concurrent double assignment. Exact implementation waits for ADR-009.

Each polymorphic consumer field uses a finite allowlist, owner resolver, snapshot/version check and fail-closed behavior. Arbitrary polymorphic targets are forbidden.

### 8.5 Outbox/inbox

Producer-local outbox row and aggregate mutation commit in the same local transaction. Consumer-local inbox dedup key and local effect commit together. At-least-once delivery; idempotent consumer; no distributed transaction or exactly-once claim. Remove centralized ops ownership; ops retains only infrastructure records.


### 8.6 Duplicate-row cleanup and count reconciliation — 2026-12-17

A repeated-row scan found seven duplicate child-reference rows introduced by the current-inventory addendum: argument_component.argument_id, evidence_claim_association.evidence_id, relation.relation_type_id, learning_step.path_id, ai_tool_invocation.job_id, ai_suggestion.job_id and ai_review_outcome.suggestion_id. Duplicate rows were removed, retaining the original authoritative matrix entries.

After deduplication, the matrix contains 69 unique relationship/reference rows, of which 60 are local-FK candidate rows and 9 are typed/no-direct-FK rows. This count does not yet reconcile cleanly with the previously reported 59 FK-marked columns in the physical inventory: composite references, PK/FK columns and candidate-vs-actual column counting need a strict column-level reconciliation. Do not claim 59/59 or exhaustive FK completeness until that reconciliation is completed.

This is a documentary correction only. No DB schema or FK execution was available; ON DELETE/UPDATE and deferrability remain candidate policy pending ADR-009 and implementation tests.


## 8.7 Column-level FK reconciliation — 2026-12-17

Completed a strict static source-to-matrix reconciliation documented in `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1.

| Unit | Count |
|---|---:|
| Local FK constraint rows | 60 (57 simple + 3 composite) |
| FK column memberships across constraints | 63 |
| Distinct local FK child columns | 60 |
| Distinct child columns after expanding matrix composite members | 60 |
| Inventory columns missing from matrix | 0 |
| Matrix child columns absent from inventory | 0 |
| Duplicate inventory FK column declarations | 0 |

Composite rows and their members:
- `content.content_element(parent_element_id,revision_id)` → `content_element(id,revision_id)`;
- `content.publication_hierarchy_node(parent_node_id,content_id)` → `publication_hierarchy_node(id,content_id)`;
- `science.evidence_assessment(component_id,evidence_id)` → `evidence_component(id,evidence_id)`.

The three composite constraints add six column memberships but only three distinct additional self/component columns because their scope columns also participate in simple FKs. Across the complete set, 63 memberships map to 60 unique physical child columns.

The prior historical count of 59 FK-marked columns was incomplete: the physical inventory had named the Evidence assessment component field `component_ref`, while the dictionary and composite FK definition used `component_id`; that column was not explicitly marked as a composite-FK member in the inventory. PHYSICAL_DATA_MODEL.md 0.5.0 now consistently names and marks `component_id`. It is nullable for whole-Evidence scope and required for component scope.

Special cases confirmed in the crosswalk:
- PK/FK: `content_body.revision_id`, `submission_target_snapshot.submission_id`, `import_manifest.import_job_id`;
- self-FK members: `content_element.parent_element_id`, `publication_hierarchy_node.parent_node_id`;
- nullable local FK columns: `validation_result.staging_record_id`, `data_quality_issue.staging_record_id`, and conditional `evidence_assessment.component_id`;
- reused columns participating in more than one constraint: `content_element.revision_id`, `publication_hierarchy_node.content_id`, `evidence_assessment.evidence_id`.

**Disposition:** PM-AUD-006 is addressed at static/documentary column-to-matrix reconciliation level. Engine-specific FK syntax, action/deferrability support, DDL compilation and database execution remain unverified pending ADR-009 and later implementation tests. This does not close the overall physical model audit.
