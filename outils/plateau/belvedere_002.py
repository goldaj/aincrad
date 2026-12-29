"""Balcon des tables. Étage 002-v1, repère belvedere, extrapolation du projet.

Pas de piste supplémentaire. La marche quitte la prairie pour une trouée
dans les arbres puis remonte l'épaule naturelle des deux tables. Le seuil
et sa falaise sculptée restent hors du domaine de la retouche de terrain.
"""

from math import cos, sin, tau
from random import Random


DEPARTS = {"belvedere": ("prairie", 51)}


def relief(est, sud, terrain, pistes):
    """Deux raccords de pente, puis l'échancrure qui montre le champ d'arrivée."""

    import numpy as np

    def s(t):
        t = np.clip(t, 0.0, 1.0)
        return t * t * (3.0 - 2.0 * t)

    i = slice(*est.searchsorted([650, 776]))
    j = slice(*sud.searchsorted([-575, -265]))
    x, z = est[None, i], sud[j, None]
    h = terrain[j, i]
    libre = s((pistes[j, i] - 7.1) / 11.0)
    # Adoucir la crête existante entre le dernier bosquet et les bancs de grès.
    # L'axe du promontoire se décale de 15 m vers l'ouest en montant.
    u = 733.0 + 15.0 * s((z + 357.0) / 46.0)
    a = (
        s((25.0 - abs(x - u)) / 18.0)
        * s((z + 409.0) / 26.0)
        * s((-z - 278.0) / 26.0)
        * libre
    )
    cible = np.interp(
        -z,
        [285, 295, 305, 315, 325, 355, 365, 375, 385, 400],
        [2.4, 2.67, 3.03, 3.72, 5.06, 18.86, 23.36, 26.67, 28.93, 30.58],
    )
    h += (cible - 0.0042 * (x - u) ** 2 - h) * a
    # Une selle entre les deux tables, avec un repli vers le sud-ouest.
    a = (
        s((31.0 - abs(x - 704.0)) / 19.0)
        * s((-z - 450.0) / 24.0)
        * s((z + 545.0) / 22.0)
        * libre
    )
    cible = np.interp(
        -z,
        [451, 465, 475, 480, 500, 510, 520, 535],
        [31.36, 31.48, 32.81, 34.2, 41.28, 44.03, 45.46, 46.94],
    )
    h += (cible + 0.036 * (x - 704.0) - h) * a
    # Depuis la cote du repère (48,61 m), le bourrelet au sud fermait
    # tout le champ. Entailler son bord herbeux en respectant les versants.
    a = (
        s((39.0 - abs(x - 704.0 + 0.094 * (z + 550.0))) / 23.0)
        * s((z + 555.0) / 10.0)
        * s((-z - 460.0) / 23.0)
        * libre
    )
    pente = 48.61 - (z + 550.0) * 0.142 + 0.00058 * (x - 705.0) ** 2
    h -= np.maximum(h - pente, 0.0) * a


# X, Z et Y du passage sur les triangles à 5 m de la V1. La première
# station reste celle du chemin, la suivante est déjà au nord de son axe.
PASSAGE = (
    (769, -196, 2.775),
    (769.5, -213, 2.516),
    (771, -224, 2.379),
    (770, -239, 2.110),
    (767, -258, 2.042),
    (767, -272, 2.134),
    (769, -285, 2.101),
    (768, -294, 1.971),
    (760, -301, 2.235),
    (757, -311, 3.053),
    (755, -319, 3.960),
    (752, -325, 4.786),
    (749, -332, 7.898),
    (740, -336, 10.115),
    (735, -344, 13.793),
    (734, -355, 18.840),
    (736, -365, 23.305),
    (735, -375, 26.653),
    (735, -385, 28.912),
    (735, -391, 29.560),
    (735, -401, 30.678),
    (735, -405, 31.115),
    (733, -424, 33.267),
    (725, -438, 32.255),
    (720, -450, 31.310),
    (707, -456, 31.429),
    (699, -461, 31.219),
    (699, -475, 32.630),
    (701, -484, 35.508),
    (705, -497, 40.254),
    (708, -508, 42.655),
    (709, -517, 43.936),
    (706, -532, 46.057),
    (705, -544, 47.758),
    (705, -550, 48.610),
)


def chemins():
    """Halte basse face aux lacets au point 19, vue du haut au dernier point."""
    from urbus_plan import lire, local

    nom, i = DEPARTS["belvedere"]
    _, x, z, y = lire("itineraires.json")["troncons"][nom]["points"][i]
    return {"belvedere": [[*local(x, z), y], *[list(q) for q in PASSAGE]]}


# Centre, rayons, hauteur et angle de la grande fracture sur chaque promontoire.
# Les deux bords épargnent le milieu du pré. L'intervalle de roche reste enherbé.
BANCS = (
    (740.4, -379.5, 2.56, 1.86, 0.74, 0.19),
    (744.83, -379.8, 1.68, 1.12, 0.51, -0.14),
    (741.6, -394.13, 3.93, 2.16, 1.14, -0.28),
    (746.43, -395.52, 1.74, 1.51, 0.67, -0.29),
    (726.97, -403.54, 3.11, 1.54, 0.9, -0.15),
    (711.35, -488.8, 2.18, 1.37, 0.79, 0.43),
    (696.41, -499.1, 3.63, 1.83, 1.29, 0.19),
    (697.31, -545.73, 4.28, 1.92, 0.96, -0.24),
    (692.15, -545.67, 1.92, 1.28, 0.68, 0.07),
    (699.11, -548.54, 1.83, 1.21, 0.49, -0.41),
    (712.41, -545.31, 4.53, 1.78, 1.15, 0.22),
    (717.56, -545.02, 1.92, 1.45, 0.81, 0.62),
    (710.26, -547.82, 1.75, 1.49, 0.53, 0.26),
    (709.22, -554.78, 2.14, 1.12, 0.45, -0.35),
)


def _assise(g, o, r, x, z, rx, rz, h, a):
    """Le ruban clair passe sous un léger surplomb. Même coupe pour les appuis."""
    from maillage import GRÈS, Y, melange, rotation
    from pierres_falun import _pierre

    p = g.sol(x, z)
    u, _, v = rotation(a)
    tours = []
    for i in range(16):
        t = tau * i / 16
        k = r.uniform(0.87, 1.055)
        # Angles arasés d'une dalle rompue, puis lignes de lit inclinées.
        b = u * (rx * cos(t) * k / (0.62 + 0.38 * abs(cos(t)))) + v * (rz * sin(t) * k)
        tours.append((b, r.uniform(-0.041, 0.033), g.sol(x + b.x, z + b.z).y))
    haut = p + Y * h
    anneaux = []
    for j, (f, t, ton) in enumerate(
        (
            (0.929, 0.0, "764b36"),
            (0.995, 0.245, "995935"),
            (0.936, 0.421, "c77d45"),
            (0.871, 0.476, "e6b16e"),
            (0.857, 0.527, "764639"),
            (0.987, 0.594, "995635"),
            (1.0, 0.763, "cf884e"),
            (0.889, 0.921, "ecb371"),
            (0.767, 0.976, "edc185"),
        )
    ):
        ligne = []
        for i, (b, e, sol) in enumerate(tours):
            creux = 0.047 * sin(4.2 * i + x * 0.69) + e
            pied = sol - p.y
            # L'assise prend naissance dans le sol et le toit suit un pendage plus doux.
            y = pied + max(0.17, h - 0.55 * pied) * (t + creux) if j else pied - 0.38
            ligne.append(p + b * f + Y * y)
        anneaux.append((ligne, melange(ton, 0.955 + 0.057 * cos(0.167 * x))))
    _pierre(o, g.appuis, p - Y * (0.53 + h * 0.19), haut, anneaux, "f0bf80", GRÈS)


# Les groupes restent en bouquets, sans souligner de l’itinéraire comme une route.
# La couleur se refroidit dans le repli, puis se rapproche du miel au soleil.
TOUFFES = (
    (737.91, -381.89, 1.52, False),
    (739.08, -381.21, 1.28, True),
    (741.58, -383.55, 0.93, True),
    (738.89, -388.41, 1.36, False),
    (739.86, -387.71, 0.89, True),
    (742.21, -387.61, 1.42, False),
    (732.75, -385.13, 1.11, False),
    (732.26, -397.67, 1.46, True),
    (724.17, -449.13, 1.28, True),
    (704.79, -460.43, 1.18, False),
    (707.54, -487.19, 1.26, False),
    (700.18, -502.26, 1.85, True),
    (701.26, -506.28, 0.72, True),
    (703.01, -513.64, 1.78, False),
    (713.12, -522.39, 1.36, True),
    (702.06, -530.47, 1.72, True),
    (698.24, -542.86, 1.97, False),
    (701.38, -548.29, 1.12, True),
    (702.81, -547.74, 0.81, True),
    (701.43, -545.89, 1.25, False),
    (706.92, -548.08, 0.72, True),
    (707.42, -546.23, 1.09, True),
    (710.63, -549.77, 1.54, False),
    (714.83, -548.09, 1.88, True),
    (701.16, -554.96, 1.35, False),
    (706.44, -556.76, 1.97, True),
)


def _touffe(g, o, r, x, z, rayon, or_):
    from maillage import X, Y, Z, LIMBE, PETALE, melange
    from urbus_flore import feuille

    for j in range(10):
        a = j * 2.39 + r.uniform(-0.42, 0.42)
        d = rayon * (j / 10) ** 0.58
        p = g.sol(x + d * cos(a) * 1.21, z + d * sin(a) * 0.791) - Y * 0.051
        h = r.uniform(0.287, 0.64) * (0.98 - 0.026 * j)
        vert = r.choice(("769135", "8fa23c", "748940", "bcad4b"))
        for k in range(6):
            b = a + k * 2.391
            v = X * cos(b) + Z * sin(b)
            t = p + v * 0.046
            feuille(
                o,
                t,
                t + (Y * r.uniform(0.52, 1.07) + v * r.uniform(0.24, 0.76)) * h,
                v.cross(Y) * r.uniform(0.022, 0.035),
                vert,
            )
        if j % 3:
            continue
        u = X * cos(a) + Z * sin(a)
        q = p + Y * (1.17 * h) + u * 0.112
        o.courbe(
            [p, p.lerp(q, 0.54) - u * 0.046, q],
            [0.009, 0.008, 0.006],
            "7d8739",
            LIMBE,
            n=3,
            cap=False,
        )
        teinte = r.choice(
            ("ffdb62", "ffb82e", "fff0ac") if or_ else ("a8c9ff", "7ea9e2", "d5e0ff")
        )
        n = (Y + u * 0.58).normalized()
        v = u.cross(Y)
        w = v.cross(n)

        def pointe(t):
            return v * cos(t) + w * sin(t)

        for k in range(6):
            t = tau * k / 6 + a
            bord = q + pointe(t) * 0.077 + n * 0.026
            demi = pointe(t + tau / 4) * 0.03
            o.face(
                [q, bord - demi, bord + n * 0.009 + pointe(t) * 0.019, bord + demi],
                melange(teinte, r.uniform(0.91, 1.06)),
                PETALE,
            )
        o.boule(
            q + n * 0.012,
            (0.026, 0.018, 0.024),
            "e89726" if or_ else "ffda67",
            PETALE,
            n=5,
            etages=2,
        )


def profil(mesure):
    """Les jalons restent fixes. Lire le sol entre eux à un mètre au plus."""
    from math import ceil, hypot

    axe = chemins()["belvedere"]
    ligne = [axe[0]]
    for (x, z, _), b in zip(axe, axe[1:]):
        u, v, _ = b
        n = ceil(hypot(u - x, v - z))
        for i in range(1, n):
            a, c = round(x + (u - x) * i / n, 5), round(z + (v - z) * i / n, 5)
            ligne.append([a, c, round(float(mesure(a, c)), 5)])
        ligne.append(b)
    return ligne


def _pelouses(g):
    """Graminées vers le bord au soleil, fougères au creux des rochers."""
    from math import hypot

    r = Random(260291)
    passage = chemins()["belvedere"]

    # Distance aux segments de marche. Les hampes hautes et les fougères
    # laissent une trouée étroite dans les fleurs, même dans les virages.
    def passage_libre(x, z):
        d = 99.0
        for (u, v, _), (a, b, _) in zip(passage, passage[1:]):
            if abs(u - x) > 23 or abs(v - z) > 23:
                continue
            t = min(
                1.0,
                max(
                    0.0,
                    ((x - u) * (a - u) + (z - v) * (b - v))
                    / ((u - a) ** 2 + (v - b) ** 2),
                ),
            )
            d = min(d, hypot(x - u - t * (a - u), z - v - t * (b - v)))
        return d

    def semer(x, z, palette, facteur):
        dist = passage_libre(x, z)
        if dist < 0.76 or g.carte.mesure(x, z, g.carte.v) < 3.08:
            return
        y = g.sol(x, z)
        if (
            max(
                abs(g.sol(x + u, z + v).y - y.y)
                for u, v in ((0.8, 0.0), (-0.8, 0.0), (0.0, 0.8), (0.0, -0.8))
            )
            > 0.38
        ):
            return
        if any(
            ((x - a) / rx) ** 2 + ((z - b) / rz) ** 2 < 0.77
            for a, b, rx, rz, *_ in BANCS
        ):
            return
        t = r.uniform(0.67, 1.24) * facteur * min(1.0, dist * 0.64)
        espece = r.choice(palette)
        g.poser(espece, y, r.uniform(0, tau), (1.17 * t, t, 1.14 * t))

    prairie = ("HerbesFolles", "HerbesFolles", "Herbes6", "Herbes3")
    bleues = ("Herbes0", "Herbes1", "HerbesFolles")
    soleil = ("Herbes2", "Herbes6", "Herbes4", "HerbesFolles")
    # Les graines les plus loin des assises restent en groupes séparés.
    for i, (a, b, _) in enumerate(passage[4:], 4):
        for j in range(6):
            x = a + r.uniform(-18.0, 21.0)
            z = b + r.uniform(-7.0, 7.0)
            if (i + j) % 3 and j < 4:
                x = a + r.choice((-1, 1)) * r.uniform(1.0, 5.0)
            couleur = r.choice((prairie, soleil, prairie, bleues))
            for _ in range(r.randint(8, 19)):
                semer(r.gauss(x, 1.54), r.gauss(z, 1.18), couleur, 0.88)
    for x, z, rx, rz, *_ in BANCS:
        for i in range(32):
            a = r.random() * tau
            d = r.uniform(0.92, 1.63)
            semer(
                x + rx * d * cos(a),
                z + rz * d * sin(a),
                ("HerbesFougeres", "HerbesRonces", "HerbesFolles"),
                0.93,
            )
    # Deux petites combes fleuries, sans fermer la visée entre les dalles.
    for a, b, dx, dz in (
        (706.0, -544.0, 1.4, 0.15),
        (740.0, -384.0, -0.28, 1.05),
        (755.0, -313.0, 0.6, 1.24),
    ):
        for _ in range(380):
            t = r.gauss(0, 4.7)
            x = a + t * dx + r.gauss(0, 2.1)
            z = b + t * dz + r.gauss(0, 2.3)
            semer(x, z, soleil if t > 0 else bleues, 0.99)


def installer(g):
    _pelouses(g)
    r = Random(2070550)
    o = g.lot("GresBelvedere", "Belvedere")
    for banc in BANCS:
        _assise(g, o, r, *banc)
    o = g.lot("FleursBelvedere", "Belvedere")
    for t in TOUFFES:
        _touffe(g, o, r, *t)
