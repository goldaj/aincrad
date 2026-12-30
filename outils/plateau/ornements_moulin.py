"""Finitions rigides de proximité. Petits ouvrages de chaque atelier fixés à la charpente."""

from math import sin, cos, pi, tau
from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, FER, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, tenture
from perrons_moulins import pliage, rameau, BLEU, ROSE, LINGE
from transmission_moulin import cheville, CHAINE, BOULEAU, PIN
from combles_moulin import poser
from profils import cercle
from colimacon import p, secteur
from tour_meuniere import AVOINE, POUTRE, FERS


def almanach(m):
    """Rose des vents du carillon. Les pointes d'ivoire se lisent depuis le rouet."""
    m.disque(0, 0, 0.009, 0.614, NOYER, BOIS, 48, 0.123)
    m.disque(0, 0, 0.079, 0.546, "25414d", ÉMAIL, 48, 0.026)
    for r in (0.531, 0.387, 0.199):
        cercle(m, (0, 0, 0.094), r, 0.019, OR, LAITON, 48)
    for j in range(32):
        a = j * pi / 16

        def p(t, r):
            return r * sin(t), r * cos(t), 0.127

        if not j % 2:
            q = 0.467 if not j % 8 else 0.512
            if j % 4:
                q = 0.351
            m.face([p(a - 0.671, 0.083), p(a, q), p(a, 0.183)], LINGE, ÉMAIL)
            m.face([p(a, 0.183), p(a, q), p(a + 0.671, 0.083)], AVOINE, LAITON)
        else:
            m.poutre(p(a, 0.409), p(a, 0.486), 0.012, OR, LAITON)
    m.disque(0, 0, 0.138, 0.093, ROSE, ÉMAIL, 21, 0.045)
    cercle(m, (0, 0, 0.158), 0.086, 0.012, OR, LAITON, 23)


def vallee(m, k):
    from mobilier_interieur import marqueterie

    marqueterie(m, 1.763, 1.038, ("794831", "415163", "455572")[k], "ffe5a7", "96a758", "364338")
    # Sur la route de la vallée, trois poiriers étroits.
    for i in range(3):
        x = -0.747 + 0.093 * i
        h = 0.579 - 0.086 * i
        m.fut((x, -0.35, 0.174), (x, 0.005, 0.174), 0.017, 0.008, NOYER, BOIS, 7)
        m.fut((x, -0.277, 0.174), (x, h - 0.277, 0.174), 0.089, 0.005, "285345", BOIS, 8)


def registre(m):
    """Tablette de bois gravée. Epis, tarifs à bâtons et rappel des quartiers du cadran."""
    m.taille_douce((0, 0, 0), (1.142, 1.237, 0.131), NOYER, BOIS, coupe=0.062)
    m.taille_douce((0, 0, 0.074), (1.021, 1.127, 0.059), BLEU, ÉMAIL, coupe=0.062)
    for k in (-1, 1):
        m.bloc((0.464 * k, 0, 0.112), (0.022, 0.981, 0.026), OR, LAITON)
        m.bloc((0, 0.477 * k, 0.113), (0.963, 0.023, 0.027), OR, LAITON)
        m.couronne(0.297 * k, 0.741, 0.021, 0.013, 0.342, BRONZE, LAITON, 8)
        m.disque(0.297 * k, 0.431, 0.11, 0.056, BRONZE, LAITON, 9, 0.048)
    for i in range(4):
        h = 0.149 - i * 0.143
        m.disque(-0.341, h, 0.121, 0.043, AVOINE, ÉMAIL, 12, 0.028)
        m.bloc((-0.154, h, 0.122), (0.127 + 0.127 * cos(i * 2.479), 0.017, 0.02), AVOINE, ÉTOFFE)
        for t in range((2, 4, 3, 1)[i]):
            u = 0.177 + 0.061 * t
            m.poutre((u, h - 0.039, 0.126), (u + 0.018, h + 0.039, 0.126), 0.017, LINGE, ÉTOFFE)
    for v in range(-2, 3):
        m.poutre(
            (0, 0.24, 0.116), (0.248 * sin(v * 0.434), 0.233 + 0.196 * cos(v * 0.434), 0.116), 0.021, OR, LAITON
        )
        m.disque(0.248 * sin(v * 0.434), 0.233 + 0.196 * cos(v * 0.434), 0.121, 0.023, AVOINE, ÉMAIL, 12, 0.016)
    for i in range(3):
        u = (i - 1) * 0.321
        m.bloc((u, -0.642, 0.017), (0.036, 0.104, 0.057), BRONZE, LAITON)
        m.boule((u, -0.705, 0.034), (0.037, 0.053, 0.037), OR, LAITON, 10, 5)


def courroie(m, ton):
    """Bobine de chanvre et clef à cliquet sur un même crochet."""
    m.disque(0, 0.248, 0.027, 0.093, NOYER, BOIS, 13, 0.157)
    m.disque(0, 0.251, 0.126, 0.041, BRONZE, LAITON, 11, 0.227)
    for i in range(5):
        points = []
        for j in range(29):
            a = tau * j / 28
            points.append(
                (
                    sin(a) * (0.191 + 0.017 * cos(i * 1.371)) + 0.057 * cos(i),
                    0.317 * cos(a) - 0.047 + 0.017 * i,
                    0.122 + 0.02 * i + 0.053 * sin(a * 2),
                )
            )
        m.courbe(points, 0.023, CHAINE, ÉTOFFE, 6)
    for k in (-1, 1):
        m.bloc((k * 0.049, -0.017, 0.173), (0.036, 0.427, 0.117), ton, BOIS)
        m.bloc((k * 0.049, -0.091, 0.173), (0.054, 0.078, 0.152), OR, LAITON)
    m.poutre((0.024, 0.167, 0.138), (-0.161, -0.436, 0.194), 0.056, FERS, FER)
    cercle(m, (-0.169, -0.471, 0.187), 0.066, 0.022, BRONZE, LAITON, 10)


def tamis(m, ton):
    for y in (-0.046, 0.078):
        cercle(m, (0, 0, y), 0.291, 0.026, CHENE, BOIS, 32)
    for i in range(24):
        t = tau * i / 24
        u = tau * (i + 1) / 24

        def v(a, y):
            return 0.287 * cos(a), 0.287 * sin(a), y

        m.face(
            [v(t, -0.047), v(t, 0.067), v(u, 0.067), v(u, -0.047)],
            melange(ton, 1.0 + 0.118 * cos(i * 0.79)),
            BOIS,
        )
    for j in range(-9, 10):
        x = j * 0.029
        l = (0.277**2 - x * x) ** 0.5
        m.bloc((x, 0, 0.021), (0.006, 2 * l, 0.012), AVOINE, ÉTOFFE)
        m.bloc((0, x, 0.029), (2 * l, 0.006, 0.011), AVOINE, ÉTOFFE)
    m.bloc((0, 0.311, 0.036), (0.173, 0.121, 0.076), CHENE, BOIS)
    cheville(m, (0, 0.327, 0.093))


def support(m, k, ton):
    m.taille_douce((0, 0, 0), (1.852, 0.207, 0.097), CHENE, BOIS, coupe=0.023)
    for j in (-1, 0, 1):
        x = j * 0.606
        m.disque(x, -0.004, 0.097, 0.043, BRONZE, LAITON, 12, 0.201)
        with m.repere(x, -0.327, 0.187):
            if k == 0 or j < 0:
                tamis(m, ton)
            elif k == 1:
                rameau(m)
                m.couronne(0, 0.272, 0.032, 0.014, 0.225, CHAINE, ÉTOFFE, 8)
            else:
                m.couronne(0, 0.189, 0.0, 0.009, 0.326, CHAINE, ÉTOFFE, 8)
                with m.repere(a=0.346 + j * 0.721):
                    pliage(m, LINGE if j == 0 else ROSE)


def parements(b):
    k, d, ton = b.k, b.d, b.couleur
    m = d.lot("Meunier")
    if k == 0:
        q = b.coord(-2.141, 2.053, 6.158)
        d.serie("Ordres", q, b.a, registre)
        with m.repere(b.x, 0, b.z, b.a):
            m.taille_douce((-2.123, 1.117, 6.113), (1.368, 0.113, 0.412), CHENE, BOIS, coupe=0.026)
            m.bloc((0, 3.257, 6.127), (3.113, 0.171, 0.187), NOYER, BOIS)
            for i in range(5):
                x = -2.563 + i * 0.212
                m.couronne(x, 1.213, 6.154, 0.071, 0.084, BLEU if i % 2 else LINGE, ÉMAIL, 13)
                m.couronne(x, 1.273, 6.154, 0.081, 0.037, BOULEAU, BOIS, 13)
            for i in (-1, 1):
                m.poutre((-2.123 + 0.517 * i, 0.801, 6.038), (-2.123 + 0.517 * i, 1.084, 6.287), 0.063, POUTRE)
    # Sous la charpente, une ceinture bleue, verte ou rouge court au-dessus des fenêtres.
    with m.repere(b.x, 0, b.z, b.a):
        for j in range(32):
            a, u = tau * j / 32, tau * (j + 1) / 32
            for y, r, t in (
                (3.264, 5.359, 0.134),
                (7.94, 4.809, 0.148),
                (15.452, 3.942, 0.126),
                (19.699, 3.927, 0.138),
            ):
                if not k and y < 4 and j in [0, 1, 30, 31]:
                    continue
                h = y * b.s
                secteur(m, r * b.s, (r + 0.167) * b.s, h, t, a, u, ton, ÉMAIL)
                m.poutre(
                    p(a, r * b.s - 0.006, h - 0.012), p(u, r * b.s - 0.006, h - 0.012), 0.029, BRONZE, LAITON
                )
                if j % 2 == 0:
                    cheville(m, p(0.5 * (a + u), r * b.s - 0.029, h - t * 0.57), OR, 0.037)
        for j in range(8):
            # Consoles courbes de l'entrait, dégagées de la machine.
            with m.repere(a=(j + 0.5) * pi * 0.25):
                h = 19.541 * b.s
                r = 3.934 * b.s
                m.courbe(
                    [
                        (0, h - 0.891 + 0.93 * (1 - cos(i * pi / 20)), r - 0.826 * sin(i * pi / 20))
                        for i in range(11)
                    ],
                    0.065,
                    PIN,
                    BOIS,
                    8,
                )
                m.poutre((0, h + 0.016, r), (0, h + 0.016, r - 0.841), 0.12, NOYER)
                cheville(m, (0, h - 0.781, r - 0.094), BRONZE)

    # Petits outils posés en applique sur les faces pleines, entre les jours.
    def fixer(n, angle, hauteur, rayon, nom, f, *args):
        poser(b, n, angle * pi / 180, rayon * b.s, nom, (), f, *args, base=hauteur * b.s)

    fixer(0, -114, 1.497, 5.437, "CordagesBas", courroie, ton)
    fixer(0, 142, 2.571, 5.387, "CordagesBas", courroie, ton)
    fixer(1, 111 if k == 0 else 89, 2.312, 4.913, "Outils", support, k, ton)
    fixer(1, -(129 if k == 0 else 91), 2.897, 4.827, "CordagesBas", courroie, ton)
    fixer(2, 144, 1.657, 4.419, "Vallee", vallee, k)
    fixer(2, -149, 1.311, 4.488, "Outils", support, k, ton)
    fixer(2, -14, 1.781, 4.413, "CordagesBas", courroie, ton)
    # Bandes d'apparat décalées d'un demi-pan pour laisser la vue libre.
    for j in (0, 3, 5, 7):
        a = (j + 0.5) * pi * 0.25 - b.a
        poser(b, 3, a, 4.016 * b.s, "Banniere", (), tenture, 0.587, 1.787, ton, base=3.169 * b.s)
    for j in (1, 4, 6):
        a = (j + 0.5) * pi * 0.25 - b.a
        poser(b, 4, a, 3.763 * b.s, "CordagesBas", (), courroie, ton, base=1.842 * b.s)
    if not k:
        fixer(4, -130, 1.732, 3.742, "Rose", almanach)
        fixer(4, 187, 1.624, 3.761, "Outils", support, k, ton)
