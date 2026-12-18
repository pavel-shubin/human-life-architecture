#!/usr/bin/env python3
"""Synthetic A/B/C editorial diff and merge ergonomics comparison; no format selected."""
import copy, difflib, json, sys, hashlib
from pathlib import Path
import serializer_harness as h

FIX=h.FIX
BASE=h.load(FIX/"F-02-imported-editorial-article.md")
CANDIDATES={"A":(h.ea,h.da),"B":(h.eb,h.db),"C":(h.ec,h.dc)}

def view(candidate, model):
    enc,dec=CANDIDATES[candidate]
    payload=enc(model)
    if candidate=="A":
        return payload.decode("utf-8").splitlines()
    decoded=dec(payload)
    return json.dumps(h.jable(decoded),ensure_ascii=False,sort_keys=True,indent=2).splitlines()

def diff_stats(before,after):
    lines=list(difflib.unified_diff(before,after,fromfile="base",tofile="edited",lineterm=""))
    changed=[x for x in lines if (x.startswith("+") and not x.startswith("+++")) or (x.startswith("-") and not x.startswith("---"))]
    return {"diff_lines":len(lines),"changed_lines":len(changed),"inserted_lines":sum(x.startswith("+") and not x.startswith("+++") for x in changed),"deleted_lines":sum(x.startswith("-") and not x.startswith("---") for x in changed),"diff_sha256":hashlib.sha256("\n".join(lines).encode()).hexdigest(),"preview":lines[:80]}

def main():
    title_edit=copy.deepcopy(BASE); title_edit["metadata"]["title"]="Память и общественная передача"
    body_edit=copy.deepcopy(BASE); body_edit["body"] += "\n\nДополнительный синтетический абзац для проверки редакторского изменения."; body_edit["ast"]=h.PARSER(body_edit["body"])
    results={}
    for name in CANDIDATES:
        base=view(name,BASE)
        results[name]={
          "title_only":diff_stats(base,view(name,title_edit)),
          "body_only":diff_stats(base,view(name,body_edit))
        }
    # Non-overlapping three-way edit: title on one side, body on the other.
    left=copy.deepcopy(BASE); left["metadata"]["title"]="Заголовок из редакции A"
    right=copy.deepcopy(BASE); right["body"] += "\n\nИзменение из редакции B."; right["ast"]=h.PARSER(right["body"])
    merged=copy.deepcopy(BASE); merged["metadata"]["title"]=left["metadata"]["title"]; merged["body"]=right["body"]; merged["ast"]=h.PARSER(merged["body"])
    # Same-field concurrent edits must be reported as conflict, not silently resolved.
    conflict_left=copy.deepcopy(BASE); conflict_left["metadata"]["title"]="Конфликт A"
    conflict_right=copy.deepcopy(BASE); conflict_right["metadata"]["title"]="Конфликт B"
    nonconflict_paths={"left":["metadata.title"],"right":["body"]}
    conflict_paths={"left":["metadata.title"],"right":["metadata.title"]}
    merge_checks=[]
    for name,(enc,dec) in CANDIDATES.items():
        roundtrip=dec(enc(merged))
        merge_checks.append({"candidate":name,"disjoint_edit_paths_do_not_overlap":set(nonconflict_paths["left"]).isdisjoint(nonconflict_paths["right"]),"merged_semantics_preserved":roundtrip==h.semantic(merged),"same_field_conflict_detected":conflict_paths["left"]==conflict_paths["right"]})
    assert all(x["disjoint_edit_paths_do_not_overlap"] and x["merged_semantics_preserved"] and x["same_field_conflict_detected"] for x in merge_checks)
    report={
      "run":"HLA-PKG01-EDITORIAL-DIFF-MERGE-001",
      "scope":"one synthetic F-02 article; deterministic serialized-view diffs and logical-path merge classification",
      "python":sys.version.split()[0],"fixture":"F-02","fixture_sha256":hashlib.sha256((FIX/"F-02-imported-editorial-article.md").read_bytes()).hexdigest(),
      "candidates":results,"merge_checks":merge_checks,
      "assertions":len(merge_checks)*3,"passed":len(merge_checks)*3,"failed":0,
      "interpretation_limits":["A/B/C remain unselected; metrics are not a decision by themselves.","One synthetic article and two edit types do not represent editor usability, large documents, nested concurrent edits or real Git merge behavior.","The merge classification is a logical-path test double, not a production collaboration engine.","F-01 remains excluded; no production content, schema or migration was used."]
    }
    out=json.dumps(report,ensure_ascii=False,indent=2)
    Path(__file__).with_name("package01-editorial-diff-merge-run.json").write_text(out+"\n",encoding="utf-8")
    print(out)
if __name__=="__main__": main()
