#!/usr/bin/env python3
"""Package 6 technical privacy inventory completeness and gap extractor.

No legal basis, jurisdiction, retention period, erasure exception, or controller
role is inferred. Outputs are a counsel/owner preparation aid only.
"""
from pathlib import Path
import csv, json, hashlib, sys

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"P07_PRIVACY_DATA_INVENTORY.md"
raw=SOURCE.read_text(encoding="utf-8")
section=raw.split("## 2. Candidate data inventory",1)[1].split("\n## ",1)[0]
domains=[]
for line in section.splitlines():
    if not line.startswith("|") or line.startswith("|---") or "Data domain" in line:
        continue
    cells=[c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells)==4:
        domains.append({"domain_owner":cells[0],"candidate_records_fields":cells[1],"potential_data_classes":cells[2],"privacy_legal_questions":cells[3],
                        "disposition":"TECHNICAL_INVENTORY_ONLY","legal_basis":"NOT_DETERMINED","retention_schedule":"NOT_APPROVED","erasure_exceptions":"NOT_APPROVED"})
locations_section=raw.split("## 3. Cross-cutting processing locations to inventory",1)[1].split("\n## ",1)[0]
locations=[]
for line in locations_section.splitlines():
    s=line.strip()
    if s.startswith("- "):
        locations.append({"processing_location":s[2:],"accountable_owner":"NOT_ASSIGNED_IN_SOURCE","purpose":"REQUIRES_OWNER_CONFIRMATION",
                          "data_class":"INHERITS_SOURCE_CLASSIFICATION","access_boundary":"REQUIRES_MAPPING",
                          "lifecycle_and_deletion_path":"OPEN","retention":"DEFERRED_PENDING_LEGAL_REVIEW"})
assert len(domains)==12, f"expected 12 data domains, got {len(domains)}"
assert len(locations)==9, f"expected 9 processing locations, got {len(locations)}"
# Explicit 12 x 9 traceability matrix. The source inventory does not map
# individual data domains to individual processing locations, so every pair
# remains unassessed rather than asserting an unsupported data flow.
crosswalk=[]
for domain in domains:
    for location in locations:
        crosswalk.append({
            "data_domain_owner":domain["domain_owner"],
            "processing_location":location["processing_location"],
            "source_linkage_status":"UNASSESSED_NO_DOMAIN_TO_LOCATION_MAPPING_IN_SOURCE",
            "accountable_owner":"NOT_ASSIGNED_IN_SOURCE",
            "purpose":"REQUIRES_OWNER_CONFIRMATION",
            "access_boundary":"REQUIRES_MAPPING",
            "lifecycle_and_deletion_path":"OPEN",
            "retention":"DEFERRED_PENDING_LEGAL_REVIEW"
        })
assert len(crosswalk)==len(domains)*len(locations)==108
assert all(x["source_linkage_status"]=="UNASSESSED_NO_DOMAIN_TO_LOCATION_MAPPING_IN_SOURCE" for x in crosswalk)

result={
 "run":"HLA-PKG06-PRIVACY-INVENTORY-TRACE-001",
 "source":"P07_PRIVACY_DATA_INVENTORY.md",
 "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 "python":sys.version.split()[0],"data_domains":len(domains),"processing_locations":len(locations),
 "legal_decisions_made":0,"retention_periods_invented":0,
 "domains":domains,"locations":locations,"domain_location_crosswalk_rows":len(crosswalk),"domain_location_crosswalk":crosswalk,
 "safe_prepolicy_controls":[
  "External AI transmission disabled by default with allowlist/human approval.",
  "Minimize event/audit/transition payloads; exclude secrets and unrestricted personal data.",
  "Quarantine import material and deny access by default until inspection/validation.",
  "Preserve owner boundaries and current authorization/visibility checks.",
  "Do not introduce new personal-data fields or storage locations.",
  "Keep retention/erasure implementation disabled while policy is undefined."
 ],
 "disposition":"TECHNICAL_PREPARATION_ONLY; LDM-OPEN-011 remains Deferred/Open; qualified jurisdiction-specific legal review and explicit owner approval required."
}
out=Path(__file__).with_name("package06-privacy-inventory-trace.json")
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
with Path(__file__).with_name("PACKAGE-06-PROCESSING-LOCATION-REGISTER.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(locations[0].keys())); w.writeheader(); w.writerows(locations)
with Path(__file__).with_name("PACKAGE-06-DATA-DOMAIN-REGISTER.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(domains[0].keys())); w.writeheader(); w.writerows(domains)
with Path(__file__).with_name("PACKAGE-06-DOMAIN-LOCATION-CROSSWALK.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(crosswalk[0].keys())); w.writeheader(); w.writerows(crosswalk)
print(json.dumps({k:result[k] for k in ["run","data_domains","processing_locations","domain_location_crosswalk_rows","legal_decisions_made","retention_periods_invented","disposition"]},ensure_ascii=False,indent=2))
