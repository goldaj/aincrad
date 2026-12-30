"""Auberge de la Cité du Départ. Les niveaux du bâtiment sont tous sur le 001.

Le croissant, les couleurs des auvents et le bois de la galerie proviennent de sa
façade. Les chambres, la suspension et l'organisation du service sont interprétées.
"""

from math import cos, sin, pi
from maillage import BOIS, GRÈS, LAITON, VITRE
from quartiers_logis import Adresse, contour, vue_rue
from charpente_logis import (
    escalier,
    sol,
    poutres,
    mur,
    huis,
    suspension,
    PIERRE,
    CIDRE,
)
from orfevrerie_logis import couronne, croissant, carreaux, applique, astre
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, carpette
from profils import tour, cercle
from hotellerie import accueil, salon, repas
from chambres_auberge import chambres, galeries
from plantes_logis import pot

ADRESSE = Adresse(
    1007,
    "Auberge",
    2695,
    3288,
    "Auberge de la Cité du Départ",
    "Auberge",
    "Balcon au croissant",
    "auberge",
    3.134,
)
B, F, R = ADRESSE.emprise
H = ADRESSE.front.rez
T = H + 3.11
HAUT = T + 3.11
O = 6.864
JOUR = -5.417
NORD = -15.253
AXE = (NORD + JOUR) * 0.5
MUR = 10.461
TRAVERSE = -6.791
AILE = -14.714
ESC = -17.658
PASSAGE = 2.137
GRENAT = "863542"
PERSAN = "266566"
IVRAIE = "ead5a9"
ROUX = "b77b4f"
CHINE = "39242b"
CUIR = "764331"


def pilastre(m, h, *, fort=False):
    """Petit appareil en pierre rosée, fût sombre et consoles en éventail."""
    r = 0.31 if fort else 0.148
    if fort:
        m.taille_douce((0, 0.149, 0), (0.807, 0.298, 0.807), "92644c", GRÈS, coupe=0.084)
        tour(
            m,
            (0, 0.271, 0),
            [(0, 0.437), (0.08, 0.437), (0.13, 0.402), (0.214, 0.419), (0.258, 0.398), (0.376, 0.346)],
            PIERRE,
            GRÈS,
            16,
            boucher=True,
        )
    bas = 0.621 if fort else 0.071
    haut = h - 0.531
    m.taille_douce((0, (haut + bas) * 0.5, 0), (2 * r, haut - bas, 2 * r), CHINE, BOIS, coupe=r * 0.354)
    for k in range(4):
        with m.repere(a=k * pi * 0.5):
            for x in (-0.43 * r, 0.43 * r):
                m.bloc((x, (haut + bas) * 0.5, r - 0.001), (0.024, haut - bas, 0.044), CUIR, BOIS)
            m.poutre((0, h - 1.304, r * 0.63), (0, h - 0.375, r + 0.681), 0.164 if fort else 0.117, NOYER, BOIS)
            pts = [
                (0.0, h - 1.341 + 0.886 * sin(0.5 * pi * j / 11), r + 0.794 * (1.0 - cos(0.5 * pi * j / 11)))
                for j in range(12)
            ]
            m.courbe(pts, 0.043 if fort else 0.029, BRONZE, LAITON, 7, lisser=True)
            m.disque(0, haut - 0.657, r + 0.02, 0.057 if fort else 0.037, OR, LAITON, 10, 0.041)
    for y, t, b, c, mat in [
        (bas, 0.154, 1.134, NOYER, BOIS),
        (bas + 0.132, 0.079, 1.109, BRONZE, LAITON),
        (haut - 0.19, 0.071, 1.148, BRONZE, LAITON),
        (haut, 0.273, 1.249, CHENE, BOIS),
        (h - 0.336, 0.136, 1.367, BRONZE, LAITON),
        (h - 0.187, 0.209, 1.452, NOYER, BOIS),
    ]:
        m.taille_douce((0, y, 0), (r * 2 * b, t, r * 2 * b), c, mat, coupe=r * 0.336)


def parapet(m, w):
    for h, ep, c in [
        (-0.299, 0.32, NOYER),
        (-0.113, 0.069, BRONZE),
        (0.046, 0.124, CHINE),
        (0.188, 0.061, CIDRE),
        (0.916, 0.093, CHENE),
        (1.003, 0.041, BRONZE),
        (1.076, 0.107, NOYER),
    ]:
        m.taille_douce(
            (0, h, 0),
            (w + 0.096, ep, 0.207 if h < 0.11 else 0.15),
            c,
            LAITON if c == BRONZE else BOIS,
            k=0,
            coupe=0.017,
        )
    n = round(w / 0.973)
    pas = w / n
    for i in range(n):
        x = (i + 0.5) * pas - 0.5 * w
        for s in (-1, 1):
            u = x + s * pas * 0.417
            m.taille_douce((u, 0.556, 0), (0.071, 0.869, 0.083), NOYER, BOIS, coupe=0.014)
            for y in (0.273, 0.817):
                m.bloc((u, y, 0), (0.089, 0.043, 0.097), BRONZE, LAITON)
        if i == n // 2:
            with m.repere(x, 0.551, 0):
                cercle(m, (0, 0, 0), 0.286, 0.033, CHENE, BOIS, 24)
                croissant(m, 0.24, n=18, ep=0.038)
                with m.repere(0.09, 0.027, 0):
                    astre(m, 0.09, e=0.043)
        else:
            for s in (-1, 1):
                pts = [
                    (x + s * u, y, 0.0)
                    for u, y in [
                        (0.211, 0.423),
                        (0.219, 0.304),
                        (0.102, 0.282),
                        (0.055, 0.399),
                        (0.196, 0.551),
                        (0.274, 0.688),
                        (0.194, 0.818),
                        (0.051, 0.794),
                        (0.081, 0.672),
                    ]
                ]
                m.courbe(pts, 0.026, CHINE, BOIS, 6, lisser=True)
            m.disque(x, 0.532, 0, 0.066, BRONZE, LAITON, 9, 0.087)


def lisses(d, y):
    # L'angle du parapet place le croissant vers le vide du grand hall.
    for s in (-1, 1):
        for u, w in [(-O * 0.75, O * 0.5), (0.0, O), (O * 0.75, O * 0.5)]:
            z = JOUR if s > 0 else NORD
            d.serie("BalconDouble" if w == O else "Balcon", (u, y, z), pi if s > 0 else 0.0, parapet, w)
            d.bloc((u, y + 0.529, z), (w, 1.083, 0.174), plan=False)
        for v in (NORD, AXE):
            longueur = (JOUR - NORD) * 0.5
            z = v + longueur * 0.5
            d.serie("Galerie", (s * O, y, z), pi * 0.5 * s, parapet, longueur)
            d.bloc((s * O, y + 0.538, z), (0.197, 1.098, longueur), plan=False)
        for z in (JOUR, NORD):
            for t in (O, 0.5 * O):
                d.serie("PilastreEtage", (s * t, y, z), 0.0, pilastre, 3.11)
                d.bloc((s * t, y + 1.543, z), (0.314, 3.086, 0.329))
        d.serie("PilastreEtage", (s * O, y, AXE), 0.0, pilastre, 3.11)
        d.bloc((s * O, y + 1.543, AXE), (0.321, 3.086, 0.321))
    for z in (JOUR, NORD):
        for x in (-O, -O * 0.5, O * 0.5, O):
            if y == H:
                d.serie("PilastreBas", (x, 0.0, z), 0.0, pilastre, H, fort=True)
                d.bloc((x, H * 0.5, z), (0.768, H, 0.768))
    if y == H:
        for x in (-O, O):
            d.serie("PilastreBas", (x, 0.0, AXE), 0.0, pilastre, H, fort=True)
            d.bloc((x, H * 0.5, AXE), (0.77, H, 0.77))


def etage(d, y, bas, x0, x1):
    w = PASSAGE
    debut, fin = min(x0, x1), max(x0, x1)
    nl = ESC - 0.5 * w
    sl = ESC + 0.5 * w
    for x1a, x2a, z1, z2 in [
        (-B, B, F, nl),
        (-B, debut, nl, sl),
        (fin, B, nl, sl),
        (-B, B, sl, NORD),
        (-B, -O, NORD, JOUR),
        (O, B, NORD, JOUR),
        (-B, B, JOUR, R),
    ]:
        sol(d, x1a, x2a, z1, z2, y=y, module=(3.138, 0.29), teintes=("97613f", "8e5536", "91583a", "915132"))
        poutres(d, x1a, x2a, z1, z2, y - 0.274, fermer=False, portee=1.618, aisseliers=False)
    escalier(d, x0, x1, ESC, w, y, bas=bas, retour=0, couleur="925c3c")
    lisses(d, y)
    # Repérer la montée avec des appliques placées au-dessus de la ligne des épaules.
    for s in (-1, 1):
        x = x0 + (x1 - x0) * (0.257 if s == -1 else 0.813)
        v = bas + (y - bas) * (0.257 if s == -1 else 0.813)
        z = F + 0.14
        d.serie("AppliqueHall", (x, v + 2.189, z), 0.0, applique)
        d.lumiere((x, v + 2.002, z + 0.819), "ffc483", 5.48, 1.911, 1.089)


def plafond(d):
    m = d.lot("SousFaces", "Charpente")
    # Les trois lucarnes restent dans les combles. La verrière haute est une interprétation.
    c = HAUT - 0.153
    for x1, x2, z1, z2 in [(-B, B, F, NORD), (-B, B, JOUR, R), (-B, -O, NORD, JOUR), (O, B, NORD, JOUR)]:
        poutres(d, x1, x2, z1, z2, c, portee=1.641, aisseliers=False)
    for x in (-O, O):
        m.bloc((x, c, AXE), (0.46, 0.382, JOUR - NORD + 0.321), CHINE, BOIS)
    for z in (JOUR, NORD):
        m.bloc((0, c, z), (O * 2 + 0.187, 0.382, 0.461), CHINE, BOIS)
    # Caissons convergents, veines de bois chaud et frise ouvragée.
    haut = 12.916
    for i in range(4):
        a = i * pi * 0.5
        w = O if i % 2 == 0 else 0.5 * (JOUR - NORD)
        t = (JOUR - NORD) * 0.5 if i % 2 == 0 else O
        with m.repere(0, 0, AXE, a):
            n = 12 if i % 2 == 0 else 9
            for j in range(n):
                u0 = -w + 2 * w * j / n
                u1 = -w + 2 * w * (j + 1) / n
                m.face(
                    [
                        (u0 - 0.026, c - 0.03, t + 0.011),
                        (u1 + 0.026, c - 0.03, t + 0.011),
                        (u1 * 0.44 + 0.021, haut + 0.035, t * 0.44),
                        (u0 * 0.44 - 0.021, haut + 0.035, t * 0.44),
                    ],
                    m.r.choice(("955637", "885232", "945938", "7f4e3b")),
                    BOIS,
                )
                m.poutre((u0, c - 0.054, t), (u0 * 0.44, haut, t * 0.44), 0.089, NOYER)
                if j % 2 == 0:
                    with m.repere((u0 + u1) * 0.5, c - 0.166, t - 0.26, pi):
                        astre(m, 0.135, n=6, e=0.042)
            for k in (0.21, 0.72, 1.0):
                r = 1.0 - k * 0.56
                y = c + k * (haut - c)
                m.bloc((0, y - 0.139, t * r), (w * 2 * r + 0.193, 0.211, 0.194), NOYER, BOIS)
                m.bloc((0, y - 0.217, t * r - 0.093), (w * 2 * r + 0.154, 0.027, 0.039), BRONZE, LAITON)
    m.bloc((0, haut + 0.039, AXE), (O * 0.89, 0.158, (JOUR - NORD) * 0.453), "477577", VITRE)
    for j in range(-4, 5):
        m.bloc((j * 0.699, haut - 0.134, AXE), (0.086, 0.219, 4.428), NOYER, BOIS)
    for j in range(-3, 4):
        m.bloc((0, haut - 0.152, AXE + j * 0.689), (6.16, 0.172, 0.087), NOYER, BOIS)
    d.bloc((0, haut + 0.11, AXE), (2 * O, 0.14, JOUR - NORD), plan=False)
    couronne(d, 0, 6.463, AXE, haut - 0.092)
    d.lumiere((0, 11.072, AXE), "c8eaf3", 8.682, 2.351)


def structure(d):
    def ouverture(b, j, i, n, typ):
        if j == 1 and not b and i == 2:
            return None  # about de la cloison du fourneau
        if j == 0 and b == 1 and i == n // 2:
            return "libre"
        if j == 0 and not b and i in (0, n - 1):
            return "jour"
        if j == 2 and i % 3 == 0 and b:
            return "jour"
        return typ

    contour(d, ADRESSE, tons=("eace9e", "f0dbbb", "ebd6ac"), hublot=ouverture)
    vue_rue(d, ADRESSE, porche="auberge")
    # Le tapis mène au soleil du hall. Les travées latérales gardent un sol distinct.
    for x0, x1 in ((-B, -O), (O, B)):
        sol(d, x0, x1, F, R, teintes=("9a6038", "a16540", "965333"), module=(3.387, 0.281))
    sol(
        d,
        -O,
        O,
        F,
        R,
        teintes=("ba936d", "c09873", "d2b58b", "c7a57f", "b79571"),
        mat=GRÈS,
        module=(0.742, 0.682),
        joindre=0.009,
    )
    etage(d, H, 0.0, -19.928, -10.842)
    etage(d, T, H, 18.963, 10.736)
    plafond(d)
    m = d.lot("Marqueterie", "Décors")
    with m.repere(0, 0.001, AXE):
        carreaux(m, 3.206, "2d6962")
    carpette(m, 0, 0.001, -3.439, 2.718, 5.336, GRENAT, OR, centre=False)
    for y in (H, T):
        for s in (-1, 1):
            carpette(m, s * 8.583, y + 0.002, AXE, 1.375, 9.163, GRENAT if y == H else PERSAN, OR)
        carpette(m, 0, y + 0.004, -2.962, 12.137, 2.007, PERSAN if y == H else GRENAT, OR)
    d.repere("Hall du croissant", 0, AXE)
    d.repere("Escalier ouest", -21.261, ESC)
    d.repere("Première galerie", 0.0, -3.075, H)
    d.repere("Escalier est", 20.709, ESC, H)
    d.repere("Galerie haute", -0.03, -2.991, T)


def cloisons(d):
    # Huit pièces autour de deux coursives fermées. Chaque seuil donne sur la galerie ajourée.
    for i, y in enumerate((H, T)):
        for s in (-1, 1):
            t = (AILE + R) * 0.5
            w = B - MUR
            z1, z2 = -3.537, -10.54
            teinte = IVRAIE if s < 0 else "e5c592"
            mur(
                d,
                s * MUR,
                t,
                R - AILE,
                2.832 if i == 0 else 3.037,
                y=y,
                a=s * pi * 0.5,
                baies=[huis((z - t) * s, 1.684, 2.274, couleur=NOYER) for z in (z1, z2)],
                cloison=True,
                ton=teinte,
                lambris=0.746,
            )
            for z in (TRAVERSE, AILE):
                mur(
                    d,
                    s * (MUR + B) * 0.5,
                    z,
                    w,
                    2.849 if i == 0 else 3.045,
                    y=y,
                    cloison=True,
                    ton=teinte,
                    lambris=0.741,
                )
            for j, z in enumerate((z1, z2)):
                with d.lot("Plaques").repere((MUR - 0.166) * s, y + 2.538, z, s * pi * 0.5):
                    m = d.lots["Plaques"]
                    m.bloc((0, 0, 0.026), (0.787, 0.214, 0.081), GRENAT if s < 0 else PERSAN, BOIS)
                    for k in range(i * 2 + j + 1):
                        m.disque((k - (i * 2 + j) * 0.5) * 0.136, 0.0, 0.079, 0.047, OR, LAITON, 4, 0.034)
                    for u in (-0.616, 0.616):
                        m.disque(u, 0, 0.033, 0.081, BRONZE, LAITON, 10, 0.072)
            for z in (-1.327, -8.284, -12.688):
                d.serie("AppliqueHall", (s * (MUR - 0.176), y + 1.961, z), s * pi * 0.5, applique)
            for z in (-2.681, -10.366):
                d.lumiere((s * 9.462, y + 1.888, z), "ffcf90", 5.342, 1.493, 0.796)
        for z in (-2.411, -18.132):
            suspension(d, 0.0, z, y + 2.311, y + 2.927, taille=0.511, teinte="ffca91", niveau=1.927, rayon=5.523)
        for x in (-5.77, 5.77):
            d.lumiere((x, y + 1.549, -1.318), "f7e1bc", 5.189, 1.681)
            d.lumiere((x, y + 1.328, -19.142), "c5dbea", 4.528, 1.611)


def plantations(d):
    # Le seuil et le centre du tapis restent libres en regardant le lustre.
    for i, (x, z) in enumerate(
        (
            (-5.546, -15.951),
            (5.546, -15.951),
            (-5.788, -1.067),
            (5.788, -1.067),
            (-20.341, -1.124),
            (-21.943, -13.959),
            (19.869, -1.146),
            (21.64, -12.237),
            (9.027, -2.833),
            (-10.136, -7.887),
        )
    ):
        pot(d, x, z, choix=(0, 0, 3, 3, 1, 2, 0, 3, 2, 0)[i], angle=i * 1.287)
    for i, (x, z) in enumerate(((-9.383, -19.385), (9.312, -19.164), (-7.268, -1.067), (7.268, -1.067))):
        for j, y in enumerate((H, T)):
            pot(d, x, z, y=y, choix=(1, 3, 0, 2)[(i + j) % 4], angle=j + 1.366 * i)
    for i, (x, z, choix) in enumerate(
        (
            (-21.735, -1.475, 1),
            (-21.954, -13.218, 3),
            (12.255, -1.185, 3),
            (20.846, -7.983, 0),
            (-11.626, -1.067, 2),
            (-21.67, -13.497, 0),
            (12.644, -1.168, 1),
            (12.513, -7.759, 3),
        )
    ):
        pot(d, x, z, y=T if i >= 4 else H, choix=choix, angle=0.761 * i)
    d.vue("agrumes", (-4.979, 1.67, -13.514), (-5.638, 1.23, -15.853), 53)
    d.vue("rueHaute", (-0.018, T + 1.67, -0.811), (0.199, 3.994, 11.263), 59)


def cadres(d):
    d.vue("atrium", (0, 1.67, -2.75), (0.0, 4.982, -11.728), 75)
    d.vue("lune", (-3.693, 1.67, -7.814), (0.146, 6.11, -10.241), 63)
    d.vue("seuil", (-2.586, 1.67, -11.396), (-0.832, 2.017, -0.644), 66)
    d.vue("marqueterie", (-2.42, 1.67, -14.029), (-0.142, 0.163, -9.438), 67)
    d.vue("degres", (-21.571, 1.67, -17.563), (-11.512, 4.903, -17.583), 59)
    d.vue("coursive", (-8.641, H + 1.67, -13.741), (-8.268, H + 1.447, -2.818), 63)
    d.vue("couronne", (1.126, H + 1.67, -4.821), (0.111, 6.275, -10.533), 62)
    d.vue("comptoir", (1.691, H + 1.67, -4.564), (0.413, 1.616, -17.263), 59)
    d.vue("verriere", (6.173, T + 1.67, -3.832), (0.857, 11.896, -10.187), 72)
    d.vue("balcon", (-0.374, H + 1.67, -1.071), (0.118, 4.543, 11.11), 66)
    d.vue("galerie", (-7.811, T + 1.67, -15.473), (0.063, 6.029, -8.36), 73)


def construire(cle):
    d = ADRESSE.ouvrir(porche=29.1)
    d.plan["mobilier"] = cle + "_series"
    structure(d)
    cloisons(d)
    accueil(d)
    salon(d)
    repas(d)
    chambres(d, H, T)
    galeries(d, H, T)
    plantations(d)
    cadres(d)
    return d
