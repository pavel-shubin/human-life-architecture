#!/usr/bin/env python3
"""Field-specific synthetic owner-adapter probes for the 12 Package 2 rows
classified as resolver-evidence-only in P07_TYPED_REFERENCE_GAP_MATRIX.md.

This is not a production resolver, owner contract approval, or runtime IAM
integration. It executes only documented candidate boundaries and leaves the
11 rows requiring policy clarification blocked.
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
GAP_MATRIX = ROOT / "P07_TYPED_REFERENCE_GAP_MATRIX.md"
REGISTRY = ROOT / "PHYSICAL_TYPED_REFERENCE_REGISTRY.md"

POLICIES = {
    "science.scientific_profile_slot.knowledge_entity_ref": {"owner":"Knowledge Core","kind":"knowledge_entity","subtypes":{"K-04","K-08"},"mode":"current"},
    "science.claim_profile.knowledge_entity_ref": {"owner":"Knowledge Core","kind":"knowledge_entity","subtypes":{"K-04"},"mode":"stable"},
    "science.hypothesis_profile.knowledge_entity_ref": {"owner":"Knowledge Core","kind":"knowledge_entity","subtypes":{"K-04"},"mode":"stable"},
    "science.argument_record.knowledge_entity_ref": {"owner":"Knowledge Core","kind":"knowledge_entity","subtypes":{"K-08"},"mode":"stable"},
    "science.evidence_record.knowledge_entity_ref": {"owner":"Knowledge Core","kind":"knowledge_entity","subtypes":{"K-08"},"mode":"stable"},
    "science.argument_component.claim_profile_ref": {"owner":"Scientific Apparatus","kind":"claim_profile","subtypes":None,"mode":"exact"},
    "science.evidence_claim_association.claim_profile_ref": {"owner":"Scientific Apparatus","kind":"claim_profile","subtypes":None,"mode":"exact"},
    "science.citation.source_entity_ref": {"owner":"Knowledge Core","kind":"knowledge_entity","subtypes":{"K-07"},"mode":"stable"},
    "editorial.publication_schedule.target_revision_ref": {"owner":"Content Management","kind":"content_revision","subtypes":None,"mode":"frozen"},
    "learning.learning_progress.path_ref": {"owner":"Learning","kind":"learning_path","subtypes":None,"mode":"event"},
    "learning.learning_progress.step_ref": {"owner":"Learning","kind":"learning_step","subtypes":None,"mode":"path"},
    "ai.ai_job.scenario_ref": {"owner":"AI Assistance","kind":"ai_scenario","subtypes":None,"mode":"exact"},
}
OPTIONAL = {"science.argument_record.knowledge_entity_ref","science.evidence_record.knowledge_entity_ref"}

def resolver_only_fields():
    found=set()
    for line in GAP_MATRIX.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells=[x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells)==5 and cells[0].isdigit() and cells[4]=="Resolver evidence":
            found.add(cells[1].strip("`"))
    return found

def resolve(field, response, expected):
    p=POLICIES[field]
    if response is None:
        return "ABSENT" if field in OPTIONAL else "DENY"
    if response.get("ambiguous") is True:
        return "DENY"
    if response.get("adapter_status")!="OK" or response.get("found") is not True:
        return "DENY"
    if response.get("owner")!=p["owner"] or response.get("kind")!=p["kind"]:
        return "DENY"
    if not isinstance(response.get("ref"),str) or not response["ref"].strip():
        return "DENY"
    if p["subtypes"] is not None and response.get("subtype") not in p["subtypes"]:
        return "DENY"
    if response.get("lifecycle_eligible") is not True or response.get("visible") is not True or response.get("authorized") is not True:
        return "DENY"
    if p["mode"] in {"exact","frozen","event","path"} and response.get("version")!=expected.get("version"):
        return "DENY"
    if p["mode"]=="frozen" and response.get("checksum")!=expected.get("checksum"):
        return "DENY"
    if p["mode"]=="path" and response.get("path_version")!=expected.get("path_version"):
        return "DENY"
    # Preserve the submitted historical stable ID; never rewrite to canonical_ref.
    return "RESOLVED:"+response["ref"]

def valid_fixture(field):
    p=POLICIES[field]
    r={"adapter_status":"OK","found":True,"owner":p["owner"],"kind":p["kind"],
       "subtype":sorted(p["subtypes"])[0] if p["subtypes"] else None,
       "ref":"stable-ref-001","lifecycle_eligible":True,"visible":True,
       "authorized":True,"version":"v7","checksum":"sha256:fixture",
       "path_version":"path-v3","canonical_ref":"redirected-ref-999"}
    e={}
    if p["mode"] in {"exact","frozen","event","path"}: e["version"]="v7"
    if p["mode"]=="frozen": e["checksum"]="sha256:fixture"
    if p["mode"]=="path": e["path_version"]="path-v3"
    return r,e

def main():
    assert set(POLICIES)==resolver_only_fields(), "Probe policy set must exactly match Resolver evidence rows"
    registry=REGISTRY.read_text(encoding="utf-8")
    assert all(field in registry for field in POLICIES), "A probed field is absent from the canonical typed-reference registry"
    checks=[]
    def check(field,vector,observed,expected):
        checks.append({"field":field,"vector":vector,"observed":observed,"expected":expected,
                       "status":"PASS" if observed==expected else "FAIL"})
    for field in sorted(POLICIES):
        r,e=valid_fixture(field)
        check(field,"valid documented candidate resolves",resolve(field,r,e),"RESOLVED:stable-ref-001")
        check(field,"wrong target kind denies",resolve(field,{**r,"kind":"unregistered_kind"},e),"DENY")
        check(field,"wrong owner denies",resolve(field,{**r,"owner":"wrong owner"},e),"DENY")
        if POLICIES[field]["subtypes"] is not None:
            check(field,"wrong subtype denies",resolve(field,{**r,"subtype":"K-99"},e),"DENY")
        for label,delta in [
            ("ineligible lifecycle denies",{"lifecycle_eligible":False}),
            ("invisible target denies",{"visible":False}),
            ("unauthorized target denies",{"authorized":False}),
            ("missing target denies",{"found":False}),
            ("owner timeout denies",{"adapter_status":"TIMEOUT"}),
        ]:
            check(field,label,resolve(field,{**r,**delta},e),"DENY")
        check(field,"ambiguous owner result denies",resolve(field,{**r,"ambiguous":True},e),"DENY")
        if POLICIES[field]["mode"] in {"exact","frozen","event","path"}:
            check(field,"stale version denies",resolve(field,{**r,"version":"stale-v6"},e),"DENY")
        if POLICIES[field]["mode"]=="frozen":
            check(field,"frozen checksum mismatch denies",resolve(field,{**r,"checksum":"sha256:wrong"},e),"DENY")
        if POLICIES[field]["mode"]=="path":
            check(field,"step from another path version denies",resolve(field,{**r,"path_version":"path-v2"},e),"DENY")
        check(field,"historical stable ref is not rewritten",resolve(field,r,e),"RESOLVED:stable-ref-001")
        if field in OPTIONAL:
            check(field,"optional null reference remains absent",resolve(field,None,e),"ABSENT")
    failed=[x for x in checks if x["status"]!="PASS"]
    result={"run":"HLA-PKG02-RESOLVER-EVIDENCE-002","status":"PASS" if not failed else "FAIL",
      "environment":{"python":sys.version.split()[0],"runtime":"in-memory synthetic owner-adapter doubles"},
      "matrix_class":"Resolver evidence","field_count":len(POLICIES),"resolver_only_fields":sorted(POLICIES),
      "policy_clarification_fields_left_blocked":11,"assertions":len(checks),
      "passed":len(checks)-len(failed),"failed":len(failed),"production_owner_adapters_verified":0,
      "checks":checks,"limitations":[
       "Synthetic test doubles only; no production owner resolver or live module boundary.",
       "Candidate field policies were not promoted to owner-approved API contracts.",
       "The 11 matrix rows classified Both remain blocked pending exact owner-policy clarification.",
       "No complete IAM permission matrix, persistence, concurrency, cache-race or runtime authorization test.",
       "No P-07 gate is closed by this run."]}
    out=Path(__file__).with_name("package02-resolver-evidence-run-002.json")
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"summary":{k:result[k] for k in ["run","status","field_count","policy_clarification_fields_left_blocked","assertions","passed","failed","production_owner_adapters_verified"]},"failed_checks":[x for x in checks if x["status"]!="PASS"]},indent=2))
    return 0 if not failed else 1

if __name__=="__main__":
    raise SystemExit(main())
