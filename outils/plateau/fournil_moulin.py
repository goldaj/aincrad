"""Le fournil de la place est en retour du moulin. Une arcade traversante joint les deux emprises."""

from math import sin, cos, pi
from maillage import BOIS, LAITON, BLOC, CHAUX, GRÈS, FER, FEU, ÉTOFFE, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, battant
from charpente_logis import suspension
from tour_meuniere import CENDRE, POUTRE, AVOINE, FERS


def fournil(b):
    d = b.d
    m = d.lot("Fournil")
    # Bord tangent à la tour. La polyligne suit le décrochement du fournil.
    x0, x1 = -2.809, 1.923
    fin = -0.158
    r = b.rs[0] + 0.038
    from perrons_moulins import vitrine

    vitrine(d.lot("Vitrine"))
    c, s = cos(b.a), sin(b.a)

    def seuil(x):
        return b.z + (r + (x - b.x) * s) / c

    def point(x, y):
        return x, y, seuil(x)

    for i in range(22):
        u = x0 + (x1 - x0) * i / 22
        v = x0 + (x1 - x0) * (i + 1) / 22
        z = seuil((u + v) * 0.5)
        d.piece((u + v) * 0.5, (fin + z) * 0.5, v - u + 0.002, fin - z, y=0.0, sol=False)
        polygone = [(u, 0, fin), (v, 0, fin), point(v, 0), point(u, 0)]
        d.appuis.face(polygone)
        m.face([(x, -0.004, q) for x, y, q in polygone], "c3916b", BLOC)
        m.face([(x, 5.641, q) for x, y, q in polygone[::-1]], CHENE if i % 2 else NOYER, BOIS)
        if i % 4 == 0:
            m.poutre((u, 5.512, fin), point(u, 5.512), 0.191, POUTRE)
    # Retour occidental et revers des battants vus de la rue.
    m.bloc((x0, 2.822, (seuil(x0) + fin) * 0.5), (0.208, 5.646, fin - seuil(x0) + 0.218), CENDRE, CHAUX)
    d.bloc((x0, 2.821, (seuil(x0) + fin) * 0.5), (0.208, 5.642, fin - seuil(x0) + 0.218))
    d.bloc(((x0 + x1) * 0.5, 2.817, fin), (x1 - x0, 5.66, 0.196))
    with m.repere(0, 0, fin, pi):
        battant(m, 1.311, 2.593, teinte=CHENE)
        for k, t in ((-1, -x1), (1, -x0)):
            l = abs(t) - 0.637
            m.bloc((k * (0.636 + 0.5 * l), 2.82, -0.07), (l, 5.69, 0.241), AVOINE, CHAUX)
            m.taille_douce((k * 0.741, 1.328, 0.09), (0.157, 2.709, 0.241), NOYER, BOIS, coupe=0.033)
            m.bloc((k * (0.636 + 0.5 * l), 0.351, 0.061), (l, 0.705, 0.097), CENDRE, BLOC)
            m.bloc((k * (0.636 + 0.5 * l), 0.751, 0.106), (l, 0.091, 0.119), NOYER, BOIS)
        m.bloc((0, 4.099, -0.064), (1.376, 3.126, 0.196), CENDRE, CHAUX)
        m.bloc((0, 2.681, 0.081), (1.873, 0.186, 0.235), NOYER, BOIS)
    # La large paroi sud reçoit les trois baies cintrées du PainChaud de la V2.
    with m.repere(x1, 0, -4.267, pi * 0.5):
        d.bloc((x1, 2.815, (fin + seuil(x1)) * 0.5), (0.122, 5.661, fin - seuil(x1) + 0.08))
        for t in (-2.519, 0.0, 2.519):
            with m.repere(x=t):
                m.bloc((0, 0.253, -0.048), (2.523, 0.534, 0.28), CENDRE, BLOC)
                m.taille_douce((0, 0.498, 0.027), (2.494, 0.136, 0.383), CHENE, BOIS, coupe=0.023)
                m.bloc((0, 3.342, -0.051), (2.524, 1.407, 0.248), AVOINE, CHAUX)
                m.bloc((0, 5.312, -0.051), (2.524, 0.712, 0.248), AVOINE, CHAUX)
                for k in (-1, 1):
                    m.bloc((k * 1.092, 1.914, -0.051), (0.348, 2.814, 0.248), AVOINE, CHAUX)
                    m.bloc((k * 0.731, 4.516, -0.051), (1.059, 1.041, 0.248), AVOINE, CHAUX)
                    m.poutre((k * 0.891, 0.476, 0.016), (k * 0.891, 1.839, 0.016), 0.112, NOYER)
                    m.poutre((k * 0.192, 4.074, 0.042), (k * 0.192, 4.956, 0.042), 0.061, NOYER)
                    for h in (4.064, 4.482, 4.936):
                        if k > 0:
                            m.bloc((0, h, 0.067), (0.452, 0.049, 0.119), CHENE, BOIS)
                for j in range(14):

                    def q(j):
                        return (0.89 * cos(pi * j / 14), 1.825 + 0.779 * sin(pi * j / 14), 0.018)

                    u, v = q(j), q(j + 1)
                    m.face([u, v, (v[0], 2.718, 0.018), (u[0], 2.718, 0.018)], CENDRE, CHAUX)
                    m.poutre(u, v, 0.125, NOYER)
                    m.poutre((u[0], u[1], 0.094), (v[0], v[1], 0.094), 0.024, BRONZE, LAITON)
                for h in (1.116, 1.825):
                    m.poutre((-0.901, h, 0.026), (0.901, h, 0.026), 0.059, NOYER)
                m.poutre((0, 0.518, 0.03), (0, 1.826, 0.03), 0.058, NOYER)
        for j in (-1.5, -0.5, 0.5, 1.5):
            m.bloc((j * 2.519, 2.83, 0.04), (0.159, 5.647, 0.189), NOYER, BOIS)
        for u, w in ((-3.912, 0.284), (3.957, 0.39)):
            m.bloc((u, 2.824, -0.062), (w, 5.674, 0.246), AVOINE, CHAUX)
    u = (x0 - b.x + s * r) / c
    v = (x1 - b.x + s * r) / c
    with m.repere(b.x, 0, b.z, b.a), d.appuis.repere(b.x, 0, b.z, b.a):
        for l, h in ((u - 0.166, -1.123), (1.123, v + 0.217)):
            m.bloc(((h + l) * 0.5, 2.835, r + 0.07), (h - l, 5.687, 0.312), CENDRE, CHAUX)
            d.appuis.bloc(((h + l) * 0.5, 2.835, r + 0.07), (h - l, 5.687, 0.312), CENDRE)
            for y, e, ton, mat in (
                (0.443, 0.891, "ab8568", BLOC),
                (0.952, 0.093, NOYER, BOIS),
                (3.27, 0.241, CHENE, BOIS),
            ):
                m.bloc(((h + l) * 0.5, y, r + 0.212), (h - l, e, 0.117), ton, mat)
        m.bloc((0, 4.237, r + 0.068), (2.314, 2.84, 0.319), CENDRE, CHAUX)
        for k in (-1, 1):
            m.taille_douce((k * 1.192, 1.439, r + 0.258), (0.184, 2.878, 0.34), NOYER, BOIS, coupe=0.044)
            m.poutre((k * 1.116, 2.157, r + 0.334), (k * 0.381, 2.831, r + 0.334), 0.144, CHENE)
        m.bloc((0, 2.867, r + 0.283), (2.808, 0.221, 0.309), CHENE, BOIS)
    suspension(d, -0.682, -2.047, 3.571, 5.643, taille=0.572, rayon=5.631, niveau=2.411)
    d.lumiere((0.762, 2.362, -4.244), "ffe7ac", 4.877, 1.218)
    devanture(b)


def four_de_quartier(m):
    """Petit four monté sur une réserve de bûches. Le conduit rejoint les souches de la rue."""
    from interieur_boulanger import buches
    from fournil import pain_rond

    terre = "ae5735"
    m.bloc((0, 1.036, -0.629), (1.834, 2.067, 0.181), "683726", BLOC)
    for k in (-1, 1):
        for i in range(6):
            m.taille_douce(
                (k * 0.763, 0.166 + 0.329 * i, -0.041),
                (0.398, 0.321, 1.294),
                melange(terre, 0.987 + 0.156 * cos(3 * i - k)),
                BLOC,
                coupe=0.016,
            )
        m.bloc((k * 0.753, 1.237, 0.609), (0.446, 0.11, 0.187), BRONZE, LAITON)
        m.disque(k * 0.767, 1.245, 0.718, 0.036, OR, LAITON, 9, 0.043)
    m.taille_douce((0, 0.948, 0), (2.012, 0.179, 1.436), CENDRE, GRÈS, coupe=0.037)
    m.bloc((0, 1.049, 0.011), (1.241, 0.046, 1.279), "48211d", GRÈS)
    m.arc(0, 1.281, -0.017, 0.557, 0.26, 1.262, terre, BLOC, 0.932, 17)
    m.arc(0, 1.281, 0.631, 0.556, 0.223, 0.181, "bf8c60", GRÈS, 0.932, 15)
    for i in range(9):
        x = (i - 4) * 0.123
        z = -0.259 + 0.037 * sin(i * 7.236)
        m.boule((x, 1.101, z), (0.11, 0.091, 0.119), ("6c2912", "b53d11", "432420")[i % 3], BLOC, 11, 6)
        points = [
            (x + 0.032 * cos(j * 2.091 + i), 1.142 + j * (0.089 + 0.036 * sin(i)), z + 0.019 * j)
            for j in range(5)
        ]
        m.courbe(
            points, [0.081, 0.059, 0.046, 0.023, 0.002], "fc5211" if i % 2 else "fc911b", FEU, 7, lisser=True
        )
    for j in range(-1, 2):
        with m.repere(j * 0.349, 1.076, 0.318, j * 0.661):
            pain_rond(m, 0.146 + 0.009 * sin(j * 2.39), 1 if j else 0, ("c17128", "975022", "b86b2f")[j + 1])
    with m.repere(0, 0.036, 0.076):
        buches(m)
    m.taille_douce((0, 2.103, 0), (2.001, 0.212, 1.467), NOYER, BOIS, coupe=0.043)
    for k in (-1, 1):
        m.bloc((0, 2.113 + k * 0.053, 0.737), (1.976, 0.021, 0.028), OR, LAITON)
    for i in range(5):
        m.taille_douce(
            (0, 2.314 + i * 0.209, -0.017 * i),
            (1.907 - i * 0.254, 0.212, 1.319 - i * 0.164),
            melange(terre, 0.88 + 0.169 * sin(3.128 * i)),
            BLOC,
            coupe=0.016,
        )
    m.bloc((0, 3.535, -0.063), (0.708, 0.769, 0.653), terre, BLOC)
    # Conduit en terre cuite sur corbeaux. Paroi à hauteurs de joints alternées.
    m.poutre((0, 3.713, -0.11), (0, 5.21, 3.812), 0.584, terre, BLOC)
    for j in range(6):
        z = 0.097 + j * 0.717
        y = 3.79 + j * 0.273
        m.bloc((0, y, z), (0.676, 0.748, 0.073), FERS, FER)
        m.bloc((0, y - 0.364, z), (0.918, 0.113, 0.132), NOYER, BOIS)
        for k in (-1, 1):
            m.fut((k * 0.442, y - 0.366, z), (k * 0.442, 5.64, z), 0.023, 0.024, BRONZE, LAITON, 8)
    m.bloc((0, 5.399, 3.792), (0.732, 0.592, 0.719), terre, BLOC)


def devanture(b):
    from fournil import presentoir, tresse
    from mobilier_interieur import vase, carpette
    from interieur_boulanger import pelle, gerbe
    from perrons_moulins import paillasse, BLEU, ROSE, LINGE
    from objets_logis import linge, sac
    from charpente_logis import place
    from rouages import cadrature, aiguilles

    d = b.d
    m = d.lot("Comptoir")
    with place(d, m, 0.815, -5.117, 0, 1.947, 1.362, 2.185):
        four_de_quartier(m)
    d.lumiere((0.791, 1.281, -4.619), "ff6b20", 3.494, 0.587, 1.956)
    d.lumiere((0.813, 1.441, -5.078), "ff981e", 1.607, 0.377, 1.885)
    # Les deux tables restent dans l'allège sans gêner le seuil.
    for j in range(2):
        z = -1.108 - 1.446 * j
        x = 1.381
        with place(d, m, x, z, 0, 1.274, 0.712, 1.08, pi * 0.5):
            paillasse(m, 0, 0, 0, BLEU)
            with m.repere(y=0.834):
                if not j:
                    presentoir(m, 2)
                else:
                    m.taille_douce((0, 0.04, 0), (1.147, 0.081, 0.567), NOYER, BOIS, coupe=0.027)
                    m.bloc((0, 0.084, 0), (1.071, 0.011, 0.546), LINGE, ÉTOFFE)
                    for k in (-1, 1):
                        with m.repere(0.031 * k, 0.093, 0.13 * k, 0.027 * k):
                            tresse(m, 0.83, "df9638" if k > 0 else "ba641c")
            with m.repere(0.241, 0.266, 0.013):
                linge(m, 0.447, 0.441, n=3)
    with place(d, m, 1.485, -3.774, 0, 0.512, 0.514, 1.862):
        sac(m, 0.867, 0.273, "ccb675", ouvert=True)
        with m.repere(0, 0.762, 0, -0.413):
            gerbe(m)
    with m.repere(-1.239, 0, -0.417, pi):
        pelle(m)
    # Mur ouest, étagères en retour et bocaux de levain.
    with place(d, m, -2.438, -1.147, 0, 1.396, 0.502, 2.381, -pi * 0.5):
        for k in (-1, 1):
            m.bloc((0.657 * k, 1.183, 0), (0.108, 2.366, 0.48), NOYER, BOIS)
            m.bloc((0.657 * k, 0.243, 0), (0.143, 0.126, 0.583), BRONZE, LAITON)
            m.bloc((0.657 * k, 2.149, 0), (0.168, 0.098, 0.573), BRONZE, LAITON)
        for j, y in enumerate((0.159, 0.729, 1.342, 1.811, 2.319)):
            m.taille_douce((0, y, 0.031), (1.409, 0.091, 0.575), CHENE, BOIS, coupe=0.021)
            if j in (0, 3):
                with m.repere(0.111, y + 0.049, 0.014):
                    linge(m, 0.681, 0.45, n=6)
            elif j != 4:
                for k in (-1, 0, 1):
                    h = 0.37 - 0.139 * cos(k * 2.71 + j)
                    z = 0.051 + 0.065 * k
                    vase(m, k * 0.379, y + 0.05, z, h, (ROSE, BLEU, LINGE)[k + 1])
                    m.couronne(k * 0.379, y + 0.059 + h, z, 0.211 * h, 0.051, CHENE, BOIS, 13)
    for z in (-1.71, -4.377):
        m.bloc((0.001, 5.579, z), (3.778, 0.248, 0.197), NOYER, BOIS)
        m.poutre((1.831, 4.837, z), (1.197, 5.531, z), 0.141, CHENE)
    # Pendule au-dessus du passage, reliée à la même cadence que les autres cadrans du monde.
    q = b.coord(0, 4.157, 6.192)
    d.serie("CadranFour", q, b.a, cadrature, 0.768, fond=BLEU, texte=AVOINE)
    aiguilles(d, "PenduleFour", q, b.a, 0.768)
    with m.repere(-0.151, 0.004, -1.851, 0.091):
        carpette(m, 0, 0, 0, 1.827, 2.317, BLEU, AVOINE)
    d.vue("sole", (0.277, 1.67, -2.29), (0.789, 1.593, -4.916), 64)
    d.vue("feu", (0.512, 1.67, -3.586), (0.775, 1.153, -4.874), 57)
    d.vue("pains", (-0.862, 1.67, -2.181), (1.213, 0.873, -1.73), 55)
    d.vue("cadran", (0.584, 1.67, -1.425), (-1.289, 3.14, -4.818), 71)
