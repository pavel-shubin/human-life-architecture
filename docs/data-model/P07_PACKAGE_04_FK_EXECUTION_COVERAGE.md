# HLA — Package 4 FK execution coverage matrix

**Version:** 0.8.0  
**Date:** 2026-12-19  
**Status:** Evidence reconciliation — bounded synthetic probes only  
**Package:** 4 — database constraints and engine validation  
**Sources:** `PHYSICAL_FK_COLUMN_RECONCILIATION.md` 0.1.1; `PHYSICAL_INTEGRITY_MATRIX.md` 0.5.0; Package 4 SQLite/PostgreSQL candidate probe sources and exact-head CI evidence.

## 1. Purpose

This document reconciles the 60 candidate local FK constraint IDs with the actual assertions in the isolated Package 4 SQLite and PostgreSQL probes. It deliberately distinguishes a constraint appearing in synthetic probe DDL or being satisfied by fixture inserts from a test that attempts to violate or otherwise behaviorally verifies that constraint.

The source reconciliation establishes 60 candidate local FK constraints (57 simple and 3 composite), 63 column memberships, and 60 distinct child columns. That is a static inventory result, not execution evidence.

## 2. Execution coverage result

| Measure | Result |
|---|---:|
| Candidate local FK constraints in inventory | 60 |
| FK constraints with explicit behavioral assertions in Package 4 probes | 60 |
| Constraints explicitly behavior-tested in both SQLite and PostgreSQL | 60 |
| Candidate FK constraints without explicit behavioral assertions | 0 |
| Composite constraints behavior-tested | 3 of 3 |
| Simple constraints behavior-tested | 57 of 57 |

**The defensible FK behavioral coverage is now 60/60 constraints.** FK-015, FK-016, FK-017, FK-018, FK-019, FK-020, FK-021, FK-022, FK-023, FK-024, FK-025, FK-026, FK-027 and FK-030 are each explicitly exercised in both SQLite and PostgreSQL. Running a constraint in two engines does not create two distinct candidate constraints.

## 3. Explicitly tested constraints

| FK ID | Child → parent | SQLite evidence | PostgreSQL evidence | Disposition |
|---|---|---|---|---|
| FK-016 | `content_body(revision_id)` → `content_revision(id)` | FK016-01 valid body revision accepted; FK016-02 missing revision rejected; FK016-03 referenced revision delete restricted | PG-31..PG-33: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-015 | `content_revision(content_id)` → `content_item(id)` | FK015-01 valid revision accepted; FK015-02 missing content rejected; FK015-03 referenced content delete restricted | PG-25..PG-27: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-017 | `content_element(revision_id)` → `content_revision(id)` | FK017-01 valid element accepted; FK017-02 missing revision rejected; FK017-03 referenced revision delete restricted | PG-28..PG-30: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-018 | `content_element(parent_element_id, revision_id)` → `content_element(id, revision_id)` | CE-01..CE-04: same-revision parent accepted; cross-revision and missing parent rejected; referenced parent delete restricted | PG-01..PG-04: corresponding checks | Bounded behavioral evidence in both engines |
| FK-021 | `publication_hierarchy_node(parent_node_id, content_id)` → `publication_hierarchy_node(id, content_id)` | HIER-01 cross-content parent rejected; HIER-03 valid reparent accepted | PG-05 cross-content parent rejected; PG-07 valid reparent accepted | Bounded behavioral evidence in both engines |
| FK-019 | `content_entity_binding(content_id)` → `content_item(id)` | FK019-01 valid binding accepted; FK019-02 missing content rejected; FK019-03 referenced content delete restricted | PG-20..PG-22: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-020 | `publication_hierarchy_node(content_id)` → `content_item(id)` | Existing valid N4 fixture; FK020-01 missing content rejected; FK020-02 referenced content delete restricted | Existing valid N4 fixture; PG-23..PG-24 corresponding assertions | Bounded behavioral evidence in both engines |
| FK-022 | `content_asset_reference(revision_id)` → `content_revision(id)` | FK022-01 valid reference accepted; FK022-02 missing revision rejected; FK022-03 referenced revision delete restricted | PG-34..PG-36: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-023 | `content_asset_reference(asset_id)` → `media_asset(id)` | FK023-01 valid reference accepted; FK023-02 missing asset rejected; FK023-03 referenced asset delete restricted | PG-37..PG-39: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-024 | `localization_lineage(content_id)` → `content_item(id)` | FK024-01 valid content accepted; FK024-02 missing content rejected; FK024-03 referenced content delete restricted | PG-40..PG-42: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-025 | `render_projection(revision_id)` → `content_revision(id)` | FK025-01 valid revision accepted; FK025-02 missing revision rejected; FK025-03 referenced revision delete restricted | PG-43..PG-45: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-026 | `argument_component(argument_id)` → `argument_record(id)` | FK026-01 valid component accepted; FK026-02 missing argument rejected; FK026-03 NULL argument rejected; FK026-04 isolated delete fixture accepted; FK026-05 referenced argument delete restricted | PG-46..PG-50: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-027 | `evidence_component(evidence_id)` → `evidence_record(id)` | FK027-01 valid component accepted; FK027-02 missing Evidence rejected; FK027-03 NULL Evidence rejected; FK027-04 referenced Evidence delete restricted | PG-51..PG-54: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-030 | `evidence_assessment(component_id, evidence_id)` → `evidence_component(id, evidence_id)` | EVAS-01 same-Evidence accepted; EVAS-02 cross-Evidence and EVAS-03 missing component rejected; EVAS-04 whole-Evidence NULL accepted; EVAS-05 referenced component delete restricted | PG-15..PG-19: corresponding assertions | Bounded behavioral evidence in both engines |

The hierarchy-cycle assertions (SQLite HIER-02 and PostgreSQL PG-06) exercise a separate synthetic trigger/function, not an FK constraint. They must not be counted as FK coverage.

## 4. DDL presence is not behavioral coverage

FK-015 and FK-017 now have explicit positive, missing-parent and delete-restriction assertions. Other synthetic DDL declarations and valid fixtures alone are not counted as behavioral evidence.

The composite Evidence assessment component-ownership FK (FK-030) is now represented in the synthetic probes with bounded same-Evidence, cross-Evidence, missing-component, whole-Evidence NULL and RESTRICT assertions.

The other CHECK, uniqueness, cycle-trigger and row-lock assertions are useful candidate-engine evidence, but they are not local-FK constraint coverage.

## 5. Remaining FK IDs without explicit behavioral assertions

No candidate local FK remains without explicit behavioral assertions. All 60 IDs have matching SQLite and PostgreSQL probes. The original 14 IDs retain their detailed assertions in Section 3; the remaining 46 are enumerated with per-ID evidence in Section 14.

## 6. Evidence boundary and next work

- SQLite and PostgreSQL probes use disposable synthetic schemas, not the complete HLA candidate schema.
- The two engines establish selected behavior only; no engine is selected by this evidence.
- No live HLA database catalog, production DDL, migration, ORM schema, RLS, backup/restore or representative workload was tested.
- The 60/60 result is bounded synthetic behavior evidence; it does not establish full-schema or production behavior.
- ADR-009 and P07-G07 remain Open. PM-AUD-006 remains addressed only at static inventory-to-matrix reconciliation level; engine-specific validation remains outstanding.
- This document closes no P-07 gate and does not authorize production schema or migrations.

Next Package 4 work is to assess broader full-schema engine validation and remaining Package 4 evidence gaps; FK behavior coverage alone does not close PM-AUD-006 or select an engine.


## 7. FK-030 composite ownership follow-up

- Added matching disposable SQLite and PostgreSQL assertions for FK-030: valid same-Evidence component reference, cross-Evidence reference rejection, missing component rejection, whole-Evidence NULL component acceptance, and RESTRICT on deletion of a referenced component.
- The synthetic child table retains the separate simple FK from `evidence_assessment.evidence_id` to `evidence_record.id`; the composite FK checks ownership through `(component_id,evidence_id)`.
- These tests are bounded candidate behavior, not the complete HLA science schema, production DDL or migrations. ADR-009 remains Open; no engine selected and no P-07 gate closed.


## 8. FK-019 and FK-020 simple-FK follow-up

- Added `content_entity_binding.content_id → content_item.id` to the disposable schemas for FK-019, with valid-reference acceptance, missing-parent rejection, and RESTRICT-on-delete assertions.
- Added explicit assertions for the existing `publication_hierarchy_node.content_id → content_item.id` FK-020: missing-parent rejection and RESTRICT-on-delete. Existing valid hierarchy fixture remains as positive evidence.
- Matching assertions are present in SQLite and PostgreSQL probes. This is bounded synthetic candidate evidence only; it does not validate the full HLA schema or production DDL.
- FK coverage is now 8/60 (5 simple, 3 composite); 52 candidate FKs remain without explicit behavioral assertions. ADR-009 remains Open; no engine selected and no P-07 gate closed.


## 9. FK-015 and FK-017 simple-FK follow-up

- FK-015 (`content_revision.content_id → content_item.id`): valid reference accepted, missing content rejected, and referenced content deletion restricted.
- FK-017 (`content_element.revision_id → content_revision.id`): valid element accepted, missing revision rejected, and referenced revision deletion restricted.
- Matching assertions run in disposable SQLite and PostgreSQL schemas. This is synthetic candidate evidence, not full-schema or production validation.
- FK coverage is now 7/60 (4 simple, 3 composite); 53 candidate FKs remain without explicit behavioral assertions. ADR-009 remains Open; no engine selected and no P-07 gate closed.


## 10. FK-016 primary-key/foreign-key follow-up

- Added `content_body.revision_id → content_revision.id` as a PK/FK in the disposable candidate schemas.
- Assertions cover a valid body revision, rejection of a missing revision, and RESTRICT when deleting a revision referenced by a body. The fixture isolates this FK so the delete assertion is not satisfied by a different child relation.
- Matching SQLite and PostgreSQL assertions are included. This remains bounded synthetic evidence, not full-schema or production validation.
- FK coverage is now 8/60 (5 simple, 3 composite); 52 candidate FKs remain without explicit behavioral assertions. ADR-009 remains Open; no engine selected and no P-07 gate closed.


## 11. FK-022 and FK-023 content asset-reference follow-up

- FK-022 (`content_asset_reference.revision_id → content_revision.id`): valid reference accepted, missing revision rejected, and deletion of a referenced revision restricted.
- FK-023 (`content_asset_reference.asset_id → media_asset.id`): valid reference accepted, missing asset rejected, and deletion of a referenced media asset restricted.
- Matching assertions are added to disposable SQLite and PostgreSQL schemas. Both parent-delete cases use dedicated asset/revision fixtures; this remains synthetic candidate evidence, not full-schema or production validation.
- FK coverage is now 10/60 (7 simple, 3 composite); 50 candidate FKs remain without explicit behavioral assertions. ADR-009 remains Open; no engine selected and no P-07 gate closed.


## 12. FK-024 and FK-025 content-localization/projection follow-up

- FK-024 (`localization_lineage.content_id → content_item.id`): valid lineage accepted, missing content rejected, and deletion of referenced content restricted.
- FK-025 (`render_projection.revision_id → content_revision.id`): valid projection accepted, missing revision rejected, and deletion of a referenced revision restricted. The source notes that projections may be purged/rebuilt by projection policy; this does not change the declared FK action from RESTRICT to CASCADE.
- Matching assertions are present in disposable SQLite and PostgreSQL schemas. Dedicated fixtures isolate each parent-delete assertion from unrelated child rows.
- Coverage is now 12/60 (9 simple, 3 composite); 48 candidate FKs remain without explicit behavioral assertions. This is bounded synthetic evidence only. ADR-009 remains Open; no engine selected and no P-07 gate closed.


## 13. FK-026 and FK-027 scientific component ownership follow-up

- FK-026 (`science.argument_component.argument_id → argument_record.id`): valid component accepted, missing argument rejected, NULL argument rejected, and deletion of a referenced argument restricted.
- FK-027 (`science.evidence_component.evidence_id → evidence_record.id`): valid component accepted, missing Evidence rejected, NULL Evidence rejected, and deletion of a referenced Evidence restricted.
- Matching assertions are added to disposable SQLite and PostgreSQL schemas. Dedicated argument and Evidence fixtures isolate parent-delete checks from unrelated dependent rows.
- Coverage is now 14/60 (11 simple, 3 composite); 46 candidate FKs remain without explicit behavioral assertions. This is bounded synthetic evidence only; no full-schema/production validation, engine selection, or P-07 gate closure is implied.


## 14. Remaining 46 simple-FK behavioral probes

Added a dedicated isolated parent/child pair for each of the 46 previously uncovered simple FK IDs. The SQL child column retains its canonical child-column name; the synthetic parent table is scoped to the FK ID so that a delete-restriction failure cannot be attributed to another relationship. The canonical mapping below comes directly from PHYSICAL_FK_COLUMN_RECONCILIATION.md 0.1.1.

| FK ID | Canonical child.column → parent.key | Nullable | SQLite assertions | PostgreSQL assertions |
|---|---|---:|---|---|
| FK-001 | `external_identity.user_id` → `user_account.id` | `NO` | FK_001-01..04 | FK_001-01..04 |
| FK-002 | `credential_reference.user_id` → `user_account.id` | `NO` | FK_002-01..04 | FK_002-01..04 |
| FK-003 | `user_session.user_id` → `user_account.id` | `NO` | FK_003-01..04 | FK_003-01..04 |
| FK-004 | `role_permission.role_id` → `role.id` | `NO` | FK_004-01..04 | FK_004-01..04 |
| FK-005 | `role_permission.permission_id` → `permission.id` | `NO` | FK_005-01..04 | FK_005-01..04 |
| FK-006 | `policy_assignment.policy_id` → `access_policy.id` | `NO` | FK_006-01..04 | FK_006-01..04 |
| FK-007 | `entity_version.entity_id` → `knowledge_entity.id` | `NO` | FK_007-01..04 | FK_007-01..04 |
| FK-008 | `external_identifier.entity_id` → `knowledge_entity.id` | `NO` | FK_008-01..04 | FK_008-01..04 |
| FK-009 | `entity_alias.entity_id` → `knowledge_entity.id` | `NO` | FK_009-01..04 | FK_009-01..04 |
| FK-010 | `duplicate_candidate.entity_a_id` → `knowledge_entity.id` | `NO` | FK_010-01..04 | FK_010-01..04 |
| FK-011 | `duplicate_candidate.entity_b_id` → `knowledge_entity.id` | `NO` | FK_011-01..04 | FK_011-01..04 |
| FK-012 | `merge_operation.source_entity_id` → `knowledge_entity.id` | `NO` | FK_012-01..04 | FK_012-01..04 |
| FK-013 | `merge_operation.target_entity_id` → `knowledge_entity.id` | `NO` | FK_013-01..04 | FK_013-01..04 |
| FK-014 | `retire_operation.entity_id` → `knowledge_entity.id` | `NO` | FK_014-01..04 | FK_014-01..04 |
| FK-028 | `evidence_claim_association.evidence_id` → `evidence_record.id` | `NO` | FK_028-01..04 | FK_028-01..04 |
| FK-029 | `evidence_assessment.evidence_id` → `evidence_record.id` | `NO` | FK_029-01..04 | FK_029-01..04 |
| FK-031 | `source_locator.citation_id` → `citation.id` | `NO` | FK_031-01..04 | FK_031-01..04 |
| FK-032 | `relation_type.group_id` → `relation_group.id` | `NO` | FK_032-01..04 | FK_032-01..04 |
| FK-033 | `relation.relation_type_id` → `relation_type.id` | `NO` | FK_033-01..04 | FK_033-01..04 |
| FK-034 | `relation_version.relation_id` → `relation.id` | `NO` | FK_034-01..04 | FK_034-01..04 |
| FK-035 | `relation_version.type_id` → `relation_type.id` | `NO` | FK_035-01..04 | FK_035-01..04 |
| FK-036 | `relation_rationale.relation_version_id` → `relation_version.id` | `NO` | FK_036-01..04 | FK_036-01..04 |
| FK-037 | `relation_provenance.relation_version_id` → `relation_version.id` | `NO` | FK_037-01..04 | FK_037-01..04 |
| FK-038 | `submission_target_snapshot.submission_id` → `submission.id` | `NO` | FK_038-01..04 | FK_038-01..04 |
| FK-039 | `editorial_assignment.submission_id` → `submission.id` | `NO` | FK_039-01..04 | FK_039-01..04 |
| FK-040 | `review.assignment_id` → `editorial_assignment.id` | `NO` | FK_040-01..04 | FK_040-01..04 |
| FK-041 | `coi_declaration.submission_id` → `submission.id` | `NO` | FK_041-01..04 | FK_041-01..04 |
| FK-042 | `editorial_decision.submission_id` → `submission.id` | `NO` | FK_042-01..04 | FK_042-01..04 |
| FK-043 | `publication_notice.publication_event_id` → `publication_event.id` | `NO` | FK_043-01..04 | FK_043-01..04 |
| FK-044 | `appeal.decision_id` → `editorial_decision.id` | `NO` | FK_044-01..04 | FK_044-01..04 |
| FK-045 | `publication_schedule.submission_id` → `submission.id` | `NO` | FK_045-01..04 | FK_045-01..04 |
| FK-046 | `import_manifest.import_job_id` → `import_job.id` | `NO` | FK_046-01..04 | FK_046-01..04 |
| FK-047 | `quarantine_object.import_job_id` → `import_job.id` | `NO` | FK_047-01..04 | FK_047-01..04 |
| FK-048 | `staging_record.import_job_id` → `import_job.id` | `NO` | FK_048-01..04 | FK_048-01..04 |
| FK-049 | `validation_result.import_job_id` → `import_job.id` | `NO` | FK_049-01..04 | FK_049-01..04 |
| FK-050 | `validation_result.staging_record_id` → `staging_record.id` | `YES` | FK_050-01..04 | FK_050-01..04 |
| FK-051 | `data_quality_issue.import_job_id` → `import_job.id` | `NO` | FK_051-01..04 | FK_051-01..04 |
| FK-052 | `data_quality_issue.staging_record_id` → `staging_record.id` | `YES` | FK_052-01..04 | FK_052-01..04 |
| FK-053 | `import_preview.import_job_id` → `import_job.id` | `NO` | FK_053-01..04 | FK_053-01..04 |
| FK-054 | `import_approval.preview_id` → `import_preview.id` | `NO` | FK_054-01..04 | FK_054-01..04 |
| FK-055 | `reconciliation_result.import_job_id` → `import_job.id` | `NO` | FK_055-01..04 | FK_055-01..04 |
| FK-056 | `import_report.import_job_id` → `import_job.id` | `NO` | FK_056-01..04 | FK_056-01..04 |
| FK-057 | `learning_step.path_id` → `learning_path.id` | `NO` | FK_057-01..04 | FK_057-01..04 |
| FK-058 | `ai_tool_invocation.job_id` → `ai_job.id` | `NO` | FK_058-01..04 | FK_058-01..04 |
| FK-059 | `ai_suggestion.job_id` → `ai_job.id` | `NO` | FK_059-01..04 | FK_059-01..04 |
| FK-060 | `ai_review_outcome.suggestion_id` → `ai_suggestion.id` | `NO` | FK_060-01..04 | FK_060-01..04 |

Each FK has four assertions in each engine: valid parent reference accepted; missing parent rejected; nullability enforced (or NULL accepted for FK-050/FK-052); and deletion of the referenced parent rejected under ON DELETE RESTRICT. All 46 constraints are simple; the three composite constraints remain covered by the earlier explicit tests.

**Aggregate execution evidence:** SQLite adds 184 assertions for these 46 FKs to its existing 53 checks (237 total); PostgreSQL adds 184 to its existing 54 checks (238 total). The run artifacts and exact-head CI identifiers must be read back before this section is considered fully verified.

**Limitations:** each new FK is exercised in a disposable per-constraint synthetic schema. The tests verify the declared column's FK behavior and action, but do not build the complete owning module table, reproduce its unrelated constraints, validate production DDL/migrations, or select SQLite/PostgreSQL as the production engine. No P-07 gate is closed by this evidence.
