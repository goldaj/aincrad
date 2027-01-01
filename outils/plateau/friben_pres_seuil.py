"""Le seuil de l'arbre du jour. Le côté du lac reçoit un motif de soleil levant."""

from math import tau, pi, sin, cos
from fabrique_blender import (
    Y,
    point as p,
    radial as d,
    anneau,
    disque,
    cintre,
    melange,
    lanterne,
    GRÈS,
    LAITON,
    ÉMAIL,
    LAMPE,
    TRONC,
    BLOC,
)
from lexio_ville_atelier import solide, etoile
from friben_pres_plan import PORTE, SORTIE

IVOIRE = "e3cda2"
OMBRE = "9b7556"
EMERAUDE = "287167"
OR = "dbac52"
FEU = "ffe8a3"


def amande(o, q, u, v, r, ton):
    """Pierre à six facettes. Les demi-tons font tourner le relief."""
    coins = [q + u * (sin(k * pi / 3) * r * 0.493) + Y * (cos(k * pi / 3) * r) for k in range(6)]
    for s in (-1, 1):
        for i in range(6):
            o.face(
                [coins[i], q + v * (0.34 * r * s), coins[(i + s) % 6]],
                melange(ton, 1.0 + 0.23 * cos(i * 1.76)),
                ÉMAIL,
            )


def passage(g, o, c, espace):
    q, v = p(*PORTE), p(*SORTIE)
    u = Y.cross(v)
    espace.reserver(0.0, 0.0, 9.11)
    # Radier de seuil. Les deux itinéraires passent dans la même baie.
    disque(o, q - Y * 0.175, Y, 5.75, 0.419, "b59d79", GRÈS, 48)
    disque(c, q - Y * 0.168, Y, 5.75, 0.40, IVOIRE, GRÈS, 24)
    disque(o, q + Y * 0.034, Y, 2.214, 0.018, "657679", ÉMAIL, 42)
    for r in (1.89, 2.21, 4.91, 5.09, 5.47):
        anneau(o, q + Y * 0.044, u, v, r, 0.019, OR if r < 3.0 else IVOIRE, LAITON, 48)
    etoile(o, q + Y * 0.048, u, -v, 1.836, IVOIRE, 8, 0.296)
    for j in range(32):
        a, b = j * tau / 32, (j + 1) * tau / 32

        def repere(t, r):
            return q + Y * 0.049 + (u * cos(t) + v * sin(t)) * r

        o.face(
            [repere(a, 4.7), repere(0.5 * (a + b), 4.09 if j % 2 else 3.53), repere(b, 4.7)],
            EMERAUDE if j % 2 else IVOIRE,
            ÉMAIL,
        )
    h = q + Y * 4.06
    cintre(o, h, u, v, 3.98, 3.49, 1.11, 2.12, IVOIRE, GRÈS, 23, claveaux=True, cle=0.16)
    cintre(c, h, u, v, 4.0, 3.49, 1.05, 2.06, IVOIRE, GRÈS, 19)
    for s in (-1, 1):
        b = q + s * u * 5.25
        solide(o, c, b + Y * 1.67, (2.415, 4.78, 2.31), IVOIRE, BLOC, u)
        for y, longueur, e, teinte in (
            (0.09, 3.23, 0.47, OMBRE),
            (0.57, 2.931, 0.46, IVOIRE),
            (0.881, 2.73, 0.116, OR),
            (3.511, 2.63, 0.151, OR),
            (3.849, 2.91, 0.413, OMBRE),
        ):
            solide(o, c, b + Y * y, (longueur, e, longueur * 0.886), teinte, GRÈS, u)
        o.fut(b + u * s * 0.47 + Y * 4.0, b + u * s * 0.792 + Y * 6.082, 1.024, 0.572, IVOIRE, GRÈS, 8)
        disque(o, b + u * s * 0.775 + Y * 6.0, Y, 0.728, 0.277, OR, LAITON, 8)
        amande(o, b + u * s * 0.79 + Y * 7.15, u, v, 1.175, "58bcad")
        for t in (-1, 1):
            # Le bois remonte depuis les contreforts et souligne les claveaux.
            def trac(x, y, z):
                return q + s * u * x + Y * y + t * v * z

            for i in range(3):
                delta = 0.192 * (i - 1)
                o.courbe(
                    [
                        trac(7.21 - i * 0.23, -0.21, 0.56 + i * 0.422),
                        trac(6.39 - i * 0.19, 0.68, 1.16 + i * 0.081),
                        trac(5.643 + delta, 1.48, 1.287),
                        trac(5.82 - delta, 3.17, 1.249),
                        trac(5.259 - delta, 4.09, 1.27),
                        trac(4.708 - delta, 5.396, 1.11),
                        trac(3.911 - delta, 6.602, 1.122),
                        trac(2.93, 7.728 + delta, 1.097),
                    ],
                    [0.213, 0.311, 0.175, 0.094, 0.141, 0.129, 0.072, 0.033],
                    ("724c35", "99613c", "ad8045")[i],
                    TRONC,
                    8,
                )
            solide(o, None, trac(4.871, 2.17, 1.177), (0.835, 2.201, 0.094), EMERAUDE, ÉMAIL, u)
            for i in range(3):
                amande(o, trac(4.871, 1.562 + i * 0.614, 1.234), u, v, 0.322, OR)
            lanterne(o, trac(5.174, 3.218, 1.54), u, 0.816)
            g.eclairer(trac(5.174, 3.032, 1.78), "ffd695", 5.5, 0.789, 0.11)
    # Les éventails n'ont pas la même lecture depuis les deux chemins.
    for t in (-1, 1):
        w = v * t
        for r, longueur, e, ton in [
            (4.021, 3.557, 0.108, OR),
            (4.34, 3.889, 0.094, EMERAUDE),
            (4.904, 4.42, 0.107, OR),
        ]:
            anneau(o, h + w * 1.072, u, Y, r, e, ton, LAITON, 35, 0.0, pi, longueur)
        for i in range(13):
            a = pi * (i + 1) / 14
            m = h + u * (cos(a) * 4.627) + Y * (sin(a) * 4.142) + w * 1.125
            disque(o, m, w, 0.137, 0.097, EMERAUDE, ÉMAIL, 8)
            disque(o, m + w * 0.06, w, 0.071, 0.056, FEU, LAMPE, 8)
        cle = h + Y * 4.359 + w * 1.24
        disque(o, cle, w, 1.076, 0.496, OR, LAITON, 22)
        disque(o, cle + w * 0.276, w, 0.928, 0.143, EMERAUDE, ÉMAIL, 22)
        etoile(o, cle + w * 0.359, t * u, Y, 0.836, FEU, 7 if t < 0 else 8, 0.468)
        amande(o, cle + w * 0.401, u, v, 0.391, "64d4bd")
    for j in range(-5, 6):
        a = j * 0.1674
        axe = u * sin(a) + Y * cos(a)
        largeur = 0.274 if j % 2 else 0.511
        b = h + axe * 4.279
        e = b + axe * (3.28 - 0.313 * abs(j))
        o.fut(b, e, largeur, 0.031, OR if j % 2 else EMERAUDE, LAITON, 7)
        o.boule(e, (0.109, 0.141, 0.109), FEU, LAMPE, 8, 4)
        if not j % 2:
            amande(o, b + axe * 1.122 + v * 0.296, u, v, 0.454, "66b6ac")
    # Bornes séparées sur les deux branches de l'allée, jalons de lecture du retour.
    for i, angle in enumerate((0.072, 0.434, 1.352, 1.926, 2.798, 3.19, 4.558, 5.41)):
        a = d(angle)
        pos = q + a * (13.81 + 1.904 * sin(i * 2.451))
        if not espace.cases.libre(pos.x, pos.z, 1.41, retenir=True):
            continue
        pos.y = espace.sol.hauteur(pos.x, pos.z)
        b = a.cross(Y)
        solide(o, c, pos + Y * 0.378, (0.76, 1.026, 0.721), IVOIRE, GRÈS, a)
        disque(o, pos + Y * 0.904, Y, 0.57, 0.194, OMBRE, GRÈS, 8)
        disque(o, pos + Y * 1.038, Y, 0.44, 0.112, OR, LAITON, 8)
        amande(o, pos + Y * 1.472, b, a, 0.524, EMERAUDE)
        g.eclairer(pos + Y * 1.907, "9fffe0", 3.0, 0.31)
