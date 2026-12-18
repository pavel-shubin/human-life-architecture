#!/usr/bin/env python3
"""Supplementary conformance probe against the current committed IAM pure-function evaluator."""
import contextlib, io, json, runpy, sys
from datetime import datetime, timezone
from pathlib import Path

baseline_output=io.StringIO()
with contextlib.redirect_stdout(baseline_output):
    module=runpy.run_path(str(Path(__file__).with_name('iam_invariant_probe.py')))
baseline=json.loads(baseline_output.getvalue())
evaluate=module['evaluate']
now=datetime(2026,12,18,12,0,tzinfo=timezone.utc)
req={'subject':'user-1','target_version':'role:editor@3','action':'content.edit','scope':{'kind':'module','ref':'content-management'},'now':now}
grant={'subject':'user-1','target_version':'role:editor@3','action':'content.edit','scope':{'kind':'module','ref':'content-management'},'state':'Active','from':None,'until':None}
allow={'scope':{'kind':'module','ref':'content-management'},'state':'Active','from':None,'until':None,'effect':'allow'}
checks=[]
def check(name, actual, expected=False):
    checks.append({'check':name,'expected':expected,'actual':bool(actual),'status':'PASS' if bool(actual)==expected else 'FAIL'})
check('future grant start is inactive',evaluate(req,[{**grant,'from':datetime(2026,12,19,tzinfo=timezone.utc)}],[allow]))
check('expired grant is inactive',evaluate(req,[{**grant,'until':datetime(2026,12,18,11,59,tzinfo=timezone.utc)}],[allow]))
check('wrong module scope is denied',evaluate(req,[{**grant,'scope':{'kind':'module','ref':'science'}}],[allow]))
check('unknown policy effect fails closed',evaluate(req,[grant],[{**allow,'effect':'maybe'}]))
check('unknown policy state fails closed',evaluate(req,[grant],[{**allow,'state':'Unknown'}]))
check('no applicable policy fails closed',evaluate(req,[grant],[]))
check('expired policy does not grant',evaluate(req,[grant],[{**allow,'until':datetime(2026,12,18,11,59,tzinfo=timezone.utc)}]))
check('malformed global grant scope denied',evaluate(req,[{**grant,'scope':{'kind':'global','ref':'non-null'}}],[allow]))
check('malformed global policy scope cannot authorize',evaluate(req,[grant],[{**allow,'scope':{'kind':'global','ref':'non-null'}}]))
check('valid global allow scope can cover module request',evaluate(req,[grant],[{**allow,'scope':{'kind':'global','ref':None}}]),True)
check('deny overrides multiple allows',evaluate(req,[grant],[allow,allow,{**allow,'effect':'deny'}]))
check('unknown requested scope fails closed',evaluate({**req,'scope':{'kind':'tenant','ref':'x'}},[grant],[allow]))
result={'run':'P07-IAM-BOUNDARY-002','scope':'supplementary pure-function conformance probe; not production authorization','baseline':{'passed':baseline['passed'],'failed':baseline['failed']},'checks':checks,'passed':sum(x['status']=='PASS' for x in checks),'failed':sum(x['status']=='FAIL' for x in checks),'status':'PASS' if all(x['status']=='PASS' for x in checks) and baseline['failed']==0 else 'FAIL','python':sys.version.split()[0]}
out=json.dumps(result,ensure_ascii=False,indent=2)
(Path(__file__).with_name('iam-boundary-run-002.json')).write_text(out+'\n',encoding='utf-8')
print(out)
raise SystemExit(0 if result['failed']==0 and baseline['failed']==0 else 1)
