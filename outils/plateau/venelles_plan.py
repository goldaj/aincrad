"""Les deux venelles de la Cité et leurs dégagements piétons.

V2 en mètres, origines géographiques. La rue de l'épisode 1 suit l'axe
nord-sud d'un îlot libre. L'autre se resserre au nord-ouest de la margelle.
"""

ALLEE = (-117.0, 3562.0)
COUR = (345.0, 3021.0)
ARBRE = (10.842, -4.862)
CENTRE = -7.973
# Façades de rue. Côté, éloignement de l'axe, dos, extrémités, hauteur, dessin.
VENELLE = [
    (-1, 2.218, 8.733, -20.347, -10.188, 6.422, 1),
    (-1, 2.182, 8.957, -10.157, -4.147, 7.618, 4),
    (-1, 2.373, 8.624, -4.115, 3.126, 6.722, 2),
    (-1, 2.123, 8.923, 3.157, 12.137, 7.146, 0),
    (-1, 2.266, 8.591, 12.18, 20.624, 8.339, 1),
    (1, 2.435, 8.375, -20.186, -11.745, 7.479, 2),
    (1, 2.212, 8.706, -11.716, -5.27, 8.396, 4),
    (1, 2.192, 8.642, 3.121, 12.763, 7.85, 3),
    (1, 2.314, 8.384, 12.804, 17.392, 6.084, 1),
]
PASSAGE = [
    (-1, 2.196, 8.34, -41.142, -32.491, 7.943, 2),
    (-1, 2.295, 8.001, -32.46, -25.225, 8.472, 4),
    (-1, 2.251, 8.011, -25.211, -15.86, 8.784, 0),
    (-1, 2.271, 8.315, -15.845, -8.171, 7.053, 1),
    (1, 2.361, 9.313, -40.961, -33.276, 8.04, 1),
    (1, 2.317, 9.447, -33.243, -25.161, 7.919, 2),
    (1, 2.247, 9.018, -25.125, -16.357, 8.336, 3),
    (1, 2.293, 9.461, -16.331, -8.193, 6.994, 0),
]
# Chaque ligne représente exactement l'épaisseur des murs ou l'emprise au sol.
# Un conduit d'air libre reste ouvert derrière les fenêtres de l'est.
SEUILS = [
    (5.652, -5.27, 8.396, -2.682, 7.5),
    (5.652, -0.61, 8.396, 3.11, 7.5),
    (2.236, -5.23, 5.646, -4.894, 6.73),
    (2.226, 2.864, 5.634, 3.107, 6.73),
    (2.212, -4.88, 2.584, 2.849, 1.311),
    (2.234, 3.18, 2.561, 12.716, 1.134),
    (5.883, 3.167, 8.632, 5.57, 7.83),
    (5.883, 7.478, 8.632, 12.72, 7.83),
    (2.576, 3.201, 5.869, 3.449, 3.374),
    (2.571, 8.036, 3.412, 9.638, 1.216),
    (-8.372, -27.38, 8.319, -23.977, 5.251),
]
# Le retour sud s'interrompt avant la diagonale de marche pne.
PAROIS = [
    (-11.986, -12.517, -10.334, -8.184, 7.347),
    (-5.652, -12.432, 2.116, -8.136, 6.455),
    (2.154, -12.096, 5.264, -8.125, 6.854),
    (5.272, -12.108, 8.246, -8.019, 7.972),
    (8.259, -12.226, 13.881, -8.115, 8.006),
    (-15.663, -8.162, -11.96, -0.63, 7.326),
    (-15.697, -0.611, -11.84, 6.581, 6.945),
    (-11.823, 6.592, -4.033, 9.766, 7.618),
    (-4.0, 7.245, 3.634, 8.126, 5.519),
    (13.896, -10.974, 16.788, -0.947, 8.811),
]


def rectangles(p, lignes):
    for x, z, b, d, h in lignes:
        p.appui((x + b) * 0.5, (z + d) * 0.5, b - x, d - z, h)


def rang(p, table, x):
    for s, front, d, a, b, h, _ in table:
        p.appui(x + s * (front + d) * 0.5, (a + b) * 0.5, d - front, b - a, h)


def lieux(Pose):
    p = Pose("Passants", *ALLEE, rayon=32.4, haut=10.16)
    rang(p, [l for l in VENELLE if l[-1] != 3], 0.0)
    rectangles(p, SEUILS)
    p.appui(2.969, 9.889, 0.439, 0.473, 1.382)
    p.appui(2.897, 7.989, 0.448, 0.476, 1.376)
    yield p
    yield Pose("Grilles", *ALLEE, rayon=29.0, haut=8.84)
    p = Pose("Traverse", *COUR, rayon=46.0, haut=13.87)
    rang(p, PASSAGE, CENTRE)
    for s in (-1, 1):
        p.appui(CENTRE + s * 2.087, -22.437, 0.33, 1.079, 6.492)
    yield p
    p = Pose("CourHaute", *COUR, rayon=23.0, haut=10.053)
    rectangles(p, PAROIS)
    p.appui(*ARBRE, 1.025, 0, 3.17)
    p.appui(*ARBRE, 2.643, 0, 0.147)
    yield p
    yield Pose("Frondaison", *COUR, rayon=21.8, haut=9.4)
