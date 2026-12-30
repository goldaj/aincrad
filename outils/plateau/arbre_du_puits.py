"""L'arbre du dégagement de la Cité, branches continues et feuillage en bouquets."""

from math import cos, sin, tau, sqrt
from random import Random

from mathutils import Vector as V
from maillage import GRÈS, TRONC, TERRE, LIMBE, melange
from bati_mobilier import voussoir


def jardiniere(m):
    g = Random(13944)
    n = m.echelle(19, 15, 12)
    m.fut((0.0, -0.084, 0.0), (0.0, 0.109, 0.0), 1.17, 1.128, "584f37", TERRE, 34)
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        h = 0.146 + g.uniform(-0.003, 0.003)
        profil = [
            (1.026, -0.058),
            (1.322, -0.058),
            (1.322, h - 0.021),
            (1.299, h),
            (1.042, h),
            (1.024, h - 0.017),
            (1.024, 0.052),
        ]
        voussoir(m, profil, a + 0.0044, b - 0.0046, melange("c8c4a0", g.uniform(0.826, 1.064)), GRÈS, m.lisible)
    if not m.pres:
        return
    for _ in range(37):
        a = g.random() * tau
        r = g.uniform(0.517, 0.973)
        m.boule(
            (r * cos(a), 0.109, r * sin(a)),
            (0.052, 0.026, 0.037),
            g.choice(("696143", "8a894e", "8a754f")),
            TERRE,
            5,
            3,
        )


def feuille(m, p, a, k, g, col):
    """Folioles vrillées en éventail. Le cœur commun suit la nervure jusqu'à la pointe."""
    e = V((cos(a), g.uniform(-0.52, 0.46), sin(a)))
    t = V((-sin(a), g.uniform(-0.544, 0.776), cos(a)))
    q = p + e * k
    q.y += k * 0.07
    r = p + e * (0.47 * k)
    r.y += 0.112 * k
    w = t * (k * g.uniform(0.223, 0.387))
    m.face([p, r + w, q, r - w], col, LIMBE, [(0.0, 0.5), (0.497, 1.0), (1.0, 0.5), (0.497, 0.0)])


def bouquet(m, p, r, g, col, j):
    # À hauteur d'œil, les branches restent visibles entre les feuilles.
    # Les volumes de substitution sont réservés aux deux relais lointains.
    if not m.pres:
        m.boule(p, (r * 0.69, r * 0.389, r * 0.748), melange(col, 0.482), LIMBE, 7, 5)
    if not m.lisible:
        return
    n = m.echelle(177, 24, 0)
    for i in range(n):
        a = tau * (0.618033988 * i) + j * 0.919 + g.random() * 0.15
        h = g.uniform(-0.94, 1.0)
        L = sqrt(1.0 - h * h)
        v = V((cos(a) * L, h * 0.489, sin(a) * L))
        q = p + v * r * g.uniform(0.225, 1.118)
        k = g.uniform(0.086, 0.157) * (1.0 if m.pres else 1.95)
        ombre = g.uniform(0.686, 1.179) + h * 0.19
        ton = melange(col, ombre)
        for t in (0.0, -1.17, 1.137):
            feuille(m, q, a + t + 0.32 * g.random(), k * g.uniform(0.717, 1.117), g, ton)
        if m.pres and i % 5 == 0:
            bout = q + v * 0.176
            m.fut(p, bout, 0.005, 0.002, "71643a", TRONC, 4, cap=False)
            for s in (-1, 1):
                feuille(m, bout, a + 0.813 * s, k * 0.681, g, melange(ton, 1.172))


def ramure(m):
    """Frêne de projet. Le dessin de la fourche vient de la vue du puits."""
    roches = Random(112315)
    tronc = [
        (0.0, 0.079, 0.0),
        (0.016, 0.197, 0.0),
        (-0.012, 0.415, 0.04),
        (0.0, 0.827, 0.02),
        (0.037, 1.461, -0.017),
        (-0.036, 2.351, -0.084),
        (-0.136, 3.407, -0.153),
        (0.021, 4.432, -0.093),
        (0.164, 5.51, 0.158),
        (0.331, 6.514, 0.014),
        (0.278, 7.324, 0.092),
    ]
    tailles = [0.576, 0.496, 0.384, 0.354, 0.342, 0.325, 0.282, 0.243, 0.169, 0.088, 0.034]
    m.courbe(tronc, tailles, "806c43", TRONC, n=m.echelle(24, 13, 9), lisser=True)
    # Empattements et renflements. Les racines reviennent sous la terre
    # avant le premier claveau, la marche demeure dégagée sur tout le tour.
    if m.lisible:
        for i in range(11):
            a = tau * i / 11 + roches.uniform(-0.103, 0.103)
            k = roches.uniform(0.861, 1.026)
            p = roches.uniform(0.831, 1.081)
            ligne = [
                (0.185, 1.065 * p, 0.0),
                (0.301, 0.516 * p, 0.031),
                (0.411, 0.347, 0.157),
                (0.589, 0.233, 0.16),
                (0.805, 0.137, 0.151),
                (0.991, 0.061, 0.126),
            ]
            rac = [(x * k * cos(a + t), y, x * k * sin(a + t)) for x, y, t in ligne]
            m.courbe(
                rac,
                [0.082, 0.119, 0.122, 0.083, 0.061, 0.029],
                melange("78663a", p),
                TRONC,
                n=m.echelle(11, 7, 5),
                lisser=True,
            )
        for i in range(19 if m.pres else 8):
            a = i * 2.3999
            p = []
            for j in range(8):
                t = a + 0.039 * sin(3.2 * j + i) + 0.031 * j
                x, y, z = tronc[j]
                u = tailles[j] * 0.973
                p.append((x + u * cos(t), y, z + u * sin(t)))
            m.courbe(
                p,
                [0.021, 0.031, 0.034, 0.023, 0.027, 0.039, 0.037, 0.009],
                roches.choice(("997340", "8d6734", "62502c", "7a5a32")),
                TRONC,
                n=5,
                lisser=True,
            )
    # Un rameau bas passe au-dessus du regard dirigé vers le muret.
    m.courbe(
        [(-0.058, 1.589, -0.081), (-0.389, 2.185, -0.415), (-0.721, 2.431, -0.77), (-0.931, 2.754, -0.938)],
        [0.109, 0.098, 0.058, 0.018],
        "625439",
        TRONC,
        n=m.echelle(8, 6, 5),
        lisser=True,
    )
    amas = [(V((-1.031, 2.915, -0.938)), 0.44), (V((-1.328, 3.012, -0.86)), 0.328)]
    for j in range(16):
        g = Random(2133 + j)
        a = j * 2.399 + 0.38
        y = 2.346 + min(3.92, j * 0.261)
        d = 2.186 - 0.917 * max(0.0, (y - 4.296) * 0.72) + g.uniform(-0.41, 0.349)
        # Les rameaux avancés s'étalent sous les fenêtres tout en
        # laissant la cime et les pointes des merlons se détacher.
        d *= (1.143 if cos(a) < -0.56 else 1.0) * (1.0 - 0.295 * max(0.0, sin(a)) * (j / 15))
        if j in (0, 3, 5):
            d *= 1.108
        if j in (9, 12, 14):
            d *= 0.759
        if cos(a) > 0.0:
            d = min(d, 1.978 / cos(a))
        depart = min(range(5, 10), key=lambda k: abs(tronc[k][1] - y))
        x, _, z = tronc[depart]
        origine = V((x, y, z))
        ligne = [origine]
        for k, (ray, h, t) in enumerate(
            ((0.184, 0.412, 0.12), (0.493, 0.938, -0.13), (0.719, 1.193, 0.012), (1.0, 1.462, -0.16))
        ):
            a0 = a + t
            ligne.append(origine + V((d * ray * cos(a0), h + g.uniform(-0.146, 0.117), d * ray * sin(a0))))
        m.courbe(ligne, [0.164, 0.136, 0.092, 0.064, 0.023], "674c30", TRONC, n=m.echelle(10, 6, 5), lisser=True)
        for i in range(4):
            q = ligne[-3 + i // 2]
            t = a + (-1 if i % 2 else 1) * g.uniform(0.622, 1.429)
            v = V((cos(t), g.uniform(0.062, 0.518), sin(t))) * g.uniform(0.749, 1.164)
            v.x = min(v.x, 1.838 - q.x)
            v.z = max(v.z, -1.997 - q.z)
            if m.lisible:
                m.courbe(
                    [q, q + v * 0.545 + V((0.02, 0.134, -0.076)), q + v],
                    [0.065, 0.038, 0.009],
                    "846033",
                    TRONC,
                    n=6,
                    lisser=True,
                )
            amas.append((q + v, g.uniform(0.587, 0.877)))
        amas.append((ligne[-1], g.uniform(0.721, 0.864)))
    amas.append((V((0.359, 7.491, 0.041)), 0.756))
    for j, (p, r) in enumerate(amas):
        g = Random(2377 + j * 7)
        # La végétation reste en deçà de la paroi.
        p.x = min(p.x, 1.838)
        p.z = max(p.z, -1.997)
        col = g.choice(("91ad40", "759a3f", "678c36", "a1b435", "88a544", "95b64e", "81a943"))
        bouquet(m, p, r, g, melange(col, 0.652 + 0.265 * (p.y - 3.0) / 5.0), j)
