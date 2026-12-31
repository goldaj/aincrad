"""Lossless source-transport panel, not Godot runtime decoder. Test exact bytes."""
import argparse,gzip,hashlib,lzma,pathlib,time,json,statistics,resource,os,zstandard as zstd
P=pathlib.Path

def benchmark(p):
 raw=p.read_bytes();sha=hashlib.sha256(raw).hexdigest();r={'key':p.stem,'sha256':sha,'bytes':len(raw),'codecs':{}}
 funcs={'gzip6':(lambda b:gzip.compress(b,6,mtime=0),gzip.decompress),'zstd9':(zstd.ZstdCompressor(level=9,threads=0).compress,lambda b:zstd.ZstdDecompressor().decompress(b,max_output_size=len(raw))),'xz6':(lambda b:lzma.compress(b,preset=6),lambda b:lzma.decompress(b,memlimit=64*1024*1024))}
 for name,(comp,dec) in funcs.items():
  t=time.monotonic();packed=comp(raw);ctime=time.monotonic()-t;times=[]
  for _ in range(3):
   t=time.monotonic();out=dec(packed);times.append(time.monotonic()-t);assert len(out)==len(raw) and hashlib.sha256(out).hexdigest()==sha and out==raw
  r['codecs'][name]={'bytes':len(packed),'ratio':len(packed)/len(raw),'encode_s':ctime,'decode_median_ms':statistics.median(times)*1000,'sha_verified':True}
 return r
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('paths',nargs='+',type=P);p.add_argument('--out',type=P,required=True);a=p.parse_args();rows=[]
 for x in a.paths:r=benchmark(x);rows.append(r);print(r,flush=True)
 a.out.write_text(json.dumps({'codec_versions':{'zstandard':zstd.__version__,'python':os.sys.version},'rows':rows,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024},indent=2))
