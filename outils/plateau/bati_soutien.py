"""Une pile de soutènement de la prairie ouest. La base plonge dans le coteau.

Le fût a une silhouette calme au loin. Les différences de matériaux et les
clavettes du socle donnent l'échelle quand on longe le parement de près.
"""

from math import tau, cos, sin
from maillage import GRÈS, FER, LAITON, BLOC, melange
from profils import tour

SOCLE = "706460"
GRIS = "5c5561"
BASALTE = "46444d"
BRONZE = "926143"
CORNIERE = "b89b72"
PATINE = "39575c"


def soutien(m):
    """Appui continu, sans seuil. Relier le faîte à toute la plage du plafond."""
    n = m.echelle(144, 96, 48)
    o = (0, 0, 0)
    tour(
        m,
        o,
        [(-10.51, 38.31), (10.58, 38.31), (11.92, 37.31), (12.47, 37.31), (12.81, 36.64), (12.88, 36.41)],
        SOCLE,
        BLOC,
        n,
        nuance=0.072,
    )
    tour(
        m,
        o,
        [(12.6, 36.44), (13.17, 36.69), (13.42, 36.25), (13.56, 36.25), (13.89, 35.9), (14.0, 35.27)],
        BRONZE,
        LAITON,
        n,
    )
    tour(
        m,
        o,
        [
            (13.83, 35.34),
            (22.58, 35.135),
            (59.87, 34.80),
            (65.11, 35.1),
            (68.38, 35.49),
            (71.40, 36.036),
            (73.88, 36.93),
        ],
        GRIS,
        GRÈS,
        n,
        nuance=0.061,
    )
    tour(
        m,
        o,
        [
            (73.71, 36.96),
            (74.30, 37.42),
            (74.43, 38.356),
            (75.46, 38.4),
            (76.8, 40.233),
            (77.52, 41.823),
            (78.54, 42.23),
            (79.81, 43.941),
            (89.1, 43.941),
        ],
        BASALTE,
        BLOC,
        n,
        nuance=0.047,
    )
    if not m.lisible:
        return
    for y, r, t in (
        (13.40, 36.37, 0.185),
        (13.986, 35.72, 0.118),
        (69.40, 35.71, 0.264),
        (74.74, 38.4, 0.429),
        (78.413, 42.253, 0.251),
    ):
        tour(
            m,
            o,
            [
                (y - t, r - 0.81),
                (y - t, r),
                (y - t * 0.4, r + 0.094),
                (y + t * 0.4, r + 0.094),
                (y + t, r),
                (y + t, r - 0.775),
            ],
            CORNIERE,
            LAITON,
            n,
        )
    for i in range(24):
        a = tau * i / 24
        with m.repere(a=a):
            m.poutre((0, 13.8, 35.314), (0, 64.9, 34.968), 0.263, PATINE, FER, 0.425)
            m.poutre((0, 64.86, 34.968), (0, 69.385, 35.664), 0.31, PATINE, FER, 0.425)
            m.poutre((0, 69.542, 35.48), (0, 79.8, 43.45), 0.727, SOCLE, GRÈS, 1.661)
            m.bloc((0, 12.181, 37.05), (1.714, 1.034, 1.207), BASALTE, GRÈS)
            if not m.pres:
                continue
            # L'agrafe du socle, deux écoinçons découpés et le cache clouté.
            m.bloc((0, 2.1, 38.263), (0.63, 17.742, 0.23), BRONZE, LAITON)
            for s in (-1, 1):
                m.bloc((s * 0.306, 2.1, 38.399), (0.087, 17.742, 0.078), CORNIERE, LAITON)
                m.poutre((0, 7.23, 38.306), (s * 1.52, 10.45, 38.277), 0.105, PATINE, FER, 0.107)
                m.poutre((0, 9.43, 38.37), (s * 0.598, 8.589, 38.32), 0.153, BRONZE, LAITON)
                m.poutre((s * 0.598, 8.589, 38.32), (0, 7.76, 38.37), 0.153, BRONZE, LAITON)
            for h in range(-8, 11, 2):
                tour(
                    m,
                    (0, h, 38.375),
                    [(0, 0.138), (0.036, 0.16), (0.119, 0.081)],
                    CORNIERE,
                    LAITON,
                    8,
                    frontal=True,
                    boucher=True,
                )
    if not m.pres:
        return
    # Appareil du soubassement. Joints décalés entre assises sur le talus.
    for j in range(18):
        h = -10.31 + j * 1.15
        teinte = melange(SOCLE, 0.947 + 0.092 * m.r.random())
        tour(
            m,
            o,
            [(h, 38.237), (h + 0.039, 38.34), (h + 1.092, 38.34), (h + 1.144, 38.24)],
            teinte,
            BLOC,
            n,
            nuance=0.087,
        )
        for k in range(72):
            a = (k + 0.5 * (j % 2)) * tau / 72
            with m.repere(-sin(a) * 38.339, h + 0.57, cos(a) * 38.339, a):
                m.bloc((0, 0, 0), (0.03, 1.067, 0.028), BASALTE, FER)
