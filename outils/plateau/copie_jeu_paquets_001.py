"""Copie jetable du jeu pour rejouer uniquement des tests headless du pilote PCK.

Les gros payloads statiques sont des liens physiques (même volume obligatoire).
Ne jamais lancer l'éditeur/importer, exporter ni écrire dans ces payloads de
cette copie. Les codes, plans, préférences et petits fichiers sont copiés.
"""
from pathlib import Path
import argparse
import json
import os
import shutil
import subprocess
import time
import sys

from index_interieurs_additions import identifiant
from mesurer_stockage_interieurs_001 import fiche


def etat(repo):
    g=lambda *a:subprocess.check_output(["git","-C",str(repo),*a],encoding="utf-8").strip()
    if g("status","--porcelain","--untracked-files=no"):raise ValueError("Source suivie non propre")
    return g("rev-parse","HEAD")


def copie(repo,sortie,cles):
    repo,sortie=repo.resolve(),sortie.resolve()
    if sortie==repo or repo in sortie.parents:raise ValueError("Copie hors dépôt obligatoire")
    if not cles or len(set(cles))!=len(cles):raise ValueError("Clefs uniques nécessaires")
    for cle in cles:identifiant(cle)
    begin=etat(repo); t=time.monotonic()
    src=repo/"jeu"; dst=sortie/"jeu"
    sources={cle:fiche(src/"art/interieurs_001"/(cle+".glb")) for cle in cles}
    dst.mkdir(parents=True,exist_ok=False)
    ncopy=nlink=size=0
    for folder in [src]+[src/d for d in ("art","audio","monde","plateau","interface","rendu",".godot",".godot/imported")]:
        files=folder.iterdir() if folder==src or folder==src/".godot" else folder.rglob("*")
        for f in files:
            if not f.is_file():continue
            rel=f.relative_to(src)
            if rel.parent in (Path("art/interieurs_001"),Path(".godot/imported")) and any(
                f.name.startswith(cle+".glb") or f.name.startswith(cle+"_series.glb") for cle in cles
            ):continue
            out=dst/rel;out.parent.mkdir(parents=True,exist_ok=True)
            if f.stat().st_size>1048576 and (rel.parts[0] in ("art","audio","monde") or rel.parts[:2]==(".godot","imported")):
                os.link(f,out);nlink+=1;size+=f.stat().st_size
            else:shutil.copy2(f,out);ncopy+=1
    fin=etat(repo)
    preuve={"commit_initial":begin,"commit_final":fin,"liens":nlink,"copies":ncopy,"octets_lies":size,
            "secondes":round(time.monotonic()-t,3),"maisons_optionnelles":sources,"compatible":begin==fin}
    (sortie/"snapshot.json").write_text(json.dumps(preuve,ensure_ascii=False,indent=2)+"\n","utf-8")
    if begin!=fin:raise ValueError("Source changée durant copie; ne pas lancer, refaire sur source stable")
    for cle in cles:
        if list((dst/"art/interieurs_001").glob(cle+"*.glb*")) or list((dst/".godot/imported").glob(cle+"*.glb*")):
            raise ValueError(f"Ressource optionnelle non exclue: {cle}")
    return preuve


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--sortie",type=Path,required=True);p.add_argument("cles",nargs="+");a=p.parse_args()
    try:print(json.dumps(copie(a.repo,a.sortie,a.cles),ensure_ascii=False));return 0
    except (OSError,ValueError,subprocess.SubprocessError) as e:print(str(e),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
