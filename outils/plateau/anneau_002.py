"""Tour 002, niveau 20, union des salles et accès obliques de la V1.

L'arène et la montée se raccordent au bout de trois ouvertures droites.
Les murs suivent le pourtour réel, sans cloisons au milieu d'un passage.
"""

from math import hypot
from itertools import pairwise

from maillage import V, Y, BLOC, GRÈS, LAITON, melange


def _bords(poly):
    yield from pairwise(poly + [poly[0]])


def _oriente(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _aire(p):
    return 0.5 * sum(a[0] * b[1] - a[1] * b[0] for a, b in _bords(p)) if p else 0.0


def _lerp(a, b, f):
    return tuple(c + f * (d - c) for c, d in zip(a, b))


def _couper(poly, a, b):
    # Le même point est renvoyé pour les deux rives de la découpe.
    dedans, dehors = [], []
    for p, q in _bords(poly):
        u, v = _oriente(a, b, p), _oriente(a, b, q)
        if u >= -1.0e-7:
            dedans.append(p)
        if u <= 1.0e-7:
            dehors.append(p)
        if (u > 1.0e-7 and v < -1.0e-7) or (u < -1.0e-7 and v > 1.0e-7):
            t = _lerp(p, q, u / (u - v))
            dedans.append(t)
            dehors.append(t)
    return dedans, dehors


def _soustraire(poly, masque):
    # Les salles et les rectangles de couloir sont convexes.
    fin = poly
    pieces = []
    for a, b in _bords(masque):
        fin, coupe = _couper(fin, a, b)
        if _aire(fin) < 1.0e-7:
            return [poly]
        if _aire(coupe) > 1.0e-7:
            pieces.append(coupe)
    return pieces


def _segment(a, b, r, amont=0.0, aval=0.0):
    dx, dz = b[0] - a[0], b[1] - a[1]
    l = hypot(dx, dz)
    dx, dz = dx / l, dz / l

    def coin(p, d, t):
        return p[0] + d * dx - t * dz, p[1] + d * dz + t * dx

    return [
        coin(a, -amont, -r),
        coin(b, aval, -r),
        coin(b, aval, r),
        coin(a, -amont, r),
    ]


def _plan(p):
    seuils = []
    cellules = []
    for x, z, w, d, typ in p.pieces:
        if (x, z) == (0, 0):
            continue
        cellules.append(
            [
                (x - w / 2, z - d / 2),
                (x + w / 2, z - d / 2),
                (x + w / 2, z + d / 2),
                (x - w / 2, z + d / 2),
            ]
        )
    a, b, c = p.axe[:3]
    cellules.append(_segment(a, b, 3.2, 0.0, 1.714))
    cellules.append(_segment(b, c, 3.2, 1.714))
    seuils.append(cellules[-1][1:3])
    cellules.append(_segment(p.axe[4], (0.0, -112.8), 3.2))
    seuils.extend([cellules[-1][1:3], cellules[-1][::3]])
    for voie in p.annexes:
        for a, b in pairwise(voie):
            cellules.append(_segment(a, b, p.secondaire / 2, 1.665, 1.661))
    return cellules, seuils


def _union(cellules, seuils):
    sols, murs = [], []
    for i, poly in enumerate(cellules):
        faces = [poly]
        for masque in cellules[:i]:
            faces = [p for f in faces for p in _soustraire(f, masque)]
        sols.extend(faces)
        for a, b in _bords(poly):
            if any({a, b} == set(pa) for pa in seuils):
                continue
            # Découper chaque chant aux changements de voisinage.
            limites = {0.0, 1.0}
            for voisin in cellules:
                for u, v in _bords(voisin):
                    da, db = _oriente(u, v, a), _oriente(u, v, b)
                    if da * db < 0:
                        t = da / (da - db)
                        if _oriente(a, b, u) * _oriente(a, b, v) <= 1.0e-6:
                            limites.add(round(t, 9))
            for x, y in pairwise(sorted(limites)):
                if y - x < 1.0e-6:
                    continue
                q = _lerp(a, b, (x + y) * 0.5)
                ext = (q[0] + (b[1] - a[1]) * 0.00001, q[1] - (b[0] - a[0]) * 0.00001)
                if any(
                    all(_oriente(c, d, ext) > -1.0e-7 for c, d in _bords(v))
                    for v in cellules
                ):
                    continue
                murs.append((_lerp(a, b, x), _lerp(a, b, y)))
    return sols, murs


def _pt(a):
    return V((a[0], 0.0, a[1]))


def installer(g):
    import arene_002
    import racines_002

    o = g.base
    plan = g.p
    sols, murs = _union(*_plan(plan))
    for poly in sols:
        assert _aire(poly) > 0.0
        m = [_pt(p) for p in poly]
        o.face(m[::-1], "839597", BLOC)
        o.face([q + Y * 5.0 for q in m], melange(g.ton, 0.72), GRÈS)
    for i, (a, b) in enumerate(murs):
        u, v = _pt(a), _pt(b)
        n = (v - u).normalized().cross(Y)
        o.face(
            [u, v, v + Y * 5.0, u + Y * 5.0],
            melange(g.ton, 0.969 + 0.092 * g.r.random()),
            GRÈS,
        )
        if (v - u).length < 0.19:
            continue
        for ep, h, ton in [
            (0.29, 0.176, "35475d"),
            (0.08, 0.393, g.metal),
            (0.225, 4.52, "546475"),
            (0.083, 4.732, g.metal),
        ]:
            d = Y * h + n * 0.059
            g.decor.poutre(u + d, v + d, ep, ton, LAITON if ep < 0.1 else GRÈS, 0.125)
        if (v - u).length > 3.74:
            l = (v - u).length
            for j in range(max(1, round(l / 12))):
                p = u.lerp(v, (j + 0.5) / max(1, round(l / 12)))
                g.decor.fut(p, p + Y * 4.85, 0.238, 0.167, "767076", GRÈS, 8)
                for h in (0.271, 2.29, 4.177):
                    g.decor.fut(
                        p + Y * h,
                        p + Y * (h + 0.144),
                        0.285,
                        0.241,
                        g.metal,
                        LAITON,
                        10,
                    )
                if (i + j) % 3:
                    g.poser("Lanterne", p + n * 0.294 + Y * 2.613, 0.0, 0.692)
                    g.eclairer(
                        p + n * 1.23 + Y * 2.754,
                        "ffd481" if i % 2 else g.col,
                        8.94,
                        1.607,
                    )
    for voie in [plan.axe[:3], plan.axe[4:6], *plan.annexes]:
        for a, b in pairwise(voie):
            u, v = _pt(a), _pt(b)
            axe = (v - u).normalized()
            nb = max(1, round((u - v).length / 12))
            for j in range(nb):
                q = u.lerp(v, (j + 0.5) / nb)
                g.eclairer(q + Y * 3.4, g.col, 8.6, 1.25)
                if voie[0] in [plan.axe[0], plan.axe[4]]:
                    g.chevron(q, axe)
    for x, z, w, d, nom in plan.pieces:
        if (x, z) == (0, 0):
            continue
        milieu = V((x, 0.0, z))
        g.eclairer(milieu + Y * 3.853, g.col, 9.97, 2.35)
        g.poser("Mosaique5", milieu, 0.0, 0.849)
        g.poser("Suspendu2", milieu + Y * 4.824, 0.0, 1.03)
    g.porte(g.bas, -_pt(plan.entree), 19, False)
    arene_002.installer(g)
    racines_002.montee(g)
