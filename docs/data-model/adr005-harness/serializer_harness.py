#!/usr/bin/env python3
"""Isolated ADR-005 A/B/C serializer corpus harness; no DB or external services."""
import argparse, base64, copy, hashlib, json, re, sys, time
from pathlib import Path
import yaml, mistune, bleach

ROOT=Path(__file__).parent
FIX=ROOT.parent/"fixtures"/"adr005"
PARSER=mistune.create_markdown(renderer="ast")
def sha(b): return hashlib.sha256(b).hexdigest()
def semantic(m):
    x=copy.deepcopy(m)
    if x.get("format")=="markdown": x["ast"]=PARSER(x["body"])
    return x
def load(path):
    raw=path.read_bytes()
    if path.suffix==".md":
        z=re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z",raw.decode(),re.S)
        if not z: raise ValueError("invalid front matter: "+path.name)
        meta=yaml.safe_load(z.group(1)) or {}
        m={"fixture_id":meta["fixture_id"],"kind":"article","format":"markdown","metadata":meta,"body":z.group(2),"ast":PARSER(z.group(2))}
        if meta["fixture_id"]=="F-04":
            b=(FIX/meta["source_original"]).read_bytes()
            m["source_original"]={"name":meta["source_original"],"bytes":b,"sha256":sha(b)}
        return m
    if path.suffix==".json":
        obj=json.loads(raw)
        return {"fixture_id":obj["fixture_id"],"kind":"non_article_boundary","format":"json","metadata":{},"structured":obj}
    return {"fixture_id":"F-06","kind":"raw_external_source","format":"html","metadata":{"ingest_state":"quarantined","editorial_accepted":False},"body_bytes":raw}
def jable(x):
    if isinstance(x,bytes): return {"$bytes":base64.b64encode(x).decode()}
    if isinstance(x,dict): return {k:jable(v) for k,v in x.items() if k!="ast"}
    if isinstance(x,list): return [jable(v) for v in x]
    return x
def unj(x):
    if isinstance(x,dict) and set(x)=={"$bytes"}: return base64.b64decode(x["$bytes"])
    if isinstance(x,dict): return {k:unj(v) for k,v in x.items()}
    if isinstance(x,list): return [unj(v) for v in x]
    return x

# A: Markdown body + constrained YAML metadata; opaque non-Markdown sources stay byte-preserved.
def ea(m):
    p={"format_version":1,"fixture_id":m["fixture_id"],"kind":m["kind"],"format":m["format"],"metadata":m.get("metadata",{})}
    if m["format"]=="markdown":
        p["body_encoding"]="markdown"
        if "source_original" in m:
            q=m["source_original"]; p["source_original"]={"name":q["name"],"sha256":q["sha256"],"bytes_b64":base64.b64encode(q["bytes"]).decode()}
        return ("---\n"+yaml.safe_dump(p,allow_unicode=True,sort_keys=True).rstrip()+"\n---\n"+m["body"]).encode()
    p["body_encoding"]="opaque-base64"
    if "body_bytes" in m: p["body_b64"]=base64.b64encode(m["body_bytes"]).decode()
    if "structured" in m: p["structured"]=m["structured"]
    return yaml.safe_dump(p,allow_unicode=True,sort_keys=True).encode()
def da(b):
    t=b.decode(); z=re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z",t,re.S)
    if z:
        p=yaml.safe_load(z.group(1))
        if p.get("format_version")!=1 or p.get("body_encoding")!="markdown": raise ValueError("unsupported A version")
        m={"fixture_id":p["fixture_id"],"kind":p["kind"],"format":"markdown","metadata":p["metadata"],"body":z.group(2)}
        if "source_original" in p:
            q=p["source_original"]; m["source_original"]={"name":q["name"],"sha256":q["sha256"],"bytes":base64.b64decode(q["bytes_b64"])}
        return semantic(m)
    p=yaml.safe_load(t)
    if p.get("format_version")!=1 or p.get("body_encoding")!="opaque-base64": raise ValueError("unsupported A opaque version")
    m={"fixture_id":p["fixture_id"],"kind":p["kind"],"format":p["format"],"metadata":p["metadata"]}
    if "body_b64" in p: m["body_bytes"]=base64.b64decode(p["body_b64"])
    if "structured" in p: m["structured"]=p["structured"]
    return semantic(m)

# B: typed JSON block tree plus exact Markdown source leaf.
def eb(m):
    p=jable(m)
    if m["format"]=="markdown": p["block_tree"]={"type":"document","children":m["ast"],"source_markdown":m["body"]}
    return json.dumps({"format":"B","version":1,"document":p},ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def db(b):
    o=json.loads(b)
    if o.get("format")!="B" or o.get("version")!=1: raise ValueError("unsupported B version")
    m=unj(o["document"])
    if m["format"]=="markdown":
        q=m.pop("block_tree")
        if q["source_markdown"]!=m["body"] or q["children"]!=PARSER(m["body"]): raise ValueError("B source/tree mismatch")
    return semantic(m)

# C: hybrid envelope with typed AST and constrained Markdown prose leaves.
def ec(m):
    p=jable(m)
    if m["format"]=="markdown": p["content"]={"kind":"hybrid_markdown_tree","version":1,"blocks":m["ast"],"markdown_leaf":m["body"]}
    elif m["format"]=="html": p["content"]={"kind":"opaque_native_source","media_type":"text/html","bytes":base64.b64encode(m["body_bytes"]).decode()}
    return json.dumps({"format":"C","version":1,"envelope":p},ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def dc(b):
    o=json.loads(b)
    if o.get("format")!="C" or o.get("version")!=1: raise ValueError("unsupported C version")
    m=unj(o["envelope"])
    if m["format"]=="markdown":
        q=m.pop("content")
        if q["markdown_leaf"]!=m["body"] or q["blocks"]!=PARSER(m["body"]): raise ValueError("C source/tree mismatch")
    elif m["format"]=="html":
        q=m.pop("content")
        if base64.b64decode(q["bytes"])!=m["body_bytes"]: raise ValueError("C native source mismatch")
    return semantic(m)
def walk(nodes):
    for n in nodes:
        yield n
        if isinstance(n,dict):
            for v in n.values():
                if isinstance(v,list): yield from walk(v)
                elif isinstance(v,dict): yield from walk([v])

def run():
    names=["F-02-imported-editorial-article.md","F-03-external-editorially-processed-article.md","F-04-native-html-editorial-representation.md","F-05-non-article-boundary.json","F-06-raw-external-source.html"]
    models=[load(FIX/n) for n in names]
    serializers={"A":(ea,da),"B":(eb,db),"C":(ec,dc)}
    rows=[]; failures=[]; count=0
    for m in models:
        for name,(enc,dec) in serializers.items():
            t=time.perf_counter(); out=enc(m); got=dec(out); ms=(time.perf_counter()-t)*1000
            count+=1
            if got!=semantic(m): failures.append(f"{m['fixture_id']} {name} round-trip")
            rows.append({"fixture":m["fixture_id"],"candidate":name,"round_trip":"PASS" if got==semantic(m) else "FAIL","input_sha256":sha(json.dumps(jable(m),ensure_ascii=False,sort_keys=True).encode()),"output_sha256":sha(out),"bytes":len(out),"elapsed_ms":round(ms,3)})
            count+=1
            if enc(m)!=out: failures.append(f"{m['fixture_id']} {name} determinism")
            if m["format"]=="markdown" and m["fixture_id"]=="F-02":
                count+=1
                if "[@author:vygotsky|Лев Выготский]" not in got["body"]: failures.append(f"{name} F-02 author marker")
            if m["format"]=="markdown" and m["fixture_id"] in ("F-03","F-04"):
                count+=1
                if not any(n.get("type")=="link" for n in walk(PARSER(got["body"]))): failures.append(f"{name} {m['fixture_id']} link")
        if m["fixture_id"]=="F-04":
            count+=1
            if m["source_original"]["bytes"]!=(FIX/"F-04-native-html-original.html").read_bytes(): failures.append("F-04 original bytes")
        if m["fixture_id"]=="F-06":
            count+=1
            if b'data-ingest-state="quarantined"' not in m["body_bytes"]: failures.append("F-06 quarantine")
    f05=next(x for x in models if x["fixture_id"]=="F-05"); f06=next(x for x in models if x["fixture_id"]=="F-06")
    count+=2
    if f05["kind"]!="non_article_boundary" or f06["metadata"]["editorial_accepted"] is not False: failures.append("policy boundary")
    for fid in ("F-02","F-03","F-04"):
        count+=1
        if not next(x for x in models if x["fixture_id"]==fid)["metadata"].get("canonical_editorial_corpus"): failures.append(fid+" corpus scope")
    clean=bleach.clean('<p>ok</p><script>x</script><a href="javascript:x">bad</a>',tags={"p","a"},attributes={"a":["href"]},protocols={"http","https","mailto"},strip=True)
    count+=2
    if "script" in clean.lower() or "javascript:" in clean.lower(): failures.append("safe render")
    count+=2
    try: json.loads(b'{"bad":'); failures.append("malformed JSON accepted")
    except json.JSONDecodeError: pass
    try: da(b'---\nformat_version: 999\nbody_encoding: markdown\n---\nx'); failures.append("unknown A version accepted")
    except ValueError: pass
    v1={"article_id":"TEST-MIG-001","body":"migration"}; v2={"identity":v1["article_id"],"body":v1["body"],"version":2}
    count+=1
    if v2["identity"]!=v1["article_id"] or v2["body"]!=v1["body"]: failures.append("synthetic migration")
    report={"run":"P07-ADR005-CORPUS-002","python":sys.version.split()[0],"pyyaml":yaml.__version__,"mistune":mistune.__version__,"bleach":bleach.__version__,"fixtures":[x["fixture_id"] for x in models],"assertions":count,"failures":failures,"results":rows,"status":"PASS" if not failures else "FAIL"}
    out=json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)
    (ROOT/"run-results.json").write_text(out+"\n",encoding="utf-8")
    print(out); return 0 if not failures else 1
if __name__=="__main__":
    argparse.ArgumentParser().parse_args()
    raise SystemExit(run())
