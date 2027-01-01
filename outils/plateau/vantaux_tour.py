"""Battants de la grande salle, dans leur pose de passage libre.

Les modèles sont construits autour du gond réel. La composante Y d'UV2
réserve les valeurs 11 à 14 aux quatre ouvrants de la nef. Les reprises
de la maçonnerie et les volumes de collision restent fixes.
"""

from math import cos, sin, pi
from maillage import X, Y, Z, GRÈS, ÉMAIL, LAITON, ARDOISE, melange

# Profil de la serrure, mesuré de la rencontre des deux panneaux vers le gond.
# Une moitié de l'ornement est solidaire de chaque vantail.
SERRURE = (
    (0.0, 0.145),
    (0.31, 0.119),
    (0.345, 0.356),
    (0.657, 0.356),
    (0.701, 0.226),
    (0.741, 0.193),
    (0.763, 0.071),
    (1.0, 0.061),
)


def vantail(o, gond, u, n, s, largeur, hauteur, haut=False):
    """Construire depuis la paumelle. u rejoint la serrure, n regarde la salle."""
    debut = len(o.uv2)
    marque = (13 if haut else 11) + int(s > 0)
    base = "322f45" if haut else "473936"
    plaque = "49465b" if haut else "6b5647"
    argent = "777187" if haut else "a88b65"
    relief = "8d899b" if haut else "bea074"
    e = 0.058 if haut else 0.107
    f = 0.56 if haut else 1.0
    axes = (-u * s, Y, n)

    def pt(x, y, z):
        return gond + u * (largeur * x) + Y * (hauteur * y) + n * (e + f * z)

    centre = gond + u * largeur * 0.5 + Y * hauteur * 0.5
    o.bloc(centre, (largeur, hauteur, 2 * e), base, ARDOISE, axes)
    # Panneaux embrevés, assises de largeur différente sur les deux seuils.
    rangs = 15 if haut else 12
    for i in range(rangs):
        y = (i + 0.5) / rangs
        o.taille_douce(
            pt(0.5, y, 0.007),
            (largeur * 0.982, hauteur / rangs - 0.009, 0.023 * f),
            melange(plaque, 0.984 + 0.063 * cos(i * 4.095 + s)),
            GRÈS,
            axes,
            k=0,
            coupe=0.008,
        )
    for x in (0.038, 0.966):
        o.bloc(pt(x, 0.5, 0.021), (0.052 * largeur, hauteur, 0.051 * f), argent, GRÈS, axes)
    for y in (0.017, 0.984):
        o.bloc(pt(0.5, y, 0.034), (0.965 * largeur, 0.027 * hauteur, 0.049 * f), argent, GRÈS, axes)
    # Un filet double, sable et laiton, court derrière les croisillons.
    milieu = 0.425 if not haut else 0.252
    o.bloc(pt(milieu, 0.5, 0.027), (0.302 * largeur, 0.979 * hauteur, 0.032 * f), base, ARDOISE, axes)
    if haut:
        # Les losanges du palier appartiennent aux piédroits de la baie.
        # Laisser libre la table du vantail, derrière la tige de la clef.
        for x in (0.094, 0.908):
            o.bloc(pt(x, 0.5, 0.026), (0.017, hauteur, 0.023), argent, GRÈS, axes)
    else:
        for a in (-1, 1):
            for d, saillie, ep, c in ((0.172, 0.028, 0.029, argent), (0.148, 0.051, 0.011, relief)):
                o.bloc(
                    pt(milieu + a * d, 0.5, saillie), (ep * largeur, 0.986 * hauteur, 0.024 * f), c, LAITON, axes
                )
        for i in range(8):
            y = (i + 0.5) / 8
            o.fut(pt(milieu, y, 0.031), pt(milieu, y, 0.079), 0.078 * f, 0.049 * f, relief, LAITON, n=4)
            for sx in (-1, 1):
                b = pt(milieu + sx * 0.134, y, 0.068)
                for sy in (-1, 1):
                    a = pt(milieu, y + sy / 16, 0.068)
                    o.poutre(a, b, 0.061 * f, argent, LAITON, 0.083 * f)

    # Rosace ajourée, bordée de la demi-clef en fonte patinée.
    def clef(k, y, z):
        return pt(0.991 - k * (0.925 if haut else 1.21) / largeur, y, z)

    couleur = "60566f" if haut else "836244"
    for (a, x), (b, y) in zip(SERRURE, SERRURE[1:]):
        o.face([clef(0, a, 0.052), clef(x, a, 0.052), clef(y, b, 0.052), clef(0, b, 0.052)], base, ARDOISE)
        o.poutre(clef(x, a, 0.061), clef(y, b, 0.061), 0.036 * f, couleur, LAITON)
        o.poutre(clef(x * 0.857, a, 0.057), clef(y * 0.857, b, 0.057), 0.011 * f, argent, LAITON)
    for i in range(2 if haut else 3):
        h = (0.454 if haut else 0.396) + i * 0.107
        points = [clef(0.044 + 0.175 * sin(pi * k / 14), h - 0.047 * cos(pi * k / 14), 0.068) for k in range(15)]
        o.courbe(points, 0.023 * f, argent, LAITON, n=6)
        o.boule(clef(0.054, h, 0.071), (0.035 * f, 0.061 * f, 0.031 * f), relief, ÉMAIL, n=8)
    if haut:
        for i in range(2):
            q = clef(0.145, 0.311 + i * 0.323, 0.093)
            for d in (-1, 1):
                a = q + u * 0.046 * d
                o.poutre(a, q + Y * 0.078, 0.017, argent, LAITON)
                o.poutre(a, q - Y * 0.078, 0.017, argent, LAITON)
            o.courbe(
                [q + Y * 0.078, q + Y * 0.172, clef(0.036, 0.37 + i * 0.323, 0.093)], 0.016, argent, LAITON, n=6
            )
    for y in (0.347, 0.711):
        o.fut(clef(0.125, y, 0.056), clef(0.125, y, 0.083), 0.048 * f, 0.033 * f, argent, LAITON, n=5)
    # Le revers reste lisible quand la porte a pivoté vers la nef.
    for y in (0.084, 0.249, 0.711, 0.934):
        p = centre + Y * hauteur * (y - 0.5) - n * (e + 0.019)
        o.taille_douce(p, (largeur - 0.058, 0.082, 0.052), argent, GRÈS, axes, k=0, coupe=0.011)
        for x in (-0.41, 0.0, 0.41):
            q = p + u * largeur * x
            o.fut(q - n * 0.024, q - n * 0.048, 0.032, 0.024, relief, LAITON, n=8)
    for i in range(debut, len(o.uv2)):
        o.uv2[i] = (o.uv2[i][0], 1.0 - marque)


def archivolte(o, p, r):
    """Les bandes du cintre reposent sur les mêmes piédroits que la grille."""

    def joint(s, t, rayon, z):
        h = pi * 0.5 * t
        x = (r + rayon) * sin(h)
        y = 4.847 + (1.614 + rayon) * cos(h) - 0.179 * sin(2 * h)
        return p + s * X * x + Y * y + Z * z

    for s in (-1, 1):
        for i in range(14):
            a, b = (i + 0.01) / 14, (i + 0.99) / 14
            m = joint(s, a, 0, 0.334)
            l = joint(s, b, 0, 0.334)
            # Tympan fixe côté entrée. La rotation se fait vers le fond.
            o.face([m, l, l + Y * (7.284 - l.y), m + Y * (7.284 - m.y)], "4c3a36", GRÈS)
            for j, (rayon, ep, z, ton, mat) in enumerate(
                (
                    (-0.124, 0.131, 0.423, "504644", ARDOISE),
                    (0.007, 0.071, 0.447, "96785a", LAITON),
                    (0.078, 0.244, 0.496, "887356", GRÈS),
                    (0.322, 0.047, 0.542, "b29b6d", LAITON),
                )
            ):
                points = [
                    joint(s, t, d, z) for t, d in ((a, rayon), (b, rayon), (b, rayon + ep), (a, rayon + ep))
                ]
                o.face(points, melange(ton, 1.0 + 0.037 * cos(i * 32.1 + j)), mat)
                for k in (0, 1, 3):
                    a0, b0 = points[k], points[(k + 1) % 4]
                    o.face([a0, b0, b0 - Z * (z - 0.303), a0 - Z * (z - 0.303)], ton, mat)
            if i % 2 == 1:
                q = joint(s, (a + b) * 0.5, 0.203, 0.506)
                o.fut(q - Z * 0.02, q + Z * 0.038, 0.051, 0.037, "c7a770", LAITON, n=6)
        t = p + X * (r + 0.069) * s + Z * 0.435
        for i in range(6):
            o.taille_douce(t + Y * (0.401 + i * 0.809), (0.409, 0.791, 0.436), "907453", GRÈS, k=1, coupe=0.031)
        o.bloc(t + Y * 4.829, (0.48, 0.093, 0.554), "ac9163", LAITON)
        o.bloc(t + Y * 0.941, (0.469, 1.832, 0.557), "625248", GRÈS)
