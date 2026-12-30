"""Roses en pierre dans le plan XY. Chaque couleur de verre appartient à une pièce.

Le rayon extérieur est donné depuis le centre jusqu'au dernier larmier.
La profondeur est positive vers le visiteur. Le nombre de lancettes reste
constant aux deux premières distances pour conserver la silhouette du dessin.
"""

from math import cos, sin, tau, pi
from random import Random

from maillage import ÉMAIL, GRÈS, FER, CUIVRE, PATE, melange
from profils import tour, cercle, ogive, voussure

CENDRE = "847967"
PALE = "f1e4c4"
BLANC = "fff4e1"
FER_BLANC = "bcbaa6"
PLOMB = "373c35"
TEINTES = ("2f504f", "284340", "264443", "2a4445", "345553", "293e43", "344946", "365456")


def demi_porte(m, rayon, depart, fleche, base=0):
    return [(rayon, base)] + [(x, y + depart) for x, y in ogive(rayon, fleche, m.echelle(19, 10, 5))]


def fond(m, profil, z, ton, mat):
    """Remplir un tympan en bandes. Les points doivent tendre vers l'axe."""
    for (a, y), (b, h) in zip(profil, profil[1:]):
        if h <= y:
            continue
        p = [(-a, y, z), (a, y, z), (b, h, z)]
        if b > 0.0001:
            p.append((-b, h, z))
        m.face(p, ton, mat)


def chanfrein(m, p, q, z, v, ton, mat=GRÈS):
    """Deux arcs homologues. Le premier est dans le fond de l'ébrasement."""
    if len(q) != len(p):
        raise ValueError("Échantillonnages d'ogive incompatibles")
    for s in (-1, 1):
        for (x, y), (a, b), (u, h), (t, k) in zip(p, p[1:], q, q[1:]):
            pts = [(s * x, y, z), (s * u, h, v), (s * t, k, v), (s * a, b, z)]
            # La pointe peut être commune aux deux arches.
            if pts[2] == pts[3]:
                pts.pop()
            m.face(pts[::s], ton, mat)


def fenetre(m, x, y, z, w, h, *, barreaux=2, ton=PALE, verre="354942", ep=0.085):
    """Deux ou trois lancettes sous une ogive. Aucune fenêtre d'habitation."""
    with m.repere(x, y, z):
        r = w * 0.5
        a = h - r * 1.52
        clef = demi_porte(m, r, a, h - a)
        fond(m, clef, 0.038, verre, ÉMAIL)
        large = demi_porte(m, r + ep * 1.7, a, h - a + ep * 2.37)
        chanfrein(m, clef, large, 0.04, ep * 1.91, CENDRE)
        if not m.lisible:
            return
        voussure(m, large, ep * 1.87, ep, ton, n=6)
        m.bloc((0, -ep * 1.454, 0.086), (w + ep * 7.61, ep * 2.91, ep * 6.912), ton, GRÈS)
        if barreaux > 1:
            for i in range(barreaux):
                x = w * ((i + 0.5) / barreaux - 0.5)
                pr = demi_porte(m, r / barreaux - 0.028, a, r * 1.42 / barreaux)
                with m.repere(x):
                    voussure(m, pr, 0.132, ep * 0.603, ton, n=5)
                    if m.pres:
                        for k in range(1, 5):
                            m.bloc((0, k * a / 5, 0.064), (w / barreaux, 0.02, 0.041), PLOMB, FER)
            if m.pres:
                cercle(m, (0, a + r * 0.977, 0.081), r * 0.218, ep * 0.626, ton, GRÈS, 14, pans=5)


def rose(m, x, y, z, rayon, divisions, *, petite=False):
    """Rayons, rang de lobes et quadrilobes réunis par des bagues en ressaut."""
    r = rayon
    g = Random(divisions * 5321 + 61)
    n = m.echelle(divisions * 4, divisions * 3, max(16, divisions))

    def point(a, c, p):
        return r * c * sin(a), r * c * cos(a), p * r

    with m.repere(x, y, z):
        m.disque(0, 0, 0.026 * r, r * 0.984, "5a5245", PATE, n, 0.044 * r)
        m.disque(0, 0, 0.047 * r, r * 0.901, "2e4240", ÉMAIL, n, 0.017 * r)
        if m.lisible:
            section = [
                (0.006, 1.0),
                (0.041, 0.988),
                (0.054, 0.966),
                (0.053, 0.952),
                (0.072, 0.947),
                (0.082, 0.915),
                (0.063, 0.897),
                (0.059, 0.884),
                (0.045, 0.882),
                (0.042, 0.85),
            ]
            tour(m, (0, 0, 0), [(a * r, b * r) for a, b in section], PALE, GRÈS, n, frontal=True, nuance=0.021)
        else:
            cercle(m, (0, 0, 0.074 * r), 0.926 * r, 0.051 * r, PALE, GRÈS, n, pans=4)
        if petite:
            for i in range(divisions):
                o = point(i * tau / divisions, 0.578, 0.068)
                cercle(m, o, r * 0.261, r * 0.044, BLANC, GRÈS, m.echelle(15, 9, 6), pans=4)
            cercle(m, (0, 0, 0.069 * r), 0.273 * r, r * 0.037, PALE, GRÈS, 16, pans=4)
            return
        d = tau / divisions
        for i in range(divisions):
            a = d * i
            b = a + d
            teinte = g.choice(TEINTES)
            if m.pres:
                for t, u in [(0.156, 0.34), (0.34, 0.52), (0.52, 0.655)]:
                    k = g.uniform(0.946, 1.116)
                    for j in (0, 1):
                        l = a + j * d * 0.5
                        h = l + d * 0.5
                        m.face(
                            [point(l, t, 0.056), point(h, t, 0.056), point(h, u, 0.056), point(l, u, 0.056)],
                            melange(teinte, g.uniform(0.94, 1.056) * k),
                            ÉMAIL,
                        )
                    m.fut(
                        point(a, u, 0.058), point(b, u, 0.058), 0.0014 * r, 0.0015 * r, PLOMB, FER, 4, cap=False
                    )
                m.fut(
                    point(a + d * 0.5, 0.162, 0.059),
                    point(a + d * 0.5, 0.653, 0.059),
                    0.0017 * r,
                    0.0016 * r,
                    PLOMB,
                    FER,
                    4,
                    cap=False,
                )
            m.fut(
                point(a, 0.136, 0.075),
                point(a, 0.57, 0.075),
                0.0129 * r,
                0.0131 * r,
                BLANC,
                GRÈS,
                m.echelle(7, 5, 4),
                cap=False,
            )
            if not m.lisible:
                continue
            # Les arcades se referment aux extrémités des rayons.
            samp = m.echelle(11, 6, 3)
            pts = []
            for j in range(samp + 1):
                q = pi * j / samp
                pts.append(point(a + d * 0.5 * (1.0 - cos(q)), 0.565 + 0.096 * sin(q), 0.074))
            m.courbe(pts, r * 0.0107, BLANC, GRÈS, n=m.echelle(5, 4, 4), cap=False, lisser=True)
            a += d * 0.5
            m.disque(*point(a, 0.767, 0.06), 0.083 * r, teinte, ÉMAIL, m.echelle(18, 9, 6), 0.007 * r)
            cercle(m, point(a, 0.768, 0.071), r * 0.087, r * 0.0105, PALE, GRÈS, m.echelle(19, 9, 6), pans=4)
            if m.pres:
                # Quatre lobes autour d'un petit œil, sur un contour commun.
                lobes = []
                for j in range(25):
                    q = tau * j / 24
                    rad = 0.049 + 0.0159 * cos(4 * q)
                    lobes.append(point(a + rad * sin(q) / 0.768, 0.768 + rad * cos(q), 0.073))
                m.courbe(lobes, r * 0.0062, FER_BLANC, GRÈS, n=4, cap=False, lisser=True)
                m.boule(point(a - d * 0.5, 0.676, 0.074), (0.017 * r,) * 3, PALE, GRÈS, 6, 3)
                for k in (0, 1):
                    q = 0.738 + 0.064 * k
                    cercle(m, point(a - d * 0.5, q, 0.069), 0.021 * r, 0.0061 * r, PALE, GRÈS, 8, pans=4)
                # Petit chapiteau dans l'évasement du rayon.
                m.disque(*point(a - d * 0.5, 0.549, 0.093), 0.0318 * r, BLANC, GRÈS, 8, r * 0.014)
                m.fut(
                    point(a - d * 0.5, 0.541, 0.075),
                    point(a - d * 0.5, 0.567, 0.075),
                    r * 0.018,
                    r * 0.0194,
                    PALE,
                    GRÈS,
                    6,
                )
            m.disque(*point(a, 0.146, 0.08), r * 0.0273, "544b35", CUIVRE, 7, r * 0.018)
            m.disque(*point(a - d * 0.5, 0.138, 0.075), r * 0.021, BLANC, GRÈS, 6, r * 0.027)
        for t, ep, ton in [
            (0.117, 0.012, PALE),
            (0.17, 0.013, BLANC),
            (0.668, 0.012, PALE),
            (0.867, 0.014, FER_BLANC),
            (0.938, 0.012, BLANC),
        ]:
            if not m.lisible and t not in (0.117, 0.668):
                continue
            cercle(m, (0, 0, r * 0.075), r * t, r * ep, ton, GRÈS, n, pans=m.echelle(6, 4, 4))
        m.disque(0, 0, r * 0.061, r * 0.115, PALE, GRÈS, divisions, 0.053 * r)
        if m.lisible:
            m.disque(0, 0, r * 0.091, r * 0.083, BLANC, GRÈS, divisions, 0.014 * r)
            cercle(m, (0, 0, r * 0.099), r * 0.056, r * 0.0043, PALE, GRÈS, divisions, pans=5)
