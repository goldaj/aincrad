"""Armurerie abordable des petites rues. La forge, le cuir et le niveau des réserves sont proposés."""

from math import pi
from maillage import BOIS, FER, BLOC, LAITON, ÉMAIL, ÉTOFFE, GRÈS
from quartiers_logis import Adresse, contour, vue_rue
from boutiques import galerie, pilier, bastingage, pendants
from charpente_logis import place, sol, suspension
from armurerie import (
    NUIT,
    AZUR,
    GRIS,
    ETAIN,
    FERME,
    ROUX,
    enseigne,
    lame,
    casque,
    ecu,
    pavois,
    presentoir,
    rondache,
    harnois,
)
from orfevrerie_logis import applique, astre, motif_boiserie, cadran
from hotellerie import comptoir, lutrin, installer
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, carpette, pietement, etagere, coffre, tenture, cierge
from plantes_logis import pot
from objets_logis import caissette, futaille, sieges
from sellerie import alenes, claie, tabletier, fuseau, TEINTES
from salles_eglise import chaise
from outils_atelier import tas, meule, soufflet, foyer_forge, marteau, pinces
from vaisselle import tasse

ADRESSE = Adresse(
    1008, "Armes", 2632, 3403, "Armurerie des petites rues", "Armurerie", "Traverse de l’armurerie", recul=3.271
)
B, F, R = ADRESSE.emprise
H = ADRESSE.front.rez
ESC = -12.309
O = 4.147
N = -9.701
VIEUX = "5e3b2d"
CENDRE = "725945"
ARDOISE = "465862"
GRENAT = "833d37"


def structure(d):
    def baie(b, j, i, n, typ):
        if not b and (j == 1 and i == 1 or j == 2 and i in (0, 1, 3)):
            return None
        if not b and j in (0, 3) and i not in (0, n - 1):
            return "jour"
        if b and j == 1 and i == 1:
            return None
        if b and j == 2 and i == 1:
            return "jour"
        return typ

    contour(d, ADRESSE, tons=("ba9e72", "e8c799"), hublot=baie, lambris=0.819)
    vue_rue(d, ADRESSE, porche="armurerie")
    for x1, x2, mat, tons in [
        (-B, -O, BOIS, ("885337", "78412e", "935f3e")),
        (-O, O, GRÈS, ("a2957a", "9c8973", "aa9779")),
        (O, B, GRÈS, ("67574a", "7d634d", "856c56", "907565")),
    ]:
        sol(
            d,
            x1,
            x2,
            F,
            R,
            mat=mat,
            teintes=tons,
            module=(2.718, 0.247) if mat == BOIS else (0.571, 0.446),
            joindre=0.008,
        )
    galerie(d, ADRESSE, (-12.249, -4.20, ESC, 1.951), jour=(-O, O, N, R), teinte=VIEUX)
    for k in (-1, 1):
        for i, z in enumerate((-1.128, -5.371, N)):
            x = O * k
            d.serie("Poteau", (x, 0, z), 0, pilier, H - 0.26, teinte=VIEUX, socle="99866f", fer=FERME)
            d.bloc((x, 1.837, z), (0.424, 3.682, 0.424))
            d.bloc((x, 0.242, z), (0.61, 0.491, 0.61), plan=False)
        bastingage(d, O * k, (R + N) * 0.5, R - N, H, a=k * pi * 0.5)
        for z in (-2.03, -7.278):
            d.serie("Veilleuse", (k * (O - 0.151), H + 0.78, z), k * pi * 0.5, applique)
            d.lumiere((k * (O - 0.576), H + 0.556, z), "ffcf91", 4.368, 1.919, 0.821)
    bastingage(d, 0, N, 2 * O, H)
    m = d.lot("Chevalement", "Charpente")
    for s in (-1, 1):
        m.bloc((s * O, H - 0.257, (R + N) / 2), (0.314, 0.347, R - N + 0.117), VIEUX, BOIS)
        for j in range(2):
            x = s * (2.511 + j * 0.69)
            m.poutre((x, 5.174, N - 0.024), (s * (1.281 + j * 0.69), 6.924, N - 0.024), 0.126, CHENE)
    for z in (-2.051, -7.367):
        for s in (-1, 1):
            if z < -4:
                # Le passage au-dessus du comptoir doit rester lisible depuis les deux coursives.
                cintre = [
                    (s * 4.098, H - 0.276, z),
                    (s * 4.039, 4.873, z),
                    (s * 3.746, 5.676, z),
                    (s * 3.251, 6.165, z),
                    (s * 2.293, 6.637, z),
                    (s * 1.027, 6.826, z),
                ]
                m.courbe(cintre, [0.143, 0.136, 0.124, 0.119, 0.099, 0.085], VIEUX, BOIS, 9, lisser=True)
                m.courbe([(x, y + 0.051, z + 0.109) for x, y, z in cintre], 0.021, OR, LAITON, 7, lisser=True)
                for x, y, t in cintre[2:5]:
                    m.poutre((x, y + 0.013, t), (x, 6.873, t), 0.071, CHENE)
                    m.disque(x, y, t + 0.127, 0.084, BRONZE, LAITON, 8, 0.047)
                with m.repere(s * 3.756, 6.314, z + 0.066):
                    astre(m, 0.206, OR, e=0.046)
            else:
                m.poutre((s * 4.043, H - 0.357, z), (0, 6.897, z), 0.181, NOYER)
                m.poutre((s * 4.154, H + 0.036, z), (s * 2.169, H + 2.874, z), 0.102, VIEUX)
                for x in (2.31, 3.19):
                    v = 6.896 - 0.821 * x
                    m.poutre((s * x, v, z), (s * x, 6.911, z), 0.041, BRONZE, LAITON)
        m.bloc((0, 6.776, z), (8.766, 0.284, 0.209), NOYER, BOIS)
    # La vue dégagée depuis la porte s'étend du socle en pierre aux deux sabres et à leur étoile.
    suspension(d, 0, -2.131, 4.954, 6.899, taille=0.79, teinte="dff5f4", niveau=3.131, rayon=7.347)
    d.lumiere((0, 5.794, -6.431), "fff1cf", 6.237, 2.211)
    contrejour(d)
    d.repere("Écu aux deux lames", 0.0, -5.226)
    d.vue("hall", (0, 1.67, -1.973), (0, 3.323, -8.712), 69)
    d.vue("charpente", (-2.346, 1.67, -3.471), (0.713, 5.289, -7.407), 71)
    d.vue("sortie", (-1.672, 1.67, -5.69), (0.397, 2.337, -0.426), 69)


def contrejour(d):
    m = d.lot("Rosace", "Orfèvrerie")
    with m.repere(0, H + 1.421, R - 0.19, pi):
        with m.repere(0, -1.276, 0):
            motif_boiserie(m, 5.699, 2.528, fond=NUIT, embleme=False)
        for k in (-1, 1):
            for i in range(-2, 3):
                v = i * 0.426
                m.poutre((k * 0.583, v * 0.177, 0.106), (k * 2.559, v, 0.106), 0.041, BRONZE, LAITON)
                m.disque(k * 2.562, v, 0.132, 0.066, OR, LAITON, 6, 0.053)
            with m.repere(k * 1.832, 0.213, 0.264):
                lame(m, 1.119, 0.136, variante=1)
        with m.repere(0, 0, 0.165):
            cadran(m, 1.036, fond=AZUR, variante=1)
    for k in (-1, 1):
        m.bloc((k * 1.17, 3.257, R - 0.214), (0.531, 0.048, 0.078), CHENE, BOIS)
        for i in range(3):
            m.disque(k * (1.569 + 0.221 * i), 3.251, R - 0.207, 0.064, BRONZE, LAITON, 5, 0.078)
    d.lumiere((0, H + 1.453, -1.354), "ffe5aa", 4.286, 1.224)
    d.vue("rosace", (-1.716, 1.67, -5.911), (0.086, 4.331, -0.564), 64)


def teinturerie(d, m):
    # Le conduit en briques prolonge exactement la hotte visible au rez-de-chaussée.
    with place(d, m, B - 0.669, -7.296, H, 1.578, 1.099, 2.962, pi * 0.5):
        for j in range(13):
            for i in range(2 + j % 2):
                v = 0.389 if j % 2 == 1 and i != 1 else 0.773
                u = (i - 0.5) * 0.783 if not j % 2 else (i - 1) * 0.588
                m.bloc(
                    (u, (j + 0.5) * 0.228, 0),
                    (v, 0.222, 1.046),
                    ("8b513d", "995c42", "904939", "9d6149")[(i + 3 * j) % 4],
                    BLOC,
                )
        for v in (0.23, 0.683, 2.114, 2.708):
            m.taille_douce((0, v, 0), (1.602, 0.069, 1.095), FERME, FER)
            for x in (-0.6, 0.6):
                m.disque(x, v, 0.561, 0.024, BRONZE, LAITON, 8, 0.028)
        with m.repere(0, 1.447, 0.533):
            ecu(m, 0.451, champ=ROUX, bord=BRONZE)
    with place(d, m, 11.917, -13.751, H, 2.958, 0.897, 2.118):
        pietement(m, 2.958, 0.899, 0.812, CHENE)
        with m.repere(0, 0.813, 0):
            tabletier(m)
    with m.repere(9.565, H + 0.921, -6.899):
        alenes(m)
        for i in range(4):
            with m.repere(0.746 + 0.226 * i, 0, 0):
                fuseau(m, TEINTES[i])
    with m.repere(7.498, H + 0.027, -6.507):
        caissette(m, 1.348, 0.526, 0.586, teinte=CHENE, croisillon=False)
    for j in range(3):
        with m.repere(10.937 + j * 0.32, H + 0.025, -6.322):
            futaille(m, 0.551, 0.146, bois="603929", cercles=BRONZE, ferme=True, n=10)
    with place(d, m, 10.837, -7.886, H, 0.678, 0.696, 0.602):
        sieges(m, 0.645, 0.618, ton=CHENE, h=0.481)
    carpette(m, 9.532, H + 0.004, -11.527, 5.184, 2.217, "683733", "c08945", centre=False)
    d.lumiere((11.89, H + 1.633, -12.742), "ffd586", 4.327, 2.153, 0.67)
    d.vue("teinture", (11.397, H + 1.67, -11.832), (12.094, H + 1.064, -13.749), 49)
    d.vue("peaux", (11.513, H + 1.67, -4.158), (13.747, H + 1.029, -2.678), 56)
    d.vue("malles", (8.365, H + 1.67, -9.41), (13.321, H + 1.274, -8.417), 66)


def magistral(d):
    m = d.lot("Embleme", "Orfèvrerie")
    for s in (-1, 1):
        with m.repere(s * 2.538, 3.758, -9.484):
            tenture(m, 1.268, 4.943, AZUR, branches=6)
        for z in (-9.417, -9.108):
            m.taille_douce((s * 1.697, 3.161, z), (0.167, 6.366, 0.169), NOYER, BOIS)
            for v in (0.21, 1.316, 3.474, 5.529, 6.221):
                m.bloc((s * 1.697, v, z), (0.194, 0.116, 0.196), BRONZE, LAITON)
        m.poutre((s * 1.71, 5.799, -9.174), (0, 6.696, -9.174), 0.216, CHENE)
        m.poutre((s * 1.83, 6.023, -9.057), (0, 6.908, -9.057), 0.056, OR, LAITON)
        m.bloc((s * 2.177, 6.285, -9.438), (2.496, 0.104, 0.121), BRONZE, LAITON)
        d.bloc((s * 2.731, 1.789, -9.474), (1.528, 3.571, 0.199))
    # Fond d'ardoise à lames verticales, support intermédiaire masqué par l'écu.
    for j in range(19):
        u = (j - 9) * 0.171
        v = 6.67 - abs(u) * 0.553
        m.bloc((u, v * 0.5, -9.329), (0.168, v, 0.117), AZUR if j % 3 == 0 else NUIT, BOIS)
    m.bloc((0, 4.591, -9.236), (1.719, 1.953, 0.234), NOYER, BOIS)
    d.bloc((0, 2.993, -9.269), (3.668, 5.986, 0.651))
    with m.repere(0, 4.683, -9.108):
        enseigne(m, 1.403)
    # Clous de laiton sur le bandeau, sept petites feuilles bleues et la table du marchand.
    pendants(d, 0, -9.145, 3.247, 3.327, couleur="4a6577")
    for k in (-1, 1):
        with m.repere(k * 0.969, 1.847, -9.141):
            pavois(m, 1.169, "7d342e" if k < 0 else AZUR)
        d.lumiere((k * 1.282, 2.333, -8.329), "ffbc71", 3.943, 1.692, 1.134)
    with m.repere(0, 1.933, -9.159):
        ecu(m, 0.517, champ=ETAIN, decor=1, bord=BRONZE)
    with place(d, m, 0, -6.947, 0, 6.046, 1.067, 1.102):
        comptoir(m, 6.036, haut=1.102, teinte=NUIT, ecusson=False)
        with m.repere(0, 0.554, 0.483):
            astre(m, 0.254, OR, n=7)
        with m.repere(-0.11, 1.102, 0.021, pi - 0.096):
            lutrin(m)
        for s in (-1, 1):
            with m.repere(s * 2.117, 1.104, 0.017, 0.114 * s):
                m.bloc((0, 0.027, 0), (0.758, 0.053, 0.641), AZUR, ÉTOFFE)
                m.fut((0, 0.053, 0), (0, 0.414, 0), 0.074, 0.039, CHENE, BOIS, 9)
                with m.repere(0, 0.26, 0):
                    casque(m, 0.211, fer=ETAIN if s > 0 else GRIS, cimier=s < 0)
        with m.repere(1.121, 1.109, 0.118, 0.3):
            marteau(m)
        with m.repere(-1.082, 1.11, 0.1, -0.101):
            pinces(m)
    carpette(m, 0, 0.001, -4.094, 3.869, 4.247, NUIT, "b68d5d")
    d.vue("embleme", (0.124, 1.67, -5.729), (0.011, 4.57, -8.734), 56)
    d.vue("cimier", (-1.335, 1.67, -5.938), (-2.211, 1.502, -6.973), 51)
    d.vue("comptoir", (2.434, 1.67, -5.537), (-0.588, 1.427, -7.066), 54)


def garniture(m, ton, fer):
    m.taille_douce((0, 0.086, 0.0), (1.263, 0.172, 1.121), NOYER, BOIS, coupe=0.1)
    m.taille_douce((0, 0.175, 0), (1.244, 0.067, 1.129), fer, LAITON, coupe=0.081)
    with m.repere(0, 0.201, 0):
        harnois(m, ton, fer)
    m.bloc((0, 0.298, 0.387), (0.551, 0.182, 0.047), NUIT, BOIS)
    for k in range(3):
        m.disque((k - 1) * 0.118, 0.302, 0.42, 0.037, OR, LAITON, 4, 0.028)


def remise(d):
    m = d.lot("Arsenal", "Commerce")
    d.repere("Présentoirs", -7.981, -4.069)
    for i, (x, z, a) in enumerate(
        (
            (-7.203, -1.617, pi),
            (-11.511, -1.829, pi + 0.19),
            (-13.182, -5.963, -pi / 2),
            (-13.179, -9.173, -pi / 2),
        )
    ):
        v = (i + 1) % 3
        installer(d, "Lames" + str(v), (x, 0, z), a, (2.415, 2.073, 0.654), presentoir, v)
    for i in range(2):
        installer(
            d,
            "Cuirasse" + str(i),
            (-7.938 - 2.461 * i, 0, -6.828),
            (-0.139 if i else -0.254),
            (1.277, 1.952, 1.137),
            garniture,
            (NUIT, GRIS)[i],
            (BRONZE, "845332")[i],
        )
    # La joue de la volée reçoit les marques des trois garnitures de la maison.
    for i, ton in enumerate((NUIT, ROUX, GRIS)):
        with m.repere(-8.749 + 1.431 * i, 1.017 + 0.479 * i, ESC + 1.031):
            ecu(m, 0.361, champ=ton, decor=(i + 1) % 4)
    # Deux chevalets à boucliers le long du passage vers la forge.
    for i in range(2):
        installer(d, "Ecuyers" + str(i), (6.986 + 4.213 * i, 0, -1.452), pi, (3.519, 1.696, 0.88), rondache, i)
    # Protections d'usage et écus de deuxième main fixés sur les murs aveugles.
    for i, x in enumerate((-5.234, -3.308, 3.376, 5.107, 6.732, 8.312, 9.96)):
        with m.repere(x, 2.451, -0.427, pi):
            if i % 2 == 0:
                pavois(m, 1.136, (GRIS, AZUR, ROUX, GRIS)[i // 2])
            else:
                ecu(m, 0.448, champ=AZUR if i < 4 else "784739", decor=(i + 1) % 4)
    for i, (x, z) in enumerate(((-8.74, -4.213), (-10.732, -9.175), (9.134, -4.414))):
        suspension(d, x, z, 2.714, 3.704, taille=0.535, niveau=2.651, rayon=6.839, teinte="ffca8c")
        d.lumiere((x, 1.381, -2.131 if i != 1 else -9.985), "b4d7e2", 4.236, 1.411)
    d.vue("ratelier", (-6.557, 1.67, -4.136), (-8.157, 1.581, -1.414), 58)
    d.vue("cuirasse", (-6.842, 1.67, -4.743), (-8.497, 1.157, -6.816), 46)
    d.vue("acier", (-5.333, 1.67, -3.72), (-10.742, 1.404, -7.615), 67)
    d.vue("ecus", (5.932, 1.67, -4.604), (9.114, 1.184, -1.025), 57)


def forge(d):
    m = d.lot("Forge", "Atelier")
    d.repere("Forge", 9.049, -7.534)
    # Le foyer est centré sur une travée fermée, la hotte est prise dans le plancher.
    with m.repere(B - 0.216, 0, -7.296, pi / 2):
        foyer_forge(m, H - 0.266)
    d.bloc((B - 0.99, 1.793, -7.296), (1.848, 3.583, 3.752))
    with place(d, m, 10.884, -7.464, 0, 1.156, 0.793, 1.084, 0.247):
        tas(m)
        with m.repere(0.028, 1.025, 0.051, 0.041):
            marteau(m)
    with place(d, m, 13.191, -10.297, 0, 1.784, 0.819, 1.92, -pi * 0.5):
        soufflet(m)
    with place(d, m, 12.549, -4.456, 0, 1.243, 1.067, 1.36, -0.59):
        meule(m)
    d.serie("Baquet", (11.374, 0, -10.643), 0, futaille, h=0.683, r=0.527, ferme=False)
    d.pilier(11.374, -10.643, 0.528, 0.684)
    m.couronne(11.374, 0.578, -10.643, 0.438, 0.013, "557477", ÉMAIL, 26)
    d.lumiere((12.056, 1.267, -7.305), "ff7134", 6.11, 4.632, 2.172)
    d.lumiere((13.049, 2.135, -7.145), "ffbe53", 3.143, 1.431, 2.741)
    d.lumiere((13.042, 1.627, -3.458), "ccf2fc", 4.134, 2.622)
    # Les étaux et tiges restent du côté de l'établi, loin de l'allée de service.
    with place(d, m, 7.351, -9.318, 0, 1.524, 4.571, 0.876):
        pietement(m, 1.477, 4.576, 0.873, CHENE)
        with m.repere(0.0, 0.875, 0.0, -pi / 2):
            for i in range(5):
                x = (i - 2) * 0.634
                m.taille_douce(
                    (x, 0.058, -0.388), (0.417, 0.104, 0.287), FERME if i % 2 else GRIS, FER, coupe=0.045
                )
                if i % 3 == 0:
                    m.taille_douce((x, 0.154, -0.378), (0.396, 0.097, 0.241), ETAIN, FER, coupe=0.047)
            with m.repere(0.977, 0, 0.184, -0.386):
                pinces(m)
            with m.repere(-0.336, 0, 0.043, 0.147):
                marteau(m)
            with m.repere(-1.682, 0, 0.233, -0.141):
                meule_posee(m)
            with m.repere(1.639, 0.0, 0.317, 0.173):
                coffre(m, 0.659, 0.384, 0.428)
    for x in (4.997, 6.943, 9.871, 12.863):
        i = int(x) % 2
        if x < 12:
            installer(
                d,
                "Boite" + str(i),
                (x, 0, -13.528),
                0.045 * (i - 1),
                (1.27, 0.693, 0.863),
                caissette,
                1.267,
                0.684,
                0.817,
                teinte=CHENE if i else NOYER,
            )
        else:
            installer(d, "Barrique", (x, 0, -13.438), 0.0, (0.843, 1.013, 0.823), futaille)
        if x < 8:
            with m.repere(x, 0.687, -13.496, 0.153):
                coffre(m, 1.116, 0.549, 0.635)
    for x in (3.452, 9.216):
        suspension(d, x, -12.24, 2.81, 3.681, taille=0.512, niveau=2.042, rayon=4.75)
    d.vue("foyer", (8.954, 1.67, -8.51), (13.271, 1.385, -7.103), 63)
    d.vue("braise", (11.914, 1.67, -6.026), (13.721, 1.426, -7.214), 51)
    d.vue("enclume", (9.697, 1.67, -6.682), (10.669, 0.943, -7.446), 48)
    d.vue("meule", (10.149, 1.67, -4.472), (12.614, 0.911, -4.957), 47)
    d.vue("fer", (9.41, 1.67, -8.545), (7.412, 0.947, -9.764), 46)


def meule_posee(m):
    for k in range(3):
        m.bloc((0, 0.033 + k * 0.062, 0), (0.38, 0.057, 0.171), ("68544a", "897e6b", "b3a78e")[k], GRÈS)
    m.poutre((-0.209, 0.105, 0), (0.21, 0.105, 0.0), 0.04, NOYER)


def reserve(d):
    m = d.lot("Reserves", "Commerce")
    d.repere("Galerie des écus", -6.021, -7.588, H)
    d.repere("Atelier du cuir", 7.077, -8.767, H)
    for i in range(4):
        x = -9.231
        z = -1.173 - i * 2.813
        if i < 3:
            installer(d, "Ecuyers" + str(i % 2), (x, H, z), pi, (3.544, 1.873, 0.896), rondache, i % 2)
        else:
            installer(d, "Lames0", (x, H, z), 0, (2.415, 2.073, 0.654), presentoir, 0)
        if i in (0, 2):
            installer(
                d,
                "Cuirasse" + str(i // 2),
                (-13.766, H, z - 0.67),
                -pi / 2,
                (1.277, 1.952, 1.137),
                garniture,
                (NUIT, GRIS)[i // 2],
                (BRONZE, "845332")[i // 2],
            )
    installer(
        d,
        "Boite0",
        (-13.474, H, -4.574),
        0.0,
        (1.27, 0.693, 0.863),
        caissette,
        1.267,
        0.684,
        0.817,
        teinte=NOYER,
    )
    for x, z in ((-9.432, -4.615), (-6.763, -9.364), (0, -11.829), (7.971, -11.826), (9.515, -4.192)):
        suspension(d, x, z, H + 2.261, H + 2.958, taille=0.431, teinte="ffcb8c", rayon=6.731, niveau=2.223)
    installer(
        d,
        "Registres",
        (5.194, H, -13.962),
        0.0,
        (2.079, 2.278, 0.657),
        etagere,
        1.894,
        2.248,
        rayons=4,
        stock="mixte",
    )
    with place(d, m, 9.031, -13.758, H, 2.421, 0.893, 0.857):
        pietement(m, 2.426, 0.889, 0.857, NOYER)
        with m.repere(0, 0.858, 0):
            lutrin(m)
            cierge(m, 0.793, 0.0, -0.013, 0.448)
            tasse(m, -0.746, 0.038, -0.379, True)
    installer(d, "Bureau", (9.112, H, -12.864), 0.062, (0.464, 1.079, 0.464), chaise, True)
    for j in range(2):
        with place(d, m, 13.541, -11.046 + j * 1.846, H, 1.377, 0.66, 1.216, pi / 2):
            coffre(m, 1.37, 0.64, 0.65)
            with m.repere(0.045, 0.641, 0, 0.047):
                coffre(m, 1.138, 0.513, 0.631, teinte=CHENE)
    cuir(d)
    d.vue("haut", (-5.146, H + 1.67, -8.51), (-0.38, 1.522, -3.972), 73)
    d.vue("reserve", (-11.906, H + 1.67, -9.689), (-9.942, H + 1.174, -4.015), 66)
    d.vue("registres", (2.841, H + 1.67, -11.774), (8.56, H + 1.27, -13.816), 69)
    d.vue("ecusson", (-5.291, H + 1.67, -5.253), (0.366, 4.319, -8.417), 57)


def cuir(d):
    m = d.lot("Sellerie", "Atelier")
    installer(d, "Cuirasse0", (5.423, H, -1.512), pi - 0.201, (1.277, 1.952, 1.137), garniture, NUIT, BRONZE)
    installer(d, "Cuirasse1", (8.779, H, -1.491), pi + 0.227, (1.277, 1.952, 1.137), garniture, GRIS, "845332")
    with place(d, m, 9.486, -6.345, H, 4.731, 1.731, 0.916):
        pietement(m, 4.731, 1.731, 0.914, CHENE)
        with m.repere(y=0.915):
            for k, t in enumerate(("9c5935", "663128", "bb864b", "514033")):
                u = -1.826 + k * 0.246
                m.fut((u, 0.12, -0.697), (u, 0.113, 0.491), 0.104, 0.126, t, ÉTOFFE, 14)
                for z in (-0.487, 0.296):
                    m.fut((u, 0.118, z), (u, 0.118, z + 0.056), 0.127, 0.128, NOYER, BOIS, 14)
                m.fut((u, 0.114, 0.492), (u, 0.114, 0.495), 0.064, 0.064, NOYER, BOIS, 13)
            for k in range(4):
                z = (k - 1.6) * 0.261
                m.taille_douce((0.649, 0.031, z), (1.803, 0.027, 0.169), "905531" if k % 2 else "6c3e2d", ÉTOFFE)
                for j in range(6):
                    m.couronne(-0.152 + j * 0.154, 0.05, z, 0.015, 0.008, FERME, FER, 7)
                for s in (-1, 1):
                    m.bloc((1.472, 0.057, z + s * 0.082), (0.211, 0.018, 0.024), BRONZE, LAITON)
                    m.bloc((1.475 + s * 0.09, 0.057, z), (0.021, 0.017, 0.194), BRONZE, LAITON)
            with m.repere(1.977, 0.0, 0.0, pi / 2):
                marteau(m)
            with m.repere(-0.469, 0, 0.437, 1.165):
                pinces(m)
    with place(d, m, 13.792, -2.753, H, 3.037, 0.899, 1.934, pi / 2):
        claie(m)
    teinturerie(d, m)
    pot(d, 5.263, -5.307, y=H, choix=2)
    d.lumiere((12.182, H + 1.744, -3.64), "a9d8f6", 5.041, 2.111)
    d.vue("cuir", (6.157, H + 1.67, -4.069), (10.561, H + 1.167, -5.345), 58)
    d.vue("ceintures", (9.668, H + 1.67, -4.733), (9.843, H + 0.86, -6.477), 49)


def construire(cle):
    d = ADRESSE.ouvrir(porche=21.0)
    structure(d)
    d.plan["eclats"]["foyer"] = [13.459, 1.005, -7.296]
    magistral(d)
    remise(d)
    forge(d)
    reserve(d)
    return d
