"""Premier plateau, port fastigié du jardin et couronnes des allées."""

from random import Random
import numpy as np


def jardin(s, urbains):
    # La présence des arbres est lue sur les îlots. Le détail des espèces,
    # les positions au sol et les deux allées sont des partis du projet.
    x, z = urbains[:, :2].T
    garder = ~((abs(x) < 213.0) & (abs(z - 4060.0) < 101.0))
    garder &= ~((abs(x) < 79.0) & (z > 4316.0))
    us = Random(4030231)
    petits = [
        (-106.72, 4051.3, 9.23),
        (-111.43, 4074.01, 6.491),
        (-7.92, 4046.53, 7.99),
        (3.16, 4069.21, 9.434),
        (13.024, 4047.93, 6.548),
        (104.59, 4071.34, 6.526),
        (120.16, 4048.26, 8.52),
        (129.39, 4071.68, 6.796),
    ]
    ilots = np.array([(*r, 18) for r in petits])
    s.arbres(ilots, "parc-colonnes")
    for entree, fin, d, intervalle in ((3518.0, 3872.0, 48.46, 9.421), (4376.0, 4898.0, 43.17, 10.5)):
        for signe in (-1, 1):
            t = entree
            haie = []
            while t < fin:
                haut = us.uniform(4.5, 6.7) if entree < 4000.0 else us.uniform(3.2, 5.1)
                haie.append((signe * d, t, haut, 18))
                t += intervalle * us.uniform(0.94, 1.076)
            s.arbres(np.asarray(haie), "parc-colonnes")
    rideau = []
    for signe in (-1, 1):
        for i in range(-27, 28):
            if abs(i) < 3:
                continue
            u = i * 8.64 + us.uniform(-1.11, 1.17)
            rideau.append(
                (u, 4060.0 + signe * us.uniform(119.0, 126.0), us.uniform(5.2, 9.72), us.choice((2, 3, 4, 0)))
            )
        for i in range(-14, 15):
            v = 4060.0 + i * 8.61 + us.uniform(-1.36, 1.12)
            rideau.append(
                (signe * us.uniform(225.0, 235.0), v, us.uniform(5.61, 8.9), us.choice((2, 3, 12, 11)))
            )
    s.arbres(np.asarray(rideau), "parc-pavillon")
    return urbains[garder]
