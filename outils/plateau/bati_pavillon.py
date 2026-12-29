"""Galerie ouverte de l'îlot ouest. Repère centré sur le toit de la carte V2.

Le haut des quatre versants suit la couverture en pots de la Cité. Depuis
l'allée, on lit aussi la volige, les fermes et leur appui sur deux files
de cinq colonnes. Tous les reliefs du fût restent dans le cylindre de marche.
"""

from math import cos, sin, tau, pi, hypot

from maillage import BOIS, GRÈS, FER, LAITON, LAMPE, ÉMAIL, melange
from maisons import PALETTE
from bati_formes import IVOIRE, CALCAIRE, NOYER, CHENE, ACAJOU, BRONZE, OR, FER_NOIR
from bati_relief import anneau, cabochon, chanfrein, palmette, relief

X, Z = 24.5, 11.0
RIVE, MONTEE, CROUPES = 7.678, 5.312, 7.331
SOMMET, FAITE = RIVE + MONTEE, X - CROUPES
FILES = (-16, -8, 0, 8, 16)
TUILES, POTS, CRETE = PALETTE["pots"]
CEDRE, MIEL = "ab6341", "cb935e"
PATINE, VERT, NACRE = "315e61", "51a594", "b3e1cf"


def corniche(m, largeur, bord):
    """Coupe d'égout continue. Les quatre coins sont taillés à l'onglet."""
    profil = [
        (0.0, 0.032, POTS, TUILES),
        (0.052, -0.024, CRETE, TUILES),
        (0.020, -0.093, "a34a29", TUILES),
        (-0.075, -0.106, NOYER, BOIS),
        (-0.047, -0.168, MIEL, BOIS),
        (-0.098, -0.224, CHENE, BOIS),
        (-0.098, -0.370, PATINE, ÉMAIL),
        (-0.070, -0.409, BRONZE, LAITON),
        (-0.096, -0.459, OR, LAITON),
        (-0.333, -0.459, NOYER, BOIS),
        (-0.366, -0.352, CHENE, BOIS),
        (-0.366, 0.126, CEDRE, BOIS),
    ]
    if not m.pres:
        profil = [profil[i] for i in (0, 2, 4, 6, 8, 9, 11)]
    for (a, y, _, _), (b, h, teinte, mat) in zip(profil, profil[1:]):
        v = (largeur + a, RIVE + y, bord + a)
        w = (largeur + b, RIVE + h, bord + b)
        m.face([v, (-v[0], v[1], v[2]), (-w[0], w[1], w[2]), w], teinte, mat)


def couverts(m, largeur, bord, longueur, n):
    """Rang de tuiles bombées au-dessus du bandeau de cuivre."""
    disponible = largeur - (0.606 if bord == X else 0.317)
    nb = round(disponible * 2 / 0.417)
    pas = 2 * disponible / nb
    for i in range(nb):
        x = (0.5 + i - 0.5 * nb) * pas
        ton = melange(CRETE, 1.174 + 0.176 * cos(i * 193.67))
        avance = (0.055 if bord == X else 0.079) + 0.009 * sin(i * 37.211)
        a, b = [], []
        for u, h in [(-0.15, 0), (-0.072, 1), (0.072, 1), (0.15, 0)]:
            a.append((x + u, RIVE - 0.053 + 0.126 * h, bord + 0.037 + h * (avance - 0.037)))
            b.append((x + 0.91 * u, RIVE + MONTEE / n - 0.054 + 0.071 * h, bord - longueur / n))
        m.face(a[::-1], ton, TUILES)
        for j in range(3):
            m.face([a[j], a[j + 1], b[j + 1], b[j]], melange(POTS, 1.013 if j == 1 else 0.844), TUILES)


def versant(m, croupe):
    """Les empannons des deux pans s'arrêtent sur la même ligne d'arêtier."""
    largeur, bord, longueur, fin = (Z, X, CROUPES, 0.0) if croupe else (X, Z, Z, FAITE)
    pente = hypot(longueur, MONTEE)

    def ligne(t, dy):
        x = largeur + t * (fin - largeur)
        y = RIVE + MONTEE * t + dy
        z = bord - longueur * t
        return (-x, y, z), (x, y, z)

    def bande(a, b, teinte, dessus):
        (u, v), (p, q) = a, b
        pts = [u, v, q] if not q[0] else [u, v, q, p]
        if not dessus:
            pts.reverse()
        dx, dz = (2.9, 2.45) if dessus else (2.8, 1.35)
        uv = [((x + largeur) / dx, (1.0 - (bord - z) / longueur) * pente / dz) for x, _, z in pts]
        m.face(pts, teinte, TUILES if dessus else BOIS, uv)

    # Les rangs sont jointifs de la rive au sommet, sans toiture plane
    # superposée. Une légère retombée marque chaque nouveau pureau.
    n = (21 if croupe else 29) if m.pres else 1
    levre = 0.032 if m.lisible else 0.0
    for i in range(n):
        t = i / n
        a = ligne(t, levre)
        if i:
            u, v = ligne(t, 0)
            m.face([u, v, a[1], a[0]], melange(POTS, 0.79), TUILES)
        bande(a, ligne((i + 1) / n, 0), melange(POTS, 0.987 + 0.043 * sin(7.23 * i)), True)
    if m.pres:
        couverts(m, largeur, bord, longueur, n)
    if not m.lisible:
        # Au loin, le caisson de rive rejoint les bouts des entraits même
        # lorsque la volige, les pannes et les chevrons sont déjà restitués.
        a, b = ligne(0.0, levre)
        p, q = ligne(0.0, -0.317)
        m.face([b, a, p, q], CEDRE, BOIS)
        m.face([p, (-largeur + 2.35, p[1], bord - 2.35), (largeur - 2.35, p[1], bord - 2.35), q], NOYER, BOIS)
        return
    # L'intrados monte sous les tuiles. Le fil reste parallèle à l'égout
    # même dans les petites planches triangulaires en tête de croupe.
    corniche(m, largeur, bord)
    n = (28 if croupe else 37) if m.pres else 1
    for i in range(n):
        t = i / n
        m.fibres((bord, t * 7.8, -i))
        a = ligne(t if i else 0.0266, -0.151)
        if i:
            b = ligne(t + 0.043 / n, -0.151)
            # À près de dix mètres du regard, le joint sous une volige
            # occupe moins d'un pixel. Un brun moyen évite un pointillé noir.
            bande(a, b, CHENE, False)
            a = b
        bande(a, ligne((i + 1) / n, -0.151), melange(MIEL, 0.97 + 0.119 * cos(29.49 * i)), False)
    if not m.pres:
        return
    # Chevrons à coupe verticale. Le dessus se perd dans la volige et
    # les deux chants d'about sont pris dans l'arêtier et la corniche.
    for x in range(-int(largeur - 0.5), int(largeur - 0.5) + 1):
        t = min(1.0, (largeur - abs(x)) / (largeur - fin))
        m.fibres((x, bord, pente))
        a, b = ligne(0.281 / longueur, -0.136)[0], ligne(t, -0.136)[0]
        section = []
        for u, y in [(-0.083, 0.0), (-0.083, -0.224), (0.083, -0.224), (0.083, 0.0)]:
            section.append(((x + u, a[1] + y, a[2]), (x + u, b[1] + y, b[2])))
        for j, (v, w) in enumerate(zip(section, section[1:])):
            m.face([v[0], v[1], w[1], w[0]], CEDRE if j == 1 else CHENE, BOIS)


def aretier(m, k, s):
    """Les deux plats du bois sont délardés suivant les pentes qui se rejoignent."""
    longueur = hypot(Z, CROUPES)
    profils = []
    for t in (0.029, 1.0):
        x, y, z = X - t * CROUPES, RIVE + t * MONTEE, Z * (1 - t)
        anneau = []
        for u, bord in [(-0.19, True), (0, True), (0.19, True), (0.19, False), (-0.19, False)]:
            dx, dz = u * Z / longueur, -u * CROUPES / longueur
            coupe = 0.14 + max(MONTEE * dx / CROUPES, MONTEE * dz / Z) if bord else 0.766
            anneau.append((k * (x + dx), y - coupe, s * (z + dz)))
        profils.append(anneau)
    a, b = profils
    for i in range(len(a)):
        j = (i + 1) % len(a)
        points = [a[i], b[i], b[j], a[j]]
        m.face(points[::-1] if s == k else points, CEDRE if i == 3 else CHENE, BOIS)
    m.face(a[::-1] if s == k else a, NOYER, BOIS)


def couverture(m):
    for a in (0.0, pi, pi / 2, -pi / 2):
        with m.repere(a=a):
            versant(m, abs(a) == pi / 2)
    if not m.lisible:
        return
    n = 8 if m.pres else 6
    m.fut((-FAITE - 0.11, SOMMET, 0), (FAITE + 0.11, SOMMET, 0), 0.16, 0.16, CRETE, TUILES, n)
    m.bloc((0, SOMMET - 0.542, 0), (2 * FAITE + 0.31, 0.444, 0.42), NOYER, BOIS)
    for k in (-1, 1):
        for s in (-1, 1):
            # Les quatre arêtiers portent les versants adjacents. La
            # dernière poutre de chaque croupe reprend la panne faîtière.
            m.fut(
                (k * (X - 0.072), RIVE + 0.052, s * (Z - 0.108)),
                (k * FAITE, SOMMET, 0),
                0.126,
                0.137,
                CRETE,
                TUILES,
                n,
            )
            aretier(m, k, s)
        if not m.pres:
            continue
        for z in (4.25, 8.0):
            long = 2 * (FAITE + CROUPES * z / Z)
            m.bloc((0, SOMMET - MONTEE * z / Z - 0.511, k * z), (long, 0.355, 0.259), CHENE, BOIS)
        for x in (20.36, 22.50):
            long = 2 * Z * (x - FAITE) / CROUPES
            m.bloc((k * x, RIVE + MONTEE * (X - x) / CROUPES - 0.511, 0), (0.259, 0.355, long), CHENE, BOIS)


def cannelures(m):
    """Douze gorges de calcaire dont les arêtes prennent le jour de côté."""
    n = 48
    if not m.pres:
        m.fut((0, -0.611, 0), (0, 4.484, 0), 0.519, 0.421, IVOIRE, GRÈS, 12 if m.lisible else 8)
        return

    def point(i, y, rayon):
        angle = tau * i / n
        r = rayon - (0.0, 0.023, 0.029, 0.023)[i % 4]
        return r * cos(angle), y, r * sin(angle)

    for i in range(n):
        j = i + 1
        face = [
            point(i, 0.409, 0.471),
            point(i, 4.413, 0.421),
            point(j, 4.413, 0.421),
            point(j, 0.409, 0.471),
        ]
        uv = [(i / n, 1.5), (i / n, 0), (j / n, 0), (j / n, 1.5)]
        m.face(face, melange(IVOIRE, 0.88 if i % 4 in (1, 2) else 1.02), GRÈS, uv)


def colonne(m, x, s):
    """La base cylindrique reprend les dix appuis de 1,05 m du registre."""
    m.fibres((x, 0.0, s * 8))
    cannelures(m)
    if not m.lisible:
        m.fut((0, 4.32, 0), (0, 5.15, 0), 0.447, 0.738, CALCAIRE, GRÈS, 8)
        return
    if m.pres:
        pied = [
            (-0.611, 0.519, CALCAIRE, GRÈS),
            (0.156, 0.519, CALCAIRE, GRÈS),
            (0.189, 0.479, IVOIRE, GRÈS),
            (0.291, 0.476, "cfbfa7", GRÈS),
            (0.337, 0.515, IVOIRE, GRÈS),
            (0.399, 0.515, IVOIRE, GRÈS),
            (0.437, 0.480, IVOIRE, GRÈS),
            (0.477, 0.480, BRONZE, LAITON),
        ]
        for (y, r, _, _), (h, t, ton, mat) in zip(pied, pied[1:]):
            m.fut((0, y, 0), (0, h, 0), r, t, ton, mat, 20, cap=h == 0.477)
        m.fut((0, 4.267, 0), (0, 4.337, 0), 0.433, 0.454, OR, LAITON, 20)
        m.fut((0, 4.316, 0), (0, 4.424, 0), 0.492, 0.464, IVOIRE, GRÈS, 20)
    m.fut(
        (0, 4.412, 0),
        (0, 4.95, 0),
        0.458 if m.pres else 0.386,
        0.715,
        CALCAIRE,
        GRÈS,
        24 if m.pres else 10,
        cap=False,
    )
    if m.pres:
        # Pointe et épaules de chaque feuille se perdent dans la corbeille.
        for j in range(12):

            def au(t, a, d):
                angle = tau * j / 12 + a
                r = 0.458 + t * 0.257 + d
                return (r * cos(angle), 4.412 + t * 0.538, r * sin(angle))

            feuille = [
                au(0.03, 0, -0.013),
                au(0.68, -0.233, -0.009),
                au(0.97, 0, -0.009),
                au(0.68, 0.233, -0.009),
            ]
            for i, p in enumerate(feuille):
                m.face([p, feuille[(i + 1) % 4], au(0.64, 0, 0.082)], IVOIRE if i in (0, 3) else NACRE, GRÈS)
        m.fut((0, 4.879, 0), (0, 4.971, 0), 0.714, 0.748, IVOIRE, GRÈS, 16)
    chanfrein(m, (0, 5.012, 0), (1.536, 0.182, 1.536), IVOIRE, GRÈS, 1, 0.13)


def lien(m, portee, hauteur):
    """Lien cintré en bois, talon posé sur le chapiteau et tête engagée dans la poutre."""
    n = 8 if m.pres else 4
    demi = 0.177
    sections = []
    for i in range(n + 1):
        t = i / n
        dos = (0.275 + (portee - 1.171) * (0.31 * t + 0.69 * t * t), 5.069 + (hauteur - 4.803) * t * (2 - t))
        bas = (
            0.679 + (portee - 0.679) * (0.40 * t + 0.6 * t * t),
            5.069 + (hauteur - 4.953) * t * (1.71 - 0.71 * t),
        )
        filet = tuple(0.856 * b + 0.144 * a for a, b in zip(dos, bas))
        sections.append([bas, filet, dos] if m.pres else [bas, dos])
    u = 0.0
    for a, b in zip(sections, sections[1:]):
        v = u + hypot(b[0][0] - a[0][0], b[0][1] - a[0][1]) / 2.8
        for j in range(len(a) - 1):
            lisere = j == 0 and m.pres
            p, q = (0.0, 0.057) if lisere else (0.057, 0.351)
            uv = [(u, p), (v, p), (v, q), (u, q)]
            for s in (-1, 1):
                points = [(*p, s * demi) for p in (a[j], b[j], b[j + 1], a[j + 1])]
                m.face(points[::s], MIEL if lisere else CEDRE, BOIS, uv[::s])
        for j in (0, -1):
            points = [(*a[j], demi), (*a[j], -demi), (*b[j], -demi), (*b[j], demi)]
            uv = [(u, 0.0), (u, 0.263), (v, 0.263), (v, 0.0)]
            m.face(points if not j else points[::-1], CHENE, BOIS, uv if not j else uv[::-1])
        u = v
    if m.pres:
        # Une cheville traverse les deux joues, à mi-longueur du lien.
        courbe = sections[n // 2]
        x, y = ((a + b) * 0.5 for a, b in zip(courbe[0], courbe[-1]))
        m.disque(x, y, 0, 0.061, NOYER, BOIS, 7, 0.404)


def fleuron(m):
    """Ferrure en feuille d'eau sur la face tournée vers le bassin."""
    profil = [(0.0, -0.526), (0.31, -0.264), (0.31, 0.171), (0.0, 0.529), (-0.31, 0.171), (-0.31, -0.264)]
    relief(m, (0, 5.829, 0.393), profil, 0.090, PATINE, ÉMAIL)
    if not m.pres:
        return
    for k in (-1, 0, 1):
        palmette(m, (0, 5.638, 0.437), 0.53 if not k else 0.356, 0.164, 0.072, 0.708 * k, OR if not k else VERT)
    cabochon(m, (0, 5.564, 0.437), 0.062, OR)


def porteur(m, x, s):
    with m.repere(x, 0, s * 8):
        colonne(m, x, s)
        m.bloc((0, 5.883, 0), (0.763, 1.719, 0.763), NOYER, BOIS)
        if not m.lisible:
            return
        for k in (-1, 1):
            with m.repere(a=pi if k == -1 else 0):
                m.fibres((x, k, s * 8))
                lien(m, 5.62 if x * k == 16 else 3.683, 6.596)
        with m.repere(a=-s * pi / 2):
            m.fibres((x, 0, s * 5))
            lien(m, 4.43, 7.151)
        if m.pres:
            for y in (5.217, 6.489):
                chanfrein(m, (0, y, 0), (0.873, 0.137, 0.873), BRONZE, LAITON, 1, 0.046)
        with m.repere(a=0 if s > 0 else pi):
            fleuron(m)


def ferme(m, x):
    """Un entrait relie les colonnes opposées, sans support central."""
    m.bloc((x, 7.454, 0), (0.592, 0.606, 19.661), CHENE, BOIS)
    if not m.lisible:
        return
    with m.repere(x):
        m.bloc((0, 9.726, 0), (0.54, 5.396, 0.56), CEDRE, BOIS)
        for s in (-1, 1):
            pied = 9.56
            m.poutre(
                (0, SOMMET - 0.909, 0),
                (0, SOMMET - 0.909 - MONTEE * pied / Z, s * pied),
                0.445,
                CHENE,
                BOIS,
                0.379,
            )
            if not m.pres:
                continue
            # La contrefiche et la panne tombent au même endroit sur l'arbalétrier.
            m.poutre((0, 8.112, 0), (0, 9.905, s * 4.25), 0.288, CEDRE, BOIS, 0.238)
            if s * x < 16:
                m.poutre((0, 10.589, 0), (s * 2.273, 12.334, 0), 0.224, CEDRE, BOIS, 0.206)
            with m.repere(a=0 if s > 0 else pi):
                # Fer plat autour du bois de bout. Deux chevilles retiennent le sabot.
                chanfrein(m, (0, 7.454, 9.428), (0.641, 0.664, 0.158), PATINE, FER, 2, 0.068)
                for k in (-1, 1):
                    cabochon(m, (0.132 * k, 7.454, 9.837), 0.083, BRONZE)
                m.bloc((0, 6.963, 8.391), (0.404, 0.653, 0.113), PATINE, FER)
                cabochon(m, (0, 6.827, 8.447), 0.078, OR)
        if m.pres:
            for h in (7.986, 11.807):
                m.bloc((0, h, 0), (0.599, 0.166, 0.613), PATINE, FER)
                m.fut((-0.336, h, 0), (0.336, h, 0), 0.057, 0.057, BRONZE, LAITON, 7)
            m.bloc((0, 7.117, 0), (0.723, 0.206, 0.701), NOYER, BOIS)


def demi_ferme(m, k):
    """À chaque bout, une pièce transversale relie les deux sablières en porte-à-faux."""
    m.bloc((k * 21.77, 7.451, 0), (0.507, 0.593, 17.827), CHENE, BOIS)
    m.bloc((k * 19.81, 7.459, 0), (7.783, 0.531, 0.446), CEDRE, BOIS)
    m.bloc((k * FAITE, 11.966, 0), (0.52, 1.229, 0.513), CHENE, BOIS)
    m.poutre((k * 16, 9.494, 0), (k * FAITE, 11.724, 0), 0.281, CEDRE, BOIS)
    m.poutre(
        (k * FAITE, SOMMET - 0.914, 0),
        (k * 23.52, RIVE + MONTEE * 0.98 / CROUPES - 0.914, 0),
        0.452,
        CHENE,
        BOIS,
        0.358,
    )
    if m.pres:
        for s in (-1, 1):
            m.poutre((k * 16, 7.584, s * 2.69), (k * 20.36, 10.084, s * 4.769), 0.292, CEDRE, BOIS)
        m.poutre((k * 17.11, 7.533, 0), (k * 20.36, 9.633, 0), 0.284, CEDRE, BOIS)


def lanterne(m, x, z, y, e):
    """Fleur suspendue. La verrerie ambrée est sertie entre huit nervures."""
    plafond = 6.583 if z else 7.014
    attache = plafond - y
    with m.repere(x, y, z):
        if not m.pres:
            m.fut((0, -0.371 * e, 0), (0, 0.312 * e, 0), 0.219 * e, 0.408 * e, "ffde91", LAMPE, 6)
            m.fut((0, 0.294 * e, 0), (0, 0.61 * e, 0), 0.571 * e, 0.066 * e, PATINE, ÉMAIL, 6)
            m.fut((0, -0.552 * e, 0), (0, -0.303 * e, 0), 0.068 * e, 0.274 * e, PATINE, ÉMAIL, 5)
            m.fut((0, 0.507 * e, 0), (0, attache + 0.081, 0), 0.041, 0.041, FER_NOIR, FER, 4, cap=False)
            return
        m.fut((0, attache - 0.094, 0), (0, attache + 0.062, 0), 0.083 * e, 0.223 * e, BRONZE, LAITON, 8)
        m.fut((0, 0.928 * e, 0), (0, attache - 0.041, 0), 0.033 * e, 0.033 * e, FER_NOIR, FER, 6, cap=False)
        with m.repere(a=pi / 4):
            anneau(m, (0, 0.809 * e, 0), 0.155 * e, 0.038 * e, 0.044 * e, BRONZE, LAITON, 10, True)
        m.fut((0, 0.575 * e, 0), (0, 0.706 * e, 0), 0.137 * e, 0.061 * e, OR, LAITON, 8)

        def place(i, h, r):
            a = i * tau / 8
            return (e * r * cos(a), e * h, e * r * sin(a))

        for i in range(8):
            # Une plage UV par verre garde son point chaud à l'intérieur du cadre.
            j = i + 1
            a, b = place(i, -0.342, 0.238), place(i, 0.318, 0.416)
            m.face(
                [a, b, place(j, 0.318, 0.416), place(j, -0.342, 0.238)],
                "ffde95",
                LAMPE,
                [(0, 1), (0, 0), (1, 0), (1, 1)],
            )
            m.fut(a, b, 0.023 * e, 0.018 * e, BRONZE, LAITON, 4, cap=False)
            # La tôle pliée est claire le long de la nervure et retombe en pointe.
            u, v = place(i, 0.346, 0.512), place(j, 0.346, 0.512)
            haut, crete, pointe = (
                (0, 0.653 * e, 0),
                place(i + 0.5, 0.417, 0.431),
                place(i + 0.5, 0.049, 0.588),
            )
            for p, q, ton in [(u, haut, VERT), (haut, v, PATINE), (v, pointe, VERT), (pointe, u, PATINE)]:
                m.face([p, q, crete], ton, ÉMAIL)
            m.fut(crete, pointe, 0.018 * e, 0.023 * e, OR, LAITON, 4)
        m.fut((0, 0.256 * e, 0), (0, 0.387 * e, 0), 0.433 * e, 0.509 * e, BRONZE, LAITON, 8)
        m.fut((0, -0.497 * e, 0), (0, -0.306 * e, 0), 0.081 * e, 0.271 * e, PATINE, ÉMAIL, 8)
        m.boule((0, -0.522 * e, 0), (0.085 * e, 0.123 * e, 0.085 * e), OR, LAITON, 8, 4)


def fenetres_hautes(m, n, pas, bord):
    # Le vitrage occupe la profondeur de l'entrecolonnement. Les traverses
    # de l'imposte et les soubassements restent lisibles depuis la rive.
    for i in range(n):
        x = (i - (n - 1) * 0.5) * pas
        with m.repere(x, 0.0, bord):
            largeur = pas - 0.977
            if not m.lisible:
                m.panneau((0, 18.901, 0.097), (largeur, 0, 0), (0, 10.99, 0), "6f9696", ÉMAIL)
            else:
                m.bloc((0, 18.911, 0.091), (largeur + 0.074, 11.947, 0.285), NOYER, BOIS)
                for k in (-1, 0, 1):
                    for y, h, ton in [(17.634, 8.243, "427886"), (23.361, 2.629, "7fb7b6")]:
                        m.panneau(
                            (k * largeur / 3, y, 0.262), (largeur / 3 - 0.205, 0, 0), (0, h, 0), ton, ÉMAIL
                        )
                for k in (-1, 1):
                    m.bloc((k * (largeur * 0.5 + 0.116), 18.855, 0.223), (0.265, 12.432, 0.61), CALCAIRE, GRÈS)
                    if m.pres:
                        m.bloc((k * largeur / 6, 18.916, 0.282), (0.108, 11.82, 0.149), ACAJOU, BOIS)
                        m.bloc((k * largeur * 0.5, 18.923, 0.28), (0.101, 11.82, 0.072), BRONZE, LAITON)
                for y, h, l in [(13.025, 0.419, 0.733), (12.611, 0.417, 0.661), (24.976, 0.618, 0.956)]:
                    m.bloc((0, y, 0.341), (pas - 0.327, h, l), IVOIRE if y > 13.0 else CALCAIRE, GRÈS)
                if m.pres:
                    for y in (16.15, 19.637, 21.884):
                        m.bloc((0, y, 0.314), (largeur, 0.188, 0.189), ACAJOU, BOIS)
                    for k in (-1, 0, 1):
                        m.disque(k * largeur / 3, 23.36, 0.346, 0.229, OR, LAITON, 10, 0.126)
                        for s in (-1, 1):
                            m.poutre(
                                (k * largeur / 3 - s * 0.082, 23.36, 0.297),
                                (k * largeur / 3 - s * (largeur / 6 - 0.104), 24.637, 0.297),
                                0.103,
                                BRONZE,
                                LAITON,
                            )
                            m.poutre(
                                (k * largeur / 3 - s * 0.082, 23.36, 0.297),
                                (k * largeur / 3 - s * (largeur / 6 - 0.104), 22.12, 0.297),
                                0.103,
                                BRONZE,
                                LAITON,
                            )
    for i in range(n + 1):
        x = (i - n * 0.5) * pas
        m.bloc((x, 18.567, bord + 0.148), (0.457, 15.486, 0.737), IVOIRE, GRÈS)
        if m.lisible:
            m.bloc((x, 25.392, bord + 0.365), (0.764, 1.016, 0.86), CALCAIRE, GRÈS)
            m.bloc((x, 25.914, bord + 0.43), (0.951, 0.224, 1.002), IVOIRE, GRÈS)
            m.bloc((x, 11.759, bord + 0.288), (0.812, 1.433, 0.754), CALCAIRE, GRÈS)


def loge(m):
    """Le bandeau de tuile sépare les fenêtres hautes de la galerie basse."""
    m.bloc((0, 9.366, 0), (42.16, 4.231, 17.432), "acaa98", GRÈS)
    m.bloc((0, 18.36, 0), (41.97, 15.986, 17.11), "cbccb9", GRÈS)
    for y, h, large, prof, ton, mat in [
        (7.41, 0.419, 42.84, 18.888, NOYER, BOIS),
        (10.012, 0.447, 44.667, 19.818, ACAJOU, BOIS),
        (10.385, 0.261, 44.85, 20.111, CEDRE, TUILES),
        (11.64, 0.211, 42.531, 17.972, IVOIRE, GRÈS),
        (26.134, 0.551, 43.014, 18.314, CHENE, BOIS),
    ]:
        m.bloc((0, y, 0), (large, h, prof), ton, mat)
    for a in range(4):
        with m.repere(a=a * pi * 0.5):
            n, demi, bord = (6, 20.23, 8.555) if a % 2 == 0 else (3, 7.777, 20.985)
            fenetres_hautes(m, n, demi * 2 / n, bord)
            for i in range(n):
                x = (2 * i - n + 1) * demi / n
                m.panneau((x, 8.739, bord + 0.201), (demi * 2 / n - 0.47, 0, 0), (0, 2.176, 0), "49605e", ÉMAIL)
                if m.lisible:
                    for k in (-1, 0, 1):
                        m.bloc(
                            (x + k * demi / (n * 1.63), 8.772, bord + 0.268), (0.125, 2.228, 0.233), IVOIRE, GRÈS
                        )
            l, p, dx, dp = (22.4, 10.041, 21.183, 8.947) if a % 2 == 0 else (10.041, 22.4, 8.947, 21.183)
            m.face(
                [(-l, 10.526, p), (l, 10.526, p), (dx, 11.64, dp), (-dx, 11.64, dp)],
                POTS,
                TUILES,
                [(0, 1), (l * 0.786, 1), (dx * 0.786, 0), (0, 0)],
            )
            if m.lisible and a % 2 == 0:
                for i in range(-2, 3):
                    with m.repere(i * 6.828, 26.238, 8.816):
                        m.bloc((0.0, 1.414, 0.0), (2.365, 2.96, 2.629), CALCAIRE, GRÈS)
                        m.toit(2.777, 3.54, 2.82, 1.157, "pots", 0.0, tuiles=False)
                        m.baie(0, 1.59, 1.334, 1.392, 2.24, arc=True)
            if m.pres:
                for i in range(-int(demi), int(demi) + 1):
                    m.bloc((i, 9.77, bord + 0.706), (0.182, 0.493, 1.066), CHENE, BOIS)


def pavillon(m):
    loge(m)
    with m.repere(y=18.94):
        couverture(m)
        for x in FILES:
            ferme(m, x)
        if m.lisible:
            for s in (-1, 1):
                demi_ferme(m, s)
    for s in (-1, 1):
        m.bloc((0, 6.905, s * 8), (44.88, 0.644, 0.714), ACAJOU, BOIS)
        for x in FILES:
            porteur(m, x, s)
        if m.lisible:
            m.bloc((0, 6.630, s * 8), (44.927, 0.102, 0.815), CHENE, BOIS)
            for k in (-1, 1):
                lanterne(m, k * 12, s * 8, 5.022, 0.984)
    for x in FILES:
        m.bloc((x, 7.177, 0), (0.569, 0.412, 17.783), CHENE, BOIS)
    if m.lisible:
        m.bloc((0, 7.161, 0), (41.862, 0.147, 17.429), MIEL, BOIS)
        for j in range(-3, 4):
            if j:
                m.bloc((0, 7.015, j * 2.174), (41.124, 0.225, 0.264), NOYER, BOIS)
        if m.pres:
            for x in range(-20, 21):
                m.bloc((x, 7.019, 0), (0.04, 0.175, 16.891), CHENE, BOIS)
            for x in range(-3, 4):
                if x:
                    for z in range(-2, 3):
                        m.disque(x * 5.42, 6.821, z * 2.397, 0.192, OR, LAITON, 8, 0.112)
        lanterne(m, 0, 0, 4.612, 1.549)
