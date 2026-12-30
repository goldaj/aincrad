"""Relief de la cuvette du 002 et passage à pied à la mesa, en mètres locaux.

L020, traduction chinoise de Rondo. L'ovale herbeux et la gorge sont
décrits. Orientation, seuils et profil de l'accès sont des choix du projet.
"""

import numpy as np


def lisser(t):
    x = np.clip(t, 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)


def montee(q):
    """Le sentier non empierré se dégage dans le versant, hors axe V1."""
    depart = q.pistes["bassin"][499]
    jalons = np.array(
        [
            depart[:2],
            [141.0, 4028.0],
            [119.0, 4065.0],
            [103.0, 4094.0],
            [80.0, 4120.0],
            [71.0, 4144.0],
            [66.0, 4166.0],
            [66.0, 4179.0],
        ]
    )
    cumul = np.r_[0.0, np.linalg.norm(np.diff(jalons, axis=0), axis=1).cumsum()]
    pas = np.linspace(0.0, cumul[-1], int(cumul[-1] / 2.0) + 2)
    x, z = (np.interp(pas, cumul, v) for v in jalons.T)
    h = depart[2] + (24.9384 - depart[2]) * lisser((pas - 13.0) / (cumul[-1] - 46.0))
    return np.column_stack((x, z, h)).round(5).tolist()


def _ruban(x, z, points):
    distance = np.full_like(x, 1e6)
    cote = np.zeros_like(x)
    for (a, b, h), (u, v, k) in zip(points, points[1:]):
        dx, dz = u - a, v - b
        t = np.clip(((x - a) * dx + (z - b) * dz) / (dx * dx + dz * dz), 0.0, 1.0)
        ecart = np.hypot(x - a - dx * t, z - b - dz * t)
        ici = ecart < distance
        cote[ici] = (h + t * (k - h))[ici]
        np.minimum(distance, ecart, out=distance)
    return distance, cote


def installer(q, est, sud, terrain, route):
    # Le volume de travail se limite à l'épaule et au premier coude.
    zone = (
        slice(*sud.searchsorted([3940, 5785])),
        slice(*est.searchsorted([-85, 525])),
    )
    x, z = np.meshgrid(est[zone[1]].astype(float), sud[zone[0]].astype(float))
    h = terrain[zone]
    d = route[zone]
    # Les deux lèvres encadrent la prairie. La piste suit le grand axe.
    ovale = np.hypot((x - 160.0) / 25.0, (z - 4220.0) / 100.0)
    encoche = lisser((18.0 - np.abs(x - 160.0)) / 9.0)
    bord = lisser((ovale - 0.965) / 0.96) * (1.0 - encoche)
    fond = 3.30 + bord * (
        4.5 + 0.64 * np.cos(0.082 * z + 0.035 * x) + 0.38 * np.sin(0.16 * x)
    )
    pres = (
        lisser((3.45 - ovale) / 1.62)
        * lisser((z - 4050.0) / 64.0)
        * lisser((4360.0 - z) / 45.0)
    )
    h += (fond - h) * pres * lisser((d - 5.0) / 12.0)
    # Au sud, le pied du grès suit les sinuosités du tracé. Le creux reste
    # ouvert au ciel. Les deux côtés montent à des hauteurs différentes.
    couloir, niveau = _ruban(x, z, q.sillons["defile"][:324])
    fond_gorge = (
        16.15
        + 0.87 * np.sin(0.076 * z + 0.041 * x)
        + 0.51 * np.cos(0.105 * x - 0.035 * z)
    )
    cote = (
        27.8 + 9.1 * np.sin(0.023 * z + 0.044 * x) + 6.8 * np.cos(0.043 * z - 0.015 * x)
    )
    paroi = (
        niveau
        + 0.45 * lisser((couloir - 5.0) / 6.0)
        + cote * lisser((couloir - fond_gorge) / 7.8)
    )
    resserrement = lisser((z - 4311.0) / 30.0) * lisser((52.0 - couloir) / 28.0)
    # La seconde saignée s’ouvre sur la traverse à l’ouest. La crête
    # revient sans marche à la hauteur V1 à l’approche du rideau de lianes.
    resserrement*=lisser((5748.-z)/139.)
    secondaire,voie=_ruban(x,z,q.sillons["traverse"])
    resserrement*=lisser((secondaire-6.5)/9.)
    h += (paroi - h) * resserrement * lisser((d - 4.0) / 5.0)
    h += (voie - h)*lisser((10.-secondaire)/5.)

    # La lèvre ouest est avancée sur la grille de la V1. La reculer
    # localement pour voir le centre et la naissance du défilé à pied.
    r = np.hypot(x - 66.0, z - 4179.0)
    coteau = 24.9384 - (17.95 + 0.62 * np.sin(0.18 * x - 0.21 * z)) * lisser(
        (r - 3.1) / 16.0
    )
    angle = np.arctan2(z - 4179.0, x - 66.0)
    fenetre = lisser((angle + 1.02) / 0.57) * lisser((1.68 - angle) / 0.41)
    force = fenetre * lisser((95.0 - r) / 49.0)
    h += np.minimum(0.0, coteau - h) * force * lisser((d - 8.0) / 7.0)
    # La volée reste praticable dans le dévers naturel de la mesa.
    distance, alt = _ruban(x, z, montee(q))
    poids = (
        lisser((24.0 - distance) / 18.0)
        * lisser((d - 5.0) / 8.0)
        * (1.0 - fenetre * lisser((z - 4168.0) / 9.0))
    )
    h += (alt - h) * poids
    haut = lisser((6.6 - r) / 2.8)
    h += (24.9384 - h) * haut
