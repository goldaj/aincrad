"""Fentes et dépôts locaux du plateau. Les assises ont le même tirage aux deux portées."""

from functools import cache
from math import ceil, sin
from random import Random

from mathutils import Vector as V

from ensembles_blender import radial, limbe
from maillage import MOUSSE, Y, rotation
from rocailles_blender import lame
from terrain import ORIGINE, PAS, grille_exportee, triangle


@cache
def grille():
    return grille_exportee()


def cote(x, z):
    return float(triangle(grille(), (x - ORIGINE[0]) / PAS, (z - ORIGINE[1]) / PAS))


def diaclases(colonnes, graine, centre, densite, saillie):
    """Recouper les grands flancs sur la hauteur. Un joint se perd puis revient plus bas."""
    hasard = Random(graine)
    resultat = []
    for i, droite in enumerate(colonnes):
        gauche = colonnes[i - 1]
        longueur = (droite[0] - gauche[0]).length
        n = max(1, ceil(longueur / densite))
        for j in range(1, n):
            k = (j + hasard.uniform(-0.29, 0.29)) / n
            milieu = [a.lerp(b, k) for a, b in zip(gauche, droite)]
            dehors = milieu[0] - centre
            dehors.y = 0.0
            dehors.normalize()
            biais = hasard.uniform(-0.88, 0.74)
            relief = hasard.uniform(-0.82, 1.0) * saillie
            cime = hasard.uniform(-0.96, 0.79) * saillie
            lit = hasard.uniform(-0.81, 0.71) * saillie
            for rang, p in enumerate(milieu):
                haut = rang >= len(droite) - 2
                t = rang / (len(droite) - 1)
                p += dehors * relief * (0.67 - 0.18 * t if haut else 1.0)
                p += Y * (cime if haut else lit if rang else 0.0)
                p += Y.cross(dehors) * (t * biais)
            manque = milieu[-3].y + 0.146 - milieu[-2].y
            if manque > 0:
                milieu[-2].y += manque
                milieu[-1].y += manque
            resultat.append(milieu)
        resultat.append(droite)
    return resultat


def dalle(o, fin, nature, graine, x, z, w, d, h, a):
    """Reprendre la pente et les cassures des triangles de marche sous le socle."""
    r = max(w, d)
    y = cote(x, z)
    gx = (cote(x + r, z) - cote(x - r, z)) / (2 * r)
    gz = (cote(x, z + r) - cote(x, z - r)) / (2 * r)
    enfoui = max(abs(y + u * gx + v * gz - cote(x + u, z + v)) for u, v in ((r, 0), (-r, 0), (0, r), (0, -r)))
    lame(
        o,
        V((x, y, z)) - o.centre,
        fin,
        nature,
        graine,
        w,
        d,
        h,
        a,
        gx,
        gz,
        enfoui + 0.244 * h + 0.083 * r + 0.024,
    )


def fougere(o, r, p, e):
    """Une rosette couchée de petites frondes pennées, ancrée au pied de la roche."""
    for i in range(8):
        u = radial(i * 2.4 + r.uniform(-0.31, 0.31))
        v = Y.cross(u)
        ton = r.choice(("54834b", "73973e", "729849", "46734b"))
        t = e * r.uniform(0.614, 1.0)

        def point(a):
            return p + (Y * (1.9 * a - 1.42 * a * a) + u * a) * t

        for j in range(7):
            a = 0.136 + j * 0.118
            largeur = 0.178 * sin(2.94 * a) ** 0.63
            q = point(a)
            for s in (-1, 1):
                m = q + (s * v * 0.46 + u * 0.36 + Y * 0.23) * largeur * t
                pointe = q + (s * v + u * 0.93 + Y * 0.18) * largeur * t
                limbe(o, [q, m - u * 0.054 * t, pointe, m + u * 0.054 * t], ton, coeur=m + Y * 0.027 * t)
            limbe(
                o,
                [
                    point(a),
                    point(a + 0.06) - v * 0.009 * t,
                    point(a + 0.132),
                    point(a + 0.06) + v * 0.009 * t,
                ],
                "98ac55",
            )


def pied_defile(o, fin):
    """Talus d'éboulis à découvert dans le défilé et petits replis ombragés en vis-à-vis."""
    for i, (x, z, s, e, h) in enumerate(
        (
            (2344.0, -1184.0, 1, 2.1, 2.48),
            (2347.0, -1197.0, 1, 3.8, 5.46),
            (2354.0, -1202.0, 1, 2.6, 2.82),
            (2366.1, -1219.4, 1, 3.48, 8.17),
            (2368.5, -1222.1, 1, 2.65, 4.52),
            (2376.0, -1228.0, 1, 2.4, 3.12),
            (2389.3, -1187.0, -1, 2.8, 3.6),
            (2388.8, -1195.6, -1, 3.32, 6.18),
            (2391.4, -1210.7, -1, 2.37, 2.61),
            (2391.8, -1219.1, -1, 2.13, 3.84),
        )
    ):
        r = Random(60173 + i)
        # Chaque arête a son axe propre. Les éléments franchissables restent sous 9 cm.
        for j in range(42):
            taille = (
                e if j == 0 else e * r.uniform(0.4, 0.91) * 0.884**j if j < 10 else r.uniform(0.08, 0.414)
            )
            haut = h if j == 0 else taille * r.uniform(0.672, 1.431) if j < 10 else min(0.089, taille * 0.338)
            a = 1.98 + r.uniform(-0.536, 0.271)
            u = x + s * (0 if j == 0 else e * r.uniform(0.49, 1.64 if j < 10 else 2.45))
            v = z if j == 0 else z + r.gauss(0.0, 2.814)
            if abs(u - 2363.0 + (v + 1176.0) * 0.35) < 6.31 + taille:
                continue
            if fin or haut > 0.09:
                dalle(
                    o,
                    fin,
                    "ardoise" if j % 3 else "schiste",
                    13615 + i * 130 + j,
                    u,
                    v,
                    taille,
                    taille * 0.796,
                    haut,
                    a,
                )
        if fin:
            for j in range(19):
                u = x + s * e * r.uniform(1.18, 2.23)
                v = z + r.gauss(0.0, 2.67)
                if abs(u - 2363.0 + (v + 1176.0) * 0.35) < 7.12:
                    continue
                q = V((u, cote(u, v) - 0.038, v)) - o.centre
                if j % 3 == 0:
                    fougere(o, r, q, r.uniform(0.547, 1.519))
                else:
                    o.boule(
                        q,
                        (r.uniform(0.243, 0.95), r.uniform(0.118, 0.357), r.uniform(0.378, 0.932)),
                        r.choice(("587a47", "818752", "657640")),
                        MOUSSE,
                        7,
                        4,
                    )


def eboulis_mur(o, graine, fin, p, w, d, h, a):
    """Mortier, claveaux tombés et fragments contre le rempart oriental."""
    r = Random(graine + 74191)
    u, _, v = rotation(a)
    for k in range(13):
        s = r.choice((-1, 1))
        taille = r.uniform(0.31, 0.89) if k < 4 else r.uniform(0.081, 0.346)
        haut = taille * r.uniform(0.51, 0.91) if k < 4 else min(0.084, 0.31 * taille)
        q = p + o.centre + v * (s * (d + r.uniform(-0.179, 1.87))) + u * r.uniform(-w, w)
        angle = a + r.uniform(-1.06, 1.46)
        if fin or haut > 0.09:
            dalle(o, fin, "sable", graine + k, q.x, q.z, taille, taille * 0.73, haut, angle)
    if fin and h > 2.7:
        for k in range(3):
            q = p + o.centre + v * (d + r.uniform(0.48, 2.14)) + u * r.uniform(-w, w)
            q.y = cote(q.x, q.z) - 0.037
            fougere(o, r, q - o.centre, r.uniform(0.74, 1.379))
