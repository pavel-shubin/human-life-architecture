#!/usr/bin/env python3
"""Reconcile the 31 typed-reference registry rows to existing evidence.

This produces a field coverage matrix. It does not execute owner resolvers,
expand allowlists, or treat blocked fields as passing.
"""
from pathlib import Path
import json, re, hashlib, sys

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"PHYSICAL_TYPED_REFERENCE_REGISTRY.md"
text=SOURCE.read_text(encoding="utf-8")
section=text.split("## 2. Field-specific registry",1)[1].split("\n## ",1)[0]
rows=[]
for line in section.splitlines():
    if not line.startswith("|") or line.startswith("|---") or "Consumer field" in line:
        continue
    cells=[c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells)==5:
        rows.append(cells)
assert len(rows)==31, f"expected 31 registry rows, found {len(rows)}"

tested={
 "science.citation.target_kind/ref",
 "iam.access_grant.subject_kind/ref",
 "iam.access_grant.target_kind/ref",
 "ai.ai_suggestion.target_kind/ref",
 "search.search_document.source_kind/ref/version",
 "search.indexing_job.source_kind/ref/version",
 "public_view.public_page_projection.source_kind/ref/version",
 "admin.audit_event.actor_kind/ref",
}
matrix=[]
for field,kinds,owner,snapshot,status in rows:
    is_tested=field in tested
    matrix.append({
      "field":field,"candidate_target_kinds":kinds,"owner_resolver":owner,
      "snapshot_version":snapshot,"registry_status":status,
      "evidence_disposition":"TEST_DOUBLE_100_ASSERTIONS_SHARED_ACROSS_8_FIELDS" if is_tested else "BLOCKED_NO_FIELD_SPECIFIC_EXECUTABLE_OWNER_ADAPTER",
      "field_specific_runtime_verified":False,
      "required_next":"Implement/verify real owner adapter and authorization/lifecycle/visibility contract" if is_tested else "Name exact owner contract and adapter before executable test; do not infer"
    })
assert sum(x["evidence_disposition"].startswith("TEST_DOUBLE") for x in matrix)==8
assert len(matrix)-8==23
result={
 "run":"HLA-PKG02-TYPED-REFERENCE-COVERAGE-001",
 "source":"PHYSICAL_TYPED_REFERENCE_REGISTRY.md",
 "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 "python":sys.version.split()[0],"registry_rows":len(matrix),
 "existing_test_double_subset":8,"blocked_rows":23,
 "runtime_owner_adapters_verified":0,
 "assertions_claimed_by_this_reconciliation":0,
 "matrix":matrix,
 "disposition":"RECONCILIATION_ONLY; no gate closed; 8/31 historical test-double scope preserved; 23/31 remain blocked"
}
out=Path(__file__).with_name("package02-field-coverage.json")
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
md=["# Package 2 — typed-reference field coverage matrix","",
"**Run:** HLA-PKG02-TYPED-REFERENCE-COVERAGE-001  ",
"**Disposition:** reconciliation only; no gate closed.  ",
"**Coverage:** 31/31 registry rows; 8/31 existing test-double subset; 23/31 blocked; 0 production owner adapters verified.","",
"| Field | Candidate kinds | Owner resolver | Snapshot/version | Evidence disposition |","|---|---|---|---|---|"]
for x in matrix:
    md.append("| "+" | ".join(x[k].replace("|","/") for k in ["field","candidate_target_kinds","owner_resolver","snapshot_version","evidence_disposition"])+" |")
md += ["","## Interpretation","",
"Existing 100/100 synthetic assertions apply only to the eight field families already named in the accepted test-double report. They are not 100 assertions per field and are not production resolver evidence.",
"The remaining 23 registry rows are explicitly blocked from executable coverage. This matrix does not infer new target kinds, owner resolvers, module scopes, or permissions.",
"All 31 rows still require field-specific authorization, lifecycle, visibility, stale/ambiguous/timeout and historical-reference contract verification."]
Path(__file__).with_name("PACKAGE-02-FIELD-COVERAGE.md").write_text("\n".join(md)+"\n",encoding="utf-8")
print(json.dumps({k:result[k] for k in ["run","registry_rows","existing_test_double_subset","blocked_rows","runtime_owner_adapters_verified","disposition"]},indent=2))
