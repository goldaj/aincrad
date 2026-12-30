"""Tour de l'arrivée. Champ de cuivre, cadran bombé, stèle et seuil de lumière."""

from math import sin, cos, pi, tau

from maillage import V, GRÈS, FER, CUIVRE, LAITON, ÉMAIL, FEU, melange
from bati_formes import OR, BRONZE, IVOIRE, ASSISE
from profils import tour, cercle, rinceau

TERRE = "c08966"
PALISSANDRE = "713d31"
OR_PALE = "f1d29a"
CALCITE = "e8c89f"
PATINE = "47716d"
BRUN = "886044"
OMBRE = "453d3d"
COUPE = "cb7950"
BLEU = "1b577c"


def carillon(m):
    """Lanternon ajouré. La cloche reste visible entre les colonnettes."""
    n = m.echelle(80, 48, 32)
    y = 58.83
    # Le chapeau du cadran se poursuit en retrait jusqu'à la cloche.
    m.couronne(0, 52.199, 0, 9.02, 1.367, CALCITE, GRÈS, n)
    m.couronne(0, 52.317, 0, 9.139, 0.144, OR_PALE, LAITON, n)
    m.couronne(0, 53.01, 0, 9.28, 0.45, BRUN, LAITON, n)
    tour(
        m,
        (0, 53.13, 0),
        [
            (0, 3.98),
            (0.27, 4.2),
            (0.56, 3.45),
            (1.2, 2.95),
            (2.65, 2.22),
            (3.25, 2.11),
            (3.68, 1.82),
            (3.92, 0.74),
            (5.63, 0.65),
        ],
        "b28b55",
        LAITON,
        m.echelle(40, 24, 16),
        boucher=True,
        doux=0.9,
    )
    for i in range(12):
        with m.repere(a=tau * (i + 0.5) / 12):
            m.fut((0, 53, 7.19), (0, y, 7.19), 0.41, 0.295, BRUN, LAITON, m.echelle(12, 8, 6))
            if m.lisible:
                for h, r, e in [
                    (53.35, 0.61, 0.41),
                    (53.72, 0.47, 0.23),
                    (57.21, 0.43, 0.14),
                    (58.02, 0.64, 0.59),
                ]:
                    m.couronne(0, h, 7.19, r, e, OR_PALE, LAITON, 10)
                for s in (-1, 1):
                    m.poutre((0, 56.84, 7.19), (s * 1.41, 58.4, 6.82), 0.19, PALISSANDRE, LAITON)
    if m.lisible:
        for h, r in [(0.42, 3.94), (2.72, 2.23), (2.91, 2.17)]:
            cercle(m, (0, 53.13 + h, 0), r, 0.08, OR_PALE, n=40, frontal=False)
    m.couronne(0, 58.53, 0, 9.83, 0.56, BRUN, LAITON, n)
    m.couronne(0, 58.89, 0, 10.27, 0.316, OR_PALE, LAITON, n)
    m.couronne(0, 59.16, 0, 10.48, 0.33, TERRE, CUIVRE, n)
    # Coupole renflée. Nervures étroites sur cuivre chaud et patine dans la gorge.
    rangs = m.echelle(16, 10, 7)

    def profil(t):
        a = -0.177 + 1.66 * t
        return 61.284 + 10.98 * sin(a), 10.49 * cos(a)

    meridien = [profil(j / rangs) for j in range(rangs + 1)]
    tour(m, (0, 0, 0), meridien, "d68357", LAITON, n, nuance=0.055)
    for i in range(m.echelle(20, 16, 8)):
        a = tau * i / m.echelle(20, 16, 8)
        m.courbe(
            [(sin(a) * r, h, cos(a) * r) for h, r in meridien],
            m.echelle(0.078, 0.094, 0.133),
            "ab633e",
            LAITON,
            n=m.echelle(6, 5, 4),
            cap=False,
            lisser=True,
        )
    for h, r, e, c in [(59.74, 10.43, 0.197, "8c523d"), (72.04, 1.79, 0.379, BRUN), (72.398, 1.246, 0.366, OR)]:
        m.couronne(0, h, 0, r, e, c, LAITON, n if r > 2 else 16)
    tour(
        m,
        (0, 72.51, 0),
        [(0, 0.89), (0.5, 0.8), (0.95, 0.36), (1.65, 0.42), (1.97, 0.23), (5.12, 0.064)],
        OR,
        LAITON,
        m.echelle(16, 12, 8),
        boucher=True,
    )
    m.boule((0, 74.53, 0), (0.665,) * 3, OR_PALE, LAITON, 12, 7)
    m.boule((0, 77.79, 0), (0.19, 0.35, 0.19), OR_PALE, LAITON, 8, 5)


def aiguille(m, a, longueur, z, k):
    """Aiguille découpée, contrepoids évidé et fin reflet sur la nervure."""

    def p(x, y, e=0):
        return x * cos(a) + y * sin(a), y * cos(a) - x * sin(a), z + e

    corps = [
        (-0.134 * k, -0.57),
        (-0.116 * k, longueur * 0.69),
        (-0.31 * k, longueur * 0.76),
        (0, longueur),
        (0.31 * k, longueur * 0.76),
        (0.116 * k, longueur * 0.69),
        (0.134 * k, -0.57),
    ]
    m.face([p(x, y) for x, y in reversed(corps)], OMBRE, FER)
    if m.lisible:
        m.poutre(p(0, -0.55, 0.018), p(0, longueur * 0.77, 0.018), 0.028 * k, BRUN, LAITON)
        cercle(m, p(0, -0.87), 0.324, 0.092, OMBRE, FER, 16, pans=5)
        m.disque(*p(0, longueur * 0.76, 0.019), 0.102 * k, OR_PALE, LAITON, 8, 0.032)


def cadran(m):
    """Cadran clair sous un fronton de cuivre épousant le cercle."""
    n = m.echelle(80, 48, 32)
    with m.repere(0, 46.464, 10.05):
        m.disque(0, 0, 0.0, 6.512, BRUN, LAITON, n, 0.437)
        tour(
            m,
            (0, 0, 0.07),
            [
                (0, 6.65),
                (0.375, 6.586),
                (0.51, 6.31),
                (0.49, 6.1),
                (0.681, 6.043),
                (0.705, 5.58),
                (0.587, 5.36),
                (0.44, 5.21),
            ],
            OR,
            LAITON,
            n,
            frontal=True,
            doux=0.86,
        )
        m.disque(0, 0, 0.322, 5.298, "fff1c8", ÉMAIL, n, 0.288)
        if m.lisible:
            for r, ep, z, c in [
                (6.27, 0.084, 0.625, BRUN),
                (5.87, 0.096, 0.76, OR_PALE),
                (5.34, 0.067, 0.64, BRUN),
                (4.43, 0.035, 0.507, TERRE),
            ]:
                cercle(m, (0, 0, z), r, ep, c, n=n)
            for i in range(60):
                a = tau * i / 60
                entier = i % 5 == 0
                m.poutre(
                    (4.92 * sin(a), 4.92 * cos(a), 0.52),
                    ((4.185 if entier else 4.65) * sin(a), (4.185 if entier else 4.65) * cos(a), 0.52),
                    0.142 if entier else 0.065,
                    OMBRE if entier else BRONZE,
                    LAITON,
                )
                if entier:
                    m.disque(3.921 * sin(a), 3.921 * cos(a), 0.513, 0.13, BRUN, LAITON, 10, 0.072)
                    if m.pres:
                        m.disque(5.83 * sin(a), 5.83 * cos(a), 0.883, 0.115, OR_PALE, LAITON, 10, 0.098)
        # Heure fixe choisie pour la maquette. Pas d'horloge de jeu.
        aiguille(m, pi, 4.16, 0.71, 1.493)
        aiguille(m, pi * 5.5 / 6, 3.13, 0.822, 1.782)
        m.disque(0, 0, 0.847, 0.483, BRUN, LAITON, 20, 0.255)
        m.disque(0, 0, 1.006, 0.311, OR_PALE, LAITON, 20, 0.173)
        m.disque(0, 0, 1.141, 0.163, BLEU, ÉMAIL, 16, 0.129)
        # Deux pierres d'écoinçon s'arrêtent à la naissance du fronton.
        for s in (-1, 1):
            m.bloc((s * 8.15, -0.93, -0.068), (3.605, 8.885, 0.318), CALCITE, GRÈS)
            m.bloc((s * 9.38, -1.03, 0.236), (0.671, 8.63, 0.628), IVOIRE, GRÈS)
            m.bloc((s * 7.718, 3.58, 0.234), (4.73, 0.88, 0.86), TERRE, LAITON)
            if m.lisible:
                m.bloc((s * 8.047, -1.62, 0.1), (1.215, 5.79, 0.179), TERRE, GRÈS)
                m.disque(s * 8.03, 1.913, 0.193, 0.854, BRONZE, LAITON, 16, 0.269)
                m.disque(s * 8.03, 1.913, 0.39, 0.525, PATINE, ÉMAIL, 16, 0.16)
        arc = [(7.178 * sin(a * 0.6 * pi / 24), 7.178 * cos(a * 0.6 * pi / 24), 0.32) for a in range(-13, 14)]
        m.courbe(arc, 0.502, PALISSANDRE, LAITON, n=m.echelle(10, 6, 4), lisser=True)
        if m.lisible:
            m.courbe([(x, y, z + 0.48) for x, y, z in arc], 0.135, OR_PALE, LAITON, n=6)


def socle(m):
    """Le perron s'inscrit dans l'emprise de la collision historique."""
    for i in range(4):
        m.taille_douce(
            (0, 0.158 * i - 0.313, 0),
            (21.3 - 0.56 * i, 0.925, 21.3 - 0.56 * i),
            melange(CALCITE, 1 + i * 0.054),
            GRÈS,
            coupe=0.097,
        )
    m.taille_douce((0, 0.661, 0), (19.52, 0.149, 19.52), IVOIRE, GRÈS, coupe=0.143)
    m.taille_douce((0, 5.64, 0), (17.36, 9.94, 17.36), CALCITE, GRÈS, coupe=1.595)
    for k in range(4):
        with m.repere(a=k * pi / 2):
            # Goussets en pente avec leurs volutes incrustées.
            for s in (-1, 1):
                # La pile est commune à deux faces contiguës du portail.
                if s == 1:
                    m.taille_douce((8.124 * s, 1.33, 8.124), (2.57, 1.31, 2.57), CALCITE, GRÈS, coupe=0.147)
                    m.taille_douce((8.124 * s, 2.079, 8.124), (2.68, 0.189, 2.68), OR_PALE, LAITON, coupe=0.154)
                    m.fut((8.124 * s, 2.104, 8.124), (8.124 * s, 9.782, 8.124), 1.01, 0.57, TERRE, GRÈS, 8)
                    for h, r, e, c in [
                        (2.421, 1.18, 0.38, BRUN),
                        (2.703, 1.074, 0.159, OR_PALE),
                        (9.46, 0.86, 0.265, OR_PALE),
                    ]:
                        m.couronne(8.124 * s, h, 8.124, r, e, c, LAITON, 12)
                if m.lisible:
                    for j in range(5):
                        m.bloc((s * (4.97 + j * 0.413), 1.136, 9.053), (0.291, 0.826, 0.744), TERRE, GRÈS)
                    m.bloc((5.789 * s, 1.663, 9.025), (2.324, 0.295, 0.955), OR_PALE, GRÈS)
                    m.bloc((5.756 * s, 5.376, 8.712), (2.217, 7.204, 0.246), ASSISE, GRÈS)
                    m.bloc((5.756 * s, 5.445, 8.877), (1.916, 6.927, 0.138), CALCITE, GRÈS)
                    m.lanterne(s * 5.887, 4.542, 8.948, 1.37)
                if m.pres:
                    for c in (-1, 1):
                        pts = [
                            (0.32, -1.49),
                            (-0.74, -1.43),
                            (-0.42, -0.75),
                            (-0.12, -0.86),
                            (0.51, -1.05),
                            (0.58, -0.32),
                            (0.03, 0.07),
                            (-0.68, 0.62),
                            (-0.41, 1.12),
                            (-0.11, 1.14),
                            (0.31, 1.19),
                            (0.17, 0.72),
                            (0.025, 0.818),
                        ]
                        rinceau(
                            m, [(s * (5.76 + x * c), 5.52 + c * y * 1.94, 8.963) for x, y in pts], 0.052, BRUN
                        )
            m.bloc((0, 3.027, 8.663), (8.13, 5.102, 0.324), BLEU, FER)
            m.disque(0, 5.61, 8.71, 3.849, "2079b7", FEU, 40, 0.285)
            m.bloc((0, 3.226, 8.844), (7.63, 5.06, 0.107), "298fca", FEU)
            for s in (-1, 1):
                m.colonne(4.197 * s, 8.829, 0.71, 5.63, 0.526, IVOIRE)
                m.couronne(4.197 * s, 5.581, 8.829, 0.694, 0.205, OR, LAITON, 16)
            m.arc(0, 5.603, 8.893, 3.77, 0.951, 1.019, IVOIRE, GRÈS)
            m.arc(0, 5.604, 9.401, 3.782, 0.327, 0.155, OR, LAITON)
            if m.lisible:
                for j in range(3):
                    r = 2.315 + j * 0.513
                    m.arc(0, 5.477, 9.011, r, 0.065, 0.09, "84d6ed", FEU, 1.1)
                    for s in (-1, 1):
                        m.bloc((s * (r + 0.0325), 3.113, 9.011), (0.065, 4.731, 0.09), "8ddbee", FEU)
                for i in range(15):
                    a = pi * (i + 0.5) / 15
                    m.disque(4.34 * cos(a), 5.603 + 4.34 * sin(a), 9.46, 0.128, BRONZE, LAITON, 10, 0.13)
            for s in (-1, 1):
                x = s * 5.985
                m.taille_douce((x, 1.047, 9.222), (1.638, 0.681, 0.955), CALCITE, GRÈS, coupe=0.072)
                if m.pres:
                    for dx in [-0.533, 0, 0.533]:
                        m.disque(x + dx, 1.092, 9.715, 0.103, OR, LAITON, 10, 0.107)
            # Semelle ouvragée. L'écriture n'est pas reconstituée.
            for x in (-3.55, 3.55):
                m.bloc((x, 0.742, 9.268), (0.071, 0.018, 0.848), BRONZE, LAITON)
            if m.pres:
                for i in range(-10, 11):
                    x = i * 0.311
                    m.poutre((x - 0.125, 0.755, 9.285), (x, 0.755, 9.458), 0.023, BRUN, LAITON)
                    m.poutre((x + 0.125, 0.755, 9.285), (x, 0.755, 9.458), 0.023, BRUN, LAITON)
    if m.lisible:
        for i in range(4):
            with m.repere(a=(i + 0.5) * pi / 2):
                # Pointe du socle, un repère distinct de chaque côté du seuil.
                m.fut((0, 0.76, 12.85), (0, 1.753, 12.85), 0.317, 0.255, BRONZE, LAITON, 4, angle=pi / 4)
                m.fut((0, 1.753, 12.85), (0, 2.032, 12.85), 0.255, 0.008, OR_PALE, LAITON, 4, angle=pi / 4)


def horloge(m):
    socle(m)
    for y, w, h, c, mat in [
        (10.384, 18.483, 0.392, BRUN, LAITON),
        (10.874, 19.198, 0.61, CALCITE, GRÈS),
        (11.347, 19.671, 0.323, IVOIRE, GRÈS),
        (11.662, 18.785, 0.313, OR_PALE, LAITON),
        (11.954, 16.513, 0.272, BRUN, LAITON),
        (15.63, 11.44, 0.591, CALCITE, GRÈS),
        (16.003, 11.674, 0.183, OR_PALE, LAITON),
        (27.354, 11.065, 0.335, IVOIRE, GRÈS),
        (27.653, 11.452, 0.263, OR, LAITON),
        (28.041, 11.036, 0.49, CALCITE, GRÈS),
        (38.619, 12.045, 0.649, IVOIRE, GRÈS),
        (39.284, 17.735, 0.705, BRUN, LAITON),
        (39.923, 20.697, 0.672, CALCITE, GRÈS),
        (40.461, 21.203, 0.436, OR_PALE, LAITON),
        (40.806, 20.667, 0.254, BRUN, LAITON),
    ]:
        m.taille_douce((0, y, 0), (w, h, w), c, mat, coupe=w * 0.109 if y < 39 else 0.256)
    m.taille_douce((0, 27.196, 0), (10.08, 23.524, 10.08), TERRE, GRÈS, coupe=1.347)
    m.taille_douce((0, 46.19, 0), (20.02, 10.611, 20.02), CALCITE, GRÈS, coupe=0.417)
    m.taille_douce((0, 51.58, 0), (20.837, 0.524, 20.837), BRUN, LAITON, coupe=0.431)
    for k in range(4):
        with m.repere(a=pi * k / 2):
            with m.repere():
                y, r, a = 15.6, 5.461, 1.27
                m.face(
                    [(-6.566, 12.028, 8.38), (6.566, 12.028, 8.38), (r - a, y, r), (-r + a, y, r)], TERRE, GRÈS
                )
                m.face(
                    [(6.566, 12.028, 8.38), (8.38, 12.028, 6.566), (r, y, r - a), (r - a, y, r)], BRONZE, LAITON
                )
            for s in (-1, 1):
                m.bloc((3.018 * s, 27.386, 5.029), (0.574, 22.941, 0.58), CALCITE, GRÈS)
                m.bloc((3.608 * s, 27.386, 5.077), (0.387, 22.921, 0.438), OR_PALE, LAITON)
                if m.lisible:
                    m.bloc((2.534 * s, 27.389, 5.125), (0.133, 22.897, 0.184), IVOIRE, GRÈS)
                    m.poutre((s * 6.353, 12.04, 8.491), (s * 4.169, 15.444, 5.591), 0.209, OR_PALE, LAITON)
                    m.poutre((s * 4.67, 36.98, 4.043), (s * 7.7, 39.58, 7.487), 0.643, BRONZE, LAITON)
            for y in (16.861, 26.638, 28.844, 37.884):
                m.bloc((0, y, 5.059), (5.767, 0.185, 0.196), CALCITE, GRÈS)
            cadran(m)
    carillon(m)

    # Les quatre cadrans gardent le même rapport diamètre / hauteur à
    # toutes les distances. Le fût se resserre jusqu'aux consoles de bronze.
    def mesures(y):
        k, pied = 0.604, 0.803
        corniche = 62.65 - (46.464 - 38.568) * k
        if y <= 12.023:
            return 1.0, y, 1.0
        if y < 15.392:
            t = (y - 12.023) / 3.369
            return 1.0 + (pied - 1.0) * t, 12.023 + t * 5.037, 5.037 / 3.369
        if y <= 38.568:
            f = (corniche - 17.06) / (38.568 - 15.392)
            t = (y - 15.392) / (38.568 - 15.392)
            return pied + (k - pied) * t, 17.06 + (y - 15.392) * f, f
        if y <= 53.24:
            return k, corniche + (y - 38.568) * k, k
        reprise = corniche + (53.24 - 38.568) * k
        if y < 58.55:
            f = (71.956 - reprise) / (58.55 - 53.24)
            return k, reprise + (y - 53.24) * f, f
        if y < 72.55:
            return k, 71.956 + (y - 58.55) * 0.428, 0.428
        return k, 71.956 + 14.0 * 0.428 + (y - 72.55) * 0.411, 0.411

    for i, (x, y, z) in enumerate(m.sommets):
        k, altitude, hausse = mesures(z)
        m.sommets[i] = (x * k, y * k, altitude)
        if i in m.normales and (k != 1.0 or hausse != 1.0):
            m.normales[i] = [tuple(V((a / k, b / k, c / hausse)).normalized()) for a, b, c in m.normales[i]]


def torche(m):
    """Fût lisse et coupe en feuille de bronze, entre les prairies de fleurs et la galerie."""
    n = m.echelle(40, 24, 14)
    tour(
        m,
        (0, 0, 0),
        [
            (-0.842, 2.211),
            (0.11, 2.214),
            (0.267, 2.281),
            (1.261, 2.279),
            (1.439, 2.117),
            (1.567, 1.869),
            (1.742, 1.886),
            (1.91, 2.125),
            (2.318, 2.154),
            (2.632, 2.009),
            (2.961, 1.889),
            (3.811, 1.863),
            (4.113, 2.021),
            (4.472, 2.099),
            (4.681, 2.062),
            (8.31, 1.826),
            (13.616, 1.534),
            (18.963, 1.203),
            (23.624, 0.888),
            (24.12, 0.931),
            (24.74, 1.218),
            (25.229, 1.472),
            (25.46, 1.794),
            (25.7, 1.753),
        ],
        "bd9458",
        LAITON,
        n,
        nuance=0.036,
    )
    for y, r, t, c in (
        (1.142, 2.271, 0.054, OR_PALE),
        (1.586, 1.884, 0.091, BRUN),
        (2.791, 1.912, 0.213, OR_PALE),
        (3.247, 1.873, 0.164, BRONZE),
        (3.716, 1.881, 0.167, OR_PALE),
        (4.513, 2.094, 0.147, BRONZE),
        (23.527, 0.912, 0.092, BRUN),
        (24.471, 1.128, 0.128, OR_PALE),
        (25.37, 1.724, 0.134, BRUN),
    ):
        if m.lisible:
            cercle(m, (0, y, 0), r, t, c, LAITON, n, frontal=False, pans=m.echelle(8, 6, 4))
    # Les languettes sur la coupe prolongent les cannelures. Le verre
    # laiteux est fermé également par-dessous, visible depuis le banc.
    tour(
        m,
        (0, 0, 0),
        [
            (25.661, 1.746),
            (25.917, 2.251),
            (26.063, 2.882),
            (26.379, 3.012),
            (26.816, 2.823),
            (27.142, 2.377),
            (27.293, 0.812),
        ],
        BRONZE,
        LAITON,
        n,
        boucher=True,
    )
    m.boule((0, 28.207, 0), (2.271, 2.816, 2.271), "ffe4b2", FEU, n, m.echelle(14, 10, 7))
    tour(
        m,
        (0, 0, 0),
        [
            (30.067, 1.526),
            (30.334, 1.379),
            (30.876, 0.674),
            (31.592, 0.387),
            (31.773, 0.571),
            (32.147, 0.389),
            (33.976, 0.021),
        ],
        OR,
        LAITON,
        n,
    )
    for j in range(10):
        a = tau * j / 10
        with m.repere(a=a):
            m.courbe(
                [
                    (0, 26.239, 2.971),
                    (0, 26.764, 2.893),
                    (0, 27.57, 2.463),
                    (0, 28.721, 2.263),
                    (0, 29.52, 2.118),
                    (0, 30.29, 1.431),
                    (0, 30.748, 0.669),
                ],
                [0.219, 0.186, 0.157, 0.129, 0.071, 0.077, 0.113],
                "8b6348",
                LAITON,
                m.echelle(7, 5, 4),
                lisser=True,
            )
            if m.lisible:
                m.fut((0, 26.357, 2.873), (0, 28.116, 3.493), 0.164, 0.012, OR_PALE, LAITON, 6)
                m.courbe(
                    [
                        (0, 4.542, 2.085),
                        (0, 8.314, 1.832),
                        (0, 13.61, 1.539),
                        (0, 18.963, 1.212),
                        (0, 23.33, 0.912),
                    ],
                    [0.057, 0.052, 0.044, 0.036, 0.027],
                    BRUN,
                    LAITON,
                    5,
                )
                m.disque(0, 0.881, 2.29, 0.221, PATINE, ÉMAIL, 12, 0.092)
                if m.pres:
                    cercle(m, (0, 0.881, 2.326), 0.227, 0.034, OR_PALE, n=14, pans=5)
                    m.disque(0, 0.881, 2.372, 0.081, OR_PALE, LAITON, 8, 0.029)
