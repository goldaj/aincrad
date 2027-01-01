"""Ferrures d'aqueduc. La roue se monte dans le plan vertical donné par son axe."""

from math import cos, sin, tau

from ensembles_blender import anneau
from maillage import BOIS, CUIVRE, FER, GRAVURE, LAITON, X, Y, Z, ÉMAIL, melange


def roue(o, centre, axe, rayon, couleurs, *, pales=16, lacunes=(), phase=0.0):
    """Deux joues, rayons doublés, augets rapportés et clavettes des jantes.

    Les supports et les prises de force sont propres au lieu. Le moyeu
    dépasse de 0,58 rayon de chaque côté de la roue. Les lacunes sont des
    indices d'augets disparus, le fer de la jante reste en place.
    """
    bronze, dorure, patine, lame, azur = couleurs
    if abs(axe.y) > 0.0001 or abs(axe.length - 1.0) > 0.0001 or rayon <= 0 or pales < 6:
        raise ValueError("Axe horizontal unitaire, rayon positif et six pales au moins")
    u = axe.cross(Y)

    def bras(a):
        return u * cos(a) + Y * sin(a)

    def point(r, t, h=0.0):
        return centre + (bras(t) * r + axe * h) * rayon

    # Une seule âme mécanique pour les deux faces de la roue.
    o.fut(
        centre - axe * rayon * 0.58, centre + axe * rayon * 0.58, 0.096 * rayon, 0.096 * rayon, bronze, FER, n=12
    )
    for s in (-1, 1):
        a = axe * rayon * s
        p = centre + a * 0.128
        for r, ep, ton, mat in (
            (0.943, 0.026, bronze, CUIVRE),
            (0.829, 0.023, dorure, LAITON),
            (0.332, 0.012, azur, ÉMAIL),
        ):
            anneau(o, p, u, Y, rayon * r, rayon * ep, ton, mat, 3 * pales)
        for t, r, v in ((0.054, 0.182, 0.152), (0.171, 0.15, 0.166), (0.433, 0.144, 0.123)):
            o.fut(
                centre + a * t,
                centre + a * (t + 0.126),
                r * rayon,
                v * rayon,
                patine if t < 0.1 else dorure,
                CUIVRE,
                12,
            )
        for i in range(pales):
            t = phase + i * tau / pales
            b = point(0.842, t, 0.128 * s)
            o.poutre(point(0.081, t, 0.108 * s), b, 0.041 * rayon, bronze, FER, 0.039 * rayon)
            o.poutre(
                point(0.28, t, 0.151 * s),
                point(0.799, t, 0.151 * s),
                0.007 * rayon,
                dorure,
                LAITON,
                0.012 * rayon,
            )
            # Ferrure ouvragée autour de la fixation.
            c = point(0.892, t, 0.128 * s)
            o.fut(c - a * 0.027, c + a * 0.027, 0.049 * rayon, 0.039 * rayon, patine, ÉMAIL, 7)
            o.fut(c + a * 0.026, c + a * 0.049, 0.022 * rayon, 0.015 * rayon, dorure, LAITON, 6)
            if i % 2 == 0:
                q = point(0.526, t + tau * 0.5 / pales, 0.128 * s)
                for k in (0, 1):
                    o.poutre(q, point(0.79, t + k * tau / pales, 0.128 * s), 0.018 * rayon, dorure, CUIVRE)
                o.poutre(q, point(0.326, t + tau * 0.5 / pales, 0.128 * s), 0.014 * rayon, patine, CUIVRE)
    for j in range(pales):
        t = phase + j * tau / pales
        a = point(0.894, t, -0.138)
        b = point(0.894, t, 0.138)
        o.fut(a, b, 0.018 * rayon, 0.018 * rayon, bronze, FER, 6)
        if j in lacunes:
            continue
        # Creux taillé en deux pans au-dessus du taquet, avec une lèvre métallique.
        p, q, r = (point(l, t + d * tau / pales) for l, d in ((0.819, -0.16), (0.957, -0.036), (1.0, 0.226)))
        ton = melange(lame, 0.84 + 0.13 * cos(j * 2.7))
        for x, y in ((p, q), (q, r)):
            d = (y - x).normalized()
            o.bloc(
                (x + y) * 0.5, ((y - x).length, 0.026 * rayon, 0.239 * rayon), ton, BOIS, (d, axe.cross(d), axe)
            )
        o.poutre(r - axe * 0.135 * rayon, r + axe * 0.135 * rayon, 0.018 * rayon, dorure, CUIVRE, 0.032 * rayon)
        for s in (-1, 1):
            v = axe * 0.118 * rayon * s
            o.face((p + v, q + v, r + v), patine, ÉMAIL)


def larme(o, pied, h, ton, reflet, metal, *, n=8):
    """Pendeloque à faces taillées. L'attache se pose à pied + Y*h."""
    o.fut(pied + Y * (0.93 * h), pied + Y * h, 0.107 * h, 0.06 * h, metal, LAITON, n)
    for i in range(n):
        a = tau * i / n
        d = X * cos(a) + Z * sin(a)
        e = X * cos(a + tau / n) + Z * sin(a + tau / n)
        q = pied + Y * (0.3 * h)
        r = pied + Y * (0.968 * h)
        t, u = q + d * (0.19 * h), q + e * (0.19 * h)
        j, k = r + d * (0.069 * h), r + e * (0.069 * h)
        f = 0.78 + 0.21 * sin(a * 3.1)
        o.face((pied, u, t), mat=GRAVURE, tons=(reflet, reflet, melange(reflet, f)), vent=(1.0, 0.83, 0.77))
        o.face(
            (t, u, k, j), mat=GRAVURE, tons=(reflet, melange(reflet, f), ton, ton), vent=(0.77, 0.83, 0.09, 0.09)
        )
