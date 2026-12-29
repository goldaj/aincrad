"""Passage couvert et vitrines sur le côté est de la grande avenue.

Les emprises sont communes aux maillages de jour et aux obstacles. Les
abscisses de la rue sont positives à droite en regardant le nord. Les étals
laissent libre le centre de la voie. Les seuils restent au niveau de la ville.
"""

X, Z = 41.83, 3742.0
SOL = (-12.723, 12.42, -18.751, 22.94)
TOUR = (2.968, 1.012)
# Côté, nu de façade, premier angle, dernier angle, hauteur et nuance.
MAISONS = [
    (-1, 3.54, -18.25, -11.64, 6.505, 2),
    (-1, 3.271, -9.991, -1.301, 8.084, 1),
    (-1, 4.228, 1.362, 6.36, 4.436, 3),
    (-1, 4.544, 6.386, 11.209, 5.502, 0),
    (-1, 4.064, 11.251, 15.735, 4.813, 1),
    (-1, 4.446, 15.774, 20.169, 7.352, 2),
    (1, 3.513, -18.343, -12.695, 5.538, 4),
    (1, 3.882, -12.65, -7.907, 7.858, 0),
    (1, 3.618, -7.862, -1.341, 6.402, 3),
    (1, 3.744, 2.973, 8.021, 5.238, 4),
    (1, 3.44, 8.061, 11.357, 6.531, 1),
    (1, 3.795, 11.388, 16.975, 7.486, 4),
]
# Vitrine du mur, avancée du comptoir, retours de cagettes et gros pots.
ETALS = [
    (-1, 4.228, 2.021, 5.41, 1.576),
    (-1, 4.544, 6.76, 10.99, 1.928),
    (-1, 4.064, 11.44, 15.39, 1.588),
    (-1, 4.446, 16.05, 19.94, 1.936),
    (1, 3.744, 3.882, 7.879, 1.663),
    (1, 3.44, 8.263, 11.284, 1.319),
    (1, 3.795, 11.421, 15.889, 1.836),
]
POTERIES = [
    (-2.057, 19.39, 0.219, 0),
    (-2.122, 17.536, 0.285, 1),
    (-2.159, 18.243, 0.226, 0),
    (-1.955, 16.752, 0.304, 3),
    (-1.865, 16.021, 0.286, 1),
    (0.822, 18.62, 0.334, 4),
    (1.924, 18.136, 0.442, 7),
    (1.446, 16.379, 0.253, 3),
    (1.522, 15.671, 0.243, 3),
    (1.537, 14.369, 0.313, 1),
    (1.513, 15.014, 0.288, 5),
    (1.537, 12.56, 0.283, 6),
    (1.706, 10.407, 0.228, 5),
    (1.518, 11.831, 0.38, 0),
]
# Courte desserte de fruits, piles, urne et fourneau allongé.
MOBILIER = [
    (-1.996, 13.479, 0.788, 1.883, 0.813),
    (-2.022, 10.96, 0.684, 1.087, 1.345),
    (1.657, 13.65, 0.585, 0.526, 1.437),
    (1.649, 13.152, 0.516, 0.388, 1.132),
]


def passage(Pose):
    p = Pose("Arche", X, Z, rayon=27.0, haut=14.1)
    for s, front, a, b, h, _ in MAISONS:
        bord = 11.833 if s < 0 else 11.217
        p.appui(s * (front + bord) / 2.0, (a + b) / 2.0, bord - front, b - a, h)
    for s in (-1, 1):
        p.appui(-0.16 + s * 6.324, 0, 9.693, 2.561, 5.53)
        p.appui(-0.16 + s * 1.553, 0, 0.303, 2.943, 2.71)
    p.appui(*TOUR, 2.735, 0.0, 8.5)
    p.appui(6.915, 16.86, 8.67, 1.84, 3.534)
    yield p
    p = Pose("Primeurs", X, Z, rayon=23.8, haut=4.88)
    for s, front, a, b, w in ETALS:
        p.appui(s * (front - w * 0.5), (a + b) * 0.5, w, b - a, 1.11)
    for x, z, r, _ in POTERIES:
        p.appui(x, z, r * 1.881, 0.0, 0.952)
    for h, z in ((1.589, 12.213), (1.701, 11.726)):
        p.appui(-h, z, 0.44, 0.0, 0.65)
    for a, b, w, d, h in MOBILIER:
        p.appui(a, b, w, d, h)
    yield p
    yield Pose("Bannes", X, Z, rayon=23.4, haut=7.21)
