#!/usr/bin/env python3
"""Disposable PostgreSQL candidate-constraint probe; never production DDL."""
import json, os, sys
from pathlib import Path
import psycopg

DSN=os.environ["HLA_PG_DSN"]
SCHEMA="hla_pkg04_probe"
checks=[]
def record(name, fn, expected="accept"):
    try:
        fn()
        observed="accept"
        detail="statement committed"
    except Exception as exc:
        observed="reject"
        detail=type(exc).__name__+": "+str(exc).splitlines()[0]
    ok=(observed==expected)
    checks.append({"id":name,"expected":expected,"observed":observed,"status":"PASS" if ok else "FAIL","detail":detail})
    if not ok: raise AssertionError(name+" expected "+expected+" but observed "+observed+": "+detail)

def reset(conn):
    conn.execute("DROP SCHEMA IF EXISTS "+SCHEMA+" CASCADE")
    conn.execute("CREATE SCHEMA "+SCHEMA)
    conn.execute("SET search_path TO "+SCHEMA)
    conn.execute("""
      CREATE TABLE content_item(id text PRIMARY KEY);
      CREATE TABLE content_revision(
        id text PRIMARY KEY, content_id text NOT NULL,
        UNIQUE(id,content_id),
        FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT
      );
      CREATE TABLE content_entity_binding(
        id text PRIMARY KEY, content_id text NOT NULL,
        FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT
      );
      CREATE TABLE content_body(
        revision_id text PRIMARY KEY, body text NOT NULL,
        FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT
      );
      CREATE TABLE media_asset(id text PRIMARY KEY);
      CREATE TABLE content_asset_reference(
        id text PRIMARY KEY, revision_id text NOT NULL, asset_id text NOT NULL,
        FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT,
        FOREIGN KEY(asset_id) REFERENCES media_asset(id) ON DELETE RESTRICT
      );
      CREATE TABLE localization_lineage(
        id text PRIMARY KEY, content_id text NOT NULL,
        FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT
      );
      CREATE TABLE render_projection(
        id text PRIMARY KEY, revision_id text NOT NULL,
        FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT
      );
      CREATE TABLE content_element(
        id text PRIMARY KEY, revision_id text NOT NULL, parent_element_id text,
        UNIQUE(id,revision_id),
        FOREIGN KEY(revision_id) REFERENCES content_revision(id) ON DELETE RESTRICT,
        FOREIGN KEY(parent_element_id,revision_id)
          REFERENCES content_element(id,revision_id) ON DELETE RESTRICT
      );
      CREATE TABLE hierarchy_node(
        id text PRIMARY KEY, content_id text NOT NULL, parent_id text,
        UNIQUE(id,content_id),
        FOREIGN KEY(content_id) REFERENCES content_item(id) ON DELETE RESTRICT,
        FOREIGN KEY(parent_id,content_id)
          REFERENCES hierarchy_node(id,content_id) ON DELETE RESTRICT
      );
      CREATE FUNCTION reject_hierarchy_cycle() RETURNS trigger LANGUAGE plpgsql AS $$
      DECLARE has_cycle boolean;
      BEGIN
        IF NEW.parent_id IS NULL THEN RETURN NEW; END IF;
        WITH RECURSIVE ancestors(id,parent_id) AS (
          SELECT id,parent_id FROM hierarchy_node
          WHERE id=NEW.parent_id AND content_id=NEW.content_id
          UNION
          SELECT n.id,n.parent_id FROM hierarchy_node n
          JOIN ancestors a ON n.id=a.parent_id
          WHERE n.content_id=NEW.content_id
        )
        SELECT EXISTS(SELECT 1 FROM ancestors WHERE id=NEW.id) INTO has_cycle;
        IF has_cycle THEN RAISE EXCEPTION 'hierarchy cycle rejected'; END IF;
        RETURN NEW;
      END $$;
      CREATE TRIGGER hierarchy_cycle_guard
        BEFORE INSERT OR UPDATE OF parent_id ON hierarchy_node
        FOR EACH ROW EXECUTE FUNCTION reject_hierarchy_cycle();
      CREATE TABLE scientific_profile_slot(
        knowledge_entity_ref text PRIMARY KEY,
        node_family text NOT NULL CHECK(node_family IN ('K04','K08')),
        profile_kind text NOT NULL,
        profile_id text NOT NULL UNIQUE,
        CHECK((node_family='K04' AND profile_kind IN ('Claim','Hypothesis'))
           OR (node_family='K08' AND profile_kind IN ('Argument','Evidence')))
      );
      CREATE TABLE duplicate_candidate(
        id text PRIMARY KEY, entity_a_id text NOT NULL, entity_b_id text NOT NULL,
        CHECK(entity_a_id<>entity_b_id)
      );
      CREATE TABLE argument_record(id text PRIMARY KEY);
      CREATE TABLE argument_component(
        id text PRIMARY KEY, argument_id text NOT NULL,
        FOREIGN KEY(argument_id) REFERENCES argument_record(id) ON DELETE RESTRICT
      );
      CREATE TABLE evidence_record(id text PRIMARY KEY);
      CREATE TABLE evidence_component(
        id text PRIMARY KEY, evidence_id text NOT NULL,
        UNIQUE(id,evidence_id),
        FOREIGN KEY(evidence_id) REFERENCES evidence_record(id) ON DELETE RESTRICT
      );
      CREATE TABLE evidence_assessment(
        id text PRIMARY KEY, evidence_id text NOT NULL,
        scope_kind text NOT NULL CHECK(scope_kind IN ('whole','component')),
        component_id text,
        CHECK((scope_kind='whole' AND component_id IS NULL)
           OR (scope_kind='component' AND component_id IS NOT NULL)),
        FOREIGN KEY(evidence_id) REFERENCES evidence_record(id) ON DELETE RESTRICT,
        FOREIGN KEY(component_id,evidence_id)
          REFERENCES evidence_component(id,evidence_id) ON DELETE RESTRICT
      );
      CREATE TABLE lock_probe(id integer PRIMARY KEY, value integer NOT NULL);
    """)
    conn.execute("INSERT INTO content_item VALUES ('C1'),('C2'),('C3'),('C4'),('C5'),('C6'),('C7')")
    conn.execute("INSERT INTO content_revision VALUES ('R1','C1'),('R2','C2'),('R3','C5'),('R6','C5'),('R7','C4'),('R8','C7')")
    conn.execute("INSERT INTO media_asset VALUES ('A1')")
    conn.execute("INSERT INTO content_element VALUES ('E1','R1',NULL),('E2','R1','E1'),('E6','R3',NULL)")
    conn.execute("INSERT INTO hierarchy_node VALUES ('N1','C1',NULL),('N2','C1','N1'),('N3','C1','N2'),('N4','C3',NULL)")
    conn.execute("INSERT INTO content_entity_binding VALUES ('B1','C4')")
    conn.execute("INSERT INTO argument_record VALUES ('ARG1'),('ARG2'),('ARG3')")
    conn.execute("INSERT INTO evidence_record VALUES ('EV1'),('EV2'),('EV3')")
    conn.execute("INSERT INTO evidence_component VALUES ('EC3','EV3')")
    conn.execute("INSERT INTO evidence_component VALUES ('EC1','EV1'),('EC2','EV2')")
    conn.execute("INSERT INTO lock_probe VALUES (1,0)")

def run():
    with psycopg.connect(DSN, autocommit=True) as admin:
        reset(admin)
    with psycopg.connect(DSN) as conn:
        conn.execute("SET search_path TO "+SCHEMA)
        record("PG-01 same-revision parent accepted",lambda: conn.execute("INSERT INTO content_element VALUES ('E3','R1','E2')"))
        def cross_revision():
            with conn.transaction(): conn.execute("INSERT INTO content_element VALUES ('E4','R2','E1')")
        record("PG-02 cross-revision parent rejected",cross_revision,"reject")
        def missing_parent():
            with conn.transaction(): conn.execute("INSERT INTO content_element VALUES ('E5','R1','MISSING')")
        record("PG-03 missing parent rejected",missing_parent,"reject")
        def restrict_parent_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_element WHERE id='E1'")
        record("PG-04 referenced parent delete restricted",restrict_parent_delete,"reject")
        def cross_content_parent():
            with conn.transaction(): conn.execute("INSERT INTO hierarchy_node VALUES ('N4','C2','N1')")
        record("PG-05 cross-content parent rejected",cross_content_parent,"reject")
        def cycle():
            with conn.transaction(): conn.execute("UPDATE hierarchy_node SET parent_id='N3' WHERE id='N1'")
        record("PG-06 multi-level hierarchy cycle rejected",cycle,"reject")
        record("PG-07 valid reparent accepted",lambda: conn.execute("UPDATE hierarchy_node SET parent_id=NULL WHERE id='N3'"))
        record("PG-31 valid body revision accepted",lambda: conn.execute("INSERT INTO content_body VALUES ('R6','body')"))
        def missing_body_revision():
            with conn.transaction(): conn.execute("INSERT INTO content_body VALUES ('MISSING','body')")
        record("PG-32 missing body revision rejected",missing_body_revision,"reject")
        def restrict_body_revision_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_revision WHERE id='R6'")
        record("PG-33 referenced body revision delete restricted",restrict_body_revision_delete,"reject")
        record("PG-25 valid revision content accepted",lambda: conn.execute("INSERT INTO content_revision VALUES ('R4','C5')"))
        def missing_revision_content():
            with conn.transaction(): conn.execute("INSERT INTO content_revision VALUES ('R5','MISSING')")
        record("PG-26 missing revision content rejected",missing_revision_content,"reject")
        def restrict_revision_content_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_item WHERE id='C5'")
        record("PG-27 referenced revision content delete restricted",restrict_revision_content_delete,"reject")
        record("PG-28 valid revision element accepted",lambda: conn.execute("INSERT INTO content_element VALUES ('E7','R3',NULL)"))
        def missing_revision_element():
            with conn.transaction(): conn.execute("INSERT INTO content_element VALUES ('E8','MISSING',NULL)")
        record("PG-29 missing revision element rejected",missing_revision_element,"reject")
        def restrict_revision_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_revision WHERE id='R3'")
        record("PG-30 referenced revision delete restricted",restrict_revision_delete,"reject")
        record("PG-20 valid content binding accepted",lambda: conn.execute("INSERT INTO content_entity_binding VALUES ('B2','C4')"))
        def missing_binding_content():
            with conn.transaction(): conn.execute("INSERT INTO content_entity_binding VALUES ('B3','MISSING')")
        record("PG-21 missing content binding rejected",missing_binding_content,"reject")
        def restrict_binding_content_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_item WHERE id='C4'")
        record("PG-22 referenced binding content delete restricted",restrict_binding_content_delete,"reject")
        def missing_hierarchy_content():
            with conn.transaction(): conn.execute("INSERT INTO hierarchy_node VALUES ('N5','MISSING',NULL)")
        record("PG-23 missing hierarchy content rejected",missing_hierarchy_content,"reject")
        def restrict_hierarchy_content_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_item WHERE id='C3'")
        record("PG-24 referenced hierarchy content delete restricted",restrict_hierarchy_content_delete,"reject")
        record("PG-34 valid revision asset reference accepted",lambda: conn.execute("INSERT INTO content_asset_reference VALUES ('AR1','R7','A1')"))
        def missing_asset_revision():
            with conn.transaction(): conn.execute("INSERT INTO content_asset_reference VALUES ('AR2','MISSING','A1')")
        record("PG-35 missing revision asset reference rejected",missing_asset_revision,"reject")
        def restrict_asset_revision_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_revision WHERE id='R7'")
        record("PG-36 referenced asset revision delete restricted",restrict_asset_revision_delete,"reject")
        record("PG-37 valid media asset reference accepted",lambda: conn.execute("INSERT INTO content_asset_reference VALUES ('AR3','R7','A1')"))
        def missing_media_asset():
            with conn.transaction(): conn.execute("INSERT INTO content_asset_reference VALUES ('AR4','R7','MISSING')")
        record("PG-38 missing media asset rejected",missing_media_asset,"reject")
        def restrict_media_asset_delete():
            with conn.transaction(): conn.execute("DELETE FROM media_asset WHERE id='A1'")
        record("PG-39 referenced media asset delete restricted",restrict_media_asset_delete,"reject")
        record("PG-40 valid localization lineage content accepted",lambda: conn.execute("INSERT INTO localization_lineage VALUES ('LL1','C6')"))
        def missing_localization_content():
            with conn.transaction(): conn.execute("INSERT INTO localization_lineage VALUES ('LL2','MISSING')")
        record("PG-41 missing localization content rejected",missing_localization_content,"reject")
        def restrict_localization_content_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_item WHERE id='C6'")
        record("PG-42 referenced localization content delete restricted",restrict_localization_content_delete,"reject")
        record("PG-43 valid render projection revision accepted",lambda: conn.execute("INSERT INTO render_projection VALUES ('RP1','R8')"))
        def missing_projection_revision():
            with conn.transaction(): conn.execute("INSERT INTO render_projection VALUES ('RP2','MISSING')")
        record("PG-44 missing render projection revision rejected",missing_projection_revision,"reject")
        def restrict_projection_revision_delete():
            with conn.transaction(): conn.execute("DELETE FROM content_revision WHERE id='R8'")
        record("PG-45 referenced projection revision delete restricted",restrict_projection_revision_delete,"reject")
        record("PG-46 valid argument component accepted",lambda: conn.execute("INSERT INTO argument_component VALUES ('AC1','ARG1')"))
        def missing_argument_parent():
            with conn.transaction(): conn.execute("INSERT INTO argument_component VALUES ('AC2','MISSING')")
        record("PG-47 missing argument parent rejected",missing_argument_parent,"reject")
        def null_argument_parent():
            with conn.transaction(): conn.execute("INSERT INTO argument_component VALUES ('AC3',NULL)")
        record("PG-48 null argument parent rejected",null_argument_parent,"reject")
        record("PG-49 isolated argument delete fixture accepted",lambda: conn.execute("INSERT INTO argument_component VALUES ('AC4','ARG3')"))
        def restrict_argument_delete():
            with conn.transaction(): conn.execute("DELETE FROM argument_record WHERE id='ARG3'")
        record("PG-50 referenced argument delete restricted",restrict_argument_delete,"reject")
        record("PG-51 valid Evidence component accepted",lambda: conn.execute("INSERT INTO evidence_component VALUES ('EC4','EV3')"))
        def missing_evidence_parent():
            with conn.transaction(): conn.execute("INSERT INTO evidence_component VALUES ('EC5','MISSING')")
        record("PG-52 missing Evidence parent rejected",missing_evidence_parent,"reject")
        def null_evidence_parent():
            with conn.transaction(): conn.execute("INSERT INTO evidence_component VALUES ('EC6',NULL)")
        record("PG-53 null Evidence parent rejected",null_evidence_parent,"reject")
        def restrict_evidence_delete():
            with conn.transaction(): conn.execute("DELETE FROM evidence_record WHERE id='EV3'")
        record("PG-54 referenced Evidence delete restricted",restrict_evidence_delete,"reject")

        # Remaining simple local FKs: one isolated synthetic child/parent pair
        # per canonical FK ID so each negative/delete assertion is attributable
        # to exactly one constraint.
        remaining_fk_specs = [["001","external_identity","user_id","user_account",False],["002","credential_reference","user_id","user_account",False],["003","user_session","user_id","user_account",False],["004","role_permission","role_id","role",False],["005","role_permission","permission_id","permission",False],["006","policy_assignment","policy_id","access_policy",False],["007","entity_version","entity_id","knowledge_entity",False],["008","external_identifier","entity_id","knowledge_entity",False],["009","entity_alias","entity_id","knowledge_entity",False],["010","duplicate_candidate","entity_a_id","knowledge_entity",False],["011","duplicate_candidate","entity_b_id","knowledge_entity",False],["012","merge_operation","source_entity_id","knowledge_entity",False],["013","merge_operation","target_entity_id","knowledge_entity",False],["014","retire_operation","entity_id","knowledge_entity",False],["028","evidence_claim_association","evidence_id","evidence_record",False],["029","evidence_assessment","evidence_id","evidence_record",False],["031","source_locator","citation_id","citation",False],["032","relation_type","group_id","relation_group",False],["033","relation","relation_type_id","relation_type",False],["034","relation_version","relation_id","relation",False],["035","relation_version","type_id","relation_type",False],["036","relation_rationale","relation_version_id","relation_version",False],["037","relation_provenance","relation_version_id","relation_version",False],["038","submission_target_snapshot","submission_id","submission",False],["039","editorial_assignment","submission_id","submission",False],["040","review","assignment_id","editorial_assignment",False],["041","coi_declaration","submission_id","submission",False],["042","editorial_decision","submission_id","submission",False],["043","publication_notice","publication_event_id","publication_event",False],["044","appeal","decision_id","editorial_decision",False],["045","publication_schedule","submission_id","submission",False],["046","import_manifest","import_job_id","import_job",False],["047","quarantine_object","import_job_id","import_job",False],["048","staging_record","import_job_id","import_job",False],["049","validation_result","import_job_id","import_job",False],["050","validation_result","staging_record_id","staging_record",True],["051","data_quality_issue","import_job_id","import_job",False],["052","data_quality_issue","staging_record_id","staging_record",True],["053","import_preview","import_job_id","import_job",False],["054","import_approval","preview_id","import_preview",False],["055","reconciliation_result","import_job_id","import_job",False],["056","import_report","import_job_id","import_job",False],["057","learning_step","path_id","learning_path",False],["058","ai_tool_invocation","job_id","ai_job",False],["059","ai_suggestion","job_id","ai_job",False],["060","ai_review_outcome","suggestion_id","ai_suggestion",False]]
        for fk_id, child_table, child_column, parent_table, nullable in remaining_fk_specs:
            suffix = fk_id.lower()
            parent = "probe_" + suffix + "_parent"
            child = "probe_" + suffix + "_child"
            constraint = "fk_" + fk_id
            null_sql = "" if nullable else " NOT NULL"
            conn.execute(f"CREATE TABLE {parent}(id text PRIMARY KEY)")
            conn.execute(
                f"CREATE TABLE {child}(id text PRIMARY KEY, {child_column} text{null_sql}, "
                f"CONSTRAINT {constraint} FOREIGN KEY({child_column}) REFERENCES {parent}(id) ON DELETE RESTRICT)"
            )
            conn.execute(f"INSERT INTO {parent} VALUES ('P')")
            def attempt(sql, params, c=child):
                with conn.transaction():
                    conn.execute(sql, params)
            record(f"{constraint}-01 valid {child_table}.{child_column} accepted",
                   lambda c=child, col=child_column: attempt(f"INSERT INTO {c} VALUES (%s,%s)", ("V","P")))
            record(f"{constraint}-02 missing {parent_table} parent rejected",
                   lambda c=child, col=child_column: attempt(f"INSERT INTO {c} VALUES (%s,%s)", ("M","MISSING")), "reject")
            record(f"{constraint}-03 nullability verified",
                   lambda c=child, col=child_column: attempt(f"INSERT INTO {c} VALUES (%s,%s)", ("N",None)),
                   "accept" if nullable else "reject")
            record(f"{constraint}-04 referenced {parent_table} delete restricted",
                   lambda p=parent: attempt(f"DELETE FROM {p} WHERE id=%s", ("P",)), "reject")
        record("PG-08 valid K04 claim slot accepted",lambda: conn.execute("INSERT INTO scientific_profile_slot VALUES ('K1','K04','Claim','P1')"))
        def invalid_subtype():
            with conn.transaction(): conn.execute("INSERT INTO scientific_profile_slot VALUES ('K2','K04','Evidence','P2')")
        record("PG-09 invalid K04 Evidence pairing rejected",invalid_subtype,"reject")
        record("PG-10 valid K08 Argument pairing accepted",lambda: conn.execute("INSERT INTO scientific_profile_slot VALUES ('K3','K08','Argument','P3')"))
        def second_slot():
            with conn.transaction(): conn.execute("INSERT INTO scientific_profile_slot VALUES ('K1','K04','Hypothesis','P2')")
        record("PG-11 second profile slot for same entity rejected",second_slot,"reject")
        def self_pair():
            with conn.transaction(): conn.execute("INSERT INTO duplicate_candidate VALUES ('D1','K1','K1')")
        record("PG-12 duplicate candidate self-pair rejected",self_pair,"reject")
        record("PG-13 distinct duplicate candidate pair accepted",lambda: conn.execute("INSERT INTO duplicate_candidate VALUES ('D2','K1','K2')"))
        record("PG-15 same-Evidence component accepted",lambda: conn.execute("INSERT INTO evidence_assessment VALUES ('EA1','EV1','component','EC1')"))
        def cross_evidence_component():
            with conn.transaction(): conn.execute("INSERT INTO evidence_assessment VALUES ('EA2','EV2','component','EC1')")
        record("PG-16 cross-Evidence component rejected",cross_evidence_component,"reject")
        def missing_evidence_component():
            with conn.transaction(): conn.execute("INSERT INTO evidence_assessment VALUES ('EA3','EV1','component','MISSING')")
        record("PG-17 missing Evidence component rejected",missing_evidence_component,"reject")
        record("PG-18 whole-Evidence NULL component accepted",lambda: conn.execute("INSERT INTO evidence_assessment VALUES ('EA4','EV1','whole',NULL)"))
        def restrict_evidence_component_delete():
            with conn.transaction(): conn.execute("DELETE FROM evidence_component WHERE id='EC1'")
        record("PG-19 referenced Evidence component delete restricted",restrict_evidence_component_delete,"reject")
    with psycopg.connect(DSN) as c1, psycopg.connect(DSN) as c2:
        c1.execute("SET search_path TO "+SCHEMA)
        c2.execute("SET search_path TO "+SCHEMA)
        with c1.transaction():
            c1.execute("UPDATE lock_probe SET value=value+1 WHERE id=1")
            def second_writer():
                with c2.transaction():
                    c2.execute("SET LOCAL lock_timeout='250ms'")
                    c2.execute("UPDATE lock_probe SET value=value+1 WHERE id=1")
            record("PG-14 concurrent writer observes bounded row lock",second_writer,"reject")
    with psycopg.connect(DSN) as conn:
        conn.execute("SET search_path TO "+SCHEMA)
        value=conn.execute("SELECT value FROM lock_probe WHERE id=1").fetchone()[0]
        if value!=1: raise AssertionError("unexpected concurrent writer final value "+str(value))
        version=conn.execute("SHOW server_version").fetchone()[0]
    result={"run":"HLA-PKG04-POSTGRES-CANDIDATE-CONSTRAINT-009-FK001-FK060","scope":"disposable isolated PostgreSQL schema: selected existing checks plus 46 isolated per-FK probes; all 60 candidate local FKs behavior-tested","python":sys.version.split()[0],"psycopg":psycopg.__version__,"postgres_server_version":version,"assertions":len(checks),"passed":sum(x["status"]=="PASS" for x in checks),"failed":sum(x["status"]=="FAIL" for x in checks),"checks":checks,"concurrency_final_value":value,"limitations":["Not the complete HLA candidate schema or production DDL; the 46 new FK probes use isolated per-constraint parent/child tables, not complete owning-module tables.","No engine selected; this PostgreSQL artifact is paired with separate SQLite evidence, not a cross-engine recommendation.","No production migrations, ORM schema or provisioning."]}
    out=json.dumps(result,ensure_ascii=False,indent=2)
    Path(__file__).with_name("package04-postgres-candidate-run.json").write_text(out+"\n",encoding="utf-8")
    print(out)
    return 0 if result["failed"]==0 else 1
if __name__=="__main__": raise SystemExit(run())
