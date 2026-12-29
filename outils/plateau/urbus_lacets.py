"""Taille des grès et ferrures des quatre volées d’Urbus, à l’échelle du mètre.

Détails du projet. Les ouvrages existants, les appuis et les axes des marches
restent ceux d’urbus_blender. Les plaques pénètrent le support sur leur envers.
"""

from math import cos, sin, tau
from random import Random

from urbus_flore import feuille, fleurs
from maillage import X, Y, Z, CUIVRE, FER, GRÈS, LAITON, ÉMAIL, melange


def _joint(o, a, b, n, largeur=0.005):
    """Deux lèvres de taille autour du trait sombre, sur le giron ou sa face."""
    v = n.cross(b - a).normalized()
    profil = (
        (-largeur - 0.008, -0.003),
        (-largeur, 0.003),
        (largeur, 0.003),
        (largeur + 0.007, -0.003),
    )
    rives = [v * x + n * h for x, h in profil]
    for i, teinte in enumerate(("e2c99e", "796049", "ad895d")):
        d, f = rives[i], rives[i + 1]
        o.face([a + d, b + d, b + f, a + f], teinte, GRÈS)


def _riveter(o, p, n, rayon, ton):
    # Le pied du clou s’enfonce dans la platine. Sa tête est facettée.
    o.fut(p - n * 0.002, p + n * (rayon * 0.46), rayon, 0, ton, LAITON, 7, cap=False)


def _agrafe(o, p, u, v, bronze):
    """Patte repliée de la table vers la contremarche, axes u,v,Y directs."""
    # Profil fermé aux extrémités dans la pierre. Le pli chevauche le nez.
    profil = [
        (-0.177, -0.004),
        (-0.16, 0.006),
        (0.003, 0.006),
        (0.02, -0.012),
        (0.02, -0.089),
        (0.013, -0.107),
        (-0.003, -0.126),
    ]
    pans = [p + u * x + Y * y for x, y in profil]
    largeurs = (0.037, 0.057, 0.057, 0.057, 0.057, 0.045, 0.022)
    interieur = p - u * 0.015 - Y * 0.066
    for i, (a, b) in enumerate(zip(pans, pans[1:])):
        d = v * largeurs[i]
        e = v * largeurs[i + 1]
        ton = "d1a462" if i in (0, 2, 4) else bronze
        o.face([a - d, b - e, b + e, a + d], ton, CUIVRE)
        for signe in (-1, 1):
            # Retour latéral de la plaque jusqu’au support.
            cote = [a + signe * d, b + signe * e, interieur + signe * v * 0.048]
            o.face(cote if signe == 1 else cote[::-1], "76543a", CUIVRE)
    _riveter(o, p - u * 0.114 + Y * 0.006, Y, 0.027, "edc07a")
    _riveter(o, p + u * 0.02 - Y * 0.061, u, 0.023, "d99b51")


def _marche(o, t, u, v, k, rng):
    # Calage sur le sommet réel du bloc, au droit du nez côté descente.
    haut = t + u * ((k + 0.5) / 3 + 0.337 / 2) - Y * ((k + 0.5) / 6 + 0.244 - 0.611 / 2)
    o.fibres(haut)
    # Trois ou quatre pierres. Les joints sont décalés d’une assise à l’autre.
    if k % 2:
        coupes = [
            rng.uniform(-1.39, -1.03),
            rng.uniform(-0.23, 0.23),
            rng.uniform(1.03, 1.39),
        ]
    else:
        coupes = [rng.uniform(-0.91, -0.51), rng.uniform(0.51, 0.91)]
    for z in coupes:
        m = haut + v * z
        _joint(o, m - u * 0.336, m, Y)
        _joint(o, m, m - Y * (1 / 6), u)
    # Trois pans du listel entre les joints. La pierre se prolonge derrière
    # la face de la marche pour éviter tout jour vu depuis le palier bas.
    profil = [
        -u * 0.003 - Y * 0.004,
        u * 0.011 - Y * 0.017,
        u * 0.011 - Y * 0.038,
        -u * 0.004 - Y * 0.051,
    ]
    rives = [-2.235, *coupes, 2.235]
    for a, b in zip(rives, rives[1:]):
        couleur = rng.uniform(0.79, 1.08)
        for i, base in enumerate(("e2c394", "c39d6c", "896c52")):
            c, d = haut + profil[i], haut + profil[i + 1]
            debut, fin = v * (a + 0.008), v * (b - 0.008)
            o.face(
                [c + debut, d + debut, d + fin, c + fin], melange(base, couleur), GRÈS
            )
    if k % 4 == 0:
        for signe in (-1, 1):
            _agrafe(
                o,
                haut + v * (signe * 1.74),
                u,
                v,
                rng.choice(("997046", "b08453", "82694e")),
            )


def _manchons(o, a, b, dedans):
    """Frettes de fer au croisement d’un montant et de la main courante."""
    nb = max(1, round((b - a).length / 2.2))
    u = (b - a).normalized()
    v = u.cross(Y).normalized()
    axes = u, v.cross(u), v
    for i in range(1, nb):
        p = a.lerp(b, i / nb) + Y * 1.04
        o.taille_douce(p, (0.205, 0.166, 0.17), "54453d", FER, axes, k=0, coupe=0.018)
        _riveter(o, p + dedans * 0.085, dedans, 0.045, "d39e57")
        _riveter(o, p - dedans * 0.085, -dedans, 0.035, "bc894b")


def _rose(o, p, u, v, j):
    """Rosace aux tons du soleil du colimaçon et de l’émail des lanternes."""
    # La dernière face de chaque disque recouvre le précédent. Le fond reste
    # noyé dans la dalle et l’ensemble reste à moins de 15 mm du sol.
    bas = p - Y * 0.006
    o.fut(bas, p + Y * 0.004, 0.748, 0.739, "73583e", FER, 24)
    o.fut(bas, p + Y * 0.007, 0.709, 0.699, "c19054", CUIVRE, 24)
    o.fut(bas, p + Y * 0.009, 0.646, 0.641, "655647", GRÈS, 24)
    n = (8, 6, 4)[j - 1]
    for i in range(2 * n):
        angle = tau * i / (2 * n)
        a = u * cos(angle) + v * sin(angle)
        b = Y.cross(a)
        # Chaque losange a un côté dans l’ombre. La pliure centrale reprend
        # celle des ferrures qui ponctuent les garde-corps.
        longueur, demi = (0.462, 0.044) if i % 2 else (0.605, 0.073)
        pointe = p + a * longueur + Y * 0.012
        centre = p + a * 0.131 + Y * 0.012
        teintes = ("77a29a", "35706b") if i % 2 else ("e4bd7d", "b67d3e")
        for signe, ton in zip((-1, 1), teintes):
            coin = p + a * 0.288 + b * (demi * signe) + Y * 0.011
            face = [centre, pointe, coin]
            dessus = face if signe == 1 else face[::-1]
            o.face(dessus, ton, ÉMAIL if i % 2 else CUIVRE)
            for x, y in ((pointe, coin), (coin, centre)):
                bord = [x, x - Y * 0.006, y - Y * 0.006, y]
                o.face(bord if signe == 1 else bord[::-1], "826246", CUIVRE)
    o.fut(bas, p + Y * 0.013, 0.18, 0.17, "e0b768", LAITON, 12)
    o.fut(bas, p + Y * 0.014, 0.13, 0.115, "366860", ÉMAIL, n)


def _palier(o, q, u, v, j, rng):
    # Le tablier du seuil n’est pas repris ici. Sur les retours de 4,36 m
    # sur 12,52 m, alterner les coupes, en réservant la pierre centrale.
    profondeur = 6.26
    for i in range(-6, 6):
        z = i * 1.106
        if i and z > -profondeur:
            a = q + v * z
            _joint(o, a - u * 2.178, a + u * 2.178, Y, 0.008)
        debut = max(-profondeur, z)
        fin = min(profondeur, z + 1.106)
        if i in (-1, 0):
            if i == 0:
                for x in (-1.09, 1.09):
                    _joint(o, q + u * x - v * 1.106, q + u * x + v * 1.106, Y, 0.007)
            continue
        for axe in (-1.42, 0, 1.42) if i % 2 else (-0.69, 0.69):
            a = q + u * (axe + rng.uniform(-0.115, 0.115))
            _joint(o, a + v * (debut + 0.011), a + v * (fin - 0.011), Y, 0.006)
    _rose(o, q, u, v, j)
    # Bandeaux de rive et agrafes de liaison dans la maçonnerie extérieure.
    bord = q - u * 2.18
    for y, h, ton in ((0.155, 0.127, "cdab79"), (0.323, 0.049, "916440")):
        o.bloc(bord - Y * y, (0.115, h, 12.502), ton, GRÈS)
    for i in range(-4, 5):
        a = bord - Y * 0.486 + v * (i * 1.387)
        o.taille_douce(
            a - u * 0.022, (0.082, 0.186, 0.186), "6a5441", FER, k=0, coupe=0.042
        )
        _riveter(o, a - u * 0.063, -u, 0.053, "ba884d")
    a = q - u * 2.08
    _manchons(o, a - Z * 6.14, a + Z * 6.14, u)
    for signe in (-1, 1):
        a = q + u * 2.18 + Z * (signe * 6.148)
        _manchons(o, a, a - u * 4.22, -signe * Z)


def orner(g, o, p):
    """Complément du lot Lacets à la fin de Urbus.escalier, sans nouveau corps."""
    rng = Random(260212)
    decal = o.decal
    for j in range(4):
        u = X if j % 2 == 0 else -X
        v = Y.cross(u)
        t = p + (Z - Y) * (8 * j) + X * (16 * (j % 2))
        if j:
            _palier(o, t - u * 2.18 - Z * 4, u, v, j, rng)
        for k in range(48):
            _marche(o, t, u, v, k, rng)
        pente = u * 16 - Y * 8
        for signe in (-1, 1):
            a = t + Z * (2.127 * signe)
            debut = a + pente * ((0.084 if j else 0.128) if signe < 0 else 0)
            fin = a + pente * (0.916 if signe > 0 else 1)
            _manchons(o, debut, fin, -signe * Z)
    _balcon(o, p, rng)
    o.decal = decal


def _volute(points):
    for _ in range(2):
        pts = [points[0]]
        for a, b in zip(points, points[1:]):
            pts.extend((a.lerp(b, 0.25), a.lerp(b, 0.75)))
        points = pts + [points[-1]]
    return points


def _balcon(o, p, r):
    """Le soleil et les cornes du portail se retrouvent à hauteur de main."""
    milieu = p - X * 2.11 + Z * 2.147
    o.fibres(milieu)
    for i in (-1, 0, 1):
        m = milieu + X * (2.11 * i)
        for h, rayon, ton in (
            (0.289, 0.123, "8e6d41"),
            (0.355, 0.096, "e3b45e"),
            (0.57, 0.111, "b88b4a"),
            (1.052, 0.137, "7d5331"),
        ):
            o.fut(
                m + Y * (h - 0.025),
                m + Y * (h + 0.025),
                rayon,
                rayon * 0.93,
                ton,
                LAITON,
                10,
            )
        _riveter(o, m + Y * 1.048 - Z * 0.119, -Z, 0.057, "f3c175")
    for s in (-1, 1):
        x = X * s
        # Rosette émaillée encadrée de deux pousses entre les traverses.
        n = milieu + x * 1.055
        c = n + Y * 0.788
        o.fut(c + Z * 0.046, c - Z * 0.054, 0.196, 0.183, "bd893c", CUIVRE, 16)
        o.fut(c - Z * 0.051, c - Z * 0.063, 0.153, 0.143, "165858", ÉMAIL, 16)
        for k in range(8):
            a = tau * k / 8
            u = X * cos(a) + Y * sin(a)
            d = Z.cross(u)
            t = c - Z * 0.066
            o.face(
                [t, t + d * 0.028 + u * 0.06, t + u * 0.137, t - d * 0.028 + u * 0.06],
                "edc76e",
                LAITON,
            )
        _riveter(o, c - Z * 0.066, -Z, 0.049, "fff1b1")
        for signe in (-1, 1):
            u = X * signe
            arabesque = [
                (0.989, 0.79),
                (0.78, 0.68),
                (0.48, 0.642),
                (0.248, 0.695),
                (0.14, 0.814),
                (0.23, 0.929),
                (0.378, 0.904),
                (0.367, 0.785),
                (0.292, 0.803),
            ]
            o.courbe(
                _volute([n + u * a + Y * h for a, h in arabesque]),
                0.022,
                "c19054",
                CUIVRE,
                n=7,
                lisser=True,
            )
            o.boule(
                n + u * 0.292 + Y * 0.803,
                (0.037, 0.037, 0.036),
                "efc875",
                LAITON,
                10,
                6,
            )
            o.courbe(
                _volute(
                    [
                        n + u * a + Y * h
                        for a, h in (
                            (0.981, 0.19),
                            (0.7, 0.235),
                            (0.25, 0.36),
                            (0.0, 0.54),
                        )
                    ]
                ),
                0.027,
                "8f623f",
                FER,
                n=7,
                lisser=True,
            )
            for a in (0.37, 0.82):
                m = n + u * a + Y * 1.04
                o.taille_douce(
                    m, (0.066, 0.165, 0.161), "b57d3d", CUIVRE, k=0, coupe=0.015
                )
                _riveter(o, m - Z * 0.08, -Z, 0.023, "eaca7b")
        # Coupes extérieures, agrafées au poteau. Les fleurs sont reprises
        # de la prairie mais les tiges n'ont pas le vent des hautes herbes.
        bac = milieu + x * 1.858 + Z * 0.337
        for a, b, w, v, ton, mat in (
            (0.49, 0.77, 0.191, 0.317, "217776", ÉMAIL),
            (0.46, 0.538, 0.19, 0.23, "ab6a34", CUIVRE),
            (0.72, 0.791, 0.327, 0.331, "d09b51", LAITON),
            (0.783, 0.812, 0.295, 0.295, "564231", GRÈS),
        ):
            o.fut(bac + Y * a, bac + Y * b, w, v, ton, mat, 14)
        o.poutre(bac + Y * 0.507, milieu + x * 2.11 + Y * 0.313, 0.096, "6a4a30", FER)
        for k in range(42):
            a = k * 2.4
            u = X * cos(a) + Z * sin(a)
            t = bac + Y * 0.797 + u * r.uniform(0.055, 0.242)
            if k % 3 == 0:
                fleurs(o, r.choice([0, 1, 1, 2, 3]), t, u, Y.cross(u), k + s)
            else:
                feuille(
                    o,
                    t,
                    t + u * r.uniform(0.118, 0.325) + Y * r.uniform(0.09, 0.32),
                    Y.cross(u) * r.uniform(0.04, 0.081),
                    r.choice(["75a337", "448048", "abc248"]),
                )
        for j in range(5):
            a = tau * (j * 0.2 + 0.21)
            u = X * cos(a) + Z * sin(a)
            v = u.cross(Y)
            t = bac + Y * 0.8 + u * 0.237
            points = [t, t + u * 0.149 + Y * 0.061]
            for k in range(r.randint(4, 9)):
                b = (
                    t
                    + u * (0.166 + 0.031 * sin(k))
                    - Y * (k * 0.081)
                    + v * (0.04 * sin(k + j))
                )
                points.append(b)
                feuille(
                    o,
                    b,
                    b + v * (0.107 * (-1) ** k) - Y * 0.081,
                    u.cross(v) * 0.052,
                    "75a645" if k % 2 else "589447",
                )
            o.courbe(points, 0.008, "728948", FER, n=4, lisser=True)
    for m in (1.69, 1.873):
        a = p + Z * m
        _joint(o, a - X * 4.354, a, Y, 0.012)
    for i in range(13):
        b = p - X * (0.226 + 0.321 * i) + Z * 1.78 + Y * 0.004
        o.face(
            [b - X * 0.103, b + Z * 0.056, b + X * 0.103, b - Z * 0.056],
            "4d7975" if i % 2 else "b07a45",
            ÉMAIL,
        )
