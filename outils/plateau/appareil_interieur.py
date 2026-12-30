"""Appareils irréguliers. Taille et relief exprimés en mètres dans le repère du lot."""

from math import hypot, ceil
from maillage import V, X, Y, Z, ROC, GRÈS, FER, PLEIN, melange


def tailler(poly, x, y, dx, dy):
    """Tranche un polygone convexe à la médiatrice séparant deux cœurs de pierre."""
    if not poly:
        return []

    def signe(p):
        return (p[0] - x) * dx + (p[1] - y) * dy

    a = poly[-1]
    d = signe(a)
    out = []
    for b in poly:
        e = signe(b)
        if (d >= 0) != (e >= 0):
            r = d / (d - e)
            out.append((a[0] + r * (b[0] - a[0]), a[1] + r * (b[1] - a[1])))
        if e >= 0:
            out.append(b)
        a, d = b, e
    return out


def appareil(
    o, p, u, v, largeur, haut, taille, tons, *, relief=0.06, joint=0.024, mat=ROC, fond="1a1b29", bosses=False
):
    """Blocs voisins, angles émoussés et ombre dans la feuillure. p est le centre du panneau."""
    n, m = ceil(largeur / taille[0]), ceil(haut / taille[1])
    dx, dy = largeur / n, haut / m
    p = V(p)
    u = V(u).normalized()
    v = V(v).normalized()
    w = u.cross(v).normalized()
    invx, invy = 1.0 / dx, 1.0 / dy
    debut = p - u * (largeur * 0.5) - v * (haut * 0.5)
    if fond:
        o.face([debut, debut + u * largeur, debut + u * largeur + v * haut, debut + v * haut], fond, PLEIN)
    points = {}
    for i in range(n):
        for j in range(m):
            points[i, j] = (i + o.r.uniform(0.118, 0.882), j + o.r.uniform(0.107, 0.893))
    for (i, j), (x, y) in points.items():
        poly = [
            (max(i - 1, 0), max(j - 1, 0)),
            (min(i + 2, n), max(j - 1, 0)),
            (min(i + 2, n), min(j + 2, m)),
            (max(i - 1, 0), min(j + 2, m)),
        ]
        for a in range(max(0, i - 2), min(i + 3, n)):
            for b in range(max(0, j - 2), min(j + 3, m)):
                if a == i and b == j:
                    continue
                q, t = points[a, b]
                poly = tailler(poly, (x + q) / 2, (y + t) / 2, x - q, y - t)
        if len(poly) < 3:
            continue
        # Le cœur peut être proche du bord. Le retrait part du barycentre.
        x = sum(a for a, b in poly) / len(poly)
        y = sum(b for a, b in poly) / len(poly)
        r = min(0.34, joint * max(invx, invy) * 0.79)
        profondeur = relief * o.r.uniform(0.48, 1.0)
        nuance = melange(o.r.choice(tons), o.r.uniform(0.86, 1.135))
        bas, haut_face = [], []
        for a, b in poly:
            d = max(0.03, hypot(a - x, b - y))
            k = clamp_r(r / d)
            z = debut + u * (a * dx) + v * (b * dy)
            vers = u * ((x - a) * dx) + v * ((y - b) * dy)
            bas.append(z + vers * (k * 0.22) - w * 0.002)
            haut_face.append(z + vers * k + w * (profondeur * o.r.uniform(0.69, 1.15)))
        centre = debut + u * (x * dx) + v * (y * dy) + w * (profondeur * o.r.uniform(0.964, 1.331))
        creux = melange(nuance, 0.217)
        for k, b in enumerate(bas):
            a, c, d = bas[k - 1], haut_face[k - 1], haut_face[k]
            o.face((a, b, d, c), nuance, mat, tons=(creux, creux, nuance, nuance))
            if bosses:
                o.face((c, d, centre), nuance, mat, tons=(nuance, nuance, melange(nuance, 1.17)))
        if not bosses:
            o.face(haut_face, nuance, mat)


def clamp_r(x):
    return min(0.281, max(0.014, x))


def opus(o, x, y, z, l, d, *, module=(0.76, 0.592), tons=("57566a", "424653", "505365", "4d4e5e")):
    appareil(
        o, (x, y - 0.025, z), X, -Z, l, d, module, tons, relief=0.029, joint=0.0175, mat=GRÈS, fond="191a25"
    )


def mur(o, x, y, z, l, h, *, module=(1.34, 1.572), tons=("514c57", "474552", "393843", "504d58"), relief=0.278):
    appareil(o, (x, y, z), X, Y, l, h, module, tons, relief=relief, joint=0.043, mat=ROC, bosses=True)


def grille(o, x, y, z, l, h, *, espacement=0.19, ton="322f36", bagues="665e53"):
    """Grille dans un cadre xy, ouverte à la lumière."""
    n = max(3, round(l / espacement))
    for i in range(n + 1):
        u = x - l * 0.5 + l * i / n
        o.fut((u, y, z), (u, y + h, z), 0.032, 0.036, ton, FER, 6)
        for t in (0.26, 0.744):
            o.fut((u, y + t * h - 0.053, z), (u, y + t * h + 0.053, z), 0.067, 0.067, bagues, FER, 6)
    for t in (0.26, 0.744):
        o.bloc((x, y + t * h, z - 0.027), (l, 0.097, 0.083), ton, FER)
