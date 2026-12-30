"""Plantations en pot pour les logis. Le format, le port et les pousses varient avec l'essence."""

from math import sin, cos, tau, pi
from maillage import BOIS, ÉMAIL, TERRE, LAITON, LIMBE, FRUIT, PETALE, V, melange
from arbre_du_puits import feuille
from mobilier_interieur import OR, BRONZE
from profils import tour, cercle


def terre(m, h, r, ton):
    tour(
        m,
        (0, 0, 0),
        [
            (a * h, b * r)
            for a, b in (
                (0, 0.601),
                (0.067, 0.711),
                (0.121, 0.657),
                (0.353, 0.872),
                (0.513, 0.946),
                (0.706, 0.981),
                (0.783, 0.957),
                (0.809, 1.067),
                (0.935, 1.065),
                (0.954, 0.962),
                (1.0, 1.026),
                (1.016, 0.9),
                (0.937, 0.859),
            )
        ],
        ton,
        ÉMAIL,
        17,
        boucher=True,
    )
    for k, j in ((0.108, 0.686), (0.739, 0.979), (0.823, 1.083), (0.914, 1.081)):
        cercle(m, (0, k * h, 0), j * r, 0.012, OR if k > 0.81 else BRONZE, LAITON, 22, frontal=False)
    m.couronne(0, 0.944 * h, 0, r * 0.86, 0.011, "47281b", TERRE, 18)
    for i in range(10):
        a = i * tau / 10
        with m.repere(a=a):
            m.disque(0, 0.569 * h, 0.945 * r, 0.042, "d4bd74", LAITON, 4, 0.034)


def agrume(m, *, grenade=False):
    """Petit oranger ou grenadier taillé en boule, avec branches visibles entre les feuilles."""
    g = m.r
    h = 0.487 if not grenade else 0.569
    terre(m, h, 0.337, "2b6c71" if not grenade else "a24f36")
    base = V((0, h * 0.929, 0))
    apex = V((0.042, 1.798, 0.027))
    m.courbe(
        [base, V((-0.037, 0.724, 0.06)), V((0.017, 1.117, 0.013)), apex],
        [0.066, 0.054, 0.047, 0.016],
        "674126",
        BOIS,
        9,
    )
    palette = (
        ("2f6033", "48713a", "728d42", "abac56") if not grenade else ("375639", "567531", "789d4c", "ccc669")
    )
    for j in range(17):
        t = (j + 0.37) / 17.0
        a = j * 2.39
        v = V((cos(a), 0, sin(a)))
        p = base.lerp(apex, 0.31 + 0.472 * t)
        r = (0.443 - 0.239 * t) * g.uniform(0.66, 1.124)
        q = v * r + V((0.0, 1.264 + t * 0.712, 0.0))
        centre = p.lerp(q, 0.478) - V((0, 0.091, 0.0))
        m.courbe([p, centre, q], [0.032, 0.024, 0.009], "71512d", BOIS, 6)
        for k in range(21):
            b = k * 2.404 + 0.981 * j
            s = g.uniform(0.026, 0.193)
            bout = q + V((s * cos(b), g.uniform(-0.135, 0.112), s * sin(b)))
            if k % 4 == 0:
                m.fut(q, bout, 0.01, 0.004, "596331", BOIS, 4)
            col = palette[min(3, max(0, int(1.191 + t * 1.381 + g.uniform(-1.612, 1.085))))]
            feuille(m, bout, b, g.uniform(0.116, 0.213), g, col)
        if j % 3 != 0:
            with m.repere(*q):
                m.fut((0, 0, 0), (0.074, -0.146, 0.018), 0.012, 0.007, "626f31", LIMBE, 6)
                m.boule(
                    (0.074, -0.181, 0.018),
                    (0.064, 0.071, 0.061),
                    "e67f32" if not grenade else "bd4437",
                    FRUIT,
                    9,
                    5,
                )
                m.boule((0.074, -0.117, 0.018), (0.022, 0.014, 0.023), "668238", LIMBE, 5, 3)


def feuillage(m, *, h=0.364, r=0.267, vif=False):
    """Rubans de feuilles recourbées, nervure claire et petites hampes de fleurs."""
    terre(m, h, r, "8f634e" if not vif else "446671")
    for j in range(26):
        t = j / 26.0
        a = j * 2.402
        b = V((cos(a), 0, sin(a)))
        u = V((-sin(a), 0, cos(a)))
        p = b * (r * 0.536 * (1.0 - t)) + V((0, h * 0.926, 0))
        largeur = m.r.uniform(0.053, 0.108)
        longueur = m.r.uniform(0.497, 0.814)
        teinte = m.r.choice(("2c6741", "558541", "699d47", "97b45d"))
        avant = None
        for k in range(7):
            f = k / 6
            q = p + longueur * (
                (0.78 - t * 0.737) * f * b + V((0, (1.371 + t * 0.336) * f - f * f * (1.558 - t), 0))
            )
            w = largeur * (0.119 + sin(f * pi) ** 0.679)
            a1 = q - w * u + V((0, 0.026 * w / 0.09, 0))
            b1 = q + w * u + V((0, 0.026 * w / 0.09, 0))
            if avant is not None:
                for l in (0, 1):
                    m.face(
                        [avant[l], avant[2], q, (a1, b1)[l]],
                        teinte,
                        LIMBE,
                        tons=(
                            teinte,
                            melange(teinte, 1.353),
                            melange(teinte, 1.279),
                            melange(teinte, 0.856 + 0.217 * f),
                        ),
                    )
            avant = a1, b1, q
    if vif:
        for i in range(6):
            a = i * 2.401
            p = V((0, h * 0.931, 0))
            q = V((0.294 * cos(a), h + 0.563 + m.r.uniform(0.124, 0.437), 0.294 * sin(a)))
            m.fut(p, q, 0.009, 0.006, "4b853f", LIMBE, 5)
            for k in range(4):
                t = a + k * 1.573
                p = q + V((0.046 * cos(t), -0.056 * k, 0.046 * sin(t)))
                m.boule(p, (0.047, 0.062, 0.047), "f3c475" if i % 2 else "c65748", PETALE, 6, 3)


def pot(d, x, z, *, y=0.0, choix=0, angle=0.0):
    grand = choix < 2
    if grand:
        d.serie(("Oranger", "Grenadier")[choix], (x, y, z), angle, agrume, grenade=bool(choix))
    else:
        d.serie(("Feuilles", "Hampes")[choix - 2], (x, y, z), angle, feuillage, vif=choix == 3)
    d.pilier(x, z, 0.354 if grand else 0.28, 1.684 if grand else 0.564, y=y, n=10)
