"""Cousoir, gravures sous presse et papier de garde marbré de Tolbana."""

from math import cos, sin, pi, tau
from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, melange
from profils import tour, cercle
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, carpette, pietement, parchemin, marqueterie, cierge
from logis_tilleul import Logis
from charpente_logis import suspension, mur, huis
from hotellerie import comptoir, installer, tabouret, fauteuil
from brocante import recueil, pile, VELIN
from reliure import fers, presse, rangee
from sellerie import teinture, fuseau
from plantes_logis import pot
from mobilier_interieur import coffre
from orfevrerie_logis import astre

SANG = "873337"
INDIGO = "2e566b"
SEVE = "375f54"
LAQUE = "aa632d"
BAINS = (
    ("334f62", "3e6e75", "efe1b7", "ce673a", "7d363c", "e9ba62"),
    ("6f3039", "b95135", "f5be71", "e4b575", "3c6b67", "f5ebc3"),
    ("305949", "50876a", "cec173", "fff4d5", "385668", "719990"),
)


def marbrer(u, v, mode):
    """Entraîner le pigment sans faire sortir les quatre bords de la cuve."""
    v += 0.029 * sin(pi * v) * sin(tau * (v * 3.1 + mode * 0.33))
    u += sin(pi * u) * (0.026 * sin(v * 4 + mode) + 0.015 * cos(mode + 9 * u + 3 * v))
    a = tau * (u * (3.25 + 0.46 * mode) + 0.084 * cos(8 * u) + mode * 0.156)
    # Passages croisés du peigne et de la pointe.
    t = v + sin(pi * v) * (0.103 * cos(a) + 0.021 * sin(a * 2.0) + 0.032 * sin(4 * u - 0.97))
    x = u + 0.5 * sin(pi * u) * (0.054 * sin(11 * t + mode) + 0.026 * cos(17 * t + u))
    for cx, cy, r, angle in (
        (0.274, 0.536, 0.209, 1.24),
        (0.641, 0.369, 0.251, -1.031),
        (0.813, 0.734, 0.151, 0.958),
    ):
        dx = x - cx
        dy = t - cy
        a = 0.4 * angle * max(0.0, 1.0 - (dx * dx + dy * dy) / r**2) ** 2
        x, t = cx + dx * cos(a) - dy * sin(a), cy + dx * sin(a) + dy * cos(a)
    return x, t


def paon(m, dimension, mode, vertical=False):
    """Peignes opposés. Les bords de deux filets adjacents partagent les mêmes points, même sur la feuille recourbée."""
    w, h = dimension
    passe = BAINS[mode % len(BAINS)]
    cols, rangs = 76, 52

    def aire(a, b, c):
        k = 1 if vertical else 2
        signe = 1.0 if vertical else -1.0
        return signe * ((b[0] - a[0]) * (c[k] - a[k]) - (c[0] - a[0]) * (b[k] - a[k]))

    precedent = []
    for j in range(rangs + 1):
        v = j / rangs
        suivant = []
        for i in range(cols + 1):
            u = i / cols
            q, t = marbrer(u, v, mode)
            x = (q - 0.5) * w
            if vertical:
                suivant.append((x, -t * h, 0.015 * sin(u * 6.4 + t * 8) * sin(t * pi) + 0.067 * t**5))
            else:
                suivant.append((x, 0.001, (t - 0.5) * h))
        if precedent:
            c = passe[(j + mode + (j // 10)) % len(passe)]
            for i in range(cols):
                a, b, e, f = precedent[i], suivant[i], suivant[i + 1], precedent[i + 1]
                ton = melange(c, 0.962 + 0.053 * cos(i * 0.366 + j * 0.131))
                # Éviter les triangles retournés dans les boucles très serrées.
                if min(aire(a, b, e), aire(a, e, f)) < min(aire(a, b, f), aire(b, e, f)):
                    a, b, e, f = b, e, f, a
                if min(aire(a, b, e), aire(a, e, f)) <= 0:
                    raise ValueError(f"Remous replié dans la garde {mode} · {i},{j}")
                m.face([a, b, e], ton, ÉTOFFE)
                m.face([a, e, f], ton, ÉTOFFE)
        precedent = suivant


def cousoir(m):
    """Cinq ficelles verticales en regard des fentes du dos et une navette sur l'ais."""
    m.taille_douce((0, 0.052, 0), (1.256, 0.104, 0.699), CHENE, BOIS, coupe=0.019)
    for s in (-1, 1):
        x = 0.548 * s
        m.fut((x, 0.084, -0.014), (x, 1.103, -0.014), 0.039, 0.048, NOYER, BOIS, 11)
        for k in range(10):
            m.couronne(x, 0.718 + 0.036 * k, -0.014, 0.054, 0.021, CHENE, BOIS, 12)
        tour(
            m,
            (x, 0.823, -0.014),
            [(0, 0.079), (0.036, 0.096), (0.098, 0.071), (0.144, 0.064)],
            BRONZE,
            LAITON,
            10,
            boucher=True,
        )
    m.taille_douce((0, 0.761, -0.015), (1.232, 0.105, 0.114), NOYER, BOIS, coupe=0.01)
    for j in range(14):
        px = 0.004 * sin(j * 6.14)
        y = 0.106 + 0.014 * j
        m.bloc((px, y, 0.138), (0.789, 0.013, 0.284), melange(VELIN, 0.92 + 0.119 * sin(j * 2.424)), ÉTOFFE)
        m.fut((px - 0.392, y, -0.003), (px + 0.391, y, -0.003), 0.007, 0.007, VELIN, ÉTOFFE, 6)
    for i in range(-2, 3):
        x = i * 0.154
        m.couronne(x, 0.835, -0.014, 0.024, 0.054, OR, LAITON, 8)
        m.courbe(
            [
                (x, 0.152, -0.013),
                (x, 0.701, -0.017),
                (x, 0.73, 0.041),
                (x, 0.815, 0.041),
                (x, 0.817, -0.076),
                (x, 0.744, -0.078),
            ],
            0.007,
            "f0ca7d",
            ÉTOFFE,
            5,
        )
    m.courbe(
        [
            (0.131, 0.299, 0.154),
            (0.126, 0.322, 0.127),
            (0.154, 0.361, 0.073),
            (0.311, 0.402, 0.134),
            (0.504, 0.284, 0.221),
            (0.612, 0.112, 0.233),
        ],
        0.003,
        "c66832",
        ÉTOFFE,
        5,
    )
    m.fut((0.239, 0.302, 0.172), (0.364, 0.312, 0.221), 0.006, 0.002, BRONZE, LAITON, 7)


def couture(m):
    pietement(m, 3.669, 1.159, 0.874, teinte=CHENE)
    with m.repere(y=0.874):
        with m.repere(-0.382, 0, 0.112, -0.039):
            cousoir(m)
        for j, c in enumerate(BAINS[0]):
            with m.repere(0.567 + j * 0.208, 0.0, -0.17 + 0.12 * cos(j * 2.173)):
                fuseau(m, c, 0.083, 0.237 + 0.05 * cos(j * 0.57))
        with m.repere(1.152, 0, 0.311, 0.172):
            recueil(m, 0.591, 0.402, 0.077, INDIGO)
        for k in (-1, 1):
            with m.repere(-1.394, 0, 0.216 * k, 0.091 * k):
                pile(m, 4 + k)
        cierge(m, 0.426, 0.001, 0.383, h=0.291)


def encrier(m, mode):
    """Feuilles de bois de bout. Chaque couleur reçoit son bloc et ses repères de coin."""
    w = 0.674
    v = 0.481
    m.taille_douce((0, 0.026, 0), (w, 0.052, v), "473831", BOIS, coupe=0.009)
    for s in (-1, 1):
        m.bloc((0.313 * s, 0.058, 0), (0.016, 0.017, 0.444), CHENE, BOIS)
        m.bloc((0, 0.058, 0.204 * s), (0.609, 0.017, 0.017), CHENE, BOIS)
    ton = (INDIGO, SANG, SEVE)[mode]
    # Soleil, pignons et barques, reportés en miroir par rapport au tirage.
    if mode == 0:
        m.couronne(0.121, 0.063, -0.082, 0.071, 0.021, ton, BOIS, 20)
        for j in range(6):
            m.bloc((-0.116, 0.063, -0.15 + 0.026 * j), (0.206 + 0.063 * cos(j * 3), 0.019, 0.011), ton, BOIS)
    elif mode == 1:
        for i in range(3):
            x = 0.161 * (i - 1)
            m.bloc((x, 0.061, 0.041), (0.093, 0.016, 0.111), ton, BOIS)
            m.face([(x - 0.071, 0.071, -0.011), (x, 0.071, -0.087), (x + 0.071, 0.071, -0.011)], ton, BOIS)
    else:
        for i in range(4):
            m.bloc(
                (0.065 * cos(i * 4.77), 0.064, 0.111 + i * 0.021),
                (0.39 + 0.11 * sin(i * 3), 0.023, 0.014),
                ton,
                BOIS,
            )
    for i in range(6):
        m.fut(
            (-0.283, 0.059, 0.181 - 0.055 * i), (-0.21, 0.059, 0.137 - 0.052 * i), 0.007, 0.006, NOYER, BOIS, 5
        )


def tirage(m):
    pietement(m, 2.669, 1.084, 0.841, CHENE)
    with m.repere(y=0.841):
        for i in range(3):
            with m.repere((i - 1) * 0.817, 0.0, 0.222, 0.087 * sin(i * 3.399)):
                encrier(m, i)
            with m.repere((i - 1) * 0.817 - 0.146, 0, -0.262):
                teinture(m, (INDIGO, SANG, SEVE)[i])
            m.fut(
                ((i - 1) * 0.817 + 0.173, 0.041, -0.392),
                ((i - 1) * 0.817 + 0.211, 0.041, -0.117),
                0.022,
                0.016,
                CHENE,
                BOIS,
                8,
            )
            m.fut(
                ((i - 1) * 0.817 + 0.211, 0.041, -0.117),
                ((i - 1) * 0.817 + 0.219, 0.041, -0.063),
                0.041,
                0.033,
                (INDIGO, SANG, SEVE)[i],
                ÉTOFFE,
                8,
            )


def estampe(m, mode):
    """Paysage en trois passages de couleur. Les essais, le ciel et les maisons se succèdent le long du fil."""
    m.bloc((0, -0.247, 0), (0.652, 0.489, 0.011), VELIN, ÉTOFFE)
    for s in (-1, 1):
        m.bloc((0.291 * s, -0.257, 0.007), (0.006, 0.403, 0.005), INDIGO, ÉTOFFE)
        m.bloc((0, -0.257 + s * 0.201, 0.007), (0.589, 0.006, 0.005), INDIGO, ÉTOFFE)
    m.disque(-0.121, -0.156, 0.009, 0.071, INDIGO, ÉTOFFE, n=22, h=0.006)
    for j in range(6):
        m.bloc((0.116, -0.098 - 0.026 * j, 0.008), (0.206 + 0.063 * cos(j * 3), 0.011, 0.005), INDIGO, ÉTOFFE)
    if mode:
        for i in range(3):
            x = 0.161 * (i - 1)
            m.bloc((x, -0.283, 0.014), (0.093, 0.111, 0.007), SANG, ÉTOFFE)
            m.face([(x - 0.071, -0.226, 0.017), (x, -0.15, 0.017), (x + 0.071, -0.226, 0.017)], SANG, ÉTOFFE)
            m.bloc((x, -0.304, 0.019), (0.035, 0.068, 0.005), VELIN, ÉTOFFE)
    if mode > 1:
        for i in range(4):
            m.bloc(
                (0.065 * cos(i * 4.77), -0.371 - i * 0.021, 0.015),
                (0.39 + 0.11 * sin(i * 3), 0.014, 0.006),
                SEVE,
                ÉTOFFE,
            )


def sechage(m, marbre=False):
    for i in range(20):
        u = (i - 10) * 0.171
        v = (i - 9) * 0.171

        def fil(t):
            return t, -0.079 + 0.026 * t * t, 0

        m.fut(fil(u), fil(v), 0.008, 0.008, BRONZE, LAITON, 6)
    for i in range(4):
        x = (i - 1.5) * 0.81
        y = -0.079 + 0.026 * x * x
        with m.repere(x, y, 0, 0.038 * sin(i * 0.69)):
            if marbre:
                paon(m, (0.693, 0.534), i % 3, True)
            else:
                estampe(m, min(i, 2))
            for s in (-1, 1):
                m.taille_douce((0.243 * s, 0.012, 0), (0.034, 0.118, 0.049), CHENE, BOIS, coupe=0.005)
                m.disque(0.243 * s, 0.0, 0.03, 0.011, OR, LAITON, 8, 0.014)


def bain(m):
    """Bac à marbrer et peigne de laiton. Les gardes sont suspendues au-dessus du poste."""
    pietement(m, 3.04, 1.22, 0.816)
    with m.repere(0.0, 0.816, 0.0):
        with m.repere(-0.397, 0, 0):
            for s in (-1, 1):
                m.bloc((0.959 * s, 0.119, 0), (0.081, 0.237, 1.111), CHENE, BOIS)
                m.bloc((0, 0.12, 0.531 * s), (1.871, 0.239, 0.063), CHENE, BOIS)
                m.bloc((0, 0.193, 0.569 * s), (1.931, 0.047, 0.021), BRONZE, LAITON)
            with m.repere(y=0.164):
                paon(m, (1.839, 1.003), 2)
            with m.repere(x=0.461, y=0.311, z=0, a=0.131):
                m.taille_douce((0, 0, 0), (0.074, 0.056, 1.193), BRONZE, LAITON, coupe=0.009)
                for i in range(24):
                    m.fut(
                        (0, -0.019, (i - 11.5) * 0.041),
                        (0, -0.168, (i - 11.5) * 0.041),
                        0.006,
                        0.004,
                        OR,
                        LAITON,
                        6,
                    )
                m.bloc((0, 0.071, 0), (0.057, 0.133, 0.322), CHENE, BOIS)
        for j, c in enumerate(BAINS[2]):
            with m.repere(0.882 + 0.311 * (j % 2), 0, (j // 2 - 1) * 0.293):
                teinture(m, c)


def cartonnier(m, j):
    """Tranches et coiffes à portée de main. Un tiroir entrouvert montre les échantillons de cuir."""
    c = (SEVE, SANG, INDIGO)[j]
    m.bloc((0, 1.229, -0.16), (1.593, 2.426, 0.078), NOYER, BOIS)
    for k in (-1, 1):
        m.taille_douce((k * 0.797, 1.236, 0), (0.125, 2.46, 0.538), CHENE, BOIS, coupe=0.012)
        for t in (0.096, 2.241, 2.369):
            m.bloc((k * 0.797, t, 0), (0.164, 0.052, 0.569), BRONZE, LAITON)
        for i in range(3):
            z = 0.113 if i == 2 and k == -1 else 0
            m.taille_douce(
                (k * 0.372, 0.179 + i * 0.266, 0.067 + z), (0.706, 0.248, 0.433), c, BOIS, coupe=0.012
            )
            m.bloc((k * 0.372, 0.179 + i * 0.266, 0.283 + z), (0.457, 0.123, 0.023), NOYER, BOIS)
            m.disque(k * 0.372, 0.179 + i * 0.266, 0.329 + z, 0.038, OR, LAITON, 10, 0.061)
    for i in range(4):
        y = 0.842 + i * 0.473
        m.bloc((0, y, 0), (1.581, 0.066, 0.512), NOYER, BOIS)
        m.bloc((0, y, 0.251), (1.52, 0.026, 0.032), BRONZE, LAITON)
        if i < 3:
            rangee(m, 1.389, y + 0.033, 0.418, 3 * j + i, c)
    m.taille_douce((0, 2.435, 0), (1.795, 0.131, 0.624), CHENE, BOIS, coupe=0.024)
    m.bloc((0, 2.513, 0), (1.744, 0.044, 0.573), NOYER, BOIS)
    for k in (-1, 1):
        with m.repere(k * 0.408, 0.796, 0.301):
            m.bloc((0, 0, 0), (0.529, 0.106, 0.017), VELIN, ÉTOFFE)
            for i in range(6):
                m.bloc(((i - 2.5) * 0.064, 0, 0.014), (0.031, 0.047 * sin(i * 1.738) + 0.058, 0.01), c, ÉMAIL)


def comptoir_cuir(m):
    comptoir(m, 3.713, haut=0.974, caissons=5, teinte=SEVE)
    with m.repere(y=0.976):
        with m.repere(-1.327, 0, -0.041):
            pile(m, 4)
        with m.repere(-0.37, 0, 0.029, 0.083):
            parchemin(m, 0, 0, 0, 0.741, 0.503, teinte=SANG, enluminure=True)
        for i in range(4):
            with m.repere(0.487 + i * 0.324, 0.0, 0.173 + 0.059 * cos(i * 3.497), -0.11):
                recueil(m, 0.281, 0.384, 0.063, (SEVE, SANG, INDIGO, LAQUE)[i])
        cierge(m, 1.483, 0, -0.237, 0.251)
        cierge(m, 0.411, 0, -0.262, 0.341)


def sous_presse(m):
    pietement(m, 2.623, 1.017, 0.811)
    with m.repere(y=0.812):
        presse(m)
        for k in (-1, 1):
            with m.repere(k * 1.072, 0.0, -0.139, 0.063):
                recueil(m, 0.404, 0.521, 0.098, LAQUE)
                with m.repere(0.019, 0.098, 0.017, 0.041):
                    recueil(m, 0.377, 0.483, 0.077, INDIGO)


def dorure(m):
    pietement(m, 2.922, 1.098, 0.871)
    with m.repere(y=0.876):
        fers(m, 1.412)
        with m.repere(0.971, 0, 0.058, 0.067):
            pile(m, 6, 2)
        with m.repere(-1.061, 0, 0.118, -0.219):
            recueil(m, 0.456, 0.612, 0.092, SANG)
        for j in range(3):
            with m.repere(-0.23 - 0.218 * j, 0.0, 0.283):
                m.bloc((0, 0.027, 0), (0.198, 0.054, 0.184), LAQUE, BOIS)
                m.bloc((0, 0.058, 0), (0.159, 0.019, 0.157), OR, LAITON)
        cierge(m, -1.198, 0.001, -0.327, 0.389)


def vitrine(m, teinte):
    """Livre d'apparat à plat, charnières et entrelacs relevés au cuivre."""
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.36),
            (0.045, 0.382),
            (0.117, 0.306),
            (0.167, 0.216),
            (0.221, 0.253),
            (0.447, 0.127),
            (0.524, 0.078),
            (0.601, 0.139),
            (0.753, 0.112),
            (0.786, 0.186),
            (0.841, 0.194),
            (0.911, 0.278),
        ],
        NOYER,
        BOIS,
        14,
        boucher=True,
    )
    for t, r in ((0.179, 0.241), (0.471, 0.118), (0.798, 0.203)):
        cercle(m, (0, t, 0), r, 0.022, BRONZE, LAITON, 21, frontal=False)
    m.taille_douce((0, 0.948, 0), (0.845, 0.072, 0.781), CHENE, BOIS, coupe=0.026)
    with m.repere(y=0.989, a=-0.091):
        recueil(m, 0.55, 0.633, 0.155, teinte)
        for k in (-1, 1):
            for j in (-1, 1):
                m.couronne(0.196 * k, 0.159, 0.246 * j, 0.041, 0.013, BRONZE, LAITON, 9)
                m.boule((0.196 * k, 0.166, 0.246 * j), (0.027, 0.016, 0.027), SEVE, ÉMAIL, 8, 4)
            m.bloc((0.269, 0.104, 0.188 * k), (0.067, 0.126, 0.069), OR, LAITON)
        for i in range(10):
            t = tau * i / 10
            cercle(
                m, (0.061 * cos(t), 0.164, 0.061 * sin(t)), 0.073, 0.005, OR, LAITON, 19, frontal=False, pans=5
            )
        m.boule((0, 0.169, 0), (0.046, 0.025, 0.077), "59a693", ÉMAIL, 13, 6)


def portants(m, marbre=False):
    for k in (-1, 1):
        m.bloc((k * 1.748, 1.509, 0), (0.094, 3.018, 0.113), CHENE, BOIS)
        m.bloc((k * 1.748, 2.711, 0), (0.161, 0.144, 0.171), BRONZE, LAITON)
        m.bloc((k * 1.748, 0.052, 0), (0.176, 0.104, 0.592), NOYER, BOIS)
        for j in (-1, 1):
            m.poutre((k * 1.748, 0.056, j * 0.246), (k * 1.748, 0.521, 0.0), 0.052, NOYER, BOIS)
    m.bloc((0, 2.936, 0), (3.735, 0.151, 0.166), NOYER, BOIS)
    with m.repere(y=2.791):
        sechage(m, marbre)


def charpente(s):
    d, h = s.d, s.etage
    m = d.lot("PorteFolio", "Charpente")
    for y, ton, z in [(0.0, "c58d62", -3.382), (h, "9d755b", -3.535)]:
        mur(
            d,
            -2.729,
            -3.872,
            7.371,
            3.299 if y == 0 else 3.529,
            y=y,
            a=-pi * 0.5,
            baies=[huis(-3.872 - z, 1.738, 2.433)],
            ton=ton,
            ep=0.243,
            cloison=True,
        )
        for k in (-1, 1):
            with m.repere(-2.729 + k * 0.162, y + 2.886, z, -pi * 0.5 * k):
                astre(m, 0.198, OR, n=7)
    for x, z in [(1.812, -2.181), (6.519, -2.187)]:
        for i, (y, v) in enumerate([(0.0, 3.221), (h, 3.467)]):
            d.pilier(x, z, 0.136, v, y=y)
            with m.repere(x, y, z):
                tour(
                    m,
                    (0, 0, 0),
                    [
                        (0, 0.187),
                        (0.119, 0.186),
                        (0.361, 0.147),
                        (0.419, 0.161),
                        (0.519, 0.126),
                        (v - 0.681, 0.116),
                        (v - 0.622, 0.179),
                        (v - 0.454, 0.129),
                        (v - 0.206, 0.194),
                        (v, 0.216),
                    ],
                    NOYER,
                    BOIS,
                    10,
                )
                for t, r in [(0.196, 0.18), (0.461, 0.148), (v - 0.624, 0.173)]:
                    cercle(m, (0, t, 0), r, 0.022, BRONZE, LAITON, 16, frontal=False)
                for k in (-1, 1):
                    m.poutre((0, v - 0.871, 0), (k * 0.823, v - 0.151, 0), 0.094, CHENE, BOIS)
                    m.poutre((0, v - 0.926, 0), (0, v - 0.11, k * 0.716), 0.086, CHENE, BOIS)
    for y in (3.004, 6.638):
        m.bloc((3.157, y, -2.182), (11.388, 0.156, 0.132), NOYER, BOIS)
    for y in (0.0, h):
        # Décor peint à la colle, alternant palmettes et losanges sur l'aile en retour.
        with m.repere(-6.984, y + 2.79, -3.875, -pi * 0.5):
            for k in (-1, 1):
                m.bloc((0, k * 0.133, 0), (7.22, 0.037, 0.04), LAQUE, BOIS)
            for i in range(29):
                with m.repere((i - 14) * 0.242, 0, 0.006):
                    if i % 2:
                        m.face([(-0.086, 0, 0), (0, 0.109, 0), (0.086, 0, 0), (0, -0.109, 0)], SANG, ÉTOFFE)
                    else:
                        astre(m, 0.083, SEVE, n=5)


def niveaux(s):
    d, h = s.d, s.etage
    m = d.lot("Galons", "Décor")

    def poser(n, x, z, a, dim, fn, *args, haut=False):
        y = h if haut else 0.0
        installer(d, n, (x, y, z), a, dim, fn, *args)

    # Échoppe. Le fond à gauche garde le départ de l'escalier. On peut en faire le tour.
    poser("Commande", 4.211, -4.43, 0, (3.714, 1.05, 1.034), comptoir_cuir)
    poser("Cousoir", 4.156, -1.03, pi, (3.682, 1.863, 1.178), couture)
    for i, (x, z, a) in enumerate(
        [(-2.087, -1.271, -pi * 0.5), (-2.111, -6.192, -pi * 0.5), (8.542, -3.834, pi * 0.5)]
    ):
        poser("Cartonnier" + str(i), x, z, a, (1.762, 2.426, 0.609), cartonnier, i)
    for k, (x, z) in enumerate([(7.481, -1.386), (7.473, -5.509), (1.54, -4.457)]):
        poser("Vitrine" + str(k), x, z, 0.21 * (1 - k), (0.85, 1.147, 0.793), vitrine, (SEVE, SANG, INDIGO)[k])
        suspension(d, x, z, 2.372, 3.127, taille=0.38, niveau=1.139, rayon=3.463)
    for x, z, k in [(8.284, -6.82, 1), (8.328, -0.954, 2), (-1.671, -4.671, 3)]:
        pot(d, x, z, choix=k)
    carpette(m, 4.274, 0.009, -2.962, 7.53, 1.393, SEVE, "edc776")
    carpette(m, -0.245, 0.011, -4.023, 1.451, 6.404, INDIGO, "d4ab58")
    # Les trois pierres du tirage et les quatre essais en remontant le long de la corde.
    poser("Plaques", -6.431, -3.777, -pi * 0.5, (2.671, 1.126, 1.121), tirage)
    d.serie("PortiqueEstampes", (-6.631, 0, -3.777), -pi * 0.5, portants)
    for z in (-5.531, -2.032):
        d.bloc((-6.622, 1.48, z), (0.596, 2.972, 0.174))
    poser("Tabouret", -6.22, -1.376, 0.318, (0.513, 0.779, 0.513), tabouret)
    poser("Cartonnier0", -3.262, -1.442, pi * 0.5, (1.762, 2.426, 0.609), cartonnier, 0)
    poser("Tirages", -3.631, -6.764, 0.0, (1.174, 0.578, 0.665), coffre, 1.174, 0.578, 0.665)
    d.serie("Livres", (-3.551, 0.581, -6.683), 0.219, pile, 4)
    d.serie("Pot", (-3.967, 0.582, -6.751), 0.0, teinture, SEVE)
    for x, z, k in [(-6.517, -6.804, 1), (-3.448, -5.392, 2)]:
        pot(d, x, z, choix=k)
    carpette(m, -4.627, 0.008, -3.932, 1.631, 5.787, LAQUE, "ecc583")
    # Deux épreuves dans un cadre de noyer au-dessus de la caisse des tirages.
    with m.repere(-2.907, 1.975, -5.978, pi * 0.5):
        m.taille_douce((0, 0, 0.0), (1.794, 0.853, 0.093), NOYER, BOIS, coupe=0.023)
        m.bloc((0, 0, 0.057), (1.622, 0.708, 0.024), SANG, ÉTOFFE)
        for i in range(2):
            with m.repere(-0.379 + 0.758 * i, 0.236, 0.078):
                estampe(m, 1 + i)
    for x, z, w in ((8.917, -3.872, 7.171),):
        with m.repere(x, 0, z, pi * 0.5):
            for y in (2.736, 6.51):
                m.taille_douce((0, y, 0.041), (w, 0.074, 0.083), NOYER, BOIS, coupe=0.012)
                for i in range(23):
                    u = (i - 11) * w / 23
                    m.disque(u, y, 0.09, 0.024, OR, LAITON, 8, 0.014)
    # Pièce haute sous le pignon. La presse reçoit les piles montées de la salle basse.
    poser("Presse", -6.353, -4.018, -pi * 0.5, (2.629, 2.387, 1.073), sous_presse, haut=True)
    poser("Piles", -4.432, -6.713, 0, (2.621, 0.72, 0.722), coffre, 2.621, 0.72, 0.722, haut=True)
    for i in range(4):
        d.serie(
            "Impressions" + str(i), (-5.362 + i * 0.624, h + 0.724, -6.695), 0.179 * cos(i * 2), pile, 3 + i, i
        )
    poser("Canne", -4.552, -1.176, pi, (0.919, 1.163, 0.923), fauteuil, "a75032", haut=True)
    pot(d, -3.544, -1.059, y=h, choix=0)
    with m.repere(-2.917, h + 1.692, -5.951, pi * 0.5):
        marqueterie(m, 1.799, 0.99, "768b90", "ffd896", "977042", "56422f")
    with m.repere(-2.913, h + 1.636, -1.491, pi * 0.5):
        marqueterie(m, 1.642, 1.092, "647799", "ffba75", "5f5557", "295755", clocher=False)
    carpette(m, -4.622, h + 0.016, -3.956, 1.988, 3.477, SANG, "ecc583")
    # Grands jours du relieur. D'un bout à l'autre, bain, feuille, or, présentation.
    poser("Peignes", 4.196, -1.353, pi, (3.057, 1.262, 1.232), bain, haut=True)
    d.serie("PortiqueMarbre", (4.213, h, -0.991), pi, portants, True)
    for x in (2.471, 5.957):
        d.bloc((x, h + 1.497, -0.996), (0.188, 2.994, 0.602))
    poser("Dorure", 8.079, -3.51, pi * 0.5, (2.925, 1.567, 1.123), dorure, haut=True)
    poser("Tabouret", 7.967, -5.525, 0.371, (0.51, 0.786, 0.51), tabouret, haut=True)
    poser("Tabouret", 1.034, -1.374, -0.584, (0.51, 0.786, 0.51), tabouret, haut=True)
    poser("Vitrine0", 0.062, -3.747, 0.378, (0.867, 1.141, 0.864), vitrine, SEVE, haut=True)
    poser("Cartonnier1", -0.691, -7.007, 0, (1.762, 2.426, 0.609), cartonnier, 1, haut=True)
    poser("Cartonnier0", -1.976, -1.351, -pi * 0.5, (1.762, 2.426, 0.609), cartonnier, 0, haut=True)
    pot(d, 8.149, -1.077, y=h, choix=0)
    pot(d, -1.914, -6.349, y=h, choix=3)
    carpette(m, 3.691, h + 0.012, -3.873, 6.337, 2.154, INDIGO, "be984e")
    for x, z in [
        (-5.361, -3.479),
        (-4.426, -5.872),
        (-4.244, -1.552),
        (0.223, -2.656),
        (3.583, -2.707),
        (5.604, -4.341),
        (7.651, -3.318),
    ]:
        suspension(d, x, z, 2.553, 3.076, taille=0.421, teinte="ffca86", niveau=1.512, rayon=4.621)
        suspension(
            d, x - 0.114, z - 0.033, h + 2.581, 6.756, taille=0.471, teinte="ffd698", niveau=1.642, rayon=5.163
        )
    for x, z in ((7.423, -6.599), (0.467, -5.657), (-6.337, -4.023), (5.203, -0.945), (-4.994, -0.878)):
        for y in (0.0, h):
            d.lumiere((x, y + 1.946, z), "b3d5d9", 4.422, 1.067)
    d.repere("Cousoir", 4.287, -2.277)
    d.repere("Estampes", -5.195, -3.484)
    d.repere("Registres", 7.334, -3.503)
    d.repere("Gardes", 4.02, -2.765, h)
    d.repere("Presse", -4.723, -4.018, h)
    d.repere("Fers", 6.942, -3.674, h)


def cadres(s):
    s.vue("comptoir", -0.476, -1.781, (4.886, 1.185, -3.689))
    s.vue("etabli", 2.937, -2.986, (4.241, 1.239, -1.153), 65)
    s.vue("cousoir", 4.419, -2.196, (4.531, 1.27, -1.041), 57)
    s.vue("comptes", 6.547, -2.654, (3.261, 1.166, -4.558), 61)
    s.vue("vitrine", 6.379, -1.246, (7.577, 1.02, -1.354), 53)
    s.vue("livres", 6.521, -3.396, (8.631, 1.364, -3.683), 60)
    s.vue("estampes", -3.529, -3.458, (-6.346, 1.762, -3.667), 61)
    s.vue("matrices", -5.136, -3.179, (-6.416, 0.861, -3.749), 60)
    s.vue("cour", -4.695, -1.428, (-5.227, 1.431, -7.615), 65)
    s.vue("salle", 7.264, -6.715, (2.447, 4.741, -1.312), 65, haut=True)
    s.vue("marbre", 2.932, -4.373, (4.524, 5.037, -1.154), 59, haut=True)
    s.vue("cuve", 4.541, -2.646, (4.619, 4.396, -1.231), 49, haut=True)
    s.vue("presse", -4.329, -3.781, (-6.278, 5.007, -4.102), 63, haut=True)
    s.vue("pignon", -5.437, -5.666, (-3.461, 4.569, -1.036), 67, haut=True)
    s.vue("fers", 6.864, -4.253, (8.179, 4.423, -3.263), 59, haut=True)
    s.vue("file", 6.564, -3.234, (-1.845, 4.661, -4.665), 70, haut=True)
    s.vue("fontaine", 7.046, -2.293, (13.531, 1.926, 24.123), 36, haut=True)
    # Se placer dans l'embrasure, entre le fauteuil et la presse. Les voiles passent au-dessus de la rive.
    s.vue("moulin", -6.306, -1.785, (-13.469, 7.351, 1.275), 41, haut=True)
    s.vue("ruelle", -6.299, -2.035, (-13.469, 4.963, 2.555), 45, haut=True)


def construire(cle):
    s = Logis(cle)
    s.planchers(teinte="6c452d")
    charpente(s)
    niveaux(s)
    cadres(s)
    return s.d
