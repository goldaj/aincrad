"""La montée le long de la paroi du 002 et le seuil haut.

L022 en traduction chinoise donne un tour et le motif des arbres noueux.
R 116 m, 72 seuils et 288 cordes viennent du plan choisi par le projet.
"""

from math import cos, sin, tau
from random import Random

from maillage import BLOC, BOIS, CUIVRE, GRÈS, LAITON, LAMPE, V, X, Y, Z, ÉMAIL, melange
from ensembles_blender import anneau


def _feuille(o, base, bout, ton, echelle=1.0):
    """Limbes en relief. Deux plis se croisent sur une nervure en laiton."""
    axe = bout - base
    travers = axe.cross(X).normalized() * (0.087 * echelle)
    nervure = base + axe * 0.427 - X * (0.073 * echelle)
    bord = [
        base,
        base + axe * 0.34 + travers,
        base + axe * 0.69 + travers * 0.83,
        bout,
        base + axe * 0.63 - travers * 0.85,
        base + axe * 0.28 - travers,
    ]
    for k, p in enumerate(bord):
        o.face([bord[k - 1], p, nervure], melange(ton, 0.83 + 0.061 * k), ÉMAIL)
    o.courbe([base, nervure, bout], [0.013, 0.009, 0.003], "edc074", LAITON, 5)


def _ecorce(o, ligne, u, s, rayons):
    # Le fil du bois se courbe autour des insertions de branches.
    for j in range(7):
        pts = []
        for i, a in enumerate(ligne[:-1]):
            for f in (0.0, 0.33, 0.67):
                t = (j - 3) * 0.319 + 0.12 * sin(2.06 * (i + f) + 1.24 * j + s)
                r = rayons[i] + (rayons[i + 1] - rayons[i]) * f
                pts.append(
                    a.lerp(ligne[i + 1], f) + (u * sin(t) - X * cos(t)) * r * 0.971
                )
        o.courbe(
            pts,
            [0.009 + 0.015 * (1 - k / len(pts)) for k in range(len(pts))],
            ("593123", "b66e3a", "8d4a2d")[j % 3],
            BOIS,
            n=5,
            lisser=True,
        )
    for i in [2, 5, 7]:
        centre = ligne[i] - X * (rayons[i] * 0.955)
        for k in range(2):
            r = rayons[i] * (0.39 - 0.155 * k)
            anneau(
                o,
                centre - X * k * 0.017,
                u,
                Y,
                r,
                0.023 - 0.006 * k,
                "aa6540" if k == 0 else "492519",
                BOIS,
                14,
                rayon_v=r * 1.73,
            )


def _porte(g):
    """Deux arbres de bois sombre en relief, leurs branches se rejoignent en ogive."""
    o = g.lot("PorteRacines")
    r = Random(23087)
    centre = V((1.67, 12.60, -116))
    orme, eclat, nuit = "835037", "d8a85c", "15293b"
    h = 5.84
    # Le dernier seuil mène à la sous-face du 003. Pas d’accès au plateau suivant.
    o.bloc(centre + Y * h * 0.5 + X * 0.29, (0.52, h, 6.4), nuit, BLOC)
    g.contact.face(
        [
            centre - Z * 3.2,
            centre + Z * 3.2,
            centre + Z * 3.2 + Y * h,
            centre - Z * 3.2 + Y * h,
        ]
    )
    for s in (-1, 1):
        u = Z * s
        p = centre + u * 2.52
        for j in range(10):
            q = centre + u * (0.137 + 0.236 * j) + Y * 2.39
            o.bloc(
                q - X * 0.033,
                (0.14, 4.78, 0.232),
                melange("40524c", r.uniform(0.82, 1.04)),
                BOIS,
            )
        for t in (0.0, 0.39, 4.5):
            o.bloc(
                centre + u * 1.225 + Y * (t + 0.082) - X * 0.13,
                (0.158, 0.158, 2.4),
                eclat,
                LAITON,
            )
        for k in range(6):
            y = (k + 0.5) * 0.8
            o.bloc(p + Y * y, (0.79, 0.786, 0.72), "51636c", GRÈS)
            o.bloc(p + Y * (y + 0.348), (0.837, 0.04, 0.777), eclat, CUIVRE)
            o.fut(
                p + Y * (y - 0.393) - X * 0.45,
                p + Y * (y + 0.385) - X * 0.45,
                0.129,
                0.124,
                "ae8651",
                LAITON,
                10,
            )
        o.bloc(p + Y * 0.336, (1.02, 0.654, 0.96), "685447", GRÈS)
        o.bloc(p + Y * 4.676, (1.09, 0.312, 0.98), "cc9155", LAITON)

        # Tronc sinueux distinct sur chaque vantail, racines et ramures bifurquées.
        def noeud(z, y, d=0.264, cote=u):
            return centre + cote * z + Y * y - X * d

        ligne = [
            noeud(
                1.43 + 0.195 * sin(k * 1.44 + s) + 0.124 * cos(k * 2.07),
                0.215 + 0.394 * k,
                0.29 + 0.083 * sin(1.07 * k),
            )
            for k in range(10)
        ]
        rayons = [0.335, 0.267, 0.233, 0.22, 0.174, 0.149, 0.158, 0.135, 0.091, 0.067]
        o.courbe(ligne, rayons, orme, BOIS, n=11, lisser=True)
        _ecorce(o, ligne, u, s, rayons)
        for k in range(7):
            z = 0.195 + 0.294 * k
            cle = ligne[k % 2 + 1]
            o.courbe(
                [
                    cle,
                    cle.lerp(noeud(z, 0.55), 0.632) - X * r.uniform(0.09, 0.15),
                    noeud(z, 0.227, 0.332),
                    noeud(z + 0.063, 0.11, 0.235),
                ],
                [0.159, 0.126, 0.074, 0.017],
                melange(orme, r.uniform(0.81, 1.29)),
                BOIS,
                n=7,
                lisser=True,
            )
        # Deux ramures étagées et des rameaux plus fins enroulés vers la clef.
        for k in range(8):
            c = ligne[3 + k // 2 + (k > 5)]
            dz = 1 if k % 2 else -1
            z = (2.125 if dz > 0 else 0.29) + r.uniform(-0.109, 0.11)
            y = min(4.426, (c - centre).y + 0.88 + r.random() * 0.42)
            b = noeud(z, y, 0.284)
            a = c.lerp(b, 0.43) - X * 0.109 - Y * 0.139
            ligne_b = [c, a, a.lerp(b, 0.59) + u * 0.111 * dz, b]
            o.courbe(
                ligne_b,
                [0.144, 0.085, 0.055, 0.022],
                melange(orme, 1.09),
                BOIS,
                n=8,
                lisser=True,
            )
            o.courbe(
                [p - X * f for p, f in zip(ligne_b, (0.136, 0.081, 0.051, 0.021))],
                [0.022, 0.016, 0.012, 0.004],
                "ae6940",
                BOIS,
                n=5,
            )
            for i in range(4):
                t = ligne_b[1 + i // 2].lerp(
                    ligne_b[2 + i // 2], 0.205 + 0.49 * (i % 2)
                )
                cote = dz * (-1) ** i
                bout = t + u * (0.092 * cote) + Y * r.uniform(0.048, 0.138) - X * 0.086
                o.fut(t, bout, 0.038, 0.018, orme, BOIS, 6)
                for j in [-1, 1]:
                    pointe = (
                        bout
                        + u * (0.18 * cote + j * 0.134)
                        + Y * (0.206 - 0.148 * cote * j)
                        - X * 0.049
                    )
                    ton = ("a1c653", "5ea87b", "dcb04e", "459380")[(i + k + j) % 4]
                    _feuille(o, bout, pointe, ton, 0.72 + 0.26 * r.random())
                if (i + k) % 3 == 0:
                    o.boule(
                        bout - X * 0.057, (0.049, 0.055, 0.049), "ebd997", LAMPE, 7, 4
                    )
        # Attaches et contreplaques des deux anneaux.
        pivot = noeud(0.254, 2.016, 0.243)
        o.fut(pivot + X * 0.123, pivot - X * 0.021, 0.123, 0.098, "45362c", CUIVRE, 10)
        o.fut(pivot, pivot - X * 0.135, 0.043, 0.063, "d99748", LAITON, 8)
        o.boule(pivot - X * 0.146, (0.053, 0.054, 0.054), "ffe48c", LAITON, 8, 4)
        anneau(o, noeud(0.254, 1.894, 0.34), Z, Y, 0.123, 0.032, eclat, LAITON, 24)
        for k in range(11):
            a = k / 11

            def clef(t, bas, cote=u):
                return (
                    centre
                    + cote * (2.94 * (1.0 - t))
                    + Y * (4.812 + 0.854 * (1.0 - (1.0 - t) ** 1.72) + bas)
                )

            face = [
                clef(a, -0.127),
                clef(a + 0.088, -0.127),
                clef(a + 0.088, 0.106),
                clef(a, 0.106),
            ]
            o.face(
                [q - X * 0.46 for q in face],
                melange("bc854c", r.uniform(0.82, 1.19)),
                CUIVRE,
            )
            for f in range(4):
                b, c = face[f - 1], face[f]
                o.face([b, c, c - X * 0.46, b - X * 0.46], eclat, LAITON)
    anneau(o, centre + Y * 5.19 - X * 0.532, Z, Y, 0.43, 0.048, eclat, LAITON, 32)
    o.boule(
        centre + Y * 5.19 - X * 0.492, (0.116, 0.342, 0.342), "cefdb2", LAMPE, 16, 8
    )
    g.eclairer(centre - X * 1.786 + Y * 3.29, "ffdb9c", 8.65, 2.23)
    g.eclairer(centre - X * 0.921 + Y * 5.06, "85dfc7", 5.716, 1.344)


def montee(g):
    """Les peaux de marche, les contacts et les marches visibles ont le même axe."""
    o = g.lot("Galerie")
    app = g.contact
    r = Random(77840)
    p = g.p
    axe = p.axe[p.depart_spirale :]
    marches = p.cotes[p.depart_spirale :]
    assert len(axe) == len(marches) == 289

    def trace(i, lateral=0, h=0):
        x, z = axe[i]
        e = 1 + lateral / 116.0
        return V((x * e, marches[i] + h, z * e))

    # Limites du retour et du départ, superposées à 12,60 m d’écart.
    def face(pts, teinte, mat=BLOC):
        app.face(pts)
        o.face(pts, teinte, mat)

    def clos(a, b, y=5.84):
        face([a, b, b + Y * y, a + Y * y], "3d5567", GRÈS)

    for i in range(288):
        phase = i // 72
        ton = ("435868", "385f65", "525276", "755e56")[phase]
        lumiere = ("dbab6d", "74edbe", "b9d1ff", "ffe89b")[phase]
        a, b = trace(i, -3.2), trace(i, 3.2)
        c, d = trace(i + 1, -3.2), trace(i + 1, 3.2)
        # Sous la volée, il reste assez de place pour le début du virage.
        app.face([a, c, d, b])
        face(
            [a + Y * 5.84, b + Y * 5.84, d + Y * 5.84, c + Y * 5.84],
            melange(ton, 0.739),
            GRÈS,
        )
        # Seuil de 17,5 cm toutes les quatre cordes, appui lisse.
        h = marches[(i // 4) * 4] + 0.0875
        a0, b0, c0, d0 = [V((v.x, h, v.z)) for v in (a, b, c, d)]
        o.face([a0, c0, d0, b0], melange("a1a7ad", 0.92 + 0.113 * r.random()), BLOC)
        if i % 4 == 0:
            o.face([a0, b0, b0 - Y * 0.176, a0 - Y * 0.176], g.metal, GRÈS)
            o.poutre(a0 + Y * 0.006, b0 + Y * 0.006, 0.049, g.metal, LAITON, 0.061)
        for s, q, t in [(-1, a, c), (1, b, d)]:
            if i < 2 and s < 0:
                # La baie au départ de la spirale se ferme à x=3,20.
                if i == 1:
                    q = q.lerp(t, (3.2 - q.x) / (t.x - q.x))
                    pied = V((3.2, 0.0, -112.8))
                    face([pied, q, q + Y * 5.84, pied + Y * 5.84], ton)
                else:
                    continue
            n = V((q.x, 0, q.z)).normalized() * (-s)
            face(
                [q, t, t + Y * 5.84, q + Y * 5.84],
                melange(ton, 0.96 + 0.127 * r.random()),
                GRÈS,
            )
            for y, e, k in [
                (0.22, 0.32, "536572"),
                (1.09, 0.098, "ac8858"),
                (4.79, 0.215, "51667a"),
                (5.26, 0.224, "886744"),
            ]:
                o.poutre(
                    q + Y * y + n * 0.076,
                    t + Y * y + n * 0.076,
                    e,
                    k,
                    LAITON if y == 1.09 else GRÈS,
                    0.193,
                )
            if i % 4 == 2:
                for v0, ep in [(0.0, 0.39), (4.777, 0.463)]:
                    o.fut(q + Y * v0, q + Y * (v0 + 0.504), ep, ep, "8b805f", CUIVRE, 8)
                o.fut(q + Y * 0.41, q + Y * 4.86, 0.263, 0.173, "69737f", GRÈS, 9)
                o.fut(q + Y * 0.43, q + Y * 0.586, 0.32, 0.282, "d0ad63", LAITON, 10)
                o.fut(q + Y * 4.577, q + Y * 4.656, 0.292, 0.294, "c8a265", LAITON, 10)
        if i % 4 == 2:
            largeur = (b - a).normalized()
            o.poutre(a + Y * 5.222, b + Y * 5.222, 0.552, ton, GRÈS, 0.496)
            for u in (-1, 1):
                q = trace(i, 2.85 * u)
                o.poutre(
                    q + Y * 4.317,
                    q + Y * 5.14 - largeur * (1.106 * u),
                    0.245,
                    g.metal,
                    LAITON,
                    0.257,
                )
            q = trace(i)
            if i % 8 == 2:
                g.poser("Suspendu" + str(phase), q + Y * 4.872, i * tau / 288, 0.926)
            else:
                g.poser("Lanterne", q + Y * 4.882, i * tau / 288, 0.82)
            g.eclairer(q + Y * 3.821, lumiere, 9.95, 2.178)
            g.chevron(q, (trace(i + 1) - q).normalized())
            for cote in [-1, 1]:
                j = trace(i, cote * 2.83)
                o.boule(j + Y * 0.94, (0.083, 0.101, 0.083), lumiere, LAMPE, 8, 4)
        for x in [-1.22, 1.22]:
            u = trace(i, x)
            v = trace(i + 1, x)
            a1 = V((u.x, h + 0.019, u.z))
            b1 = V((v.x, h + 0.019, v.z))
            o.poutre(a1, b1, 0.034, g.metal, LAITON, 0.06)
    debut = trace(0)
    # Couloir venant de l'arène. Sa dernière face est à Z=-112,8.
    a, b = trace(0, -3.2), trace(0, 3.2)
    c, d = a - X * 3.2, b - X * 3.2
    face([c, a, b, d], "a1a7ad")
    face([q + Y * 5.84 for q in (c, d, b, a)], "40526a", GRÈS)
    clos(c, d)
    clos(d, b)
    # La découpe de l'arrivée du couloir épouse la corde de l'anneau.
    u = trace(1, -3.2)
    t = trace(2, -3.2)
    v = u.lerp(t, (3.2 - u.x) / (t.x - u.x))
    face([a, a + X * 3.2, v, u], "a1a7ad")
    face([q + Y * 5.84 for q in (a, u, v, a + X * 3.2)], "40526a", GRÈS)
    face(
        [c + Y * 5.0, a + X * 3.2 + Y * 5.0, a + X * 3.2 + Y * 5.84, c + Y * 5.84],
        "685741",
        GRÈS,
    )
    g.eclairer(debut + Y * 3.41, "a7cbe8", 7.1, 2.22)
    a, b = trace(288, -3.2), trace(288, 3.2)
    c, d = a + X * 1.67, b + X * 1.67
    face([a, c, d, b], "bab694")
    face([q + Y * 5.84 for q in (a, b, d, c)], "68594c", GRÈS)
    clos(a, c)
    clos(b, d)
    o.face([a, b, b - Y * 0.09, a - Y * 0.09], "af9861", LAITON)
    _porte(g)
