"""Cité du Départ : silhouettes singulières et surfaces à portée de main."""

from math import cos, sin, tau, pi

from maillage import ARDOISE, BOIS, BLOC, GRÈS, FER, LAITON, FEU, ÉMAIL
from bati_formes import CALCAIRE, IVOIRE, ASSISE, FER_NOIR, OR, BRONZE, NOYER
from bati_beffroi import horloge, torche
from bati_soutien import soutien
from bati_couronne import arcades, ajour
from bati_memorial import memorial
from bati_verrieres import oratoire, serre
from bati_nef import travee
from bati_pavoisement import pavoiser
from bati_ferrures import parement_du_hall, console_basse, naissance_du_tambour, porte_du_fond
from bati_palais import cour_du_palais
from bati_pavillon import pavillon
from bati_transept import chevet, croisillon, pile, retours, tambour_clocher

ACIER = "536478"
BLEUTE = "9aabb4"
PALE = "cbd3ca"
NOIR = "222f3e"
TURQUOISE = "3596a8"
VITRAIL = "638fb2"





def aiguille(m, x, y, z, r, h):
    m.fut((x, y, z), (x, y + h * 0.468, z), r, r * 0.851, ACIER, FER, 16, nuance=0.168)
    m.moulure(x, y + h * 0.453, z, r * 1.07, h * 0.061, BLEUTE, FER, 16)
    m.fut((x, y + h * 0.464, z), (x, y + h * 0.967, z), r * 0.981, 0.034, NOIR, FER, 12)
    m.fut((x, y + h * 0.781, z), (x, y + h, z), r * 0.337, 0.002, "cbbe8c", LAITON, 12)
    if m.lisible or m.code == "Palais":
        for i in range(8):
            a = tau * i / 8
            m.poutre(
                (x + cos(a) * r * 0.971, y + h * 0.467, z + sin(a) * r * 0.971),
                (x + cos(a) * r * 0.03, y + h * 0.93, z + sin(a) * r * 0.03),
                r * 0.085,
                ACIER,
                FER,
            )
            m.poutre(
                (x + cos(a) * r * 0.914, y + h * 0.113, z + sin(a) * r * 0.914),
                (x + cos(a) * r * 0.889, y + h * 0.352, z + sin(a) * r * 0.889),
                r * 0.136,
                BLEUTE,
                FER,
            )


def retombee(m, h, courbe, renfort):
    """Deux consoles sous l'appui, prises dans la ceinture basse du tambour."""
    dessous = h * 0.247 - 0.465
    base = 4.658
    for s in (-1, 1):
        u = 2.606 * s
        m.bloc((u, dessous - 0.19, 0.868), (0.887, 0.429, 1.737), ACIER, FER)
        m.poutre((u, base, 0.028), (u, dessous - 0.299, 1.429), 0.481, BLEUTE, FER, 0.617)
        m.bloc((u, (base + dessous) * 0.5 - 0.141, -0.07), (0.748, dessous - base + 0.655, 1.126), NOIR, FER)
        if m.pres and renfort:
            m.bloc((u, base + 0.233, 0.578), (0.984, 0.532, 1.188), ACIER, FER)
            m.poutre((u, base + 0.207, 0.538), (u, dessous - 0.379, 1.696), 0.093, BRONZE, LAITON)
            m.disque(u, dessous - 0.211, 1.766, 0.106, OR, LAITON, 8, 0.089)
    if not renfort:
        return
    # Le soupirail reste à l'intérieur du rayon des appuis. Son fond
    # rejoint les facettes du fût, même avec la courbure de la petite tour.
    with m.repere(0, 0, courbe):
        m.bloc((0, 1.984, -0.542), (3.794, 2.073, 1.028), NOIR, FER)
        m.bloc((0, 1.913, -0.018), (3.214, 1.416, 0.075), "1f3a4b", ÉMAIL)
        m.bloc((0, 2.848, 0.022), (3.856, 0.273, 0.292), ACIER, FER)
        m.bloc((0, 1.014, 0.019), (4.063, 0.279, 0.222), ACIER, FER)
        if m.pres:
            for i in range(-4, 5):
                m.bloc((i * 0.359, 1.89, 0.059), (0.103, 1.688, 0.118), BLEUTE, FER)
            m.bloc((0, 1.827, 0.081), (3.411, 0.149, 0.112), BRONZE, LAITON)
            for s in (-1, 1):
                m.bloc((s * 1.747, 1.917, 0.023), (0.193, 1.897, 0.198), ACIER, FER)
                m.disque(s * 1.747, 1.853, 0.146, 0.114, BRONZE, LAITON, 8, 0.058)


def croisement(x, z, r, a, largeur):
    """Ne pas faire ressortir un bout de corniche au travers d'une tour adjacente."""
    if z != 62:
        return False
    u = abs(x - r * 0.983 * sin(a))
    v = z + r * 0.983 * cos(a)
    for cx, cz, rayon in ((145, 90, 17.245), (88, 93, 21.582)):
        if (u - cx) ** 2 + (v - cz) ** 2 < (rayon + largeur) ** 2:
            return True
    return v < 87 and u < 161.5


def tambour(m, x, z, r, h, nb):
    """Lancettes jumelles, contreforts et consoles suivant la courbure du tambour."""
    if x:
        m.couronne(x, 4.212, z, r * 1.013, 1.053, ACIER, FER, 28)
    m.couronne(x, h - 0.63, z, r * 1.045, 1.644, BLEUTE, FER, 32)
    m.couronne(x, h - 2.119, z, r * 1.013, 0.65, BRONZE, LAITON, 28)
    if m.lisible and z > 30 and x:
        m.fut((x, -0.87, z), (x, 0.806, z), r + 0.064, r - 0.019, NOIR, FER, 32)
        m.fut((x, 0.778, z), (x, 0.974, z), r + 0.043, r - 0.124, ACIER, FER, 32)
        m.fut((x, 3.456, z), (x, 3.934, z), r - 0.349, r + 0.198, ACIER, FER, 32)
        m.couronne(x, 3.941, z, r * 1.013 + 0.069, 0.109, BRONZE, LAITON, 32)
    for i in range(nb):
        a = tau * i / nb
        # Le tambour principal disparaît derrière le massif de l'entrée.
        if z > 80 and abs(x) < 1 and cos(a) > 0.508:
            continue
        if z < 0 and cos(a) > 0.091 or z >= 0 and cos(a) < -0.264:
            continue
        with m.repere(x - r * 0.971 * sin(a), 0, z + r * 0.971 * cos(a), a):
            if not croisement(x, z, r, a, 0.1):
                pied = r * 0.029
                # La couronne du hall repose sur deux consoles au droit des
                # retours. Ses nervures s'arrêtent à la naissance de l'anneau.
                central = not x and z == 84
                bas = 3.943 if central else h * 0.114
                haut = h * 0.966
                m.bloc((0, (haut + bas) / 2, 0.131), (1.528, haut - bas, 2.045), BLEUTE, FER)
                if not central:
                    m.bloc((0, 1.934, pied - 0.601), (1.681, 5.364, 1.22), ACIER, FER)
                    m.bloc((0, 3.801, pied - 0.099), (2.036, 1.254, 0.934), BLEUTE, FER)
                if m.lisible and not central:
                    m.bloc((0, 4.496, pied - 0.038), (2.247, 0.347, 1.116), ACIER, FER)
                    m.bloc((0, 0.109, pied - 0.292), (2.136, 1.283, 0.833), NOIR, FER)
                    m.bloc((0, 1.886, pied - 0.071), (0.663, 2.369, 0.253), BLEUTE, FER)
                if m.pres and not central:
                    m.bloc((0, 1.904, pied + 0.031), (0.173, 1.958, 0.157), BRONZE, LAITON)
                    m.disque(0, 2.361, pied + 0.132, 0.227, NOIR, FER, 10, 0.097)
                    m.disque(0, 2.361, pied + 0.202, 0.142, "62b6d2", FEU, 9, 0.087)
                m.bloc((0, h - 0.308, 0.919), (3.511, 3.994, 2.648), ACIER, FER)
                m.fut((0, h + 0.667, 0.796), (0, h + 5.443, 0.796), 1.325, 0.041, NOIR, FER, 7)
                if m.lisible:
                    m.bloc((0, h * 0.513, 1.242), (0.278, h * 0.502, 0.353), BRONZE, LAITON)
        a += pi / nb
        if croisement(x, z, r, a, 2.026):
            continue
        with m.repere(x - r * 0.982 * sin(a), 0, z + r * 0.982 * cos(a), a):
            m.bloc((0, h * 0.493, 0.213), (6.738, h * 0.513, 1.23), NOIR, FER)
            m.disque(0, h * 0.731, 0.471, 3.364, NOIR, FER, 12, 0.964)
            for s in (-1, 1):
                m.bloc((s * 1.457, h * 0.519, 0.864), (1.695, h * 0.439, 0.432), "397d9c", ÉMAIL)
                m.bloc((s * 1.457, h * 0.519, 1.146), (0.226, h * 0.444, 0.173), ACIER, FER)
            m.disque(0, h * 0.789, 1.014, 0.947, "54b2b7", FEU, 10, 0.416)
            if m.lisible:
                m.arc(0, h * 0.726, 0.913, 3.231, 0.54, 0.796, ACIER, FER, 0.962, 12)
                m.bloc((0, h * 0.247, 0.962), (7.463, 0.94, 1.749), BLEUTE, FER)
                retombee(m, h, r * 0.018 - 0.094, z > 30 and bool(x))
                m.bloc((0, h * 0.571, 0.982), (6.614, 0.417, 0.64), ACIER, FER)


def retour_du_palais(m, s):
    """Le mur en saillie rejoint le tambour par trois baies et une quatrième en retour."""
    for x, z, a, w, n in [(s * 162.264, 20.07, -s * pi / 2, 36.156, 3), (s * 157.132, 1.763, pi, 10.659, 1)]:
        with m.repere(x, 0, z, a):
            m.bloc((0, 2.016, 0.037), (w, 5.451, 0.451), NOIR, FER)
            m.bloc((0, 4.817, 0.149), (w + 0.11, 0.792, 0.651), ACIER, FER)
            m.bloc((0, 26.786, 0.131), (w + 0.338, 1.598, 1.512), BLEUTE, FER)
            m.bloc((0, 28.496, 0.136), (w + 0.416, 0.854, 1.236), NOIR, FER)
            m.bloc((0, 27.906, 0.271), (w + 0.197, 0.337, 1.216), BRONZE, LAITON)
            for i in range(n):
                with m.repere(w * ((i + 0.5) / n - 0.5), 0, 0):
                    m.bloc((0, 12.254, 0.127), (7.913, 14.243, 0.577), NOIR, FER)
                    m.disque(0, 19.293, 0.153, 3.966, NOIR, FER, 16, 0.397)
                    m.disque(0, 20.36, 0.446, 1.155, "54b2b7", FEU, 10, 0.239)
                    for k in (-1, 1):
                        m.bloc((k * 1.613, 12.743, 0.441), (2.519, 11.878, 0.193), "38728c", ÉMAIL)
                        m.bloc((k * 1.613, 12.821, 0.553), (0.224, 12.468, 0.178), BLEUTE, FER)
                    m.bloc((0, 6.509, 0.298), (8.267, 0.714, 0.986), ACIER, FER)
                    if not m.lisible:
                        continue
                    m.arc(0, 19.291, 0.348, 3.853, 0.645, 0.681, BLEUTE, FER, 1.0, 15)
                    m.bloc((0, 12.264, 0.539), (0.548, 14.451, 0.336), ACIER, FER)
                    m.bloc((0, 14.364, 0.647), (7.514, 0.376, 0.421), ACIER, FER)
                    for k in (-1, 1):
                        m.bloc((k * 4.141, 12.197, 0.325), (0.648, 14.729, 0.672), BLEUTE, FER)
                        m.bloc((k * 4.209, 2.237, 0.221), (0.826, 5.046, 0.619), ACIER, FER)
                    if m.pres:
                        for k in (-1, 1):
                            m.bloc((k * 4.139, 12.204, 0.701), (0.141, 14.293, 0.153), BRONZE, LAITON)
                            m.bloc((k * 2.821, 2.044, 0.326), (0.173, 2.842, 0.396), BLEUTE, FER)
                        # Soupirail du soubassement. Trois strates marquent
                        # son épaisseur lorsqu'on longe la rive à hauteur d'œil.
                        m.bloc((0, 1.997, 0.276), (4.274, 2.018, 0.212), FER_NOIR, FER)
                        m.bloc((0, 1.989, 0.369), (3.898, 1.603, 0.151), "193243", ÉMAIL)
                        m.arc(0, 2.958, 0.404, 2.029, 0.251, 0.376, ACIER, FER, 0.529, 11)
                        for k in range(-4, 5):
                            m.bloc((k * 0.436, 2.016, 0.511), (0.09, 1.819, 0.195), BLEUTE, FER)
                        m.bloc((0, 1.903, 0.568), (4.257, 0.137, 0.231), ACIER, FER)
                        m.bloc((0, 0.948, 0.316), (4.628, 0.271, 0.516), BRONZE, LAITON)
    if m.lisible:
        for z in (1.917, 14.028, 26.103):
            with m.repere(s * 161.566, 0, z, -s * pi / 2):
                m.bloc((0, 13.129, 0.274), (1.717, 29.095, 2.284), ACIER, FER)
                m.bloc((0, 14.086, 1.414), (0.793, 22.641, 0.352), BLEUTE, FER)
                m.bloc((0, 26.38, 0.653), (2.484, 2.751, 2.471), NOIR, FER)
                m.fut((0, 27.719, 0.721), (0, 32.594, 0.721), 1.061, 0.026, ACIER, FER, 8)
                if m.pres:
                    m.bloc((0, 13.164, 1.614), (0.134, 19.467, 0.145), BRONZE, LAITON)
                    m.disque(0, 4.712, 1.739, 0.469, NOIR, FER, 8, 0.198)
                    m.disque(0, 4.712, 1.883, 0.302, "7bd9e8", FEU, 8, 0.103)
    # Une verrière à croupe tronquée rattrape le toit de l'aile en retrait.
    with m.repere(s * 149.172, 0, 21.111, pi / 2):
        m.toit(42.938, 28.669, 28.749, 6.865, (FER, "354861", ACIER), 8.797, False)
        if m.lisible:
            for k in (-1, 1):
                for j in range(-2, 3):
                    m.poutre((j * 7.317, 28.718, k * 14.385), (j * 5.783, 35.682, 0), 0.468, ACIER, FER)


def palais(m):
    """Le dôme sombre et les deux pointes restent au-dessus de la ligne des arcades."""
    m.bloc((0, 10.869, -14), (304.0, 26.18, 210.0), "657381", FER)
    m.bloc((0, 13.144, 40.392), (324.533, 30.6, 77.216), FER_NOIR, FER)
    m.bloc((0, 11.44, 65.0), (326.0, 26.67, 50.0), ACIER, FER)
    for s in (-1, 1):
        retour_du_palais(m, s)
        with m.repere(118 * s, 0, -15, pi / 2):
            m.bloc((0, 12.0, 0), (207.0, 28.224, 67.0), ACIER, FER)
            m.toit(207.0, 67.0, 26.0, 10.0, (FER, "303c4d", ACIER), 20.0, False)
        for x, z, r, h in ((106, -76, 45, 11), (124, 62, 47, 9.5), (88, 93, 22, 8.5)):
            m.couronne(s * x, 12.4, z, r * 0.981, 30.2, FER_NOIR, FER, 24)
            if z < 0:
                m.moulure(s * x, 1.05, z, r + 0.089, 2.573, ACIER, FER, 24)
            m.dome(s * x, 27.0, z, r, h, "435260", FER, m.echelle(32, 18, 14))
            tambour(m, s * x, z, r, 25.72, 24 if r > 30 else 12)
        # Bâti plaqué au bord interne des douves et relié aux ailes du plan.
        m.couronne(145 * s, 17.0, 90, 17.041, 37.398, FER_NOIR, FER, m.echelle(32, 24, 16))
        tambour(m, 145 * s, 90, 17.245, 33.4, 8)
        aiguille(m, 145 * s, 31.0, 90.0, 15.791, 18.17)
        aiguille(m, 141 * s, 22.0, -97.0, 11.127, 23.0)
    # La calotte arrière reste sous la ligne de la coupole centrale.
    m.couronne(0, 25.224, -12, 72.99, 17.358, FER_NOIR, FER, 48)
    m.dome(0, 33.0, -12, 73.0, 14.27, "344559", FER, m.echelle(48, 36, 24), False)
    naissance_du_tambour(m)
    tambour(m, 0, 105, 29.72, 30.23, 20)
    cour_du_palais(m)
    for s in (-1, 1):
        for k in range(5):
            x = s * (39.826 + k * 19.761)
            with m.repere(x, 0, 90.078):
                with m.repere(z=0.914):
                    console_basse(m, 5.888, 2.481, 3.974)
                m.bloc((0, 14.321, 0), (2.753, 21.252, 3.36), BLEUTE, FER)
                m.bloc((0, 5.451, 0), (5.89, 3.233, 6.79), ACIER, FER)
                m.bloc((0, 23.794, 0), (5.66, 1.232, 6.783), NOIR, FER)
                if m.pres:
                    m.bloc((0, 9.248, 1.643), (0.491, 0.744, 0.377), NOIR, FER)
                    m.lanterne(0, 8.083, 1.849, 2.531)
        for a, b, w, q in [(151.967 * s, -13.0, 208.0, -s * pi / 2), (0.0, -119.0, 289.0, pi)]:
            if not a and s == 1:
                continue
            with m.repere(a, 0, b, q):
                m.bloc((0, 2.4, -0.115), (w, 5.4, 0.534), FER_NOIR, FER)
                m.bloc((0, 5.276, 0.216), (w, 0.365, 0.83), BLEUTE, FER)
                m.bloc((0, 22.578, 0.224), (w, 1.773, 1.254), NOIR, FER)
                nb = int(w / 14)
                for j in range(nb):
                    x = w * ((j + 0.5) / nb - 0.5)
                    with m.repere(x):
                        console_basse(m, 2.451, 1.694)
                    m.bloc((x, 13.775, 0.574), (2.45, 19.485, 2.24), ACIER, FER)
                    if m.pres:
                        m.bloc((x, 11.613, 1.737), (0.73, 15.0, 0.395), NOIR, FER)
                        m.bloc((x, 6.78, 1.968), (0.163, 1.918, 0.072), "7bd9e8", FEU)
        m.bloc((21.651 * s, 11.013, 132.0), (4.24, 25.01, 6.06), FER_NOIR, FER)
        m.bloc((21.651 * s, 1.847, 132.0), (7.891, 4.93, 8.014), BLEUTE, FER)
        m.bloc((21.651 * s, 22.0, 132.0), (8.133, 2.231, 7.865), BLEUTE, FER)
        pavoiser(m, s)
        for i in range(3):
            x = (24.7 + i * 4.021) * s
            with m.repere(x, 0, 131.493):
                console_basse(m, 1.203, 1.182)
            m.bloc((x, 10.655, 131.83), (1.2, 13.364, 1.69), NOIR, FER)
            m.bloc((x, 12.0, 132.8), (0.2, 5.7, 0.28), TURQUOISE, FEU)
    parement_du_hall(m)
    # Les battants d'origine ferment à présent le fond de la galerie.
    with m.repere(z=-42.5):
        m.bloc((0, 10.497, 133.028), (27.849, 22.588, 5.144), NOIR, FER)
        m.bloc((0, 11.488, 135.74), (21.639, 23.55, 0.719), ACIER, FER)
        m.arc(0, 12.26, 135.53, 10.317, 1.519, 1.753, BLEUTE, FER, 1.0, 27)
        for s in (-1, 1):
            m.bloc((s * 5.2, 6.226, 136.209), (10.242, 13.684, 0.894), NOIR, FER)
            m.bloc((s * 10.678, 6.181, 136.103), (1.913, 14.029, 1.619), BLEUTE, FER)
            m.bloc((s * 10.678, 6.437, 137.041), (0.277, 9.725, 0.451), "5ed0e9", FEU)
            m.disque(s * 1.402, 3.991, 137.072, 0.517, OR, LAITON, 14, 0.316)
            m.disque(s * 1.402, 3.991, 137.258, 0.251, "3bb1bc", FEU, 14, 0.169)
        m.disque(0, 16.921, 136.617, 3.95, NOIR, FER, 28, 0.419)
        for i in range(12):
            a = tau * i / 12
            m.poutre((0, 16.921, 136.936), (sin(a) * 3.613, 16.921 + cos(a) * 3.613, 136.936), 0.245, BLEUTE, FER)
        m.disque(0, 16.921, 137.19, 1.197, TURQUOISE, FEU, 24, 0.274)
        porte_du_fond(m)





def abat_son(m, x, y, z, r, h, bleu=True):
    """Clocher carré, baies doubles et ardoise bleu cendré."""
    ton = "8298ae" if bleu else "5c7184"
    m.bloc((x, y + h * 0.5, z), (r * 1.66, h, r * 1.66), IVOIRE, BLOC)
    for a in (0, pi / 2, pi, -pi / 2):
        with m.repere(x, y, z, a):
            for k in (-1, 1):
                m.bloc((k * r * 0.334, h * 0.733, r * 0.862), (r * 0.472, h * 0.319, r * 0.09), FER_NOIR, FER)
                if m.lisible:
                    for j in range(7):
                        m.bloc(
                            (k * r * 0.334, h * (0.612 + 0.039 * j), r * 0.912),
                            (r * 0.447, h * 0.015, r * 0.127),
                            ASSISE,
                            BOIS,
                        )
                    m.arc(
                        k * r * 0.334,
                        h * 0.899,
                        r * 0.925,
                        r * 0.237,
                        r * 0.074,
                        r * 0.154,
                        IVOIRE,
                        GRÈS,
                        1.0,
                        7,
                    )
    for v in (0.068, 0.531, 1.0):
        m.bloc((x, y + h * v, z), (r * 1.919, h * 0.057, r * 1.919), CALCAIRE, GRÈS)
    m.fut((x, y + h, z), (x, y + h + r * 2.422, z), 1.436 * r, 0.024, ton, ARDOISE, 4, angle=pi / 4)
    if m.lisible:
        for s in (-1, 1):
            for k in (-1, 1):
                m.poutre((x + s * r, y + h, z + k * r), (x, y + h + r * 2.38, z), 0.122, BLEUTE, FER)


def eglise(m):
    # La nef principale et les deux chapelles occupent l'emprise de leurs toits.
    with m.repere(0, 0, -4, pi / 2):
        m.bloc((0, 6.645, 0), (52.4, 15.77, 21.8), IVOIRE, BLOC)
        m.toit(54.0, 23.0, 14.486, 7.156, "ardoise", 0.0, False)
    for k in (-1, 1):
        with m.repere(k * 16, 0, 3, pi / 2):
            m.bloc((0, 3.69, 0), (37, 10.04, 9.99), CALCAIRE, BLOC)
            m.toit(39.0, 11.0, 8.71, 4.789, "ardoise", 0.0, False)
        with m.repere(k * 20.994, 0, 3, -pi * k / 2):
            for j in range(-2, 3):
                m.baie(j * 6.616, 4.937, 0.0, 1.812, 3.16, arc=True)
                m.bloc((j * 6.616 + 3.307, 3.546, 0.388), (0.711, 9.16, 0.896), IVOIRE, GRÈS)
        for x, y, z in [(k * 10.367, 17.2, 22.12), (k * 20.776, 10.734, 21.73)]:
            m.bloc((x, y * 0.5 - 1.11, z), (1.322, y + 2.42, 1.344), PALE, GRÈS)
            m.fut((x, y, z), (x, y + 3.33, z), 1.154, 0.1, ASSISE, GRÈS, 5)
            if m.lisible:
                m.boule((x, y + 3.411, z), (0.207,) * 3, OR, LAITON, 8, 4)
        m.rosace(k * 16.0, 6.574, 21.619, 1.566, "68829c")
        if m.lisible:
            m.baie(k * 16.0, 2.846, 21.56, 1.689, 2.873, barres=True, arc=True)
            m.bloc((k * 16.0, 0.145, 21.632), (8.466, 1.161, 0.552), PALE, GRÈS)
            m.banniere(k * 7.051, 12.827, 22.641, 1.878, 6.253, "537783")
    # Trois rosaces sur le fronton, un seul clocher derrière le pignon.
    m.rosace(0, 11.412, 22.413, 2.359, "718db5")
    m.vantaux(0, 22.43, 5.298, 5.02, NOYER, PALE, ogive=True)
    for k in (-1, 1):
        m.colonne(k * 3.923, 22.871, -0.747, 5.66, 0.548, CALCAIRE)
        m.lanterne(k * 6.41, 3.32, 22.64, 1.638)
    m.arc(0, 5.28, 23.017, 3.687, 0.562, 0.661, CALCAIRE, GRÈS, 0.811)
    if m.lisible:
        m.disque(0, 17.432, 23.034, 1.491, PALE, GRÈS, 16, 0.255)
        m.disque(0, 17.432, 23.193, 1.117, BLEUTE, FER, 16, 0.178)
        for i in range(8):
            a = tau * i / 8
            m.poutre((0, 17.432, 23.334), (0.951 * cos(a), 17.432 + 0.951 * sin(a), 23.334), 0.141, OR, LAITON)
    m.poutre((-11.58, 14.441, 23.013), (0, 21.811, 23.013), 0.423, CALCAIRE, GRÈS)
    m.poutre((11.58, 14.441, 23.013), (0, 21.811, 23.013), 0.423, CALCAIRE, GRÈS)
    abat_son(m, 0, 16.5, 7.344, 4.112, 13.24)
    haut = 40.657
    m.bloc((0, haut, 7.344), (0.26, 3.267, 0.22), FER_NOIR, FER)
    m.bloc((0, haut + 0.46, 7.344), (1.913, 0.26, 0.24), FER_NOIR, FER)


def basilique(m):
    # Deux grands clochers appartiennent à chaque grande église de la Cité,
    # distincte de l'édifice documenté dans le district est 7.
    with m.repere(0, 0, 0, pi / 2):
        # Le parement, les nervures et les embrasures sont pris dans le mètre
        # extérieur du gabarit pour garder libres les trottoirs de la nef.
        m.bloc((0.524, 12.0, 0), (117.952, 27.0, 42.986), CALCAIRE, BLOC)
        m.toit(122.0, 48.0, 25.31, 13.23, "ardoise", 0, False)
    with m.repere(0, 0, -18.0):
        m.bloc((0, 8.0, 0), (88.966, 19.0, 25.014), IVOIRE, BLOC)
        m.toit(93.0, 29.0, 17.33, 9.61, "pale", 7.732, False)
    retours(m)
    chevet(m)
    m.couronne(0, 34.0, -18.0, 21.84, 14.0, ASSISE, BLOC)
    m.dome(0, 40.0, -18.0, 24.0, 16.12, "718592", FER)
    for k in (-1, 1):
        croisillon(m, k)
        with m.repere(k * 29, 0, 44.0):
            tambour_clocher(m, k)
        abat_son(m, k * 29, 24.0, 44.0, 8.422, 17.811, False)
        for u, v, n in [(-58.438, -30.433, 3), (-5.41, 33.85, 4)]:
            pas = (v - u) / n
            with m.repere(k * 21.478, 0, (u + v) / 2, -k * pi / 2):
                m.bloc((0, 0.314, 0.316), (v - u, 2.073, 0.774), ASSISE, GRÈS)
                m.bloc((0, 1.437, 0.403), (v - u, 0.374, 0.887), CALCAIRE, GRÈS)
                m.bloc((0, 24.78, 0.441), (v - u, 1.049, 1.149), IVOIRE, GRÈS)
                for j in range(n + 1):
                    pile(m, pas * (j - n * 0.5), 24.52)
                    if j < n:
                        x = pas * (j + 0.5 - n * 0.5)
                        travee(m, x, j + n + k)
    m.vantaux(0, 59.51, 7.23, 8.756, NOYER, CALCAIRE, ogive=True)
    m.rosace(0, 19.639, 59.56, 5.053, "538b9c")
    m.bloc((0, 25.137, 60.561), (49.074, 0.943, 2.076), ASSISE, GRÈS)
    for k in (-1, 1):
        m.poutre((24.09 * k, 25.43, 61.166), (0, 38.67, 61.166), 0.88, CALCAIRE, GRÈS)
        m.poutre((21.01 * k, 25.43, 61.166), (0, 36.64, 61.166), 0.39, OR, LAITON)
    m.rosace(0, 29.627, 61.132, 2.833, "73928b")
    for s in (-1, 1):
        m.colonne(s * 8.15, 61.0, -1.0, 23.478, 1.605)
        m.banniere(s * 13.596, 22.8, 60.0, 3.631, 13.718, "884c4c")


def monument(m):
    fonction = {
        "Soutien": soutien,
        "Arcade": arcades,
        "Parvis": arcades,
        "Terrasse": arcades,
        "Ajour": ajour,
        "Memorial": memorial,
        "Voute": arcades,
        "Palais": palais,
        "Horloge": horloge,
        "Torche": torche,
        "Eglise": eglise,
        "Basilique": basilique,
        "Oratoire": oratoire,
        "Pavillon": pavillon,
        "Serre": serre,
    }.get(m.code.rstrip("0123456789"))
    if fonction:
        fonction(m)
        return True
    return False
