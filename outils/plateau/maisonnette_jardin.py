"""Le jardin de la mesa, plateau 002. Un seul arbre et un seul abri.

L008 et L017 (traduction, G2, interlude) pour le lieu clos. Implantations,
emprise du toit, vingt lobes et teintes du feuillage de la carte 002-v1.
Le mur de moellons, la charpente, le mobilier et la forme des branches
sont des choix d'atelier. Aucun personnage ni objet à activer.
"""

from math import cos, sin, sqrt, tau
from random import Random


DEPARTS = {"arbre": ("jardin", 10), "cabane": ("jardin", 16)}


def chemins():
    """Haltes X, Z, Y sur la terre plane, puis passage de plain-pied à l'ouest."""
    from urbus_plan import lire, local

    voie = lire("itineraires.json")["troncons"]["jardin"]["points"]
    acces = {
        "arbre": [[-405.34, 8350.15, 48.0]],
        "cabane": [
            [-377.8, 8364.0, 48.0],
            [-377.55, 8364.0, 48.0],
            [-377.10, 8364.0, 48.024],
            [-373.0, 8364.0, 48.024],
        ],
    }
    for cle, (_, i) in DEPARTS.items():
        _, x, z, y = voie[i]
        acces[cle].insert(0, [*local(x, z), y])
    return acces


def _lobes():
    """Rejouer les vingt centres de tree(-4,-12,9.4,2) dans pinceaux.cjs."""
    seed = (-4 * 198 - 12 * 1077) & 0xFFFFFFFF

    def r():
        nonlocal seed
        seed = (seed * 1664525 + 1013904223) & 0xFFFFFFFF
        return seed / 4294967296

    for i in reversed(range(20)):
        a = 2.39 * i
        d = sqrt(i / 21) * 9.4 * 0.89
        x, z = cos(a) * d, sin(a) * d
        rayon = 9.4 * (0.18 + 0.19 * r())
        lumiere = (x + z) / 9.4 + 0.8 * r() - 0.4
        yield i, a, x, z, rayon, lumiere


def _arbre(g):
    from maillage import X, Y, Z, TRONC, MOUSSE, melange
    from urbus_flore import couronne, feuille

    o = g.lot("ArbreSolitaire", "Jardin")
    c = g.appuis
    p = g.sol(-404.0, 8348.0)
    r = Random(1002094)

    def enveloppe(q):
        # Resserrer les seules pointes qui sortent du rayon dessiné de 9,40 m.
        d = q - p
        d = d - Y * d.y
        t = d.length
        return q - d * ((t - 9.365) / t) if t > 9.365 else q

    class Feuillage:
        def face(self, points, *args, **kwargs):
            o.face([enveloppe(q) for q in points], *args, **kwargs)

    feuilles = Feuillage()

    def u(a):
        return X * cos(a) + Z * sin(a)

    # Ombilic du tronc, faux-plat des racines et torsion vers la source.
    profil = (
        (-0.15, 0.0, 0.0, 1.24),
        (0.22, 0.015, -0.04, 1.04),
        (0.78, -0.079, -0.055, 0.79),
        (1.63, -0.18, 0.013, 0.674),
        (2.47, -0.09, 0.12, 0.593),
        (3.33, 0.23, 0.26, 0.671),
        (4.11, 0.36, 0.25, 0.629),
        (5.16, 0.03, 0.13, 0.43),
    )
    precedente = None
    for y, x, z, ep in profil:
        centre = p + X * x + Z * z + Y * y
        cercle = []
        for i in range(24):
            a = tau * i / 24
            gonfle = 1.0 + (0.16 if y < 0.75 else 0.071) * sin(7 * a) + 0.069 * cos(5 * a) - 0.038 * sin(11 * a)
            cercle.append(centre + u(a + 0.137 * y) * (ep * gonfle))
        if precedente:
            for i, b in enumerate(cercle):
                a = precedente[i]
                faces = ([a, precedente[i - 1], cercle[i - 1]], [a, cercle[i - 1], b])
                teinte = melange("705038", 0.89 + 0.137 * cos(i * 2.7) + 0.09 * sin(i * 1.63 + y))
                for f in faces:
                    o.face(f, teinte, TRONC)
                    c.face(f)
                if i % 3 == 0:
                    t = u(tau * i / 24 + 0.137 * y)
                    o.courbe([a, (a + b) * 0.5 + t * 0.021, b], [0.027, 0.049, 0.022], "815636", TRONC, n=5, cap=False)
        precedente = cercle
    o.face(precedente[::-1], "705038", TRONC)
    c.face(precedente[::-1])
    for i in range(12):
        a = tau * (i + r.uniform(-0.24, 0.24)) / 12
        d = r.uniform(2.42, 3.54) if sin(a) < 0.29 else r.uniform(1.63, 1.99)
        ligne = [
            p + Y * 1.18 + u(a) * 0.475,
            p + Y * 0.414 + u(a + 0.062) * 0.936,
            p + Y * 0.10 + u(a - 0.141) * (d * 0.78),
            p + u(a - 0.018) * d - Y * 0.083,
        ]
        tailles = [0.24, 0.316, 0.171, 0.035]
        col = r.choice(("76543b", "664637", "815939"))
        o.courbe(ligne, tailles, col, TRONC, n=7)
        c.courbe(ligne, tailles, "ffffff", n=7)
        if i % 3:
            o.courbe(
                [ligne[0], ligne[1] + Y * 0.285, ligne[2] + Y * 0.135, ligne[3]],
                [0.038, 0.089, 0.057, 0.012],
                "778042",
                MOUSSE,
                n=5,
            )

    # Une fourche décentrée porte les vingt têtes. Du côté du sentier,
    # les racines disparaissent avant les pieds et la ramure passe au-dessus du regard.
    for i, a, x, z, rayon, lumiere in _lobes():
        h = 10.72 - 0.196 * i + 0.43 * sin(2.12 * i)
        t = u(a + tau / 4)
        masse = p + X * x + Z * z + Y * h
        dep = p + X * 0.191 + Z * 0.19 + Y * (3.25 + 0.075 * (19 - i))
        base = dep + u(a + 0.21) * (0.51 + 0.053 * i) + Y * (0.74 + 0.61 * r.random())
        coude = dep.lerp(masse, 0.59) + t * r.uniform(-0.67, 0.67) - Y * 0.581
        bout = masse - Y * 0.62
        bras = [dep, base, coude, bout, masse]
        ep = 0.186 + 0.081 * sin(i * 1.7) ** 2
        rayons = [ep * 1.26, ep, ep * 0.665, 0.098, 0.031]
        o.courbe(bras, rayons, melange("74513a", 0.83 + 0.24 * r.random()), TRONC, n=7)
        c.courbe(bras, rayons, "ffffff", n=6)
        taille = min(rayon + 0.45, max(1.48, (9.4 - sqrt(x * x + z * z)) * 0.91))
        haut = rayon * 0.682 + 0.21
        col = "55903f" if lumiere < -0.4 else "397349" if lumiere < 0.72 else "30664a"
        couronne(feuilles, masse, a, (taille, haut, taille), col, i * 0.76, True)
        for k in range(6):
            b = a + k * tau / 6 + r.uniform(-0.18, 0.18)
            v = u(b)
            q = masse + v * (taille * 0.654) + Y * haut * r.uniform(-0.48, 0.67)
            if k % 2 == 0:
                o.courbe([coude, bout.lerp(q, 0.69) - Y * 0.613, q], [0.112, 0.066, 0.012], "654532", TRONC, n=5)
            vert = r.choice(("659939", "86b547", "74a744") if q.y >= masse.y else ("417e4c", "477e33", "347453"))
            couronne(feuilles, q, b, (0.486 * taille, 0.571 * haut, 0.49 * taille), vert, i + k, True)
            # Pousses sous la couronne pour les vues à contre-jour depuis le chemin.
            for j in range(2):
                w = u(b + j * 0.99 - 0.46)
                pied = enveloppe(q + w * taille * 0.31 - Y * 0.087)
                brin = enveloppe(pied + w * r.uniform(0.22, 0.51) - Y * r.uniform(0.18, 0.61))
                o.courbe([pied, brin], [0.028, 0.009], "625436", TRONC, n=3, cap=False)
                for s in (-1, 1):
                    axe = w.cross(Y)
                    feuille(
                        feuilles,
                        brin - w * 0.091,
                        brin + w * 0.276 + axe * 0.176 * s - Y * 0.05,
                        axe * 0.094,
                        r.choice(("a3be47", "689942", "4c7f3e")),
                    )
    # Quelques frondes basses dans les fentes du bois, du côté du chemin.
    for a in (0.25, 1.02, 2.1, 2.7, 3.42, 5.63):
        for j in range(11):
            v = u(a + 0.24 * sin(j * 2.3))
            q = p + v * r.uniform(0.84, 1.32) + Y * 0.111
            feuille(
                o,
                q,
                q + v * r.uniform(0.14, 0.46) + Y * r.uniform(0.17, 0.55),
                v.cross(Y) * 0.061,
                r.choice(("a1af3a", "598538", "82a835")),
            )


def _murs(g, o, p, r):
    from maillage import X, Y, Z, GRÈS, BOIS, ROC, FER, LAITON, melange

    c = g.appuis
    # Pavement continu, sur une assise affleurante. Aucun palier à gravir.
    o.bloc(p - Y * 0.051, (8.20, 0.126, 6.36), "736054", ROC)
    c.bloc(p - Y * 0.041, (8.20, 0.13, 6.36), "ffffff")
    for j in range(12):
        t = -4.1
        while t < 4.09:
            b = t + r.uniform(0.63, 1.08)
            if b > 3.74:
                b = 4.1
            q = p + X * (t + b) * 0.5 + Z * ((j - 5.5) * 0.53)
            o.bloc(
                q + Y * 0.014,
                (b - t - 0.012, 0.02, 0.518),
                r.choice(("c29b70", "cfaa7f", "c5a77e", "c29b75")),
                GRÈS,
                dessous=False,
            )
            t = b
    # Une dalle inclinée d'une profondeur de 45 cm absorbe les 24 mm de dallage.
    seuil = [
        p - X * 4.55 - Z * 1.07,
        p - X * 4.55 + Z * 1.07,
        p - X * 4.10 + Z * 1.07 + Y * 0.024,
        p - X * 4.10 - Z * 1.07 + Y * 0.024,
    ]
    o.face(seuil, "d2bb98", GRÈS)
    c.face(seuil)
    for i, b in enumerate(seuil):
        a = seuil[i - 1]
        o.face([b, a, a - Y * 0.054, b - Y * 0.054], "927455", GRÈS)

    # Façade ouest en premier. La baie à gauche du seuil cadre gauche'arbre depuis le milieu de la pièce.
    for n, portee, ecart, baies in (
        (-X, 3.35, 4.10, [(-2.18, 1.28), (0.0, 2.05), (2.18, 1.28)]),
        (X, 3.35, 4.10, [(0.0, 1.72)]),
        (-Z, 3.9, 3.15, [(-1.65, 1.52), (1.65, 1.52)]),
        (Z, 3.9, 3.15, [(-1.65, 1.72), (1.65, 1.72)]),
    ):
        u = Y.cross(n)
        axes = (u, Y, n)
        centre = p + n * ecart

        def piece(x, h, d, taille, ton, mat, support=False):
            q = centre + u * x + Y * h + n * d
            o.bloc(q, taille, ton, mat, axes)
            if support:
                c.bloc(q, taille, "ffffff", axes=axes)

        def mur(a, b, bas, haut):
            if b - a < 0.02 or haut <= bas:
                return
            piece((a + b) * 0.5, (bas + haut) * 0.5, 0, (b - a, haut - bas, 0.40), "897866", ROC, True)
            nblocs = max(1, round((haut - bas) / 0.32))
            for j in range(nblocs):
                dy = (haut - bas) / nblocs
                h = bas + dy * (j + 0.5)
                t = a
                while t < b - 0.01:
                    fin = t + r.uniform(0.44, 0.94)
                    if fin > b - 0.34:
                        fin = b
                    ton = melange(
                        r.choice(("d1b894", "c8aa8a", "c4ae95", "d1b99f", "bf9c77")), 0.813 if h < 0.53 else 1.0
                    )
                    # Les deux parements partagent les mêmes joints et embrasures.
                    q = centre + u * ((fin + t) * 0.5) + Y * h
                    o.taille_douce(
                        q, (fin - t - 0.016, dy - 0.017, r.uniform(0.432, 0.485)), ton, GRÈS, axes, k=0, coupe=0.026
                    )
                    t = fin

        t = -portee
        for x, largeur in baies:
            demi = largeur * 0.5
            gauche, rive = x - demi, x + demi
            porte = n.x < -0.5 and x == 0.0
            bas = 0 if porte else 0.924
            haut = 2.40 if porte else 2.227
            mur(t, gauche, -0.103, 3.025)
            mur(gauche, rive, haut, 3.025)
            t = rive
            if not porte:
                mur(gauche, rive, -0.103, bas)
                piece(x, bas, 0.022, (largeur + 0.29, 0.115, 0.66), "cfac7e", GRÈS, True)
                # Traverses hautes, cœur ouvert à la lumière du jardin.
                piece(x, 1.905, 0, (largeur, 0.063, 0.12), "754832", BOIS, True)
                for s in (-1, 1):
                    piece(x + demi * 0.48 * s, 2.064, 0, (0.046, 0.274, 0.12), "9f6840", BOIS, True)
                    v = x + s * (demi + 0.184)
                    piece(v, 1.47, 0.279, (0.343, 0.956, 0.068), "4d7b6e", BOIS)
                    for h in (1.14, 1.81):
                        piece(v, h, 0.334, (0.379, 0.069, 0.059), "956338", BOIS)
            piece(x, haut, 0.0, (largeur + 0.364, 0.155, 0.577), "705038", BOIS, True)
            for s in (-1, 1):
                fleche = x + s * demi
                piece(fleche, (bas + haut) * 0.5, 0, (0.126, haut - bas, 0.535), "845934", BOIS, True)
                if porte:
                    piece(fleche, 0.174, 0.0, (0.215, 0.347, 0.59), "ba966d", GRÈS, True)
                    piece(fleche, 2.23, 0.02, (0.237, 0.153, 0.61), "784a2a", BOIS, True)
                    a = centre + u * fleche + Y * 2.045 + n * 0.236
                    b = centre + u * (fleche - s * 0.354) + Y * 2.36 + n * 0.236
                    o.poutre(a, b, 0.121, "905c37", BOIS)
                    c.poutre(a, b, 0.121, "ffffff")
                for h in [0.41, 1.86] if porte else [1.052, 1.811]:
                    piece(fleche, h, 0.262, (0.18, 0.061, 0.043), "473a32", FER)
                    q = centre + u * fleche + Y * h + n * 0.28
                    o.fut(q, q + n * 0.023, 0.022, 0.015, "ce9858", LAITON, n=6)
        mur(t, portee, -0.103, 3.025)
        piece(0, 2.84, 0.043, (2 * portee, 0.215, 0.483), "68402a", BOIS)
        # La sablière rejoint la sous-face de chaque croupe jusqu'aux coins.
        if abs(n.x) > 0.5:
            piece(0, 3.162, -0.06, (2 * portee, 0.33, 0.32), "73472c", BOIS, True)
        else:
            piece(0, 3.037, -0.06, (2 * portee, 0.16, 0.32), "744e30", BOIS, True)

    # Une feuille de chêne au-dessus du seuil, incrustée à la main.
    q = p - X * 4.414 + Y * 2.303
    o.taille_douce(q + X * 0.104, (0.188, 0.288, 1.128), "734629", BOIS, k=2)
    c.bloc(q + X * 0.104, (0.188, 0.288, 1.128), "ffffff")
    for s in (-1, 1):
        for j in range(3):
            a = q + Z * ((0.016 + j * 0.133) * s)
            o.poutre(a, a + Z * (0.101 * s) + Y * (0.109 - 0.02 * j), 0.045, "c4a060", LAITON)
    o.poutre(q - Z * 0.421, q + Z * 0.421, 0.037, "c69757", LAITON)


def _chaume(g, o, p, r):
    from maillage import X, Y, Z, CHAUME, BOIS, melange

    # Selon le tirage de toit(27,4,10,8,0,pailles) du septième index V1.
    coins = [p + X * x + Y * 2.847 + Z * z for x, z in ((-5, -4), (-5, 4), (5, 4), (5, -4))]
    ouest, est = p - X * 2.1 + Y * 5.87, p + X * 2.1 + Y * 5.87
    haut = [ouest, ouest, est, est]
    ep = Y * 0.396

    def bois(a, b, largeur, ton):
        o.poutre(a, b, largeur, ton, BOIS)
        g.appuis.poutre(a, b, largeur, "ffffff")

    for i, b in enumerate(coins):
        a, c, d = coins[i - 1], haut[i], haut[i - 1]
        face = [a, b, c] if i % 2 else [a, b, c, d]
        dessous = [v - ep for v in reversed(face)]
        rentree = (b - a).normalized().cross(Y) * 0.034
        chant = [b, a, a - ep - rentree, b - ep - rentree]
        for f in (face, dessous, chant):
            g.appuis.face(f)
        o.face(dessous, "8b6134", CHAUME)
        o.face(chant, "a36931", CHAUME)
        recul = (b - a).normalized().cross(Y) * 0.068
        bois(a - ep - recul, b - ep - recul, 0.129, "794b2a")
        n = 8
        for j in range(n):
            u, v = a.lerp(d, j / n), b.lerp(c, j / n)
            w, t = a.lerp(d, (j + 1) / n), b.lerp(c, (j + 1) / n)
            levre = Y * (0.025 if j == 0 else 0.069)
            ton = melange("ceaa67", 0.96 + 0.054 * cos(3.75 * j + i))
            bande = [u + levre, v + levre, t]
            if j < n - 1 or not i % 2:
                bande.append(w)
            o.face(bande, ton, CHAUME)
            o.face([v + levre, u + levre, u, v], "966134", CHAUME)
            # Mèches rabattues contre la pente. La rive reste entière de dessous.
            for k in range(max(1, round((v - u).length * 2.4))):
                s = r.uniform(0.037, 0.963)
                q = u.lerp(v, s) + levre
                amont = w.lerp(t, s)
                direction = (amont - q).normalized()
                large = (v - u).normalized() * r.uniform(0.035, 0.117)
                bout = (
                    q - direction * r.uniform(0.09, 0.31) - Y * r.uniform(0.018, 0.1)
                    if j
                    else q - Y * r.uniform(0.13, 0.21) - rentree * 0.14
                )
                o.face(
                    [q + large, q - large, bout - large * 0.36, bout + large * 0.41],
                    r.choice(("f0cf86", "c99653", "d5ac62")),
                    CHAUME,
                )
        for k in range(1, 16):
            bas, tete = a.lerp(b, k / 16), d.lerp(c, k / 16)
            if k % 2:
                o.poutre(bas.lerp(tete, 0.024) - ep, tete - ep, 0.087, "865934", BOIS)
            for j in range(3):
                q = bas + (a - b).normalized() * r.uniform(-0.226, 0.226) - Y * 0.09 - rentree * 0.154
                dr = (a - b).normalized() * r.uniform(0.061, 0.139)
                pointe = q - Y * r.uniform(0.195, 0.307)
                o.face(
                    [q + dr, q - dr, pointe - 0.631 * dr, pointe + 0.374 * dr],
                    r.choice(("e8bf7b", "bd8746", "cf9946")),
                    CHAUME,
                )
        bois(b.lerp(c, 0.037) - ep, c - ep, 0.188, "64402e")
        o.fut(b.lerp(c, 0.054), c, 0.139, 0.118, "dfb562", CHAUME, n=9)
    o.fut(ouest, est, 0.22, 0.22, "e7ba6c", CHAUME, n=12)
    g.appuis.fut(ouest, est, 0.22, 0.22, "ffffff", n=10)
    bois(ouest - ep, est - ep, 0.211, "704327")
    for k in range(12):
        q = ouest.lerp(est, (k + 0.5) / 12)
        o.courbe(
            [
                q + Z * 0.46 - Y * 0.18,
                q + Z * 0.19 + Y * 0.17,
                q + Y * 0.232,
                q - Z * 0.19 + Y * 0.17,
                q - Z * 0.46 - Y * 0.18,
            ],
            0.029,
            "956030",
            BOIS,
            n=5,
        )
    for x in (-2.02, 0.0, 2.02):
        a = p + X * x + Y * 2.845
        bois(a - Z * 3.17, a + Z * 3.17, 0.179, "784727")
        for s in (-1, 1):
            bois(a + Z * (2.90 * s), a + Y * 2.58, 0.189, "805232")
            bois(a + Z * (1.89 * s), a + Y * 1.29, 0.116, "75472d")
        bois(a, a + Y * 2.56, 0.156, "69432e")


def _interieur(g, o, p, r):
    from maillage import X, Y, Z, BOIS, ÉMAIL, LAITON, ÉTOFFE, TERRE, FER, GRÈS
    from urbus_flore import feuille

    c = g.appuis

    def banc(a, largeur, prof, h):
        for s in (-1, 1):
            for d in (-1, 1):
                q = a + X * (s * (largeur * 0.5 - 0.146)) + Z * (d * (prof * 0.5 - 0.129))
                o.taille_douce(q + Y * 0.5 * h, (0.102, h, 0.114), "785139", BOIS)
                c.bloc(q + Y * 0.5 * h, (0.102, h, 0.114), "ffffff")
                o.fut(q + Y * (h - 0.219), q + Y * (h - 0.16), 0.09, 0.075, "ba834e", BOIS, n=8)
            q = a + Z * (s * (prof * 0.5 - 0.129))
            o.poutre(
                q - X * (largeur * 0.5 - 0.071) + Y * (h - 0.135),
                q + X * (largeur * 0.5 - 0.071) + Y * (h - 0.135),
                0.096,
                "744629",
                BOIS,
            )
        for j in range(4):
            q = a + Z * ((j - 1.5) * prof * 0.25) + Y * (h - 0.044)
            o.taille_douce(
                q,
                (largeur, 0.088, prof * 0.25 - 0.005),
                r.choice(("ab703e", "915c31", "a36736")),
                BOIS,
                k=0,
                coupe=0.012,
            )
        c.bloc(a + Y * (h - 0.055), (largeur, 0.11, prof), "ffffff")

    def pot(q, ton, k, anse=False):
        # Pied, ventre, épaule et col creux sur un même tour de potier.
        profil = [
            (0.002, 0.089),
            (0.052, 0.126),
            (0.214, 0.163),
            (0.322, 0.09),
            (0.366, 0.081),
            (0.38, 0.095),
            (0.404, 0.094),
            (0.404, 0.066),
            (0.301, 0.071),
        ]
        for j in range(12):
            u = X * cos(tau * j / 12) + Z * sin(tau * j / 12)
            v = X * cos(tau * (j + 1) / 12) + Z * sin(tau * (j + 1) / 12)
            for i, ((y, t), (h, w)) in enumerate(zip(profil, profil[1:])):
                col = "f4c985" if i in (0, 5) else ton if i != 7 else "56342b"
                o.face(
                    [
                        q + (u * t + Y * y) * k,
                        q + (u * w + Y * h) * k,
                        q + (v * w + Y * h) * k,
                        q + (v * t + Y * y) * k,
                    ],
                    col,
                    ÉMAIL if i < 7 else TERRE,
                )
        o.fut(q + Y * 0.283 * k, q + Y * 0.305 * k, 0.075 * k, 0.076 * k, "412e2a", TERRE, n=12)
        if anse:
            o.courbe(
                [
                    q + (X * x + Y * y) * k
                    for x, y in ((0.08, 0.341), (0.18, 0.34), (0.201, 0.285), (0.186, 0.21), (0.13, 0.185))
                ],
                0.018 * k,
                ton,
                ÉMAIL,
                n=7,
            )
        if k > 0.85:
            c.fut(q, q + Y * 0.398 * k, 0.161 * k, 0.091 * k, "ffffff", n=8)

    # Le jour entre par le sud sur la table de tri. Cruche, terrines et grains.
    a = p + X * 1.52 + Z * 1.923
    banc(a, 2.486, 1.02, 0.812)
    banc(a - Z * 0.878, 1.48, 0.442, 0.442)
    q = a + Y * 0.812
    pot(q + X * 0.692 + Z * 0.143, "40736d", 1.17, True)
    pot(q + X * 0.346 - Z * 0.218, "b5774e", 0.47)
    o.bloc(q - X * 0.637 + Y * 0.009, (0.639, 0.018, 0.994), "77918a", ÉTOFFE)
    for s in (-1, 1):
        for j in range(2):
            o.bloc(q - X * 0.637 + Y * 0.019 + Z * (s * (0.405 + 0.043 * j)), (0.632, 0.004, 0.019), "efd798", ÉTOFFE)
    b = q - X * 0.627 + Y * 0.021
    o.fut(b, b + Y * 0.061, 0.183, 0.21, "b17839", BOIS, n=12)
    o.fut(b + Y * 0.058, b + Y * 0.078, 0.207, 0.213, "e4bd70", BOIS, n=12, cap=False)
    for j in range(15):
        u = X * cos(2.4 * j) + Z * sin(2.4 * j)
        t = b + u * (0.038 * sqrt(j)) + Y * 0.106
        o.boule(t, (0.043, 0.044, 0.04), r.choice(("ae4c27", "d39132", "ca5f25")), ÉMAIL, n=6, etages=3)

    # Couchette aux lattes visibles derrière la table. Le centre reste libre.
    b = p + X * 2.39 - Z * 2.136
    banc(b, 2.535, 1.317, 0.389)
    o.taille_douce(b + Y * 0.521, (2.435, 0.277, 1.29), "f2dca6", ÉTOFFE, k=0, coupe=0.068)
    o.taille_douce(b - X * 0.417 + Y * 0.671, (1.563, 0.093, 1.328), "47695c", ÉTOFFE, k=0, coupe=0.052)
    o.taille_douce(b + X * 0.81 + Y * 0.756, (0.578, 0.21, 1.079), "ecddbd", ÉTOFFE, k=2, coupe=0.083)
    c.bloc(b + Y * 0.548, (2.433, 0.322, 1.311), "ffffff")
    for x in (-1.072, -0.98, 0.167, 0.228):
        o.bloc(b + X * x + Y * 0.72, (0.035, 0.007, 1.269), "daa75b", ÉTOFFE)
    for s in (-1, 1):
        q = b + X * (1.213 * s)
        o.taille_douce(q + Y * 0.61, (0.092, 0.63, 1.32), "8f6138", BOIS, k=2)
        c.bloc(q + Y * 0.61, (0.092, 0.63, 1.32), "ffffff")
        for d in (-1, 1):
            o.boule(q + Y * 0.95 + Z * (d * 0.564), (0.059, 0.071, 0.059), "dbac60", LAITON, n=8, etages=3)

    # Pots suspendus et bouquets d'herbes séchées, hors du passage sous la ferme.
    for s in (-1, 1):
        q = p + X * 3.721 + Z * (1.181 * s)
        pot(q + Y * 0.024, "ad5737" if s < 0 else "67877a", 1.35)
    q = p - X * 1.71 - Z * 2.812
    o.bloc(q + Y * 0.952, (1.92, 0.109, 0.42), "805234", BOIS)
    c.bloc(q + Y * 0.952, (1.92, 0.109, 0.42), "ffffff")
    for s in (-1, 1):
        a = q + X * (0.69 * s)
        o.poutre(a + Y * 0.638 - Z * 0.158, a + Y * 0.922 + Z * 0.139, 0.083, "735434", BOIS)
        pot(a + Y * 1.006, "507e73" if s < 0 else "975436", 0.757)
    for j in range(4):
        a = p - X * 2.02 - Z * (1.32 + 0.369 * j) + Y * 2.834
        b = a - Y * r.uniform(0.215, 0.366)
        o.fut(a, b, 0.012, 0.014, "654934", FER, n=5)
        for i in range(9):
            u = X * cos(i * 2.4) + Z * sin(i * 2.4)
            t = b + u * r.uniform(0.062, 0.166) - Y * r.uniform(0.19, 0.331)
            feuille(o, b, t, u.cross(Y) * 0.05, r.choice(("71833c", "93944c", "abb458")))
        o.fut(b - Y * 0.017, b + Y * 0.01, 0.029, 0.026, "c49752", LAITON, n=7)
    # Deux pots sur le seuil, contre les pierres et sous la rive du chaume.
    for s in (-1, 1):
        a = p - X * 4.612 + Z * (2.624 * s)
        o.fut(a - Y * 0.014, a + Y * 0.105, 0.301, 0.277, "977553", GRÈS, n=9)
        pot(a + Y * 0.103, "ad5e3a", 1.537)
        for j in range(14):
            u = X * cos(j * 2.39) + Z * sin(j * 2.39)
            feuille(
                o,
                a + Y * 0.705,
                a + u * r.uniform(0.173, 0.38) + Y * r.uniform(0.832, 1.223),
                u.cross(Y) * 0.074,
                r.choice(("728c39", "66923e", "aabc59")),
            )


def installer(g):
    _arbre(g)
    o = g.lot("CabaneJardin", "Jardin")
    p = g.sol(-373.0, 8364.0)
    r = Random(20127)
    _murs(g, o, p, r)
    _chaume(g, o, p, r)
    _interieur(g, o, p, r)
