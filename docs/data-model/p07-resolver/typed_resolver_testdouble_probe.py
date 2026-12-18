#!/usr/bin/env python3
"""Owner-adapter test-double conformance for explicitly approved finite reference policies only."""
import json, sys
from pathlib import Path

POLICIES={
 'science.citation.target_kind/ref':({'knowledge_entity','content_revision','relation_version','publication_event'},True),
 'iam.access_grant.subject_kind/ref':({'user_account'},False),
 'iam.access_grant.target_kind/ref':({'role','permission'},True),
 'ai.ai_suggestion.target_kind/ref':({'knowledge_entity','content_item','content_revision','relation','claim_profile','hypothesis_profile','argument_record','evidence_record','learning_path'},True),
 'search.search_document.source_kind/ref/version':({'knowledge_entity','content_revision','relation','learning_path','publication_event'},True),
 'search.indexing_job.source_kind/ref/version':({'knowledge_entity','content_revision','relation','learning_path','publication_event'},True),
 'public_view.public_page_projection.source_kind/ref/version':({'content_revision','knowledge_entity','relation','learning_path','publication_event'},True),
 'admin.audit_event.actor_kind/ref':({'user_account','system_process'},False),
}

def resolve(field, kind, ref, owner, response):
    if field not in POLICIES: return 'BLOCKED'
    allowed,version_required=POLICIES[field]
    if kind not in allowed or not ref: return 'DENY'
    if response.get('adapter_error') or response.get('timeout'): return 'DENY'
    if response.get('ambiguous') or not response.get('found'): return 'DENY'
    if response.get('owner_resolved') is not True or response.get('kind')!=kind: return 'DENY'
    if response.get('lifecycle_eligible') is not True: return 'DENY'
    if response.get('visible') is not True or response.get('authorized') is not True: return 'DENY'
    if version_required and (not response.get('expected_version') or response.get('version')!=response.get('expected_version')): return 'DENY'
    return 'RESOLVED'

checks=[]
def check(name, condition): checks.append({'check':name,'status':'PASS' if condition else 'FAIL'})
for field,(kinds,version_required) in POLICIES.items():
    kind=sorted(kinds)[0]; owner='owner-adapter'
    good={'found':True,'owner_resolved':True,'kind':kind,'lifecycle_eligible':True,'visible':True,'authorized':True,'version':'v2','expected_version':'v2'}
    check(field+' resolves approved finite target',resolve(field,kind,'target-001',owner,good)=='RESOLVED')
    check(field+' rejects unregistered target kind',resolve(field,'unregistered_kind','target-001',owner,good)=='DENY')
    check(field+' rejects missing target reference',resolve(field,kind,None,owner,good)=='DENY')
    check(field+' rejects missing owner target',resolve(field,kind,'target-001',owner,{**good,'found':False})=='DENY')
    check(field+' rejects wrong owner response',resolve(field,kind,'target-001',owner,{**good,'owner_resolved':False})=='DENY')
    check(field+' rejects wrong resolved type',resolve(field,kind,'target-001',owner,{**good,'kind':'wrong_kind'})=='DENY')
    check(field+' rejects ineligible lifecycle',resolve(field,kind,'target-001',owner,{**good,'lifecycle_eligible':False})=='DENY')
    check(field+' rejects invisible target',resolve(field,kind,'target-001',owner,{**good,'visible':False})=='DENY')
    check(field+' rejects unauthorized target',resolve(field,kind,'target-001',owner,{**good,'authorized':False})=='DENY')
    check(field+' rejects ambiguous owner result',resolve(field,kind,'target-001',owner,{**good,'ambiguous':True})=='DENY')
    check(field+' fails closed on owner adapter timeout',resolve(field,kind,'target-001',owner,{**good,'timeout':True})=='DENY')
    if version_required:
        check(field+' rejects stale or missing pinned version',resolve(field,kind,'target-001',owner,{**good,'version':'v1'})=='DENY')

def resolve_scope(kind,ref,owner_resolved=True,module_code_registered=None):
    if kind=='global': return ref is None
    if kind=='module': return module_code_registered is True
    if kind=='resource': return bool(ref) and owner_resolved is True
    return False
check('global scope requires NULL reference',resolve_scope('global',None))
check('global scope rejects non-NULL reference',not resolve_scope('global','x'))
check('module scope with unverified module code fails closed',not resolve_scope('module','unverified-code'))
check('resource scope requires owner resolver success',resolve_scope('resource','resource-1',True))
check('resource scope fails closed on resolver failure',not resolve_scope('resource','resource-1',False))
check('unknown scope kind denies',not resolve_scope('tenant','tenant-1'))

def authorize_iam(session_active, grant_active, policy_current, scope_valid, requester_is_subject, requester_is_approver):
    # Bounded test-double for accepted IAM-02 deny-by-default and SoD guards.
    if session_active is not True: return 'DENY'
    if grant_active is not True: return 'DENY'
    if policy_current is not True: return 'DENY'
    if scope_valid is not True: return 'DENY'
    if requester_is_subject is True: return 'DENY'
    if requester_is_approver is True: return 'DENY'
    return 'ALLOW'

iam_base=(True,True,True,True,False,False)
check('IAM decision allows only fully valid synthetic context',authorize_iam(*iam_base)=='ALLOW')
check('IAM decision denies expired session',authorize_iam(False,*iam_base[1:])=='DENY')
check('IAM decision denies revoked grant',authorize_iam(iam_base[0],False,*iam_base[2:])=='DENY')
check('IAM decision denies stale policy version',authorize_iam(iam_base[0],iam_base[1],False,*iam_base[3:])=='DENY')
check('IAM decision denies invalid owner scope',authorize_iam(*iam_base[:3],False,*iam_base[4:])=='DENY')
check('IAM decision denies self-grant',authorize_iam(*iam_base[:4],True,iam_base[5])=='DENY')
check('IAM decision denies self-approval',authorize_iam(*iam_base[:5],True)=='DENY')

result={'run':'P07-TYPED-RESOLVER-TESTDOUBLE-001','status':'PASS' if all(x['status']=='PASS' for x in checks) else 'FAIL',
 'environment':{'python':sys.version.split()[0],'runtime':'in-memory test doubles only'},
 'registry_fields_total':31,'fields_executed':len(POLICIES),'fields_blocked_policy_not_in_this_executable_subset':31-len(POLICIES),
 'vectors_executed':len(checks),'passed':sum(x['status']=='PASS' for x in checks),'failed':sum(x['status']=='FAIL' for x in checks),
 'field_contracts':{k:sorted(v[0]) for k,v in POLICIES.items()},'checks':checks,
 'limitations':['Only eight fields with explicit finite owner-approved policies were executed.','Remaining 23 fields are not inferred; they remain blocked from this subset pending exact policy/resolver details.','The exact registered module-code catalogue was not present in the reviewed contract, so no positive module-scope code was invented; only fail-closed behavior was tested.','Generic owner adapters are test doubles, not production owner-module resolvers.','No complete permissions matrix, database, runtime, cross-module access or concurrency behavior is tested.']}
if __name__ == "__main__":
    out=json.dumps(result,ensure_ascii=False,indent=2)
    (Path(__file__).with_name('typed-resolver-run-002.json')).write_text(out+'\n',encoding='utf-8')
    print(out)
    raise SystemExit(0 if result['failed']==0 else 1)
