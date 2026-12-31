"""Exact per-owner source batch -> reviewed candidate CAS (not native QA or publication)."""
from __future__ import annotations
import argparse,copy,hashlib,json,os,pathlib,re,struct,subprocess,sys
P=pathlib.Path
# With normal repository layout import the unchanged, separate staging validator.
sys.path.insert(0,str(P(__file__).resolve().parents[1]))
import staging_candidats_001 as stage
from reserve_wave import WaveAudit,effective_inventory,tracked_equivalent,read_bounded,CSV,SUMMARY
from snapshot_batch import guard_repository
from snapshot_exclusions import snapshot,REF,REG,sha,KEY,BASE_EXCLUSIONS
from reservations import Git as WriteGit,apply,validate,OWNER
from claim_known_candidate import parse,require,external_output,MAIN
from reconcile_known_candidate import canonical,PIN,QA_PATH
from reconcile_superseded_known_candidate import regular_blob
from apply_reconciliation import without_registry
INPUT="aincrad.candidate-batch-input/1";MANIFEST="aincrad.candidate-batch-manifest/1";PROPOSAL="aincrad.candidate-batch-proposal/1"
TRONC="outils/plateau/interieurs_001_batch_tronc.py";TOOLKIT="outils/atelier3d/revision.json"

def check_input(x):
 require(type(x)is dict and set(x)=={'schema','owner','base_main','source_ref','tip','toolkit_pin','shared_commits','shared_paths','candidates'}and x['schema']==INPUT,'invalid exact candidate batch input')
 owner=x['owner'];require(isinstance(owner,str)and OWNER.fullmatch(owner)and owner not in ('unassigned','coordinateur'),'explicit producer owner required')
 require(all(isinstance(x[k],str)and PIN.fullmatch(x[k])for k in ('base_main','tip','toolkit_pin')),'exact SHA40 pins required')
 require(isinstance(x['source_ref'],str)and re.fullmatch(r'refs/heads/dot/interieurs001-batch-'+re.escape(owner)+r'-[a-z0-9][a-z0-9_-]{0,63}',x['source_ref']),'owner-specific batch branch required')
 shared=x['shared_commits'];paths=x['shared_paths'];cand=x['candidates'];require(isinstance(shared,list)and isinstance(paths,list)and len(shared)<=16 and len(paths)<=64 and all(isinstance(p,str)for p in paths)and len(set(paths))==len(paths),'invalid shared source declaration')
 for n in paths:
  pp=pathlib.PurePosixPath(n);require(not pp.is_absolute()and pp.as_posix()==n and '..'not in pp.parts and '\\'not in n and pp.parts[:2]==('outils','plateau')and pp.suffix in ('.py','.md'),'invalid shared source path')
 require(isinstance(cand,list)and 1<=len(cand)<=30,'1–30 candidates per chunk');keys=set();commits=[]
 for c in cand:
  require(type(c)is dict and set(c)=={'cle','commits'},'invalid candidate spec');key=c['cle'];require(isinstance(key,str)and KEY.fullmatch(key)and key.upper()not in BASE_EXCLUSIONS and key not in keys,'invalid duplicate/iconic candidate')
  keys.add(key);require(isinstance(c['commits'],list)and 1<=len(c['commits'])<=32,'candidate commit chain bound');commits.extend(c['commits'])
 allc=commits+shared;require(all(isinstance(c,str)and PIN.fullmatch(c)for c in allc)and len(set(allc))==len(allc)and len(allc)<=256,'unique complete commit pins required');require(x['tip']in allc,'tip must be a declared commit');return keys

def changed(repo,commit):
 rows=[]
 for line in stage.git(repo,'diff-tree','--no-commit-id','--name-status','--no-renames','-r',commit).splitlines():
  a,n=line.split('\t',1);require(a in ('A','M'),'shared commit adds/modifies only');rows.append(n)
 return rows

def local_guard(repo):
 require(not any(k in os.environ for k in ('GIT_DIR','GIT_COMMON_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_NAMESPACE')),'inherited repository environment refused');guard_repository(repo)

def build_manifest(repo,x,input_sha):
 keys=check_input(x);local_guard(repo);repo=P(repo).resolve();base=x['base_main'];tip=x['tip'];owner=x['owner']
 def ordinary(commit,n):
  require(stage.git(repo,'ls-tree',commit,'--',n).split()[:2]==['100644','blob'],'nonregular or executable source artifact: '+n)
 require(stage.revision(repo,base)==base and stage.revision(repo,tip)==tip,'missing exact source/base')
 require(subprocess.run(['git','-C',str(repo),'merge-base','--is-ancestor',base,tip],capture_output=True).returncode==0,'source tip not descended from base')
 actual=stage.git(repo,'rev-list','--reverse',base+'..'+tip).splitlines();declared=x['shared_commits']+[c for r in x['candidates']for c in r['commits']]
 require(set(actual)==set(declared)and len(actual)==len(declared),'undeclared or unrelated source commits')
 # Entire source branch is linear, every candidate chain remains individually stageable later.
 prev=base
 for c in actual:require(stage.git(repo,'rev-list','--parents','-n','1',c).split()==[c,prev],'source branch not exact linear chain');prev=c
 require(prev==tip,'source tip mismatch')
 ordinary(base,TOOLKIT);rev=parse(stage.git(repo,'show',base+':'+TOOLKIT,brut=True));require(rev.get('revision')==x['toolkit_pin'],'generation toolkit pin does not match exact base')
 shpaths=set(x['shared_paths']);touched=set();prefix='outils/plateau/batch_shared/'+owner+'/'
 for c in x['shared_commits']:
  names=changed(repo,c);require(names,'empty shared module commit');
  for n in names:
   require(n in shpaths and (n==TRONC or (n.startswith(prefix)and '/'not in n[len(prefix):]and pathlib.PurePosixPath(n).suffix in ('.py','.md'))),'unexpected shared module path')
   ordinary(c,n);touched.add(n)
 modules={}
 for n in sorted(shpaths):
  ordinary(tip,n);a=stage.blob(repo,tip,n);base_has=subprocess.run(['git','-C',str(repo),'cat-file','-e',base+':'+n],capture_output=True).returncode==0
  if base_has:ordinary(base,n);require(stage.blob(repo,base,n)==a,'existing shared module differs from exact base; version separately')
  else:require(n in touched,'new shared path not declared in a shared commit')
  modules[n]={**a,'present_in_base':base_has}
 if TRONC in shpaths or subprocess.run(['git','-C',str(repo),'cat-file','-e',tip+':'+TRONC],capture_output=True).returncode==0:
  require(TRONC in shpaths,'common trunk must be explicitly pinned in shared_paths')
 rows=[];occupied=set()
 for c in x['candidates']:
  a=stage.preflight_candidat(repo,base,c);require(a['statut']=='a_stager' and not a['presents'],'candidate already partly present in base')
  for n,v in a['artefacts'].items():
   ordinary(c['commits'][-1],n);ordinary(tip,n);require(n not in occupied and n not in shpaths,'artifact overlap');occupied.add(n);require(stage.blob(repo,tip,n)==v,'source tip differs from per-address commit: '+n)
  key=c['cle'];plan='jeu/monde/interieurs_001_additions/'+key+'.json';pr=parse(stage.git(repo,'show',tip+':'+plan,brut=True));require(isinstance(pr.get('parcours'),list)and pr['parcours'] and isinstance(pr.get('vues'),dict)and pr['vues'],'candidate source plan requires authored route and views')
  for n in a['artefacts']:
   if n.startswith('jeu/art/')and n.endswith('.glb'):
    raw=stage.git(repo,'show',tip+':'+n,brut=True);require(len(raw)>=20 and struct.unpack('<4sII',raw[:12])==(b'glTF',2,len(raw)) and struct.unpack('<I',raw[16:20])[0]==0x4e4f534a,'invalid GLB header: '+n)
  rows.append(a)
 # No hidden files at tip relative to pinned base, including deleted candidate paths.
 net=stage.git(repo,'diff','--name-status','--no-renames',base,tip).splitlines();allpaths=set()
 for line in net:
  status,n=line.split('\t',1);require(status in ('A','M')and n in occupied|touched,'unexpected net branch change');allpaths.add(n)
 require(occupied<=allpaths and touched<=allpaths,'declared artifacts not present in net diff')
 return {'schema':MANIFEST,'input_sha256':input_sha,'input':x,'candidates':rows,'shared_artifacts':modules,'toolkit_revision_blob':stage.blob(repo,base,TOOLKIT),'native_qa':False,'art_qa':False,'publication_autorisee':False,'scope':'exact authored source and GLB/plan/fiche provenance only; no construction replay or visual/native acceptance'}

def plan_candidate(g,inventory,manifest,manifest_sha,main,registry,refs_sha,events=None):
 require(type(manifest)is dict and manifest.get('schema')==MANIFEST and manifest.get('native_qa')is False and manifest.get('art_qa')is False and manifest.get('publication_autorisee')is False,'invalid batch manifest scope');x=manifest['input'];keys=check_input(x);owner=x['owner'];tip=x['tip'];source=x['source_ref'];inv,s,summary_sha,csv,summary=inventory;require(keys<=inv,'outside inventory');require(all(isinstance(k,str)and PIN.fullmatch(k)for k in (main,registry))and isinstance(refs_sha,str)and re.fullmatch('[0-9a-f]{64}',refs_sha),'exact review pins required')
 digest,before=g.heads();require(digest==refs_sha and before.get(MAIN)==main and before.get(REF)==registry and before.get(source)==tip,'main, registry or exact source head stale')
 require(stage.git(P(g.repo),'merge-base',x['base_main'],main)==x['base_main'],'candidate base not ancestral to current main')
 require(tracked_equivalent(csv,g.file(main,CSV))and tracked_equivalent(summary,g.file(main,SUMMARY)),'inventory tracked main mismatch');i,b,report=snapshot(g,inv,s);require(set(i)==inv and report['main_pin']==main and report['registry_pin']==registry and report['refs_sha256']==refs_sha,'snapshot pins differ')
 qa=parse(g.file(main,QA_PATH));require(isinstance(qa.get('validations'),dict)and not keys&{k.lower()for k in qa['validations']},'already QA validated')
 require(not keys&g.fragments(main),'candidate already main')
 for key in keys:
  ev=report['candidate_ref_evidence'].get(key,[]);require(ev==[[source,tip]],'candidate branch missing or competing: '+key)
 conflicts=g.artifact_conflicts(before,keys);require(set(conflicts)==keys and all(r[0]==source and r[1]==tip for k in conflicts for r in conflicts[k]),'missing or competing candidate artifacts')
 regular_blob(g,registry,REG);require(g.run('ls-tree','--name-only',registry).decode().splitlines()==[REG],'registry tree unexpected');d=parse(g.file(registry,REG));validate(d);require(set(d['entries'])<=inv,'registry outside inventory');result=copy.deepcopy(d)
 if events is not None:require(type(events)is dict and set(events)==keys,'reviewed event scope differs')
 used={v.get('nonce')for e in d['entries'].values()for v in e['history']if isinstance(v,dict)and isinstance(v.get('nonce'),str)};evout={};reason='authored candidate batch '+manifest_sha
 for key in sorted(keys):
  e=d['entries'].get(key);require(e and e['status']=='reserved'and e['owner']==owner and e['pin']is None,'not exact active reserved producer: '+key)
  apply(result,key,owner,'candidate',pin=tip,reason=reason,inventory=inv);f=result['entries'][key]['history'][-1];a=f if events is None else events[key]
  require(type(a)is dict and set(a)==set(f)and canonical({k:v for k,v in a.items()if k not in ('nonce','utc_ns')})==canonical({k:v for k,v in f.items()if k not in ('nonce','utc_ns')}),'reviewed event facts differ')
  require(type(a['utc_ns'])is int and a['utc_ns']>0 and isinstance(a['nonce'],str)and re.fullmatch('[0-9a-f]{32}',a['nonce'])and a['nonce']not in used,'invalid or duplicate event identity');used.add(a['nonce']);result['entries'][key]['history'][-1]=a;evout[key]=a
 validate(result);require(g.heads()==(digest,before),'refs drift during candidate review')
 return {'schema':PROPOSAL,'dry_run_only':True,'coordinator':'coordinateur','main_pin':main,'baseline_registry_pin':registry,'refs_sha256':refs_sha,'manifest_sha256':manifest_sha,'manifest':manifest,'inventory_sha256':s['inventory_sha256'],'inventory_source_commit':s['source_commit'],'inventory_summary_sha256':summary_sha,'snapshot_sha256':sha(canonical(report)),'registry_before_sha256':sha(canonical(d)),'events':evout,'proposed_registry':result}

def apply_candidate(audit,writer,inventory,manifest,manifest_sha,raw,proposal_sha,main,registry,refs_sha,confirm=False):
 require(confirm is True,'explicit coordinator approval and protected FF ref required');require(sha(raw)==proposal_sha,'reviewed proposal SHA mismatch');d=parse(raw);require(d.get('dry_run_only')is True,'strict boolean dry proposal required');digest,before=audit.heads();require(digest==refs_sha and before.get(MAIN)==main and before.get(REF)==registry,'approved refs stale')
 fresh=plan_candidate(audit,inventory,manifest,manifest_sha,main,registry,refs_sha,d.get('events'));require(canonical(d)==canonical(fresh),'proposal altered registry/history/facts or other key');require(audit.heads()==(digest,before),'refs drift before commit');commit=writer.make(registry,d['proposed_registry']);require(isinstance(commit,str)and PIN.fullmatch(commit),'invalid local commit');require(audit.run('show','-s','--format=%P',commit).decode().strip()==registry,'local parent mismatch');require(audit.run('ls-tree','--name-only',commit).decode().splitlines()==[REG],'local tree mismatch');regular_blob(audit,commit,REG);require(canonical(parse(audit.file(commit,REG)))==canonical(d['proposed_registry']),'local registry mismatch');require(audit.heads()==(digest,before),'refs drift before CAS')
 try:push=writer.publish(commit)
 except (ValueError,OSError,RuntimeError,subprocess.SubprocessError)as e:raise ValueError('push uncertain, no retry')from e
 try:
  tip,observed=writer.read();require(isinstance(tip,str)and PIN.fullmatch(tip),'registry missing');require(tip==commit or writer.run('merge-base','--is-ancestor',commit,tip,check=False).returncode==0,'CAS ancestry not verified');regular_blob(audit,tip,REG);actual=parse(audit.file(tip,REG));require(canonical(actual)==canonical(observed),'observed registry mismatch');require(all(canonical(actual['entries'].get(k))==canonical(d['proposed_registry']['entries'][k])for k in d['events']),'candidate target changed after CAS');
  if tip==commit:require(canonical(actual)==canonical(d['proposed_registry']),'whole registry mismatch')
  dig2,after=audit.heads();require(after.get(REF)==tip,'registry drift during postcheck')
 except (ValueError,OSError,RuntimeError,KeyError,AttributeError,TypeError,subprocess.SubprocessError)as e:raise ValueError('CAS uncertain/concurrent advance; no retry: '+str(e))from e
 return {'applied_registry_verified':True,'commit':commit,'verified_registry_tip':tip,'descendant_observed':tip!=commit,'only_registry_ref_changed':without_registry(after)==without_registry(before),'owner':manifest['input']['owner'],'source_ref':manifest['input']['source_ref'],'source_tip':manifest['input']['tip'],'count':len(d['events']),'manifest_sha256':manifest_sha,'keys':sorted(d['events']),'post_refs_sha256':dig2,'transport_recovered':push.returncode!=0,'retry_authorized':False,'native_qa':False,'art_qa':False,'publication_autorisee':False}

def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--repo',type=P,required=True);a.add_argument('--remote',default='origin');a.add_argument('--mode',choices=('manifest','dry','apply'),required=True);a.add_argument('--input',type=P,required=True);a.add_argument('--expected-input-sha256',required=True);a.add_argument('--out',type=P,required=True)
 for n in ('main','registry','expected-refs-sha256','expected-manifest-sha256','expected-proposal-sha256'):a.add_argument('--'+n)
 for n in ('inventory-csv','inventory-summary','manifest','proposal'):a.add_argument('--'+n,type=P)
 a.add_argument('--confirm-coordinator-apply',action='store_true');x=a.parse_args()
 try:
  r=read_bounded(x.input,256*1024);require(sha(r)==x.expected_input_sha256,'input SHA mismatch');inp=parse(r);local_guard(x.repo)
  # Local immutable object checks can be slower than the bounded live read; do them before opening live reader.
  manifest=build_manifest(x.repo,inp,x.expected_input_sha256)
  if x.mode=='manifest':
   # Use read-only AuditGit for path classification, no remote access in this mode.
   from snapshot_exclusions import Git
   out=external_output(Git(x.repo,x.remote),x.out);require(out.parent.is_dir()and not out.exists(),'fresh exclusive external output');result=manifest
  else:
   require(x.manifest is not None and x.expected_manifest_sha256 and x.inventory_csv is not None and x.inventory_summary is not None,'exact manifest/inventory required');raw_m=read_bounded(x.manifest,16*1024*1024);require(sha(raw_m)==x.expected_manifest_sha256 and canonical(parse(raw_m))==canonical(manifest),'manifest differs from fresh source')
   inv=effective_inventory(x.inventory_csv,x.inventory_summary)
   with WaveAudit(x.repo,x.remote)as g:
    out=external_output(g,x.out);require(out.parent.is_dir()and not out.exists(),'fresh exclusive external output')
    if x.mode=='dry':require(not x.confirm_coordinator_apply and x.proposal is None,'unexpected apply fields');result=plan_candidate(g,inv,manifest,x.expected_manifest_sha256,x.main,x.registry,x.expected_refs_sha256)
    else:require(x.proposal is not None and x.expected_proposal_sha256,'reviewed proposal required');result=apply_candidate(g,WriteGit(x.repo,x.remote),inv,manifest,x.expected_manifest_sha256,read_bounded(x.proposal,64*1024*1024),x.expected_proposal_sha256,x.main,x.registry,x.expected_refs_sha256,x.confirm_coordinator_apply)
  try:
   with out.open('x',encoding='utf8',newline='\n')as f:json.dump(result,f,indent=2,ensure_ascii=False,allow_nan=False);f.write('\n')
  except OSError as e:
   if x.mode=='apply':print(json.dumps(result));raise ValueError('verified outcome above but receipt write failed; no retry')from e
   raise
  print(json.dumps({'mode':x.mode,'output_sha256':sha(out.read_bytes()),'count':len(inp['candidates']),'result':result if x.mode=='apply'else None},indent=2));return 0 if x.mode!='apply' or result['only_registry_ref_changed']and not result['descendant_observed']else 3
 except (ValueError,TypeError,KeyError,OSError,RuntimeError,AttributeError,subprocess.SubprocessError)as e:a.exit(2,'candidate batch refused/uncertain: '+str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
