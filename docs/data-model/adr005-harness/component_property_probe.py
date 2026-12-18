#!/usr/bin/env python3
"""Bounded deterministic parser/sanitizer property probe; not serializer/XSS certification."""
import hashlib, json, random, sys
from importlib.metadata import version
import mistune, bleach
from html.parser import HTMLParser

class ActiveMarkupInspector(HTMLParser):
    def __init__(self): super().__init__(); self.violations=[]
    def handle_starttag(self, tag, attrs):
        if tag in {'script','style','svg','iframe','object','embed','form','video','audio','math','img'}: self.violations.append('tag:'+tag)
        for key, value in attrs:
            if key.lower().startswith('on'): self.violations.append('event:'+key)
            if key.lower() in {'href','src','action','formaction','xlink:href'} and value and value.strip().lower().startswith(('javascript:','vbscript:','data:')): self.violations.append('url:'+key)

SEED = 20261218
ITERATIONS = 200
parser = mistune.create_markdown(renderer='ast')
rng = random.Random(SEED)
words = ['память', 'claim', 'Evidence', 'ссылка', 'элемент', 'αβγ', 'مرحبا', '🙂', 'nested']
blocks = [
    lambda: '# ' + ' '.join(rng.choices(words, k=rng.randint(1, 5))) + '\n',
    lambda: '- ' + ' '.join(rng.choices(words, k=rng.randint(1, 5))) + '\n',
    lambda: f'{rng.randint(1,9)}. ' + ' '.join(rng.choices(words, k=rng.randint(1, 5))) + '\n',
    lambda: '> ' + ' '.join(rng.choices(words, k=rng.randint(1, 5))) + '\n',
    lambda: '[' + ' '.join(rng.choices(words, k=2)) + '](https://example.invalid/' + str(rng.randint(0,999)) + ')\n',
    lambda: '`' + ' '.join(rng.choices(words, k=3)) + '`\n',
]
failures=[]; hashes=[]
for i in range(ITERATIONS):
    src='\n'.join(blocks[rng.randrange(len(blocks))]() for _ in range(rng.randint(1,8)))
    a=parser(src); b=parser(src)
    if a != b: failures.append(f'parser nondeterminism case {i}')
    if not isinstance(a,list): failures.append(f'AST root type case {i}')
    hashes.append(hashlib.sha256(src.encode()).hexdigest())

hostile = [
 '<script>alert(1)</script>', '<img src=x onerror=alert(1)>',
 '<svg onload=alert(1)><circle /></svg>', '<a href="javascript:alert(1)">x</a>',
 '<a href="data:text/html,x">x</a>', '<iframe src="https://evil.invalid"></iframe>',
 '<math href="javascript:x">x</math>', '<p onclick="x">safe</p>',
 '<style>body{background:url(javascript:x)}</style>', '<form action="javascript:x"><input></form>',
 '<object data="javascript:x"></object>', '<video><source onerror="x"></video>',
 '<a href="vbscript:x">x</a>', '<a href="https://example.invalid" target="_blank">x</a>',
 '<details open ontoggle="x"><summary>x</summary></details>', '<table><tr><td rowspan="999999">x</td></tr></table>',
 '<p>Unicode: кириллица 漢字 العربية 🙂</p>', '<!-- comment --><p>ok</p>',
 '<svg><foreignObject><script>x</script></foreignObject></svg>', '<a href="mailto:test@example.invalid">mail</a>'
]
cleaned=[]
for i,s in enumerate(hostile):
    out=bleach.clean(s, tags={'p','a','b','strong','em','ul','ol','li','blockquote','code','pre','table','tr','td','th','br'}, attributes={'a':['href','title']}, protocols={'http','https','mailto'}, strip=True)
    inspector=ActiveMarkupInspector(); inspector.feed(out)
    if inspector.violations: failures.append(f'hostile sanitizer case {i}: {inspector.violations}')
    cleaned.append(hashlib.sha256(out.encode()).hexdigest())
report={
 'run':'P07-ADR005-COMPONENT-PROPERTY-001', 'status':'PASS' if not failures else 'FAIL',
 'seed':SEED, 'iterations':ITERATIONS, 'markdown_parser_cases':ITERATIONS,
 'hostile_sanitizer_cases':len(hostile), 'assertions':ITERATIONS*2+len(hostile),
 'failures':failures, 'python':sys.version.split()[0],
 'mistune':version('mistune'), 'bleach':version('bleach'),
 'input_corpus_sha256':hashlib.sha256(''.join(hashes).encode()).hexdigest(),
 'sanitized_output_corpus_sha256':hashlib.sha256(''.join(cleaned).encode()).hexdigest(),
 'limitations':['Does not exercise ADR-005 A/B/C serializers or renderer integration.', 'Does not prove XSS safety or production security.', 'No property-based framework or external fuzz engine; deterministic bounded generator only.']
}
print(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True))
raise SystemExit(0 if not failures else 1)
