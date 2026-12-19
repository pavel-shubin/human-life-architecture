# HLA — Package 4 FK execution coverage matrix

**Version:** 0.1.0  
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
| FK constraints with explicit behavioral assertions in Package 4 probes | 3 |
| Constraints explicitly behavior-tested in both SQLite and PostgreSQL | 3 |
| Candidate FK constraints without explicit behavioral assertions | 57 |
| Composite constraints behavior-tested | 3 of 3 |
| Simple constraints behavior-tested | 0 of 57 |

**The defensible FK behavioral coverage is now 3/60 constraints.** FK-018, FK-021 and FK-030 are each explicitly exercised in both SQLite and PostgreSQL. Running a constraint in two engines does not create two distinct candidate constraints.

## 3. Explicitly tested constraints

| FK ID | Child → parent | SQLite evidence | PostgreSQL evidence | Disposition |
|---|---|---|---|---|
| FK-018 | `content_element(parent_element_id, revision_id)` → `content_element(id, revision_id)` | CE-01..CE-04: same-revision parent accepted; cross-revision and missing parent rejected; referenced parent delete restricted | PG-01..PG-04: corresponding checks | Bounded behavioral evidence in both engines |
| FK-021 | `publication_hierarchy_node(parent_node_id, content_id)` → `publication_hierarchy_node(id, content_id)` | HIER-01 cross-content parent rejected; HIER-03 valid reparent accepted | PG-05 cross-content parent rejected; PG-07 valid reparent accepted | Bounded behavioral evidence in both engines |
| FK-030 | `evidence_assessment(component_id, evidence_id)` → `evidence_component(id, evidence_id)` | EVAS-01 same-Evidence accepted; EVAS-02 cross-Evidence and EVAS-03 missing component rejected; EVAS-04 whole-Evidence NULL accepted; EVAS-05 referenced component delete restricted | PG-15..PG-19: corresponding assertions | Bounded behavioral evidence in both engines |

The hierarchy-cycle assertions (SQLite HIER-02 and PostgreSQL PG-06) exercise a separate synthetic trigger/function, not an FK constraint. They must not be counted as FK coverage.

## 4. DDL presence is not behavioral coverage

The synthetic probe schemas also declare simple FKs corresponding to FK-015 (`content_revision.content_id`), FK-017 (`content_element.revision_id`) and FK-020 (`publication_hierarchy_node.content_id`). The fixtures insert valid parent rows, but the probes do not attempt invalid child references or parent deletion for these simple constraints. Therefore those declarations and successful fixture inserts are not counted as explicit behavioral tests.

The composite Evidence assessment component-ownership FK (FK-030) is now represented in the synthetic probes with bounded same-Evidence, cross-Evidence, missing-component, whole-Evidence NULL and RESTRICT assertions.

The other CHECK, uniqueness, cycle-trigger and row-lock assertions are useful candidate-engine evidence, but they are not local-FK constraint coverage.

## 5. Remaining FK IDs without explicit behavioral assertions

The following 57 IDs remain untested by explicit Package 4 FK behavior assertions in the cited probes:

- FK-001–FK-017
- FK-019–FK-020
- FK-022–FK-057
- FK-030

This is 57 of 60 candidate FK constraints. FK-018, FK-021 and FK-030 are the only IDs excluded because they have explicit behavioral assertions in both engines.

## 6. Evidence boundary and next work

- SQLite and PostgreSQL probes use disposable synthetic schemas, not the complete HLA candidate schema.
- The two engines establish selected behavior only; no engine is selected by this evidence.
- No live HLA database catalog, production DDL, migration, ORM schema, RLS, backup/restore or representative workload was tested.
- FK-018 and FK-021 results do not establish behavior for the other 58 constraints.
- ADR-009 and P07-G07 remain Open. PM-AUD-006 remains addressed only at static inventory-to-matrix reconciliation level; engine-specific validation remains outstanding.
- This document closes no P-07 gate and does not authorize production schema or migrations.

Next bounded Package 4 work should expand disposable probe coverage by exact FK ID across the remaining 57 constraints, prioritizing simple FK classes while preserving the distinction between synthetic tests and full-schema/production evidence.


## 7. FK-030 composite ownership follow-up

- Added matching disposable SQLite and PostgreSQL assertions for FK-030: valid same-Evidence component reference, cross-Evidence reference rejection, missing component rejection, whole-Evidence NULL component acceptance, and RESTRICT on deletion of a referenced component.
- The synthetic child table retains the separate simple FK from `evidence_assessment.evidence_id` to `evidence_record.id`; the composite FK checks ownership through `(component_id,evidence_id)`.
- These tests are bounded candidate behavior, not the complete HLA science schema, production DDL or migrations. ADR-009 remains Open; no engine selected and no P-07 gate closed.
