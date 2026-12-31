"""Fabriquer des sidecars locaux PCK minimaux pour le prototype 001 (pas publication)."""
from pathlib import Path
import argparse
import json
import re
import subprocess
import sys

from index_interieurs_additions import adresse, identifiant
from file_qa_interieurs_001 import cache_importe
from mesurer_stockage_interieurs_001 import commande, fiche, empreinte


def fabriquer(repo,godot,sortie,cles):
    repo,godot,sortie=repo.resolve(),godot.resolve(strict=True),sortie.resolve()
    if sortie==repo or repo in sortie.parents:
        raise ValueError("Destination de pack hors dépôt")
    if not cles or len(set(cles))!=len(cles):raise ValueError("Clefs uniques nécessaires")
    plans={}
    for cle in cles:
        identifiant(cle)
        plan=repo/"jeu/monde/interieurs_001_additions"/(cle+".json")
        data=json.loads(plan.read_bytes());adresse(cle,data)
        banques=[Path("jeu/art/interieurs_001")/(cle+".glb")]
        if data.get("mobilier"):banques.append(Path("jeu/art/interieurs_001")/(cle+"_series.glb"))
        for banque in banques:cache_importe(repo,banque)
        plans[cle]=(plan,banques)
    sortie.mkdir(parents=True,exist_ok=False)
    manifeste={"format":"aincrad.paquets_interieurs/1","moteur_hash":None,"lieux":{}}
    bilan={}
    script=Path(__file__).with_suffix(".gd")
    for cle,(plan,banques) in plans.items():
        plan_sha=empreinte(plan)
        sources={b.as_posix():empreinte(repo/b) for b in banques}
        pck=sortie/(cle+".pck")
        preuves=sortie/("preuves_"+cle)
        bilan[cle]=commande(godot,repo/"jeu",preuves,"creer",["--script",str(script),"--",cle,str(pck)])
        log=(preuves/"creer.stdout.log").read_text("utf-8")
        m=re.findall(r"(?m)^PCK_MOTEUR ([0-9a-f]{40})\s*$",log)
        if len(m)!=1 or not pck.is_file():raise ValueError(f"Paquet incomplet: {cle}")
        if manifeste["moteur_hash"] not in (None,m[0]):raise ValueError("Version moteur changée")
        if empreinte(plan)!=plan_sha or any(empreinte(repo/b)!=sources[b.as_posix()] for b in banques):
            raise ValueError("Plan/GLB changé durant la préparation")
        for banque in banques:cache_importe(repo,banque)
        manifeste["moteur_hash"]=m[0]
        manifeste["lieux"][cle]={"id":identifiant(cle),"fichier":pck.name,"plan_sha256":plan_sha,**fiche(pck)}
        bilan[cle]["sources_sha256"]=sources
    (sortie/"manifest.json").write_text(json.dumps(manifeste,ensure_ascii=False,indent=2)+"\n","utf-8",newline="\n")
    (sortie/"bilan.json").write_text(json.dumps(bilan,ensure_ascii=False,indent=2)+"\n","utf-8",newline="\n")
    return manifeste


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True);p.add_argument("--godot",type=Path,required=True)
    p.add_argument("--sortie",type=Path,required=True);p.add_argument("cles",nargs="+")
    a=p.parse_args()
    try:
        print(json.dumps(fabriquer(a.repo,a.godot,a.sortie,a.cles),ensure_ascii=False));return 0
    except (OSError,ValueError,subprocess.SubprocessError) as e:
        print(str(e),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
