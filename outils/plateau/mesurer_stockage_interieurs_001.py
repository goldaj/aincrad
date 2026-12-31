"""Mesure isolée stockage / import / PCK pour un prototype d'intérieur 001.

Crée un microprojet témoin et un microprojet par clef hors du dépôt, ne modifie
ni le jeu ni les assets. Les durées incluent démarrage/arrêt Godot et import;
le delta PCK mesure le coût marginal de l'asset dans ce microprojet, pas dans
le jeu complet. Aucun rendu ni usage de l'éditeur graphique.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import time
import re
import os
import sys

from index_interieurs_additions import identifiant

ASSETS=Path("art/interieurs_001")
PROJET='''config_version=5
[application]
config/name="Aincrad QA stockage"
run/main_scene="res://temoin.tscn"
[rendering]
renderer/rendering_method="mobile"
'''
SCENE='''[gd_scene format=3]
[node name="Temoin" type="Node3D"]
'''
PRESET='''[preset.0]
name="Windows"
platform="Windows Desktop"
runnable=true
dedicated_server=false
custom_features=""
export_filter="all_resources"
include_filter=""
exclude_filter=""
export_path=""
script_export_mode=2
encrypt_pck=false
encrypt_directory=false
[preset.0.options]
binary_format/embed_pck=false
binary_format/architecture="x86_64"
'''
SONDE='''extends SceneTree
func _initialize() -> void:
	var a:=OS.get_cmdline_user_args()
	if a.size()!=2:
		quit(2)
		return
	var avant:=ResourceLoader.exists(a[1])
	if avant or not ProjectSettings.load_resource_pack(a[0],false):
		printerr("pack non monté ou ressource déjà présente")
		quit(2)
		return
	var res:=load(a[1]) as PackedScene
	if res==null:
		printerr("scène absente après montage")
		quit(2)
		return
	var obj:=res.instantiate()
	var n:=obj.get_child_count()
	obj.free()
	print("PACK_MONTE avant=",avant," scene=",res!=null," enfants=",n)
	quit(0 if n>0 else 2)
'''


def empreinte(f):
    with f.open("rb") as flux:
        return hashlib.file_digest(flux,"sha256").hexdigest()


def fiche(f):
    return {"octets":f.stat().st_size,"sha256":empreinte(f)}


def microprojet(rep):
    rep.mkdir(parents=True,exist_ok=False)
    (rep/"project.godot").write_text(PROJET,"utf-8",newline="\n")
    (rep/"temoin.tscn").write_text(SCENE,"utf-8",newline="\n")
    (rep/"export_presets.cfg").write_text(PRESET,"utf-8",newline="\n")


def commande(godot,rep,preuves,nom,options):
    preuves.mkdir(parents=True,exist_ok=True)
    argv=[str(godot),"--headless","--audio-driver","Dummy","--xr-mode","off","--path",str(rep),*options]
    # Isolation locale : aucun réglage ni cache utilisateur du vrai jeu.
    env=os.environ.copy()
    for key in ("APPDATA","LOCALAPPDATA","TEMP","TMP","XDG_DATA_HOME","XDG_CACHE_HOME"):
        d=preuves/key;d.mkdir(exist_ok=True);env[key]=str(d)
    start=time.monotonic()
    p=subprocess.run(argv,env=env,capture_output=True,timeout=600,check=False)
    elapsed=time.monotonic()-start
    stdout=preuves/(nom+".stdout.log");stderr=preuves/(nom+".stderr.log")
    stdout.write_bytes(p.stdout);stderr.write_bytes(p.stderr)
    result={"commande":argv,"secondes":round(elapsed,3),"code":p.returncode,
            "stdout":fiche(stdout),"stderr":fiche(stderr)}
    (preuves/(nom+".json")).write_text(json.dumps(result,indent=2)+"\n","utf-8")
    if p.returncode!=0 or re.search(rb"(?im)^\s*(?:SCRIPT ERROR|SHADER ERROR|ERROR|Parse Error)\b",p.stdout+p.stderr):
        raise ValueError(f"{nom} refusé; lire {stdout} et {stderr}")
    return result


def copier(source, cible):
    original=fiche(source)
    cible.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,cible)
    if fiche(cible)!=original or fiche(source)!=original:
        raise ValueError(f"Source a changé pendant la copie: {source}")
    return original


def mesurer(repo,godot,sortie,cles):
    repo,godot,sortie=repo.resolve(),godot.resolve(strict=True),sortie.resolve()
    if sortie==repo or repo in sortie.parents:
        raise ValueError("Destination de mesure hors dépôt obligatoire")
    if not cles or len(set(cles))!=len(cles):
        raise ValueError("Clefs uniques nécessaires")
    for cle in cles:identifiant(cle)
    sortie.mkdir(parents=True,exist_ok=False)
    version=subprocess.check_output([str(godot),"--version"],encoding="utf-8",timeout=30).strip()
    commit=subprocess.check_output(["git","-C",str(repo),"rev-parse","HEAD"],encoding="utf-8").strip()
    raport={"format":"aincrad.mesure_stockage/1","godot_version":version,"godot_sha256":empreinte(godot),
           "commit_source":commit,"limite":"Microprojets isolés; coûts portables marginaux, pas cadence ni RAM du jeu.","prototypes":{}}
    base=sortie/"temoin"; microprojet(base)
    preuves=sortie/"preuves_temoin"
    raport["temoin_import"]=commande(godot,base,preuves,"import_froid",["--editor","--import"])
    pck=sortie/"temoin.pck"
    raport["temoin_export"]=commande(godot,base,preuves,"export_pck",["--export-pack","Windows",str(pck)])
    raport["temoin_pck"]=fiche(pck)
    sonde=sortie/"sonde_pack.gd";sonde.write_text(SONDE,"utf-8",newline="\n")
    for cle in cles:
        rep=sortie/cle;microprojet(rep);preuves=sortie/("preuves_"+cle)
        fichiers=[ASSETS/(cle+".glb")]
        if (repo/"jeu"/ASSETS/(cle+"_series.glb")).is_file():fichiers.append(ASSETS/(cle+"_series.glb"))
        sources={}
        for f in fichiers:
            sources[f.as_posix()]=copier(repo/"jeu"/f,rep/f)
            cfg=f.with_suffix(".glb.import")
            if (repo/"jeu"/cfg).is_file(): sources[cfg.as_posix()]=copier(repo/"jeu"/cfg,rep/cfg)
        froid=commande(godot,rep,preuves,"import_froid",["--editor","--import"])
        imports=rep/".godot"/"imported"
        cache={f.relative_to(rep).as_posix():fiche(f) for f in sorted(imports.glob("*")) if f.is_file()}
        chaud=commande(godot,rep,preuves,"import_chaud",["--editor","--import"])
        chaud_cache={f.relative_to(rep).as_posix():fiche(f) for f in sorted(imports.glob("*")) if f.is_file()}
        if not cache or cache!=chaud_cache:
            raise ValueError(f"Le cache de {cle} n'est pas stable entre les imports")
        pack=sortie/(cle+".pck")
        export=commande(godot,rep,preuves,"export_pck",["--export-pack","Windows",str(pack)])
        montage=[]
        for i,f in enumerate(fichiers):
            montage.append(commande(godot,base,preuves,"montage_pack_"+str(i),["--script",str(sonde),"--",str(pack),"res://"+f.as_posix()]))
        pck_fiche=fiche(pack)
        raport["prototypes"][cle]={"sources":sources,"glb_octets":sum(sources[f.as_posix()]["octets"] for f in fichiers),
          "cache_importe":cache,"cache_octets":sum(x["octets"] for x in cache.values()),"import_froid":froid,"import_chaud":chaud,
          "export":export,"pack":pck_fiche,"delta_pck_octets":pck_fiche["octets"]-raport["temoin_pck"]["octets"],"montage":montage}
        (sortie/"rapport.json").write_text(json.dumps(raport,ensure_ascii=False,indent=2)+"\n","utf-8")
    return raport


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True);p.add_argument("--godot",type=Path,required=True)
    p.add_argument("--sortie",type=Path,required=True);p.add_argument("cles",nargs="+")
    a=p.parse_args()
    try:
        r=mesurer(a.repo,a.godot,a.sortie,a.cles)
        for k,d in r["prototypes"].items():print(k,d["glb_octets"],d["cache_octets"],d["delta_pck_octets"],d["import_froid"]["secondes"],d["import_chaud"]["secondes"],"montage",len(d["montage"]))
        return 0
    except (OSError,ValueError,subprocess.SubprocessError) as e:
        print(str(e),file=sys.stderr);return 2


if __name__=="__main__":raise SystemExit(main())
