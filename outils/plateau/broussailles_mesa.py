"""Mesa de la cuvette (002, L020). Le point de vue V1 sert de repère local.

L'espèce et l'implantation des cépées sont des choix de décor. Les bois fins
et les herbes restent souples, sans appui ni pose de plante sur le sentier.
"""

from math import tau
from random import Random

from ensembles_blender import radial
from maillage import BOIS, LIMBE, PETALE, X, Y, Z, melange
from urbus_flore import couronne, feuille

# Teinte du cœur, des pousses à l'extérieur et des feuilles de l'année.
_FEUILLES = (
    ("48623c", "749042", "b3c055"),
    ("395c45", "59824b", "9fb861"),
    ("697537", "939745", "dbc16a"),
)
_VENT = X * 0.81 - Z * 0.58


def _pousse(o, r, p, a, e, tons, fleur):
    """Un bout de branche à feuilles alternées émerge de la masse ombrée."""
    u, n = radial(a), radial(a + tau / 4)
    q = p + (u * r.uniform(0.218, 0.358) + Y * r.uniform(0.208, 0.402) + _VENT * 0.081) * e
    o.fut(p, q, e * 0.009, e * 0.003, "787036", BOIS, 3, cap=False)
    for i in range(7):
        t = 0.28 + i * 0.119
        v = n * (1 if i % 2 else -1)
        racine = p.lerp(q, t)
        axe = u * r.uniform(0.41, 0.9) + v * (1.24 - 0.54 * t) + Y * (1.38 * t - r.uniform(0.47, 0.84))
        normal = axe.cross(Y + n * r.uniform(-0.49, 0.49)).normalized()
        longueur = e * r.uniform(0.145, 0.205) * (1.3 - 0.61 * t)
        c = melange(tons[1 + (i >= 5)], 0.57 + 0.72 * t)
        feuille(o, racine, racine + axe * longueur, normal * (longueur * 0.315), c)
    if fleur:
        # Quelques corolles crème, d'un seul côté au bout des grandes hampes.
        for j in range(5):
            angle = a + j * tau / 5
            v, w = radial(angle), radial(angle + tau / 4)
            bout = q + (v * 0.042 + Y * r.uniform(0.018, 0.04)) * e
            feuille(o, q, bout, w * (0.021 * e), r.choice(("ffe7a7", "fff0cf", "fbd88c")), PETALE)
        o.fut(q, q + Y * (0.024 * e), 0.014 * e, 0.011 * e, "df9a39", PETALE, 5)
    else:
        feuille(o, q, q + (q - p).normalized() * (0.117 * e), n * (0.03 * e), tons[2])


def _cepee(o, r, p, e, tons, proche):
    # Le port penché suit la même brise. Les deux couronnes de la fourche
    # se recouvrent, avec un intervalle entre les rameaux au-dessus du bois.
    phase = r.random() * tau
    nb = r.randrange(5, 8) if proche else 5
    for j in range(nb):
        a = phase + j * tau / nb + r.uniform(-0.26, 0.26)
        u, n = radial(a), radial(a + tau / 4)
        rayon = r.uniform(0.17, 0.61) if j else 0.123
        h = r.uniform(1.13, 1.48) - rayon * 0.93
        pied = p + u * (0.085 * e)
        coude = pied + (u * (0.39 * rayon) + Y * (0.33 * h) + n * r.uniform(-0.11, 0.11)) * e
        bout = p + (u * rayon + Y * h + _VENT * (0.096 * h)) * e
        o.courbe(
            [pied, coude, bout],
            [0.038 * e, 0.025 * e, 0.011 * e],
            r.choice(("635040", "584337", "776044")),
            BOIS,
            5 if proche else 3,
            cap=False,
        )
        for k in range(2 if proche else 1):
            b = a + (1.13 if k else -0.51)
            q = bout
            if k:
                q = coude.lerp(bout, 0.61) + radial(b) * (0.348 * e)
                o.fut(coude, q, 0.022 * e, 0.008 * e, "72563d", BOIS, 4, cap=False)
            # Maintenir la largeur sous le seuil des couronnes lointaines à sept pans.
            d = min(0.409, e * r.uniform(0.26, 0.342) * (0.91 if k else 1))
            port = (d * 1.28, d * r.uniform(0.64, 1.02), d * 1.05)
            ton = melange(tons[0], (0.63 if k else 0.87) + 0.38 * h)
            couronne(o, q, b, port, ton, a + r.random(), False)
            if proche:
                _pousse(o, r, q, b, e, tons, not k and j % 3 == 1)
                _pousse(o, r, q, b + r.uniform(1.71, 3.99), e * 0.855, tons, False)
            elif e > 0.67 and j % 2:
                _pousse(o, r, q, b, e, tons, False)


def _herbes(g, o, r, x, z, e):
    """Rosettes d'herbe sèche et brins cassés, avec leurs propres ancrages."""
    p = g.sol(x, z, -0.035)
    ton = r.choice(("a3a749", "979c47", "ceac51", "768940"))
    for j in range(8):
        a = j * 2.4 + r.uniform(-0.74, 0.74)
        u, n = radial(a), radial(a + tau / 4)
        pied = p + u * (0.068 * e)
        courbe = pied + (Y * r.uniform(0.113, 0.31) + u * 0.057 + _VENT * 0.042) * e
        bout = courbe + (Y * r.uniform(-0.08, 0.187) + u * 0.122 + _VENT * 0.067) * e
        w = n * (r.uniform(0.012, 0.026) * e)
        o.face(
            [pied - w, pied + w, courbe + w, courbe - w],
            ton,
            LIMBE,
            tons=[melange(ton, t) for t in (0.31, 0.31, 0.89, 0.89)],
        )
        o.face([courbe - w, courbe + w, bout], ton, LIMBE, tons=[melange(ton, t) for t in (0.89, 0.89, 1.65)])


def installer(g):
    """Une seule maille de décor. Les coordonnées sont relatives à la vue L020."""
    o = g.lot("PatureSud_Mesa", "Relais")
    # Approche depuis (80, 4120), puis deux ailes inégales et une retombée basse.
    # Les visées vers (160, 4220) et (160, 4320) passent au-dessus de celle-ci.
    groupes = (
        # dx, dz, taille, palette, rameaux détaillés
        (10.91, -24.21, 0.76, 1, False),
        (10.24, -23.44, 0.42, 0, False),
        (-1.71, -15.36, 0.83, 0, False),
        (-2.43, -14.98, 0.53, 2, False),
        (6.36, -8.13, 0.55, 2, False),
        (-2.57, -4.85, 0.92, 1, False),
        (-2.05, -4.16, 0.57, 0, False),
        (4.45, -3.72, 0.87, 2, False),
        (4.36, -2.65, 1.01, 1, False),
        (3.66, -1.67, 1.22, 1, True),
        (3.21, -0.78, 1.28, 0, True),
        (3.93, -0.15, 0.58, 2, True),
        (1.94, 0.43, 0.49, 1, True),
        (2.24, 1.23, 0.353, 0, True),
        (1.64, 1.71, 0.465, 2, True),
        (1.17, 2.68, 0.49, 1, True),
        (-0.65, 2.46, 1.24, 1, True),
        (-1.32, 3.38, 1.08, 0, True),
        (-2.11, 3.92, 0.71, 2, False),
        (-4.47, 4.08, 0.59, 1, False),
        (0.50, 4.31, 1.34, 0, False),
    )
    for i, (dx, dz, e, palette, proche) in enumerate(groupes):
        r = Random(260020 + i)
        x, z = 66 + dx, 4179 + dz
        _cepee(o, r, g.sol(x, z, -0.048), e, _FEUILLES[palette], proche)
        if proche:
            for j in range(6):
                a = j * tau / 6 + r.uniform(-0.39, 0.39)
                d = radial(a) * r.uniform(0.54, 1.01) * e
                _herbes(g, o, r, x + d.x, z + d.z, e * r.uniform(0.53, 1.09))
