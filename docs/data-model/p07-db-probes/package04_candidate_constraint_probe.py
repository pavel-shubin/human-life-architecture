#!/usr/bin/env python3
"""Package 4 disposable SQLite candidate-constraint probe.

Only selected, already-documented invariants are represented. This is a
synthetic test schema, not production DDL or validation of the full HLA model.
"""
import json, sqlite3, sys, hashlib
from pathlib import Path

db=sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys=ON")
db.executescript("""
CREATE TABLE content_item(id TEXT PRIMARY KEY);
CREATE TABLE content_revision(id TEXT PRIMARY KEY, content_id TEXT NOT NULL,
  UNIQUE(id, content_id),
  FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT);
CREATE TABLE content_entity_binding(
  id TEXT PRIMARY KEY, content_id TEXT NOT NULL,
  FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT);
CREATE TABLE content_body(
  revision_id TEXT PRIMARY KEY, body TEXT NOT NULL,
  FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT);
CREATE TABLE media_asset(id TEXT PRIMARY KEY);
CREATE TABLE content_asset_reference(
  id TEXT PRIMARY KEY, revision_id TEXT NOT NULL, asset_id TEXT NOT NULL,
  FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT,
  FOREIGN KEY(asset_id) REFERENCES media_asset(id) ON DELETE RESTRICT);
CREATE TABLE localization_lineage(
  id TEXT PRIMARY KEY, content_id TEXT NOT NULL,
  FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT);
CREATE TABLE render_projection(
  id TEXT PRIMARY KEY, revision_id TEXT NOT NULL,
  FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT);
CREATE TABLE content_element(id TEXT PRIMARY KEY, revision_id TEXT NOT NULL,
  parent_element_id TEXT,
  UNIQUE(id, revision_id),
  FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT,
  FOREIGN KEY(parent_element_id, revision_id)
    REFERENCES content_element(id, revision_id) ON DELETE RESTRICT);
CREATE TABLE publication_hierarchy_node(id TEXT PRIMARY KEY, content_id TEXT NOT NULL,
  parent_node_id TEXT,
  UNIQUE(id, content_id),
  FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT,
  FOREIGN KEY(parent_node_id, content_id)
    REFERENCES publication_hierarchy_node(id, content_id) ON DELETE RESTRICT);
CREATE TRIGGER prevent_hierarchy_cycle
BEFORE UPDATE OF parent_node_id ON publication_hierarchy_node
WHEN NEW.parent_node_id IS NOT NULL
BEGIN
  SELECT CASE WHEN EXISTS (
    WITH RECURSIVE ancestors(id, parent_node_id) AS (
      SELECT id, parent_node_id FROM publication_hierarchy_node
      WHERE id=NEW.parent_node_id AND content_id=NEW.content_id
      UNION ALL
      SELECT n.id, n.parent_node_id FROM publication_hierarchy_node n
      JOIN ancestors a ON n.id=a.parent_node_id
      WHERE n.content_id=NEW.content_id
    )
    SELECT 1 FROM ancestors WHERE id=NEW.id
  ) THEN RAISE(ABORT, 'hierarchy cycle') END;
END;
CREATE TABLE scientific_profile_slot(
  knowledge_entity_ref TEXT PRIMARY KEY,
  node_family TEXT NOT NULL CHECK(node_family IN ('K04','K08')),
  profile_kind TEXT NOT NULL,
  profile_id TEXT NOT NULL UNIQUE,
  CHECK((node_family='K04' AND profile_kind IN ('Claim','Hypothesis')) OR
        (node_family='K08' AND profile_kind IN ('Argument','Evidence')))
);
CREATE TABLE duplicate_candidate(
  id TEXT PRIMARY KEY, entity_a_id TEXT NOT NULL, entity_b_id TEXT NOT NULL,
  CHECK(entity_a_id <> entity_b_id)
);
CREATE TABLE argument_record(id TEXT PRIMARY KEY);
CREATE TABLE argument_component(
  id TEXT PRIMARY KEY, argument_id TEXT NOT NULL,
  FOREIGN KEY(argument_id) REFERENCES argument_record(id) ON DELETE RESTRICT
);
CREATE TABLE evidence_record(id TEXT PRIMARY KEY);
CREATE TABLE evidence_component(
  id TEXT PRIMARY KEY, evidence_id TEXT NOT NULL,
  UNIQUE(id,evidence_id),
  FOREIGN KEY(evidence_id) REFERENCES evidence_record(id) ON DELETE RESTRICT
);
CREATE TABLE evidence_assessment(
  id TEXT PRIMARY KEY, evidence_id TEXT NOT NULL,
  scope_kind TEXT NOT NULL CHECK(scope_kind IN ('whole','component')),
  component_id TEXT,
  CHECK((scope_kind='whole' AND component_id IS NULL) OR
        (scope_kind='component' AND component_id IS NOT NULL)),
  FOREIGN KEY(evidence_id) REFERENCES evidence_record(id) ON DELETE RESTRICT,
  FOREIGN KEY(component_id,evidence_id)
    REFERENCES evidence_component(id,evidence_id) ON DELETE RESTRICT
);
""")
checks=[]
def expect(name, fn, should_pass=True):
    try:
        fn()
        passed=True
        detail="accepted"
    except sqlite3.IntegrityError as e:
        passed=False; detail=f"IntegrityError: {e}"
    except sqlite3.DatabaseError as e:
        passed=False; detail=f"DatabaseError: {e}"
    ok=(passed==should_pass)
    checks.append({"id":name,"status":"PASS" if ok else "FAIL","expected":"accept" if should_pass else "reject","observed":detail})
    if not ok: raise AssertionError(f"{name}: expected pass={should_pass}, observed {detail}")

def insert(sql, values): db.execute(sql,values)
# Parent and revision fixtures.
insert("INSERT INTO content_item VALUES (?)",("C1",))
insert("INSERT INTO content_item VALUES (?)",("C2",))
insert("INSERT INTO content_item VALUES (?)",("C3",))
insert("INSERT INTO content_item VALUES (?)",("C4",))
insert("INSERT INTO content_item VALUES (?)",("C5",))
insert("INSERT INTO content_item VALUES (?)",("C6",))
insert("INSERT INTO content_item VALUES (?)",("C7",))
insert("INSERT INTO content_revision VALUES (?,?)",("R1","C1"))
insert("INSERT INTO content_revision VALUES (?,?)",("R2","C2"))
insert("INSERT INTO content_revision VALUES (?,?)",("R3","C5"))
insert("INSERT INTO content_revision VALUES (?,?)",("R6","C5"))
insert("INSERT INTO content_revision VALUES (?,?)",("R7","C4"))
insert("INSERT INTO content_revision VALUES (?,?)",("R8","C7"))
insert("INSERT INTO media_asset VALUES (?)",("A1",))
insert("INSERT INTO argument_record VALUES (?)",("ARG1",))
insert("INSERT INTO argument_record VALUES (?)",("ARG2",))
insert("INSERT INTO argument_record VALUES (?)",("ARG3",))
insert("INSERT INTO evidence_record VALUES (?)",("EV3",))
insert("INSERT INTO evidence_component VALUES (?,?)",("EC3","EV3"))
insert("INSERT INTO content_element VALUES (?,?,?)",("E1","R1",None))
insert("INSERT INTO content_element VALUES (?,?,?)",("E6","R3",None))
insert("INSERT INTO content_element VALUES (?,?,?)",("E2","R1","E1"))
expect("CE-01 same-revision parent accepted",lambda: insert("INSERT INTO content_element VALUES (?,?,?)",("E3","R1","E2")))
expect("CE-02 cross-revision parent rejected",lambda: insert("INSERT INTO content_element VALUES (?,?,?)",("E4","R2","E1")),False)
expect("CE-03 missing parent rejected",lambda: insert("INSERT INTO content_element VALUES (?,?,?)",("E5","R1","MISSING")),False)
expect("CE-04 referenced parent delete restricted",lambda: db.execute("DELETE FROM content_element WHERE id='E1'"),False)
# Hierarchy: local parent scope, no cycles.
insert("INSERT INTO publication_hierarchy_node VALUES (?,?,?)",("N1","C1",None))
insert("INSERT INTO publication_hierarchy_node VALUES (?,?,?)",("N2","C1","N1"))
insert("INSERT INTO publication_hierarchy_node VALUES (?,?,?)",("N3","C1","N2"))
insert("INSERT INTO publication_hierarchy_node VALUES (?,?,?)",("N4","C3",None))
insert("INSERT INTO content_entity_binding VALUES (?,?)",("B1","C4"))
expect("FK016-01 valid body revision accepted",lambda: insert("INSERT INTO content_body VALUES (?,?)",("R6","body")))
expect("FK016-02 missing body revision rejected",lambda: insert("INSERT INTO content_body VALUES (?,?)",("MISSING","body")),False)
expect("FK016-03 referenced body revision delete restricted",lambda: db.execute("DELETE FROM content_revision WHERE id='R6'"),False)
expect("FK015-01 valid revision content accepted",lambda: insert("INSERT INTO content_revision VALUES (?,?)",("R4","C5")))
expect("FK015-02 missing revision content rejected",lambda: insert("INSERT INTO content_revision VALUES (?,?)",("R5","MISSING")),False)
expect("FK015-03 referenced content delete restricted",lambda: db.execute("DELETE FROM content_item WHERE id='C5'"),False)
expect("FK017-01 valid revision element accepted",lambda: insert("INSERT INTO content_element VALUES (?,?,?)",("E7","R3",None)))
expect("FK017-02 missing revision element rejected",lambda: insert("INSERT INTO content_element VALUES (?,?,?)",("E8","MISSING",None)),False)
expect("FK017-03 referenced revision delete restricted",lambda: db.execute("DELETE FROM content_revision WHERE id='R3'"),False)
expect("FK019-01 valid content binding accepted",lambda: insert("INSERT INTO content_entity_binding VALUES (?,?)",("B2","C4")))
expect("FK019-02 missing content binding rejected",lambda: insert("INSERT INTO content_entity_binding VALUES (?,?)",("B3","MISSING")),False)
expect("FK019-03 referenced content delete restricted",lambda: db.execute("DELETE FROM content_item WHERE id='C4'"),False)
expect("FK020-01 missing hierarchy content rejected",lambda: insert("INSERT INTO publication_hierarchy_node VALUES (?,?,?)",("N5","MISSING",None)),False)
expect("FK020-02 referenced hierarchy content delete restricted",lambda: db.execute("DELETE FROM content_item WHERE id='C3'"),False)
expect("FK022-01 valid revision asset reference accepted",lambda: insert("INSERT INTO content_asset_reference VALUES (?,?,?)",("AR1","R7","A1")))
expect("FK022-02 missing revision asset reference rejected",lambda: insert("INSERT INTO content_asset_reference VALUES (?,?,?)",("AR2","MISSING","A1")),False)
expect("FK022-03 referenced asset revision delete restricted",lambda: db.execute("DELETE FROM content_revision WHERE id='R7'"),False)
expect("FK023-01 valid media asset reference accepted",lambda: insert("INSERT INTO content_asset_reference VALUES (?,?,?)",("AR3","R7","A1")))
expect("FK023-02 missing media asset rejected",lambda: insert("INSERT INTO content_asset_reference VALUES (?,?,?)",("AR4","R7","MISSING")),False)
expect("FK023-03 referenced media asset delete restricted",lambda: db.execute("DELETE FROM media_asset WHERE id='A1'"),False)
expect("FK024-01 valid localization lineage content accepted",lambda: insert("INSERT INTO localization_lineage VALUES (?,?)",("LL1","C6")))
expect("FK024-02 missing localization content rejected",lambda: insert("INSERT INTO localization_lineage VALUES (?,?)",("LL2","MISSING")),False)
expect("FK024-03 referenced localization content delete restricted",lambda: db.execute("DELETE FROM content_item WHERE id='C6'"),False)
expect("FK025-01 valid render projection revision accepted",lambda: insert("INSERT INTO render_projection VALUES (?,?)",("RP1","R8")))
expect("FK025-02 missing render projection revision rejected",lambda: insert("INSERT INTO render_projection VALUES (?,?)",("RP2","MISSING")),False)
expect("FK025-03 referenced projection revision delete restricted",lambda: db.execute("DELETE FROM content_revision WHERE id='R8'"),False)
expect("FK026-01 valid argument component accepted",lambda: insert("INSERT INTO argument_component VALUES (?,?)",("AC1","ARG1")))
expect("FK026-02 missing argument parent rejected",lambda: insert("INSERT INTO argument_component VALUES (?,?)",("AC2","MISSING")),False)
expect("FK026-03 null argument parent rejected",lambda: insert("INSERT INTO argument_component VALUES (?,?)",("AC3",None)),False)
expect("FK026-04 isolated argument delete fixture accepted",lambda: insert("INSERT INTO argument_component VALUES (?,?)",("AC4","ARG3")))
expect("FK026-05 referenced argument delete restricted",lambda: db.execute("DELETE FROM argument_record WHERE id='ARG3'"),False)
expect("FK027-01 valid Evidence component accepted",lambda: insert("INSERT INTO evidence_component VALUES (?,?)",("EC4","EV3")))
expect("FK027-02 missing Evidence parent rejected",lambda: insert("INSERT INTO evidence_component VALUES (?,?)",("EC5","MISSING")),False)
expect("FK027-03 null Evidence parent rejected",lambda: insert("INSERT INTO evidence_component VALUES (?,?)",("EC6",None)),False)
expect("FK027-04 referenced Evidence delete restricted",lambda: db.execute("DELETE FROM evidence_record WHERE id='EV3'"),False)
expect("HIER-01 cross-content parent rejected",lambda: insert("INSERT INTO publication_hierarchy_node VALUES (?,?,?)",("N4","C2","N1")),False)
expect("HIER-02 multi-level cycle rejected",lambda: db.execute("UPDATE publication_hierarchy_node SET parent_node_id='N3' WHERE id='N1'"),False)
expect("HIER-03 valid reparent accepted",lambda: db.execute("UPDATE publication_hierarchy_node SET parent_node_id=NULL WHERE id='N3'"))
# Candidate subtype slot: one primary slot per entity and family/kind XOR.
expect("SUB-01 K04 Claim slot accepted",lambda: insert("INSERT INTO scientific_profile_slot VALUES (?,?,?,?)",("K1","K04","Claim","P1")))
expect("SUB-02 second primary slot for same entity rejected",lambda: insert("INSERT INTO scientific_profile_slot VALUES (?,?,?,?)",("K1","K04","Hypothesis","P2")),False)
expect("SUB-03 invalid K04/Evidence pairing rejected",lambda: insert("INSERT INTO scientific_profile_slot VALUES (?,?,?,?)",("K2","K04","Evidence","P3")),False)
expect("SUB-04 valid K08/Argument pairing accepted",lambda: insert("INSERT INTO scientific_profile_slot VALUES (?,?,?,?)",("K3","K08","Argument","P4")))
# Duplicate candidate cannot point both ends to same identity.
expect("DUP-01 self-pair rejected",lambda: insert("INSERT INTO duplicate_candidate VALUES (?,?,?)",("D1","K1","K1")),False)
expect("DUP-02 distinct pair accepted",lambda: insert("INSERT INTO duplicate_candidate VALUES (?,?,?)",("D2","K1","K2")))
insert("INSERT INTO evidence_record VALUES (?)",("EV1",))
insert("INSERT INTO evidence_record VALUES (?)",("EV2",))
insert("INSERT INTO evidence_component VALUES (?,?)",("EC1","EV1"))
insert("INSERT INTO evidence_component VALUES (?,?)",("EC2","EV2"))
expect("EVAS-01 same-Evidence component accepted",lambda: insert("INSERT INTO evidence_assessment VALUES (?,?,?,?)",("EA1","EV1","component","EC1")))
expect("EVAS-02 cross-Evidence component rejected",lambda: insert("INSERT INTO evidence_assessment VALUES (?,?,?,?)",("EA2","EV2","component","EC1")),False)
expect("EVAS-03 missing component rejected",lambda: insert("INSERT INTO evidence_assessment VALUES (?,?,?,?)",("EA3","EV1","component","MISSING")),False)
expect("EVAS-04 whole-Evidence NULL component accepted",lambda: insert("INSERT INTO evidence_assessment VALUES (?,?,?,?)",("EA4","EV1","whole",None)))
expect("EVAS-05 referenced component delete restricted",lambda: db.execute("DELETE FROM evidence_component WHERE id='EC1'"),False)

# Remaining simple local FKs: isolated one-constraint schemas, keyed to the
# canonical reconciliation inventory. Each gets positive, missing-parent,
# nullability, and parent-delete assertions.
remaining_fk_specs = [["001","external_identity","user_id","user_account",False],["002","credential_reference","user_id","user_account",False],["003","user_session","user_id","user_account",False],["004","role_permission","role_id","role",False],["005","role_permission","permission_id","permission",False],["006","policy_assignment","policy_id","access_policy",False],["007","entity_version","entity_id","knowledge_entity",False],["008","external_identifier","entity_id","knowledge_entity",False],["009","entity_alias","entity_id","knowledge_entity",False],["010","duplicate_candidate","entity_a_id","knowledge_entity",False],["011","duplicate_candidate","entity_b_id","knowledge_entity",False],["012","merge_operation","source_entity_id","knowledge_entity",False],["013","merge_operation","target_entity_id","knowledge_entity",False],["014","retire_operation","entity_id","knowledge_entity",False],["028","evidence_claim_association","evidence_id","evidence_record",False],["029","evidence_assessment","evidence_id","evidence_record",False],["031","source_locator","citation_id","citation",False],["032","relation_type","group_id","relation_group",False],["033","relation","relation_type_id","relation_type",False],["034","relation_version","relation_id","relation",False],["035","relation_version","type_id","relation_type",False],["036","relation_rationale","relation_version_id","relation_version",False],["037","relation_provenance","relation_version_id","relation_version",False],["038","submission_target_snapshot","submission_id","submission",False],["039","editorial_assignment","submission_id","submission",False],["040","review","assignment_id","editorial_assignment",False],["041","coi_declaration","submission_id","submission",False],["042","editorial_decision","submission_id","submission",False],["043","publication_notice","publication_event_id","publication_event",False],["044","appeal","decision_id","editorial_decision",False],["045","publication_schedule","submission_id","submission",False],["046","import_manifest","import_job_id","import_job",False],["047","quarantine_object","import_job_id","import_job",False],["048","staging_record","import_job_id","import_job",False],["049","validation_result","import_job_id","import_job",False],["050","validation_result","staging_record_id","staging_record",True],["051","data_quality_issue","import_job_id","import_job",False],["052","data_quality_issue","staging_record_id","staging_record",True],["053","import_preview","import_job_id","import_job",False],["054","import_approval","preview_id","import_preview",False],["055","reconciliation_result","import_job_id","import_job",False],["056","import_report","import_job_id","import_job",False],["057","learning_step","path_id","learning_path",False],["058","ai_tool_invocation","job_id","ai_job",False],["059","ai_suggestion","job_id","ai_job",False],["060","ai_review_outcome","suggestion_id","ai_suggestion",False]]
for fk_id, child_table, child_column, parent_table, nullable in remaining_fk_specs:
    suffix = fk_id.lower()
    parent = "probe_" + suffix + "_parent"
    child = "probe_" + suffix + "_child"
    constraint = "fk_" + fk_id
    db.execute(f"CREATE TABLE {parent}(id TEXT PRIMARY KEY)")
    null_sql = "" if nullable else " NOT NULL"
    db.execute(
        f"CREATE TABLE {child}(id TEXT PRIMARY KEY, {child_column} TEXT{null_sql}, "
        f"CONSTRAINT {constraint} FOREIGN KEY({child_column}) REFERENCES {parent}(id) ON DELETE RESTRICT)"
    )
    db.execute(f"INSERT INTO {parent} VALUES ('P')")
    expect(f"{constraint}-01 valid {child_table}.{child_column} accepted",
           lambda c=child, col=child_column: db.execute(f"INSERT INTO {c} VALUES ('V','P')"))
    expect(f"{constraint}-02 missing {parent_table} parent rejected",
           lambda c=child, col=child_column: db.execute(f"INSERT INTO {c} VALUES ('M','MISSING')"), False)
    expect(f"{constraint}-03 nullability verified",
           lambda c=child, col=child_column: db.execute(f"INSERT INTO {c} VALUES ('N',NULL)"),
           nullable)
    expect(f"{constraint}-04 referenced {parent_table} delete restricted",
           lambda p=parent: db.execute(f"DELETE FROM {p} WHERE id='P'"), False)

fk_errors=list(db.execute("PRAGMA foreign_key_check"))
assert not fk_errors, fk_errors
result={
 "run":"HLA-PKG04-SQLITE-CANDIDATE-CONSTRAINT-009-FK001-FK060",
 "scope":"disposable in-memory synthetic schema: selected existing checks plus 46 isolated per-FK probes; all 60 candidate local FKs behavior-tested",
 "python":sys.version.split()[0],"sqlite":sqlite3.sqlite_version,
 "foreign_keys_enabled":bool(db.execute("PRAGMA foreign_keys").fetchone()[0]),
 "checks":checks,"passed":sum(x["status"]=="PASS" for x in checks),"failed":sum(x["status"]=="FAIL" for x in checks),
 "foreign_key_check_rows":len(fk_errors),
 "limitations":["Not the complete HLA candidate schema; the 46 new FK probes use isolated per-constraint parent/child tables, not complete owning-module tables.",
 "SQLite-specific artifact; matching PostgreSQL assertions are executed by the separate PostgreSQL probe.",
 "No production DDL, migration, ORM schema, or engine selection."]
}
out=Path(__file__).with_name("package04-sqlite-candidate-run.json")
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,ensure_ascii=False,indent=2))
