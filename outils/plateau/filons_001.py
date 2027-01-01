"""Les deux chemins de la grotte d'Horunka et leurs affluents. Plan V2 du premier plateau."""

from math import atan2, cos, sin, tau, pi
from random import Random

from concretions import banc_rocheux, conque, draperie, gerbe
from maillage import BOIS, LAMPE, LIMBE, ROC, X, Y, Z, melange


# Calcaire chargé d'oxydes, veines de cuivre et concrétions froides.
MIEL = ("594238", "ca7130", "ffd17a", "fff0bd")
ECUME = ("283e4c", "267878", "64c6b7", "c0f6ec")
GLACE = ("47425c", "615a92", "93b4ef", "d3efff")
IVOIRE = ("594841", "a7735f", "e2bab1", "fff3cf")
FOUGERE = ("273833", "628943", "96ce6d", "e0f8a0")
CORAIL = ("62313d", "b7533a", "eb7841", "ffc486")


def voile(g, toit, centre, axe, largeur, hauteur, plis, palette, creux, graine, clarté=0.55):
    """Le pli naît du toit triangulé. Son bord respecte la hauteur libre de marche."""
    x, z = centre
    u = axe.normalized()
    n = u.cross(Y)

    def profil(t):
        devers = 0.14 * sin(2 * pi * t + graine) + creux * sin(pi * t)
        p = X * x + Z * z + u * (largeur * (t - 0.5)) + n * devers
        a = toit(p.x, p.z, obligatoire=True)
        courbe = 0.71 + 0.26 * cos(tau * t + graine * 0.035) + 0.067 * cos(3 * pi * t + 0.5)
        h = min(a.y - g.p.hauteur(p.x, p.z) - 2.69, hauteur * courbe)
        if h < 0.13:
            raise ValueError(f"Garde au sol insuffisante sous le pli {graine}")
        return a + Y * 0.437, a - Y * h + n * (0.136 * sin(5 * t + graine))

    draperie(g.art, profil, plis, min(0.241, 0.205 * largeur / plis), palette, graine, clarté)


def racines(g, toit, centre, axe, graine):
    """Des racines roulent dans une fente. Les ramifications s'arrêtent à différentes hauteurs."""
    r = Random(graine)
    x, z = centre
    u = axe.normalized()
    n = u.cross(Y)
    for k in range(3):
        q = X * x + Z * z + n * (k - 1) * 0.243
        points = []
        for j in range(9):
            c = q + u * (0.29 * (j - 4)) + n * (0.187 * sin(j * 1.12 + k))
            p = toit(c.x, c.z, obligatoire=True)
            points.append(p - Y * (sin(j * pi / 8) * (0.67 + 0.216 * cos(j + k)) - 0.16))
        g.art.courbe(
            points, [0.17, 0.109, 0.126, 0.092, 0.093, 0.081, 0.066, 0.059, 0.03], "6b4732", BOIS, 7, lisser=True
        )
        for j in range(1, 8):
            a = points[j]
            h = min(r.uniform(0.39, 1.33), a.y - g.p.hauteur(a.x, a.z) - 2.62)
            if h < 0.17:
                continue
            v = Y * (-h)
            m = r.uniform(-0.137, 0.137) * n
            p = [a, a + v * 0.19 + m, a + v * 0.61 - m * 0.53, a + v + m]
            g.art.courbe(p, [0.034, 0.023, 0.013, 0.003], "544837", BOIS, 5)
            if (j + k) % 3 == 0:
                continue
            for b in range(7):
                t = b * 2.39 + k
                d = n * cos(t) + u * sin(t)
                aile = Y.cross(d)
                o = b * 0.38 + 0.25
                pied = p[int(o)].lerp(p[int(o) + 1], o - int(o))
                l = r.uniform(0.09, 0.194) * (1 - 0.05 * b)
                pointe = pied + d * l + v * (0.07 + 0.017 * b)
                nerv = pied.lerp(pointe, 0.48) + Y * 0.033
                vert = r.choice(("7ca441", "568045", "6b9c3e"))
                for sens in (-1, 1):
                    g.art.face(
                        (pied, nerv + aile * 0.29 * l * sens, pointe, nerv),
                        mat=LIMBE,
                        tons=("25452e", vert, "bbe960", melange(vert, 0.67)),
                    )


def corolle(g, p, n, taille, tons, graine):
    r = Random(graine)
    # Pieds emboîtés. L'éventail supérieur s'ouvre du côté du chemin.
    u = Y.cross(n)
    q = p - n * 0.079 * taille - Y * 0.065
    g.art.boule(q + Y * 0.213 * taille, (0.382 * taille, 0.565 * taille, 0.376 * taille), "514b45", ROC, 8, 4)
    for j in range(5):
        d = (n + u * sin(j * 2.36) * 0.824).normalized()
        t = q + Y * (0.538 - j * 0.097) * taille + d * 0.126 * taille
        conque(g.art, t, d, taille * r.uniform(0.213, 0.451), tons, j + graine, tons in (ECUME, GLACE))
    g.poser("Mousse1" if tons in (ECUME, GLACE) else "Mousse0", p, atan2(-n.x, n.z), taille * 0.84)


def matiere(p, j):
    """Les formations changent à la traversée des veines, y compris dans les branches."""
    if p.z > 124:
        return FOUGERE
    if p.x < -121:
        return ECUME
    if p.x < -37 and p.z > 7:
        return CORAIL if p.z > 52 else IVOIRE
    if p.x > 41 and p.z > -48:
        return GLACE
    if p.z < -56 and p.x < -13:
        return MIEL
    if p.z < -59:
        return IVOIRE if j % 3 == 0 else ECUME
    return (ECUME, GLACE, IVOIRE)[j % 3]


def filons(g):
    """Garder la lisibilité des deux chemins sans alterner mécaniquement les deux rives."""
    p = g.p
    for j, (a, b, largeur) in enumerate(p.trajets):
        principal = j < len(p.axe) - 1
        if principal and j > 15:
            continue
        r = Random(17041 + j * 197)
        depart = X * a[0] + Z * a[1]
        d = X * (b[0] - a[0]) + Z * (b[1] - a[1])
        u = d.normalized()
        nb = max(1, round(d.length / (13.6 if principal else 20.0)))
        for i in range(nb):
            germe = j * 37 + i
            n = u.cross(Y) * r.choice((-1, 1))
            pas = (i + r.uniform(0.28, 0.71)) / nb
            m = depart + d * pas - n * (largeur - r.uniform(0.36, 0.616))
            q = g.point(m.x, m.z)
            tons = matiere(q, j)
            k = r.uniform(0.79, 1.14) if principal else r.uniform(0.523, 0.723)
            mode = r.random()
            if tons in (FOUGERE, CORAIL) or mode < 0.22:
                corolle(g, q, n, k * 1.17, tons, germe)
                g.poser("Mycenes", q + u * 0.284, r.random() * tau, k * 0.68)
            elif mode < 0.72:
                gerbe(g.art, q, n, k, tons[-2], germe, 5 + r.randrange(6))
                g.poser("Eclats0", q, germe, k * 0.952)
                for sens in (-1, 1):
                    l = q + u * r.uniform(0.35, 0.865) * sens
                    t = g.point(l.x, l.z, -0.022)
                    gerbe(g.art, t, n, k * r.uniform(0.178, 0.41), tons[-1], germe + sens, 4)
            else:
                g.poser(r.choice(("Druse0", "FleurDeSel", "Druse1", "Druse2")), q, r.uniform(-pi, pi), k)
            # Une seule lampe pour tout le groupe, à hauteur des concrétions.
            ton = {
                FOUGERE: "b8eba7",
                CORAIL: "ffa76a",
                IVOIRE: "e9cdb9",
                MIEL: "ffc679",
                GLACE: "a1b1ff",
                ECUME: "70dbe7",
            }[tons]
            g.eclairer(
                q + Y * r.uniform(0.81, 1.67) + n * 0.56,
                ton,
                10.62 if principal else 7.72,
                r.uniform(1.95, 2.77) if principal else 1.53,
                0.39,
            )
            for _ in range(4):
                t = depart + d * r.random() + n * r.uniform(-0.954, 0.954)
                g.poser("Eclats0", g.point(t.x, t.z, 0.003), r.uniform(-pi, pi), r.uniform(0.087, 0.324))


def arc_du_jour(g, pied, sens):
    """La clef rejoint le plafond de la nef à plus de treize mètres."""
    r = Random(1970 + sens)
    p = pied + X * (sens * 4.04)
    g.obstacle(p, 1.49, 7.4)
    # La retombée s'incurve vers la clef. Le pied et les contreforts
    # restent sur les massifs de la V2. Pas de rocher étiré à huit fois sa taille.
    profil = (
        (-0.46, -0.10, 1.63, 1.52),
        (0.37, 0.14, 1.56, 1.80),
        (0.92, 0.10, 1.53, 1.72),
        (1.54, 0.08, 1.37, 1.57),
        (2.12, -0.11, 1.13, 1.53),
        (2.82, -0.17, 1.37, 1.65),
        (3.37, -0.26, 1.56, 1.91),
        (4.13, -0.44, 1.91, 2.06),
        (4.72, -0.32, 1.73, 1.73),
        (5.15, -0.08, 1.57, 1.91),
        (5.74, -0.16, 1.76, 1.48),
        (6.48, 0.15, 1.72, 1.89),
        (7.51, 0.21, 1.43, 1.78),
        (8.03, -0.19, 1.51, 1.96),
        (9.67, -0.52, 2.24, 2.27),
        (10.1, -0.73, 2.38, 1.93),
        (11.64, -0.20, 2.72, 2.39),
        (12.71, 0.33, 2.38, 2.61),
        (14.07, 0.31, 2.71, 2.73),
        (15.32, 0.06, 2.93, 2.96),
    )
    sections = [
        (p + X * (sens * d) + Y * h + Z * (0.187 * cos(1.59 * h) + r.uniform(-0.15, 0.17)), rx, rz)
        for h, d, rx, rz in profil
    ]
    banc_rocheux(g.art, sections, X, Z, "9d8265" if sens < 0 else "887462", 341 + sens, 31)
    # Cannelures liées aux deux faces. Les sommités replongent dans le fût.
    for i in range(10):
        a = tau * i / 10 + 0.13
        t = r.uniform(0.27, 0.53)
        fin = r.randrange(7, 18)
        brin = []
        for j, (q, rx, rz) in enumerate(sections[: fin + 1]):
            k = 0.927 + 0.079 * sin(1.48 * j) if j != fin else 0.49
            b = a + 0.117 * sin(0.84 * j)
            f = r.uniform(0.81, 1.12) * (1.0 - 0.5 * j / fin)
            brin.append((q + (X * (cos(b) * rx) + Z * (sin(b) * rz)) * k, t * f, t * f * 1.442))
        banc_rocheux(g.art, brin, X, Z, "ab8965" if i % 2 else "786759", 900 * i + sens, 9, 0.23)
    for i in range(9):
        a = i * 2.39
        k = p + X * (1.206 * cos(a)) + Z * (1.417 * sin(a))
        q = g.point(k.x, k.z, -0.093)
        g.art.boule(q, (0.73, 0.313 + r.random() * 0.474, 0.867), "6a5a48", ROC, 8, 4)
        g.poser("Mousse2" if i % 2 else "Mousse0", q + Y * 0.18, a, 1.01)
        if i % 2:
            g.poser("Fronde0", q + Y * 0.342, a, r.uniform(0.84, 1.35))


def faille(g):
    """Fissure dans un pont de tuf. L'escalier reste libre sous le linteau."""
    pied = g.point(84, -135.52)
    o = g.art
    for s in (-1, 1):
        arc_du_jour(g, pied, s)
    # Le linteau prend de la hauteur à mesure qu'on rejoint l'axe du passage.
    dessus = []
    dessous = []
    for i in range(24):
        x = i * 0.337 - 3.849
        d = x / 3.849
        h = 4.07 + 0.637 * (1.0 - d * d) + 0.106 * sin(2.4 * x)
        devers = Z * (0.242 * sin(1.361 * x) - 0.184)
        dessous.append(
            (
                pied + X * x + Y * h + devers,
                0.775 + 0.297 * d * d + 0.102 * sin(3.41 * x),
                1.519 + 0.153 * cos(x * 2.18),
            )
        )
        h = 11.004 + 1.463 * (1.0 - d * d) + 0.142 * sin(3.31 * x)
        dessus.append(
            (pied + X * x + Y * h - devers, 3.713 + 0.261 * cos(x * 2.11), 2.13 + 0.191 * sin(x * 3.13))
        )
    banc_rocheux(o, dessous, Y, -Z, "af9170", 1537, 21)
    banc_rocheux(o, dessus, Y, -Z, "8c745e", 1511, 25)
    # Filons d'ambre en éventail. Les extrémités pénètrent le linteau
    # inférieur et la corniche, le cœur est visible aussi en regardant derrière soi.
    r = Random(817)
    lames = []
    for j in range(34):
        x = 6.99 * (j / 33 - 0.5)
        z = 0.292 * sin(1.44 * x) + 0.162 * cos(7.14 * x)
        h = 4.592 + 0.07 * cos(x * 3.73) - 0.061 * x * x
        t = 10.447 + 0.34 * sin(x * 1.578)
        bas = pied + X * x + Y * h + Z * z
        haut = pied + X * (1.142 * x + 0.276) + Y * t + Z * (0.741 + z)
        pose = []
        rad = r.uniform(0.822, 1.124)
        for k, ton in (
            (0.0, "985131"),
            (0.199, "ea923f"),
            (0.40, "ffcb73"),
            (0.63, "fff4b8"),
            (0.79, "e5a464"),
            (1.0, "9f5529"),
        ):
            pose.append((bas.lerp(haut, k), melange(ton, rad * (1.08 - 0.043 * x * x))))
        lames.append(pose)
        if j == 0:
            continue
        for i in range(1, len(pose)):
            a, b = lames[j - 1], pose
            pts, tons = zip(a[i - 1], b[i - 1], b[i], a[i])
            o.face(pts, mat=LAMPE, tons=tons)
        if j in (3, 7, 9, 14, 16, 19, 25, 30):
            # Arêtes sombres qui découpent les lames sans couper l'escalier.
            longueur = r.uniform(0.47, 0.687)
            pts = [haut.lerp(bas, f * longueur) for f in (0.0, 0.421, 0.681, 0.85, 1.0)]
            o.courbe(pts, (0.32, 0.171, 0.081, 0.102, 0.012), "9c7248", ROC, 8)
    # Dépôts au-dessus de l'arc. La croissance suit le bord irrégulier,
    # les plus petites stalagmites gardent un filet de lumière entre elles.
    for j, (q, ry, rz) in enumerate(dessous[3:-3]):
        if j % 5 == 1:
            continue
        k = 0.487 + 0.817 * sin(2.17 * j) ** 2
        if j in (2, 14, 16):
            k += 0.425
        t = q + Y * (0.814 * ry) + Z * (0.413 * rz * sin(2.57 * j))
        gerbe(o, t, Z if j % 3 else -Z, k, MIEL[2] if j % 3 else IVOIRE[2], 318 + j, 5 + j % 4)
        g.poser("Fronde1", t - X * 0.137, j * 1.77, 0.828)
    # Sous la corniche, le liseré des plis se retourne vers la faille.
    for sens in (-1, 1):

        def ourlet(f):
            x = -2.936 + f * 5.872
            t = pied + X * x + Y * (9.53 - 0.156 * x * x) + Z * (sens * 1.058 + 0.357 * sin(x * 1.494))
            bas = t - Y * (1.446 + 0.56 * sin(1.61 * x) + 0.635 * sin(6.31 * x + sens))
            return t, bas

        draperie(o, ourlet, 18, 0.253, IVOIRE if sens < 0 else MIEL, 793 + 11 * sens, 0.518)
    q = pied + Y * 6.79
    g.eclairer(q + Z * 2.419, "ffd895", 14.6, 3.163)
    g.eclairer(q - Z * 2.457 - Y * 1.213, "ffc986", 11.3, 2.936)
    g.rayon(q + Z * 0.652, q + X * (-1.32) - Y * 6.79 + Z * 11.38, 2.34, "ffdf99", 0.882)
    g.rayon(q + Z * 0.346, q + X * 2.407 - Y * 6.79 + Z * 7.77, 1.13, "fff6b8", 0.683)
    g.rayon(q - Z * 0.236, q + X * 1.39 - Y * 6.29 - Z * 7.1, 1.791, "ffe0ab", 0.52)


def affleurements(g, toit):
    """Recouvrements aux changements de galerie, au-dessus des bassins et de la nef."""
    for centre, d, graine in [
        ((-75, 166), X * 19 - Z * 4, 25),
        ((-77, 140), X * 12 + Z, 35),
        ((84, -164), X, 21),
    ]:
        racines(g, toit, centre, d, graine)

    # Reliefs connus sur la V2. Une lame chaude marque l'entrée de la poche
    # des gouttes, une nervure blanche suit le chemin plus étroit.
    for i, (centre, d, w, h, n, tons, creux) in enumerate(
        (
            ((-85, 111), X - Z * 0.21, 6.43, 4.12, 9, MIEL, 0.63),
            ((-71.34, 82), X * 0.79 - Z, 2.24, 2.24, 5, CORAIL, 0.26),
            ((-15, 62), X + 0.5 * Z, 8.44, 4.41, 12, IVOIRE, 0.87),
            ((-60, 31.7), X - Z * 0.32, 9.02, 4.26, 13, ECUME, 1.12),
            ((-109, 11), X + Z * 0.29, 7.65, 4.12, 11, IVOIRE, 1.08),
            ((7, -14), X - Z * 0.06, 6.27, 5.75, 10, ECUME, 0.51),
            ((116, -25), X + Z * 0.15, 13.82, 5.96, 15, GLACE, 0.87),
            ((117.4, -20.4), X - Z * 0.19, 10.07, 5.39, 11, GLACE, -0.91),
            ((-148.8, 37.1), X + Z * 0.15, 8.54, 5.29, 11, ECUME, 1.04),
            ((-41, -117.8), X - Z * 0.11, 6.46, 5.28, 8, MIEL, 0.95),
            ((-42.1, -112.2), X + Z * 0.43, 4.65, 4.77, 7, IVOIRE, -0.61),
            ((84, -112), X + Z * 0.11, 11.43, 8.52, 13, ECUME, 0.76),
            ((84, -121.4), X - Z * 0.21, 12.18, 9.21, 17, IVOIRE, -0.82),
            ((84, -131.1), X + Z * 0.08, 11.51, 8.63, 14, MIEL, 1.19),
        )
    ):
        voile(g, toit, centre, d, w, h, n, tons, creux, 181 + i * 11, 0.92 if i >= 6 else 0.61)
    # Cristaux couchés dans la roche sur les parois de la nef et de la faille.
    for j in range(7):
        x = 108.67 + j * 2.39
        # Échancrure entre les deux affleurements, dans l’axe oblique de l’affluent.
        p = g.point(x, -22.54 if j == 2 else -27.1 + sin(j * 3.47), -0.109)
        gerbe(g.art, p, Z, 1.32 + 1.93 * sin(0.56 * j) ** 2, GLACE[2], 71 + j, 9)
        g.art.boule(p, (1.02, 0.52, 0.79), "605563", ROC, 8, 4)
        g.poser("Mousse2", p + Z * 0.32, j * 0.93, 1.23)
    for sens in (-1, 1):
        for j in range(3):
            u = X * (-sens)
            q = g.point(84 + sens * (4.1 + j * 0.35), -113.7 - j * 9.54)
            # Ces lames naissent dans les six piliers déjà dotés d'appuis.
            gerbe(g.art, q + u * 0.48, u, 2.18 + 0.32 * j, (ECUME, IVOIRE, MIEL)[j][2], 116 + j + 7 * sens, 11)
            corolle(g, q + Z * (0.97 * sens), u, 1.31, (ECUME, MIEL, CORAIL)[j], 17 + 4 * j + sens)
    # La seconde poche ne reçoit pas les stolons rouges de la première.
    for x, z, d, tons in [(-149, 42, 19, CORAIL), (-41, -114, 15, MIEL)]:
        for i in range(5):
            p = g.point(x + (i - 2) * 1.21, z - 0.32 * d + 0.36 * cos(i * 2.46), -0.074)
            if x < -80:
                corolle(g, p, Z, 0.94 + 0.78 * sin(0.84 * i) ** 2, tons, i)
            else:
                gerbe(g.art, p, Z, 1.32 + 0.81 * sin(1.37 * i) ** 2, tons[2], 351 + i, 10)
