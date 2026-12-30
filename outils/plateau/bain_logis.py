"""Bain du logis oriental de Tolbana. Origine au niveau du plancher haut."""

from math import sin, cos, tau, pi, sqrt
from maillage import GRÈS, FER, LAITON, ÉMAIL, CUIVRE, FEU, TERRE
from mobilier_interieur import (
    CHENE,
    NOYER,
    BRONZE,
    OR,
    FER_NOIR,
    LIN,
    lame,
    rang,
    vase,
    carpette,
    pietement,
    coffre,
    cierge,
    etagere,
)
from charpente_logis import CENDRE, PIERRE, retombe, suspension
from interieurs_001_blender import losange
from objets_logis import glace, linge, panier
from profils import tour, cercle

XC, ZC = -10.64, -2.131
EMAIL = "ebead8"
CELADON = "31746b"
CUIVRE_ROSE = "b86839"
BLEU = "2a4860"
FONTE = "443333"


def coque(m):
    """Le galbe remonte aux deux extrémités. L'or et l'engobe suivent la lèvre."""
    n = 72

    def cercle_bain(a, y, r, levee=0.0):
        s, t = cos(a), sin(a)
        # Extrémités plus pleines qu'une ellipse, débordement à l'est.
        return (r * s, y + levee * s**6 * (0.61 - 0.37 * s), 0.558 * r * t * (1 + 0.283 * s * s))

    profil = [
        (0.018, 0.629, 0, "5a5245", GRÈS),
        (0.057, 0.694, 0, "746352", GRÈS),
        (0.076, 0.701, 0, BRONZE, LAITON),
        (0.116, 0.73, 0, CELADON, ÉMAIL),
        (0.171, 0.803, 0.009, EMAIL, ÉMAIL),
        (0.289, 0.876, 0.021, EMAIL, ÉMAIL),
        (0.451, 0.938, 0.083, EMAIL, ÉMAIL),
        (0.511, 0.952, 0.158, CELADON, ÉMAIL),
        (0.54, 0.959, 0.181, CELADON, ÉMAIL),
        (0.551, 0.962, 0.193, OR, LAITON),
        (0.587, 0.967, 0.204, EMAIL, ÉMAIL),
        (0.596, 0.993, 0.211, CELADON, ÉMAIL),
        (0.613, 1.01, 0.213, EMAIL, ÉMAIL),
        (0.648, 1.012, 0.227, EMAIL, ÉMAIL),
        (0.666, 1.0, 0.232, LIN, ÉMAIL),
        (0.671, 0.957, 0.233, LIN, ÉMAIL),
        (0.66, 0.919, 0.227, CELADON, ÉMAIL),
        (0.634, 0.903, 0.212, EMAIL, ÉMAIL),
        (0.483, 0.864, 0.107, "b7c8b3", ÉMAIL),
        (0.276, 0.797, 0.025, "abbfac", ÉMAIL),
        (0.186, 0.701, 0.006, "849e91", ÉMAIL),
        (0.149, 0.598, 0.0, "788b79", ÉMAIL),
        (0.141, 0.136, 0, "799285", ÉMAIL),
    ]

    def pt(i, j):
        a = i * tau / n
        y, r, l, *_ = profil[j]
        p = cercle_bain(a, y, r, l)
        if cos(a) > 0.948 and 7 <= j <= 18:
            return (
                p[0],
                p[1] - 0.111 * min(1.0, (cos(a) - 0.948) * 30) * min(1.0, (j - 7) * 0.22, (18 - j) * 0.27),
                p[2],
            )
        return p

    for i in range(n):
        for j in range(len(profil) - 1):
            m.face([pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)], *profil[j][3:])
        m.face([pt(i, len(profil) - 1), pt(i + 1, len(profil) - 1), (0, 0.14, 0)], "809d8a", ÉMAIL)
    for i in range(32):
        a = i * tau / 32
        if cos(a) > 0.955:
            continue
        x, y, z = cercle_bain(a, 0.537, 0.964, 0.187)
        m.boule((x, y, z), (0.009, 0.013, 0.01), OR, LAITON, 6, 3)
    for u, v in [(0.0, 0.117), (pi, 0.199)]:
        for i in (-1, 1):
            a = u + i * 0.672
            x, y, z = cercle_bain(a, 0.437, 0.957, 0.083)
            m.boule((x, y, z), (0.037, 0.038, 0.046), BRONZE, LAITON, 9, 6)
            m.courbe(
                [
                    (x, y, z),
                    (x + 0.043 * cos(a), y + 0.128, z + 0.046 * sin(a)),
                    (x + 0.086 * cos(a), y + 0.189, z + 0.066 * sin(a)),
                    (x + 0.117 * cos(a), y + 0.221, z + 0.039 * sin(a)),
                ],
                0.014,
                OR,
                LAITON,
                8,
            )
    tour(m, (0.334, 0.138, 0.0), [(0, 0.047), (0.017, 0.046), (0.019, 0.032)], BRONZE, LAITON, 18, boucher=True)
    for i in range(-2, 3):
        m.bloc((0.334, 0.158, 0.009 * i), (0.052 - 0.009 * abs(i), 0.006, 0.004), FER_NOIR, FER)


def arrivee(m):
    """Eau à gueule de dauphin, console de brique, cuivre repoussé et double collerette."""
    with m.repere(-11.882, 1.313, ZC, -pi * 0.5):
        for r, z, t in [
            (0.443, 0.014, BLEU),
            (0.419, 0.041, BRONZE),
            (0.359, 0.067, CELADON),
            (0.286, 0.082, FONTE),
        ]:
            m.disque(0, 0, z, r, t, ÉMAIL if t in (BLEU, CELADON) else LAITON, 32, 0.043)
        for i in range(18):
            a = i * tau / 18
            m.boule((0.392 * cos(a), 0.392 * sin(a), 0.091), (0.019, 0.019, 0.022), OR, LAITON)
        for s in (-1, 1):
            for i in range(4):
                t = i * 0.087
                m.face(
                    [
                        (0, 0.027, 0.154),
                        (s * (0.166 + t * 0.47), -0.243 + t, 0.116),
                        (s * (0.427 - t * 0.214), -0.145 + t, 0.153),
                        (s * 0.261, -0.075 + t, 0.205),
                    ],
                    "96502d" if i % 2 else "ce9351",
                    CUIVRE,
                )
            m.courbe(
                [
                    (s * 0.066, 0.211, 0.119),
                    (s * 0.231, 0.327, 0.133),
                    (s * 0.299, 0.153, 0.177),
                    (s * 0.235, 0.097, 0.225),
                ],
                0.019,
                OR,
                LAITON,
                7,
            )
        m.boule((0, 0.073, 0.221), (0.174, 0.157, 0.266), CUIVRE_ROSE, CUIVRE, 23, 11)
        m.courbe(
            [
                (0, 0.061, 0.291),
                (0, 0.124, 0.395),
                (0, 0.137, 0.522),
                (0, 0.086, 0.601),
                (0, -0.021, 0.651),
                (0, -0.133, 0.656),
            ],
            [0.142, 0.114, 0.081, 0.072, 0.054, 0.062],
            CUIVRE_ROSE,
            CUIVRE,
            15,
            lisser=True,
        )
        for s in (-1, 1):
            # Ouïes en éventail et retours du sourcil en métal repoussé.
            for i in range(4):
                t = 0.052 + i * 0.0271
                m.courbe(
                    [
                        (s * 0.038, 0.177, 0.106 + t),
                        (s * 0.121, 0.184 - t * 0.17, 0.101 + t),
                        (s * 0.157, 0.087, 0.104 + t),
                        (s * 0.155, 0.009, 0.101 + t),
                        (s * 0.102, -0.043, 0.093 + t),
                    ],
                    0.0077,
                    OR if i % 2 else BRONZE,
                    LAITON,
                    7,
                    lisser=True,
                )
            m.courbe(
                [
                    (s * 0.082, 0.182, 0.194),
                    (s * 0.149, 0.196, 0.279),
                    (s * 0.154, 0.175, 0.369),
                    (s * 0.121, 0.129, 0.428),
                ],
                [0.011, 0.018, 0.014, 0.005],
                OR,
                LAITON,
                8,
                lisser=True,
            )
            m.boule((s * 0.139, 0.129, 0.333), (0.041, 0.038, 0.054), OR, LAITON, 15, 7)
            m.boule((s * 0.169, 0.131, 0.348), (0.017, 0.024, 0.032), BLEU, ÉMAIL, 16, 7)
            m.boule((s * 0.183, 0.137, 0.351), (0.006, 0.011, 0.014), FONTE, FER, 10, 5)
            m.boule((s * 0.189, 0.141, 0.355), (0.002, 0.003, 0.003), EMAIL, ÉMAIL, 8, 4)
            m.courbe(
                [
                    (s * 0.136, 0.114, 0.384),
                    (s * 0.117, 0.131, 0.423),
                    (s * 0.085, 0.129, 0.496),
                    (s * 0.066, 0.078, 0.587),
                    (s * 0.048, 0.003, 0.642),
                ],
                0.0066,
                BRONZE,
                LAITON,
                7,
                lisser=True,
            )
            m.courbe(
                [(s * 0.112, 0.063, 0.323), (s * 0.132, 0.009, 0.222), (s * 0.135, -0.081, 0.167)],
                0.014,
                OR,
                LAITON,
                7,
            )
            m.fut((s * 0.318, -0.312, 0), (s * 0.318, -0.312, 0.219), 0.043, 0.044, BRONZE, LAITON, 12)
            cercle(m, (s * 0.318, -0.312, 0.212), 0.099, 0.015, OR, LAITON, 14)
            for i in range(3):
                a = tau * i / 3
                rang(
                    m,
                    (s * 0.318, -0.312, 0.214),
                    (s * 0.318 + 0.094 * sin(a), -0.312 + 0.094 * cos(a), 0.214),
                    0.012,
                    BRONZE,
                    LAITON,
                    6,
                )
        for i in range(5):
            z = 0.308 + 0.046 * i
            h = (0.228, 0.231, 0.239, 0.233, 0.212)[i]
            w = (0.047, 0.042, 0.034, 0.027, 0.014)[i]
            m.courbe([(-w, h - 0.014, z), (0, h + 0.006, z + 0.016), (w, h - 0.014, z)], 0.005, OR, LAITON, 7)
        tour(
            m,
            (0, -0.146, 0.656),
            [(0, 0.067), (0.012, 0.073), (0.023, 0.071), (0.035, 0.056)],
            OR,
            LAITON,
            18,
            boucher=True,
        )
        m.fut((0, -0.151, 0.656), (0, -0.14, 0.656), 0.051, 0.051, FER_NOIR, FER, 16)


def eau(m):
    # Le bord suit la céramique. La turbulence s'amortit vers les pieds.
    for j in range(15):
        for i in range(64):

            def surface(k, l):
                a = l * tau / 64
                r = k / 15
                s = cos(a)
                w = 0.907 - 0.032 * (1.0 - s) / 2 + 0.143 * max(0.0, (s - 0.941) / 0.059)
                return (
                    w * r * s,
                    0.604 + 0.0017 * sin(2 * a + r * 3),
                    w * r * 0.558 * sin(a) * (1 + 0.283 * s * s),
                )

            if j:
                m.face(
                    [surface(j, i), surface(j + 1, i), surface(j + 1, i + 1), surface(j, i + 1)], "86c8c0", TERRE
                )
            else:
                m.face([(0, 0.604, 0), surface(1, i), surface(1, i + 1)], "83beba", TERRE)
    for j in range(24):
        t = j / 24

        def fil(i, q):
            a = i * tau / 22
            r = 0.0174 + 0.022 * sqrt(max(0, 1.0 - q)) + 0.0042 * sin(a * 3 + 12 * q) + 0.006 * sin(q * 2.07)
            return (-0.586 + sin(a) * r + 0.032 * q, 1.166 - 0.593 * q, cos(a) * r)

        for i in range(22):
            m.face([fil(i, t), fil(i + 1, t), fil(i + 1, t + 1 / 24), fil(i, t + 1 / 24)], "9fcdbf", ÉMAIL)
    for i in range(114):
        r = m.r.uniform(0.018, 0.154)
        a = i * 2.399
        s = m.r.uniform(0.002, 0.013)
        m.boule(
            (-0.557 + r * sin(a), 0.608 + m.r.uniform(0.0, 0.011) + 0.041 * (i % 13 == 0), r * cos(a)),
            (s, 0.805 * s, s),
            "fbfceb",
            FEU,
            6,
            3,
        )
    # Déversoir étroit sur la lèvre est, puis filet vers le siphon.
    for i in range(13):
        a = (i - 6) * 0.011
        m.courbe(
            [
                (0.913, 0.611, a),
                (1.033, 0.61, a),
                (1.091, 0.592, a),
                (1.131, 0.513, a),
                (1.162, 0.394, a),
                (1.194, 0.164, a),
                (1.206, 0.024, a),
            ],
            [0.012, 0.011, 0.009, 0.011, 0.007, 0.006, 0.004],
            "a8d7cb",
            ÉMAIL,
            5,
        )
    for i in range(31):
        a = i * 2.4
        m.boule(
            (1.204 + 0.051 * sin(a), 0.027 + 0.026 * cos(i * 7.9), 0.088 * cos(a)),
            (0.008, 0.011, 0.013),
            LIN,
            FEU,
            5,
            3,
        )


def bain(d, y):
    # Deux moitiés de la salle. Retourner les carreaux autour de la grille sans fente vers l'étage bas.
    m = d.lot("PierreBain")
    e = d.lot("Emaux", "Mobilier")
    u = d.lot("EauLogis", "Eau")
    d.plan["eau"] = [XC - 0.556, ZC]
    d.repere("Lingerie", -8.52, -5.798, y)
    d.repere("Bain", -9.261, -2.797, y)
    with m.repere(0, y, 0), e.repere(0, y, 0), u.repere(0, y, 0):
        with m.repere(-11.998, 0, -2.651, -pi * 0.5):
            for i in range(16):
                offset = 0.228 if i % 2 == 0 else 0.0
                for j in range(-3, 4):
                    a = max(-1.286, j * 0.462 - 0.229 + offset)
                    b = min(1.283, j * 0.462 + 0.226 + offset)
                    if b - a > 0.017:
                        m.taille_douce(
                            ((a + b) * 0.5, 0.099 + i * 0.194, 0.043),
                            (b - a, 0.189, 0.122),
                            m.r.choice(("92523a", "8c4232", "b4603d", "944732", "9f4f32")),
                            GRÈS,
                            coupe=0.012,
                        )
            for s in (-1, 1):
                m.bloc((s * 1.301, 1.595, 0.087), (0.117, 3.211, 0.219), PIERRE, GRÈS)
                for j in range(8):
                    losange(m, s * 1.301, 0.21 + j * 0.376, 0.191, 0.067, 0.117, CELADON, ÉMAIL, 0.024)
        with e.repere(XC, 0, ZC):
            coque(e)
        with u.repere(XC, 0, ZC):
            eau(u)
        arrivee(e)
        for sign in (-1, 1):
            for i in range(13):
                a = (i + 0.5) * pi / 13
                e.bloc(
                    (XC + 0.13 * i - 0.518, 0.004, ZC + sign * 0.99),
                    (0.119, 0.012, 0.075),
                    CELADON if i % 2 == 0 else BRONZE,
                    ÉMAIL,
                )
            e.bloc((XC + 1.215, 0.009, ZC + sign * 0.138), (0.316, 0.029, 0.037), CENDRE, GRÈS)
        e.bloc((XC + 1.215, 0.006, ZC), (0.326, 0.027, 0.265), FONTE, FER)
        for i in range(-5, 6):
            e.bloc((XC + 1.212 + 0.029 * i, 0.029, ZC), (0.014, 0.019, 0.258), BRONZE, LAITON)
        for i in range(9):
            e.bloc((XC + 1.201, 0.018, -2.386 - i * 0.143), (0.072, 0.014, 0.134), CELADON, ÉMAIL)
        for i in range(21):
            x = -11.914 + i * 0.308
            m.bloc((x, 0.013, -3.734), (0.303, 0.027, 0.138), CELADON if i % 2 else "b08358", ÉMAIL)
            m.bloc((x, 0.021, -3.734), (0.211, 0.018, 0.062), LIN, ÉMAIL)
        # Flacons de baume, draps, brosse et chauffe-serviettes.
        with e.repere(-10.642, 0, -0.523):
            pietement(e, 2.658, 0.461, 0.653, CHENE)
            for i in (-1, 1):
                for j in range(3):
                    vase(
                        e,
                        i * (0.56 + 0.232 * j),
                        0.659,
                        0.031,
                        0.217 + 0.028 * (j + i),
                        ("98443c", "577366", "fff1c8")[j],
                        anse=j == 0,
                        n=13,
                    )
        with e.repere(-10.667, 0.658, -0.528):
            linge(e, 0.586, 0.337, 4)
        with e.repere(-7.431, 1.716, -0.201, pi):
            glace(e, 1.322, 1.021)
            lame(e, (0, -0.601, 0.168), (1.561, 0.117, 0.444), NOYER)
            vase(e, 0.511, -0.541, 0.149, 0.27, CELADON)
            cierge(e, -0.511, -0.541, 0.175, 0.269)
            cierge(e, -0.314, -0.541, 0.178, 0.211)
        with e.repere(-10.652, 0, -6.937):
            etagere(e, 2.063, h=2.451, rayons=4, stock="officine")
        with e.repere(-8.297, 0, -6.882):
            coffre(e, 1.692, 0.738, 0.679, CHENE)
            with e.repere(y=0.754):
                linge(e, 0.616, 0.329, 3)
        with e.repere(-6.516, 0, -6.911):
            panier(e, 0.561, 0.398, charge="linge")
        with e.repere(-11.729, 0, -5.283, -pi * 0.5):
            pietement(e, 1.831, 0.474, 0.509, NOYER)
            with e.repere(x=-0.338, y=0.516):
                linge(e, 0.596, 0.399, 4)
            vase(e, 0.59, 0.518, 0.026, 0.441, CELADON, anse=True)
            rang(e, (-1.0, 2.273, 0.043), (1.0, 2.273, 0.043), 0.033, BRONZE, LAITON, 11)
            for i in (-1, 0, 1):
                retombe(e, i * 0.612, 0.987, 0.577, 1.272, ("c9a458", "cfc09e", "a15841")[i + 1], 1, passe=0.056)
        carpette(e, -8.697, 0.002, -5.257, 4.718, 2.568, "456d66", "dba963")
    for x, z, w, h, t in [
        (XC, ZC, 1.969, 0.717, 1.169),
        (-10.642, -0.523, 2.68, 0.74, 0.538),
        (-7.45, -0.341, 1.42, 1.127, 0.356),
        (-10.652, -6.937, 2.086, 2.45, 0.52),
        (-8.297, -6.882, 1.719, 0.798, 0.703),
        (-6.516, -6.911, 0.818, 0.869, 0.793),
        (-11.729, -5.283, 0.497, 0.698, 1.84),
    ]:
        d.bloc((x, y + h * 0.5, z), (w, h, t))
    d.lumiere((-10.812, y + 1.73, -1.343), "ffe2ab", 4.174, 1.452)
    d.lumiere((-9.882, y + 1.516, -2.631), "86d4cd", 2.844, 0.616)
    suspension(d, -8.584, -5.377, y + 2.812, y + 4.621, teinte="ffbd6d", niveau=1.692)
