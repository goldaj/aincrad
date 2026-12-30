"""Des lampes de la sortie de Taran aux deux piliers de la rosace, 002.

Les repères bois, courbe, rotonde et roseaux sont des choix de la carte V1.
Les cotes des piliers au sol et les deux bordures de fleurs suivent sites.cjs.
Les cassures, décors de bronze, lampes et premiers bouquets de roseaux sont
des propositions du décor. La station roseaux elle-même reste en amont.
"""

from math import cos, sin, tau
from random import Random

# Mètres locaux X,Z. La rosace de 24 m de rayon est gérée avec le terrain.
_LAMPES = (
    (1443.30, 7919.16),
    (1469.37, 7939.89),
    (1503.18, 7937.65),
    (1531.67, 7944.65),
    (1557.92, 7929.18),
)
_COUDE = ((1811.45, 8072.50, 7.0), (1836.58, 8071.16, 6.0), (1820.0, 8090.0, 6.0))
_TIGES = (2171.81, 8018.50, 6.5)
_ABORDS = tuple((x, z, 3.7) for x, z in _LAMPES) + _COUDE + (_TIGES,)


def reserve(x, z):
    """Réservation des troncs, utilisable hors Blender par les outils du tracé."""
    if not (1439 < x < 2179 and 7915 < z < 8097):
        return False
    return any((x - a) ** 2 + (z - b) ** 2 <= r * r for a, b, r in _ABORDS)


def _lampe(g, o, x, z, i):
    from maillage import CUIVRE, FER, GRÈS, LAITON, LAMPE, X, Y, Z, ÉMAIL

    p = g.sol(x, z)
    patine = ("32746d", "466169", "3b665f")[i % 3]
    # Les cinq fanaux ont le même foyer à 2,61 m. Le rebord en cuivre,
    # la toiture d'émail et la goutte terminale prolongent les fanaux de Taran.
    profil = (
        (-0.31, 0.368, None, None),
        (0.201, 0.342, "836549", GRÈS),
        (0.395, 0.242, "c79e70", GRÈS),
        (0.449, 0.169, "895034", CUIVRE),
        (0.629, 0.132, patine, ÉMAIL),
        (0.702, 0.145, "ca9756", LAITON),
        (0.775, 0.098, "815841", FER),
        (2.071, 0.071, "685041", FER),
        (2.146, 0.128, "bb7b42", CUIVRE),
        (2.291, 0.257, patine, ÉMAIL),
        (2.33, 0.274, "dda355", LAITON),
        (2.89, 0.21, "ffc781", LAMPE),
        (2.942, 0.315, "b28750", LAITON),
        (3.027, 0.294, patine, ÉMAIL),
        (3.243, 0.075, patine, ÉMAIL),
        (3.302, 0.081, "e2aa5f", LAITON),
        (3.45, 0.017, "8b603c", CUIVRE),
    )
    for (h, r, _, _), (haut, s, c, mat) in zip(profil, profil[1:]):
        o.fut(p + Y * h, p + Y * haut, 0.21 if mat == LAMPE else r, s, c, mat, n=8, cap=haut in (2.33, 3.45))
    for k in range(4):
        t = i * 0.667 + tau * (k + 0.5) / 4
        u = X * cos(t) + Z * sin(t)
        a = p + Y * 2.311 + u * 0.221
        b = p + Y * 2.912 + u * 0.243
        o.poutre(a, b, 0.034, "64432d", FER)
        o.courbe(
            [p + Y * 1.964 + u * 0.06, p + Y * 2.10 + u * 0.215, a],
            (0.028, 0.021, 0.033),
            "965c32",
            CUIVRE,
            4,
            cap=False,
        )
    for a, b, r, s in (
        (-0.31, 0.42, 0.371, 0.244),
        (0.42, 2.117, 0.139, 0.087),
        (2.117, 2.301, 0.087, 0.24),
        (2.301, 2.956, 0.24, 0.293),
        (2.956, 3.395, 0.309, 0.024),
    ):
        g.appuis.fut(p + Y * a, p + Y * b, r, s, "ffffff", n=8)
    return [x, round(float(p.y) + 2.61, 4), z]


def _pierre(g, o, r, p, w, d, y0, y1, ton, casse=0.0):
    """Un bloc taillé avec des éclats à l'arête et une cassure en partie haute."""
    from maillage import ROC, X, Y, Z, melange

    coins = (
        (-1, -0.73),
        (-0.74, -1),
        (0, -1),
        (0.84, -1),
        (1, -0.82),
        (1, 0),
        (1, 0.68),
        (0.65, 1),
        (0, 1),
        (-0.80, 1),
        (-1, 0.82),
        (-1, 0),
    )
    h = y1 - y0
    e = min(0.142, h * 0.219)
    tours = [[], [], [], []]
    phase = r.uniform(0, tau)
    ecaille = r.randrange(12)
    for k, (x, z) in enumerate(coins):
        if abs(x) != 1:
            x += r.uniform(-0.077, 0.087)
        if abs(z) != 1:
            z += r.uniform(-0.073, 0.105)
        v = (X * (w * x) + Z * (d * z)) * 0.5
        usure = r.uniform(0.02, 0.092) + (0.183 if k == ecaille else 0)
        pointe = y1 + casse * (0.527 * cos(phase + tau * k / 12) + r.uniform(-0.34, 0.44))
        tours[0].append(p + v * 0.944 + Y * y0)
        tours[1].append(p + v + Y * (y0 + e))
        tours[2].append(p + v + Y * (pointe - e * (1 + usure * 3.1)))
        tours[3].append(p + v * (1 - usure) + Y * pointe)

    def peau(a, b, c, teinte):
        o.face([a, b, c], teinte, ROC)
        g.appuis.face([a, b, c], "ffffff")

    for j in range(3):
        bas, haut = tours[j : j + 2]
        for k, b in enumerate(bas):
            nuance = (0.638, 1.0, 1.34)[j] * r.uniform(0.841, 1.161)
            peau(bas[k - 1], haut[k - 1], haut[k], melange(ton, nuance))
            peau(bas[k - 1], haut[k], b, melange(ton, nuance * 0.917))
    if y0 > 0:
        for k, b in enumerate(tours[0]):
            peau(p + Y * y0, tours[0][k - 1], b, "705341")
    coeur = p + Y * (y1 + casse * 0.088)
    for k, b in enumerate(tours[3]):
        peau(coeur, b, tours[3][k - 1], melange(ton, r.uniform(1.05, 1.437)))


def _lit(g, x, z, w, d):
    from maillage import Y

    p = g.sol(x, z)
    hauteurs = [g.sol(x + i * w / 2, z + j * d / 2).y for i in (-1, 1) for j in (-1, 1)]
    haut = max(*hauteurs, p.y)
    return p + Y * (haut - p.y), min(*hauteurs, p.y) - haut - 0.213


def _insigne(o, p, s):
    from maillage import CUIVRE, LAITON, X, Y, Z, ÉMAIL

    # À deux, les deux demi-soleils reprennent les 22 pétales du dallage.
    n, u = Z * (-s), X * (-s)
    q = p + n * 1.293 + Y * 2.087
    o.fut(q - n * 0.074, q + n * 0.066, 0.666, 0.625, "95603f", CUIVRE, n=22)
    o.fut(q + n * 0.053, q + n * 0.081, 0.55, 0.533, "375e5a", ÉMAIL, n=22)
    a = q + n * 0.093
    for j in range(11):
        t = tau * j / 11
        v = u * cos(t) + Y * sin(t)
        w = (Y * cos(t) - u * sin(t)) * 0.069
        b = a + v * 0.309
        dos = b + n * 0.069
        o.face([a + v * 0.113, b - w, a + v * 0.511, dos], "e0b574", LAITON)
        o.face([a + v * 0.113, dos, a + v * 0.511, b + w], "a76b3d", CUIVRE)
    o.fut(a - n * 0.018, a + n * 0.072, 0.155, 0.098, "f3c878", LAITON, n=11)


def _rotonde(g):
    from maillage import LIMBE, PETALE, X, Y, Z
    from urbus_flore import feuille

    o = g.lot("Parvis002_Piliers", "Forêt")
    for s in (-1, 1):
        r = Random(247812 + s)
        p, bas = _lit(g, 2142.75, 8060 + 15 * s, 4.5, 4.5)
        _pierre(g, o, r, p, 4.5, 4.5, bas, 0.424, "65636a")
        _pierre(g, o, r, p, 4.09, 4.09, 0.377, 0.695, "c29667")
        _pierre(g, o, r, p, 3.45, 3.45, 0.641, 1.017, "937355")
        q = p - X * 0.05
        _pierre(g, o, r, q, 2.4, 2.6, 0.938, 3.254, "a07650")
        _pierre(g, o, r, q, 2.554, 2.785, 3.206, 3.43, "626673")
        _pierre(g, o, r, q, 2.458, 2.721, 3.391, 3.592, "b9935d")
        if s < 0:
            _pierre(g, o, r, q, 2.403, 2.617, 3.537, 5.096, "a77444")
            _pierre(g, o, r, q, 2.32, 2.55, 5.019, 7.36, "896340", 1.313)
        else:
            _pierre(g, o, r, q, 2.382, 2.612, 3.505, 5.187, "a97a4e", 1.067)
        _insigne(o, q, s)
        # Bordures rouge orangé du quart ouest, à l'extérieur des dalles.
        for _ in range(10):
            x = r.uniform(-14.86, -4.13)
            d = r.uniform(18.14, min(22.72, (23.54**2 - x * x) ** 0.5))
            for _ in range(4):
                t = r.uniform(0, tau)
                u, v = X * cos(t) + Z * sin(t), Z * cos(t) - X * sin(t)
                pied = g.sol(2140 + x + u.x * 0.23, 8060 + s * d + u.z * 0.23, -0.032)
                haut = pied + Y * r.uniform(0.255, 0.574) + u * 0.053
                o.fut(pied, haut, 0.009, 0.005, "647439", LIMBE, n=3, cap=False)
                feuille(o, pied.lerp(haut, 0.17), pied + Y * 0.182 + u * 0.194, v * 0.039, "a7b65a")
                for k in range(5):
                    a = k * tau / 5
                    bout = haut + (u * cos(a) + v * sin(a)) * 0.069 + Y * 0.053
                    o.face(
                        [haut, bout - (v * cos(a) - u * sin(a)) * 0.039, bout + (v * cos(a) - u * sin(a)) * 0.039],
                        r.choice(("fa7852", "db503e", "f7894b")),
                        PETALE,
                    )


def _coude(g):
    from maillage import Y

    o = g.lot("Parvis002_Coude", "Forêt")
    r = Random(248190)
    # Deux piles disjointes au sortir du vallon. De l'ancienne assise,
    # les fragments décroissent en revenant vers le point cartographique.
    for i, (x, z, _) in enumerate(_COUDE):
        p, bas = _lit(g, x, z, 2.78, 2.65)
        _pierre(g, o, r, p, 2.78, 2.65, bas, 0.472, "735e54")
        _pierre(g, o, r, p, 2.45, 2.314, 0.408, 0.72, "aa885c")
        _pierre(g, o, r, p, 1.72, 1.64, 0.633, (3.076, 4.256, 1.474)[i], "99734b", 0.815)
        for j in range(5):
            a = tau * j / 5 + r.uniform(-0.175, 0.175)
            d = r.uniform(1.94, 2.28)
            w = r.uniform(0.411, 0.836)
            q, bas = _lit(g, x + d * cos(a), z + d * sin(a), w, w * 0.731)
            _pierre(g, o, r, q - Y * 0.09, w, w * 0.731, bas, r.uniform(0.219, 0.443), "997b58", 0.117)


def _roseaux(g):
    from maillage import LIMBE, X, Y, Z, melange
    from urbus_flore import feuille

    o = g.lot("Parvis002_Aigrettes", "Forêt")
    r = Random(260180)
    x, z, _ = _TIGES
    u, n = X * 0.521 - Z * 0.854, X * 0.854 + Z * 0.521
    souffle = -X * 0.451 - Z * 0.893
    # Groupes décalés le long des cent premiers mètres lus à rebours.
    # Les panicules blondes prolongent les grandes lames souples du dessin.
    for a, b, nb, h in (
        (-3.66, 0.38, 7, 1.76),
        (-1.68, -0.83, 10, 2.38),
        (0, 0.29, 13, 3.141),
        (1.84, 0.737, 9, 2.447),
        (3.862, -0.97, 6, 1.88),
    ):
        for _ in range(nb):
            t = r.uniform(0, tau)
            v = u * cos(t) + n * sin(t)
            q = u * a + n * b + v * r.uniform(0.103, 0.654)
            p = g.sol(x + q.x, z + q.z, -0.055)
            e = h * r.uniform(0.66, 1.081)
            genou = p + (Y * 0.481 + v * 0.051) * e
            pointe = p + (Y + v * 0.101 + souffle * 0.146) * e
            ton = r.choice(("71924a", "cbae62", "bda553", "8e994a"))
            o.courbe([p, genou, pointe], (0.032, 0.021, 0.009), ton, LIMBE, 4, cap=False)
            for k in range(5):
                s = t + k * 2.52
                axe = u * cos(s) + n * sin(s)
                cote = n * cos(s) - u * sin(s)
                depart = p.lerp(genou, 0.122 + k * 0.216) if k < 4 else genou.lerp(pointe, 0.271)
                bout = depart + (axe * 0.264 + Y * r.uniform(0.102, 0.314) + souffle * 0.087) * e
                feuille(o, depart, bout, cote * (e * 0.028), melange(ton, 0.693 + 0.157 * k))
            if r.random() < 0.86:
                hampe = (pointe - genou).normalized() + souffle * 0.182
                fin = pointe + hampe * r.uniform(0.288, 0.57)
                o.courbe(
                    [pointe, pointe.lerp(fin, 0.348), fin],
                    (0.042, 0.092, 0.012),
                    r.choice(("ffe3a3", "e2be69", "e0bf79")),
                    LIMBE,
                    n=5,
                    cap=False,
                )
                for k in (-1, 1):
                    feuille(o, pointe, fin + v * (0.122 * k), n * 0.044, "ebd393")


def installer(g):
    o = g.lot("Parvis002_Fanaux", "Forêt")
    g.plan["lampes_bois"] = [_lampe(g, o, x, z, i) for i, (x, z) in enumerate(_LAMPES)]
    _coude(g)
    _rotonde(g)
    _roseaux(g)
