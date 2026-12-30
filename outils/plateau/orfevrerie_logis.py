"""Ferronneries de l'auberge. La découpe du croissant reste ouverte de face et de profil."""

from math import cos, sin, pi, tau
from maillage import BOIS, FER, LAITON, ÉMAIL, LAMPE, GRÈS, melange
from profils import cercle, tour
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, FER_NOIR, rang


LAITON_ANCIEN = "af7036"
OMBRE = "422835"
VERRIERE = "267675"
SABLE = "f8cf82"
MUSCAT = "9e3841"


def croissant(m, r, *, ton=OR, mat=LAITON, ep=0.027, n=32):
    def bord(i, exterieur):
        a = 0.842 + (tau - 1.684) * i / n
        u = r * cos(a)
        v = r * sin(a)
        return (u if exterieur else u + r * 0.514 * sin(pi * i / n) ** 0.857, v)

    for i in range(n):
        a, b = bord(i, True), bord(i + 1, True)
        c, d = bord(i + 1, False), bord(i, False)
        for t in (0.0, ep):
            points = [a, b, c, d]
            if i == 0:
                points.pop()
            if i == n - 1:
                points.pop(2)
            m.face([(x, y, t) for x, y in points], ton, mat)
        for p, q in ((a, b), (c, d)):
            m.face([(*p, 0), (*q, 0), (*q, ep), (*p, ep)], melange(ton, 0.717), mat)


def astre(m, r, ton=OR, *, mat=LAITON, n=8, e=0.013):
    b = [
        ((r if not i % 2 else 0.382 * r) * sin(pi * i / n), (r if not i % 2 else 0.382 * r) * cos(pi * i / n), 0)
        for i in range(n * 2)
    ]
    for i, p in enumerate(b):
        m.face([b[i - 1], p, (0, 0, e)], melange(ton, 0.869 if i % 2 else 1.126), mat)


def cadran(m, r, *, fond="843641", bord=OR, variante=0):
    m.disque(0, 0, 0.0, r + 0.069, NOYER, BOIS, 36, 0.094)
    m.disque(0, 0, 0.06, r, fond, ÉMAIL, 39, 0.047)
    cercle(m, (0, 0, 0.086), r, 0.034, bord, LAITON, 41)
    cercle(m, (0, 0, 0.094), r * 0.823, 0.009, BRONZE, LAITON, 34)
    for i in range(12):
        t = tau * i / 12
        m.disque(0.915 * r * sin(t), 0.915 * r * cos(t), 0.094, 0.018, bord, LAITON, 7, 0.028)
    with m.repere(-0.109 * r, 0.027 * r, 0.092):
        if variante % 2:
            astre(m, r * 0.69, bord, n=6, e=0.054)
        else:
            croissant(m, r * 0.669, ton=bord)
            with m.repere(0.412 * r, 0.171 * r, 0.043):
                astre(m, r * 0.258, "fff2bf", e=0.043)


def carreaux(m, r, fond="8b3c2b", *, motif=True):
    """Rose des vents au sol, nord local -Z. De fines tesselles alternent les couleurs."""
    n = 48
    for i in range(n):
        a, b = i * tau / n, (i + 1) * tau / n

        def p(t, l, h):
            return l * r * sin(t), h, -l * r * cos(t)

        for u, v, teinte in (
            (0.987, 1.0, BRONZE),
            (0.94, 0.987, NOYER),
            (0.731, 0.94, fond),
            (0.707, 0.731, OR),
            (0.02, 0.707, OMBRE),
        ):
            m.face(
                [p(a, u, 0.005), p(b, u, 0.005), p(b, v, 0.005), p(a, v, 0.005)],
                melange(teinte, 1.0 + 0.077 * sin(i * 2.444)),
                GRÈS,
            )
        if i % 2 == 0:
            t = (a + b) * 0.5
            m.face(
                [p(t, 0.913, 0.009), p(b, 0.832, 0.009), p(t, 0.763, 0.009), p(a, 0.832, 0.009)], SABLE, LAITON
            )
        if motif and i % 3 == 0:
            for s in (-1, 1):
                m.face(
                    [
                        p(a, 0.686 if not i % 6 else 0.489, 0.012),
                        p(a + s * tau / 32, 0.222, 0.012),
                        p(a, 0.088, 0.012),
                    ],
                    SABLE if s < 0 else LAITON_ANCIEN,
                    GRÈS,
                )
    for r1 in (0.934, 0.771, 0.149):
        cercle(m, (0, 0.009, 0), r * r1, 0.011, OR, LAITON, 48, frontal=False, pans=4)
    if motif:
        tour(m, (0, 0.011, 0), [(0, 0.146 * r), (0.009, 0.139 * r)], fond, ÉMAIL, 18, boucher=True)


def verre(m, ton, fer=BRONZE, h=0.594):
    """Goutte lumineuse dans une cage de filigranes."""
    profil = [(-0.584, 0.033), (-0.388, 0.166), (-0.198, 0.209), (0.092, 0.16), (0.212, 0.087), (0.268, 0.086)]
    tour(m, (0, 0, 0), [(y * h, r * h) for y, r in profil], ton, LAMPE, 16, boucher=True)
    for y, r in [(-0.45, 0.142), (-0.22, 0.221), (0.217, 0.113)]:
        cercle(m, (0, y * h, 0), r * h, 0.017 * h, fer, LAITON, 16, frontal=False, pans=5)
    for i in range(6):
        t = i * tau / 6
        m.courbe(
            [((r + 0.014) * h * sin(t), y * h, (r + 0.014) * h * cos(t)) for y, r in profil],
            0.012 * h,
            fer,
            LAITON,
            5,
            lisser=True,
        )
    tour(
        m,
        (0, 0, 0),
        [(h * 0.236, h * 0.121), (h * 0.339, h * 0.153), (h * 0.418, h * 0.057), (h * 0.457, h * 0.039)],
        fer,
        LAITON,
        12,
        boucher=True,
    )
    m.boule((0, -0.592 * h, 0), (0.061 * h, 0.087 * h, 0.061 * h), OR, LAITON, 9, 6)


def pendule(m):
    """Un des huit bras de la couronne haute. Emboîtement sur les deux anneaux."""
    for s in (-1, 1):
        m.courbe(
            [
                (0, 0.941, 1.123),
                (s * 0.226, 0.698, 1.519),
                (s * 0.371, 0.215, 1.811),
                (s * 0.282, 0.015, 2.214),
                (s * 0.087, 0.116, 2.374),
                (s * 0.047, 0.196, 2.291),
            ],
            0.033,
            BRONZE,
            LAITON,
            7,
            lisser=True,
        )
        for v in range(4):
            m.boule((s * (0.116 + 0.089 * v), 0.162 - 0.037 * v, 1.988), (0.054, 0.092, 0.057), OR, LAITON, 9, 5)
    m.courbe(
        [(0, -0.024, 1.879), (0, 0.028, 2.364), (0, -0.064, 2.602), (0, -0.349, 2.613)],
        0.036,
        OR,
        LAITON,
        8,
        lisser=True,
    )
    with m.repere(0, -0.637, 2.613):
        verre(m, "ffd399", h=0.667)
    with m.repere(0, -0.447, 1.896):
        cercle(m, (0, 0, 0), 0.264, 0.02, OR, LAITON, 23)
        croissant(m, 0.19, ep=0.031, n=20)
        rang(m, (0, 0.279, 0.0), (0, 0.403, 0.0), 0.019, BRONZE, LAITON)
        with m.repere(0.091, 0.027, 0.014):
            astre(m, 0.068, SABLE)
    for s in (-1, 1):
        m.fut((s * 0.128, 0.086, 1.891), (s * 0.012, 1.831, 0.289), 0.029, 0.019, BRONZE, LAITON, 7)


def couronne(d, x, y, z, voûte):
    m = d.lot("Lustre", "Orfèvrerie")
    with m.repere(x, y, z):
        lien = voûte - y
        for r, v, k, t in [
            (1.901, 0.0, 0.091, BRONZE),
            (1.942, 0.103, 0.041, OR),
            (1.908, -0.096, 0.034, OR),
            (1.087, 0.964, 0.067, BRONZE),
            (1.124, 0.884, 0.036, OR),
            (0.243, 1.831, 0.061, OR),
        ]:
            cercle(m, (0, v, 0), r, k, t, LAITON, 56, frontal=False, pans=8)
        tour(
            m,
            (0, 0, 0),
            [
                (-0.227, 0.163),
                (0.0, 0.347),
                (0.202, 0.258),
                (0.424, 0.106),
                (0.919, 0.081),
                (1.297, 0.113),
                (1.739, 0.218),
                (1.918, 0.183),
                (2.036, 0.071),
                (lien - 0.126, 0.039),
                (lien, 0.263),
            ],
            LAITON_ANCIEN,
            LAITON,
            18,
            boucher=True,
        )
        for j in range(8):
            a = tau * j / 8
            for r, h in [(1.902, 0.0), (1.091, 0.94)]:
                m.poutre((sin(a) * 0.143, h, cos(a) * 0.143), (sin(a) * r, h, cos(a) * r), 0.061, BRONZE, LAITON)
            for i in range(3):
                t = a + tau * (i + 1) / 32.0
                m.boule(
                    (1.932 * sin(t), 0.014, 1.932 * cos(t)),
                    (0.078, 0.074, 0.078),
                    "369188" if i == 1 else OR,
                    ÉMAIL if i == 1 else LAITON,
                    9,
                    5,
                )
        for h in (-0.417, 0.014, 1.822):
            cercle(m, (0, h, 0), 0.218, 0.038, OR, LAITON, 26, frontal=False)
        with m.repere(0, -0.882, 0):
            verre(m, "ffe1ad", h=1.54)
        for s in (-1, 1):
            m.courbe(
                [(s * 0.067, -0.12, 0), (s * 0.386, -0.514, 0), (s * 0.427, -1.34, 0), (s * 0.041, -1.784, 0)],
                0.027,
                BRONZE,
                LAITON,
                9,
                lisser=True,
            )
    for j in range(8):
        d.serie("Couronne", (x, y, z), tau * j / 8, pendule)
    d.lumiere((x, y - 0.81, z), "ffd191", 8.659, 2.139, 1.55)
    d.lumiere((x, y + 0.678, z), "ffc386", 7.951, 1.086)


def applique(m, *, ton="ffcc8f"):
    m.taille_douce((0, 0.121, 0), (0.27, 0.741, 0.131), NOYER, BOIS, coupe=0.047)
    for t in (-1, 1):
        m.disque(0, 0.141 + t * 0.266, 0.072, 0.062, BRONZE, LAITON, 9, 0.044)
    m.courbe(
        [(0, 0.191, 0.063), (0, 0.293, 0.276), (0, 0.261, 0.43), (0, 0.184, 0.441)], 0.028, FER_NOIR, FER, 7
    )
    with m.repere(0, -0.043, 0.441):
        verre(m, ton, h=0.554)


def motif_boiserie(m, w, h, *, fond=OMBRE, embleme=True):
    m.bloc((0, h * 0.5, 0), (w, h, 0.1), fond, BOIS)
    for s in (-1, 1):
        m.bloc((s * (w * 0.5 - 0.041), h * 0.5, 0.087), (0.094, h, 0.116), NOYER, BOIS)
        m.bloc((s * (w * 0.5 - 0.113), h * 0.5, 0.065), (0.019, h - 0.126, 0.083), BRONZE, LAITON)
        m.bloc((0, h * 0.5 + s * (0.5 * h - 0.037), 0.074), (w, 0.081, 0.099), CHENE, BOIS)
        m.bloc((0, h * 0.5 + s * (0.5 * h - 0.108), 0.077), (w - 0.243, 0.019, 0.054), BRONZE, LAITON)
    if embleme:
        with m.repere(0, h * 0.5, 0.115):
            astre(m, 0.307 * min(w, h), OR, n=7, e=0.031)
