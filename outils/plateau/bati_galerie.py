"""Travées rayonnantes et baies en retrait de la Cité, dans le repère du bâti."""

from math import cos, sin, tau

from maillage import BOIS, FER, LAITON, ÉMAIL, GRÈS, FEU, melange
from bati_formes import ASSISE, IVOIRE, NOYER, BRONZE, OR, FER_NOIR


def soleil(m, x, y, z, r):
    """Rosette à pointes alternées sertie dans le médaillon de la travée."""
    m.disque(x, y, z, r, "226473", ÉMAIL, 32, r * 0.061)
    m.disque(x, y, z + r * 0.085, 0.234 * r, OR, LAITON, 12, r * 0.127)
    for i in range(16):
        a = i * tau / 16

        def p(b, l, d):
            return x + r * cos(b) * l, y + r * sin(b) * l, z + r * d

        A, B = p(a - 0.166, 0.234, 0.069), p(a + 0.166, 0.234, 0.069)
        C, D = p(a, 0.88 if i % 2 else 0.65, 0.041), p(a, 0.31, 0.213)
        m.face([A, C, D], OR, LAITON)
        m.face([D, C, B], "ad7140", LAITON)
        m.face([B, A, D], BRONZE, LAITON)
        m.poutre(p(a, 0.96, 0.087), p(a + tau / 16, 0.96, 0.087), 0.054 * r, OR, LAITON)
        if m.pres and not i % 2:
            m.disque(*p(a, 0.817, 0.059), 0.055 * r, IVOIRE, ÉMAIL, 8, 0.048 * r)


def plafond(m, demi):
    """Caissons trapézoïdaux. Les baguettes suivent les rives du secteur."""
    if not m.lisible:
        return
    for z in (-10.5, -5.25, 0, 5.25, 10.5):
        m.bloc((0, 11.864, z), (2 * demi(z) - 0.024, 0.396, 0.413), ASSISE, GRÈS)
        m.bloc((0, 11.683, z), (2 * demi(z) - 0.057, 0.082, 0.226), BRONZE, LAITON)
    for x in (-0.975, 0, 0.975):
        m.poutre((x * demi(-10.68), 11.816, -10.68), (x * demi(10.68), 11.816, 10.68), 0.274, IVOIRE, GRÈS)
    for j in range(4):
        z = (j - 1.5) * 5.25
        for s in (-1, 1):
            x = s * demi(z) * 0.486
            w = demi(z) * 0.834
            m.bloc((x, 11.977, z), (w, 0.14, 4.489), "b89673", GRÈS)
            m.bloc((x, 11.886, z), (w - 0.303, 0.089, 4.165), "416567", ÉMAIL)
            if not m.pres:
                continue
            for k in (-1, 1):
                m.bloc((x + k * (w * 0.5 - 0.182), 11.812, z), (0.086, 0.098, 4.191), OR, LAITON)
                m.bloc((x, 11.814, z + k * 2.087), (w - 0.24, 0.083, 0.086), OR, LAITON)
            m.couronne(x, 11.754, z, 0.623, 0.199, BRONZE, LAITON, 12)
            m.couronne(x, 11.632, z, 0.413, 0.094, IVOIRE, GRÈS, 12)
            for i in range(8):
                a = tau * i / 8
                m.poutre(
                    (x + 0.516 * cos(a), 11.796, z + 0.516 * sin(a)),
                    (x + 1.79 * cos(a), 11.805, z + 1.79 * sin(a)),
                    0.067,
                    OR,
                    LAITON,
                )
    for s in (-1, 1):
        for h, r, e, c in (
            (6.92, 1.14, 0.18, ASSISE),
            (7.27, 1.28, 0.362, IVOIRE),
            (7.524, 1.35, 0.116, BRONZE),
        ):
            m.moulure(0, h, 12.1 * s, r, e, c, GRÈS if c != BRONZE else LAITON, 14)
        if m.pres:
            for j in range(12):
                a = tau * j / 12
                m.poutre(
                    (1.195 * cos(a), 0.92, 12.1 * s + 1.195 * sin(a)),
                    (1.088 * cos(a), 6.82, 12.1 * s + 1.088 * sin(a)),
                    0.116,
                    IVOIRE,
                    GRÈS,
                )


def vitrail_ouest(m):
    """Une baie fermée, de profondeur réelle. Fond chaud entre les pierres et le verre."""
    with m.repere(-7.352, 0, 24.666):
        m.bloc((0, 2.4, -0.17), (5.54, 3.98, 0.224), "263754", ÉMAIL)
        for i in range(-2, 3):
            u = i * 1.065
            m.bloc((u, 2.395, 0.018), (0.997, 3.692, 0.098), "355a88" if i % 2 else "347d87", ÉMAIL)
            if not m.lisible:
                continue
            m.bloc((u - 0.529, 2.411, 0.231), (0.083, 3.806, 0.336), NOYER, BOIS)
            for j in range(3):
                y = 1.239 + j * 1.131
                a = (i + j) % 3
                ton = ("efaa53", "6abbb3", "b55b55")[a]
                for k in range(4):
                    pts = [
                        (u + 0.47 * cos(t * tau / 4), y + 0.51 * sin(t * tau / 4), 0.119) for t in (k, k + 1)
                    ]
                    m.face([(u, y, 0.194), *pts], melange(ton, 1 - 0.078 * k), ÉMAIL)
                    m.poutre(*pts, 0.047, FER_NOIR, FER)
                m.disque(u, y, 0.207, 0.158, "ffe3a2", FEU, 10, 0.065)
                if m.pres:
                    for s in (-1, 1):
                        m.disque(u + s * 0.359, y + 0.396, 0.116, 0.061, OR, LAITON, 7, 0.053)
        m.bloc((0, 0.533, 0.439), (5.579, 0.128, 0.912), IVOIRE, GRÈS)
        m.bloc((0, 4.239, 0.457), (5.566, 0.185, 0.924), ASSISE, GRÈS)
        for s in (-1, 1):
            m.colonne(s * 2.58, 0.512, 0.521, 4.253, 0.151, IVOIRE, GRÈS, 10)


def ramure(m, x, y, z, k, ton):
    """Silhouette retombante autour d'une tige souple dans la serre."""
    for i in range(3 if m.pres else 2):
        t = i * 2.396
        p = [
            (x + k * 0.263 * cos(t + j * 0.861), y + k * j * 0.301, z + 0.166 * k * sin(t + j * 0.861))
            for j in range(6)
        ]
        p[0] = (x, y, z)
        m.courbe(p, 0.022 * k, ton, BOIS, n=4)
        for j in range(1, 6):
            a, b, c = p[j]
            s = 1 if (i + j) % 2 else -1
            q = k * (0.48 - j * 0.047)
            debut = (a, b, c)
            pli = (a + s * q * 0.51, b + q * 0.17, c + 0.106 * k)
            bout = (a + s * q, b - q * 0.38, c + 0.157 * k)
            for v in (-1, 1):
                bord = (a + s * q * 0.534, b + v * q * 0.254, c + 0.05 * k)
                m.face([debut, bord, bout, pli][::v], melange(ton, 1.19 + v * 0.097))
