"""Historical pure-function evaluator snapshot before fail-closed correction; test-only."""
from datetime import datetime, timezone

def active_interval(start, end, now):
    return (start is None or now >= start) and (end is None or now < end)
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
        if p.get('state') not in {'Active','Superseded'}: continue
        applicable.append(p)
    if any(p.get('effect')=='deny' for p in applicable): return False
    if any(p.get('effect') not in {'allow','deny'} for p in applicable): return False
    return True
