"""Habitat des vallées. Les jardins et les cours sont composés sur le plan.

Chaque rang précise un volume, une polychromie, un toit et un usage de
façade. Les différences de masse suivent le maillage jusqu'au dernier relais.
"""

from math import cos, sin, pi, tau

from maillage import (
    BLOC,
    BOIS,
    CHAUX,
    ÉMAIL,
    FER,
    FRUIT,
    GRÈS,
    LAITON,
    PLEIN,
    PETALE,
    VITRE,
    melange,
)
from maisons import PALETTE
from bati_formes import (
    ASSISE,
    BRONZE,
    CALCAIRE,
    CHATAIGNE,
    CHENE,
    FER_NOIR,
    IVOIRE,
    NOYER,
    OMBRE,
    OR,
)
from bati_maisons import console, enseigne, pignon, store
from bati_plan import HABITAT

# Rives de Tolbana. Le relief des toitures est aussi pensé depuis le lit du torrent.
# Métier, niveaux, rez, toit, pente verticale, croupe, enduit, bois peint, charpente.
TOL = [
    ("treille", 2, 3.54, "rouge", 4.10, 3.14, "f2d6a5", "206c65", "71382b"),
    ("lucarnes", 2, 3.15, "pots", 3.42, 0.0, "f4e3ba", "a83c31", "8f4e34"),
    ("chaumiere", 1, 3.68, "pailles", 3.85, 2.38, "ebc980", "4e7535", "783e23"),
    ("guet", 2, 3.68, "pots", 3.49, 3.33, "f1c493", "6b483c", "80422a"),
    ("perron", 2, 3.24, "rouge", 4.65, 0.0, "fbdfb3", "1b7076", "623125"),
    ("galerie", 2, 3.64, "ardoise", 3.31, 2.52, "f3ddaa", "86432c", "673a2a"),
    ("poterie", 1, 4.06, "pots", 2.84, 0.0, "d29163", "36596c", "663f29"),
    ("four", 2, 3.44, "rouge", 3.21, 4.28, "fad988", "6e803c", "8e4633"),
    ("pigeonnier", 3, 3.47, "ardoise", 3.86, 3.86, "ffebc5", "99342a", "6e3824"),
    ("grenier", 1, 4.38, "pale", 4.55, 0.0, "d69853", "456859", "73402b"),
    ("drapier", 2, 3.39, "rouge", 3.34, 0.0, "f9d4b8", "426986", "974132"),
]
MED = [
    ("grenier", 2, 3.8, "ardoise", 4.02, 0.0, "d39451", "21716c", "573027"),
    ("galerie", 2, 3.43, "pailles", 3.63, 3.9, "eac793", "944131", "814927"),
    ("drapier", 2, 3.64, "pots", 4.18, 0.0, "f5cd9c", "214d5f", "703725"),
    ("guet", 2, 3.39, "ardoise", 3.57, 2.78, "d0a278", "852924", "633326"),
    ("chaumiere", 1, 3.91, "pailles", 4.09, 2.12, "d29c66", "416844", "694325"),
    ("treille", 2, 3.18, "ardoise", 3.71, 0.0, "f4d796", "657b34", "662f22"),
    ("lucarnes", 1, 4.12, "rouge", 3.79, 0.0, "e9b880", "367481", "6e3929"),
]


def jardiniere(m, x, y, z, largeur, fleurs, auge=CHATAIGNE):
    """Bac à deux joues, gerbes qui retombent et bouquets sur le bord du seuil."""
    if not m.lisible:
        return
    with m.repere(x, y, z):
        m.bloc((0, -0.09, 0.166), (largeur, 0.253, 0.393), auge, BOIS)
        m.bloc((0, 0.036, 0.168), (largeur + 0.08, 0.074, 0.443), NOYER, BOIS)
        n = max(3, round(largeur / 0.254))
        for i in range(n):
            u = (i + 0.5 - n * 0.5) * largeur / n
            h = 0.086 + 0.086 * (1 + sin(i * 4.631))
            if not m.pres:
                m.boule((u, h - 0.021, 0.258), (0.227, 0.191, 0.19), "54762b", PLEIN, 5, 3)
                if i % 2 == 0:
                    m.boule((u, h + 0.13, 0.34), (0.123, 0.127, 0.106), fleurs, PETALE, 5, 3)
                continue
            for j in range(7):
                a = tau * (j / 7 + 0.203 * i)
                d = 0.191 + 0.084 * sin(j * 9.39 + i * 7.42)
                c, s = cos(a), sin(a)
                sommet = (u + c * d, h + 0.12 * cos(j * 2.47), 0.235 + s * d)
                base = (u, -0.041, 0.21)
                milieu = (u + c * d * 0.75, h + 0.043, 0.23 + s * d * 0.75)
                points = [
                    base,
                    (milieu[0] + s * 0.077, milieu[1] - 0.063, milieu[2] - c * 0.077),
                    sommet,
                    (milieu[0] - s * 0.077, milieu[1] - 0.063, milieu[2] + c * 0.077),
                ]
                # La matière 46 recale les feuilles mortes sur le relief. Une
                # feuille de jardinière reste solidaire de son appui en étage.
                m.face(points, ("44652d", "689139", "83953f")[j % 3], PLEIN, vent=[0, 0.006, 0.013, 0.007])
            for j in range(3):
                xx = u + 0.095 * sin(i * 7.182 + j * 2)
                yy = h + (0.04, 0.068, -0.052)[j]
                zz = 0.26 + 0.12 * j
                m.fut((u, 0.012, 0.203), (xx, yy, zz), 0.014, 0.009, "44652d", PLEIN, 4, cap=False)
                for k in range(5):
                    a = tau * k / 5
                    c, s = cos(a), sin(a)
                    m.face(
                        [
                            (xx, yy, zz),
                            (xx + 0.051 * c + 0.031 * s, yy + 0.051 * s - 0.031 * c, zz + 0.034),
                            (xx + 0.082 * c, yy + 0.082 * s, zz + 0.049),
                            (xx + 0.051 * c - 0.031 * s, yy + 0.051 * s + 0.031 * c, zz + 0.027),
                        ],
                        fleurs if j != 2 else IVOIRE,
                        PETALE,
                    )
                m.disque(xx, yy, zz + 0.016, 0.025, "fbbb45", FRUIT, 5, 0.029)
        if m.pres:
            for k in (-1, 1):
                m.bloc((k * largeur * 0.364, -0.13, 0.377), (0.072, 0.317, 0.045), FER_NOIR, FER)


def carafe(m, x, y, z, k, ton):
    n = m.echelle(12, 7, 5)
    for a, b, r, s in [
        (0, 0.305, 0.114, 0.181),
        (0.305, 0.437, 0.181, 0.067),
        (0.437, 0.561, 0.067, 0.072),
        (0.555, 0.591, 0.086, 0.091),
    ]:
        m.fut((x, y + k * a, z), (x, y + k * b, z), k * r, k * s, ton, ÉMAIL, n, cap=a == 0 or b > 0.58)
    if m.pres:
        m.couronne(x, y + 0.287 * k, z, 0.181 * k, 0.051 * k, OR, LAITON, n)
        m.couronne(x, y + 0.595 * k, z, 0.063 * k, 0.071 * k, CHATAIGNE, BOIS, 9)


def toit_contre(m, x, y, z, w, d, pente, ton, bois):
    """Appentis sur consoles. Sous-face et face de la rive visibles depuis la rue."""
    mat, teinte, bord = PALETTE[ton]
    with m.repere(x, y, z):
        m.face(
            [(-w * 0.5, 0, -0.077), (w * 0.5, 0, -0.077), (w * 0.5, -pente, d), (-w * 0.5, -pente, d)],
            teinte,
            mat,
        )
        m.face(
            [
                (-w * 0.5, -0.121, -0.077),
                (-w * 0.5, -pente - 0.121, d),
                (w * 0.5, -pente - 0.121, d),
                (w * 0.5, -0.121, -0.077),
            ],
            bois,
            BOIS,
        )
        m.bloc((0, -pente - 0.053, d), (w + 0.113, 0.183, 0.118), bord, BOIS)
        if not m.lisible:
            return
        nb = 2 + int(w / 1.26)
        for i in range(nb):
            if i not in (0, nb - 1) and not m.pres:
                continue
            u = (i / (nb - 1) - 0.5) * (w - 0.067)
            m.poutre((u, -0.066, -0.08), (u, -pente - 0.09, d + 0.066), 0.166, bois, BOIS)
            if i in (0, nb - 1) or i == nb // 2 and w > 6:
                m.poutre((u, -pente - 0.793, -0.08), (u, -pente * 0.81 - 0.088, d * 0.81), 0.147, bois, BOIS)
        if m.pres:
            for j in range(1, max(2, int(d / 0.337))):
                t = j / max(2, int(d / 0.337))
                m.bloc((0, -pente * t, t * d), (w, 0.049, 0.097), bord, mat)


def volet(m, u, y, w, h, peinture, couvre=False, arc=False):
    """La peinture des volets reste lisible depuis l'autre rive."""
    if not m.lisible:
        m.panneau((u, y, 0.063), (w, 0, 0), (0, h, 0), "4b5260", GRÈS)
        return
    m.baie(u, y, 0.012, w, h, None if couvre else peinture, arc=arc)
    if not m.pres or couvre:
        for s in (-1, 1):
            v = u + s * (w * 0.247 if couvre else 0.686 * w + 0.152)
            m.bloc((v, y, 0.166), (w * (0.483 if couvre else 0.378), h, 0.094), peinture, BOIS)
            if couvre:
                for a in (-1, 1):
                    m.bloc((v, y + a * h * 0.336, 0.231), (0.443 * w, 0.078, 0.064), NOYER, BOIS)
                if m.pres:
                    m.poutre(
                        (v - 0.208 * w, y - h * 0.31, 0.239),
                        (v + 0.208 * w, y + h * 0.31, 0.239),
                        0.066,
                        CHENE,
                        BOIS,
                    )
    if not m.pres:
        m.bloc((u, y, 0.163), (0.076, h, 0.077), NOYER, BOIS)
        m.bloc((u, y - h * 0.5 - 0.084, 0.169), (w + 0.26, 0.156, 0.198), CALCAIRE, GRÈS)


def applique(m, u, y=2.58):
    """Lanterne en retrait sur fer plat, vissée au-dessus du passage."""
    if not m.pres:
        return
    from bati_relief import cabochon

    k = 0.835
    ancrage = y + 0.46 * k
    m.bloc((u, ancrage, 0.021), (0.117, 0.183, 0.081), FER_NOIR, FER)
    for s in (-1, 1):
        cabochon(m, (u, ancrage + s * 0.056, 0.061), 0.017, BRONZE, LAITON, 6)
    m.lanterne(u, y, 0.036, k)


def perron(m):
    """Corps tourné vers l'ouest. Départ au sud, palier abrité au nord."""
    m.bloc((-7.51, 0.85, -1.98), (2.38, 4.78, 4.68), "c9af91", BLOC)
    m.bloc((-7.51, 3.154, -1.98), (2.49, 0.172, 4.71), CALCAIRE, GRÈS)
    for i in range(18):
        z = 0.36 + 0.316 * (17.5 - i)
        h = 0.18 * (i + 1)
        m.bloc((-7.51, (h - 1.05) * 0.5, z), (2.38, h + 1.05, 0.316), "c2a789", BLOC, dessous=False)
        if m.lisible:
            m.bloc((-7.51, h - 0.048, z + 0.031), (2.471, 0.097, 0.38), CALCAIRE, GRÈS)
    for u in (-8.66, -6.4):
        for i in (0, 3, 6, 9, 12, 15, 18):
            if u > -7 and i > 6:
                break
            h = 0.18 * i
            z = 6.015 - 0.316 * i
            m.bloc((u, h + 0.359, z), (0.149, 1.289, 0.149), NOYER, BOIS)
            if m.lisible:
                m.bloc((u, h + 1.061, z), (0.21, 0.115, 0.21), CHATAIGNE, BOIS)
        p = 18 if u < -7 else 6
        m.poutre((u, 1, 6.015), (u, 1 + p * 0.18, 6.015 - p * 0.316), 0.134, CHENE)
        if m.lisible:
            m.poutre((u, 0.46, 6.015), (u, 0.46 + p * 0.18, 6.015 - p * 0.316), 0.095, CHENE)
    m.bloc((-8.66, 4.24, -1.965), (0.142, 0.147, 4.68), CHENE, BOIS)
    m.bloc((-7.51, 4.24, -4.24), (2.42, 0.156, 0.146), CHENE, BOIS)
    for u, v in [(-8.66, 0.327), (-8.66, -4.24), (-8.66, -1.984)]:
        m.bloc((u, 4.57, v), (0.18, 3.157, 0.183), NOYER, BOIS)
    if m.lisible:
        for i in range(1, 16):
            m.bloc((-8.66, 3.71, 0.327 - i * 0.285), (0.076, 0.966, 0.076), CHENE, BOIS)
        for i in range(1, 9):
            m.bloc((-8.66 + i * 0.28, 3.71, -4.24), (0.078, 0.974, 0.083), CHENE, BOIS)
        with m.repere(-8.65, 0, 0, pi / 2):
            jardiniere(m, -0.967, 4.127, 0.075, 1.987, "cc2741")
            jardiniere(m, -3.163, 4.127, 0.075, 1.896, "da3934")
    with m.repere(-6.32, 0, -1.95, pi / 2):
        toit_contre(m, 0, 6.52, 0, 5.51, 2.86, 0.576, "rouge", NOYER)
        m.vantaux(0.31, 0, 1.58, 2.33, "31696d", CALCAIRE, haut=3.24)
        applique(m, -1.0, 3.24 + 2.58)


def lucarne(m, x, y, z, w, h, pan, peint, ton, bois):
    """Petit toit transversal perpendiculaire au faîte du corps principal."""
    with m.repere(x, y, z):
        m.bloc((0, h * 0.46, -w * 0.49), (w, h * 1.12, w * 0.98), ton, CHAUX)
        with m.repere(0, h, -w * 0.43, pi / 2):
            m.toit(w * 1.25, w + 0.54, 0, w * 0.453, pan, tuiles=False)
        if m.lisible:
            with m.repere(z=w * 0.195 + 0.024):
                pignon(m, w + 0.54, h, w * 0.453, ton, bois, peint)
            volet(m, 0, h * 0.537, min(1.285, w * 0.39), min(h * 0.641, 1.48), peint)
            for s in (-1, 1):
                m.bloc((s * (w * 0.5 - 0.05), h * 0.424, 0.03), (0.138, h * 1.142, 0.148), bois, BOIS)
        else:
            m.panneau((0, h * 0.55, 0.03), (w * 0.466, 0, 0), (0, h * 0.65, 0), FER_NOIR, GRÈS)


def guet(m, x, z, h, pan, peint, bois):
    """Tourelle en moellons et petit encorbellement au-dessus du torrent."""
    with m.repere(x - 0.74, 0, z - 0.845):
        n = m.echelle(20, 14, 9)
        m.fut((0, -1.47, 0), (0, h, 0), 1.964, 1.841, "cfb593", BLOC, n)
        m.fut((0, h, 0), (0, h + 0.467, 0), 1.841, 2.18, CALCAIRE, GRÈS, n)
        m.couronne(0, h + 0.426, 0, 2.179, 0.197, bois, BOIS, n)
        m.fut((0, h + 0.445, 0), (0, h + 2.724, 0), 2.156, 2.156, "ffe3b2", CHAUX, n)
        m.couronne(0, h + 2.696, 0, 2.247, 0.233, bois, BOIS, n)
        m.fleche(0, h + 2.72, 0, 2.641, 5.114, pan)
        for i in range(7):
            a = tau * i / 7 + 0.057
            with m.repere(a=a):
                m.bloc((0, h + 1.661, 2.152), (0.712, 1.453, 0.148), peint, BOIS)
                if m.lisible:
                    m.panneau((0, h + 1.64, 2.237), (0.534, 0, 0), (0, 1.278, 0), "2a434e", VITRE)
                    m.bloc((0, h + 0.914, 2.138), (0.931, 0.146, 0.33), CALCAIRE, GRÈS)
                    m.bloc((0.857, h + 1.632, 1.95), (0.142, 2.247, 0.148), bois, BOIS)
                if 1 < i < 5 or not m.lisible:
                    continue
                m.bloc((0, h - 0.941, 1.854), (0.351, 1.154, 0.159), FER_NOIR, GRÈS)
                if m.pres:
                    m.arc(0, h + 2.311, 2.197, 0.371, 0.082, 0.212, bois, BOIS, 0.773)
                    m.poutre((-0.51, h - 0.373, 1.699), (-0.51, h + 0.42, 2.131), 0.203, bois)


def souche(m, x, z, h, large, ton):
    """Souche en gradins, tête en pierre ou pots de cheminée de terre cuite."""
    with m.repere(x, h, z):
        m.bloc((0, -1.62, 0), (large, 3.737, 0.852), ton, BLOC)
        m.bloc((0, 0.318, 0), (large + 0.26, 0.217, 1.114), ASSISE, GRÈS)
        if m.lisible:
            m.bloc((0, -0.071, 0), (large + 0.085, 0.122, 0.941), CALCAIRE, GRÈS)
            for i in (-1, 1):
                m.fut(
                    (large * 0.226 * i, 0.397, 0),
                    (large * 0.226 * i, 0.934, 0),
                    0.216,
                    0.196,
                    "a85235",
                    BLOC,
                    10,
                )
                m.couronne(large * 0.226 * i, 0.872, 0, 0.224, 0.128, "7d4027", BLOC, 10)


def poulie(m, x, y, z, bois):
    """Trappe de grenier avec treuil et corde de chanvre."""
    with m.repere(x, y, z):
        m.bloc((0, 0.03, 0.127), (1.96, 2.203, 0.258), OMBRE, BOIS)
        for s in (-1, 1):
            m.bloc((s * 0.449, 0, 0.261), (0.88, 1.984, 0.137), bois, BOIS)
            if m.lisible:
                m.poutre((s * 0.84, -0.81, 0.354), (s * 0.047, 0.85, 0.354), 0.147, CHATAIGNE)
                for k in (-1, 1):
                    m.bloc((s * 0.428, k * 0.853, 0.354), (0.879, 0.153, 0.104), CHATAIGNE, BOIS)
        m.bloc((0, -1.112, 0.321), (2.32, 0.19, 0.674), NOYER, BOIS)
        m.bloc((0, 1.295, 0.87), (0.21, 0.21, 1.915), NOYER, BOIS)
        m.poutre((0, 1.794, 0), (0, 1.291, 1.23), 0.173, bois)
        if m.lisible:
            m.fut((-0.097, 0.963, 1.526), (0.097, 0.963, 1.526), 0.292, 0.292, CHATAIGNE, BOIS, 14)
            m.fut((-0.178, 0.963, 1.526), (0.178, 0.963, 1.526), 0.082, 0.082, FER_NOIR, FER, 8)
            for s in (-1, 1):
                m.bloc((s * 0.131, 1.106, 1.526), (0.061, 0.423, 0.172), FER_NOIR, FER)
            m.poutre((0, 1.004, 1.814), (0, -1.927, 1.814), 0.056, "daa869")
            with m.repere(0, -1.97, 1.817, -pi * 0.5):
                m.disque(0, 0, 0, 0.105, BRONZE, LAITON, 10, 0.103)


def surplomb(m, x, z, h, bois):
    """Colombage en éventail sur la sablière de l'étage en saillie."""
    if not m.lisible:
        return
    for u, v, angle, demi in ((0, z, 0, x), (0, -z, pi, x), (x, 0, -pi / 2, z), (-x, 0, pi / 2, z)):
        with m.repere(u, h, v, angle):
            n = int(demi / 0.552)
            for i in range(n):
                xx = (i - (n - 1) * 0.5) * (2 * demi - 0.35) / (n - 1)
                m.poutre((xx, -0.572, -0.457), (xx, -0.056, 0.104), 0.151, bois)
                if m.pres:
                    m.bloc((xx, -0.118, -0.154), (0.224, 0.152, 0.722), CHATAIGNE, BOIS)


def ouvrants(m, metier, cote, niveau, longueur, h0, h1, bois, volet_ton, enduit):
    """Répartition des baies selon les travées du mur et le côté de la rue."""
    elev = h1 - h0
    rez = niveau == 0
    lat = cote % 2 == 1
    avant = cote == 0
    per = metier == "perron" and cote == 3
    colombages = metier in ("treille", "lucarnes", "drapier", "perron", "galerie", "grenier", "pigeonnier")
    porte = rez and (
        avant or (cote == 1 and metier in ("guet", "pigeonnier", "chaumiere", "drapier", "galerie"))
    )
    if metier == "guet" and cote == 1:
        porte = False
    n = max(2, round(longueur / (4.018 if lat else 3.93)))
    if porte:
        n = 3 if longueur < 15 else 5
    pas = longueur / n
    if porte:
        w = 2.86 if metier == "grenier" else 1.821 if n == 3 else 1.6
        ton = volet_ton if metier in ("perron", "drapier", "chaumiere", "treille", "galerie") else CHENE
        if m.lisible:
            m.vantaux(0, 0, w, min(elev - 0.659, 2.753), ton, CALCAIRE)
            # Laisser le pied des consoles du petit balcon libre de chaque côté.
            ecart = 1.026 if avant and metier in ("lucarnes", "pigeonnier") else 0.573
            applique(m, -w * 0.5 - ecart)
            m.bloc((0, 0.037, 0.27), (w + 0.731, 0.122, 0.898), CALCAIRE, GRÈS)
        else:
            m.panneau((0, 1.243, 0.063), (w, 0, 0), (0, 2.59, 0), ton, BOIS)
    if per:
        if not rez:
            volet(m, 2.297, 4.709, 1.479, 1.553, volet_ton)
        return
    for i in range(n):
        xx = pas * (i + 0.5 - n * 0.5)
        if metier == "guet" and ((avant and i == n - 1) or (cote == 1 and i == 0)):
            continue
        if porte and i * 2 == n - 1:
            continue
        if metier == "grenier" and rez:
            if m.lisible:
                m.bloc((xx, elev * 0.584, 0.071), (pas * 0.574, 0.943, 0.17), OMBRE, BOIS)
                for k in range(-2, 3):
                    m.bloc((xx + k * pas * 0.104, elev * 0.584, 0.194), (0.123, 1.029, 0.146), bois, BOIS)
            continue
        if metier == "four" and cote == 3 and i == 0:
            continue
        w = min(1.421, pas * 0.369)
        h = min(1.61, 0.457 * elev)
        y = h0 + (0.549 if rez else 0.49) * elev
        ferme = (i * 3 + cote * 2 + niveau + len(m.code)) % 8 == 0
        if metier in ("guet", "four") and not avant and rez:
            if m.lisible:
                m.baie(xx, y, 0, w * 0.917, h * 0.89, barres=True, arc=True)
            continue
        volet(m, xx, y, w, h, volet_ton, ferme, arc=metier == "guet" or metier == "four" and rez)
        if m.lisible and not rez and colombages:
            k = 1 if (i + cote) % 2 else -1
            # La largeur des travées varie. Accrocher chaque gousset au poteau
            # et à la tablette réelle, aux deux niveaux où il reste visible.
            m.poutre(
                (xx + k * (pas * 0.5 - 0.053), h0 + 0.099, 0.081),
                (xx + k * (w * 0.5 + 0.054), y - h * 0.5 - 0.084, 0.081),
                0.145,
                bois,
            )
        if m.lisible and (not rez or metier == "chaumiere") and (avant or cote == 1) and not ferme:
            if (i + cote + niveau + len(metier)) % 4 == 0:
                jardiniere(
                    m,
                    xx,
                    y - h * 0.5 - 0.126,
                    0.153,
                    w + 0.316,
                    "da2c36" if metier in ("chaumiere", "pigeonnier", "treille") else "a43263",
                )
    if m.lisible and colombages:
        for i in range(1, n):
            u = (i - n * 0.5) * pas
            m.bloc((u, h0 + elev * 0.492, 0.052), (0.146, elev, 0.156), bois, BOIS)
            if m.pres and rez:
                m.bloc((u, 0.428, 0.071), (0.269, 0.86, 0.216), ASSISE, GRÈS)
            if not rez and m.pres:
                for s in (-1, 1):
                    m.poutre((u, h1 - 0.644, 0.106), (u + s * 0.591, h1 - 0.137, 0.106), 0.113, bois)


def ossature_galerie(m, largeur, rez, bois):
    """Porter les chevrons sur cinq poteaux, y compris au retour de la rive."""
    from bati_relief import cabochon

    z = 1.651
    # Sous-face de l'appentis à cette profondeur, 2,565 m au-dessus du plancher.
    h = rez + 2.466
    if m.lisible:
        m.bloc((0, h, z), (largeur - 0.394, 0.234, 0.227), bois, BOIS)
    for k in range(-2, 3):
        x = k * (largeur - 1.42) * 0.25
        if not m.lisible:
            m.bloc((x, rez + 1.347, z), (0.194, 2.643, 0.183), bois, BOIS)
            continue
        m.bloc((x, rez + 1.243, z), (0.194, 2.435, 0.183), bois, BOIS)
        if m.pres:
            cabochon(m, (x, h, z + 0.112), 0.037, CHATAIGNE, BOIS, 7)
        for s in (-1, 1):
            # Au dernier poteau, le débord est plus court que dans la travée.
            rive = k * s == 2
            a = (x + s * 0.023, rez + (1.991 if rive else 1.781), z)
            b = (x + s * (0.368 if rive else 0.671), h - 0.016, z)
            m.poutre(a, b, 0.163, bois)
            if m.pres:
                cabochon(m, (b[0], b[1], z + 0.112), 0.027, CHATAIGNE, BOIS, 7)


def habitation(m):
    base = m.code.rstrip("0123456789")
    indice = int(m.code[len(base) :])
    metier, n, rez, pan, montee, coupe, ton, peint, bois = (TOL if base == "Tol" else MED)[indice]
    w, d, _ = HABITAT[base]
    x, z = w * 0.5 - 0.68, d * 0.5 - 0.68
    haut = rez + (n - 1) * 3.185
    saillie = 0.335 if metier in ("treille", "lucarnes", "drapier", "galerie", "pigeonnier") else 0
    pierre = metier in ("perron", "guet", "four", "pigeonnier", "poterie")
    cote_toit = metier in ("perron", "poterie")
    if cote_toit:
        with m.repere(a=pi / 2):
            m.toit(d, w, haut, montee, pan, coupe)
    else:
        m.toit(w, d, haut, montee, pan, coupe)
    # Fondations réelles, chaînage des angles et couronnement de chaque niveau.
    for j in range(n):
        xx = x + saillie * min(j, 1)
        zz = z + saillie * min(j, 1)
        bas = 0 if not j else rez + (j - 1) * 3.185
        fin = rez + 3.185 * j
        sous_sol = 1.62 if not j else 0
        mat = BOIS if metier == "grenier" and not j else BLOC if pierre and not j else CHAUX
        mur = CHATAIGNE if mat == BOIS else ("ddc7a6" if base == "Tol" else "c3ac8e") if mat == BLOC else ton
        m.bloc(
            (0, (fin + bas - sous_sol) * 0.5, 0),
            (2 * xx, fin - bas + sous_sol, 2 * zz),
            mur,
            mat,
            dessous=False,
        )
        m.bloc((0, fin - 0.116, 0), (2 * xx + 0.355, 0.216, 2 * zz + 0.355), bois, BOIS)
        if j == 1 and saillie:
            m.bloc((0, bas - 0.037, 0), (2 * xx + 0.331, 0.174, 2 * zz + 0.331), bois, BOIS)
            surplomb(m, xx, zz, bas, bois)
        if m.lisible:
            if not j:
                m.bloc((0, -0.496, 0), (2 * xx + 0.125, 1.861, 2 * zz + 0.122), ASSISE, BLOC, dessous=False)
            for s in (-1, 1):
                for k in (-1, 1):
                    m.bloc(
                        (s * (xx - 0.065), (bas + fin) * 0.5, k * (zz - 0.065)),
                        (0.316, fin - bas, 0.313),
                        CALCAIRE if mat == BLOC else bois,
                        GRÈS if mat == BLOC else BOIS,
                    )
                    if m.pres and mat == BLOC:
                        for i in range(6):
                            m.bloc(
                                (s * (xx - 0.148), 0.286 + i * 0.529, k * (zz - 0.148)),
                                (0.523 if i % 2 else 0.582, 0.451, 0.572 if i % 2 else 0.507),
                                melange(CALCAIRE, 1.0 + 0.11 * sin(i * 7.213)),
                                GRÈS,
                            )
        for cote, (u, v, a, demi) in enumerate(
            [(0, zz, 0, xx), (xx, 0, -pi / 2, zz), (0, -zz, pi, xx), (-xx, 0, pi / 2, zz)]
        ):
            with m.repere(u, 0, v, a):
                ouvrants(m, metier, cote, j, demi * 2, bas, fin, bois, peint, ton)
    if not coupe and m.lisible:
        for s in (-1, 1):
            with m.repere(
                *(
                    (0, 0, (d * 0.5 + 0.016) * s, (1 - s) * pi * 0.5)
                    if cote_toit
                    else ((w * 0.5 + 0.016) * s, 0, 0, -s * pi * 0.5)
                )
            ):
                pignon(m, w if cote_toit else d, haut, montee, ton, bois, peint)
                if metier == "grenier" and s == -1:
                    poulie(m, 0, haut + 1.23, 0.16, bois)
                if metier == "perron" and s == 1:
                    poulie(m, 0, haut + 1.31, 0.234, bois)
    if metier != "grenier":
        souche(
            m,
            x * (0.338 if indice % 2 else -0.374),
            -0.976,
            haut + montee * 0.958 + 0.839,
            1.634 if metier == "four" else 1.126,
            "dcc5a4",
        )
    if m.lisible:
        # Trois rangs de seuil devant la porte. La surface ne dépasse le
        # terrain plan que de quelques centimètres, y compris au plein détail.
        with m.repere(z=z):
            for j in range(3):
                nb = 4 if j == 0 else 3
                for i in range(nb):
                    m.bloc(
                        ((i - (nb - 1) * 0.5) * 1.038, -0.014, 0.547 + j * 0.691),
                        (1.028, 0.137, 0.681),
                        melange("dfc5a5", 0.962 + 0.089 * sin(i + j * 3)),
                        GRÈS,
                        dessous=False,
                    )
    if metier == "perron":
        perron(m)
        with m.repere(z=z):
            toit_contre(m, 0, 3.456, 0, 3.852, 1.776, 0.621, pan, bois)
            if m.lisible:
                jardiniere(m, 4.117, 1.031, 0.137, 2.043, "db2b33")
    elif metier == "guet":
        guet(m, x, z, haut, pan, peint, bois)
        if m.lisible:
            with m.repere(x, 0, -0.112, -pi / 2):
                m.banniere(1.728, haut - 0.287, 0.374, 1.492, 3.298, "a1362d")
                applique(m, 2.871)
            with m.repere(z=z):
                toit_contre(m, -0.601, 3.282, 0, 4.571, 2.146, 0.606, pan, bois)
    elif metier in ("lucarnes", "chaumiere", "drapier", "treille", "pigeonnier"):
        if metier in ("lucarnes", "pigeonnier"):
            for k in (-1, 1):
                lucarne(m, k * x * 0.485, haut - 0.322, z + 0.657, 2.785, 2.017, pan, peint, ton, bois)
        else:
            lucarne(
                m,
                -x * 0.194 if metier == "treille" else 0,
                haut - 0.391,
                z + 0.794,
                4.215,
                2.642,
                pan,
                peint,
                ton,
                bois,
            )
        if metier in ("treille", "pigeonnier"):
            with m.repere(x + saillie, 0, 0, -pi * 0.5):
                console(m, 0, rez + 0.078, 0, 6.879, 1.497, bois, retrait=saillie)
                toit_contre(m, 0, rez + 3.074, 0, 7.636, 1.969, 0.551, pan, bois)
                if m.lisible:
                    for k in (-1, 0, 1):
                        m.bloc((k * 3.351, rez + 1.38, 1.426), (0.142, 2.608, 0.142), bois, BOIS)
                        if k:
                            jardiniere(m, k * 1.656, rez + 1.011, 1.508, 2.811, "b92642")
        if m.lisible:
            if metier == "drapier":
                store(m, -1.934, 3.168, z, 8.209, 2.217, "ae392a" if base == "Tol" else "267676")
                m.banniere(2.304, 6.156, z + 0.663, 1.296, 3.425, peint)
            elif metier == "chaumiere":
                toit_contre(m, 0, 3.482, z, 6.813, 2.081, 0.63, pan, bois)
            elif metier == "treille":
                store(m, 0, 3.157, z, w * 0.74, 1.648, "568336")
            else:
                console(m, 0, rez + 0.156, z + saillie, 4.417, 1.081, bois, retrait=saillie)
                if metier == "pigeonnier":
                    with m.repere(z=z):
                        store(m, -3.853, 3.252, 0, 4.363, 1.693, "af4630")
    elif metier == "four":
        with m.repere(-x, 0, 0, pi / 2):
            m.bloc((-z * 0.497, haut * 0.472, 0.192), (2.776, haut + 1.648, 1.616), "c8a07d", BLOC)
            m.fut(
                (-z * 0.497, haut + 1.156, 0.192),
                (-z * 0.497, haut + 3.208, 0.192),
                1.291,
                0.58,
                "d7b18b",
                BLOC,
                8,
            )
            m.bloc((-z * 0.497, haut + 3.357, 0.192), (1.49, 0.284, 1.275), ASSISE, GRÈS)
        store(m, 1.546, 3.189, z, 7.539, 1.841, "be6634")
        lucarne(m, -2.485, haut - 0.325, z + 0.792, 2.854, 1.933, pan, peint, ton, bois)
    elif metier == "galerie":
        with m.repere(z=z + saillie):
            console(m, 0, rez + 0.091, 0, w - 0.941, 1.707, bois, retrait=saillie)
            toit_contre(m, 0, haut - 0.019, 0, w - 0.369, 2.196, 0.631, pan, bois)
            ossature_galerie(m, w, rez, bois)
            if m.lisible:
                for s in (-1, 1):
                    jardiniere(m, s * w * 0.277, rez + 1.0, 1.758, 2.712, "d34248")
    elif metier in ("poterie", "grenier"):
        toit_contre(m, 0, rez - 0.153, z, w - 0.856, 2.981, 0.871, pan, bois)
        if metier == "grenier":
            with m.repere(-w * 0.207, 0, z + 0.365):
                m.bloc((0, 0.389, 0), (2.412, 1.017, 0.875), CHENE, BOIS)
                if m.lisible:
                    for s in (-1, 1):
                        m.poutre((s * 1.089, 0.024, 0.487), (-s * 1.089, 0.843, 0.487), 0.118, CHATAIGNE)
                    m.bloc((0, 0.911, 0), (2.489, 0.117, 0.975), NOYER, BOIS)
                    for i in range(4):
                        carafe(
                            m,
                            -0.782 + i * 0.431,
                            0.986,
                            0.042,
                            0.722 + 0.219 * sin(i * 5.13),
                            ("ad654b", "649584", "ce803a", "d49757")[i],
                        )
        elif m.lisible:
            with m.repere(x, 0, 0, -pi / 2):
                store(m, 0, 3.018, 0, 6.027, 1.891, "427482")
                applique(m, -3.284)


def boutique(m):
    """Medai. Au lieu d'une enseigne seule, les flacons reviennent dans les deux vitrines."""
    from bati_medai import comptoir

    comptoir(m)
    x, z = 7.32, 3.82
    m.bloc((0, 1.08, 0), (x * 2, 5.151, z * 2), "d7bb91", BLOC)
    m.bloc((0, 5.21, 0), (x * 2 + 0.72, 3.326, z * 2 + 0.70), "f6d79d", CHAUX)
    m.bloc((0, 3.64, 0), (x * 2 + 1.0, 0.254, z * 2 + 1.0), NOYER, BOIS)
    m.bloc((0, 6.771, 0), (x * 2 + 1.1, 0.221, z * 2 + 1.1), CHENE, BOIS)
    m.toit(16.76, 9.72, 6.826, 4.163, "ardoise", 2.128)
    lucarne(m, 0, 6.17, 4.916, 4.291, 2.966, "ardoise", "1e716a", "f6d79d", NOYER)
    souche(m, 4.532, -1.367, 10.795, 1.364, CALCAIRE)
    surplomb(m, x + 0.36, z + 0.34, 3.706, NOYER)
    store(m, -4.705, 3.402, z, 5.475, 1.637, "157068")
    store(m, 4.705, 3.402, z, 5.475, 1.637, "157068")
    if m.lisible:
        m.vantaux(0, z - 0.136, 2.291, 2.738, "754129", CALCAIRE)
        m.lanterne(-1.677, 2.351, z + 0.15)
        m.lanterne(1.677, 2.351, z + 0.15)
        with m.repere(-x, 0, 0, pi / 2):
            enseigne(m, 3.431, 3.513, 0.025, "Boutique")
            store(m, 0, 3.21, 0, 4.635, 1.446, "c28b47", consoles=False)
        with m.repere(0, 0, z):
            toit_contre(m, 0, 3.361, 0, 3.736, 1.63, 0.357, "ardoise", NOYER)
            console(m, 0, 3.759, 0.33, 5.69, 1.214)
            for s in (-1, 1):
                jardiniere(m, s * 1.532, 4.73, 1.545, 2.114, "c72f56")
            m.bloc((0, 6.239, 1.136), (3.616, 1.011, 0.168), NOYER, BOIS)
            m.bloc((0, 6.236, 1.229), (3.451, 0.839, 0.091), "26786d", BOIS)
            m.disque(0, 6.135, 1.334, 0.283, OR, LAITON, 18, 0.096)
            m.bloc((0, 6.432, 1.343), (0.245, 0.224, 0.103), OR, LAITON)
            m.bloc((0, 6.546, 1.345), (0.372, 0.092, 0.093), IVOIRE, ÉMAIL)
            for k in (-1, 1):
                m.bloc((k * 1.463, 6.812, 0.643), (0.073, 0.435, 1.524), FER_NOIR, FER)
                m.bloc((k * 1.463, 6.512, 1.136), (0.088, 0.461, 0.097), FER_NOIR, FER)
                for i in range(3):
                    m.disque(k * (0.611 + 0.327 * i), 6.239, 1.303, 0.079 if i % 2 else 0.061, OR, LAITON, 10)
        for k in (-1, 1):
            with m.repere(k * 4.714, 0, z):
                m.bloc((0, 1.734, 0.097), (4.262, 2.211, 0.176), NOYER, BOIS)
                m.panneau((0, 1.732, 0.208), (4.071, 0, 0), (0, 1.995, 0), "375a60", VITRE)
                m.bloc((0, 0.468, 0.482), (4.028, 1.263, 0.911), CHENE, BOIS)
                m.bloc((0, 1.114, 0.511), (4.174, 0.137, 1.039), CHATAIGNE, BOIS)
                for y0 in (1.716, 2.193):
                    m.bloc((0, y0, 0.361), (4.133, 0.096, 0.404), NOYER, BOIS)
                for u in (-2.031, -1.026, 0, 1.026, 2.031):
                    m.bloc((u, 1.971, 0.31), (0.088, 1.664, 0.179), NOYER, BOIS)
                for i in range(7):
                    m.bloc(((i - 3) * 0.527, 0.58, 0.954), (0.417, 0.695, 0.063), "477d66", BOIS)
                if m.pres:
                    from bati_terrasse import vitrine

                    vitrine(m, k)
                else:
                    for j in range(7):
                        m.bloc(
                            ((j - 3) * 0.531, 1.384, 0.722),
                            (0.253, 0.435, 0.229),
                            ("db9747", "407c6e", "428caa", "a14e42")[j % 4],
                            ÉMAIL,
                        )
    else:
        m.bloc((0, 1.287, z + 0.094), (2.21, 2.711, 0.231), CHENE, BOIS)
        for k in (-1, 1):
            m.bloc((k * 4.714, 1.64, z + 0.227), (4.188, 2.377, 0.601), "375a60", GRÈS)
    for cote, (u, v, a, rayon) in enumerate(
        [(0, z, 0, x), (x, 0, -pi / 2, z), (0, -z, pi, x), (-x, 0, pi / 2, z)]
    ):
        with m.repere(u, 0, v, a):
            n = 5 if cote % 2 == 0 else 2
            for i in range(n):
                xx = rayon * 2 * ((i + 0.5) / n - 0.5)
                if cote:
                    with m.repere(z=-0.082 if m.lisible else 0):
                        volet(m, xx, 1.944, 1.271, 1.388, "277267", i % 3 == 1, arc=cote == 3)
                with m.repere(z=0.367):
                    volet(m, xx, 5.157, 1.136, 1.472, "1d6c6d", cote == 2 and i % 3 == 2)
            if m.lisible:
                for i in range(n + 1):
                    xx = (rayon * 2 + 0.53) * (i / n - 0.5)
                    m.bloc((xx, 5.223, 0.399), (0.144, 3.127, 0.163), NOYER, BOIS)
                    if i in (0, n):
                        rive = xx * (0.93 if cote % 2 else 0.957)
                        m.bloc((rive, 1.637, 0), (0.292, 4.062, 0.336), NOYER, BOIS)


def ferme(m):
    """Logis sous galerie, oculus et fenil haut, écurie à cinq places sur cour."""
    from bati_maisons import maison

    if m.code in ("Grange", "Ecurie"):
        maison(m)
        grange = m.code == "Grange"
        x, z = (7.32, 3.82) if grange else (8.82, 4.32)
        h = 5.08 if grange else 4.26
        with m.repere(z=z):
            toit_contre(
                m,
                0,
                h - 0.245,
                0,
                14.814 if grange else 18.735,
                3.566,
                0.996 if grange else 0.693,
                "pale" if grange else "pailles",
                NOYER,
            )
            y = 4.017 if grange else 3.433
            for k in (-1, 1) if grange else (-2, -1, 0, 1, 2):
                u = k * (6.341 if grange else 4.161)
                v = 3.077 if grange else 2.892
                m.bloc((u, (y - 0.322) * 0.5, v), (0.248, y + 0.427, 0.261), NOYER, BOIS)
                if m.lisible:
                    m.bloc((u, 0.241, v), (0.415, 0.676, 0.424), ASSISE, GRÈS)
                    for s in (-1, 1):
                        m.poutre((u, y - 1.189, v), (u + s * 0.951, y - 0.186, v), 0.178, NOYER)
            if grange:
                m.bloc((0, 3.816, 3.077), (14.764, 0.287, 0.265), CHENE, BOIS)
                if m.lisible:
                    for i in (-1, 1):
                        m.poutre((i * 1.925, 0.353, 0.408), (i * 0.081, 3.247, 0.408), 0.153, CHATAIGNE)
                        m.lanterne(i * 3.153, 2.912, 0.241, 1.223)
                lucarne(m, 0, 4.672, 1.029, 4.892, 3.193, "pale", NOYER, "cfaa73", NOYER)
                if m.lisible:
                    poulie(m, 0, 6.247, 1.294, CHENE)
            else:
                m.bloc((0, 3.187, 2.892), (18.681, 0.262, 0.256), CHENE, BOIS)
                for k in range(4):
                    u = (k - 1.5) * 4.161
                    m.bloc((u, 1.362, 0.349), (3.75, 2.831, 0.365), OMBRE, BOIS)
                    m.bloc((u, 0.647, 0.582), (3.616, 1.543, 0.179), CHENE, BOIS)
                    m.bloc((u, 1.415, 0.595), (3.741, 0.156, 0.286), NOYER, BOIS)
                    if m.lisible:
                        for s in (-1, 1):
                            m.poutre(
                                (u + s * 1.69, 0.195, 0.774), (u - s * 1.681, 1.342, 0.774), 0.157, CHATAIGNE
                            )
                        for j in range(-4, 5):
                            m.bloc((u + 0.377 * j, 2.145, 0.672), (0.079, 1.433, 0.09), FER_NOIR, FER)
                        m.bloc((u, 0.946, 0.834), (0.384, 0.322, 0.127), BRONZE, LAITON)
                        m.disque(u, 0.973, 0.919, 0.104, OR, LAITON, 10)
                m.lanterne(0, 2.52, 2.98, 1.221)
        for s in (-1, 1):
            with m.repere(s * x, 0, 0, -s * pi / 2):
                if m.lisible:
                    for k in (-1, 1):
                        m.poutre((k * z * 0.944, 0.341, 0.209), (k * 0.717, h - 0.322, 0.209), 0.211, NOYER)
                    if grange:
                        m.disque(0, 6.256, 0.72, 0.811, NOYER, BOIS, 24, 0.29)
                        m.disque(0, 6.256, 0.907, 0.656, OMBRE, BOIS, 24, 0.117)
                        for j in range(-2, 3):
                            m.bloc((0, 6.256 + j * 0.191, 0.985), (1.05, 0.112, 0.12), CHATAIGNE, BOIS)
        return
    x, z = 12.32, 6.82
    m.bloc((0, 0.999, 0), (24.64, 5.402, 13.64), "dfbd8d", BLOC)
    m.bloc((0, 5.229, 0), (24.72, 3.162, 13.71), "f7deb0", CHAUX)
    m.bloc((0, 3.578, 0), (25.119, 0.286, 14.269), NOYER, BOIS)
    m.bloc((0, 6.788, 0), (25.217, 0.271, 14.33), NOYER, BOIS)
    m.toit(26.0, 15.0, 6.863, 5.138, "pots", 3.621)
    for s in (-1, 1):
        souche(m, s * 7.451, -1.166, 12.524, 1.445, "d7ba91")
        lucarne(m, s * 7.512, 6.353, 6.844, 3.079, 2.441, "pots", "50794c", "f2dcac", NOYER)
    lucarne(m, 0, 6.412, 7.919, 6.468, 3.343, "rouge", "517145", "f2dbac", NOYER)
    for i, (u, v, a, r) in enumerate([(0, z, 0, x), (x, 0, -pi / 2, z), (0, -z, pi, x), (-x, 0, pi / 2, z)]):
        with m.repere(u, 0, v, a):
            n = 7 if i % 2 == 0 else 3
            if i == 0:
                m.vantaux(0, 0, 2.529, 2.759, "723e29", CALCAIRE)
                toit_contre(m, 0, 3.962, 0, 22.214, 3.011, 0.773, "rouge", NOYER)
                m.bloc((0, 3.179, 2.37), (21.201, 0.248, 0.251), NOYER, BOIS)
                for xx in (-9.784, -2.613, 2.613, 9.784):
                    m.bloc((xx, 1.49, 2.37), (0.238, 3.546, 0.24), CHENE, BOIS)
                    if m.lisible:
                        m.bloc((xx, 0.292, 2.37), (0.413, 0.796, 0.447), ASSISE, GRÈS)
                        for s in (-1, 1):
                            m.poutre((xx, 2.127, 2.37), (xx + s * 0.936, 3.124, 2.37), 0.189, NOYER)
                        m.lanterne(xx, 2.365, 2.53)
                if m.lisible:
                    console(m, 0, 4.052, 0.152, 6.151, 1.098)
                    for s in (-1, 1):
                        jardiniere(m, s * 1.432, 5.013, 1.279, 2.474, "bc2f4d")
            for j in range(n):
                xx = r * 2 * ((j + 0.5) / n - 0.5)
                if not (i == 0 and j == n // 2):
                    volet(m, xx, 1.913, 1.368, 1.515, "657f41", j % 4 == 0, arc=i != 0)
                volet(m, xx, 5.161, 1.368, 1.391, "913929", i != 0 and j % 4 == 1)
            if m.lisible:
                for j in range(n + 1):
                    xx = (i % 2 * 0.242 + r - 0.062) * 2 * (j / n - 0.5)
                    m.bloc((xx, 5.213, 0.074), (0.187, 3.177, 0.179), NOYER, BOIS)
                    if j in (0, n):
                        m.bloc((xx, 1.693, 0.064), (0.275, 3.853, 0.281), NOYER, BOIS)
                    if j < n:
                        m.poutre((xx, 3.754, 0.102), (xx + 0.91, 4.447, 0.101), 0.155, NOYER)
