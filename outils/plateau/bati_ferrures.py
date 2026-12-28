"""Fer posé à froid sur l'avant-corps du Palais. L'arc central et les flèches restent en place."""

from math import cos, sin, tau, pi, sqrt

from maillage import FER, ÉMAIL, LAITON, melange
from bati_formes import FER_NOIR, OR, BRONZE
from bati_relief import chanfrein, cabochon, ecusson, anneau, relief, palmette


NUIT = "192635"
FONTE = "2f4155"
LAME = "5e7285"
POLI = "93a6ae"
BLEU = "417b8f"
LAITON_FUME = "9e7547"


def battant(m, s):
    """Trois rangs de plats martelés et leurs traverses. Le joint des vantaux reste sombre."""
    x0 = 5.2 * s
    if not m.lisible:
        for y in (0.844, 4.004, 8.684, 12.722):
            m.bloc((x0, y, 136.826), (9.871, 0.476, 0.384), FER_NOIR, FER)
        return
    for i in range(4):
        x = s * (1.281 + 2.42 * i)
        for j, (bas, haut) in enumerate(((1.179, 3.737), (4.248, 8.358), (9.003, 12.207))):
            taille = haut - bas
            y = (bas + haut) * 0.5
            couleur = melange(("35495c", "253950", "2f4254")[j], 0.927 + 0.099 * cos(i * 7.616 + j * 0.383))
            ecusson(m, (x, y, 136.699), 2.251, taille, 0.233, couleur, FER, 0.134)
            if m.pres:
                # Ligne d'assemblage étroite sous chaque plat et retour sur les deux angles.
                m.bloc((x, y - taille * 0.5 + 0.132, 136.823), (1.524, 0.043, 0.039), LAME, FER)
                for k in (-1, 1):
                    cabochon(m, (x + 0.766 * k, y + taille * 0.5 - 0.217, 136.807), 0.068, LAME, FER)
        if i > 0:
            chanfrein(
                m,
                (s * (2.432 + 0.059 * (i - 1) + 2.379 * (i - 1)), 6.282, 136.789),
                (0.182, 12.908, 0.387),
                FER_NOIR,
                FER,
                1,
                0.054,
            )
    # Les pentures de profondeurs voisines reprennent leurs gonds contre le piédroit.
    for j, y in enumerate((0.786, 3.987, 8.681, 12.535)):
        h = (0.702, 0.406, 0.588, 0.639)[j]
        chanfrein(m, (x0, y, 136.91), (9.862, h, 0.317), LAME if j in (0, 3) else FER_NOIR, FER, 0, 0.071)
        m.bloc((x0, y + 0.024, 137.067), (9.671, h * 0.56, 0.067), FONTE, FER)
        if m.pres:
            for i in range(8):
                if j == 1 and i == 1:
                    continue
                x = s * (0.592 + i * 1.311)
                cabochon(
                    m,
                    (x, y + 0.027, 137.091),
                    0.091 if j != 1 else 0.078,
                    BRONZE if i % 2 else LAME,
                    LAITON if i % 2 else FER,
                )
            if j in (0, 3):
                m.bloc((x0, y - h * 0.379, 137.055), (9.589, 0.053, 0.051), LAITON_FUME, LAITON)
        if j in (0, 2, 3):
            ecusson(m, (s * 9.408, y, 136.984), 1.134, h + 0.591, 0.284, FONTE, FER, 0.168)
            m.fut((s * 9.669, y - 0.506, 137.118), (s * 9.669, y + 0.586, 137.118), 0.172, 0.172, NUIT, FER, 10)
            if m.pres:
                for t in (-1, 1):
                    m.fut(
                        (s * 9.669, y + 0.414 * t - 0.039, 137.118),
                        (s * 9.669, y + 0.414 * t + 0.043, 137.118),
                        0.197,
                        0.197,
                        BRONZE,
                        LAITON,
                        10,
                    )
                    cabochon(m, (s * 9.031, y + 0.243 * t, 137.117), 0.081, POLI, FER)
    chanfrein(m, (s * 0.186, 6.35, 136.913), (0.217, 13.314, 0.311), LAME, FER, 1, 0.041)
    # Deux poignées massives, l'anneau est tenu par une chape fixée sur le moyeu.
    with m.repere(s * 1.402, 3.991, 137.128):
        m.disque(0, 0, -0.076, 0.745, FONTE, FER, 16, 0.183)
        anneau(m, (0, 0, 0.029), 0.659, 0.114, 0.19, POLI, FER, 16)
        m.bloc((0, -0.481, 0.101), (0.232, 0.538, 0.316), LAME, FER)
        anneau(m, (0, -0.995, 0.181), 0.586, 0.124, 0.143, BRONZE, LAITON, m.echelle(20, 12, 8), True)
        if m.pres:
            m.bloc((0, -0.544, 0.264), (0.147, 0.377, 0.162), OR, LAITON)
            for i in (-1, 1):
                cabochon(m, (i * 0.544, 0.196, 0.137), 0.063, OR)
        # L'ancienne poignée reste enchâssée au centre.
    # Les plaques ont la même trame sur les deux vantaux. Les liens hauts
    # évoquent les nervures de l'oculus sans introduire d'inscription.
    for x in (3.616, 6.046):
        for j in (1, 2):
            y = (6.271, 10.631)[j - 1]
            haut = (1.705, 1.321)[j - 1]
            with m.repere(x * s, y, 136.822):
                relief(m, (0, 0, 0), [(0, -haut), (0.794, 0), (0, haut), (-0.794, 0)], 0.136, FONTE, FER, 0.119)
                palmette(m, (0, -haut * 0.927, 0.069), haut * 1.854, 1.26, 0.158, 0, LAME, FER)
                if m.pres:
                    cabochon(m, (0, -0.105, 0.206), 0.158, LAITON_FUME)


def montant(m, s):
    """La rainure bleue demeure en retrait de deux bandes de protection."""
    x = 10.678 * s
    chanfrein(m, (x, 6.537, 136.929), (0.804, 10.464, 0.196), FONTE, FER, 1, 0.041)
    for k in (-1, 1):
        m.bloc((x + 0.4 * k, 6.44, 136.999), (0.124, 10.75, 0.219), LAME, FER)
    for y, h in ((0.585, 1.527), (12.348, 0.815)):
        chanfrein(m, (x, y, 136.887), (2.401, h, 0.681), FER_NOIR, FER, 0, 0.093)
        m.bloc((x, y + h * 0.362, 137.142), (2.464, 0.143, 0.278), POLI, FER)
        if m.lisible:
            ecusson(m, (x, y, 137.212), 1.937, h * 0.523, 0.19, NUIT, FER)
            for k in (-1, 1):
                cabochon(m, (x + 0.724 * k, y, 137.302), 0.093, BRONZE)
    if m.pres:
        for k in (-1, 1):
            for i in range(7):
                cabochon(m, (x + 0.689 * k, 1.924 + i * 1.522, 136.907), 0.094, FONTE, FER)
        for i in range(5):
            m.bloc((x, 2.088 + i * 2.114, 137.173), (0.848, 0.063, 0.219), BRONZE, LAITON)


def voussure(m):
    """Deux arcs minces encadrent la rangée de tôles bombées."""
    if not m.lisible:
        return
    for r in (10.234, 11.754):
        m.arc(0, 12.26, 136.389, r, 0.172, 0.31, FONTE, FER, 1.0, m.echelle(32, 18, 9))
    n = 21
    for i in range(n):
        t = (i + 0.5) * pi / n
        w = 0.471 * pi / n
        profil = [
            (r * cos(t + u), r * sin(t + u)) for r, u in ((10.523, -w), (11.687, -w), (11.687, w), (10.523, w))
        ]
        teinte = LAME if i % 2 else "748895"
        relief(m, (0, 12.26, 136.447), profil, 0.178, teinte, FER, 0.006)
        x, y = 11.037 * cos(t), 12.26 + 11.037 * sin(t)
        if m.pres:
            cabochon(m, (x, y, 136.531), 0.116, LAITON_FUME)
    ecusson(m, (0, 23.311, 136.587), 1.761, 2.162, 0.496, FONTE, FER, 0.203)
    palmette(m, (0, 22.403, 136.824), 1.842, 1.173, 0.181, 0, POLI, FER)
    # L'arc restait en porte-à-faux à la naissance de ses deux montants.
    m.bloc((0, 12.49, 136.141), (20.018, 0.66, 0.657), FONTE, FER)
    with m.repere(0, 16.921, 136.457):
        n = m.echelle(32, 20, 12)
        m.disque(0, 0, -0.247, 4.031, NUIT, FER, n, 0.686)
        anneau(m, (0, 0, 0.299), 4.159, 0.314, 0.536, LAME, FER, n)
        anneau(m, (0, 0, 0.591), 3.938, 0.073, 0.143, BRONZE, LAITON, n)
        anneau(m, (0, 0, 0.621), 1.324, 0.16, 0.427, POLI, FER, n)
        # Si le cabochon émet, le métal adjacent doit laisser respirer le bleu.
        for i in range(12):
            a = tau * (i + 0.5) / 12
            palmette(m, (1.364 * cos(a), 1.364 * sin(a), 0.358), 2.319, 1.078, 0.192, a - pi / 2, BLEU, ÉMAIL)
            if m.pres:
                cabochon(m, (4.031 * cos(a), 4.031 * sin(a), 0.563), 0.103, OR)
    # Les branches sont prises dans la tôle du tympan et dans le cercle.
    for s in (-1, 1):
        m.poutre((s * 3.1, 14.603, 136.306), (s * 9.461, 12.662, 136.306), 0.398, LAME, FER)
        m.poutre((s * 3.972, 17.177, 136.289), (s * 8.784, 17.209, 136.289), 0.226, LAME, FER)
        m.poutre((s * 2.921, 19.442, 136.219), (s * 4.596, 21.33, 136.219), 0.269, LAME, FER)
        if m.pres:
            m.bloc((s * 12.759, 7.383, 135.702), (0.737, 15.284, 0.47), LAME, FER)
            for y in (1.376, 4.333, 7.647, 11.076, 14.442):
                m.bloc((s * 12.759, y, 135.796), (1.237, 0.891, 0.574), FER_NOIR, FER)
                cabochon(m, (s * 12.759, y, 136.078), 0.155, BRONZE)


def pile_du_hall(m, s):
    """Lits pliés et rivets sur les trois côtés de chaque socle saillant."""
    with m.repere(s * 21.651, 0, 132.0):
        # Surfaces d'origine du piédroit, Z = 3.03 et du socle, Z = 4.007.
        for y, w, h, d, ton in [
            (0.178, 8.114, 1.001, 8.211, FONTE),
            (3.616, 8.096, 0.697, 8.133, LAME),
            (4.288, 7.692, 0.476, 7.861, FER_NOIR),
            (4.766, 5.931, 0.547, 7.107, POLI),
            (20.581, 6.301, 1.25, 7.033, FONTE),
            (23.339, 8.237, 0.751, 8.037, FER_NOIR),
        ]:
            chanfrein(m, (0, y, 0), (w, h, d), ton, FER, 0, 0.113)
        if not m.lisible:
            return
        for direction in (0, 1, -1):
            with m.repere(a=direction * pi / 2):
                z = 3.943 if direction else 4.007
                for i in (-1, 0, 1):
                    x = i * 2.413
                    ecusson(m, (x, 1.939, z), 2.323, 2.543, 0.121, FONTE, FER, 0.118)
                    ecusson(m, (x, 1.934, z + 0.062), 1.941, 2.166, 0.108, FER_NOIR, FER, 0.104)
                    if m.pres:
                        if not i:
                            m.disque(x, 1.931, z + 0.115, 0.749, LAME, FER, 12, 0.095)
                            anneau(m, (x, 1.931, z + 0.169), 0.678, 0.103, 0.079, LAITON_FUME, LAITON, 12)
                            for k in range(6):
                                a = k * tau / 6
                                palmette(m, (x, 1.931, z + 0.155), 0.642, 0.267, 0.051, a, FONTE, FER)
                            cabochon(m, (x, 1.931, z + 0.163), 0.182, POLI, FER, 8, 0.411)
                        else:
                            for j in (-1, 0, 1):
                                m.bloc((x + j * 0.37, 1.97, z + 0.111), (0.152, 1.276, 0.108), NUIT, FER)
                        for t in (-1, 1):
                            for j in (-1, 1):
                                cabochon(m, (x + t * 0.785, 1.927 + j * 0.86, z + 0.109), 0.079, BRONZE)
        # Le fût cannelé se termine dans le larmier, sous le fronton.
        for y, h, w, ton in (
            (4.018, 0.154, 7.863, BRONZE),
            (5.118, 0.323, 5.621, FER_NOIR),
            (20.868, 0.31, 7.149, LAME),
        ):
            m.bloc((0, y, 0), (w, h, 7.711), ton, LAITON if ton == BRONZE else FER)
        for k in (-1, 0, 1):
            x = k * 1.29
            chanfrein(m, (x, 12.527, 3.059), (0.944, 15.424, 0.619), NUIT, FER, 1, 0.159)
            m.bloc((x, 12.597, 3.387), (0.277, 14.902, 0.156), LAME, FER)
            if m.pres:
                for y in (5.583, 9.034, 12.503, 16.001, 19.499):
                    cabochon(m, (x, y, 3.449), 0.103, POLI, FER)
        for k in (-1, 1):
            m.bloc((k * 2.071, 12.636, 2.511), (0.36, 15.128, 1.207), LAME, FER)
            m.poutre((k * 1.797, 18.617, 2.822), (k * 3.416, 21.026, 3.563), 0.549, FONTE, FER)
        for k in range(-2, 3):
            ecusson(m, (k * 1.52, 21.989, 3.984), 1.362, 1.79, 0.402, LAME, FER, 0.174)
            palmette(m, (k * 1.52, 21.24, 4.172), 1.472, 0.784, 0.219, 0, POLI, FER)


def couronnement(m):
    """Un même dessin relie les arcs des deux flèches, les consoles et le disque supérieur."""
    if not m.lisible:
        return
    # Un lit épais relie vraiment le fronton aux deux consoles.
    m.bloc((0, 23.713, 134.417), (54.484, 0.591, 2.492), LAME, FER)
    anneau(m, (0, 28.46, 135.565), 4.193, 0.359, 0.358, FONTE, FER, 24)
    anneau(m, (0, 28.46, 135.898), 3.201, 0.134, 0.227, FONTE, FER, 24)
    m.disque(0, 28.46, 136.021, 0.778, LAME, FER, 10, 0.309)
    if m.pres:
        cabochon(m, (0, 28.46, 136.162), 0.381, BRONZE)
        for i in range(16):
            a = tau * (i + 0.5) / 16
            cabochon(m, (4.009 * cos(a), 28.46 + 4.009 * sin(a), 135.741), 0.111, POLI, FER)
    for s in (-1, 1):
        m.poutre((s * 6.811, 24.091, 134.929), (s * 6.811, 32.243, 134.929), 0.41, FONTE, FER)
        m.poutre((s * 4.241, 26.917, 134.862), (s * 11.881, 29.425, 134.862), 0.191, LAME, FER)
        for i in range(5):
            x = s * (8.764 + i * 2.91)
            h = 7.21 - i * 1.325
            m.bloc((x, 24.187 + h * 0.5, 134.857), (0.277, h, 0.25), LAME, FER)
        # La bride traverse le vide entre la traverse de chaque bannière et l'avant-corps.
        m.bloc((s * 28.0, 22.87, 132.021), (4.807, 0.449, 1.522), FONTE, FER)
        m.bloc((s * 28.0, 22.873, 132.745), (0.469, 0.367, 0.788), LAME, FER)
        for i in range(3):
            x = (24.7 + i * 4.021) * s
            chanfrein(m, (x, 4.167, 132.049), (1.269, 1.133, 1.61), FER_NOIR, FER, 0, 0.111)
            m.bloc((x, 7.871, 132.677), (0.863, 1.887, 0.147), LAME, FER)
            if m.pres:
                for t in (-1, 1):
                    m.bloc((x + t * 0.407, 12.578, 132.619), (0.105, 8.273, 0.226), LAME, FER)
                cabochon(m, (x, 7.878, 132.747), 0.259, BRONZE)


def console_basse(m, largeur, sortie, haut=4.131):
    """Reprendre le pied d'un contrefort contre le mur jusqu'au-dessus de la marche.

    Le nu du mur est en Z = 0. La console commence à 2,51 m et rejoint la partie
    haute du contrefort sans couper la ruelle, y compris au niveau le plus lointain.
    """
    x = largeur * 0.5
    niveaux = []
    for y, z in ((-0.769, 0.197), (2.511, 0.197), (haut - 0.216, sortie), (haut, sortie)):
        niveaux.append([(-x, y, -0.378), (x, y, -0.378), (x, y, z), (-x, y, z)])
    for n, (bas, sommet) in enumerate(zip(niveaux, niveaux[1:])):
        for i in range(4):
            j = (i + 1) % 4
            m.face([bas[j], bas[i], sommet[i], sommet[j]], (FONTE, LAME, FER_NOIR)[n], FER)
    m.face(niveaux[0], NUIT, FER)
    m.face(niveaux[-1][::-1], FONTE, FER)
    if m.lisible:
        m.bloc((0, 0.332, 0.151), (largeur + 0.061, 0.302, 0.141), LAME, FER)
        m.bloc((0, 2.38, 0.141), (largeur + 0.043, 0.176, 0.173), LAME, FER)
    if m.pres:
        for k in (-1, 1):
            m.bloc((k * largeur * 0.341, 1.431, 0.187), (0.093, 1.772, 0.078), NUIT, FER)
            for y in (0.673, 2.146):
                cabochon(m, (k * largeur * 0.341, y, 0.219), 0.047, BRONZE, LAITON, 6, 0.487)


def naissance_du_tambour(m):
    """Le tambour est porté à la rencontre des deux blocs du grand hall."""
    m.fut((0, 2.612, 84), (0, 3.862, 84), 36.381, 43.7, FONTE, FER, 32)
    m.couronne(0, 17.705, 84, 43.7, 27.71, LAME, FER, 32)
    for s in (-1, 1):
        for i in range(3):
            x = 36.5 * s
            z = 93.242 + i * 5.221
            with m.repere(x, 0, z, -s * pi / 2):
                # Le nez de chaque console passe sous la corde du tambour à
                # son extrémité la plus éloignée du centre.
                sortie = sqrt(43.27**2 - (z + 1.0 - 84.0) ** 2) - 36.5
                console_basse(m, 1.884, sortie, 4.058)
                if m.lisible:
                    m.bloc((0, 4.061, 0.48 * sortie), (2.391, 0.315, sortie + 0.14), LAME, FER)


def barreau(m, x, y, z, largeur, hauteur, profondeur, ton):
    """Les extrémités et le dos du barreau entrent dans le cadre et le fond."""
    g, d = x - largeur / 2, x + largeur / 2
    bas, haut = y - hauteur / 2, y + hauteur / 2
    a, b = z - profondeur / 2, z + profondeur / 2
    m.face([(g, bas, b), (d, bas, b), (d, haut, b), (g, haut, b)], ton, FER)
    m.face([(g, bas, a), (g, bas, b), (g, haut, b), (g, haut, a)], ton, FER)
    m.face([(d, bas, b), (d, bas, a), (d, haut, a), (d, haut, b)], ton, FER)


def soupirail(m, largeur, simple):
    """Les ferrures sont au nu du soubassement. Le relief augmente au-dessus du regard."""
    m.bloc((0, 2.26, 0.154), (largeur, 1.714, 0.04), NUIT, FER)
    m.bloc((0, 2.271, 0.171), (largeur - 0.291, 1.437, 0.029), "143040", ÉMAIL)
    for k in (-1, 1):
        m.bloc((0, 2.264 + 0.83 * k, 0.173), (largeur + 0.342, 0.162, 0.097), LAME, FER)
        barreau(m, k * 0.49 * largeur, 2.271, 0.179, 0.154, 1.638, 0.075, FONTE)
    n = 2 if simple else 4
    for i in range(-n, n + 1):
        x = i * (largeur - 0.22) / (2 * n + 2)
        barreau(m, x, 2.271, 0.193, 0.071, 1.521, 0.059, LAME if i % 2 else FER_NOIR)
    m.bloc((0, 2.274, 0.214), (largeur + 0.15, 0.098, 0.036), LAITON_FUME, LAITON)
    # Le capot est fermé en bout et sa retombée recouvre les deux têtes du cadre.
    h = largeur * 0.53
    m.bloc((0, 3.218, 0.171), (2 * h + 0.166, 0.188, 0.314), NUIT, FER)
    for k in (-1, 1):
        m.poutre((0, 3.681, 0.162), (k * h, 3.289, 0.162), 0.135, LAME, FER, 0.284)
    ecusson(m, (0, 3.332, 0.316), 0.361, 0.532, 0.156, FONTE, FER, 0.192)
    cabochon(m, (0, 3.284, 0.387), 0.093, BRONZE)


def cintre(m, h, r, n):
    """Bande pliée continue. Les jambages masquent les deux coupes d'extrémité."""

    def point(i, rayon, z):
        return (rayon * cos(pi * i / n), h + rayon * sin(pi * i / n), z)

    for i in range(n):
        j = i + 1
        a = [
            point(i, r - 0.143, 0.686),
            point(i, r + 0.423, 0.686),
            point(j, r + 0.423, 0.686),
            point(j, r - 0.143, 0.686),
        ]
        m.face(a, melange(FONTE, 0.947 + 0.064 * cos(i * 3.147)), FER)
        for u, v in ((1, 2), (3, 0)):
            m.face([(*a[u][:2], -0.084), (*a[v][:2], -0.084), a[v], a[u]], FONTE, FER)


def baie_haute(m, profil):
    """Trois formes du même châssis de fer, enchâssé entre deux cotes du hall.

    Le demi-cercle est plein. Sur le côté du hall et au revers du Palais,
    les rainures et les fentes bleues du châssis suggèrent des jours hauts.
    """
    r = (2.788, 3.357, 3.958)[profil]
    h = (16.386, 15.998, 15.349)[profil]
    n = m.echelle(12, 8, 6)
    # Une tôle de fond, terminée en plein cintre sous les segments de la nervure.
    contour = [(-r, 5.797), (r, 5.797)]
    contour.extend((r * cos(pi * i / n), h + r * sin(pi * i / n)) for i in range(n + 1))
    # Les chants de la tôle sont tous sous l'armature. Au relais, plaquer
    # les jours contre le mur à l'aide d'un seul polygone par ouverture.
    m.face([(u, v, 0.239 if m.pres else 0.057) for u, v in contour], NUIT, FER)
    e = 0.887 if profil == 0 else 1.253
    # Le milieu porte une lame de renfort. Sur les panneaux du tambour et
    # de la façade arrière, un troisième jour occupe cette place.
    for j in (-1, 1) if profil != 2 else (-1, 0, 1):
        x = j * r * (0.627 if profil == 2 else 0.471)
        sommet = h + (1.739 if not j else 0.476)
        bas = 6.417 if profil else 7.228
        y = 0.5 * (bas + sommet)
        ton = BLEU if profil else "355463"
        if not m.pres:
            m.panneau((x, y, 0.088), (e * 1.478, 0, 0), (0, sommet - bas, 0), ton, ÉMAIL)
            continue
        m.bloc((x, y, 0.255), (e * 1.478, sommet - bas, 0.115), ton, ÉMAIL)
        if m.pres:
            m.bloc((x, y, 0.322), (0.145, sommet - bas + 0.145, 0.143), FONTE, FER)
            for k in (-1, 1):
                m.poutre(
                    (x + k * e * 0.712, sommet - 0.297, 0.326), (x, sommet + 0.488, 0.326), 0.139, LAME, FER
                )
    m.bloc((0, 5.969, 0.394), (r * 2 + 1.749, 0.629, 1.049), LAME, FER)
    if not m.pres:
        return
    cintre(m, h, r, n)
    for k in (-1, 1):
        x = (r + 0.106) * k
        barreau(m, x, 0.5 * (h + 6.04), 0.266, 0.538, h - 5.992, 0.727, LAME)
        barreau(m, x, 0.5 * (h + 6.04), 0.612, 0.122, h - 6.29, 0.116, FONTE)
        m.bloc((x, h, 0.321), (0.944, 0.593, 1.036), FONTE, FER)
        m.bloc((x, 6.552, 0.332), (0.918, 0.783, 0.885), FER_NOIR, FER)
    m.bloc((0, 11.421, 0.447), (2 * r + 0.174, 0.241, 0.24), FONTE, FER)
    m.bloc((0, 11.427, 0.569), (2 * r - 0.243, 0.083, 0.048), LAME, FER)
    if profil == 2:
        m.bloc((0, 14.092, 0.436), (2 * r + 0.29, 0.144, 0.187), FONTE, FER)
        for i in (-1, 1):
            palmette(m, (i * 1.528, h + 1.204, 0.232), 1.406, 0.729, 0.198, i * 0.462, LAME, FER)
    else:
        m.bloc((0, 0.5 * (h + 6.987), 0.321), (0.276, h - 5.914, 0.272), LAME, FER)
        m.disque(0, h + 1.344, 0.261, 1.089, FER_NOIR, FER, 12, 0.417)
        m.disque(0, h + 1.344, 0.478, 0.847, BLEU if profil else LAITON_FUME, ÉMAIL, 12, 0.077)
        for i in range(3):
            a = i * pi / 3
            u, v = 0.938 * cos(a), 0.938 * sin(a)
            m.poutre((-u, h + 1.344 - v, 0.56), (u, h + 1.344 + v, 0.56), 0.089, FONTE, FER)
    m.bloc((0, h + r, 0.346), (0.836, 1.147, 0.92), LAME, FER)


def travee(m, profil, largeur, nu=False):
    """Le fond noir à 15 cm de saillie reçoit les ferrures. La grille s'arrête à 23,2 cm."""
    if nu:
        m.bloc((0, 2.171, 0.014), (largeur, 5.662, 0.274), FONTE, FER)
        m.bloc((0, 4.977, 0.173), (largeur + 0.127, 0.65, 0.948), LAME, FER)
        m.bloc((0, 21.727, 0.174), (largeur + 0.1, 0.671, 1.14), FONTE, FER)
        for s in (-1, 1):
            m.bloc((s * (largeur / 2 - 0.389), 13.531, 0.147), (0.547, 16.262, 0.664), FONTE, FER)
    if not m.lisible:
        return
    baie_haute(m, profil)
    if not m.pres:
        return
    m.bloc((0, 0.392, 0.148), (largeur, 0.447, 0.109), FER_NOIR, FER)
    m.bloc((0, 0.643, 0.17), (largeur, 0.096, 0.117), LAME, FER)
    for k in (-1, 1):
        x = k * (0.382 * largeur)
        m.bloc((x, 2.751, 0.156), (0.482, 4.111, 0.086), FER_NOIR, FER)
        m.bloc((x, 2.681, 0.193), (0.126, 3.843, 0.054), LAME, FER)
        for y in (0.994, 4.272):
            m.bloc((x, y, 0.178), (0.412, 0.221, 0.088), FONTE, FER)
            cabochon(m, (x, y, 0.219), 0.065, BRONZE, saillie=0.38)
    if profil == 2:
        for k in (-1, 1):
            with m.repere(k * 2.016):
                soupirail(m, 2.631, True)
    else:
        soupirail(m, 3.062 if not profil else 4.211, not profil)


def retours_du_hall(m):
    """Conserver les entre-axes des contreforts et ménager les pénétrations des tours."""
    for s in (-1, 1):
        with m.repere(s * 49.706, 0, 91):
            travee(m, 2, 14.011, True)
        for i in (0, 1):
            with m.repere(s * 36.5, 0, 111.818 + i * 11.857, -s * pi / 2):
                travee(m, 1 - i, 11.857, True)
        if m.lisible:
            for j in range(7):
                with m.repere(151.967 * s, 0, -13 - 208 * j / 14, -s * pi / 2):
                    travee(m, (0, 1, 2, 1, 0, 0, 1)[j], 208 / 14 - 2.453)
    if m.lisible:
        for j in range(-6, 7):
            with m.repere(14.45 * j, 0, -119, pi):
                travee(m, (2, 1, 0, 1, 1, 0, 2)[abs(j)], 14.45 - 2.453)


def parement_du_hall(m):
    """Sur la face sud, le pied du décor au droit des battants reste en deçà de Z = 137,44 m."""
    for s in (-1, 1):
        battant(m, s)
        montant(m, s)
        pile_du_hall(m, s)
    voussure(m)
    couronnement(m)
    retours_du_hall(m)
