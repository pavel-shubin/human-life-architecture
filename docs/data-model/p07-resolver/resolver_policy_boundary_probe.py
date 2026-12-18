#!/usr/bin/env python3
"""Additional resolver evidence limited to finite policies already explicit in the registry."""
import contextlib, io, json, runpy, sys
from pathlib import Path
p=Path(__file__).with_name("typed_resolver_testdouble_probe.py")
with contextlib.redirect_stdout(io.StringIO()):
 m=runpy.run_path(str(p))
policies=m["POLICIES"]; resolve=m["resolve"]
checks=[]
def check(name,ok): checks.append({"check":name,"status":"PASS" if ok else "FAIL"})
# Confirm no new field or kind is silently admitted.
check("policy field inventory remains exactly eight",len(policies)==8)
for field,(kinds,version_required) in policies.items():
 kind=sorted(kinds)[0]
 good={"found":True,"owner_resolved":True,"kind":kind,"lifecycle_eligible":True,"visible":True,"authorized":True,"version":"v2","expected_version":"v2"}
 check(field+" rejects wrong-owner result",resolve(field,kind,"id", "owner",{**good,"owner_resolved":False})=="DENY")
 check(field+" rejects unknown lifecycle",resolve(field,kind,"id","owner",{**good,"lifecycle_eligible":None})=="DENY")
 check(field+" rejects authorization uncertainty",resolve(field,kind,"id","owner",{**good,"authorized":None})=="DENY")
 check(field+" rejects malformed adapter response",resolve(field,kind,"id","owner",{"found":True})=="DENY")
 if version_required:
  check(field+" rejects missing expected snapshot",resolve(field,kind,"id","owner",{**good,"expected_version":None})=="DENY")
# Cross-field isolation: globally registered kinds are not automatically accepted by another field.
for field,(kinds,_) in policies.items():
 for other,(other_kinds,_) in policies.items():
  if field!=other and not other_kinds.issubset(kinds):
   disallowed=sorted(other_kinds-kinds)[0]
   check(field+" denies kind admitted only under "+other,resolve(field,disallowed,"id","owner",{"found":True,"owner_resolved":True,"kind":disallowed,"lifecycle_eligible":True,"visible":True,"authorized":True,"version":"v2","expected_version":"v2"})=="DENY")
result={"run":"P07-TYPED-RESOLVER-POLICY-BOUNDARY-002","status":"PASS" if all(x["status"]=="PASS" for x in checks) else "FAIL",
 "policy_fields":len(policies),"new_fields_added":0,"assertions":len(checks),
 "passed":sum(x["status"]=="PASS" for x in checks),"failed":sum(x["status"]=="FAIL" for x in checks),
 "checks":checks,"python":sys.version.split()[0],
 "limitations":["No new field policy was inferred; coverage remains 8/31 fields.","Generic in-memory owner adapters only; no production owner resolver, persistence, cross-module boundary or concurrency test.","23 fields remain blocked pending exact owner-approved field policies/resolver details."]}
out=json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)
(Path(__file__).with_name("resolver-policy-boundary-run-002.json")).write_text(out+"\n",encoding="utf-8")
print(out)
raise SystemExit(0 if result["failed"]==0 else 1)
