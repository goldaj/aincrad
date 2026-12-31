"""Fetch only official Linux x86_64 Godot 4.8 ZIP members (CRC checked, not whole asset hash)."""
import argparse,concurrent.futures,hashlib,json,pathlib,subprocess,urllib.request,zipfile
P=pathlib.Path
URL='https://github.com/godotengine/godot-builds/releases/download/4.8-stable/Godot_v4.8-stable_export_templates.tpz'
TOTAL=1351038273
OFFICIAL_SHA='b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78'
VERSION='4.8.stable.official.6b1d9928d'
NAMES=('templates/linux_debug.x86_64','templates/linux_release.x86_64','templates/version.txt')
def fetch(a,b):
 req=urllib.request.Request(URL,headers={'Range':f'bytes={a}-{b}','User-Agent':'Aincrad-read-only'})
 with urllib.request.urlopen(req,timeout=100) as f:
  assert f.status==206 and f.headers.get('Content-Range')==f'bytes {a}-{b}/{TOTAL}',"Range unsupported; stop, don't download full asset"
  data=f.read(b-a+2);assert len(data)==b-a+1
 return data
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('out',type=P);args=a.parse_args();r=args.out.resolve();assert not r.exists();r.mkdir()
 sparse=r/'zip-range-index.tmp';tail=fetch(TOTAL-65536,TOTAL-1)
 with sparse.open('wb') as f:f.seek(TOTAL-len(tail));f.write(tail)
 with zipfile.ZipFile(sparse) as z:infos=[z.getinfo(n) for n in NAMES]
 def part(x):
  b=x.header_offset;e=min(TOTAL-1,b+x.compress_size+4096);return b,fetch(b,e)
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  for b,data in pool.map(part,infos):
   with sparse.open('r+b') as f:f.seek(b);f.write(data)
 report={'official_asset':URL,'whole_archive_bytes':TOTAL,'whole_archive_official_sha256':OFFICIAL_SHA,'whole_archive_hash_verified':False,'members':[]}
 with zipfile.ZipFile(sparse) as z:
  for x in infos:
   data=z.read(x);assert len(data)==x.file_size
   out=r/P(x.filename).name;out.write_bytes(data)
   if out.name.endswith('.x86_64'):
    out.chmod(0o755)
    assert subprocess.check_output([str(out),'--version'],text=True).strip()==VERSION
   report['members'].append({'member':x.filename,'crc32':f'{x.CRC:08x}','bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'compressed_bytes':x.compress_size})
 (r/'templates-report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
