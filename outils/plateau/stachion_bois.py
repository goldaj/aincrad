"""Lisières du premier secteur. Placer les racines sur les triangles réellement livrés."""
from collections import Counter
from math import tau
from pathlib import Path
import zlib

import numpy as np
from scipy.spatial import Delaunay

from secteurs_plan import Boites, decouper, lire, lisse
from stachion_plan import DEMI, N, PAS, Pays, RACINE, RAYON, SEUIL, VILLE

MODELES = lire(Path(__file__).with_name("stachion_sylve.json"))["sujets"]
# Au loin, le tronc et le volume de la couronne restent solidaires.
PORTEES = {"Pin": (0, 0, 251, 117, 69), "Charme": (0, 0, 265, 122, 76),
           "Aubepine": (157, 83, 61), "Schiste": (345,),
           "Herbes": (52,), "Fougere": (70,), "Asters": (68,)}


def appuis(f, fiche, bas, q):
    adresse, taille, brut, n, indices = fiche[:5]
    f.seek(adresse)
    b = zlib.decompress(f.read(taille))
    if len(b) != brut:
        raise ValueError(f"Secteur tronqué à {adresse}")
    xyz = np.frombuffer(b, "<f4", n*3).reshape(-1, 3)
    faces = np.frombuffer(b, "<i4", indices, 20*n).reshape(-1, 3)
    t = Delaunay(xyz[:, ::2].astype(float)-bas)
    if not np.array_equal(faces, t.simplices):
        raise ValueError("Autre diagonale, contrôler la version de Qhull")
    k = t.find_simplex(q-bas)
    if np.min(k) < 0:
        raise ValueError("Plantation hors tuile")
    a = t.transform[k]
    uv = np.einsum("ijk,ik->ij", a[:, :2], q-bas-a[:, 2])
    coins = xyz[faces[k], 1]
    return coins[:, 2]+np.sum(uv*(coins[:, :2]-coins[:, 2:]), axis=1)


def vallon(q):
    x, z = q.T
    return (.43*np.cos(x*.023+z*.016) + .29*np.sin(x*.038-z*.019) +
            .13*np.sin(x*.144+z*.197) + .31*np.sin(x*.009-.007*z))


def fabriquer(racine=RACINE):
    dossier = racine/"jeu/monde"
    p = Pays()
    carte = lire(dossier/"stachion.json")
    rng = np.random.default_rng(600107)
    lots = Boites()
    decompte = Counter()
    # Semis irréguliers par secteur, bandes fleuries en massifs le long
    # de l'approche. On écarte les poses de l'emprise du pavillon.
    chemin = decouper(carte["axe"], .95)
    normale = np.gradient(chemin, axis=0)[:, ::-1]*[-1., 1.]
    normale /= np.maximum(np.linalg.norm(normale, axis=1)[:, None], .01)
    bord = []
    for sens in (-1, 1):
        for distance, ecart, fraction in ((4.45, .54, .69), (5.8, 1.27, .73),
                                          (8.5, 2.5, .61), (17., 5., .21)):
            d = rng.normal(distance, ecart, (len(chemin), 1))
            q = chemin + sens*d*normale + rng.normal(0., .41, chemin.shape)
            q = q[rng.random(len(q)) < fraction+.32*vallon(q)]
            bord.append(q)
    bord = np.vstack(bord)
    touffes = bord[rng.random(len(bord)) < .61]
    bord = np.vstack((bord, rng.normal(np.repeat(touffes, 3, axis=0), .54)))
    cases = (bord+DEMI)//PAS
    numeros = cases[:, 0]+N*cases[:, 1]
    with (dossier/"stachion.bin").open("rb") as f:
        for index, fiche in carte["secteurs"].items():
            j, i = divmod(int(index), N)
            bas = np.array([i*PAS-DEMI, j*PAS-DEMI])
            if bas[0] < -960 or bas[1] > 0:
                continue
            # Même grille de départ dans chaque cellule, puis décalage et
            # éclaircies continus dans les coordonnées du plateau.
            grille = np.indices((24, 24)).reshape(2, -1).T
            arbres = bas+(grille+rng.uniform(.09, .91, grille.shape))*PAS/24.
            bois = np.vstack((arbres, bas+PAS*rng.random((1350, 2))))
            d = p.distance(p.voirie, bois)
            strate = vallon(bois)
            a = np.arange(len(bois)) < len(arbres)
            choix = (d > 2.7) & (rng.random(len(d)) < np.where(
                a, .31+.33*strate, (.61+.42*strate)*lisse(81., 4., d)))
            q = np.vstack((bois[choix], bord[numeros == int(index)]))
            if not len(q):
                continue
            grand = np.arange(len(q)) < np.count_nonzero(a & choix)
            principal = np.arange(len(q)) < np.count_nonzero(choix)
            x, z = q.T
            h = appuis(f, fiche, bas, q)
            d = p.distance(p.voirie, q)
            eau = p.eau.query(q, distance_upper_bound=30.)[0]
            charme = np.sin(.008*x-.013*z)+.61*np.cos(.029*z)
            stachion = np.maximum(abs(x-VILLE[0]), abs(z-VILLE[1]))
            loin = (np.hypot(x, z) < RAYON-12.) & (x > .119*z+68) & (z < -.21*x-302.)
            garde = loin & (stachion > 352.) & (np.hypot(x-SEUIL[0], z-SEUIL[1]) > 28.)
            garde &= (h > 2.85) & (h < 58.) & (eau > 19.) & (d > np.where(grand, 2.75, .21))
            # Dégagement du pilier, des tables de la cascade et de l’accès au fût.
            nord = (z+4440.)*.977 - (x-560.)*.213
            flanc = (x-560.)*.977 + (z+4440.)*.213
            garde &= (nord < -45.) | (nord > 118.) | (np.abs(flanc) > 42.)
            garde &= np.hypot(x-3390., z+1440.) > 48.
            for v in p.villes:
                garde &= np.hypot(x-v["x"], z-v["y"]) > v["r"]+18
            for k in np.flatnonzero(garde):
                if grand[k]:
                    famille = "Pin" if rng.uniform(-.72, .94) > charme[k] else "Charme"
                    e, fond = rng.uniform(.73, 1.29), .21
                elif principal[k]:
                    famille = "Schiste" if d[k] > 4. and rng.random() < .18 else "Aubepine"
                    e = rng.uniform(.49, 1.28)
                    fond = .39 if famille == "Schiste" else .1
                else:
                    v = rng.random()
                    famille = ("Herbes" if v < .52 else
                               "Fougere" if v < .81+.19*np.sin(x[k]*.221+z[k]*.096) else "Asters")
                    e, fond = rng.uniform(.43, 1.19), .037
                    if d[k] < .6:
                        e *= .6
                cle = famille + str(rng.integers(3 if famille in ("Herbes", "Pin", "Charme", "Schiste") else 2))
                angle = rng.uniform(0., tau)
                for nom, fin in zip(MODELES[cle]["modeles"], PORTEES[famille], strict=True):
                    lots.placer("lisiere", nom, x[k], h[k]-fond*e, z[k], angle, e, fin)
                decompte[famille] += 1
    lots.ecrire(dossier/"lisiere_stachion.bin")
    print(dict(decompte), len(lots.cellules), "cellules", lots.n, "poses")


if __name__ == "__main__":
    fabriquer()
