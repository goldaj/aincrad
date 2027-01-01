"""Coordinator-only atomic group reservations, reviewed dry then one normal FF CAS.
No automatic publication or QA. No adoption on real refs until independently reviewed.
"""
from __future__ import annotations
import argparse,copy,hashlib,json,pathlib,re,subprocess,os
from snapshot_exclusions import snapshot,REF,REG,FRAG,BASE_EXCLUSIONS,sha,KEY
from snapshot_batch import BatchTreeGit
from reservations import Git as WriteGit,apply,validate,OWNER
from claim_known_candidate import parse,require,external_output,inventory_proof,MAIN
from reconcile_known_candidate import canonical,PIN,QA_PATH
from reconcile_superseded_known_candidate import regular_blob
from apply_reconciliation import without_registry
P=pathlib.Path
SCHEMA="aincrad.reserve-wave-proposal/1";SPEC="aincrad.reserve-wave-spec/1"
CSV="docs/cartes/001-v2/donnees/interieurs_ordinaires.csv";SUMMARY="docs/cartes/001-v2/donnees/interieurs_ordinaires-summary.json"
ROOTS=("jeu/art/interieurs_001","outils/plateau","sources/plateau","docs/atelier")

def spec_check(spec):
 require(type(spec)is dict and set(spec)=={"schema","reason","batches"} and spec["schema"]==SPEC,"invalid exact wave spec")
 reason=spec["reason"];require(isinstance(reason,str)and reason.strip() and len(reason)<=512,"explicit bounded reason required")
 batches=spec["batches"];require(isinstance(batches,list)and 1<=len(batches)<=4,"one to four lane batches")
 owners=set();keys=set();parts=[];assign={}
 for b in batches:
  require(type(b)is dict and set(b)=={"owner","partition","keys"},"invalid batch fields")
  owner=b["owner"];require(isinstance(owner,str)and OWNER.fullmatch(owner)and owner not in ("unassigned","coordinateur")and owner not in owners,"unique explicit producer owner required");owners.add(owner)
  part=b["partition"];require(type(part)is dict and set(part)=={"prefix","first","last"},"invalid partition fields");prefix=part["prefix"];first,last=part["first"],part["last"]
  require(prefix in ("e","r","l")and type(first)is int and type(last)is int and 0<=first<=last<=(99999 if prefix=="e"else 9999),"invalid partition range")
  require(all(prefix!=x or last<lo or first>hi for x,lo,hi in parts),"overlapping lane partitions");parts.append((prefix,first,last))
  kk=b["keys"];require(isinstance(kk,list)and 10<=len(kk)<=30,"batch requires 10–30 addresses")
  for key in kk:
   require(isinstance(key,str)and KEY.fullmatch(key)and key[0]==prefix and first<=int(key[1:])<=last,"key outside exact partition")
   require(key not in keys and key.upper()not in BASE_EXCLUSIONS,"duplicate or iconic key");keys.add(key);assign[key]=owner
 require(len(keys)<=120,"wave exceeds 120 addresses")
 return assign

def effective_inventory(csv,summary):
 inv,s,summary_sha=inventory_proof(csv,summary);raw_csv=csv.read_bytes();raw_summary=summary.read_bytes()
 require(sha(raw_csv)==s["inventory_sha256"]and sha(raw_summary)==summary_sha,"inventory bytes changed")
 return inv,s,summary_sha,raw_csv,raw_summary

def tracked_equivalent(actual,canonical_git):
 # Only exact Git bytes or systematic LF→CRLF as documented for the inventory.
 return actual==canonical_git or (b"\r\n"not in canonical_git and actual==canonical_git.replace(b"\n",b"\r\n"))

def matching_keys(root,name,keys):
 name=name.lower();result=set()
 # Each exact native asset/source name; docs/atelier may use nested fiches.
 if root==ROOTS[0]:m=re.fullmatch(r"((?:e\d{5}|[rl]\d{4}))(?:_series)?\.glb(?:\.import)?",name)
 elif root==ROOTS[1]:m=re.fullmatch(r"(?:interieur_|fabriquer_)((?:e\d{5}|[rl]\d{4}))\.py",name) or re.fullmatch(r"((?:e\d{5}|[rl]\d{4}))_blueprint\.json",name)
 elif root==ROOTS[2]:m=re.search(r"((?:e\d{5}|[rl]\d{4}))\.blend$",name)
 else:
  m=re.fullmatch(r"((?:e\d{5}|[rl]\d{4}))-audit-(?:avant|apres|contract)\.json",name)
  if name.endswith('.md'):result.update(re.findall(r"(?<![a-z0-9])(?:e\d{5}|[rl]\d{4})(?![a-z0-9])",name[:-3]))
 if m:result.add(m.group(1))
 return result&keys

class WaveWriter(WriteGit):
 def __init__(self,audit):
  super().__init__(audit.repo,audit.remote)
  self.reader=audit.reader
 def run(self,*args,**kw):
  if args and args[0] in ("push","ls-remote","fetch"):
   with self.reader.network_wait():
    return super().run(*args,timeout=30,**kw)
  return super().run(*args,**kw)

class WaveAudit(BatchTreeGit):
 def __init__(self,repo,remote="origin",*,separate_network=False):
  require(not any(k in os.environ for k in ("GIT_DIR","GIT_COMMON_DIR","GIT_WORK_TREE","GIT_INDEX_FILE","GIT_NAMESPACE")),"inherited repository environment refused")
  super().__init__(repo,remote)
  self.separate_network=separate_network
 def run(self,*args,data=None):
  if self.separate_network and args==("ls-remote","--heads",self.remote):
   with self.reader.network_wait():
    return super().run(*args,data=data)
  return super().run(*args,data=data)
 def writer(self):
  return WaveWriter(self) if self.separate_network else WriteGit(self.repo,self.remote)
 def artifact_conflicts(self,refs,keys):
  # Snapshot already checks fragment trees + branch names; this also blocks
  # orphan candidate artefacts on generic branch names even without a fragment.
  cache={};found={};limit=0
  for ref,pin in sorted(refs.items()):
   if ref==REF:continue
   for root in ROOTS:
    item=self.reader.path(pin,root,missing_ok=True)
    if item is None:continue
    mode,oid=item;require(mode in (b"40000",b"040000"),"non-tree candidate root")
    ck=(root,oid)
    if ck not in cache:
     hits=set();stack=[oid];seen=set()
     while stack:
      tree=stack.pop()
      if tree in seen:continue
      seen.add(tree)
      for raw,(m,child) in self.reader.tree(tree):
       limit+=1;require(limit<=2000000,"artifact scan budget exceeded")
       if m in (b"40000",b"040000"):
        if root==ROOTS[3]:stack.append(child)
        continue
       try:name=raw.decode('utf8')
       except UnicodeDecodeError:
        require(not any(key.encode() in raw.lower() for key in keys),"undecodable potentially matching artifact name")
        continue
       hits|=matching_keys(root,name,keys)
     cache[ck]=hits
    for key in cache[ck]:found.setdefault(key,[]).append([ref,pin,root])
  return found

def plan_wave(g,inventory,spec,spec_sha,main,registry,refs_sha,events=None):
 assign=spec_check(spec);keys=set(assign);require(all(isinstance(x,str)and PIN.fullmatch(x)for x in (main,registry)),"exact main and registry pins required")
 require(isinstance(refs_sha,str)and re.fullmatch('[0-9a-f]{64}',refs_sha),"exact all-heads digest required")
 inv,s,summary_sha,raw_csv,raw_summary=inventory;require(keys<=inv,"wave outside scoped inventory")
 digest,before=g.heads();require(digest==refs_sha and before.get(MAIN)==main and before.get(REF)==registry,"approved main/registry/refs stale")
 require(tracked_equivalent(raw_csv,g.file(main,CSV))and tracked_equivalent(raw_summary,g.file(main,SUMMARY)),"inventory differs from exact main tracked bytes")
 i,b,report=snapshot(g,inv,s);require(set(i)==inv and report["main_pin"]==main and report["registry_pin"]==registry and report["refs_sha256"]==refs_sha,"snapshot pins differ")
 require(not keys&set(b),"blocked addresses: "+str(sorted(keys&set(b))))
 qa=parse(g.file(main,QA_PATH));require(isinstance(qa.get("validations"),dict),"invalid main QA registry")
 require(not keys&{k.lower()for k in qa['validations']},"already QA validated")
 conflicts=g.artifact_conflicts(before,keys);require(not conflicts,"orphan or published candidate artefacts: "+str(sorted(conflicts)))
 regular_blob(g,registry,REG);require(g.run("ls-tree","--name-only",registry).decode().splitlines()==[REG],"registry tree unexpected")
 d=parse(g.file(registry,REG));validate(d);require(set(d['entries'])<=inv,"registry outside inventory")
 result=copy.deepcopy(d);out_events={};used={v.get('nonce')for e in d['entries'].values()for v in e['history']if isinstance(v,dict)and isinstance(v.get('nonce'),str)}
 if events is not None:require(type(events)is dict and set(events)==keys,"reviewed event scope differs")
 for key,owner in sorted(assign.items()):
  apply(result,key,owner,'reserve',reason=spec['reason'],inventory=inv)
  generated=result['entries'][key]['history'][-1]
  if events is not None:
   e=events[key];require(type(e)is dict and set(e)==set(generated)and canonical({k:v for k,v in e.items()if k not in ('utc_ns','nonce')})==canonical({k:v for k,v in generated.items()if k not in ('utc_ns','nonce')}),"reviewed event facts differ")
  else:e=generated
  require(type(e['utc_ns'])is int and e['utc_ns']>0 and isinstance(e['nonce'],str)and re.fullmatch('[0-9a-f]{32}',e['nonce'])and e['nonce']not in used,"invalid or reused event identity")
  used.add(e['nonce']);result['entries'][key]['history'][-1]=e;out_events[key]=e
 validate(result);require(g.heads()==(digest,before),"refs drift during wave review")
 return {'schema':SCHEMA,'dry_run_only':True,'coordinator':'coordinateur','main_pin':main,'baseline_registry_pin':registry,'refs_sha256':refs_sha,'spec_sha256':spec_sha,'spec':spec,'inventory_source_commit':s['source_commit'],'inventory_sha256':s['inventory_sha256'],'inventory_summary_sha256':summary_sha,'inventory_count':len(inv),'blocked_count':len(b),'blocked_sha256':sha(canonical(b)),'snapshot_sha256':sha(canonical(report)),'registry_before_sha256':sha(canonical(d)),'events':out_events,'proposed_registry':result}

def apply_wave(audit,writer,inventory,spec,spec_sha,raw,proposal_sha,main,registry,refs_sha,confirm=False):
 require(confirm is True,"coordinator explicit approval and no-rewind/no-delete/no-force attestation required")
 require(sha(raw)==proposal_sha,"reviewed proposal SHA mismatch");d=parse(raw);require(d.get('dry_run_only')is True,"strict boolean dry proposal required")
 digest,before=audit.heads();require(digest==refs_sha and before.get(MAIN)==main and before.get(REF)==registry,"approved refs stale")
 fresh=plan_wave(audit,inventory,spec,spec_sha,main,registry,refs_sha,d.get('events'))
 require(canonical(d)==canonical(fresh),"proposal altered registry/history/facts or other key")
 require(audit.heads()==(digest,before),"refs drift before commit")
 commit=writer.make(registry,d['proposed_registry']);require(isinstance(commit,str)and PIN.fullmatch(commit),"invalid local commit")
 require(audit.run("show","-s","--format=%P",commit).decode().strip()==registry,"local commit wrong parent")
 require(audit.run("ls-tree","--name-only",commit).decode().splitlines()==[REG],"local commit wrong tree");regular_blob(audit,commit,REG)
 require(canonical(parse(audit.file(commit,REG)))==canonical(d['proposed_registry']),"local commit differs from approved registry")
 require(audit.heads()==(digest,before),"refs drift before CAS")
 try:push=writer.publish(commit) # normal FF only, no retry
 except (OSError,ValueError,RuntimeError,subprocess.SubprocessError)as e:raise ValueError("push uncertain; verify manually, no retry")from e
 try:
  tip,observed=writer.read();require(isinstance(tip,str)and PIN.fullmatch(tip),"registry missing after CAS")
  require(tip==commit or writer.run('merge-base','--is-ancestor',commit,tip,check=False).returncode==0,"CAS not verified: expected ancestry absent")
  regular_blob(audit,tip,REG);exact=parse(audit.file(tip,REG));require(canonical(exact)==canonical(observed),"observed registry mismatch")
  for key,target in d['proposed_registry']['entries'].items():
   if key in d['events']:require(canonical(exact['entries'].get(key))==canonical(target),"wave target changed after CAS")
  if tip==commit:require(canonical(exact)==canonical(d['proposed_registry']),"whole registry mismatch")
  after_digest,after=audit.heads();require(after.get(REF)==tip,"registry moved during postcheck")
 except (ValueError,OSError,RuntimeError,KeyError,AttributeError,TypeError,subprocess.SubprocessError)as e:raise ValueError("CAS outcome uncertain or concurrent advance; no retry: "+str(e))from e
 unchanged=without_registry(after)==without_registry(before);return {'applied_registry_verified':True,'commit':commit,'verified_registry_tip':tip,'descendant_observed':tip!=commit,'only_registry_ref_changed':unchanged,'count':len(d['events']),'owners':{b['owner']:len(b['keys'])for b in spec['batches']},'nonces':{k:v['nonce']for k,v in d['events'].items()},'post_refs_sha256':after_digest,'transport_recovered':push.returncode!=0,'retry_authorized':False}

def read_bounded(path,limit):
 with path.open('rb')as f:raw=f.read(limit+1)
 require(len(raw)<=limit,'proof input too large');return raw

def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--repo',type=P,required=True);a.add_argument('--remote',default='origin');a.add_argument('--mode',choices=('dry','apply'),default='dry')
 a.add_argument('--separate-network',action='store_true',help='Exclude bounded network calls from the cumulative 30 s object scan')
 for n in ('main','registry','expected-refs-sha256','expected-spec-sha256'):a.add_argument('--'+n,required=True)
 for n in ('inventory-csv','inventory-summary','spec','out'):a.add_argument('--'+n,type=P,required=True)
 a.add_argument('--proposal',type=P);a.add_argument('--expected-proposal-sha256');a.add_argument('--confirm-coordinator-apply',action='store_true');x=a.parse_args()
 try:
  with WaveAudit(x.repo,x.remote,separate_network=x.separate_network)as g:
   out=external_output(g,x.out);require(out.parent.is_dir()and not out.exists(),'fresh exclusive external output required')
   raw_spec=read_bounded(x.spec,256*1024);require(sha(raw_spec)==x.expected_spec_sha256,'spec SHA mismatch');spec=parse(raw_spec);spec_check(spec);inv=effective_inventory(x.inventory_csv,x.inventory_summary)
   if x.mode=='dry':
    require(x.proposal is None and x.expected_proposal_sha256 is None and not x.confirm_coordinator_apply,'unexpected apply fields for dry')
    result=plan_wave(g,inv,spec,x.expected_spec_sha256,x.main,x.registry,x.expected_refs_sha256)
   else:
    require(x.proposal is not None and x.expected_proposal_sha256 is not None,'reviewed proposal required');result=apply_wave(g,g.writer(),inv,spec,x.expected_spec_sha256,read_bounded(x.proposal,64*1024*1024),x.expected_proposal_sha256,x.main,x.registry,x.expected_refs_sha256,x.confirm_coordinator_apply)
   try:
    with out.open('x',encoding='utf8',newline='\n')as f:json.dump(result,f,indent=2,ensure_ascii=False,allow_nan=False);f.write('\n')
   except OSError as e:
    if x.mode=='apply':print(json.dumps(result,indent=2));raise ValueError('verified outcome above but receipt write failed; do not retry')from e
    raise
   if x.mode=='dry':print(json.dumps({'dry_run_only':True,'count':len(result['events']),'proposal_sha256':sha(out.read_bytes()),'main':x.main,'registry':x.registry,'refs_sha256':x.expected_refs_sha256},indent=2));return 0
   print(json.dumps(result,indent=2));return 0 if result['only_registry_ref_changed']and not result['descendant_observed']else 3
 except (ValueError,TypeError,KeyError,OSError,RuntimeError,AttributeError,subprocess.SubprocessError)as e:a.exit(2,'wave refused/uncertain: '+str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
