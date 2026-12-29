"""Contour commun aux courbes de pierre et au semis de Tolbana. Repère V2."""

TAPIS = [
    (184.191, -3067.06),
    (184.683, -3066.487),
    (204.455, -3061.961),
    (205.101, -3062.108),
    (205.571, -3062.743),
    (205.589, -3065.312),
    (206.288, -3065.537),
    (211.072, -3064.72),
    (212.033, -3065.502),
    (212.042, -3080.043),
    (211.076, -3080.854),
    (188.45, -3080.822),
    (187.616, -3079.862),
]


def lits(x, z):
    """Emprise des deux gazons sous les touffes. Garder la rive dégagée."""
    import numpy as np

    interieur = np.zeros(x.shape, dtype=bool)
    corps = np.full_like(x, 1e8)
    for k, (u, v) in enumerate(TAPIS):
        a, b = TAPIS[k - 1]
        dx, dz = a - u, b - v
        t = np.clip(((x - u) * dx + (z - v) * dz) / (dx * dx + dz * dz), 0.0, 1.0)
        corps = np.minimum(corps, (x - u - t * dx) ** 2 + (z - v - t * dz) ** 2)
        interieur ^= ((z > v) != (z > b)) & (x < u + (z - v) * dx / dz)
    interieur &= (
        (corps > 0.152**2) & (np.hypot(x - 204, z + 3073) > 4.158) & (np.hypot(x - 193.2, z + 3074.65) > 0.773)
    )
    interieur &= (np.abs(x - 207.321) > 0.419) | (np.abs(z + 3065.83) > 0.41)
    fond = (x > 191.17) & (x < 206.363) & (z > -3056.621) & (z < -3055.994)
    return np.where(fond, 0.133, np.where(interieur, 0.087, 0.0))
