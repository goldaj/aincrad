"""Reopen the frozen benchmark archive, revalidate all 100, portable real trio
and a true new-process cache hit. Uses fresh output directory, no overwrite.
Optional Linux RSS process measurements; installer itself is stdlib portable.
"""
from pathlib import Path
import argparse,json,subprocess,sys,time,tempfile
from paquet_air1_local import *

def run(bench,out):
 out.mkdir(exist_ok=False);source=bench/'source';report=jload((bench/'report.json').read_bytes());archive=bench/'panel100.ad01';t=time.perf_counter();cat=Catalog(archive,report['pack100']['index_sha256']);count=0
 for cle,e in cat.entries.items():
  b=cat.extract(cle,allow_synthetic=True)
  if b!=(source/f'{cle}.air').read_bytes():raise ValueError('final exact mismatch')
  count+=1
 report['final_verification']={'entries_exact':count,'seconds':time.perf_counter()-t,'archive_bytes_read':cat.bytes_read,'index_sha256':cat.index_sha,'code_sha256':sha_file(Path(__file__).with_name('paquet_air1_local.py'))}
 module=Path(__file__).with_name('paquet_air1_local.py');cmd=[sys.executable,str(module),'restore',str(archive),'--index-sha256',report['pack100']['index_sha256'],'--cache',str(bench/'cache'),'--house','e00003'];t=time.perf_counter();proc=subprocess.run(cmd,capture_output=True,check=True,text=True);j=json.loads(proc.stdout);assert j['entries'][0]['status']=='hit' and j['entries'][0]['archive_bytes_read']==0;report['new_process_restart']={'process_seconds':time.perf_counter()-t,**j}
 portable=out/'portable-real3.ad01';t=time.perf_counter();info=pack(source/'native-only.json',portable,codec='outer-xz');build_s=time.perf_counter()-t;c=Catalog(portable,info['index_sha256']);cache=out/'portable-cache';rows=[]
 for cle in ('e00003','e00004','e00016'):
  row=c.restore(cle,cache);assert (cache/f'{cle}.air').read_bytes()==(source/f'{cle}.air').read_bytes();rows.append(row)
 c.native_manifest(['e00003','e00004','e00016'],cache,cache/'active.json')
 report['portable_real3']={**info,'pack_s':build_s,'roundtrip_exact':True,'entries':rows,'codec':'outer-xz; no gzip recompression'}
 try:import resource
 except ImportError:resource=None
 if resource:
  mem=[];wrapper='import subprocess,resource,json,sys; p=subprocess.run(sys.argv[1:],capture_output=True,check=True,text=True); print(json.dumps({"rss_kib":resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,"result":json.loads(p.stdout)}))'
  for codec,arc,ix in [('raw-xz',archive,report['pack100']['index_sha256']),('outer-xz',portable,info['index_sha256'])]:
   for cle in ('e00003','e00004','e00016'):
    with tempfile.TemporaryDirectory(prefix='ad01-rss-') as td:
     cmd=[sys.executable,'-c',wrapper,sys.executable,str(module),'restore',str(arc),'--index-sha256',ix,'--cache',td,'--house',cle];t=time.perf_counter();q=subprocess.run(cmd,capture_output=True,check=True,text=True);x=json.loads(q.stdout);a=x['result']['entries'][0];mem.append({'codec':codec,'cle':cle,'rss_kib':x['rss_kib'],'restore_seconds':a['seconds'],'archive_entry_bytes_read':a['archive_bytes_read'],'wrapper_wall_seconds':time.perf_counter()-t})
  report['isolated_single_entry_process_memory']=mem
 (out/'report-final.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');print(json.dumps(report,indent=2,ensure_ascii=False))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('bench',type=Path);p.add_argument('out',type=Path);a=p.parse_args();run(a.bench.resolve(strict=True),a.out.resolve())
