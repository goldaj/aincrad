"""Préparer une copie de visite des seuls points du 001, hors dépôt et sans médias de référence."""

from argparse import ArgumentParser
import csv
import json
from math import atan2, degrees, hypot, isfinite
from pathlib import Path
import re
import shutil

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
REPERES = RACINE / "docs/cartes/001-v2/donnees/reperes.csv"
SIGNATURE = "Aincrad · atelier de visite du 001"


def lire_axes(source, monde=RACINE / "jeu/monde"):
    """Résoudre les prises intérieures depuis le plan livré, sans double saisie des optiques."""
    reperes = json.loads((source / "cotes.json").read_text(encoding="utf-8"))
    index = json.loads((source / "regards.json").read_text(encoding="utf-8"))
    lieux = None
    for groupe in index["groupes"]:
        if "interieur" not in groupe:
            continue
        if lieux is None:
            lieux = json.loads((monde / "interieurs_001.json").read_bytes())["lieux"]
        piece = groupe["interieur"]
        plan = lieux[piece]
        for v in groupe["vues"]:
            nom = v["id"]
            pose = plan["vues"][v["prise"]]
            if nom in reperes or len(pose) != 8 or pose[7] not in (0, 1):
                raise ValueError(f"{nom} · doublon de pose ou optique intérieure à reprendre")
            if bool(pose[7]) != ("sol" in v) or ("sol" in v and not isfinite(v["sol"])):
                raise ValueError(f"{nom} · vérifier la cote de marche sous le cadrage en vol")
            reperes[nom] = pose[:6]
            v.update(
                repere=groupe["repere"],
                interieur=piece,
                passage=plan["id"],
                niveau=0,
                mode="vol" if pose[7] else "marche",
                lanterne=False,
                soir=0,
                champ=pose[6],
            )
            if pose[7]:
                # L'observateur reste à l'aplomb du cadre, debout sur la vraie galerie.
                pied = nom + "_pied"
                if pied in reperes:
                    raise ValueError(f"{nom} · appui en double")
                reperes[pied] = [pose[0], v["sol"] + 1.67, *pose[2:6]]
                v["entree"] = pied
    return reperes, index


def compiler(source=ICI, monde=RACINE / "jeu/monde"):
    reperes, index = lire_axes(source, monde)
    if index.get("etage") != "001" or index.get("format") != "aincrad.regards/1":
        raise ValueError("Format des points de vue du 001 attendu")
    flux, cles, images = [], set(), set()
    for i, quartier in enumerate(index["groupes"]):
        if not quartier.get("vues") or not quartier.get("titre", "").strip():
            raise ValueError(f"Chapitre vide ou sans titre au rang {i + 1}")
        for v in quartier["vues"]:
            nom = v["id"]
            if nom in cles or not re.fullmatch(r"[a-zA-Z0-9_]+", nom):
                raise ValueError(f"Nom de station répété ou invalide {nom}")
            cles.add(nom)
            if not v.get("repere") or not v.get("titre", "").strip():
                raise ValueError(f"Repère ou titre absent pour {nom}")
            if not isfinite(v.get("roulis", 0)) or not 1 <= v.get("horizon", 750) <= 12000:
                raise ValueError(f"Optique incorrecte pour {nom}")
            for ref in (v["source"], v.get("autre_source", v["source"])):
                if not re.fullmatch(r"AJ[0-9]{2}-[0-9]{7}", ref):
                    raise ValueError(f"Revoir la source de {nom}")
                images.add(ref)

            def axe(cle):
                a = reperes[cle]
                if len(a) != 6 or not all(isfinite(q) for q in a) or hypot(a[0] - a[3], a[2] - a[5]) < 0.0001:
                    raise ValueError(f"Revoir le regard {cle}")
                return a

            if (v["mode"] == "vol" and not v.get("entree")) or v["mode"] not in ("marche", "vol"):
                raise ValueError(f"Départ piéton manquant pour {nom}")
            if not (1.0 < v["champ"] < 179.0 and 0 <= v["soir"] <= 1 and abs(v.get("decentrement", 0)) < 2.0):
                raise ValueError(f"Réglage à reprendre pour {nom}")
            if "passage" in v and "interieur" not in quartier and (v["passage"], v["niveau"]) != (42, 20):
                raise ValueError(f"Repère local inconnu pour {nom}")
            if "passage" in v and not isinstance(v.get("lanterne"), bool):
                raise ValueError(f"Lanterne non réglée pour {nom}")
            flux.append(
                dict(v, axe=axe(nom), appui=axe(v.get("entree", nom)), groupe=i, quartier=quartier["titre"])
            )
    if not flux:
        raise ValueError("Aucune vue")
    print(f"{len(flux)} stations · {len(images)} plans distincts · {len(index['groupes'])} chapitres")
    return json.dumps(flux, ensure_ascii=False, indent=2) + "\n"


def points_carte(donnees):
    """Regrouper les vues par identifiant V2, sans recopier la carte dans le jeu."""
    fiches = {}
    retenus = {}
    with REPERES.open(encoding="utf-8-sig", newline="") as entree:
        for ligne in csv.DictReader(entree):
            fiches[ligne["id"]] = ligne["nom"]
    for numero, v in enumerate(json.loads(donnees), 1):
        repere = v["repere"]
        if repere not in fiches:
            raise ValueError(f"{v['id']} : repère inconnu {repere}")
        images = [v["source"]]
        if "autre_source" in v:
            images.append(v["autre_source"])
        position = v["appui"]
        if "passage" in v:
            # Dans le niveau 20 comme dans les pièces, la visée reste locale.
            # Le repère en surface reste celui de l’accès V2.
            acces = {
                "type": "passage",
                "seuil": v["passage"],
                "repere_surface": repere if "interieur" in v else "seuil-tour",
                "niveau_interieur": v["niveau"],
                "oeil_salle_m": position[:3],
            }
            if "interieur" in v:
                acces["lieu"] = v["interieur"]
        else:
            acces = {
                "type": "surface",
                "x_est_m": round(position[0] - 2834, 4),
                "y_sud_m": round(position[2] + 218, 4),
                "oeil_jeu_m": position[:3],
            }
        axe = v["axe"]
        cap = degrees(atan2(axe[3] - axe[0], axe[2] - axe[5])) % 360
        arrivee = v.get("entree", v["id"])
        fiche = retenus.setdefault(repere, dict(id=repere, nom=fiches[repere], vues=[]))
        fiche["vues"].append(
            dict(
                numero=numero,
                station=v["id"],
                titre=v["titre"],
                sources=images,
                mode=v["mode"],
                approche=arrivee,
                acces=acces,
                azimut_vue_deg=round(cap, 3) % 360,
                champ_vertical_deg=v["champ"],
                visee=dict(
                    repere="salle" if "passage" in v else "jeu",
                    oeil_m=axe[:3],
                    cible_m=axe[3:],
                    decentrement=v.get("decentrement", 0.0),
                    roulis_deg=v.get("roulis", 0.0),
                    **{k: v[k] for k in ("horizon", "lanterne") if k in v},
                ),
                soir=v["soir"],
            )
        )
    return {
        "format": "aincrad.vues-carte/1",
        "etage": "001",
        "position": "Projet V2, en mètres. Utiliser l’accès à pied, jamais le survol comme point de dépose.",
        "aspect": "Plans fournis de l’animé de 2012, décor en trois dimensions interprété.",
        "axes": "Azimut de la vue depuis le nord, vers l’est. Dans la salle, coordonnées et azimut locaux.",
        "visee": "X, Y vertical, Z en mètres. Champ vertical en 16/9. Décentrement en fraction de la visée.",
        "reperes": list(retenus.values()),
    }


def ecrire_points(dest, donnees):
    dest = dest.resolve()
    if dest == RACINE or RACINE in dest.parents:
        raise ValueError("Écrire la fiche de raccord en dehors du dépôt")
    document = points_carte(donnees)
    with dest.open("x", encoding="utf-8", newline="\n") as sortie:
        json.dump(document, sortie, ensure_ascii=False, indent=2, allow_nan=False)
        sortie.write("\n")
    print(f"{len(document['reperes'])} repères de la V2 · {dest}")


def serie(donnees, passage=None, niveau=None, *, soir=0, horizon=750, circuit=()):
    """Les deux viseurs utilisent le même ordre de pose, dans le repère du lieu."""
    poses = {}
    for vue in json.loads(donnees):
        if (vue.get("passage"), vue.get("niveau")) != (passage, niveau):
            continue
        if (vue["soir"], vue.get("horizon", 750)) != (soir, horizon) or (circuit and vue["id"] not in circuit):
            continue
        if "interieur" in vue:
            # controle_interieurs_001.gd lit le drapeau de hauteur juste après le champ.
            poses[vue["id"]] = [*vue["axe"], vue["champ"], int(vue["mode"] == "vol")]
            continue
        pose = [*vue["axe"], vue["champ"], vue.get("decentrement", 0), vue.get("roulis", 0)]
        if passage is not None:
            pose.append(int(vue["lanterne"]))
        poses[vue["id"]] = pose
    manquants = set(circuit).difference(poses)
    if manquants or not poses:
        raise ValueError(f"Vérifier le lieu, l'heure et la portée de la série. Absents {sorted(manquants)}")
    return poses


def preparer(dest, donnees):
    """Le projet d'origine ne reçoit ni autoload, ni réglage, ni commande supplémentaire."""
    dest = dest.resolve()
    if dest == RACINE or RACINE in dest.parents or dest in RACINE.parents:
        raise ValueError("Choisir un nouveau répertoire à l'extérieur du dépôt")
    dest.mkdir(parents=True, exist_ok=False)
    jeu = dest / "jeu"
    shutil.copytree(
        RACINE / "jeu",
        jeu,
        ignore=shutil.ignore_patterns(
            ".godot", ".git", "export", "*.exe", "*.pck", "*.tmp", "*.blend1", "*.log", "*.bak"
        ),
    )
    for nom in ("visiter.gd", "objectif.gd"):
        shutil.copyfile(ICI / nom, jeu / nom)
    (jeu / "monde/regards.json").write_text(donnees, encoding="utf-8")
    config = jeu / "project.godot"
    texte = config.read_text(encoding="utf-8")
    if "[autoload]" in texte:
        raise ValueError("Vérifier le raccord des autoload")
    config.write_text(texte.rstrip() + '\n\n[autoload]\nRegards="*res://visiter.gd"\n', encoding="utf-8")
    (dest / "atelier.txt").write_text(SIGNATURE + "\n", encoding="utf-8")
    print("Ouvrir cette copie avec -- --jouer --regards", jeu)


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument(
        "destination",
        type=Path,
        nargs="?",
        help="Dossier neuf en dehors du dépôt. Sans ce paramètre, contrôler seulement les axes.",
    )
    p.add_argument("--points", type=Path, help="Fiche JSON de raccord aux repères V2, dans un nouveau fichier")
    p.add_argument("--stations", type=Path, help="Fichier neuf pour controle_regards.gd, sans copie du jeu")
    p.add_argument("--serie", type=Path, help="Fichier neuf de poses pour le viseur, sans copie du projet")
    p.add_argument(
        "--passage",
        nargs=2,
        type=int,
        metavar=("ENTREE", "NIVEAU"),
        help="Limiter la série au passage et au niveau intérieur indiqués",
    )
    p.add_argument("--soir", type=float, default=0, help="Heure du viseur de 0 à 1, jour par défaut")
    p.add_argument("--visibilite", type=int, default=750, help="Horizon du viseur, en mètres")
    p.add_argument("--circuit", help="Limiter la série aux identifiants séparés par des virgules")
    args = p.parse_args()
    if not args.serie and (args.passage or args.circuit or args.soir or args.visibilite != 750):
        p.error("Préciser le fichier de sortie avec --serie")
    donnees = compiler()
    if args.points:
        ecrire_points(args.points, donnees)
    else:
        points_carte(donnees)
    if args.stations:
        stations = args.stations.resolve()
        if stations == RACINE or RACINE in stations.parents:
            raise ValueError("Écrire les stations en dehors du dépôt")
        with stations.open("x", encoding="utf-8", newline="\n") as sortie:
            sortie.write(donnees)
    if args.serie:
        dest = args.serie.resolve()
        if dest == RACINE or RACINE in dest.parents:
            raise ValueError("Écrire la série en dehors du dépôt")
        poses = serie(
            donnees,
            *(args.passage or ()),
            soir=args.soir,
            horizon=args.visibilite,
            circuit=args.circuit.split(",") if args.circuit else (),
        )
        if not args.passage:
            print(f"Pour viser.gd utiliser --soir={args.soir} --visibilite={args.visibilite}")
        with dest.open("x", encoding="utf-8", newline="\n") as sortie:
            json.dump(poses, sortie, ensure_ascii=False, indent=2, allow_nan=False)
            sortie.write("\n")
        print(f"{len(poses)} poses · {dest}")
    if args.destination:
        preparer(args.destination, donnees)


if __name__ == "__main__":
    main()
