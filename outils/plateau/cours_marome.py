"""Espaces publics et accès aux seuils de Marome, en mètres depuis Urbus."""

from math import sin, cos
import numpy as np


def circulation(q):
    """Le dernier mètre d'une porte doit rester libre, même loin des rues."""
    voies = [(np.array(rue), 2.1) for rue in q.ruelles]
    for k in ("bazar", "mine", "marome", "relais"):
        chemin = np.array(q.sillons[k])
        proche = np.hypot(*(chemin[:, :2].T - 2121)) < 125
        voies.append((chemin[proche, :2], q.largeurs[k]))
    acces = [
        ([(2112, 2149), (2112, 2127), (2121, 2121)], 3.65),
        ([(2135, 2106), (2135, 2115), (2134, 2119)], 3.71),
        ([(2167, 2109), (2174, 2109.28)], 3.35),
    ]
    voies += [(np.array(p), w) for p, w in acces]
    # Grille de 50 cm, calculée ici pour les deux fabrications (Blender
    # et sol). Une vague partie des rues contourne les murs et les arbres.
    from heapq import heappush, heappop

    suite = np.arange(2030.0, 2212.0, 0.5)
    xg, zg = np.meshgrid(suite, suite)
    obstacle = np.zeros_like(xg, dtype=bool)
    for k, x, z, w, d, a in q.marome:
        dx, dz = xg - x, zg - z
        if k == "arbre":
            obstacle |= np.hypot(dx, dz) < 1.17
        else:
            obstacle |= (abs(dx * cos(a) + dz * sin(a)) < w / 2 + 1.07) & (
                abs(dz * cos(a) - dx * sin(a)) < d / 2 + 1.07
            )

    def cellule(p):
        return tuple(int(h) for h in np.rint((p - 2030.0) * 2))

    def point(c):
        return np.array([suite[c[0]], suite[c[1]]])

    file = []
    succ = {}
    cout = {}
    for v, _ in voies:
        for a, b in zip(v, v[1:]):
            if min(np.linalg.norm(a - 2121.0), np.linalg.norm(b - 2121.0)) > 99:
                continue
            for p in np.linspace(a, b, round(np.linalg.norm(b - a) * 3) + 2):
                c = cellule(p)
                if (
                    c in succ
                    or min(c) <= 0
                    or max(c) >= len(suite) - 1
                    or obstacle[c[1], c[0]]
                ):
                    continue
                succ[c] = None
                cout[c] = 0
                heappush(file, (0, c))
    pas8 = [
        (i, j, (10 if i * j == 0 else 14))
        for i in (-1, 0, 1)
        for j in (-1, 0, 1)
        if i or j
    ]
    while file:
        total, c = heappop(file)
        if total != cout[c]:
            continue
        for dx, dz, k in pas8:
            ix, iz = c[0] + dx, c[1] + dz
            suivant = ix, iz
            if (
                ix <= 0
                or iz <= 0
                or ix >= len(suite) - 1
                or iz >= len(suite) - 1
                or obstacle[iz, ix]
                or total + k >= cout.get(suivant, 999999)
            ):
                continue
            cout[suivant] = total + k
            succ[suivant] = c
            heappush(file, (total + k, suivant))

    def libre(a, b):
        for v in np.linspace(a, b, round(np.linalg.norm(b - a) * 5) + 2):
            ix, iz = cellule(v)
            if obstacle[iz, ix]:
                return False
        return True

    maisons = [t for t in q.marome if t[0] == "marome-maison"]
    for i, (_, x, z, w, d, a) in enumerate(maisons):
        u, n = np.array([cos(a), sin(a)]), np.array([-sin(a), cos(a)])
        sens = 1 if n @ (2121.0 - np.array([x, z])) > 0 else -1
        nb = max(3, round(w / 2.98))
        j = nb // 2 if i % 3 else nb // 2 - 1
        porte = np.array([x, z]) + sens * (
            n * (d / 2 + 0.047) + u * ((j + 0.5) / nb - 0.5) * w
        )
        debut = porte + sens * n * 1.56
        cel = cellule(debut)
        assert cel in succ, (i, cel)
        trajet = [debut]
        while succ[cel] is not None:
            cel = succ[cel]
            trajet.append(point(cel))
        c = [porte, debut]
        while len(trajet) > 1:
            for j in range(len(trajet) - 1, 0, -1):
                if j == 1 or libre(c[-1], trajet[j]):
                    c.append(trajet[j])
                    trajet = trajet[j:]
                    break
        acces.append((c, 1.56 if i % 2 else 1.81))
    return [(np.array(p), w) for p, w in acces]


def passages(q):
    """Garder la largeur utile pour le piéton autour des étals et des jardins."""
    lignes = [(np.array(v), 2.1) for v in q.ruelles] + circulation(q)
    for k in ("marome", "mine", "relais", "bazar"):
        v = np.array(q.sillons[k])
        lignes.append((v[np.hypot(*(v[:, :2].T - 2121)) < 125, :2], q.largeurs[k]))
    a = np.vstack([v[:-1] for v, _ in lignes])
    d = np.vstack([np.diff(v, axis=0) for v, _ in lignes])
    inv = 1.0 / np.sum(d * d, axis=1)
    largeurs = np.concatenate([np.full(len(v) - 1, w * 0.5) for v, w in lignes])

    def distance(x, z):
        dx, dz = x - a[:, 0], z - a[:, 1]
        t = np.clip((dx * d[:, 0] + dz * d[:, 1]) * inv, 0.0, 1.0)
        return min(np.hypot(dx - t * d[:, 0], dz - t * d[:, 1]) - largeurs)

    return distance


def sols(q, xs, zs, champ):
    # La terre battue vient mourir contre les soubassements. Le parvis se
    # prolonge sous la halle et l'échoppe, avec une bordure irrégulière.
    for nom, x, z, w, d, a in q.marome:
        if nom == "arbre":
            continue
        i = slice(*xs.searchsorted([x - 18, x + 18]))
        j = slice(*zs.searchsorted([z - 18, z + 18]))
        dx, dz = xs[i] - x, zs[j, None] - z
        u = np.maximum(abs(dx * cos(a) + dz * sin(a)) - w / 2, 0.0)
        v = np.maximum(abs(-dx * sin(a) + dz * cos(a)) - d / 2, 0.0)
        facteur = 1.83 if nom == "marome-maison" else 0.85
        np.minimum(champ[j, i], np.hypot(u, v) * facteur, out=champ[j, i])
