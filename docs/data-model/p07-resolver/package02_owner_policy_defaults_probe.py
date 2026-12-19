#!/usr/bin/env python3
"""Synthetic conformance oracle for the 11 Package 2 owner-policy defaults.

The product-owner approval authorizes these defaults only for synthetic tests.
This harness is deliberately not a production resolver, module-owner contract,
IAM implementation, or evidence that any production adapter exists.
"""
from pathlib import Path
import json

FIELDS = {
    "content.content_entity_binding.entity_ref": "stable Knowledge Core identity; revision pin only when explicitly revision-specific",
    "graph.relation.source_entity_ref/target_entity_ref": "unknown or unlisted relation_type × endpoint-kind pairs deny",
    "editorial.submission.target_kind/ref": "finite submission candidate set remains unchanged; owner-issued immutable snapshot required",
    "editorial.publication_event.target_kind/ref": "separate finite publication candidate set; current Published + visible + exact snapshot required",
    "learning.learning_step.target_kind/ref": "knowledge_entity or content_revision only; pin version; recheck current availability/visibility",
    "iam.access_grant.scope_kind/ref + iam.policy_assignment.scope_kind/ref": "global NULL, registered module code, or owner-resolved resource; unknown denies",
    "ai.ai_tool_invocation.result_ref": "opaque adapter-owned ref bound to tool identity, invocation identity, checksum",
    "public_view.public_route_alias.target_kind/ref": "content_revision, knowledge_entity, learning_path; canonical owner route; stale/non-public denies",
    "ingest.reconciliation_result.target_kind/ref": "only importer-supported finite kinds; bind import fingerprint and owner receipt",
    "admin.audit_event.subject_kind/ref": "exactly registered 50 aggregate roots; stable opaque ID; no table/column subjects",
    "admin.governance_request.target_kind/ref": "relation_type, relation_group, assessment_method, role, permission, ai_scenario; owner alone mutates",
}

def deny_unless(condition):
    return "ALLOW" if condition else "DENY"

def evaluate(field, p):
    if field == "content.content_entity_binding.entity_ref":
        return deny_unless(bool(p.get("stable_ref")) and p.get("owner") == "Knowledge Core"
            and p.get("lifecycle") == "active" and p.get("visible") is True
            and (not p.get("revision_specific") or bool(p.get("revision_ref"))))
    if field == "graph.relation.source_entity_ref/target_entity_ref":
        return deny_unless(p.get("pair") in set(p.get("relation_type_allowed_pairs", []))
            and bool(p.get("relation_type_owner_verified")))
    if field == "editorial.submission.target_kind/ref":
        return deny_unless(p.get("target_kind") in set(p.get("submission_allowlist", []))
            and bool(p.get("owner_snapshot_token")) and bool(p.get("owner_snapshot_checksum")))
    if field == "editorial.publication_event.target_kind/ref":
        if p.get("target_kind") == "learning_path" and p.get("direct_learning_publication") is True:
            candidate_ok = True
        else:
            candidate_ok = p.get("target_kind") in set(p.get("publication_allowlist", []))
        return deny_unless(candidate_ok and p.get("state") == "Published"
            and p.get("visible") is True and bool(p.get("snapshot_version")))
    if field == "learning.learning_step.target_kind/ref":
        return deny_unless(p.get("target_kind") in {"knowledge_entity", "content_revision"}
            and bool(p.get("pinned_version")) and p.get("currently_available") is True
            and p.get("visible") is True)
    if field == "iam.access_grant.scope_kind/ref + iam.policy_assignment.scope_kind/ref":
        kind, ref = p.get("scope_kind"), p.get("scope_ref")
        valid = ((kind == "global" and ref is None)
            or (kind == "module" and ref in set(p.get("registered_module_codes", [])))
            or (kind == "resource" and bool(ref) and p.get("owner_resolved") is True))
        return deny_unless(valid)
    if field == "ai.ai_tool_invocation.result_ref":
        opaque = bool(p.get("opaque_ref")) and not str(p.get("opaque_ref", "")).startswith(("http://", "https://", "/", "file:"))
        return deny_unless(opaque and bool(p.get("tool_identity"))
            and bool(p.get("invocation_identity")) and bool(p.get("checksum_verified")))
    if field == "public_view.public_route_alias.target_kind/ref":
        return deny_unless(p.get("target_kind") in {"content_revision", "knowledge_entity", "learning_path"}
            and p.get("canonical_owner_resolved") is True and p.get("public_eligible") is True
            and p.get("stale") is False and bool(p.get("redirect_history_recorded")))
    if field == "ingest.reconciliation_result.target_kind/ref":
        return deny_unless(p.get("target_kind") in set(p.get("importer_supported_kinds", []))
            and bool(p.get("import_fingerprint")) and bool(p.get("owner_operation_receipt")))
    if field == "admin.audit_event.subject_kind/ref":
        roots = set(p.get("registered_aggregate_kinds", []))
        return deny_unless(len(roots) == 50 and p.get("subject_kind") in roots
            and bool(p.get("stable_aggregate_id")) and p.get("subject_is_table_or_column") is not True)
    if field == "admin.governance_request.target_kind/ref":
        allowed = {"relation_type", "relation_group", "assessment_method", "role", "permission", "ai_scenario"}
        return deny_unless(p.get("target_kind") in allowed and p.get("owner_command_available") is True
            and p.get("admin_direct_mutation") is not True)
    raise KeyError(field)

def main():
    checks = []
    def check(field, name, payload, expected):
        actual = evaluate(field, payload)
        checks.append({"field": field, "case": name, "expected": expected, "actual": actual,
                       "status": "PASS" if actual == expected else "FAIL"})

    f = "content.content_entity_binding.entity_ref"
    base = {"stable_ref":"kc-001","owner":"Knowledge Core","lifecycle":"active","visible":True}
    check(f,"stable canonical identity resolves",base,"ALLOW")
    check(f,"revision-specific binding requires revision pin",{**base,"revision_specific":True},"DENY")
    check(f,"hidden target fails closed",{**base,"visible":False},"DENY")

    f = "graph.relation.source_entity_ref/target_entity_ref"
    check(f,"explicit owner-listed endpoint pair allowed",{"pair":"R1:K01>K02","relation_type_allowed_pairs":["R1:K01>K02"],"relation_type_owner_verified":True},"ALLOW")
    check(f,"unlisted endpoint pair denied",{"pair":"R1:K01>K09","relation_type_allowed_pairs":["R1:K01>K02"],"relation_type_owner_verified":True},"DENY")
    check(f,"unverified relation owner contract denied",{"pair":"R1:K01>K02","relation_type_allowed_pairs":["R1:K01>K02"],"relation_type_owner_verified":False},"DENY")

    f = "editorial.submission.target_kind/ref"
    sub = {"target_kind":"fixture_kind","submission_allowlist":["fixture_kind"],"owner_snapshot_token":"synthetic-token","owner_snapshot_checksum":"sha256:fixture"}
    check(f,"finite candidate with immutable owner snapshot",sub,"ALLOW")
    check(f,"missing owner snapshot denied",{**sub,"owner_snapshot_token":None},"DENY")
    check(f,"candidate outside unchanged allowlist denied",{**sub,"target_kind":"unlisted_kind"},"DENY")

    f = "editorial.publication_event.target_kind/ref"
    pub = {"target_kind":"learning_path","direct_learning_publication":True,"state":"Published","visible":True,"snapshot_version":"v1"}
    check(f,"published visible learning path exact snapshot",pub,"ALLOW")
    check(f,"non-published target denied",{**pub,"state":"Draft"},"DENY")
    check(f,"invisible target denied",{**pub,"visible":False},"DENY")

    f = "learning.learning_step.target_kind/ref"
    step = {"target_kind":"content_revision","pinned_version":"rev-7","currently_available":True,"visible":True}
    check(f,"pinned allowed target currently available",step,"ALLOW")
    check(f,"unsupported target kind denied",{**step,"target_kind":"publication_event"},"DENY")
    check(f,"target no longer available denied",{**step,"currently_available":False},"DENY")

    f = "iam.access_grant.scope_kind/ref + iam.policy_assignment.scope_kind/ref"
    check(f,"global scope requires NULL ref",{"scope_kind":"global","scope_ref":None},"ALLOW")
    check(f,"registered module scope accepted",{"scope_kind":"module","scope_ref":"fixture-module","registered_module_codes":["fixture-module"]},"ALLOW")
    check(f,"unknown module scope denied",{"scope_kind":"module","scope_ref":"unknown-module","registered_module_codes":["fixture-module"]},"DENY")
    check(f,"resource scope requires owner resolution",{"scope_kind":"resource","scope_ref":"resource-1","owner_resolved":False},"DENY")

    f = "ai.ai_tool_invocation.result_ref"
    ai = {"opaque_ref":"artifact:result-1","tool_identity":"tool@v1","invocation_identity":"invoke-1","checksum_verified":True}
    check(f,"opaque result with identity and checksum",ai,"ALLOW")
    check(f,"arbitrary URL denied",{**ai,"opaque_ref":"https://example.invalid/result"},"DENY")
    check(f,"checksum mismatch denied",{**ai,"checksum_verified":False},"DENY")

    f = "public_view.public_route_alias.target_kind/ref"
    route = {"target_kind":"learning_path","canonical_owner_resolved":True,"public_eligible":True,"stale":False,"redirect_history_recorded":True}
    check(f,"current public canonical route",route,"ALLOW")
    check(f,"stale route denied",{**route,"stale":True},"DENY")
    check(f,"unsupported route target denied",{**route,"target_kind":"relation"},"DENY")

    f = "ingest.reconciliation_result.target_kind/ref"
    ingest = {"target_kind":"fixture_kind","importer_supported_kinds":["fixture_kind"],"import_fingerprint":"sha256:input","owner_operation_receipt":"receipt-1"}
    check(f,"importer-supported kind bound to fingerprint and receipt",ingest,"ALLOW")
    check(f,"unsupported importer kind denied",{**ingest,"target_kind":"unsupported"},"DENY")
    check(f,"missing owner receipt denied",{**ingest,"owner_operation_receipt":None},"DENY")

    f = "admin.audit_event.subject_kind/ref"
    roots = [f"synthetic_aggregate_{i:02d}" for i in range(50)]
    audit = {"registered_aggregate_kinds":roots,"subject_kind":roots[0],"stable_aggregate_id":"agg-1","subject_is_table_or_column":False}
    check(f,"registered aggregate root with stable ID",audit,"ALLOW")
    check(f,"arbitrary table subject denied",{**audit,"subject_is_table_or_column":True},"DENY")
    check(f,"incomplete registry denied",{**audit,"registered_aggregate_kinds":roots[:49]},"DENY")

    f = "admin.governance_request.target_kind/ref"
    gov = {"target_kind":"relation_type","owner_command_available":True,"admin_direct_mutation":False}
    check(f,"delegated request routes to owner command",gov,"ALLOW")
    check(f,"admin direct taxonomy mutation denied",{**gov,"admin_direct_mutation":True},"DENY")
    check(f,"unlisted taxonomy target denied",{**gov,"target_kind":"unregistered_taxonomy"},"DENY")

    failures = [x for x in checks if x["status"] != "PASS"]
    result = {
        "run":"HLA-PKG02-OWNER-POLICY-DEFAULTS-001",
        "status":"PASS" if not failures else "FAIL",
        "authority":"Product-owner approval for synthetic conformance tests only (2026-12-19)",
        "field_count":len(FIELDS),"fields":FIELDS,
        "assertions":len(checks),"passed":len(checks)-len(failures),"failed":len(failures),
        "production_owner_adapters_verified":0,
        "module_owner_contracts_verified":0,
        "limitations":[
            "Synthetic policy oracle only; not a production resolver or live module integration.",
            "Fixture allowlists and aggregate roots are test data, not HLA production registries.",
            "No module-owner API, command/query shape, full IAM matrix, runtime authorization, or adapter is approved by this test.",
            "No P-07 gate is closed by this run."
        ],
        "checks":checks
    }
    out=Path(__file__).with_name("package02-owner-policy-defaults-run-001.json")
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:result[k] for k in ("run","status","field_count","assertions","passed","failed","production_owner_adapters_verified","module_owner_contracts_verified")},indent=2))
    return 0 if not failures else 1

if __name__ == "__main__":
    raise SystemExit(main())
