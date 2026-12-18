#!/usr/bin/env python3
"""Pure-function probe of accepted IAM invariants; not a permission matrix or production evaluator."""
from datetime import datetime, timezone
import json

def active_interval(start, end, now):
    return (start is None or now >= start) and (end is None or now < end)
def may_grant(requester, subject): return requester != subject
def may_approve(approver, requester): return approver != requester
def new_assignment_allowed(policy_state): return policy_state == 'Active'
def scope_matches(grant_scope, request_scope):
    if grant_scope.get('kind') not in {'global','module','resource'}: return False
    if grant_scope['kind']=='global': return grant_scope.get('ref') is None and request_scope.get('kind') in {'module','resource'}
    return grant_scope == request_scope
def evaluate(req, grants, policies, account_active=True, session_active=True, evaluator_ok=True):
    if not account_active or not session_active or not evaluator_ok: return False
    if req.get('scope',{}).get('kind') not in {'global','module','resource'}: return False
    eligible=[g for g in grants if g.get('state')=='Active' and g.get('subject')==req.get('subject') and g.get('target_version')==req.get('target_version') and g.get('action')==req.get('action') and scope_matches(g.get('scope',{}),req.get('scope',{})) and active_interval(g.get('from'),g.get('until'),req['now'])]
    if not eligible: return False
    applicable=[]
    for p in policies:
        if not scope_matches(p.get('scope',{}),req.get('scope',{})): continue
        if not active_interval(p.get('from'),p.get('until'),req['now']): continue
        if p.get('state')=='Retired': return False
        if p.get('state') not in {'Active','Superseded'}: return False
        applicable.append(p)
    if any(p.get('effect')=='deny' for p in applicable): return False
    if any(p.get('effect') not in {'allow','deny'} for p in applicable): return False
    if not applicable: return False
    return any(p.get('effect')=='allow' for p in applicable)

now=datetime(2026,12,18,12,0,tzinfo=timezone.utc)
req={'subject':'user-1','target_version':'role:editor@3','action':'content.edit','scope':{'kind':'module','ref':'content-management'},'now':now}
grant={'subject':'user-1','target_version':'role:editor@3','action':'content.edit','scope':{'kind':'module','ref':'content-management'},'state':'Active','from':now,'until':None}
allow={'scope':{'kind':'module','ref':'content-management'},'state':'Active','from':None,'until':None,'effect':'allow'}
checks=[]
def check(name,condition): checks.append({'check':name,'status':'PASS' if condition else 'FAIL'})
check('deny by default without grant',not evaluate(req,[],[allow]))
check('Pending grant confers no access',not evaluate(req,[{**grant,'state':'Pending'}],[allow]))
check('exact pinned target version required',not evaluate({**req,'target_version':'role:editor@4'},[grant],[allow]))
check('valid_from is inclusive',evaluate(req,[{**grant,'from':now}],[allow]))
check('valid_until is exclusive',not evaluate(req,[{**grant,'until':now}],[allow]))
check('NULL valid_until has no scheduled end',evaluate(req,[{**grant,'until':None}],[allow]))
check('deny overrides applicable allow',not evaluate(req,[grant],[allow,{**allow,'effect':'deny'}]))
check('assignment without grant does not grant access',not evaluate(req,[],[allow]))
check('unknown scope kind fails closed',not evaluate({**req,'scope':{'kind':'tenant','ref':'t1'}},[grant],[allow]))
check('global scope requires NULL ref',not scope_matches({'kind':'global','ref':'bad'},req['scope']))
check('module scope exact match',scope_matches({'kind':'module','ref':'content-management'},req['scope']))
check('Retired policy denies existing pinned assignment',not evaluate(req,[grant],[{**allow,'state':'Retired'}]))
check('Superseded policy can still constrain existing assignment',evaluate(req,[grant],[{**allow,'state':'Superseded'}]))
check('inactive account denies despite active grant/cache',not evaluate(req,[grant],[allow],account_active=False))
check('inactive session denies despite active grant/cache',not evaluate(req,[grant],[allow],session_active=False))
check('evaluator failure fails closed',not evaluate(req,[grant],[allow],evaluator_ok=False))
check('revoked grant denies despite cached prior allow',not evaluate(req,[{**grant,'state':'Revoked'}],[allow]))
check('global scope matches module request only with NULL ref',scope_matches({'kind':'global','ref':None},req['scope']))
check('global scope does not match arbitrary unknown request scope',not scope_matches({'kind':'global','ref':None},{'kind':'tenant','ref':'x'}))
check('self-grant is prohibited',not may_grant('user-1','user-1'))
check('self-approval is prohibited',not may_approve('user-1','user-1'))
check('Superseded policy cannot receive a new assignment',not new_assignment_allowed('Superseded'))
check('Active policy can receive a new assignment',new_assignment_allowed('Active'))
print(json.dumps({'checks':checks,'passed':sum(x['status']=='PASS' for x in checks),'failed':sum(x['status']=='FAIL' for x in checks),'scope':'accepted IAM-02 principles only; no roles/capabilities matrix'},ensure_ascii=False,indent=2))
