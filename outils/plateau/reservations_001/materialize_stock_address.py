"""Materialize exactly one verified authored-stock address into a fresh scratch directory. No Git writes."""
import argparse,hashlib,json,os,re,stat,zipfile
from pathlib import Path,PurePosixPath
from verify_stock_archives import verify,parse,read,sha,need,MAX_JSON,BLOCK
DEV=re.compile(r'(?i)^(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?$')
def safe_win(n):
 return all(not DEV.fullmatch(x) and not any(c in '<>:"|?*' for c in x) and not x.endswith((' ','.'))for x in PurePosixPath(n).parts)
def ancestors(path):
 for p in (path,*path.parents):
  try:t=p.lstat()
  except FileNotFoundError:continue
  need(not p.is_symlink()and not getattr(t,'st_file_attributes',0)&0x400,'symlink/reparse ancestor refused')
  need(not (p/'.git').exists() and not ((p/'HEAD').is_file()and (p/'objects').is_dir()),'destination inside Git worktree or bare repository')
def materialize(x,r,archives,key,destination):
 dest=Path(destination).absolute();need('..'not in Path(destination).parts,'ambiguous relative path refused')
 def fresh():
  need(not dest.exists()and not dest.is_symlink()and dest.parent.is_dir(),'fresh destination under existing scratch parent required');ancestors(dest.parent)
 fresh()
 check=verify(x,r,archives,[key]);need(check['selected_artifacts']==5,'exact address count');files=x['records'][key]
 need(all(safe_win(n)for n in files),'Windows unsafe path')
 fresh();dest.mkdir();ancestors(dest);out=[]
 for h in sorted({a['archive_sha256']for a in files.values()}):
  expected=x['archives'][h]['bytes'];src=Path(archives[h])
  with src.open('rb') as f:
   from verify_stock_archives import stream
   hh,_,_=stream(f,expected,expected);need(hh==h,'archive changed since verification');f.seek(0)
   with zipfile.ZipFile(f,'r')as z:
    for n,a in sorted(files.items()):
     if a['archive_sha256']!=h:continue
     p=dest.joinpath(*PurePosixPath(n).parts);need(p.resolve().is_relative_to(dest.resolve()),'destination escape')
     ancestors(p.parent);p.parent.mkdir(parents=True,exist_ok=True);ancestors(p.parent)
     h2=hashlib.sha256();size=0
     with z.open(a['member'])as g,p.open('xb')as w:
      while True:
       b=g.read(BLOCK)
       if not b:break
       size+=len(b);need(size<=a['bytes'],'member exceeds exact size');w.write(b);h2.update(b)
     need(size==a['bytes']and h2.hexdigest()==a['sha256'],'selected member differs')
     ancestors(p.parent);need(not p.is_symlink()and not getattr(p.lstat(),'st_file_attributes',0)&0x400,'materialized file reparse refused')
     with p.open('rb')as written:digest,nbytes,_=stream(written,a['bytes'],a['bytes'])
     need(digest==a['sha256'],'materialized bytes differ');out.append({'artifact':n,'sha256':digest,'bytes':nbytes})
   f.seek(0);hh,_,_=stream(f,expected,expected);need(hh==h,'archive changed during materialization')
 ancestors(dest);need(len(out)==5,'partial extraction');actual={p.relative_to(dest).as_posix()for p in dest.rglob('*')if p.is_file()};need(actual==set(files),'unexpected materialized path')
 return {'schema':'aincrad.authored-stock-materialization/1','key':key,'owner':x['owner'],'reservation_pin':x['reservation_pin'],'archive_check':check,'artifacts':out,'native_qa':False,'art_qa':False,'candidate_registered':False,'publication_autorisee':False}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--manifest',type=Path,required=True);a.add_argument('--expected-manifest-sha256',required=True);a.add_argument('--registry-json',type=Path,required=True);a.add_argument('--expected-reservation-pin',required=True);a.add_argument('--archive',action='append',nargs=2,required=True);a.add_argument('--key',required=True);a.add_argument('--destination',type=Path,required=True);a.add_argument('--out',type=Path,required=True);v=a.parse_args()
 try:
  m=read(v.manifest,MAX_JSON);r=read(v.registry_json,MAX_JSON);need(sha(m)==v.expected_manifest_sha256,'manifest SHA mismatch');x=parse(m);need(x['reservation_pin']==v.expected_reservation_pin and x['reservation_sha256']==sha(r),'reservation evidence differs')
  ps=dict(v.archive);need(len(ps)==len(v.archive),'duplicate archive argument');out=v.out.absolute();dest=v.destination.absolute();need(not out.exists()and out.parent.is_dir()and not out.resolve().is_relative_to(dest.resolve()),'fresh external receipt path required');ancestors(out.parent)
  result=materialize(x,parse(r),ps,v.key,dest);need(sha(read(v.manifest,MAX_JSON))==sha(m)and sha(read(v.registry_json,MAX_JSON))==sha(r),'inputs changed')
  result['manifest_sha256']=sha(m);result['reservation_sha256']=sha(r)
  with out.open('x',encoding='utf8',newline='\n')as f:json.dump(result,f,indent=2,sort_keys=True,allow_nan=False);f.write('\n')
  print(json.dumps({'materialized':v.key,'artifacts':5,'receipt_sha256':sha(out.read_bytes())}));return 0
 except (ValueError,TypeError,KeyError,OSError,RuntimeError,zipfile.BadZipFile,NotImplementedError)as e:a.exit(2,'materialization refused/partial (preserve scratch, no candidate): '+str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
