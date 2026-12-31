"""Experimental native scene cache store; no runtime or source edits, no auto deletion."""
import argparse,hashlib,json,os,pathlib,re,tempfile,time
P=pathlib.Path
SCHEMA='aincrad.air1-native-cache/1'
def sha(data):return hashlib.sha256(data).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def digest(s):return isinstance(s,str) and re.fullmatch('[0-9a-f]{64}',s) is not None
def identity(record,compiler_sha,engine_build,platform):
 if not re.fullmatch('[erl][0-9]{5}',record['key']) or not all(digest(record[x]) for x in ('source_sha256','plan_sha256','cache_sha256')) or not digest(compiler_sha):raise ValueError('bad identity')
 if not engine_build or not platform or record.get('errors')!=[] or record.get('lots',0)<1:raise ValueError('unverified cache')
 return {'schema':SCHEMA,'house':record['key'],'recipe_sha256':record['source_sha256'],'plan_sha256':record['plan_sha256'],'engine':record['engine'],'engine_build':engine_build,'platform':platform,'compiler_sha256':compiler_sha}
def key_for(x):return sha(canon(x))
def exact(path,wanted,amount):
 return path.is_file() and not path.is_symlink() and path.stat().st_size==amount and sha(path.read_bytes())==wanted
def publish(path,data):
 if path.is_symlink():raise ValueError('symlink refused')
 if path.exists():
  if path.read_bytes()!=data:raise ValueError('divergent cache, retained')
  return 'hit'
 with tempfile.TemporaryDirectory(prefix='.cache-build-',dir=path.parent) as temp:
  src=P(temp)/'payload'
  with src.open('wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
  try:os.link(src,path);return 'installed'
  except FileExistsError:
   if path.is_symlink() or path.read_bytes()!=data:raise ValueError('divergent racing cache, retained')
   return 'hit_race'
def scan(root):
 rows=[]
 for p in root.glob('*.json'):
  if not digest(p.stem) or p.is_symlink():continue
  try:
   record=json.loads(p.read_bytes()); x=record['identity']
   if x['schema']!=SCHEMA or key_for(x)!=p.stem:continue
   scene=root/(p.stem+'.scn')
   if scene.is_symlink() or not scene.is_file():continue
   rows.append({'key':p.stem,'house':x['house'],'bytes':scene.stat().st_size,'last_access_ns':p.stat().st_mtime_ns})
  except (ValueError,KeyError,OSError,TypeError):continue
 return sorted(rows,key=lambda x:(x['last_access_ns'],x['key']))
def usage(root):
 # Includes orphaned or divergent SCNs in quota; never assume they may be deleted.
 return sum(p.stat().st_size for p in root.glob('*.scn') if p.is_file() and not p.is_symlink())
def lookup(root,x,touch=True):
 root=root.resolve();key=key_for(x);p=root/(key+'.json');f=root/(key+'.scn')
 if not p.exists() or not f.exists():return None
 if p.is_symlink():raise ValueError('symlink refused')
 r=json.loads(p.read_bytes())
 if r.get('identity')!=x or not exact(f,r['cache_sha256'],r['bytes']):raise ValueError('cache integrity mismatch, retained')
 if touch:os.utime(p,None)
 return {'key':key,'file':str(f),'bytes':r['bytes'],'cache_sha256':r['cache_sha256']}
def install(root,src,record,compiler_sha,engine_build,platform,budget):
 root=root.resolve();src=src.resolve(strict=True)
 if src.is_relative_to(root):raise ValueError('source must remain outside derived store')
 root.mkdir(parents=True,exist_ok=True)
 x=identity(record,compiler_sha,engine_build,platform);k=key_for(x);f=root/(k+'.scn');p=root/(k+'.json')
 data=src.read_bytes()
 if sha(data)!=record['cache_sha256'] or len(data)!=record['cache_bytes']:raise ValueError('unverified derived bytes')
 old=lookup(root,x)
 if old:
  return {**old,'status':'hit'}
 # A partial previous cache counts toward budget. Corrupt data are retained and rejected.
 current=usage(root)
 if current+(0 if f.exists() else len(data))>budget:
  return {'status':'budget_refused','bytes':current,'needed':len(data),'budget':budget,'eviction_candidates_read_only':scan(root)}
 # Sequential offline publisher only; concurrent budget admission needs an external lock.
 a=publish(f,data);b=publish(p,canon({'identity':x,'cache_sha256':record['cache_sha256'],'bytes':len(data)})+b'\n')
 got=lookup(root,x);assert got
 return {**got,'status':a,'metadata_status':b}
