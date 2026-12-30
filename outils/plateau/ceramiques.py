"""Objets tournés. Un profil complet conserve pied, panse, lèvre et cavité à hauteur d'œil."""

from math import sin, cos, tau
from maillage import BOIS, LAITON, ÉMAIL, TERRE, BLOC, GRÈS, FEU
from profils import tour, cercle
from mobilier_interieur import CHENE, NOYER, BRONZE, OR

ARGILE = "b76948"
BLANC = "efdbb2"
JADE = "388479"
INDIGO = "2e5174"
PRUNE = "943c48"
OCRE = "c97933"
POTS = (INDIGO, PRUNE, JADE, OCRE, "797e55", "6f597b", BLANC)
# Hauteur et rayon, en fractions de la hauteur.
PANSES = (
    (
        (0, 0.202),
        (0.029, 0.229),
        (0.059, 0.227),
        (0.087, 0.201),
        (0.193, 0.307),
        (0.326, 0.381),
        (0.472, 0.416),
        (0.557, 0.413),
        (0.685, 0.356),
        (0.779, 0.243),
        (0.86, 0.202),
        (0.947, 0.224),
        (0.978, 0.259),
        (1, 0.254),
        (0.993, 0.212),
        (0.848, 0.169),
        (0.758, 0.209),
        (0.581, 0.354),
        (0.467, 0.376),
        (0.29, 0.326),
        (0.119, 0.159),
        (0.113, 0.023),
    ),
    (
        (0, 0.184),
        (0.037, 0.193),
        (0.073, 0.161),
        (0.191, 0.217),
        (0.411, 0.315),
        (0.527, 0.322),
        (0.607, 0.279),
        (0.673, 0.159),
        (0.759, 0.111),
        (0.914, 0.122),
        (0.957, 0.171),
        (0.989, 0.169),
        (1, 0.137),
        (0.956, 0.094),
        (0.748, 0.084),
        (0.629, 0.138),
        (0.55, 0.246),
        (0.426, 0.258),
        (0.144, 0.136),
        (0.138, 0.018),
    ),
    (
        (0, 0.223),
        (0.033, 0.267),
        (0.079, 0.247),
        (0.15, 0.239),
        (0.332, 0.278),
        (0.644, 0.362),
        (0.793, 0.413),
        (0.884, 0.458),
        (0.945, 0.478),
        (0.972, 0.501),
        (1, 0.488),
        (0.981, 0.456),
        (0.826, 0.384),
        (0.671, 0.323),
        (0.374, 0.24),
        (0.161, 0.191),
        (0.152, 0.016),
    ),
)


def profil_creux(m, h, forme, ton, *, mat=ÉMAIL, n=27):
    """Les parois repartent vers le fond avec un rayon positif. Fermer les deux faces du pied."""
    pts = PANSES[forme]
    tour(m, (0, 0, 0), [(v * h, r * h) for v, r in pts], ton, mat, n, boucher=True, nuance=0.036)
    m.couronne(0, 0.038 * h, 0, pts[0][1] * h, 0.076 * h, ton, mat, n)


def radius(pts, v):
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if a <= v <= b:
            return x + (y - x) * (v - a) / (b - a)
    raise ValueError(f"Hauteur hors profil {v}")


def jarre(m, h, forme, ton, *, decore=True, anses=False, n=27):
    pts = PANSES[forme]
    profil_creux(m, h, forme, ton, n=n, mat=ÉMAIL if decore else TERRE)
    if anses:
        for k in (-1, 1):
            m.courbe(
                [
                    (k * h * x, h * y, 0)
                    for x, y in (
                        (0.202, 0.867),
                        (0.294, 0.927),
                        (0.428, 0.915),
                        (0.508, 0.842),
                        (0.498, 0.743),
                        (0.406, 0.669),
                        (0.328, 0.643),
                    )
                ],
                [v * h for v in (0.054, 0.041, 0.046, 0.039, 0.037, 0.043, 0.062)],
                ton,
                ÉMAIL if decore else TERRE,
                10,
                lisser=True,
            )
    if not decore:
        return
    galon = INDIGO if ton == BLANC else BLANC
    grand = h > 0.917
    for v, l in ((0.034, 0.012), (0.143, 0.012), (0.177, 0.004), (0.838, 0.014), (0.876, 0.006), (0.973, 0.009)):
        r = radius(pts, v) * h
        cercle(
            m,
            (0, v * h, 0),
            r,
            h * l,
            galon if v < 0.851 else OR,
            ÉMAIL if v < 0.851 else LAITON,
            n + 1,
            frontal=False,
            pans=5,
        )

    def p(a, v, debord=0.004):
        r = h * (radius(pts, v) + debord)
        return sin(a) * r, h * v, cos(a) * r

    if grand:
        # Deux vagues en réserve autour de la terre vernissée.
        for j, k in enumerate((-1, 1)):
            for mode in (0, 1):
                q = []
                for i in range(193):
                    a = tau * i / 192
                    v = 0.503 + k * (0.191 + 0.054 * cos(a * 8) + 0.019 * mode)
                    q.append(p(a, v))
                m.courbe(
                    q,
                    h * (0.003 if mode else 0.008),
                    OR if mode else galon,
                    LAITON if mode else ÉMAIL,
                    6,
                    cap=False,
                    lisser=True,
                )
        for i in range(8):
            a = tau * i / 8
            for j in range(8):
                t = tau * j / 8
                centre = 0.503
                q = [
                    p(
                        a + 0.403 * r * cos(t) - 0.141 * f * sin(t),
                        centre + 0.159 * r * sin(t) + 0.055 * f * cos(t),
                    )
                    for r, f in (
                        (0.21, 0),
                        (0.58, -0.941),
                        (0.894, -0.441),
                        (1.021, 0),
                        (0.894, 0.441),
                        (0.58, 0.941),
                        (0.21, 0),
                    )
                ]
                m.courbe(q, 0.006 * h, galon, ÉMAIL, 6, cap=False, lisser=True)
                m.courbe(
                    [p(a + 0.367 * r * cos(t), centre + 0.143 * r * sin(t)) for r in (0.341, 0.586, 0.793)],
                    [0.005 * h, 0.023 * h, 0.004 * h],
                    OR,
                    LAITON,
                    7,
                )
            m.boule(p(a, 0.503), (0.041 * h, 0.042 * h, 0.041 * h), OR, LAITON, 10, 6)
            m.boule(p(a, 0.503, 0.031), (0.025 * h, 0.026 * h, 0.025 * h), PRUNE, ÉMAIL, 9, 6)
    else:
        for i in range(9):
            a = tau * i / 9
            q = [p(a + j * 0.196, 0.521 + 0.117 * k) for j, k in ((-1, 0), (0, 1), (1, 0), (0, -1), (-1, 0))]
            m.courbe(q, 0.009 * h, galon, ÉMAIL, 5, cap=False)


def coupe(m, r, ton, *, terre=False, n=25):
    """Coupe évasée sur un pied. La rosace et les filets suivent le creux."""
    prof = [
        (0, 0.438),
        (0.077, 0.454),
        (0.133, 0.407),
        (0.167, 0.574),
        (0.243, 0.728),
        (0.368, 0.853),
        (0.539, 0.968),
        (0.623, 1),
        (0.671, 0.993),
        (0.671, 0.933),
        (0.538, 0.893),
        (0.357, 0.762),
        (0.261, 0.582),
        (0.199, 0.314),
        (0.199, 0.017),
    ]
    tour(m, (0, 0, 0), [(v * r, x * r) for v, x in prof], ton, TERRE if terre else ÉMAIL, n, boucher=True)
    m.couronne(0, 0.031 * r, 0, 0.434 * r, 0.062 * r, ton, TERRE if terre else ÉMAIL, n)
    if terre:
        return
    cercle(m, (0, 0.63 * r, 0), r, 0.019 * r, OR, LAITON, n, frontal=False)
    cercle(m, (0, 0.326 * r, 0), 0.81 * r, 0.027 * r, BLANC if ton != BLANC else INDIGO, ÉMAIL, n, frontal=False)
    m.couronne(0, 0.201 * r, 0, 0.208 * r, 0.017 * r, OR, LAITON, 12)
    for i in range(8):
        with m.repere(a=tau * i / 8):
            m.courbe(
                [(0.14 * r, 0.213 * r, 0), (0.37 * r, 0.229 * r, 0.023 * r), (0.633 * r, 0.303 * r, 0)],
                [0.013 * r, 0.062 * r, 0.011 * r],
                INDIGO if ton == BLANC else BLANC,
                ÉMAIL,
                6,
            )


def tablette(m, w, h, etages, p=0.822):
    for k in (-1, 1):
        for j in (-1, 1):
            x = k * (w * 0.5 - 0.053)
            m.taille_douce((x, h * 0.5, j * (p * 0.5 - 0.044)), (0.087, h, 0.089), NOYER, BOIS)
        for v in (0.222, h - 0.21):
            m.bloc((x, v, 0), (0.13, 0.058, p + 0.044), BRONZE, LAITON)
        m.poutre(
            (k * (w * 0.5 - 0.054), 0.12, -p * 0.5 + 0.047), (0, h - 0.107, -p * 0.5 + 0.047), 0.041, CHENE, BOIS
        )
    for y in etages:
        m.taille_douce((0, y - 0.044, 0), (w, 0.088, p), CHENE, BOIS)
        m.bloc((0, y - 0.021, p * 0.5), (w, 0.016, 0.018), OR, LAITON)


def chariot(m):
    """Le volant, la tige et le plateau portent le même pivot."""
    m.couronne(0, 0.224, 0, 0.617, 0.131, NOYER, BOIS, 34)
    for r in (0.379, 0.533):
        cercle(m, (0, 0.288, 0), r, 0.019, BRONZE, LAITON, 33, frontal=False)
    m.couronne(0, 0.576, 0, 0.069, 0.704, BRONZE, LAITON, 15)
    m.couronne(0, 0.938, 0, 0.531, 0.079, CHENE, BOIS, 41)
    m.couronne(0, 0.923, 0, 0.538, 0.036, BRONZE, LAITON, 42)
    m.couronne(0, 0.984, 0, 0.482, 0.017, "b08a69", GRÈS, 42)
    for i in range(8):
        with m.repere(a=tau * i / 8):
            m.couronne(0, 0.998, 0.449, 0.011, 0.014, NOYER, BOIS, 7)
            m.bloc((0, 0.295, 0.286), (0.042, 0.014, 0.361), CHENE, BOIS)
    with m.repere(y=0.991):
        jarre(m, 0.654, 0, "ae5e3b", decore=False, anses=True, n=42)
        for v in (0.682, 0.718, 0.739, 0.77, 0.792, 0.819, 0.852):
            cercle(m, (0, 0.654 * v, 0), radius(PANSES[0], v) * 0.654, 0.006, "c47554", TERRE, 37, frontal=False)
        for i in range(17):
            t = i * 1.713
            r = 0.186 + 0.173 * sin(i) ** 2
            m.boule((r * sin(t), 0.007, r * cos(t)), (0.034, 0.009, 0.023), "b36041", TERRE, 8, 4)


def support(m):
    for k in (-1, 1):
        m.taille_douce((k * 0.734, 0.411, 0), (0.134, 0.821, 1.512), NOYER, BOIS)
        for z in (-0.628, 0.628):
            m.taille_douce((k * 0.704, 0.424, z), (0.278, 0.848, 0.194), CHENE, BOIS)
        m.bloc((0, 0.559, k * 0.664), (1.56, 0.087, 0.113), CHENE, BOIS)
    m.couronne(0, 0.108, 0, 0.118, 0.212, BRONZE, LAITON, 16)
    m.bloc((0, 0.774, 0), (1.463, 0.098, 0.144), CHENE, BOIS)
    m.couronne(0, 0.789, 0, 0.112, 0.166, BRONZE, LAITON, 16)


def four(m, h):
    """Four du potier. Regarder les cuissons par trois jours étroits sous les briques."""
    tour(
        m,
        (0, 0, 0),
        [
            (0, 1.186),
            (0.241, 1.216),
            (0.351, 1.142),
            (1.991, 1.08),
            (2.272, 1.036),
            (2.638, 0.785),
            (2.809, 0.49),
            (3.116, 0.43),
            (h, 0.453),
        ],
        "9d4835",
        BLOC,
        27,
        boucher=True,
        nuance=0.127,
    )
    for i in range(8):
        v = 0.447 + i * 0.247
        r = 1.179 - 0.057 * v - 0.31 * max(0.0, v - 1.947)
        cercle(m, (0, v, 0), r, 0.019, "c67a59", BLOC, 28, frontal=False)
        for j in range(22):
            with m.repere(a=(j + 0.5 * (i % 2)) * tau / 22):
                m.poutre((0, v, r), (0, v + 0.243, r - 0.019), 0.025, "c98366", BLOC)
    for v, r in ((0.347, 1.178), (1.913, 1.124), (2.286, 1.051), (2.946, 0.474)):
        cercle(m, (0, v, 0), r, 0.043, BRONZE, LAITON, 31, frontal=False)
    for k in (-1, 1):
        m.taille_douce((k * 0.689, 0.747, 1.117), (0.24, 1.186, 0.421), "b7865a", BLOC)
        m.taille_douce((k * 0.689, 1.301, 1.121), (0.332, 0.113, 0.469), BRONZE, LAITON)
    m.arc(0, 1.32, 1.134, 0.577, 0.251, 0.399, "c99763", BLOC, 0.83, 19)
    m.taille_douce((0, 0.179, 1.219), (1.87, 0.33, 0.766), "8b6555", GRÈS, coupe=0.084)
    m.taille_douce((0, 1.073, 1.153), (1.149, 1.447, 0.122), "512d21", BLOC, k=2, coupe=0.236)
    for i in range(3):
        m.taille_douce((0, 0.579 + i * 0.321, 1.243), (0.943, 0.128, 0.047), "f27824", TERRE, k=2, coupe=0.031)
        m.bloc((0, 0.578 + i * 0.321, 1.267), (0.899, 0.067, 0.039), "ffae46", FEU)
    for i in range(7):
        x = (i - 3) * 0.153
        m.poutre((x, 0.34, 1.294), (x, 1.718 - 0.101 * abs(i - 3), 1.294), 0.041, BRONZE, LAITON)
    m.disque(0.0, 1.481, 1.326, 0.173, BRONZE, LAITON, 12, 0.082)
    m.disque(0.0, 1.481, 1.38, 0.115, OR, LAITON, 8, 0.042)
    m.fut((0.377, 0.984, 1.321), (0.67, 0.984, 1.399), 0.041, 0.033, OR, LAITON, 9)
