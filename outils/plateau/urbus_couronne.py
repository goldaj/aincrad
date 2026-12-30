"""Urbus. Contacts des combles, arêtes des sept ponts et ornements de la place.

Les mesures et positions au sol viennent d'urbus_plan. Décors du projet,
à l'échelle du mètre, proposés pour la promenade et ses vues plongeantes.
"""

from math import cos, sin, pi, tau, atan2
from random import Random

from ensembles_blender import anneau, radial
from maillage import (
    X,
    Y,
    Z,
    BOIS,
    GRÈS,
    CUIVRE,
    FER,
    LAITON,
    ÉMAIL,
    TERRE,
    LAMPE,
    ARDOISE,
    TUILE,
    CHAUX,
    BLOC,
    rotation,
    melange,
)


def profils(g, nom):
    """Prendre directement les pans de toit, lucarnes et faces du pignon
    dans les modules, avant le changement d'échelle propre à chaque maison.
    Le fût de cheminée est volontairement plein pour la marche.
    """
    o = g.modeles[nom]
    resultat = []
    i = int(nom[-1])
    h = 6.15 + 0.21 * (i % 4)
    for indices, mat in zip(o.faces, o.types):
        if mat not in (TUILE, ARDOISE, CHAUX, BLOC, GRÈS):
            continue
        a = [o.sommets[k] for k in indices]
        if min(q[2] for q in a) < h - 0.79:
            continue
        if mat in (BLOC, GRÈS) and not all(
            q[0] > 2.1 and q[0] < 3.81 and 1.15 < q[1] < 2.62 for q in a
        ):
            continue
        resultat.append(a)
    assert 14 <= len(resultat) < 180, (nom, len(resultat))
    return resultat


def combles(g):
    nb = 0
    for nom, poses in list(g.plan["motifs"].items()):
        if not nom.startswith(("Maison", "Echoppe")):
            continue
        faces = profils(g, nom)
        for x, y, z, a, sx, sy, sz in poses:
            u, _, n = rotation(a)
            p = X * x + Y * y + Z * z
            for face in faces:
                g.appuis.face(
                    [
                        p + u * (qx * sx) + Y * (qy * sy) - n * (qz * sz)
                        for qx, qz, qy in face
                    ]
                )
            h = 6.15 + 0.21 * (int(nom[-1]) % 4)
            # Murs jusque sous le débord, aucun appui horizontal au-dessus.
            g.corps(
                p + Y * ((h - 3.23) * 0.5 * sy),
                (10 * sx + 0.18, (h + 2.96) * sy, 8 * sz + 0.16),
                a,
            )
            chem = p + u * (2.96 * sx) - n * (1.89 * sz)
            ht = h + (2.64 + 0.32 * (int(nom[-1]) % 3)) * 0.51 + 2.07
            # Prolonger la tête de la souche dans la maçonnerie jusqu'au toit.
            g.corps(
                chem + Y * (sy * (ht - 1.304)), (0.91 * sx, 2.597 * sy, 0.88 * sz), a
            )
            nb += 1
    print("Urbus · contacts du toit et de la cheminée", nb)


def couverture(o, i, h, toit, couleur):
    """Rives imbriquées et tuiles de faîte à emboîtement."""
    r = Random(2359 + i)
    for s in (-1, 1):
        u = X * s
        a = Y * (h + toit + 0.152)
        b = u * 5.57 + Y * (h - 0.213)
        pente = (b - a).normalized()
        n = Z.cross(pente) * s
        for j in range(1, 11):
            p = a.lerp(b, j / 11) + n * 0.116
            o.poutre(
                p - Z * 4.55,
                p + Z * 4.55,
                0.041,
                melange(couleur, r.uniform(0.79, 1.08)),
                TERRE,
                0.079,
            )
        # Gouttière aux extrémités ouvertes et crochets recourbés sur la sablière.
        t = b + u * 0.161 - Y * 0.129
        o.fut(t - Z * 4.482, t + Z * 4.482, 0.071, 0.071, "866049", CUIVRE, 7)
        for j in (-4, -2, 0, 2, 4):
            q = t + Z * j
            o.courbe(
                [
                    q - u * 0.172 + Y * 0.093,
                    q - u * 0.075 - Y * 0.046,
                    q - Y * 0.084,
                    q + u * 0.092 - Y * 0.039,
                    q + u * 0.103 + Y * 0.067,
                ],
                0.019,
                "74543b",
                FER,
                5,
            )
    for k in range(21):
        t = Y * (h + toit + 0.206) + Z * (k - 10) * 0.439
        o.fut(
            t - Z * 0.064, t + Z * 0.064, 0.231, 0.219, melange(couleur, 1.28), TERRE, 8
        )
    q = X * 2.96 + Y * (h + toit * 0.51 + 2.069) - Z * 1.89
    o.bloc(q, (0.794, 0.014, 0.716), "40372d", BLOC)
    for s in (-1, 1):
        o.bloc(q + X * (s * 0.44) + Y * 0.032, (0.178, 0.134, 1.026), "b9794b", TERRE)
        o.bloc(q + Z * (s * 0.426) + Y * 0.032, (0.714, 0.134, 0.173), "bd8456", TERRE)


def _feuille(o, q, u, v, n, ton, mat=ÉMAIL, ep=0.036):
    # Quatre pans, noyés sur les bords comme un cabochon.
    c = q + n * ep
    tour = (q - u, q - v, q + u, q + v)
    for j in range(4):
        o.face(
            [c, tour[j - 1], tour[j]], melange(ton, (0.78, 1.06, 1.23, 0.95)[j]), mat
        )


def _aiguilles(o, p, u, v, n, rayon, nb):
    for i in range(nb):
        a = tau * i / nb
        d = u * cos(a) + v * sin(a)
        t = v * cos(a) - u * sin(a)
        _feuille(
            o,
            p + d * rayon * 0.581 - n * 0.003,
            d * rayon * 0.407,
            t * rayon * 0.137,
            n,
            "f2bd66" if i % 2 else "efdaa1",
            LAITON,
            0.013 * rayon,
        )
    o.fut(
        p - n * 0.021, p + n * 0.031, 0.174 * rayon, 0.136 * rayon, "6accca", ÉMAIL, 10
    )


def _clefs(g):
    """Une même marque en haut et en bas de chacun des sept rayons."""
    pierre = g.modele("SeptPierres")
    for s in (-1, 1):
        bord = Z * s * 0.656
        pierre.bloc(bord + Y * 0.008, (1.937, 0.021, 0.044), "577c75", ÉMAIL)
        for x in (-0.877, 0.877):
            pierre.fut(
                bord + X * x,
                bord + X * x + Y * 0.026,
                0.055,
                0.039,
                "cea459",
                LAITON,
                8,
            )
        # Arc sous la dalle, lisible depuis la ville en contre-plongée.
        base = bord - Y * 0.433
        pierre.poutre(base - X, base + X, 0.082, "c68f52", CUIVRE, 0.101)
        pierre.courbe(
            [
                base - X,
                base - X * 0.91 - Y * 0.143,
                base - Y * 0.252,
                base + X * 0.91 - Y * 0.143,
                base + X,
            ],
            0.044,
            "ae7544",
            CUIVRE,
            5,
        )
        pierre.poutre(base, base - Y * 0.252, 0.053, "cda45f", LAITON)
    disque = g.modele("ClefDisque")
    for s in (-1, 1):
        a = Y * 0.011 + Z * 0.517 * s
        disque.poutre(a - X * 1.154, a + X * 1.164, 0.036, "be924e", CUIVRE, 0.052)
        t = X * 0.796 + Z * 0.514 * s
        disque.fut(t, t + Y * 0.024, 0.083, 0.061, "f3c878", LAITON, 8)
    _feuille(disque, Y * 0.013, X * 1.032, Z * 0.373, Y, "347574", ep=0.029)
    _feuille(disque, Y * 0.036, X * 0.282, Z * 0.173, Y, "e6bb6a", LAITON, 0.014)
    for j, (x, z) in enumerate(g.plan["ponts"]):
        angle = atan2(z, x)
        u = radial(angle)
        for k in range(7, 146, 2):
            g.poser("SeptPierres", u * k + Y * 40, angle)
        for k in (3.15, 13, 39, 65, 91, 117, 143):
            g.poser("ClefDisque", u * k + Y * 40, angle)
    # La seconde couronne épouse les rayons réels, inégalement espacés.
    o = g.lot("Artisans", "Place")
    for j, (x, z) in enumerate(g.plan["ponts"]):
        u, _, v = rotation(atan2(z, x))
        for s in (-1, 1):
            t = Y * 39 + u * 4.59 + v * s * 0.68
            o.courbe(
                [
                    t + Y * 0.33,
                    t - Y * 0.203 + u * 0.147,
                    t + u * 0.657 - Y * 0.261,
                    t + u * 1.61 + Y * 0.082,
                    t + u * 2.1 + Y * 0.542,
                ],
                0.124,
                "9b714d",
                CUIVRE,
                8,
            )
            _feuille(
                o, t + u * 0.341 - Y * 0.094, v * 0.19, Y * 0.267, u, "a4f6ed", LAMPE
            )
            o.poutre(
                t + u * 0.427 - Y * 0.17,
                t + u * 0.427 + Y * 0.6,
                0.113,
                "b18755",
                CUIVRE,
            )
        q = Y * 40.017 + u * 2.161
        o.fut(q - Y * 0.031, q + Y * 0.006, 0.395, 0.374, "e7ba75", CUIVRE, 14)
        o.fut(q, q + Y * 0.011, 0.342, 0.335, "366679", ÉMAIL, 14)
        _aiguilles(o, q + Y * 0.013, u, v, Y, 0.309, 7)


def _seuils(g):
    """Le soleil céruléen du portail et celui de chaque porche ont le même axe."""
    o = g.lot("Arche", "Place")
    # Seuil et emmarchement. Aucun obstacle sur les cinq mètres de l'arche.
    for j in range(18):
        t = Y * ((j + 0.62) / 6) + Z * (43 - (j + 0.5) * 2 / 3)
        for i in range(-4, 5):
            p = t + X * (i * 1.169 + (0.573 if j % 2 else 0))
            o.bloc(p, (0.018, 0.01, 0.654), "8e6847", GRÈS)
        for s in (-1, 1):
            q = t + X * 4.418 * s
            o.bloc(
                q - Y * 0.002,
                (0.253, 0.015, 0.661),
                "477e80" if j % 6 else "ca995a",
                ÉMAIL,
            )
            _feuille(o, q + Y * 0.006, X * 0.117, Z * 0.248, Y, "edc984", LAITON, 0.008)
    for s in (-1, 1):
        for j in range(9):
            b = (
                X * 5.71 * s
                + Y * (0.266 + (j + 0.53) / 3)
                + Z * (43 - (j + 0.5) * 4 / 3)
            )
            q = b - X * 0.361 * s
            o.bloc(q, (0.083, 0.371, 0.523), "916944", CUIVRE)
            _feuille(o, q - X * 0.047 * s, Z * 0.193, Y * 0.155, -X * s, "83c2bc")
        # Devant chaque pied du portail, un socle de pierre sculptée et
        # un bouquet d'éclats qui prolonge le dessin du premier cercle.
        for face in (-1, 1):
            p = Y * 3 + X * 3.015 * s + Z * 1.017 * face
            for j in range(3):
                q = p + Y * 0.009 + Z * (0.954 * face) + X * (j - 1) * 0.31
                _feuille(
                    o,
                    q,
                    X * 0.126,
                    Z * (0.829 - 0.23 * abs(j - 1)),
                    Y,
                    "438597" if j != 1 else "cf9f51",
                    ep=0.012,
                )
            for k in (-1, 1):
                q = p + Y * 1.73 + X * 0.343 * k - Z * 0.061 * face
                o.courbe(
                    [
                        q - Y * 0.856,
                        q - Y * 0.502 - X * 0.126 * k,
                        q + X * 0.022 * k,
                        q + Y * 0.481 - X * 0.177 * k,
                        q + Y * 0.875,
                    ],
                    0.023,
                    "eaca7b",
                    LAITON,
                    6,
                )
            if s != 1:
                continue
            for j in range(9):
                a = (j + 1) * pi / 10
                d = X * cos(a) + Y * sin(a)
                n = Y * cos(a) - X * sin(a)
                q = Y * 6.4 + d * 3.461 + Z * 0.839 * face
                _feuille(o, q, d * 0.092, n * 0.104, Z * face, "eba958", LAITON, 0.057)
            q = Y * 9.864 + Z * 0.91 * face
            o.fut(
                q - Z * 0.077 * face,
                q + Z * 0.112 * face,
                0.393,
                0.354,
                "a46b38",
                CUIVRE,
                14,
            )
            o.fut(
                q + Z * 0.106 * face,
                q + Z * 0.144 * face,
                0.311,
                0.301,
                "215361",
                ÉMAIL,
                16,
            )
            _aiguilles(o, q + Z * 0.145 * face, X, Y, Z * face, 0.286, 8)
    # Quatre orientations distinctes par le nombre de perles et l'émail.
    for i, couleur in enumerate(("43958d", "b6472f", "b38832", "366185")):
        porte = g.modele("Signet" + str(i))
        for s in (-1, 1):
            t = X * s * 3.824 + Y * 5.27 + Z * 0.082
            porte.taille_douce(
                t, (1.39, 0.614, 0.472), "e3c188", GRÈS, k=0, coupe=0.084
            )
            for j in range(i + 1):
                q = t + X * ((j - i / 2) * 0.277) + Z * 0.229
                _feuille(porte, q, X * 0.122, Y * 0.247, Z, couleur)
        q = Y * 9.321
        porte.fut(q - Z * 0.59, q + Z * 0.161, 0.781, 0.71, "ad7144", CUIVRE, 16)
        porte.fut(q + Z * 0.156, q + Z * 0.184, 0.651, 0.621, couleur, ÉMAIL, 16)
        _aiguilles(porte, q + Z * 0.185, X, Y, Z, 0.563, 8)
        # La clé est ancrée dans la pointe du cintre de BoucheMesa.
        # Étendre la plaque sur les deux claveaux contigus.
        for j in (-1, 1):
            t = q + X * 0.836 * j - Y * 0.205
            porte.bloc(t - Z * 0.153, (0.843, 0.283, 0.317), "bc8344", CUIVRE)
            _feuille(porte, t, X * 0.396, Y * 0.12, Z, couleur, ep=0.078)
        angle = i * pi / 2
        n = radial(angle)
        p = n * 148 + Y * (0 if i == 1 else 3)
        for s in (-1, 1):
            g.poser("Signet" + str(i), p + n * 4.503 * s, angle - pi * 0.5 * s)


def _cloche(o, p):
    # Lèvre retournée, épaule et battant en métal bruni.
    profil = [
        (0.0, 0.388),
        (0.054, 0.401),
        (0.139, 0.314),
        (0.407, 0.248),
        (0.485, 0.209),
        (0.562, 0.119),
        (0.582, 0.042),
    ]
    for j, ((h, r), (k, u)) in enumerate(zip(profil, profil[1:])):
        o.fut(
            p + Y * h,
            p + Y * k,
            r,
            u,
            "e6b04d" if j in (0, 3) else "a27134",
            LAITON,
            12,
            cap=False,
        )
    o.fut(p + Y * 0.62, p - Y * 0.07, 0.038, 0.058, "5c4135", FER, 6)
    o.boule(p - Y * 0.048, (0.102, 0.125, 0.102), "634639", FER, 7, 4)
    anneau(o, p + Y * 0.659, X, Y, 0.105, 0.032, "7e5634", CUIVRE, 10)


def _temple(g):
    o = g.lot("Sanctuaire", "Place")
    p = next(g.sol(x, z) for nom, x, z, *_ in g.carte.ouvrages if nom == "temple")
    # Quatre consoles et deux beffrois en saillie vers la place.
    for s in (-1, 1):
        axe = p + Z * (s * 6.19) - X * 8.21
        for a, b in ((1.072, 4.76), (5.4, 10.891)):
            for j in range(5):
                d, _, t = rotation(pi + (j - 2.5) * tau / 10)
                u = axe + d * 1.51
                o.fut(u + Y * a, u + Y * b, 0.109, 0.084, "d8b27b", GRÈS, 7)
                for hauteur in (a, b):
                    o.fut(
                        u + Y * (hauteur - 0.092),
                        u + Y * (hauteur + 0.098),
                        0.157,
                        0.159,
                        "b18a57",
                        CUIVRE,
                        8,
                    )
        q = axe - X * 1.833 + Y * 12.69
        o.bloc(q + X * 0.107 + Y * 1.267, (1.177, 0.141, 1.485), "604332", BOIS)
        for j in (-1, 1):
            t = q + Z * 0.632 * j
            o.poutre(
                t + X * 0.584 + Y * 1.864,
                t - X * 0.33 + Y * 1.29,
                0.109,
                "956c44",
                BOIS,
            )
            o.fut(
                t + X * 0.261 - Y * 0.094,
                t + X * 0.261 + Y * 1.266,
                0.071,
                0.061,
                "ce9d59",
                CUIVRE,
                7,
            )
            o.poutre(
                t + X * 0.597 - Y * 0.314,
                t - X * 0.366 - Y * 0.094,
                0.118,
                "996f44",
                GRÈS,
            )
        o.bloc(q + X * 0.051 - Y * 0.07, (1.158, 0.187, 1.581), "edc282", GRÈS)
        bouche = q - X * 0.16 + Y * 0.514
        _cloche(o, bouche)
        g.plan.setdefault("cloches", []).append([round(v, 4) for v in bouche])
        # Consoles de corniche de part et d'autre du vitrail et fronton.
        for j in range(5):
            b = p - X * 9.933 + Z * s * (2.321 + 0.667 * j) + Y * 10.768
            o.bloc(b, (0.629, 0.259, 0.334), "94694a", CUIVRE)
            o.poutre(b - X * 0.198, b + X * 0.284 - Y * 0.462, 0.158, "efcc94", GRÈS)
        t = p - X * 10.257 + Z * s * 2.502
        for j in range(10):
            q = t + Y * (0.718 + j * 0.361)
            _feuille(
                o,
                q,
                Y * 0.128,
                Z * 0.109,
                -X,
                "639695" if j % 2 else "b18e57",
                ep=0.053,
            )
    # Un épi de faîtage en croissant au milieu des deux clochers.
    q = p - X * 9.934 + Y * 15.498
    o.fut(q, q + Y * 1.944, 0.127, 0.046, "ab753f", CUIVRE, 8)
    t = q + Y * 1.097
    anneau(o, t, Z, Y, 0.684, 0.077, "d7a24f", LAITON, 24)
    for i in range(8):
        d = Y * cos(i * tau / 8) + Z * sin(i * tau / 8)
        _feuille(o, t + d * 0.474, d * 0.414, d.cross(X) * 0.112, -X, "deaf55", LAITON)
    o.boule(t, (0.226, 0.236, 0.234), "94ece6", LAMPE, 10, 6)


def installer(g):
    combles(g)
    _clefs(g)
    _seuils(g)
    _temple(g)
