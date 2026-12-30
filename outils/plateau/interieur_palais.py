"""Le hall public du palais de Fer Noir. Construction autonome, aucun bâtiment de surface déplacé."""

from math import cos, sin, pi, tau

from interieurs_001_blender import Interieur, cercle, cadre, profil, losange, flamme
from maillage import FER, LAITON, PLEIN, LAMPE, VITRE, GRAVURE, ARDOISE, ÉMAIL, X, Y, V

ENCRE = "233247"
ANCIEN = "37495c"
FER_BLEU = "516a83"
ARETE = "7e98ae"
OMBRE = "182538"
OR = "b49468"
DORURE = "e8cc92"
BLANC = "a5eaff"
CIEL = "78cfed"
AMBRE = "efaf6e"


def sceau(o, x, y, z, r, *, sombre=False, rayons=8):
    """Soleil creux aux deux croissants, quincaillerie du hall et du portail."""
    metal = ARETE if sombre else OR
    o.disque(x, y, z, r * 1.03, OMBRE, FER, 36, h=0.075)
    for k, j, c in ((1, 0.04, metal), (0.88, 0.012, DORURE), (0.62, 0.013, metal), (0.28, 0.019, ARETE)):
        cercle(o, (x, y, z + 0.055), X, Y, k * r, j * r, c, LAITON, 48)
    for i in range(rayons):
        a = tau * i / rayons
        k = 0.94 if i % 2 == 0 else 0.7
        u = V((cos(a), sin(a), 0))
        v = V((-sin(a), cos(a), 0))
        p = V((x, y, z + 0.064))
        b = p + 0.37 * r * u
        o.face([p + 0.145 * r * u, b - 0.107 * r * v, p + k * r * u, b + 0.107 * r * v], metal, LAITON)
        o.face([p + 0.145 * r * u, b - 0.107 * r * v, p + k * r * u], DORURE, LAITON)
    for s in (-1, 1):
        a = pi * 0.62 if s < 0 else -pi * 0.38
        pts = [
            (
                x + r * (s * 0.19 + 0.548 * cos(a + pi * 0.76 * j / 18)),
                y + r * 0.55 * sin(a + pi * 0.76 * j / 18),
                z + 0.069,
            )
            for j in range(19)
        ]
        o.courbe(pts, [0.004 + r * 0.04 * (sin(pi * j / 18) ** 0.72) for j in range(19)], metal, LAITON, 6)
    o.disque(x, y, z + 0.07, r * 0.149, CIEL, LAMPE, 16, h=0.062)
    losange(o, x, y, z + 0.105, r * 0.08, r * 0.175, BLANC, LAMPE, r * 0.14)


def arcade(o, x, y, z, r, h, ep=0.4, prof=0.7, *, n=19):
    for k, taille, c, d in ((0, 1, ANCIEN, 1), (-0.035, 0.13, ARETE, 1.05), (0.89, 0.15, FER_BLEU, 1.05)):
        o.arc(x, y, z, r + ep * k, ep * taille, prof * d, c, FER, h / r, segments=n)
    for i in range(1, n, 2):
        a = pi * i / n
        u = (r + 0.46 * ep) * cos(a)
        v = (r + 0.46 * ep) * h / r * sin(a)
        o.fut(
            (x + u, y + v, z - prof * 0.548),
            (x + u, y + v, z + prof * 0.548),
            ep * 0.081,
            ep * 0.081,
            OR,
            LAITON,
            6,
        )


def appui(o, x, y, z, largeur, *, n=8):
    o.bloc((x, y + 0.16, z), (largeur, 0.32, 0.54), ANCIEN, FER)
    for j in range(n + 1):
        u = x + largeur * (j / n - 0.5)
        o.fut((u, y + 0.275, z), (u, y + 1.49, z), 0.045, 0.037, ARETE, FER, 7)
        if j % 2 == 0:
            o.fut((u, y + 0.78, z), (u, y + 0.91, z), 0.104, 0.057, OR, LAITON, 7)
        if j == n:
            continue
        v = u + largeur / n * 0.5
        a = largeur / n * 0.48
        p = [(v, y + 0.38, z), (v - a, y + 0.87, z), (v, y + 1.36, z), (v + a, y + 0.87, z), (v, y + 0.38, z)]
        o.courbe(p, 0.029, FER_BLEU, FER, n=5)
    o.bloc((x, y + 1.47, z), (largeur, 0.075, 0.19), OR, LAITON)
    o.bloc((x, y + 1.39, z), (largeur, 0.095, 0.15), FER_BLEU, FER)


def colonnade(hall):
    o = hall.lot("Piliers", "Charpente")
    for s in (-1, 1):
        x = 14 * s
        for j in range(6):
            z = -3.0 - 9 * j
            hall.pilier(x, z, 1.435)
            o.bloc((x, 0.235, z), (2.65, 0.47, 2.65), OMBRE, FER)
            profil(
                o,
                x,
                0,
                z,
                [
                    (0.25, 1.39),
                    (0.49, 1.46),
                    (0.62, 1.46),
                    (0.86, 1.25),
                    (1.05, 1.27),
                    (1.22, 1.15),
                    (1.39, 1.013),
                    (1.55, 1.075),
                    (1.76, 0.958),
                    (12.48, 0.91),
                    (12.74, 1.041),
                    (13.14, 1.43),
                    (13.32, 1.48),
                ],
                FER_BLEU,
                ÉMAIL,
                24,
            )
            for y, r, t, c in (
                (0.53, 1.475, 0.081, ARETE),
                (0.91, 1.306, 0.072, OR),
                (1.49, 1.111, 0.083, FER_BLEU),
                (1.62, 1.088, 0.045, OR),
                (3.8, 1.031, 0.127, ANCIEN),
                (4.01, 1.031, 0.058, ARETE),
                (9.13, 1.011, 0.086, ARETE),
                (12.3, 1.024, 0.24, ANCIEN),
                (12.66, 1.15, 0.137, OR),
                (13.38, 1.53, 0.2, ARETE),
            ):
                o.couronne(x, y, z, r, t, c, LAITON if c == OR else FER, 20)
            for i in range(12):
                a = tau * i / 12
                u, v = x + 0.947 * cos(a), z + 0.947 * sin(a)
                o.fut((u, 1.65, v), (u, 12.4, v), 0.069, 0.055, ANCIEN if i % 3 else ARETE, FER, 6)
                if i % 3 == 0:
                    with o.repere(x + cos(a), 2.68, z + sin(a), a - pi / 2):
                        losange(o, 0, 0, 0.027, 0.175, 0.587, OR, LAITON, 0.052)
                        losange(o, 0, 0, 0.085, 0.079, 0.293, CIEL, LAMPE, 0.029)
            o.bloc((x, 13.65, z), (3.17, 0.42, 3.17), ANCIEN, FER)
            o.bloc((x, 13.88, z), (3.21, 0.066, 3.21), OR, LAITON)
            o.bloc((x, 14.31, z), (2.52, 0.84, 2.52), FER_BLEU, FER)
            if j < 5:
                with o.repere(x, 0, z - 4.5, pi * 0.5):
                    arcade(o, 0, 9.2, 0, 3.5, 3.91, 0.56, 0.82)
                    appui(o, 0, 13.76, 0, 8.94)
        o.bloc((s * 18.77, 13.83, -25.5), (10.46, 0.56, 51), OMBRE, FER)
        for t, h, k in ((13.73, 0.41, FER_BLEU), (13.995, 0.073, OR), (14.16, 0.19, ARETE)):
            o.bloc((s * 13.7, t, -25.5), (1.6, h, 51), k, FER)
        o.bloc((s * 14.85, 18.75, -25.5), (0.64, 9.35, 51), ANCIEN, FER)
        for j in range(6):
            z = -3.0 - 9 * j
            o.bloc((s * 14.4, 18.01, z), (1.32, 7.36, 1.58), FER_BLEU, FER)
            for k in (-1, 1):
                o.bloc((s * 13.721, 18.0, z + k * 0.423), (0.081, 7.46, 0.136), ARETE, FER)
            with o.repere(s * 13.69, 18.8, z, s * pi * 0.5):
                losange(o, 0, 0, 0.047, 0.45, 1.43, OR, LAITON, 0.167)
                losange(o, 0, 0, 0.223, 0.126, 0.747, BLANC, LAMPE, 0.036)


def verriere(o, x, y, z, r, h, *, clair=True):
    """Haute baie aveugle avec ajours trilobés. La travée filtre le jour froid."""
    c = CIEL if clair else "37536e"
    m = VITRE if clair else PLEIN
    o.bloc((x, y + h / 2, z), (r * 2, h, 0.11), OMBRE, FER)
    o.disque(x, y + h, z, r, OMBRE, FER, 22, h=0.11)
    o.disque(x, y + h, z + 0.078, r * 0.88, c, m, 22, h=0.047)
    o.bloc((x, y + h / 2, z + 0.076), (r * 1.76, h, 0.04), c, m)
    for a in (-1, 1):
        o.bloc((x + a * r * 0.945, y + h / 2, z + 0.13), (r * 0.185, h, 0.26), ARETE, FER)
    o.arc(x, y + h, z + 0.125, r * 0.86, r * 0.197, 0.256, FER_BLEU, FER, segments=13)
    for i in (-1, 0, 1):
        u = x + r * 0.539 * i
        top = y + h - r * 0.4
        o.bloc((u, y + (h - r * 0.4) * 0.5, z + 0.161), (0.078, h - r * 0.4, 0.162), ENCRE, FER)
        o.arc(u, top, z + 0.172, r * 0.204, 0.076, 0.114, ENCRE, FER, 1.786, segments=7)
    for v in (0.0, h * 0.183, h * 0.441, h * 0.871, h):
        o.bloc((x, y + v, z + 0.15), (2 * r, 0.115, 0.187), ANCIEN, FER)
    for k in (0, 0.55, -0.55):
        cercle(
            o,
            (x + r * k, y + h + r * (0.389 if not k else 0.077), z + 0.222),
            X,
            Y,
            r * (0.412 if not k else 0.218),
            r * 0.042,
            ENCRE,
            FER,
            18,
        )
    losange(o, x, y + h + r * 0.382, z + 0.24, r * 0.179, r * 0.327, OR, LAITON, 0.066)


def charpente(hall):
    o = hall.lot("Toles", "Charpente")
    for s in (-1, 1):
        x = s * 24.0
        hall.bloc((x, 8, -25.5), (0.61, 16, 51))
        o.bloc((x, 7.5, -25.5), (0.61, 15, 51), ANCIEN, FER)
        with o.repere(s * 23.69, 0, -25.5, s * pi * 0.5):
            for h, e, p, c in (
                (0.44, 0.88, 0.57, ENCRE),
                (0.97, 0.117, 0.42, ARETE),
                (3.78, 0.38, 0.55, ENCRE),
                (4.11, 0.124, 0.62, OR),
                (7.81, 0.277, 0.42, FER_BLEU),
                (12.17, 0.73, 0.66, ENCRE),
            ):
                o.bloc((0, h, 0), (51, e, p), c, FER)
            for j in range(6):
                u = 9 * j - 22.5
                o.bloc((u, 6.85, 0.29), (2.26, 13.71, 0.742), ENCRE, FER)
                for k in (-0.79, 0.79):
                    o.bloc((u + k, 6.7, 0.67), (0.19, 13.4, 0.175), FER_BLEU, FER)
                for v in (1.718, 6.625, 10.6):
                    o.bloc((u, v, 0.676), (2.37, 0.24, 0.218), ARETE, FER)
                if j == 5:
                    continue
                for a in (-1, 1):
                    verriere(o, u + 4.5 + a * 1.46, 4.27, 0.065, 1.31, 5.48, clair=(j % 2 == 1))
                    cadre(o, u + 4.5 + a * 1.483, 2.39, 0.09, 2.82, 2.29, 0.125, FER_BLEU, FER)
                    losange(o, u + 4.5 + a * 1.483, 2.39, 0.18, 0.537, 0.932, ENCRE, ÉMAIL, 0.16)
                    losange(o, u + 4.5 + a * 1.483, 2.39, 0.342, 0.18, 0.54, OR, LAITON, 0.076)
        for j in range(5):
            with o.repere(s * 14.495, 0, -7.5 - j * 9, s * pi * 0.5):
                for i in (-1, 0, 1):
                    verriere(o, i * 2.35, 15.78, 0.024, 1.03, 4.312, clair=True)
        for h, c, t in ((21.63, FER_BLEU, 0.28), (22.04, OR, 0.129), (22.32, ENCRE, 0.49)):
            o.bloc((s * 14.185, h, -25.5), (1.69, t, 51.0), c, FER)
    o = hall.lot("Arbaletriers", "Charpente")
    for j in range(34):
        a = pi * j / 34
        b = pi * (j + 1) / 34
        pts = [(14.98 * cos(t), 22.0 + 7.812 * sin(t), z) for z, t in ((0, a), (0, b), (-51, b), (-51, a))]
        verriere_centrale = 12 <= j < 22
        o.face(
            pts,
            ("89c6e2" if j % 2 else "6daac9") if verriere_centrale else (ENCRE if j % 2 else ANCIEN),
            VITRE if verriere_centrale else FER,
        )
        if j % 2 == 0:
            o.bloc((14.93 * cos(a), 21.927 + 7.82 * sin(a), -25.5), (0.176, 0.173, 51.0), FER_BLEU, FER)
    for j in range(6):
        z = -3 - j * 9.0
        arcade(o, 0, 21.5, z, 13.6, 7.26, 1.24, 1.12, n=33)
        for s in (-1, 1):
            o.poutre((s * 13.91, 17.26, z), (s * 7.7, 27.47, z), 0.468, ARETE, FER, 0.37)
            o.poutre((s * 13.7, 20.44, z), (s * 8.01, 27.31, z), 0.318, OR, LAITON, 0.264)
            o.poutre((s * 22.87, 10.7, z), (s * 17.65, 13.41, z), 0.34, FER_BLEU, FER)
            o.bloc((s * 18.77, 13.33, z), (10.4, 0.71, 1.27), ANCIEN, FER)
        o.bloc((0, 21.89, z), (27.5, 0.356, 0.327), ANCIEN, FER)
        o.bloc((0, 21.66, z), (27.5, 0.079, 0.298), OR, LAITON)
        for i in range(-4, 5):
            x = i * 2.7
            t = 21.5 + 7.26 * max(0.0, 1 - (x / 13.6) ** 2) ** 0.5
            o.bloc((x, (t + 21.96) / 2, z), (0.102, t - 21.92, 0.17), ARETE, FER)
            if abs(i) <= 3:
                cercle(o, (x, 23.59, z), X, Y, 1.269, 0.069, ARETE, FER, n=18)


def vantaux(hall, x, z, angle, r, *, sortie=False):
    o = hall.lot("PorteSud" if sortie else "PorteNord", "Portes")
    with o.repere(x, 0, z, angle):
        h = r * 1.35
        o.bloc((0, h / 2, 0.055), (2 * r, h, 0.425), OMBRE, FER)
        o.disque(0, h, 0.065, r, OMBRE, FER, 40, h=0.423)
        arcade(o, 0, h, 0.52, r, 0.78 * r, 0.235 * r, 0.96)
        for k in (-1, 1):
            o.bloc((k * r * 0.515, h * 0.495, 0.29), (0.944 * r, 0.99 * h, 0.15), ANCIEN, FER)
            o.bloc((k * r * 1.102, h * 0.5, 0.442), (0.221 * r, h, 1.05), FER_BLEU, FER)
            for i in (-1, 0, 1):
                u = k * r * (0.515 + i * 0.296)
                cadre(o, u, h * 0.542, 0.411, 0.28 * r, h * 0.828, 0.145, ARETE, FER)
                losange(o, u, h * 0.542, 0.497, 0.105 * r, 0.351 * h, ENCRE, FER, 0.17)
                losange(o, u, h * 0.542, 0.681, 0.026 * r, 0.158 * h, OR, LAITON, 0.061)
            for y in (0.22, 0.791, h - 0.38, h - 0.716):
                o.bloc((k * 0.512 * r, y, 0.525), (0.959 * r, 0.187, 0.178), FER_BLEU, FER)
                for i in range(8):
                    o.fut(
                        (k * r * (i + 0.73) / 8, y, 0.605),
                        (k * r * (i + 0.73) / 8, y, 0.682),
                        0.048,
                        0.043,
                        OR,
                        LAITON,
                        7,
                    )
            o.bloc((k * 0.022 * r, (h + 0.65 * r) / 2, 0.447), (0.223, h + 0.65 * r, 0.193), OR, LAITON)
            o.disque(k * 0.56, 1.5, 0.578, 0.264, ENCRE, ÉMAIL, h=0.118)
            cercle(o, (k * 0.56, 1.39, 0.779), X, Y, 0.19, 0.042, DORURE, n=22)
            o.fut((k * 0.56, 1.588, 0.518), (k * 0.56, 1.588, 0.828), 0.079, 0.062, OR, LAITON, 11)
        sceau(o, 0, h + 0.191 * r, 0.58, 0.452 * r)
        for j in range(19):
            a = pi * (j + 0.5) / 19
            o.poutre(
                (cos(a) * r * 0.44, h + sin(a) * 0.37 * r, 0.466),
                (cos(a) * r * 0.998, h + sin(a) * 0.787 * r, 0.453),
                0.09,
                ARETE,
                FER,
            )
        if sortie:
            for k in (-1, 1):
                o.bloc((k * 0.442 * r, 0.026, 0.419), (0.884 * r, 0.052, 0.061), BLANC, LAMPE)
            o.bloc((0, h * 0.5, 0.44), (0.037, h, 0.043), BLANC, LAMPE)
            hall.lumiere((0, 3.8, z - 1.42), "88daff", 10.7, 2.4)


def pignons(hall):
    o = hall.lot("Pignons", "Architecture")
    for s in (-1, 1):
        z = -25.5 + s * 25.5
        hall.bloc((0, 12, z), (48, 24, 0.632))
        o.bloc((0, 11.3, z), (48, 22.6, 0.62), ENCRE, FER)
        o.disque(0, 21.36, z, 14.7, ENCRE, FER, 40, h=0.62)
        with o.repere(0, 0, z - s * 0.353, pi if s == 1 else 0):
            for h, p, k, c in (
                (0.42, 1.12, 0.84, ANCIEN),
                (4.0, 0.98, 0.49, FER_BLEU),
                (12.71, 0.884, 0.58, ANCIEN),
                (13.35, 1.12, 0.146, OR),
                (13.77, 1.45, 0.49, FER_BLEU),
            ):
                o.bloc((0, h, -0.127), (47.62, k, p), c, FER)
            for d in (-1, 1):
                for i in (9.21, 17.1, 21.2):
                    verriere(o, d * i, 4.29, 0.21, 1.78, 5.816, clair=i < 18)
                    cadre(o, d * i, 2.29, 0.28, 3.41, 2.32, 0.194, ARETE, FER)
                    losange(o, d * i, 2.29, 0.401, 0.848, 1.061, OR, LAITON, 0.137)
                for u in (6.71, 11.792, 19.02):
                    o.bloc((d * u, 6.712, 0.236), (0.529, 13.43, 0.715), ARETE, FER)
            # Oeil haut, pétales en lames de métal et jour zénithal.
            cy = 19.731
            o.disque(0, cy, 0.169, 5.562, CIEL, VITRE, 56, h=0.214)
            for k, ep, c in (
                (5.83, 0.394, ARETE),
                (5.539, 0.191, OR),
                (4.987, 0.11, ENCRE),
                (2.896, 0.09, FER_BLEU),
                (2.607, 0.158, ENCRE),
            ):
                cercle(o, (0, cy, 0.294), X, Y, k, ep, c, FER, 64)
            for i in range(16):
                a = tau * i / 16
                u = V((cos(a), sin(a), 0))
                v = V((-sin(a), cos(a), 0))
                p = V((0, cy, 0.393))
                cercle(o, p + 3.839 * u, v, u, 0.649, 0.071, ENCRE, FER, 16, hauteur=1.065)
                o.poutre(p + 0.81 * u, p + 5.537 * u, 0.155, ANCIEN, FER)
                if i % 2 == 0:
                    o.face(
                        [p + 1.57 * u, p + 2.997 * u + v * 0.391, p + 5.61 * u, p + 2.997 * u - v * 0.391],
                        OR,
                        LAITON,
                    )
            sceau(o, 0, cy, 0.529, 1.353)
        vantaux(hall, 0, z - s * 0.77, pi if s == 1 else 0, 5.26 if s == 1 else 4.93, sortie=s == 1)
        hall.bloc((0, 5.6, z - s * 0.856), (12.76, 11.21, 1.24))


def brasier(hall, x, z, *, suspendu=False):
    o = hall.lot("Lampes", "Lumieres")
    feu = hall.lot("Feux", "Lumieres")
    y = 6.01 if suspendu else 0.0
    k = 1.52 if suspendu else 1.0
    if not suspendu:
        hall.pilier(x, z, 0.519, h=1.75, n=10)
        profil(
            o,
            x,
            y,
            z,
            [
                (0.001, 0.504),
                (0.089, 0.518),
                (0.126, 0.435),
                (0.232, 0.42),
                (0.38, 0.277),
                (0.48, 0.236),
                (0.57, 0.143),
                (1.095, 0.128),
                (1.247, 0.245),
                (1.318, 0.245),
            ],
            FER_BLEU,
            FER,
            12,
        )
        for h, r, e in (
            (0.113, 0.49, 0.032),
            (0.42, 0.288, 0.049),
            (0.59, 0.192, 0.075),
            (1.08, 0.156, 0.06),
            (1.26, 0.26, 0.061),
        ):
            o.couronne(x, y + h, z, r, e, OR, LAITON, 12)
        y += 1.3
    else:
        for i in range(3):
            a = tau * i / 3
            o.courbe(
                [
                    (x + 0.66 * cos(a), y + 0.24, z + 0.66 * sin(a)),
                    (x + 0.1 * cos(a), y + 3.09, z + 0.1 * sin(a)),
                    (x, 21.75, z),
                ],
                0.04,
                OR,
                LAITON,
                5,
            )
        o.fut((x, y - 0.89, z), (x, y + 0.01, z), 0.015, 0.33, OR, LAITON, 10)
    profil(
        o,
        x,
        y,
        z,
        [
            (0.0, 0.229 * k),
            (0.133 * k, 0.399 * k),
            (0.156 * k, 0.477 * k),
            (0.33 * k, 0.523 * k),
            (0.361 * k, 0.473 * k),
        ],
        OR,
        LAITON,
        16,
    )
    o.couronne(x, y + 0.3 * k, z, 0.53 * k, 0.065 * k, ENCRE, FER, 16)
    for i in range(6):
        a = tau * i / 6
        o.fut(
            (x + cos(a) * 0.456 * k, y + 0.163 * k, z + sin(a) * 0.456 * k),
            (x + cos(a) * 0.57 * k, y + 0.684 * k, z + sin(a) * 0.57 * k),
            0.052 * k,
            0.006,
            ARETE,
            FER,
            6,
        )
    flamme(feu, (x, y + 0.336 * k, z), 1.277 * k)
    hall.lumiere((x, y + 0.834 * k, z), "49b9ff", 8.5 * k, 3.414 * k, 0.063)


def monument(hall):
    """20 feuillets continus, cinq colonnes de cent gravures par feuillet."""
    o = hall.lot("Monument", "Monument de la Vie")
    a = hall.lot("Plaques", "Monument de la Vie")
    z = -23.75
    hall.bloc((0, 3.35, z), (25.24, 6.7, 2.246))
    for y, h, l, p, c, m in (
        (0.102, 0.204, 25.24, 2.246, ENCRE, FER),
        (0.233, 0.077, 25.011, 2.097, ARETE, FER),
        (0.342, 0.218, 24.872, 1.872, ANCIEN, FER),
        (0.491, 0.107, 24.716, 1.668, OR, LAITON),
        (3.313, 5.681, 24.467, 1.287, "142638", ÉMAIL),
        (6.16, 0.116, 24.794, 1.495, OR, LAITON),
        (6.386, 0.354, 24.929, 1.69, FER_BLEU, FER),
        (6.603, 0.087, 25.205, 1.933, ARETE, FER),
    ):
        o.bloc((0, y, z), (l, h, p), c, m)
    for i in range(21):
        u = (i - 10) * 1.2
        chef = i % 5 == 0
        o.bloc(
            (u, 3.32, z),
            (0.125 if chef else 0.035, 5.68, 1.45 if chef else 1.353),
            OR if chef else FER_BLEU,
            LAITON,
        )
        if chef:
            o.couronne(u, 6.732, z, 0.276, 0.24, OR, LAITON, 8)
            profil(
                o, u, 6.819, z, [(0, 0.214), (0.151, 0.114), (0.287, 0.176), (0.597, 0.016)], FER_BLEU, FER, 8
            )
            for s in (-1, 1):
                with o.repere(u, 0, z + s * 0.728, pi if s < 0 else 0):
                    for y in (0.7, 5.931):
                        losange(o, 0, y, 0, 0.108, 0.216, BLANC, LAMPE, 0.055)
        if i == 20:
            continue
        x1, x2 = u + 0.064, u + 1.136
        v = z + 0.647
        a.face(
            [(x1, 0.628, v), (x2, 0.628, v), (x2, 6.052, v), (x1, 6.052, v)],
            "27415a",
            GRAVURE,
            uv=[(i / 20, 1), ((i + 1) / 20, 1), ((i + 1) / 20, 0), (i / 20, 0)],
        )
        if i % 2 == 0:
            with o.repere(u + 1.2, 0, z - 0.653, pi):
                cadre(o, 0, 3.34, 0.056, 2.29, 5.27, 0.088, FER_BLEU, FER)
                losange(o, 0, 3.34, 0.138, 1.01, 2.355, ANCIEN, ÉMAIL, 0.16)
                losange(o, 0, 3.34, 0.31, 0.277, 1.187, ARETE, FER, 0.057)
                sceau(o, 0, 3.34, 0.393, 0.408, sombre=True)
    for s in (-1, 1):
        with o.repere(s * 12.281, 0, z, -s * pi / 2):
            cadre(o, 0, 3.381, 0, 1.219, 5.224, 0.073, OR, LAITON)
            for y in (1.552, 3.302, 5.052):
                losange(o, 0, y, 0.031, 0.453, 0.668, ARETE, FER, 0.154)
    # Laurier de cuivre et cage à deux axes. Les détails se lisent aussi depuis le revers.
    y = 8.093
    for s in (-1, 1):
        for j in range(3):
            pts = []
            for i in range(24):
                t = i / 23
                pts.append(
                    (
                        s * (0.55 + t * (6.81 - 0.8 * j)),
                        6.667 + (0.29 + j * 0.067) * sin(pi * t) + (1 - t) ** 2 * (1.567 - 0.42 * j),
                        z,
                    )
                )
            o.courbe(pts, 0.075, OR, LAITON, 8)
        for j in range(12):
            t = j / 12
            x = s * (2.08 + 5.13 * t)
            h = 6.81 + 1.042 * (1 - t) ** 2
            o.face(
                [
                    (x, h, z),
                    (x + s * 0.083, h + 0.27, z + 0.055),
                    (x + s * 0.592, h + 0.375, z),
                    (x + s * 0.312, h + 0.087, z - 0.044),
                ],
                DORURE,
                LAITON,
            )
        with o.repere(0, y, z + s * 0.13, 0 if s == 1 else pi):
            sceau(o, 0, 0, 0.024, 1.588, rayons=12)
        cercle(o, (0, y, z), X, (0, 0.946, s * 0.323), 1.816, 0.083, DORURE, n=47)
    for i in range(7):
        x = (i - 3) * 3.648
        o.bloc((x, 0.374, z + 1.019), (3.477, 0.051, 0.041), BLANC, LAMPE)
        hall.lumiere((x, 2.21, z + 1.16), "5da4e2", 4.29, 0.81)
    hall.lumiere((0, 8.468, z + 2.456), "ffcd8b", 8.61, 3.51)


def parvis(hall):
    o = hall.lot("Dalles", "Architecture")
    hall.piece(0, -25.5, 48.0, 51.0, "Monument de la Vie", etiquette=(0, -21.65))
    o.face([(-24, 0, 0), (24, 0, 0), (24, 0, -51), (-24, 0, -51)], "54687d", ARDOISE)
    for s in (-1, 1):
        for x, e, c in (
            (6.82, 0.041, OR),
            (6.994, 0.029, DORURE),
            (7.363, 0.11, ENCRE),
            (7.51, 0.028, OR),
            (15.25, 0.126, ANCIEN),
            (15.41, 0.016, OR),
            (20.78, 0.09, OR),
            (21.087, 0.041, ENCRE),
        ):
            o.bloc((s * x, 0.001, -25.5), (e, 0.004, 50.51), c, LAITON)
        for i in range(17):
            z = -1.5 - i * 3
            o.face(
                [
                    (s * 7.145, 0.005, z + 0.377),
                    (s * 7.285, 0.005, z),
                    (s * 7.145, 0.005, z - 0.377),
                    (s * 7.006, 0.005, z),
                ],
                OR,
                LAITON,
            )
        for z in (-1.88, -20.4, -27.1, -48.26):
            for dz, t in ((0, 0.074), (0.187, 0.022)):
                o.bloc((s * 14.15, 0.001, z + dz), (13.067, 0.004, t), OR, LAITON)
    for z in (-12.0, -37.5):
        p = V((0, 0.003, z))
        for r, k, c in (
            (6.35, 0.043, OR),
            (6.092, 0.024, ARETE),
            (5.784, 0.051, ENCRE),
            (5.543, 0.026, OR),
            (2.24, 0.037, OR),
            (1.54, 0.028, OR),
            (1.16, 0.037, ENCRE),
        ):
            for i in range(80):
                a = tau * i / 80
                b = tau * (i + 1) / 80
                o.face(
                    [p + V((q * cos(t), 0, q * sin(t))) for q, t in ((r, a), (r, b), (r + k, b), (r + k, a))],
                    c,
                    LAITON,
                )
        for i in range(16):
            u, v = V((cos(tau * i / 16), 0, sin(tau * i / 16))), V((-sin(tau * i / 16), 0, cos(tau * i / 16)))
            q = p + Y * 0.002
            k = 5.396 if i % 2 == 0 else 4.024
            o.face([q + u * 1.375, q + u * 2.868 - v * 0.437, q + u * k], OR, LAITON)
            o.face([q + u * 1.375, q + u * 2.868 + v * 0.437, q + u * k], ANCIEN, FER)
            o.face(
                [q + u * 0.284, q + u * 0.816 + v * 0.132, q + u * 1.137, q + u * 0.816 - v * 0.132],
                DORURE,
                LAITON,
            )


def construire(_cle):
    hall = Interieur(1001, "Palais de Fer Noir", "Cour du palais", (2834.0, 2764.35), ambiance="fer")
    hall.plan["porche"] = 12.0
    parvis(hall)
    colonnade(hall)
    charpente(hall)
    pignons(hall)
    monument(hall)
    for s in (-1, 1):
        for z in (-4.53, -11.93, -19.33, -28.17, -37.532, -46.729):
            brasier(hall, s * 8.46, z)
        for z in (-7.5, -25.5, -43.5):
            brasier(hall, s * 18.57, z)
        for z in (-12.0, -30.0, -39.0):
            brasier(hall, s * 10.77, z, suspendu=True)
        for z in (-16.5, -34.5):
            hall.lumiere((s * 20.52, 6.311, z), "8cd6ff", 13.41, 3.456)
    hall.lumiere((0, 14.793, -12.941), "c5eeff", 24.31, 4.835)
    hall.lumiere((0, 14.793, -35.718), "99cfff", 23.26, 4.84)
    hall.repere("Portail de la cour", 0.0, -2.0)
    hall.repere("Galerie du couchant", -17.314, -25.31)
    hall.repere("Galerie du levant", 17.314, -25.31)
    hall.repere("Porte intérieure", 0.0, -47.92)
    hall.vue("nef", (0, 1.67, -2.36), (0, 5.576, -23.71), 62)
    hall.vue("sceau", (-6.51, 1.67, -14.13), (-0.38, 4.161, -23.66), 61)
    hall.vue("table", (1.716, 1.67, -21.987), (1.89, 1.597, -23.08), 53)
    hall.vue("galerie", (-18.91, 1.67, -9.419), (-10.52, 4.18, -25.672), 59)
    hall.vue("revers", (4.462, 1.67, -41.869), (0, 7.36, -23.75), 65)
    hall.vue("sortie", (3.811, 1.67, -15.58), (0, 4.724, -0.128), 61)
    return hall
