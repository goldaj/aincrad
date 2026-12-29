"""Lisières du bois de la tour. Les deux trouées laissent voir la sente et le ciel."""

from math import hypot, sin, cos
from bosquets import Station
from terrain import local

# Cheminement entre les vieux frênes déjà implantés, de la trouée vers la piste.
TRACE = (
    (2875.0, -3904.0),
    (2869.0, -3910.0),
    (2867.0, -3913.0),
    (2865.5, -3915.1),
    (2862.32, -3917.2),
    (2861.5, -3921.1),
    (2856.34, -3923.8),
)


def recul(x, z):
    resultat = 1.0e6
    for (a, b), (c, d) in zip(TRACE, TRACE[1:]):
        u, v = c - a, d - b
        t = max(0.0, min(1.0, ((x - a) * u + (z - b) * v) / (u * u + v * v)))
        resultat = min(resultat, hypot(x - a - u * t, z - b - v * t))
    return resultat


def peupler(semis):
    # Le soleil arrive par-dessus l'accotement occidental. Plusieurs plans
    # de rejetons encadrent la trouée, puis la section des fûts augmente.
    def libre(x, z, r):
        return recul(x, z) > 1.16 + 0.42 * r and hypot(x - 2869, z + 3910) > 2.0 + 0.18 * r

    s = Station("001/sous-bois", libre)
    for x, z, r, esp in (
        (2862.2, -3914.23, 3.54, 6),
        (2867.64, -3921.9, 3.54, 0),
        (2860.26, -3917.4, 2.4, 4),
        (2869.22, -3918.2, 2.55, 3),
        (2865.92, -3925.28, 3.08, 6),
        (2871.98, -3930.26, 4.14, 6),
        (2873.86, -3914.47, 3.88, 7),
        (2876.05, -3917.47, 2.74, 4),
        (2848.12, -3920.17, 3.16, 6),
        (2846.36, -3925.56, 3.41, 7),
        (2843.21, -3929.18, 3.63, 0),
        (2847.52, -3931.17, 3.74, 4),
        (2845.4, -3938.34, 4.95, 6),
        (2840.2, -3936.38, 4.03, 7),
    ):
        s.pied(x, z, r, esp, 0.548)
    front = (19, 19, 3, 3, 15)
    futs = (0, 3, 4, 6, 6, 7)
    for ligne, d, r in (
        ([(2846, -3824), (2866, -3851), (2879, -3890), (2888, -3929), (2881, -3954)], 21.0, 3.66),
        ([(2811, -3843), (2821, -3866), (2836, -3918), (2832, -3949), (2841, -3970)], 19.0, 3.41),
        ([(2846, -3964), (2840, -3935), (2842, -3926), (2834, -3898)], 8.6, 2.61),
        ([(2860, -3946), (2885, -3940), (2897, -3931)], 13.0, 3.96),
    ):
        s.bande(ligne, d, r, futs, 0.513, 0.83)
    s.planter(semis, "sous-bois")
    s = Station("001/sous-bois/jeunes", libre)
    # Sous-étage. Encadrement asymétrique des passages, y compris au retour.
    for ligne, d, r in (
        ([(2863.86, -3910.8), (2860.28, -3913.97), (2861.2, -3916.8)], 1.86, 0.756),
        ([(2869.14, -3916.68), (2865.46, -3917.32), (2863.4, -3921.42), (2863.6, -3924.8)], 1.79, 0.766),
        ([(2869.7, -3911.77), (2872.43, -3912.6), (2875.42, -3913.3)], 1.7, 0.926),
        ([(2859.9, -3926.91), (2869.97, -3926.66), (2876.8, -3920.2)], 3.31, 1.26),
        ([(2860.9, -3906.3), (2864.67, -3907.8), (2867.7, -3905.0)], 2.7, 0.766),
        ([(2848.1, -3927.7), (2845.1, -3932.86), (2844.22, -3937.44)], 2.8, 1.63),
        ([(2859.3, -3919.14), (2858.72, -3913.34), (2857.4, -3905.0)], 1.7, 0.826),
        ([(2826, -3820), (2832, -3844), (2841, -3874)], 4.46, 1.54),
        ([(2842, -3829), (2854, -3867), (2851, -3879), (2860, -3901)], 5.0, 1.43),
        ([(2848, -3932), (2844, -3956), (2847, -3971)], 4.58, 1.43),
        ([(2866, -3983), (2867, -3967), (2864, -3961), (2865, -3943)], 6.4, 1.84),
    ):
        s.bande(ligne, d, r, front, 1.71, 0.554)
    # Les arbustes bas se traversent comme les massifs de fougères.
    # Leur ramure ouverte et leur hauteur ne justifient pas un tronc porteur.
    for a, b, r, esp in s.tiges:
        x, z = local(a, b)
        hauteur = min(1.84, 1.43 * r + 0.07)
        s.semer(x, z, hauteur, "Troene" if esp == 3 else "Myrtille")
    s.tiges.clear()
    s.planter(semis, "rejets")

    # Les fougères entrent sur les bords. Limiter les taches de fleurs aux
    # intervalles ensoleillés. La clairière d'Aria demeure plus au nord.
    s = Station("001/rejets", lambda x, z, r: recul(x, z) > 0.791)
    humide = ("Fougere", "Scolopendre", "Fragon", "Myrtille", "Scolopendre", "Myrtille", "Troene")
    clair = ("Scolopendre", "Anemone", "Myrtille", "Scolopendre", "Avoine")
    for x, z, rayon, e, n in (
        (2866.92, -3911.04, 1.361, 1.28, 48),
        (2867.63, -3914.8, 1.27, 1.14, 40),
        (2864.1, -3913.52, 1.843, 1.37, 63),
        (2866.37, -3917.3, 1.79, 1.34, 72),
        (2861.3, -3916.4, 1.79, 1.12, 47),
        (2859.86, -3919.5, 1.71, 1.37, 78),
        (2863.62, -3921.21, 2.18, 1.19, 64),
        (2861.8, -3924.38, 2.6, 1.43, 62),
        (2870.31, -3912.57, 2.14, 1.73, 49),
        (2868.2, -3907.83, 1.36, 1.39, 53),
        (2864.6, -3909.8, 2.23, 1.32, 54),
        (2862.4, -3911.7, 1.4, 1.82, 47),
        (2872.0, -3926.1, 3.7, 1.7, 59),
    ):
        s.touffe(x, z, rayon, rayon * 0.73, n // 3, humide, e * 0.836, s.r.random() * 3.0)
        s.touffe(x + 0.24, z - 0.47, rayon * 0.797, rayon * 0.56, n // 9, clair, 0.683, s.r.random() * 3.0)
    # Lacunes irrégulières entre souches et ronces le long de la route.
    for _ in range(156):
        z = s.r.uniform(-3980.0, -3807.0)
        x = 2856.3 - 0.00163 * (z + 3939.0) ** 2 + s.r.choice((-1, 1)) * s.r.uniform(3.76, 13.4)
        e = 0.96 + 0.389 * sin(z * 0.213 - x * 0.109)
        f = 0.85 + 0.199 * cos(x * 0.352 + z * 0.127)
        s.touffe(x, z, f * 1.52, e * 3.0, s.r.randint(6, 14), humide if f > 0.85 else clair, 1.33 * f, 0.181)
    s.planter(semis, "frondes")
