"""Bras du transept, baies latérales et chevet des deux basiliques de l'atlas."""

from math import cos, sin, tau, pi

from maillage import BLOC, GRÈS, FER, LAITON, ÉMAIL, melange
from bati_formes import CALCAIRE, IVOIRE, ASSISE, FER_NOIR, OR, BRONZE, CHENE, NOYER
from bati_verrieres import verre

ARDOISE_BLEUE = "5b7182"
GRIS = "8d8175"
AMBRE = "c88e54"
RUBIS = "9c4954"
INDIGO = "285065"


def rosace_du_croisillon(m, cote):
    """Rayons de pierre, pétales en émail et ponctuations dans les écoinçons."""
    n = 10 if cote == -1 else 12
    palette = (
        ("5aa2ac", "4077a3", "b45b63", "d59850") if cote == -1 else ("3e779f", "67a996", "ac6866", "d5944f")
    )
    with m.repere(0, 12.086, 0.248):
        tour = m.echelle(32, 20, 12)
        m.disque(0, 0, 0, 4.085, ASSISE, GRÈS, tour, 0.676)
        m.disque(0, 0, 0.569, 3.819, IVOIRE, GRÈS, tour, 0.271)
        m.disque(0, 0, 0.723, 3.565, INDIGO, ÉMAIL, tour, 0.082)
        if m.pres:
            # Deux assises affleurent à des profondeurs différentes.
            for j in range(34):
                a, b = tau * j / 34, tau * (j + 1) / 34
                z = 0.783 if j % 2 else 0.781
                pts = [(r * cos(t), r * sin(t), z) for r, t in ((3.789, a), (4.113, a), (4.113, b), (3.789, b))]
                m.face(pts, melange(CALCAIRE, 1.0 + 0.037 * cos(4.99 * j)), GRÈS)
                for i in (0, 2):
                    u, v = pts[i], pts[i + 1]
                    m.face([(u[0], u[1], 0.428), (v[0], v[1], 0.428), v, u], ASSISE, GRÈS)
                u, v = pts[1], pts[2]
                m.face([(u[0], u[1], 0.428), (v[0], v[1], 0.428), v, u], CALCAIRE, GRÈS)
                u, v = pts[3], pts[0]
                m.face([(u[0], u[1], 0.428), (v[0], v[1], 0.428), v, u], ASSISE, GRÈS)
        for j in range(n):
            angle = tau * j / n

            def point(rayon, decal, z):
                a = angle + decal
                return (cos(a) * rayon, sin(a) * rayon, z)

            def losange(bas, large, haut, demi, z, ton):
                m.face(
                    [point(r, a, z) for r, a in ((bas, 0), (large, -demi), (haut, 0), (large, demi))],
                    ton,
                    ÉMAIL,
                )

            teinte = palette[(j + int(cote == 1)) % 4]
            losange(0.493, 1.857, 3.243, pi * 0.841 / n, 0.772, teinte)
            if not m.lisible:
                continue
            b = pi / n
            m.poutre(point(0.514, b, 0.817), point(3.616, b, 0.817), 0.107, CALCAIRE, GRÈS)
            x, y, _ = point(2.929, b, 0)
            if m.pres:
                m.disque(x, y, 0.815, 0.378, CALCAIRE, GRÈS, 10, 0.138)
                m.disque(x, y, 0.906, 0.272, palette[(j + 2) % 4], ÉMAIL, 9, 0.075)
                losange(1.005, 1.921, 2.797, b * 0.453, 0.79, palette[(j + 1) % 4])
                for s in (-1, 1):
                    m.poutre(point(1.857, s * b * 0.834, 0.806), point(3.245, 0, 0.806), 0.077, IVOIRE, GRÈS)
                    m.poutre(point(0.554, 0, 0.805), point(1.857, s * b * 0.834, 0.805), 0.067, CALCAIRE, GRÈS)
                # Liserés entre le verre et le plomb.
                x, y, _ = point(1.887, 0, 0)
                m.disque(x, y, 0.851, 0.11, OR, LAITON, 8, 0.116)
        m.disque(0, 0, 0.846, 0.681, CALCAIRE, GRÈS, 18, 0.294)
        m.disque(0, 0, 1.016, 0.518, AMBRE, LAITON, 16, 0.111)
        m.disque(0, 0, 1.12, 0.33, RUBIS, ÉMAIL, 12, 0.119)


def lancettes(m, centre, n, pas, bas, haut, mode):
    """Meneaux jumelés et coupure sous l'oculus de chaque baie."""
    largeur = n * pas
    h = haut - bas
    y = (haut + bas) / 2
    m.bloc((centre, y, 0.164), (largeur + 0.41, h + 0.46, 0.51), GRIS, GRÈS)
    if not m.pres:
        # Conserver le cintre et les séparations des baies sur les relais.
        div = m.echelle(12, 9, 6)
        for i in range(div):
            m.face(
                [(centre, haut, 0.497)]
                + [
                    (
                        centre + largeur * 0.49 * cos(pi * j / div),
                        haut + largeur * 0.49 * sin(pi * j / div),
                        0.497,
                    )
                    for j in (i, i + 1)
                ],
                INDIGO,
                ÉMAIL,
            )
        for k in range(n):
            xx = centre + (k - (n - 1) / 2) * pas
            m.panneau((xx, y, 0.496), (pas - 0.143, 0, 0), (0, h, 0), "457889", ÉMAIL)
            if k and m.lisible:
                m.bloc((xx - pas / 2, y - 0.155, 0.57), (0.201, h - 0.29, 0.321), CALCAIRE, GRÈS)
        m.bloc((centre, bas - 0.234, 0.403), (largeur + 1.212, 0.469, 1.078), IVOIRE, GRÈS)
        if m.lisible:
            m.arc(centre, haut, 0.497, largeur * 0.5, 0.467, 0.638, CALCAIRE, GRÈS, 0.978, 9)
        return
    m.disque(centre, haut + 0.03, 0.172, largeur * 0.5 + 0.167, ASSISE, GRÈS, 20, 0.437)
    m.disque(centre, haut + 0.074, 0.406, largeur * 0.5 - 0.068, INDIGO, ÉMAIL, 18, 0.141)
    for k in range(n):
        xx = centre + (k - (n - 1) / 2) * pas
        verre(m, xx, y, 0.517, pas - 0.171, h - 0.011, k + mode)
        if m.lisible:
            m.disque(xx, haut - 0.316, 0.504, pas * 0.443, "63989e", ÉMAIL, 12, 0.147)
            m.arc(xx, haut - 0.307, 0.59, pas * 0.411, 0.184, 0.285, CALCAIRE, GRÈS, 1.06, 9)
        if k:
            m.bloc((xx - pas / 2, y - 0.155, 0.57), (0.201, h - 0.29, 0.321), CALCAIRE, GRÈS)
    m.bloc((centre, bas - 0.234, 0.403), (largeur + 1.212, 0.469, 1.078), IVOIRE, GRÈS)
    if not m.lisible:
        return
    m.arc(centre, haut, 0.497, largeur * 0.5, 0.467, 0.638, CALCAIRE, GRÈS, 0.978, 15)
    for s in (-1, 1):
        m.bloc((centre + s * (largeur / 2 + 0.213), y, 0.489), (0.422, h, 0.609), IVOIRE, GRÈS)
    m.disque(centre, haut + largeur * 0.273, 0.536, largeur * 0.113, IVOIRE, GRÈS, 13, 0.194)
    m.disque(centre, haut + largeur * 0.273, 0.675, largeur * 0.079, AMBRE, ÉMAIL, 12, 0.126)
    if m.pres:
        for i in (-1, 1):
            m.bloc((centre, y + h * 0.207 * i, 0.681), (largeur, 0.112, 0.131), BRONZE, LAITON)
        m.bloc((centre, bas - 0.506, 0.349), (largeur + 0.994, 0.121, 0.931), ASSISE, GRÈS)


def porche(m, cote):
    # Le retour des deux chambranles borde la porte sans saillir de la boîte de marche.
    m.bloc((0, 2.117, 0.028), (5.967, 5.707, 0.527), GRIS, BLOC)
    m.vantaux(0, 0.31, 4.326, 4.457, NOYER if cote == -1 else CHENE, IVOIRE, haut=0.11)
    # Le verre occupe seulement le tympan au-dessus du linteau.
    arc = m.echelle(19, 13, 8)
    for i in range(arc):
        m.face(
            [(0, 4.788, 0.539)]
            + [(2.4 * cos(pi * j / arc), 4.788 + 2.4 * sin(pi * j / arc), 0.539) for j in (i, i + 1)],
            INDIGO,
            ÉMAIL,
        )
    m.bloc((0, 4.787, 0.701), (5.127, 0.329, 0.446), IVOIRE, GRÈS)
    for s in (-1, 1):
        m.bloc((s * 2.968, 1.911, 0.419), (1.142, 5.779, 0.836), CALCAIRE, GRÈS)
        m.bloc((s * 2.989, 0.054, 0.576), (1.263, 1.185, 0.908), ASSISE, GRÈS)
        m.bloc((s * 2.966, 4.597, 0.614), (1.517, 0.492, 1.126), IVOIRE, GRÈS)
        if m.lisible:
            for j in range(2):
                m.colonne(
                    s * (2.53 + 0.449 * j),
                    0.704 + 0.069 * j,
                    0.496,
                    4.461,
                    0.225,
                    IVOIRE if not j else CALCAIRE,
                    GRÈS,
                    9,
                )
            m.bloc((s * 4.081, 3.874, 0.431), (0.216, 0.211, 1.016), BRONZE, LAITON)
            m.lanterne(s * 4.081, 3.093, 0.744, 1.73)
        if m.pres:
            m.bloc((s * 1.097, 2.685, 0.597), (2.052, 0.124, 0.116), BRONZE, LAITON)
            m.disque(s * 0.22, 1.313, 0.593, 0.143, OR, LAITON, 9, 0.123)
    m.bloc((0, -0.212, 0.635), (5.292, 0.622, 0.967), CALCAIRE, GRÈS)
    m.arc(0, 4.788, 0.611, 2.385, 0.68, 0.654, CALCAIRE, GRÈS, 1.0, m.echelle(19, 13, 8))
    if m.lisible:
        m.arc(0, 4.788, 0.782, 3.064, 0.309, 0.633, IVOIRE, GRÈS, 1.0, 19)
        for i in range(-4, 5):
            a = i * pi / 9
            m.poutre((0, 4.813, 0.681), (sin(a) * 2.437, 4.813 + cos(a) * 2.437, 0.681), 0.088, BRONZE, LAITON)
        m.disque(0, 4.893, 0.771, 0.577, BRONZE, LAITON, 14, 0.223)
        m.disque(0, 4.931, 0.907, 0.382, "ad5150", ÉMAIL, 14, 0.126)


def pile(m, x, haute, tour=False):
    """Les renforts démarrent sur un socle bien ancré et suivent le nu du mur."""
    m.bloc((x, haute * 0.5 - 0.336, 0.311), (1.367, haute + 0.75, 0.799), IVOIRE, GRÈS)
    if not m.lisible and not tour:
        return
    m.bloc((x, 0.817, 0.451), (1.765, 3.131, 0.996), ASSISE, GRÈS)
    m.bloc((x, 2.369, 0.519), (1.939, 0.457, 1.073), CALCAIRE, GRÈS)
    m.bloc((x, haute, 0.488), (1.993, 0.755, 1.245), CALCAIRE, GRÈS)
    if m.lisible:
        m.bloc((x, haute - 0.617, 0.527), (1.604, 0.413, 1.072), ASSISE, GRÈS)
        m.bloc((x, (haute + 1.815) / 2, 0.754), (0.614, haute - 2.377, 0.538), CALCAIRE, GRÈS)
        if m.pres:
            m.bloc((x, (haute + 1.892) / 2, 1.011), (0.124, haute - 3.482, 0.105), IVOIRE, GRÈS)
    if tour:
        m.bloc((x, haute + 0.93, 0.303), (1.43, 1.521, 1.463), CALCAIRE, GRÈS)
        m.fut(
            (x, haute + 1.604, 0.303),
            (x, haute + 4.562, 0.303),
            1.138,
            0.077,
            ARDOISE_BLEUE,
            GRÈS,
            4,
            angle=pi / 4,
        )
        if m.lisible:
            m.boule((x, haute + 4.48, 0.303), (0.184,) * 3, OR, LAITON, 8, 4)


def croisillon(m, cote):
    """Les bouts du transept ferment les deux perspectives arrivant de l'est et de l'ouest."""
    with m.repere(cote * 44.471, 0.0, -18.0, -cote * pi / 2):
        m.bloc((0, 16.629, 0.257), (27.112, 1.547, 1.224), ASSISE, GRÈS)
        m.bloc((0, 17.303, 0.451), (27.627, 0.476, 1.565), IVOIRE, GRÈS)
        for k in (-1, 1):
            m.bloc((k * 8.01, 0.27, 0.254), (10.91, 1.887, 0.612), ASSISE, GRÈS)
            m.bloc((k * 8.01, 1.29, 0.379), (10.937, 0.275, 0.855), CALCAIRE, GRÈS)
            pile(m, k * 12.424, 16.949, True)
            pile(m, k * 5.011, 16.92)
            lancettes(m, k * 8.752, 2, 2.032, 3.071, 12.313, int(k > 0) + cote)
            if m.lisible:
                # La tringle des bannières s'appuie sur le dos de cette
                # agrafe, jusque dans la pile et au relais intermédiaire.
                m.bloc((k * 5.012, 12.967, 0.864), (1.549, 0.263, 0.724), BRONZE, LAITON)
                m.bloc((k * 5.012, 12.967, 1.409), (0.193, 0.164, 0.585), BRONZE, LAITON)
                m.banniere(k * 5.012, 12.967, 1.679, 1.336, 5.369, "864654" if cote < 0 else "467586")
                m.bloc((k * 8.752, 1.993, 0.428), (3.544, 0.827, 0.511), GRIS, GRÈS)
                for i in range(-3, 4):
                    m.bloc((k * 8.752 + i * 0.428, 1.991, 0.697), (0.197, 0.601, 0.097), FER_NOIR, FER)
            if m.pres:
                for i in range(8):
                    m.bloc((k * (0.744 + 1.478 * i), 16.285, 0.928), (0.678, 0.412, 0.364), CALCAIRE, GRÈS)
        porche(m, cote)
        rosace_du_croisillon(m, cote)


def retours(m):
    """Baies et lits de fondation des quatre côtés des chapelles transversales."""
    for face in (-1, 1):
        for cote in (-1, 1):
            with m.repere(cote * 33.097, 0.0, -18 + face * 12.495, 0.0 if face == 1 else pi):
                m.bloc((0, 0.368, 0.219), (22.584, 2.165, 0.627), ASSISE, GRÈS)
                m.bloc((0, 1.453, 0.328), (22.573, 0.348, 0.767), IVOIRE, GRÈS)
                m.bloc((0, 16.737, 0.318), (22.708, 1.18, 1.161), CALCAIRE, GRÈS)
                for k in (-1, 0, 1):
                    m.baie(k * 6.449, 8.373, 0.109, 3.16, 8.768, arc=True, barres=True)
                    if m.lisible:
                        m.bloc((k * 6.449, 3.622, 0.335), (4.217, 0.496, 0.813), CALCAIRE, GRÈS)
                for k in (-1, 1):
                    pile(m, k * 3.23, 15.557)
                    pile(m, k * 9.671, 15.557)


def tambour_clocher(m, cote):
    """Bandeaux et baies étroites du clocher, hors des pans qui rentrent dans la nef."""
    m.couronne(0, 12.0, 0, 10.96, 30.0, CALCAIRE, BLOC, 12)
    m.couronne(0, 0.655, 0, 10.993, 2.973, ASSISE, BLOC, 12)
    m.couronne(0, 2.245, 0, 11.009, 0.357, IVOIRE, GRÈS, 12)
    m.couronne(0, 24.419, 0, 11.277, 0.908, ASSISE, GRÈS, 12)
    m.couronne(0, 26.843, 0, 11.604, 0.911, IVOIRE, GRÈS, 12)
    for i in range(12):
        a = (i + 0.5) * tau / 12
        if sin(a) * cote > 0.6:
            continue
        with m.repere(0, 0, 0, a):
            m.baie(0, 13.196, 10.582, 1.539, 9.083, barres=True, arc=True)
            if not m.lisible:
                continue
            m.bloc((0, 8.472, 10.669), (2.329, 0.391, 0.49), CALCAIRE, GRÈS)
            m.bloc((0, 3.966, 10.643), (1.766, 1.326, 0.203), ASSISE, GRÈS)
            m.bloc((0, 3.966, 10.759), (1.336, 0.932, 0.078), INDIGO, ÉMAIL)
            m.bloc((0, 3.229, 10.726), (1.922, 0.212, 0.405), IVOIRE, GRÈS)
            if m.pres:
                for j in range(-2, 3):
                    m.bloc((0.25 * j, 3.966, 10.816), (0.087, 1.17, 0.109), FER_NOIR, FER)
                m.disque(0, 20.963, 10.598, 1.269, ASSISE, GRÈS, 14, 0.529)
                m.disque(0, 20.963, 10.866, 0.931, INDIGO, ÉMAIL, 14, 0.199)
                m.disque(0, 20.963, 10.982, 0.449, AMBRE, ÉMAIL, 10, 0.149)
                for s in (-1, 1):
                    m.bloc((s * 1.019, 13.017, 10.64), (0.366, 9.079, 0.311), IVOIRE, GRÈS)


def chevet(m):
    with m.repere(0.0, 0.0, -58.472, pi):
        m.bloc((0.0, 0.804, 0.287), (43.37, 3.055, 0.721), ASSISE, GRÈS)
        m.bloc((0.0, 2.211, 0.433), (43.613, 0.39, 0.993), CALCAIRE, GRÈS)
        m.bloc((0.0, 24.771, 0.471), (44.293, 1.175, 1.239), CALCAIRE, GRÈS)
        for k in (-1, 1):
            for x in (4.454, 12.338, 20.254):
                pile(m, k * x, 24.682, x > 20)
            for x in (8.373, 16.272):
                lancettes(m, k * x, 2, 1.781, 4.683, 16.451, int(x))
            if m.lisible:
                m.poutre((k * 24.032, 25.372, 2.593), (0, 38.527, 2.593), 0.619, CALCAIRE, GRÈS)
        lancettes(m, 0.0, 3, 1.945, 3.892, 14.883, 1)
        m.rosace(0, 20.701, 0.657, 2.872, "5393a4")
        if m.lisible:
            m.rosace(0, 29.363, 2.602, 2.167, "b86d67")
            for k in (-1, 1):
                m.bloc((k * 4.454, 22.654, 0.863), (1.759, 0.263, 0.733), BRONZE, LAITON)
                m.bloc((k * 4.454, 22.654, 1.402), (0.188, 0.164, 0.625), BRONZE, LAITON)
                m.banniere(k * 4.454, 22.654, 1.68, 1.511, 5.276, "446887")
