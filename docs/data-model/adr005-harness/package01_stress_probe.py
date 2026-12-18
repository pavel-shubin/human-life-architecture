#!/usr/bin/env python3
"""Package 1 deterministic synthetic Markdown and sanitizer stress probe.

Scope: F-02..F-06 synthetic fixtures only. No F-01, production content,
production renderer, database, or claim of security certification.
"""
from __future__ import annotations
import hashlib, html.parser, json, random, sys
from pathlib import Path
import bleach, mistune, yaml

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fixtures" / "adr005"
SEED = 20261219
rng = random.Random(SEED)
parser = mistune.create_markdown(renderer="ast")
ALLOWED_TAGS = {"p","a","em","strong","ul","ol","li","blockquote","code","pre","h1","h2","h3","br"}
ALLOWED_ATTRS = {"a":{"href","title"}}
ALLOWED_PROTOCOLS = {"http","https","mailto"}
def allow_attribute(tag, name, value):
    if tag != "a": return False
    if name == "title": return True
    if name != "href": return False
    # Bleach permits protocol-relative URLs by default; the HLA probe policy
    # deliberately rejects them rather than treating //host as a safe relative path.
    return not (value or "").strip().startswith("//")

POLICY = {"tags":ALLOWED_TAGS,"attributes":allow_attribute,"protocols":ALLOWED_PROTOCOLS,"strip":True}

class AuditHTML(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags=[]; self.attrs=[]; self.hrefs=[]
    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        for key,value in attrs:
            self.attrs.append((tag,key))
            if key == "href": self.hrefs.append(value or "")
    def handle_startendtag(self, tag, attrs): self.handle_starttag(tag, attrs)

def check_fixture_boundaries():
    cases = [
        ("F-02-imported-editorial-article.md","markdown"),
        ("F-03-external-editorially-processed-article.md","markdown"),
        ("F-04-native-html-editorial-representation.md","markdown"),
        ("F-05-non-article-boundary.json","json"),
        ("F-06-raw-external-source.html","opaque-html"),
    ]
    out=[]
    for name,kind in cases:
        raw=(FIXTURES/name).read_bytes()
        digest=hashlib.sha256(raw).hexdigest()
        if kind=="markdown":
            text=raw.decode("utf-8")
            yaml.safe_load(text.split("---",2)[1]) if text.startswith("---") else None
            ast=parser(text)
            assert isinstance(ast,list), name
        elif kind=="json":
            json.loads(raw)
        else:
            # Raw/quarantined HTML remains opaque; do not parse/rewrite it.
            assert raw.startswith(b"<"), name
        out.append({"fixture":name,"kind":kind,"bytes":len(raw),"sha256":digest,"status":"PASS"})
    return out

def generated_markdown_cases():
    blocks=[
      "# Заголовок", "## Nested heading", "Обычный текст с **жирным** и *курсивом*.",
      "[safe link](https://example.org/path?q=1)", "> цитата\n> второй абзац",
      "1. пункт\n   - вложенный пункт", "```python\nx = 1\n```",
      "| A | B |\n|---|---|\n| 1 | 2 |", "Строка с emoji 🧭 и 漢字.",
      "Автоссылка https://example.org", "Текст с &lt;script&gt; как сущностью.",
      "Абзац с <span>сырой HTML-разметкой</span>."
    ]
    reports=[]
    for i in range(256):
        parts=[rng.choice(blocks) for _ in range(rng.randint(1,7))]
        source="\n\n".join(parts)
        first=json.dumps(parser(source),ensure_ascii=False,sort_keys=True,separators=(",",":"))
        second=json.dumps(parser(source),ensure_ascii=False,sort_keys=True,separators=(",",":"))
        assert first==second, f"non-deterministic parse at case {i}"
        reports.append({"case":i,"sha256":hashlib.sha256(source.encode()).hexdigest(),"ast_sha256":hashlib.sha256(first.encode()).hexdigest()})
    return reports

def sanitizer_cases():
    schemes=["javascript:alert(1)","data:text/html,boom","vbscript:msgbox(1)","https://safe.example/path","mailto:test@example.org"]
    tags=["script","iframe","svg","object","embed","form"]
    samples=[]
    for scheme in schemes:
        samples.append(f'<a href="{scheme}">link</a>')
    for tag in tags:
        samples.append(f'<{tag} onload="alert(1)" src="https://evil.example">x</{tag}>')
    samples += [
      '<p onclick="alert(1)">text</p>',
      '<img src=x onerror="alert(1)">',
      '<a href="&#x6a;avascript:alert(1)">encoded</a>',
      '<p><strong>safe</strong><a href="https://safe.example">safe link</a></p>',
      '<div><p>nested <em>markup</em></p></div>',
      '<a href="//evil.example/path">protocol-relative</a>',
    ]
    reports=[]
    for i,source in enumerate(samples):
        clean=bleach.clean(source,**POLICY)
        audit=AuditHTML(); audit.feed(clean); audit.close()
        assert set(audit.tags)<=ALLOWED_TAGS, (i,clean,audit.tags)
        assert all((tag,key) in {(t,k) for t,ks in ALLOWED_ATTRS.items() for k in ks} for tag,key in audit.attrs), (i,clean,audit.attrs)
        for href in audit.hrefs:
            scheme=href.split(":",1)[0].lower() if ":" in href else ""
            assert not scheme or scheme in ALLOWED_PROTOCOLS, (i,clean,href)
            assert not href.startswith("//"), (i,clean,href)
        reports.append({"case":i,"input_sha256":hashlib.sha256(source.encode()).hexdigest(),"output_sha256":hashlib.sha256(clean.encode()).hexdigest(),"output":clean,"status":"PASS"})
    return reports

def main():
    fixture=check_fixture_boundaries()
    markdown=generated_markdown_cases()
    sanitizer=sanitizer_cases()
    result={
      "run":"HLA-PKG01-SYNTHETIC-STRESS-001",
      "scope":"deterministic parser/sanitizer component stress; not A/B/C full serializer suite, production renderer, XSS certification, or migration compatibility",
      "python":sys.version.split()[0],"mistune":mistune.__version__,"bleach":bleach.__version__,"pyyaml":yaml.__version__,
      "seed":SEED,"fixtures":fixture,"generated_markdown_cases":len(markdown),"markdown_assertions":len(markdown),
      "sanitizer_cases":sanitizer,"sanitizer_assertions":len(sanitizer),
      "passed":len(fixture)+len(markdown)+len(sanitizer),"failed":0,
      "markdown_corpus_sha256":hashlib.sha256("".join(x["sha256"] for x in markdown).encode()).hexdigest()
    }
    target=Path(__file__).with_name("package01-stress-run.json")
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,ensure_ascii=False,indent=2))
    print(f"RESULT: {result['passed']} PASS, 0 FAIL")
if __name__=="__main__": main()
