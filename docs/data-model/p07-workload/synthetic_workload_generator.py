#!/usr/bin/env python3
"""Parameter-driven synthetic workload corpus and ACL correctness oracle; no benchmark."""
import argparse, hashlib, json, random, sys
from pathlib import Path
from collections import Counter

ALLOWED_PUBLIC_SOURCES={'knowledge_entity','content_revision','relation','learning_path','publication_event'}
PUBLIC_STATES={'Published'}
PUBLIC_VISIBILITY={'Public'}

def public_eligible(record):
    return (record.get('source_kind') in ALLOWED_PUBLIC_SOURCES
            and record.get('publication_state') in PUBLIC_STATES
            and record.get('visibility') in PUBLIC_VISIBILITY
            and record.get('is_current') is True)

def protected_eligible(record, owner_authorized):
    # Authorization is delegated to the owner boundary; this oracle does not invent role policy.
    return owner_authorized is True and record.get('is_current') is True

def generate(args):
    rng=random.Random(args.seed)
    entities=[{'id':f'ent-{i:06d}','node_type':rng.choice(['K-01','K-02','K-03','K-04','K-05','K-06','K-07','K-08','K-09']),
               'lifecycle':rng.choice(['Active','Retired','Merged'])} for i in range(args.entities)]
    relations=[{'id':f'rel-{i:07d}','source':f'ent-{rng.randrange(max(args.entities,1)):06d}',
                'target':f'ent-{rng.randrange(max(args.entities,1)):06d}',
                'relation_state':rng.choice(['Active','Retired'])} for i in range(args.relations)]
    revisions=[{'id':f'rev-{i:07d}','entity_id':f'ent-{i % max(args.entities,1):06d}',
                'revision_number':(i // max(args.entities,1))+1,
                'locale':rng.choice(['ru','en','de']),
                'revision_state':rng.choice(['Draft','Published','Archived'])} for i in range(args.revisions)]
    kinds=sorted(ALLOWED_PUBLIC_SOURCES)
    docs=[]
    for i in range(args.documents):
        docs.append({'id':f'doc-{i:06d}','source_kind':kinds[i%len(kinds)],
                     'source_ref':f'src-{rng.randrange(max(args.entities,1)):06d}',
                     'publication_state':rng.choice(['Published','Draft','Retracted']),
                     'visibility':rng.choice(['Public','Private','Restricted']),
                     'is_current':rng.choice([True,True,False]),
                     'locale':rng.choice(['ru','en','de']),
                     'body_token':rng.choice(['knowledge','science','learning','graph','content'])})
    users=[{'id':f'user-{i:05d}'} for i in range(args.users)]
    return {'seed':args.seed,'entities':entities,'relations':relations,'revisions':revisions,'documents':docs,'users':users}

def stable_hash(value):
    digest=hashlib.sha256()
    encoder=json.JSONEncoder(ensure_ascii=False,sort_keys=True,separators=(',',':'))
    for chunk in encoder.iterencode(value):
        digest.update(chunk.encode('utf-8'))
    return digest.hexdigest()

def run(args):
    corpus=generate(args); docs=corpus['documents']
    public_results=[d for d in docs if public_eligible(d)]
    checks=[]
    def check(name, condition): checks.append({'check':name,'status':'PASS' if condition else 'FAIL'})
    small_args=argparse.Namespace(seed=args.seed,entities=min(args.entities,5),relations=min(args.relations,8),
                                  revisions=min(args.revisions,7),documents=min(args.documents,8),users=min(args.users,3))
    check('same seed and parameters reproduce identical sample corpus',generate(small_args)==generate(small_args))
    corpus_hash=stable_hash(corpus)
    check('generated content revision count matches approved parameter',len(corpus['revisions'])==args.revisions)
    entity_ids={e['id'] for e in corpus['entities']}
    check('every generated content revision references a generated entity',all(r['entity_id'] in entity_ids for r in corpus['revisions']))
    check('every generated revision has a positive revision number and supported locale',all(r['revision_number']>0 and r['locale'] in {'ru','en','de'} for r in corpus['revisions']))
    check('all returned public documents satisfy exact public predicate',all(public_eligible(d) for d in public_results))
    check('no Draft source is publicly served',all(d['publication_state']=='Published' for d in public_results))
    check('no non-Public visibility is publicly served',all(d['visibility']=='Public' for d in public_results))
    check('no stale source version is publicly served',all(d['is_current'] is True for d in public_results))
    check('all public source kinds are in finite approved set',all(d['source_kind'] in ALLOWED_PUBLIC_SOURCES for d in public_results))
    sample={'is_current':True}  # isolate the authorization oracle from random document freshness
    check('protected request denies when owner authorization is absent',not protected_eligible(sample,None))
    check('protected request denies when owner authorization is false',not protected_eligible(sample,False))
    check('protected request denies when owner decision is unknown',not protected_eligible(sample,'unknown'))
    check('protected request requires current source snapshot',not protected_eligible({**sample,'is_current':False},True))
    check('protected request can proceed only on explicit owner allow',protected_eligible(sample,True))
    base={'source_kind':'knowledge_entity','publication_state':'Published','visibility':'Public','is_current':True}
    mutations=[('unsupported source',{'source_kind':'admin.audit_event'}),('Draft',{'publication_state':'Draft'}),
               ('Retracted',{'publication_state':'Retracted'}),('Private',{'visibility':'Private'}),
               ('Restricted',{'visibility':'Restricted'}),('stale',{'is_current':False}),('missing visibility',{'visibility':None}),
               ('unknown publication state',{'publication_state':'Unknown'})]
    for label,delta in mutations: check('public oracle denies '+label,not public_eligible({**base,**delta}))
    return {'run':'P07-WORKLOAD-GROWTH-PROFILE-002','status':'PASS' if all(x['status']=='PASS' for x in checks) else 'FAIL',
            'environment':{'python':sys.version.split()[0],'database':'none; in-memory synthetic corpus'},
            'parameters':vars(args),'counts':{k:len(v) for k,v in corpus.items() if isinstance(v,list)},'corpus_sha256':corpus_hash,
            'public_documents_returned':len(public_results),'publication_state_distribution':dict(Counter(d['publication_state'] for d in docs)),
            'visibility_distribution':dict(Counter(d['visibility'] for d in docs)),
            'assertions':len(checks),'passed':sum(x['status']=='PASS' for x in checks),
            'failed':sum(x['status']=='FAIL' for x in checks),'checks':checks,
            'limitations':['Correctness smoke only; no latency/throughput benchmark or EXPLAIN.','No DB/search engine selected.','Protected authorization is delegated to an explicit owner-boundary boolean; no roles or capability matrix are modeled.','Generated counts are an owner-approved synthetic profile, not measured traffic, production capacity or an SLO.','The generator materializes the corpus in memory; this run measures corpus generation/validation only, not request latency or throughput.']}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('entities','relations','revisions','documents','users'): p.add_argument('--'+name,type=int,required=True)
    p.add_argument('--seed',type=int,required=True)
    a=p.parse_args()
    if any(getattr(a,n)<0 for n in ('entities','relations','revisions','documents','users')): p.error('counts must be nonnegative')
    if (a.relations>0 or a.revisions>0) and a.entities==0: p.error('relations and revisions require at least one entity')
    result=run(a)
    out=json.dumps(result,ensure_ascii=False,indent=2)
    (Path(__file__).with_name('workload-acl-run-002.json')).write_text(out+'\n',encoding='utf-8')
    print(out)
    raise SystemExit(0 if result['failed']==0 else 1)
