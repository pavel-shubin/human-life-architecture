#!/usr/bin/env python3
"""Deterministic synthetic property and migration-compatibility probe for ADR-005."""
from __future__ import annotations
import copy, hashlib, json, random, sys
from pathlib import Path
import serializer_harness as h
SEED, CASES, MIGRATION_CASES = 20261219, 128, 64
RNG = random.Random(SEED)
BASE = h.load(h.FIX / "F-02-imported-editorial-article.md")
CANDIDATES = {"A": (h.ea, h.da), "B": (h.eb, h.db), "C": (h.ec, h.dc)}
BLOCKS = ["# Заголовок {n}", "Обычный текст с **жирным** и *курсивом*.", "[ссылка](https://example.org/{n})", "> цитата {n}", "- первый пункт\n- второй пункт", "1. пункт\n   - вложенный {n}", "Текст с emoji 🧭 и 漢字 — {n}.", "Абзац с inline code {n}.", "FENCED TEXT BLOCK\nopaque-{n}", "Текст с &lt;script&gt; как сущностью."]
def digest(value):
 raw=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
 return hashlib.sha256(raw).hexdigest()
def value(depth=0):
 atoms=["строка-🧭","значение",0,1,True,False,None]
 if depth>=2: return RNG.choice(atoms)
 kind=RNG.randrange(4)
 if kind==0: return RNG.choice(atoms)
 if kind==1: return [value(depth+1) for _ in range(RNG.randrange(4))]
 if kind==2: return {f"k{i}":value(depth+1) for i in range(RNG.randrange(1,4))}
 return round(RNG.uniform(-1000,1000),4)
def model(i):
 m=copy.deepcopy(BASE)
 m["metadata"]={**m["metadata"],"title":f"Синтетический материал {i}","locale":RNG.choice(["ru","en","de","und"]),"tags":[f"tag-{RNG.randrange(20)}" for _ in range(RNG.randrange(4))],"property_probe":value(),"nested_probe":{"case":i,"value":value()}}
 m["body"]="\n\n".join(RNG.choice(BLOCKS).format(n=i) for _ in range(RNG.randrange(1,7)))
 m["ast"]=h.PARSER(m["body"])
 return m
def up1(v):
 if v.get("schema_version")!=1: raise ValueError("expected schema v1")
 return {"schema_version":2,"id":v["id"],"metadata":{"title":v["title"],"locale":"und"},"body":v["body"]}
def up2(v):
 if v.get("schema_version")!=2: raise ValueError("expected schema v2")
 return {"schema_version":3,"identity":{"stable_id":v["id"]},"metadata":copy.deepcopy(v["metadata"]),"content":{"format":"markdown","body":v["body"]}}
def down3(v):
 if v.get("schema_version")!=3 or v["content"]["format"]!="markdown": raise ValueError("unsupported v3")
 return {"schema_version":2,"id":v["identity"]["stable_id"],"metadata":copy.deepcopy(v["metadata"]),"body":v["content"]["body"]}
def down2(v):
 if v.get("schema_version")!=2 or v["metadata"].get("locale")!="und": raise ValueError("lossy downgrade")
 return {"schema_version":1,"id":v["id"],"title":v["metadata"]["title"],"body":v["body"]}
def main():
 assertions=0; candidate={k:{"round_trip":0,"determinism":0} for k in CANDIDATES}; corpus=[]
 for i in range(CASES):
  m=model(i); corpus.append(digest({"metadata":m["metadata"],"body":m["body"]})); expected=h.semantic(m)
  for name,(enc,dec) in CANDIDATES.items():
   raw=enc(m); assert dec(raw)==expected, f"{name} round-trip case {i}"
   candidate[name]["round_trip"]+=1; assertions+=1
   assert enc(m)==raw, f"{name} nondeterministic case {i}"
   candidate[name]["determinism"]+=1; assertions+=1
 migration_assertions=0
 for i in range(MIGRATION_CASES):
  v1={"schema_version":1,"id":f"synthetic-{i:04d}","title":f"Заголовок {i}","body":f"# Материал {i}\n\nСодержимое 🧭 {i}."}
  v3=up2(up1(v1)); restored=down2(down3(v3))
  assert restored==v1, f"migration rollback {i}"; migration_assertions+=1
  exported=json.dumps(v3,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
  assert json.loads(exported)==v3, f"import/export {i}"; migration_assertions+=1
  source=copy.deepcopy(v1); staged=up1(source); staged["metadata"]["title"]="uncommitted"; staged.clear()
  assert source==v1, f"staged rollback mutated source {i}"; migration_assertions+=1
 assertions+=migration_assertions
 rejection=0
 try: up1({"schema_version":99,"id":"x","title":"x","body":"x"}); raise AssertionError("unknown version accepted")
 except ValueError: rejection+=1
 try: down2({"schema_version":2,"id":"x","metadata":{"title":"x","locale":"ru"},"body":"x"}); raise AssertionError("lossy downgrade accepted")
 except ValueError: rejection+=1
 assertions+=rejection
 report={"run":"HLA-PKG01-PROPERTY-MIGRATION-002","scope":"synthetic deterministic property corpus for A/B/C plus illustrative reversible v1-v3 migration/import-export/rollback chain","seed":SEED,"python":sys.version.split()[0],"source_fixture":"F-02 only; F-01 excluded","generated_cases":CASES,"candidate_results":candidate,"migration_cases":MIGRATION_CASES,"migration_assertions":migration_assertions,"rejection_checks":rejection,"assertions":assertions,"passed":assertions,"failed":0,"corpus_sha256":digest(corpus),"limitations":["A/B/C remain unselected; no format recommendation.","The v1-v3 chain is an illustrative in-memory envelope, not a production migration engine or compatibility guarantee.","Rollback checks source snapshot isolation, not database transactions.","No F-01 or production/user content was used."]}
 target=Path(__file__).with_name("package01-property-migration-run.json")
 target.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps(report,ensure_ascii=False,indent=2)); print(f"RESULT: {assertions} PASS, 0 FAIL")
if __name__=="__main__": main()
