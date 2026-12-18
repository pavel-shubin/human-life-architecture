#!/usr/bin/env python3
"""Build an explicit owner-review matrix from the accepted candidate event inventory.

Every edge remains DEFER until an exact owner command/transition, purpose,
payload, mode, and failure contract are approved. This script never approves edges.
"""
from pathlib import Path
import csv, json, hashlib, sys

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"PHYSICAL_EVENT_CONTRACTS.md"
raw=SOURCE.read_text(encoding="utf-8")
section=raw.split("## 3. Candidate producer/consumer inventory",1)[1].split("\n## ",1)[0]
events=[]
for line in section.splitlines():
    if not line.startswith("|") or line.startswith("|---") or "Producer module" in line:
        continue
    cells=[c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells)==5:
        producer,event,aggregate,consumers,notes=cells
        # The inventory uses comma-separated candidate consumers; preserve each
        # label exactly as written after trimming whitespace.
        for consumer in [x.strip() for x in consumers.split(",") if x.strip()]:
            events.append({
              "producer_module":producer,"candidate_event":event,
              "aggregate_atomic_write":aggregate,"candidate_consumer":consumer,
              "purpose_notes":notes,"owner_command_transition":"",
              "payload_schema_version":"","delivery_mode":"",
              "decision":"DEFER_OWNER_REVIEW","decision_evidence":"",
              "failure_recovery_contract":""
            })
assert len({x["candidate_event"] for x in events})==31, f"expected 31 event families; got {len({x['candidate_event'] for x in events})}"
result={
 "run":"HLA-PKG03-CANDIDATE-EDGE-MATRIX-001",
 "source":"PHYSICAL_EVENT_CONTRACTS.md §3",
 "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 "python":sys.version.split()[0],
 "candidate_event_families":len({x["candidate_event"] for x in events}),
 "parsed_candidate_consumer_rows":len(events),
 "source_inventory_claimed_assignments":141,
 "decision_state":"ALL_DEFER_OWNER_REVIEW",
 "approved_event_families":0,"approved_edges":0,
 "edges":events,
 "limitations":["Consumer labels are preserved from the candidate inventory; they are not verified module contracts or approved subscriptions.","No event schemas, commands, transitions, transport, retries, retention, or runtime behavior are inferred."]
}
out=Path(__file__).with_name("package03-edge-matrix.json")
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
with (Path(__file__).with_name("PACKAGE-03-OWNER-DECISION-MATRIX.csv")).open("w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=list(events[0].keys()))
    writer.writeheader(); writer.writerows(events)
print(json.dumps({k:result[k] for k in ["run","candidate_event_families","parsed_candidate_consumer_rows","source_inventory_claimed_assignments","approved_event_families","approved_edges","decision_state"]},ensure_ascii=False,indent=2))
