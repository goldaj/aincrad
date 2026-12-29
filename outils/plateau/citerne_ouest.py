"""Les deux captages de l'ouest. Étage 002, dessin original à partir du plan V1.

Le repère « citerne » désigne la jonction. Le bassin, sa haie, son banc et
les 18 pierres suivent sites.cjs. Le puits des dalles rouges est un autre
repère, sur l'oued. Treuil, godet, clapets et hauteurs sont des choix 3D.
"""

from math import cos, sin, tau
from random import Random

import numpy as np


DEPARTS = {"citerne": ("desert", 277), "puits": ("oued", 132)}


def chemins():
    """De l'axe de la piste au bord sud-est du bassin ou à l'est du treuil."""
    from urbus_plan import lire, local

    pistes = lire("itineraires.json")["troncons"]
    acces = {
        "citerne": [[-2613.0, 1587.5, 4.298], [-2615.7, 1585.1, 4.3]],
        "puits": [[-2735.34, 2174.55, 2.618]],
    }
    for cle, (voie, n) in DEPARTS.items():
        _, x, z, y = pistes[voie]["points"][n]
        acces[cle].insert(0, [*local(x, z), y])
    return acces


def relief(est, sud, terrain, pistes):
    """Petit terre-plein sous le bassin. Préserver les triangles des trois pistes."""

    def lisse(t):
        t = np.clip(t, 0.0, 1.0)
        return t * t * (3.0 - 2.0 * t)

    i = slice(*est.searchsorted([-2644, -2598]))
    j = slice(*sud.searchsorted([1558, 1604]))
    h = terrain[j, i]
    r = np.hypot(est[None, i] + 2621.0, sud[j, None] - 1581.0)
    h += (4.30 - h) * lisse((22.0 - r) / 10.0) * lisse((pistes[j, i] - 7.1) / 3.0)
    # Le puits est porté par le talus de l'oued, à 2,82 m de son axe.


def _empreintes():
    """Tirages de sol dans sites.cjs, dans l'ordre des 18 ellipses roses."""
    graine = 2007 + 257 * 13

    def r(a=0.0, b=1.0):
        nonlocal graine
        graine = (1664525 * graine + 1013904223) & 0xFFFFFFFF
        return a + (b - a) * graine / 4294967296

    for j in range(18):
        x, z, rayon, ratio = (
            -2610 + r(9, 27),
            1590 + r(-30, -18),
            r(0.5, 3.2),
            r(0.6, 1.0),
        )
        pts = []
        for i in range(17):
            t, k = tau * i / 17, r(0.82, 1.02)
            pts.append((k * cos(t), k * ratio * sin(t)))
        yield x, z, rayon, pts
        # Les nuances du flanc et les vingt traits de taille consomment les tirages suivants.
        for _ in range(sum(u + v >= -0.28 for u, v in pts) + 80):
            r()


def _gres(g, o):
    from maillage import GRÈS, V, Y
    from pierres_falun import _pierre

    for j, (x, z, rayon, pts) in enumerate(_empreintes()):
        p = g.sol(x, z)
        h = rayon * (0.28 + 0.17 * cos(3.9 * j))
        lits = []
        for r, y, ton in (
            (1.0, -0.16, "84403a"),
            (0.97, 0.46 * h, "b75c46"),
            (0.74, 0.90 * h, "eb9161"),
        ):
            ligne = []
            for i, (u, v) in enumerate(pts):
                d = V((r * u * rayon, y + 0.036 * sin(2.4 * i + j), r * v * rayon))
                if j == 17:
                    # Sur la dernière dalle seulement, retailler le bord au sud-est.
                    # Normale au segment final de desert, vers la piste.
                    projection = 0.5547 * d.x + 0.83205 * d.z
                    if projection > 0.25:
                        d = V((d.x * 0.25 / projection, d.y, d.z * 0.25 / projection))
                ligne.append(p + d)
            lits.append((ligne, ton))
        _pierre(o, g.appuis, p - Y * 0.18, p + Y * h, lits, "eea16c", GRÈS)


def _rayon(a):
    from maillage import X, Z

    return X * cos(a) + Z * sin(a)


def _anneau(g, o, p, grand):
    """Assises en quinconce, couvre-joints ébréchés et margelle porteuse continue."""
    from maillage import GRÈS, ROC, Y, melange

    n, ri, re, h = (48, 4.8, 5.8, 0.65) if grand else (14, 0.54, 0.96, 0.80)
    r = Random(2077 + n)

    def tranche(a, profil):
        u = _rayon(a)
        return [p + u * t + Y * y for t, y in profil]

    # Soubassement sous le niveau du sol, joint en retrait et cuvelage.
    profil = [
        (re - 0.058, -0.15),
        (re - 0.058, h - 0.053),
        (ri + 0.045, h - 0.053),
        (ri + 0.045, -0.06),
    ]
    contact = [
        (re, -0.14),
        (re, h - 0.04),
        (re - 0.04, h),
        (ri + 0.04, h),
        (ri, h - 0.04),
        (ri, -0.06),
    ]
    for i in range(n):
        a, b = i * tau / n, (i + 1) * tau / n
        for lot, section in ((o, profil), (g.appuis, contact)):
            v, w = tranche(a, section), tranche(b, section)
            for k in range(len(v) - 1):
                lot.face([v[k], v[k + 1], w[k + 1], w[k]], "706458", ROC)

    palettes = (
        ("9d7456", "bc8a5e", "ad7958", "a17658"),
        ("bd8157", "cd9564", "c2916b", "b47953"),
        ("ecd5a2", "d5b584", "e1c291", "f4dfb2")
        if grand
        else ("bd7758", "df9463", "ca7555", "e1a476"),
    )
    for k, (bas, haut) in enumerate(
        ((-0.12, h * 0.34), (h * 0.34, h - 0.186), (h - 0.186, h))
    ):
        for i in range(n):
            col = r.choice(palettes[k])
            largeur = r.uniform(0.013, 0.029) if k < 2 else r.uniform(0.027, 0.047)
            a = tau * (i + 0.5 * (k % 2)) / n
            joint = r.uniform(0.004, 0.009) / re
            ro = re - r.uniform(0.015, 0.033) if k < 2 else re
            rt = ri + (r.uniform(0.005, 0.027) if k < 2 else 0.0)
            y = haut - r.uniform(0.000, 0.009)
            s = [
                (ro - 0.017, bas),
                (ro, bas + 0.021),
                (ro, y - largeur),
                (ro - largeur, y),
                (rt + 0.029, y),
                (rt, y - 0.028),
                (rt, bas + 0.016),
                (rt + 0.013, bas),
            ]
            v, w = tranche(a + joint, s), tranche(a + tau / n - joint, s)
            # Les faces d'about gardent les joints sombres aux angles rasants.
            o.face(v[::-1], melange(col, 0.69), ROC)
            o.face(w, melange(col, 0.69), ROC)
            for j, f in enumerate((0.76, 0.97, 1.10, 1.0, 0.83, 0.72, 0.68)):
                o.face([v[j], v[j + 1], w[j + 1], w[j]], melange(col, f), GRÈS)
    return ri, n


def _eau(g, o, p, grand):
    from maillage import ROC, LIMBE, Y

    ri, n = _anneau(g, o, p, grand)
    eau = g.lot("EauCiterne" if grand else "EauPuits", "Citernes")
    centre = p + Y * (0.421 if grand else 0.148)
    # Fond de réception en vol. Les deux rides du dessin partagent les UV de la nappe.
    for i in range(n):
        u, v = _rayon(i * tau / n), _rayon((i + 1) * tau / n)
        q = p + Y * 0.037
        o.face(
            [q, q + v * (ri + 0.025), q + u * (ri + 0.025)],
            "508e86" if grand else "285351",
            ROC,
        )
        if grand:
            g.appuis.face([q, q + v * (ri + 0.025), q + u * (ri + 0.025)])
        if not grand:
            eau.face(
                [centre, centre + v * (ri + 0.015), centre + u * (ri + 0.015)],
                "47a28e",
                LIMBE,
                uv=[(0.5, 0.5), (0.99, 0.99), (0.983, 0.99)],
            )
            continue

        def bord(t):
            return centre + v * t, centre + u * t

        a, b = bord(ri * 0.397)
        eau.face(
            [centre, a, b], "69e2d3", LIMBE, uv=[(0.5, 0.5), (0.65, 0.65), (0.65, 0.65)]
        )
        avant = 0.65
        for t, teinte in (
            (0.43, 0.89),
            (0.463, 0.68),
            (0.75, 0.72),
            (0.78, 0.89),
            (0.81, 0.75),
            (1.003, 0.99),
        ):
            c, d = bord(ri * t)
            eau.face(
                [a, c, d, b],
                "69e2d3",
                LIMBE,
                uv=[(f, f) for f in (avant, teinte, teinte, avant)],
            )
            a, b, avant = c, d, teinte


def _bonde(g, o, p):
    """Prise centrale à clapets, coiffe en grès et poignée de bronze."""
    from maillage import CUIVRE, GRÈS, FER, LAITON, X, Y, Z
    from pierres_falun import _pierre

    profil = (
        (0.75, -0.08, "836348"),
        (0.768, 0.47, "886545"),
        (0.69, 0.57, "e1b682"),
        (0.51, 0.6, "f1dab0"),
        (0.43, 0.88, "ad744d"),
        (0.61, 0.96, "dcc086"),
        (0.604, 1.04, "f6dfa9"),
        (0.19, 1.29, "dfbe85"),
    )
    lits = [
        ([p + _rayon(i * tau / 16) * t + Y * y for i in range(16)], ton)
        for t, y, ton in profil
    ]
    _pierre(o, g.appuis, p - Y * 0.08, p + Y * 1.30, lits, "fae4ab", GRÈS)
    for i in range(8):
        u = _rayon(i * tau / 8 + 0.69)
        q = p + Y * 0.744 + u * 0.44
        o.fut(q, q + u * 0.078, 0.146, 0.114, "5ba697", CUIVRE, n=8)
        o.fut(q + u * 0.07, q + u * 0.091, 0.078, 0.073, "2d423f", FER, n=8)
        o.fut(q + u * 0.09, q + u * 0.102, 0.036, 0.03, "f7ce73", LAITON, n=8)
        v = u.cross(Y)
        o.poutre(
            p + u * 0.60 + Y * 1.033, p + u * 0.18 + Y * 1.3, 0.032, "a47943", LAITON
        )
        for s in (-1, 1):
            o.boule(
                q + u * 0.064 + s * v * 0.102,
                (0.023,) * 3,
                "c79357",
                LAITON,
                n=5,
                etages=2,
            )
    q = p + Y * 1.299
    o.fut(q - Y * 0.02, q + Y * 0.074, 0.195, 0.162, "81603f", CUIVRE, n=12)
    o.courbe(
        [
            q
            + (X - Z) * (0.087 * cos(tau * i / 28))
            + Y * (0.059 + 0.16 * sin(tau * i / 28))
            for i in range(15)
        ],
        0.031,
        "ddab6b",
        LAITON,
        n=7,
    )


def _halte(g, o):
    from maillage import BOIS, FER, LAITON, TRONC, Y, Z, rotation
    from urbus_flore import couronne, feuille

    p = g.sol(-2619.0, 1574.0)
    axes = rotation(0.54)
    u, _, v = axes
    for j, col in enumerate(("9c5935", "af7846", "ac6338")):
        o.taille_douce(
            p + Y * 0.431 + v * (0.23 * (j - 1) - 0.025),
            (3.0, 0.098, 0.17),
            col,
            BOIS,
            axes,
            k=0,
            coupe=0.012,
        )
    g.appuis.bloc(p + Y * 0.43 - v * 0.025, (3.0, 0.1, 0.63), "ffffff", axes=axes)
    for s in (-1, 1):
        q = p + u * (s * 1.2)
        o.taille_douce(
            q + Y * 0.33 + v * 0.015, (0.24, 0.11, 0.79), "504949", FER, axes, k=2
        )
        for d in (-1, 1):
            a = q + v * (0.26 * d)
            o.poutre(a - Y * 0.058, q + v * (0.19 * d) + Y * 0.31, 0.11, "6d4833", BOIS)
            o.bloc(a + Y * 0.031, (0.192, 0.065, 0.155), "4c4845", FER, axes)
        g.appuis.bloc(q + Y * 0.167, (0.2, 0.435, 0.63), "ffffff", axes=axes)
        for d in (-1, 0, 1):
            a = q + v * (0.23 * d - 0.025)
            o.fut(a + Y * 0.47, a + Y * 0.49, 0.023, 0.02, "deae5f", LAITON, n=6)
        o.poutre(q + Y * 0.135, q - u * (0.396 * s) + Y * 0.36, 0.085, "a26e42", BOIS)
    o.poutre(
        p - u * 1.254 + Y * 0.219, p + u * 1.254 + Y * 0.219, 0.104, "754831", BOIS
    )

    r = Random(9023)
    # La haie commence à l'angle ouest de la margelle. Laisser respirer son retour.
    for i in range(10):
        q = g.sol(-2627.0, 1584.0 + 7.0 * i / 9.0)
        y = r.uniform(0.65, 1.01)
        o.fut(q - Y * 0.09, q + Y * y, 0.072, 0.026, "755439", TRONC, n=6)
        a = q + Y * (y * 0.85)
        couronne(
            o,
            a,
            r.random() * tau,
            (0.72, y * 0.98, 0.75),
            r.choice(("547036", "6b8239", "69703b")),
            1.4 * i,
            True,
        )
        for j in range(7):
            u = _rayon(j * tau / 7 + 0.71 * i)
            b = a + u * 0.49 + Y * r.uniform(-0.31, 0.43)
            couronne(
                o,
                b,
                0.54,
                (0.28, 0.32, 0.29),
                r.choice(("668639", "839940", "778043")),
                i + j,
                False,
            )
            for s in (-1, 1):
                c = b + u * 0.21 + s * Z * 0.065
                feuille(
                    o,
                    c,
                    c + u * 0.16 + Y * r.uniform(0.09, 0.24),
                    u.cross(Y) * 0.05,
                    "b5bb54",
                )
        # Le feuillage laisse passer les mains. Les quelques pieds ligneux restent solides.
        g.appuis.fut(q - Y * 0.04, q + Y * y, 0.145, 0.11, "ffffff", n=6)


def _seau(o, q):
    """Douelles, feuillard, intérieur et anse libre en retrait de la margelle."""
    from maillage import BOIS, FER, LAITON, Y, Z

    for j in range(12):

        def flanc(a):
            u = _rayon(a)
            return [
                q + u * r + Y * y
                for r, y in (
                    (0.135, 0.0),
                    (0.175, 0.303),
                    (0.152, 0.307),
                    (0.116, 0.016),
                )
            ]

        a, b = flanc(j * tau / 12), flanc((j + 1) * tau / 12)
        for k, col in enumerate(
            (("844c32", "a46c3d", "935332")[j % 3], "bd925e", "643821")
        ):
            o.face([a[k], a[k + 1], b[k + 1], b[k]], col, BOIS)
    o.fut(q, q + Y * 0.024, 0.134, 0.138, "5f3928", BOIS, n=12)
    for y in (0.042, 0.251):
        r = 0.143 + 0.132 * y
        o.fut(
            q + Y * y, q + Y * (y + 0.032), r, r + 0.004, "676056", FER, n=12, cap=False
        )
    for s in (-1, 1):
        a = q + Y * 0.262 + Z * (0.166 * s)
        o.fut(a, a + Z * (0.028 * s), 0.029, 0.025, "c4935b", LAITON, n=8)
    o.courbe(
        [
            q + Y * (0.26 + 0.26 * sin(i * tau / 24)) + Z * (0.185 * cos(i * tau / 24))
            for i in range(13)
        ],
        0.012,
        "484846",
        FER,
        n=6,
    )


def _treuil(g, o, p):
    from maillage import BOIS, CUIVRE, FER, LAITON, X, Y, Z

    q = p + Y * 1.78
    for s in (-1, 1):
        a = p + Z * (0.744 * s)
        o.taille_douce(a + Y * 1.403, (0.212, 1.25, 0.182), "7c4932", BOIS)
        g.appuis.bloc(a + Y * 1.403, (0.212, 1.25, 0.182), "ffffff")
        for y in (0.855, 1.633, 1.93):
            o.bloc(a + Y * y, (0.225, 0.087, 0.194), "534443", FER)
            for d in (-1, 1):
                b = a + Y * y + X * (0.108 * d)
                o.fut(b, b + X * (0.018 * d), 0.018, 0.013, "cea059", LAITON, n=6)
        o.fut(
            a + Y * 2.016,
            a + Y * 2.135,
            0.167,
            0.044,
            "a8653a",
            CUIVRE,
            n=4,
            angle=tau / 8,
        )
        o.fut(a + Y * 2.115, a + Y * 2.167, 0.048, 0.03, "daac60", LAITON, n=8)
        for d in (-1, 1):
            b = a + X * (0.32 * d) - Z * (0.061 * s) + Y * 0.8
            o.poutre(b, a + Y * 1.215, 0.074, "a26541", BOIS)
            o.bloc(b + Y * 0.023, (0.13, 0.052, 0.109), "594848", FER)
        b = q + Z * (0.83 * s)
        o.fut(b, b + Z * (0.054 * s), 0.123, 0.091, "c08a54", LAITON, n=10)
        o.fut(
            q + Z * (0.38 * s), q + Z * (0.44 * s), 0.209, 0.208, "744735", BOIS, n=16
        )
        o.fut(
            q + Z * (0.405 * s),
            q + Z * (0.42 * s),
            0.214,
            0.214,
            "554849",
            FER,
            n=16,
            cap=False,
        )

    o.fut(q - Z * 0.914, q + Z * 0.988, 0.062, 0.062, "453d42", FER, n=12)
    o.fut(q - Z * 0.392, q + Z * 0.392, 0.136, 0.136, "ae6941", BOIS, n=16)
    g.appuis.fut(q - Z * 0.838, q + Z * 0.838, 0.072, 0.072, "ffffff", n=8)
    g.appuis.fut(q - Z * 0.44, q + Z * 0.44, 0.164, 0.164, "ffffff", n=10)
    # La manivelle est dans le prolongement de l'axe du puits, à l'écart de la piste.
    a = q + Z * 0.95
    b = a - X * 0.213 - Y * 0.298
    o.poutre(a, b, 0.067, "634b41", FER)
    o.fut(b - Z * 0.035, b + Z * 0.279, 0.038, 0.038, "bb8649", LAITON, n=10)
    o.fut(b + Z * 0.046, b + Z * 0.261, 0.057, 0.063, "865337", BOIS, n=10)
    g.appuis.fut(a, b, 0.041, 0.041, "ffffff", n=5)
    g.appuis.fut(b, b + Z * 0.279, 0.061, 0.061, "ffffff", n=6)
    # Six tours de corde, tangents à la descente jusqu'à l'anse.
    corde = [
        q + Z * (0.122 + 0.036 * t / tau) + (X * cos(t) - Y * sin(t)) * 0.152
        for t in (tau * i / 14 for i in range(-84, 1))
    ]
    a = p + X * 0.152 + Z * 0.122 + Y * 0.297
    corde.extend([a + Y * 0.57, a + Y * 0.515])
    o.courbe(corde, 0.016, "c4a26c", BOIS, n=5)
    o.fut(a + Y * 0.535, a + Y * 0.597, 0.028, 0.022, "946838", BOIS, n=7)
    _seau(o, a)
    g.appuis.fut(a, a + Y * 0.311, 0.135, 0.172, "ffffff", n=10)


def installer(g):
    o = g.lot("OuvragesCiterne", "Citernes")
    p = g.sol(-2621.0, 1581.0)
    _eau(g, o, p, True)
    _bonde(g, o, p)
    _halte(g, o)
    _gres(g, o)
    o = g.lot("TreuilPuits", "Citernes")
    p = g.sol(-2737.0, 2175.0)
    _eau(g, o, p, False)
    _treuil(g, o, p)
