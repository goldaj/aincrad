"""Petites fabriques en retrait de l'avenue. L'atelier ouvre sur sa cour."""

from math import pi, cos, sin
from bati_formes import ASSISE, FER_NOIR
from maillage import PATE, BOIS, BLOC, CHAUX, GRÈS, ÉMAIL, LAITON, FER, TUILE, melange


def travée(m, x, y, z, l, h, huis, peinture, cintre):
    """Le dormant reste lisible de biais. Le reflet reste derrière les petits bois."""

    def plat(px, py, pz, large, haut, c, matiere):
        m.panneau((px, py, z + pz), (large, 0.0, 0.0), (0.0, haut, 0.0), c, matiere)

    fond = "353c47" if not huis else "543429"
    plat(x, y, 0.008, l + 0.25, h + 0.2, "857565", GRÈS)
    plat(x, y, 0.021, l, h, fond, BOIS if huis else ÉMAIL)
    if not m.pres:
        return
    verre = "577477" if not huis else "79503b"
    teinte = "dfcea9"
    pourtour = h * 0.5
    for s in (-1, 1):
        m.bloc((x + s * (l * 0.5 + 0.068), y, z + 0.066), (0.135, h + 0.09, 0.15), teinte, GRÈS)
        if not huis:
            plat(x + s * l * 0.23, y + 0.052, 0.035, l * 0.422, h - 0.231, verre, ÉMAIL)
            if peinture:
                u = x + s * (l * 0.82 + 0.12)
                m.bloc((u, y, z + 0.064), (0.53 * l, h, 0.102), peinture, BOIS)
                for k in (-1, 1):
                    m.bloc((u, y + k * h * 0.351, z + 0.131), (0.49 * l, 0.07, 0.037), "635246", FER)
                for k in (-1, 0, 1):
                    plat(u, y + k * 0.179, 0.117, 0.42 * l, 0.07, melange(peinture, 0.624), BOIS)
        else:
            for j in range(3):
                u = x + s * (l * (j + 0.5) / 6)
                plat(u, y, 0.035, l / 6 - 0.02, h * 0.944, verre, BOIS)
            for k in (-1, 1):
                m.bloc(
                    (x + s * l * 0.247, y + k * h * 0.337, z + 0.054), (l * 0.455, 0.088, 0.054), "352c29", FER
                )
            m.boule((x + s * 0.21, y - 0.24, z + 0.094), (0.071, 0.061, 0.071), "bc8959", LAITON, 6, 3)
    if not huis:
        m.bloc((x, y, z + 0.057), (0.064, h, 0.066), "56493c", BOIS)
        for i in (-1, 1):
            m.bloc((x, y + i * h * 0.148, z + 0.065), (l, 0.065, 0.067), "403739", BOIS)
    m.bloc((x, y - pourtour - 0.064, z + 0.104), (l + 0.49, 0.171, 0.282), teinte, GRÈS)
    m.bloc((x, y + pourtour + 0.049, z + 0.091), (l + 0.399, 0.123, 0.234), teinte, GRÈS)
    if cintre:
        m.arc(x, y + pourtour + 0.113, z + 0.08, l * 0.5, 0.135, 0.188, teinte, GRÈS, ovale=0.49, segments=12)


def toit(m, v, h, terre, enduit, bois):
    # Le jour entre les acrotères marque le bord clair depuis le lac.
    m.bloc((0, h + 0.033, 0), (10.0, 0.293, 7.0), "e5d7bd", GRÈS)
    terrasse = ("d7cdb5", "ece8d9", "d1cabb", "b86b55", "ede1c5", "e1dac6")[v]
    m.bloc((0, h + 0.196, 0), (9.42, 0.09, 6.42), terrasse, TUILE if v == 3 else GRÈS, dessous=False)
    if m.lisible:
        for s in (-1, 1):
            m.bloc((s * 4.841, h + 0.321, 0), (0.29, 0.375, 6.44), "e1d5bc", GRÈS)
            m.bloc((0, h + 0.321, s * 3.351), (9.98, 0.375, 0.275), "ece2cf", GRÈS)
    if v in (1, 3, 5):
        cx = 2.14 if v != 3 else -1.99
        m.bloc((cx, h + 1.195, -1.34), (3.717, 2.13, 2.66), enduit, BLOC)
        m.bloc(
            (cx, h + 2.323, -1.34),
            (4.211, 0.219, 3.124),
            terre if v == 5 else "d3c4a4",
            TUILE if v == 5 else GRÈS,
        )
        if m.lisible:
            travée(m, cx, h + 1.132, -0.01, 1.171, 1.693, True, None, False)
    if v in (0, 2, 4, 5):
        a, b = (-3.61, -1.675) if v in (0, 5) else (2.79, 1.53)
        m.bloc((a, h + 0.92, b), (0.911, 1.536, 0.801), enduit, BLOC)
        m.bloc((a, h + 1.744, b), (1.095, 0.177, 0.99), terre, GRÈS)
        if m.pres:
            for i in (-1, 1):
                m.fut(
                    (a + i * 0.223, h + 1.812, b), (a + i * 0.223, h + 2.193, b), 0.158, 0.136, terre, TUILE, 8
                )
    if m.lisible and v in (1, 2, 4):
        for x in (-3.99, -0.697):
            for z in (-1.84, 1.939):
                m.bloc((x, h + 1.377, z), (0.14, 2.37, 0.14), bois, BOIS)
            m.bloc((x, h + 2.601, 0.04), (0.175, 0.18, 4.55), bois, BOIS)
        for k in range(8):
            m.bloc((-2.37, h + 2.733, k * 0.577 - 1.947), (3.967, 0.107, 0.223), bois, BOIS)


def auvent(m):
    """Galerie haute. Deux hauteurs d'attache et trois profondeurs par façade.

    Pièces de charpente à faux aplomb dans le plan des consoles. Aucun
    poteau ne descend sur la chaussée. Un larmier arrête le ruissellement.
    """
    num = int(m.code.removeprefix("Saillie"))
    lat, long = num % 6 >= 3, num % 3
    x = 5.305 if lat else 8.485
    z = 8.32 if lat else 5.12
    d = (5.14, 3.19, 1.97)[long]
    haut = num >= 6
    base = 9.496 if haut else 6.615
    bois, ombre, bois_clair = ("6d4730", "3e3033", "9e7654")
    lauze = "91887c" if haut else "ada295"
    chapeau = ("f1e7ce", "d7d4be", "e3daca")[long]
    terre = haut and (long == 1 or (lat and long == 2))
    if terre:
        chapeau = "b66241"
        lauze = "793b31"
    with m.repere(0, base, z):
        # Un léger fruit dans le glacis dévie la pluie vers le larmier.
        m.bloc((0, -0.013, 0.5 * d - 0.052), (2 * x, 0.235, d + 0.095), lauze, GRÈS)
        m.bloc(
            (0, 0.109, 0.5 * d),
            (2 * x - 0.094, 0.113, d - 0.05),
            chapeau,
            TUILE if terre else GRÈS,
            dessous=False,
        )
        m.bloc((0, -0.197, d - 0.234), (2 * x - 0.238, 0.232, 0.267), bois, BOIS)
        if not m.lisible:
            return
        m.bloc((0, -0.073, d - 0.046), (2 * x, 0.12, 0.08), bois_clair, BOIS)
        m.bloc((0, -0.352, d - 0.197), (2 * x - 0.297, 0.084, 0.173), ombre, BOIS)
        pas = 4 if lat else 6
        for rang in range(pas + 1):
            u = (x - 0.445) * (2.0 * rang / pas - 1.0)
            m.bloc((u, -0.219, d * 0.456), (0.183, 0.251, d * 0.93), bois, BOIS)
            m.bloc((u, -0.866, 0.137), (0.23, 1.452, 0.571), bois, BOIS)
            m.poutre((u, -1.47, 0.292), (u, -0.248, d * 0.84), 0.166, bois, BOIS, 0.18)
            if not m.pres:
                continue
            for y in (-1.382, -0.502):
                m.bloc((u, y, 0.222), (0.295, 0.121, 0.46), FER_NOIR, FER)
                m.boule((u, y, 0.457), (0.051, 0.051, 0.041), "c9a175", LAITON, 6, 3)
            if long != 2:
                m.poutre((u, -0.886, 0.42), (u, -0.221, d * 0.437), 0.118, bois_clair, BOIS, 0.123)
                m.bloc((u, -0.55, d * 0.415), (0.087, 0.602, 0.119), bois_clair, BOIS)
            m.bloc((u, -0.412, d - 0.23), (0.232, 0.173, 0.349), bois_clair, BOIS)
        if m.pres:
            for j in range(1, int(d / 0.337)):
                t = j * 0.339
                m.bloc((0, 0.178, t), (2 * x - 0.156, 0.03, 0.046), lauze, TUILE if terre else GRÈS)
            for s in (-1, 1):
                m.bloc((s * (x - 0.077), 0.084, d * 0.5), (0.112, 0.289, d - 0.038), chapeau, GRÈS)
            if not terre:
                for j in range(1, int(x * 1.52)):
                    m.bloc((-x + j * 1.298, 0.169, d * 0.499), (0.031, 0.01, d - 0.091), lauze, GRÈS)
            m.fut(
                (-x + 0.207, -0.232, d - 0.084), (x - 0.207, -0.232, d - 0.084), 0.078, 0.078, FER_NOIR, FER, 8
            )
            for i in range(-pas, pas + 1):
                u = i * (x - 0.427) / pas
                m.bloc((u, -0.22, d - 0.086), (0.066, 0.197, 0.159), "956b44", LAITON)


def enseigne(m, x, z, v, c):
    """Marquise en berceau et enseigne de métier au-dessus d'un seuil praticable."""
    a = (1.197, 1.31, 1.236, 1.225, 1.319, 1.212)[v]
    ton = ("b35737", "886642", "52786c", "9a4140", "33637b", "956036")[v]
    metal = "e3b15d"
    if not m.pres:
        m.bloc((x, 3.396, z + 0.547), (a * 2.0, 0.225, 1.126), ton, BOIS)
        return
    with m.repere(x, 0.0, z):
        for j in range(10):
            u = (j / 5.0 - 1.0) * a
            t = u + a * 0.2

            def clef(q, w):
                return (q, 3.707 - 0.391 * (q / a) ** 2 - 0.091 * w, w)

            face = "e6ce9a" if j in (1, 8) else ton
            m.face([clef(u, 0.128), clef(u, 1.224), clef(t, 1.224), clef(t, 0.128)], face, BOIS)
            m.face(
                [
                    (u, clef(u, 1.224)[1] - 0.034, 1.224),
                    (t, clef(t, 1.224)[1] - 0.034, 1.224),
                    (t, clef(t, 0.128)[1] - 0.034, 0.128),
                    (u, clef(u, 0.128)[1] - 0.034, 0.128),
                ],
                "67442f",
                BOIS,
            )
            m.poutre(clef(u, 1.224), clef(t, 1.224), 0.105, "69452d", BOIS, 0.11)
            m.poutre(clef(u, 1.281), clef(t, 1.281), 0.047, metal, LAITON, 0.03)
        for q in (-a, a):
            m.poutre((q, 3.293, 0.162), (q, 3.168, 1.291), 0.143, "593a2c", BOIS, 0.163)
            m.poutre((q, 2.677, 0.151), (q, 3.172, 0.994), 0.082, "895236", BOIS, 0.127)
            m.bloc((q, 2.856, 0.104), (0.204, 0.738, 0.252), "654231", BOIS)
            m.boule((q, 3.203, 1.288), (0.127, 0.14, 0.132), metal, LAITON, 8, 4)
        for u in (-0.277, 0.277):
            m.fut((u, 3.579, 1.241), (u, 3.039, 1.241), 0.019, 0.019, metal, FER, 6)
        m.disque(0, 3.203, 1.236, 0.426, "553920", BOIS, 24, 0.094)
        m.disque(0, 3.203, 1.291, 0.384, metal, LAITON, 24, 0.041)
        m.disque(0, 3.203, 1.319, 0.342, c, ÉMAIL, 24, 0.027)
        # Chaque atelier se repère à son ornement, même dans une ruelle sombre.
        for j in range(4 + v):
            angle = 2 * pi * j / (4 + v)
            m.poutre(
                (0, 3.203, 1.349),
                (0.243 * cos(angle), 3.203 + 0.18 * sin(angle), 1.349),
                0.048,
                metal,
                LAITON,
                0.025,
            )
        m.boule((0, 3.203, 1.382), (0.127, 0.118, 0.074), "ffecad", LAITON, 8, 4)


def jardiniere(m, x, y, z, c, v):
    """Grès, bandeaux encastrés et petites ombelles en alternance."""
    fleur = ("d98d97", "fff4d7", "c073a8", "f1bb53", "f5b5b4", "fff2bd")[v]
    with m.repere(x, y - 0.852, z + 0.341):
        m.bloc((0, -0.093, 0), (1.489, 0.278, 0.476), "b9674e", TUILE)
        for y in (-0.191, 0.046):
            m.bloc((0, y, 0), (1.593, 0.054, 0.507), c, GRÈS)
        for u in (-0.555, 0.555):
            m.poutre((u, -0.527, -0.321), (u, -0.201, 0.171), 0.087, FER_NOIR, FER, 0.097)
        for j in range(9):
            u = (j - 4) * 0.154
            t = m.r.uniform(0.045, 0.191)
            m.boule((u, 0.103, 0.081), (0.204, 0.15, 0.23), ("57762e", "295038", "6e8d39")[j % 3], PATE, 6, 3)
            for k in range(2):
                m.boule(
                    (u + m.r.uniform(-0.094, 0.088), 0.187 + t * (1.0 - k), 0.091 + 0.167 * k),
                    (0.067, 0.064, 0.067),
                    fleur,
                    PATE,
                    5,
                    3,
                )


def atelier(m):
    if m.code.startswith("Saillie"):
        auvent(m)
        return
    v = int(m.code.removeprefix("Logette"))
    n = 3 if v in (0, 2, 3, 4) else 2
    h = 10.871 if n == 3 else 7.539
    ton = ("dbbd96", "cfcab8", "dfceb3", "c9b29d", "e1dabc", "d9a77b")[v]
    peinture = ("356257", "526871", "6d574a", "85383a", "4d6358", "835036")[v]
    terre, bois = "ae5744", "634236"
    m.bloc((0, (h - 1.21) * 0.5, 0), (9.328, h + 1.21, 6.304), ton, CHAUX)
    toit(m, v, h, terre, ton, bois)
    if not m.lisible:
        return
    m.bloc((0, -0.243, 0), (9.546, 1.409, 6.492), ASSISE, BLOC)
    for k in range(1, n):
        m.bloc((0, 0.738 + 3.311 * k, 0), (9.581, 0.217, 6.542), "c3ad90", GRÈS)
    for i in range(4):
        with m.repere(a=pi * 0.5 * i):
            z = 4.664 if i % 2 else 3.152
            cols = (-1.566, 1.566) if i % 2 else (-3.007, 0.0, 3.007)
            for j in range(n):
                for k, x in enumerate(cols):
                    porte = i == 0 and j == 0 and k == (1, 0, 2, 1, 1, 2)[v]
                    y = (1.34 if porte else 2.013) if j == 0 else 2.31 + j * 3.287
                    teinte = peinture if j and (v + j + i + k) % 3 else None
                    travée(
                        m,
                        x,
                        y,
                        z,
                        1.846 if porte else 1.235,
                        2.877 if porte else 1.59,
                        porte,
                        teinte,
                        j == 0 and i in (0, 2),
                    )
                    if porte:
                        enseigne(m, x, z, v, peinture)
                    elif m.pres and i == 0 and j == 1 and k != (v + 1) % 3:
                        jardiniere(m, x, y, z, peinture, v)
                    if m.pres and j == 0 and not porte and i in (0, 2):
                        for s in (-1, 1):
                            m.poutre(
                                (x - 0.576, y + 0.617 * s, z + 0.088),
                                (x, y, z + 0.088),
                                0.032,
                                "8f7246",
                                LAITON,
                                0.048,
                            )
                            m.poutre(
                                (x + 0.576, y + 0.617 * s, z + 0.088),
                                (x, y, z + 0.088),
                                0.032,
                                "8f7246",
                                LAITON,
                                0.048,
                            )
                    if porte and m.pres:
                        m.lanterne(x - 0.947, 2.683, z + 0.231, 0.622)
            if m.pres:
                for s in (-1, 1):
                    x = s * (2.956 if i % 2 else 4.469)
                    m.bloc((x, h * 0.5, z + 0.02), (0.338, h, 0.139), "d6c3a6", GRÈS)
                    for j in range(5):
                        m.bloc((x, 0.532 + j * 0.687, z + 0.112), (0.391, 0.573, 0.092), "bfa687", BLOC)
                if i % 2 == 0:
                    m.fut(
                        (4.083, 0.062, z + 0.111), (4.083, h - 0.124, z + 0.111), 0.065, 0.065, FER_NOIR, FER, 6
                    )
                    for j in range(3):
                        m.bloc((4.083, 0.711 + j * 3.18, z + 0.111), (0.215, 0.082, 0.201), bois, FER)
