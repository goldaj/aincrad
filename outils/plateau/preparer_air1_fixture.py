"""Stage a fresh provider-only CPU fixture from an approved checkout and panel.
No external downloads, no writes into source, no game executable/profile.
"""
import argparse,pathlib,json,hashlib,shutil,re
P=pathlib.Path

def stage(source,out,panel,testscript):
 source=source.resolve(strict=True);panel=panel.resolve(strict=True);out=out.resolve()
 if out.exists() or out.is_relative_to(source) or source.is_relative_to(out):raise ValueError('fresh destination outside source required')
 m=json.loads((panel/'air1-panel.json').read_text('utf8'));jeu=source/'jeu';out.mkdir(parents=True);project=out/'project';project.mkdir();recipes=out/'recipes';recipes.mkdir()
 def copied(src,dst,sha=None):
  b=src.read_bytes()
  if sha and hashlib.sha256(b).hexdigest()!=sha:raise ValueError(f'Native source identity mismatch: {src.name}')
  dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(b)
 for c,e in m['entries'].items():
  copied(panel/e['file'],recipes/e['file'],e['sha256']);copied(jeu/'monde/interieurs_001_additions'/f'{c}.json',project/'monde/interieurs_001_additions'/f'{c}.json',e['plan_sha256'])
  if c in ('e00003','e00004'):copied(jeu/'art/interieurs_001'/f'{c}.glb',project/f'{c}.glb',e['glb_sha256'])
 copied(panel/'air1-panel.json',recipes/'air1-panel.json');copied(testscript,project/'check_provider.gd')
 for n in ('air1_interieurs_001.gd','recette_compacte_001.gd'):copied(jeu/'plateau'/n,project/'plateau'/n)
 shader=jeu/'plateau/interieurs_001.gdshader';s=shader.read_text('utf8');incs=re.findall(r'#include "res://([^"]+)"',s)
 for n in incs:
  pp=P(n);assert not pp.is_absolute() and '..' not in pp.parts
  text=(jeu/pp).read_text('utf8');assert '#include' not in text;s=s.replace('#include "res://'+n+'"',text)
 assert '#include' not in s;(project/'plateau/interieurs_001_headless.gdshader').write_text(s,encoding='utf8')
 (project/'project.godot').write_text('config_version=5\n[application]\nconfig/name="AIR1 multi-address provider fixture"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n',encoding='utf8')
 return {'project':str(project),'manifest':str(recipes/'air1-panel.json'),'shader_native':hashlib.sha256(shader.read_bytes()).hexdigest(),'shader_expanded':hashlib.sha256(s.encode('utf8')).hexdigest(),'includes':incs}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=P);p.add_argument('out',type=P);p.add_argument('panel',type=P);p.add_argument('testscript',type=P);a=p.parse_args();print(json.dumps(stage(a.source,a.out,a.panel,a.testscript),indent=2))
