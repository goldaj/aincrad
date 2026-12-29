"""Galerie rayonnante de la place. Chaque rive porte son demi-arc rampant."""

from math import cos, sin, tan, pi, tau

from maillage import GRÈS, LAITON, BLOC, ÉMAIL, FEU, FER
from bati_formes import ASSISE, IVOIRE, BRONZE, OR, FER_NOIR
from bati_galerie import plafond, soleil
from profils import tour, cercle, cintre, voussure, proportionner

ROSE = "ffe1d2"
CHAIR = "e9b9a2"
OCHRE = "c09763"
PAILLE = "e4be85"
CRYPTES = "816e60"
PATINE = "437f7e"


def demi(z):
    """La rive suit le rayon du plan. 100 secteurs de 3,6°."""
    return (217.0 - z) * tan(pi / 100)


def dalle(m, bas, haut, a, b, teinte, mat, limite):
    """Bande conique. Les seules joues exposées sont aux débouchés des rues."""

    def bord(z, h, k):
        if m.code.startswith("Parvis") and limite & (1 if k < 0 else 2):
            return k * 0.924, h, z
        return k * demi(z), h, z

    A, B, C, D = [bord(z, h, -1) for z, h in ((a, bas), (b, bas), (b, haut), (a, haut))]
    E, F, G, H = [bord(z, h, 1) for z, h in ((a, bas), (b, bas), (b, haut), (a, haut))]
    for q in ([E, A, D, H], [B, F, G, C], [A, E, F, B], [C, G, H, D]):
        m.face(q, teinte, mat)
    if limite & 1:
        m.face([A, B, C, D], teinte, mat)
    if limite & 2:
        m.face([F, E, H, G], teinte, mat)


def pilier(m, x, z, f=1.0, lampe=False):
    """Pied renflé et fût de bronze creux en haut, étiré sous les abaques."""
    centre = x, 0, z
    n = m.echelle(20, 12, 8)

    def profil(couples, teinte, mat):
        tour(m, centre, [(y, f * r) for y, r in couples], teinte, mat, n, nuance=0.025)

    if not m.lisible:
        profil([(-1.3, 1.215), (2.03, 1.22), (9.83, 0.68), (11.15, 1.16), (12.48, 1.38)], OCHRE, LAITON)
        return
    profil(
        [
            (-1.33, 1.214),
            (0.38, 1.214),
            (0.51, 1.125),
            (0.61, 1.123),
            (0.79, 1.209),
            (0.92, 1.23),
            (1.14, 1.18),
            (1.39, 1.01),
            (1.66, 1.01),
            (1.75, 1.205),
            (2.04, 1.21),
        ],
        BRONZE,
        LAITON,
    )
    profil(
        [
            (2.038, 1.21),
            (2.2, 1.139),
            (5.4, 0.969),
            (8.2, 0.771),
            (9.41, 0.63),
            (9.83, 0.646),
            (10.31, 0.707),
            (10.67, 0.931),
            (10.81, 1.111),
        ],
        PAILLE,
        LAITON,
    )
    profil([(10.808, 1.11), (11.18, 1.11), (11.54, 1.32), (11.77, 1.37), (12.21, 1.39)], OCHRE, LAITON)
    m.bloc((x, 11.876, z), (f * 3.012, 0.476, f * 3.017), ASSISE, GRÈS)
    m.bloc((x, 11.556, z), (f * 2.849, 0.169, f * 2.87), OR, LAITON)
    for y, r, t in (
        (0.557, 1.176, 0.062),
        (1.387, 1.062, 0.083),
        (1.711, 1.18, 0.067),
        (2.049, 1.223, 0.071),
        (9.492, 0.681, 0.069),
        (10.7, 1.0, 0.102),
        (11.167, 1.113, 0.092),
    ):
        if m.pres:
            cercle(m, (x, y, z), f * r, t * f, OR, LAITON, n, frontal=False, pans=5)
        elif t > 0.068:
            m.couronne(x, y, z, f * (r + t), t * 1.72, OR, LAITON, n)
    if m.pres:
        for i in range(10):
            a = i * tau / 10

            def sur(y, r):
                return x + f * r * cos(a), y, z + f * r * sin(a)

            m.courbe(
                [sur(2.31, 1.133), sur(5.36, 0.975), sur(8.13, 0.778), sur(9.2, 0.661)],
                [0.036, 0.033, 0.026, 0.014],
                BRONZE,
                LAITON,
                4,
            )
            m.fut(sur(11.18, 1.07), sur(11.49, 1.282), 0.078, 0.174, OR, LAITON, 6)
    if lampe:
        with m.repere(x, 0, z, 0 if z > 0 else pi):
            m.disque(0, 4.307, 1.02, 0.497, BRONZE, LAITON, 10, 0.23)
            m.disque(0, 4.307, 1.142, 0.347, PATINE, ÉMAIL, 10, 0.133)
            m.lanterne(0, 3.567, 1.236, 1.20)


def profil_clef(m):
    """Demi-baie outrepassée. Le col bas ne suit pas le rayon du grand arc."""
    n = m.echelle(15, 9, 6)
    return (
        [(2.141, 12.58), (2.141, 14.115)]
        + [
            (4.248 * cos(a), 17.212 + 3.546 * sin(a))
            for a in (-0.999 + (pi / 2 + 0.999) * i / n for i in range(n))
        ]
        + [(0, 20.758)]
    )


def demi_clef(m, s, k, fin):
    """L'intrados possède une profondeur réelle. Au bout d'une file, la pile est entière."""
    face = k * 13.53
    dos = k * 10.86
    W = demi(face)
    if fin and m.code.startswith("Parvis"):
        m.bloc((s * 0.436, 16.81, (face + dos) * 0.5), (0.927, 9.458, 2.687), ROSE, GRÈS)
        return
    if fin:
        with m.repere(s * W / 2, 0, (face + dos) / 2, 0 if k > 0 else pi):
            m.bloc((0, 16.797, 0), (W + 0.04, 9.444, 2.677), ROSE, GRÈS)
            if m.lisible:
                m.disque(0, 17.521, 1.362, 1.569, BRONZE, LAITON, 20, 0.174)
                m.disque(0, 17.521, 1.471, 1.38, "983f35", ÉMAIL, 16, 0.174)
                if m.pres:
                    soleil(m, 0, 17.52, 1.57, 1.212)
        return
    arc = profil_clef(m)
    for i, ((r, y), (u, t)) in enumerate(zip(arc, arc[1:])):

        def p(a, h, z):
            return s * (demi(z) - a), h, z

        for z, orient in ((face, k), (dos, -k)):
            q = [(0, y, z), p(r, y, z), p(u, t, z), (0, t, z)]
            if s * orient < 0:
                q.reverse()
            m.face(q, ROSE, GRÈS, [(x / 3.4, -h / 2.05) for x, h, _ in q])
        q = [p(r, y, face), p(r, y, dos), p(u, t, dos), p(u, t, face)]
        m.face(q if k * s > 0 else q[::-1], CRYPTES if i % 2 else "ac8b74", GRÈS)
    for y, t in ((12.078, 12.58), (20.758, 21.51)):
        q = [(0, y, face), (s * W, y, face), (s * W, t, face), (0, t, face)]
        m.face(q if k * s > 0 else q[::-1], ROSE, GRÈS)
        q = [(0, y, dos), (s * demi(dos), y, dos), (s * demi(dos), t, dos), (0, t, dos)]
        m.face(q[::-1] if k * s > 0 else q, ROSE, GRÈS)
    if m.lisible:
        pts = [(s * (W - x), y, face + 0.046 * k) for x, y in arc]
        m.courbe(pts, 0.131, CHAIR, GRÈS, n=6, lisser=True)
        if m.pres:
            m.courbe([(x, y, z + 0.119 * k) for x, y, z in pts], 0.035, OR, LAITON, n=4)
            for i, ((r, y), (u, t)) in enumerate(zip(arc[1:], arc[2:])):

                def bord(r, y, d):
                    return s * (W - r * (1 + d)), 17.212 + (y - 17.212) * (1 + d), face + 0.031 * k

                q = [bord(r, y, 0.023), bord(r, y, 0.131), bord(u, t, 0.131), bord(u, t, 0.023)]
                m.face(q if k * s < 0 else q[::-1], IVOIRE if i % 3 else "edccb1", GRÈS)


def epingle(m, x, z, haut):
    """Les fleurons ponctuent la crête et signalent les retours du portique."""
    y = 24.572
    n = m.echelle(12, 8, 5)
    m.bloc((x, 23.01, z), (1.296, 4.333, 1.52), CHAIR, GRÈS)
    m.bloc((x, 25.228, z), (1.477, 0.293, 1.785), IVOIRE, GRÈS)
    tour(
        m,
        (x, y, z),
        [(0.77, 0.35), (1.0, 0.229), (1.281, 0.634), (1.575, 0.233), (haut, 0.045)],
        BRONZE,
        LAITON,
        n,
    )
    if m.lisible:
        m.couronne(x, 25.043, z, 0.888, 0.14, OR, LAITON, n)
        m.fut((x, 26.13, z), (x, 26.388, z), 0.303, 0.2, PATINE, ÉMAIL, n)
        if m.pres:
            for a in (0, pi / 2, pi, 3 * pi / 2):
                m.fut(
                    (x, 25.612, z), (x + 0.732 * cos(a), 26.197, z + 0.732 * sin(a)), 0.154, 0.071, OR, LAITON, 6
                )


def arcades(m):
    limite = int(m.code[-1])
    voute = m.code.startswith("Voute")
    parvis = m.code.startswith("Parvis")
    cote = (-1 if limite == 1 else 1) if parvis else 0
    plafond(m, demi, cote)
    dalle(m, 12.035, 12.589, -13.688, 13.688, ASSISE, GRÈS, limite)
    dalle(m, 12.51, 12.699, -13.791, 13.791, OCHRE, LAITON, limite)
    dalle(m, 21.332, 21.843, -13.622, 13.622, CHAIR, GRÈS, limite)
    dalle(m, 21.79, 22.621, -13.42, 13.42, "dfcdb0", BLOC, limite)
    for k in (-1, 1):
        pilier(m, 0, 12.1 * k, (1.916 if k < 0 else 1.67) if parvis else 1.153, lampe=not parvis)
        for s in (-1, 1):
            fin = limite & (1 if s < 0 else 2)
            if fin:
                if not parvis:
                    pilier(m, s * 5.246, 12.1 * k, 0.847)
            demi_clef(m, s, k, fin)
        z = 13.368 * k
        epingle(m, 0, z, 3.30 if voute else 2.67)
        m.bloc((0, 16.936, z), (1.32, 9.267, 1.045), CHAIR, GRÈS)
        m.bloc((0, 16.94, 13.837 * k), (0.719, 9.025, 0.194), ROSE, GRÈS)
        for y, h, d, c, mat in (
            (12.253, 0.436, 1.734, CHAIR, GRÈS),
            (21.555, 0.376, 1.789, IVOIRE, GRÈS),
            (22.445, 1.523, 1.399, "ffebd4", GRÈS),
            (23.234, 0.217, 1.65, OCHRE, LAITON),
            (24.409, 0.424, 1.468, CHAIR, GRÈS),
            (24.672, 0.149, 1.603, IVOIRE, GRÈS),
        ):
            a = 13.008 * k
            dalle(m, y - h / 2, y + h / 2, a - d / 2, a + d / 2, c, mat, limite)
        # Garde-corps à jours étroits. Un seul retrait depuis la place.
        if m.lisible:
            for i in range(-5, 6):
                if not i or i * cote > 0:
                    continue
                x = demi(z) * i / 5.5
                m.bloc((x, 23.785, 13.04 * k), (0.516, 1.015, 0.668), ROSE, GRÈS)
                if m.pres:
                    m.bloc((x, 24.086, 13.04 * k), (0.737, 0.224, 0.945), IVOIRE, GRÈS)
            for s in (-1, 1):
                m.bloc((0.592 * s, 16.957, 13.91 * k), (0.078, 8.084, 0.078), OR, LAITON)
                for j in range(3):
                    if s != cote:
                        m.bloc((s * (1.297 + j * 1.986), 22.335, 13.733 * k), (0.062, 1.328, 0.065), CHAIR, GRÈS)
            with m.repere(0, 0, 13.932 * k, 0 if k > 0 else pi):
                m.disque(0, 14.134, 0.05, 0.472, BRONZE, LAITON, 10, 0.174)
                m.disque(0, 14.134, 0.156, 0.346, PATINE if voute else "963930", ÉMAIL, 10, 0.116)
        else:
            m.bloc(
                (-cote * (demi(z) - 0.92) / 2, 23.79, 13.03 * k),
                (demi(z) + 0.92 if parvis else demi(z) * 2, 0.952, 0.969),
                "b48a73",
                GRÈS,
            )
    # Retour plein au droit des rues, avec une véritable arche au niveau du sol.
    for s in (-1, 1):
        if not limite & (1 if s < 0 else 2):
            continue
        with m.repere(s * (0.041 if parvis else 5.246), 0, 0, -s * pi / 2):
            n = m.echelle(16, 10, 6)
            profil = [(10.98, 5.75)] + [
                (10.98 * cos(i * pi / (2 * n)), 6.15 + 5.433 * sin(i * pi / (2 * n))) for i in range(n + 1)
            ]
            cintre(m, profil, 24.89, 12.35, 0.93, -0.88, ROSE, GRÈS, voute=CRYPTES)
            if m.lisible:
                voussure(m, profil, 0.935, 0.233, IVOIRE, n=6)
            m.bloc((0, 16.846, 0), (25.096, 8.879, 1.94), CHAIR, GRÈS)
            m.bloc((0, 23.251, 0), (25.101, 1.814, 1.787), ROSE, GRÈS)
            m.bloc((0, 24.336, 0), (25.399, 0.376, 2.146), IVOIRE, GRÈS)
            for e in (-1, 1):
                m.bloc((e * 10.694, 18.028, 0.815), (1.768, 11.78, 1.165), ROSE, GRÈS)
                if m.lisible:
                    if not parvis:
                        m.banniere(e * 9.462, 12.088, 1.255, 1.794, 6.334, "387980")
                        m.lanterne(e * 10.694, 16.836, 1.614, 2.41)
            m.disque(0, 16.328, 1.004, 2.666, BRONZE, LAITON, 20, 0.36)
            m.disque(0, 16.328, 1.215, 2.294, "933e32", ÉMAIL, 24, 0.262)
            if m.lisible:
                soleil(m, 0, 16.328, 1.408, 2.033)
            if m.pres:
                for i in range(-3, 4):
                    m.bloc((i * 2.975, 20.872, 1.016), (1.822, 0.243, 0.318), IVOIRE, GRÈS)
                    m.bloc((i * 2.975, 20.582, 1.032), (0.182, 0.317, 0.181), OR, LAITON)
    # Le mur haut du fond fait lire les embrasures même à contre-jour.
    # Les voies arrière restent ouvertes. Une partie de cette ligne
    # porte le mur bas du parvis, à l'écart de ces franchissements.
    if parvis or m.code.startswith("Terrasse"):
        dalle(m, -0.67, 4.14, -12.74, -11.531, "ccc5aa", BLOC, limite)
        dalle(m, -0.11, 0.631, -12.79, -11.451, ASSISE, GRÈS, limite)
        if m.lisible:
            for s in (-1, 1):
                if s != cote:
                    m.bloc((s * 3.068, 1.734, -11.441), (0.489, 0.423, 0.204), "6a6053", GRÈS)
                    m.bloc((s * 3.068, 1.741, -11.324), (0.247, 0.204, 0.128), FER_NOIR, FER)
    # Les demi-arcs du passage arrière prennent réellement sur les pieds.
    # Leur bord extérieur respecte la même coupe radiale que le parement.
    for s in (-1, 1):
        fin = limite & (1 if s < 0 else 2)
        if s == cote:
            continue
        n = m.echelle(8, 5, 4) * (2 if fin else 1)

        def bas(i, z):
            a = pi * (1 if fin else 0.5) * i / n
            r = 2.623 if fin else demi(z)
            return s * (r - (r - 0.964) * cos(a)), 2.456 + (0.796 if fin else 1.271) * sin(a), z

        for i in range(n):
            col = IVOIRE if i % 2 else "cdbb9d"
            for z, k in ((-11.39, 1), (-12.886, -1)):
                A, B = bas(i, z), bas(i + 1, z)
                q = [A, B, (B[0], 3.852, z), (A[0], 3.852, z)]
                m.face(q if s * k > 0 else q[::-1], col, GRÈS)
            q = [bas(i, -11.39), bas(i + 1, -11.39), bas(i + 1, -12.886), bas(i, -12.886)]
            m.face(q[::-1] if s > 0 else q, ASSISE, GRÈS)
    if m.lisible:
        m.bloc((0, 3.407, -12.1), (2.692, 0.499, 2.426), ASSISE, GRÈS)
        m.bloc((0, 3.632, -12.1), (2.929, 0.142, 2.472), IVOIRE, GRÈS)
    dalle(m, 3.762, 11.992, -12.753, -11.524, "d2c8a9", BLOC, limite)
    dalle(m, 3.7, 4.136, -12.921, -11.347, ASSISE, GRÈS, limite)
    dalle(m, 8.66, 9.053, -12.803, -11.48, IVOIRE, GRÈS, limite)
    if m.lisible:
        for s in (-1, 1):
            for k in (-1, 1):
                if s == cote:
                    continue
                with m.repere(s * 3.186, 0, -12.137 + k * 0.632, 0 if k > 0 else pi):
                    m.bloc((0, 6.265, 0.046), (0.859, 1.949, 0.177), IVOIRE, GRÈS)
                    m.bloc((0, 6.271, 0.155), (0.54, 1.447, 0.086), FER_NOIR, FER)
                    if m.pres:
                        m.bloc((0, 6.265, 0.215), (0.133, 1.19, 0.067), "ffba57", FEU)
                    m.bloc((0, 5.277, 0.046), (1.096, 0.211, 0.427), ASSISE, GRÈS)
    # Fond d'ombre en retrait au niveau de la galerie.
    dalle(m, 12.688, 21.409, -10.423, -9.873, "938c7b", BLOC, limite)
    if m.lisible:
        for x in (-3.453, 0, 3.453):
            if x * cote > 0:
                continue
            m.bloc((x, 17.0, -9.794), (0.729, 8.606, 0.419), "aca287", GRÈS)
            m.bloc((x, 20.462, -9.712), (1.27, 0.606, 0.826), ASSISE, GRÈS)

    # Rehausser uniquement l'arcade, en gardant les raccords au sol et
    # l'angle des claveaux voisins. Dans le maillage Blender Z est vertical.
    proportionner(m, 0, (1.0, 1.132, 1.0))


def ajour(m):
    """Arc de liaison. Seule la partie haute franchit le débouché de la rue."""
    compte = int(m.code[-1])
    demi_angle = compte * pi / 100
    n = m.echelle(12, 8, 5) * compte
    r1, r2 = 203.47, 230.53

    def point(u, y, r):
        a = u * demi_angle
        r = r / cos(pi / 100)
        return (r * sin(a), y, 217.0 - r * cos(a))

    def clef(u):
        # Courbe surbaissée. La retombée disparaît dans le retour de la travée voisine.
        return 9.716 + (9.024 + compte * 0.456) * max(0.0, 1.0 - u * u) ** 0.566

    def bande(u, v, bas, haut, ra, rb, c, mat=GRÈS):
        for r, k in ((ra, 1), (rb, -1)):
            pts = [point(u, bas, r), point(v, bas, r), point(v, haut, r), point(u, haut, r)]
            m.face(pts[::k], c, mat)
        for y, k in ((bas, -1), (haut, 1)):
            m.face([point(u, y, ra), point(v, y, ra), point(v, y, rb), point(u, y, rb)][::k], c, mat)

    for i in range(n):
        u, v = (2 * i / n - 1), (2 * (i + 1) / n - 1)
        a, b = clef(u), clef(v)
        c = "a88a6f" if i % 2 else "c3a588"
        m.face([point(u, a, r1), point(u, a, r2), point(v, b, r2), point(v, b, r1)], c, BLOC)
        for r, k in ((r1, 1), (r2, -1)):
            pts = [point(u, a, r), point(v, b, r), point(v, 24.273, r), point(u, 24.273, r)]
            m.face(pts[::k], ROSE, GRÈS, [(x / 2.54, -y / 1.94) for x, y, z in pts[::k]])
            if m.lisible:
                r0 = r - k * 0.147
                pts = [point(u, a, r0), point(v, b, r0), point(v, b + 1.271, r0), point(u, a + 1.271, r0)]
                m.face(pts[::k], IVOIRE if i % 3 else CHAIR, GRÈS)
                m.face([point(u, a, r), point(v, b, r), point(v, b, r0), point(u, a, r0)][::-k], CHAIR, GRÈS)
            rr = r - 0.64 * k
            bande(u, v, 24.111, 24.556, rr - 0.995, rr + 0.995, CHAIR)
            bande(u, v, 24.548, 25.89, rr - 0.802, rr + 0.802, "efd5c0", BLOC)
            bande(u, v, 25.88, 26.159, rr - 0.91, rr + 0.91, OR, LAITON)
            bande(u, v, 27.331, 27.943, rr - 0.94, rr + 0.94, IVOIRE)
            if not m.lisible:
                bande(u, v, 26.09, 27.42, rr - 0.583, rr + 0.583, CHAIR)
        # Chemin de ronde. Une bande commune ferme les reins de la voûte.
        m.face(
            [point(u, 24.264, r1), point(v, 24.264, r1), point(v, 24.264, r2), point(u, 24.264, r2)],
            ASSISE,
            GRÈS,
        )
    for r, k in ((r1, 1), (r2, -1)):
        if m.lisible:
            for i in range(10 * compte):
                u = (i + 0.5) * 0.2 / compte - 1.0
                x, y, z = point(u, 26.744, r - k * 0.514)
                with m.repere(x, y, z, -u * demi_angle):
                    m.bloc((0, 0, 0), (0.573, 1.253, 0.788), ROSE, GRÈS)
                    if m.pres:
                        m.bloc((0, 0.388, 0), (0.891, 0.237, 0.992), IVOIRE, GRÈS)
            for y, q, rondeur, c in ((0.05, 0.17, 0.227, IVOIRE), (1.307, 0.073, 0.181, OR)):
                pts = [point(j * 2 / n - 1, clef(j * 2 / n - 1) + y, r - k * rondeur) for j in range(n + 1)]
                m.courbe(pts, q, c, GRÈS if y < 1 else LAITON, 6)
            # Nervures sous la baie, taillées depuis le même trait que les douelles.
            for retrait in (1.19, 7.26):
                pts = [point(j * 2 / n - 1, clef(j * 2 / n - 1), r + k * retrait) for j in range(n + 1)]
                m.courbe(pts, 0.248, ASSISE, GRÈS, 8)
        x, y, z = point(0, 23.149, r - k * 0.342)
        with m.repere(x, y, z, 0 if k > 0 else pi):
            m.disque(0, 0, 0, 1.371, BRONZE, LAITON, 16, 0.784)
            if m.lisible:
                soleil(m, 0, 0, 0.389, 1.244)
                m.bloc((0, 3.98, -0.546), (1.314, 5.142, 1.76), CHAIR, GRÈS)
                m.bloc((0, 6.294, -0.546), (1.702, 0.272, 1.867), IVOIRE, GRÈS)
                m.fut((0, 6.442, -0.546), (0, 8.314, -0.546), 0.467, 0.037, OR, LAITON, 8)
