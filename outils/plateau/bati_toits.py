"""Couvertures à acrotère du quartier de la place, au-dessus des logements.

Une surface continue sous la margelle écarte les fuites de ciel. On garde
le couvre-joint clair en haut des façades et le décroché jusqu'au dernier
relais de lecture. Les ombres des relevés sont dans le dallage, à l'échelle
du parapet, quel que soit le profil d'éclairage.
"""

from maillage import BOIS, BLOC, GRÈS, VITRE, LAITON, melange
from bati_formes import ASSISE, IVOIRE, NOYER, CHENE, OR, CALCAIRE


def ceinture(m, x, z, y, w, h, ton, profil=GRÈS):
    for q in (-1, 1):
        m.bloc((0, y, q * (z - w * 0.5)), (2 * x, h, w), ton, profil)
        m.bloc((q * (x - w * 0.5), y, 0), (w, h, 2 * (z - w)), ton, profil)


def terrasse(m, v, w, d, h):
    profil = v % 4
    x, z = w * 0.5 - 0.027, d * 0.5 - 0.031
    # Les arêtes dépassent le nu des fenêtres. La forme dans les trois
    # relais ne dépend que de la famille de couverture et du gabarit bâti.
    haut = (0.399, 0.0, 0.543, 0.441)[profil]
    garde = (0.61, 0.0, 0.89, 0.47)[profil]
    largeur = (0.285, 0.0, 0.376, 0.276)[profil]
    clair = ("f5ebd0", "e4e0ce", "edeadd", "d9d4c2")[profil]
    ombre = ("bbb39c", "ab9e92", "bec1bb", "bbaea0")[profil]
    tuile = ("ab846e", "a78a6d", "92735e", "95816e")[profil]
    sol = h + haut
    m.bloc((0, h + haut * 0.41, 0), (2 * x, haut * 1.18, 2 * z), ombre, GRÈS)
    m.bloc((0, sol + 0.033, 0), (2 * x - 1.024, 0.084, 2 * z - 1.024), clair, GRÈS, dessous=False)
    if m.lisible:
        m.bloc((0, h - 0.187, 0), (2 * x - 0.397, 0.259, 2 * z - 0.397), ASSISE, GRÈS)
        m.bloc((0, h - 0.041, 0), (2 * x + 0.09, 0.142, 2 * z + 0.09), CALCAIRE, GRÈS)
        ceinture(m, x - 0.076, z - 0.076, sol + garde * 0.44, largeur, garde * 0.938, ombre, BLOC)
        ceinture(m, x - 0.027, z - 0.027, sol + garde, largeur + 0.102, 0.203, IVOIRE)
    else:
        # Simple feuillure pâle. Les volumes encastrés sous la corniche
        # sont fondus dans l'épaisseur de la rive.
        ceinture(m, x - 0.059, z - 0.059, sol + garde * 0.49, largeur, garde + 0.107, IVOIRE)
    if m.pres:
        for i in range(-7, 8):
            m.bloc((i * 1.077, sol + 0.076, 0), (0.021, 0.012, 2 * z - 1.034), ombre, GRÈS)
        for i in range(-5, 6):
            m.bloc((0, sol + 0.076, i * 0.891), (2 * x - 1.05, 0.011, 0.021), ombre, GRÈS)
        for j in range(4):
            with m.repere(a=j * 1.570796327):
                a, b = (z, x) if j % 2 else (x, z)
                for i in range(-int(a) + 1, int(a)):
                    m.bloc(
                        (i, sol + garde + 0.107, b - 0.069 - largeur * 0.5),
                        (0.019, 0.011, largeur + 0.105),
                        ombre,
                        GRÈS,
                    )
                for s in (-1, 1):
                    m.bloc((s * a * 0.695, h - 0.324, b - 0.31), (0.314, 0.585, 0.546), CALCAIRE, GRÈS)
                    m.bloc((s * a * 0.695, h - 0.651, b - 0.364), (0.373, 0.092, 0.606), ASSISE, GRÈS)
                    m.bloc((s * a * 0.695, h - 0.72, b - 0.401), (0.225, 0.151, 0.488), tuile, GRÈS)
    # Un petit corps de sortie, un lanterneau ou un séchoir à claire-voie.
    sx, sz = (x * 0.521 if profil == 0 else -x * 0.423), -z * 0.363
    u, l, r = {0: (4.414, 3.546, 2.351), 2: (3.668, 2.559, 1.08), 3: (6.075, 3.672, 2.244)}[profil]
    with m.repere(sx, sol + 0.08, sz):
        m.bloc((0, r * 0.5 - 0.127, 0), (u, r + 0.269, l), ombre, BLOC, dessous=False)
        m.bloc((0, r + 0.063, 0), (u + 0.501, 0.214, l + 0.479), clair, GRÈS)
        if m.lisible:
            m.bloc((0, r - 0.118, 0), (u + 0.171, 0.123, l + 0.13), ASSISE, GRÈS)
            if profil == 2:
                m.bloc((0, r + 0.188, 0), (u - 0.644, 0.128, l - 0.723), "548e91", VITRE)
                for k in range(-2, 3):
                    m.bloc((0.68 * k, r + 0.259, 0), (0.071, 0.077, l - 0.657), NOYER, BOIS)
            else:
                m.bloc((-0.379, 0.995, l * 0.5 + 0.013), (0.955, 2.018, 0.12), NOYER, BOIS)
                m.bloc((-0.387, 0.958, l * 0.5 + 0.098), (0.796, 1.84, 0.086), CHENE, BOIS)
                m.disque(-0.661, 0.892, l * 0.5 + 0.152, 0.053, OR, LAITON, 8, 0.066)
                if profil == 3:
                    for s in (-1, 1):
                        for i in range(4):
                            m.bloc(
                                (s * u * 0.5, 1.201, -1.031 + i * 0.674), (0.08, 1.181, 0.493), "435959", VITRE
                            )
            if m.pres:
                for s in (-1, 1):
                    m.bloc(
                        (s * (u / 2 - 0.241), r * 0.5, l * 0.5 + 0.017),
                        (0.216, r, 0.16),
                        melange(clair, 0.964),
                        GRÈS,
                    )
                m.bloc((0, r + 0.209, -l * 0.5), (u + 0.574, 0.097, 0.128), CALCAIRE, GRÈS)
    if not m.lisible:
        return
    q = -0.629 if sx > 0 else 0.638
    # Sorties de fumée jumelées et couvert de protection ajouré.
    with m.repere(x * q, sol, z * 0.243):
        m.bloc((0, 0.749, 0), (1.376, 1.676, 0.947), tuile, BLOC)
        m.bloc((0, 1.599, 0), (1.586, 0.203, 1.036), CALCAIRE, GRÈS)
        for s in (-1, 1):
            m.bloc((s * 0.611, 1.887, 0), (0.16, 0.396, 0.779), ASSISE, GRÈS)
            m.bloc((s * 0.36, 1.718, 0), (0.438, 0.08, 0.54), "534840", GRÈS)
        m.bloc((0, 2.136, 0), (1.634, 0.179, 1.119), clair, GRÈS)
