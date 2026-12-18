#!/usr/bin/env python3
"""Serializer-linked ADR-005 round-trip -> renderer -> sanitizer probe; synthetic fixtures only."""
import copy, hashlib, html.parser, json, sys
from pathlib import Path
import mistune, bleach
import serializer_harness as h

ROOT=Path(__file__).parent
FIX=h.FIX
RENDER=mistune.create_markdown(renderer="html")
POLICY={
 "tags":{"p","a","em","strong","ul","ol","li","blockquote","code","pre","h1","h2","h3","br"},
 "attributes":{"a":["href","title"]},
 "protocols":{"http","https","mailto"},
}
class Inspector(html.parser.HTMLParser):
 def __init__(self):
  super().__init__(); self.bad=[]
 def handle_starttag(self,tag,attrs):
  if tag in {"script","style","svg","iframe","object","embed","form","img","math","video","audio"}: self.bad.append("tag:"+tag)
  for k,v in attrs:
   if k.lower().startswith("on"): self.bad.append("event:"+k)
   if k.lower() in {"href","src","action","formaction","xlink:href"} and v and v.strip().lower().startswith(("javascript:","vbscript:","data:")): self.bad.append("url:"+k)

serializers={"A":(h.ea,h.da),"B":(h.eb,h.db),"C":(h.ec,h.dc)}
fixtures=["F-02-imported-editorial-article.md","F-03-external-editorially-processed-article.md","F-04-native-html-editorial-representation.md","F-05-non-article-boundary.json","F-06-raw-external-source.html"]
hostile=[
 '<script>alert(1)</script><p>safe-script</p>',
 '<img src=x onerror=alert(1)>image',
 '<svg onload=alert(1)><circle /></svg>svg',
 '<a href="javascript:alert(1)">bad-link</a>',
 '<a href="data:text/html,boom">data-link</a>',
 '<iframe src="https://evil.invalid">frame</iframe>',
 '<p onclick="alert(1)">event</p>',
 '<a href="https://safe.example/path">safe-link</a><a href="vbscript:x">bad-vb</a>',
 '<div><strong>nested safe</strong><object data="x">object</object></div>',
 '<form action="javascript:x"><button>form</button></form>',
]
checks=[]
def check(name, ok, detail=None):
 checks.append({"check":name,"status":"PASS" if ok else "FAIL",**({"detail":detail} if detail else {})})
models=[h.load(FIX/n) for n in fixtures]
for model in models:
 for name,(enc,dec) in serializers.items():
  payload=enc(model); restored=dec(payload)
  check(f"{model['fixture_id']}:{name}:roundtrip",restored==h.semantic(model))
  check(f"{model['fixture_id']}:{name}:deterministic",enc(model)==payload)
  if model["format"]=="markdown":
   rendered=RENDER(restored["body"])
   safe=bleach.clean(rendered,**POLICY,strip=True)
   inspector=Inspector(); inspector.feed(safe)
   check(f"{model['fixture_id']}:{name}:render-no-active-content",not inspector.bad, str(inspector.bad))
   check(f"{model['fixture_id']}:{name}:render-keeps-benign-text",bool(safe.strip()))
  elif model["fixture_id"]=="F-04":
   check(f"{name}:F-04-native-original-bytes",restored["source_original"]["bytes"]==(FIX/"F-04-native-html-original.html").read_bytes())
  elif model["fixture_id"]=="F-06":
   check(f"{name}:F-06-quarantine-bytes",b'data-ingest-state="quarantined"' in restored["body_bytes"])
for idx,src in enumerate(hostile):
 model={"fixture_id":f"HOSTILE-{idx:02d}","kind":"article","format":"markdown","metadata":{},"body":src,"ast":h.PARSER(src)}
 for name,(enc,dec) in serializers.items():
  restored=dec(enc(model))
  safe=bleach.clean(RENDER(restored["body"]),**POLICY,strip=True)
  inspector=Inspector(); inspector.feed(safe)
  # Inspect parsed HTML tags and attributes, not escaped source text: inert escaped payload text may legitimately contain these strings.
  check(f"hostile-{idx:02d}:{name}:no-active-content",not inspector.bad,str(inspector.bad))
  if "safe-link" in src:
   check(f"hostile-{idx:02d}:{name}:safe-https-link-retained",'https://safe.example/path' in safe)
# Malformed/unknown envelopes: each candidate must reject a foreign/unknown version.
for name,decoder,payload in [
 ("A",h.da,b'---\nformat_version: 999\nbody_encoding: markdown\n---\nx'),
 ("B",h.db,b'{"format":"B","version":999,"document":{}}'),
 ("C",h.dc,b'{"format":"C","version":999,"envelope":{}}'),
]:
 try: decoder(payload); rejected=False
 except Exception: rejected=True
 check(f"{name}:unknown-version-rejected",rejected)
result={
 "run":"P07-ADR005-SERIALIZER-LINKED-001",
 "status":"PASS" if all(x["status"]=="PASS" for x in checks) else "FAIL",
 "python":sys.version.split()[0],"mistune":mistune.__version__,"bleach":bleach.__version__,
 "fixtures":fixtures,"hostile_cases":len(hostile),"candidate_serializers":list(serializers),
 "assertions":len(checks),"passed":sum(x["status"]=="PASS" for x in checks),
 "failed":sum(x["status"]=="FAIL" for x in checks),"checks":checks,
 "corpus_sha256":hashlib.sha256(json.dumps(checks,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
 "limitations":["Synthetic fixtures only; F-01 remains excluded.","Renderer is the harness Mistune HTML renderer plus Bleach allowlist, not a production renderer.","This bounded deterministic matrix is not external fuzzing, XSS certification, a migration compatibility chain, or editorial ergonomics evidence.","No production storage, DB, schema, or migration was exercised."]
}
out=json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)
(ROOT/"serializer-linked-run.json").write_text(out+"\n",encoding="utf-8")
print(out)
raise SystemExit(0 if result["failed"]==0 else 1)
