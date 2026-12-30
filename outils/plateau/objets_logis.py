"""Objets usuels de la cour, des réserves et des appartements. Unités en mètres."""

from math import sin, cos, tau, pi, sqrt
from maillage import CHAUX, BOIS, GRÈS, FER, LAITON, ÉMAIL, CUIVRE, ÉTOFFE, FRUIT, LIMBE, CHAUME, FEU, melange, V
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, FER_NOIR, BOIS_NOIR, lame, rang, vase
from charpente_logis import CHARPENTE, CENDRE, CIDRE, PIERRE, PIN, CHAUX_CHAUDE
from interieurs_001_blender import losange, flamme, cadre
from profils import tour, cercle

TOILES = ("ead8ae", "c88d51", "d9bc79", "dacaa3")
POMMES = ("a63722", "cb5c29", "952c21", "c24521", "e39935")
POTERIE = ("567876", "985037", "386175", "9f744b", "b7bda0")


def planche(m, dim, ep=0.027, ton=CHENE):
    m.taille_douce((0, -ep * 0.5, 0), (dim[0], ep, dim[1]), ton, BOIS, k=0, coupe=ep * 0.24)


def futaille(m, h=1.062, r=0.367, *, cercles=FER_NOIR, bois=CHENE, ferme=True, n=16):
    profil = [
        (0, 0.841),
        (0.112, 0.874),
        (0.227, 0.936),
        (0.407, 0.999),
        (0.572, 1.0),
        (0.796, 0.928),
        (0.938, 0.871),
        (1.0, 0.853),
    ]

    def pt(i, j, retrait=0.0):
        a = tau * i / n
        y, e = profil[j]
        return (r * (e - retrait) * sin(a), y * h, r * (e - retrait) * cos(a))

    for k in range(n):
        ton = melange(bois, 0.817 + 0.312 * (0.5 + 0.5 * cos(k * 8.342)))
        for j in range(len(profil) - 1):
            m.face([pt(k, j), pt(k + 0.977, j), pt(k + 0.977, j + 1), pt(k, j + 1)], ton, BOIS)
            m.face([pt(k + 0.966, j), pt(k + 1, j), pt(k + 1, j + 1), pt(k + 0.966, j + 1)], BOIS_NOIR, BOIS)
        m.face([pt(k, -1), pt(k + 1, -1), pt(k + 1, -1, 0.081), pt(k, -1, 0.081)], CIDRE, BOIS)
    if not ferme:
        tour(m, (0, 0, 0), [(h, 0.771 * r), (0.43 * h, 0.799 * r), (0.048 * h, 0.739 * r)], BOIS_NOIR, BOIS, n)
    for y, k in [(0.063, 0.873), (0.241, 0.954), (0.759, 0.956), (0.938, 0.89)]:
        tour(
            m,
            (0, 0, 0),
            [
                ((y - 0.039) * h, (k - 0.021) * r),
                ((y - 0.036) * h, (k + 0.023) * r),
                ((y + 0.037) * h, (k + 0.023) * r),
                ((y + 0.041) * h, (k - 0.027) * r),
            ],
            cercles,
            FER,
            n,
        )
        for t in (0, pi):
            m.disque(0.0, y * h, r * (k + 0.033) * cos(t), 0.013, BRONZE, LAITON, 7, 0.013)
    if ferme:
        for i in range(-4, 5):
            x = 0.174 * i
            l = 2 * r * sqrt(max(0.0, 0.617 - x * x))
            m.bloc(
                (r * x, h - 0.026, 0), (0.171 * r, 0.034, l), melange(bois, 0.85 + 0.14 * sin(i * 1.638)), BOIS
            )
        m.fut(
            (r * 0.323, h - 0.043, r * 0.296),
            (r * 0.323, h + 0.002, r * 0.296),
            r * 0.125,
            r * 0.136,
            NOYER,
            BOIS,
            10,
        )
    else:
        m.fut((0, 0.042, 0), (0, 0.065, 0), 0.744 * r, 0.748 * r, NOYER, BOIS, n)


def panier(m, h=0.316, r=0.324, *, anse=True, charge="pommes", teinte="ad7744", n=18):
    """Osier tressé, avec les montants réellement pris entre les deux brins."""
    tour(
        m,
        (0, 0, 0),
        [(0.004, r * 0.762), (h * 0.961, r * 0.993), (h, r * 0.951), (h * 0.076, 0.698 * r)],
        melange(teinte, 0.428),
        BOIS,
        n,
    )
    for j in range(n):
        a = j * tau / n
        rang(
            m,
            (r * 0.738 * sin(a), 0.019, r * 0.738 * cos(a)),
            (r * sin(a), h, r * cos(a)),
            r * 0.031,
            CIDRE,
            BOIS,
            5,
        )
    for i in range(9):
        t = i / 8
        pts = []
        for j in range(n * 2 + 1):
            a = pi * j / n
            u = r * (0.771 + t * 0.231 + 0.026 * sin(a * n * 0.5 + i * pi))
            pts.append((u * sin(a), h * (t * 0.94 + 0.031), u * cos(a)))
        m.courbe(
            pts,
            h * (0.041 if i in (0, 8) else 0.053),
            melange(teinte, 0.824 + 0.197 * sin(4 * i)),
            BOIS,
            5,
            cap=False,
            lisser=True,
        )
    if anse:
        pts = [(r * cos(t * pi / 20), h + r * 1.181 * sin(t * pi / 20), 0) for t in range(21)]
        m.courbe(pts, 0.043 * r, teinte, BOIS, 7)
        for s in (-1, 1):
            for i in range(4):
                m.bloc((s * r, h + 0.018 * i - 0.01, 0), (0.119 * r, 0.012, 0.133 * r), NOYER, BOIS)
    if charge == "pommes":
        m.fut((0, 0.684 * h, 0), (0, 0.775 * h, 0), r * 0.888, r * 0.917, "654226", BOIS, n)
        for i in range(16):
            t = i * 2.4
            x = r * 0.807 * sqrt((i + 0.015) / 16) * sin(t)
            z = r * 0.813 * sqrt((i + 0.015) / 16) * cos(t)
            y = h * (1.281 - 0.099 * sqrt(i) + 0.074 * sin(i * 1.8))
            q = r * (0.201 + 0.025 * cos(i * 7.933))
            m.boule((x, y, z), (q, q * 0.93, q), POMMES[i % len(POMMES)], FRUIT, 8, 5)
            rang(m, (x, y + 0.074 * q, z), (x + 0.012, y + q * 1.302, z + 0.006), 0.003, BOIS_NOIR, BOIS, 5)
            if i % 2 == 0:
                m.face(
                    [
                        (x, y + q, z),
                        (x + q * 0.711, y + q * 1.494, z - 0.022),
                        (x + q * 1.404, y + q * 1.133, z),
                        (x + q * 0.678, y + q * 1.193, z + 0.021),
                    ],
                    "657734",
                    LIMBE,
                )
    elif charge == "linge":
        for i in range(4):
            m.boule(
                (r * 0.397 * sin(i * 2.09), 0.98 * h + 0.041 * i, r * 0.419 * cos(i * 2.089)),
                (r * 0.433, 0.483 * h, r * 0.514),
                TOILES[i],
                ÉTOFFE,
                9,
                5,
            )


def sac(m, h=0.827, r=0.284, ton="d9b677", ouvert=False):
    """Chanvre froncé avec deux coutures, grains apparents dans les sacs ouverts."""
    profil = [
        (0.002, 0.779),
        (0.08, 0.931),
        (0.197, 1.0),
        (0.497, 0.972),
        (0.758, 0.837),
        (0.824, 0.667 if ouvert else 0.428),
        (0.886, 0.699 if ouvert else 0.218),
        (0.988, 0.743 if ouvert else 0.427),
    ]

    def pt(t, i):
        y, d = profil[i]
        a = tau * t / 22
        pli = (
            1.0
            + 0.059 * sin(6 * a + 2.704 * y)
            + 0.034 * sin(3 * a + 1.339 * y)
            + 0.108 * (y**5) * sin(11 * a + 0.38)
        )
        return (
            r * (sin(a) * d * pli - 0.163 * y * y),
            h * (y + 0.027 * sin(a * 7.0 + 0.56) * y),
            r * (cos(a) * d * pli + 0.127 * sin(y * 5.61)),
        )

    for i in range(22):
        for j in range(len(profil) - 1):
            m.face(
                [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)],
                melange(ton, 0.904 + 0.143 * sin(i * 2.1)),
                ÉTOFFE,
            )
        for j in (2, 3):
            p = V(pt(i, j))
            q = V(pt(i + 1, j))
            u = V(pt(i, j + 1))
            v = V(pt(i + 1, j + 1))

            def milieu(a, b, t):
                x = a.lerp(b, t)
                return (x.x * 1.025, x.y, x.z * 1.025)

            m.face(
                [milieu(p, u, 0.712), milieu(q, v, 0.712), milieu(q, v, 0.806), milieu(p, u, 0.806)],
                "945532",
                ÉTOFFE,
            )
    for s in [0, 11]:
        m.courbe([pt(s, i) for i in range(8)], 0.009, "977352", ÉTOFFE, 4)
    if ouvert:
        m.boule((-0.162 * r, 0.923 * h, -0.124 * r), (0.711 * r, 0.072 * h, 0.724 * r), "b89257", CHAUME, 16, 6)
        for i in range(62):
            a = tau * i * 0.381966
            u = r * 0.604 * sqrt(i / 62)
            m.boule(
                (u * sin(a) - r * 0.162, h * (1.0 - 0.049 * i / 62), u * cos(a) - 0.124 * r),
                (0.017, 0.011, 0.014),
                ("debb7a", "c49555", "b5833e")[i % 3],
                CHAUME,
                5,
                3,
            )
    else:
        for i in range(3):
            cercle(
                m,
                (-0.112 * r, 0.885 * h + 0.008 * i, -0.107 * r),
                0.256 * r,
                0.011,
                NOYER,
                BOIS,
                12,
                frontal=False,
            )
        m.face([pt(i, 7) for i in range(22)], "816445", ÉTOFFE)


def caissette(m, l=1.223, h=0.613, p=0.758, *, teinte=CHENE, croisillon=True, ferme=True):
    for s in (-1, 1):
        for k in (-1, 1):
            m.bloc(
                (s * (l * 0.5 - 0.099), h * 0.482, k * (p * 0.5 - 0.096)), (0.086, 0.924 * h, 0.086), NOYER, BOIS
            )
        for i in range(4):
            y = (i + 0.5) * h * 0.25
            m.bloc(
                (0, y, s * (p * 0.5 - 0.028)),
                (l, 0.231 * h, 0.054),
                melange(teinte, 0.918 + 0.149 * cos(i * 1.98)),
                BOIS,
            )
            m.bloc(
                (s * (l * 0.5 - 0.029), y, 0),
                (0.054, h * 0.231, p - 0.124),
                melange(teinte, 0.896 + 0.158 * sin(i * 3.1)),
                BOIS,
            )
        for k in (-1, 1):
            u = l * 0.425 * k
            m.bloc((u, h * 0.5, s * (p * 0.5 + 0.022)), (0.101, h, 0.043), NOYER, BOIS)
            for i in (0.086, h - 0.086):
                m.disque(u, i, (p * 0.5 + 0.051) * s, 0.017, FER_NOIR, FER, 7, 0.016)
        if croisillon:
            m.poutre(
                (-0.405 * l, 0.056, s * (p * 0.5 + 0.018)),
                (0.405 * l, h - 0.056, s * (p * 0.5 + 0.018)),
                0.091,
                CIDRE,
                BOIS,
                0.039,
            )
    m.bloc((0, 0.029, 0), (l - 0.064, 0.056, p - 0.061), NOYER, BOIS)
    if ferme:
        for j in range(5):
            m.bloc(
                (0, h - 0.031, (j - 2) * (p - 0.119) / 5),
                (l - 0.109, 0.046, (p - 0.119) / 5 - 0.006),
                teinte,
                BOIS,
            )


def foin(m, longueur, profondeur, haut, *, graines=186):
    """Botte de foin serrée, garnie de vrilles et de brins plus pâles."""
    w = longueur * 0.5
    k = profondeur * 0.5
    m.taille_douce(
        (0, haut * 0.483, 0), (longueur, haut * 0.969, profondeur), "b49342", CHAUME, k=0, coupe=0.088
    )
    for i in range(graines):
        x1 = m.r.uniform(-w, w * 0.481)
        x2 = x1 + m.r.uniform(0.211, 0.536) * longueur
        x2 = min(x2, w + 0.067)
        c = m.r.choice(("dfba55", "eed588", "b8892b", "95662b", "d6b668"))
        if i % 4 == 0:
            z = m.r.uniform(-0.951 * k, 0.951 * k)
            y = haut * m.r.uniform(0.966, 1.016)
        else:
            y = m.r.uniform(0.078, haut - 0.074)
            z = m.r.uniform(0.957, 1.046) * k * (-1 if i % 2 else 1)
        p0 = (x1, y, z)
        p1 = (x2, y + m.r.uniform(-0.059, 0.061), z + m.r.uniform(-0.029, 0.026))
        m.poutre(p0, p1, 0.013, c, CHAUME, 0.011)
    # Les coupes, beaucoup plus visibles depuis l'allée, présentent les extrémités des tiges.
    for s in (-1, 1):
        for i in range(graines // 2):
            h = m.r.uniform(0.066, haut - 0.093)
            z = m.r.uniform(-k * 0.917, k * 0.918)
            x = s * (w - 0.027)
            t = m.r.uniform(0.032, 0.122)
            ton = m.r.choice(("efcd7b", "bf963f", "986336", "d1a353", "dbb258"))
            m.face([(x, h, z), (x, h + 0.019, z + 0.018), (x + s * t, h - 0.041, z + 0.024)], ton, CHAUME)
            if i % 4 == 0:
                m.poutre((x, h, z), (x + s * t, h + 0.015, z - 0.021), 0.012, ton, CHAUME)
        for j in range(19):
            u = m.r.uniform(-w, w)
            z = s * m.r.uniform(0.213, 0.982) * k
            h = m.r.uniform(0.002, 0.021)
            m.face(
                [(u, h, z), (u + 0.133, h, z + 0.022), (u + 0.216, h + 0.005, z + s * 0.181)], "dfba55", CHAUME
            )
        u = s * w * 0.492
        for k1 in (-1, 1):
            m.bloc((u, haut * 0.491, k1 * k), (0.037, haut, 0.059), "976032", BOIS)
        m.bloc((u, haut * 0.978, 0), (0.039, 0.039, profondeur + 0.066), "785133", BOIS)


def foyer(m, w=2.666, h=3.241, *, ferme=False, vif=True):
    """Cheminée au mur arrière, bâti en pierre, crémaillère et manteau de bois sculpté."""
    r = w * 0.5
    m.bloc((0, 0.109, 0.526), (w + 0.362, 0.218, 1.306), CENDRE, GRÈS)
    m.bloc((0, 0.192, 0.511), (w + 0.285, 0.084, 1.247), PIERRE, GRÈS)
    m.bloc((0, 1.013, 0.111), (w, 1.791, 0.246), "40332b", GRÈS)
    for s in (-1, 1):
        for i in range(7):
            m.taille_douce(
                (s * (r - 0.188), 0.333 + i * 0.216, 0.536),
                (0.393, 0.213, 1.038),
                melange(PIERRE, 0.636 + 0.196 * sin(i * 5.79 + s)),
                GRÈS,
                k=2,
                coupe=0.012,
            )
        for k in (0.0, 0.179):
            m.bloc((s * (r - 0.193), 0.301 + k, 0.54), (0.478, 0.109, 1.117), PIERRE, GRÈS)
        m.bloc((s * (r - 0.168), 1.724, 0.543), (0.514, 0.125, 1.189), PIERRE, GRÈS)
        with m.repere(s * (r - 0.169), 0.412, 1.038):
            m.taille_douce((0, 0.619, 0.0), (0.115, 1.229, 0.092), CENDRE, GRÈS)
            losange(m, 0, 0.967, 0.079, 0.114, 0.213, BRONZE, LAITON, 0.061)
    m.bloc((0, 1.862, 0.536), (w + 0.149, 0.236, 1.087), CENDRE, GRÈS)
    m.bloc((0, h * 0.5 + 0.937, 0.427), (w, h - 1.876, 0.955), CHAUX_CHAUDE, CHAUX)
    for i, ton in enumerate([NOYER, CIDRE, CHENE, CHARPENTE]):
        m.taille_douce(
            (0, 1.93 + i * 0.064, 0.569), (w + 0.24 + i * 0.095, 0.079, 1.261 + i * 0.039), ton, BOIS, k=0
        )
    for i in range(-2, 3):
        losange(m, i * w * 0.187, 1.997, 1.274, 0.067, 0.088, BRONZE, LAITON)
    if ferme:
        for i in range(4):
            with m.repere(x=(i - 1.5) * 0.371, y=2.166, z=1.062):
                vase(m, 0, 0, 0, 0.244 + 0.069 * (i % 3), POTERIE[i], anse=i % 2 == 0)
    for i in range(6):
        x = (i - 2.5) * 0.151
        m.fut((x - 0.156, 0.325, 0.431), (x + 0.142, 0.33, 0.939), 0.081, 0.067, BOIS_NOIR, BOIS, 9)
        m.boule(
            (x, 0.39, 0.697), (0.115, 0.062, 0.16), "d04f17" if vif else "594236", FEU if vif else BOIS, 7, 4
        )
        if vif:
            flamme(
                m,
                (x, 0.39, 0.753 + 0.114 * sin(i * 3.873)),
                0.342 + 0.124 * sin(i * 4.696),
                "e24d18",
                "ff982a",
                "ffe488",
                5,
            )
    rang(m, (-r + 0.231, 1.514, 0.653), (r - 0.21, 1.514, 0.653), 0.026, FER_NOIR, FER, 10)
    for j in range(6):
        cercle(m, (0, 1.49 - j * 0.075, 0.646), 0.044, 0.009, FER_NOIR, FER, 9, frontal=j % 2 == 0)
    with m.repere(0, 0.622, 0.657):
        tour(
            m,
            (0, 0, 0),
            [
                (0, 0.11),
                (0.044, 0.211),
                (0.183, 0.279),
                (0.314, 0.247),
                (0.325, 0.268),
                (0.366, 0.258),
                (0.363, 0.219),
            ],
            "664033",
            CUIVRE,
            24,
            boucher=True,
        )
        for s in (-1, 1):
            rang(m, (s * 0.266, 0.271, 0.0), (0, 0.569, 0.0), 0.013, FER_NOIR, FER, 8)
            m.boule((s * 0.25, 0.275, 0.0), (0.039, 0.041, 0.039), BRONZE, LAITON, 7, 4)
        cercle(m, (0, 0.315, 0), 0.267, 0.012, OR, LAITON, 24, frontal=False)
    for s in (-1, 1):
        rang(m, (s * 0.738, 0.351, 0.987), (s * 0.738, 0.736, 0.987), 0.033, FER_NOIR, FER)
        m.boule((s * 0.738, 0.743, 0.987), (0.061, 0.061, 0.061), OR, LAITON)
    for i in range(3):
        rang(m, (-0.75, 0.298 + 0.084 * i, 0.989), (0.75, 0.298 + 0.084 * i, 0.989), 0.018, FER_NOIR, FER, 7)


def vaisselier(m, w=2.43, h=2.746):
    """Tiroirs et faïence. Le fond est indépendant des plateaux et des cruches."""
    m.bloc((0, h * 0.5, -0.211), (w - 0.035, h - 0.039, 0.074), BOIS_NOIR, BOIS)
    m.bloc((0, 0.473, 0), (w - 0.019, 0.928, 0.504), CHARPENTE, BOIS)
    for s in (-1, 1):
        m.taille_douce((s * (w * 0.5 - 0.062), h * 0.5, 0.014), (0.136, h, 0.557), NOYER, BOIS)
        for t in (0, h):
            lame(m, (0, t + 0.061, 0.011), (w + 0.091, 0.132, 0.634), CHENE)
    for i in range(3):
        x = w * (i - 1) * 0.309
        m.bloc((x, 0.437, 0.268), (w * 0.297, 0.652, 0.095), CHENE, BOIS)
        cadre(m, x, 0.435, 0.317, w * 0.287, 0.627, 0.041, NOYER)
        m.disque(x, 0.646, 0.365, 0.039, BRONZE, LAITON, 10, 0.055)
        cercle(m, (x, 0.598, 0.391), 0.052, 0.008, OR, LAITON, 11)
    for j in range(3):
        y = 0.909 + (h - 0.929) / 3 * j
        lame(m, (0, y - 0.037, 0.055), (w, 0.088, 0.647), CIDRE)
        for i in range(5):
            x = w * 0.168 * (i - 2)
            v = POTERIE[(i + 2 * j) % 5]
            if j == 1 or i == 4 and j == 2:
                m.disque(x, y + 0.164, -0.083, 0.165, v, ÉMAIL, 16, 0.061)
                m.disque(x, y + 0.164, -0.039, 0.137, "dbc998", ÉMAIL, 16, 0.031)
                cercle(m, (x, y + 0.164, -0.02), 0.111, 0.007, v, ÉMAIL, 20)
                m.disque(x, y + 0.164, -0.016, 0.031, "6e4536", ÉMAIL, 8, 0.014)
                for k in range(3):
                    tour(
                        m,
                        (x, y + 0.027 * k, 0.185),
                        [(0, 0.061), (0.047, 0.132), (0.051, 0.114), (0.029, 0.073)],
                        v,
                        ÉMAIL,
                        12,
                    )
            else:
                vase(m, x, y + 0.007, 0.061, 0.251 + 0.059 * ((i + j) % 3), v, anse=(i + j) % 2 == 1, n=10)


def sieges(m, w, d, ton=PIN, h=0.422):
    m.taille_douce((0, h * 0.5, 0), (w, h, d), NOYER, BOIS, coupe=0.046)
    for i in range(3):
        x = w * (i - 1) / 3
        m.boule(
            (x, h + 0.01, 0.034),
            (0.182 * w, 0.134, 0.487 * d),
            melange(ton, 1.0 + 0.139 * cos(i)),
            ÉTOFFE,
            14,
            6,
        )
        m.boule((x, h + 0.288, -d * 0.394), (0.186 * w, 0.408, 0.171), ton, ÉTOFFE, 13, 7)
        for j in (-1, 1):
            m.boule(
                (x + 0.116 * w * j, h + 0.374, -d * 0.394 + 0.117), (0.038, 0.039, 0.037), BRONZE, LAITON, 7, 4
            )
    for s in (-1, 1):
        m.taille_douce(
            (s * (w * 0.5 - 0.034), h * 0.932, 0), (0.117, h * 1.711, d + 0.084), CHENE, BOIS, coupe=0.043
        )
        m.fut(
            (s * (w * 0.5 - 0.031), h * 1.739, -d * 0.51),
            (s * (w * 0.5 - 0.031), h * 1.739, d * 0.546),
            0.081,
            0.097,
            CIDRE,
            BOIS,
            10,
        )
        m.disque(s * (w * 0.5 - 0.028), h * 1.739, d * 0.563, 0.062, OR, LAITON, 9, 0.044)
        m.boule(
            (s * (w * 0.39), h + 0.274, 0.017),
            (0.182, 0.227, d * 0.331),
            ("aa6840" if s < 0 else "ba8b5a"),
            ÉTOFFE,
            12,
            6,
        )


def glace(m, w=1.248, h=1.042):
    cadre(m, 0, 0, 0, w, h, 0.121, NOYER, profondeur=0.132)
    cadre(m, 0, 0, 0.076, w - 0.102, h - 0.109, 0.033, OR, LAITON)
    for i in range(9):
        m.bloc(
            (0, (i - 4) * (h - 0.184) / 9, 0.012),
            (w - 0.182, (h - 0.174) / 9, 0.044),
            melange("738d8f", 0.751 + 0.342 * i / 9),
            ÉMAIL,
        )
    for s in (-1, 1):
        for t in (-1, 1):
            m.boule(
                (s * (w * 0.5 - 0.052), t * (h * 0.5 - 0.054), 0.091),
                (0.048, 0.048, 0.052),
                BRONZE,
                LAITON,
                9,
                4,
            )


def linge(m, w=0.626, d=0.423, n=4):
    for i in range(n):
        with m.repere(0.021 * sin(i * 2.347), 0.057 * i, 0.017 * cos(i), 0.027 * sin(i)):
            teinte = ["e3d8b8", "f1e2c2", "c8d1b3", "e2d3ac"][i % 4]
            m.taille_douce((0, 0.033, 0), (w, 0.061, d), teinte, ÉTOFFE, k=0, coupe=0.022)
            for s in (1, -1):
                m.fut(
                    (-w * 0.493, 0.031, s * (d * 0.5 - 0.014)),
                    (w * 0.493, 0.031, s * (d * 0.5 - 0.014)),
                    0.031,
                    0.031,
                    teinte,
                    ÉTOFFE,
                    9,
                )
                m.bloc((w * 0.396 * s, 0.045, 0), (0.022, 0.044, d + 0.015), "8b6945", ÉTOFFE)
