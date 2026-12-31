"""Préparer un panel de packs réels exacts dans un seul microprojet d'import.

Le JSON local de spécification fixe chemins, empreintes et révisions. Une clef
peut réutiliser un pack existant ou apporter une/deux banques GLB fraîches.
Aucun gameplay ni publication; hôte de lecture séparé, toutes banques absentes.
"""
from pathlib import Path
import argparse
import json
import shutil
import sys
import re
from index_interieurs_additions import adresse, identifiant
from mesurer_stockage_interieurs_001 import microprojet, commande, fiche, empreinte, copier


def verifier_source(path, attendu):
    p=Path(path).resolve(strict=True)
    if not isinstance(attendu,str) or not re.fullmatch(r"[0-9a-f]{64}",attendu) or empreinte(p)!=attendu:
        raise ValueError(f"Empreinte source différente : {p.name}")
    return p


def preparer(repo,godot,sortie,specification):
    repo,godot,sortie=repo.resolve(),godot.resolve(strict=True),sortie.resolve()
    if sortie==repo or repo in sortie.parents:raise ValueError("Destination de panel hors dépôt")
    spec=json.loads(specification.read_bytes())
    if not isinstance(spec,dict) or not 1<=len(spec)<=20:raise ValueError("Panel réel borné de 1 à 20 maisons")
    # Préflight complet avant de créer les copies ou lancer Godot.
    entrees={}
    for cle,source in spec.items():
        identifiant(cle)
        plan=verifier_source(source["plan"],source["plan_sha256"]);d=json.loads(plan.read_bytes());adresse(cle,d)
        if bool(source.get("pack"))==bool(source.get("glb")):raise ValueError("Fournir soit pack soit GLB pour "+cle)
        if source.get("pack"):
            if not re.fullmatch(r"[0-9a-f]{40}",source.get("moteur_hash","")):raise ValueError("Version de pack inconnue")
            entrees[cle]={"plan":plan,"pack":verifier_source(source["pack"],source["pack_sha256"]),"moteur":source["moteur_hash"]}
        else:
            glb={cle:verifier_source(source["glb"],source["glb_sha256"])}
            if d.get("mobilier"):
                if d["mobilier"]!=cle+"_series":raise ValueError("Nom de banque supplémentaire invalide")
                glb[cle+"_series"]=verifier_source(source["series"],source["series_sha256"])
            elif source.get("series"):raise ValueError("Banque supplémentaire absente du plan")
            entrees[cle]={"plan":plan,"glb":glb}
    sortie.mkdir(parents=True,exist_ok=False)
    src=sortie/"source";host=sortie/"hote";microprojet(src);microprojet(host)
    (host/"plateau").mkdir(); (host/"monde/interieurs_001_additions").mkdir(parents=True);packs=sortie/"packs";packs.mkdir()
    for n in ("paquets_interieurs_001.gd","adresses_interieurs_001.gd"):
        shutil.copyfile(repo/"jeu/plateau"/n,host/"plateau"/n)
    provenance={};nouveaux=[];moteurs=set()
    for cle,d in entrees.items():
        plan=host/"monde/interieurs_001_additions"/(cle+".json");p=copier(d["plan"],plan)
        if p["sha256"]!=spec[cle]["plan_sha256"]:raise ValueError("Plan modifié durant copie")
        provenance[cle]={"plan":p,"revision_source":spec[cle].get("revision","non fournie"),"statut":"montage uniquement"}
        if "pack" in d:
            meta=copier(d["pack"],packs/(cle+".pck"))
            if meta["sha256"]!=spec[cle]["pack_sha256"]:raise ValueError("Pack modifié durant copie")
            moteurs.add(d["moteur"]);provenance[cle]["pack_reutilise"]=True
        else:
            nouveaux.append(cle);provenance[cle]["glb"]={}
            for n,path in d["glb"].items():
                meta=copier(path,src/"art/interieurs_001"/(n+".glb"))
                if meta["sha256"]!=spec[cle]["glb_sha256" if n==cle else "series_sha256"]:raise ValueError("GLB modifié durant copie")
                provenance[cle]["glb"][n]=meta
    bilan={"format":"aincrad.panel_pck_reel/1","statut":"montage uniquement, aucun gameplay","provenance":provenance}
    preuves=sortie/"preuves"
    if nouveaux:
        bilan["import"]=commande(godot,src,preuves,"import_lot",["--editor","--import"])
        bilan["creation"]=commande(godot,src,preuves,"creer_lot",["--script",str(Path(__file__).with_name("creer_paquet_interieur_001.gd")),"--","--lot",str(packs),*nouveaux])
        moteurs.update(re.findall(r"(?m)^PCK_MOTEUR ([0-9a-f]{40})\s*$",(preuves/"creer_lot.stdout.log").read_text("utf-8")))
    if len(moteurs)!=1:raise ValueError("Moteurs incompatibles entre packs")
    manifeste={"format":"aincrad.paquets_interieurs/1","moteur_hash":moteurs.pop(),"lieux":{}}
    for cle,p in provenance.items():
        f=packs/(cle+".pck");manifeste["lieux"][cle]={"id":identifiant(cle),"fichier":f.name,"plan_sha256":p["plan"]["sha256"],**fiche(f)}
    if len({a["sha256"] for a in manifeste["lieux"].values()})!=len(entrees):raise ValueError("Packs non distincts")
    (packs/"manifest.json").write_text(json.dumps(manifeste,indent=2),"utf-8")
    (sortie/"preparation.json").write_text(json.dumps(bilan,ensure_ascii=False,indent=2)+"\n","utf-8")
    print(len(entrees),"packs réels distincts pour lecture uniquement")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("repo","godot","sortie","specification"):p.add_argument("--"+n,type=Path,required=True)
    a=p.parse_args()
    try:preparer(a.repo,a.godot,a.sortie,a.specification)
    except (OSError,ValueError,KeyError,AssertionError) as e:print(str(e),file=sys.stderr);raise SystemExit(2)
