"""Reliefs suspendus interprétés à partir de la silhouette du plateau.

Chaque modèle a un rayon nominal de 100 mètres et porte son propre semis.
Le cercle de l'horizon se raccorde au bord réel des triangles de l'atlas.
"""

import json
from math import sin, cos, pi, tau, sqrt, exp
import random

import numpy as np
from vallons import relief as vallons

from maillage import Lot, Y, V, rotation, ROC, MOUSSE, GRÈS, BLOC, ARDOISE, LAITON, PLEIN, melange


def clocheton(m, p, r, h, cloche, angle):
    calcaire = "e8dcaf"
    pierre = "c1bfaa"
    bronze = "d8994a"
    p = V(p)
    haut = p + Y * h
    m.fut(p - 4 * Y, p + Y * 1.6, r * 1.39, r * 1.215, pierre, GRÈS, 12)
    m.fut(p + Y * 1.6, haut, r * 1.17, r * 0.876, calcaire, BLOC, 12)
    for k in range(6):
        axes = rotation(angle + k * pi / 3)
        u = axes[0]
        m.bloc(p + u * r * 1.02 + Y * h * 0.48, (0.425, h * 0.97, 0.67), pierre, GRÈS, axes)
        for t in (0.49, 0.806):
            m.bloc(
                p + u * r * (1.164 - 0.297 * t) + Y * h * t, (0.242, h * 0.142, 0.74), "253e4a", PLEIN, axes
            )
    for t in (0.226, 0.61, 0.931, 1.0):
        q = p + Y * (h * t)
        r0 = r * (1.31 - 0.279 * t)
        m.fut(q - 0.38 * Y, q + 0.147 * Y, r0 * 0.944, r0, pierre, GRÈS, 12)
    if cloche:
        m.fut(haut, haut + Y * 1.24, r * 1.13, r * 0.847, bronze, LAITON, 12)
        for j in range(8):
            u, _, _ = rotation(j * pi / 4)
            q = haut + r * 0.812 * u
            m.fut(q + Y * 0.876, q + Y * 5.2, 0.274, 0.197, calcaire, GRÈS, 8)
        m.fut(haut + 4.916 * Y, haut + 5.454 * Y, r * 0.965, r * 1.08, pierre, GRÈS, 12)
        m.fut(haut + Y * 2.7, haut + Y * 4.876, r * 0.389, r * 0.123, bronze, LAITON, 10)
        haut += Y * 5.45

    def toit(a, b, c, d):
        m.fut(haut + a * Y, haut + c * Y, r * b, r * d, "37737d", ARDOISE, 12, nuance=0.131)

    toit(0, 1.29, 0.523, 1.184)
    toit(0.523, 1.184, h * 0.14, 0.658)
    toit(h * 0.14, 0.658, h * 0.439, 0.075)
    sommet = haut + Y * h * 0.439
    m.fut(sommet - Y * 0.181, sommet + Y * 1.89, 0.242, 0.029, bronze, LAITON, 8)
    m.boule(sommet + Y * 0.46, (0.38, 0.54, 0.38), bronze, LAITON, 8, 4)


def arcade(m, p, t, n):
    axes = rotation(t)
    u, _, v = axes
    for i in range(n + 1):
        a = p + u * (6 * i)
        m.bloc(a + Y * 1.5, (1.13, 11.44, 2.1), "d9d2b7", BLOC, axes)
        for y in (0.22, 5.25):
            m.bloc(a + Y * y, (1.55, 0.61, 2.48), "a9b5b3", GRÈS, axes)
        if i == n:
            break
        centre = a + 3 * u + 5.37 * Y
        m.bloc(centre + Y * 3.165, (6.07, 0.766, 2.177), "b8ae8a", GRÈS, axes)
        for j in range(9):

            def arc(k):
                d = k * pi / 9
                return cos(d) * u + sin(d) * Y

            b, c = arc(j), arc(j + 1)
            for s in (-1, 1):
                q = centre + v * s * 0.911
                m.face([q + 2.434 * b, q + 2.434 * c, q + 3.121 * c, q + 3.121 * b], "d9cdb2", GRÈS)
            for r in (2.434, 3.121):
                x = centre + r * b
                z = centre + r * c
                m.face([x + 0.911 * v, x - 0.911 * v, z - 0.911 * v, z + 0.911 * v], "c2b68e", GRÈS)


def balcon(i, mat):
    rng = random.Random(13716 + i)
    m = Lot("Modele_Balcon" + str(i), groupe="Horizons")
    f = 1.415 * i
    n = 112
    pas = tau / n

    def rayon(a):
        return 100 * (
            1
            + 0.063 * sin(3 * a + f)
            + 0.041 * sin(5 * a + 2.3 * f)
            + 0.024 * sin(9 * a - f)
            + 0.031 * cos(13 * a + f * 0.711)
            + 0.009 * sin(35 * a - 1.6 * f)
        )

    def plateau(x, z):
        col = (
            5.57
            + sin(0.095 * x + f) * 1.417
            + cos(0.13 * z) * 1.428
            + sin(0.19 * x + 0.139 * z) * 1.15
            + 0.637 * sin(0.37 * z + 0.281 * x)
            + 0.346 * cos(0.51 * x - 0.18 * z)
        )
        col += 11.8 * exp(-((x - 28 * sin(f)) ** 2 + (z - 24 * cos(f)) ** 2) / 1450.0)
        col += 7.1 * exp(-((x + 44 * cos(f)) ** 2 + (z + 36 * sin(f)) ** 2) / 700.0)
        return col * max(0.053, 1.0 - (x * x + z * z) / 11092.0) + 0.725 * sin(0.162 * z - 0.043 * x)

    def haut(a, k):
        r = rayon(a) * k
        x, z = cos(a) * r, sin(a) * r
        return V((x, plateau(x, z), z))

    anneaux = [[haut(j * pas, k / 21) for j in range(n)] for k in range(22)]
    # Strates entaillées, dalle sommitale fine et colonne qui se courbe en s'effilant.
    profil = [
        (0.997, 0.57),
        (0.991, 1.08),
        (0.986, 1.36),
        (0.991, 2.737),
        (0.959, 3.436),
        (0.951, 4.27),
        (0.967, 5.36),
        (0.916, 6.51),
        (0.841, 7.88),
        (0.793, 8.48),
        (0.739, 9.52),
        (0.701, 9.67),
        (0.639, 10.7),
        (0.542, 12.41),
        (0.45, 15.46),
        (0.362, 18.42),
        (0.304, 21.13),
        (0.263, 24.21),
        (0.23, 26.6),
        (0.201, 29.52),
        (0.154, 34.4),
        (0.126, 38.77),
        (0.106, 42.83),
        (0.078, 48.91),
        (0.053, 55.23),
        (0.04, 61.25),
        (0.024, 66.65),
        (0.0135, 72.23),
        (0.0059, 77.3),
        (0.0001, 82.01),
    ]
    for k, (ray, profondeur) in enumerate(profil):
        ligne = []
        h = profondeur / 82.0
        for j in range(n):
            a = pas * j
            pli = (
                0.418 * sin(7.0 * a - f + 0.023 * profondeur)
                + 0.396 * cos(16 * a + f + h)
                + 0.286 * sin(29 * a + f)
            )
            decoupe = max(0.0, 2.15 * pli - 0.315)
            s = rayon(a) * ray * (1 + 0.132 * pli * (1.0 - ray) + 0.056 * decoupe * (1.0 - ray) ** 0.54)
            c = anneaux[21][j]
            y = c.y * ray - (profondeur * (1 + 0.117 * sin(3 * a + 0.382 * f) * ray))
            y -= min(0.347 * profondeur, 4.0) * ray * decoupe
            x = cos(a) * s + (19 * sin(f - 0.919) - 11) * h**2.12 + 3.3 * sin(5.0 * h)
            z = sin(a) * s + 19.0 * cos(f + 1.0) * h**1.89
            ligne.append(V((x, y, z)))
        anneaux.append(ligne)

    # La continuité des normales est réglée par anneau. Le rebord tranche sur le ciel.
    def normale(y, j):
        if not y:
            return Y
        a = anneaux[y][(j + 1) % n] - anneaux[y][j - 1]
        b = anneaux[min(len(anneaux) - 1, y + 1)][j] - anneaux[y - 1][j]
        return a.cross(b).normalized()

    normales = [[normale(k, j) for j in range(n)] for k in range(len(anneaux))]
    for k in range(1, len(anneaux)):
        gazon = k < 24
        for j in range(n):
            e = (j + 1) % n
            idx = [(k - 1, j), (k - 1, e), (k, e), (k, j)]
            if k == 1:
                idx.pop(0)
            tons = []
            for b, c in idx:
                teinte = "a8cd66" if gazon else "7c969f"
                bruit = (
                    0.106 * sin(0.681 * c + f)
                    + 0.127 * cos(0.212 * c + 0.067 * b)
                    + 0.042 * sin(2.91 * c + 0.288 * b)
                )
                lumiere = (
                    (0.916 + bruit)
                    if gazon
                    else (0.728 + 0.178 * sin(0.27 * b + f) + 0.124 * cos(0.18 * c) + bruit)
                )
                tons.append(melange(teinte, lumiere))
            m.face(
                [anneaux[b][c] for b, c in idx],
                mat=MOUSSE if gazon else ROC,
                normales=[normales[b][c] for b, c in idx],
                tons=tons,
            )
    # Les aiguilles de roche se nichent dans la première rupture, à différentes profondeurs.
    for j in range(88):
        k = rng.randint(27, 39)
        a = anneaux[k][rng.randrange(n)]
        r = rng.uniform(0.52, 3.45)
        u = V((a.x, 0, a.z)).normalized()
        pointe = a - rng.uniform(3.21, 12.94) * Y - u * rng.uniform(1.13, 5.37)
        m.fut(pointe, a + Y * 2.61, r * 0.046, r, "8a9d9a", ROC, 7, nuance=0.232)
    # Espèces, groupe et rotation sont des choix de lecture à grande distance.
    arbres = []
    centre = V((28 * sin(f), 0, 24 * cos(f)))
    centre.y = plateau(centre.x, centre.z)
    angle = f + 0.231
    u, _, v = rotation(angle)
    clocheton(m, centre, 4.3, 25.9 - i * 3.1, True, angle)
    if i != 2:
        q = centre - 11.45 * u + 6.516 * v
        q.y = plateau(q.x, q.z)
        clocheton(m, q, 2.63, 16.75, False, angle)
        p = centre + u * 4.38 + v * 1.6
        p.y -= 2.32
        arcade(m, p, angle, 4 if i == 0 else 3)
    for j in range(4 + i):
        a = angle + j * tau / (4 + i)
        d = rng.uniform(0.29, 0.667)
        p = haut(a, d)
        if (p - centre).length < 20.0:
            continue
        if j % 2 == 0:
            clocheton(m, p, rng.uniform(1.52, 2.48), rng.uniform(7.7, 13.4), False, a)
        else:
            arcade(m, p - Y * 2.797, a + 0.98, 2)
    for j in range(346):
        t = rng.random() * tau
        d = sqrt(rng.random()) * 0.957
        c = haut(t, d)
        taille = rng.uniform(2.5, 5.33) * (0.977 - d**4 * 0.45)
        if (c - centre).length < 9.8 or (sin(0.087 * c.x) + cos(0.084 * c.z)) < -0.914:
            continue
        c.y -= 0.107 * taille
        arbres.append([round(x, 3) for x in (*c, taille, t + rng.random(), rng.uniform(0.899, 1.31))])
    m.finir(mat)
    return arbres


def lointain(mat, sol, profil):
    """Le dernier anneau du terrain partage chaque point avec la première couronne."""
    demi = profil["demi"]
    pas = profil["pas"]
    n = 2 * demi // pas
    largeur = n + 1
    anneaux = []
    depart = []
    for j in range(4):
        for i in range(n):
            x, z = [(i, 0), (n, i), (n - i, n), (0, n - i)][j]
            depart.append(V((x * pas - demi, float(sol[z * largeur + x]), z * pas - demi)))
    anneaux.append(depart)
    nb = len(depart)
    xy = np.asarray([(q.x, q.z) for q in depart], dtype=float)
    repere = xy / np.linalg.norm(xy, axis=1)[:, None]
    t = np.arange(1, 33)[:, None, None] / 32.0
    lignes = xy[None, :, :] * (1 - t) + 5150.0 * repere[None, :, :] * t
    p = vallons(lignes[:, :, 0], lignes[:, :, 1], 711.0)
    details = vallons(lignes[:, :, 0], lignes[:, :, 1], 193.0)
    base = np.array([q.y for q in depart], dtype=float)
    for k, ligne in enumerate(lignes):
        t = (k + 1) / 32.0
        hauteur = 41.0 + 168.0 * couronne(t, 0.342, 0.206) + 387.0 * couronne(t, 0.806, 0.271)
        y = (
            base * (1.0 - t)
            + hauteur * (0.427 + 1.692 * p[k] ** 1.697 + 0.374 * details[k] ** 2) * t**0.104
        )
        anneaux.append([V((a, h, b)) for (a, b), h in zip(ligne, y)])
    m = Lot("Modele_Horizon", groupe="Horizons")
    normes = [[Y] * nb]
    for k in range(1, len(anneaux)):
        ligne = anneaux[k]
        voisine = anneaux[min(k + 1, len(anneaux) - 1)]
        normes.append(
            [
                (ligne[(j + 1) % nb] - ligne[j - 1]).cross(voisine[j] - anneaux[k - 1][j]).normalized()
                for j in range(nb)
            ]
        )
    for k in range(1, len(anneaux)):
        for j in range(nb):
            e = (j + 1) % nb
            idx = [(k - 1, j), (k - 1, e), (k, e), (k, j)]
            m.face(
                [anneaux[b][c] for b, c in idx],
                "809692",
                PLEIN,
                uv=[(b / 32.0, 0.0) for b, c in idx],
                normales=[normes[b][c] for b, c in idx],
            )
    m.finir(mat)


def couronne(t, origine, largeur):
    return exp(-(((t - origine) / largeur) ** 2))


def horizons(mat, sol, profil, dossier):
    bosquets = [balcon(i, mat) for i in range(3)]
    (dossier / "balcons.json").write_text(
        json.dumps(bosquets, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n"
    )
    lointain(mat, sol, profil)
