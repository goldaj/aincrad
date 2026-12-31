"""Prepare two local publication commits from actual isolated independent QA. Never pushes.
Explicit --appliquer, output journal outside the worktree, fail closed on unknown edits.
"""
from pathlib import Path
from collections import Counter
from contextlib import contextmanager
import argparse,csv,hashlib,io,json,os,re,subprocess,sys,uuid
DOCS=('jeu/monde/interieurs_001_validation.json','docs/plateau/essais.md','docs/plateau/passages.md','docs/journal/README.md')
INV=('docs/cartes/001-v2/donnees/interieurs_ordinaires.csv','docs/cartes/001-v2/donnees/interieurs_ordinaires-summary.json')
SCHEMA='aincrad.publication_locale_001/1'

def require(ok,msg):
    if not ok:raise ValueError(msg)
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(Path(p).read_bytes())
def store(p,data):
    tmp=p.with_name(p.name+'.'+uuid.uuid4().hex+'.tmp');tmp.write_bytes((json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode());os.replace(tmp,p)
def git(repo,*args,raw=False):
    data=subprocess.check_output(['git','-c','gc.auto=0','-c','maintenance.auto=false','-C',str(repo),*args]);return data if raw else data.decode('utf-8').strip()
def head(repo):return git(repo,'rev-parse','HEAD')
def status(repo):
    lines=git(repo,'status','--porcelain=v1','-z','--untracked-files=all',raw=True).split(b'\0');out={}
    for line in lines:
        if not line:continue
        require(len(line)>3 and line[:2] in (b' M',b'M ',b'MM'),'unexpected worktree change: '+repr(line))
        out[line[3:].decode('utf-8')]=line[:2].decode()
    return out

def paths_ok(repo,paths):
    require(len(paths)==len(set(paths)),'duplicate publication paths')
    for name in paths:
        p=repo/name;require(p.is_file() and p.resolve().is_relative_to(repo) and not p.is_symlink(),'invalid publication file '+name)
        require(bool(git(repo,'ls-files','--',name)),'untracked publication file '+name)

def bytes_map(repo,paths):return {p:{'sha256':sha(repo/p),'blob':git(repo,'hash-object','--path='+p,p)} for p in paths}
def confirm_commit(repo,commit,parent,expected):
    require(git(repo,'rev-list','--parents','-n','1',commit).split()==[commit,parent],'publication commit has wrong parent')
    git(repo,'-c','core.whitespace=cr-at-eol','diff','--check',parent,commit)
    changed=set(git(repo,'diff-tree','--no-commit-id','--name-only','-r',commit).splitlines());require(changed==set(expected),'unexpected files in publication commit')
    require(all(git(repo,'rev-parse',commit+':'+p)==data['blob'] for p,data in expected.items()),'publication blob bytes changed')
    require(not status(repo),'post-commit worktree not clean')

def commit_expected(repo,parent,expected,message):
    if head(repo)!=parent:
        confirm_commit(repo,head(repo),parent,expected);return head(repo)
    require(set(status(repo))==set(expected) and bytes_map(repo,expected)==expected,'working files mismatch expected post-apply snapshot')
    git(repo,'add','--',*expected)
    require(set(git(repo,'diff','--cached','--name-only').splitlines())==set(expected),'unexpected staged files')
    git(repo,'-c','core.whitespace=cr-at-eol','diff','--cached','--check')
    git(repo,'-c','user.name=Eclaire','-c','user.email=goldaj@users.noreply.github.com','commit','-m',message)
    c=head(repo);confirm_commit(repo,c,parent,expected);return c

@contextmanager
def exclusive(folder):
    p=folder/'publication.lock'
    with p.open('a+b') as f:
        if f.tell()==0:f.write(b'0');f.flush()
        f.seek(0)
        if os.name=='nt':
            import msvcrt
            msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
        else:
            import fcntl
            fcntl.flock(f.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
        try:yield
        finally:
            f.seek(0)
            if os.name=='nt':msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)
            else:fcntl.flock(f.fileno(),fcntl.LOCK_UN)

def rows(path):
    with path.open(encoding='utf-8',newline='') as f:
        r=list(csv.DictReader(f));d={x['origin']:x for x in r}
    require(len(r)==len(d),'duplicate inventory origins');return d

def validate_inventory(repo,docs_commit,cle,old_csv,old_sum,new_csv,new_sum,record):
    a,b=rows(old_csv),rows(new_csv);o,n=read(old_sum),read(new_sum);k=cle.upper()
    require(o['inventory_sha256']==sha(old_csv) and n['inventory_sha256']==sha(new_csv),'inventory CSV hashes inconsistent')
    require(set(a)==set(b) and k in a and {x for x in a if a[x]!=b[x]}=={k},'inventory changed other addresses or scope')
    changes={f for f in a[k] if a[k][f]!=b[k][f]};require(changes<={'status','qa_status','existing_key','existing_entrance_id','entry_source','plan_sha256'},'inventory changed geometry or immutable address')
    require(a[k]['qa_status']!='qa_valide' and b[k]['qa_status']==b[k]['status']=='qa_valide' and b[k]['existing_key']==cle and b[k]['plan_sha256']==record['plan_sha256'],'inventory target status/plan inconsistent')
    require(n['source_commit']==docs_commit and n['qa_registry_sha256']==sha(repo/DOCS[0]) and n['baseline_origins_sha256']==o['baseline_origins_sha256'],'inventory source/QA/baseline mismatch')
    scope=[r for r in b.values() if r['status']!='hors_perimetre_existant'];counts=Counter(r['status'] for r in scope)
    require(n['scope_candidates']==o['scope_candidates']==len(scope) and n['completed_ordinary']==o['completed_ordinary']+1==sum(r['qa_status']=='qa_valide' for r in scope),'inventory count mismatch')
    require(n['by_status']==dict(counts) and n['awaiting_qa']==sum(r['qa_status']=='a_controler' for r in scope) and n['candidates']==counts['a_faire'],'inventory counters inconsistent')
    # Independently rehash every tracked source asserted by the inventory tool.
    require({DOCS[0],f'jeu/monde/interieurs_001_additions/{cle}.json'}<=set(n['source_sha256']),'inventory source manifest incomplete')
    for p,d in n['source_sha256'].items():
        src=repo/p;require(src.resolve().is_relative_to(repo) and src.is_file() and d['tracked_at_ref'] and sha(src)==d['sha256_worktree'],'inventory source altered '+p)
        raw=git(repo,'show',docs_commit+':'+p,raw=True);require(hashlib.sha256(raw).hexdigest()==d['sha256_git'],'inventory source git mismatch '+p)
    return {'completed':n['completed_ordinary'],'scope':n['scope_candidates'],'row':b[k],'csv_sha256':sha(new_csv),'summary_sha256':sha(new_sum)}

def run_cmd(cmd,folder,label,cwd):
    p=subprocess.run(cmd,cwd=cwd,capture_output=True,check=False,env=dict(os.environ,PYTHONIOENCODING="utf-8",PYTHONUTF8="1"));(folder/(label+'.stdout.log')).write_bytes(p.stdout);(folder/(label+'.stderr.log')).write_bytes(p.stderr)
    require(p.returncode==0 and not p.stderr,'command failed or stderr: '+label);return json.loads(p.stdout)

def spec_for(a):
    repo=a.repo.resolve(strict=True);qa=a.qa.resolve(strict=True);reg=a.regression.resolve(strict=True);state=a.state.resolve();cle=a.cle
    require(re.fullmatch(r'(?:e[0-9]{5}|[rl][0-9]{4})',cle) and cle!=a.regression_cle,'invalid publication/regression key')
    require(repo not in state.parents and repo!=state and qa not in state.parents and qa!=state and reg not in state.parents and reg!=state,'external state folder required')
    branch=git(repo,'branch','--show-current');prefix='dot/interieurs001-qa-pub-'+cle
    require(branch==prefix or (a.mode=='initial' and re.fullmatch(re.escape(prefix)+r'-initial-[a-z0-9][a-z0-9-]{0,31}',branch)), 'publication requires exact dedicated address/retry branch')
    plan=read(qa/'plan.json');require(re.fullmatch('[0-9a-f]{40}',a.expected_head) and plan['cles']==[cle] and plan['commit']==a.expected_head and Path(plan['repo']).resolve()==repo,'QA plan/expected head/worktree mismatch')
    require(re.fullmatch('[0-9a-f]{40}',a.base_main) and git(repo,'rev-parse','origin/main')==a.base_main,'local remote main changed; re-stage explicitly')
    require(git(repo,'merge-base',a.expected_head,a.base_main)==a.base_main,'QA head not descended from base main')
    docs=(*DOCS,a.fiche);paths_ok(repo,(*docs,*INV));require(cle in Path(a.fiche).stem.lower() and a.fiche.startswith('docs/') and (repo/a.fiche).resolve().relative_to(repo).as_posix()==a.fiche,'invalid fiche')
    review=a.review.resolve(strict=True);resume=a.resume.resolve(strict=True);require(sha(review)==a.review_sha,'review hash mismatch')
    pinputs=[qa/'plan.json',qa/'rapport.json',review,resume,reg/'sortie.log',reg/'erreurs.log']
    proof=a.regression_proof_sha
    if a.mode=='initial' or proof:
        require(proof and sha(reg/'recu-regression.json')==proof,'prospective regression proof required')
        pinputs += [reg/'recu-regression.json',reg/'plan-regression.json',reg.with_name(reg.name+'-plan-regression.json')]
    cmd=[sys.executable,'-B',str(repo/'outils/plateau/finaliser_maison_001.py'),'--repo',str(repo),'--qa',str(qa),'--cle',cle,'--review',str(review),'--review-sha',a.review_sha,'--regression',str(reg),'--regression-cle',a.regression_cle,'--regression-n',str(a.regression_n),'--fiche',a.fiche,'--resume',str(resume),'--mode',a.mode]
    if proof:cmd+=['--regression-proof-sha',proof]
    return repo,state,docs,{'format':SCHEMA,'repo':str(repo),'cle':cle,'base_main':a.base_main,'head_qa':a.expected_head,'mode':a.mode,'branch':branch,'finalizer':cmd,'inputs':{str(x):sha(x) for x in pinputs},'tools':{p:sha(repo/p) for p in ('outils/plateau/finaliser_maison_001.py','outils/plateau/inventaire_001.py')}}

def orchestrate(a):
    repo,state,docs,spec=spec_for(a);manifest=state/'etat.json'
    if not state.exists():state.mkdir(parents=True,exist_ok=False)
    with exclusive(state):
        if manifest.exists():
            s=read(manifest);require(s['spec']==spec,'publication state inputs changed')
        else:
            require(head(repo)==a.expected_head and not status(repo),'initial worktree not clean at QA HEAD')
            require(set(x.name for x in state.iterdir())=={'publication.lock'},'state directory already contains unrelated data')
            for i,p in enumerate(INV):(state/f'inventory-before-{i}').write_bytes((repo/p).read_bytes())
            (state/'validation-before.json').write_bytes((repo/DOCS[0]).read_bytes())
            s={'spec':spec,'phase':'start','before_docs':bytes_map(repo,docs),'before_inventory':bytes_map(repo,INV)};store(manifest,s)
        def save(phase,**more):s.update(phase=phase,**more);store(manifest,s)
        if s['phase']=='start':
            require(head(repo)==a.expected_head and not status(repo),'dirty before dry run')
            dry=run_cmd(spec['finalizer'],state,'dry',repo);require(dry['dry_run'] is True and dry['mode_controle']==a.mode,'finalizer dry response wrong');save('dry_ok',dry=dry)
        if not a.appliquer:return {'phase':s['phase'],'dry':s['dry'],'push':False}
        if s['phase'] in ('dry_ok','docs_applying'):
            require(head(repo)==a.expected_head and not status(repo) and bytes_map(repo,docs)==s['before_docs'],'partial docs application not attested; preserve and inspect worktree')
            save('docs_applying');applied=run_cmd(spec['finalizer']+['--appliquer'],state,'apply',repo);require(applied['dry_run'] is False and applied['record']==s['dry']['record'] and applied['anchor']==s['dry']['anchor'] and applied['count_after']==s['dry']['count_after'],'apply differs from dry result')
            require(set(status(repo))==set(docs),'unexpected docs after apply')
            require(sha(state/'validation-before.json')==s['before_docs'][DOCS[0]]['sha256'],'baseline validation altered')
            expected=read(state/'validation-before.json');require(a.cle.upper() not in expected['validations'],'already validated before publication');expected['validations'][a.cle.upper()]=s['dry']['record'];require(read(repo/DOCS[0])==expected,'validation registry is not exact single-address addition')
            save('docs_applied',docs_after=bytes_map(repo,docs))
        if s['phase']=='docs_applied':
            c=commit_expected(repo,a.expected_head,s['docs_after'],'Validate ordinary interior '+a.cle.upper());save('docs_committed',docs_commit=c)
        if s['phase']=='docs_committed':
            require(head(repo)==s['docs_commit'] and not status(repo),'dirty after docs commit')
            require(all(sha(state/f'inventory-before-{i}')==s['before_inventory'][p]['sha256'] for i,p in enumerate(INV)),'baseline inventory altered')
            dest=state/('inventory-'+uuid.uuid4().hex);cmd=[sys.executable,'-B',str(repo/'outils/plateau/inventaire_001.py'),'--repo',str(repo),'--sortie',str(dest),'--ref',s['docs_commit']];run_cmd(cmd,state,'inventory',repo)
            result=validate_inventory(repo,s['docs_commit'],a.cle,state/'inventory-before-0',state/'inventory-before-1',dest/'candidates_001.csv',dest/'summary_001.json',s['dry']['record']);require(result['completed']==s['dry']['count_after'],'validated count differs from finalizer');save('inventory_generated',inventory=str(dest),inventory_result=result)
        if s['phase']=='inventory_generated':
            dest=Path(s['inventory']);generated=[dest/'candidates_001.csv',dest/'summary_001.json'];require(head(repo)==s['docs_commit'] and set(status(repo))<=set(INV),'unexpected changes during inventory copy')
            require([sha(p) for p in generated]==[s['inventory_result']['csv_sha256'],s['inventory_result']['summary_sha256']],'inventory generated files altered')
            for p,new in zip(INV,generated):
                require(sha(repo/p) in (s['before_inventory'][p]['sha256'],sha(new)),'unknown inventory edits '+p)
                (repo/p).write_bytes(new.read_bytes())
            require(set(status(repo))==set(INV),'inventory commit exact scope required');save('inventory_applied',inventory_after=bytes_map(repo,INV))
        if s['phase']=='inventory_applied':
            c=commit_expected(repo,s['docs_commit'],s['inventory_after'],'Refresh ordinary interior inventory after '+a.cle.upper());save('complete',inventory_commit=c)
        require(s['phase']=='complete','unexpected publication state');confirm_commit(repo,s['docs_commit'],a.expected_head,s['docs_after']);confirm_commit(repo,s['inventory_commit'],s['docs_commit'],s['inventory_after']);require(head(repo)==s['inventory_commit'],'publication head moved')
        require(all(sha(Path(path))==h for path,h in spec['inputs'].items()),'publication evidence changed during operation')
        result={'format':SCHEMA,'qa_head':a.expected_head,'base_main':a.base_main,'docs_commit':s['docs_commit'],'inventory_commit':s['inventory_commit'],'inventory_result':s['inventory_result'],'review_sha':a.review_sha,'regression_proof_sha':a.regression_proof_sha,'inputs':spec['inputs'],'logs_sha256':{p.name:sha(p) for p in state.glob('*.log')},'push':False,'fusion_autorisee':False};store(state/'publication-proof.json',result);return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('repo','qa','state','review','regression','resume'):p.add_argument('--'+name,type=Path,required=True)
    for name in ('cle','expected-head','base-main','review-sha','regression-cle','fiche'):p.add_argument('--'+name,required=True)
    p.add_argument('--regression-n',type=int,required=True);p.add_argument('--regression-proof-sha');p.add_argument('--mode',choices=('initial','rejeu'),default='initial');p.add_argument('--appliquer',action='store_true');a=p.parse_args()
    try:print(json.dumps(orchestrate(a),ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,TypeError,KeyError,subprocess.SubprocessError) as e:print(e,file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
