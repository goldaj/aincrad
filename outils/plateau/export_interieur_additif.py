"""Fabrication d'un fragment d'intérieur indépendant du plateau 001.

Depuis une copie Aincrad propre, préparer un répertoire de sortie neuf.
Racine de sortie juste après -- (convention ensembles_blender), puis recette .py :
    blender --background --factory-startup --threads 1 --python-exit-code 1 \
      --python outils/plateau/export_interieur_additif.py -- SORTIE \
      --recette outils/plateau/interieur_e00002.py
Le code de la recette est exécuté comme le code local de l'atelier ; ne passer
que des recettes de confiance. Aucun registre commun n'est écrit. L'assemblage
du jeu et le juge d'accès restent extérieurs à cet outil.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import re
import sys


def charger_recette(path: Path):
    """Importer un module local de recette sans provoquer son __main__."""
    path = path.resolve(strict=True)
    if not path.is_file() or path.suffix != ".py":
        raise ValueError("Recette Python attendue")
    spec = importlib.util.spec_from_file_location("recette_additive", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"Module de recette non chargeable : {path.name}")
    mod = importlib.util.module_from_spec(spec)
    # Les dataclasses de certaines recettes ont besoin de retrouver leur module.
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def identite(mod):
    """CLE et SCENE sont des identifiants, jamais des chemins arbitraires."""
    cle, scene = getattr(mod, "CLE", None), getattr(mod, "SCENE", None)
    if not isinstance(cle, str) or not re.fullmatch(r"e[0-9]{5}|[rl][0-9]{4}", cle):
        raise ValueError("CLE attendue : e00001, r0001 ou l0001")
    if cle.startswith("e") and int(cle[1:]) == 0:
        raise ValueError("Clé d'emprise E nulle")
    if not isinstance(scene, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{2,63}", scene):
        raise ValueError("SCENE attendue : nom ASCII de la source .blend")
    if not scene.casefold().endswith(cle):
        raise ValueError("SCENE doit se terminer par la CLE, pour isoler la source Blender")
    return cle, scene


def construire(modele, cle):
    """Nouveau contrat construire(cle) ou construire(), anciennes recettes compatibles."""
    noms = ("construire", "construit", "constructeur")
    fonctions = [(n, getattr(modele, n)) for n in noms if callable(getattr(modele, n, None))]
    if len(fonctions) != 1:
        raise ValueError("Une unique fabrique construire, construit ou constructeur est attendue")
    nom, fonction = fonctions[0]
    params = list(inspect.signature(fonction).parameters.values())
    if not params:
        return fonction()
    if len(params) == 1 and params[0].kind in (
        inspect.Parameter.POSITIONAL_ONLY,
        inspect.Parameter.POSITIONAL_OR_KEYWORD,
    ):
        return fonction(cle)
    raise ValueError(f"{nom} : la fabrique reçoit zéro ou un identifiant de maison")


def bornes(plan):
    """Cadrage de travail de la source, dérivé des sols, sans changement du plan."""
    pieces = plan["pieces"]
    xmin = min(x-w/2 for x, z, w, p, y in pieces)
    xmax = max(x+w/2 for x, z, w, p, y in pieces)
    zmin = min(z-p/2 for x, z, w, p, y in pieces)
    zmax = max(z+p/2 for x, z, w, p, y in pieces)
    ymin = min(y for x, z, w, p, y in pieces)
    ymax = max(y for x, z, w, p, y in pieces)
    if xmax <= xmin or zmax <= zmin:
        raise ValueError("Bornes de plan invalides")
    return ((xmin+xmax)/2, -(zmin+zmax)/2, (ymin+ymax)/2+1.5), max(xmax-xmin,zmax-zmin)*1.13


def banques_objets(cle, objets, plan):
    """Conserver les séries dans une deuxième banque seulement si la recette le demande."""
    if "mobilier" not in plan:
        return {cle: objets}
    nom = plan["mobilier"]
    series = set(plan.get("series", {}))
    if nom != cle + "_series" or not series:
        raise ValueError("Nom ou contenu de la banque de mobilier invalide")
    lots={cle: [o for o in objets if o.name not in series],
          nom: [o for o in objets if o.name in series]}
    if {o.name for o in lots[nom]} != series or not lots[cle]:
        raise ValueError("Séries ou architecture manquantes")
    return lots


def noms_banques(cle, plan):
    return [cle, plan["mobilier"]] if "mobilier" in plan else [cle]


def empreinte(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return {"octets": Path(path).stat().st_size, "sha256": h.hexdigest()}


def bilan(sortie, cle, scene, plan):
    paths = ["jeu/art/interieurs_001/"+n+".glb" for n in noms_banques(cle, plan)]
    paths += [f"sources/plateau/{scene}.blend", f"jeu/monde/interieurs_001_additions/{cle}.json"]
    return {"cle":cle, "scene":scene, "fichiers":{p:empreinte(sortie/p) for p in paths},
            "niveaux":len({p[4] for p in plan["pieces"]}),
            "pieces":len(plan["pieces"]), "stations":len(plan["stations"]),
            "vues":len(plan["vues"]), "series":len(plan.get("series",{})),
            "poses":sum(len(v) for v in plan.get("series",{}).values())}


def lancer(sortie, recette, reexport=False):
    """Exécuter le pipeline de l'atelier et écrire uniquement les artefacts propres à la CLE."""
    # Importer depuis l'atelier local, jamais depuis un service externe.
    import bpy
    from ensembles_blender import preparer, livrer, SCENES, exporter
    from interieurs_001_blender import exemplaires
    from index_interieurs_additions import adresse
    from surfaces import verifier_surfaces
    from tremies import verifier as degagement, verifier_passages

    sortie=Path(sortie).resolve()
    sortie.mkdir(parents=True,exist_ok=True)
    mod=charger_recette(Path(recette))
    cle,scene=identite(mod)
    plan_path=sortie/"jeu"/"monde"/"interieurs_001_additions"/(cle+".json")
    source=sortie/"sources"/"plateau"/(scene+".blend")
    art=sortie/"jeu"/"art"/"interieurs_001"
    ancien_scene=SCENES.get(scene)
    if ancien_scene is not None:
        raise ValueError("SCENE entre en conflit avec le registre de l'atelier")
    SCENES[scene]="interieurs_001"
    try:
        if reexport:
            avant=plan_path.read_bytes()
            p=json.loads(avant.decode("utf-8"))
            adresse(cle,p)
            bpy.ops.wm.open_mainfile(filepath=str(source.resolve(strict=True)),load_ui=False,use_scripts=False)
            # Un fichier source qui ne porte pas la clé prévue ne doit pas exporter un autre décor.
            from ensembles_blender import REGISTRE
            nom,banques,_=json.loads(bpy.context.scene[REGISTRE])
            if nom!=scene or set(banques)!=set(noms_banques(cle,p)):
                raise ValueError("La source .blend ne concorde pas avec le plan ou le nom attendu")
            exporter(sortie)
            for n in noms_banques(cle,p):verifier_surfaces(art/(n+".glb"))
            if plan_path.read_bytes()!=avant:
                raise RuntimeError("Le réexport de maillage a modifié le plan")
            return bilan(sortie,cle,scene,p)

        mats=preparer()
        d=construire(mod,cle)
        p=d.plan
        adresse(cle,p)
        # Chaque recette peut ajouter ses propres invariants métriques.
        validateur=getattr(mod,"verifier",None)
        if callable(validateur):
            validateur(d)
        else:
            d.verifier()
        for nom,lot in d.lots.items():
            if not lot.faces or len(lot.uv2)!=len(lot.sommets):
                raise ValueError(f"Lot vide ou incomplet {nom}")
        objets=[o.finir(mats) for o in d.lots.values()]
        if "abords" in p:
            from contact_logis import preparer as calculer_contact
            calculer_contact(p)
        exemplaires(objets,p)
        nb_portes=verifier_passages(d.passages) if d.passages else 0
        nb_volees=degagement(p["volees"]) if p["volees"] else 0
        banques=banques_objets(cle,objets,p)
        centre,distance=bornes(p)
        livrer(scene,"interieurs_001",banques,centre,distance,masques=("Appuis",))
        for n in banques:verifier_surfaces(art/(n+".glb"))
        plan_path.parent.mkdir(parents=True,exist_ok=True)
        plan_path.write_text(json.dumps(p,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
        result=bilan(sortie,cle,scene,p)
        result["sondes_volees"]=nb_volees
        result["sondes_portes_interieures"]=nb_portes
        result["lots"]=len(objets)
        result["faces"]=sum(len(l.faces) for l in d.lots.values())
        return result
    finally:
        if ancien_scene is None:SCENES.pop(scene,None)
        else:SCENES[scene]=ancien_scene


def main():
    args=sys.argv[sys.argv.index("--")+1:]
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sortie",type=Path)
    parser.add_argument("--recette",required=True,type=Path)
    parser.add_argument("--reexport",action="store_true",help="Rejouer les maillages de la source déjà créée, sans changer le plan.")
    a=parser.parse_args(args)
    # livrer() lit la destination historique dans le premier argument après --.
    # Exiger cet ordre pour éviter qu'une option soit confondue avec un dossier.
    if not args or args[0].startswith("--"):
        parser.error("Répertoire de sortie juste après --, conformément à ensembles_blender.py")
    result=lancer(a.sortie,a.recette,a.reexport)
    print("BILAN_INTERIEUR_ADDITIF",json.dumps(result,ensure_ascii=False,sort_keys=True),flush=True)


if __name__=="__main__":
    main()
