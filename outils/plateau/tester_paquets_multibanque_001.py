"""Créer deux GLB synthétiques distincts et éprouver le montage multibanque PCK.

Microprojets test uniquement : triangles de tailles 1 m / 2 m, jamais intégrés
au jeu. La maison à deux banques réelle reste à vérifier avec un vrai trajet.
"""
from pathlib import Path
import argparse
import json
import shutil
import struct
import sys
from mesurer_stockage_interieurs_001 import microprojet, commande, fiche, empreinte


def glb_triangle(path,nom,longueur):
    positions=[(0.,0.,0.),(longueur,0.,0.),(0.,longueur,0.)]
    data=struct.pack("<9f",*(x for point in positions for x in point))
    d={"asset":{"version":"2.0"},"scene":0,"scenes":[{"nodes":[0]}],"nodes":[{"name":nom,"mesh":0}],
       "meshes":[{"name":nom,"primitives":[{"attributes":{"POSITION":0}}]}],"buffers":[{"byteLength":len(data)}],
       "bufferViews":[{"buffer":0,"byteLength":len(data),"target":34962}],"accessors":[{"bufferView":0,
       "componentType":5126,"count":3,"type":"VEC3","min":[0,0,0],"max":[longueur,longueur,0]}]}
    j=json.dumps(d,separators=(",",":")).encode(); j+=b" "*(-len(j)%4)
    brut=struct.pack("<4sII",b"glTF",2,12+8+len(j)+8+len(data))+struct.pack("<I4s",len(j),b"JSON")+j+struct.pack("<I4s",len(data),b"BIN\0")+data
    path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(brut)


def tester(repo,godot,sortie):
    repo,godot,sortie=repo.resolve(),godot.resolve(strict=True),sortie.resolve()
    if sortie==repo or repo in sortie.parents:raise ValueError("Destination de test hors dépôt")
    sortie.mkdir(parents=True,exist_ok=False)
    src=sortie/"source"; host=sortie/"hote"; microprojet(src);microprojet(host)
    preuves=sortie/"preuves"; art=src/"art/interieurs_001"
    glb_triangle(art/"e99999.glb","CoqueTest",1.);glb_triangle(art/"e99999_series.glb","SerieTest",2.)
    commande(godot,src,preuves,"import",["--editor","--import"])
    pack=sortie/"e99999.pck"; scripts=Path(__file__).parent
    commande(godot,src,preuves,"creer",["--script",str(scripts/"creer_paquet_interieur_001.gd"),"--","e99999",str(pack)])
    moteur=next(l.split(" ",1)[1] for l in (preuves/"creer.stdout.log").read_text("utf-8").splitlines() if l.startswith("PCK_MOTEUR "))
    dest=host/"plateau";dest.mkdir()
    for nom in ("paquets_interieurs_001.gd","adresses_interieurs_001.gd"):
        shutil.copyfile(repo/"jeu/plateau"/nom,dest/nom)
    plan=host/"monde/interieurs_001_additions/e99999.json";plan.parent.mkdir(parents=True);plan.write_text('{"mobilier":"e99999_series"}',"utf-8")
    m={"format":"aincrad.paquets_interieurs/1","moteur_hash":moteur,"lieux":{"e99999":{"id":199999,"fichier":pack.name,"plan_sha256":empreinte(plan),**fiche(pack)}}}
    (sortie/"manifest.json").write_text(json.dumps(m),"utf-8")
    args=["--script",str(scripts/"verifier_paquets_multibanque_001.gd"),"--"]
    valide=commande(godot,host,preuves,"valide",[*args,str(sortie/"manifest.json"),"valide"])
    # Témoin négatif : ne jamais modifier un cache/pack déjà monté. Ici il s'agit
    # d'un microprojet synthétique jetable, après arrêt du processus précédent.
    imp=art/"e99999_series.glb.import";imp.rename(imp.with_suffix(".import.ignored"))
    mauvais=sortie/"incomplet";mauvais.mkdir();f=mauvais/"e99999.pck"
    commande(godot,src,preuves,"creer_incomplet",["--script",str(scripts/"creer_paquet_interieur_001.gd"),"--","e99999",str(f)])
    m["lieux"]["e99999"].update(fiche(f));(mauvais/"manifest.json").write_text(json.dumps(m),"utf-8")
    invalide=commande(godot,host,preuves,"incomplet",[*args,str(mauvais/"manifest.json"),"incomplet"])
    print((preuves/"valide.stdout.log").read_text("utf-8"));print((preuves/"incomplet.stdout.log").read_text("utf-8"))
    return valide["code"]==0 and invalide["code"]==0

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True);p.add_argument("--godot",type=Path,required=True);p.add_argument("--sortie",type=Path,required=True);a=p.parse_args()
    try:raise SystemExit(0 if tester(a.repo,a.godot,a.sortie) else 1)
    except (OSError,ValueError) as e:print(str(e),file=sys.stderr);raise SystemExit(2)
