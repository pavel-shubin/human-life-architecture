#!/usr/bin/env python3
"""Package 5 exhaustive ACL predicate matrix over accepted finite source kinds.

This validates the existing public/protected correctness oracle only. It does
not define roles, scopes, workload targets, search ranking, or performance SLOs.
"""
import itertools, json, sys, hashlib
from pathlib import Path
from synthetic_workload_generator import public_eligible, protected_eligible, ALLOWED_PUBLIC_SOURCES

sources=sorted(ALLOWED_PUBLIC_SOURCES)+["admin.audit_event","unknown",None]
states=["Published","Draft","Retracted","Unknown",None]
visibility=["Public","Private","Restricted","Unknown",None]
current=[True,False,None,"unknown"]
checks=[]
allowed=0
for source,state,vis,is_current in itertools.product(sources,states,visibility,current):
    record={"source_kind":source,"publication_state":state,"visibility":vis,"is_current":is_current}
    expected=(source in ALLOWED_PUBLIC_SOURCES and state=="Published" and vis=="Public" and is_current is True)
    observed=public_eligible(record)
    checks.append({"kind":"public_cartesian","source_kind":source,"publication_state":state,"visibility":vis,"is_current":is_current,"expected":expected,"observed":observed,"status":"PASS" if expected==observed else "FAIL"})
    if expected: allowed+=1
# Protected operations: owner allow AND current source are both mandatory.
for owner,current_value in itertools.product([True,False,None,"unknown"],[True,False,None,"unknown"]):
    expected=(owner is True and current_value is True)
    observed=protected_eligible({"is_current":current_value},owner)
    checks.append({"kind":"protected_owner_boundary","owner_authorized":owner,"is_current":current_value,"expected":expected,"observed":observed,"status":"PASS" if expected==observed else "FAIL"})
# Immediate revocation/staleness sequence: cached positive must not override current owner deny.
sequence=[
 {"name":"initial explicit allow","record":{"is_current":True},"owner":True,"expected":True},
 {"name":"owner revokes grant","record":{"is_current":True},"owner":False,"expected":False},
 {"name":"grant remains revoked despite current source","record":{"is_current":True},"owner":False,"expected":False},
 {"name":"source becomes stale","record":{"is_current":False},"owner":True,"expected":False},
 {"name":"unknown owner result","record":{"is_current":True},"owner":"unknown","expected":False},
]
for item in sequence:
    observed=protected_eligible(item["record"],item["owner"])
    checks.append({"kind":"revocation_sequence","name":item["name"],"expected":item["expected"],"observed":observed,"status":"PASS" if observed==item["expected"] else "FAIL"})
failed=[x for x in checks if x["status"]!="PASS"]
result={
 "run":"HLA-PKG05-ACL-CARTESIAN-001",
 "scope":"synthetic correctness matrix; no database/search engine, roles, capability matrix, benchmark, or SLO",
 "python":sys.version.split()[0],
 "public_dimensions":{"source_kinds":len(sources),"publication_states":len(states),"visibility_states":len(visibility),"current_values":len(current)},
 "public_cartesian_cases":len(sources)*len(states)*len(visibility)*len(current),
 "public_expected_allow_cases":allowed,
 "protected_boundary_cases":16,"revocation_sequence_cases":len(sequence),
 "assertions":len(checks),"passed":len(checks)-len(failed),"failed":len(failed),
 "checks":checks,
 "case_matrix_sha256":hashlib.sha256(json.dumps(checks,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
 "limitations":["The protected oracle consumes an explicit owner-boundary boolean; it does not model IAM roles/capabilities or module resolvers.",
 "The corpus is synthetic and deliberately not representative; no query plans, throughput, latency, or p50/p95/p99 are measured.",
 "ADR-011 remains Open; no engine or workload baseline is selected."]
}
out=Path(__file__).with_name("package05-acl-cartesian-run.json")
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:result[k] for k in ["run","public_cartesian_cases","public_expected_allow_cases","protected_boundary_cases","revocation_sequence_cases","assertions","passed","failed","limitations"]},ensure_ascii=False,indent=2))
raise SystemExit(1 if failed else 0)
