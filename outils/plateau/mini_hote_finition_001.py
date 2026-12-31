"""Tiny headless Godot parser/resource witness for optional finish shader. No GPU quality verdict."""
from pathlib import Path
import argparse,json,hashlib,os,re,subprocess
TEST='''extends SceneTree
const F = preload("res://plateau/finitions_locales_001.gd")
func _initialize():
 var old = load("res://plateau/interieurs_001.gdshader")
 var detail = load("res://plateau/interieurs_001_detail.gdshader")
 if old == null or detail == null:
  push_error("shader resources missing")
  quit(2)
  return
 var f={"couche":43,"echelle_uv":[2.,3.],"albedo":.14,"rugosite":.08,"relief":.004,"variation":.37}
 var d={"id":100001,"series":{"Table":[]},"finitions_locales":{"Table":f}}
 if not F.valide(d,{"Table":null}) or F.valide(d,{"Other":null}) or not F.valide({},{}):
  push_error("finish contract invalid")
  quit(2)
  return
 var m=MeshInstance3D.new()
 m.mesh=BoxMesh.new()
 var mat=ShaderMaterial.new()
 mat.shader=detail
 m.material_override=mat
 F.appliquer(m,d,"Table",0)
 root.add_child(m)
 print("HOST_OK old=",old.resource_path," detail=",detail.resource_path," uniforms=",detail.get_shader_uniform_list().size())
 quit(0)
'''
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(repo,godot,out):
    repo=repo.resolve(strict=True);out=out.resolve();godot=godot.resolve(strict=True)
    if repo==out or repo in out.parents:raise ValueError('host must be outside repository')
    out.mkdir(parents=True,exist_ok=False);host=out/'mini-host';host.mkdir();seen={}
    def copy(n):
        if n in seen:return
        src=(repo/'jeu'/n).resolve(strict=True)
        if not src.is_relative_to(repo/'jeu'):raise ValueError('include outside game')
        data=src.read_bytes();dst=host/n;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data);seen[n]=sha(src)
        for inc in re.findall(rb'#include "res://([^"]+)"',data):copy(inc.decode())
    for n in ('plateau/interieurs_001.gdshader','plateau/interieurs_001_detail.gdshader','plateau/finitions_locales_001.gd'):copy(n)
    (host/'project.godot').write_text('[application]\nconfig/name="Isolated finish shader syntax witness"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n',encoding='utf-8');(host/'test_finish.gd').write_text(TEST,encoding='utf-8')
    env=dict(os.environ,APPDATA=str(out/'appdata'),LOCALAPPDATA=str(out/'localappdata'),TEMP=str(out/'temp'),TMP=str(out/'temp'));(out/'temp').mkdir()
    proofs=[]
    for label,extra in [('parser',['--check-only','--script','res://plateau/finitions_locales_001.gd']),('shader_resource',['--script','res://test_finish.gd'])]:
        cmd=[str(godot),'--headless','--audio-driver','Dummy','--xr-mode','off','--path',str(host),*extra];p=subprocess.run(cmd,capture_output=True,timeout=60,env=env);stdout=out/(label+'.stdout.log');stderr=out/(label+'.stderr.log');stdout.write_bytes(p.stdout);stderr.write_bytes(p.stderr)
        if p.returncode!=0 or re.search(rb'SHADER ERROR|ERROR:|Parse Error',p.stdout+p.stderr) or (label=='shader_resource' and not re.search(rb'HOST_OK.*uniforms=[1-9]\d*',p.stdout)):raise ValueError('headless syntax/resource witness failed - inspect logs: '+label)
        proofs.append({'phase':label,'code':p.returncode,'commande':cmd,'stdout_sha256':sha(stdout),'stderr_sha256':sha(stderr)})
    report={'format':'finition-mini-host/1','sources':seen,'godot_console_sha256':sha(godot),'preuves':proofs,'limite':'Headless dummy renderer syntax/resource witness only. No actual Forward+ or image, no quality or merge approval.'};(out/'rapport.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');return report
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--godot-console',type=Path,required=True);p.add_argument('--sortie',type=Path,required=True);a=p.parse_args();print(json.dumps(run(a.repo,a.godot_console,a.sortie),indent=2))
