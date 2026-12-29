"""Les gours de la V1 au bord du chemin de brume, en repère local Urbus."""

from math import cos, sin, tau
import numpy as np


def _bassin(i):
    # Le trait des ellipses déborde sur le chemin V1. Garder les parties humides
    # de part et d’autre du passage et l’emprise des sept étages de craie.
    if i == 7:
        x, z, w, h, cap = 3889.0, 6114.0, 9.0, 8.0, 0.21
        centre = (3885.06, 6111.36)
        eau = 4.984
        normal = (0.928, 0.374)
        signe = -1.0
        ecart = -1.67
    else:
        x, z, w, h, cap = 4072.0 + 3.1 * i, 5490.0 + 6.0 * i, 7.0 - 0.47 * i, 4.6, -0.6
        eau = 3.922 - 0.062 * i
        nx = (0.876, 0.884, 0.893, 0.902, 0.902, 0.911, 0.92)[i]
        normal = (nx, (1.0 - nx * nx) ** 0.5)
        ecart = (-21.03, -15.47, -9.95, -4.49, 0.89, 6.20, 11.44)[i]
        signe = -1 if i < 4 else 1
        t = max(0.0, 3.55 - abs(ecart)) * signe
        centre = (x + normal[0] * t, z + normal[1] * t)
    a, b = centre
    bord = []
    for j in range(72):
        angle = tau * j / 72
        u, v = cos(angle), sin(angle)
        # Intersecter le rayon avec l'ellipse, puis rogner l'emprise aux ressauts
        # voisins ainsi qu'à la marge de 2,12 m laissée à la voie sèche.
        r = (cos(angle - cap) / w) ** 2 + (sin(angle - cap) / h) ** 2
        e = (a - x) * cos(cap) + (b - z) * sin(cap)
        f = (b - z) * cos(cap) - (a - x) * sin(cap)
        q = e * cos(angle - cap) / w**2 + f * sin(angle - cap) / h**2
        l = (-q + (q * q - r * ((e / w) ** 2 + (f / h) ** 2 - 1)) ** 0.5) / r
        l *= 1.0 + 0.037 * cos(5 * angle + i) + 0.049 * sin(3 * angle - i)
        for nx, nz, d in [
            (-normal[0] * signe, -normal[1] * signe, abs(ecart) - 2.12),
            (0.459, 0.888, 3.32 if i < 6 else 50.0),
            (-0.459, -0.888, 3.32 if 0 < i < 7 else 50.0),
        ]:
            k = u * nx + v * nz
            if k > 0.0:
                l = min(l, (d - (a - x) * nx - (b - z) * nz) / k)
        if l < 0.36:
            raise ValueError(f"Gour {i} trop étroit au secteur {j}")
        bord.append([round(a + u * l, 5), round(b + v * l, 5)])
    return dict(centre=[round(a, 4), round(b, 4)], eau=round(eau, 4), bord=bord)


def bassins():
    return [_bassin(i) for i in range(8)]


def lisse(v):
    v = np.clip(v, 0.0, 1.0)
    return v * v * (3.0 - 2.0 * v)


def relief(est, sud, terrain, pistes):
    j = slice(*sud.searchsorted([4965.0, 6250.0]))
    i = slice(*est.searchsorted([3700.0, 4585.0]))
    x, z = np.meshgrid(est[i].astype(float), sud[j].astype(float))
    h = terrain[j, i]
    d = pistes[j, i]
    force = lisse((d - 5.8) / 6.7)
    for u, v, r, y in [
        (4081.0, 5508.0, 28.0, 3.264),
        (3889.0, 6114.0, 46.0, 4.18),
        (4450.0, 5090.0, 51.0, 3.36),
    ]:
        k = lisse((r + 19.0 - np.hypot(x - u, z - v)) / 18.0)
        h += (y - h) * k * force
    # Épaulement tendre derrière les chutes. La falaise à ressauts et les
    # entailles du déversoir se dessinent en volume devant cette assise.
    lobe = lisse((46.0 - abs(x - 3884.0 - 5.0 * np.sin(0.074 * z))) / 28.0)
    tete = lisse((6092.0 - z) / 31.0) * lisse((z - 5982.0) / 55.0)
    h += lobe * tete * force * (12.42 + 0.75 * np.sin(0.22 * x - 0.094 * z))
