"""Petites surfaces d'un mètre carré. Les UV portent le pied commun à toute la tige."""

from math import cos, sin, pi, tau
import random

from maillage import X, Y, Z, Lot, rotation, melange, BRIN, TIGE, GRAIN


def ruban(m, origine, points, largeurs, cote, tons, code):
    """Largeur décroissante. La courbure et la torsion existent avant le vent."""
    rr = (origine.x, origine.z)

    def ajout(p, couleurs):
        m.face(
            p,
            mat=code,
            uv=[rr] * len(p),
            vent=([0.0, 1.0, 0.5] if len(p) == 3 else [0.0, 1.0, 1.0, 0.0]),
            tons=couleurs,
        )

    a = points[0] - cote[0] * largeurs[0]
    b = points[0] + cote[0] * largeurs[0]
    for j in range(1, len(points)):
        if largeurs[j] < 1.0e-6:
            ajout([a, b, points[j]], [tons[j - 1], tons[j - 1], tons[j]])
        else:
            c = points[j] - cote[j] * largeurs[j]
            d = points[j] + cote[j] * largeurs[j]
            ajout([a, b, d, c], [tons[j - 1], tons[j - 1], tons[j], tons[j]])
            a, b = c, d


def racines(rng, cote):
    for i in range(cote):
        for j in range(cote):
            yield ((i + rng.random()) / cote - 0.5) * X + ((j + rng.random()) / cote - 0.5) * Z


def prairie(mat, nom, cote, resolution):
    rng = random.Random(3101 + cote)
    m = Lot("Modele_" + nom, groupe="Pépinière")
    for p in racines(rng, cote):
        hauteur = rng.uniform(0.076, 0.279) * (1.0 + 0.26 * sin(p.x * 8.0 + p.z * 6.0))
        if rng.random() < 0.077:
            hauteur *= 1.477
        penche = rng.uniform(0.225, 1.083)
        u, _, v = rotation(rng.uniform(-pi, pi) + p.x * 0.76)
        largeur = rng.uniform(0.006, 0.0113)
        torsion = rng.uniform(-1.3, 1.3)
        ton = rng.choice(["a6bd3d", "789d32", "b6c452", "92b937", "9cbe34", "80a133", "c5bf49"])
        etapes = [i / resolution for i in range(resolution + 1)]
        ruban(
            m,
            p,
            [
                p
                + Y * (hauteur * (t - 0.217 * t * t * penche) - 0.022)
                + u * penche * hauteur * t * t * 0.72
                for t in etapes
            ],
            [largeur * (1.0 - t * t) for t in etapes],
            [v * cos(t * torsion) + u * sin(t * torsion) for t in etapes],
            [melange(ton, 0.366 + 0.791 * t) for t in etapes],
            BRIN,
        )
    m.finir(mat)


def grain(m, p, q, t, rad, ton, proche, rang):
    """Deux glumes effilées de part et d'autre du rachis. Le trait clair suit l'arête."""
    u, _, v = rotation(t)
    h = rad * (3.33 + 0.39 * cos(4.883 * rang))
    centre = q + rad * u * 0.645 + Y * (h * 0.464)
    pointe = q + u * (1.304 * rad) + Y * h
    o = (p.x, p.z)

    def peau(points, couleurs, profil):
        m.face(
            points, mat=GRAIN, uv=[o] * len(points), vent=profil, tons=[melange(ton, k) for k in couleurs]
        )

    # Le bord aminci et la base brune permettent de lire les grains en contre-jour.
    largeur = v * rad * 0.86
    dos = centre + u * rad * 0.824
    gauche, droite = centre - largeur, centre + largeur
    if proche:
        axe = (pointe - q).normalized()
        avant = v.cross(axe).normalized()

        # Deux cercles ovales. Les normales sont communes aux faces voisines. Le poids
        # décrit la largeur sur la balle, utilisé pour ses nervures et son sillon.
        def couronne(t, k, pente):
            anneau = []
            for j in range(5):
                angle = tau * j / 5
                direction = cos(angle) * avant + sin(angle) * v
                x = q.lerp(pointe, t) + rad * k * (0.783 * cos(angle) * avant + 0.851 * sin(angle) * v)
                anneau.append(
                    (
                        x,
                        (direction + pente * axe).normalized(),
                        0.5 + 0.5 * sin(angle),
                        (0.714 + 0.245 * t) * (0.93 + 0.149 * cos(angle)),
                    )
                )
            return anneau

        def joindre(*coins):
            xyz, normales, largeur_balle, nuances = zip(*coins)
            m.face(
                xyz,
                mat=GRAIN,
                uv=[o] * len(coins),
                vent=largeur_balle,
                normales=normales,
                tons=[melange(ton, k) for k in nuances],
            )

        bas = couronne(0.306, 0.916, -0.363)
        haut = couronne(0.632, 0.803, 0.439)
        for i in range(5):
            j = (i + 1) % 5
            joindre((q, -axe, 0.5, 0.315), bas[j], bas[i])
            joindre(bas[i], bas[j], haut[j], haut[i])
            joindre(haut[i], haut[j], (pointe, axe, 0.5, 1.235))
        for sens in [-1, 1]:
            a = q.lerp(pointe, 0.093) + sens * 0.262 * largeur
            b = q.lerp(pointe, 0.402) + sens * 1.014 * largeur + 0.168 * rad * avant
            arrete = q.lerp(pointe, 0.529) + sens * 0.693 * largeur + 0.638 * rad * avant
            e = pointe + 0.413 * sens * largeur + 0.0039 * Y
            n = (0.96 * sens * v + 0.19 * avant).normalized()
            joindre((a, n, 0.5, 0.268), (b, n, 0.04, 0.62), (arrete, avant, 0.48, 1.301))
            joindre((b, n, 0.04, 0.62), (e, axe, 0.6, 1.051), (arrete, avant, 0.48, 1.301))
    else:
        peau([q, gauche, dos, droite], [0.281, 0.614, 1.231, 0.903], [0.5, 0.0, 0.5, 1.0])
        peau([gauche, pointe, droite, dos], [0.651, 1.18, 0.856, 1.272], [0.0, 0.5, 1.0, 0.5])
        peau([q, droite, pointe, gauche], [0.317, 0.613, 0.862, 0.777], [0.5, 1.0, 0.5, 0.0])
    barbe = pointe + (0.038 + 0.027 * abs(cos(rang * 2.347))) * Y + 0.0123 * u
    peau([pointe - 0.00094 * v, pointe + 0.00094 * v, barbe], [0.82, 1.351, 1.454], [0.0, 1.0, 0.53])


def froment(mat, nom, cote, fin, proche=False):
    rng = random.Random(740 + cote)
    m = Lot("Modele_" + nom, groupe="Pépinière")
    for p in racines(rng, cote):
        hauteur = rng.uniform(0.792, 1.045)
        u, _, v = rotation(rng.uniform(0, tau))
        penche = rng.uniform(0.017, 0.141)
        epi = p + hauteur * Y + penche * u
        teinte = rng.choice(["deb354", "e9b957", "edbf69", "ffda84", "e8c35e"])
        for lateral in [u, v]:
            ruban(
                m,
                p,
                [p - 0.063 * Y, p + Y * 0.419 + 0.021 * u, epi, epi + Y * 0.144 + u * 0.034],
                [0.0037, 0.0030, 0.0025, 0.0016],
                [lateral] * 4,
                ["805323", "c9953e", teinte, teinte],
                TIGE,
            )
        for j in range(3 if fin else 2):
            c, _, d = rotation(rng.uniform(0, tau))
            a = p.lerp(epi, 0.184 + j * 0.222) + u * (0.009 - j * 0.012)
            longueur = rng.uniform(0.125, 0.293)
            ruban(
                m,
                p,
                [
                    a,
                    a + Y * 0.139 + c * 0.059,
                    a + Y * 0.195 + c * (longueur * 0.619),
                    a + Y * 0.078 + c * longueur,
                ],
                [0.004, 0.011, 0.008, 0.0],
                [d, d, (u * 0.417 + d).normalized(), c],
                ["a26d26", "d99e38", teinte, "edc672"],
                TIGE,
            )
        sens = rng.uniform(0.0, pi)
        n = 12 if fin else 9
        for j in range(n):
            t = j / n
            q = epi + Y * (t * 0.138) + u * (0.034 * t**1.296)
            rayon = (0.00846 + 0.00247 * sin(pi * (0.17 + 0.892 * t))) * (1.0 - 0.28 * t**4)
            grain(
                m,
                p,
                q,
                sens + j * 3.037 + 0.271 * sin(9.49 * j),
                rayon,
                melange(teinte, 0.699 + 0.481 * t),
                proche,
                j,
            )
    m.finir(mat)


def tapis(mat):
    prairie(mat, "Pousse", 9, 2)
    prairie(mat, "Prairie", 15, 3)
    prairie(mat, "Drue", 23, 4)
    froment(mat, "Seigle", 10, False)
    froment(mat, "Froment", 15, True)
    froment(mat, "SeigleMur", 10, False, True)
    froment(mat, "FromentMur", 15, True, True)
