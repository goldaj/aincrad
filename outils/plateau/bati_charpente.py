"""Linteau taillé et charpente à tenons du seuil de Rēzeru."""

from math import pi, tau, sin, cos

from maillage import BOIS, BLOC, GRÈS, FER, LAITON, ÉMAIL, melange
from bati_formes import CHENE, CHATAIGNE, NOYER, ASSISE, FER_NOIR, OR, BRONZE
from bati_relief import chanfrein, cabochon, ecusson, anneau, relief, palmette

SCHISTE = "907f70"
ROUILLE = "8b5a3b"
COUPE = "cb8d50"
COEUR = "503425"
PATINE = "67727a"


def fente(m, x, y, z, h, w, a, derive):
    """Petit éclat effilé à deux pans, sur un fil de bois irrégulier."""
    c, s = cos(a), sin(a)

    def p(u, v, d):
        return (x + c * u - s * v, y + s * u + c * v, z + d)

    b = p(0, 0, 0.0017)
    g = p(-w, 0.46 * h, 0.0006)
    d = p(0.56 * w, 0.41 * h, 0.0009)
    t = p(derive, h, 0.0019)
    f = p(-0.35 * w, 0.43 * h, 0.014)
    for tri in ((b, d, f), (d, t, f)):
        m.face(tri, COEUR, BOIS)
    for tri in ((b, f, g), (f, t, g)):
        m.face(tri, ROUILLE, BOIS)


def tympan(m, retour):
    """Suivre le fil de la traverse. Ni lettres, ni emblème de faction."""
    chanfrein(m, (0, 6.336, 1.034), (5.864, 1.535, 0.319), NOYER, BOIS, 0, 0.088)
    for s in (-1, 1):
        chanfrein(m, (0, 6.336 + s * 0.694, 1.219), (6.326, 0.203, 0.212), CHATAIGNE, BOIS, 0, 0.051)
        ecusson(m, (2.793 * s, 6.336, 1.228), 0.362, 1.38, 0.278, CHENE, BOIS, 0.193)
        for t in (-1, 1):
            m.disque(s * 2.793, 6.336 + t * 0.46, 1.389, 0.091, FER_NOIR, FER, 8, 0.164)
            if m.pres:
                cabochon(m, (s * 2.793, 6.336 + t * 0.46, 1.461), 0.062, BRONZE)
        # Barbes rabotées sur chaque joue du linteau, à gauche et à droite du fermoir.
        haut = 0.429
        for i in range(3):
            x = s * (0.771 + i * 0.478)
            longueur = 0.732 if i != 2 else 0.625
            for t in (-1, 1):
                a = (x, 6.336 + 0.045 * t, 1.252)
                b = (x + s * longueur, 6.336 + t * haut, 1.252)
                m.poutre(a, b, 0.136, COUPE if i != 1 else CHATAIGNE, BOIS, 0.166)
                if m.pres:
                    m.poutre(
                        (x, 6.336 + 0.045 * t, 1.338),
                        (x + s * longueur, 6.336 + t * haut, 1.338),
                        0.033,
                        "dba56b",
                        BOIS,
                        0.032,
                    )
        if m.pres:
            palmette(m, (s * 1.912, 6.336, 1.194), 0.633, 0.391, 0.121, -s * pi / 2, COUPE, BOIS)
            for i in range(5):
                fente(m, s * (0.415 + i * 0.437), 5.606, 1.326, 0.328, 0.016, -s * pi / 2, 0.017 * s)
    # Taille en pointe de diamant. Le losange est maintenu par deux agrafes et quatre clous.
    with m.repere(0, 6.336, 1.253):
        for r, z, d, ton, mat in (
            (0.984, 0, 0.234, COEUR, BOIS),
            (0.882, 0.137, 0.157, COUPE, BOIS),
            (0.766, 0.238, 0.126, FER_NOIR, FER),
        ):
            relief(m, (0, 0, z), [(0, -r), (r, 0), (0, r), (-r, 0)], d, ton, mat, 0.116, fond=z == 0)
        for i in range(4):
            a = i * tau / 4
            palmette(m, (0, 0, 0.301), 0.696, 0.441, 0.214, a, CHATAIGNE if retour else COUPE, BOIS)
            if m.pres:
                cabochon(m, (cos(a) * 0.681, sin(a) * 0.681, 0.302), 0.066, OR)
        m.disque(0, 0, 0.413, 0.264, BRONZE, LAITON, 10, 0.254)
        cabochon(m, (0, 0, 0.523), 0.201, "83ae9d", ÉMAIL, 8, 0.682)


def imbrication(m, s):
    """Embrèvement d'une bielle et traverse haute, avec sa ferrure forgée."""
    m.poutre((s * 6.858, 3.719, 0.748), (s * 4.143, 6.361, 0.748), 0.551, CHATAIGNE, BOIS, 0.234)
    m.poutre((s * 6.638, 3.916, 0.873), (s * 4.531, 5.973, 0.873), 0.123, NOYER, BOIS, 0.091)
    for x in (5.941, 5.218, 4.583):
        y = 3.719 + (0.973 * (6.858 - x))
        m.poutre(
            (s * (x + 0.243), y + 0.251, 0.882),
            (s * (x - 0.243), y - 0.251, 0.882),
            0.181,
            FER_NOIR,
            FER,
            0.111,
        )
        if m.pres:
            cabochon(m, (s * x, y, 0.932), 0.097, BRONZE, LAITON, 6)
    # Les coins entrent dans le pied droit et les agrafes reprennent le bandeau.

    for x in (4.031, 8.678):
        ecusson(m, (s * x, 6.489, 0.933), 0.327, 1.013, 0.228, FER_NOIR, FER, 0.153)
        if m.pres:
            for t in (-1, 1):
                cabochon(m, (s * x, 6.489 + 0.286 * t, 1.041), 0.073, PATINE, FER)
    if not m.pres:
        return
    for i in range(5):
        x = 3.126 + 0.556 * i
        fente(m, x * s, 6.264 + 0.379 * sin(5.41 * i), 0.974, 0.567, 0.027, -s * pi / 2, 0.041)
    for i in range(5):
        x = 1.327 + 1.714 * i
        chanfrein(m, (x * s, 7.127, 1.417), (0.163, 0.453, 0.215), CHATAIGNE, BOIS, 1, 0.046)
        cabochon(m, (x * s, 7.142, 1.519), 0.057, FER_NOIR, FER)
    # Courte ligne de rive qui retient les queues de chevrons sous la couverture.
    chanfrein(m, (4.872 * s, 7.375, 1.79), (9.728, 0.165, 0.197), NOYER, BOIS, 0, 0.046)


def socle(m):
    """Trois assises irrégulières et un chaperon, dans le gabarit initial."""
    m.bloc((0, 0.055, 0), (1.624, 2.349, 2.836), SCHISTE, BLOC)
    chanfrein(m, (0, 1.173, 0), (1.777, 0.171, 2.997), ASSISE, GRÈS, 0, 0.048)
    if not m.lisible:
        return
    chanfrein(m, (0, 0.054, 0), (1.759, 0.443, 2.932), "7a6a60", GRÈS, 0, 0.068)
    if not m.pres:
        return
    for i in (0, 1):
        with m.repere(a=i * pi):
            for j in range(3):
                y = 0.409 + j * 0.271
                u = 0.235 if j % 2 else -0.219
                for a, b in [(-0.843, u - 0.008), (u + 0.009, 0.843)]:
                    chanfrein(
                        m,
                        ((a + b) * 0.5, y, 1.377),
                        (b - a, 0.259, 0.162),
                        melange(ASSISE, m.r.uniform(0.78, 1.216)),
                        GRÈS,
                        0,
                        0.041,
                    )
                for k in range(4):
                    z = (k - 1.487) * 0.695
                    chanfrein(
                        m,
                        (0.771, y, z),
                        (0.154, 0.262, 0.677),
                        melange(SCHISTE, m.r.uniform(0.88, 1.173)),
                        GRÈS,
                        2,
                        0.034,
                    )


def jambage(m):
    """Poteau de bois brut, éclisses, frettes et coin d'assemblage."""
    chanfrein(m, (0, 3.229, 0), (1.481, 8.311, 2.683), NOYER, BOIS, 1, 0.067)
    socle(m)
    if not m.lisible:
        return
    for y, h in ((1.681, 0.316), (4.797, 0.316), (5.996, 0.316)):
        chanfrein(m, (0, y, 0), (1.562, h, 2.767), FER_NOIR, FER, 2, 0.044)
        if m.pres:
            for t in (-1, 1):
                chanfrein(m, (0, y + t * 0.134, 0), (1.579, 0.052, 2.789), PATINE, FER, 2, 0.014)
    for i in (0, 1):
        with m.repere(a=i * pi):
            for x in (-0.516, 0.514):
                chanfrein(m, (x, 3.222, 1.319), (0.185, 2.877, 0.125), CHENE, BOIS, 1, 0.038)
                for y in (1.681, 4.797, 5.996):
                    if m.pres:
                        m.disque(x, y, 1.391, 0.109, COEUR, FER, 8, 0.063)
                    cabochon(m, (x, y, 1.414 if m.pres else 1.382), 0.074, BRONZE)
            if m.pres:
                for z in (-1.077, 0, 1.077):
                    for y in (1.681, 4.797, 5.996):
                        with m.repere(0.786, y, z, -pi / 2):
                            cabochon(m, (0, 0, 0), 0.066, PATINE, FER)
            ecusson(m, (0, 6.487, 1.349), 0.972, 0.523, 0.278, CHATAIGNE, BOIS, 0.129)
            m.bloc((0, 6.483, 1.474), (0.197, 0.728, 0.196), CHENE, BOIS)
            if not m.pres:
                continue
            # Le décalage d'un éclat à l'autre évite une planche imprimée en série.
            for j in range(7):
                x = -0.396 + 0.124 * j + 0.024 * i
                fente(
                    m,
                    x,
                    m.r.uniform(1.924, 3.219),
                    1.344,
                    m.r.uniform(0.412, 1.072),
                    m.r.uniform(0.011, 0.026),
                    m.r.uniform(-0.041, 0.039),
                    0.031,
                )
            with m.repere(0.197, 2.437, 1.345):
                anneau(m, (0, 0, 0), 0.092, 0.014, 0.017, COEUR, BOIS, 9)
                cabochon(m, (0, 0, 0), 0.055, COEUR, BOIS, 7, 0.287)
            # Une potence triangulée reprend l'applique et sa lanterne.
            ecusson(m, (0, 4.777, 1.397), 0.347, 1.038, 0.169, FER_NOIR, FER, 0.21)
            for y in (4.421, 5.129):
                cabochon(m, (0, y, 1.478), 0.069, BRONZE)
            m.poutre((0, 4.42, 1.431), (0, 4.823, 2.136), 0.094, BRONZE, LAITON)
            m.lanterne(0, 3.713, 1.396, 2.456)


def huis(m):
    """Porte rustique à double face sur la pente dénudée de Rēzeru."""
    for s in (-1, 1):
        with m.repere(7 * s):
            jambage(m)
            if m.lisible:
                m.poutre((s * 0.433, 5.096, 0), (s * 1.637, 6.303, 0), 0.439, CHENE, BOIS, 1.017)
                chanfrein(m, (s * 1.317, 5.922, 0), (1.926, 0.294, 2.097), NOYER, BOIS, 0, 0.062)
            m.poutre((0, 3.451, 0), (-2.914 * s, 6.278, 0), 0.777, CHENE, BOIS, 1.522)
    chanfrein(m, (0, 6.494, 0), (18.262, 0.993, 1.944), CHENE, BOIS, 0, 0.073)
    chanfrein(m, (0, 7.282, 0), (19.483, 0.664, 2.74), NOYER, BOIS, 0, 0.097)
    m.toit(19.946, 3.861, 7.469, 1.785, "ardoise", 1.764)
    if m.lisible:
        for i in (0, 1):
            with m.repere(a=i * pi):
                tympan(m, i)
                for s in (-1, 1):
                    imbrication(m, s)
