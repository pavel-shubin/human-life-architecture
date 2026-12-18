#!/usr/bin/env python3
"""P-07 Package 3 static guard: candidate event inventory remains internally aligned and unapproved."""
from __future__ import annotations
import json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT
ARCH=ROOT.parent/"architecture"
EVENTS=DATA/"PHYSICAL_EVENT_CONTRACTS.md"
BATCH=DATA/"P07_EVENT_OWNER_DECISION_BATCH.md"
LIFECYCLE=DATA/"PHYSICAL_LIFECYCLE_STATE_MACHINES.md"
MODULES=ARCH/"MODULE_CONTRACTS.md"
def table_after(text, heading, stop_heading=None):
 lines=text.splitlines()
 start=next(i for i,x in enumerate(lines) if heading in x)+1
 end=next((i for i in range(start,len(lines)) if stop_heading and stop_heading in lines[i]),len(lines))
 table=[]
 for line in lines[start:end]:
  if line.lstrip().startswith("|") and not re.match(r"^\s*\|[\s|:-]+\|\s*$",line):
   table.append([x.strip() for x in line.strip().strip("|").split("|")])
  elif table and line.startswith("## "): break
 if not table: raise AssertionError(f"table not found after {heading}")
 return table[1:]
def main():
 event_rows=table_after(EVENTS.read_text(encoding="utf-8"),"## 3. Candidate producer/consumer inventory","## 4.")
 batch_rows=table_after(BATCH.read_text(encoding="utf-8"),"## 2. Candidate event inventory","## 3.")
 lifecycle_rows=table_after(LIFECYCLE.read_text(encoding="utf-8"),"## 20.1","## 20.2")
 module_text=MODULES.read_text(encoding="utf-8")
 modules={x[4:].strip() for x in module_text.splitlines() if x.startswith("### ")}
 aliases={"Scientific Apparatus":"Epistemic & Scientific Apparatus"}
 checks=[]
 def check(name,condition,detail):
  checks.append({"check":name,"status":"PASS" if condition else "FAIL","detail":detail})
  assert condition,f"{name}: {detail}"
 check("event-family-count",len(event_rows)==31,f"found {len(event_rows)} source event rows; expected 31")
 check("decision-batch-count",len(batch_rows)==31,f"found {len(batch_rows)} decision rows; expected 31")
 source_events=[]
 for row in event_rows:
  if len(row)!=5: raise AssertionError(f"unexpected source event row shape: {row}")
  producer,event,aggregate,consumers,purpose=row
  source_events.append((producer,event,aggregate,consumers))
 batch_events=[]; dispositions=[]
 for row in batch_rows:
  if len(row)!=6: raise AssertionError(f"unexpected decision row shape: {row}")
  _,event,producer,aggregate,consumers,disposition=row
  batch_events.append((producer,event.replace(chr(96),""),aggregate,consumers))
  dispositions.append(disposition)
 normalized_source=[(p,e.replace(chr(96),""),a,c) for p,e,a,c in source_events]
 check("source-to-decision-row-alignment",normalized_source==batch_events,"producer, event code, aggregate candidate and consumer text match row-by-row")
 consumer_assignments=sum(len(c.split(",")) for _,_,_,c in source_events)
 check("candidate-consumer-count",consumer_assignments==141,f"counted {consumer_assignments}; expected 141")
 check("all-edges-unapproved",all(x=="Candidate only; owner mapping required" for x in dispositions),"all assignments remain candidate-only; no owner approval inferred")
 producer_names={p for p,_,_,_ in source_events}
 normalized_producers={aliases.get(x,x) for x in producer_names}
 check("producer-owner-modules",normalized_producers.issubset(modules),f"producer modules mapped: {len(normalized_producers & modules)}/{len(normalized_producers)}; unmatched: {sorted(normalized_producers-modules)}")
 transitions=[]
 for row in lifecycle_rows:
  if len(row)==10 and row[1].startswith(chr(96)): transitions.append(row)
 check("lifecycle-transition-count",len(transitions)==306,f"found {len(transitions)} normalized transition rows; expected 306")
 applicability=[row[9] for row in transitions]
 check("no-unapproved-event-applicability",len(applicability)==306 and all(x=="NotApplicable*" for x in applicability),f"{sum(x=='NotApplicable*' for x in applicability)}/306 remain NotApplicable* pending exact edge approval")
 report={"run":"HLA-PKG03-EVENT-INVENTORY-GUARD-001","python":sys.version.split()[0],"source_versions":{"PHYSICAL_EVENT_CONTRACTS":"1.1.6","P07_EVENT_OWNER_DECISION_BATCH":"0.1.2","PHYSICAL_LIFECYCLE_STATE_MACHINES":"0.10.8","MODULE_CONTRACTS":"1.0.6"},"event_families":len(event_rows),"candidate_consumer_assignments":consumer_assignments,"lifecycle_transition_rows":len(transitions),"approved_edges":0,"assertions":len(checks),"passed":sum(x["status"]=="PASS" for x in checks),"failed":sum(x["status"]=="FAIL" for x in checks),"checks":checks,"limitations":["Static document consistency only; no event schema, producer/consumer edge, transport, outbox/inbox placement or runtime behavior is approved.","Owner command/transition identity and event applicability remain unresolved; EVT-OPEN-001..008 remain Open.","Package 2 authorization and Package 6 privacy/retention dependencies remain in force."]}
 out=DATA/"p07-event-inventory-guard-run.json"
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps(report,ensure_ascii=False,indent=2))
 print(f"RESULT: {report['passed']} PASS, {report['failed']} FAIL")
if __name__=="__main__": main()
