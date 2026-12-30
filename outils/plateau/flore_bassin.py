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


def berges(s):
    """Trois silhouettes distinctes, avec le passage de l'îlot central ouvert d'est en ouest."""
    from math import cos, hypot, sin, tau

    # Les petits arbres cassent la ligne du rivage à côté des peupliers.
    # Le couloir de visée depuis la rive sud reste libre sous la galerie.
    taches = [
        (-168.55, 4057.7, 3.11, 19),
        (-165.9, 4052.3, 2.71, 15),
        (-160.83, 4087.33, 2.54, 15),
        (-156.4, 4090.5, 2.47, 19),
        (-121.2, 4084.03, 1.96, 19),
        (-117.8, 4086.62, 2.01, 15),
        (-110.85, 4047.54, 2.079, 19),
        (-113.5, 4043.41, 2.24, 19),
        (-8.73, 4068.07, 1.642, 19),
        (7.42, 4072.38, 1.91, 15),
        (16.821, 4051.53, 1.631, 19),
        (103.041, 4046.18, 2.871, 19),
        (108.667, 4045.377, 3.05, 19),
        (115.367, 4042.12, 1.611, 15),
        (128.061, 4076.64, 2.697, 19),
        (134.415, 4074.97, 2.429, 15),
        (138.14, 4071.85, 2.711, 19),
    ]
    s.arbres(np.asarray(taches), "parc-berges")
    g = Random(485583)
    cultures = []
    # Sous-bois humides à l'ouest, fleurs claires et iris au centre,
    # fragon et taches d'aster sous les petites cépées orientales.
    for cx, cz, rayon, familles, n in (
        (-138, 4063, 42, (4, 8, 25, 16, 20, 10), 42),
        (4, 4058, 24, (8, 22, 4, 8, 10, 15), 24),
        (119, 4062, 28, (4, 12, 16, 12, 20, 26), 32),
    ):
        for k in range(n):
            angle = tau * (k + g.uniform(-0.2, 0.2)) / n
            distance = rayon - g.uniform(4.628, 8.44)
            genre = g.choice(familles)
            for _ in range(g.randrange(3, 10)):
                a = angle + g.uniform(-0.06, 0.056)
                d = distance + g.uniform(-1.265, 1.736)
                x, z = cx + d * cos(a), cz + d * sin(a)
                if abs(z - (4058 - 0.034 * x)) < 3.9 or hypot(x - 134.5, z - 4048.1) < 6.63:
                    continue
                cultures.append((x, z, g.uniform(0.7, 1.334), genre, tau * g.random()))
    s.installer_plantes(cultures, "parc-berges")
