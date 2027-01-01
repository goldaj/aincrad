"""Contrôler plan, assemblage des banques et dégagement des portes après export.

Depuis la racine, lancer python -B outils/plateau/controle_passages_001.py
pour les quatre vantaux. Ajouter --tout pour relire les 24 banques du 001.
"""

from argparse import ArgumentParser
import json
from math import cos, sin, pi
from pathlib import Path

import numpy as np

from surfaces import surfaces, verifier_surfaces
from passages_plan import plans
from ascension_plan import niveaux


JEU = Path(__file__).resolve().parents[2] / "jeu"
# Code gauche, écart d'un pivot à l'axe, Z du gond, angle de fermeture,
# passage libre minimal, tolérance sur le joint fermé, hauteur utile.
SEUILS = {
    "braseros": (11, 2.710, 43.000, pi - 1.953, 3.00, 0.045, 6.42),
    "palier": (13, 1.114, -57.046, pi / 2, 1.98, 0.055, 4.85),
}


def controle(condition, message):
    if not condition:
        raise ValueError(message)


def debattement(p, codes, seuils):
    """Les deux parts du décor doivent fermer le cadre sans se traverser."""
    for nom, (cle, axe, z, angle, couloir, joint, hauteur) in seuils.items():
        libres, fermes = [], []
        for i, s in enumerate((-1, 1)):
            q = p[codes == cle + i].astype(float)
            controle(len(q) > 0 and np.ptp(q[:, 1]) > hauteur, f"{nom} · panneau incomplet en {cle + i}")
            x = q[:, 0] * s
            libres.append(float(x.min()))
            # Rotation dans le repère du panneau droit. Les deux côtés
            # suivent le même débattement par symétrie autour de l'axe.
            for a in np.linspace(0, angle, 33):
                bord = axe + cos(a) * (x - axe) + sin(a) * (q[:, 2] - z)
                controle(bord.min() > 0, f"{nom} · contact des vantaux à {a:.3f} rad")
            fermes.append(float(bord.min()))
        controle(min(libres) * 2 >= couloir, f"{nom} · vantail en travers du couloir")
        controle(sum(fermes) < joint, f"{nom} · joint de rencontre trop large")
        print(f"{nom} · ouvert {sum(libres):.3f} m · fermé {sum(fermes) * 1000:.1f} mm")


def verifier_appuis(fichier):
    """Prendre les mêmes fenêtres que la capsule du contrôle d'ascension."""
    attendus = {"Appuis_tour20", "Sanctuaire_tour20"}
    for nom, pts, _, _ in surfaces(fichier):
        if nom not in attendus:
            continue
        attendus.remove(nom)
        # Avec la niche ouverte à l'ouest, le fût est excentré et plus mince.
        # Mesurer aussi son vrai pied, à l'écart de la frise du soubassement.
        ouest = pts[(np.abs(pts[:, 0] + 6.206) < 0.387) & (np.abs(pts[:, 2] + 52.043) < 0.387)]
        controle(len(ouest) > 0 and abs(ouest[:, 1].min() - 1.8) <= 0.025, f"{nom} · chapelle basse")
        for i in range(10):
            for s in (-1, 1):
                assise = pts[
                    (np.abs(pts[:, 0] - 6.71 * s) <= 1.02) & (np.abs(pts[:, 2] - 38.2 + 9.94 * i) <= 1.02)
                ]
                cible = 1.8 if i == 9 else 0
                controle(
                    len(assise) > 0 and abs(assise[:, 1].min() - cible) <= 0.025,
                    f"{nom} · assise de la travée {i + 1}, côté {s}",
                )
    controle(not attendus, f"Appuis absents {sorted(attendus)}")
    print("20 pieds de colonne relus dans la pierre et les appuis")


def verifier_gonds(fichier):
    portes = []
    # Les murs ont des sommets à 12,32 m. Leur cote traverse la plage
    # des identifiants de porte, sans que la chaux soit une matière mobile.
    for (nom, p, faces, mat), (_, _, _, codes) in zip(
        surfaces(fichier), surfaces(fichier, canal=1), strict=True
    ):
        mobiles = (codes >= 10.5) & (codes < 14.5) & np.isin(np.rint(mat), (8, 9, 20, 25))
        if not mobiles.any():
            continue
        controle(nom.startswith("Sanctuaire_"), f"{nom} · autre volume entraîné par les portes")
        cles = np.where(mobiles, codes, 0)
        controle(set(np.unique(cles)) == {0, 11, 12, 13, 14}, f"{nom} · marquage incomplet")
        controle(not np.ptp(cles[faces], axis=1).any(), f"{nom} · face partagée avec une charnière")
        portes.append((p, cles))
    controle(len(portes) == 1, "Un seul volume doit porter les quatre vantaux")
    debattement(*portes[0], SEUILS)


def relire(fichier, attendu, produit, disponibles):
    verifier_surfaces(fichier)
    for cle in ("reperes", "axe", "cotes", "annexes", "stations", "volees", "escaliers", "haut", "bas"):
        if cle in attendu:
            reference = json.loads(json.dumps(attendu[cle]))
            controle(produit[cle] == reference, f"{fichier.stem} · écart au plan en {cle}")
    absents = set(produit["motifs"]) - disponibles
    controle(not absents, f"{fichier.stem} · motifs manquants {sorted(absents)}")
    for nom, groupe in produit["motifs"].items():
        if not groupe:
            continue
        t = np.array(groupe)
        controle(
            t.ndim == 2 and t.shape[1] == 7 and np.all(np.isfinite(t)) and np.all(t[:, 4:] > 0),
            f"{fichier.stem} · pose invalide de {nom}",
        )


def verifier_repos(jeu):
    """Prendre les sommets livrés autour des centres de station, pas une liste de promesses."""
    base = jeu / "art" / "ascension"
    plans = json.loads((jeu / "monde" / "ascension.json").read_text("utf8"))["niveaux"]
    sols, plafonds, gardes = {}, {}, []
    bancs, pupitres = 0, 0
    for k in range(2, 20):
        niveau = plans[str(k)]
        _, x, z, *_ = niveau["stations"][1]
        nom = f"tour{k:02}"
        cle = "Signature" + str(k)
        controle(
            len(niveau["motifs"].get(cle, [])) == 1, f"{nom} · double du meuble principal ou meuble manquant"
        )
        for _, p, _, mat in surfaces(base / (nom + ".glb"), "Sculptures"):
            milieu = p - np.array([x, 0, z])
            r2 = milieu[:, 0] ** 2 + milieu[:, 2] ** 2
            y = milieu[:, 1]
            # Dessous des deux filets, dessus des pavés, puis premiers chevrons à 47 mm.
            pave = milieu[(r2 < 2.66**2) & (y > 0.019) & (y < 0.046)]
            # Les appuis et les colonnes d'angle restent en dehors de ce disque.
            suspension = milieu[(r2 < 3.51**2) & (y > 0.051) & (y < 3.81)]
            for points, groupe, genre in ((pave, sols, "pavé"), (suspension, plafonds, "suspension")):
                controle(len(points) > 0, f"{nom} · {genre} absent")
                forme = np.unique(np.rint(points * 1000).astype(np.int32), axis=0).tobytes()
                controle(forme not in groupe, f"{nom} · {genre} identique à {groupe.get(forme)}")
                groupe[forme] = nom
            # Un pupitre de lecture remplace l'une des deux assises aux
            # niveaux de l'observatoire, de la bibliothèque et de la pendule.
            for i in ((k + 1) % 4, (k + 3) % 4):
                dx, dz = (3.92 if i < 2 else -3.92), (3.54 if i in (0, 3) else -3.54)
                rayon = (milieu[:, 0] - dx) ** 2 + (milieu[:, 2] - dz) ** 2
                tissu = y[(rayon < 1.0) & (y < 1.9) & (np.rint(mat) == 21)]
                lecture = any(
                    (a - x - dx) ** 2 + (b - z - dz) ** 2 < 0.01
                    for a, _, b, *_ in niveau["motifs"].get("Pupitre", ())
                )
                zone = f"{nom} · angle {i + 1}"
                if lecture:
                    controle(not len(tissu), f"{zone} · banc et pupitre au même endroit")
                    pupitres += 1
                else:
                    controle(len(tissu) > 0, f"{zone} · étoffe absente de la banquette")
                    controle(
                        0.315 <= tissu.min() <= 0.39 and 0.51 <= tissu.max() < 0.96,
                        f"{zone} · étoffe hors assise",
                    )
                    bancs += 1
            gardes.append(float(suspension[:, 1].min()))
            controle(gardes[-1] >= 2.55, f"{nom} · garde au sol {gardes[-1]:.3f} m")
    controle(len(gardes) == 18, "Il manque des repos dans les maillages")
    controle((bancs, pupitres) == (33, 3), "Répartition des bancs et pupitres à vérifier")
    print(
        f"{len(sols)} pavés · {len(plafonds)} suspensions · {bancs} banquettes · {pupitres} pupitres · hauteur libre centrale {min(gardes):.3f} m"
    )


def verifier(jeu):
    banques = set()
    for repertoire, commun, cle, sections in (
        ("passages", "motifs", "lieux", [(p.nom, p.nom.lower(), p.donnees()) for p in plans()]),
        ("ascension", "parures", "niveaux", [(str(p.n), p.id, p.plan()) for p in niveaux()]),
    ):
        dossier = jeu / "art" / repertoire
        donnees = json.loads((jeu / "monde" / (repertoire + ".json")).read_text("utf8"))[cle]
        controle(set(donnees) == {k for k, _, _ in sections}, f"{repertoire} · liste des plans inattendue")
        modeles = dossier / (commun + ".glb")
        verifier_surfaces(modeles)
        banques.update(nom for nom, *_ in surfaces(modeles))
        for ident, nom, plan in sections:
            relire(dossier / (nom + ".glb"), plan, donnees[ident], banques)
        print(f"{repertoire} · {len(sections)} plans et {commun} relus")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--jeu", type=Path, default=JEU)
    p.add_argument("--tout", action="store_true")
    p.add_argument("--repos", action="store_true", help="Relire les pavés et la garde libre des repos du 001")
    args = p.parse_args()
    verifier_gonds(args.jeu / "art/ascension/tour20.glb")
    verifier_appuis(args.jeu / "art/ascension/tour20.glb")
    if args.tout or args.repos:
        verifier_repos(args.jeu)
    if args.tout:
        verifier(args.jeu)
