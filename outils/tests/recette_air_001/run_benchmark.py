"""Run the AIR recipe witness in a new project directory. CPU headless only.
No writes to original repo or GLB; .import is changed only in copied fixture.
"""
import argparse,pathlib,subprocess,sys,shutil,tempfile,hashlib,time

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--godot',default='godot');p.add_argument('--air',type=pathlib.Path);p.add_argument('--raw-gzip',type=pathlib.Path);p.add_argument('--glb',type=pathlib.Path,required=True);p.add_argument('--plan',type=pathlib.Path,required=True);p.add_argument('--work-parent',type=pathlib.Path,required=True);p.add_argument('--timeout',type=int,default=120);a=p.parse_args();own=pathlib.Path(__file__).resolve().parent;outils=own.parents[1];assert a.air is not None or a.raw_gzip is not None
 parent=a.work_parent.resolve(strict=True);repo=outils.parent.resolve();assert parent!=repo and repo not in parent.parents,'Use a QA directory outside the checkout'
 work=pathlib.Path(tempfile.mkdtemp(prefix='air-cpu-',dir=parent));print('QA isolated directory:',work)
 for n in ('project.godot','check_full.gd','check_negative.gd'):shutil.copyfile(own/n,work/n)
 shutil.copyfile(outils/'plateau/recette_compacte_001.gd',work/'recette_compacte.gd');shutil.copyfile(a.glb,work/'reference.glb');shutil.copyfile(a.plan,work/'reference-plan.json')
 if a.air:shutil.copyfile(a.air,work/'e16_complete_recipe.air')
 if a.raw_gzip:shutil.copyfile(a.raw_gzip,work/'e16_complete_recipe.json.gz')
 def run(cmd,name):
  print('RUN',name,flush=True);start=time.perf_counter()
  with (work/name).open('wb') as f:subprocess.run(cmd,cwd=work,stdout=f,stderr=subprocess.STDOUT,check=True,timeout=a.timeout)
  print('PASS',name,'wall_seconds',round(time.perf_counter()-start,3),flush=True)
 run([a.godot,'--headless','--editor','--import'],'import.log');imp=work/'reference.glb.import';txt=imp.read_text(encoding='utf-8');assert 'meshes/force_disable_compression=' in txt;txt=txt.replace('meshes/force_disable_compression=false','meshes/force_disable_compression=true');imp.write_text(txt,encoding='utf-8',newline='\n')
 # Merely editing .import can leave the prior compressed resource cached.
 # Only remove the generated .godot directory of this freshly created QA
 # project, after proving it cannot point to an existing checkout.
 cache=work/'.godot';assert cache.is_dir() and not cache.is_symlink() and cache.resolve().parent==work.resolve();shutil.rmtree(cache)
 run([a.godot,'--headless','--editor','--import'],'import-exact.log');assert 'meshes/force_disable_compression=true' in imp.read_text()
 mode=['--stream'] if a.air else []
 run([a.godot,'--headless','--script','res://check_full.gd','--',*mode,'--build-only'],'build-only.log');run([a.godot,'--headless','--script','res://check_full.gd','--',*mode],'physics-poses.log')
 run([sys.executable,str(outils/'plateau/comparer_banques_cpu.py'),str(work/'dumps_generated'),str(work/'dumps_imported'),str(work/'parity.json')],'parity.log')
 if a.air:
  run([sys.executable,str(own/'generer_negatifs.py'),str(work/'e16_complete_recipe.air'),str(work/'negative')],'negatives-generate.log');run([a.godot,'--headless','--script','res://check_negative.gd'],'negatives.log')
 print('All checks passed; no production or external transfer performed.')
if __name__=='__main__':main()
