"""Measure exact Git object pack sizes in an isolated bare repo; no push, no project alterations."""
import argparse,pathlib,subprocess,hashlib,time,json,os,tempfile,resource
P=pathlib.Path

def run(root,args,data=None,output=None):
 return subprocess.run(['git','-c','gc.auto=0','-c','maintenance.auto=false','-C',str(root),*args],input=data,stdout=output if output else subprocess.PIPE,stderr=subprocess.PIPE,check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=P,required=True);p.add_argument('paths',nargs='+',type=P);a=p.parse_args();a.out.mkdir();repo=a.out/'objects.git';repo.mkdir();run(repo,['init','--bare']);rows=[]
 for x in a.paths:
  b=x.read_bytes();oid=run(repo,['hash-object','-w','--stdin'],data=b).stdout.decode().strip();rows.append({'name':x.name,'git_oid':oid,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
 ids='\n'.join(sorted({x['git_oid'] for x in rows})).encode()+b'\n';rs={}
 for n,opts in [('no_delta',['--window=0']),('delta10',['--window=10','--depth=50','--threads=1','--window-memory=128m'])]:
  pack=a.out/(n+'.pack');t=time.monotonic()
  with pack.open('wb') as f:run(repo,['pack-objects','--stdout',*opts],data=ids,output=f)
  wall=time.monotonic()-t;run(repo,['index-pack',str(pack)]);verify=run(repo,['verify-pack','-v',str(pack.with_suffix('.idx'))]).stdout.decode();assert all(x['git_oid'] in verify for x in rows);rs[n]={'bytes':pack.stat().st_size,'wall_s':wall,'sha256':hashlib.sha256(pack.read_bytes()).hexdigest(),'packed_objects':len(set(x['git_oid'] for x in rows))};print(n,rs[n],flush=True)
 report={'rows':rows,'variants':rs,'peak_rss_mib':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1024};(a.out/'report.json').write_text(json.dumps(report,indent=2));print('raw',sum(x['bytes'] for x in rows))
