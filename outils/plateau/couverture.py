"""Rapprocher le registre des chemins du plateau des bilans Godot de la même version."""

import argparse
import json
import math
from pathlib import Path
import sys


REGISTRE = Path(__file__).resolve().parents[2] / "jeu/monde/chemins.json"
ESSAIS = ("traversee", "releve", "survol")


def lire(p):
    return json.loads(p.read_text(encoding="utf-8-sig"))


def verifier_lot(bilan, routes, longueurs, vus):
    m = bilan["mesures"]
    if bilan["echecs"]:
        raise ValueError(f"{len(bilan['echecs'])} échecs signalés dans un bilan")
    if not all(m.get(cle) is True for cle in ("ouverture_plateau", "restitution_sol", "restitution_relief")):
        raise ValueError("ouverture ou restitution du plateau non vérifiée")
    for nom, points in routes.items():
        def controle(condition, detail):
            if not condition:
                raise ValueError(f"{nom} · {detail}")

        def meme_longueur(mesure):
            # Calcul par tronçons en simple précision dans Godot, en double ici.
            return math.isclose(mesure, longueurs[nom], abs_tol=.02, rel_tol=2e-6)

        def proche(position, point):
            return math.dist((position[0], position[2]), point[:2]) < .66

        if "boucle_" + nom in m:
            controle(m["depart_" + nom] and m["boucle_" + nom], "départ ou retour")
            for sens, a, b in (("_aller", 0, -1), ("_retour", -1, 0)):
                cle = nom + sens
                t = m["marche_" + cle]
                controle(m["passage_" + cle] and t["termine"], "trajet interrompu")
                controle(t["point"] == t["points"] == len(points), "nombre de points")
                controle(meme_longueur(t["plan_m"]), "longueur du trajet")
                controle(proche(t["depuis"], points[a]) and proche(t["fin"], points[b]), "extrémités")
                controle(t["chocs"] == t["hors_sol"] == t["secteurs_absents"] == 0, "contact")
            vus["traversee"].add(nom)

        if "sondes_" + nom in m:
            t = m["sondes_" + nom]
            controle(m["axe_" + nom] and not t["cas"] and t["sondes"] >= 2, "sondage")
            controle(t["trous"] == t["hors_sol"] == t["obstacles"] == t["inaccessibles"] == 0, "accès")
            controle(meme_longueur(t["axe_m"]), "longueur sondée")
            vus["releve"].add(nom)

        if "survol_" + nom in m:
            t = m["survol_" + nom]
            controle(m["ancrage_" + nom] and t["retour"], "retour du vol")
            controle(m["pose_distante_" + nom] and t["atterrissage"], "dépose")
            controle(t["absences"] == t["pertes"] == 0 and t["images"] > 0, "appuis du vol")
            controle(proche(t["cible"], points[-1]), "point d’arrivée du vol")
            vus["survol"].add(nom)


def couverture(fichiers):
    reseau = lire(REGISTRE)
    routes = reseau["routes"]
    longueurs = {
        nom: sum(math.dist(a[:2], b[:2]) for a, b in zip(points, points[1:]))
        for nom, points in routes.items()
    }
    vus = {essai: set() for essai in ESSAIS}
    for i, p in enumerate(fichiers, 1):
        try:
            verifier_lot(lire(p), routes, longueurs, vus)
        except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
            print(f"Bilan {i} non retenu · {exc}", file=sys.stderr)
            return 2

    lots = [reseau[k] for k in ("public", "ouvrages", "jardins", "quartiers")]
    lots.append(sorted(set(routes).difference(*lots)))
    print(f"{len(routes)} axes, {sum(longueurs.values()) / 1000:.3f} km en plan avec recouvrements.")
    for essai in ESSAIS:
        print(f"{essai} · {len(vus[essai])} vérifiés sur {len(routes)}")
    for lot in lots:
        suite = []
        for essai in ESSAIS:
            manquants = [nom for nom in lot if nom not in vus[essai]]
            if manquants:
                suite.append(f"--{essai}=" + ",".join(manquants))
        if suite:
            print("--controle", *suite)
    return int(bool(fichiers) and any(len(groupe) != len(routes) for groupe in vus.values()))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("bilans", nargs="*", type=Path,
                     help="résultats JSON de la même version, aucun pour afficher les lots de départ")
    sys.exit(couverture(cli.parse_args().bilans))
