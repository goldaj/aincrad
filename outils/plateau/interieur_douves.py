"""Des douves à la salle blanche. Terrasses, coude à droite, carrefour et retour par les mêmes marches."""

from math import cos, sin, pi, tau, sqrt
from contextlib import ExitStack

from interieurs_001_blender import Interieur, cercle, profil
from appareil_interieur import mur, opus, grille
from maillage import (
    X,
    Y,
    Z,
    V,
    PLEIN,
    FER,
    ÉMAIL,
    CHAUX,
    LAMPE,
    GRÈS,
    BLOC,
    ROC,
    SILEX,
    TERRE,
    CUIVRE,
    MOUSSE,
    melange,
)

PIED = -3.4
MILIEU = PIED - 56 * 0.17
FOND = MILIEU - 26 * 0.17
PORTE = 92.2
AXE = -120.8
LARGEUR = 8.2
CENTRE = 4.26
SOCLE = (2.36, 0.573, 1.05)
BAIE = 1.36
HAUTEUR = 2.154
CADRE = 1.67
MONTANT = 2.364
# Décalage transversal et hauteur de chaque repère, depuis l’ouverture.
BORNES = {-1: (1.134, 1.612), 1: (1.713, 1.913)}

NUIT = "242433"
BANDES = "383b4c"
ARDOISES = "484956"
CALCAIRE = "999595"
MORTIER = "2e2f42"
BLEU = "38445a"
ROUILLE = "80543b"


def escalier(d, x, z, haut, n, w, pas=0.36, *, egout=False):
    """Les rives et l'intrados suivent la pente. Les appuis sont continus."""
    o = d.lot("Escaliers")
    longueur = n * pas
    bas = haut - 0.17 * n
    milieu = (haut + bas) / 2
    zc = z - longueur / 2
    d.rampe((x, haut, z), (x, bas, z - longueur), w)
    d.piece(x, zc, w, longueur, y=milieu, sol=False)
    passage = w / 2 + (0.53 if egout else 1.845)
    toit = 4.71 if egout else 10.77
    for i in range(n):
        y = haut - 0.17 * (i + 1)
        zi = z - pas * (i + 0.5)
        ton = melange(ARDOISES, o.r.uniform(0.839, 1.166))
        o.bloc((x, y - 0.144, zi), (w, 0.288, pas + 0.008), ton, GRÈS)
        o.bloc((x, y - 0.008, zi - pas * 0.5 + 0.013), (w, 0.029, 0.042), melange(ton, 1.46), GRÈS)
    for s in (-1, 1):
        cx = x + s * passage
        xo = x + s * w * 0.5
        if not egout:
            # Au grand escalier, dégager la vue sur le mur et les fûts latéraux.
            rive = 0.187 if n == 56 else 2.38
            for j in range(0, n, 7):
                k = min(j + 7, n)

                def point(t, u, h):
                    return (xo + s * u, haut - 0.17 * t + h, z - pas * t)

                flanc = [
                    point(j, 0.002, -0.31),
                    point(k, 0.002, -0.31),
                    point(k, 0.002, rive),
                    point(j, 0.002, rive),
                ]
                o.face(flanc, "434455", ROC, tons=("292838", "292838", "454557", "474758"))
                o.face(
                    [point(t, u, rive) for t, u in [(j, 0.002), (k, 0.002), (k, 1.841), (j, 1.841)]],
                    "393848",
                    GRÈS,
                )
                for t in (j, k):
                    if t not in (0, n):
                        continue
                    o.face(
                        [
                            point(t, u, h)
                            for u, h in [(0.002, -0.31), (0.002, rive), (1.841, rive), (1.841, -0.31)]
                        ],
                        "313240",
                        ROC,
                    )
                o.poutre(
                    point(j, 0.047, rive - 0.048), point(k, 0.047, rive - 0.048), 0.114, "525062", GRÈS, 0.163
                )
                o.poutre(point(j, 0.024, 0.021), point(k, 0.024, 0.021), 0.066, "3a394b", GRÈS, 0.053)
        o.face(
            [
                (xo, haut + 0.013, z),
                (xo, bas + 0.013, z - longueur),
                (cx, bas + 0.013, z - longueur),
                (cx, haut + 0.013, z),
            ],
            ARDOISES,
            GRÈS,
        )
        o.face(
            [
                (xo, haut + 0.013, z),
                (xo, bas + 0.013, z - longueur),
                (xo, bas - 0.365, z - longueur),
                (xo, haut - 0.365, z),
            ],
            BANDES,
            BLOC,
        )
        d.bloc(
            (cx - s * (passage - w / 2) * 0.5, milieu + 1.6, zc), (passage - w / 2, haut - bas + 4.4, longueur)
        )
        with o.repere(cx, milieu + toit / 2 - 0.35, zc, s * pi * 0.5):
            mur(o, 0, 0, 0, longueur, toit + haut - bas + 1.0, module=(1.34, 1.85), relief=0.162)
            for i in range(0, n, 15 if not egout else 10):
                u = longueur * 0.5 - pas * (i + 3)
                # Courtes retombées latérales, les flancs restent dégagés.
                v = haut - 0.17 * (i + 3) - milieu - toit / 2 + 0.35
                profil(
                    o,
                    s * u,
                    v,
                    0.41,
                    [(0.0, 0.44), (0.26, 0.64), (toit * 0.32, 1.09), (toit * 0.74, 0.99), (toit, 0.63)],
                    BANDES,
                    ÉMAIL,
                    17,
                )
    large = passage * 2
    o.face(
        [
            (x - passage, haut + toit, z),
            (x + passage, haut + toit, z),
            (x + passage, bas + toit, z - longueur),
            (x - passage, bas + toit, z - longueur),
        ],
        NUIT,
        BLOC,
    )
    for j in range(0, n, 8):
        zi = z - pas * (j + 0.5)
        h = haut - 0.17 * (j + 0.5)
        o.bloc((x, h + toit - 0.29, zi), (large, 0.64, 0.41), MORTIER, BLOC)
    d.appuis.face(
        [
            (x - passage, haut + toit - 0.59, z),
            (x + passage, haut + toit - 0.59, z),
            (x + passage, bas + toit - 0.59, z - longueur),
            (x - passage, bas + toit - 0.59, z - longueur),
        ],
        BLEU,
    )
    d.lumiere((x - 0.51, milieu + 3.1, zc), "b2c8ff", 9.6 if egout else 11.56, 2.54 if egout else 2.36)
    return bas


def barbacane(d):
    """Une rue sèche est séparée des douves par l'épaisseur de la culée."""
    o = d.lot("PorteDesEaux", "Canalisations")
    d.piece(0, -1.7, 4.2, 3.4, "Porte des douves")
    opus(o, 0, 0, -1.7, 4.2, 3.4)
    d.bloc((0, 2.2, 0), (4.2, 4.4, 0.37))
    with o.repere(0, 0, 0, pi):
        grille(o, 0, 0, 0.269, 3.6, 3.87, espacement=0.207)
        o.bloc((0, 2.21, 0.034), (4.2, 4.42, 0.19), "dbf8fc", LAMPE)
        for s in (-1, 1):
            o.bloc((s * 1.93, 2.1, 0.333), (0.54, 4.2, 0.73), CALCAIRE, BLOC)
            o.bloc((s * 1.45, 1.74, 0.386), (0.24, 3.48, 0.24), BLEU, FER)
        o.arc(0, 2.72, 0.427, 1.307, 0.415, 0.74, ARDOISES, BLOC)
    for s in (-1, 1):
        o.bloc((s * 2.15, 2.45, -1.7), (0.31, 5.0, 3.4), "665e59", BLOC)
        d.bloc((s * 2.12, 2.45, -1.7), (0.19, 5.0, 3.4))
    o.bloc((0, 4.885, -1.7), (4.46, 0.417, 3.4), MORTIER, BLOC)
    d.bloc((0, 4.885, -1.7), (4.46, 0.417, 3.4), plan=False)
    d.lumiere((0, 3.32, -1.01), "ffebcc", 9.2, 3.49)
    escalier(d, 0, -3.4, 0.0, 20, 4.2, egout=True)
    y = PIED
    d.piece(0, -13.0, 4.2, 4.8, "Pied des marches", y=y)
    opus(o, 0, y, -13.0, 4.2, 4.8)
    d.bloc((-2.298, y + 2.0, -13.0), (0.41, 5.2, 4.86))
    o.bloc((-2.298, y + 2.0, -13.0), (0.41, 6.6, 4.86), "453e3b", BLOC)
    with o.repere(-2.089, y, -13.0, pi / 2):
        o.disque(0, 2.1, 0.045, 0.969, NUIT, FER)
        cercle(o, (0, 2.1, 0.171), X, Y, 0.943, 0.062, ROUILLE, FER)
        grille(o, 0, 1.47, 0.188, 1.19, 1.234)
        for s in (-1, 1):
            o.bloc((s * 1.58, 2.5, 0.09), (0.477, 5.2, 0.372), CALCAIRE, GRÈS)
    o.bloc((0, y + 4.19, -13.0), (5.2, 0.429, 5.518), NUIT, BLOC)
    d.bloc((0, y + 4.17, -13.0), (4.44, 0.429, 5.518), plan=False)
    o.arc(0, y + 2.151, -15.31, 1.707, 0.461, 0.71, ARDOISES, BLOC, 0.937)
    d.bloc((0, y + 1.28, -15.52), (4.4, 3.68, 0.342))
    for s in (-1, 1):
        o.bloc((s * 1.951, y + 1.369, -15.338), (0.521, 3.8, 0.661), ARDOISES, BLOC)
    for i in range(9):
        x = (i - 4) * 0.374
        o.fut((x, y, -15.33), (x, y + 0.76, -15.33), 0.047, 0.042, ROUILLE, FER, 7)
    o.bloc((0, y + 0.794, -15.33), (3.59, 0.094, 0.116), "605851", FER)
    # La nappe apparaît en contrebas de la grille, entre deux piles d'un pont.
    eau = d.lot("EauDesCanaux", "Canalisations")
    eau.bloc((0, y - 0.261, -21.941), (22.0, 0.151, 13.47), "427781", CUIVRE)
    o.bloc((0, y + 7.61, -28.617), (22.0, 18.438, 0.462), BLEU, BLOC)
    for k in range(-2, 3):
        x = k * 4.29
        o.bloc((x, y + 3.74, -24.19), (0.927, 9.0, 1.074), "908884", BLOC)
        if k < 2:
            o.arc(x + 2.145, y + 1.89, -24.197, 1.677, 0.488, 1.05, CALCAIRE, BLOC)
    o.bloc((0, y + 5.41, -24.19), (21.37, 2.96, 2.1), "726c68", BLOC)
    d.lumiere((0.51, y + 4.59, -19.51), "9bfff8", 12.3, 5.743)


def egout(d):
    """Le vivant est suggéré par l'écume des canaux et les joints moussus."""
    o = d.lot("Aqueduc", "Canalisations")
    x0 = 2.1
    fin = 29.9
    l = fin - x0
    x = (x0 + fin) / 2
    y = PIED
    z = -13.0
    d.piece(x, z, l, 4.8, "Égouts", y=y)
    for s in (-1, 1):
        d.bloc((x, y + 2.31, z + s * 2.48), (l, 5.4, 0.236))
        d.bloc((x, y + 0.138, z + s * 1.83), (l, 0.42, 1.04))
    d.bloc((x, y + 4.68, z), (l, 0.31, 4.87), plan=False)
    eau = d.lot("EauDesCanaux", "Canalisations")
    with ExitStack() as base:
        for obj in [o, eau]:
            base.enter_context(obj.repere(x, y, z, pi * 0.5))
        opus(o, 0, 0, 0, 2.527, l, module=(0.663, 0.517), tons=("657076", "706457", "696553"))
        for s in (-1, 1):
            eau.bloc((1.85 * s, -0.113, 0), (1.294, 0.047, l), "396765", CUIVRE)
            o.bloc((s * 1.28, -0.087, 0), (0.117, 0.256, l), "725f51", GRÈS)
            # Une conduite à emboîtements d'un côté, témoins de crue de l'autre.
            with o.repere(s * 2.398, 1.319, 0, s * pi * 0.5):
                o.bloc((0, 0, -0.087), (l, 3.946, 0.349), "635c55", BLOC)
                for i in range(54):
                    u = o.r.uniform(-l * 0.49, l * 0.49)
                    h = o.r.uniform(0.20, 1.21)
                    o.boule(
                        (u, -1.246 + h * 0.23, 0.111),
                        (o.r.uniform(0.072, 0.563), h * 0.377, 0.076),
                        o.r.choice(("4b553c", "47544a", "3a4536")),
                        MOUSSE,
                        6,
                        3,
                    )
                if s < 0:
                    for h in (0.06, 0.49):
                        o.fut((-l * 0.5, h, 0.347), (l * 0.5, h, 0.347), 0.184, 0.184, ROUILLE, FER, 14)
                        for j in range(10):
                            u = -l * 0.5 + 0.26 + l * 0.1 * j
                            o.fut((u, h, 0.347), (u + 0.133, h, 0.347), 0.24, 0.24, ROUILLE, FER, 14)
                else:
                    for i in range(14):
                        u = -l * 0.45 + i * 1.83
                        for j in range(7):
                            o.bloc(
                                (u, -1.218 + j * 0.096, 0.104),
                                (0.21 if j % 3 == 0 else 0.094, 0.03, 0.021),
                                "c7a773",
                                GRÈS,
                            )
        for i in range(24):
            a = pi * i / 24
            b = pi * (i + 1) / 24
            o.face(
                [
                    (cos(t) * 2.381, 2.117 + sin(t) * 2.32, w)
                    for w, t in ((-l / 2, a), (-l / 2, b), (l / 2, b), (l / 2, a))
                ],
                "534d49",
                BLOC,
                uv=[(a * 2.38, 0), (b * 2.38, 0), (b * 2.38, l), (a * 2.38, l)],
            )
        for i in range(7):
            t = l * (0.492 - i * 0.164)
            o.arc(0, 2.131, t, 2.04, 0.421, 0.423, ARDOISES, BLOC, segments=15)
            for s in (-1, 1):
                o.bloc((s * 2.148, 1.19, t), (0.512, 2.691, 0.39), "757574", GRÈS)
                o.bloc((s * 2.14, 0.11, t), (0.692, 0.346, 0.68), ARDOISES, GRÈS)
            if not i % 2:
                o.fut((0, 4.416, t), (0, 3.277, t), 0.021, 0.021, ROUILLE, FER, 6)
                o.couronne(0, 3.382, t, 0.167, 0.323, "dda25a", LAMPE, 9)
                for h in (3.191, 3.551):
                    o.couronne(0, h, t, 0.232, 0.057, ROUILLE, FER, 9)
                d.lumiere((x - t, y + 2.973, z), "ffa863", 6.017, 1.524, 0.898)
        # Gouttes dans les chenaux. Les embranchements grillagés ne sont pas des sorties.
        for t in (-8.227, 1.137, 9.81):
            o.courbe(
                [(-2.29, 1.37, t), (-1.88, 1.37, t), (-1.74, 1.233, t), (-1.74, 0.731, t)],
                0.071,
                ROUILLE,
                FER,
                10,
            )
            eau.fut((-1.74, -0.08, t), (-1.74, 0.741, t), 0.034, 0.03, "729ca0", CUIVRE, 7)
            for r in (0.169, 0.32):
                cercle(o, (-1.74, -0.084, t), X, Z, r, 0.009, "96c3c0", ÉMAIL, n=19)
    d.piece(32, -13.0, 4.2, 4.8, y=y)
    opus(o, 32, y, -13.0, 4.2, 4.8)
    d.bloc((32, y + 2.3, -10.433), (4.21, 5.0, 0.341))
    d.bloc((34.224, y + 2.3, -13.0), (0.268, 5.0, 4.81))
    o.bloc((32, y + 2.41, -10.433), (4.21, 5.45, 0.341), "645f53", BLOC)
    o.bloc((34.224, y + 2.41, -13.0), (0.268, 5.45, 4.81), "645f53", BLOC)
    d.bloc((32, y + 4.346, -13.0), (4.4, 0.51, 5.22), plan=False)
    d.bloc((32, y + 10.281, -19.2), (9.69, 0.784, 7.82), plan=False)
    o.bloc((32, y + 4.346, -13.0), (4.22, 0.47, 4.81), "615c5a", BLOC)
    d.bloc((32, y + 6.977, -15.44), (5.148, 7.199, 0.487), plan=False)
    o.arc(32, y + 1.97, -15.392, 1.676, 0.457, 0.621, "736c65", BLOC)
    # Les deux tympans borgnes sont à l'aplomb du départ de la volée.
    d.piece(32, -19.2, 9.2, 7.6, "Palier des eaux", y=y)
    opus(o, 32, y, -19.2, 9.2, 7.6)
    for s in (-1, 1):
        o.bloc((32 + s * 3.35, y + 4.96, -15.48), (2.51, 10.43, 0.345), "484857", BLOC)
        d.bloc((32 + s * 3.35, y + 4.0, -15.531), (2.55, 9.0, 0.313))
        o.bloc((32 + 4.72 * s, y + 4.842, -19.2), (0.313, 10.4, 7.6), BLEU, BLOC)
        d.bloc((32 + 4.72 * s, y + 4.0, -19.2), (0.313, 9.4, 7.6))
        o.bloc((32 + 1.917 * s, y + 1.369, -15.418), (0.462, 2.74, 0.581), ARDOISES, BLOC)
        with o.repere(32 + 4.527 * s, y, -19.2, s * pi / 2):
            o.arc(0, 3.62, 0.092, 2.51, 0.448, 0.481, "5c5865", GRÈS)
            grille(o, 0, 0.189, 0.21, 4.978, 3.44, espacement=0.254)
        d.lumiere((32 + s * 2.8, y + 1.605, -21.44), "68adf7", 6.526, 1.816)
    o.bloc((32, y + 7.286, -15.287), (9.341, 7.24, 0.519), BANDES, BLOC)
    o.bloc((32, y + 10.281, -19.2), (9.6, 0.623, 7.817), NUIT, BLOC)
    d.lumiere((32, y + 2.1, -13.38), "ffcf81", 6.301, 1.628)


PORTEE = 8.6
NAISSANCE = 8.73


def croisee(o, z, angle=0.0):
    """Voûte d'arêtes. Dans chaque triangle, la hauteur suit le petit rayon transversal.

    Les flancs des quatre berceaux se joignent sans rebord plat sur le doubleau.
    La longueur développée de l'ellipse mesure la brique de l'intrados.
    """
    r = PORTEE * 0.5
    with o.repere(0, NAISSANCE, z, angle):
        for k in range(4):
            with o.repere(a=k * pi / 2):
                for s in (-1, 1):
                    developpe = 0.0
                    ancien = None
                    for i in range(29):
                        a = i * pi / 56
                        u, v = s * r * sin(a), 2.375 * cos(a)
                        if i == 28:
                            u = s * r
                        if ancien:
                            avant, h, d = ancien
                            developpe += sqrt((u - avant) ** 2 + (v - h) ** 2)
                            points = [(avant, h, abs(avant)), (avant, h, r), (u, v, r), (u, v, abs(u))]
                            uv = [(abs(avant), s * d), (r, s * d), (r, s * developpe), (abs(u), s * developpe)]
                            if i == 28:
                                points.pop()
                                uv.pop()
                            # Les assises ceinturent le berceau. Leur ligne suit
                            # la longueur développée de l'ellipse, jusqu'à l'arête.
                            o.face(points, "343241", BLOC, uv=[(b, a) for a, b in uv])
                        ancien = (u, v, developpe)
        for s in (-1, 1):
            o.bloc((6.438 * s, 0.146, 0), (4.319, 0.311, PORTEE + 0.04), MORTIER, BLOC)
            # Fermer le tympan latéral jusqu’au berceau. Vu du sol et depuis la clef.
            o.bloc((4.503 * s, 1.375, 0), (0.38, 2.78, PORTEE + 0.009), "2e303f", BLOC)
            o.bloc((4.297 * s, 0.052, 0), (0.167, 0.276, PORTEE + 0.011), "403e4f", GRÈS)
            o.bloc((6.38 * s, -0.202, 0), (0.556, 0.513, PORTEE + 0.03), ARDOISES, GRÈS)


def doubleau(o, t):
    """Les joints clairs donnent la courbe même contre une travée sans lumière."""

    def cintre(angle, rayon, profondeur):
        # Même ellipse sur les pierres, le joint de face et le retour sous l’arc.
        return (cos(angle) * rayon, 8.296 + sin(angle) * rayon * 0.546, profondeur - t)

    n = 43
    for i in range(n):
        a, b = i * pi / n, (i + 1) * pi / n
        ton = melange("686879", o.r.uniform(0.73, 1.128))

        def face(z):
            return [cintre(v, r, z) for v, r in ((a, 4.282), (a, 4.694), (b, 4.694), (b, 4.282))]

        p, q = face(0.256), face(-0.256)
        o.face(p, ton, GRÈS, tons=("77778a", ton, ton, "5e5b68"))
        o.face(q, ton, GRÈS, tons=("77778a", ton, ton, "5e5b68"))
        o.face([p[0], p[3], q[3], q[0]], melange(ton, 0.7), GRÈS)
        for z in (0.261, -0.261):
            o.face(
                [cintre(v, r, z) for v, r in ((a, 4.276), (a, 4.687), (a + 0.007, 4.687), (a + 0.007, 4.276))],
                "b4b1b8",
                GRÈS,
            )
        o.face(
            [
                p[0],
                q[0],
                cintre(a + 0.007, 4.279, -0.256),
                cintre(a + 0.007, 4.279, 0.256),
            ],
            "9999ab",
            GRÈS,
        )


def colonne(d, o, x, y, z):
    d.pilier(x, z, 0.99, 8.85, n=14, y=y)
    with o.repere(x, y, z):
        o.bloc((0, 0.086, 0), (1.864, 0.172, 1.864), BANDES, GRÈS)
        o.bloc((0, 0.182, 0), (1.731, 0.064, 1.731), ARDOISES, GRÈS)
        profil(
            o,
            0,
            0,
            0,
            [
                (0.216, 0.792),
                (0.352, 0.814),
                (1.35, 0.992),
                (2.55, 1.181),
                (4.391, 1.262),
                (5.841, 1.235),
                (7.025, 1.146),
                (8.341, 0.931),
                (8.741, 0.847),
            ],
            "4a4952",
            ÉMAIL,
            36,
        )
        for h, r in ((1.35, 0.993), (2.55, 1.183), (4.391, 1.264), (5.841, 1.238), (7.025, 1.15)):
            o.couronne(0, h, 0, r + 0.006, 0.019, "242532", FER, 36)
        o.bloc((0, 8.627, 0), (2.036, 0.278, 2.035), BANDES, GRÈS)


def couloir(d, x, z, n, y, angle=0.0, *, libre=(), depart=True, fin=True):
    """Travées de la galerie. Une baie libre supprime sa paroi, sa rive et ses appuis ensemble."""
    o = d.lot("Voûtes", "Travées")
    sol = d.lot("Opus", "Travées")
    banc = d.lot("Rives", "Travées")
    roche = d.lot("Schiste", "Travées")
    colonnes = d.lot("Futs", "Travées")
    ca, sa = round(cos(angle)), round(sin(angle))
    longueur = n * PORTEE

    def monde(a, t):
        return x + ca * a + sa * t, z + sa * a - ca * t

    def dims(large, prof):
        return (large, prof) if not sa else (prof, large)

    cx, cz = monde(0, longueur / 2)
    u, v = dims(2 * PORTEE, longueur)
    d.piece(cx, cz, u, v, y=y)
    d.bloc((cx, y + 11.314, cz), (u, 0.4, v), plan=False)
    with ExitStack() as base:
        for obj in [o, sol, roche, banc]:
            base.enter_context(obj.repere(x, y, z, angle))
        if x > 40.0 and z == AXE:
            opus(sol, 0, 0, -(longueur - PORTEE) / 2, 11.967, longueur - PORTEE, module=(0.578, 0.485))
            opus(sol, 0, 0, -longueur + PORTEE / 2, 11.967, PORTEE, module=(0.308, 0.266))
        else:
            opus(sol, 0, 0, -longueur / 2, 11.967, longueur, module=(0.578, 0.485))
        for i in range(n):
            t = (i + 0.5) * PORTEE
            croisee(o, -t)
            for s in (-1, 1):
                if (s, i) in libre:
                    opus(sol, s * 7.287, 0, -t, 2.642, PORTEE)
                    continue
                banc.bloc((s * 7.287, 0.014, -t), (2.645, 0.133, PORTEE), BANDES, GRÈS)
                banc.bloc((s * 6.047, 0.012, -t), (0.188, 0.197, PORTEE), ARDOISES, GRÈS)
                banc.bloc((s * 6.197, 0.02, -t), (0.091, 0.129, PORTEE), NUIT, GRÈS)
                with roche.repere(s * 8.599, 0, -t, s * pi / 2):
                    mur(roche, 0, 4.52, 0, PORTEE + 0.033, 9.268, relief=0.432, module=(0.845, 1.061))
                ax, az = monde(s * 8.48, t)
                lg, pr = dims(0.323, PORTEE + 0.016)
                d.bloc((ax, y + 4.48, az), (lg, 9.088, pr))
            # Reflets éloignés sur les trente tambours du bas-côté.
            if i % 2 == 0:
                u, v = monde(0.0, t)
                d.lumiere((u, y + 4.372, v), "b4acc7", 9.71, 0.82)
        for i in range(n + 1):
            if (i == 0 and not depart) or (i == n and not fin):
                continue
            t = i * PORTEE
            doubleau(o, t)
            for s in (-1, 1):
                o.bloc((s * 5.816, 8.426, -t), (3.194, 0.278, 0.515), "686c7c", GRÈS)
                if (s, i) in libre and (s, i - 1) in libre:
                    continue
                qx, qz = monde(7.157 * s, t)
                colonne(d, colonnes, qx, y, qz)


def tympan(d, x, y, z, angle, demi):
    o = d.lot("Schiste", "Travées")
    if demi:
        o.bloc((x, y + 11.26, z), (9.238, 1.31, 0.27), "343543", BLOC)
    with o.repere(x, y, z, angle):
        for s in (-1, 1):
            w = 8.63 - demi
            u = s * (demi + w / 2)
            mur(o, u, 5.674, 0, w, 11.53, module=(1.392, 1.374), relief=0.338)
            a, b = round(cos(angle)), round(sin(angle))
            p = (x + a * u, y + 5.51, z + b * u)
            d.bloc(p, (w, 11.31, 0.418) if not b else (0.418, 11.31, w))


def reseau(d):
    escalier(d, 32, -23, PIED, 56, 9.2)
    couloir(d, 32, -43.16, 5, MILIEU)
    tympan(d, 32, MILIEU, -43.16, pi, 4.594)
    tympan(d, 32, MILIEU, -86.16, 0, 4.594)
    escalier(d, 32, -86.16, MILIEU, 26, 9.2, pas=0.34)
    couloir(d, 32, -95.0, 4, FOND, libre=((1, 2), (1, 3)))
    tympan(d, 32, FOND, -95.0, pi, 4.594)
    tympan(d, 32, FOND, -129.4, 0, 0.0)
    couloir(d, 40.6, AXE, 6, FOND, pi / 2, libre=((-1, 2), (-1, 3), (1, 2), (1, 3)), depart=False)
    couloir(d, 66.4, -129.4, 3, FOND, depart=False)
    couloir(d, 66.4, -112.2, 2, FOND, pi, depart=False)
    # Les deux retraits du carrefour se terminent différemment.
    for direction, fin in ((0.0, -155.2), (pi, -95.0)):
        o = d.lot("Impasse", "Travées")
        with o.repere(66.4, FOND, fin, direction):
            if direction:
                mur(o, 0, 5.571, 0, 17.584, 11.521, relief=0.522)
                for i in range(28):
                    x = o.r.uniform(-5.641, 3.8)
                    r = o.r.uniform(0.367, 1.641)
                    o.boule(
                        (x, r * 0.216, o.r.uniform(0.0, 1.336)),
                        (r, r * o.r.uniform(0.646, 1.24), r * 0.812),
                        o.r.choice((BANDES, MORTIER, "575158")),
                        ROC,
                        6,
                        3,
                        0.18,
                    )
                    d.pilier(66.4 - x, fin - 1.11, r * 0.86, r * 1.35, FOND, n=7, plan=False)
                d.lumiere((67.31, FOND + 2.6, fin - 3.717), "8c99cd", 8.84, 1.324)
            else:
                mur(o, 0, 5.647, -3.69, 17.4, 11.591)
                for s in (-1, 1):
                    mur(o, s * 5.783, 5.647, 0, 5.77, 11.492)
                    o.bloc((s * 2.868, 1.983, 0.061), (0.826, 4.161, 0.827), ARDOISES, BLOC)
                    o.bloc((s * 3.674, 3.641, -1.691), (1.6, 8.627, 3.69), NUIT, BLOC)
                o.arc(0, 4.0, 0.082, 2.51, 0.738, 0.836, BANDES, BLOC, 0.74)
                grille(o, 0, 0, 0.159, 5.581, 4.03, espacement=0.341)
                o.bloc((0, 8.961, -0.371), (6.457, 6.51, 0.893), NUIT, BLOC)
                o.bloc((0, -0.076, -1.71), (8.275, 0.152, 3.919), MORTIER, GRÈS)
                d.lumiere((66.4, FOND + 1.972, fin - 1.594), "618add", 7.413, 2.557)
        d.bloc((66.4, FOND + 5.5, fin), (17.36, 11.254, 0.619))
    d.repere("Grand escalier", 32, -33.114, (MILIEU + PIED) * 0.5)
    d.repere("Galerie haute", 32, -65.491, MILIEU)
    d.repere("Second escalier", 32, -90.577, (MILIEU + FOND) * 0.5)
    d.repere("Coude", 32, AXE, FOND)
    d.repere("Carrefour", 66.4, AXE, FOND)
    d.repere("Herse", 66.4, -152.42, FOND)
    d.repere("Éboulis", 66.4, -99.7, FOND)


def borne(o, x, z, h, s):
    """Cône érodé à deux lèvres, une encoche et deux marques indépendantes."""
    n = 49

    def diam(t):
        # Évasement de pied, taille resserrée et éclats sous la pointe.
        bord = 0.303 * (1.0 - t) ** (0.683 if s < 0 else 0.89) + (0.031 if s < 0 else 0.047)
        bord += 0.082 * max(0.0, 1.0 - t * 6.0) + 0.013 * sin(18 * t + s)
        return bord - 0.018 * max(0.0, 1.0 - abs(t - 0.32) * 13.0)

    with o.repere(x, 0, z, 0.314 + s * 0.142):
        rx = [o.r.uniform(0.935, 1.021) for _ in range(n)]

        def point(a, t, k=1.0):
            strate = sin(t * 67.2 + 2.61 * sin(2 * a + s) + s * 1.75)
            faille = cos(a * 5 + t * 11.6) * sin(3 * a + t * 7.6)
            r = diam(t) * (1.0 + 0.041 * strate + 0.132 * faille) * k
            dx = s * ((0.048 if s < 0 else 0.096) * t + 0.017 * sin(10 * t) + 0.012 * t * t)
            return V((r * sin(a) + dx, h * t, r * cos(a) + 0.036 * sin(6.7 * t)))

        avant = []
        for j in range(73):
            t = j / 72
            d = 1.0 + 0.054 * cos(j * 1.281) + 0.031 * sin(2.267 * j)
            anneau = []
            for i in range(n):
                u = t if j in (0, 72) else t + o.r.uniform(-0.006, 0.006)
                a = tau * i / n
                k = rx[i] * d * o.r.uniform(0.952, 1.008)
                if 7 <= i <= 10 and 0.392 < t < 0.491:
                    k *= 0.57
                anneau.append(point(a, u, k))
            if j:
                for i in range(n):
                    a = tau * (i - 0.5) / n
                    ton = melange(
                        "635945",
                        0.872
                        + 0.131 * sin(a * 3 + 2 * t)
                        + 0.196 * cos(j * 0.781 + a * 1.59)
                        + o.r.uniform(-0.119, 0.114),
                    )
                    o.face(
                        [avant[i - 1], avant[i], anneau[i], anneau[i - 1]],
                        ton,
                        MOUSSE,
                        tons=(
                            melange(ton, 0.807),
                            melange(ton, 0.858),
                            melange(ton, 1.128),
                            melange(ton, 1.118),
                        ),
                    )
            avant = anneau
        o.face(avant, "b7aa91", MOUSSE)
        for k in range(6):
            a = s * o.r.uniform(1.05, 2.52)
            t = o.r.uniform(0.125, 0.681)
            r = diam(t)
            p = (r * 0.56 * sin(a), h * 0.085, r * 0.56 * cos(a))
            q = point(a, t, 0.829)
            o.fut(p, q, r * 0.578, 0.023, "7b715f", MOUSSE, 7, nuance=0.247)

        def signe(points, rayon=0.011):
            pts = [point(a, 0.098 + 0.853 * t if s < 0 else 0.017 + t * 0.769, 1.096) for a, t in points]
            o.courbe(pts, rayon * 1.23, "691833", PLEIN, n=6)
            o.courbe([p + V((0.0, 0.0, 0.0076)) for p in pts], rayon, "ff2039", LAMPE, n=7)

        if s < 0:
            for t in (0.589, 0.644):
                signe([(-1.43 + j * 2.86 / 24, t + 0.019 * cos(2 * pi * j / 24)) for j in range(25)])
            signe([(-0.074, 0.243 + j * 0.033) for j in range(10)], 0.017)
            for k in (-1, 1):
                signe(
                    [
                        (-0.08, 0.246),
                        (-0.08 + k * 0.292, 0.266),
                        (-0.08 + k * 0.406, 0.304),
                        (-0.08 + k * 0.249, 0.297),
                    ],
                    0.013,
                )
                signe([(-0.08 + k * 0.177, 0.483), (-0.08 + k * 0.271, 0.487)], 0.019)
        else:
            signe(
                [
                    (0.59, 0.817),
                    (0.35, 0.841),
                    (-0.013, 0.841),
                    (-0.223, 0.82),
                    (-0.268, 0.787),
                    (-0.111, 0.75),
                    (0.15, 0.695),
                    (0.186, 0.669),
                    (0.118, 0.637),
                    (-0.116, 0.613),
                    (-0.435, 0.628),
                    (-0.583, 0.656),
                ],
                0.014,
            )
            for j in range(3):
                signe([(0.391, 0.689 + j * 0.039), (0.912, 0.711 + j * 0.039)])


def blanche(d):
    o = d.lot("Chambre", "Salle blanche")
    p = d.lot("PorteClaire", "Salle blanche")
    q = d.lot("Table", "Salle blanche")
    y = FOND
    x = PORTE
    z = AXE
    ep = 0.286
    r = LARGEUR / 2
    mur_haut = 6.68
    demi = BAIE * 0.5
    dep = ep / 2
    d.piece(x + r, z, LARGEUR, LARGEUR, "Salle blanche", y=y, etiquette=(x + CENTRE - 3.173, z))
    d.bloc((x + CENTRE, y + SOCLE[1] * 0.5, z), (SOCLE[2], SOCLE[1], SOCLE[0]))
    d.bloc((x + r, y + mur_haut + dep, z), (LARGEUR, ep, LARGEUR), plan=False)
    d.bloc((x + LARGEUR + dep, y + mur_haut / 2, z), (ep, mur_haut, LARGEUR))
    d.bloc((x, y + 5.88, z), (0.367, 7.37, BAIE + 0.041), plan=False)
    for s in (-1, 1):
        d.bloc((x + r, y + mur_haut / 2, z + s * (r + dep)), (LARGEUR, mur_haut, ep))
        d.bloc((x, y + 5.2, z + s * (PORTEE + demi) * 0.5), (0.458, 11.114, PORTEE - demi))
        ecart, hauteur = BORNES[s]
        d.pilier(x - 0.452, z + s * ecart, 0.318, hauteur, y, n=10)
        d.lumiere((x - 0.568, y + 1.061, z + s * 0.218), "fff3cf", 2.826, 0.268)
    with ExitStack() as base:
        for obj in [o, p, q]:
            base.enter_context(obj.repere(x, y, z, pi * 0.5))
        # Un seul percement, large bande de schiste et deux bornes devant la lumière.
        for s in (-1, 1):
            u = (PORTEE + CADRE * 0.5) * 0.5 * s
            mur(p, u, 5.641, 0.14, PORTEE - CADRE * 0.5, 11.51, relief=0.237)
            p.bloc(
                (s * (CADRE + BAIE) * 0.25, MONTANT / 2.0, 0.021),
                ((CADRE - BAIE) * 0.5, MONTANT, 0.54),
                "555451",
                GRÈS,
            )
            ecart, hauteur = BORNES[s]
            borne(p, s * ecart, 0.452, hauteur, s)
            o.bloc((s * (r + dep), mur_haut * 0.5, -r), (ep, mur_haut, LARGEUR), "eeede3", CHAUX)
            o.bloc(
                ((r + demi + 0.046) * 0.5 * s, mur_haut * 0.5, -0.052),
                (r - demi - 0.04, mur_haut, 0.292),
                "eae9d6",
                CHAUX,
            )
        mur(p, 0.0, 6.786, 0.14, CADRE, 11.24 - MONTANT, relief=0.241)
        p.bloc((0, (MONTANT + HAUTEUR) * 0.5, 0.022), (BAIE + 0.005, MONTANT - HAUTEUR, 0.54), "5c5b53", GRÈS)
        o.bloc(
            (0, (mur_haut + HAUTEUR + 0.041) * 0.5, -0.052),
            (BAIE + 0.124, mur_haut - HAUTEUR - 0.038, 0.292),
            "eae9d6",
            CHAUX,
        )
        o.bloc((0, mur_haut * 0.5, -LARGEUR - dep), (LARGEUR + 0.02, mur_haut, ep), "ecebe0", CHAUX)
        o.bloc((0, mur_haut + dep, -r), (LARGEUR + 0.014, ep, LARGEUR + 0.011), "efefe6", CHAUX)
        o.face([(-r, 0.0, 0.0), (r, 0.0, 0.0), (r, 0.0, -LARGEUR), (-r, 0.0, -LARGEUR)], "e5e5d7", PLEIN)
        q.taille_douce((0, SOCLE[1] / 2, -CENTRE), SOCLE, "314344", SILEX, coupe=0.012)
        for i in range(246):
            t = o.r.uniform(3.127, 42.0)
            u = o.r.uniform(-5.84, 5.84)
            v = o.r.uniform(0.26, 7.26)
            rayon = o.r.uniform(0.009, 0.031)
            p.boule((u, v, t), (rayon, rayon * 1.12, rayon), "ee8874", TERRE, 5, 3)


def construire(_cle):
    d = Interieur(
        1002, "Souterrain du palais", "Chaussée des douves", (2834.0, 2450.0), (0.0, -1.0), ambiance="douve"
    )
    d.plan.update(
        porche=22.0,
        accueil=1.827,
        regard=-0.291,
        largeur_sortie=1.983,
        largeur_entree=1.887,
        portee=4.5,
        chambre=[PORTE, FOND, AXE, LARGEUR, CENTRE, BAIE, HAUTEUR],
        bloc=list(SOCLE),
    )
    barbacane(d)
    egout(d)
    reseau(d)
    ailes = d.lot("Poussiere", "Travées")
    for s in (-1, 1):
        for i in range(45):
            rayon = ailes.r.uniform(0.006, 0.022)
            ailes.boule(
                (
                    32 + s * ailes.r.uniform(3.62, 5.57),
                    MILIEU + ailes.r.uniform(6.915, 8.52),
                    ailes.r.uniform(-57.67, -54.828),
                ),
                (rayon,) * 3,
                "7e91ff",
                TERRE,
                5,
                3,
            )
    blanche(d)
    d.vue("douves", (0, 1.67, -1.89), (0, -1.876, -13.56), 59)
    d.vue("canal", (1.27, PIED + 1.67, -12.63), (22.55, PIED + 1.61, -12.92), 62)
    d.vue("marche", (32.0, PIED + 1.67, -21.24), (32.0, MILIEU + 2.01, -48.12), 63)
    d.vue("escalier", (30.955, -8.3846, -43.59345), (32.15984, -10.54074, -37.59345), 67.192, 1)
    d.vue("colonnade", (30.33, -11.25, -46.76), (32.62786, -10.47307, -52.24783), 42.84, 0)
    d.vue("plongee", (30.245, -5.122, -43.71), (31.89745, -7.27416, -49.06141), 38.17, 1)
    d.vue("brique", (24.865, -11.25, -48.47), (27.6024, -6.8101, -51.43545), 25.61, 0)
    d.vue("carrefour", (54.26, -9.384, -120.38), (60.15954, -10.38668, -120.81593), 28.161, 1)
    d.vue("bornes", (87.62892, -14.93014, -123.12939), (92.43114, -16.9603, -120.16002), 23, 1)
    d.vue(
        "console",
        (PORTE + 6.382, FOND + 5.719, AXE + 0.039),
        (PORTE + 2.382, FOND + 0.801, AXE + 0.039),
        52.953,
        1,
    )
    d.vue(
        "chambre",
        (PORTE + 6.362, FOND + 5.762, AXE + 0.041),
        (PORTE + 2.482, FOND + 0.863, AXE + 0.041),
        53.01,
        1,
    )
    d.vue("veines", (93.6477, -12.73794, -119.31422), (97.3865, -17.11401, -121.00874), 25.20991, 1)
    d.vue("interieur", (PORTE + 1.087, FOND + 1.67, AXE + 0.255), (PORTE + CENTRE, FOND + 0.556, AXE), 61)
    d.vue("retour", (PORTE + 6.485, FOND + 1.67, AXE + 0.21), (PORTE, FOND + 1.132, AXE - 0.24), 59)
    return d
