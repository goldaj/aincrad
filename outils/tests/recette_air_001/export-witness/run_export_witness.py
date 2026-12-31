"""Reproduce the tiny E3 PCK export; copy only pinned native assets from local approved fixture."""
import argparse,pathlib,subprocess,os,shutil,json,hashlib
P=pathlib.Path
EXPECTED={'e00003.air':'6169845eb6bebc1b79e28a8b2e94438f1da8d0ac8c7e2e1b25d71ef24a97e513','e00003.glb':'b61c1fee9ad9d5af048fc5e2f08d8cf712e6bd4f917ff182cb701cada7cf72ef','e00003.json':'a9d74e47e76d92aa6ecb7450c3198328391695d7b745280b32cca072aba5a61c'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def env_for(profile):
 e=os.environ.copy();e.update(HOME=str(profile),XDG_DATA_HOME=str(profile/'data'),XDG_CONFIG_HOME=str(profile/'config'),XDG_CACHE_HOME=str(profile/'cache'))
 for k in ('HOME','XDG_DATA_HOME','XDG_CONFIG_HOME','XDG_CACHE_HOME'):P(e[k]).mkdir(parents=True,exist_ok=True)
 return e
def run(args,cwd,env,log,allow_fail=False):
 q=subprocess.run(args,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=120)
 log.write_bytes(q.stdout)
 if not allow_fail and q.returncode:raise RuntimeError(f'{log.name}: {q.returncode}')
 return q.returncode,q.stdout.decode(errors='replace')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--fixture',type=P,required=True,help='existing AIR1 scale microproject (art, plateau, monde)');p.add_argument('--out',type=P,required=True);p.add_argument('--godot',default='godot');a=p.parse_args()
 if os.name!='posix':raise ValueError('Linux witness only; Windows requires separate protocol')
 f=a.fixture.resolve(strict=True);r=a.out.resolve();assert not r.exists() and not r.is_relative_to(f)
 proj=r/'project';log=r/'log';run_dir=r/'run'
 for x in (proj/'art',proj/'plateau',proj/'monde/interieurs_001_additions',log,run_dir):x.mkdir(parents=True,exist_ok=True)
 templates=P(__file__).parent
 for n in ('project.godot','main.tscn','main.gd','export_presets.cfg'):shutil.copyfile(templates/n,proj/n)
 for n,h in EXPECTED.items():
  local='monde/interieurs_001_additions/' if n.endswith('.json') else 'art/'
  assert sha(f/local/n)==h,n
  shutil.copyfile(f/local/n,proj/local/n)
 shutil.copyfile(f/'art/air1-panel.json',proj/'art/air1-panel.json')
 shutil.copyfile(f/'plateau/recette_compacte_001.gd',proj/'plateau/recette_compacte_001.gd')
 e=env_for(r/'home');g=[a.godot,'--headless']
 run(g+['--editor','--import','--path',str(proj)],r,e,log/'import.log')
 im=proj/'art/e00003.glb.import';t=im.read_text().replace('meshes/force_disable_compression=false','meshes/force_disable_compression=true');assert 'meshes/force_disable_compression=true' in t;im.write_text(t)
 run(g+['--editor','--import','--path',str(proj)],r,e,log/'import-exact.log')
 pack=run_dir/'witness.pck'
 run(g+['--path',str(proj),'--export-pack','Linux test',str(pack)],r,e,log/'export-pack.log');pack.chmod(0o444);digest=sha(pack)
 cases={}
 def trial(profile,expect,name):
  _,s=run(g+['--audio-driver','Dummy','--main-pack',str(pack),'--','--expect='+expect],run_dir,env_for(profile),log/(name+'.log'))
  z=json.loads(next(l[13:] for l in s.splitlines() if l.startswith('EXPORT_BENCH ')))
  assert not z['failed'] and z['mode']==expect;cases[name]=z
 profile=r/'run-profile';trial(profile,'cold','cold');trial(profile,'warm','warm')
 for name in ('corrupt','engine','partial'):
  d=r/(name+'-profile');shutil.copytree(profile,d)
  x=next(d.rglob('e00003.scn'));m=x.with_suffix('.json')
  if name=='corrupt':
   b=bytearray(x.read_bytes());b[len(b)//2]^=1;x.write_bytes(b)
  if name=='engine':
   j=json.loads(m.read_text());j['identity']['engine_build']='0'*40;m.write_text(json.dumps(j))
  if name=='partial':
   x.rename(x.with_name('e00003.pending.scn'));m.rename(m.with_name('e00003.pending.json'))
  before={f.name:sha(f) for f in x.parent.iterdir() if f.is_file()}
  trial(d,'fallback',name)
  assert before=={f.name:sha(f) for f in x.parent.iterdir() if f.is_file()},name
 assert digest==sha(pack)
 # Release export separate destination to avoid replacing proof pack.
 release=r/'release';release.mkdir()
 status,_=run(g+['--path',str(proj),'--export-release','Linux test',str(release/'witness.x86_64')],r,e,log/'export-release.log',True)
 report={'pck_sha256':digest,'pck_bytes':pack.stat().st_size,'cases':cases,'checks':sum(c['checks'] for c in cases.values()),'native_cache_bytes':next(profile.rglob('e00003.scn')).stat().st_size,'release_export_status':status,'release_executable_exists':(release/'witness.x86_64').is_file()}
 (r/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
