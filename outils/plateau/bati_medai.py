"""Fer des consoles et bois ciré du comptoir de Medai.

La devanture en deux moitiés et la façade occidentale haute conservent
leurs vitrines, les auvents d'origine et la place du marchand sur le plan.
"""

from math import cos, sin, pi, tau
from maillage import BOIS, FER, LAITON, ÉMAIL, GRÈS, melange
from bati_formes import FER_NOIR, OR, BRONZE, CALCAIRE, NOYER, CHENE, CHATAIGNE
from bati_relief import cabochon, chanfrein, anneau, ecusson

VERT = "286f69"
ROSE = "ac663d"
AZUR = "448c97"


def claire_voie(m):
    """Lisse, potelets sur sabots, et un clou de cuivre au croisement des entretoises."""
    if not m.pres:
        return
    pas = 3.917 / 4
    for i in range(-4, 5):
        u = i * pas
        chanfrein(m, (u, 0.702, 0), (0.188, 0.164, 0.217), VERT, BOIS, 1, 0.041)
        chanfrein(m, (u, 1.203, 0), (0.166, 0.072, 0.237), BRONZE, LAITON, 2, 0.017)
        if i < 4:
            m.disque(u + pas * 0.5, 0.864, 0.033, 0.062, FER_NOIR, FER, 6, 0.193)
            m.disque(u + pas * 0.5, 0.864, 0.133, 0.036, BRONZE, LAITON, 6, 0.035)
            m.disque(u + pas * 0.5, 0.864, -0.069, 0.036, BRONZE, LAITON, 6, 0.032)
        if not i % 2:
            chanfrein(m, (u, 1.306, 0), (0.158, 0.047, 0.156), VERT, BOIS, 0, 0.012)


def pied_de_fanal(m):
    """Profil du fût repris sur les quatre tables de pierre, éclairé par le laiton."""
    if not m.lisible:
        return
    chanfrein(m, (0, 0.158, 0), (1.017, 0.267, 1.019), "b09472", GRÈS, 0, 0.048)
    chanfrein(m, (0, 0.917, 0), (0.985, 0.075, 0.992), VERT, ÉMAIL, 2, 0.021)
    if not m.pres:
        return
    for i in range(4):
        with m.repere(a=pi * 0.5 * i):
            ecusson(m, (0, 0.547, 0.447), 0.671, 0.429, 0.083, CALCAIRE, GRÈS)
            m.disque(0, 0.542, 0.493, 0.174, VERT, ÉMAIL, 8, 0.069)
            anneau(m, (0, 0.542, 0.524), 0.174, 0.025, 0.048, BRONZE, LAITON, 8)
            cabochon(m, (0, 0.542, 0.526), 0.079, OR, LAITON, 8)
            for s in (-1, 1):
                cabochon(m, (s * 0.237, 0.549, 0.483), 0.034, BRONZE)
    for h in (1.51, 2.218):
        m.couronne(0, h, 0, 0.127, 0.067, VERT, ÉMAIL, 10)


def cimaise(m):
    """Consoles sous la croupe, visibles au débouché du chemin pavé."""
    for s in (-1, 1):
        m.poutre((s * 3.974, 5.632, 0.416), (s * 3.074, 6.672, 0.416), 0.168, CHENE, BOIS, 0.184)
        for k in (-1, 1):
            x = s * 1.91 + k * 0.429
            m.poutre((x, 3.951, 0.349), (x, 4.271, 0.577), 0.147, CHENE, BOIS)
        chanfrein(m, (s * 1.91, 4.244, 0.513), (1.671, 0.114, 0.267), NOYER, BOIS, 0, 0.031)
        m.bloc((1.91 * s, 6.157, 0.405), (2.522, 0.113, 0.237), CHATAIGNE, BOIS)
    chanfrein(m, (0, 6.547, 0.534), (8.319, 0.153, 0.278), CHENE, BOIS, 0, 0.041)
    for i in range(-5, 6):
        x = i * 0.753
        m.poutre((x, 6.531, 0.413), (x, 6.736, 1.052), 0.147, NOYER, BOIS)
        if m.pres:
            m.bloc((x, 6.734, 1.027), (0.187, 0.169, 0.093), VERT, BOIS)
            cabochon(m, (x, 6.734, 1.071), 0.054, BRONZE)
    if not m.pres:
        return
    # Haut du mur blanc entre les paires de volets. Motif du flacon, sans enseigne écrite.
    for s in (-1, 1):
        m.poutre((0, 5.879, 0.462), (s * 0.738, 6.571, 0.462), 0.119, CHENE, BOIS)
        m.poutre((0, 4.476, 0.456), (s * 0.831, 3.737, 0.456), 0.164, CHENE, BOIS)
    ecusson(m, (0, 5.113, 0.507), 1.061, 1.463, 0.295, NOYER, BOIS, 0.222)
    ecusson(m, (0, 5.111, 0.652), 0.872, 1.239, 0.133, VERT, BOIS, 0.242)
    m.disque(0, 4.968, 0.714, 0.304, OR, LAITON, 16, 0.129)
    m.bloc((0, 5.298, 0.757), (0.193, 0.377, 0.124), OR, LAITON)
    chanfrein(m, (0, 5.482, 0.777), (0.321, 0.083, 0.158), CALCAIRE, ÉMAIL, 0, 0.027)
    m.disque(0, 4.966, 0.791, 0.197, AZUR, ÉMAIL, 16, 0.055)
    cabochon(m, (-0.071, 5.023, 0.813), 0.071, CALCAIRE, ÉMAIL, 8)
    for i in range(6):
        y = 5.092 + 0.645 * sin(i * tau / 6)
        x = 0.467 * cos(i * tau / 6)
        cabochon(m, (x, y, 0.648), 0.032, BRONZE)


def applique(m):
    """Ajour sous l'auvent rayé, deux jambes de force et un petit fanal à hauteur sûre."""
    for s in (-1, 1):
        chanfrein(m, (s * 0.732, 1.695, 0.067), (0.129, 3.617, 0.177), NOYER, BOIS, 1, 0.043)
        for y in (0.378, 2.683):
            chanfrein(m, (s * 0.732, y, 0.118), (0.202, 0.212, 0.147), CHATAIGNE, BOIS, 1, 0.027)
            if m.pres:
                cabochon(m, (s * 0.732, y, 0.186), 0.049, BRONZE)
        # La jambe part du poteau plein au centre et contourne les volets.
        m.poutre((s * 0.732, 2.491, 0.134), (s * 1.957, 2.817, 1.448), 0.103, NOYER, BOIS)
        m.bloc((s * 0.732, 2.448, 0.116), (0.169, 0.287, 0.257), VERT, BOIS)
        if m.pres:
            cabochon(m, (s * 0.732, 2.379, 0.235), 0.048, OR)
            # Ferrures de la longue potence. Les deux anneaux descendent sur les suspentes.
            with m.repere(3.431, 3.513, 0.025):
                with m.repere(a=s * pi / 2):
                    for z in (0.523, 1.36):
                        anneau(m, (s * z, -0.103, 0.061), 0.107, 0.023, 0.051, BRONZE, LAITON, 12, True)

    if not m.pres:
        return
    m.bloc((0, 2.789, 0.087), (0.333, 0.332, 0.291), CHENE, BOIS)
    m.lanterne(0, 2.391, 0.164, 0.849)
    for x in (-0.157, 0.157):
        m.poutre((x, 2.842, 0.111), (0, 2.792, 0.549), 0.043, BRONZE, LAITON)
    for s in (-1, 1):
        for j in range(3):
            y = 0.329 + 0.36 * j
            chanfrein(
                m,
                (s * 3.412, y, 0.031),
                (0.579 + (j % 2) * 0.173, 0.316, 0.277),
                melange("cfaa7f", 1 - 0.083 * (j % 2)),
                GRÈS,
                0,
                0.029,
            )


def comptoir(m):
    if not m.lisible:
        return
    with m.repere(-7.32, 0, 0, pi / 2):
        cimaise(m)
        applique(m)
    with m.repere(z=3.82):
        chanfrein(m, (0, 3.147, 0.314), (3.029, 0.184, 0.314), VERT, BOIS, 0, 0.046)
        for s in (-1, 1):
            m.poutre((2.617 * s, 4.19, 0.343), (2.617 * s, 3.934, 1.517), 0.137, NOYER, BOIS)
            for i in (0, 1):
                x = s * (2.451 + i * 4.458)
                chanfrein(m, (x, 1.481, 0.018), (0.311, 4.218, 0.372), CHENE, BOIS, 1, 0.051)
                for y in (0.268, 1.176, 2.919):
                    chanfrein(m, (x, y, -0.014), (0.382, 0.183, 0.417), NOYER, BOIS, 1, 0.043)
                    if m.pres:
                        cabochon(m, (x, y, 0.193), 0.044, BRONZE)
                if m.pres:
                    m.poutre((x, 2.746, 0.138), (x, 3.05, 1.569), 0.119, CHATAIGNE, BOIS)
            if not m.pres:
                continue
            with m.repere(s * 4.714, 0, 0):
                for h in (0.197, 0.993):
                    m.bloc((0, h, 0.972), (4.113, 0.111, 0.089), NOYER, BOIS)
                for k in (-1, 1):
                    chanfrein(m, (k * 1.953, 0.589, 0.951), (0.157, 1.026, 0.155), NOYER, BOIS, 1, 0.027)
                    for h in (0.278, 0.908):
                        cabochon(m, (k * 1.953, h, 1.019), 0.048, OR)
                for i in range(7):
                    x = (i - 3) * 0.527
                    m.disque(x, 0.604, 0.983, 0.084 if i % 2 else 0.057, VERT, BOIS, 8, 0.067)
                    cabochon(m, (x, 0.604, 1.013), 0.049 if i % 2 else 0.031, BRONZE)
