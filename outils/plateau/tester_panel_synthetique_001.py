"""Stress PCK de 1 à 100 ressources synthétiques distinctes à faible poids.

Un triangle par clef de fixture (taille/nom différent), aucune maison jouable.
Un seul import et un seul lot de création PCK dans microprojets isolés.
"""
from pathlib import Path
import argparse
import json
import shutil
import sys
import re
from tester_paquets_multibanque_001 import glb_triangle
from mesurer_stockage_interieurs_001 import microprojet, commande, fiche, empreinte


def preparer(repo,godot,sortie,n):
    if n<1 or n>100:raise ValueError("Stress borné à 100 paquets")
    repo,godot,sortie=repo.resolve(),godot.resolve(strict=True),sortie.resolve()
    if sortie==repo or repo in sortie.parents:raise ValueError("Microprojets hors dépôt")
    sortie.mkdir(parents=True,exist_ok=False)
    source=sortie/"source";host=sortie/"hote";microprojet(source);microprojet(host)
    (host/"plateau").mkdir();(host/"monde/interieurs_001_additions").mkdir(parents=True)
    for nom in ("paquets_interieurs_001.gd","adresses_interieurs_001.gd"):
        shutil.copyfile(repo/"jeu/plateau"/nom,host/"plateau"/nom)
    cles=[f"e{90000+i:05d}" for i in range(1,n+1)]
    meta={}
    for i,cle in enumerate(cles,1):
        glb=source/"art/interieurs_001"/(cle+".glb")
        glb_triangle(glb,"Triangle"+cle,1.+i*.01)
        plan=host/"monde/interieurs_001_additions"/(cle+".json")
        plan.write_text(json.dumps({"id":100000+int(cle[1:]),"nom":"Fixture "+cle}),"utf-8")
        meta[cle]={"id":100000+int(cle[1:]),"plan_sha256":empreinte(plan),"source":fiche(glb)}
    preuves=sortie/"preuves"
    importation=commande(godot,source,preuves,"import_lot",["--editor","--import"])
    packs=sortie/"packs";packs.mkdir()
    script=Path(__file__).with_name("creer_paquet_interieur_001.gd")
    lot=commande(godot,source,preuves,"creer_lot",["--script",str(script),"--","--lot",str(packs),*cles])
    moteurs=set(re.findall(r"(?m)^PCK_MOTEUR ([0-9a-f]{40})\s*$",(preuves/"creer_lot.stdout.log").read_text("utf-8")))
    if len(moteurs)!=1:raise ValueError("Moteur non uniforme")
    manifeste={"format":"aincrad.paquets_interieurs/1","moteur_hash":moteurs.pop(),"lieux":{}}
    for cle in cles:
        f=packs/(cle+".pck")
        manifeste["lieux"][cle]={"id":meta[cle]["id"],"fichier":f.name,"plan_sha256":meta[cle]["plan_sha256"],**fiche(f)}
    if len({v["sha256"] for v in manifeste["lieux"].values()})!=n:raise ValueError("PCK non distincts")
    if len({v["source"]["sha256"] for v in meta.values()})!=n:raise ValueError("GLB non distincts")
    # Témoin de parité du nouveau mode batch avec le mode unitaire historique.
    temoin=sortie/"temoin_unitaire.pck"
    unitaire=commande(godot,source,preuves,"temoin_unitaire",["--script",str(script),"--",cles[0],str(temoin)])
    if empreinte(temoin)!=manifeste["lieux"][cles[0]]["sha256"]:raise ValueError("PCK batch différent du témoin unitaire")
    (packs/"manifest.json").write_text(json.dumps(manifeste,indent=2),"utf-8")
    bilan={"format":"aincrad.panel_pck_synthetique/1","statut":"triangles synthétiques, aucune maison ni visite",
           "n":n,"sources":meta,"octets_packs":sum(x["octets"] for x in manifeste["lieux"].values()),
           "import":importation,"creation_lot":lot,"temoin_unitaire":unitaire,"temoin_identique":True}
    (sortie/"preparation.json").write_text(json.dumps(bilan,indent=2),"utf-8")
    print(n,"packs synthétiques",bilan["octets_packs"],"octets, témoin unitaire identique")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--repo",type=Path,required=True);p.add_argument("--godot",type=Path,required=True);p.add_argument("--sortie",type=Path,required=True);p.add_argument("--n",type=int,default=100);a=p.parse_args()
    try:preparer(a.repo,a.godot,a.sortie,a.n)
    except (OSError,ValueError) as e:print(str(e),file=sys.stderr);raise SystemExit(2)
