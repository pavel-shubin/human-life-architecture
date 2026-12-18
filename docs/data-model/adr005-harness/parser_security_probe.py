#!/usr/bin/env python3
"""ADR-005 supplementary parser/sanitizer probes; not a serializer round-trip suite."""
import hashlib, json, sys
import yaml, mistune, bleach
parser=mistune.create_markdown(renderer="ast")
fence=chr(96)*3
markdown_cases={
 "empty":"",
 "heading":"# Заголовок\n\nТекст.",
 "nested-list":"1. Первый\n   - вложенный\n     абзац продолжения\n2. Второй",
 "blockquote":"> Цитата\n>\n> второй абзац",
 "fenced-code":fence+"python\nx = \"<script>\"\n"+fence,
 "inline-link":"[ссылка](https://example.org/a?b=1)",
 "reference-link":"[ссылка][id]\n\n[id]: https://example.org",
 "autolink":"<https://example.org>",
 "image":"![alt](https://example.org/image.png \"title\")",
 "raw-html":"<div data-x=\"1\"><strong>текст</strong></div>",
 "unicode":"Ёж, 漢字, العربية, emoji 🧭",
 "crlf":"# Заголовок\r\n\r\nТекст\r\n",
 "html-entity":"&lt;script&gt;alert(1)&lt;/script&gt;",
 "ordered-nested":"1. root\n   1. child\n      1. grandchild",
 "soft-hard-break":"line one\nline two  \nline three",
 "escaped-markup":chr(92)+"<script"+chr(92)+"> & code",
}
markdown=[]
for name,src in markdown_cases.items():
 try:
  ast=parser(src)
  markdown.append({"id":name,"status":"PASS","ast_nodes":len(ast),"source_sha256":hashlib.sha256(src.encode()).hexdigest()})
 except Exception as exc:
  markdown.append({"id":name,"status":"FAIL","detail":f"{type(exc).__name__}: {exc}"})
policy={"tags":{"p","a","em","strong","ul","ol","li","blockquote","code","pre"},"attributes":{"a":["href"]},"protocols":{"http","https","mailto"}}
hostile={
 "script":'<p>safe</p><script>alert(1)</script>',
 "javascript-href":'<a href="javascript:alert(1)">x</a>',
 "data-href":'<a href="data:text/html,boom">x</a>',
 "vbscript-href":'<a href="vbscript:msgbox(1)">x</a>',
 "event-handler":'<p onclick="alert(1)">x</p>',
 "iframe":'<iframe src="https://evil.example"></iframe>',
 "svg-onload":'<svg onload="alert(1)"><circle/></svg>',
 "style-attr":'<p style="background:url(javascript:alert(1))">x</p>',
 "object-embed":'<object data="https://evil.example"></object><embed src="x">',
 "form-action":'<form action="javascript:alert(1)"><button>go</button></form>',
 "mixed-safe-hostile":'<p>ok <strong>bold</strong><a href="https://safe.example">safe</a><a href="javascript:x">bad</a></p>',
 "encoded-protocol":'<a href="&#x6a;avascript:alert(1)">x</a>',
}
render=[]
for name,src in hostile.items():
 out=bleach.clean(src,**policy,strip=True)
 bad=any(x in out.lower() for x in ["javascript:","vbscript:","data:text/html","<script","<iframe","<svg","onclick=","onload=","style=","<object","<embed","<form"])
 render.append({"id":name,"status":"FAIL" if bad else "PASS","sanitized":out})
try:
 yaml.safe_load('!!python/object/apply:os.system ["echo unsafe"]')
 yaml_status="FAIL"
except yaml.YAMLError:
 yaml_status="PASS"
report={"run":"P07-ADR005-PARSER-SECURITY-001","python":sys.version.split()[0],"mistune":mistune.__version__,"pyyaml":yaml.__version__,"bleach":bleach.__version__,"scope":"parser grammar and sanitizer probes only; no A/B/C serializer round-trip or XSS certification","markdown_cases":markdown,"hostile_render_cases":render,"yaml_safe_loader_rejects_python_object_constructor":yaml_status,"passed":sum(x["status"]=="PASS" for x in markdown+render)+(yaml_status=="PASS"),"failed":sum(x["status"]=="FAIL" for x in markdown+render)+(yaml_status=="FAIL")}
print(json.dumps(report,ensure_ascii=False,indent=2))
if report["failed"]: raise SystemExit(1)
