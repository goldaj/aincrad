"""Monuments de la vallée et des confins, à l'échelle de la marche.

Le repère des ailes est l'axe du moyeu. Le pivot du seuil et celui du fût
sont distants de 150 m sur l'axe nord-sud de la tour du labyrinthe.
"""

from math import cos, sin, tau, pi

from maillage import melange, BOIS, BLOC, CHAUX, GRÈS, LAITON, FER, CUIVRE, ÉTOFFE, ÉMAIL
from bati_charpente import huis
from bati_labyrinthe import portail_tour, tour
from bati_formes import (
    CALCAIRE,
    IVOIRE,
    ASSISE,
    OMBRE,
    BLEU,
    FER_NOIR,
    OR,
    BRONZE,
    CHENE,
    NOYER,
    CHATAIGNE,
    EAU,
)

BLANC = "fff4e0"
PIERRE = "c9b698"
SCHISTE = "907f70"


def moulin(m):
    """Fût blanchi, galerie de meunier et base appareillée, trois couronnements."""
    style = int(m.code[-1])
    couleur = ("437d88", "be5644", "75835e")[style]
    n = m.echelle(40, 24, 16)
    m.fut((0, -3.4, 0), (0, 1.65, 0), 6.69, 6.27, PIERRE, BLOC, n, nuance=0.051)
    m.fut((0, 1.65, 0), (0, 16.03, 0), 6.27, 4.491, BLANC, CHAUX, n, nuance=0.021)
    m.couronne(0, 18.19, 0, 4.48, 4.46, BLANC, CHAUX, n)
    m.moulure(0, 16.0, 0, 4.774, 0.49, CHATAIGNE, BOIS, n)
    m.couronne(0, 20.25, 0, 4.97, 0.462, CHENE, BOIS, n)
    m.fleche(0, 20.35, 0, 5.38, (6.2, 5.7, 7.24)[style], "pots" if style == 1 else "rouge")
    m.couronne(0, 8.19, 0, 6.58, 0.317, NOYER, BOIS, n)
    m.fut((0, 18.55, 4.04), (0, 18.55, 7.207), 0.673, 0.528, NOYER, BOIS, 16 if m.lisible else 8)
    if not m.lisible:
        return
    m.moulure(0, 1.65, 0, 6.408, 0.272, CALCAIRE, GRÈS, n)
    m.moulure(0, 7.69, 0, 5.623, 0.214, CALCAIRE, GRÈS, n)
    m.disque(0, 18.55, 4.451, 1.54, couleur, BOIS, n, 0.391)
    for z in (4.72, 6.418):
        m.disque(0, 18.55, z, 0.707, BRONZE, CUIVRE, n, 0.277)
    for i in range(8):
        with m.repere(a=tau * i / 8):
            if i == 0:
                m.vantaux(0, 6.511, 2.19, 3.121, CHENE, CALCAIRE, ogive=True)
                m.lanterne(-2.01, 2.57, 6.19, 1.34)
                m.lanterne(2.01, 2.57, 6.19, 1.34)
                if m.pres:
                    m.bloc((0, 3.977, 6.05), (2.43, 1.773, 0.322), IVOIRE, CHAUX)
            if i != 0 or style != 1:
                m.baie(0, 12.35, 4.971, 1.107, 1.901, couleur, arc=True)
                m.bloc((0, 12.21, 4.79), (2.55, 2.751, 0.31), BLANC, CHAUX)
            if m.pres:
                if i % 2 == 1 or i == 4:
                    m.baie(0, 4.92, 5.904, 0.89, 1.522, couleur)
                if i not in (0, 4):
                    m.baie(0, 18.25, 4.473, 0.92, 1.662, NOYER)
            with m.repere(a=pi / 8):
                m.poutre((0, 5.53, 5.632), (0, 8.043, 6.496), 0.267, CHENE)
                if m.pres:
                    m.poutre((0, 6.0, 5.7), (0, 8.28, 5.522), 0.215, CHENE)
                    m.bloc((0, 7.925, 6.081), (0.426, 0.278, 1.444), NOYER, BOIS)
    # La galerie reste à l'arrière du plan des voiles.
    count = 32 if m.pres else 16
    for i in range(count):
        a, b = i * tau / count, (i + 1) * tau / count
        x, z = 6.416 * sin(a), 6.416 * cos(a)
        m.bloc((x, 8.85, z), (0.125, 1.31, 0.125), CHENE, BOIS)
        for y in (8.755, 9.443) if m.pres else (9.443,):
            m.poutre((x, y, z), (6.416 * sin(b), y, 6.416 * cos(b)), 0.123, NOYER)
    if style == 0:
        # Deux portants et une cloche de bronze distincte sous le pignon.
        with m.repere(0, 0, 0, -pi / 2):
            for x in (-0.81, 0.81):
                m.bloc((x, 17.92, 4.99), (0.152, 3.54, 0.21), CHENE, BOIS)
            m.bloc((0, 19.617, 4.99), (2.09, 0.162, 0.241), NOYER, BOIS)
            m.fut((0, 18.3, 4.99), (0, 19.496, 4.99), 0.481, 0.193, OR, CUIVRE, 16)
            m.moulure(0, 18.29, 4.99, 0.65, 0.267, BRONZE, CUIVRE, 16)
            m.boule((0, 17.998, 4.99), (0.17, 0.212, 0.17), BRONZE, CUIVRE, 8, 4)


def ailes(m):
    """Quatre toiles enroulées sur des barreaux, vrillées le long du rayon."""
    m.disque(0, 0, 0, 0.849, NOYER, BOIS, m.echelle(24, 16, 8), 0.842)
    for k in range(4):
        a = tau * k / 4

        def p(r, largeur=0.0, d=0.0):
            return (
                r * cos(a) - largeur * sin(a),
                r * sin(a) + largeur * cos(a),
                d + largeur * (0.243 - 0.013 * r),
            )

        m.poutre(p(0.4), p(12.78), 0.337, CHENE)
        m.poutre(p(3.21, 1.62), p(12.55, 2.185), 0.135, NOYER)
        m.poutre(p(3.21, -0.57), p(12.55, -0.67), 0.097, NOYER)
        n = m.echelle(19, 9, 3)
        for i in range(n):
            t = i / n
            u = (i + 1) / n

            def extremites(s):
                r = 3.21 + 9.34 * s
                return p(r, 0.146, -0.071), p(r, 1.62 + 0.565 * s, -0.071)

            a0, a1 = extremites(t)
            b0, b1 = extremites(u)
            ton = "d16643" if i == n - 2 and n >= 9 else IVOIRE
            m.face([a0, b0, b1, a1], ton, ÉTOFFE, [(0, t * 6), (0, u * 6), (1, u * 6), (1, t * 6)])
            if m.lisible or i == 0:
                r = 3.21 + 9.34 * t
                m.poutre(p(r, -0.61 - 0.1 * t), p(r, 1.719 + 0.565 * t), 0.073, CHATAIGNE)
        m.poutre(p(12.52, -0.72), p(12.52, 2.234), 0.113, CHENE)
        if m.pres:
            for r in (0.887, 1.175, 2.811):
                m.fut(p(r), p(r + 0.14), 0.251, 0.25, FER_NOIR, FER, 10)
    if m.lisible:
        m.disque(0, 0, 0.44, 0.651, FER_NOIR, FER, 16, 0.224)
        m.disque(0, 0, 0.576, 0.351, OR, LAITON, 16, 0.113)


def voussoir(m, ri, re, bas, haut, a, b, ton, mat=GRÈS):
    """Segment de gradin ou de margelle. L'angle nul regarde vers le nord."""

    def point(r, h, t):
        return r * sin(t), h, -r * cos(t)

    au_sol = [point(r, bas, t) for r, t in ((ri, a), (re, a), (re, b), (ri, b))]
    dessus = [point(r, haut, t) for r, t in ((ri, a), (re, a), (re, b), (ri, b))]
    m.face(dessus[::-1], ton, mat)
    for j in (0, 1, 2, 3) if m.pres else (1, 3):
        k = (j + 1) % 4
        m.face([au_sol[k], au_sol[j], dessus[j], dessus[k]], melange(ton, 0.868), mat)


def fontaine(m):
    """Deux niveaux sur les cotes des jets et des nappes du shader d'Horunka."""
    k = 1.56
    n = m.echelle(48, 24, 16)
    m.couronne(0, -0.116, 0, 4.194, 0.671, PIERRE, BLOC, n)
    m.moulure(0, 0.27, 0, 4.149, 0.206, ASSISE, GRÈS, n)
    m.fut((0, 0.28, 0), (0, 1.21 * k, 0), 0.81, 0.49, IVOIRE, GRÈS, n)
    m.moulure(0, 1.13, 0, 0.826, 0.253, OR, LAITON, n)
    m.moulure(0, 1.23 * k, 0, 0.649, 0.222, CALCAIRE, GRÈS, n)
    m.fut((0, 1.229 * k, 0), (0, 1.67 * k, 0), 0.621, 1.56, IVOIRE, GRÈS, n)
    for x, y, z in [(0, 1.672 * k, 0), (0, 1.51 * k, 0)]:
        m.moulure(x, y, z, 1.647 if y > 2.42 else 1.32, 0.138, BRONZE, CUIVRE, n)
    for r, e, y, h in ((2.506, 0.171, 0.19, 0.745), (1.01, 0.108, 1.64, 2.015)):
        for i in range(n):
            a, b = i * tau / n, (i + 1) * tau / n
            teinte = melange(CALCAIRE, 0.901 + 0.135 * sin(i * 7.81))
            voussoir(m, (r - 0.007) * k, (r + e) * k, y * k, h * k, a, b, teinte)
            if m.pres:
                voussoir(
                    m,
                    (r - 0.027) * k,
                    (r + e + 0.04) * k,
                    (h - 0.127) * k,
                    (h - 0.035) * k,
                    a,
                    b,
                    melange(IVOIRE, 0.941 + 0.076 * cos(i * 3.1)),
                )
        # Teinte du lit de pierre visible sous la nappe et aux grands lointains.
        m.couronne(0, (h - 0.19) * k, 0, r * k, 0.11, EAU, ÉMAIL, n)
    if m.lisible:
        for i in range(8):
            a = i * tau / 8
            with m.repere(a=a):
                m.fut((0, 1.899 * k, k), (0, 1.899 * k, 1.184 * k), 0.172, 0.108, OR, CUIVRE, 10)
                m.disque(0, 1.899 * k, 1.145 * k, 0.139, BRONZE, LAITON, 10, 0.072)
                if m.pres:
                    m.disque(0, 1.899 * k, 1.186 * k, 0.071, OMBRE, FER, 10, 0.022)
                    m.disque(0, 0.632, 2.697 * k, 0.218, BRONZE, LAITON, 12, 0.079)
                    m.disque(0, 0.632, 2.73 * k, 0.129, BLEU, ÉMAIL, 12, 0.051)
                    m.poutre((0, 1.42, 0.528), (0, 2.581, 1.386), 0.169, IVOIRE, GRÈS)
    m.couronne(0, 3.057, 0, 0.372, 0.913, IVOIRE, GRÈS, 16)
    m.moulure(0, 3.484, 0, 0.562, 0.261, BRONZE, LAITON, 16)
    m.fut((0, 3.58, 0), (0, 4.153, 0), 0.158, 0.477, OR, LAITON, 6)
    m.fut((0, 4.151, 0), (0, 4.968, 0), 0.477, 0, "f4bb63", ÉMAIL, 6)


def hemicycle(m):
    from bati_plan import degres

    for ri, re, h, a, b, i, j, voie in degres():
        base = -0.72 if j == 0 else 0.03 * (j - 1)
        couleur = CALCAIRE if voie else ("d6c6b3" if j % 3 != 0 else "cca48c")
        ton = melange(couleur, 0.957 + 0.078 * sin(78.44 * i + 18.19 * j))
        voussoir(m, ri, re, base, h, a, b, ton, BLOC if not voie else GRÈS)
        if m.lisible:
            # La face d'appui ne dépasse la marche réelle que de deux centimètres.
            voussoir(
                m,
                ri - 0.034,
                re,
                h - (0.064 if voie else 0.113),
                h + 0.018,
                a,
                b,
                melange(IVOIRE, 0.927 + 0.052 * cos(i * 71.0)),
                GRÈS,
            )
        if m.pres and not voie:
            with m.repere(a=a):
                # De minces joints de pierre suivent les limites des blocs.
                m.poutre((0, h + 0.016, -ri), (0, h + 0.016, -re), 0.02, ASSISE, GRÈS)
            if j in (0, 3, 6):
                with m.repere(a=(a + b) * 0.5):
                    m.disque(0, h - 0.245, -ri + 0.055, 0.087, BRONZE, LAITON, 10, 0.052)
    n = m.echelle(52, 36, 26)
    for i in range(n):
        a, b = i * pi / n - pi * 0.5, (i + 1) * pi / n - pi * 0.5
        voussoir(m, 21.14, 21.633, -0.81, 5.32, a, b, PIERRE, BLOC)
        voussoir(m, 21.064, 21.748, 5.316, 5.56, a, b, IVOIRE)
    if m.lisible:
        for i in range(13):
            with m.repere(a=i * pi / 12 - pi * 0.5):
                m.bloc((0, 2.38, -21.481), (0.78, 6.09, 0.92), CALCAIRE, GRÈS)
                m.bloc((0, 5.69, -21.481), (0.932, 0.182, 1.067), PIERRE, GRÈS)


def scene(m):
    # Le parvis libre suit le nu du sol et laisse la circulation traverser l'orchestre.
    m.couronne(0, -0.061, 0, 9.151, 0.168, CALCAIRE, GRÈS, 60)
    m.bloc((0, -0.091, 6.917), (32.061, 0.224, 6.452), PIERRE, GRÈS)
    if m.lisible:
        for i in range(48):
            a, b = tau * i / 48, tau * (i + 1) / 48
            voussoir(m, 7.912, 8.802, 0.015, 0.037, a, b, SCHISTE if i % 2 else PIERRE)
            voussoir(m, 7.892, 8.019, 0.025, 0.048, a, b, BRONZE, LAITON)
            voussoir(m, 4.629, 4.747, 0.021, 0.037, a, b, SCHISTE)
            if i % 3 == 0:
                # Pavement à seize pointes en calcaire, grès rose et laiton.
                for s in (-1, 1):
                    m.face(
                        [
                            (r * sin(a + c), 0.034, -r * cos(a + c))
                            for r, c in ((0.179, 0), (2.42, 0.192 * s), (4.629 if i % 6 == 0 else 3.72, 0))
                        ],
                        "bc8762" if s < 0 else "ae7459",
                        GRÈS,
                    )
        m.couronne(0, 0.041, 0, 0.574, 0.024, BRONZE, LAITON, 16)
        m.couronne(0, 0.058, 0, 0.427, 0.022, "578991", ÉMAIL, 16)
        for k in (-1, 1):
            m.bloc((k * 12.138, 0.027, 3.913), (7.817, 0.043, 0.262), ASSISE, GRÈS)
    m.bloc((0, 3.291, 12), (16.0, 7.498, 5.4), PIERRE, BLOC)
    m.bloc((0, 5.22, 11.87), (16.181, 0.415, 5.428), CALCAIRE, GRÈS)
    with m.repere(0, 0, 12):
        m.toit(17.885, 7.62, 7.0, 2.879, "rouge", 2.69)
    for x in (-15, -10, -6, 6, 10, 15):
        m.colonne(x, 5, -0.33, 8.48, 0.643, IVOIRE)
    for signe in (-1, 1):
        m.bloc((signe * 10.54, 8.577, 5), (11.442, 0.662, 2.046), PIERRE, GRÈS)
        m.bloc((signe * 10.54, 8.956, 5), (11.727, 0.171, 2.294), CALCAIRE, GRÈS)
        if m.lisible:
            m.bloc((signe * 10.54, 8.706, 5), (11.591, 0.092, 2.091), OR, LAITON)
            with m.repere(a=pi):
                m.banniere(signe * 12.579, 8.527, -3.873, 2.084, 4.212, "b14437")
    with m.repere(0, 0, 9.3, pi):
        m.vantaux(0, 0, 3.781, 3.934, CHENE, IVOIRE, ogive=True)
        for s in (-1, 1):
            m.baie(s * 5.221, 3.279, 0, 1.257, 2.81, barres=True, arc=True)
            m.lanterne(s * 2.881, 3.523, 0.025, 1.776)
            if m.lisible:
                m.bloc((s * 7.891, 2.699, 0.073), (0.469, 6.42, 0.451), IVOIRE, GRÈS)


def entree_bourg(m):
    for s in (-1, 1):
        x = s * 7
        m.bloc((15 * s, 1.358, 0), (16, 4.221, 2.4), PIERRE, BLOC)
        m.bloc((15 * s, 3.572, 0), (16.15, 0.269, 2.601), CALCAIRE, GRÈS)
        m.couronne(x, 3.794, 0, 3.54, 9.433, BLANC, CHAUX)
        m.couronne(x, 0.311, 0, 3.601, 2.281, PIERRE, BLOC)
        m.moulure(x, 1.592, 0, 3.74, 0.312, CALCAIRE)
        m.moulure(x, 8.413, 0, 3.775, 0.71, CHENE, BOIS)
        m.fleche(x, 8.733, 0, 4.533, 5.887, "rouge")
        if m.lisible:
            for i in (0, 1, 2, -1):
                with m.repere(x, 0, 0, i * pi / 2):
                    m.baie(0, 5.853, 3.536, 0.724, 1.53, NOYER, arc=True)
                    if i % 2 == 0:
                        m.lanterne(0, 3.42, 3.55, 2.08)
            if m.pres:
                for i in range(1, 5):
                    m.bloc((s * (9.942 + 3 * i), 1.275, 0), (0.594, 4.485, 2.579), CALCAIRE, GRÈS)
    with m.repere(0, 0, 0):
        m.arc(0, 4.358, 0, 3.52, 0.762, 3.827, CALCAIRE, GRÈS, 0.772)
        m.bloc((0, 7.986, 0), (8.554, 0.772, 3.53), NOYER, BOIS)
        m.toit(8.755, 4.346, 8.217, 1.695, "pots", 1.779)
        for i in (0, 1):
            with m.repere(a=i * pi):
                m.disque(0, 7.71, 1.984, 0.713, BRONZE, LAITON, 20, 0.219)
                m.disque(0, 7.71, 2.102, 0.536, BLEU, ÉMAIL, 16, 0.129)
                if m.lisible:
                    for j in range(4):
                        a = pi * 0.5 * j + 0.67
                        m.poutre(
                            (0, 7.71, 2.2), (0.453 * sin(a), 7.71 + 0.453 * cos(a), 2.2), 0.117, OR, LAITON
                        )


def pont_rompu(m):
    """Canal arasé et cintres interrompus au milieu du versant de Dalhari."""
    m.bloc((0, 3.883, 0), (3.371, 16.627, 4.39), "c4b598", BLOC)
    m.bloc((0, -0.965, 0), (4.044, 6.655, 5.031), SCHISTE, BLOC)
    m.bloc((0, 2.219, 0), (4.359, 0.47, 5.288), ASSISE, GRÈS)
    m.bloc((0, 5.161, 0), (4.224, 0.613, 4.848), PIERRE, GRÈS)
    for s in (-1, 1):
        with m.repere(a=pi if s < 0 else 0):
            borne = 4 if m.code == "Vestige" and s > 0 else 11
            n = 11
            for i in range(borne):

                def pt(t, r, z):
                    a = t * pi * 0.5 / n
                    return (10 - r * cos(a), 5.24 + sin(a) * r * 0.839, z)

                teinte = melange(PIERRE, 0.91 + 0.11 * sin(i * 4.09))
                for k in (-1, 1):
                    m.face(
                        [
                            pt(t, r, k * 2.192)
                            for t, r in ((i, 8.311), (i + 1, 8.311), (i + 1, 9.768), (i, 9.768))
                        ],
                        teinte,
                        BLOC,
                    )
                    if m.lisible:
                        for r in (8.412, 9.58):
                            m.poutre(pt(i, r, k * 2.213), pt(i + 1, r, k * 2.213), 0.152, CALCAIRE, GRÈS)
                for r in (8.311, 9.768):
                    m.face(
                        [pt(t, r, k * 2.192) for t, k in ((i, -1), (i, 1), (i + 1, 1), (i + 1, -1))],
                        melange(teinte, 0.826),
                        GRÈS,
                    )
                if i == borne - 1:
                    m.face(
                        [
                            pt(i + 1, r, k * 2.193)
                            for r, k in ((8.311, -1), (8.311, 1), (9.768, 1), (9.768, -1))
                        ],
                        ASSISE,
                        BLOC,
                    )
            longueur = 2.173 if borne < n else 10.0
            m.bloc((longueur * 0.5, 13.828, 0), (longueur, 1.774, 3.899), PIERRE, BLOC)
            for k in (-1, 1):
                m.bloc((longueur * 0.5, 14.995, k * 1.852), (longueur, 0.825, 0.52), ASSISE, BLOC)
                if m.pres:
                    for i in range(int(longueur / 0.894)):
                        m.bloc(
                            (0.387 + i * 0.894, 15.477 + 0.067 * cos(i * 7.3), k * 1.852),
                            (0.853, 0.253, 0.632),
                            melange(CALCAIRE, 1.0 + 0.139 * sin(i * 9.8)),
                            GRÈS,
                        )
            if m.lisible and borne == n:
                # Remplissage du tympan entre la ligne du canal et l'extrados.
                for i in range(n):
                    for k in (-1, 1):
                        a, b = pt(i, 9.671, k * 1.804), pt(i + 1, 9.671, k * 1.804)
                        m.face([a, b, (b[0], 13.713, b[2]), (a[0], 13.713, a[2])], "a4988b", BLOC)
    if m.lisible:
        for k in (-1, 1):
            for i in range(6):
                m.bloc(
                    (0, 2.612 + i * 0.558, k * 2.196),
                    (2.21, 0.416, 0.14),
                    melange(PIERRE, 1.0 + 0.053 * sin(i * 9.871)),
                    GRÈS,
                )


def cadran(m):
    """Repère de bronze, bâton central sur un anneau de pierre bas."""
    n = m.echelle(60, 36, 24)
    for i in range(n):
        if 0.25 < i / n < 0.34 or 0.606 < i / n < 0.722:
            continue
        a, b = i * tau / n, (i + 1) * tau / n
        sommet = .19 + .022 * sin(i * 13.9)
        voussoir(m, 5.12, 6.376, -.844, sommet, a+.001, b-.001, PIERRE, BLOC)
        if m.lisible:
            majeur = i % (n // 12) == 0
            voussoir(m, 5.221, 6.263, sommet-.013, sommet+.018, a+.005, b-.005,
                     "446a69" if majeur else "675546", GRÈS)
            with m.repere(a=(a+b)*.5):
                # La flèche désigne le centre. La queue de chaque index est sertie dans le lit sombre.
                y = sommet+.021
                m.bloc((0,y,-5.921),(.124 if majeur else .069,.041,.508 if majeur else .298),OR,LAITON)
                if majeur:
                    m.face([(-.186,y+.023,-5.698),(0,y+.024,-5.304),(.186,y+.023,-5.698)],OR,LAITON)
                    m.couronne(0,y+.028,-5.696,.074,.042,"72c4b5",ÉMAIL,9)
                elif m.pres:
                    m.couronne(0,y+.021,-5.54,.046,.023,IVOIRE,GRÈS,8)
    m.couronne(0, 0.026, 0, 0.79, 0.562, ASSISE, BLOC, 12)
    m.moulure(0, 0.289, 0, 0.704, 0.151, BRONZE, CUIVRE, 16)
    m.colonne(0, 0, 0.256, 2.609, 0.304, BRONZE, CUIVRE)
    m.boule((0, 2.787, 0), (0.317,) * 3, OR, LAITON, 20, 10)
    if m.lisible:
        for i in range(12):
            with m.repere(a=i*tau/12):
                m.poutre((0,.332,-.539),(0,.452,-.304),.074,OR,LAITON)
                m.disque(0,.154,.789,.114,BRONZE,CUIVRE,10,.041)
                m.disque(0,.154,.818,.068,"4a9695",ÉMAIL,10,.027)
        for i in range(3):
            m.moulure(0,.516+.854*i,0,.33-.02*i,.114,OR,LAITON,20)
    if m.lisible:
        m.fut((0, 2.951, 0), (0, 3.377, 0), 0.167, 0.013, BRONZE, CUIVRE, 12)


def repos(m):
    """Abri sur la rive haute. Les quatre côtés laissent passer la marche."""
    for x in (-4, 4):
        for z in (-3, 3):
            m.bloc((x, 1.728, z), (0.405, 7.918, 0.405), CHENE, BOIS)
            m.bloc((x, -0.649, z), (0.697, 2.646, 0.697), PIERRE, BLOC)
            m.bloc((x, 0.679, z), (0.872, 0.191, 0.872), CALCAIRE, GRÈS)
            if m.lisible:
                m.poutre((x, 3.872, z), (x * 0.571, 5.537, z), 0.211, CHENE)
                m.poutre((x, 4.071, z), (x, 5.537, z * 0.546), 0.211, CHENE)
                for h in (0.984, 3.93, 5.165):
                    m.bloc((x, h, z), (0.439, 0.141, 0.439), FER_NOIR, FER)
        m.bloc((x, 5.47, 0), (0.386, 0.437, 7.618), NOYER, BOIS)
    for z in (-3, 3):
        m.bloc((0, 5.597, z), (9.617, 0.361, 0.386), CHENE, BOIS)
    m.toit(10.667, 8.194, 5.755, 3.844, "ardoise", 3.9)
    if m.pres:
        for i in (-1, 1):
            m.lanterne(i * 3.945, 3.42, 3.128, 1.574)


def objet(m):
    if m.code.startswith("Eolienne"):
        moulin(m)
    elif m.code == "Ailes":
        ailes(m)
    elif m.code == "Fontaine":
        fontaine(m)
    elif m.code == "Gradins":
        hemicycle(m)
    elif m.code == "Scene":
        scene(m)
    elif m.code == "Portique":
        entree_bourg(m)
    elif m.code == "SeuilBois":
        huis(m)
    elif m.code == "Tour":
        tour(m)
    elif m.code == "Seuil":
        portail_tour(m)
    elif m.code in ("Aqueduc", "Vestige"):
        pont_rompu(m)
    elif m.code == "Cadran":
        cadran(m)
    elif m.code == "Belvedere":
        repos(m)
    else:
        return False
    return True
