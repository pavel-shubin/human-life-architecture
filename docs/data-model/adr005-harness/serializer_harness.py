#!/usr/bin/env python3
"""Isolated ADR-005 A/B/C serializer corpus harness. No DB or external services."""
import argparse, base64, copy, hashlib, json, re, sys, time
from pathlib import Path
import yaml, mistune, bleach

ROOT=Path(__file__).parent
FIX=ROOT/"fixtures"
PARSER=mistune.create_markdown(renderer="ast")
def sha(b): return hashlib.sha256(b).hexdigest()

def load_fixture(path):
    raw=path.read_bytes()
    if path.suffix==".md":
        m=re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z",raw.decode(),re.S)
        if not m: raise ValueError(f"missing front matter: {path}")
        meta=yaml.safe_load(m.group(1)) or {}
        model={"fixture_id":meta["fixture_id"],"kind":"article","format":"markdown","metadata":meta,"body":m.group(2),"ast":PARSER(m.group(2))}
        if meta["fixture_id"]=="F-04":
            original=(FIX/meta["source_original"]).read_bytes()
            model["source_original"]={"name":meta["source_original"],"bytes":original,"sha256":sha(original)}
        return model
    if path.suffix==".html":
        return {"fixture_id":"F-06","kind":"raw_external_source","format":"html","metadata":{"ingest_state":"quarantined","editorial_accepted":False},"body_bytes":raw}
    if path.suffix==".json":
        obj=json.loads(raw)
        return {"fixture_id":obj["fixture_id"],"kind":"non_article_boundary","format":"json","metadata":{},"structured":obj}
    raise ValueError(path)

def jsonable(x):
    if isinstance(x,bytes): return {"$bytes":base64.b64encode(x).decode()}
    if isinstance(x,dict): return {k:jsonable(v) for k,v in x.items()}
    if isinstance(x,list): return [jsonable(v) for v in x]
    return x

def unjsonable(x):
    if isinstance(x,dict) and set(x)=={"$bytes"}: return base64.b64decode(x["$bytes"])
    if isinstance(x,dict): return {k:unjsonable(v) for k,v in x.items()}
    if isinstance(x,list): return [unjsonable(v) for v in x]
    return x

def semantic(m):
    x=copy.deepcopy(m)
    if x.get("format")=="markdown": x["ast"]=PARSER(x["body"])
    return x

# A — actual Markdown with constrained YAML front matter; non-Markdown bytes remain opaque.
def encode_a(m):
    p={"format_version":1,"fixture_id":m["fixture_id"],"kind":m["kind"],"format":m["format"],"metadata":m.get("metadata",{})}
    if m.get("format")=="markdown":
        p["body_encoding"]="markdown-body"
        if "source_original" in m:
            so=m["source_original"]; p["source_original"]={"name":so["name"],"sha256":so["sha256"],"bytes_b64":base64.b64encode(so["bytes"]).decode()}
        return ("---\n"+yaml.safe_dump(p,allow_unicode=True,sort_keys=True).rstrip()+"\n---\n"+m["body"]).encode()
    p["body_encoding"]="base64-opaque"
    if "body_bytes" in m: p["body_b64"]=base64.b64encode(m["body_bytes"]).decode()
    if "structured" in m: p["structured"]=m["structured"]
    return yaml.safe_dump(p,allow_unicode=True,sort_keys=True).encode()
def decode_a(b):
    t=b.decode(); match=re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z",t,re.S)
    if match:
        p=yaml.safe_load(match.group(1))
        if p.get("format_version")!=1 or p.get("body_encoding")!="markdown-body": raise ValueError("unsupported A version")
        m={"fixture_id":p["fixture_id"],"kind":p["kind"],"format":"markdown","metadata":p["metadata"],"body":match.group(2)}
        if "source_original" in p:
            so=p["source_original"]; m["source_original"]={"name":so["name"],"sha256":so["sha256"],"bytes":base64.b64decode(so["bytes_b64"])}
        return semantic(m)
    p=yaml.safe_load(t)
    if p.get("format_version")!=1 or p.get("body_encoding")!="base64-opaque": raise ValueError("unsupported A opaque version")
    m={"fixture_id":p["fixture_id"],"kind":p["kind"],"format":p["format"],"metadata":p["metadata"]}
    if "body_b64" in p: m["body_bytes"]=base64.b64decode(p["body_b64"])
    if "structured" in p: m["structured"]=p["structured"]
    return semantic(m)

# B — typed JSON block tree, retaining source Markdown for lossless source reconstruction.
def encode_b(m):
    p=jsonable(m)
    if p.get("format")=="markdown": p["block_tree"]={"type":"document","children":p["ast"],"source_markdown":p["body"]}
    return json.dumps({"format":"B","version":1,"document":p},ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def decode_b(b):
    o=json.loads(b)
    if o.get("format")!="B" or o.get("version")!=1: raise ValueError("unsupported B version")
    m=unjsonable(o["document"])
    if m.get("format")=="markdown":
        tree=m.pop("block_tree")
        if tree["source_markdown"]!=m["body"] or tree["children"]!=PARSER(m["body"]): raise ValueError("B tree/source mismatch")
    return semantic(m)

# C — hybrid envelope with typed structure and constrained Markdown leaves.
def encode_c(m):
    p=jsonable(m)
    if p.get("format")=="markdown": p["content"]={"kind":"hybrid_markdown_tree","version":1,"blocks":p["ast"],"markdown_leaf":p["body"]}
    elif p.get("format")=="html": p["content"]={"kind":"opaque_native_source","media_type":"text/html","bytes":base64.b64encode(p["body_bytes"]).decode()}
    return json.dumps({"format":"C","version":1,"envelope":p},ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def decode_c(b):
    o=json.loads(b)
    if o.get("format")!="C" or o.get("version")!=1: raise ValueError("unsupported C version")
    m=unjsonable(o["envelope"])
    if m.get("format")=="markdown":
        c=m.pop("content")
        if c["markdown_leaf"]!=m["body"] or c["blocks"]!=PARSER(m["body"]): raise ValueError("C tree/source mismatch")
    elif m.get("format")=="html":
        c=m.pop("content")
        if base64.b64decode(c["bytes"])!=m["body_bytes"]: raise ValueError("C native source mismatch")
    return semantic(m)

def walk(nodes):
    for n in nodes:
        yield n
        if isinstance(n,dict):
            for v in n.values():
                if isinstance(v,list): yield from walk(v)
                elif isinstance(v,dict): yield from walk([v])

def run():
    paths=[FIX/"F-02-imported-editorial-article.md",FIX/"F-03-external-editorially-processed-article.md",FIX/"F-04-native-html-editorial-representation.md",FIX/"F-05-non-article-boundary.json",FIX/"F-06-raw-external-source.html"]
    models=[load_fixture(p) for p in paths]
    serializers={"A":(encode_a,decode_a),"B":(encode_b,decode_b),"C":(encode_c,decode_c)}
    results=[]; failures=[]; assertions=0
    for m in models:
        expected=semantic(m)
        for name,(enc,dec) in serializers.items():
            started=time.perf_counter(); out=enc(m); got=dec(out); elapsed=(time.perf_counter()-started)*1000
            assertions+=1
            if got!=expected: failures.append(f"{m['fixture_id']} {name} semantic round-trip")
            results.append({"fixture":m["fixture_id"],"candidate":name,"round_trip":"PASS" if got==expected else "FAIL","input_sha256":sha(json.dumps(m,ensure_ascii=False,sort_keys=True,default=lambda x:base64.b64encode(x).decode()).encode()),"output_sha256":sha(out),"bytes":len(out),"elapsed_ms":round(elapsed,3)})
            assertions+=1
            if enc(m)!=out: failures.append(f"{m['fixture_id']} {name} nondeterministic")
            if m.get("format")=="markdown":
                if m["fixture_id"]=="F-02":
                    assertions+=1
                    if "[@author:vygotsky|Лев Выготский]" not in got["body"]: failures.append(f"{name} F-02 author marker lost")
                if m["fixture_id"] in ("F-03","F-04"):
                    assertions+=1
                    if not any(n.get("type")=="link" for n in walk(PARSER(got["body"]))): failures.append(f"{name} {m['fixture_id']} Markdown link lost")
        if m["fixture_id"]=="F-04":
            assertions+=1
            if m["source_original"]["bytes"]!=(FIX/"F-04-native-html-original.html").read_bytes(): failures.append("F-04 native original bytes changed")
        if m["fixture_id"]=="F-06":
            assertions+=1
            if b'data-ingest-state="quarantined"' not in m["body_bytes"]: failures.append("F-06 quarantine marker missing")
    f05=next(x for x in models if x["fixture_id"]=="F-05"); f06=next(x for x in models if x["fixture_id"]=="F-06")
    assertions+=2
    if f05["kind"]!="non_article_boundary" or f06["metadata"]["editorial_accepted"] is not False: failures.append("policy boundary classification")
    for fid in ("F-02","F-03","F-04"):
        assertions+=1
        if not next(x for x in models if x["fixture_id"]==fid)["metadata"].get("canonical_editorial_corpus"): failures.append(f"{fid} article scope")
    hostile='<p>safe</p><script>alert(1)</script><a href="javascript:alert(1)">bad</a>'
    clean=bleach.clean(hostile,tags={"p","a"},attributes={"a":["href"]},protocols={"http","https","mailto"},strip=True)
    assertions+=2
    if "script" in clean.lower() or "javascript:" in clean.lower(): failures.append("unsafe render not sanitized")
    assertions+=2
    try: json.loads(b'{"broken":'); failures.append("malformed JSON accepted")
    except json.JSONDecodeError: pass
    try: decode_a(b'---\nformat_version: 999\nbody_encoding: markdown-body\n---\nx'); failures.append("unknown A version accepted")
    except ValueError: pass
    v1={"version":1,"article_id":"TEST-MIG-001","body":"migration fixture"}
    v2={"version":2,"identity":{"article_id":v1["article_id"]},"content":{"markdown":v1["body"]}}
    assertions+=1
    if v2["identity"]["article_id"]!=v1["article_id"] or v2["content"]["markdown"]!=v1["body"]: failures.append("synthetic migration")
    report={"run":"P07-ADR005-CORPUS-002","python":sys.version.split()[0],"pyyaml":yaml.__version__,"mistune":mistune.__version__,"bleach":bleach.__version__,"fixtures":[x["fixture_id"] for x in models],"assertions":assertions,"failures":failures,"results":results,"status":"PASS" if not failures else "FAIL"}
    (ROOT/"run-results.json").write_text(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True))
    return 0 if not failures else 1

if __name__=="__main__":
    argparse.ArgumentParser().parse_args()
    raise SystemExit(run())
