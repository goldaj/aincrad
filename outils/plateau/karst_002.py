"""Voie d’accès à la clairière du 002. Repère X Z Y en mètres."""

from functools import lru_cache
from math import hypot
import numpy as np


def rampe(x):
    t = np.clip(x, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


@lru_cache(maxsize=1)
def chemins():
    from urbus_plan import lire, local

    d = lire("interieurs.json")["interiors"]["grotte"]
    reg = lire("itineraires.json")["troncons"]
    voies = {
        k: [[*local(x, z), y] for _, x, z, y in reg[k]["points"]]
        for k in ("eau", "jardin")
    }
    niveaux = {(x, z): h for x, z, h in d["spine"]}
    for i, branche in enumerate(d["annexes"]):
        y = niveaux[tuple(branche[0])]
        cible = niveaux.get(tuple(branche[-1]), y)
        points = []
        total = sum(hypot(a - c, b - e) for (a, b), (c, e) in zip(branche, branche[1:]))
        long = 0.0
        for p, q in zip(branche, branche[1:]):
            x, z = local(*p)
            u, v = local(*q)
            longueur = hypot(u - x, v - z)
            n = int(np.ceil(longueur / 3.5))
            for j in range(n):
                t = j / n
                points.append(
                    [
                        round(x + t * (u - x), 5),
                        round(z + t * (v - z), 5),
                        round(y + (long + t * longueur) / total * (cible - y), 5),
                    ]
                )
            long += longueur
        points.append([*local(*branche[-1]), cible])
        voies["poche" + str(i)] = points
    return voies


def pieces():
    from urbus_plan import lire, local

    return [
        (*local(x, z), w, d)
        for x, z, w, d, _ in lire("interieurs.json")["interiors"]["grotte"]["pieces"]
    ]


def section(x, z):
    # Le couloir principal mesure 6,4 m de large. Les salles et les poches
    # ont leurs propres contours, sans cul-de-sac ajouté à l’axe V1.
    dist = np.full(x.shape, 1.0e6)
    y = np.zeros_like(dist)
    limite = dist.copy()
    for nom, voie in chemins().items():
        if nom == "jardin":
            continue
        largeur = 3.2 if nom == "eau" else 2.26
        for (u, v, h), (a, b, w) in zip(voie, voie[1:]):
            dx, dz = a - u, b - v
            t = np.clip(((x - u) * dx + (z - v) * dz) / (dx * dx + dz * dz), 0.0, 1.0)
            m = np.hypot(x - u - dx * t, z - v - dz * t)
            ok = m < dist
            dist[ok] = m[ok]
            y[ok] = h + (w - h) * t[ok]
            limite = np.minimum(limite, m - largeur)
    for u, v, w, d in pieces():
        s = (np.hypot((x - u) / (w * 0.5), (z - v) / (d * 0.5)) - 1.0) * min(w, d) * 0.5
        limite = np.minimum(limite, s)
    return y, dist, limite


def relief(est, sud, h, d):
    i = slice(*est.searchsorted([-808.0, -241.0]))
    j = slice(*sud.searchsorted([8000.0, 8496.0]))
    k = (j, i)
    x, z = np.meshgrid(est[i], sud[j])
    r = h[k]
    y, dist, lim = section(x, z)
    # La lèvre autour de la clairière s’ouvre seulement à l’issue du courant.
    jardin = np.hypot((x + 400.0) / 84.0, (z - 8360.0) / 77.0)
    r += rampe((1.12 - jardin) / 0.24) * (48.0 - r)
    r += (
        rampe((0.93 - abs(jardin - 1.11)) / 0.93) ** 9
        * rampe((lim - 3.0) / 12.0)
        * np.maximum(0.0, 74.0 - r)
    )
    # Récupérer la cote du dernier tronçon de la rampe dans la bouche.
    zone = rampe((z - 8055.0) / 12.0)
    r += zone * rampe((14.0 - lim) / 7.0) * (y - r)
    d[k] = np.minimum(d[k], dist)

    # Au coude des chambres, deux tronçons frôlent le même sommet
    # de la grille. Distribuer le résidu sur les trois vrais sommets
    # de chaque appui, sur toute la largeur de la galerie.
    voie = np.asarray(chemins()["eau"])
    regles = []
    for num, (u, v, hauteur) in enumerate(voie):
        dx, dz = (voie[min(num + 1, len(voie) - 1)] - voie[max(num - 1, 0)])[:2]
        n = hypot(dx, dz)
        for t in (0.0, -1.6, 1.6, -2.74, 2.74):
            px, pz = u + t * dz / n, v - t * dx / n
            a, b = int(est.searchsorted(px) - 1), int(sud.searchsorted(pz) - 1)
            rx = (px - est[a]) / (est[a + 1] - est[a])
            rz = (pz - sud[b]) / (sud[b + 1] - sud[b])
            if rx + rz < 1.0:
                regles.append(
                    (hauteur, [(b, a, 1.0 - rx - rz), (b, a + 1, rx), (b + 1, a, rz)])
                )
            else:
                regles.append(
                    (
                        hauteur,
                        [
                            (b + 1, a + 1, rx + rz - 1.0),
                            (b, a + 1, 1.0 - rz),
                            (b + 1, a, 1.0 - rx),
                        ],
                    )
                )
    for _ in range(7):
        for hauteur, ps in regles:
            erreur = hauteur - sum(h[b, a] * p for b, a, p in ps)
            if abs(erreur) < 0.029:
                continue
            gain = 0.48 * erreur / sum(p * p for b, a, p in ps)
            for b, a, p in ps:
                h[b, a] += gain * p
