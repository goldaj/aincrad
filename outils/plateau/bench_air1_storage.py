"""AIR1 storage-only benchmark. Native AIR1 runtime/package format unchanged.
Benchmarks external compression and lossless raw-block re-containerization.
Every candidate must reconstruct the ORIGINAL complete AIR1 file bit-for-bit.
No Blender, Godot, source edits, or new geometry. Trusted local files only.
"""
from __future__ import annotations
import argparse,base64,gzip,hashlib,json,lzma,pathlib,struct,time,sys,zlib,statistics
import zstandard as zs
P=pathlib.Path
MAX_RAW=128*1024*1024
sha=lambda x:hashlib.sha256(x).hexdigest()
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf8')
def enc(obj):return base64.b64encode(obj).decode('ascii')
def dec(obj):return base64.b64decode(obj,validate=True)
def frame(meta,body=b''):
 h=canonical(meta);return struct.pack('<I',len(h))+h+body
def unframe(blob):
 if len(blob)<4:raise ValueError('frame missing')
 n=struct.unpack_from('<I',blob)[0]
 if n>len(blob)-4:raise ValueError('frame truncated')
 return json.loads(blob[4:4+n]),blob[4+n:]
def parse_air(b):
 if b[:4]!=b'AIR1':raise ValueError('not AIR1')
 n=struct.unpack_from('<I',b,4)[0];h=b[8:8+n];data=json.loads(h);p=b[8+n:];raw={};blocks={};offset=0
 for k,e in sorted(data['entries'].items(),key=lambda x:int(x[1]['offset'])):
  if int(e['offset'])!=offset or int(e['bytes'])<1 or int(e['raw_bytes'])>MAX_RAW:raise ValueError('bad AIR1 block boundaries')
  x=p[offset:offset+e['bytes']];q=gzip.decompress(x)
  if sha(x)!=e['sha256'] or sha(q)!=k or len(q)!=e['raw_bytes']:raise ValueError('AIR1 block hash mismatch')
  if gzip.compress(q,9,mtime=0)!=x:raise ValueError('this environment cannot reconstruct original gzip bytes')
  raw[k]=q;blocks[k]=x;offset+=len(x)
 if offset!=len(p):raise ValueError('extra AIR1 payload')
 return {'header':h,'meta':data,'raw':raw,'blocks':blocks,'air':b}
def reconstruct(h,raw):
 meta=json.loads(h);out=bytearray(b'AIR1'+struct.pack('<I',len(h))+h)
 for k,e in sorted(meta['entries'].items(),key=lambda x:int(x[1]['offset'])):
  q=raw[k]
  if sha(q)!=k or len(q)!=e['raw_bytes']:raise ValueError('block raw identity mismatch')
  x=gzip.compress(q,9,mtime=0)
  if len(x)!=e['bytes'] or sha(x)!=e['sha256']:raise ValueError('exact gzip identity mismatch')
  out.extend(x)
 return bytes(out)
def validate_files(files):
 for name,v in files.items():
  if not name or '/' in name or '\\' in name or '..' in name:raise ValueError('unsafe label')
  if len(v['air'])>MAX_RAW:raise ValueError('file too large')
def primary(data,codec):
 if codec=='gzip9':return gzip.compress(data,9,mtime=0)
 if codec=='xz6':return lzma.compress(data,preset=6)
 if codec=='zstd9':return zs.ZstdCompressor(level=9,threads=0).compress(data)
 raise ValueError(codec)
def inverse(data,codec):
 if codec=='gzip9':return gzip.decompress(data)
 if codec=='xz6':return lzma.decompress(data)
 if codec=='zstd9':return zs.ZstdDecompressor().decompress(data,max_output_size=MAX_RAW)
 raise ValueError(codec)
def solid_pack(files,codec,raw):
 """Solid storage-only frame with all original headers and dedup exact blocks."""
 validate_files(files);manifest={};parts={}
 for name,f in files.items():
  manifest[name]={'sha256':sha(f['air']),'header':enc(f['header'])}
  for k,b in f['raw' if raw else 'blocks'].items():
   if k in parts and parts[k]!=b:raise ValueError('shared hash/content mismatch')
   parts[k]=b
 layout=[(k,len(b)) for k,b in sorted(parts.items())];body=b''.join(parts[k] for k,n in layout);m={'files':manifest,'blocks':layout,'raw':raw};d=frame(m,body)
 return b'AS01'+codec.encode().ljust(8,b'\0')+primary(d,codec),len(d),len(parts)
def solid_unpack(blob):
 if blob[:4]!=b'AS01':raise ValueError('wrong format')
 codec=blob[4:12].rstrip(b'\0').decode();m,body=unframe(inverse(blob[12:],codec));parts={};p=0
 for k,n in m['blocks']:
  if n<1 or p+n>len(body) or k in parts:raise ValueError('bad raw frame')
  parts[k]=body[p:p+n];p+=n
 if p!=len(body):raise ValueError('extra frame')
 result={}
 for name,f in m['files'].items():
  header=dec(f['header']);meta=json.loads(header)
  if m['raw']:a=reconstruct(header,parts)
  else:
   payload=[]
   for k,e in sorted(meta['entries'].items(),key=lambda x:int(x[1]['offset'])):
    x=parts[k]
    if len(x)!=e['bytes'] or sha(x)!=e['sha256']:raise ValueError('gzip shared block hash mismatch')
    payload.append(x)
   a=b'AIR1'+struct.pack('<I',len(header))+header+b''.join(payload)
  if sha(a)!=f['sha256']:raise ValueError('recovered AIR1 hash differs')
  result[name]=a
 return result

def training_samples(files,exclude,stride=8192,cap=256):
 """Fixed even sample locations across sorted raw lots, no target leakage."""
 samples=[]
 for name,f in sorted(files.items()):
  if name==exclude:continue
  rows=[]
  for k,q in sorted(f['raw'].items()):
   for off in range(0,len(q),stride):
    chunk=q[off:off+stride]
    if len(chunk)>=1024:rows.append(chunk)
  # At most cap chunks per training house, evenly spaced in deterministic order.
  n=len(rows)
  if n>cap:rows=[rows[(i*n)//cap] for i in range(cap)]
  samples.extend(rows)
 return samples

def independent_pack(f,dict_bytes=b''):
 d=zs.ZstdCompressionDict(dict_bytes) if dict_bytes else None;c=zs.ZstdCompressor(level=9,dict_data=d,threads=0);parts=[];layout=[]
 for k,q in sorted(f['raw'].items()):
  x=c.compress(q);layout.append((k,len(x),len(q)));parts.append(x)
 m={'air_sha256':sha(f['air']),'header_bytes':len(f['header']),'dictionary_bytes':len(dict_bytes),'blocks':layout}
 return b'AI01'+frame(m,f['header']+dict_bytes+b''.join(parts))
def independent_unpack(blob):
 if blob[:4]!=b'AI01':raise ValueError('wrong format')
 m,payload=unframe(blob[4:]);hlen=m['header_bytes'];dlen=m['dictionary_bytes'];header=payload[:hlen];dict_bytes=payload[hlen:hlen+dlen];d=zs.ZstdCompressionDict(dict_bytes) if dict_bytes else None;z=zs.ZstdDecompressor(dict_data=d);p=hlen+dlen;raw={}
 for k,n,size in m['blocks']:
  if n<1 or size<1 or size>MAX_RAW or p+n>len(payload) or k in raw:raise ValueError('bad independent frames')
  b=z.decompress(payload[p:p+n],max_output_size=size)
  if len(b)!=size or sha(b)!=k:raise ValueError('independent block identity mismatch')
  raw[k]=b;p+=n
 if p!=len(payload):raise ValueError('trailing independent data')
 recovered=reconstruct(header,raw)
 if sha(recovered)!=m['air_sha256']:raise ValueError('recovered AIR1 identity mismatch')
 return recovered

def measure(label,baseline,packer,unpacker,expected,extra=None):
 t=time.perf_counter();blob=packer();packed=time.perf_counter()-t;t=time.perf_counter();restored=unpacker(blob);unpacked=time.perf_counter()-t
 if restored!=expected:raise AssertionError(label+' exact bytes mismatch')
 return {'variant':label,'bytes':len(blob),'baseline_bytes':baseline,'reduction_pct':100*(1-len(blob)/baseline),'pack_s':packed,'roundtrip_restore_s':unpacked,'roundtrip_exact':True,**(extra or {})}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=P,nargs='+');p.add_argument('--report',type=P,required=True);a=p.parse_args();files={x.stem:parse_air(x.read_bytes()) for x in a.input};assert len(files)==len(a.input) and 2<=len(files)<=10
 rows={};summary={};all_compressed={};clones=[]
 for name,f in files.items():
  b=f['air'];baseline=len(b);rr=[];summary[name]={'air_bytes':baseline,'header_bytes':len(f['header']),'raw_shape_bytes':sum(len(q) for q in f['raw'].values()),'max_raw_shape_bytes':max(len(q) for q in f['raw'].values()),'shape_count':len(f['raw']),'air_sha256':sha(b)}
  for k,v in f['blocks'].items():
   if k in all_compressed:clones.append({'shape':k,'first':all_compressed[k][0],'other':name,'duplicate_compressed_bytes':len(v)})
   else:all_compressed[k]=(name,len(v))
  for codec in ('gzip9','zstd9','xz6'):
   rr.append(measure('outer_'+codec,baseline,lambda:primary(b,codec),lambda x:inverse(x,codec),b))
  rr.append(measure('zstd9_independent_raw',baseline,lambda:independent_pack(f),independent_unpack,b))
  # Independent, leave-one-home-out dictionary training: fixed 32 KiB.
  samples=training_samples(files,name);t=time.perf_counter();db=zs.train_dictionary(32768,samples).as_bytes();train=time.perf_counter()-t
  rr.append(measure('zstd9_independent_heldout_dict32k',baseline,lambda:independent_pack(f,db),independent_unpack,b,{'dictionary_bytes':len(db),'training_samples':len(samples),'training_s':train,'training_houses':sorted(set(files)-{name})}))
  for codec in ('zstd9','xz6'):
   rr.append(measure('solid_raw_'+codec,baseline,lambda:solid_pack({name:f},codec,True)[0],solid_unpack,{name:b}))
  rows[name]=rr
 total=sum(x['air_bytes'] for x in summary.values());expected={name:f['air'] for name,f in files.items()};panel=[]
 for codec in ('zstd9','xz6'):
  for raw in (False,True):
   label='panel_solid_'+('raw_' if raw else 'gzip_blocks_')+codec
   panel.append(measure(label,total,lambda:solid_pack(files,codec,raw)[0],solid_unpack,expected))
 # Corruption of a complete package cannot become silent success.
 probe=solid_pack(files,'zstd9',True)[0];bad=bytearray(probe);bad[len(bad)//2]^=127
 try:assert solid_unpack(bytes(bad))==expected
 except (Exception,AssertionError):negative=True
 else:negative=False
 result={'schema':'aincrad.air1_storage_bench/1','sources':summary,'per_house':rows,'panel':panel,'panel_air_bytes':total,'cross_house_exact_duplicates':clones,'raw_panel_unique_bytes':sum(len(next(f['raw'][k] for f in files.values() if k in f['raw'])) for k in all_compressed),'negative_corruption_refused':negative,'zstd_version':zs.__version__,'python':sys.version,'notes':'Trusted authoring benchmark, storage only. Native AIR1 restored verbatim for runtime; no geometry changed. Timing wall-clock single pass, not statistically representative.'}
 a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
