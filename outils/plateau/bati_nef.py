"""Découpe des verres et maçonnerie des quatorze travées de la nef."""

from math import cos, sin, tau, pi

from maillage import GRÈS, FER, ÉMAIL, melange
from bati_formes import ASSISE, CALCAIRE, FER_NOIR, IVOIRE
from bati_ciselure import moulure

# Le gris des plombs précède la couleur. Même emplacement d'une travée
# à l'autre, mais pas de report à l'identique du carton et des oxydes.
PLOMB = "283543"
PALETTES = (
    ("34678f", "70bbb3", "bacfde", "c26658", "ebaf5a"),
    ("395c94", "5798ca", "9acdbb", "b97870", "f0c274"),
    ("2d6384", "4ba5ab", "a1d1dc", "a95167", "dd9847"),
)


def piece(m, polygone, z, ton):
    """Petit verre serti, bombé de 12 mm. L'abscisse UV dessine le joint.

    Le bord est commun aux pièces voisines et en contact avec les plombs.
    La pointe est à l'intérieur du polygone convexe.
    """
    n = len(polygone)
    x = sum(p[0] for p in polygone) / n
    y = sum(p[1] for p in polygone) / n
    centre = x, y, z + 0.012
    for i, p in enumerate(polygone):
        m.face([(*polygone[i - 1], z), (*p, z), centre], ton, ÉMAIL, uv=[(0, 0), (0, 1), (1, 0.5)], vent=2.75)


def _oculus(m, palette, ordre):
    """L'anneau est maçonné au nu du mur, autour d'une roue à huit pétales."""
    n = m.echelle(40, 16, 10)
    z = 0.327
    if not m.pres:
        # Le bord externe reste scellé dans le nu de la nef. Les huit
        # pétales sont suggérés par deux émaux entre les deux relais.
        directions = [(cos(i * tau / n), sin(i * tau / n)) for i in range(n)]
        rive = [(u * 1.679, v * 1.679, 0.006) for u, v in directions]
        jour = [(u * 1.293, v * 1.293, z) for u, v in directions]
        for i in range(n):
            m.face([rive[i - 1], rive[i], jour[i], jour[i - 1]], CALCAIRE, GRÈS)
            ton = palette[1 + i % 2] if m.lisible else palette[1]
            m.face(
                [jour[i - 1], jour[i], (0, 0, z)],
                ton,
                ÉMAIL,
                uv=[(0.17, 0), (0.17, 1), (0.51, 0.5)],
                vent=2.75,
            )
        return
    m.disque(0, 0, 0.142, 1.591, PLOMB, FER, n, 0.37)
    profil = [
        (1.679, 0.34, ASSISE),
        (1.598, 0.426, CALCAIRE),
        (1.55, 0.492, IVOIRE),
        (1.485, 0.492, CALCAIRE),
        (1.439, 0.452, ASSISE),
        (1.413, 0.444, PLOMB),
        (1.386, 0.46, CALCAIRE),
        (1.336, 0.463, IVOIRE),
        (1.292, 0.321, ASSISE),
    ]
    moulure(m, (0, 0, 0), n, (1.675, -0.032), [(r, h, c, GRÈS) for r, h, c in profil])
    bleu, vert, clair, rouge, or_ = palette

    def point(i, r):
        a = i * tau / 16
        return r * cos(a), r * sin(a)

    centre = []
    for j in range(8):
        i = j * 2
        a, b = point(i - 1, 0.301), point(i + 1, 0.301)
        c, d = point(i - 1, 0.81), point(i + 1, 0.81)
        e, f = point(i - 1, 1.282), point(i + 1, 1.282)
        g = point(i, 0.651)
        pointe = point(i, 1.168)
        centre.append(a)
        piece(m, [a, g, b], z, or_ if (ordre + j) % 2 == 0 else clair)
        piece(m, [a, c, g], z, bleu)
        piece(m, [g, d, b], z, bleu)
        piece(m, [g, c, pointe, d], z, vert if j % 2 else clair)
        piece(m, [c, e, pointe], z, rouge if (ordre + j) % 2 else bleu)
        piece(m, [pointe, f, d], z, rouge if (ordre + j) % 2 else bleu)
        piece(m, [e, point(i, 1.315), f, pointe], z, or_ if j % 2 else vert)
        # Chacune des huit barrettes se termine dans la gorge du cercle.
        (x, y), (u, v) = point(i - 1, 0.294), point(i - 1, 1.35)
        m.face(
            [
                (x - 0.026 * v, y + 0.026 * u, z + 0.026),
                (x + 0.026 * v, y - 0.026 * u, z + 0.026),
                (u + 0.026 * v, v - 0.026 * u, z + 0.026),
                (u - 0.026 * v, v + 0.026 * u, z + 0.026),
            ],
            PLOMB,
            FER,
        )
    piece(m, centre, z, rouge if ordre % 2 else or_)
    moulure(
        m,
        (0, 0, 0),
        16,
        (0.328, z - 0.014),
        [(0.314, z + 0.04, CALCAIRE, GRÈS), (0.264, z + 0.04, IVOIRE, GRÈS), (0.25, z - 0.002, ASSISE, GRÈS)],
    )


def _lancette(m, u, v, bas, haut, palette, ordre):
    """Verres en losange, tenus par les deux montants et trois traverses."""
    x = (u + v) / 2
    bleu, vert, clair, rouge, or_ = palette
    z = 0.161
    if not m.pres:
        piece(m, [(u, bas), (v, bas), (v, haut), (u, haut)], z, vert if ordre % 2 else bleu)
        return
    nb = 8
    for i in range(nb):
        a = bas + (haut - bas) * i / nb
        b = bas + (haut - bas) * (i + 1) / nb
        y = (a + b) / 2
        A, B, C, D = (x, a), (v, y), (x, b), (u, y)
        ton = (vert, clair, bleu, vert)[(i + ordre) % 4]
        if (i + ordre) % 4 == 2:
            # Un cabochon d'ambre au centre du losange, quatre verres autour.
            p, q, r, s = (x, y - 0.278), (x + 0.24, y), (x, y + 0.278), (x - 0.24, y)
            for section, teinte in (
                ([A, B, q, p], bleu),
                ([B, C, r, q], rouge),
                ([C, D, s, r], bleu),
                ([D, A, p, s], rouge),
            ):
                piece(m, section, z, teinte)
            piece(m, [p, q, r, s], z, or_)
        else:
            piece(m, [A, B, C, D], z, ton)
        piece(m, [(u, a), A, D], z, bleu)
        piece(m, [A, (v, a), B], z, vert if i % 2 else bleu)
        piece(m, [B, (v, b), C], z, bleu)
        piece(m, [D, C, (u, b)], z, vert if i % 2 else bleu)


def _tympan(m, y, r, palette, ordre):
    """Demi-ellipse à joints rayonnants. La clef culmine sous l'oculus."""
    n = 13 if m.pres else 7
    z = 0.161

    def p(i, rayon, h):
        a = i * pi / n
        return rayon * cos(a), y + h * sin(a)

    def saillie(i):
        if i < 0 or i >= n:
            return 0.006
        return 0.446 if i == n // 2 else (0.388 if i % 2 else 0.351)

    for i in range(n):
        a, b = p(i, r, 0.923), p(i + 1, r, 0.923)
        if m.pres:
            piece(m, [(0, y), a, b], z, palette[(0, 1, 2, 4, 0, 1, 3)[(i + ordre) % 7]])
        else:
            m.face([(0, y, z), (*a, z), (*b, z)], palette[0], ÉMAIL)
        d, c = p(i, r + 0.319, 1.132), p(i + 1, r + 0.319, 1.132)
        z1 = saillie(i)
        ton = melange(IVOIRE if i == n // 2 else CALCAIRE, 1.0 + 0.046 * sin(i * 3.727))
        # Le joint mitoyen n'est visible que dans le ressaut entre deux claveaux.
        bord = [a, d, c, b]
        m.face([(*q, z1) for q in bord], ton, GRÈS)
        for j, q in enumerate(bord):
            t = bord[j - 1]
            depart = saillie(i - 1) if j == 1 else saillie(i + 1) if j == 3 else 0.006
            if depart < z1:
                m.face([(*t, depart), (*q, depart), (*q, z1), (*t, z1)], ASSISE, GRÈS)


def travee(m, x, ordre):
    """Baie 4,223 × 11,415 m. Les montants cadrent les plombs des trois jours."""
    palette = PALETTES[ordre % len(PALETTES)]
    demi, y, h = 2.1115, 11.876, 11.415
    bas, haut = y - h * 0.5, y + h * 0.5
    with m.repere(x):
        if not m.lisible:
            m.baie(0, y, 0.037, 4.223, h, barres=True, arc=True)
        else:
            m.bloc((0, y, 0.08), (4.418, h + 0.137, 0.162), PLOMB, FER)
            for i in range(3):
                u, v = (i - 1.5) * demi / 1.5, (i - 0.5) * demi / 1.5
                _lancette(m, u, v, bas, haut, palette, ordre + (i == 1))
            for s in (-1, 1):
                m.bloc((s * demi / 3, y, 0.19), (0.112, h, 0.126), ASSISE, GRÈS)
                m.bloc((s * (demi + 0.133), y, 0.156), (0.306, h + 0.146, 0.361), CALCAIRE, GRÈS)
                if m.pres:
                    m.bloc((s * (demi + 0.021), y, 0.339), (0.092, h, 0.095), IVOIRE, GRÈS)
                    m.bloc((s * (demi + 0.11), haut - 0.097, 0.212), (0.526, 0.236, 0.51), IVOIRE, GRÈS)
                    m.bloc((s * (demi - 0.268), bas - 0.369, 0.168), (0.434, 0.612, 0.486), ASSISE, GRÈS)
            if m.pres:
                for i in (2, 4, 6, 8):
                    m.bloc((0, bas + h * i / 8, 0.181), (4.297, 0.071, 0.104), FER_NOIR, FER)
            m.bloc((0, bas - 0.091, 0.201), (5.064, 0.245, 0.585), IVOIRE, GRÈS)
            _tympan(m, haut, demi, palette, ordre)
        with m.repere(y=20.449):
            _oculus(m, palette, ordre)
