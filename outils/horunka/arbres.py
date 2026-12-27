"""Des arbres ramifiés à taille réelle, sans volume opaque derrière les feuilles.

Les variantes partagent le repère du plan. L'unité locale est le rayon de houppier.
L'écorce n'est pas appliquée au feuillage et les rameaux ne tournent pas avec l'œil.
"""

from math import cos, sin, tau
import random

from botanique import insertion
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
    CHENE_VERT,
    HETRE_VERT,
    POMMIER,
    FLORAISON,
)

ECORCE = "e7d8c6"
AUBIER = "eed4a3"


def fibre(m, ligne, largeurs, ton, n, germe, deformation=0.06, base=False, racine=False, attaches=()):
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
        if attaches and c.y < 0.452:
            # Au collet les coupes basses suivent le sol. Reprendre peu à peu
            # l'inclinaison de la tige sans replier les anneaux sur eux-mêmes.
            axe = Y.lerp(axe, max(0.0, (c.y - 0.117) / 0.335)).normalized()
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
            bosse = pente = sillon = 0.0
            if attaches and c.y < 0.452:
                for direction, force, hauteur in attaches:
                    profil = max(0.0, 1.0 - max(0.0, c.y) / hauteur)
                    alignement = max(0.0, d.dot(direction))
                    lobe = 0.657 * force * alignement**16
                    bosse += lobe * profil**2
                    pente += lobe * 2.0 * r * profil / hauteur
                    sillon += lobe * profil**2 * 11.0 * dt.dot(direction)
            elif base and j < 6:
                bosse = max(0.0, cos(t * 6.0 + germe)) ** 1.7 * 0.453 * max(0.0, 1.0 - j * 0.203)
            s.append(c + r * (1.0 + nervure + bosse) * d)
            norm.append(
                (
                    d
                    + axe * (inclinaison + pente)
                    - dt * sillon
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
                    vent=2.0 if racine else 1.0 if base else 0.0,
                    tons=[avant[i], avant[suivant], teintes[suivant], teintes[i]],
                    normales=[n0[i], n0[suivant], norm[suivant], norm[i]],
                )
        prev, n0, avant, ancien = s, norm, teintes, -arc * 3.47
    m.face(prev, AUBIER, TRONC, vent=2.0 if racine else 0.0)


def chaton(m, attache, u, v, w, ton, espece, vent, pli):
    """Rameau courbe dont la naissance est fixée sur le bois."""
    pied = attache
    haut = pied + v
    travers = pied + v * 0.49 + w * pli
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
    insertion(m, q, d, r, ton, dense)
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


def racines(m, rayon, graine, rng, tronc, ligne):
    """Contreforts, racines ligneuses et radicelles. Les extrémités rejoignent le vrai relief."""
    fin = random.Random(graine + 79643)

    def racine(points, passes, rayons, teinte, n, g):
        # Cubique avec les mêmes valeurs aux embranchements.
        courbe = []
        r = []
        for i in range(len(points) - 1):
            a = points[max(0, i - 1)]
            b, c = points[i : i + 2]
            d = points[min(i + 2, len(points) - 1)]
            for j in range(passes):
                t = j / passes
                courbe.append(
                    0.5
                    * (
                        2 * b
                        + (c - a) * t
                        + (2 * a - 5 * b + 4 * c - d) * t * t
                        + (3 * (b - c) + d - a) * t**3
                    )
                )
                r.append((1.0 - t) * rayons[i] + t * rayons[i + 1])
        fibre(m, courbe + [points[-1]], r + [rayons[-1]], teinte, n, g, 0.071, racine=True)

    # Les directions sont aussi utilisées pour sculpter l'assise continue
    # du tronc. La séparation du bois et de la terre varie sur chaque rayon.
    attaches = []
    for i in range(8):
        u, _, v = rotation((tau * i - graine) / 8 + rng.uniform(-0.22, 0.19))
        appui = rng.uniform(0.084, 0.159) / 0.141
        sinuosite = rng.uniform(-0.116, 0.123)
        etendue = rng.uniform(0.277, 0.545) * rayon
        hauteur = rng.uniform(-0.027, 0.011)
        principal = (i * 3 + graine) % 8
        force = fin.uniform(0.844, 1.109) * (1.0 if principal < 4 else 0.69 if principal < 6 else 0.39)
        hauteur_cote = tronc * (1.94 + appui) * fin.uniform(0.818, 1.219)
        attaches.append((u, force, hauteur_cote))
        longueur = max(2.81 * tronc, etendue * (0.878 + 0.315 * force))
        if rayon < 0.7:
            longueur = min(longueur, 0.279)
        largeur = tronc * force
        depart = ligne(1.48 * tronc) + u * (0.32 * tronc)
        a = ligne(0.721 * tronc) + u * tronc + v * (sinuosite * 0.11)
        b = u * min(1.79 * tronc, longueur * 0.479) + v * (sinuosite * 0.351)
        b.y = tronc * (0.14 + 0.091 * appui) * force
        c = u * min(2.49 * tronc, longueur * 0.65) + v * (sinuosite * 0.627)
        c.y = tronc * fin.uniform(-0.116, 0.164) * force
        d = u * longueur * 0.81 + v * (sinuosite + fin.uniform(-0.033, 0.019))
        d.y = hauteur - (0.014 if principal >= 5 else 0.0)
        e = u * longueur - Y * 0.038 + v * sinuosite * 1.247
        rayons = [largeur * w for w in (0.51, 0.571, 0.411, 0.247, 0.118, 0.017)]
        racine([depart, a, b, c, d, e], 3, rayons, ECORCE, 12, i + graine)
        for s in (-1, 1):
            # Conserver la séquence des tirages du houppier quelle que soit
            # la profondeur à laquelle une fourche disparaît sous la mousse.
            avant = rng.uniform(0.076, 0.124)
            ecart = rng.uniform(-0.044, 0.044)
            if principal >= 6 or (s == 1 and principal % 3 != 0):
                continue
            base = b if (i + s) % 3 == 0 else c
            masse = min(0.021, largeur * fin.uniform(0.134, 0.258))
            t = base + u * fin.uniform(0.031, 0.096) + v * fin.uniform(0.035, 0.103) * s
            t.y = masse * fin.uniform(-0.38, 0.37)
            q = t + u * avant + v * (s * 0.105 + ecart)
            q.y = -0.047
            k = t.lerp(q, fin.uniform(0.411, 0.69)) + u * fin.uniform(-0.016, 0.038)
            k.y = masse * fin.uniform(-0.784, 0.09)
            racine([base, t, k, q], 3, [masse * w for w in (1.03, 0.841, 0.4, 0.082)], ECORCE, 8, i * 1.61)
            if principal < 4:
                y = t + u * fin.uniform(-0.014, 0.078) + s * v * 0.054
                y.y = fin.uniform(-0.003, 0.004)
                z = y + u * 0.043 + s * v * fin.uniform(0.026, 0.079)
                z.y = -0.031
                racine([t, y, z], 2, [0.0069, 0.0041, 0.0007], "dec4a6", 6, i * 2.11 + s)
        if (i + graine) % 3 == 0:
            rng.uniform(0.137, 0.284)
    return attaches


def arbre(nom, hauteur, amplitude, tronc, depart, feuilles, teinte, graine, mat, fleurs=None):
    m = Lot("Modele_" + nom, groupe="Pépinière")
    m.fleurs = fleurs
    rng = random.Random(graine)
    fruit = feuilles == POMMIER
    # Un axe porteur légèrement torsadé, dont les racines s'effacent sous la prairie.
    niveau = hauteur - 0.391
    virage = rng.uniform(-0.147, 0.146)
    # La masse du houppier déporte le fût. Garder stables les pommiers et les
    # arbres de place, dont les pétales sont ancrés à leur géométrie.
    libre = not fruit and fleurs is None
    if libre:
        virage += 0.335 * cos(graine * 0.533)
    porte = []
    rayons = []

    def ligne(y):
        t = y / niveau
        x = virage * t * t + 0.052 * sin(5.58 * t) * t + 0.023 * sin(y * 4.83)
        z = 0.121 * t * sin(graine + 3.46 * t) + 0.013 * sin(y * 5.715)
        if libre:
            x += 0.071 * sin(7.23 * t + graine) * min(1.0, t * 4.5)
            z += 0.131 * sin(t * 5.746 + graine * 0.148) * min(1.0, t * 2.516)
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
    attaches = racines(
        m, 0.535 if fleurs is not None else min(1.18, tronc / 0.087), graine, rng, tronc, ligne
    )
    fibre(m, porte, rayons, ECORCE, 36, graine, 0.052, True, attaches=attaches)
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
    if libre:
        # Rameaux bas au bord des taches de lumière, indépendants du tirage de cime.
        tirage = random.Random(331 + graine)
        for j in range(1 + graine % 2):
            u, _, v = rotation(graine * 0.241 + j * 2.327)
            p = ligne(0.481 + 0.139 * j + 0.038 * sin(graine))
            q = p + u * 0.164 - v * 0.059 + Y * 0.033
            r = q + u * 0.259 + v * 0.083 + Y * 0.104
            fibre(m, [p, q, r], [tronc * 0.238, tronc * 0.111, 0.0048], ECORCE, 7, graine + j)
            for x in (-1, 1):
                a = r + v * x * 0.071 + u * 0.114 + Y * (0.087 if x < 0 else -0.039)
                fibre(m, [r, a], [0.006, 0.002], ECORCE, 5, graine + j + x * 0.17)
                bouquets(m, a, (u + v * 0.372 * x).normalized(), 0.119, feuilles, "bce690", tirage, False)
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


def jeune(mat):
    """Taillis à trois brins issus du même collet. Rayons des houppiers de 0,84 à 2,38 m."""
    m = Lot("Modele_Taillis", groupe="Pépinière")
    m.fleurs = None
    rng = random.Random(2776)
    for k in range(3):
        u, _, v = rotation(2.399 * k + 0.57)
        h = (2.51, 1.851, 1.43)[k]
        rond = (0.043, 0.032, 0.025)[k]
        s = (0.174, 0.396, 0.614)[k]

        def noeud(t):
            return u * (t * s + 0.043 * sin(7.0 * t)) + v * (0.063 * sin(t * 4.3) + 0.011 * t) + Y * (h * t)

        ligne = [noeud(j / 10) for j in range(-1, 11)]
        fibre(
            m,
            ligne,
            [rond * (1 - 0.902 * j / 10 + 1.23 * max(0.0, 0.21 - j / 10)) for j in range(-1, 11)],
            "efe6c5",
            10,
            k * 2.83,
            0.083,
            True,
        )
        for j in range(10 - k):
            t = 0.239 + 0.073 * j
            a, _, b = rotation(k * 1.76 + 2.399 * j)
            x = noeud(t)
            c = x + (a + 0.419 * u) * (0.213 + 0.058 * sin(k + j)) + Y * 0.089
            q = c + (a - 0.213 * b) * (0.317 - 0.195 * t) + Y * rng.uniform(0.081, 0.311)
            fibre(m, [x, c, q], [rond * 0.48, rond * 0.247, 0.003], "e1c09a", 5, j + 0.142)
            for main in (-1, 1):
                y = q + b * (0.137 * main) + a * 0.112 + Y * 0.102
                fibre(m, [q, y], [0.004, 0.0013], "a09264", 4, j + 0.441)
                typ = HETRE_VERT if (k + j) % 3 else CHENE_VERT
                ton = melange(("fbffd5", "aed872", "dce88f")[k], rng.uniform(0.69, 1.176))
                bouquets(
                    m,
                    y,
                    (a + b * 0.411 * main).normalized(),
                    rng.uniform(0.241, 0.382),
                    typ,
                    ton,
                    rng,
                    False,
                )
        bouquets(m, ligne[-1], u, 0.421, HETRE_VERT, "faf9af", rng, True)
    m.finir(mat)


def silhouette(mat, lointaine):
    """Deux couronnes ajourées, sans polyèdre central, y compris au survol."""
    nom = "Loin" if lointaine else "Bois"
    m = Lot("Modele_" + nom, groupe="Pépinière")
    rng = random.Random(30167)
    if lointaine:
        m.fut(-Y * 0.071, Y * 1.825 + X * 0.074, 0.093, 0.024, "534434", n=5, cap=False)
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
        p += X * (0.14 * h - 0.037) + Z * (0.113 * sin(i + 0.44))
        r = rng.uniform(0.468, 0.651)
        if lointaine:
            # Deux surfaces obliques par bouquet, dont une lisible quand on passe au-dessus.
            m.panneau(p, v * r * 2.37, (Y - 0.171 * u) * r * 1.873, "ccedc8", FEUILLE, 0.052)
            m.panneau(p + 0.084 * Y, u * r * 2.092, (v - 0.438 * Y) * r * 1.964, "b4dbbc", FEUILLE, 0.052)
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
                    "c5f6c1" if k % 3 else "bce3ad",
                    (HETRE_VERT, CHENE_VERT, FEUILLE)[k % 3],
                    0.026,
                )
                m.panneau(
                    q + 0.087 * Y,
                    perp * r * 1.217,
                    (t + 0.63 * Y) * 1.291 * r,
                    "d8ffbb",
                    FEUILLE if k % 4 == 0 else CHENE_VERT,
                    0.036,
                )
    m.finir(mat)


def bocage(mat):
    arbre("Chene", 2.525, 1.139, 0.104, 0.329, CHENE_VERT, "eef6d6", 215, mat)
    arbre("Hetre", 2.887, 0.957, 0.087, 0.367, HETRE_VERT, "f5ffdd", 132, mat)
    arbre("Pommier", 2.061, 1.046, 0.083, 0.257, POMMIER, "e8ffa7", 679, mat)
    arbre("Erable", 2.458, 0.965, 0.078, 0.297, HETRE_VERT, "f8e689", 452, mat)
    arbre("Charme", 2.91, 1.052, 0.101, 0.351, CHENE_VERT, "b9ead2", 728, mat)
    jeune(mat)
    silhouette(mat, False)
    silhouette(mat, True)
