"""Pierre déchaussée et outillage de bois de la ruelle. Aucune clôture au parvis bas."""

from math import cos, sin, tau
from maillage import BOIS, BLOC, GRÈS, FER, LAITON, melange
from bati_formes import CHENE, CHATAIGNE, NOYER, FER_NOIR, ASSISE, BRONZE
from bati_bourgs import carafe
from bati_relief import anneau, cabochon, chanfrein

BASALTE = "71685e"
SEC = "a49a87"
ROUILLE = "82533c"
CORDE = "baa277"


def moellon(m, a, b, y, d, h, ton):
    """Les arêtes suivent la pente de la ruelle. Les tailles diffèrent en tête et en queue."""
    x = (a + b) / 2
    r = (b - a) / 2 - 0.004
    m.fibres((x, y, d))
    # Au fond du joint, une pierre plus large à sa base évite la vue du ciel.
    da, db, dc, dd = (min(r * 0.61, m.r.uniform(0.018, 0.083)) for _ in range(4))
    profil = [
        (-r, -d + da),
        (-r + da, -d),
        (r - db, -d),
        (r, -d + db),
        (r, d - dc),
        (r - dc, d),
        (-r + dd, d),
        (-r, d - dd),
    ]

    def contour(retrait, haut, delta):
        return [
            (x + u * (1 - retrait / r), y + haut - 0.049 * u + delta * w, w * (1 - retrait / d))
            for u, w in profil
        ]

    pente = m.r.uniform(-0.041, 0.041)
    tranches = [contour(0.002, -h, 0.017), contour(0, h - 0.049, pente), contour(0.029, h, pente)]
    for j in range(len(profil)):
        k = (j + 1) % len(profil)
        for i, (l1, l2) in enumerate(zip(tranches, tranches[1:])):
            m.face([l1[k], l1[j], l2[j], l2[k]], melange(ton, 1.128 if i else 0.927), GRÈS)
    m.face(tranches[-1][::-1], ton, GRÈS)
    m.face(tranches[0], melange(ton, 0.738), GRÈS)


def muret(m):
    """Le profil décroît vers la falaise, même au changement de niveau de détail."""
    n = int(m.code[-1])
    h = [0.891, 0.37, 0.802, 0.581][n]
    m.poutre((-1.609, h * 0.5 - 0.332, 0), (1.609, h * 0.5 - 0.493, 0), h + 0.513, BASALTE, BLOC, 0.501)
    if n == 1:
        for i in (-1, 1):
            chanfrein(m, (1.344 * i, 0.461 - i * 0.067, 0), (0.203, 1.412, 0.231), NOYER, BOIS, 1, 0.038)
            if m.lisible:
                for y in (0.478, 1.083):
                    chanfrein(m, (1.344 * i, y - i * 0.067, 0), (0.231, 0.078, 0.256), FER_NOIR, FER, 1, 0.027)
        for y in (0.591, 0.982):
            m.poutre((-1.547, y + 0.083, -0.049), (1.572, y - 0.081, -0.049), 0.135, CHENE, BOIS)
        if m.pres:
            for i in (-1, 1):
                for k in (-1, 1):
                    for y in (0.594, 0.981):
                        m.disque(i * 1.347, y - i * 0.071, k * 0.126, 0.041, FER_NOIR, FER, 6, 0.081)
                        m.disque(i * 1.347, y - i * 0.071, k * 0.169, 0.023, BRONZE, LAITON, 6, 0.019)
            # Une réparation courte sur la lisse supérieure, dans l'épaisseur des deux poteaux.
            m.poutre((-0.905, 1.022, 0.025), (0.074, 0.978, 0.025), 0.113, CHATAIGNE, BOIS, 0.071)
            for x in (-0.769, -0.061):
                cabochon(m, (x, 0.981 - x * 0.051, 0.06), 0.033, FER_NOIR, FER)
    if n == 2:
        with m.repere(-1.236, 0, 0):
            m.bloc((0, 1.196, 0), (0.264, 3.319, 0.277), NOYER, BOIS)
            m.bloc((0, 0.445, 0), (0.567, 1.284, 0.614), SEC, BLOC)
            m.bloc((0, 1.081, 0), (0.632, 0.149, 0.654), ASSISE, GRÈS)
            if m.lisible:
                m.bloc((0, 2.833, 0), (0.17, 0.151, 1.483), CHENE, BOIS)
                for s in (-1, 1):
                    m.poutre((0, 2.205, s * 0.081), (0, 2.802, s * 0.493), 0.118, CHENE, BOIS)
                for y in (1.262, 2.798):
                    m.bloc((0, y, 0), (0.308, 0.144, 0.309), FER_NOIR, FER)
                m.lanterne(0, 2.283, 0.174, 1.183)
                if m.pres:
                    for j in range(3):
                        chanfrein(
                            m,
                            (0, 0.377 + 0.259 * j, 0),
                            (0.593, 0.241, 0.624),
                            melange(SEC, 0.89 + 0.118 * j),
                            GRÈS,
                            0,
                            0.056,
                        )
                    for k in (-1, 1):
                        with m.repere(a=tau * 0.25 * k):
                            for y in (1.262, 2.798):
                                cabochon(m, (0, y, 0.151), 0.059, BRONZE)
                        m.bloc((0, 2.834, 0.645 * k), (0.193, 0.189, 0.092), FER_NOIR, FER)
    if not m.lisible:
        m.bloc((0, h - 0.053, 0), (3.246, 0.143, 0.618), ASSISE, GRÈS)
        return
    # Poser les lits entre deux chaînages fixes pour éviter l'empilement
    # de petites erreurs de longueur dans les reprises très irrégulières.
    for j in range(1 if not m.pres else 4):
        k = 4 + (j + n) % 3
        bords = [-1.636] + [-1.636 + i * 3.272 / k + m.r.uniform(-0.127, 0.127) for i in range(1, k)] + [1.636]
        for a, b in zip(bords, bords[1:]):
            x = 0.5 * (a + b)
            ebreche = n == 3 and j == 0 and -0.42 < x < 0.839
            delta = -0.049 * x + m.r.uniform(-0.011, 0.012) - (0.064 if ebreche else 0)
            ton = melange(ASSISE if j == 0 else SEC, m.r.uniform(0.79, 1.172))
            y = h + delta - 0.115 - 0.233 * j
            if m.pres:
                d = m.r.uniform(0.291, 0.317) if j == 0 else m.r.uniform(0.268, 0.314)
                moellon(m, a, b, y, d, 0.079 if ebreche else 0.118, ton)
            else:
                m.bloc((x, y, 0), (b - a - 0.012, 0.216, 0.613), ton, GRÈS)


def pierres(m, x, y, z, n):
    """Petits lits de moellons, avec une légère prise sur le support."""
    for j in range(n):
        with m.repere(x + m.r.uniform(-0.06, 0.06), y + j * 0.145, z, m.r.uniform(-0.161, 0.161)):
            m.bloc(
                (0, 0.069, 0),
                (m.r.uniform(0.41, 0.686), 0.151, m.r.uniform(0.28, 0.432)),
                melange(ASSISE, m.r.uniform(0.67, 1.111)),
                GRÈS,
            )


def buches(m):
    m.bloc((0, -0.074, 0), (2.653, 0.491, 1.243), BASALTE, BLOC)
    for k in (-1, 1):
        m.bloc((1.193 * k, 0.55, 0.137), (0.137, 1.392, 0.158), NOYER, BOIS)
    if not m.lisible:
        m.bloc((0, 0.713, 0), (2.448, 1.078, 1.153), CHENE, BOIS)
        return
    for i in range(4):
        for j in range(8 - i):
            x = (j - (7 - i) * 0.5) * 0.291
            if i == 3 and j == 2:
                continue
            y = 0.284 + i * 0.248
            z = m.r.uniform(-0.057, 0.069)
            r = m.r.uniform(0.117, 0.165)
            n = m.echelle(8, 5, 4)
            m.fut(
                (x, y, -0.55),
                (x + 0.014, y + 0.008, 0.546 + z),
                r,
                r * 0.933,
                melange(NOYER, m.r.uniform(0.683, 1.226)),
                BOIS,
                n,
            )
            for s in (-1, 1):
                m.disque(x, y, -0.556 if s < 0 else 0.553 + z, r * 0.803, CHATAIGNE, BOIS, n, 0.027)
    if m.pres:
        for i in (-1, 1):
            m.poutre((i * 1.214, 0.196, -0.551), (i * 1.222, 1.228, 0.137), 0.063, FER_NOIR, FER)
            m.poutre((i * 1.214, 0.197, 0.548), (i * 1.222, 1.228, 0.137), 0.063, FER_NOIR, FER)


def roue(m):
    m.disque(0, 0, 0, 0.137, CHATAIGNE, BOIS, 10, 0.288)
    if not m.lisible:
        m.disque(0, 0, 0, 0.646, NOYER, BOIS, 12, 0.104)
        return
    n = m.echelle(24, 16, 9)
    for j in range(n):
        a, b = tau * j / n, tau * (j + 1) / n
        x, y = 0.557 * cos(a), 0.557 * sin(a)
        u, v = 0.557 * cos(b), 0.557 * sin(b)
        m.poutre((x, y, 0), (u, v, 0), 0.119, CHENE, BOIS)
        if not j % 2:
            m.poutre((0, 0, 0), (x, y, 0), 0.052, CHATAIGNE, BOIS)
    anneau(m, (0, 0, 0), 0.646, 0.061, 0.128, FER_NOIR, FER, n, True)
    m.disque(0, 0, 0, 0.063, FER_NOIR, FER, 8, 0.343)
    if m.pres:
        m.disque(0, 0, 0, 0.039, BRONZE, LAITON, 6, 0.369)


def tombereau(m):
    """Une paire de roues sur le même essieu et des pierres de reprise.

    Le dévers de l'essieu et le diamètre du bandage restent identiques aux trois
    niveaux pour asseoir les deux roues aux deux adresses de la rue en pente.
    """
    m.bloc((-0.277, 0.759, 0), (2.329, 0.162, 1.423), NOYER, BOIS)
    m.poutre((-0.363, 0.636, -1.114), (-0.363, 0.54, 1.114), 0.182, FER_NOIR, FER, 0.161)
    for k in (-1, 1):
        m.bloc((-0.363, 0.656, 0.602 * k), (0.244, 0.199, 0.17), NOYER, BOIS)
        with m.repere(-0.363, 0.588 - 0.04 * k, k * 0.934):
            roue(m)
        m.poutre((0.679, 0.683, k * 0.528), (2.376, 0.55, k * 0.497), 0.143, NOYER, BOIS)
        m.bloc((1.988, 0.146, k * 0.499), (0.163, 0.809, 0.137), CHENE, BOIS)
        for j in range(3):
            y = 0.926 + j * 0.173
            m.bloc(
                (-0.259, y, k * (0.679 + j * 0.037)),
                (2.538, 0.152, 0.094),
                melange(CHENE, 0.89 + j * 0.136),
                BOIS,
            )
            if k < 0 or j < 2:
                m.bloc((-0.271 + k * 1.174, y, 0), (0.084, 0.151, 1.379 + j * 0.076), CHATAIGNE, BOIS)
        if m.lisible:
            for s in (-1, 1):
                m.poutre(
                    (-0.274 + s * 0.992, 0.687, k * 0.699),
                    (-0.274 + s * 0.992, 1.433, k * 0.845),
                    0.113,
                    NOYER,
                    BOIS,
                )
                for j in range(3):
                    m.disque(
                        -0.274 + s * 0.992,
                        0.926 + j * 0.173,
                        k * (0.802 + j * 0.031),
                        0.034,
                        BRONZE,
                        LAITON,
                        7,
                        0.065,
                    )
    if m.lisible:
        for x, z, n in [(-0.981, 0.274, 4), (-0.211, 0.113, 2), (0.423, -0.149, 4), (-0.987, -0.212, 3)]:
            pierres(m, x, 0.846, z, n)


def etabli(m):
    """Établi à deux tréteaux, maillet, gobelet et plateau de pierres."""
    m.bloc((0, 0.813, 0), (2.964, 0.169, 1.238), CHENE, BOIS)
    for s in (-1, 1):
        m.bloc((s * 1.14, 0.729, 0), (0.206, 0.168, 1.399), NOYER, BOIS)
        for k in (-1, 1):
            m.poutre((s * 1.14, -0.38, k * 0.719), (s * 1.14, 0.758, k * 0.224), 0.172, NOYER, BOIS)
        m.bloc((0, 0.344, s * 0.481), (2.751, 0.135, 0.099), CHATAIGNE, BOIS)
    if not m.lisible:
        return
    for i in range(5):
        m.bloc((0, 0.906, (i - 2) * 0.253), (2.98, 0.036, 0.246), melange(CHENE, 0.867 + 0.064 * i), BOIS)
    pierres(m, -1.053, 0.925, 0.145, 2)
    pierres(m, -0.426, 0.925, -0.256, 1)
    if m.pres:
        carafe(m, 1.155, 0.923, -0.308, 0.728, "774d34")
        with m.repere(0.412, 0.931, 0.119, 0.422):
            m.bloc((0, 0.068, 0.011), (0.862, 0.066, 0.074), CHATAIGNE, BOIS)
            m.bloc((0.297, 0.106, 0), (0.192, 0.211, 0.366), NOYER, BOIS)
            m.bloc((0.297, 0.104, 0), (0.218, 0.239, 0.131), FER_NOIR, FER)
        m.poutre((-1.534, 0.429, 0.31), (-1.414, 1.135, 0.137), 0.091, CHATAIGNE, BOIS)
        m.bloc((-1.428, 1.157, 0.143), (0.118, 0.131, 0.362), FER_NOIR, FER)


def treuil(m):
    """Margelle bouchée sous quatre pans usés. Le seau pend au bout du guindeau."""
    n = m.echelle(20, 14, 9)
    m.couronne(0, 0.121, 0, 1.701, 1.152, BASALTE, BLOC, n)
    m.couronne(0, 0.698, 0, 1.355, 0.041, "342b2a", BOIS, n)
    for j in range(n):
        a = tau * j / n
        with m.repere(1.48 * sin(a), 0.798, 1.48 * cos(a), -a):
            m.bloc(
                (0, 0, 0),
                (tau * 1.524 / n - 0.013, 0.203, 0.602),
                melange(SEC, 0.89 + 0.18 * sin(76.93 * j)),
                GRÈS,
            )
            if m.pres:
                for i in range(3):
                    m.bloc(
                        (0.083 * (i % 2), -0.216 - i * 0.27, 0.123),
                        (tau * 1.603 / n - 0.016, 0.252, 0.285),
                        melange(ASSISE, 0.853 + 0.136 * cos(8.43 * j + i)),
                        BLOC,
                    )
    m.toit(4.735, 3.078, 3.119, 1.093, "ardoise", 0.393, tuiles=False)
    m.bloc((0, 3.01, 0), (4.393, 0.29, 0.298), NOYER, BOIS)
    m.fut((-1.761, 2.557, 0), (1.949, 2.557, 0), 0.188, 0.188, CHENE, BOIS, 12)
    for k in (-1, 1):
        m.bloc((k * 1.317, 1.476, 0), (0.24, 3.421, 0.298), NOYER, BOIS)
        m.bloc((k * 1.317, 3.023, 0), (0.217, 0.193, 2.973), CHENE, BOIS)
        for s in (-1, 1):
            m.poutre((k * 1.317, 2.196, 0), (k * 1.317, 3.062, s * 1.181), 0.152, CHENE)
        if m.lisible:
            m.bloc((k * 1.317, 0.977, 0), (0.445, 0.386, 0.522), SEC, GRÈS)
            m.bloc((k * 1.317, 2.61, 0), (0.291, 0.331, 0.321), FER_NOIR, FER)
            m.poutre((k * 1.317, 2.304, 0.193), (k * 0.697, 2.98, 0.193), 0.133, NOYER)
    if not m.lisible:
        return
    for j in range(9):
        x = -0.647 + j * 0.073
        m.fut((x, 2.557, 0), (x + 0.067, 2.557, 0), 0.231, 0.231, CORDE, BOIS, 11)
    m.fut((-0.244, 1.768, 0.238), (-0.244, 2.574, 0.21), 0.029, 0.026, CORDE, BOIS, 6)
    m.fut((-0.244, 1.171, 0.239), (-0.244, 1.644, 0.239), 0.168, 0.233, CHENE, BOIS, 10, nuance=0.151)
    for y, r in [(1.224, 0.184), (1.591, 0.245)]:
        m.couronne(-0.244, y, 0.239, r, 0.041, FER_NOIR, FER, 10)
    m.arc(-0.244, 1.615, 0.239, 0.226, 0.03, 0.046, ROUILLE, FER, 0.813, 9)
    m.poutre((1.836, 2.557, 0), (1.836, 2.094, -0.364), 0.107, FER_NOIR, FER)
    m.bloc((2.021, 2.092, -0.364), (0.549, 0.116, 0.106), CHENE, BOIS)
    if m.pres:
        for k in (-1, 1):
            for j in range(8):
                m.bloc(((j - 3.5) * 0.561, 3.073, k * 1.28), (0.111, 0.198, 0.437), NOYER, BOIS)
        m.lanterne(-1.317, 2.274, 0.303, 0.872)


def accessoire(m):
    if m.code.startswith("MuretSec"):
        muret(m)
    elif m.code == "Buches":
        buches(m)
    elif m.code == "Tombereau":
        tombereau(m)
    elif m.code == "Etabli":
        etabli(m)
    else:
        treuil(m)
