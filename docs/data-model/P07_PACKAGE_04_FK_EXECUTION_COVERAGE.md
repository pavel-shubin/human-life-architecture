# HLA — Package 4 FK execution coverage matrix

**Version:** 0.7.0  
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
| FK constraints with explicit behavioral assertions in Package 4 probes | 14 |
| Constraints explicitly behavior-tested in both SQLite and PostgreSQL | 14 |
| Candidate FK constraints without explicit behavioral assertions | 46 |
| Composite constraints behavior-tested | 3 of 3 |
| Simple constraints behavior-tested | 11 of 57 |

**The defensible FK behavioral coverage is now 14/60 constraints.** FK-015, FK-016, FK-017, FK-018, FK-019, FK-020, FK-021, FK-022, FK-023, FK-024, FK-025, FK-026, FK-027 and FK-030 are each explicitly exercised in both SQLite and PostgreSQL. Running a constraint in two engines does not create two distinct candidate constraints.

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

The following 46 IDs remain untested by explicit Package 4 FK behavior assertions in the cited probes:

- FK-001–FK-014
- FK-028–FK-029
- FK-031–FK-060

This is 46 of 60 candidate FK constraints. FK-015, FK-016, FK-017, FK-018, FK-019, FK-020, FK-021, FK-022, FK-023, FK-024, FK-025, FK-026, FK-027 and FK-030 are the only IDs excluded because they have explicit behavioral assertions in both engines.

## 6. Evidence boundary and next work

- SQLite and PostgreSQL probes use disposable synthetic schemas, not the complete HLA candidate schema.
- The two engines establish selected behavior only; no engine is selected by this evidence.
- No live HLA database catalog, production DDL, migration, ORM schema, RLS, backup/restore or representative workload was tested.
- FK-015, FK-016, FK-017, FK-018, FK-019, FK-020, FK-021, FK-022, FK-023, FK-024, FK-025, FK-026, FK-027 and FK-030 results do not establish behavior for the other 46 constraints.
- ADR-009 and P07-G07 remain Open. PM-AUD-006 remains addressed only at static inventory-to-matrix reconciliation level; engine-specific validation remains outstanding.
- This document closes no P-07 gate and does not authorize production schema or migrations.

Next bounded Package 4 work should expand disposable probe coverage by exact FK ID across the remaining 50 constraints, prioritizing simple FK classes while preserving the distinction between synthetic tests and full-schema/production evidence.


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
