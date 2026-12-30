"""Volumes de la façade, de l'allée et des pièces de l'aile orientale du district est.

L'axe local de l'aile longe les fenêtres vers le sud. Sa profondeur augmente
vers le corps central. Le reste de l’église est chargé au passage des portes.
"""

from math import cos, sin, pi

ORIGINE = (998.0, 4020.0)
AILE = 20.692
SOL = 0.092
PORTES = (-5.553, 2.466)
JOUE = 3.682
PASSAGE = 2.426
VESTIBULE = (-2.892, 0.136)
FOND = 9.757
COTES = (-15.074, 21.129)
CROISEES = (6.652, 10.557, 14.457, 18.369)
TABLES = ((12.739, 2.513, 4.868, 1.67), (12.806, 5.566, 4.342, 1.103), (18.425, 4.231, 3.471, 1.103))
TABLE_RONDE = (-10.82, 4.238, 1.058)
DRESSOIR = (-13.112, 4.946)
ARMOIRE = (-10.403, 1.941)
PREMIERE = 22.222
MARCHES = [(24.705 - k * 0.33, 0.09 + 0.119 * k, 17.373 - k * 0.255) for k in range(5)]
MEULIERES = ((-38.1, 0.711, 20.966, 16.317, 14.821), (37.21, 4.186, 16.87, 18.62, 12.556))
ARBRES = [
    (-27.018, 19.118, 17.6, 6.414),
    (-29.611, 31.773, 13.745, 4.956),
    (-22.682, 32.931, 11.813, 4.327),
    (-28.323, 45.751, 10.67, 4.488),
    (-23.211, 47.344, 7.732, 3.307),
    (28.51, 22.038, 17.916, 5.212),
    (23.987, 30.825, 13.247, 4.156),
    (28.308, 36.44, 13.932, 5.811),
    (22.683, 42.183, 9.643, 4.48),
    (17.656, 56.344, 18.036, 5.369),
    (-23.293, 51.427, 15.758, 4.721),
    (-17.52, 43.571, 9.365, 3.692),
    (20.88, 47.441, 11.778, 3.795),
    (17.618, 43.699, 8.852, 3.378),
    (-21.968, 23.714, 6.771, 2.583),
    (24.493, 24.063, 8.741, 3.631),
]
CYPRES = [
    (s * d, z, t)
    for s in (-1, 1)
    for d, z, t in [(11.866, 51.637, 4.257), (13.579, 51.477, 3.963), (15.467, 51.213, 4.182)]
]
BORDURES = ((34.293, 13.19), (45.871, 9.227), (58.37, 1.48))


FOURRES = [
    (s * x, z, h, r)
    for s in (-1, 1)
    for x, z, h, r in (
        (26.951, 24.45, 5.147, 3.456),
        (29.267, 31.356, 6.41, 4.118),
        (23.619, 31.066, 4.965, 3.46),
        (21.95, 38.472, 5.13, 3.827),
        (19.561, 39.389, 4.231, 2.978),
        (18.287, 42.496, 3.566, 2.832),
        (31.546, 35.467, 4.532, 4.327),
        (25.881, 44.383, 3.427, 3.601),
        (23.227, 28.621, 3.945, 2.893),
    )
] + [(-20.442, 29.223, 4.087, 1.687), (19.519, 29.467, 4.764, 1.924)]


def chaises():
    for x, z, longueur, profondeur in TABLES:
        n = round(longueur / 0.8)
        for i in range(n):
            for s in (-1, 1):
                k = 0.113 * sin(8.27 * x + i * 53.14 + s * 7)
                yield (
                    x + longueur * ((i + 0.5) / n - 0.5) + 0.525 * k,
                    z + s * (0.5 * profondeur + 0.238 + k),
                    pi * (0.5 - s * 0.5) + 1.441 * k + 0.108 * cos(x + 2.811 * i),
                    False,
                )
    x, z, r = TABLE_RONDE
    for i, angle in enumerate([-0.105, 1.437, 2.749, 3.713, 4.948]):
        recul = r + (0.157 if i == 4 else 0.328)
        yield x - sin(angle) * recul, z + cos(angle) * recul, angle + 0.048 * cos(7 * i), True


def poses(Pose):
    p = Pose("Eglise", *ORIGINE, rayon=44.2, haut=49.826)
    p.appui(0, -4, 21.8, 52.444, 30.117).appui(-15.944, 3, 10.088, 37.0, 18.617)
    for s in (-1, 1):
        p.appui(s * 9.144, 22.532, 3.027, 1.521, 35.105)
        p.appui(s * 20.141, 21.687, 2.273, 1.779, 20.428)
        p.appui(s * 4.653, 22.581, 1.528, 1.116, 11.55)
        for z in (-14.416, -8.664, -4.393, 2.637, 8.677, 12.493, 16.393, 20.182):
            p.appui(s * 21.214, z, 0.622, 0.618, 17.713)
    p.appui(0, 22.595, 7.467, 0.714, 11.582)
    for z, b, t in MARCHES:
        p.appui(0, z - 0.177, t, 0.354, b)
    # Retour sud, nord, soubassement et interruption du mur côté rue.
    p.appui(15.928, 21.323, 10.132, 0.397, 18.47)
    p.appui(15.928, -15.273, 10.132, 0.437, 18.47)
    p.appui(15.946, 3.0, 10.129, 36.98, SOL)
    p.appui(15.946, 3.0, 10.129, 36.98, 18.47, bas=4.686)
    for z, b in [(COTES[0], VESTIBULE[0]), (VESTIBULE[1], COTES[1])]:
        p.appui(20.815, 0.5 * (z + b), 0.364, b - z, 4.686)
    p.appui(20.818, sum(VESTIBULE) * 0.5, 0.364, VESTIBULE[1] - VESTIBULE[0], 4.686, bas=2.568)
    yield p
    yield Pose("Rosaces", *ORIGINE, rayon=39, haut=37.925)
    p = Pose("Pension", *ORIGINE, rayon=34.659, haut=5.163)

    def interieur(x, z, w, d, h, a=0.0, bas=-1.2):
        p.appui(AILE - z, x, w, d, SOL + h, a + pi * 0.5, bas)

    for x in PORTES:
        debut, fin = JOUE - PASSAGE * 0.5, JOUE + PASSAGE * 0.5
        interieur(x, debut * 0.5, 0.356, debut, 4.582)
        interieur(x, 0.5 * (FOND + fin), 0.356, FOND - fin, 4.582)
        interieur(x, JOUE, 0.356, PASSAGE, 4.582, bas=2.496)
    for x, z, w, d in TABLES:
        interieur(x, z, w, d, 0.785)
    for x, z, a, salon in chaises():
        interieur(x, z, 0.477, 0.533, 1.161 if salon else 0.962, a)
    x, z, r = TABLE_RONDE
    interieur(x, z, 2 * r, 0.0, 0.788)
    interieur(*DRESSOIR, 0.604, 2.941, 3.162)
    interieur(*ARMOIRE, 1.893, 0.608, 2.89)
    interieur(-10.863, 1.029, 9.248, 1.477, 4.623)
    interieur(-14.239, 5.291, 1.473, 8.694, 4.623)
    for x in (-1.396, 4.876, 8.529, 12.328, 16.299):
        interieur(x, 9.356, 2.858, 0.532, 0.968)
    interieur(19.494, 8.432, 2.49, 0.829, 2.411)
    yield p
    p = Pose("Cypres", *ORIGINE, rayon=68.0, haut=33.15)
    for x, z, w, d, h in MEULIERES:
        p.appui(x, z, w, d, h)
    for x, z, h, r in ARBRES:
        p.appui(x, z, 0.051 * h, 0.0, h * 0.519)
    for x, z, h, r in FOURRES:
        p.appui(x, z, r * 1.287, 0, h * 0.813)
    for x, z, h in CYPRES:
        p.appui(x, z, 0.413, 0.0, h * 0.847)
    for z, longueur in BORDURES:
        for s in (-1, 1):
            p.appui(3.777 * s, z, 0.588, longueur, 0.511)
    yield p
