"""Horizon commun aux fenêtres d'un hameau, sans carte postale collée aux vitres."""

from math import cos, sin, tau
from maillage import MOUSSE, LIMBE, TRONC, GRÈS, BOIS
from mobilier_interieur import NOYER


def relief(m, rayon=58.0, pente=0.0):
    """Le terrain distant et les bouquets sont dans un seul repère commun aux maisons."""
    g = m.r
    branches = 112

    def sommet(r, a):
        # Contreforts derrière les pâtures, collines et crêtes bleues.
        f = (
            1.0
            + 0.336 * cos(3 * a + 0.031 * r)
            + 0.294 * sin(7.0 * a - 0.059 * r)
            + 0.116 * cos(15 * a - 0.048 * r)
        )
        h = max(0.0, r - rayon)
        bourrelet = sin(h * 0.064 + 0.087) * min(h * 0.13, 3.8) * (0.73 + 0.256 * sin(8.0 * a))
        return (
            f * h * (0.112 + 0.0011 * h)
            + bourrelet
            + pente * h
            + 0.77 * sin(19 * a + 0.136 * r) * min(1.0, 0.04 * h)
            - 0.097
        )

    dernier = []
    for i, dr in enumerate((-0.1, 0.05, 8, 15, 23, 29, 37, 44, 55, 66, 79, 98, 111, 131, 152, 188)):
        r = rayon + dr
        anneau = [(r * sin(a), sommet(r, a), r * cos(a)) for a in (tau * j / branches for j in range(branches))]
        if dernier:
            ton = (
                "91ac47",
                "82a540",
                "7e9547",
                "729548",
                "6b914c",
                "679346",
                "5c8950",
                "578656",
                "598b54",
                "67945b",
                "5e8262",
                "547954",
                "4b7653",
                "4d7353",
                "4c675d",
            )[i - 1]
            for j in range(branches):
                m.face((dernier[j - 1], anneau[j - 1], anneau[j], dernier[j]), ton, MOUSSE)
        dernier = anneau
    # Massifs discontinus et silhouettes de conifères sur les crêtes.
    for i in range(83):
        a = g.random() * tau
        r = g.uniform(rayon + 16.0, rayon + 76.0)
        c = g.choice(("496136", "365937", "375739", "2c5738", "365c43", "4b6332"))
        for j in range(g.randrange(11, 28)):
            alpha = a + g.uniform(-0.135, 0.135)
            q = r + g.uniform(-5.0, 5.0)
            x, z = q * sin(alpha), q * cos(alpha)
            h = g.uniform(3.13, 11.413)
            y = sommet(q, alpha) - 2.36
            l = h * g.uniform(0.107, 0.289)
            m.fut((x, y, z), (x, y + h, z), l, 0.036, c, LIMBE, 5, cap=False, nuance=0.17)
    for i in range(47):
        a = (i + 0.23) * 2.39996
        r = g.uniform(rayon - 5.0, rayon + 14.0)
        c = g.choice(("446b32", "395e39", "436b37", "5c8436", "65873b", "566b28"))
        for j in range(5):
            q = r + g.uniform(-4.0, 4.0)
            alpha = a + g.uniform(-0.079, 0.079)
            x, z = q * sin(alpha), q * cos(alpha)
            y = sommet(q, alpha) - 0.376
            h = g.uniform(3.234, 9.341)
            # Les pins, les peupliers et les arbres bas cassent l'alignement.
            m.fut((x, y, z), (x, y + h * 0.782, z), h * 0.026, h * 0.009, NOYER, TRONC, 5)
            if i % 7 == 0:
                for k in range(4):
                    m.fut(
                        (x, y + h * (0.218 + 0.128 * k), z),
                        (x, y + h * (0.684 + 0.103 * k), z),
                        h * (0.244 - 0.042 * k),
                        0.04,
                        c,
                        LIMBE,
                        7,
                        cap=False,
                        nuance=0.16,
                    )
            else:
                largeur = h * (0.166 if i % 5 == 1 else 0.27)
                for k in range(4):
                    u = alpha + k * 2.39
                    b = 0 if k == 0 else 0.774
                    m.boule(
                        (
                            x + largeur * b * sin(u),
                            y + (0.762 - b * 0.179 + g.random() * 0.131) * h,
                            z + largeur * b * cos(u),
                        ),
                        (largeur * 0.872, h * g.uniform(0.177, 0.363), largeur * 0.79),
                        c,
                        LIMBE,
                        6,
                        3,
                        0.196,
                    )
    # Haies basses entre le chemin et la lisière, jamais dans l'enceinte habitée.
    for j in range(86):
        a = j * 2.4
        r = g.uniform(rayon - 11.0, rayon + 7.0)
        x, z = r * sin(a), r * cos(a)
        for k in range(4):
            q = g.uniform(0.284, 1.623)
            m.boule(
                (x + g.uniform(-1.1, 1.1), q * 0.374, z + g.uniform(-0.886, 0.886)),
                (q, q * 0.844, q * 0.828),
                g.choice(("7a8e3d", "779333", "657e37", "668134", "5e7c39")),
                LIMBE,
                6,
                3,
                0.171,
            )
    m.bloc((0, -0.213, 0), (rayon * 2.51, 0.396, rayon * 2.51), "90a346", MOUSSE)


def auvent(m, w, h, avancée, s, postes):
    for x in postes:
        m.bloc((x, h * 0.5, avancée), (0.196, h, 0.216), NOYER, BOIS)
        m.bloc((x, 0.212, avancée), (0.276, 0.458, 0.304), "988873", GRÈS)
        for t in (-1, 1):
            m.poutre((x, h - 0.676, avancée), (x + 0.671 * t, h, avancée), 0.126, NOYER)
    m.bloc((s, h, avancée), (w, 0.168, 0.184), NOYER, BOIS)
    m.poutre((s, h + 0.019, avancée + 0.373), (s, h + 1.031, -0.658), 0.149, NOYER, largeur=w + 0.32)
    for x in postes:
        m.poutre((x, h - 0.034, avancée + 0.417), (x, h + 0.868, -0.707), 0.164, "734129")
