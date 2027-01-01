"""Read-only compact stock archive evidence (not reservation, candidate or publication)."""
import argparse,hashlib,json,math,os,re,stat,struct,zipfile
from pathlib import Path,PurePosixPath
S='aincrad.authored-stock/2';R='aincrad.authored-stock-archive-check/2'
HEX64=re.compile('[0-9a-f]{64}');HEX40=re.compile('[0-9a-f]{40}');KEY=re.compile('(?:e[0-9]{5}|[rl][0-9]{4})')
OWNER=re.compile('[a-z0-9][a-z0-9_-]{1,63}');ICONIC={'e03937','e04059','e04267','e04633','e04679','e04478','e04761','e04864'}
MAX_SHARED_SOURCES=128;MAX_JSON=16*1024*1024;MAX_ARCHIVE=512*1024*1024;MAX_MEMBER=512*1024*1024;MAX_UNPACK=2*1024**3;BLOCK=1024**2
def need(c,m):
 if not c:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pairs(values):
 d={}
 for k,v in values:need(k not in d,'duplicate JSON key');d[k]=v
 return d
def finite(s):
 x=float(s);need(math.isfinite(x),'nonfinite JSON value');return x
def parse(b):return json.loads(b,object_pairs_hook=pairs,parse_float=finite,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON constant')))
def read(path,maximum):
 with Path(path).open('rb') as f:b=f.read(maximum+1)
 need(len(b)<=maximum,'input size limit');return b
def hexmatch(s,r=HEX64):return type(s)is str and r.fullmatch(s)is not None
def size(v,maximum):return type(v)is int and 0<v<=maximum
def safe(n):
 if type(n)is not str or '\\'in n or ':'in n or any(ord(c)<32 for c in n):return False
 p=PurePosixPath(n)
 return bool(p.parts)and not p.is_absolute()and p.as_posix()==n and '..'not in p.parts and all(x not in ('','.','..')and not x.endswith((' ','.'))for x in p.parts) and len(n)<=512
def expected_id(key):
 need(type(key)is str and KEY.fullmatch(key)and key not in ICONIC,'outside ordinary E/R/L stock scope')
 n=int(key[1:]);need((key[0]=='e'and n>0)or(key[0]=='l'and 0<=n<=1687)or(key[0]=='r'and 0<=n<=1809),'outside exact E/R/L key domain')
 return {'e':100000,'r':200000,'l':300000}[key[0]]+n
def required(key,files):
 roots={
  'jeu/art/interieurs_001/'+key+'.glb':'glb','jeu/monde/interieurs_001_additions/'+key+'.json':'plan','outils/plateau/interieur_'+key+'.py':'recipe','docs/atelier/001/'+key+'.md':'fiche'}
 roles=[]
 for n in files:
  need(safe(n),'unsafe artifact path')
  if n in roots:roles.append(roots[n])
  elif PurePosixPath(n).parent.as_posix()=='sources/plateau' and PurePosixPath(n).name.lower().endswith(key+'.blend'):roles.append('blend')
  else:raise ValueError('artifact outside exact address: '+n)
 need(sorted(roles)==['blend','fiche','glb','plan','recipe'],'exact five unique artifacts required')
def contract(x,registry):
 need(type(x)is dict and set(x)=={'schema','owner','reservation_pin','reservation_sha256','toolkit_pin','shared_sources','archives','records'}and x['schema']==S,'invalid exact stock contract')
 owner=x['owner'];need(type(owner)is str and OWNER.fullmatch(owner)and owner not in ('unassigned','coordinateur'),'explicit owner')
 need(hexmatch(x['reservation_pin'],HEX40)and hexmatch(x['reservation_sha256'])and hexmatch(x['toolkit_pin'],HEX40),'exact pinned inputs')
 shared=x['shared_sources'];need(type(shared)is dict and 1<=len(shared)<=MAX_SHARED_SOURCES and all(safe(n)and n.startswith('outils/plateau/')and n.endswith('.py')and hexmatch(h)for n,h in shared.items()),'explicit pinned shared source paths')
 need('outils/plateau/interieurs_001_batch_tronc.py'in shared,'common trunk required')
 ars=x['archives'];need(type(ars)is dict and 1<=len(ars)<=30,'bounded archives')
 for h,a in ars.items():
  need(hexmatch(h)and type(a)is dict and set(a)=={'bytes','members'}and size(a['bytes'],MAX_ARCHIVE),'archive SHA / byte count')
  mm=a['members'];need(type(mm)is dict and 1<=len(mm)<=10000 and len({n.casefold()for n in mm})==len(mm),'complete bounded archive member index')
  for n,m in mm.items():
   need(safe(n)and type(m)is dict and set(m)=={'sha256','bytes'}and hexmatch(m['sha256'])and type(m['bytes'])is int and 0<=m['bytes']<=MAX_MEMBER,'invalid complete archive member')
  need(sum(m['bytes']for m in mm.values())<=MAX_UNPACK,'archive unpack budget')
 need(type(registry)is dict and registry.get('schema')=='aincrad.reservations/1'and type(registry.get('entries'))is dict,'invalid pinned reservation snapshot')
 records=x['records'];need(type(records)is dict and 1<=len(records)<=30,'bounded stock group')
 seen=set();used=set()
 for key,files in records.items():
  expected_id(key)
  e=registry['entries'].get(key);need(type(e)is dict and e.get('owner')==owner and e.get('status')=='reserved'and e.get('pin')is None,'not active reserved owner at snapshot: '+key)
  need(type(files)is dict,'bad files object');required(key,files)
  for n,a in files.items():
   need(type(a)is dict and set(a)=={'archive_sha256','member','sha256','bytes'},'invalid member descriptor')
   h=a['archive_sha256'];m=a['member'];need(type(h)is str and h in ars and hexmatch(a['sha256'])and size(a['bytes'],MAX_MEMBER),'bad member hash/size')
   need(safe(m)and (m==n or m.endswith('/'+n)),'member path differs from exact artifact')
   need(ars[h]['members'].get(m)=={'sha256':a['sha256'],'bytes':a['bytes']},'address member differs from archive index');v=(h,m.casefold());need(v not in seen,'duplicate archive member assignment');seen.add(v);used.add(h)
 need(used==set(ars),'unused archive declaration')
def stream(f,bound,expected=None):
 h=hashlib.sha256();n=0;head=b''
 while True:
  b=f.read(BLOCK)
  if not b:break
  if len(head)<24:head=(head+b)[:24]
  n+=len(b);need(n<=bound,'stream size exceeds declared bound');h.update(b)
 if expected is not None:need(n==expected,'stream length mismatch')
 return h.hexdigest(),n,head
def verify(x,registry,paths,selected=None):
 contract(x,registry);keys=set(x['records'])if selected is None else set(selected)
 need(keys and keys<=set(x['records']),'selection not in stock contract')
 wanted={}
 for k in sorted(keys):
  for n,a in x['records'][k].items():wanted.setdefault(a['archive_sha256'],{})[a['member']]=(n,a)
 need(set(paths)==set(wanted),'provide exact required archives only')
 result=[]
 for pin,members in sorted(wanted.items()):
  path=Path(paths[pin]);index=x['archives'][pin];expected=index['bytes'];full=index['members']
  with path.open('rb') as f:
   identity=os.fstat(f.fileno());need(identity.st_size==expected,'archive size differs')
   h,n,_=stream(f,expected,expected);need(h==pin,'archive SHA differs');f.seek(0)
   with zipfile.ZipFile(f,'r')as z:
    infos=z.infolist();need(len(infos)<=10000 and sum(i.file_size for i in infos)<=MAX_UNPACK,'archive unpack budget')
    names={};cases=set()
    for i in infos:
     m=i.filename.rstrip('/')if i.is_dir()else i.filename
     need(safe(m)and m.casefold()not in cases,'unsafe or duplicate ZIP path');cases.add(m.casefold());names[i.filename]=i
     mode=(i.external_attr>>16)&0o170000
     need(mode in (0,stat.S_IFREG,stat.S_IFDIR)and not i.flag_bits&1,'special/encrypted ZIP member refused')
    need({k for k,i in names.items()if not i.is_dir()}==set(full),'archive file list differs from full index')
    for m,a in sorted(full.items()):
     i=names.get(m);need(i is not None and not i.is_dir()and i.file_size==a['bytes'],'missing member or size mismatch: '+m)
     with z.open(i) as g:h2,n2,head=stream(g,a['bytes'],a['bytes'])
     need(h2==a['sha256'],'member SHA mismatch: '+m)
     n=members[m][0]if m in members else None
     if n is not None and n.startswith('jeu/monde/interieurs_001_additions/'):
      need(a['bytes']<=MAX_JSON,'selected plan exceeds JSON budget')
      with z.open(i)as plan_stream:pr=plan_stream.read(MAX_JSON+1)
      need(len(pr)==a['bytes']and sha(pr)==a['sha256'],'selected plan changed')
      j=parse(pr);key=PurePosixPath(n).stem
      need(type(j)is dict and j.get('format')=='aincrad.interieur/1'and type(j.get('id'))is int and j['id']==expected_id(key),'selected plan ID/format differs: '+key)
     if n is not None and n.endswith('.glb'):need(len(head)>=20 and struct.unpack('<4sII',head[:12])==(b'glTF',2,n2)and struct.unpack('<I',head[16:20])[0]==0x4e4f534a,'GLB framing invalid')
     result.append({'artifact':n,'archive_sha256':pin,'member':m,'sha256':h2,'bytes':n2})
   f.seek(0);h3,_,_=stream(f,expected,expected);need(h3==pin and os.fstat(f.fileno()).st_size==expected,'archive changed during verification')
 return {'schema':R,'scope':'all files in required ZIP archives; selected exact five address paths; pinned historical reservation only','owner':x['owner'],'reservation_pin':x['reservation_pin'],'keys':sorted(keys),'members':result,'complete_archives':sorted(wanted),'selected_artifacts':sum(y['artifact']is not None for y in result),'native_qa':False,'art_qa':False,'candidate_registered':False,'publication_autorisee':False}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--manifest',type=Path,required=True);a.add_argument('--expected-manifest-sha256',required=True);a.add_argument('--registry-json',type=Path,required=True);a.add_argument('--expected-reservation-pin',required=True);a.add_argument('--archive',action='append',nargs=2,metavar=('SHA256','PATH'),required=True);a.add_argument('--key',action='append');a.add_argument('--out',type=Path,required=True);v=a.parse_args()
 try:
  m=read(v.manifest,MAX_JSON);r=read(v.registry_json,MAX_JSON);need(sha(m)==v.expected_manifest_sha256,'manifest SHA mismatch');x=parse(m);need(type(x)is dict and x.get('reservation_pin')==v.expected_reservation_pin and x.get('reservation_sha256')==sha(r),'reservation evidence differs')
  ps=dict(v.archive);need(len(ps)==len(v.archive),'duplicate archive argument');need(v.key is None or len(set(v.key))==len(v.key),'duplicate selected key')
  result=verify(x,parse(r),ps,v.key);need(sha(read(v.manifest,MAX_JSON))==sha(m)and sha(read(v.registry_json,MAX_JSON))==sha(r),'inputs changed')
  result['manifest_sha256']=sha(m);result['reservation_sha256']=sha(r)
  with v.out.open('x',encoding='utf8',newline='\n')as f:json.dump(result,f,indent=2,sort_keys=True,allow_nan=False);f.write('\n')
  print(json.dumps({'keys':len(result['keys']),'members':len(result['members']),'report_sha256':sha(v.out.read_bytes())}));return 0
 except (ValueError,TypeError,KeyError,OSError,RuntimeError,zipfile.BadZipFile,NotImplementedError)as e:a.exit(2,'stock archive refused: '+str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
