"""Read-only authored stock index and advisory native-QA family queue; no reservation, materialization or publication."""
from __future__ import annotations
import argparse,ast,hashlib,json,math,os,re,subprocess
from pathlib import Path,PurePosixPath
from verify_stock_archives import parse,contract,expected_id,sha,need,MAX_JSON
STOCK_REF=re.compile(r'refs/heads/dot/interieurs001-stock-(?:wave[1-9][0-9]*|series[1-9][0-9]*)')
MANIFEST=re.compile(r'(stock/interieurs001/(?:wave[1-9][0-9]*(?:-supplement[1-9][0-9]*)?)/([a-z0-9_-]+)/)manifests/([a-z0-9_-]+)\.json')
EDITION=r'(?:v[1-9][0-9]{0,3}(?:_[1-9][0-9]{0,3})?|r[1-9][0-9]{0,3}(?:_[1-9][0-9]{0,3})?)'
FAMILY=re.compile(r'(?:architecture_(?:(?:publique|logette)_batch(?:_'+EDITION+r')?|publique_fix_'+EDITION+r'|publique_layout_top_'+EDITION+r')|artisan_'+EDITION+r'|commerce_'+EDITION+r'|foyers_batch(?:_'+EDITION+r')?)')
QA='jeu/monde/interieurs_001_validation.json';REG='reservations.json';REGREF='refs/heads/dot/interieurs001-reservations';MAIN='refs/heads/main';CHECKS={'collisions','assets_graphiques','regression','carte','entree_sortie_E'}
MAX_BLOB=16*1024*1024;MAX_CHUNK=24*1024*1024
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf8')
class Git:
 def __init__(self,repo):
  self.repo=Path(repo).resolve()
  need(not any(k in os.environ for k in ('GIT_DIR','GIT_COMMON_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_NAMESPACE','GIT_OBJECT_DIRECTORY','GIT_ALTERNATE_OBJECT_DIRECTORIES')),'inherited Git environment refused')
  need(self.run('rev-parse','--show-object-format').strip()==b'sha1','only SHA1 repo')
  need(not self.run('for-each-ref','--format=%(refname)','refs/replace').strip(),'replace refs refused')
  q=subprocess.run(self.cmd('config','--get-regexp',r'^(extensions\.partialclone|remote\..*\.promisor)$'),capture_output=True,env=self.env())
  need(q.returncode==1 and not q.stdout and not q.stderr,'partial/promisor repo refused')
 def env(self):
  e=os.environ.copy();e['GIT_NO_LAZY_FETCH']='1';return e
 def cmd(self,*a):return ['git','-c','gc.auto=0','-c','maintenance.auto=false','-C',str(self.repo),*a]
 def run(self,*a,data=None,timeout=120):
  q=subprocess.run(self.cmd(*a),input=data,capture_output=True,env=self.env(),timeout=timeout)
  need(q.returncode==0 and not q.stderr,'git read failed: '+str(a[:2])+' '+q.stderr.decode(errors='replace')[:200]);return q.stdout
 def heads(self):
  rows=sorted(self.run('ls-remote','--heads','origin').decode().splitlines());return sha(('\n'.join(rows)+'\n').encode()),{r:h for h,r in (x.split()for x in rows)}
 def tree(self,pin,prefix):
  raw=self.run('ls-tree','-r','-z','-l',pin,'--',prefix);out={}
  for l in raw.split(b'\0'):
   if not l:continue
   h,n=l.split(b'\t',1);mode,typ,oid,size=h.decode().split();n=n.decode('utf8');need(mode=='100644'and typ=='blob'and size.isdigit()and int(size)<=MAX_BLOB,'unexpected stock blob mode/size');need(n not in out,'duplicate tree path');out[n]=(oid,int(size))
  return out
 def blobs(self,descriptors):
  unique=dict(descriptors);items=list(unique.items());out={}
  # Bounded batches by declared object size. Verify header, exact SHA1 and no extra bytes.
  groups=[];group=[];total=0
  for oid,size in items:
   need(0<=size<=MAX_BLOB,'blob size outside budget')
   if group and total+size>MAX_CHUNK:groups.append(group);group=[];total=0
   group.append((oid,size));total+=size
  if group:groups.append(group)
  for group in groups:
   raw=self.run('cat-file','--batch',data=b''.join((oid+'\n').encode()for oid,_ in group));pos=0
   for oid,size in group:
    end=raw.find(b'\n',pos);need(end>=0,'truncated blob header');h=raw[pos:end].decode().split();need(h==[oid,'blob',str(size)],'unexpected blob header');b=raw[end+1:end+1+size];need(len(b)==size and raw[end+1+size:end+2+size]==b'\n','truncated blob');need(hashlib.sha1(b'blob '+str(size).encode()+b'\0'+b).hexdigest()==oid,'Git object hash mismatch');out[oid]=b;pos=end+2+size
   need(pos==len(raw),'extra batch output')
  return out
 def file(self,pin,path):
  d=self.tree(pin,path);need(set(d)=={path},'regular exact path absent: '+path);oid,size=d[path];return self.blobs([(oid,size)])[oid]

def piece_storeys(plan,row):
 # Flights are not levels: two folded half-flights may reach one storey.
 pieces=plan.get('pieces');need(type(pieces)is list and pieces,'stock plan pieces required for storey count')
 levels=set()
 for piece in pieces:
  need(type(piece)is list and len(piece)==5,'stock piece must declare exact elevation')
  y=piece[4];need(type(y)in(int,float),'invalid stock piece elevation')
  try:finite=math.isfinite(y)
  except OverflowError:finite=False
  need(finite and y>=0,'invalid stock piece elevation')
  levels.add(y)
 need(0 in levels,'stock plan ground piece missing')
 count=len(levels)
 if type(row)is dict and 'storeys'in row:
  v=row['storeys'];need((type(v)is int and v==count)or(type(v)is str and v==str(count)),'recipe declared storeys differ from plan levels')
 return count

def recipe_meta(raw,fiche,plan,shared):
 t=ast.parse(raw.decode('utf8'));literal={};families=set()
 for n in t.body:
  if isinstance(n,ast.Import):
   families.update(a.name for a in n.names if FAMILY.fullmatch(a.name))
  elif isinstance(n,ast.ImportFrom)and n.module and FAMILY.fullmatch(n.module):families.add(n.module)
  elif isinstance(n,ast.Assign):
   for a in n.targets:
    if isinstance(a,ast.Name)and a.id in ('PROFILE','ROW','ROLE_INDEX','ROLE','ROLE_NAME','INDEX'):
     try:literal[a.id]=ast.literal_eval(n.value)
     except (ValueError,TypeError,SyntaxError):pass
 modules=[]
 for f in sorted(families):
  hit=[(n,h)for n,h in shared.items()if PurePosixPath(n).name==f+'.py']
  need(len(hit)==1,'family import missing/ambiguous in shared pins: '+f);modules.append({'family':f,'path':hit[0][0],'sha256':hit[0][1]})
 family=modules[0]if len(modules)==1 else None
 profile=literal.get('PROFILE');row=literal.get('ROW',profile if type(profile)is dict else {})
 role=None;origin=None
 if type(profile)is dict and type(profile.get('role'))is str:role=profile['role'];origin='recipe_profile_role'
 elif type(profile)is list and len(profile)>2 and type(profile[2])is str:role=profile[2];origin='recipe_profile_role'
 else:
  text=fiche.decode('utf8');m=re.search(r'métier\s+`([^`]+)`',text,re.I)or re.search(r'Occupants\s*:\s*([^\.\r\n]+)',text,re.I)
  if m:role=m.group(1).strip();origin='authored_fiche'
 if role is None and type(row)is dict and type(row.get('role_hint'))is str:role=row['role_hint'];origin='inventory_hint'
 return {'recipe_family':family,'family_candidates':modules,'role':role,'role_provenance':origin,'role_program_index':literal.get('ROLE_INDEX',literal.get('INDEX')),'title':plan.get('nom'),'storeys':piece_storeys(plan,row),'origin':row.get('origin')if type(row)is dict else None,'entrance_id':row.get('entrance_id')if type(row)is dict else None}

def verify_receipt(x,r,msha):
 need(type(r)is dict and r.get('manifest_sha256')==msha and r.get('reservation_sha256')==x['reservation_sha256'] and r.get('reservation_pin')==x['reservation_pin']and r.get('owner')==x['owner']and r.get('keys')==sorted(x['records']),'receipt identity mismatch')
 need(all(r.get(k)is False for k in ('native_qa','art_qa','candidate_registered','publication_autorisee')),'receipt falsely claims QA/publication')
 expected={(h,n):(a['sha256'],a['bytes'])for h,z in x['archives'].items()for n,a in z['members'].items()};selected={(a['archive_sha256'],a['member']):n for files in x['records'].values()for n,a in files.items()};rows=r.get('members');need(type(rows)is list and len(rows)==len(expected)and r.get('complete_archives')==sorted(x['archives'])and r.get('selected_artifacts')==len(selected),'receipt coverage differs')
 seen=set()
 for a in rows:
  k=(a['archive_sha256'],a['member']);need(k not in seen and expected.get(k)==(a['sha256'],a['bytes'])and a.get('artifact')==selected.get(k),'receipt member differs');seen.add(k)
 need(seen==set(expected),'receipt incomplete')

def qa_state(key,archived,plan,registry,qa):
 e=registry.get('entries',{}).get(key);state=e.get('status')if type(e)is dict else 'missing';owner=e.get('owner')if type(e)is dict else None
 validations=qa.get('validations');need(type(validations)is dict,'main QA validations must be a mapping');present=key.upper() in validations;record=validations.get(key.upper());published=type(record)is dict and type(record.get('checks'))is dict and set(record['checks'])==CHECKS and all(v is True for v in record['checks'].values()) and type(record.get('assets_sha256'))is dict
 same=False
 if published:
  glb=next(n for n in archived if n.endswith('.glb'));same=record.get('assets_sha256',{}).get(glb)==archived[glb]['sha256']and record.get('plan_sha256')==sha(canonical(plan))
 status='main_record_glb_plan_match'if same else 'main_record_other_or_unverified_glb_plan'if published else 'main_record_invalid_or_incomplete'if present else 'no_published_qa_record'
 return {'registry_state':state,'registry_owner':owner,'registry_pin':e.get('pin')if type(e)is dict else None,'main_qa_record_present':present,'main_qa_record_valid_checks':published,'stock_glb_plan_match_record':same,'qa_state':status,'native_art_local_status':'not inferred from absence of main record'}

def index_stock(g,main,registry_pin,refs_sha,batch_size=10):
 need(type(batch_size)is int and 1<=batch_size<=30,'queue batch size 1-30')
 digest,before=g.heads();need(digest==refs_sha and before.get(MAIN)==main and before.get(REGREF)==registry_pin,'stale exact heads')
 stock={r:h for r,h in before.items()if STOCK_REF.fullmatch(r)};need(stock,'no stock refs')
 refs={};objects={}
 for ref,pin in sorted(stock.items()):
  for n,a in g.tree(pin,'stock/interieurs001').items():
   need(n not in refs,'stock path appears in multiple live refs: '+n);refs[n]=(ref,pin,a[0],a[1]);objects[a[0]]=a[1]
 # The compact space is bounded for each run; no binary GLB/Blend files are expected.
 need(not any(n.lower().endswith(('.glb','.blend'))for n in refs),'binary stock artifact unexpectedly tracked')
 content=g.blobs(objects);raw=lambda n:content[refs[n][2]]
 registry=parse(g.file(registry_pin,REG));qa=parse(g.file(main,QA));history={}
 deps={}
 for n in sorted(refs):
  if not re.fullmatch(r'stock/interieurs001/source-dependencies/INDEX(?:-wave[0-9]+)?\.json',n):continue
  j=parse(raw(n))
  for path,a in j['modules'].items():
   sn=a['stock_path'];h=a['sha256'];need(sn in refs and sha(raw(sn))==h and len(raw(sn))==a['bytes'],'preserved shared source differs');key=(path,h)
   if key in deps:need(deps[key]==sn,'duplicate dependency digest mapping differs')
   deps[key]=sn
 records={};covered=set();manifest_paths=[]
 for n in sorted(refs):
  m=MANIFEST.fullmatch(n)
  if not m:continue
  prefix,owner,label=m.groups();x=parse(raw(n));msha=sha(raw(n));need(owner==x['owner'],'manifest owner namespace differs')
  pin=x['reservation_pin']
  if pin not in history:history[pin]=g.file(pin,REG)
  need(sha(history[pin])==x['reservation_sha256'],'historical Git registry bytes differ');contract(x,parse(history[pin]))
  receipt=prefix+'receipts/'+label+'.json';need(receipt in refs,'receipt absent');verify_receipt(x,parse(raw(receipt)),msha);manifest_paths.append(n)
  for key,files in x['records'].items():
   need(key not in records,'duplicate stock address/version without explicit supplement supersession: '+key)
   text={}
   for path,a in files.items():
    if path.endswith(('.glb','.blend')):continue
    sn=prefix+'sources/'+path;need(sn in refs and sha(raw(sn))==a['sha256']and len(raw(sn))==a['bytes'],'stock text artifact differs: '+path);need(sn not in covered,'duplicate source path');covered.add(sn);text[path]=raw(sn)
   plan=parse(text[next(n for n in text if n.endswith('.json'))]);need(type(plan)is dict and plan.get('format')=='aincrad.interieur/1'and type(plan.get('id'))is int and plan['id']==expected_id(key),'stock plan identity differs')
   meta=recipe_meta(text[next(n for n in text if n.endswith('.py'))],text[next(n for n in text if n.endswith('.md'))],plan,x['shared_sources']);need(meta['origin'] in (None,key.upper())and (meta['entrance_id'] is None or str(meta['entrance_id'])==str(expected_id(key))),'recipe inventory identity differs')
   missing=sorted(n for n,h in x['shared_sources'].items()if (n,h)not in deps)
   status=qa_state(key,files,plan,registry,qa)
   records[key]={'key':key,'id':expected_id(key),'owner':owner,'stock_ref':refs[n][0],'stock_commit':refs[n][1],'manifest_sha256':msha,'receipt_sha256':sha(raw(receipt)),'historical_reservation_pin':pin,'toolkit_pin':x['toolkit_pin'],'recipe':meta,'artifacts':files,'shared_dependency_set_sha256':sha(canonical(x['shared_sources'])),'missing_preserved_dependencies':missing,**status}
 actual={n for n in refs if '/sources/'in n};need(actual==covered,'unindexed stock source file')
 groups={};skipped={};active={}
 for key,r in sorted(records.items()):
  f=r['recipe']['recipe_family'];reason=None
  if r['registry_state']!='reserved' or r['registry_owner']!=r['owner']:reason='not_current_reserved_owner'
  elif r['main_qa_record_present']:reason='main_qa_record_present_or_incomplete'
  elif r['missing_preserved_dependencies']:reason='dependency_not_yet_preserved'
  elif f is None:reason='ambiguous_recipe_family'
  if f is not None:
   sign=(r['owner'],f['family'],f['sha256'],r['shared_dependency_set_sha256'])
   if r['registry_state']=='candidate':active.setdefault(sign,[]).append(key)
  if reason:skipped[key]=reason;continue
  groups.setdefault(sign,[]).append(key)
 queue=[]
 for (owner,f,h,dep_hash),keys in sorted(groups.items()):
  # Interleave two/three-storey witnesses within each family, stable address ordering.
  by={}
  for k in keys:by.setdefault(records[k]['recipe']['storeys'],[]).append(k)
  order=[]
  while any(by.values()):
   for levels in sorted(by):
    if by[levels]:order.append(by[levels].pop(0))
  queue.append({'owner':owner,'family':f,'module_sha256':h,'dependency_set_sha256':dep_hash,'count':len(order),'first_reserved_witness_option':order[0],'existing_candidate_keys':active.get((owner,f,h,dep_hash),[]),'batches':[order[i:i+batch_size]for i in range(0,len(order),batch_size)]})
 need(g.heads()==(digest,before),'refs changed during index; discard result')
 return {'schema':'aincrad.authored-stock-index/1','main_pin':main,'registry_pin':registry_pin,'refs_sha256':digest,'stock_refs':stock,'manifest_count':len(manifest_paths),'record_count':len(records),'preserved_dependency_count':len(deps),'records':records,'advisory_qa_queue':queue,'skipped_queue':skipped,'native_qa_claim':'no new native or artistic validation; matching main record compares GLB and canonical plan only, not recipe, Blend or fiche bytes','publication_autorisee':False}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--repo',type=Path,required=True);a.add_argument('--main',required=True);a.add_argument('--registry',required=True);a.add_argument('--expected-refs-sha256',required=True);a.add_argument('--batch-size',type=int,default=10);a.add_argument('--out',type=Path,required=True);v=a.parse_args()
 try:
  need(not v.out.resolve().is_relative_to(v.repo.resolve()),'fresh external output required')
  result=index_stock(Git(v.repo),v.main,v.registry,v.expected_refs_sha256,v.batch_size)
  with v.out.open('x',encoding='utf8',newline='\n')as f:json.dump(result,f,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False);f.write('\n')
  print(json.dumps({'records':result['record_count'],'families':len(result['advisory_qa_queue']),'queued':sum(g['count']for g in result['advisory_qa_queue']),'skipped':len(result['skipped_queue']),'output_sha256':sha(v.out.read_bytes())}));return 0
 except (ValueError,TypeError,KeyError,OSError,RuntimeError,SyntaxError,subprocess.SubprocessError)as e:a.exit(2,'stock index refused: '+str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
