"""Toit des clochettes et pigeonnier du chemin, extrapolations du 002 V1.

Le repère du clocher indique un toit octogonal en cuivre patiné et un socle en
pierre. Le diamètre du dôme de l'autre édifice, son découpage en dix quartiers
et les cinq arbres viennent du dessin de sites.cjs et de son registre.
"""

from math import cos, pi, sin, tau
from random import Random

from maillage import BLOC, BOIS, CHAUX, CUIVRE, FER, GRÈS, LAITON, TRONC, TUILE, V, X, Y, Z, melange


CLOCHER = (3130.0, 4.03, 808.0)
PIGEONNIER = (3781.0, 3.15, 1625.0)
PIERRE = "d6bc8e"
GRIS = "7d786b"
VERDE = "448983"
BRONZE = "b58345"
OR = "dbb568"
POUTRE = "654436"
BOIS_BLOND = "aa7645"
BLANC = "ffffff"


def _v(angle):
    return X * cos(angle) + Z * sin(angle)


def _surface(o, c, points, ton, mat):
    o.face(points, ton, mat)
    if c is not None:
        c.face(points)


def _profil(o, c, p, n, angle, profil):
    """Révolution dans le plan rayon-hauteur, du dessous de la lèvre vers la cime."""
    directions = [_v(angle + i * tau / n) for i in range(n)]
    precedent = None
    for rayon, y, ton, mat in profil:
        ligne = [p + Y * y + d * rayon for d in directions]
        if precedent:
            for i, q in enumerate(ligne):
                pan = [precedent[i - 1], ligne[i - 1], q, precedent[i]]
                _surface(o, c, pan, melange(ton, 1.0 + 0.081 * cos(3.88 * i + y * 0.34)), mat)
        precedent = ligne


def _dalle(o, c, p, clocher):
    """Marqueterie minérale et rampe périphérique continue, y compris au seuil."""
    n = 8 if clocher else 24
    angle = pi / 8 if clocher else -pi / 2
    ext, interieur, y = (6.08, 4.60, -0.142) if clocher else (5.20, 4.50, -0.109)
    anneaux = [
        (ext, y, None, None),
        (interieur, 0.0, "b4956f", GRÈS),
        (interieur - 0.16, 0.0, GRIS, GRÈS),
        (interieur - 0.27, 0.0, "c1a06f", LAITON),
        (2.86, 0.0, "ae956e", BLOC),
        (2.71, 0.0, "693f2f", GRÈS),
        (1.87, 0.0, "cdac7e", GRÈS),
        (1.72, 0.0, BRONZE if clocher else "935431", CUIVRE),
    ]
    _profil(o, c, p, n, angle, anneaux)
    # Le motif en pointe répond aux huit pans du toit et au fleuron de la cloche.
    for i in range(n):
        a, b = angle + i * tau / n, angle + (i + 1) * tau / n
        u, w = _v(a), _v(b)
        s, t = p + u * 1.72, p + w * 1.72
        m = p + _v((a + b) * 0.5) * (0.96 if clocher else 1.15)
        _surface(o, c, [s, m, t], "9f8560" if i % 2 else "cdab70", GRÈS)
        for k, r in enumerate(([s, p, m], [m, p, t])):
            _surface(
                o,
                c,
                r,
                ("3e7675" if k else "53938b") if clocher else ("a36d42" if k else "b6834f"),
                CUIVRE if clocher else GRÈS,
            )


def _cloche(o, c, support, taille):
    """Cloche évasée à vase creux, bourdon et battant distincts. Aucune animation."""
    p = support - Y * (1.84 * taille)
    n = 20 if taille > 0.7 else 9
    profil = [
        (0.82, 0.0, None),
        (0.891, 0.051, OR),
        (0.89, 0.115, BRONZE),
        (0.72, 0.261, "996431"),
        (0.588, 0.542, "a97139"),
        (0.477, 1.202, "bb8744"),
        (0.486, 1.252, OR),
        (0.438, 1.452, "b37d3e"),
        (0.273, 1.555, BRONZE),
        (0.086, 1.578, "664124"),
        (0.086, 1.42, "533128"),
        (0.319, 1.362, "804a29"),
        (0.493, 0.558, "764623"),
        (0.676, 0.174, "84552c"),
        (0.82, 0.0, "87542b"),
    ]
    _profil(o, None, p, n, 0.0, [(d * taille, h * taille, ton, LAITON) for d, h, ton in profil])
    o.fut(p + Y * 1.514 * taille, support, 0.119 * taille, 0.129 * taille, "554234", FER, n=7)
    o.fut(p - Y * 0.091 * taille, p + Y * taille * 1.49, 0.051 * taille, 0.055 * taille, "50382c", FER, n=6)
    o.boule(p - Y * taille * 0.043, (0.16 * taille, 0.203 * taille, 0.16 * taille), "764127", CUIVRE, n=8, etages=3)
    if taille > 0.7:
        # Deux rangs de filets en relief et frise de plaques serties à la robe.
        for h, r in ((0.274, 0.718), (0.544, 0.591), (1.142, 0.498)):
            cercle = [p + (_v(i * tau / n) * r + Y * h) * taille for i in range(n + 1)]
            o.courbe(cercle, 0.028, OR, LAITON, n=5, cap=False)
        for i in range(10):
            a = tau * (i + 0.5) / 10
            u, w = _v(a), _v(a + pi / 2)
            centre = p + taille * (u * 0.538 + Y * 0.836)
            t = (Y - u * 0.166) * 0.242
            o.face([centre - w * 0.13, centre + t, centre + w * 0.13, centre - t], VERDE, CUIVRE)
            o.fut(centre - u * 0.014, centre + u * 0.091, 0.071, 0.032, OR, LAITON, n=6)
    # L'intrados reste ouvert au regard depuis le sol.
    c.fut(p - Y * 0.116 * taille, p + Y * 1.48 * taille, 0.856 * taille, 0.441 * taille, BLANC, n=8)
    c.fut(p + Y * 1.48 * taille, support, 0.191 * taille, 0.123 * taille, BLANC, n=6)


def _clocher(o, c):
    p = V(CLOCHER)
    _dalle(o, c, p, True)
    poteaux = []
    for j in range(8):
        a = pi / 8 + j * pi / 4
        u = _v(a)
        q = p + u * 3.995
        poteaux.append(q)
        # Dés octogonaux et deux consoles. Aucun lien transversal à hauteur d'œil.
        _profil(
            o,
            None,
            q,
            8,
            a + pi / 8,
            [
                (0.463, 0.0, None, None),
                (0.463, 0.208, GRIS, GRÈS),
                (0.408, 0.283, PIERRE, GRÈS),
                (0.372, 0.713, "bf9d73", BLOC),
                (0.426, 0.774, PIERRE, GRÈS),
                (0.421, 0.885, GRIS, GRÈS),
                (0.266, 0.932, BRONZE, LAITON),
                (0.234, 3.669, POUTRE, BOIS),
                (0.282, 3.741, BRONZE, LAITON),
                (0.325, 3.827, VERDE, CUIVRE),
                (0.442, 4.093, "916238", BOIS),
                (0.482, 4.228, BRONZE, LAITON),
            ],
        )
        for k in range(4):
            t = _v(a + k * pi / 2)
            o.poutre(q + t * 0.239 + Y * 1.032, q + t * 0.222 + Y * 3.617, 0.046, "ae8150", BOIS)
        for y in (1.052, 3.581):
            o.fut(q + Y * y, q + Y * (y + 0.092), 0.281, 0.281, "417672", CUIVRE, n=8, angle=a)
        c.fut(q, q + Y * 0.903, 0.46, 0.413, BLANC, n=8, angle=a + pi / 8)
        c.fut(q + Y * 0.9, q + Y * 4.227, 0.273, 0.25, BLANC, n=8, angle=a + pi / 8)
        o.poutre(q + Y * 3.573, q + u * 1.411 + Y * 4.305, 0.183, POUTRE, BOIS)
        o.poutre(q + u * 1.44 + Y * 4.261, p + u * 1.501 + Y * 6.068, 0.161, POUTRE, BOIS)
        _cloche(o, c, q + u * 1.202 + Y * 4.176, 0.287 + 0.057 * sin(2.7 * j))
    for j, q in enumerate(poteaux):
        b = poteaux[j - 1]
        t = (q - b).normalized()
        for r in (q, b):
            s = 1 if r is b else -1
            o.poutre(r + Y * 3.11, r + t * s * 0.958 + Y * 4.139, 0.145, "90673f", BOIS)
            c.poutre(r + Y * 3.11, r + t * s * 0.958 + Y * 4.139, 0.145, BLANC)
        for lot in (c, o):
            lot.poutre(q + Y * 4.153, b + Y * 4.153, 0.302, "795238", BOIS)
        o.poutre(q + Y * 4.309, b + Y * 4.309, 0.145, OR, LAITON)
        if j in (0, 4):
            # Bancs entre deux poteaux. Libérer les deux travées de l'axe nord-sud.
            for k in (-1, 0, 1):
                d = t.cross(Y) * (0.191 * k) + Y * 0.491
                o.poutre(b + t * 0.377 + d, q - t * 0.377 + d, 0.109, BOIS_BLOND, BOIS, 0.174)
            c.poutre(b + t * 0.37 + Y * 0.491, q - t * 0.37 + Y * 0.491, 0.112, BLANC, largeur=0.589)
            for s in (0.244, 0.756):
                pied = q.lerp(b, s)
                o.fut(pied, pied + Y * 0.443, 0.196, 0.14, GRIS, GRÈS, n=8)
                c.fut(pied, pied + Y * 0.443, 0.196, 0.14, BLANC, n=6)
    # Huit pans de cuivre patiné. Le premier couvre la promenade et s'ouvre
    # au centre sur le second étage ajouré.
    _profil(
        o,
        c,
        p,
        8,
        pi / 8,
        [
            (5.88, 4.224, None, None),
            (5.937, 4.408, BRONZE, LAITON),
            (5.88, 4.464, "487d75", CUIVRE),
            (4.77, 4.625, "629589", CUIVRE),
            (3.27, 5.193, VERDE, CUIVRE),
            (2.104, 6.014, "367771", CUIVRE),
            (1.65, 6.643, "477c70", CUIVRE),
            (1.43, 6.653, OR, LAITON),
            (1.43, 6.374, POUTRE, BOIS),
            (1.931, 5.853, "805635", BOIS),
            (3.16, 4.963, "805635", BOIS),
            (4.737, 4.375, "7b5439", BOIS),
            (5.88, 4.224, "73523b", BOIS),
        ],
    )
    for i in range(8):
        u = _v(pi / 8 + tau * i / 8)
        o.courbe(
            [p + u * r + Y * y for r, y in ((5.942, 4.47), (4.77, 4.65), (3.27, 5.226), (2.104, 6.042), (1.65, 6.682))],
            0.059,
            "b68955",
            CUIVRE,
            n=6,
        )
        a = p + u * 1.538
        o.fut(a + Y * 6.571, a + Y * 8.112, 0.092, 0.122, POUTRE, BOIS, n=6)
        c.fut(a + Y * 6.563, a + Y * 8.121, 0.108, 0.122, BLANC, n=6)
    _profil(
        o,
        c,
        p,
        8,
        pi / 8,
        [
            (2.097, 7.987, None, None),
            (2.15, 8.128, OR, LAITON),
            (1.426, 8.371, "528779", CUIVRE),
            (0.695, 9.006, "326862", CUIVRE),
            (0.12, 10.368, VERDE, CUIVRE),
            (0.12, 9.936, BRONZE, LAITON),
            (1.435, 8.155, POUTRE, BOIS),
            (2.097, 7.987, POUTRE, BOIS),
        ],
    )
    o.fut(p + Y * 10.221, p + Y * 10.793, 0.129, 0.033, OR, LAITON, n=9)
    o.boule(p + Y * 10.518, (0.21, 0.22, 0.21), BRONZE, LAITON, n=8, etages=4)
    for lot in (o, c):
        lot.poutre(p - X * 1.762 + Y * 6.267, p + X * 1.762 + Y * 6.267, 0.287, POUTRE, BOIS)
    _cloche(o, c, p + Y * 6.132, 1.362)


def _tambour(o, c, p):
    """Fût creux. La grande ouverture au nord et les douze trous d'envol
    sont découpés dans les deux peaux avec des tableaux propres."""
    n = 48

    def noeud(i, y, interieur):
        r = (3.694 if interieur else 4.216) - 0.032 * y
        return p + Y * y + _v(-pi / 2 + i * tau / n) * r

    for i in range(n):
        entree = i in (0, 1, 46, 47)
        for bas, haut in ((0.0, 0.733), (0.733, 2.411), (2.411, 4.264), (4.264, 4.733), (4.733, 5.51)):
            fente = bas == 4.264 and i % 4 == 0
            if (entree and bas < 2.411) or fente:
                # Linteau et piédroits suivant l'amincissement du mur.
                a, b, e, d = [noeud(i, y, k) for k, y in ((0, bas), (1, bas), (1, haut), (0, haut))]
                f, h, j, t = [noeud(i + 1, y, k) for k, y in ((0, bas), (1, bas), (1, haut), (0, haut))]
                if fente or i == 46:
                    _surface(o, c, [d, e, b, a], PIERRE, GRÈS)
                if fente or i == 1:
                    _surface(o, c, [j, t, f, h], PIERRE, GRÈS)
                if fente or haut == 2.411:
                    _surface(o, c, [d, t, j, e], "87674a", GRÈS)
                if fente:
                    _surface(o, c, [b, h, f, a], PIERRE, GRÈS)
                    angle = -pi / 2 + (i + 0.5) * tau / n
                    u, w = _v(angle), _v(angle + pi / 2)
                    q = p + u * 4.178 + Y * 4.214
                    o.bloc(q, (0.837, 0.114, 0.639), "b89970", GRÈS, (w, Y, -u))
                    c.bloc(q, (0.837, 0.114, 0.639), BLANC, axes=(w, Y, -u))
                continue
            for k in (0, 1):
                ligne = [noeud(i, bas, k), noeud(i, haut, k), noeud(i + 1, haut, k), noeud(i + 1, bas, k)]
                ton = ("b99d72" if k else "e5cf9f") if bas else "99836a"
                _surface(
                    o, c, ligne[::-1] if k else ligne, melange(ton, 1.0 + 0.031 * sin(i * 3.13)), CHAUX if bas else BLOC
                )
        if not entree:
            a, b = noeud(i, 0.687, 0), noeud(i + 1, 0.687, 0)
            o.poutre(a, b, 0.136, "ae8458", GRÈS)
    _profil(
        o,
        c,
        p,
        n,
        -pi / 2,
        [
            (4.064, 3.717, None, None),
            (4.242, 3.823, PIERRE, GRÈS),
            (4.242, 3.967, "a66c48", BLOC),
            (4.06, 4.021, "8c5534", GRÈS),
        ],
    )
    _profil(
        o,
        c,
        p,
        n,
        -pi / 2,
        [
            (4.03, 5.114, None, None),
            (4.282, 5.277, GRIS, GRÈS),
            (4.291, 5.441, "ca9e6d", GRÈS),
            (3.441, 5.534, POUTRE, BOIS),
        ],
    )
    # Entourage de la porte, pierres rayonnantes et tympan en briques.
    for s in (-1, 1):
        for i in range(7):
            y = (i + 0.5) * 2.411 / 7
            q = p + X * (s * 1.188) - Z * (3.974 - 0.032 * y) + Y * y
            o.bloc(q, (0.325, 0.331, 0.422), "c29d6e" if i % 2 else PIERRE, GRÈS)
        q = p + X * (1.203 * s) - Z * 3.949
        c.bloc(q + Y * 1.201, (0.347, 2.402, 0.414), BLANC)
        q = p + X * (1.113 * s) - Z * 3.522 + Y * 1.201
        o.bloc(q, (0.192, 2.402, 0.52), POUTRE, BOIS)
        c.bloc(q, (0.192, 2.402, 0.52), BLANC)
        for k in range(4):
            q = p + X * (1.086 * s) - Z * 3.336 + Y * (0.3 + 0.562 * k)
            o.bloc(q, (0.103, 0.211, 0.375), "493e33", FER)

    def cle(i, r):
        a = (i / 14 - 0.5) * pi
        return p + X * r * sin(a) + Y * (2.415 + r * 0.751 * cos(a)) - Z * (4.156 - 0.166 * sin(a) ** 2)

    for k in range(14):
        coins = [cle(k, 1.015), cle(k, 1.345), cle(k + 1, 1.345), cle(k + 1, 1.015)]
        o.face(coins, PIERRE if k % 2 else "b2916c", BLOC)
        for i, q in enumerate(coins):
            e = coins[i - 1]
            o.face([q, e, e + Z * 0.26, q + Z * 0.26], "a18567", GRÈS)
        # Habiller le tympan sans condamner le rectangle du passage.
        a, b = coins[-1] + Z * 0.042, coins[0] + Z * 0.042
        points = [a, b, p + Y * 2.412 - Z * 4.163]
        o.face(points[::-1], "965433", BLOC)


def _colombes(o, c, p):
    """Rayonnages derrière les deux épaules du mur. Les casiers restent vides."""
    for k in range(2, 11):
        a = -pi / 2 + k * tau / 12
        u, w = _v(a), _v(a + pi / 2)
        axes = (w, Y, -u)
        for i in range(8):
            h = 0.422 + i * 0.464
            o.bloc(p + u * 3.234 + Y * h, (1.637, 0.064, 0.528), PIERRE if i % 3 == 0 else "aa774f", BOIS, axes)
        for i in range(5):
            q = p + u * 3.234 + w * ((i - 2) * 0.395)
            o.bloc(q + Y * 2.031, (0.054, 3.297, 0.463), "80563a", BOIS, axes)
        for i in range(7):
            ton = "57402a" if (k + i) % 2 else "71533c"
            o.bloc(p + u * 3.477 + Y * (0.652 + i * 0.464), (1.618, 0.406, 0.041), ton, BOIS, axes)
        c.bloc(p + u * 3.234 + Y * 2.032, (1.637, 3.342, 0.528), BLANC, axes=axes)
        for s in (-1, 1):
            o.bloc(p + u * 3.244 + Y * 0.212 + w * 0.627 * s, (0.12, 0.424, 0.451), POUTRE, BOIS, axes)
    # Échelle adossée sur le côté ouest, chevilles des échelons dans les montants.
    for s in (-1, 1):
        q = p + Z * (0.414 * s)
        for lot in (o, c):
            lot.poutre(q - X * 1.981, q - X * 3.051 + Y * 3.983, 0.091, POUTRE, BOIS)
    for k in range(11):
        q = p - X * (2.063 + 0.087 * k) + Y * (0.304 + 0.324 * k)
        o.poutre(q - Z * 0.49, q + Z * 0.49, 0.067, BOIS_BLOND, BOIS)
        if k % 2 == 0:
            c.poutre(q - Z * 0.414, q + Z * 0.414, 0.079, BLANC)
    for i in range(6):
        d = _v(tau * i / 6 + pi / 6)
        for lot in (o, c):
            lot.poutre(p + Y * 5.311 + d * 3.56, p + Y * 7.962, 0.121, "76482f", BOIS)
    for i in range(3):
        a = i * pi / 3
        u = _v(a)
        o.poutre(p + Y * 5.198 - u * 3.625, p + Y * 5.198 + u * 3.625, 0.205, POUTRE, BOIS)
        c.poutre(p + Y * 5.198 - u * 3.625, p + Y * 5.198 + u * 3.625, 0.205, BLANC)


def _pigeonnier(o, c):
    p = V(PIGEONNIER)
    _dalle(o, c, p, False)
    _tambour(o, c, p)
    _colombes(o, c, p)
    # Les dix nervures suivent les quartiers de la calotte du dessin.
    profil = [
        (5.2, 5.474, None, None),
        (5.2, 5.683, "86422e", BOIS),
        (4.94, 5.952, "cd6835", TUILE),
        (4.37, 6.617, "b74c2e", TUILE),
        (3.446, 7.344, "ce5f37", TUILE),
        (2.441, 7.856, "c6643c", TUILE),
        (1.275, 8.207, "b95536", TUILE),
        (0.471, 8.288, "c2613a", TUILE),
        (0.471, 8.018, "674434", BOIS),
        (1.221, 7.911, POUTRE, BOIS),
        (2.409, 7.573, BOIS_BLOND, BOIS),
        (3.267, 7.112, POUTRE, BOIS),
        (4.319, 6.268, "855437", BOIS),
        (5.2, 5.474, POUTRE, BOIS),
    ]
    _profil(o, c, p, 40, 0.0, profil)
    for i in range(10):
        u = _v(tau * i / 10)
        o.courbe([p + u * min(r, 5.136) + Y * y for r, y, *_ in profil[1:8]], 0.059, "dd8a54", TUILE, n=6)
        o.poutre(p + u * 4.019 + Y * 4.886, p + u * 4.849 + Y * 5.47, 0.159, POUTRE, BOIS)
    # Lanterneau calme, couronne de cuivre et girouette ajourée.
    o.fut(p + Y * 8.006, p + Y * 8.391, 0.546, 0.592, BRONZE, CUIVRE, n=10)
    for i in range(6):
        q = p + _v(i * tau / 6) * 0.387
        o.fut(q + Y * 8.328, q + Y * 8.946, 0.069, 0.046, POUTRE, BOIS, n=6)
    o.fut(p + Y * 8.872, p + Y * 9.39, 0.742, 0.051, VERDE, CUIVRE, n=10)
    o.fut(p + Y * 9.318, p + Y * 10.142, 0.046, 0.039, BRONZE, LAITON, n=8)
    c.fut(p + Y * 8.01, p + Y * 8.948, 0.564, 0.473, BLANC, n=10)
    c.fut(p + Y * 8.948, p + Y * 9.38, 0.678, 0.061, BLANC, n=10)
    q = p + Y * 9.81
    o.poutre(q - X * 0.744, q + X * 0.783, 0.037, OR, LAITON)
    for s in (-1, 1):
        o.poutre(q + X * 0.41, q + X * 0.77 + Y * (s * 0.241), 0.034, OR, LAITON)
        o.poutre(q - X * 0.408 + Y * (s * 0.15), q - X * 0.745, 0.042, OR, LAITON)


def _arbres(g, o):
    """Les cinq arbres d'alignement n'ont aucun fruit dans la V1."""
    from urbus_flore import couronne, feuille

    r = Random(27812325)
    for i in range(5):
        p = g.sol(3785.0 + 4 * i, 1634.0 + 2 * i)
        t = _v(2.42 * i)
        h = 3.36 + 0.451 * cos(2.015 * i)
        bois = r.choice(("765341", "684739", "854f37"))
        axe = [p - Y * 0.276, p + Y * 0.19, p + Y * 1.24 + t * 0.139, p + Y * 1.924 - t * 0.084, p + Y * h]
        for lot in (o, g.appuis):
            lot.courbe(axe, [0.32, 0.224, 0.175, 0.132, 0.093], bois, TRONC, n=7 if lot == o else 5)
        for k in range(11):
            a = 2.394 * k + i
            u, w = _v(a), _v(a + pi / 2)
            d = r.uniform(1.116, 1.382) if k < 7 else r.uniform(0.338, 0.826)
            base = axe[3]
            q = p + u * d + Y * (h + 0.164 * k - 0.487 + r.uniform(-0.135, 0.24))
            m = base.lerp(q, 0.619) + u * 0.28 + w * r.uniform(-0.085, 0.18)
            o.courbe([base, m, q], [0.087, 0.059, 0.022], bois, TRONC, n=5)
            ton = r.choice(("748c36", "66933f", "8eae49", "527c39"))
            couronne(o, q, a, (0.896, 0.921, 0.953), ton, i + k, True)
            for s in (-1, 1):
                q0 = q + u * 0.36 + w * (0.387 * s) - Y * 0.33
                couronne(o, q0, a, (0.399, 0.366, 0.424), melange(ton, 1.042), k, False)
                for j in range(4):
                    v = _v(j * 2.412 + k)
                    b = q0 + v * 0.247 - Y * 0.158
                    feuille(o, b, b + v * 0.324 + Y * r.uniform(-0.061, 0.186), v.cross(Y) * 0.106, ton)


def installer(g):
    _clocher(g.lot("ClocherFalun", "Terrasses"), g.appuis)
    _pigeonnier(g.lot("PigeonnierFalun", "Terrasses"), g.appuis)
    _arbres(g, g.lot("ArbresPigeonnier", "Terrasses"))
