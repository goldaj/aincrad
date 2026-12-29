"""Des versants de l’est aux vasques, édition 002-v1. Mètres locaux X, Z, Y.

La desserte est une proposition du projet. Les centres des feuillages et le
raccord au flanc proviennent des implantations et des itinéraires de la V1.
"""
import csv
from math import hypot

import numpy as np


DEPART = 177  # « flanc » compté depuis la spire, sens inverse de la V1.


def arbres():
    """Les 90 couronnes jaunes de sites.cjs, dans l’ordre du plan [X, Z, diamètre]."""
    from urbus_plan import DOSSIER, local

    centres = []
    with (DOSSIER / "implantations.csv").open(encoding="utf-8-sig", newline="") as entree:
        for i in csv.DictReader(entree):
            if i["type"] == "arbre":
                x, z = local(float(i["x_est_m"]), float(i["y_sud_m"]))
                if abs(hypot((x - 4540.) / 114., (z - 4063.) / 84.) - 1.) < .001:
                    centres.append([x, z, float(i["largeur_m"])])
    if len(centres) != 90:
        raise ValueError(f"{len(centres)} arbres des vasques au lieu de 90")
    return centres


def _lisse(t):
    t = np.clip(t, 0., 1.)
    return t * t * (3. - 2. * t)


def _rampe(s, longueur):
    """Progression de 0 à 1 avec 22 m de raccord parabolique à chaque extrémité."""
    r = 22.
    s = np.clip(s, 0., longueur)
    debut = np.maximum(0., r - s) ** 2
    fin = np.maximum(0., s - longueur + r) ** 2
    return (s - r / 2. + (debut - fin) / (2. * r)) / (longueur - r)


def trace():
    """Plan de marche [X, Z, Y de projet] à partir de la piste ouverte."""
    from urbus_plan import lire, local

    _, x, z, y = lire("itineraires.json")["troncons"]["flanc"]["points"][-1 - DEPART]
    # Les virages suivent les deux replis au pied du ressaut puis la trouée
    # entre les couronnes. Arrondir par arcs quadratiques de tangente commune.
    guides = np.array([
        local(x, z), [4930., 4470.], [4935., 4432.], [4934., 4383.],
        [4914., 4345.], [4874., 4324.], [4827., 4286.], [4798., 4252.],
        [4750., 4231.], [4729., 4195.], [4737., 4155.], [4720., 4136.],
        [4692., 4108.], [4664., 4116.], [4631., 4144.], [4615., 4115.], [4600., 4118.],
    ])
    bornes = np.vstack((guides[0], (guides[:-1] + guides[1:]) / 2., guides[-1]))
    ligne = []
    for a, b, c in zip(bornes, guides, bornes[1:]):
        n = int(np.ceil((np.linalg.norm(b - a) + np.linalg.norm(c - b)) / 3.))
        t = np.arange(n)[:, None] / n
        ligne.extend((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t ** 2 * c)
    ligne.append(guides[-1])
    s = np.r_[0., np.linalg.norm(np.diff(ligne, axis=0), axis=1).cumsum()]
    stations = np.linspace(0., s[-1], int(np.ceil(s[-1] / 2.5)) + 1)
    ligne = np.column_stack([np.interp(stations, s, v) for v in np.asarray(ligne).T])
    # Deux paliers dégagent le carrefour et les 37 derniers mètres de la rive.
    sommet = 21.
    h = y + (sommet - y) * _rampe(stations - 10., 240.)
    h -= (sommet - 2.) * _rampe(stations - (stations[-1] - 309.), 272.)
    return np.column_stack((ligne, h)).round(5).tolist()


def relief(est, sud, terrain, pistes):
    """Modeler la grille en place. « pistes » est la distance aux axes V1 en mètres."""
    i = slice(*est.searchsorted([4310, 5000]))
    j = slice(*sud.searchsorted([3880, 4550]))
    xx, zz = est[i], sud[j]
    x, z = np.meshgrid(xx.astype(float), zz.astype(float))
    h = terrain[j, i]
    d = pistes[j, i]
    ligne = trace()
    ecart2 = np.full_like(x, np.inf)
    cote = np.zeros_like(x)
    for (u, v, t), (a, b, w) in zip(ligne, ligne[1:]):
        # 33 m de portée, plus la diagonale du filtre et un segment.
        k = (slice(*zz.searchsorted([v - 43., v + 43.])), slice(*xx.searchsorted([u - 43., u + 43.])))
        dx, dz = a - u, b - v
        ex, ez = x[k] - u, z[k] - v
        f = np.clip((ex * dx + ez * dz) / (dx * dx + dz * dz), 0., 1.)
        r = (ex - f * dx) ** 2 + (ez - f * dz) ** 2
        ok = r < ecart2[k]
        ecart2[k][ok] = r[ok]
        cote[k][ok] = t + (w - t) * f[ok]
    # Atténuer les variations de pente sur la diagonale du terrain.
    for a in (cote, cote.T):
        a[1:-1] += .2 * np.diff(a, n=2, axis=0)
    # Laisser le départ sur le terrain de flanc et réserver la largeur
    # nécessaire aux triangles des deux côtés du sentier avec un pas de 5 m.
    h += (cote - h) * _lisse((33. - np.sqrt(ecart2)) / 23.) * _lisse((d - 6.) / 5.)
    # Les trois vasques et leurs margelles reposent sur le même fond V1.
    rayon = np.hypot((x - 4540.) / 120., (z - 4063.) / 90.)
    h += (2. - h) * _lisse((1.14 - rayon) / .14)
