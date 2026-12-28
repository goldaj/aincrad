"""Lisières et grèves du premier plateau, coordonnées métriques du jeu."""

from math import tau
from random import Random

import numpy as np

from terrain import HORUNKA
from flore_especes import SOL


def carte(x, z):
    return x + HORUNKA[0], z + HORUNKA[1]


def abords_locaux(s):
    # Des cépées et quelques arbres encore jeunes devant les hêtres pâles.
    # Un seul côté du chemin se resserre, l'autre laisse passer le soleil.
    def bois(u, v):
        return (-71.826 - 0.832 * u + 0.554 * v, 519.017 + 0.554 * u + 0.832 * v)

    semis = []
    for u, v, r, k in [
        (5.7, 7.9, 1.27, 19),
        (8.2, 9.3, 0.96, 19),
        (7.7, 12.4, 1.85, 3),
        (9.3, 14.4, 1.02, 19),
        (5.62, 17.4, 1.32, 5),
        (6.1, 18.0, 0.92, 19),
        (9.18, 19.5, 1.76, 19),
        (14.0, 20.0, 2.74, 2),
        (4.86, 25.9, 1.46, 3),
        (6.2, 27.1, 1.3, 19),
        (-8.97, 23.0, 1.4, 15),
        (-7.3, 24.8, 1.29, 19),
        (-4.58, 34.0, 1.9, 5),
        (13.0, 37.5, 2.1, 4),
        (12.0, 38.6, 1.43, 19),
    ]:
        semis.append((*carte(*bois(u, v)), r, k))
    s.arbres(np.asarray(semis), "lisiere-jeunes")
    rng = Random(433219)
    sol = []
    for u, v, r, k in [(5.6, 11.86, 1.09, 1.18), (6.8, 22.17, 0.837, 1.31), (-6.51, 15.2, 0.92, 0.39)]:
        sol.append((*carte(*bois(u, v)), r, SOL.index("Tronc"), k))
    for u, v, n, e in [
        (5.28, 5.86, 14, 0.98),
        (6.13, 9.5, 22, 1.31),
        (7.14, 12.4, 22, 1.03),
        (6.28, 16.3, 29, 1.2),
        (10.21, 17.3, 26, 1.38),
        (7.21, 25.0, 23, 1.04),
        (9.9, 29.0, 11, 1.0),
        (-5.6, 15.8, 14, 0.98),
        (-8.4, 24.1, 15, 0.94),
        (-4.21, 33.0, 16, 1.27),
    ]:
        for i in range(n):
            x, z = bois(u + rng.gauss(0, 0.884), v + rng.gauss(0, 1.43))
            espece = rng.choice(("Fougere", "Fougere", "Fougere", "Digitale", "Fragon", "Ronce", "Anemone"))
            sol.append((*carte(x, z), e * rng.uniform(0.64, 1.23), SOL.index(espece), rng.random() * tau))
    s.installer_plantes(sol, "taillis-sud")

    # L'index de rive est prélevé sur la carte d'eau. Les pierres de berge
    # mordent sur la première bande mouillée. Le sentier reste prioritaire.
    def rive(nom, calage, poches, especes):
        graines = []
        for t, largeur, n, amplitude in poches:
            for i in range(n):
                b = t + rng.gauss(0.0, largeur)
                x, z, ux, uz = calage(b)
                k = rng.choice(especes)
                if i % 7 == 0:
                    k = "Galet" if i % 3 else "Calcaire"
                roche = k in ("Galet", "Calcaire")
                recul = rng.uniform(-0.57, 0.82) if roche else rng.uniform(0.0, 1.54)
                rayon = rng.uniform(0.236, 0.872) if roche else rng.uniform(0.57, 1.14)
                e = rayon * amplitude
                graines.append((*carte(x + ux * recul, z + uz * recul), e, SOL.index(k), rng.random() * tau))
        s.installer_plantes(graines, nom)

    def peche(t):
        # Bord oriental de la langue de terre. La grève change de direction vers la cabane.
        ecart = np.interp(
            t,
            [0, 4, 9, 14, 18, 24, 28, 33, 40, 47, 54, 60, 74, 89],
            [9.8, 5.5, 4.8, 4.5, 4.5, 4.8, 5.0, 5.5, 7.0, 8.2, 10.8, 13.0, 19.2, 25.8],
        )
        return -604.2 + t * 0.699 - ecart * 0.715, 2557.6 + t * 0.715 + ecart * 0.699, 0.715, -0.699

    rive(
        "greve-peche",
        peche,
        [
            (5.6, 0.6, 12, 0.64),
            (9.8, 1.12, 26, 0.88),
            (15.12, 0.54, 9, 0.69),
            (22.0, 1.38, 34, 1.13),
            (27.0, 0.68, 16, 0.91),
            (38.4, 1.9, 39, 0.84),
            (42.9, 0.984, 20, 1.04),
            (56.0, 1.48, 29, 1.12),
            (68.0, 2.21, 36, 1.0),
        ],
        ("Iris", "Massettes", "Massettes", "Linaigrette", "Galet", "Iris"),
    )

    # Extrémité de rue puis rive d'en face, où des îlots plus larges
    # laissent visibles les façades et les accès à la passerelle.
    def est(t):
        return 4209.4 + 0.694 * t, 3580.73 - 0.72 * t, -0.72, -0.694

    def oppose(t):
        return 4221.8 + 0.694 * t, 3638.22 - 0.72 * t, 0.72, 0.694

    rive(
        "greve-district",
        est,
        [
            (-9.0, 1.2, 36, 0.94),
            (4.7, 0.53, 15, 0.78),
            (9.83, 0.78, 21, 0.96),
            (12.68, 0.64, 16, 0.72),
            (21.0, 1.51, 34, 1.06),
            (33.0, 0.95, 21, 0.9),
            (49.0, 1.92, 44, 1.0),
            (60.0, 1.21, 25, 0.89),
        ],
        ("Galet", "Galet", "Massettes", "Iris", "Linaigrette"),
    )
    rive(
        "greve-opposee",
        oppose,
        [
            (13.0, 3.13, 91, 1.2),
            (29.2, 1.46, 42, 1.08),
            (45.0, 1.93, 52, 1.24),
            (52.0, 1.59, 39, 1.0),
            (70.0, 2.63, 63, 1.01),
            (83.0, 3.97, 105, 1.16),
            (98.0, 1.44, 36, 0.87),
        ],
        ("Galet", "Massettes", "Massettes", "Iris", "Linaigrette"),
    )

    # Le méandre inférieur du ressaut se lit du haut et depuis la grève ouest.
    for signe in (-1, 1):

        def aval(t):
            axe = [14, 18, 24, 28, 33, 40, 47, 54, 60, 74, 84]
            b = np.interp(
                t,
                axe,
                [14.2, 14.0, 14.0, 14.0, 12.8, 9.0, 11.0, 14.8, 16.0, 17.8, 15.1]
                if signe > 0
                else [14.5, 14.8, 14.8, 14.8, 15.8, 17.5, 18.5, 17.2, 14.5, 12.8, 13.4],
            )
            return (
                5567.0 + t * 0.164 - b * 0.986 * signe,
                843.0 + t * 0.986 + b * 0.164 * signe,
                -0.986 * signe,
                0.164 * signe,
            )

        rive(
            "greve-aval",
            aval,
            [
                (18.0, 1.21, 23, 1.08),
                (23.1, 0.84, 19, 0.83),
                (27.0, 0.68, 18, 0.84),
                (42.4, 1.22, 29, 0.92),
                (56.7, 2.11, 37, 1.07),
                (69.0, 2.67, 46, 1.04),
            ]
            if signe > 0
            else [
                (21.0, 0.85, 22, 1.0),
                (27.0, 1.71, 34, 1.14),
                (39.0, 2.36, 44, 1.16),
                (52.0, 1.8, 34, 1.0),
                (72.0, 2.37, 44, 1.09),
            ],
            ("Calcaire", "Galet", "Massettes", "Fougere", "Linaigrette", "Iris"),
        )

    rng = Random(77891)
    pieds = []
    for x, z, e in [
        (1892.0, -1754.0, 0.78),
        (1896.0, -1749.0, 0.9),
        (1904.0, -1745.0, 0.85),
        (2352.0, -1197.0, 1.29),
        (2363.0, -1214.0, 1.21),
        (2383.0, -1189.0, 1.12),
        (2386.0, -1205.0, 1.18),
        (5109.0, -1829.0, 1.0),
        (5160.0, -1823.0, 0.94),
    ]:
        for j in range(32):
            k = rng.choice(
                ("Fragon", "Fougere", "Digitale", "Ronce") if x > 2200 else ("Bruyere", "Genet", "Fougere")
            )
            pieds.append(
                (
                    *carte(x + rng.gauss(0, 2.0), z + rng.gauss(0, 1.5)),
                    e * rng.uniform(0.64, 1.17),
                    SOL.index(k),
                    rng.random() * tau,
                )
            )
    s.installer_plantes(pieds, "affleurements")
