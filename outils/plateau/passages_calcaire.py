"""Grotte d’Horunka · concrétions, rives de tuf, fissures humides et végétation des galeries."""

from math import atan2, cos, pi, sin, tau
from random import Random

from ensembles_blender import limbe, radial
from maillage import (
    GRAVURE,
    LAMPE,
    LIMBE,
    MOUSSE,
    PETALE,
    ROC,
    SILEX,
    VITRE,
    X,
    Y,
    Z,
    V,
    melange,
)


def cristal(o, r, teinte, large=False):
    """Prismes couchés en éventail, double terminaison, veines variables, départ dans la gangue."""
    racine = "264256" if not large else "315853"
    n = 15 if large else 9
    for i in range(n):
        a = i * 2.4 + r.uniform(-0.49, 0.49)
        d = radial(a)
        q = d * (i / n) ** 0.66 * 0.319
        axe = (Y + d * r.uniform(0.13, 1.47) * (0.25 + i / n)).normalized()
        u = radial(a + pi / 2)
        v = axe.cross(u)
        h = (1.0 - 0.59 * i / n) * r.uniform(0.48, 1.08)
        w = min(0.151, h * 0.32) * r.uniform(0.48, 1.08)
        face = r.randrange(5, 8)
        normale = [u * cos(j * tau / face) + v * sin(j * tau / face) for j in range(face)]
        base = [q - Y * 0.093 + d * w * 0.69 for d in normale]
        milieu = [q + axe * 0.37 * h + d * w * 1.07 for d in normale]
        coiffe = [q + axe * (h - w * r.uniform(0.81, 1.39)) + d * w for d in normale]
        pointe = q + axe * h + u * w * 0.35
        for j in range(face):
            f = r.uniform(0.43, 1.18)
            ton = melange(teinte, f)
            b = melange(teinte, f * 0.44)
            o.face(
                [base[j - 1], base[j], milieu[j], milieu[j - 1]],
                mat=GRAVURE,
                tons=[racine, racine, b, b],
                vent=[0.0, 0.0, 0.21, 0.21],
            )
            o.face(
                [milieu[j - 1], milieu[j], coiffe[j], coiffe[j - 1]],
                mat=GRAVURE,
                tons=[b, b, ton, ton],
                vent=[0.21, 0.21, 0.76, 0.76],
            )
            o.face(
                [coiffe[j - 1], coiffe[j], pointe],
                mat=GRAVURE,
                tons=[ton, melange(teinte, 0.68 * f), melange(teinte, 1.58)],
                vent=[0.76, 0.76, 1.0],
            )
            if j == 0:
                o.face(
                    [milieu[j], coiffe[j], coiffe[j].lerp(coiffe[j - 1], 0.055)],
                    teinte,
                    LAMPE,
                )
    for i in range(5):
        d = radial(i * 2.39)
        o.boule(
            d * 0.233,
            (0.243, r.uniform(0.089, 0.171), 0.19),
            "70665c" if i % 2 else "6e7771",
            ROC,
            6,
            3,
        )


def bresche(o, r, k):
    """Bancs de roche fracturés. L'arrière pénètre la roche mère."""
    for j in range(3 + k % 3):
        q = X * r.uniform(-0.731, 0.731) + Y * (j * 0.223) + Z * 0.031
        w, d, h = r.uniform(0.62, 1.53), r.uniform(0.34, 0.783), r.uniform(0.32, 0.731)
        nu = r.uniform(-0.23, 0.23)
        sommets = [
            (
                cos(i * tau / 9) * r.uniform(0.81, 1.13),
                sin(i * tau / 9) * r.uniform(0.69, 1.16),
            )
            for i in range(9)
        ]
        teinte = r.choice(("a18c72", "88786c", "8a7f75", "716561", "93938b"))
        haut = None
        for f, t, e in (
            (0.66, -0.42, 0.49),
            (0.93, -0.213, 0.81),
            (1.0, 0.09, 0.96),
            (0.91, 0.303, 1.12),
            (0.63, 0.513, 1.21),
        ):
            pas = [
                q
                + X * (a * w * f + nu * t)
                + Z * (b * d * f - 0.139)
                + Y * (h * t + a * nu + b * 0.091 + r.uniform(-0.038, 0.038))
                for a, b in sommets
            ]
            if haut is None:
                o.face(pas, melange(teinte, 0.61), ROC)
            else:
                for i in range(9):
                    o.face(
                        [haut[i - 1], pas[i - 1], pas[i], haut[i]],
                        melange(teinte, e * r.uniform(0.831, 1.09)),
                        ROC,
                    )
            haut = pas
        o.face(haut[::-1], teinte, ROC)


def mousse(o, r, k):
    """Coussins de mousse et petites sporophores. Les jeunes crosses sont encore roulées."""
    tons = [
        ("4a723e", "91b354", "d7d971"),
        ("2d6c61", "52aba0", "a5edd1"),
        ("7d5531", "c6833b", "f7c275"),
    ][k]
    for j in range(11):
        u = radial(j * 2.4)
        q = u * r.uniform(0.06, 0.497)
        o.boule(
            q,
            (r.uniform(0.12, 0.28), r.uniform(0.072, 0.179), r.uniform(0.088, 0.215)),
            melange(tons[0], r.uniform(0.65, 1.58)),
            MOUSSE,
            6,
            3,
        )
    for j in range(16):
        d = radial(j * 2.403)
        t = d.cross(Y)
        q = d * r.uniform(0.061, 0.441) + Y * 0.08
        h = r.uniform(0.097, 0.36)
        if j % 5 == 1:
            a = q + Y * h
            o.courbe(
                [
                    q,
                    a + d * 0.06,
                    a + d * 0.105 + Y * 0.037,
                    a + d * 0.126,
                    a + d * 0.11 - Y * 0.027,
                ],
                [0.009, 0.008, 0.007, 0.007, 0.005],
                tons[1],
                LIMBE,
                4,
            )
        else:
            p = q + Y * h + d * r.uniform(0.09, 0.27)
            milieu = q.lerp(p, 0.56) + Y * 0.046
            limbe(
                o,
                [q, milieu - t * 0.051, p, milieu + t * 0.045],
                tons[1],
                tons=[tons[0], tons[1], tons[2], tons[1]],
            )
    for i in range(5):
        q = radial(i * 2.4) * r.uniform(0.091, 0.39)
        h = Y * r.uniform(0.147, 0.256)
        o.fut(q, q + h, 0.008, 0.005, tons[1], LIMBE, 4)
        o.boule(q + h, (0.022, 0.028, 0.022), tons[2], PETALE, 5, 3)


def cannelures(o, r, k):
    """Orgues de calcite et franges ocres sous les surplombs."""
    for i in range(11):
        p = X * (i * 0.123 - 0.619) + Z * (0.184 * sin(i * 1.07) + 0.052)
        h = r.uniform(0.53, 1.34) * (0.64 + 0.36 * cos((i - 5) * 0.49 + k))
        ton = r.choice(("ddc8a9", "a98f72", "af9882", "c2ab86"))
        u = Z * 0.081 + X * r.uniform(-0.065, 0.065)
        o.courbe(
            [
                p + Y * 0.371,
                p,
                p + u - Y * h * 0.28,
                p - u * 0.49 - Y * h * 0.64,
                p + u * 0.36 - Y * h,
            ],
            [0.12, 0.171, 0.098, 0.054, 0.009],
            ton,
            SILEX,
            7,
            lisser=True,
        )
        if i % 3 == 0:
            o.fut(
                p + Z * 0.13 - Y * h * 0.16,
                p + Z * 0.163 - Y * h * 0.46,
                0.031,
                0.003,
                "b39d72",
                SILEX,
                6,
            )


def vivaces(o, r, k):
    """Feuilles nervurées et tiges fleuries au bord des suintements."""
    feuille, pointe, bord, clair = [
        ("307e64", "6bc693", "f39f48", "ffe2a1"),
        ("306257", "88ad54", "c76f77", "fbdbbc"),
        ("45585d", "669699", "7ad0f3", "c3fffb"),
    ][k]
    for i in range(16):
        u = radial(i * 2.4)
        n = u.cross(Y)
        longueur = r.uniform(0.228, 0.549)
        a = u * r.uniform(0.096, 0.294)
        b = a + u * longueur + Y * r.uniform(0.246, 0.533)
        c = a.lerp(b, 0.55) + Y * 0.153
        larg = n * r.uniform(0.056, 0.116)
        base = a - Y * 0.064
        limbe(
            o,
            [base, c - larg, b, c + larg],
            feuille,
            coeur=c + Y * 0.019,
            tons=["223f35", feuille, pointe, feuille],
        )
        if i % 4 == 0:
            o.courbe([base, c + Y * 0.023, b], [0.011, 0.008, 0.001], pointe, LIMBE, 4)
    for j in range(4):
        u = radial(2.4 * j)
        p = u * 0.173
        q = p + Y * r.uniform(0.29, 0.635) + u * r.uniform(0.086, 0.181)
        o.courbe(
            [p - Y * 0.042, p.lerp(q, 0.53) - u * 0.08, q],
            [0.014, 0.011, 0.007],
            feuille,
            LIMBE,
            5,
        )
        for i in range(6):
            d = radial(i * tau / 6) + Y * 0.398
            n = Y.cross(d)
            f = q + d * 0.064
            limbe(
                o,
                [q, f + n * 0.036, d * 0.11 + q + Y * 0.025, f - n * 0.036],
                bord,
                PETALE,
                tons=[clair, bord, clair, bord],
            )
        o.boule(
            q + Y * 0.032,
            (0.032, 0.042, 0.032),
            clair,
            LAMPE if k == 2 else PETALE,
            6,
            4,
        )


def modeles(modele):
    r = Random(13470)
    for i in range(3):
        mousse(modele(f"Mousse{i}"), r, i)
        bresche(modele(f"Breche{i}"), r, i)
        cannelures(modele(f"Orgue{i}"), r, i)
        vivaces(modele(f"Fleurs{i}"), r, i)


def plafond(g):
    """Intersection contre le maillage qui sert aussi au vol. Le plan continu
    peut s'écarter du plafond triangulé, notamment aux arêtes de la voûte."""
    from mathutils.bvhtree import BVHTree

    o = g.sol
    arbre = BVHTree.FromPolygons([(x, z, -y) for x, y, z in o.sommets], o.faces)

    def toit(x, z, *, obligatoire=False):
        pied = g.point(x, z, 1.31)
        t, _, _, _ = arbre.ray_cast(pied, Y, 20.0)
        if t is None and obligatoire:
            raise ValueError(f"Plafond absent à l’attache {x:.2f} {z:.2f}")
        return t if t is not None else pied + Y * (g.p.plafond(x, z) - 1.31)

    return toit


def vasque(g, x, z, w, d):
    """Suintement de pente, marche de tuf et miroir irrégulier au ras du sol."""
    r = Random(int(3104 + x - z))
    q = g.point(x, z, 0.057)
    frais = x < -80
    o = g.lot("Gours" if frais else "Sources")
    bord = []
    for j in range(84):
        a = j * tau / 84
        k = (
            1.0
            + 0.097 * sin(3 * a + 0.9)
            + 0.125 * sin(5 * a)
            + 0.043 * sin(11 * a)
            + r.uniform(-0.041, 0.041)
        )
        p = q + X * (cos(a) * w * 0.29 * k) + Z * (sin(a) * d * 0.261 * k)
        bord.append(p)
    # La seconde coordonnée UV suit la profondeur optique de la rive au fond.
    # Elle ne dépend pas de la triangulation des dalles.
    # Le dernier tronçon de l'annexe va au centre de la vasque. Il coupe la
    # lèvre du côté de l'arrivée. Ici, le dépôt cède la place à un gué bas.
    for j, p in enumerate(bord):
        gue = not g.libre(p.x, p.z, 1.49)
        u = bord[j - 1]
        o.face(
            [q, p, u],
            "3c9f96" if frais else "5e8e91",
            VITRE,
            uv=[(0.0, 0.0), (1.0, 1.0), (0.0, 1.0)],
        )
        bas, haut = 0.0, 0.0
        for f, ton in [
            (0.977, "aea58e"),
            (1.02, "c4b393"),
            (1.079, "9d916e"),
            (1.128, "676751"),
        ]:

            def rive(i):
                t = q + (bord[i] - q) * f
                y = (
                    (0.079 + 0.071 * sin(i * 0.42) + 0.026 * cos(i * 2.52))
                    if f == 1.02
                    else (0.045 * sin(i * 0.64) if f == 1.079 else -0.147)
                )
                return t + Y * y

            a, b = rive(j - 1), rive(j)
            if bas:
                o.face([bas, haut, b, a], melange(ton, r.uniform(0.81, 1.06)), SILEX)
            bas, haut = a, b
        if j % 2 == 0:
            t = q.lerp(p, r.uniform(0.96, 1.12))
            k = r.uniform(0.16, 0.71) * (0.32 if gue else 1.0)
            o.boule(
                t - Y * 0.091,
                (k * 0.77, k * r.uniform(0.34, 0.91), k),
                r.choice(("807768", "726b5f", "87775e", "ada18a")),
                ROC,
                7,
                3,
            )
        if r.random() < 0.51:
            t = q.lerp(p, r.uniform(1.0, 1.16))
            g.poser(
                "Mousse" + str(1 if j % 5 else 0),
                t - Y * 0.037,
                r.random() * tau,
                r.uniform(0.38, 0.93) * (0.29 if gue else 1.0),
            )
        if j % 13 in (3, 6):
            t = q.lerp(p, 1.076)
            g.poser(
                "Fleurs" + str(2 if j % 5 else 1),
                t - Y * 0.049,
                r.random() * tau,
                r.uniform(0.42, 0.84) * (0.24 if gue else 1.0),
            )
        if j in (3, 12, 32, 49, 71):
            t = q.lerp(p, 1.115)
            g.poser("Druse" + str(j % 3), t - Y * 0.056, j * 0.78, r.uniform(0.57, 1.27) * (0.17 if gue else 1.0))
    g.info["bassins"].append([round(v, 4) for v in q])
    # Orgues de calcite au-dessus de la source, banquettes étagées et deux filets
    # fracturés sur le gradin. Le côté sud reste libre à l'arrivée du joueur.
    coteau = q - Z * (d * 0.325) + X * (1.16 if frais else -1.02)
    for j in range(8):
        u = coteau + X * ((j - 3.5) * 0.8)
        m = 0.74 + 1.23 * sin(j * 0.466)
        h = g.p.plafond(u.x, u.z)
        g.poser(f"Breche{j % 3}", u - Z * 0.77 - Y * 0.38, 0.0, (1.161, m * 1.67, 1.86))
        g.poser(
            f"Orgue{j % 3}",
            u - Z * 0.63 + Y * (h - 0.59),
            0.34 * sin(j),
            (1.49, 2.1 + 0.77 * cos(j), 1.37),
        )
        g.poser(
            f"Breche{(j + 1) % 3}",
            u + Y * (h - 0.97) - Z * 0.63,
            0.0,
            (1.27, 2.1, 1.82),
        )
        g.poser(f"Mousse{j % 2}", u + Z * 0.56, j, (0.97, 0.83, 1.37))
        if j % 2:
            g.poser("Fleurs2", u + Z * 0.436, j * 0.51, 1.26)
    for i in range(3):
        t = coteau + X * (i * 1.31 - 1.22) + Z * 0.87
        g.poser(f"Breche{i}", t - Y * 0.422, 0.18 * (i - 1), (1.306, 1.42, 0.939))
        g.poser("Druse1" if frais else "Druse2", t + Y * 0.49, i, 1.1)
    g.eclairer(q + Y * 1.83, "74e3e5" if frais else "7fa9ff", 8.6, 2.17)
    g.eclairer(coteau + Y * 2.76 + Z * 1.59, "61f4d0" if frais else "ffb868", 7.37, 3.8)
    g.eclairer(q + Y * 5.45, "98ddeb" if frais else "deb5ff", 9.36, 2.86)
    g.rayon(q + Y * 6.79 - Z * 2.13, q + X * 1.719 + Z * 0.68, 2.397, "8eddff", 0.85)
    return q


def galerie(g, rives, normales):
    """Variations de surplomb, petites émergences et raccord des concrétions."""
    from filons_001 import affleurements

    toit = plafond(g)
    affleurements(g, toit)
    r = Random(1708)
    poses = g.info["motifs"]
    # Lèvres latérales plus fines au contact de l'argile.
    for i, t in enumerate(poses["Crete1"]):
        if i % 2 and t[5] < 3.2 and t[1] < 10.0:
            g.poser("Eclats0", g.point(t[0], t[2]), t[3], 1.03)
    # Recaler les stalactites sur la vraie voûte. Retirer les rares points
    # situés hors de son contour plutôt que suspendre leur centre dans le vide.
    for cle in [k for k in poses if k.startswith("Draperie")]:
        for m in poses[cle]:
            t = toit(m[0], m[2])
            m[1] = round(t.y + 0.068, 4)
            m[5] = round(min(m[5], max(0.32, t.y - g.p.hauteur(t.x, t.z) - 2.84)), 4)
    for a, b in rives:
        x, z = a
        q = g.point(x, z)
        n = V((normales[a].real, 0, normales[a].imag))
        d = (g.point(*b) - q).length
        yaw = atan2(-n.x, n.z)
        h = g.p.plafond(x, z)
        haut = q + Y * h
        zone = sin(0.134 * x + 0.104 * z) + 0.61 * cos(0.35 * z - 0.126 * x)
        if r.random() < d * 0.448:
            k = r.uniform(0.93, 1.62)
            # Une banquette oblique suit la paroi sans envahir les petits conduits.
            if not g.libre(x, z, 2.08):
                k = min(k, .914)
            j = r.randrange(3)
            g.poser(
                f"Breche{j}",
                q - n * 0.32 - Y * 0.103,
                yaw,
                (k, r.uniform(0.581, 1.63), r.uniform(0.611, 1.26)),
            )
            if zone > 0.11:
                g.poser("Mousse" + str(int(z < 54)), q + n * 0.345, yaw, (1.19, 0.94, 0.674))
        if r.random() < d * 0.39:
            k = r.uniform(0.71, 1.392)
            g.poser(
                f"Breche{r.randrange(3)}",
                haut - Y * min(1.65, h - 2.95) + n * 0.317,
                yaw,
                (r.uniform(1.16, 1.86), max(1.2, min(1.93, h - 2.91)), 1.18),
            )
            if zone < 0.41:
                t = q + n * r.uniform(0.574, 0.847)
                attache = toit(t.x, t.z)
                longueur = min((attache.y - t.y - 2.71) * 0.737, k * 1.53)
                if longueur > 0.38:
                    g.poser(f"Orgue{r.randrange(3)}", attache, yaw, (k, longueur, k))
        if zone < -1.02 and r.random() < d * 0.29:
            g.poser(
                f"Breche{r.randrange(3)}",
                q + Y * 1.34 - n * 0.368,
                yaw,
                (1.01, 1.027, 1.028),
            )
        if r.random() < d * 0.133:
            t = q + n * r.uniform(0.21, 0.648)
            taille = r.uniform(0.4, 0.99)
            if not g.libre(t.x, t.z, 1.68):
                taille *= .56
            g.poser("Fleurs" + str(0 if z > 105 else 2), t, yaw, taille)
        if z > 132.0 or z < -151 and abs(x - 84) < 3.0:
            if r.random() < d * 0.39:
                g.poser("Fronde0", q + n * 0.319, yaw, r.uniform(0.78, 1.39))
                g.poser("Mousse0", q + n * 0.51, yaw, 1.18)
    # Bancs inclinés sur les marches. La masse de roche varie de côté
    # sans former deux bordures de cristal identiques.
    for i in range(15):
        s = (-1, 1, 1)[i % 3]
        q = g.point(84 + 2.32 * s, -142.78 - i * 1.769, -0.186)
        g.poser(f"Breche{i % 3}", q, s * pi * 0.5, (1.12, r.uniform(1.16, 2.96), 1.282))
        if i % 2:
            g.poser("Mousse0", q - X * s * 0.505 + Y * 0.14, i, 1.223)
    for j, (x, z, w, d, typ) in enumerate(g.p.pieces):
        if typ == "goutte":
            q = vasque(g, x, z, w, d)
            g.humidite(q, toit, r)
        if typ == "nef":
            for i in range(3):
                g.eclairer(
                    g.point(84.23, -111.0 - i * 9.471, 6.75), ("a9deeb", "dbc19b", "f7cf85")[i], 14.55, 3.8
                )
            # Une seconde assise de piliers crénelés masque les pieds des
            # grands massifs. Les dimensions restent libres sur l'axe.
            for s in (-1, 1):
                for i in range(3):
                    t = g.point(84 + s * (4.1 + 0.35 * i), -113.7 - i * 9.54)
                    for j in range(5):
                        u = radial(j * 1.17 + 0.84) * 1.17
                        g.poser(
                            "Breche" + str(j % 3),
                            t + u - Y * 0.22,
                            atan2(-u.x, u.z),
                            (0.68, 0.58 + 0.58 * (j % 3), 0.756),
                        )
                    g.poser("Druse" + str(2 if s > 0 else 0), t - X * 1.53 * s + Z * 1.25, 1.3, 1.12)
                    g.poser("Fleurs" + str(1 if s > 0 else 2), t - X * 1.416 * s + Z * 1.725, 1.56, 1.12)
        if typ == "nef":
            for s in (-1, 1):
                for i in range(7):
                    y = -108.7 - i * 4.408
                    q = g.point(84 + s * r.uniform(3.21, 4.35), y)
                    g.poser(
                        "Breche" + str(i % 3),
                        q - Y * 0.139,
                        pi * 0.5 * s,
                        (1.267, 0.86, 1.05),
                    )
                    g.poser(
                        "Mousse1" if s < 0 else "Mousse2",
                        q - X * s * 0.539,
                        pi * 0.5 * i,
                        1.09,
                    )
                    g.poser(
                        "Fleurs2" if s < 0 else "Fleurs0",
                        q - X * s * 0.746,
                        i * 2.14,
                        0.984,
                    )
                for i in range(5):
                    a = toit(84 + s * r.uniform(2.89, 5.6), -109.0 - i * 4.456)
                    g.poser(f"Orgue{i % 3}", a, 0.3 * i, (1.628, 3.04, 1.386))
        if typ in ("roche", "goutte"):
            # Repères différents dans les poches latérales.
            for k in range(4):
                t = j * 0.76 + k * 0.61
                u, v = x + cos(t) * w * 0.346, z + sin(t) * d * 0.338
                if g.libre(u, v, 1.92):
                    q = g.point(u, v)
                    g.poser("Mousse" + str(j % 3), q, t, 1.275)
                    g.poser("Fleurs" + str((j + 2) % 3), q + Z * 0.381, t, 1.35)
                    if k == 1:
                        g.eclairer(
                            q + Y * 1.62,
                            ("de9056", "779deb", "90efd2")[j % 3],
                            6.1,
                            1.95,
                        )
