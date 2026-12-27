"""Petites formes vivantes. Les deux peaux et la tranche partagent le même contour.

Le pétiole suit +d. La longueur, la demi-largeur et la cambrure restent dans les
unités de la plante. UV.x décrit la largeur autour de la nervure, UV.y sa longueur.
La surface est fermée, même pour les modèles simplifiés à six sommets.
"""

from functools import lru_cache
from math import cos, sin, pi, tau
import random

from maillage import (
    Lot,
    Y,
    X,
    Z,
    LIMBE,
    PETALE,
    PLEIN,
    BLANC,
    melange,
    rgb,
    rotation,
    LIERRE,
    GLYCINE,
    LUPIN,
    FLEUR,
    FLEURS_SAUVAGES,
    BRANCHE,
    FLORAISON,
)
from instances import Serie


def limbe(m, p, d, n, largeur, ton, forme="ovale", niveau=2, pli=0.216, cambre=0.107, tour=0.24, mat=LIMBE):
    """Deux côtés soudés le long d'une lèvre. Les lobes changent le vrai contour."""
    axe = d.normalized()
    if abs(axe.dot(n.normalized())) > 0.987:
        n = X if abs(axe.x) < 0.75 else Z
    travers = axe.cross(n).normalized()
    haut = travers.cross(axe)
    longueur = d.length
    if niveau == 0:
        # Deux éventails de triangles soudés. Conserver la courbe, la largeur
        # et le relief de l'arête au lieu d'une silhouette en losange.
        profil = [(0.0, 0.0), (0.154, 0.63), (0.381, 1.0), (0.658, 0.851), (0.849, 0.438), (1.0, 0.0)]
        if forme == "petale":
            profil = [(0.0, 0.0), (0.28, 0.513), (0.55, 0.948), (0.776, 1.0), (0.94, 0.671), (1.0, 0.0)]
        elif forme == "coeur":
            profil = [(0.0, 0.0), (0.117, 0.874), (0.247, 1.0), (0.562, 0.786), (0.879, 0.236), (1.0, 0.0)]
        elif forme == "chene":
            profil = [
                (0.0, 0.0),
                (0.129, 0.437),
                (0.236, 0.374),
                (0.37, 0.747),
                (0.431, 0.521),
                (0.572, 1.0),
                (0.686, 0.638),
                (0.797, 0.836),
                (0.884, 0.387),
                (0.954, 0.46),
                (1.0, 0.0),
            ]
        rang = [(t, -k) for t, k in profil] + [(t, k) for t, k in profil[-2:0:-1]]
        points = []
        for t, k in rang:
            pente = (0.413 - 0.732 * t) * cambre
            levre = (0.083 + 0.89 * pli + tour * (t - 0.5) * k) * largeur * abs(k)
            point = p + d * t + travers * k * largeur + haut * (sin(pi * t) * cambre * longueur + levre)
            normale = (haut + travers * (-k * pli + 0.37 * tour * t) - axe * pente).normalized()
            points.append((point, normale, (0.5 + 0.5 * k, t), 0.634 + 0.571 * t + 0.173 * abs(k)))
        a = p + d * 0.474 + haut * cambre * longueur
        for sens in (1, -1):
            o = a + haut * (0.027 if sens > 0 else -0.046) * largeur
            for j in range(len(points)):
                r = points[(j + sens) % len(points)]
                s = points[j]
                m.face(
                    [r[0], s[0], o],
                    mat=mat,
                    uv=[r[2], s[2], (0.5, 0.474)],
                    tons=[melange(ton, k * (0.936 + 0.064 * sens)) for k in (r[3], s[3], 0.997)],
                    normales=[r[1] * sens, s[1] * sens, haut * sens],
                )
        return
    if forme == "chene" and niveau > 1:
        profil = [
            (0.0, 0.049),
            (0.113, 0.392),
            (0.189, 0.514),
            (0.247, 0.321),
            (0.334, 0.787),
            (0.4, 0.826),
            (0.459, 0.553),
            (0.547, 1.0),
            (0.634, 0.927),
            (0.691, 0.588),
            (0.757, 0.87),
            (0.839, 0.712),
            (0.858, 0.419),
            (0.917, 0.479),
            (0.98, 0.284),
            (1.0, 0.04),
        ]
    elif forme == "coeur" and niveau > 1:
        profil = [
            (0.0, 0.067),
            (0.012, 0.664),
            (0.103, 0.926),
            (0.195, 1.0),
            (0.317, 0.989),
            (0.51, 0.817),
            (0.677, 0.616),
            (0.89, 0.189),
            (1.0, 0.012),
        ]
    elif forme == "petale":
        profil = [
            (0.0, 0.116),
            (0.252, 0.51),
            (0.526, 0.954),
            (0.731, 1.0),
            (0.894, 0.834),
            (0.969, 0.473),
            (1.0, 0.147),
        ]
    elif niveau > 1:
        profil = [
            (0.0, 0.038),
            (0.129, 0.437),
            (0.246, 0.803),
            (0.384, 0.952),
            (0.472, 1.0),
            (0.69, 0.792),
            (0.84, 0.461),
            (0.948, 0.167),
            (1.0, 0.019),
        ]
    else:
        profil = [
            (0.0, 0.057),
            (0.158, 0.62),
            (0.361, 0.976),
            (0.543, 0.919),
            (0.738, 0.64),
            (0.879, 0.294),
            (1.0, 0.019),
        ]
    if niveau > 1:
        # Reserrer le profil au collet et introduire une dentelure fine et irrégulière.
        intermediaires = []
        for i, (t, k) in enumerate(profil[:-1]):
            u, v = profil[i + 1]
            t0, k0 = profil[max(0, i - 1)]
            t1, k1 = profil[min(i + 2, len(profil) - 1)]
            galbe = 0.5 * (k + v) + 0.073 * (k + v - k0 - k1)
            epine = 0.021 * galbe * sin(pi * (t + u) * 0.5) * (0.91 + 0.42 * cos(i * 7.2))
            intermediaires.extend([(t, k), ((t + u) * 0.5, max(0.016, galbe + epine))])
        profil = intermediaires + [profil[-1]]
    epaisseur = longueur * (0.0102 if mat == PETALE else 0.0057)
    precedent = None
    for j, (t, k) in enumerate(profil):
        inclinaison = tour * t * (t + 0.073)
        h = haut * cos(inclinaison) - travers * sin(inclinaison)
        b = travers * cos(inclinaison) + haut * sin(inclinaison)
        centre = (
            p + t * d + h * (sin(pi * t) * cambre * longueur) + b * (longueur * 0.044 * sin(t * 4.74) * t)
        )
        rayon = k * largeur
        bord = h * (pli + 0.058 * sin(21.0 * t + tour * 11.0) + 0.049 * cos(31.0 * t)) * rayon
        gauche = centre - b * rayon * (1.0 + 0.117 * sin(4.271 * t)) + bord
        droite = centre + b * rayon * (0.97 - 0.102 * cos(t * 5.49)) + bord + h * 0.026 * rayon
        a = h * epaisseur * 0.5
        points = [gauche + a, centre + a * 1.35, droite + a, droite - a, centre - a * 1.35, gauche - a]
        uvs = [(0.5 + u * 0.5 * k, t) for u in (-1, 0, 1, 1, 0, -1)]
        intensite = 0.56 + 0.57 * t + 0.176 * sin(pi * t)
        teintes = [melange(ton, intensite * v) for v in (1.095, 0.914, 1.014, 0.879, 0.83, 0.873)]
        tangent = axe + h * (pi * cambre * cos(pi * t))
        normale = b.cross(tangent).normalized()
        normales = [
            (normale + b * (pli + tour * t * 0.172)).normalized(),
            normale,
            (normale - b * pli).normalized(),
        ]
        normales += [-a for a in normales[::-1]]
        if precedent:
            pp, pu, pn, pc = precedent
            for i in range(6):
                f = (i + 1) % 6
                m.face(
                    [pp[i], pp[f], points[f], points[i]],
                    mat=mat,
                    uv=[pu[i], pu[f], uvs[f], uvs[i]],
                    tons=[pc[i], pc[f], teintes[f], teintes[i]],
                    normales=[pn[i], pn[f], normales[f], normales[i]] if i not in (2, 5) else None,
                )
        if not j or j == len(profil) - 1:
            ids = [0, 5, 4, 1] if not j else [0, 1, 4, 5]
            for a0 in (ids, [1 if u == 0 else 4 if u == 5 else 3 if u == 4 else 2 for u in ids]):
                m.face([points[i] for i in a0], ton, mat, uv=[uvs[i] for i in a0])
        precedent = (points, uvs, normales, teintes)


PRES = ("588634", "8fa842", "70a32e", "a1bc38", "4f8e44")
TIGE = "618238"


def etendard(m, p, u, h, taille, ouverture, petite=False):
    """Fleur de papilionacée. Étendard dressé, ailes latérales, carène claire."""
    v = u.cross(h).normalized()
    e = taille
    a = u * e
    b = h * e
    limbe(
        m,
        p,
        b * (1.33 - 0.325 * ouverture) + a * (0.76 * ouverture + 0.15),
        u,
        e * 0.59,
        "ffe4ff",
        "petale",
        0 if petite else 1,
        0.33,
        -0.173,
        -0.147,
        PETALE,
    )
    if petite:
        return
    for s in (-1, 1):
        limbe(
            m,
            p,
            a * (0.876 + ouverture * 0.212) + b * (0.632 - 0.578 * ouverture) + v * s * e * 0.334,
            h * 0.523 + v * s * 0.84,
            e * 0.32,
            "e5b3e4",
            "petale",
            0,
            0.66,
            0.242,
            0.11,
            PETALE,
        )
    m.fut(p + 0.17 * b, p + a * 0.941 + 0.239 * b, e * 0.23, e * 0.15, "ffeda2", PLEIN, 5)


def lupin(m, loin):
    rng = random.Random(43496)

    def axe(t):
        return Y * t + X * (t * t * 0.1 + 0.041 * sin(t * 4.12)) + Z * 0.061 * t * sin(t * 3.1)

    m.courbe(
        [axe(j / 12) for j in range(13)],
        [0.0093 - 0.000533 * j for j in range(13)],
        TIGE,
        PLEIN,
        5 if loin else 9,
    )
    for k in range(4 if loin else 8):
        t = 0.061 + k * (0.097 if loin else 0.052)
        u, _, v = rotation(k * 2.3996)
        o = axe(t)
        q = o + u * (0.128 - 0.121 * t) + Y * 0.099
        m.fut(o, q, 0.0049, 0.00275, "93ac43", PLEIN, n=4)
        for j in range(7):
            a, _, b = rotation(k * 2.3996 - 1.773 + j * 0.591)
            r = (0.101 + 0.088 * sin(pi * j / 6)) * (1.18 - 0.913 * t)
            limbe(
                m,
                q,
                a * r + Y * (r * (0.447 + 0.114 * sin(j)) - 0.025),
                Y + v * 0.214,
                0.0197,
                rng.choice(PRES),
                niveau=0 if loin else 1,
                pli=0.427,
                cambre=0.158,
                tour=rng.uniform(-0.45, 0.48),
            )
    n = 39 if loin else 79
    for i in range(n):
        t = i / n
        u, _, v = rotation(i * 2.39996 + 0.058 * sin(11 * t))
        q = axe(0.468 + t * 0.532)
        e = 0.042 * (1.0 - t**2.63 * 0.721)
        p = q + u * e * 0.453
        if not loin:
            m.fut(q, p, 0.0064, 0.0042, "8baa3e", PLEIN, 4)
        etendard(m, p, u, Y, e * (1.64 if loin else 1.0), 1.0 - t * t, loin)


def fleur_glycine(m, p, u, e, t, phase, loin):
    """Le haut de la grappe est épanoui, la pointe porte encore des boutons."""
    # Y est orienté vers le bas. Le pédicelle incline la fleur entière.
    v = u.cross(Y).normalized()
    chute = 0.21 + 0.93 * t**3 + 0.127 * cos(phase)
    axe = u * cos(chute) + Y * sin(chute)
    haut = -Y * cos(chute) + u * sin(chute)
    ouvert = 1.0 - t**4
    a = axe * e
    b = haut * e
    q = p + a * (0.694 + 0.21 * sin(phase * 2.8)) + b * (0.12 + 0.134 * cos(phase))
    if not loin:
        m.fut(p, q - a * 0.144, e * 0.046, e * 0.034, TIGE, PLEIN, 4, False)
        m.fut(q - a * 0.17, q + a * 0.09, e * 0.055, e * 0.149, "8c6384", PLEIN, 5, False)
    else:
        q = p + a * 0.213
    if t >= 0.874:
        # Deux pétales imbriqués autour de l'axe du bouton.
        for s in (-1, 1):
            limbe(
                m,
                q,
                a * 0.983,
                haut * s,
                e * 0.334,
                "cd9dea",
                "petale",
                0,
                -0.472,
                0.197,
                0.244 * s,
                PETALE,
            )
        return
    # La lèvre haute se recourbe au-dessus des ailes, avec un creux
    # axial et un décalage d'une corolle à la suivante.
    limbe(
        m,
        q,
        b * (0.462 + 0.476 * ouvert) + a * (1.01 - 0.664 * ouvert) + v * (e * 0.082 * sin(phase)),
        axe,
        e * (0.483 + 0.218 * ouvert),
        "fff7fe",
        "petale",
        0 if loin else 1,
        -0.253,
        0.237,
        0.39 * sin(phase),
        PETALE,
    )
    if loin:
        limbe(
            m, q, a * 1.127 - b * 0.42, haut, e * 0.593, "c593df", "petale", 0, 0.579, -0.18, 0.235, PETALE
        )
        return
    for s in (-1, 1):
        biais = v * (s * e * (0.228 + 0.159 * ouvert))
        limbe(
            m,
            q,
            a * (0.887 + s * 0.079 * sin(phase)) - b * 0.352 + biais,
            v * s + haut * 0.74,
            e * 0.361,
            "bd8cd4",
            "petale",
            0,
            -0.394,
            0.188,
            0.192 * s,
            PETALE,
        )
    # La carène plus claire émerge entre les deux ailes.
    limbe(
        m,
        q + b * 0.087,
        a * 1.064 - b * 0.166,
        haut,
        e * 0.268,
        "ffe2ff",
        "petale",
        0,
        0.625,
        -0.086,
        0.097,
        PETALE,
    )


def grimpante(m, fleurie, loin):
    """+Y local va du point d'attache aux extrémités, y compris vers le bas."""
    rng = random.Random(1414 if fleurie else 4362)
    for bras in range(3):
        part = bras - 1
        direction = X * part + Z * (0.306 if bras != 1 else -0.71)
        hauteur = (0.706, 1.0, 0.844)[bras]

        def tige(t):
            ondulation = (1.0 - cos(5.83 * t)) * 0.033
            return (
                t * (direction * 0.283 + Y * hauteur) + X * ondulation + Z * sin(t * 7.7 + bras) * t * 0.076
            )

        m.courbe(
            [tige(j * 0.1) for j in range(11)],
            [0.009 - 0.00068 * j for j in range(11)],
            "6e803c",
            PLEIN,
            4 if loin else 6,
        )
        n = 6 if loin else 12
        if fleurie:
            n = 5 if loin else 8
        for i in range(n):
            t = 0.11 + 0.849 * (i / n) * (0.49 if fleurie else 1.0)
            u, _, v = rotation(i * 2.398 + bras)
            a = tige(t)
            q = a + u * 0.046
            m.fut(a, q, 0.004, 0.0021, TIGE, PLEIN, 4, True)
            d = (0.209 + 0.033 * cos(19.0 * t)) * (1.187 if loin else 1.0) * (1.0 - t * 0.476)
            limbe(
                m,
                q,
                d * (u + (0.297 + 0.33 * t) * Y),
                u * 0.51 - Y + v * 0.431,
                d * (0.311 if fleurie else 0.53),
                rng.choice(PRES),
                "ovale" if fleurie else "coeur",
                0 if loin else 2,
                0.287,
                0.227,
                0.28 * sin(23.0 * t),
            )
        if not fleurie:
            continue
        n = 13 if loin else 27
        for i in range(n):
            t = i / n
            phase = i * 2.399 + bras * 1.88
            u, _, _ = rotation(phase + 0.196 * sin(i * 1.873))
            q = tige(0.297 + t * 0.703)
            e = (0.071 - 0.037 * t * t) * (0.93 + 0.107 * cos(phase * 2.36))
            fleur_glycine(m, q, u, e * (1.43 if loin else 1.0), t, phase, loin)


def corolle(m, o, h, e, n, loin):
    direction = h.normalized()
    b = Z if abs(direction.z) < 0.87 else X
    b = direction.cross(b).normalized()
    c = b.cross(direction)
    for i in range(n):
        a = tau * i / n
        u = cos(a) * b + sin(a) * c
        limbe(
            m,
            o,
            e * (u + direction * (0.32 + 0.18 * cos(a * 7.41))),
            direction,
            e * (0.646 if n <= 6 else 0.378),
            "fff4fa",
            "petale",
            0 if loin else 1,
            0.386,
            -0.138,
            0.32,
            PETALE,
        )
    sommet = o + direction * e * 0.157
    m.boule(sommet, (e * 0.304, e * 0.266, e * 0.304), "ffb52e", PLEIN, 5 if loin else 9, 3 if loin else 5)
    if not loin:
        for i in range(9):
            u, v, _ = rotation(i * 2.399)
            p = sommet + u * e * 0.26
            m.fut(p, p + direction * e * (0.197 + 0.079 * sin(i)), e * 0.057, e * 0.039, "ffe07e", PLEIN, 4)


def floraison(m, loin):
    for i in range(3):
        u, _, v = rotation(i * 2.399)
        p = Y * 0.036
        q = p + u * 0.323 + Y * (0.786 + 0.115 * cos(i * 4.73))
        m.courbe(
            [p * 0.0, p + Y * 0.24 + u * 0.058, q * 0.754 - v * 0.041, q],
            [0.011, 0.008, 0.006, 0.003],
            "6f8c34",
            PLEIN,
            4 if loin else 6,
        )
        for j in range(2 if loin else 4):
            a, _, b = rotation(j * 2.399 + i)
            o = (p + Y * 0.24 + u * 0.058).lerp(q * 0.754 - v * 0.041, j * 0.272)
            limbe(m, o, a * 0.297 + Y * 0.078, Y + b * 0.236, 0.088, PRES[j], niveau=0 if loin else 1)
        corolle(m, q, Y + u * 0.673, 0.172 + 0.036 * sin(i), 6 if i != 1 else 9, loin)


def feuillu(m, loin):
    rng = random.Random(274333)
    for i in range(3):
        u, _, v = rotation(i * 2.399)
        p = u * 0.066 + Y * 0.271
        q = Y * (0.696 + 0.163 * sin(i * 3.721)) + u * 0.326
        m.courbe([-Y * 0.031, p, q], [0.018, 0.011, 0.003], TIGE, PLEIN, 4)
        n = 4 if loin else 7
        for j in range(n):
            a, _, b = rotation(j * 2.399 + i)
            o = p.lerp(q, j / n)
            limbe(
                m,
                o,
                a * 0.217 + u * 0.058 + Y * (0.119 + j * 0.016),
                Y + b * 0.396,
                0.109 * (1.27 if loin else 1.0),
                rng.choice(PRES),
                niveau=0 if loin else 1,
                tour=0.513 * sin(i * 3 + j * 0.87),
            )


# Les quatre coins des massifs de la première étude gardent la largeur utile,
# la direction, le point de pousse et la cote du support. Aucun de ces carrés
# ne part dans les GLB. Les plantes sont plantées dans le repère du terrain.
PLANTATIONS = []
MODELES = {
    "Lupin": lupin,
    "Anemone": floraison,
    "Ronce": feuillu,
    "Lierre": lambda m, f: grimpante(m, False, f),
    "Glycine": lambda m, f: grimpante(m, True, f),
}
PETALES = {
    "Lupin": ("a164ef", "9b69f5", "8658cd", "e883f7", "9871cd", "efa6d2", "7a63da"),
    "Glycine": ("9164db", "8055cf", "d9acfa", "ad87e6", "8963df", "9a69d6"),
    "Anemone": ("ff6145", "fff5cc", "eb5261", "ff2e22", "689bf9", "ffef9e", "fdf6e4", "ff8880"),
}


def pousse(lot, points, mat, ton):
    a, b, c, d = [lot.monde(p) for p in points]
    base, tete = (a + b) * 0.5, (c + d) * 0.5
    typ = {
        LUPIN: "Lupin",
        GLYCINE: "Glycine",
        LIERRE: "Lierre",
        FLEUR: "Anemone",
        FLEURS_SAUVAGES: "Anemone",
    }.get(mat, "Ronce")
    suspendu = typ in ("Lierre", "Glycine")
    if suspendu and tete.y > base.y:
        base, tete = tete, base
    if not suspendu and tete.y < base.y:
        base, tete = tete, base
    # Une majorité des rameaux du toit de la treille partent du sarment
    # et retombent vers la promenade. Leur centre est très proche du bois.
    if "Jardin_Treille" in lot.nom and not suspendu:
        base = (base + tete) * 0.5 + Y * 0.113
    longueur = tete - base
    largeur = b - a
    if mat == BRANCHE and longueur.length > 0.011:
        longueur *= 0.942
    if mat == FLORAISON and len(PLANTATIONS) % 4 == 0:
        typ = "Anemone"
    PLANTATIONS.append((base, largeur, longueur, typ, ton))


def prototype(nom):
    return Lot("Modele_Bota" + nom, groupe="Pépinière")


def installer(mat, depot):
    feuillages(mat, depot)
    sol(mat)
    for nom, modele in MODELES.items():
        for loin in (True, False):
            m = prototype(nom + ("Loin" if loin else ""))
            modele(m, loin)
            m.finir(mat)
    groupes = {}
    rng = random.Random(92034)
    for p, a, b, nom, ton in PLANTATIONS:
        # Regrouper les instances par secteurs, en conservant la même plante aux
        # deux niveaux de détail. Une teinte indépendante par tige, commune aux pétales.
        s = b.length
        if s < 0.003 or a.length < 0.003:
            raise ValueError(f"Appui de plante sans dimension pour {nom}")
        vertical = b / s
        if abs(a.normalized().dot(vertical)) > 0.985:
            a = (X if abs(vertical.x) < 0.85 else Z) * a.length
        avant = a.cross(vertical).normalized()
        droite = vertical.cross(avant)
        t = rng.uniform(-0.384, 0.384)
        if nom in ("Lupin", "Anemone"):
            t = rng.uniform(0.0, tau)
        x = (droite * cos(t) + avant * sin(t)) * a.length
        z = (-droite * sin(t) + avant * cos(t)) * min(a.length, s) * rng.uniform(0.743, 1.036)
        if nom == "Lupin":
            b *= rng.uniform(1.013, 1.379)
            x *= 1.433
            z *= 1.392
        if nom == "Anemone":
            x *= 0.711
            z *= 0.711
        uid = (int(p.x // 8), int(p.z // 8), nom)
        if uid not in groupes:
            groupes[uid] = Serie(depot, "Bota" + nom, "Jardin_%d_%d" % uid[:2], "plantation")
        couleur = rgb(rng.choice(PETALES.get(nom, [BLANC])))
        feuillage = melange(ton, rng.uniform(0.739, 1.207))
        groupes[uid].poser(p, x, b, z, feuillage, (*couleur, rng.random()))
    print("Plantations", len(PLANTATIONS), "en", len(groupes), "lots")
    PLANTATIONS.clear()


RAMEAUX = {
    "Chene": ("Chene", 275),
    "Hetre": ("Hetre", 912),
    "Pommier": ("Fruitier", 781),
    "Erable": ("Hetre", 912),
    "Charme": ("Chene", 275),
    "Tilleul": ("Cordiforme", 467),
    "Aubepine": ("Fruitier", 781),
    "Taillis": ("Hetre", 912),
}
BOUQUETS = {}


def insertion(m, q, d, r, teinte, dense):
    """Enregistrer une seule transformation par extrémité de branche, dans son repère."""
    espece = m.nom.removeprefix("Modele_")
    table = BOUQUETS.setdefault(espece, [])
    u = d.normalized()
    w = u.cross(Y).normalized()
    theta = 0.412 * sin(len(table) * 4.117)
    a = u * cos(theta) + w * sin(theta)
    c = a.cross(Y)
    # Incliner le bouquet, tout en gardant un centre commun au modèle lointain.
    beta = 0.366 * sin(len(table) * 6.783)
    b = Y * cos(beta) - a * sin(beta)
    a = a * cos(beta) + Y * sin(beta)
    s = r * (1.021 if dense else 0.931)
    table.append((q, a * s, b * s, c * (s * (1.018 if dense else 0.867)), teinte))
    if m.fleurs is not None:
        # Deux grappes de petites fleurs sur chaque brin et une en pointe.
        for point, direction in attaches(*RAMEAUX[espece]):

            def local(p):
                return (a * p.x + b * p.y + c * p.z) * s

            m.fleurs.append((q + local(point), local(direction).normalized(), point.length * s * 0.052))


@lru_cache(maxsize=4)
def attaches(forme, graine):
    return articulations(forme, graine, positions=True)


def articulations(forme, graine, positions=False, m=None, loin=False):
    """Cinq pousses secondaires, ramifications alternes, feuilles portées par un pétiole."""
    rng = random.Random(graine)
    teintes = {
        "Chene": ("77a32d", "879d29", "6a9726", "92ac45", "5f9334", "739a30", "9ba93f"),
        "Hetre": ("92b136", "7fa93b", "77a944", "689537", "a9c74a", "6e9928", "89b333"),
        "Fruitier": ("749b39", "91b433", "67a441", "90af3f", "73923c", "99bd33", "6b9b50"),
        "Cordiforme": ("6f9232", "adc849", "72aa38", "9bbc34", "bad360", "89ad42", "6d992b"),
    }
    structure = {
        "Chene": ("chene", 0.326),
        "Hetre": ("ovale", 0.281),
        "Fruitier": ("ovale", 0.329),
        "Cordiforme": ("coeur", 0.431),
    }
    style, largeur = structure[forme]
    fleurs = []
    for j in range(6):
        u, _, v = rotation(2.399963 * j + rng.uniform(-0.261, 0.184))
        depart = Y * 0.0
        f = (u + X * 0.296 + Y * (0.84 - 0.227 * j + rng.uniform(-0.251, 0.219))).normalized()
        fin = f * rng.uniform(0.782, 1.161)
        a = fin * 0.34 + Y * 0.078 - v * 0.041
        b = fin * 0.614 + Y * 0.089 + v * 0.039
        ligne = [depart, a, b, fin]
        if m:
            m.courbe(ligne, [0.012, 0.0091, 0.0059, 0.0019], "6f5330", PLEIN, 4 if loin else 7, lisser=True)
        for k in range(3):
            s = -1.0 if (k + j) % 2 else 1.0
            o = ligne[k + 1]
            haut = rng.uniform(-0.188, 0.387)
            dir = (f * 0.431 + v * s * 0.676 + Y * haut + u * 0.32).normalized() if k < 2 else f
            pointe = o + dir * (0.418 if k == 0 else 0.312 if k == 1 else 0.141)
            milieu = o.lerp(pointe, 0.464) + Y * 0.037
            if m:
                m.courbe(
                    [o, milieu, pointe],
                    [0.0056, 0.0042, 0.0016],
                    "82673d",
                    PLEIN,
                    3 if loin else 5,
                    lisser=True,
                )
            if positions:
                fleurs.append((pointe, dir))
                if k == 0:
                    fleurs.append((milieu, dir))
            cote = Y.cross(dir).normalized()
            for h in range(5 if k < 2 else 4):
                parite = -1.0 if h % 2 else 1.0
                t = h / (4.0 if k < 2 else 3.0)
                p = o.lerp(milieu, t * 2.0) if t < 0.5 else milieu.lerp(pointe, (t - 0.5) * 2.0)
                biais = cote * parite * (0.21 if t == 1.0 else rng.uniform(0.719, 1.254))
                lance = (dir * (0.36 + t * 0.627) + biais + Y * rng.uniform(-0.623, 0.454)).normalized()
                longueur = rng.uniform(0.134, 0.291) * (1.14 - 0.263 * t)
                angle = rng.uniform(-0.68, 0.64)
                q = p + lance * longueur * 0.142
                n = Y + cote * (0.512 * angle) + f * rng.uniform(-0.221, 0.616)
                ton = rng.choice(teintes[forme])
                face = rng.uniform(0.166, 0.397)
                cambre = rng.uniform(0.061, 0.227)
                if m:
                    if not loin:
                        m.courbe([p, q], [0.0026, 0.0016], "9a9c49", PLEIN, 4, lisser=True)
                    limbe(
                        m,
                        p if loin else q,
                        lance * longueur * (1.117 if loin else 0.919),
                        n,
                        longueur * largeur * (1.057 if loin else 1.0),
                        ton,
                        style,
                        0 if loin else 2,
                        face,
                        cambre,
                        angle,
                    )
    return fleurs


def feuillages(mat, depot):
    for forme, graine in sorted(set(RAMEAUX.values())):
        for loin in (True, False):
            m = prototype("Brin" + forme + ("Loin" if loin else ""))
            articulations(forme, graine, m=m, loin=loin)
            m.finir(mat)
    for nom, table in BOUQUETS.items():
        nom_modele = "BotaBrin" + RAMEAUX[nom][0]
        lot = Serie(depot, nom_modele, nom, "ramure")
        hauteur = max(p.y for p, *_ in table)
        for i, (p, u, v, w, ton) in enumerate(table):
            lot.poser(p, u, v, w, ton, (p.y / hauteur, 0.5 + 0.48 * sin(i * 2.39), 0.0, 0.0))
    BOUQUETS.clear()


def massif(m, loin):
    """Un buisson en éventail. Les pousses partagent leurs extrémités d'un niveau à l'autre."""
    rng = random.Random(28619)
    for k in range(15):
        u, _, v = rotation(k * 2.399963)
        t = (k / 15) ** 0.721
        bas = Y * -0.069 + u * 0.091
        a = u * (0.123 + 0.136 * t) + Y * 0.184
        b = u * (0.178 + 0.333 * t) + Y * (0.527 - 0.177 * t)
        p = (
            u * (0.128 + 0.568 * t)
            + v * rng.uniform(-0.136, 0.193)
            + Y * (1.106 - 0.522 * t + rng.uniform(-0.16, 0.128))
        )
        m.courbe([bas, a, b, p], [0.032, 0.021, 0.011, 0.0036], "795539", PLEIN, 4 if loin else 7)
        for j in range(4):
            q = b.lerp(p, j * 0.322)
            f = (
                u * (0.677 + 0.493 * sin(j * 3.71))
                + v * (1 if (j + k) % 2 else -1)
                + Y * rng.uniform(0.309, 1.39)
            ).normalized()
            fin = q + f * rng.uniform(0.209, 0.349)
            m.fut(q, fin, 0.0067, 0.0019, "896833", PLEIN, 4)
            for i in range(9):
                w, _, n = rotation(i * 2.399 + j + k + 0.541)
                attache = q.lerp(fin, i / 8)
                d = (w * 0.539 + f * 0.714 + Y * rng.uniform(-0.432, 0.61)).normalized()
                ton = rng.choice(("539127", "80ab34", "76ac22", "588827", "bbcb2d", "85bb48"))
                longueur = rng.uniform(0.106, 0.195)
                torsion = rng.uniform(-0.616, 0.681)
                if loin and i % 3:
                    continue
                limbe(
                    m,
                    attache,
                    d * longueur * (1.311 if loin else 1.0),
                    Y + n * 0.521,
                    longueur * (0.565 if loin else 0.337),
                    ton,
                    "ovale",
                    0 if loin else (2 if i == 8 else 1),
                    0.213 + 0.103 * sin(i * 1.8 + j),
                    0.13,
                    torsion,
                )


def penne(m):
    """Frondes arquées à folioles effilées de part et d'autre du rachis."""
    rng = random.Random(32911)
    for i in range(11):
        u, _, v = rotation(2.399963 * i + rng.uniform(-0.296, 0.229))
        h = rng.uniform(0.264, 0.497)
        r = rng.uniform(0.253, 0.523)

        def ligne(t):
            return (
                u * (r * t * t)
                + Y * (h * (1.43 * sin(1.592 * t) - 0.804 * t * t) - 0.012)
                + v * (0.045 * sin(t * 4.838))
            )

        m.courbe(
            [ligne(j / 16) for j in range(17)],
            [0.0051 - j * 0.00024 for j in range(17)],
            "96b238",
            PLEIN,
            4,
        )
        for j in range(13):
            for side in (-1, 1):
                f = 0.231 + j * 0.057 + 0.012 * side
                p = ligne(f)
                d = (ligne(f + 0.01) - ligne(f)).normalized()
                tangente = d.cross(v).normalized()
                longueur = (0.026 + 0.084 * sin(pi * f)) * (0.749 + rng.random() * 0.373)
                a = (d * (0.43 + 0.428 * f) + v * side - tangente * 0.189).normalized()
                limbe(
                    m,
                    p,
                    a * longueur,
                    tangente,
                    0.028 * (1.0 - f * 0.84),
                    "6e9e2c" if (i + j) % 3 else "9ab932",
                    niveau=0,
                    pli=0.337,
                    tour=0.22 * side,
                )
        limbe(m, ligne(0.931), (ligne(1.061) - ligne(0.931)), Y, 0.015, "adca55", niveau=1)


def prairie_fleurie(m, loin):
    rng = random.Random(9237)
    for i in range(3):
        q, _, v = rotation(i * 2.39996)
        base = q * (0.089 + 0.057 * sin(i * 1.529)) - 0.021 * Y
        milieu = q * 0.134 + v * 0.046 + Y * 0.114
        sommet = q * (0.187 + 0.021 * cos(i)) + Y * (0.365 + 0.094 * cos(i * 4.114))
        m.courbe([base, milieu, sommet], [0.0042, 0.0027, 0.0017], "648332", PLEIN, 4 if loin else 6)
        for j in range(4 if not loin else 2):
            u, _, b = rotation(j * 2.399 + i)
            p = milieu.lerp(sommet, j * 0.113)
            limbe(
                m, p, u * 0.104 + Y * 0.076, Y + b * 0.4, 0.027, rng.choice(PRES), niveau=0 if loin else 1
            )
        corolle(m, sommet, Y + 0.621 * q, 0.049 if i != 1 else 0.043, 6 if i != 1 else 9, loin)


def petite(m, index):
    # Pervenche, ortie, gazania, oxalis. Échelle des groupes mesurés dans les imports.
    taille = [0.0, 0.243, 0.128, 0.401, 0.067][index]
    r = random.Random(444 + index)
    n = [0, 2, 1, 4, 3][index]
    for j in range(n):
        u, _, v = rotation(j * 2.399)
        h = taille * (0.821 + 0.212 * cos(j * 0.876))
        bas = u * taille * (0.09 if index != 4 else 0.163) - Y * 0.011
        milieu = u * taille * 0.149 + Y * h * 0.392
        sommet = milieu + Y * h * 0.607 + u * (0.149 * taille) + v * (0.13 * taille)
        m.courbe([bas, milieu, sommet], [h * 0.014, h * 0.011, h * 0.0058], TIGE, PLEIN, 5)
        if index == 4:
            for i in range(3):
                a, _, b = rotation(j + i * 2.094)
                limbe(
                    m,
                    sommet,
                    a * h * 0.377 + Y * h * 0.091,
                    Y,
                    h * 0.159,
                    r.choice(PRES),
                    "coeur",
                    2,
                    0.498,
                    -0.068,
                )
        else:
            for i in range(10):
                a, _, b = rotation(j + i * 2.399)
                q = milieu.lerp(sommet, i * 0.076)
                longueur = taille * (0.329 + r.random() * 0.106 - i * 0.022)
                if index == 3:
                    q = bas
                    longueur = taille * r.uniform(0.636, 0.974)
                limbe(
                    m,
                    q,
                    a * longueur + Y * longueur * 0.378,
                    Y + b * 0.48,
                    longueur * [0, 0.281, 0.344, 0.157][index],
                    r.choice(PRES),
                    "ovale" if index != 2 else "chene",
                    1 if i % 2 else 2,
                    0.277,
                    0.099,
                    0.321 * sin(j + i),
                )
            if index != 2:
                corolle(
                    m,
                    sommet,
                    u * 0.39 + Y,
                    h * (0.107 if index == 1 else 0.169),
                    5 if index == 1 else 12,
                    False,
                )


def sol(mat):
    for nom, modele in [
        ("Fourre", lambda m: massif(m, False)),
        ("FourreLoin", lambda m: massif(m, True)),
        ("FleurDesChamps", lambda m: prairie_fleurie(m, False)),
        ("FleurDesChampsLoin", lambda m: prairie_fleurie(m, True)),
        ("Fougere", penne),
        ("Pervenche", lambda m: petite(m, 1)),
        ("Ortie", lambda m: petite(m, 2)),
        ("Gazania", lambda m: petite(m, 3)),
        ("Oxalis", lambda m: petite(m, 4)),
    ]:
        m = prototype(nom)
        modele(m)
        m.finir(mat)
