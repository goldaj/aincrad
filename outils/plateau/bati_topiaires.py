"""Jardins d'architecture. Noyaux feuillus, pousses nervurées et tiges en volume."""

from math import sin, cos, tau, pi, sqrt
from random import Random

from maillage import V, Y, Z, TRONC, PLEIN, BOIS, LAITON, GRÈS, melange
from bati_formes import IVOIRE, BRONZE, OR
from bati_jardinieres import feuille
from bati_relief import chanfrein


def couronne_verte(m, centre, rayons, teinte, graine, densite=42):
    """Houppier fermé à contre-plongée. Conserver les mêmes pousses entre les relais."""
    r = Random(graine)
    rx, ry, rz = rayons
    p = V(centre)

    def bout(a, h):
        f = sqrt(max(0, 1 - h * h))
        x, z = f * cos(a), f * sin(a)
        k = 1 + 0.088 * sin(5 * a + 4 * h) * f + 0.068 * cos(7 * a - 5 * h) * f
        t = p + V((x * rx, h * ry, z * rz)) * k
        N = V((x / rx, h / ry, z / rz)).normalized()
        return t, N, melange(teinte, (0.85 + 0.255 * h) * r.uniform(0.704, 1.173))

    n = m.echelle(12, 9, 7)
    pas = m.echelle(7, 5, 4)
    pre = []
    for i in range(pas + 1):
        rang = [bout(tau * (j + (i % 2) * 0.45) / n, cos(pi * i / pas)) for j in range(n)]
        if i:
            for j in range(n):
                e = (j + 1) % n
                q = [pre[j], pre[e], rang[e], rang[j]]
                if i == 1:
                    q = q[1:]
                if i == pas:
                    q = q[:-1]
                for b in [q[:3], [q[0], q[2], q[3]]] if len(q) == 4 else [q]:
                    m.face([t[0] for t in b], mat=PLEIN, tons=[t[2] for t in b], normales=[t[1] for t in b])
        pre = rang
    r = Random(graine + "/pousses")
    for j in range(m.echelle(densite, densite // 3, 0)):
        a = 2.39996 * j + r.uniform(-0.305, 0.305)
        h = r.uniform(-0.78, 0.999)
        bord, u, c = bout(a, h)
        k = min(rx, ry, rz) * r.uniform(0.237, 0.438)
        direction = V((cos(a), r.uniform(-0.521, 0.525) + h * 0.65, sin(a))).normalized()
        p0 = bord - u * (0.104 * k + 0.026)
        q = p0 + direction * k
        feuille(m, p0, q, (u * 0.33 + Y).normalized(), k * r.uniform(0.247, 0.398), melange(c, 1.357), m.pres)
        if m.pres:
            lat = Y.cross(direction)
            feuille(m, p0, q + (Y * 0.413 + lat * 0.465) * k, u + Y, 0.246 * k, melange(c, 1.244))


def courtine(m, x, y, z, largeur, hauteur, graine):
    """Souches sur la corniche, tresses de longueurs inégales, boutures côté lumière."""
    r = Random(graine)
    n = max(3, round(largeur / 0.66))
    for j in range(n):
        origine = V(
            (x + largeur * ((j + 0.5 + r.uniform(-0.214, 0.214)) / n - 0.5), y, z + r.uniform(0.133, 0.39))
        )
        h = hauteur * r.uniform(0.38, 0.922)
        dr = r.uniform(-0.331, 0.331)
        k = r.uniform(0.11, 0.362)
        teinte = r.choice(("7eab37", "4c7e37", "648d34", "62883e", "a1bc42", "66953b"))
        phase = r.uniform(0, tau)

        def tete(t):
            return origine + V(
                (
                    dr * t + 0.113 * sin(4 * t + phase),
                    -h * t,
                    0.145 * cos(6 * t + phase) - 0.65 * max(0.0, 1 - t * 6.0),
                )
            )

        p = m.echelle(14, 9, 5)
        m.courbe(
            [tete(i / p) for i in range(p + 1)],
            [k * (1.091 - 0.99 * i / p) for i in range(p + 1)],
            melange(teinte, 0.684),
            PLEIN,
            m.echelle(6, 5, 4),
            lisser=True,
        )
        if not m.lisible:
            continue
        rng = Random(graine + str(j))
        long = round(h * 3.312)
        for i in range(long):
            t = (i + 0.5) / long
            a = i * 2.399 + j
            d = V((cos(a), -0.56 - 0.36 * t, sin(a) * 0.717))
            taille = (1.03 - 0.651 * t) * rng.uniform(0.446, 0.988)
            c = melange(teinte, rng.uniform(0.691, 1.336))
            if not m.pres and i % 3:
                continue
            base = tete(t)
            feuille(m, base, base + taille * d, Z * 0.459 + Y, 0.32 * taille, c, m.pres)
            if m.pres:
                feuille(m, base, base + taille * (0.71 * d + 0.321 * Y + 0.336 * Z), Z + Y, 0.284 * taille, c)
        if j % 2 == 0:
            couronne_verte(m, origine, (0.73, 0.65, 0.636), teinte, graine + "tete" + str(j), 14)


def ramures(m, centre, rayons, c, graine, nombre):
    """Un noyau sombre, une surface de rameaux serrés et des pointes en clair-obscur."""
    r = Random(graine)
    rx, ry, rz = rayons
    p = V(centre)
    couronne_verte(m, p, (0.91 * rx, 0.93 * ry, 0.91 * rz), melange(c, 0.71), graine, 0)
    # Les mêmes petites pousses se retrouvent d'une portée à l'autre.
    for j in range(m.echelle(nombre, nombre // 2, nombre // 5)):
        a = 2.39996 * j + r.uniform(-0.42, 0.42)
        k = r.uniform(-0.957, 0.971)
        s = sqrt(1 - k * k)
        axe = V((s * cos(a), k, s * sin(a)))
        bord = p + V((axe.x * rx, k * ry, axe.z * rz)) * r.uniform(0.82, 1.021)
        ton = melange(c, r.uniform(0.812, 1.175) * (1.032 + 0.22 * k))
        v = r.uniform(0.55, 1.052) * min(rx, ry, rz) * 0.293
        couronne_verte(m, bord, (v, 1.119 * v, 0.927 * v), ton, graine + "/rameau" + str(j), m.echelle(5, 3, 0))
        if not m.pres:
            continue
        rng = Random(graine + "/lisière" + str(j))
        for _ in range(6):
            aa = a + rng.uniform(-1.28, 1.28)
            u = V((cos(aa), rng.uniform(-0.532, 0.994) + k, sin(aa))).normalized()
            pied = bord + u * v * 0.917
            lat = Y.cross(u)
            d = v * rng.uniform(0.22, 0.543)
            feuille(m, pied, pied + d * u, u + Y, d * 0.417, melange(ton, 1.293))
            feuille(
                m, pied, pied + d * (u * 0.864 + lat * 0.665 + Y * 0.178), u + Y, d * 0.37, melange(ton, 1.086)
            )


def arbre_du_parvis(m):
    """Buis arrondi en cépée, jusqu'au rebord du grand bac clair."""
    chanfrein(m, (0, 1.023, 0), (11.152, 3.012, 4.804), "d5c795", GRÈS, 0, 0.159)
    chanfrein(m, (0, 0.184, 0), (11.434, 0.442, 4.968), "ede4c4", GRÈS, 0, 0.057)
    chanfrein(m, (0, 2.52, 0), (11.574, 0.471, 5.078), IVOIRE, GRÈS, 0, 0.083)
    m.bloc((0, 2.744, 0), (10.923, 0.106, 4.333), "423326", PLEIN)
    for i in range(4):
        w, d = (11.152, 4.804) if i % 2 == 0 else (4.804, 11.152)
        with m.repere(a=i * pi / 2):
            m.bloc((0, 1.314, d / 2), (w - 0.94, 1.711, 0.093), "e4d7b2", GRÈS)
            m.bloc((0, 2.238, d / 2 + 0.011), (w - 0.331, 0.136, 0.227), BRONZE, LAITON)
            m.bloc((0, 2.739, d / 2 + 0.113), (w - 0.331, 0.101, 0.179), "b78442", LAITON)
            if m.lisible:
                for k in (-1, 1):
                    m.bloc(
                        (k * (w * 0.5 - 0.572), 1.25, d * 0.5 + 0.036), (0.074, 1.863, 0.114), "ad8e5e", LAITON
                    )
                    m.bloc((0, 1.344 + k * 0.782, d * 0.5 + 0.053), (w - 1.026, 0.061, 0.084), "debe8c", GRÈS)
    for x in (-5.703, 5.703):
        for z in (-2.392, 2.392):
            chanfrein(m, (x, 1.328, z), (0.613, 4.137, 0.642), "a4703e", BOIS, 0, 0.047)
            chanfrein(
                m, (x, 1.632, z + (0.299 if z > 0 else -0.299)), (0.346, 3.326, 0.083), IVOIRE, GRÈS, 0, 0.021
            )
            for y, e, k in ((0.189, 0.447, 0.72), (2.788, 0.124, 0.709), (3.342, 0.278, 0.792)):
                m.bloc((x, y, z), (k, e, k), BRONZE, LAITON)
            if m.lisible:
                m.couronne(x, 3.519, z, 0.249, 0.116, OR, LAITON, 10)
    r = Random("Cité/buis")
    for j in range(5):
        x = j * 2.087 - 4.174
        m.fut((x * 0.738, 2.66, -0.239), (x, 6.11, 0.358), 0.212, 0.09, "5f4229", TRONC, 7)
        couronne_verte(m, (x, 3.702, 0.08), (1.386, 1.636, 2.41), "294a1b", "Buis/sol" + str(j), 27)
    for j, (x, y, z, a, h, b, c, n) in enumerate(
        (
            (-0.06, 7.028, -0.22, 4.987, 4.454, 3.795, "3c6322", 29),
            (-3.095, 5.818, 0.39, 2.214, 2.976, 2.814, "375724", 21),
            (2.976, 5.694, 0.029, 2.216, 3.042, 2.921, "305623", 24),
            (-0.736, 5.358, 2.141, 2.973, 2.219, 1.46, "395d22", 19),
            (2.291, 8.676, 0.937, 2.479, 2.687, 2.212, "507927", 26),
            (-2.632, 8.976, 0.093, 2.537, 2.653, 2.931, "5d852e", 31),
            (-0.173, 10.801, -0.541, 3.203, 3.083, 2.836, "74a238", 34),
            (-1.412, 10.421, 1.612, 1.877, 1.784, 1.368, "739839", 18),
            (0.166, 8.022, 2.716, 1.717, 1.21, 1.307, "517420", 14),
            (2.819, 5.258, 2.241, 1.571, 1.394, 1.102, "43652a", 17),
            (1.557, 10.845, 0.928, 1.788, 1.891, 1.461, "6e9633", 15),
            (-1.677, 7.804, 2.516, 1.378, 1.194, 1.529, "5b892e", 23),
            (1.693, 6.632, 2.367, 1.073, 1.391, 1.299, "476b25", 19),
            (2.12, 8.846, 2.79, 1.666, 1.453, 1.279, "688c29", 22),
            (0.201, 4.896, 2.247, 1.35, 1.121, 1.318, "315313", 16),
        )
    ):
        ramures(m, (x, y, z), (a, h, b), c, "Buis/parvis/" + str(j), n)
    if m.lisible:
        for i in range(m.echelle(148, 39, 0)):
            x = r.uniform(-5.3, 5.3)
            z = r.choice((-1, 1)) * r.uniform(1.7, 2.286)
            u = V((x, 2.755, z))
            feuille(
                m,
                u,
                u + V((r.uniform(-0.41, 0.481), r.uniform(0.27, 0.681), z * 0.224)),
                Y,
                0.146,
                r.choice(("527031", "324e24", "647f38")),
            )


def ifs_du_palais(m, s):
    """Deux écrans continus. Les cimes se chevauchent au lieu de retomber à intervalles fixes."""
    from math import atan2

    r = Random("Cité/ifs" + str(s))
    # Longue rive engazonnée le long du passage, entre les piles et le pavillon.
    m.bloc((s * 17.834, -0.101, 156.842), (10.068, 0.524, 34.981), "637e37", PLEIN)
    for x, z, h, l, f, c in (
        (19.284, 145.78, 28.622, 2.706, 2.68, "23472a"),
        (19.32, 152.26, 26.452, 2.227, 2.514, "355827"),
        (19.488, 161.412, 25.677, 2.268, 2.51, "235232"),
        (19.112, 166.137, 27.013, 2.744, 3.115, "2a4e21"),
    ):
        x *= s
        t = "Cité/if/" + str(x)
        m.fut((x, -0.531, z), (x, h - 0.168, z), 0.379, 0.063, "635037", TRONC, 8)
        couronne_verte(m, (x, h * 0.412, z), (l, h * 0.515, f), c, t, 0)
        for j in range(9):
            b = h * (0.12 + j * 0.101)
            e = (1 - (j / 10) ** 2.71) * r.uniform(0.933, 1.192)
            u = x + s * r.uniform(-0.622, 0.434)
            v = z + r.uniform(-0.229, 0.521)
            ton = melange(c, r.uniform(0.917, 1.378))
            couronne_verte(m, (u, b, v), (e * l, 2.927 * e + 0.532, e * f), ton, t + "/étage" + str(j), 13)
            for k in range(m.echelle(5, 3, 1)):
                a = k * 2.3999 + j * 0.721
                xx = u + cos(a) * l * e * 0.838
                zz = v + sin(a) * f * e * 0.838
                couronne_verte(
                    m,
                    (xx, b + 0.833, zz),
                    (0.477 * e + 0.31, 1.353 * e + 0.819, 0.744 * e + 0.17),
                    melange(ton, 1.028 + max(0, sin(a)) * 0.491),
                    t + f"/{j}/{k}",
                    12,
                )
        # Glycines sur les bords exposés, avec des brins courts et des arcs libres.
        if m.lisible:
            for j in range(11):
                a = j * 2.39996 + atan2(1, -s)
                b = r.uniform(0.247, 0.981) * h
                y = b - r.uniform(1.27, 5.412)
                y = max(y, 0.633)
                debut = V((x + l * 0.867 * cos(a), b, z + f * 0.947 * sin(a)))
                fin = V((x + l * 1.014 * cos(a) + r.uniform(-0.753, 0.568), y, z + f * 1.107 * sin(a)))

                def bout(p):
                    return debut.lerp(fin, p) + V((0.378 * cos(p * 5.87 + a), 0, 0.193 * sin(p * 9.39)))

                m.courbe(
                    [bout(i / 7) for i in range(8)],
                    [0.073 - 0.064 * i / 7 for i in range(8)],
                    "354a27",
                    PLEIN,
                    4,
                )
                for k in range(m.echelle(23, 9, 0)):
                    p = r.random()
                    q = bout(p)
                    u = V((r.uniform(-0.413, 0.414), r.uniform(-0.561, 0.193), r.uniform(-0.313, 0.552)))
                    feuille(m, q, q + u, Z + Y, 0.163, r.choice(("557c2f", "81a344", "4c7a2e", "698931")))
    for j in range(15):
        x = s * r.uniform(14.677, 19.71)
        z = r.uniform(141.513, 170.815)
        couronne_verte(
            m,
            (x, 0.628, z),
            (1.109, 1.002, 1.613),
            r.choice(("48722c", "406a2e", "507e34")),
            "if/lisière" + str(s * j),
            17,
        )

    # Retombées depuis les dernières cimes, tressées et plus brillantes
    # sur la face qui reçoit le ciel de l'hémicycle.
    if not m.lisible:
        return
    for j in range(13):
        gen = Random(f"ifs/{s}/{j}")
        debut = gen.uniform(13.7, 25.9)
        fin = gen.uniform(0.496, debut * (0.193 if j % 3 == 2 else 0.432))
        phase = gen.uniform(0, tau)
        x = gen.uniform(16.397, 20.159)

        def pointe(k):
            y = debut + (fin - debut) * k
            a = phase + 0.56 * y
            return V(
                (
                    s * (x + 0.284 * sin(a) + 0.933 * (1 - k) ** 4),
                    y,
                    170.319 + 0.512 * cos(a) + 0.374 * sin(y) + 0.174 * sin(y * 3.0) - 3.023 * (1 - k) ** 7,
                )
            )

        m.courbe(
            [pointe(i / 22) for i in range(23)],
            [0.085 - 0.079 * i / 22 for i in range(23)],
            "53702c",
            PLEIN,
            4,
            lisser=True,
        )
        for i in range(m.echelle(88, 46, 0)):
            p = pointe(gen.random())
            u = V((gen.uniform(-0.476, 0.49), gen.uniform(-0.641, 0.113), gen.uniform(0.107, 0.658)))
            vert = gen.choice(("468430", "5e962a", "96bb4c", "75b34b", "48832c", "397629"))
            feuille(m, p, p + u, Z + Y, gen.uniform(0.148, 0.227), vert)
            if m.pres:
                feuille(m, p, p + u * 0.85 - Y * 0.189 + V((0.294, 0, 0.1)), Z + Y, 0.147, melange(vert, 0.92))
