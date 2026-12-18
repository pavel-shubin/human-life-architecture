# HLA — Package 4 FK execution coverage matrix

**Version:** 0.2.0  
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
| FK constraints with explicit behavioral assertions in Package 4 probes | 5 |
| Constraints explicitly behavior-tested in both SQLite and PostgreSQL | 5 |
| Candidate FK constraints without explicit behavioral assertions | 55 |
| Composite constraints behavior-tested | 3 of 3 |
| Simple constraints behavior-tested | 2 of 57 |

**The defensible FK behavioral coverage is now 5/60 constraints.** FK-018, FK-019, FK-020, FK-021 and FK-030 are each explicitly exercised in both SQLite and PostgreSQL. Running a constraint in two engines does not create two distinct candidate constraints.

## 3. Explicitly tested constraints

| FK ID | Child → parent | SQLite evidence | PostgreSQL evidence | Disposition |
|---|---|---|---|---|
| FK-018 | `content_element(parent_element_id, revision_id)` → `content_element(id, revision_id)` | CE-01..CE-04: same-revision parent accepted; cross-revision and missing parent rejected; referenced parent delete restricted | PG-01..PG-04: corresponding checks | Bounded behavioral evidence in both engines |
| FK-021 | `publication_hierarchy_node(parent_node_id, content_id)` → `publication_hierarchy_node(id, content_id)` | HIER-01 cross-content parent rejected; HIER-03 valid reparent accepted | PG-05 cross-content parent rejected; PG-07 valid reparent accepted | Bounded behavioral evidence in both engines |
| FK-019 | `content_entity_binding(content_id)` → `content_item(id)` | FK019-01 valid binding accepted; FK019-02 missing content rejected; FK019-03 referenced content delete restricted | PG-20..PG-22: corresponding assertions | Bounded behavioral evidence in both engines |
| FK-020 | `publication_hierarchy_node(content_id)` → `content_item(id)` | Existing valid N4 fixture; FK020-01 missing content rejected; FK020-02 referenced content delete restricted | Existing valid N4 fixture; PG-23..PG-24 corresponding assertions | Bounded behavioral evidence in both engines |
| FK-030 | `evidence_assessment(component_id, evidence_id)` → `evidence_component(id, evidence_id)` | EVAS-01 same-Evidence accepted; EVAS-02 cross-Evidence and EVAS-03 missing component rejected; EVAS-04 whole-Evidence NULL accepted; EVAS-05 referenced component delete restricted | PG-15..PG-19: corresponding assertions | Bounded behavioral evidence in both engines |

The hierarchy-cycle assertions (SQLite HIER-02 and PostgreSQL PG-06) exercise a separate synthetic trigger/function, not an FK constraint. They must not be counted as FK coverage.

## 4. DDL presence is not behavioral coverage

The synthetic probe schemas also declare FK-015 (`content_revision.content_id`) and FK-017 (`content_element.revision_id`) without explicit invalid-reference or delete-restriction assertions. FK-020 now has explicit missing-parent and delete-restriction assertions; its valid N4 fixture alone is not the basis for counting it.

The composite Evidence assessment component-ownership FK (FK-030) is now represented in the synthetic probes with bounded same-Evidence, cross-Evidence, missing-component, whole-Evidence NULL and RESTRICT assertions.

The other CHECK, uniqueness, cycle-trigger and row-lock assertions are useful candidate-engine evidence, but they are not local-FK constraint coverage.

## 5. Remaining FK IDs without explicit behavioral assertions

The following 55 IDs remain untested by explicit Package 4 FK behavior assertions in the cited probes:

- FK-001–FK-017
- FK-022–FK-029
- FK-031–FK-060

This is 55 of 60 candidate FK constraints. FK-018, FK-019, FK-020, FK-021 and FK-030 are the only IDs excluded because they have explicit behavioral assertions in both engines.

## 6. Evidence boundary and next work

- SQLite and PostgreSQL probes use disposable synthetic schemas, not the complete HLA candidate schema.
- The two engines establish selected behavior only; no engine is selected by this evidence.
- No live HLA database catalog, production DDL, migration, ORM schema, RLS, backup/restore or representative workload was tested.
- FK-018, FK-019, FK-020, FK-021 and FK-030 results do not establish behavior for the other 55 constraints.
- ADR-009 and P07-G07 remain Open. PM-AUD-006 remains addressed only at static inventory-to-matrix reconciliation level; engine-specific validation remains outstanding.
- This document closes no P-07 gate and does not authorize production schema or migrations.

Next bounded Package 4 work should expand disposable probe coverage by exact FK ID across the remaining 55 constraints, prioritizing simple FK classes while preserving the distinction between synthetic tests and full-schema/production evidence.


## 7. FK-030 composite ownership follow-up

- Added matching disposable SQLite and PostgreSQL assertions for FK-030: valid same-Evidence component reference, cross-Evidence reference rejection, missing component rejection, whole-Evidence NULL component acceptance, and RESTRICT on deletion of a referenced component.
- The synthetic child table retains the separate simple FK from `evidence_assessment.evidence_id` to `evidence_record.id`; the composite FK checks ownership through `(component_id,evidence_id)`.
- These tests are bounded candidate behavior, not the complete HLA science schema, production DDL or migrations. ADR-009 remains Open; no engine selected and no P-07 gate closed.


## 8. FK-019 and FK-020 simple-FK follow-up

- Added `content_entity_binding.content_id → content_item.id` to the disposable schemas for FK-019, with valid-reference acceptance, missing-parent rejection, and RESTRICT-on-delete assertions.
- Added explicit assertions for the existing `publication_hierarchy_node.content_id → content_item.id` FK-020: missing-parent rejection and RESTRICT-on-delete. Existing valid hierarchy fixture remains as positive evidence.
- Matching assertions are present in SQLite and PostgreSQL probes. This is bounded synthetic candidate evidence only; it does not validate the full HLA schema or production DDL.
- FK coverage is now 5/60 (2 simple, 3 composite); 55 candidate FKs remain without explicit behavioral assertions. ADR-009 remains Open; no engine selected and no P-07 gate closed.
