"""Export and run the pinned microproject with official release templates, not game main."""
import argparse,hashlib,json,os,pathlib,shutil,subprocess
P=pathlib.Path
VERSION='4.8.stable.official.6b1d9928d'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def env(profile):
 e=os.environ.copy(); e.update(HOME=str(profile),XDG_DATA_HOME=str(profile/'data'),XDG_CONFIG_HOME=str(profile/'config'),XDG_CACHE_HOME=str(profile/'cache'))
 for k in ('HOME','XDG_DATA_HOME','XDG_CONFIG_HOME','XDG_CACHE_HOME'):P(e[k]).mkdir(parents=True,exist_ok=True)
 return e
def run(args,cwd,e,log):
 q=subprocess.run(args,cwd=cwd,env=e,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=120);log.write_bytes(q.stdout)
 if q.returncode:raise RuntimeError(f'{log.name}: {q.returncode}')
 return q.stdout.decode(errors='replace')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=P,required=True,help='isolated previously imported E3 microproject only');p.add_argument('--templates',type=P,required=True);p.add_argument('--out',type=P,required=True);p.add_argument('--godot',default='godot');a=p.parse_args()
 r=a.out.resolve();proj=a.project.resolve(strict=True);source=a.templates.resolve(strict=True);assert not r.exists() and not r.is_relative_to(proj)
 r.mkdir();released=r/'release';released.mkdir();e=env(r/'build-profile');td=P(e['XDG_DATA_HOME'])/'godot/export_templates/4.8.stable';td.mkdir(parents=True)
 # No global install. Official pinned version, verify template report digest first.
 rep=json.loads((source/'templates-report.json').read_text())
 for f in rep['members']:
  name=P(f['member']).name
  assert name in ('linux_debug.x86_64','linux_release.x86_64','version.txt') and sha(source/name)==f['sha256']
  if name.endswith('.x86_64'):assert subprocess.check_output([str(source/name),'--version'],text=True).strip()==VERSION
  (td/name).symlink_to(source/name)
 assert 'Aincrad AIR1 Export Witness 001' in (proj/'project.godot').read_text()
 exe=released/'witness.x86_64';pck=released/'witness.pck'
 run([a.godot,'--headless','--path',str(proj),'--export-release','Linux test',str(exe)],r,e,r/'export-release.log')
 pck.chmod(0o444);binary={p.name:{'bytes':p.stat().st_size,'sha256':sha(p)} for p in (exe,pck)}
 cases={}
 def trial(profile,expect,name):
  s=run([str(exe),'--headless','--audio-driver','Dummy','--','--expect='+expect],released,env(profile),r/(name+'.log'))
  d=json.loads(next(l[13:] for l in s.splitlines() if l.startswith('EXPORT_BENCH ')));assert d['failed']==0 and d['mode']==expect;cases[name]=d
 base=r/'profile';trial(base,'cold','cold');trial(base,'warm','warm')
 for name in ('corrupt','engine','partial'):
  d=r/(name+'-profile');shutil.copytree(base,d)
  x=next(d.rglob('e00003.scn'));m=x.with_suffix('.json')
  if name=='corrupt':
   b=bytearray(x.read_bytes());b[len(b)//2]^=1;x.write_bytes(b)
  if name=='engine':
   j=json.loads(m.read_text());j['identity']['engine_build']='0'*40;m.write_text(json.dumps(j))
  if name=='partial':
   x.rename(x.with_name('e00003.pending.scn'));m.rename(m.with_name('e00003.pending.json'))
  before={f.name:sha(f) for f in x.parent.iterdir() if f.is_file()};trial(d,'fallback',name)
  assert before=={f.name:sha(f) for f in x.parent.iterdir() if f.is_file()}
 assert all(sha(released/k)==v['sha256'] for k,v in binary.items())
 report={'standalone_release':True,'binary':binary,'cases':cases,'checks':sum(c['checks'] for c in cases.values()),'native_cache_bytes':next(base.rglob('e00003.scn')).stat().st_size}
 (r/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
