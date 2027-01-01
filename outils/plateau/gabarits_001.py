"""Gabarit des galeries V2, de l'axe principal aux fonds des annexes."""

from argparse import ArgumentParser
import json
from itertools import pairwise
from math import ceil, cos, hypot, sin
from pathlib import Path
import numpy as np
from gabarit_trajet import Degagement
from passages_plan import plans
from surfaces import surfaces


def trajectoire(p, chemin, *, subdiviser=True):
    """Échantillonner le même profil que le maillage, avec les deux paliers d'une volée."""

    def point(x, z):
        for cx, haut_z, bas_z, a, b, _, l in p.volees:
            if abs(x - cx) < l / 2 and bas_z <= z <= haut_z:
                return x, a + (b - a) * (haut_z - z) / (haut_z - bas_z), z
            if p.tour and abs(x - cx) < l / 2 and p.palier[1] <= z < bas_z:
                return x, b, z
        return x, p.hauteur(x, z), z

    yield point(*chemin[0])
    for (x, z), (u, v) in pairwise(chemin):
        n = max(1, ceil(hypot(u - x, v - z) / 4.0)) if subdiviser and not p.tour else 1
        coupes = {i / n for i in range(1, n)}
        for cx, haut_z, bas_z, *_ in p.volees:
            if x == u == cx and z != v:
                coupes.update((j - z) / (v - z) for j in (haut_z, bas_z) if min(z, v) < j < max(z, v))
        for t in sorted(coupes):
            yield point(x + (u - x) * t, z + (v - z) * t)
        yield point(u, v)


def poses(table):
    """Reprendre Basis(UP, -a) * échelle locale dans passages.gd, en vecteurs lignes."""
    for x, y, z, a, l, h, p in table:
        rot = np.array([[cos(a), 0.0, sin(a)], [0.0, 1.0, 0.0], [-sin(a), 0.0, cos(a)]])
        yield np.diag([l, h, p]) @ rot, np.array([x, y, z])


def exporter(plan, noms, repertoire):
    """Les détours du plan sont testés aux tournants, la coupe intermédiaire reste en Python."""
    choix = {k: c for k, c in noms.items() if k != "axe" and (not plan.tour or len(c) > 2)}
    if not choix:
        raise ValueError(f"{plan.nom} · aucun trajet d’essai")
    trajets = {}
    for nom, chemin in choix.items():
        # Garder les sommets fournis, même si le calcul à t = 1 arrondit le dernier chiffre.
        trajet = trajectoire(plan, chemin, subdiviser=False)
        trajets[nom] = [[round(x, 4), round(y, 4), round(z, 4)] for x, y, z in trajet]
        if len(trajets[nom]) < 2:
            raise ValueError(nom)
    contenu = {"format": "aincrad.trajets/1", "entree": plan.reperes[0], "niveau": 1, "trajets": trajets}
    repertoire.mkdir(exist_ok=True, parents=True)
    fichier = repertoire / (plan.nom.lower() + "-trajets.json")
    fichier.write_text(json.dumps(contenu, ensure_ascii=False, indent=2) + "\n", "utf8")


def galerie(plan, fichier, motifs, table, marches=None):
    principal = plan.axe + ([plan.palier] if plan.tour else [])
    noms = {"axe": principal, **{f"détour{i + 1}": c for i, c in enumerate(plan.annexes)}}
    if plan.tour:
        # Une branche rejoint le centre de la rotonde par l'est. Le segment
        # schématique traverse le flanc de l'escalier. Marcher autour de la
        # rampe, puis remonter les marches jusqu'au même point.
        x, z = plan.axe[-1]
        est = [k for k, c in noms.items() if c == [(x + 22, z), (x, z)]]
        if len(est) != 1:
            raise ValueError("Revoir le débouché est de la rotonde")
        noms[est[0]] = [(x + 22, z), (x + 3.59, z), (x + 3.59, z + 6.4), (x, z + 6.4), (x, z)]
    chemins = {k: list(trajectoire(plan, c)) for k, c in noms.items()}
    essai = Degagement(chemins, contact=(0.34, 0.119), visible=(0.43, 0.284), hauteur=2.06)
    for nom, p, t, _ in surfaces(fichier):
        # Les rayons et la poussière sont traversables. Les seuls plans de
        # sortie se situent de l'autre côté des seuils.
        if not nom.startswith(("Voiles_", "Issues_")):
            essai.objet(nom, p[t])
    if not essai.n or not table:
        raise ValueError(f"{plan.nom} · décor manquant")
    trouves = set()
    for nom, p, t, _ in surfaces(motifs):
        if nom in table:
            essai.objet(nom, p[t], poses(table[nom]))
            trouves.add(nom)
    if table.keys() - trouves:
        raise ValueError(sorted(table.keys() - trouves))
    essai.verifier(plan.nom)
    if marches is not None:
        exporter(plan, noms, marches)


def main():
    a = ArgumentParser(description=__doc__)
    a.add_argument("site", nargs="*", default=["grotte", "medai", "tour"])
    a.add_argument("--jeu", type=Path, default=Path(__file__).resolve().parents[2] / "jeu")
    a.add_argument("--epreuve", type=Path)
    a.add_argument("--marches", type=Path, help="Écrire les détours à tester à pied dans ce répertoire")
    opt = a.parse_args()
    base = opt.jeu / "art/passages"
    tables = json.loads((opt.jeu / "monde/passages.json").read_bytes())["lieux"]
    selection = {p.nom.lower(): p for p in plans()}
    for nom in opt.site:
        if nom not in selection:
            a.error(f"Secteur V2 inconnu {nom}")
        p = selection[nom]
        fichier = base / (nom + ".glb")
        d = tables[p.nom]
        if opt.epreuve:
            fichier = opt.epreuve / "jeu/art/passages" / fichier.name
            d = json.loads((opt.epreuve / "epreuve.json").read_bytes())["banques"][nom]["donnees"]
        galerie(p, fichier, base / "motifs.glb", d["motifs"], opt.marches)


if __name__ == "__main__":
    main()
