"""Contour commun aux courbes de pierre et au semis de Tolbana. Repère V2."""

TAPIS = [
    (184.191, -3067.06),
    (184.683, -3066.487),
    (204.451, -3062.266),
    (206.008, -3061.954),
    (206.568, -3062.419),
    (206.651, -3063.155),
    (207.262, -3065.324),
    (208.991, -3066.655),
    (211.463, -3066.168),
    (212.033, -3066.864),
    (212.042, -3080.043),
    (211.076, -3080.854),
    (188.45, -3080.822),
    (186.406, -3080.081),
    (184.397, -3079.283),
    (183.732, -3075.21),
]


# Parterre étroit contre le muret gauche, ouvert sur le porche.
PETIT = [
    (174.42, -3073.627),
    (174.42, -3070.493),
    (181.344, -3068.941),
    (181.316, -3071.032),
    (178.066, -3073.646),
]

# Ligne de contact du parterre avec le côté nord de la contre-allée.
LISIERE = [(191.0, -3057.317), (196.981, -3056.446), (199.67, -3056.094), (206.514, -3056.025)]
LARGEUR = 1.014
CAISSE = (207.63, -3066.096)
BORD_DROIT = (209.712, -3065.444)
# Attaches des buis. Les deux prises du jardin montrent les mêmes pieds.
BUIS = (
    (189.065, -3067.79, 1.687, 0.572),
    (189.956, -3067.344, 0.936, 0.428),
    (188.54, -3067.726, 0.797, 0.482),
    (191.83, -3072.04, 0.597, 0.238),
    (197.51, -3065.131, 1.035, 0.476),
    (197.94, -3064.813, 0.586, 0.269),
    (195.746, -3079.12, 0.876, 0.348),
    (196.384, -3079.249, 0.633, 0.227),
    (203.321, -3063.378, 0.406, 0.219),
    (204.098, -3063.152, 0.671, 0.354),
    (205.693, -3063.226, 1.189, 0.569),
    (206.113, -3063.838, 0.621, 0.274),
    (185.088, -3077.854, 1.636, 0.614),
    (185.793, -3077.894, 0.857, 0.382),
    (188.641, -3078.813, 1.042, 0.413),
    (199.97, -3079.288, 3.005, 0.996),
    (200.632, -3079.5, 1.785, 0.664),
    (177.638, -3071.481, 1.075, 0.371),
    (178.801, -3071.298, 0.633, 0.291),
)


def bord(x):
    import numpy as np

    return np.interp(x, *zip(*LISIERE))


def lits(x, z):
    """Emprise des trois gazons sous les touffes. Garder la rive dégagée."""
    import numpy as np

    def dedans(points):
        interieur = np.zeros(x.shape, dtype=bool)
        corps = np.full_like(x, 1e8)
        for k, (u, v) in enumerate(points):
            a, b = points[k - 1]
            dx, dz = a - u, b - v
            t = np.clip(((x - u) * dx + (z - v) * dz) / (dx * dx + dz * dz), 0.0, 1.0)
            corps = np.minimum(corps, (x - u - t * dx) ** 2 + (z - v - t * dz) ** 2)
            interieur ^= ((z > v) != (z > b)) & (x < u + (z - v) * dx / dz)
        return interieur & (corps > 0.151**2)

    interieur = dedans(TAPIS) | dedans(PETIT)
    interieur &= (np.hypot(x - 204, z + 3073) > 4.158) & (np.hypot(x - 193.2, z + 3074.65) > 0.773)
    interieur &= (np.abs(x - CAISSE[0]) > 0.419) | (np.abs(z - CAISSE[1]) > 0.41)
    dz = z - bord(x)
    fond = (x > 191.17) & (x < 206.334) & (dz > 0.169) & (dz < LARGEUR - 0.174)
    return np.where(fond, 0.145, np.where(interieur, 0.087, 0.0))
