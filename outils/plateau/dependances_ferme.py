"""Grange de Tolbana et sellerie, à l'intérieur des enveloppes déjà implantées dans la vallée."""

from math import pi, cos, sin
from maillage import BOIS, GRÈS, FER, LAITON, CHAUME, BLOC, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, FER_NOIR, BOIS_NOIR, rang, coffre, pietement, etagere
from charpente_logis import (
    Baie,
    place,
    mur,
    sol,
    huis,
    escalier,
    suspension,
    garde,
    CHARPENTE,
    CIDRE,
    PIERRE,
    SCHISTE,
)
from comble_logis import comble
from sellerie_logis import palan, outillage, harnachement, selle, litiere
from objets_logis import foin, futaille, panier, sac, caissette, linge
from profils import cercle
from bati_charroi import roue

FENIL = 2.963
PAS = 4.161


def bottes(d, x, y, z, n=1, angle=0.0):
    for i in range(n):
        d.serie(
            "Foin" + str(i % 2),
            (x - 0.039 * i, y + 0.674 * i, z + 0.015 * i),
            angle + 0.034 * sin(19 * x + i),
            foin,
            1.813,
            0.968,
            0.692,
            graines=208,
        )
    d.bloc((x, y + n * 0.336, z), ((0.996 if angle else 1.828), n * 0.684, (1.839 if angle else 1.032)))


def traversee(d, x0, x1, z0, z1, h, *, grange):
    m = d.lot("Porteurs", "Charpente")
    t = (z0 + z1) / 2.0
    for s in (-1, 1):
        x = x0 if s < 0 else x1
        z = z0 if s < 0 else z1
        baies = [Baie(k, 1.061, 1.94, 1.331, "vue", "Pignon") for k in (-1.927, 1.948)]
        mur(
            d, x, t, z1 - z0, h, a=pi * 0.5 * s, baies=baies, lambris=1.108, ton="be9865" if grange else "d6bc8b"
        )
        # Paire de jambe de force et chevrons à livre ouvert.
        with m.repere(x - s * 0.184, 0, t, s * pi * 0.5):
            for u in (-1, 1):
                m.poutre((u * 0.079, 1.061, 0.014), (u * 1.231, h - 0.062, 0.01), 0.132, CHENE)
                m.poutre((u * 2.761, h - 0.101, 0.021), (u * 3.436, 2.788, 0.012), 0.148, NOYER)
                m.taille_douce((u * 2.718, h * 0.497, 0.0), (0.156, h, 0.186), NOYER, BOIS)
            m.taille_douce((0, h * 0.5, 0.014), (0.213, h, 0.221), CHARPENTE, BOIS)
            for y in (0.511, 1.422, h - 0.445):
                m.bloc((0.0, y, 0.033), (0.212, 0.117, 0.235), FER_NOIR, FER)
                m.disque(0, y, 0.172, 0.037, BRONZE, LAITON, 9, 0.033)
        for t1 in (-1, 1):
            u = x0 + 0.217 if t1 == -1 else x1 - 0.219
            m.taille_douce((u, h * 0.5, z - s * 0.185), (0.241, h, 0.241), CHARPENTE, BOIS)
            m.bloc((u, 0.208, z - s * 0.187), (0.349, 0.42, 0.367), PIERRE, GRÈS)
    for s in (-1, 1):
        d.lumiere(
            ((x1 - 0.637 if s > 0 else x0 + 0.637), 1.946, t), "fce0a7" if s < 0 else "bee5e3", 4.175, 1.577
        )


def grenier(d):
    m = d.lot("Fenil", "Charpente")
    z = -6.654
    w = 1.643
    x0 = -4.581
    x1 = 0.993
    sol(d, x1, 7.154, -7.937, -0.396, y=FENIL)
    escalier(d, x0, x1, z, w, FENIL, n=17, ouvert=False, retour=None)
    m.bloc((x1 + 0.128, FENIL - 0.304, -3.067), (0.251, 0.342, 5.365), NOYER, BOIS)
    for i in range(7):
        t = -0.603 - i * 1.175
        m.bloc((4.011, FENIL - 0.246, t), (6.172, 0.167, 0.153), CHENE, BOIS)
    for x in (1.123, 6.894):
        for v in (-0.697, -5.644):
            m.taille_douce((x, 1.353, v), (0.227, 2.732, 0.211), NOYER, BOIS)
            m.bloc((x, 0.204, v), (0.344, 0.413, 0.321), PIERRE, GRÈS)
            m.bloc((x, 2.441, v), (0.31, 0.248, 0.291), CIDRE, BOIS)
            for s in (-1, 1):
                if x + s * 0.827 < 7.0:
                    m.poutre((x, 1.937, v), (x + 0.828 * s, 2.642, v), 0.142, NOYER)
            d.bloc((x, 1.321, v), (0.287, 2.645, 0.311))
    with m.repere(1.05, FENIL, -3.061, pi * 0.5):
        garde(m, 5.337, ornes=False)
    d.bloc((1.05, FENIL + 0.53, -3.061), (0.156, 1.092, 5.338), plan=False)
    # Quatre piles de taille inégale laissent un couloir jusqu'à la balustrade.
    for i, (u, v, n) in enumerate(
        [(5.778, -1.272, 2), (3.808, -1.223, 2), (6.329, -3.347, 2), (6.328, -5.556, 1), (4.169, -7.223, 1)]
    ):
        bottes(d, u, FENIL, v, n, pi * 0.5 if i in (2, 3) else 0.0)
    with place(d, m, 2.291, -1.264, FENIL, 0.813, 0.754, 0.974):
        sac(m, 0.914, 0.348, ouvert=True)
    with place(d, m, 2.82, -7.224, FENIL, 0.719, 0.773, 0.836):
        panier(m, 0.456, 0.33, charge="linge")
    suspension(d, 3.519, -3.663, 5.646, 7.166, taille=0.461, niveau=1.927, rayon=5.413)
    d.repere("Fenil", 3.677, -3.925, FENIL)
    d.repere("Montée", -5.643, z)


def grange(d):
    w = 7.154
    h = 5.066
    z0, z1 = -7.971, -0.366
    sol(d, -w, w, z0, z1, teintes=SCHISTE, module=(0.677, 0.446), mat=GRÈS, joindre=0.011)
    traversee(d, -w, w, z0, z1, h, grange=True)
    mur(
        d,
        0,
        z0,
        w * 2,
        h,
        baies=[Baie(i, 1.114, 4.169, 1.096, "vue", "Revers") for i in (-5.147, -2.613, 0.052, 2.687, 5.219)],
        ton="cfa97f",
        lambris=1.327,
    )
    mur(
        d,
        0,
        z1,
        w * 2,
        h,
        a=pi,
        baies=[
            huis(w=3.827, h=3.249, ferme=True, couleur="884023"),
            *[Baie(i, 1.223, 1.973, 1.424, "vue", "Cour") for i in (-4.976, 4.976)],
        ],
        ton="ca9c64",
        lambris=1.169,
    )
    comble(d, -w, w, z0, z1, h, 2.503, (-6.081, -3.974, -1.876, 1.093, 3.832, 6.113), rehausse=0.589)
    grenier(d)
    m = d.lot("Levage", "Grange")
    for s in (-1, 1):
        # Contreventement des deux battants devant la cour.
        m.poutre((s * 1.771, 0.317, -0.658), (s * 0.121, 3.033, -0.658), 0.147, CHENE)
        for u in (0.209, 1.633):
            m.disque(s * u, 1.364, -0.719, 0.041, BRONZE, LAITON, 7, 0.053)
        m.bloc((s * 1.939, 1.724, -0.598), (0.216, 3.45, 0.249), CHARPENTE, BOIS)
    m.bloc((-0.374, 4.971, -3.286), (3.298, 0.282, 0.242), NOYER, BOIS)
    for u in (-1.876, 1.093):
        m.bloc((u, 5.251, -3.279), (0.194, 0.598, 0.211), NOYER, BOIS)
        for t in (5.013, 5.428):
            m.bloc((u, t, -3.279), (0.243, 0.087, 0.271), FER_NOIR, FER)
    with m.repere(-0.858, 0.0, -3.318):
        palan(m, 4.36, descente=1.691)
    # Le bout de corde retourne sur le garde-corps du fenil.
    m.bloc((1.073, FENIL + 0.41, -3.317), (0.177, 0.728, 0.223), CHENE, BOIS)
    d.repere("Treuil", -0.891, -3.709)
    d.repere("Récolte", -4.416, -3.638)
    d.repere("Remisage", 4.317, -3.563)
    for x, z, n, a in [
        (-5.71, -1.117, 2, 0),
        (-3.595, -1.137, 1, 0),
        (-6.34, -3.194, 2, pi * 0.5),
        (-3.234, -5.023, 1, 0),
    ]:
        bottes(d, x, 0, z, n, a)
    with place(d, m, -0.736, -5.124, 0, 1.894, 0.709, 1.413):
        coffre(m, 1.868, 0.753, 0.736, CHENE)
        with m.repere(0.526, 0.769, 0):
            panier(m, 0.336, 0.282, anse=False)
        with m.repere(-0.444, 0.767, 0):
            linge(m, 0.683, 0.471, 3)
    with place(d, m, -3.513, -1.994, 0, 0.718, 0.682, 0.886):
        sac(m, 0.911, 0.327, ton="c59361", ouvert=True)
    with place(d, m, 3.917, -7.411, 0, 2.976, 0.813, 0.896):
        pietement(m, 2.976, 0.752, 0.883)
        with m.repere(-0.651, 0.887, 0.031):
            panier(m, 0.264, 0.337, charge="pommes")
        with m.repere(0.632, 0.89, 0.038):
            caissette(m, 1.173, 0.461, 0.673, ferme=False)
    with m.repere(3.393, 1.224, -7.814):
        m.fut((0.0, 0.964, 0.01), (0.091, 0.964, 0.367), 0.045, 0.054, NOYER, BOIS, 10)
        for i in range(3):
            cercle(m, (i * 0.046, 0.693, 0.189 + i * 0.021), 0.303, 0.021, "bb9752", BOIS, n=27)
    # Rangement sous le plancher, accessible des deux côtés.
    for i in range(4):
        u = 2.347 + i * 1.032
        d.serie("FutGrange", (u, 0, -1.121), 0.234 * i, futaille, 1.098, 0.39, cercles="4a4540", bois=CHENE)
        d.pilier(u, -1.121, 0.411, 1.131)
    with place(d, m, 6.549, -2.566, 0, 1.927, 0.648, 2.245, pi * 0.5):
        etagere(m, 1.876, 2.182, rayons=4, stock="mixte")
    with place(d, m, 6.722, -4.727, 0, 1.827, 0.378, 1.796, pi * 0.5):
        with m.repere(0, 0.893, 0):
            roue(m, 1)
    with m.repere(5.772, 0, -7.831):
        outillage(m)
    suspension(d, -3.726, -3.679, 3.089, h + 0.351, taille=0.686, teinte="ffc070", niveau=2.318, rayon=6.881)
    suspension(d, 3.746, -3.391, 2.266, FENIL - 0.24, taille=0.373, niveau=1.651, rayon=4.114)
    d.lumiere((-0.409, 3.932, -6.775), "ffe1a3", 6.328, 2.107)
    d.vue("battants", (-1.926, 1.67, -4.038), (0.374, 1.637, -0.421), 61)
    d.vue("recolte", (-1.166, 1.67, -4.133), (-5.216, 0.79, -1.691), 65)
    d.vue("ouvrage", (-2.162, 1.67, -1.442), (0.336, 2.657, -3.877), 73)
    d.vue("escalier", (-5.867, 1.67, -6.461), (-0.356, 3.132, -6.721), 67)
    d.vue("charron", (2.478, 1.67, -3.491), (6.264, 1.122, -4.718), 66)
    d.vue("outils", (5.849, 1.67, -5.612), (5.613, 1.277, -7.948), 62)
    d.vue("gerbes", (2.135, FENIL + 1.67, -5.677), (5.542, FENIL + 0.746, -1.734), 64)
    d.vue("palan", (1.687, FENIL + 1.67, -2.153), (-0.921, 4.035, -3.338), 39)
    d.vue("mezzanine", (1.528, FENIL + 1.67, -4.069), (-4.478, 1.816, -3.363), 66)
    d.vue("charpente", (3.517, FENIL + 1.67, -4.441), (-0.103, 6.289, -4.461), 60)


def stalle(m):
    """Séparation sur longrine, claire-voie et anneaux à hauteur de main."""
    for x in (-1.768, 1.768):
        m.taille_douce((x, 1.019, 0.0), (0.194, 2.033, 0.195), NOYER, BOIS)
        for y in (0.188, 1.358, 1.94):
            m.bloc((x, y, 0), (0.209, 0.069, 0.214), FER_NOIR, FER)
        m.boule((x, 2.044, 0), (0.117, 0.097, 0.117), BRONZE, LAITON, 11, 6)
    for y in (0.274, 1.238, 1.849):
        m.bloc((0, y, 0.0), (3.556, 0.138, 0.136), NOYER, BOIS)
    for i in range(18):
        x = (i - 8.5) * 0.1864
        m.bloc((x, 0.731, 0), (0.177, 1.073, 0.089), melange(CHENE, 0.784 + 0.235 * sin(i * 0.431)), BOIS)
        if i % 2 == 0:
            rang(m, (x, 1.269, 0), (x, 1.89, 0), 0.027, FER_NOIR, FER, 10)
            for s in (-1, 1):
                m.disque(x, 1.246, s * 0.077, 0.026, BRONZE, LAITON, 8, 0.014)
    for s in (-1, 1):
        m.poutre((-1.646, 0.257, s * 0.063), (1.692, 1.206, s * 0.063), 0.091, CIDRE, BOIS, 0.054)
        cercle(m, (-1.794, 1.577, s * 0.128), 0.086, 0.017, BRONZE, LAITON, 20)
        m.disque(-1.794, 1.648, s * 0.103, 0.037, FER_NOIR, FER, 9, 0.087)


def mangeoire(m):
    for s in (-1, 1):
        m.bloc((s * 0.139, 0.769, 0), (0.061, 0.48, 1.576), CHENE, BOIS)
        m.poutre((s * 0.113, 0.573, -0.728), (s * 0.342, 1.127, -0.728), 0.077, NOYER)
        m.poutre((s * 0.113, 0.573, 0.728), (s * 0.342, 1.127, 0.728), 0.077, NOYER)
        m.bloc((0.0, 0.571, s * 0.624), (0.427, 0.125, 0.139), NOYER, BOIS)
        m.bloc((0.0, 0.361, s * 0.612), (0.14, 0.686, 0.14), NOYER, BOIS)
        m.bloc((0.0, 0.793, s * 0.769), (0.563, 0.458, 0.106), CHENE, BOIS)
        for j in range(11):
            v = (j - 5) * 0.13
            m.poutre((s * 0.092, 0.592, v), (s * 0.309, 1.024, v), 0.064, CIDRE)
        m.bloc((s * 0.337, 1.061, 0), (0.076, 0.112, 1.671), NOYER, BOIS)
    m.boule((0, 0.93, 0), (0.264, 0.167, 0.722), "b98b42", CHAUME, 12, 6)
    g = m.r
    for i in range(178):
        x, z = g.uniform(-0.234, 0.231), g.uniform(-0.621, 0.624)
        y = 0.986 + 0.136 * cos(x * 4.841) * cos(z * 2.113)
        p0 = (x, y - 0.158, z)
        p1 = (x + g.uniform(-0.118, 0.163), y + g.uniform(-0.013, 0.152), z + g.uniform(-0.093, 0.204))
        m.poutre(p0, p1, 0.013, g.choice(("d5a846", "b28332", "ffdf83", "e5aa4a", "d6b660")), CHAUME, 0.011)


def facades(d, h, x0, x1, z0, z1):
    m = d.lot("BassesPortes", "Écurie")
    traversee(d, x0, x1, z0, z1, h, grange=False)
    mur(
        d,
        PAS * 0.5,
        z0,
        x1 - x0,
        h,
        baies=[Baie((i - 1.5) * PAS, 1.218, 2.901, 1.186, "vue", "Revers") for i in range(4)],
        ton="e2c491",
        lambris=1.029,
    )
    # Quatre demi-portes aux entraxes du volume de surface. On voit la cour derrière les barreaux.
    m.bloc((PAS * 0.5, (h + 2.754) * 0.5, z1), (x1 - x0, h - 2.754, 0.301), "dab782", BLOC)
    m.bloc((PAS * 0.5, 2.776, z1 - 0.167), (x1 - x0, 0.196, 0.249), CHARPENTE, BOIS)
    d.bloc((PAS * 0.5, h * 0.5, z1), (x1 - x0, h, 0.276))
    for k in range(-2, 3):
        x = (0.5 + k) * PAS
        m.taille_douce((x, 1.423, z1), (0.41, 2.853, 0.448), NOYER, BOIS, coupe=0.063)
        m.bloc((x, 0.29, z1), (0.469, 0.617, 0.476), PIERRE, GRÈS)
        for y in (1.462, 2.432, 2.657):
            m.bloc(
                (x, y, z1),
                (0.427, 0.093, 0.466),
                BRONZE if y == 2.432 else FER_NOIR,
                LAITON if y == 2.432 else FER,
            )
        if abs(k) == 2:
            m.bloc((x + (-0.274 if k < 0 else 0.274), 1.396, z1), (0.316, 2.871, 0.328), NOYER, BOIS)
    for k in (-1, 0, 1, 2):
        x = PAS * k
        with m.repere(x, 0, z1, pi):
            m.bloc((0, 0.684, 0), (3.786, 1.391, 0.173), BOIS_NOIR, BOIS)
            for j in range(-8, 9):
                m.bloc(
                    (0.222 * j, 0.71, 0.073),
                    (0.216, 1.396, 0.118),
                    melange(CHENE, 1.0 + 0.139 * cos(j * 2.7 + k)),
                    BOIS,
                )
            for t in (1, -1):
                m.poutre((1.731 * t, 0.103, 0.155), (-1.729 * t, 1.339, 0.156), 0.149, NOYER, BOIS, 0.075)
                for y in (0.268, 1.263):
                    m.bloc((1.519 * t, y, 0.204), (0.658, 0.103, 0.021), FER_NOIR, FER)
                    for j in (-1, 0, 1):
                        m.disque((1.577 + 0.132 * j) * t, y, 0.215, 0.024, BRONZE, LAITON, 9, 0.038)
            m.bloc((0, 1.418, 0.06), (3.768, 0.146, 0.288), CIDRE, BOIS)
            for j in range(-4, 5):
                m.bloc((j * 0.377, 2.105, 0), (0.062, 1.442, 0.081), FER_NOIR, FER)
            m.bloc((0, 0.942, 0.198), (0.331, 0.321, 0.093), BRONZE, LAITON)
            cercle(m, (0, 0.936, 0.293), 0.112, 0.022, OR, LAITON, 21)
            m.fut((0, 1.007, 0.204), (0, 1.007, 0.325), 0.047, 0.048, FER_NOIR, FER, 9)
            # Une couture de métal distingue le portillon de service au retour.
            if k == 0:
                for t in (-1, 1):
                    m.bloc((t * 0.449, 1.513, 0.071), (0.643, 0.068, 0.297), BRONZE, LAITON)
                    for q in (-1, 1):
                        m.disque(0.448 * t + 0.193 * q, 1.516, 0.228, 0.027, OR, LAITON, 7, 0.037)
        d.lumiere((x, 2.077, z1 - 0.831), "fff4cb", 4.744, 1.743)
    comble(d, x0, x1, z0, z1, h, 2.617, [(j + 0.5) * PAS for j in range(-2, 3)])


def ecurie(d):
    x0, x1 = PAS * 0.5 - 8.644, PAS * 0.5 + 8.644
    z0, z1 = -9.417, -0.491
    h = 4.236
    sol(
        d,
        x0,
        x1,
        z0,
        z1,
        teintes=("897467", "a18971", "b99a79", "9c7353"),
        mat=GRÈS,
        module=(0.473, 0.381),
        joindre=0.012,
    )
    facades(d, h, x0, x1, z0, z1)
    m = d.lot("Sellerie", "Écurie")
    for x in (-PAS * 0.5, PAS * 0.5, 1.5 * PAS):
        d.serie("Stalle", (x, 0, -2.445), -pi * 0.5, stalle)
        d.bloc((x, 1.041, -2.445), (0.217, 2.092, 3.722))
    for k in (-1, 0, 1, 2):
        x = k * PAS
        d.serie("Litiere" + str(k % 2), (x, 0.0, -2.401), (k % 2) * pi, litiere)
        u = x + (-1.611 if k < 1 else 1.611)
        d.serie("Rateliers", (u, 0.0, -2.199), pi if k < 1 else 0.0, mangeoire)
        d.bloc((u, 0.52, -2.199), (0.734, 1.046, 1.684))
        d.repere(
            ("Stalle au foin", "Portillon", "Abreuvoir", "Fourrage")[k + 1], x, -3.328 if k == -1 else -2.412
        )
        if k != -1:
            t = x + 1.462 if k == 0 else x - 1.462
            with place(d, m, t, -1.194, 0, 0.607, 0.645, 0.611):
                futaille(m, 0.557, 0.297, ferme=False)
                m.fut((0, 0.451, 0), (0, 0.478, 0), 0.197, 0.205, "4a7c7b", FER, 17)
    with place(d, m, -4.418, -2.152, 0, 1.892, 0.866, 0.608):
        foin(m, 1.824, 0.841, 0.589)
    d.repere("Sellerie", 0.193, -6.518)
    d.repere("Équipement", 7.661, -6.381)
    for i, (x, cuir, laine) in enumerate(
        [(-1.387, "a1542e", "923b33"), (0.146, "563025", "335865"), (1.727, "864221", "ac7236")]
    ):
        with place(d, m, x, -8.247, 0, 1.027, 1.332, 1.401, (-0.234, 0.139, -0.047)[i]):
            selle(m, laine, cuir)
        with m.repere(x, 2.087, -9.222):
            harnachement(m, cuir)
    with place(d, m, 4.049, -8.613, 0, 2.47, 0.941, 1.316):
        coffre(m, 2.421, 0.826, 0.914, CHENE)
        with m.repere(-0.632, 0.847, 0.0):
            linge(m, 0.882, 0.569, 5)
        with m.repere(0.448, 0.837, 0):
            panier(m, 0.361, 0.337, anse=True)
    with place(d, m, 9.876, -6.503, 0, 2.62, 0.983, 1.041, pi * 0.5):
        pietement(m, 2.571, 0.899, 0.833)
        with m.repere(-0.58, 0.839, 0):
            caissette(m, 1.201, 0.481, 0.686, ferme=False)
        with m.repere(0.523, 0.837, 0):
            linge(m, 0.659, 0.573, 4)
        for i in range(3):
            with m.repere(i * 0.694 - 0.752, 0.0, -0.353):
                m.bloc((0, 1.757, -0.148), (0.104, 1.673, 0.164), CHENE, BOIS)
                harnachement_haut = 1.318 - i * 0.088
                with m.repere(y=1.026 + harnachement_haut):
                    harnachement(m, "713b2b")
    with m.repere(7.493, 0, -9.241):
        outillage(m)
    with place(d, m, 6.284, -8.578, 0, 0.706, 0.762, 1.021):
        sac(m, 0.871, 0.341, ouvert=True)
    with place(d, m, 8.787, -8.546, 0, 0.729, 0.752, 1.067):
        sac(m, 1.014, 0.359, ton="be935f")
    for x, z, n in [(-5.029, -8.457, 3), (-3.241, -8.536, 2), (-5.654, -6.31, 2)]:
        bottes(d, x, 0, z, n, pi * 0.5 if z > -7 else 0.0)
    for i, x in enumerate((-2.082, 2.084, 6.244)):
        suspension(d, x, -5.496, 2.682, 4.301, taille=0.483, teinte="ffc372", niveau=2.536, rayon=5.5)
    d.vue("portillon", (-0.242, 1.67, -4.659), (0.0, 1.48, -0.491), 59)
    d.vue("allee", (-3.598, 1.67, -5.658), (5.117, 1.427, -4.781), 74)
    d.vue("harnachement", (-0.476, 1.67, -6.732), (0.01, 1.12, -8.379), 58)
    d.vue("boucle", (0.436, 1.67, -7.073), (0.134, 1.684, -9.13), 37)
    d.vue("selle", (0.977, 1.67, -7.071), (0.108, 0.983, -8.069), 44)
    d.vue("auge", (0.547, 1.67, -3.891), (-1.346, 0.913, -2.344), 54)
    d.vue("pansage", (5.144, 1.67, -5.081), (9.704, 1.173, -7.673), 61)
    d.vue("barriere", (3.485, 1.67, -3.471), (1.976, 1.199, -2.157), 69)
    d.vue("bottes", (-2.127, 1.67, -4.952), (-4.286, 1.134, -7.647), 69)
    d.vue("fenetre", (8.249, 1.67, -1.076), (5.948, 1.732, 7.218), 63)
