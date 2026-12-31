"""AD01: bounded, indexed local distribution prototype for original AIR1 files.
No network, no Blender, no scene edits. Trusted authoring manifest/index hash;
random-access XZ chunks restore complete AIR1 byte-for-byte, before native use.
Synthetic sentinels are never eligible for a real game manifest.
"""
from __future__ import annotations
from dataclasses import dataclass
import argparse,hashlib,io,json,lzma,gzip,os,pathlib,re,struct,tempfile,time,shutil,stat
P=pathlib.Path
MAGIC=b'AD01';SCHEMA='aincrad.air1_offline/1';MAX_HEADER=1_000_000;MAX_ENTRIES=128;MAX_AIR=8*1024*1024;MAX_CHUNK=8*1024*1024;MAX_RAW_HOUSE=32*1024*1024;MAX_RAW_LOT=16*1024*1024;MAX_PACKAGE=512*1024*1024;XZ_MEMLIMIT=64*1024*1024
sha=lambda x:hashlib.sha256(x).hexdigest()
def canonical(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode('utf8')
def no_dups(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def jload(x):return json.loads(x,object_pairs_hook=no_dups)
def hexsha(x):return isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x) is not None
def integer(x,lo,hi):return type(x) is int and lo<=x<=hi
def sha_file(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def name_kind(cle):
 if (re.fullmatch(r'e[0-9]{5}',cle) and int(cle[1:])>0) or re.fullmatch(r'[rl][0-9]{4}',cle):return 'native'
 if re.fullmatch(r'sentinel_[0-9]{4}',cle):return 'synthetic'
 raise ValueError(f'unsafe or unknown entry name: {cle}')
def bounded_read(f,n):
 b=f.read(n)
 if len(b)!=n:raise ValueError('truncated file')
 return b
def parse_air_header(h):
 if len(h)>MAX_HEADER:raise ValueError('AIR1 header too large')
 m=jload(h);entries=m.get('entries');aliases=m.get('aliases')
 if m.get('format')!='aincrad.recette-air/1' or not isinstance(entries,dict) or not entries or not isinstance(aliases,dict) or len(entries)>600 or len(aliases)>600 or not set(aliases.values())<=entries.keys():raise ValueError('bad AIR1 header')
 offset=raw_total=0;rows=[]
 for k,e in sorted(entries.items(),key=lambda x:x[1].get('offset',-1)):
  if not hexsha(k) or not hexsha(e.get('sha256')) or not integer(e.get('bytes'),1,MAX_AIR) or not integer(e.get('raw_bytes'),1,MAX_RAW_LOT) or type(e.get('offset')) is not int or e['offset']!=offset:raise ValueError('bad AIR1 block boundaries')
  offset+=e['bytes'];raw_total+=e['raw_bytes'];rows.append((k,e))
 if offset!=m.get('payload_bytes') or offset>MAX_AIR or raw_total+len(h)+4>MAX_RAW_HOUSE:raise ValueError('AIR1 size bound exceeded')
 return m,rows,offset,raw_total
def exact_gzip(raw,e):
 packed=gzip.compress(raw,9,mtime=0)
 if len(packed)==e['bytes'] and sha(packed)==e['sha256']:return packed
 # Python gzip(mtime=0) may delegate OS header to the platform zlib.
 # Only a one-byte OS wrapper variant is accepted, and only by exact SHA.
 if len(packed)==e['bytes'] and packed[:4]==b'\x1f\x8b\x08\x00' and packed[4:8]==b'\0'*4:
  for os_byte in (0,3,255):
   candidate=packed[:9]+bytes([os_byte])+packed[10:]
   if sha(candidate)==e['sha256']:return candidate
 raise ValueError('host gzip cannot reproduce original AIR1; use portable outer-xz package')
def read_air(b,require_reencode=True):
 if len(b)<8 or len(b)>MAX_AIR or b[:4]!=b'AIR1':raise ValueError('bad AIR1 file')
 n=struct.unpack_from('<I',b,4)[0]
 if not integer(n,1,MAX_HEADER) or n+8>len(b):raise ValueError('AIR1 truncated header')
 h=b[8:8+n];m,rows,total,raw_total=parse_air_header(h);p=b[8+n:]
 if len(p)!=total:raise ValueError('AIR1 payload length')
 raw=[]
 for k,e in rows:
  q=p[e['offset']:e['offset']+e['bytes']]
  if sha(q)!=e['sha256']:raise ValueError('AIR1 compressed identity')
  with gzip.GzipFile(fileobj=io.BytesIO(q)) as z:b0=z.read(e['raw_bytes']+1)
  if len(b0)!=e['raw_bytes'] or sha(b0)!=k:raise ValueError('AIR1 raw identity')
  if require_reencode and exact_gzip(b0,e)!=q:raise ValueError('gzip implementation does not reproduce original AIR1')
  raw.append(b0)
 return h,m,raw

def verify_identity(cle,entry,m,air):
 kind=name_kind(cle)
 if entry.get('kind')!=kind or entry.get('air_sha256')!=sha(air) or entry.get('air_bytes')!=len(air):raise ValueError('entry AIR1 identity mismatch')
 plan=m.get('plan_fields',{})
 if kind=='native':
  e=entry.get('native',{});n=int(cle[1:]);expected=(100000+n if cle[0]=='e' else (200000+n if cle[0]=='r' else 300000+n))
  # Exact frozen catalogue identity for E/R/L (see index_interieurs_additions).
  if plan.get('format')!='aincrad.interieur/1' or plan.get('id')!=e.get('id') or e.get('id')!=expected or e.get('file')!=cle+'.air' or e.get('sha256')!=entry['air_sha256'] or not hexsha(e.get('plan_sha256')) or not hexsha(e.get('glb_sha256')):raise ValueError('native plan/manifest identity mismatch')
 else:
  if not m.get('sample')=='SENTINEL_NOT_HOUSE' or plan.get('format')!='aincrad.synthetic-sentinel/1' or not plan.get('synthetic') or 'native' in entry:raise ValueError('synthetic marker missing')

def encode_house(cle,entry,air,codec='raw-xz'):
 if codec not in ('raw-xz','outer-xz'):raise ValueError('unsupported codec')
 h,m,raw=read_air(air,require_reencode=codec=='raw-xz');verify_identity(cle,entry,m,air);body=struct.pack('<I',len(h))+h+b''.join(raw) if codec=='raw-xz' else air
 if len(body)>MAX_RAW_HOUSE:raise ValueError('raw house exceeds limit')
 chunk=lzma.compress(body,preset=6,format=lzma.FORMAT_XZ)
 if len(chunk)>MAX_CHUNK:raise ValueError('compressed chunk exceeds limit')
 return chunk,len(body)

def decode_house(cle,entry,chunk,codec='raw-xz'):
 if len(chunk)!=entry['chunk_bytes'] or sha(chunk)!=entry['chunk_sha256']:raise ValueError('compressed chunk hash mismatch')
 z=lzma.LZMADecompressor(format=lzma.FORMAT_XZ,memlimit=XZ_MEMLIMIT);body=z.decompress(chunk,max_length=entry['raw_bytes']+1)
 if len(body)!=entry['raw_bytes'] or not z.eof or z.unused_data:raise ValueError('bounded XZ stream mismatch')
 if codec=='outer-xz':
  _,m,_=read_air(body,require_reencode=False);verify_identity(cle,entry,m,body);return body
 if codec!='raw-xz':raise ValueError('unsupported codec')
 if len(body)<4:raise ValueError('missing house header')
 n=struct.unpack_from('<I',body)[0]
 if not integer(n,1,MAX_HEADER) or n+4>len(body):raise ValueError('unbounded house header')
 h=body[4:4+n];m,rows,total,raw_total=parse_air_header(h);offset=4+n
 if offset+raw_total!=len(body):raise ValueError('raw payload mismatch')
 out=bytearray(b'AIR1'+struct.pack('<I',len(h))+h)
 for k,e in rows:
  raw=body[offset:offset+e['raw_bytes']];offset+=len(raw)
  if sha(raw)!=k:raise ValueError('raw lot hash mismatch')
  packed=exact_gzip(raw,e)
  out.extend(packed)
 air=bytes(out);verify_identity(cle,entry,m,air);return air

def atomic_install(path,data):
 """Publish exclusively; no replacement, even if a concurrent worker wins."""
 path=path.absolute();parent=path.parent.resolve(strict=True);path=parent/path.name
 wanted=sha(data)
 if path.is_symlink():raise ValueError('cache symlink refused')
 if path.exists():
  if path.is_file() and sha_file(path)==wanted:return 'hit'
  raise ValueError('existing divergent file retained; do not overwrite')
 fd,tmp=tempfile.mkstemp(prefix='.'+path.name+'.',suffix='.partial',dir=parent);tmp=P(tmp)
 try:
  with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
  if sha_file(tmp)!=wanted:raise ValueError('temporary write corrupted')
  try:os.link(tmp,path)
  except FileExistsError:
   if path.is_symlink() or not path.is_file() or sha_file(path)!=wanted:raise ValueError('concurrent divergent file retained')
   return 'hit_race'
  return 'installed'
 finally:
  if tmp.exists():tmp.unlink()

def pack(manifest,output,allow_synthetic=False,codec='raw-xz'):
 if codec not in ('raw-xz','outer-xz'):raise ValueError('unsupported codec')
 manifest=manifest.resolve(strict=True);root=manifest.parent;output=output.resolve()
 if output.exists():raise ValueError('package already exists; no overwrite')
 if output.is_relative_to(root):raise ValueError('package output outside manifest source directory required')
 m=jload(manifest.read_bytes());entries=m.get('entries',{})
 if m.get('format') not in ('aincrad.air1_interieurs/1','aincrad.air1_offline_fixture/1') or (m.get('format')=='aincrad.air1_offline_fixture/1' and not allow_synthetic) or (m.get('format')=='aincrad.air1_interieurs/1' and m.get('engine_contract')!='aincrad.interieur/1'):raise ValueError('unapproved source manifest format')
 if not isinstance(entries,dict) or not integer(len(entries),1,MAX_ENTRIES):raise ValueError('package count bound')
 output.parent.mkdir(exist_ok=True,parents=True);payload_size=0;index={}
 # Spool each chunk independently; do not hold all houses in memory.
 with tempfile.TemporaryDirectory(prefix='.ad01-builder-',dir=output.parent) as td:
  spool=P(td)/'spool'
  with spool.open('wb') as f:
   for cle,e in sorted(entries.items()):
    kind=name_kind(cle)
    if kind=='synthetic' and (not allow_synthetic or not e.get('synthetic')):raise ValueError('synthetic entries only in explicit test mode')
    if e.get('file')!=cle+'.air' or not hexsha(e.get('sha256')):raise ValueError('unsafe manifest entry')
    src=root/e['file']
    if src.is_symlink() or not src.is_file() or src.stat().st_size>MAX_AIR:raise ValueError('invalid AIR1 source file')
    air=src.read_bytes();base={'kind':kind,'air_sha256':e['sha256'],'air_bytes':len(air)}
    if kind=='native':base['native']=e
    z,n=encode_house(cle,base,air,codec);row={**base,'offset':payload_size,'chunk_bytes':len(z),'chunk_sha256':sha(z),'raw_bytes':n};index[cle]=row;payload_size+=len(z)
    if payload_size>MAX_PACKAGE:raise ValueError('package exceeds disk bound')
    f.write(z)
  head=canonical({'schema':SCHEMA,'codec':'xz6-one-house-command-frame' if codec=='raw-xz' else 'xz6-one-house-air-byte-frame','source_manifest_sha256':sha_file(manifest),'entries':index,'payload_bytes':payload_size,'synthetic_entries':sum(x['kind']=='synthetic' for x in index.values())})
  if len(head)>MAX_HEADER:raise ValueError('package header too large')
  tmp=P(td)/'complete';prefix=MAGIC+struct.pack('<I',len(head))+head
  with tmp.open('wb') as f,spool.open('rb') as z:f.write(prefix);shutil.copyfileobj(z,f,1024*1024);f.flush();os.fsync(f.fileno())
  # Exclusive publication, no replacement of existing package.
  os.link(tmp,output)
 return {'index_sha256':sha(head),'package_sha256':sha_file(output),'package_bytes':output.stat().st_size,'count':len(index),'synthetic_entries':sum(x['kind']=='synthetic' for x in index.values()),'header_bytes':len(head)+8}

class Catalog:
 def __init__(self,path,expected_index_sha):
  if not hexsha(expected_index_sha):raise ValueError('trusted external index SHA required')
  self.path=path.resolve(strict=True);self.identity=self.stat();self.bytes_read=0;self.entry_reads=0
  with self.path.open('rb') as f:
   h=bounded_read(f,8);n=struct.unpack_from('<I',h,4)[0]
   if h[:4]!=MAGIC or not integer(n,1,MAX_HEADER):raise ValueError('AD01 header invalid')
   data=bounded_read(f,n);self.bytes_read=8+n
  if self.stat()!=self.identity or sha(data)!=expected_index_sha:raise ValueError('external index identity mismatch')
  self.index_sha=expected_index_sha;self.header=jload(data);self.entries=self.header.get('entries',{});self.offset=8+n
  if self.header.get('schema')!=SCHEMA or self.header.get('codec') not in ('xz6-one-house-command-frame','xz6-one-house-air-byte-frame') or not isinstance(self.entries,dict) or not integer(len(self.entries),1,MAX_ENTRIES) or not hexsha(self.header.get('source_manifest_sha256')):raise ValueError('index format/count')
  off=0
  for cle,e in sorted(self.entries.items(),key=lambda x:x[1].get('offset',-1)):
   kind=name_kind(cle)
   if kind!=e.get('kind') or not integer(e.get('offset'),0,MAX_PACKAGE) or e.get('offset')!=off or not integer(e.get('chunk_bytes'),1,MAX_CHUNK) or not integer(e.get('raw_bytes'),1,MAX_RAW_HOUSE) or not integer(e.get('air_bytes'),1,MAX_AIR) or not all(hexsha(e.get(k)) for k in ('chunk_sha256','air_sha256')):raise ValueError('index entry bounds')
   if kind=='native':
    a=e.get('native',{});expected=('erl'.index(cle[0])+1)*100000+int(cle[1:])
    if not isinstance(a,dict) or a.get('file')!=cle+'.air' or a.get('id')!=expected or a.get('sha256')!=e['air_sha256'] or not hexsha(a.get('plan_sha256')) or not hexsha(a.get('glb_sha256')):raise ValueError('native manifest identity missing')
   if kind=='synthetic' and 'native' in e:raise ValueError('synthetic cannot be native')
   off+=e['chunk_bytes']
  if self.header.get('synthetic_entries')!=sum(e['kind']=='synthetic' for e in self.entries.values()):raise ValueError('synthetic count mismatch')
  if off!=self.header.get('payload_bytes') or off+ self.offset!=self.identity[2] or off>MAX_PACKAGE:raise ValueError('package file length mismatch')
 def stat(self):
  x=self.path.stat();return (x.st_dev,x.st_ino,x.st_size,x.st_mtime_ns)
 def ensure_unchanged(self):
  if self.stat()!=self.identity:raise ValueError('package changed; reopen with trusted index')
 def extract(self,cle,allow_synthetic=False):
  self.ensure_unchanged();e=self.entries[cle]
  if e['kind']=='synthetic' and not allow_synthetic:raise ValueError('synthetic sentinel refused for native installation')
  with self.path.open('rb') as f:f.seek(self.offset+e['offset']);chunk=bounded_read(f,e['chunk_bytes'])
  self.ensure_unchanged();self.bytes_read+=len(chunk);self.entry_reads+=1;return decode_house(cle,e,chunk,'raw-xz' if self.header['codec']=='xz6-one-house-command-frame' else 'outer-xz')
 def restore(self,cle,cache,allow_synthetic=False):
  self.ensure_unchanged();e=self.entries[cle]
  if e['kind']=='synthetic' and not allow_synthetic:raise ValueError('synthetic sentinel refused')
  cache.mkdir(parents=True,exist_ok=True);target=cache.resolve()/f'{cle}.air';start=time.perf_counter();before=self.bytes_read
  if target.is_symlink():raise ValueError('cache symlink refused')
  if target.exists():
   if not target.is_file() or target.stat().st_size!=e['air_bytes'] or sha_file(target)!=e['air_sha256']:raise ValueError('divergent cache file retained')
   status='hit'
  else:status=atomic_install(target,self.extract(cle,allow_synthetic))
  return {'cle':cle,'status':status,'seconds':time.perf_counter()-start,'archive_bytes_read':self.bytes_read-before,'air_bytes':e['air_bytes'],'sha256':e['air_sha256']}
 def native_manifest(self,cles,cache,out):
  chosen={}
  for cle in cles:
   e=self.entries[cle]
   if e['kind']!='native':raise ValueError('sentinel cannot appear in runtime manifest')
   p=cache.resolve()/f'{cle}.air'
   if p.is_symlink() or not p.is_file() or sha_file(p)!=e['air_sha256']:raise ValueError('restore and verify selected AIR1 first')
   chosen[cle]=e['native']
  if not chosen:raise ValueError('empty runtime manifest')
  # Native provider resolves recipe files beside the manifest.
  if out.absolute().parent.resolve()!=cache.resolve():raise ValueError('runtime manifest must be written beside cache AIR1')
  return atomic_install(out,canonical({'format':'aincrad.air1_interieurs/1','engine_contract':'aincrad.interieur/1','entries':chosen})+b'\n')

def main():
 p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True);a=sub.add_parser('pack');a.add_argument('manifest',type=P);a.add_argument('output',type=P);a.add_argument('--allow-synthetic',action='store_true');a.add_argument('--codec',choices=('raw-xz','outer-xz'),default='raw-xz');b=sub.add_parser('restore');b.add_argument('archive',type=P);b.add_argument('--index-sha256',required=True);b.add_argument('--cache',type=P,required=True);b.add_argument('--house',action='append',required=True);b.add_argument('--manifest-out',type=P);b.add_argument('--allow-synthetic',action='store_true');args=p.parse_args()
 if args.cmd=='pack':print(json.dumps(pack(args.manifest,args.output,args.allow_synthetic,args.codec),indent=2));return
 c=Catalog(args.archive,args.index_sha256);r=[c.restore(x,args.cache,args.allow_synthetic) for x in args.house]
 if args.manifest_out:c.native_manifest(args.house,args.cache,args.manifest_out)
 print(json.dumps({'index_bytes_read':c.offset,'entries':r,'archive_bytes_read':c.bytes_read},indent=2))
if __name__=='__main__':main()
