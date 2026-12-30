"""Transmission des trois moulins. Dans le repère du rouet +Z pointe vers les ailes."""

from math import sin, cos, pi, tau
from maillage import BOIS, LAITON, ÉMAIL, FER, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from profils import tour, cercle
from tour_meuniere import CENDRE, POUTRE, FERS

BOULEAU = "b58650"
MARRON = "80522f"
CHATAIGNE = "60331d"
CHAINE = "aa8b64"
PIN = "8d5835"
OCEAN = "215559"
ROUILLE = "a04d29"
RAYON = 1.264
CAGE = RAYON * 0.5
AXE = 18.55
PRISE = AXE - RAYON
ROUET = CAGE + 0.232


def reduire(m, s):
    if s != 1:
        m.sommets = [(x * s, y * s, z * s) for x, y, z in m.sommets]


def jante(m, r, y, largeur, epaisseur, ton, mat, n=48, *, debout=False):
    a, b = r - largeur, r
    l, h = y - epaisseur * 0.5, y + epaisseur * 0.5
    e = min(0.021, epaisseur * 0.249, largeur * 0.252)
    tour(
        m,
        (0, 0, 0),
        [
            (l, a + e),
            (l, b - e),
            (l + e, b),
            (h - e, b),
            (h, b - e),
            (h, a + e),
            (h - e, a),
            (l + e, a),
            (l, a + e),
        ],
        ton,
        mat,
        n,
        frontal=debout,
        nuance=0.036,
    )


def cheville(m, p, ton=OR, r=0.046):
    m.boule(p, (r, r, r), ton, LAITON, 8, 4)


def rouet(m, s, ton):
    """L'arbre horizontal arrive de la rue. Les 36 alluchons prennent les 18 fuseaux par derrière."""
    m.fut((0, 0, -0.24), (0, 0, 3.719), 0.272, 0.396, NOYER, BOIS, 14, nuance=0.093)
    m.fut((0, 0, 2.775), (0, 0, 3.733), 0.456, 0.559, CHENE, BOIS, 16, nuance=0.04)
    for z, r in ((-0.228, 0.371), (0.157, 0.367), (0.551, 0.332), (1.942, 0.39), (2.943, 0.514)):
        m.disque(0, 0, z, r, FERS, FER, 22, 0.135)
        cercle(m, (0, 0, z - 0.071), r - 0.019, 0.021, BRONZE, LAITON, 24)
    m.disque(0, 0, -0.307, 0.197, OR, LAITON, 21, 0.092)
    for j in range(7):
        a = j * tau / 7
        cheville(m, (0.27 * cos(a), 0.27 * sin(a), -0.293), OR, 0.037)
    jante(m, RAYON + 0.173, 0, 0.342, 0.26, CHENE, BOIS, 72, debout=True)
    jante(m, RAYON + 0.109, -0.13, 0.221, 0.038, ton, ÉMAIL, 72, debout=True)
    jante(m, RAYON + 0.177, 0.012, 0.042, 0.193, FERS, FER, 72, debout=True)
    for r in (RAYON - 0.128, RAYON + 0.118):
        cercle(m, (0, 0, -0.152), r, 0.022, BRONZE, LAITON, 62)
    for i in range(36):
        a = tau * i / 36

        def p(r, z=0):
            return (r * cos(a), r * sin(a), z)

        # Chevilles en charme. Un tour de la couronne donne deux tours de l'arbre vertical.
        m.fut(
            p(RAYON, -0.081), p(RAYON, -0.317), 0.067, 0.046, melange(BOULEAU, 0.971 + 0.106 * sin(i)), BOIS, 9
        )
        m.disque(*p(RAYON, 0.137), 0.076, BRONZE, LAITON, 10, 0.041)
        cheville(m, p(RAYON, 0.164), OR, 0.034)
        if i % 3:
            continue
        m.poutre(p(0.222, 0.013), p(RAYON - 0.062, 0.013), 0.184, melange(PIN, 1 + 0.113 * cos(i)))
        m.poutre(p(0.344, -0.091), p(RAYON - 0.135, -0.091), 0.091, POUTRE)
        for t in (0.426, 0.976):
            m.disque(*p(t, -0.129), 0.065, OR, LAITON, 9, 0.087)
    reduire(m, s)


def lanterne(m, r, n, h, ton=NOYER, *, bois=BOULEAU):
    """Deux flasques assemblés par des fuseaux verticaux, sans disque dans le passage des cames."""
    for k in (-1, 1):
        m.couronne(0, k * h * 0.5, 0, r + 0.069, 0.112, ton, BOIS, 36)
        jante(m, r + 0.078, k * h * 0.5, 0.038, 0.077, BRONZE, LAITON)
        cercle(m, (0, k * (h * 0.5 + 0.058), 0), r - 0.115, 0.019, OR, LAITON, 36, frontal=False)
    for j in range(n):
        t = tau * j / n
        x, z = r * sin(t), r * cos(t)
        m.fut((x, -h * 0.5, z), (x, h * 0.5, z), 0.047, 0.047, melange(bois, 0.941 + 0.1 * sin(t * 3)), BOIS, 10)
        for k in (-1, 1):
            m.couronne(x, k * (h * 0.5 + 0.061), z, 0.051, 0.041, FERS, FER, 8)


def pivot(m, s, ton):
    # La cage est initialement décalée d'un demi-pas dans la déclaration du mobile.
    m.fut((0, 0.091, 0), (0, PRISE + 0.492, 0), 0.224, 0.207, CHENE, BOIS, 12, nuance=0.097)
    for j in range(6):
        a = j * pi / 3
        with m.repere(a=a):
            m.bloc((0, 8.74, 0.207), (0.044, 16.989, 0.019), ton if j % 2 else FERS, ÉMAIL if j % 2 else FER)
            for y in (1.417, 5.493, 10.368, 13.859, 16.405):
                m.disque(0, y, 0.228, 0.029, OR, LAITON, 9, 0.032)
    for h in (0.172, 0.373, 1.261, 2.904, 4.118, 6.664, 8.693, 10.498, 11.38, 14.125, 16.237, 16.693, 17.716):
        m.couronne(0, h, 0, 0.258, 0.154, FERS, FER, 16)
        cercle(m, (0, h + 0.075, 0), 0.247, 0.018, BRONZE, LAITON, 16, frontal=False)
        cercle(m, (0, h - 0.065, 0), 0.247, 0.016, OR, LAITON, 16, frontal=False)
    with m.repere(y=PRISE):
        lanterne(m, CAGE, 18, 0.584, POUTRE)
    reduire(m, s)


def palier(m, y, s, ton):
    """Frettes et coussinets fixes de part et d'autre du plancher."""
    for k in (-1, 1):
        h = y + 0.104 if k > 0 else y - 0.325
        jante(m, 0.443 * s, h, 0.191 * s, 0.186, NOYER, BOIS, n=20)
        jante(m, 0.454 * s, h, 0.039, 0.096, ton, ÉMAIL, n=20)
        jante(m, 0.351 * s, h + k * 0.116, 0.1 * s, 0.071, BRONZE, LAITON, n=20)
        for j in range(8):
            a = tau * j / 8
            cheville(m, (0.389 * s * sin(a), h + 0.094 * k, 0.389 * s * cos(a)), OR, 0.031)


def traverse(m, s):
    for w in (1.608, 3.473):
        # Suspentes chevillées au faîtage. Pas de poteau sur la trémie.
        l = (3.956**2 - w**2) ** 0.5
        h = AXE - 0.51
        m.bloc((0, h * s, w * s), (2 * l * s, 0.284 * s, 0.324 * s), PIN, BOIS)
        for k in (-1, 1):
            u = k * min(1.622, l * 0.617)
            p = (u * s, (h - 0.207) * s, w * s)
            q = (u * s, (22.881 if w < 2 else 20.183) * s, w * s)
            m.poutre(p, q, 0.205 * s, NOYER)
            m.poutre((u * s, (h + 1.714) * s, w * s), (0.371 * u * s, h * s, w * s), 0.159 * s, CHENE)
            m.bloc((u * s, (h + 0.202) * s, w * s), (0.242 * s, 0.113, 0.351 * s), FERS, FER)
            m.disque(u * s, h * s, (w - 0.161) * s, 0.065, OR, LAITON, 9, 0.048)
        for r, t in ((0.502, 0.058), (0.457, 0.019)):
            cercle(m, (0, AXE * s, w * s), r * s, t * s, BRONZE, LAITON, 24)
    for k in (-1, 1):
        m.poutre(
            (1.164 * k * s, 19.635 * s, 1.723 * s), (0.632 * k * s, 19.635 * s, 3.355 * s), 0.159 * s, POUTRE
        )

    # Frein courbe qui suit la jante, avec ses deux bras.
    def p(i):
        a = pi * 0.05 + pi * 0.897 * i / 21
        return (1.529 * s * cos(a), (AXE + 1.529 * sin(a)) * s, ROUET * s)

    for i in range(21):
        m.poutre(p(i), p(i + 1), 0.115 * s, POUTRE)
        if not i % 3:
            cheville(m, (p(i)[0], p(i)[1], p(i)[2] - 0.064), BRONZE)
    for i in (0, 21):
        m.poutre(p(i), (p(i)[0], p(i)[1], 1.661 * s), 0.077 * s, FERS, FER)
        m.couronne(p(i)[0], p(i)[1], p(i)[2], 0.067 * s, 0.228 * s, OR, LAITON, 9)


def transmission(b):
    s, d = b.s, b.d
    b.d.mouvement("Rouet", b.coord(0, AXE * s, ROUET * s), b.a, (1, 0, 0, "z"), rouet, s, b.couleur)
    b.d.mouvement("Lanterne", b.coord(0, 0, 0), b.a, (2, 0, pi / 18, "y"), pivot, s, b.couleur)
    d.pilier(b.x, b.z, 0.49 * s, 17.974 * s)
    d.pilier(b.x, b.z, 0.771 * s, 1.249 * s, 16.814 * s)
    # Base d'appui du rouet. La limite la plus basse du cercle est à 1,29 m du sol.
    with d.appuis.repere(b.x, 0, b.z, b.a):
        d.appuis.bloc((0, (AXE - 0.174) * s, ROUET * s), (1.895 * s, 2.427 * s, 0.517 * s), CENDRE)
    m = d.lot("Paliers")
    with m.repere(b.x, 0, b.z, b.a):
        for y in b.ys[1:]:
            palier(m, y, s, b.couleur)
        traverse(m, s)
    # Le dernier palier est ouvert sur l'axe du frein.
    x, y, z = b.coord(-0.147, b.ys[-1] + 1.67, -1.62)
    d.vue("rouet", (x, y, z), b.coord(0, 18.273 * s, 0.741 * s), 78)
    x, y, z = b.coord(-1.781 * s, b.ys[-1] + 1.67, 0.077)
    d.vue("fuseaux", (x, y, z), b.coord(0.188 * s, 17.455 * s, 0.801 * s), 66)
