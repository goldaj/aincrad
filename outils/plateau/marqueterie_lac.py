"""Motifs du pavillon de l'eau. Filets, barbotines et tesselles en vraie géométrie."""

from math import pi, sin, cos, tau, ceil
from random import Random

from maillage import GRÈS, ÉMAIL, LAITON, melange
from profils import cercle

NACRE, MIEL, JADE = "fff0cf", "e0a649", "4fac96"
EAU = "186275"
ENCRE = "163446"
LAGON = "4493a4"
TERRE = "b65035"
ORNEMENT = "e7bb67"


def carrelage(m, centre, rayon, *, h=0.012, unique=0):
    """Lit de mortier continu sous l'émail. Un joint entre les rangs comme entre les pièces."""
    with m.repere(*centre):
        g = Random(513 + unique)
        m.couronne(0, h - 0.028, 0, rayon, 0.041, "b4a07e", GRÈS, 76)

        def p(a, r, y):
            return r * sin(a), h + y, r * cos(a)

        for t in (1.0, 0.959, 0.887, 0.826, 0.717, 0.704, 0.296, 0.238):
            cercle(
                m,
                (0, h + 0.016, 0),
                t * rayon,
                0.013 if rayon > 2 else 0.009,
                ORNEMENT,
                LAITON,
                76,
                frontal=False,
            )
        series = [
            (0, 0.239, [EAU]),
            (0.239, 0.298, [NACRE, MIEL]),
            (0.298, 0.704, [EAU, LAGON, "397889", "326d7f"]),
            (0.704, 0.719, [NACRE]),
            (0.719, 0.827, [JADE, NACRE]),
            (0.827, 0.888, [ENCRE]),
            (0.888, 0.959, [TERRE, MIEL, ENCRE, MIEL]),
            (0.959, 0.996, [NACRE, "ead4a6"]),
        ]
        for a, b, tons in series:
            k = max(1, ceil((b - a) * rayon / 0.227))
            for j in range(k):
                ri = (a + (b - a) * j / k) * rayon + 0.005
                ro = (a + (b - a) * (j + 1) / k) * rayon - 0.005
                if ro - ri < 0.005:
                    continue
                n = 24 if a == 0 else (48 if ro < 2.8 else 96)
                for i in range(n):
                    t = (i + (j % 2) * 0.5) * tau / n
                    ep = 0.004 / ro
                    u, v = t + ep, t + tau / n - ep
                    ton = tons[(g.randrange(len(tons)) if b == 0.704 else i) % len(tons)]
                    m.face(
                        [p(u, ri, 0.002), p(u, ro, 0.002), p(v, ro, 0.002), p(v, ri, 0.002)],
                        melange(ton, g.uniform(0.817, 1.121)),
                        ÉMAIL,
                    )
        for i in range(12):
            with m.repere(a=tau * i / 12):
                if i % 2 == 0:
                    with m.repere(0, h + 0.006, rayon * 0.515, pi if i % 4 == 0 else 0):
                        carpe(m, rayon * 0.234, (NACRE, MIEL, TERRE)[(i // 2 + unique) % 3])
                else:
                    for s in (-1, 1):
                        feuille(
                            m, (-0.082 * s * rayon, h + 0.006, 0.513 * rayon), rayon * 0.13, -s * 0.766, JADE
                        )
                    with m.repere(0, h + 0.012, rayon * 0.476):
                        fleur(m, rayon * 0.104, 0, "e6a496" if i % 4 == 1 else NACRE)
                m.face(
                    [
                        p(0.0, 0.837 * rayon, 0.006),
                        p(-0.066, 0.857 * rayon, 0.006),
                        p(0.0, 0.88 * rayon, 0.006),
                        p(0.066, 0.857 * rayon, 0.006),
                    ],
                    NACRE,
                    ÉMAIL,
                )
        fleur(m, rayon * 0.236, h + 0.012, NACRE)


def fleur(m, r, y, col):
    for i in range(12):
        with m.repere(a=tau * i / 12):
            t = r * (0.756 if i % 2 else 1)
            p = (0, y, 0.034 * t)
            q = (0, y, t)
            e = (0, y + 0.008, 0.552 * t)
            for s in (-1, 1):
                a = (s * 0.132 * t, y, 0.348 * t)
                b = (s * 0.112 * t, y, 0.668 * t)
                for f in ([p, a, e], [a, b, e], [b, q, e]):
                    m.face(f if s < 0 else f[::-1], col if s > 0 else melange(col, 0.819), ÉMAIL)
    m.couronne(0, y + 0.007, 0, 0.159 * r, 0.016, MIEL, LAITON, 16)


def feuille(m, p, r, a, col):
    with m.repere(*p, a):
        for i in range(12):

            def q(j):
                b = 0.276 + 5.73 * j / 12.0
                return r * sin(b), 0.001, r * cos(b)

            m.face([(0, 0.003, 0), q(i), q(i + 1)], melange(col, 1.084 if i % 3 == 0 else 0.888), ÉMAIL)


def carpe(m, r, col):
    """Deux bandes d'écailles et des nageoires en mosaïque. Aucun animal instancié."""

    def milieu(t):
        return 0.103 * cos(2 * t + 0.589)

    def p(t, w, y=0.0):
        return t * r, y, (w + milieu(t)) * r

    for s in (-1, 1):
        for i in range(13):

            def cote(j):
                t = j / 13.0
                return p(t * 1.643 - 0.696, s * (0.045 + 0.259 * sin(t * pi) ** 0.812 * t**0.375))

            pts = [p(i * 1.643 / 13 - 0.696, 0), cote(i), cote(i + 1), p((i + 1) * 1.643 / 13 - 0.696, 0)]
            m.face(pts if s > 0 else pts[::-1], melange(col, 1.03 if (s + i) % 3 else 0.761), ÉMAIL)
        for u, w in ((-0.622, 0.353), (0.408, 0.312)):
            q = [
                p(u + 0.076, 0.071 * s, 0.004),
                p(u - 0.25, w * s, 0.004),
                p(u - 0.411, w * s, 0.004),
                p(u - 0.257, 0.073 * s, 0.004),
            ]
            m.face(q if s > 0 else q[::-1], MIEL, ÉMAIL)
        for i in range(3):
            u = i * 0.218 - 0.215
            for j in range(2):
                v = (0.041 + j * 0.108) * s
                w = 0.034 * s
                q = [p(u + 0.078, v, 0.006), p(u, v - w, 0.006), p(u - 0.062, v, 0.006), p(u, v + w, 0.006)]
                m.face(q if s < 0 else q[::-1], "d67541" if col == NACRE else NACRE, ÉMAIL)
        m.couronne(0.824 * r, 0.006, (0.085 * s + milieu(0.824)) * r, 0.035 * r, 0.009, ENCRE, ÉMAIL, 7)
