"""Modénature des trois portes de la Cité, dans le repère du passage ouvert.

Le nord-ouest regarde le bois, le nord les herbes de Rata et l'est les lacs.
Les ferrures, emblèmes et tentures interprètent ces trois départs.
"""

from math import cos, sin, pi, tau, sqrt

from maillage import melange, BOIS, BLOC, GRÈS, LAITON, FER, LAMPE, ÉTOFFE
from bati_formes import CALCAIRE, IVOIRE, ASSISE, FER_NOIR, OR, BRONZE, CHENE, NOYER
from bati_relief import anneau, cabochon, chanfrein, palmette, relief

OMBRE = "332f3b"
MIEL = "ffd886"
GRES_ROUX = "c9a981"
PIERRE = "e9cda6"


def oriflamme(m, x, y, z, largeur, h, ton, scellement):
    """Tringle sur deux bras, galon, écusson cousu et retombée libre.

    Les variations du contour et de l'écusson font partie de la coupe du
    tissu. Le shader déplace une seule nappe et laisse son bord haut fixe.
    """
    ouest = m.code == "Porte0"
    nord = m.code == "Porte1"
    if m.lisible:
        m.poutre((x - largeur * 0.612, y, z), (x + largeur * 0.612, y, z), largeur * 0.058, BRONZE, LAITON)
        for s in (-1, 1):
            u = x + s * largeur * 0.473
            m.poutre((u, y, z), (u, y, scellement), largeur * 0.05, FER_NOIR, FER)
            if m.pres:
                cabochon(m, (x + s * largeur * 0.566, y, z + largeur * 0.019), largeur * 0.059)
                if z - scellement > 1.82:
                    m.poutre((u, y - 1.11, scellement), (u, y, z - 0.273), 0.138, BRONZE, LAITON)
    else:
        # En vol lointain, la portée du métal relie encore le bord de l'étoffe à la paroi.
        m.bloc((x, y, (z + scellement) / 2), (largeur * 1.14, 0.127, z - scellement + 0.111), BRONZE, LAITON)
    # Largeurs des bandes intérieures, des épaules de l'écusson à sa pointe.
    rangs = [
        (0, 0.147),
        (0.079, 0.147),
        (0.243, 0.041 if ouest else 0.223),
        (0.379, 0.211),
        (0.519, 0.184 if ouest else 0.249),
        (0.691, 0.043 if not nord else 0.123),
        (0.921, 0.134),
        (0.954, 0.134),
        (1.0, 0.139),
    ]
    if not m.pres:
        rangs = [rangs[i] for i in ((0, 2, 3, 5, 7, 8) if m.lisible else (0, 5, 8))]

    def ligne(t, r):
        b = min(1.0, max(0.0, (t - 0.661) / 0.339))
        if m.pres:
            grille = [-0.5, -0.453, -r, -r * 0.382, 0.0, r * 0.382, r, 0.453, 0.5]
        elif m.lisible:
            grille = [-0.5, -r, 0.0, r, 0.5]
        else:
            grille = [-0.5, 0.0, 0.5]
        points = []
        for u in grille:
            # Au bois, une pointe. Au nord, une queue fendue.
            # Au-dessus du canal, deux courtes vagues.
            ourlet = (
                abs(u) * 0.347
                if ouest
                else (0.171 - 0.312 * abs(u) if nord else 0.053 * (1.0 - cos(4 * pi * u)))
            )
            pli = (0.011 + 0.023 * t) * sin(11.37 * u + 2.44 * t)
            points.append(
                (
                    (x + u * largeur, y - h * (t - b * ourlet), z + largeur * pli),
                    (u + 0.5, t),
                    largeur * 0.052 * t**1.62,
                )
            )
        return points

    der = ligne(*rangs[0])
    for j, (t, r) in enumerate(rangs[1:], 1):
        fil = ligne(t, r)
        for i in range(len(fil) - 1):
            points, uv, prise = zip(der[i], fil[i], fil[i + 1], der[i + 1])
            couleur = ton
            if m.pres and (i in (0, 7) or j in (1, 8)):
                couleur = OR
            elif 0.33 < t < 0.7 and m.lisible:
                if i in ((2, 5) if m.pres else (1, 2)):
                    couleur = IVOIRE
                if m.pres and i in (3, 4):
                    couleur = OR if nord or j == 5 else MIEL
            m.face(points, couleur, ÉTOFFE, uv, prise)
        der = fil


def portillon(m, ton):
    """Le bois des portes de service reste en vue devant le fruit des tours."""
    if not m.lisible:
        m.bloc((0, 1.495, 0.021), (2.643, 3.546, 0.312), NOYER, BOIS)
        return
    m.bloc((0, 1.422, 0.018), (2.722, 3.636, 0.191), OMBRE, BOIS)
    for s in (-1, 1):
        m.bloc((1.339 * s, 1.405, 0.018), (0.325, 3.618, 0.404), CALCAIRE, GRÈS)
    m.bloc((0, 3.143, 0.031), (3.433, 0.275, 0.492), IVOIRE, GRÈS)
    m.arc(0, 3.209, 0.09, 1.242, 0.266, 0.501, IVOIRE, GRÈS, 0.985, 11 if m.pres else 7)
    m.bloc((0, -0.034, 0.143), (2.562, 0.229, 0.453), IVOIRE, GRÈS)
    contour = [(1.276 * cos(i * pi / 10), 1.242 * sin(i * pi / 10)) for i in range(11)]
    relief(m, (0, 3.195, -0.031), contour, 0.353, ton, FER)
    if not m.pres:
        m.bloc((0, 1.433, 0.106), (2.366, 3.211, 0.107), NOYER, BOIS)
        m.bloc((0, 4.939, -0.033), (4.062, 0.229, 1.909), NOYER, BOIS)
        return
    for i in range(10):
        m.bloc(
            ((i - 4.5) * 0.236, 1.391, 0.109),
            (0.232, 3.258, 0.103),
            melange(NOYER, 0.999 + 0.098 * cos(3.193 * i)),
            BOIS,
        )
    for s in (-1, 1):
        m.bloc((s * 1.351, -0.082, 0.049), (0.418, 0.432, 0.426), ASSISE, GRÈS)
        m.bloc((s * 0.052, 1.447, 0.146), (0.084, 3.121, 0.056), CHENE, BOIS)
        m.bloc((s * 0.618, 0.173, 0.156), (1.087, 0.126, 0.054), FER_NOIR, FER)
        for u in (0.187, 0.616, 1.048):
            cabochon(m, (s * u, 0.173, 0.181), 0.036, BRONZE, n=5)
        for hauteur in (0.452, 2.573):
            m.bloc((s * 0.659, hauteur, 0.162), (0.931, 0.106, 0.055), FER_NOIR, FER)
            for u in (0.273, 0.671, 1.036):
                cabochon(m, (s * u, hauteur, 0.189), 0.029, BRONZE, n=5)
        cabochon(m, (s * 0.227, 1.359, 0.164), 0.092)
        anneau(m, (s * 0.227, 1.244, 0.228), 0.128, 0.031, 0.048, OR, n=12, libre=True)
        for i in range(5):
            m.bloc(
                (s * 1.354, 0.242 + 0.586 * i, 0.076), (0.387 if i % 2 else 0.452, 0.546, 0.323), PIERRE, GRÈS
            )
    for a in range(1, 6):
        m.poutre(
            (0.17 * cos(a * pi / 6), 3.24 + 0.17 * sin(a * pi / 6), 0.177),
            (1.283 * cos(a * pi / 6), 3.211 + 1.239 * sin(a * pi / 6), 0.177),
            0.064,
            BRONZE,
            LAITON,
        )
    cabochon(m, (0, 3.253, 0.183), 0.216, n=8)
    # Double console et auvent fixés au cylindre, sans marche au seuil.
    chanfrein(m, (0, 4.939, -0.033), (4.062, 0.229, 1.909), NOYER, BOIS)
    for s in (-1, 1):
        m.poutre((s * 1.724, 4.139, -0.308), (s * 1.724, 4.885, 0.699), 0.192, CHENE, BOIS)
        m.bloc((s * 1.937, 3.451, -0.127), (0.254, 1.37, 0.516), ASSISE, GRÈS)
        m.lanterne(s * 1.937, 2.973, 0.105, 1.365)


def encorbellement(m):
    """Les consoles du tambour déporté à l’est s’évasent vers son anneau supérieur."""
    for i in range(-3, 5):
        a = pi + i * pi / 10
        # Au-dessus de la nef de traverse, les consoles partent du tympan.
        debut = 0.375 if i < -1 else 0

        def point(t):
            rayon = 11.772 + t * 5.876
            return (rayon * sin(a), 5.643 + 6 * t, 8.0 * (1 - t) + rayon * cos(a))

        bas, haut = point(debut), point(1)
        m.poutre(bas, haut, 1.141, CALCAIRE, GRÈS, 1.317)
        if m.pres:
            with m.repere(*bas, -a):
                m.bloc((0, -0.071, 0), (1.405, 1.259, 1.258), ASSISE, GRÈS)
                m.bloc((0, -0.116, 0.074), (1.593, 0.379, 1.439), PIERRE, GRÈS)
            with m.repere(*haut, -a):
                m.bloc((0, -0.124, -0.305), (2.073, 0.557, 1.704), IVOIRE, GRÈS)
                m.bloc((0, -0.547, -1.286), (1.684, 0.416, 1.679), ASSISE, GRÈS)


def soubassement(m, signe, ton, retrait, rayon, centre, n):
    """Pierres d'assise, harpes taillées et lumière des tours à hauteur de marche."""
    if not retrait:
        with m.repere(0, 0, -19.215, pi):
            portillon(m, ton)
    elif m.lisible:
        encorbellement(m)
    if not m.lisible:
        return
    # Les harpes de pied restent aux mêmes angles sur le premier relais.
    n = max(40, n)
    for j in range(n):
        a = tau * (j + 0.5) / n
        x = sin(a) * rayon
        if abs(cos(a)) < 0.61 or signe * x < -6.5:
            continue
        if not retrait and cos(a) < 0 and abs(x) < 2.133:
            continue
        with m.repere(x, 0, cos(a) * rayon + centre, -a):
            m.bloc((0, 3.52, -0.236), (0.284, 4.103, 0.581), IVOIRE, GRÈS)
            if retrait:
                # La traverse passe à fleur du tambour et découvre la base des harpes.
                m.bloc((0, 0.632, -0.214), (0.455, 1.894, 0.598), CALCAIRE, GRÈS)
            if not m.pres:
                continue
            m.bloc((0, 0.395, -0.207), (rayon * tau / n * 0.958, 1.372, 0.547), ASSISE, BLOC)
            m.bloc((0, 5.407, -0.159), (0.486, 0.285, 0.626), PIERRE, GRÈS)
            if j % 4 == 0:
                m.bloc((0, 3.672, -0.114), (0.508, 0.399, 0.412), FER_NOIR, FER)
                m.lanterne(0, 2.947, 0.066, 1.824)


def lancette(m, x, y, z, w, h, cerne=IVOIRE):
    """Jour étroit pris dans la maçonnerie, petite baie en retrait sous sa voussure."""
    with m.repere(x, y, z):
        m.bloc((0, 0, -0.045), (w, h, 0.826), OMBRE, FER)
        if not m.lisible:
            return
        r = w * 0.508
        haut = h * 0.5
        for s in (-1, 1):
            m.bloc((s * (r + 0.095), 0, 0.017), (0.227, h + 0.19, 0.84), cerne, GRÈS)
        m.bloc((0, -haut - 0.043, 0.104), (w + 0.85, 0.244, 1.067), PIERRE, GRÈS)
        if not m.pres:
            # Sur le relais intermédiaire, le jour garde sa tête cintrée.
            for u, v, t in ((r + 0.211, 0.274, cerne), (r, 0.346, OMBRE)):
                bord = [
                    (u * cos(i * pi / 5), haut - 0.072 + u * 1.175 * sin(i * pi / 5), v) for i in range(6)
                ]
                m.face(bord, t, FER if t == OMBRE else GRÈS)
        if m.pres:
            n = 7
            m.arc(0, haut, 0.089, r, 0.207, 0.764, cerne, GRÈS, 1.175, n)
            contour = [(r * cos(t * pi / n), r * 1.175 * sin(t * pi / n)) for t in range(n + 1)]
            relief(m, (0, haut - 0.03, 0.016), contour, 0.731, OMBRE, FER)
            m.bloc((0, 0.176, 0.387), (0.089, h + 0.437, 0.137), BRONZE, LAITON)
            for s in (-1, 1):
                m.bloc((0, 0.243 * h * s, 0.398), (w + 0.201, 0.099, 0.156), FER_NOIR, FER)


def couronnement(m, signe, ton):
    """Larmiers et fentes des tours. La partie qui rentre dans la courtine reste pleine."""
    for i in range(16):
        a = tau * i / 16
        if not m.lisible and (abs(cos(a)) < 0.325 or signe * sin(a) < -0.54):
            continue
        with m.repere(17.469 * sin(a), 0, 17.469 * cos(a), -a):
            if m.lisible:
                m.bloc((0, 33.632, 0.824), (1.574, 2.6, 2.916), CALCAIRE, GRÈS)
            if abs(cos(a)) < 0.325:
                continue
            if m.lisible:
                # La plaque rentre jusque dans la face du tambour.
                m.bloc((0, 36.891, 2.187), (1.673, 1.014, 0.632), ton, FER)
            if m.pres:
                for k in (-1, 1):
                    m.bloc((k * 1.162, 28.734, 0.039), (0.227, 5.851, 0.565), IVOIRE, GRÈS)
            if signe * sin(a) < -0.54:
                continue
            lancette(m, 0, 28.63, 0, 1.365, 4.846)
            if i % 2 == 0:
                oriflamme(m, 0, 25.729, 1.141, 2.686, 6.693, ton, -0.373)
    for t in (0.0, pi):
        for s in (-1, 1):
            a = t + s * 0.268
            with m.repere(17.493 * sin(a), 0, 17.493 * cos(a), -a):
                lancette(m, 0, 17.022, 0.031, 0.985, 3.717, CALCAIRE)


def ferrure(m, rayon):
    """Petit rameau, bouquet de roseaux ou crête au-dessus du lac."""
    r = rayon

    def trait(a, b, largeur=0.101, couche=0):
        z = (0.022 + 0.007 * couche) * r
        m.poutre(
            (a[0] * r, a[1] * r, z),
            (b[0] * r, b[1] * r, z),
            largeur * r,
            MIEL,
            LAITON,
            0.087 * r,
        )

    def feuille(x, y, h, w, a):
        palmette(m, (x * r, y * r, 0), h * r, w * r, 0.118 * r, a, OR)

    if m.code == "Porte0":
        trait((0, -0.864), (0, 0.57))
        feuille(0, 0.202, 0.683, 0.361, 0)
        for k in (-1, 1):
            feuille(0.015 * k, -0.516, 0.743, 0.332, -1.041 * k)
            feuille(0.017 * k, -0.116, 0.901, 0.354, -1.019 * k)
            if m.pres:
                feuille(0.021 * k, 0.247, 0.608, 0.232, -0.864 * k)
    elif m.code == "Porte1":
        trait((-0.464, -0.492), (0.464, -0.492), couche=2)
        for k in (-1, 0, 1):
            trait((0, -0.812), (0.364 * k, 0.294), 0.092, k)
            feuille(0.288 * k, 0.053, 0.606 if k else 0.851, 0.264, -0.295 * k)
        for k in (-1, 1):
            feuille(0.211 * k, -0.419, 0.81, 0.229, -0.904 * k)
    else:
        trait((-0.809, -0.213), (-0.244, 0.652))
        trait((-0.244, 0.652), (0.277, -0.14), couche=1)
        trait((0.098, 0.131), (0.431, 0.471), couche=-1)
        trait((0.431, 0.471), (0.871, -0.189))
        for j in range(2 if m.lisible else 1):
            t = -0.286 - j * 0.277
            points = [
                (x * (0.79 - 0.208 * j), t + 0.063 * sin(5.47 * x))
                for x in (-1.0, -0.60, -0.27, 0.28, 0.61, 1.0)
            ]
            for i, (a, b) in enumerate(zip(points, points[1:])):
                trait(a, b, 0.088, 2 * (i % 2) - 1)
        if m.lisible:
            cabochon(m, (0.196 * r, 0.668 * r, 0), 0.117 * r, MIEL, n=8)


def medaillon(m, ton):
    """Le disque plein s'engage dans la clef et reprend la ferrure en relief."""
    n = m.echelle(28, 18, 12)
    with m.repere(0, 25.356, 0):
        m.disque(0, 0, 0.532, 2.779, ASSISE if m.lisible else OR, GRÈS, n, 1.664)
        if m.lisible:
            m.disque(0, 0, 1.327, 2.417, OR, LAITON, n, 0.237)
        m.disque(0, 0, 1.401, 2.107, ton, FER, n, 0.209)
        with m.repere(0, 0, 1.505):
            ferrure(m, 1.987)
        if m.pres:
            anneau(m, (0, 0, 1.502), 2.223, 0.113, 0.154, MIEL, n=n)
            for i in range(14):
                a = tau * i / 14
                cabochon(m, (2.568 * cos(a), 2.568 * sin(a), 1.354), 0.121, BRONZE, n=6)
        if not m.lisible:
            return
        for s in (-1, 1):
            m.bloc((5.861 * s, -0.202, 0.21), (6.753, 0.242, 0.762), ASSISE, GRÈS)
            m.bloc((5.847 * s, 0.317, 0.113), (5.482, 0.204, 0.567), OR, LAITON)
            if m.pres:
                palmette(m, (3.437 * s, 0.454, 0.003), 3.147, 0.494, 0.386, -s * 1.319, PIERRE, GRÈS)
                cabochon(m, (9.351 * s, -0.207, -0.002), 0.279, BRONZE, n=8)


def voussure(m):
    """Trois rouleaux sur l'ellipse de l'ouverture, l'intrados et les joints en retrait."""
    n = m.echelle(31, 21, 13)
    # La première couronne continue reçoit les claveaux. Sa couleur reste
    # au fond des joints. Le listel métallique passe sous leurs retombées.
    m.arc(0, 9.217, 0.224, 16.989, 2.443, 1.19, GRES_ROUX if m.lisible else IVOIRE, GRÈS, 0.754, n)
    if not m.lisible:
        return
    m.arc(0, 9.181, 0.489, 16.842, 0.308, 0.947, BRONZE, LAITON, 0.754, n)
    m.arc(0, 9.237, 0.319, 19.65, 0.381, 0.871, IVOIRE, GRÈS, 0.754, n)
    for i in range(n):
        cle = i == n // 2
        fort = cle or i % 5 == 1
        a, b = pi * (i + 0.017) / n, pi * (i + 0.983) / n
        bord = 19.829 if fort else 19.507
        contour = [
            (r * cos(t), r * sin(t) * 0.754) for r, t in ((17.089, a), (bord, a), (bord, b), (17.089, b))
        ]
        couleur = melange(IVOIRE if fort else CALCAIRE, 0.979 + 0.052 * cos(i * 27.73))
        # Le chanfrein converge sur le centre de la pierre et non sur celui de
        # l'arc. La face taillée ne doit pas déborder sous le lit de mortier.
        u = sum(x for x, _ in contour) * 0.25
        v = sum(y for _, y in contour) * 0.25
        local = [(x - u, y - v) for x, y in contour]
        relief(m, (u, 9.2 + v, 0.887), local, 0.783 if fort else 0.538, couleur, GRÈS, 0.059)
        if fort and m.pres and not cle:
            t = (a + b) * 0.5
            cabochon(m, (18.327 * cos(t), 9.2 + 18.327 * sin(t) * 0.754, 1.27), 0.185, BRONZE, n=8)


def pile(m, ton, cote, vers_ville):
    """Pied de l'avant-corps et parement. À l'est, conserver le passage tangent."""
    est = m.code == "Porte2"
    recule = est and cote == -1
    haut_seul = recule and not vers_ville
    z = 3.0 if recule and vers_ville else 3.5
    with m.repere(cote * (20.8 if vers_ville else -20.8), 0, z):
        if not haut_seul:
            for i in range(11 if m.pres else 1):
                h = 0.726 if m.pres else 8.205
                # Au pied, la face reste à moins de 15 cm de l'appui dans le repère du seuil.
                m.bloc(
                    (0, 0.363 + i * 0.749 if m.pres else 4.067, -0.058),
                    (5.641, h, 0.311),
                    melange(PIERRE, 0.946 + 0.076 * sin(i * 1.716)),
                    BLOC,
                )
            m.bloc((0, 0.245, -0.083), (5.748, 1.097, 0.421), ASSISE, BLOC)
        if not m.lisible:
            m.bloc((0, 13.283, -0.072), (2.674, 6.462, 0.42), ASSISE, GRÈS)
            return
        for k in (-1, 1):
            m.bloc((k * 2.444, 13.826, -0.018), (0.548, 9.874, 0.766), IVOIRE, GRÈS)
            if m.pres:
                for i in range(20):
                    if haut_seul and i < 8:
                        continue
                    w = 0.796 if i % 2 else 1.051
                    h = 0.691 + i * 0.892
                    m.bloc(
                        (k * (2.875 - w / 2), h, -0.05),
                        (w, 0.858, 0.378 if h < 2.6 else 0.548),
                        melange(CALCAIRE, 0.975 + 0.042 * cos(6.719 * i)),
                        GRÈS,
                    )
        m.bloc((0, 13.798, 0.076), (3.568, 8.29, 0.341), ASSISE, BLOC)
        # Reprise de la lancette de la tour, avec un jour supplémentaire à la grande porte.
        double = m.code == "Porte1"
        for k in (-1, 1) if double else (0,):
            lancette(m, k * 0.811, 13.387, 0.168, 0.701 if double else 1.22, 4.637)
        if m.pres:
            relief(m, (0, 16.97, 0.201), [(0, -0.697), (0.631, 0), (0, 0.703), (-0.631, 0)], 0.236, ton, FER)
            cabochon(m, (0, 16.97, 0.31), 0.176)
            if not haut_seul:
                y = 7.262 if est and vers_ville and cote == 1 else 4.0
                m.bloc((0, y + 1.052, -0.014), (1.142, 1.849, 0.512), ASSISE, GRÈS)
                m.bloc((0, y + 1.233, 0.189), (0.79, 0.845, 0.319), FER_NOIR, FER)
                m.poutre((0, y + 0.34, 0.192), (0, y + 1.311, 1.11), 0.111, BRONZE, LAITON)
                m.lanterne(0, y, 0.163, 2.874)


def aile(m, ton, cote, vers_ville):
    """Le mur en retrait entre l'avant-corps et la tour."""
    est = m.code == "Porte2"
    nord = m.code == "Porte1"
    with m.repere(cote * (30.35 if vers_ville else -30.35)):
        n = 3 if nord else 2
        for i in range(n):
            x = (i - (n - 1) * 0.5) * (2.567 if nord else 3.176)
            lancette(m, x, 14.611, 0.029, 1.173 if nord else 1.421, 5.183 if est else 5.924)
        if not m.pres and not (est and cote == -1):
            for s in (-1, 1):
                m.bloc((s * 2.489, 4.026, 0.043), (2.259, 1.692, 0.263), OMBRE, FER)
                if m.lisible:
                    m.bloc((s * 2.489, 4.88, 0.045), (2.728, 0.209, 0.455), CALCAIRE, GRÈS)
        if not m.lisible:
            m.bloc((0, 10.778, 0.07), (9.056, 0.682, 0.625), CALCAIRE, GRÈS)
            m.arc(0, 18.271, 0.079, 4.031, 0.578, 0.756, IVOIRE, GRÈS, 0.941 if nord else 0.797, 5)
            return
        # À l'est, le corps de la galerie perpendiculaire et celui des
        # vannes occupent la partie basse de la pile côté couchant.
        if not (est and cote == -1):
            m.bloc((0, 0.37, -0.103), (13.204, 1.648, 0.418), ASSISE, BLOC)
            m.bloc((0, 1.291, -0.117), (13.101, 0.273, 0.486), PIERRE, GRÈS)
            if m.pres:
                for s in (-1, 1):
                    with m.repere(s * 2.489, 4.026):
                        m.bloc((0, 0, 0.043), (2.259, 1.692, 0.263), OMBRE, FER)
                        for j in range(5):
                            m.bloc(((j - 2) * 0.451, 0, 0.173), (0.094, 1.862, 0.147), FER_NOIR, FER)
                        for k in (-1, 1):
                            m.bloc((0, k * 0.861, 0.047), (2.793, 0.217, 0.504), CALCAIRE, GRÈS)
                            m.bloc((k * 1.096, 0, 0.016), (0.223, 1.678, 0.388), ASSISE, GRÈS)
                        m.bloc((0, 0.132, 0.231), (2.277, 0.112, 0.152), BRONZE, LAITON)
        m.bloc((0, 8.605, 0.123), (13.433, 0.434, 0.658), ASSISE, GRÈS)
        m.bloc((0, 8.961, 0.134), (13.229, 0.227, 0.867), IVOIRE, GRÈS)
        m.bloc((0, 10.577, 0.091), (8.887, 0.478, 0.695), CALCAIRE, GRÈS)
        m.bloc((0, 10.979, 0.087), (9.232, 0.303, 1.087), IVOIRE, GRÈS)
        for k in (-1, 1):
            m.bloc((k * 4.178, 14.69, 0.041), (0.391, 7.284, 0.734), CALCAIRE, GRÈS)
            if m.pres:
                for j in range(10):
                    u = k * 5.844
                    m.bloc(
                        (u, 10.041 + j * 1.804, 0.019),
                        (1.401 if j % 2 else 0.988, 1.768, 0.421),
                        melange(PIERRE, 0.973 + 0.081 * sin(j * 4.427)),
                        BLOC,
                    )
        m.arc(
            0,
            18.271,
            0.079,
            4.031,
            0.578,
            0.756,
            IVOIRE,
            GRÈS,
            0.941 if nord else 0.797,
            m.echelle(17, 11, 7),
        )
        if est:
            m.disque(0, 19.384, 0.104, 1.132, ASSISE, GRÈS, 16, 0.537)
            m.disque(0, 19.384, 0.386, 0.878, ton, FER, 16, 0.091)
            if m.pres:
                anneau(m, (0, 19.384, 0.438), 0.711, 0.096, 0.117, OR, n=12)
        elif m.pres:
            for k in range(-1, 2):
                m.bloc((1.123 * k, 19.427, 0.053), (0.722, 1.68 if not k else 1.294, 0.245), PIERRE, GRÈS)
        if m.pres:
            m.bloc((0, 24.538, 0.038), (7.27, 0.199, 0.373), ASSISE, GRÈS)
            for k in range(-2, 3):
                m.bloc((k * 1.633, 26.728, 0.121), (0.781, 3.069, 0.678), CALCAIRE, BLOC)
                m.bloc((k * 1.633, 27.846, 0.205), (1.128, 0.491, 1.077), IVOIRE, GRÈS)


def galerie_haute(m):
    """Rythme des baies derrière le parapet et larmier sur les deux fronts."""
    for x in range(-20, 21, 4):
        # Le nu de la galerie est à 7,10 m derrière le parement du rempart.
        m.bloc((x, 32.252, -7.082), (1.241, 2.39, 0.243), FER_NOIR, FER)
        if not m.lisible:
            continue
        m.bloc((x, 30.845, 0.246), (2.003, 1.733, 1.205), IVOIRE, BLOC)
        if m.pres:
            m.bloc((x, 31.764, 0.277), (2.208, 0.246, 1.353), CALCAIRE, GRÈS)
            for k in (-1, 1):
                m.bloc((x + k * 0.707, 32.249, -7.06), (0.17, 2.641, 0.33), IVOIRE, GRÈS)
            m.bloc((x, 33.592, -7.045), (1.816, 0.293, 0.386), PIERRE, GRÈS)
    if m.lisible:
        m.bloc((0, 28.487, 0.452), (73.666, 0.542, 1.118), ASSISE, GRÈS)
        m.bloc((0, 28.936, 0.475), (74.12, 0.336, 1.241), IVOIRE, GRÈS)
        if m.pres:
            for k in (-1, 1):
                for i in range(6):
                    m.bloc((k * (2.236 + i * 3.351), 27.904, 0.166), (0.902, 0.797, 1.118), PIERRE, GRÈS)


def facade(m, ton, vers_ville):
    """Deux paires de piles liées à la porte charretière."""
    voussure(m)
    medaillon(m, ton)
    galerie_haute(m)
    for cote in (-1, 1):
        s = cote if vers_ville else -cote
        m.bloc((s * 18.041, 8.942, -0.094), (2.518, 0.574, 2.691), CALCAIRE, GRÈS)
        if m.lisible:
            m.bloc((s * 18.127, 9.122, -0.077), (2.683, 0.296, 2.769), IVOIRE, GRÈS)
        oriflamme(m, s * 12.759, 27.707, 2.294, 3.383, 9.447, ton, -0.204)
        pile(m, ton, cote, vers_ville)
        aile(m, ton, cote, vers_ville)


def colonne_engagee(m, applique):
    """Les fûts naissent dans le mur et avancent sous la retombée des arcs.

    Pied et assise restent à moins de 15 cm de la paroi avant changement
    d'échelle. Au-dessus du passant, le chapiteau reprend la largeur du doubleau.
    """
    m.bloc((0, 4.118, -0.231), (1.282, 9.12, 0.537), ASSISE, GRÈS)
    m.bloc((0, 8.994, 0.169), (2.05, 0.548, 1.241), CALCAIRE, GRÈS)
    if not m.lisible:
        return
    m.bloc((0, -0.021, -0.139), (1.79, 0.812, 0.551), PIERRE, GRÈS)
    # Demi-ellipses engagées. Le dos des profils se ferme dans le parement.
    profil = [
        (0.351, 0.811, 0.177, ASSISE),
        (0.433, 0.836, 0.198, CALCAIRE),
        (0.555, 0.799, 0.187, IVOIRE),
        (0.625, 0.677, 0.174, ASSISE),
        (0.703, 0.69, 0.19, CALCAIRE),
        (0.791, 0.647, 0.175, IVOIRE),
        (2.461, 0.608, 0.158, CALCAIRE),
        (2.611, 0.658, 0.212, ASSISE),
        (2.689, 0.677, 0.271, IVOIRE),
        (3.071, 0.602, 0.487, CALCAIRE),
        (7.952, 0.543, 0.521, IVOIRE),
        (8.047, 0.648, 0.594, ASSISE),
        (8.161, 0.614, 0.565, BRONZE),
        (8.517, 0.766, 0.686, CALCAIRE),
        (8.683, 0.934, 0.807, IVOIRE),
        (8.791, 0.926, 0.789, ASSISE),
    ]
    n = 10 if m.pres else 6
    if not m.pres:
        profil = [profil[i] for i in (0, 2, 6, 9, 10, 14, 15)]
    bas = None
    for y, rayon, saillie, teinte in profil:
        haut = []
        for i in range(n + 1):
            t = pi * (i / n - 0.5)
            haut.append((rayon * sin(t), y, -0.055 + saillie * cos(t)))
        if bas:
            for i in range(n):
                m.face(
                    [bas[i], bas[i + 1], haut[i + 1], haut[i]],
                    melange(teinte, 1 + 0.034 * sin(i * 7.71)),
                    LAITON if teinte == BRONZE else GRÈS,
                )
        bas = haut
    if m.pres:
        m.bloc((0, 9.196, 0.196), (2.183, 0.209, 1.369), IVOIRE, GRÈS)
        if applique:
            m.bloc((0, 4.033, 0.389), (0.336, 0.812, 0.234), FER_NOIR, FER)
            m.poutre((0, 3.713, 0.45), (0, 4.132, 0.93), 0.074, BRONZE, LAITON)
            m.lanterne(0, 3.445, 0.435, 1.55)


def travee(m, ton, interieure):
    """Sous les voûtes, alternance de grilles hautes et de tentures."""
    if not m.lisible:
        return
    m.bloc((0, 0.749, -0.091), (7.913, 2.117, 0.341), ASSISE, BLOC)
    m.bloc((0, 1.856, -0.123), (7.937, 0.173, 0.498), CALCAIRE, GRÈS)
    m.bloc((0, 4.471, -0.05), (4.637, 4.404, 0.288), melange(ASSISE, 0.616), BLOC)
    if m.pres:
        for i in range(5):
            m.bloc(
                ((i - 2) * 1.307, 0.541, -0.037),
                (1.269, 1.048, 0.266),
                melange(ASSISE, 0.987 + 0.067 * sin(1.724 * i)),
                BLOC,
            )
        m.bloc((0, 1.563, -0.051), (6.641, 0.136, 0.324), PIERRE, GRÈS)
        contour = [(2.291 * cos(i * pi / 11), 1.236 * sin(i * pi / 11)) for i in range(12)]
        relief(m, (0, 6.639, -0.009), contour, 0.254, melange(ASSISE, 0.597), BLOC)
        m.arc(0, 6.608, 0.026, 2.259, 0.341, 0.475, CALCAIRE, GRÈS, 0.567, 11)
        m.bloc((0, 2.204, -0.062), (5.441, 0.246, 0.382), IVOIRE, GRÈS)
        for k in (-1, 1):
            m.bloc((k * 2.381, 4.47, -0.047), (0.304, 4.573, 0.381), CALCAIRE, GRÈS)
            m.bloc((k * 2.389, 6.554, 0.073), (0.653, 0.261, 0.565), IVOIRE, GRÈS)
    if interieure:
        oriflamme(m, 0, 6.937, 0.837, 2.306, 4.401, ton, -0.156)
    elif m.pres:
        for i in range(-4, 5):
            x = i * 0.49
            sommet = 6.715 + 1.236 * sqrt(1 - (x / 2.29) ** 2)
            m.bloc((x, (sommet + 2.268) / 2, 0.129), (0.081, sommet - 2.268, 0.167), FER_NOIR, FER)
        for y in (2.905, 5.115, 6.618):
            m.bloc((0, y, 0.163), (4.808, 0.154, 0.156), BRONZE, LAITON)
        for s in (-1, 1):
            m.poutre((s * 2.167, 5.108, 0.178), (s * 0.112, 3.394, 0.178), 0.081, BRONZE, LAITON)
        m.disque(0, 3.396, 0.204, 0.186, FER_NOIR, FER, 8, 0.139)
        cabochon(m, (0, 3.396, 0.269), 0.082)
        m.disque(0, 5.109, 0.203, 0.497, FER_NOIR, FER, 10, 0.143)
        m.disque(0, 5.109, 0.285, 0.387, ton, FER, 10, 0.083)
        cabochon(m, (0, 5.109, 0.318), 0.136)


def suspension(m, x, h, ton):
    """Fanal hexagonal sur tige, pris dans la clef ou dans un claveau latéral."""
    prise = 9.2 + 0.751 * sqrt(16.711**2 - x * x) + 0.354
    m.couronne(x, (prise + h) * 0.5, 0, 0.074, prise - h, FER_NOIR, FER, 6)
    if not m.lisible:
        m.couronne(x, h, 0, 0.726, 1.974, BRONZE, LAITON, 6)
        return
    m.fut((x, h - 0.748, 0), (x, h + 0.631, 0), 0.474, 0.705, MIEL, LAMPE, 6)
    m.fut((x, h + 0.527, 0), (x, h + 1.407, 0), 0.841, 0.139, FER_NOIR, FER, 6)
    m.fut((x, h - 1.228, 0), (x, h - 0.703, 0), 0.131, 0.554, BRONZE, LAITON, 6)
    m.couronne(x, h + 0.614, 0, 0.879, 0.191, BRONZE, LAITON, 6)
    if m.pres:
        m.couronne(x, h + 1.389, 0, 0.211, 0.292, ton, FER, 8)
        m.couronne(x, h - 0.731, 0, 0.573, 0.159, FER_NOIR, FER, 6)
        m.couronne(x, h - 1.201, 0, 0.19, 0.207, OR, LAITON, 8)
        m.couronne(x, prise - 0.389, 0, 0.531, 0.722, ASSISE, GRÈS, 8)
        m.couronne(x, prise - 0.697, 0, 0.412, 0.322, BRONZE, LAITON, 8)
        for j in range(6):
            with m.repere(x, h, 0, tau * j / 6):
                m.poutre((0, -0.708, 0.449), (0, 0.578, 0.674), 0.111, FER_NOIR, FER)
                m.poutre((0, 0.741, 0.471), (0, 1.895, 0.056), 0.067, BRONZE, LAITON)
                cabochon(m, (0, 0.608, 0.739), 0.094)


def passage(m, ton):
    """Cinq doubleaux sur les files de colonnes. À l'est, la dérivation reste libre."""
    est = m.code == "Porte2"
    for k in (-1, 1):
        biais = est and k < 0
        for z in (-16, -8, 0, 8, 16):
            if biais and z < 1:
                # La galerie transversale coupe la file de colonnes. Les trois
                # arcs portent ici sur une console prise dans le tympan.
                if m.lisible:
                    with m.repere(-17.5, 0, z, -pi / 2):
                        m.bloc((0, 9.037, 0.166), (1.931, 0.457, 1.284), IVOIRE, GRÈS)
                        m.bloc((0, 8.67, 0.081), (1.627, 0.373, 1.126), CALCAIRE, GRÈS)
                        m.bloc((0, 8.356, -0.021), (1.448, 0.318, 0.981), ASSISE, GRÈS)
                        if m.pres:
                            m.fut((0, 7.739, -0.173), (0, 8.227, -0.173), 0.314, 0.659, CALCAIRE, GRÈS, 10)
                continue
            with m.repere(k * 17.50, 0, z, k * pi / 2):
                colonne_engagee(m, z % 16 == 0)
        if m.lisible:
            for z in (-12, -4, 4, 12):
                if biais and z < 9:
                    continue
                with m.repere(k * 17.5, 0, z, k * pi / 2):
                    travee(m, ton, abs(z) < 8)
    for z in (-16, -8, 0, 8, 16):
        m.arc(0, 9.2, z, 16.711, 0.934, 1.041, CALCAIRE, GRÈS, 0.751, m.echelle(25, 15, 9))
        if m.pres:
            m.arc(0, 9.181, z, 16.617, 0.317, 0.386, ASSISE, GRÈS, 0.751, 25)
            for k in (-1, 1):
                m.bloc((k * 16.862, 9.433, z), (0.511, 0.422, 1.137), BRONZE, LAITON)
    if m.code == "Porte0":
        suspension(m, 0.0, 17.738, ton)
    elif est:
        for k in (-1, 1):
            suspension(m, k * 6.395, 16.795, ton)
    else:
        for k in (-1, 0, 1):
            suspension(m, k * 7.412, 17.684 - 1.392 * abs(k), ton)
