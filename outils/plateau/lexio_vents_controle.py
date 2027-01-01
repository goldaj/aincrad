"""Relire les quatre haltes sur le relief du 007 et les poses réellement exportées."""

from argparse import ArgumentParser
from itertools import pairwise
from math import ceil, dist
from pathlib import Path
import json

from surfaces import surfaces, verifier_surfaces
from relief_jeu import Relief
from degagements_quartiers import instances
from galeries_controle import Chemins
from lexio_vents_plan import ouvrages, maisons, rues, VASQUES, LIEUX, point

RACINE = Path(__file__).resolve().parents[2]


def verifier(jeu, monde, carte):
    sol = Relief.depuis_disque(
        monde / "lexio.bin", json.loads((monde / "lexio.json").read_text(encoding="utf-8"))
    )
    doc = json.loads((jeu / "monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche = doc["chantiers"]["VentsLexio"]
    assemblage = []
    terrain = []
    nb = 0
    ecart = 0.0
    for nom, pts, largeur in rues(sol, carte):
        h = [sol.hauteur(*q) for q in pts]
        if nom == "voie5":
            # La descente finale est plus raide que les passerelles. Balayer toutes les
            # hauteurs du dernier lacet pour tester les obstacles ajoutés, sans aplatir le terrain.
            trajet = [(x, min(h), z) for x, z in pts]
            hauteur = max(h) - min(h) + 2.73
        else:
            trajet = [(p[0], y, p[1]) for p, y in zip(pts, h)]
            hauteur = 2.73
        terrain.append((nom, trajet, largeur, hauteur))
        for a, b in pairwise(pts):
            n = max(1, ceil(dist(a, b) / 0.419))
            for j in range(n + 1):
                q = [u + (v - u) * j / n for u, v in zip(a, b)]
                sol.hauteur(*q)
                nb += 1
    for k, t in enumerate(maisons(sol)):
        if t.sorte == "grenier":
            terrain.append(
                (
                    f"grenier{k}",
                    [(x, 20.0, z) for x, z in [t.decalage(0.0, j) for j in (-7.21, 7.21)]],
                    1.7,
                    2.52,
                )
            )
        if t.sorte == "toit":
            terrain.append(
                (
                    f"porche{k}",
                    [
                        (x, 20.0, z)
                        for x, z in [t.decalage(0.0, t.epaisseur * 0.5 + j) for j in (2.1, 0.42)]
                    ],
                    1.31,
                    2.241,
                )
            )
    for n, a, debut, fin, centre in ouvrages(sol):
        suite = [debut, fin, centre]
        if n == 35:
            suite.append(point(LIEUX[3], 19.05, a, -5.671))
        assemblage.append((n, suite, 2.32, 2.51))
        if n == 32:
            for i, b in enumerate(VASQUES):
                assemblage.append((f"source{i}", [centre, point(LIEUX[0], 2.35, b, 12.44)], 1.717, 2.57))
        for d in (-1.11, 0.0, 1.11):
            x, y, z = point(debut[::2], debut[1], a, 0.0, d)
            ecart = max(ecart, abs(y - sol.hauteur(x, z)))
            npoints = ceil(dist(debut, fin) / 0.21)
            for i in range(npoints + 1):
                hauteur = y + (fin[1] - debut[1]) * i / npoints
                releve = sol.hauteur(
                    x + (fin[0] - debut[0]) * i / npoints, z + (fin[2] - debut[2]) * i / npoints
                )
                if releve > hauteur + 0.08:
                    raise ValueError(f"{n} relief au-dessus de la passerelle")
                nb += 1
    if ecart > 0.081:
        raise ValueError(f"Raccord au sol · {ecart:.3f}")
    garde = Chemins(terrain)
    ponts = Chemins(assemblage)

    def examen(nom, contact, t):
        garde.examiner(nom, contact, t)
        ponts.examiner(nom, contact, t)

    for cle in fiche["lots"]:
        fichier = jeu / f"art/lexio/{cle}.glb"
        verifier_surfaces(fichier)
        for objet, pts, indices, _ in surfaces(fichier):
            examen(objet, objet.startswith("Appuis"), pts[indices])
    for objet, contact, tri in instances(jeu, "lexio", "VentsLexio"):
        examen(objet, contact, tri)
    ponts.sondes(0.19)
    print(
        f"{len(terrain)} approches · {sum(garde.longueurs):.2f} m · {nb} lectures du sol · "
        f"{garde.total} triangles · écart en hauteur aux trois raccords {ecart:.3f} m"
    )


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--jeu", type=Path, default=RACINE / "jeu")
    p.add_argument("--monde", type=Path)
    p.add_argument("--carte", type=Path, default=RACINE / "docs/cartes/007-v1/donnees/traces.json")
    args = p.parse_args()
    verifier(
        args.jeu, args.monde or args.jeu / "monde", json.loads(args.carte.read_text(encoding="utf-8-sig"))
    )
