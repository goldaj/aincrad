"""Des arbres ramifiés à taille réelle, sans volume opaque derrière les feuilles.

Les variantes partagent le repère du plan. L'unité locale est le rayon de houppier.
L'écorce n'est pas appliquée au feuillage et les rameaux ne tournent pas avec l'œil.
"""

from math import cos, sin, tau
import random

from maillage import (
    X,
    Y,
    Z,
    Lot,
    rotation,
    melange,
    TRONC,
    FRUIT,
    FEUILLE,
    FOUGERE,
    CHENE_VERT,
    HETRE_VERT,
    POMMIER,
    FLORAISON,
)

ECORCE = "e7d8c6"
AUBIER = "eed4a3"


def fibre(m, ligne, largeurs, ton, n, germe, deformation=0.06, base=False):
    """Tube au profil irrégulier. Transport du repère et arêtes lissées sans écraser les UV."""
    p = ligne
    axe = (p[1] - p[0]).normalized()
    u = X if abs(axe.x) < 0.8 else Z
    anneau = [(cos(tau * i / n), sin(tau * i / n)) for i in range(n)]
    arc = 0.0
    prev, n0, avant, ancien = [], [], [], 0.0
    # Échelle de la photo d'écorce sur un tronc de référence. Raccord sur la face arrière.
    repetition = max(1, round(max(largeurs) * tau * (2.03 if base else 2.92)))
    decal = germe % 0.99
    for j, c in enumerate(p):
        axe = (p[min(j + 1, len(p) - 1)] - p[max(0, j - 1)]).normalized()
        v = axe.cross(u).normalized()
        u = v.cross(axe)
        if j:
            arc += (p[j] - p[j - 1]).length
        r = largeurs[j]
        dr = largeurs[max(0, j - 1)] - largeurs[min(j + 1, len(p) - 1)]
        inclinaison = dr / max(0.001, (p[min(j + 1, len(p) - 1)] - p[max(0, j - 1)]).length)
        s = []
        norm = []
        teintes = []
        t0 = germe * 0.267 + j * 0.131
        for i, (a, b) in enumerate(anneau):
            t = tau * i / n
            nervure = sin(5.0 * t + t0) + 0.448 * cos(9.0 * t - t0) + 0.237 * sin(13 * t + 2.0 * t0)
            d = a * u + b * v
            dt = -b * u + a * v
            nervure *= deformation
            pied = base and j < 6
            lobes = max(0.0, cos(t * 6.0 + germe)) ** 1.7 if pied else 0.0
            bosse = lobes * 0.453 * max(0.0, 1.0 - j * 0.203)
            s.append(c + r * (1.0 + nervure + bosse) * d)
            norm.append(
                (
                    d
                    + axe * inclinaison
                    - dt * deformation * (2.47 * cos(5 * t + t0) - 1.51 * sin(9 * t - t0))
                ).normalized()
            )
            teintes.append(
                melange(ton, (1.0 + nervure * 0.464 + bosse * 0.56) * min(1.0, 0.62 + max(0.0, c.y) * 3.36))
            )
        if j:
            for i in range(n):
                suivant = (i + 1) % n
                a = i / n * repetition + decal
                b = (i + 1) / n * repetition + decal
                m.face(
                    (prev[i], prev[suivant], s[suivant], s[i]),
                    ton,
                    TRONC,
                    [(a, ancien), (b, ancien), (b, -arc * 3.47), (a, -arc * 3.47)],
                    tons=[avant[i], avant[suivant], teintes[suivant], teintes[i]],
                    normales=[n0[i], n0[suivant], norm[suivant], norm[i]],
                )
        prev, n0, avant, ancien = s, norm, teintes, -arc * 3.47
    m.face(prev, AUBIER, TRONC)


def chaton(m, attache, u, v, w, ton, espece, vent, pli):
    """Rameau courbe dont la naissance est fixée sur le bois."""
    pied = attache
    haut = pied + v
    travers = pied + v * 0.49 + w * pli
    if getattr(m, "fleurs", None) is not None:
        # Deux attaches mesurées sur la branche fleurie de la planche de ramures.
        for t, s in [(0.53, 0.57), (0.72, 0.364), (0.827, 0.605)]:
            p = travers.lerp(haut, (t - 0.49) / 0.51) + u * (s - 0.5)
            m.fleurs.append((p, w, vent * t))
    a = travers - u * 0.50
    b = travers + u * 0.50
    # Origine du pédoncule dans chacune des images d'une branche.
    f = (0.452, 0.329, 0.312, 0.286)[espece - CHENE_VERT] if espece >= CHENE_VERT else 0.49
    x = pied - u * f
    y = x + u
    m.face(
        [x, y, b, a],
        ton,
        espece,
        [(0, 1), (1, 1), (1, 0.51), (0, 0.51)],
        [0.0, 0.0, vent * 0.53, vent * 0.53],
    )
    m.face(
        [a, b, haut + u * 0.49, haut - u * 0.49],
        ton,
        espece,
        [(0, 0.51), (1, 0.51), (1.0, 0.0), (0.0, 0.0)],
        [vent * 0.53, vent * 0.53, vent, vent],
    )


def bouquets(m, q, d, r, typ, ton, rng, dense, fruit=False):
    """La cime est constituée de rameaux superposés dans les trois directions."""
    u = Y.cross(d).normalized()
    n = 9 if dense else 5
    for i in range(n):
        angle = i * 2.399 + rng.uniform(-0.236, 0.236)
        cote = cos(angle) * u + sin(angle) * d
        hauteur = rng.uniform(-0.42, 0.97)
        orientation = (cote + 0.365 * d + Y * hauteur).normalized()
        t = orientation.cross(Y if i % 3 else u).normalized()
        t = (t + Y * rng.uniform(-0.43, 0.39)).normalized()
        h = orientation.cross(t).normalized()
        taille = r * rng.uniform(0.984, 1.43)
        teinte = melange(ton, rng.uniform(0.755, 1.019) * (0.884 + 0.241 * hauteur))
        code = typ
        if typ == POMMIER and rng.random() < 0.111:
            code = FLORAISON
        if typ == CHENE_VERT and i % 3 == 0:
            code = HETRE_VERT
        if typ == HETRE_VERT and i % 4 == 0:
            code = CHENE_VERT
        if i % 3 == 0 and dense:
            # Au centre seulement, des grappes larges. On doit voir le ciel entre les couronnes.
            m.panneau(
                q + orientation * r * 0.197,
                t * r * 1.573,
                (Y + cote * 0.446) * r * 1.217,
                teinte,
                FEUILLE,
                0.021,
                True,
            )
        chaton(
            m,
            q,
            t * taille,
            orientation * (taille * 0.928),
            h,
            teinte,
            code,
            rng.uniform(0.008, 0.025),
            r * 0.144,
        )
    if fruit:
        for i in range(2):
            c = (
                q
                + (
                    u * rng.uniform(-0.155, 0.155)
                    + d * rng.uniform(0.0, 0.158)
                    - Y * rng.uniform(0.41, 0.70)
                )
                * r
            )
            m.fut(q, c, 0.0037, 0.0019, "7e622f", n=5, cap=False)
            m.boule(
                c - Y * 0.011,
                (0.0169, 0.0188, 0.0169),
                rng.choice(["ef3724", "cb2f20", "ff7b32"]),
                FRUIT,
                9,
                5,
            )


def racines(m, rayon, graine, rng):
    for i in range(8):
        u, _, v = rotation((tau * i - graine) / 8 + rng.uniform(-0.22, 0.19))
        depart = u * 0.032 + Y * rng.uniform(0.084, 0.159)
        cote = rng.uniform(-0.116, 0.123)
        longueur = rng.uniform(0.277, 0.545) * rayon
        a = 0.084 * u + Y * 0.114 + 0.017 * v
        b = 0.146 * u + Y * 0.038 + v * cote * 0.19
        c = 0.239 * u + Y * (0.008 + 0.014 * cos(7 * graine + i * 2.7)) + v * cote * 0.53
        d = u * longueur * 0.792 + Y * rng.uniform(-0.027, 0.011) + v * cote
        e = u * longueur - Y * 0.075 + v * cote * 1.343
        if longueur < 0.32:
            c = b.lerp(d, 0.49) - 0.009 * Y
        fibre(
            m,
            [depart, a, b, c, d, e],
            [0.061, 0.066, 0.053, 0.039, 0.016, 0.003],
            ECORCE,
            10,
            i + graine,
            0.074,
        )
        for s in (-1, 1):
            t = c + u * 0.078 + v * 0.061 * s
            t.y = 0.012
            fin = t + u * rng.uniform(0.076, 0.124) + v * (s * 0.105 + rng.uniform(-0.044, 0.044))
            fin.y = -0.055
            fibre(
                m,
                [c, t, t.lerp(fin, 0.586) + u * 0.033, fin],
                [0.021, 0.016, 0.009, 0.002],
                ECORCE,
                6,
                i * 1.61,
            )
        if (i + graine) % 3 == 0:
            pied = u * rng.uniform(0.137, 0.284)
            for j in range(3):
                t, _, k = rotation(j * 2.094)
                m.panneau(
                    pied + Y * 0.044, t * 0.164, (Y + 0.487 * k) * 0.139, "ecffbd", FOUGERE, 0.005, True
                )


def arbre(nom, hauteur, amplitude, tronc, depart, feuilles, teinte, graine, mat, fleurs=None):
    m = Lot("Modele_" + nom, groupe="Pépinière")
    m.fleurs = fleurs
    rng = random.Random(graine)
    fruit = feuilles == POMMIER
    # Un axe porteur légèrement torsadé, dont les racines s'effacent sous la prairie.
    niveau = hauteur - 0.391
    virage = rng.uniform(-0.147, 0.146)
    porte = []
    rayons = []

    def ligne(y):
        t = y / niveau
        x = virage * t * t + 0.052 * sin(5.58 * t) * t + 0.023 * sin(y * 4.83)
        z = 0.121 * t * sin(graine + 3.46 * t) + 0.013 * sin(y * 5.715)
        return X * x + Y * y + Z * z

    for y, r in [
        (-0.124, 1.685),
        (0.001, 1.443),
        (0.042, 1.26),
        (0.106, 1.102),
        (0.172, 1.006),
        (0.252, 0.946),
        (0.369, 0.923),
        (0.452, 0.982),
    ]:
        porte.append(ligne(y))
        rayons.append(r * tronc)
    for i in range(1, 17):
        t = i / 16
        y = 0.452 + (niveau - 0.452) * t
        porte.append(ligne(y))
        rayons.append(tronc * (0.956 - 0.893 * t**1.181 + 0.049 * sin(24.0 * t + graine)))
    fibre(m, porte, rayons, ECORCE, 24, graine, 0.064, True)
    racines(m, 0.535 if fleurs is not None else min(1.18, tronc / 0.087), graine, rng)
    for side in (-1, 1):
        u, _, v = rotation(graine * 0.38 + side * 1.622)
        y = rng.uniform(0.324, 0.621)
        if (graine + side * 2) % 7 not in (2, 4):
            continue
        p = ligne(y)
        fibre(
            m,
            [p, p + 0.073 * u + 0.014 * Y, p + 0.111 * u + 0.046 * Y, p + 0.118 * u + 0.056 * Y],
            [0.043, 0.034, 0.029, 0.025],
            ECORCE,
            9,
            graine * 0.397,
            0.055,
        )
        m.fut(p + 0.112 * u + 0.048 * Y, p + 0.119 * u + 0.057 * Y, 0.021, 0.019, AUBIER, TRONC, 15)
    couleur = teinte
    for j in range(14 if not fruit else 12):
        t = j / (13 if not fruit else 11)
        angle = j * 2.399 + graine + rng.uniform(-0.361, 0.297)
        u, _, v = rotation(angle)
        y = hauteur * (depart + 0.534 * t)
        p = ligne(y)
        direction = v * rng.uniform(-0.153, 0.179)
        longueur = amplitude * rng.uniform(0.513, 0.85) * (0.954 + 0.172 * sin(t * 4.265) - 0.615 * t**3.0)
        z = max(y + 0.21, niveau - (1.0 - t) ** 1.169 * hauteur * 0.318 + rng.uniform(-0.173, 0.094))
        z = min(z, hauteur - 0.185)
        q = p + u * longueur + direction
        q.y = z
        taille = (1.0 - t * 0.52) * tronc
        # Les premières branches portent le plus de charge.
        a = p.lerp(q, 0.255) + v * rng.uniform(-0.051, 0.051) + u * 0.047
        b = p.lerp(q, 0.436) + v * rng.uniform(-0.136, 0.081) - Y * rng.uniform(0.029, 0.092)
        c = p.lerp(q, 0.753) + Y * rng.uniform(-0.166, 0.021) + v * rng.uniform(0.057, 0.133)
        fibre(
            m,
            [p, a, b, b.lerp(c, 0.47) + 0.039 * u, c, q],
            [taille * k for k in (0.628, 0.563, 0.473, 0.315, 0.207, 0.057)],
            ECORCE,
            10 if j < 7 else 8,
            graine + j,
            0.067,
        )
        boucles = 3 if j % 3 != 0 else 4
        for k in range(boucles):
            main = 1 if (k + j) % 2 == 0 else -1
            r = [b, c, q, a][k]
            tige = (u * rng.uniform(0.12, 0.85) + v * main * rng.uniform(0.419, 0.953)).normalized()
            fin = r + tige * rng.uniform(0.131, 0.283) + Y * rng.uniform(0.054, 0.318)
            fin.y = min(fin.y, hauteur - 0.192 + rng.uniform(-0.244, 0.019))
            embranchement = r.lerp(fin, 0.52) + u * 0.046 - 0.047 * Y
            fibre(
                m,
                [r, embranchement, fin],
                [taille * 0.251, taille * 0.112, 0.0038],
                ECORCE,
                6,
                graine + k,
                0.052,
            )
            rayon = rng.uniform(0.212, 0.329) * amplitude
            if fruit:
                rayon *= 1.042
            dominante = melange(couleur, 0.659 + 0.46 * (fin.y / hauteur) ** 1.782)
            bouquets(m, fin, tige, rayon, feuilles, dominante, rng, True, fruit and k == 1)
            epine = embranchement + (u - 0.479 * tige) * rayon * 0.631 + Y * rng.uniform(-0.061, 0.12)
            fibre(m, [embranchement, epine], [0.008, 0.002], "b8a28b", 4, graine + j * 2.0)
            bouquets(m, epine, u, rayon * 0.779, feuilles, dominante, rng, False)
        bouquets(m, q, u, 0.272 * amplitude, feuilles, couleur, rng, True)
    bouquets(m, porte[-1], X, amplitude * 0.39, feuilles, couleur, rng, True)
    m.finir(mat)


def silhouette(mat, lointaine):
    """Deux couronnes ajourées, sans polyèdre central, y compris au survol."""
    nom = "Loin" if lointaine else "Bois"
    m = Lot("Modele_" + nom, groupe="Pépinière")
    rng = random.Random(30167)
    if lointaine:
        m.fut(-Y * 0.071, Y * 1.825, 0.091, 0.024, "75573c", n=5, cap=False)
    else:
        fibre(
            m,
            [-0.063 * Y, 0.228 * Y, 0.842 * Y, X * 0.054 + Y * 1.28, 1.861 * Y, 2.284 * Y],
            [0.13, 0.093, 0.083, 0.061, 0.036, 0.012],
            ECORCE,
            8,
            0.417,
        )
    for i in range(7 if lointaine else 10):
        u, _, v = rotation(i * 2.399)
        h = i / (6.0 if lointaine else 9.0)
        p = u * (0.61 - 0.41 * h**2.0) + Y * (1.576 + 0.82 * h + rng.uniform(-0.135, 0.059))
        r = rng.uniform(0.468, 0.651)
        if lointaine:
            # Deux surfaces obliques par bouquet, dont une lisible quand on passe au-dessus.
            m.panneau(p, v * r * 2.37, (Y - 0.171 * u) * r * 1.873, "fffee5", FEUILLE, 0.052)
            m.panneau(p + 0.084 * Y, u * r * 2.092, (v - 0.438 * Y) * r * 1.964, "e8ffe2", FEUILLE, 0.052)
        else:
            c = Y * (0.84 + 0.653 * h)
            b = c.lerp(p, 0.53) + v * 0.057
            fibre(m, [c, b, p], [0.049, 0.03, 0.008], ECORCE, 4, i * 0.57)
            for k in range(8):
                t, _, perp = rotation(i * 1.106 + k * 2.399)
                q = p + t * r * 0.541 + Y * r * rng.uniform(-0.365, 0.29)
                m.panneau(
                    q,
                    perp * 1.67 * r,
                    (Y + t * (0.275 if k % 2 else -0.694)) * 1.417 * r,
                    "e1ffdc",
                    FEUILLE,
                    0.026,
                )
                m.panneau(
                    q + 0.087 * Y, perp * r * 1.217, (t + 0.63 * Y) * 1.291 * r, "f1ffe3", CHENE_VERT, 0.036
                )
    m.finir(mat)


def bocage(mat):
    arbre("Chene", 2.525, 1.139, 0.104, 0.329, CHENE_VERT, "eef6d6", 215, mat)
    arbre("Hetre", 2.887, 0.957, 0.087, 0.367, HETRE_VERT, "f5ffdd", 132, mat)
    arbre("Pommier", 2.061, 1.046, 0.083, 0.257, POMMIER, "e8ffa7", 679, mat)
    arbre("Erable", 2.458, 0.965, 0.078, 0.297, HETRE_VERT, "f8e689", 452, mat)
    arbre("Charme", 2.91, 1.052, 0.101, 0.351, CHENE_VERT, "b9ead2", 728, mat)
    silhouette(mat, False)
    silhouette(mat, True)
