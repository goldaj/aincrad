"""La halte du moulin. Mobilier à hauteur de marche et étagères de Medai."""

from math import cos, sin, pi, tau
from maillage import BOIS, LAITON, ÉTOFFE, ÉMAIL, FRUIT, PATE, PLEIN, melange
from bati_formes import CHENE, CHATAIGNE, NOYER, OR, IVOIRE
from bati_plan import SIEGES
from bati_bourgs import carafe

ROUGE = ("b33023", "9a2731", "c23c29")


def chaise(m, peinture, dossier):
    """Quatre pieds évasés, barreaux à dos courbe ou tabouret."""
    if not m.lisible:
        m.bloc((0, 0.271, 0), (0.477, 0.534, 0.454), NOYER, BOIS)
        return
    for s in (-1, 1):
        for k in (-1, 1):
            m.poutre((s * 0.215, 0.004, k * 0.198), (s * 0.178, 0.476, k * 0.182), 0.057, NOYER)
        m.bloc((0, 0.399, s * 0.185), (0.417, 0.076, 0.057), CHATAIGNE, BOIS)
        if m.pres:
            m.bloc((s * 0.19, 0.198, 0), (0.041, 0.045, 0.36), CHATAIGNE, BOIS)
        if dossier:
            m.poutre((s * 0.182, 0.421, 0.179), (s * 0.215, 1.012, 0.258), 0.06, NOYER)
            if m.pres:
                m.boule((s * 0.215, 1.019, 0.258), (0.041, 0.049, 0.041), OR, LAITON, 7, 3)
    if dossier:
        m.bloc((0, 0.477, 0), (0.489, 0.077, 0.44), peinture, BOIS)
        for h, z, w in ((0.918, 0.235, 0.441), (0.694, 0.211, 0.41)):
            m.bloc((0, h, z), (w, 0.104, 0.052), peinture, BOIS)
        if m.pres:
            for i in (-1, 0, 1):
                m.poutre((i * 0.108, 0.717, 0.216), (i * 0.112, 0.871, 0.231), 0.032, CHENE)
            m.bloc((0, 0.942, 0.266), (0.37, 0.017, 0.024), OR, BOIS)
    else:
        m.couronne(0, 0.468, 0, 0.273, 0.072, CHATAIGNE, BOIS, 11)
        m.couronne(0, 0.505, 0, 0.237, 0.027, peinture, ÉTOFFE, 11)


def parasol(m):
    """Douze lés à ourlet scallopé. L'intrados s'ouvre au-dessus des assiettes."""
    m.fut((0, 0.01, 0), (0, 3.257, 0), 0.059, 0.049, CHATAIGNE, BOIS, 9)
    m.boule((0, 3.262, 0), (0.088, 0.125, 0.088), OR, LAITON, 10, 5)
    pas = tau / 12

    def point(a, h, r):
        return r * sin(a), h, r * cos(a)

    for i in range(12):
        t = i * pas
        ton = "f5d992" if i % 2 else ROUGE[2]
        ombre = melange(ton, 0.79)
        a, b, c = point(t, 2.305, 1.92), point(t + pas * 0.5, 2.241, 1.944), point(t + pas, 2.305, 1.92)
        haut = point(t, 3.184, 0.031)
        for u, v in [(a, b), (b, c)]:
            m.face([haut, u, v], ton, ÉTOFFE)
            if m.lisible:
                p = point(t, 3.162, 0.031)
                m.face([p, v, u], ombre, ÉTOFFE)
        if not m.lisible:
            continue
        m.poutre((0, 3.145, 0), a, 0.047, CHATAIGNE)
        m.poutre((0, 2.396, 0), point(t, 2.752, 0.863), 0.042, CHENE)
        for j in range(4):
            t0 = t + j * pas * 0.25
            t1 = t0 + pas * 0.25
            h, h1 = [2.302, 2.198, 2.163, 2.198, 2.302][j : j + 2]
            # Bord libre en feston et galon de lin clair.
            p = point(t0, h, 1.924)
            q = point(t1, h1, 1.924)
            u = point(t0, h - 0.049, 1.928)
            v = point(t1, h1 - 0.049, 1.928)
            m.face([p, q, v, u], IVOIRE, ÉTOFFE)
            m.face([point(t0, 2.313, 1.91), point(t1, 2.313, 1.91), q, p], ton, ÉTOFFE)
        if m.pres:
            m.boule(point(t, 2.256, 1.925), (0.04, 0.071, 0.04), OR, LAITON, 7, 3)


def tasse(m, x, z, c):
    m.fut((x, 0.881, z), (x, 1.017, z), 0.069, 0.082, c, ÉMAIL, 9)
    m.couronne(x, 1.016, z, 0.084, 0.013, IVOIRE, ÉMAIL, 10)
    m.couronne(x, 1.024, z, 0.072, 0.005, "572f20", PLEIN, 10)
    m.courbe(
        [
            (x + 0.068, 0.901, z),
            (x + 0.124, 0.914, z),
            (x + 0.136, 0.962, z),
            (x + 0.114, 0.996, z),
            (x + 0.071, 0.998, z),
        ],
        [0.012] * 5,
        c,
        ÉMAIL,
        5,
    )


def vaisselle(m, x, z, ton, pain=False):
    m.fut((x, 0.88, z), (x, 0.914, z), 0.103, 0.166, IVOIRE, ÉMAIL, 14)
    m.couronne(x, 0.919, z, 0.172, 0.013, ton, ÉMAIL, 14)
    m.couronne(x, 0.926, z, 0.148, 0.005, IVOIRE, ÉMAIL, 14)
    if pain:
        m.boule((x, 0.981, z), (0.125, 0.068, 0.071), "c78047", PATE, 9, 5)
        for q in (-0.053, 0, 0.053):
            m.poutre(
                (x + q - 0.008, 1.037 - abs(q) * 0.094, z - 0.043),
                (x + q + 0.012, 1.041 - abs(q) * 0.094, z + 0.039),
                0.013,
                "fff3bc",
                PATE,
            )


def nappe(m, w, d, ton):
    """La nappe rouge tombe sur les deux longues rives du plateau en bois."""
    m.bloc((0, 0.841, 0), (w, 0.071, d), ton, ÉTOFFE)
    for s in (-1, 1):
        n = m.echelle(28, 12, 4)
        for j in range(n):

            def pan(i, delta):
                x = w * (i / n - 0.5)
                r = sin(i * 1.12)
                z = s * (d * 0.5 + 0.039 * r * delta)
                y = 0.873 - delta * (0.282 + 0.042 * cos(i * 1.178))
                return (x, y, z)

            m.face(
                [pan(j, 0), pan(j + 1, 0), pan(j + 1, 1), pan(j, 1)],
                melange(ton, 1 + 0.06 * sin(j * 4.05)),
                ÉTOFFE,
            )
            if m.lisible:
                m.face([pan(j, 1), pan(j + 1, 1), pan(j + 1, 1.16), pan(j, 1.16)], "efc07b", ÉTOFFE)
        if m.lisible:
            m.bloc((0, 0.879, s * d * 0.375), (w, 0.005, 0.031), IVOIRE, ÉTOFFE)
        m.bloc((s * w * 0.498, 0.775, 0), (0.048, 0.179, d + 0.012), ton, ÉTOFFE)


def terrasse(m):
    i = int(m.code[-1])
    couleur = ROUGE[i]
    if i == 1:
        m.couronne(0, 0.837, 0, 0.78, 0.073, couleur, ÉTOFFE, 24)
        m.couronne(0, 0.743, 0, 0.764, 0.139, couleur, ÉTOFFE, 24)
        m.couronne(0, 0.664, 0, 0.778, 0.036, IVOIRE, ÉTOFFE, 24)
        m.fut((0, 0.071, 0), (0, 0.81, 0), 0.167, 0.106, NOYER, BOIS, 9)
        for a in range(3):
            with m.repere(a=tau * a / 3):
                m.poutre((0, 0.295, 0), (0, 0.027, 0.577), 0.117, CHENE)
        if m.pres:
            m.couronne(0, 0.875, 0, 0.528, 0.007, IVOIRE, ÉTOFFE, 24)
            m.couronne(0, 0.879, 0, 0.506, 0.007, couleur, ÉTOFFE, 24)
            carafe(m, 0, 0.883, 0, 0.66, "477a83")
            for j, a in enumerate((0.361, 1.669, 3.207, 4.729)):
                with m.repere(a=a):
                    vaisselle(m, 0, 0.481, "34716d", j == 1)
                    if j != 2:
                        tasse(m, 0.242, 0.366, "438b7f")
    else:
        w, d = (3.036, 1.297) if i == 0 else (2.487, 1.346)
        for k in (-1, 1):
            for s in (-1, 1):
                m.bloc((w * 0.396 * s, 0.389, k * 0.47), (0.121, 0.843, 0.121), NOYER, BOIS)
            m.bloc((0, 0.714, k * 0.47), (w * 0.855, 0.133, 0.125), CHATAIGNE, BOIS)
        nappe(m, w, d, couleur)
        if i == 2:
            parasol(m)
        if m.pres:
            for j, (x, z) in enumerate([(-0.804, 0.367), (0.771, -0.329), (0.582, 0.378), (-0.617, -0.336)]):
                with m.repere(x, 0, z, pi if z < 0 else 0):
                    vaisselle(m, 0, 0, "e9ae42" if i == 0 else "367681", j in (1, 2))
                    if j != 1:
                        tasse(m, 0.259, -0.114, "4f8582" if i == 0 else "f5ca71")
            if i == 0:
                carafe(m, 1.122, 0.879, 0.019, 0.717, "347578")
                m.fut((-0.18, 0.878, 0), (-0.18, 1.011, 0), 0.128, 0.237, CHATAIGNE, BOIS, 12)
                for j in range(7):
                    a = tau * j / 7
                    m.boule(
                        (-0.18 + 0.126 * cos(a), 1.04, 0.119 * sin(a)),
                        (0.066, 0.082, 0.068),
                        "d53026" if j % 2 else "f3a927",
                        FRUIT,
                        8,
                        4,
                    )
            else:
                carafe(m, -0.861, 0.879, 0.022, 0.591, "e9ae42")
    for j, (x, z, a) in enumerate(SIEGES[i]):
        with m.repere(x, 0, z, a):
            chaise(m, ("a16a38", "38716b", "79512b")[i], (j + i) % 3 != 0)


def flacon(m, x, y, z, forme, couleur, k=1.0):
    """Pot d'onguent, flacon rond, petit col fuselé ou cruche droite."""
    with m.repere(x, y, z):
        n = 8 if forme == 3 else 12
        profil = [
            [(0.077, 0), (0.103, 0.024), (0.106, 0.152), (0.091, 0.173), (0.103, 0.194)],
            [(0.055, 0), (0.1, 0.046), (0.114, 0.112), (0.101, 0.151), (0.039, 0.207), (0.038, 0.287)],
            [(0.076, 0), (0.079, 0.031), (0.068, 0.237), (0.034, 0.256), (0.027, 0.32), (0.041, 0.35)],
            [(0.069, 0), (0.086, 0.042), (0.085, 0.276), (0.055, 0.327), (0.049, 0.422)],
        ][forme]
        for (r, h), (q, u) in zip(profil, profil[1:]):
            m.fut((0, h * k, 0), (0, u * k, 0), r * k, q * k, couleur, ÉMAIL, n, cap=h == 0)
        r, h = profil[-1]
        m.couronne(0, (h + 0.005) * k, 0, (r + 0.014) * k, 0.027 * k, OR, LAITON, n)
        m.couronne(0, (h + 0.032) * k, 0, (r + 0.006) * k, 0.041 * k, CHATAIGNE, BOIS, n)
        if forme == 0:
            m.boule((0, 0.231 * k, 0), (0.037 * k, 0.028 * k, 0.037 * k), OR, LAITON, 7, 3)
            m.couronne(0, 0.069 * k, 0, 0.108 * k, 0.039 * k, IVOIRE, ÉMAIL, n)
        elif forme != 2:
            largeur = 0.087 if forme == 3 else 0.103
            m.disque(0, 0.147 * k, largeur * k, 0.052 * k, IVOIRE, ÉMAIL, 8, 0.014 * k)
            m.disque(0, 0.147 * k, (largeur + 0.008) * k, 0.028 * k, OR, LAITON, 6, 0.019 * k)
        else:
            m.couronne(0, 0.112 * k, 0, 0.078 * k, 0.043 * k, "d0b782", ÉTOFFE, n)


def balance(m):
    """Fléau et deux coupelles suspendues au comptoir de Medai."""
    m.couronne(0, 0.036, 0, 0.116, 0.061, NOYER, BOIS, 10)
    m.fut((0, 0.035, 0), (0, 0.437, 0), 0.026, 0.018, OR, LAITON, 8)
    m.poutre((-0.239, 0.413, 0), (0.239, 0.357, 0), 0.027, OR, LAITON)
    m.boule((0, 0.442, 0), (0.032, 0.04, 0.031), OR, LAITON, 8, 4)
    for k in (-1, 1):
        h = 0.385 - 0.027 * k
        for i in range(3):
            a = tau * i / 3
            m.poutre(
                (k * 0.227, h, 0),
                (k * 0.227 + 0.101 * cos(a), h - 0.203, 0.101 * sin(a)),
                0.009,
                CHATAIGNE,
                BOIS,
            )
        m.fut((k * 0.227, h - 0.258, 0), (k * 0.227, h - 0.202, 0), 0.049, 0.112, "d8ad58", LAITON, 12)
        if k == 1:
            for a in range(3):
                m.boule(
                    (k * 0.227 + 0.047 * cos(a * 2.08), h - 0.184, 0.047 * sin(a * 2.08)),
                    (0.027, 0.031, 0.028),
                    "766849",
                    FRUIT,
                    7,
                    3,
                )


def volumes(m, x, y, z, w, nb, palette):
    for i in range(nb):
        h = 0.031 + 0.006 * ((i + nb) % 3)
        with m.repere(x, y + h, z, -0.11 + 0.074 * i):
            m.bloc((0, 0, 0), (w, h * 2, 0.251), palette[(i + 2) % len(palette)], ÉTOFFE)
            m.bloc((0.015, 0, 0.009), (w - 0.015, h * 1.436, 0.253), IVOIRE, ÉTOFFE)
            m.bloc((0.066, h + 0.001, 0), (0.016, 0.004, 0.254), OR, ÉTOFFE)
        y += 2 * h


def vitrine(m, cote):
    """Comptoir ouest, balance et produits de bouche. Comptoir est, livres et récipients."""
    froid = ("3c726b", "287c93", "5a98b4", "7269a4", "c69236")
    chaud = ("bc492a", "7f3b2b", "dcc17a", "e09123", "4d8c7d")
    palette = froid if cote < 0 else chaud
    rayons = (1.183, 1.764, 2.241)
    for j, y in enumerate(rayons):
        for i, u in enumerate((-1.55, -0.513, 0.513, 1.55)):
            style = (
                ([3, 5, 0, 2], [4, 2, 1, 7], [1, 8, 0, 3])
                if cote < 0
                else ([4, 0, 6, 7], [1, 3, 7, 2], [8, 1, 5, 0])
            )
            choix = style[j][i]
            z = 0.736 if j == 0 else 0.397
            if choix == 6:
                with m.repere(u, y, z):
                    balance(m)
            elif choix == 7:
                volumes(m, u - 0.097, y, z, 0.491 if not j else 0.371, 3, palette)
                flacon(m, u + 0.279, y, z, 2, palette[3], 0.816)
            elif choix == 8:
                # Intervalle vide parmi les jarres, souligné par une boîte basse.
                m.bloc((u, y + 0.062, z), (0.672, 0.124, 0.301), NOYER, BOIS)
                for k in (-1, 1):
                    m.bloc((u + k * 0.224, y + 0.063, z), (0.043, 0.144, 0.316), OR, LAITON)
                m.disque(u, y + 0.073, z + 0.157, 0.044, OR, LAITON, 7)
            elif choix == 5:
                m.bloc((u, y + 0.036, z), (0.739, 0.071, 0.296), CHATAIGNE, BOIS)
                for k in range(4):
                    flacon(
                        m,
                        u + (k - 1.5) * 0.168,
                        y + 0.073,
                        z,
                        2,
                        palette[(k + 1) % 5],
                        0.722 + 0.049 * sin(k * 2.174),
                    )
            else:
                nb = (2, 3, 3, 2, 4)[choix]
                for k in range(nb):
                    motif = (choix + int(k > 1)) % 4
                    f = 0.83 + 0.116 * cos(i + 1.972 * k + j * 3.552)
                    if motif == 3:
                        f = min(f, 0.872)
                    flacon(
                        m,
                        u + (k - (nb - 1) * 0.5) * 0.768 / nb,
                        y,
                        z + 0.031 * sin(4.21 * k + j),
                        motif,
                        palette[(i + j + k // 2) % 5],
                        f,
                    )
                    if j == 0 and motif == 0:
                        flacon(
                            m, u + (k - (nb - 1) * 0.5) * 0.768 / nb - 0.031, y, z - 0.201, 2, palette[3], 1.107
                        )
        if j == 0:
            with m.repere(x=1.996 * cote, z=0.993):
                m.poutre((0, -0.011, 0), (0, y + 0.024, 0), 0.127, NOYER)
                m.couronne(0, y + 0.026, 0, 0.093, 0.041, OR, LAITON, 8)
    # Les étiquettes sont des signes de couleur. Aucun texte n'est ajouté au décor.
    for i, u in enumerate((-1.56, -0.52, 0.535, 1.56)):
        if (i + cote) % 3:
            m.bloc((u, 1.129, 1.038), (0.241, 0.128, 0.021), "e3cd95", ÉTOFFE)
            m.disque(u, 1.127, 1.054, 0.035, palette[(i + 3) % 5], ÉMAIL, 8, 0.017)
