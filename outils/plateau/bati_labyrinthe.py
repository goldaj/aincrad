"""Fût d'argent et seuil méridional du labyrinthe.

Les 72 pans reprennent le tracé V2. Tour désigne le cylindre de 300 m et
Seuil la porte en retrait à 150 m au sud de son axe. Les deux pièces restent
distinctes pour leurs changements de détail et le contact avec la dalle.
"""

from math import cos, sin, tau, pi

from maillage import melange, BOIS, GRÈS, LAITON, FER, CUIVRE, ÉMAIL, FEU
from bati_formes import CALCAIRE, IVOIRE, BLEU, FER_NOIR, OR, BRONZE, CHENE, NOYER
from bati_relief import anneau, cabochon, chanfrein, ecusson, palmette, relief

PIERRE = "c9b698"
SCHISTE = "907f70"
ARGENT = "d7d9de"
JASPE = "385d69"
FER_FROID = "758b8e"
SOCLE = 150.041
PAN = pi / 72
# Les niveaux sont communs aux 72 pans et aux trois distances de lecture.
# La sixième cote indique le dessus de l'ouverture du portail.
ASSISES_HAUTES = (
    -3.98,
    3.025,
    6.418,
    11.132,
    16.474,
    21.269,
    28.476,
    34.8,
    40.5,
    46.6,
    51.124,
    56.84,
    62.88,
    67.1,
    71.88,
    77.378,
    83.044,
    89.234,
    94.328,
    100.0,
)


def rosace(m, x, y, z, r, angle=0, bleu=BLEU, bronze=BRONZE):
    """Quatre pointes sur l'émail. Le revers de chaque nervure rentre dans sa plaque."""
    with m.repere(x, y, z):
        n = m.echelle(20, 14, 10)
        m.disque(0, 0, -0.045 * r, r, bronze, CUIVRE, n, 0.324 * r)
        m.disque(0, 0, 0.126 * r, 0.813 * r, bleu, ÉMAIL, n, 0.144 * r)
        for i in range(4):
            a = angle + i * pi / 2
            palmette(
                m,
                (-0.024 * r * sin(a), 0.024 * r * cos(a), 0.194 * r),
                0.744 * r,
                0.406 * r,
                0.089 * r,
                a,
                OR,
            )
        if m.lisible:
            cabochon(m, (0, 0, 0.196 * r), 0.176 * r, bronze, n=8)
        if m.pres:
            anneau(m, (0, 0, 0.114 * r), 0.935 * r, 0.087 * r, 0.078 * r, OR, n=n)
            for i in range(4):
                t = angle + (i + 0.5) * pi / 2
                cabochon(m, (0.572 * r * sin(t), 0.572 * r * cos(t), 0.193 * r), 0.073 * r, OR, n=5)


def assises(m, i):
    """Quatre rangs au parement irrégulier, taillés aux deux coins opposés."""
    origine = SOCLE * cos(PAN)
    for rang, (h0, h1) in enumerate([(-0.51, 0.576), (0.606, 1.31), (1.344, 1.954), (1.988, 2.597)]):
        nombre = 4 + (i * 19 + rang * 3) % 4
        joints = (
            [-6.377]
            + [-6.377 + j * 12.754 / nombre + m.r.uniform(-0.439, 0.439) for j in range(1, nombre)]
            + [6.377]
        )
        for j, (a, b) in enumerate(zip(joints, joints[1:])):
            h = h0 + m.r.uniform(0.0, 0.032)
            k = h1 - m.r.uniform(0.0, 0.027)
            ton = melange(("b0bac2", "a7b3b5", "c6c8c0", "afa9a1")[rang], m.r.uniform(0.87, 1.093))
            v = origine + m.r.uniform(0.048, 0.092)
            u = 0.051 if j % 3 else 0.117
            bord = [
                (a + 0.021, h + u),
                (a + u, h),
                (b - 0.026, h),
                (b - 0.026, k - u),
                (b - u, k),
                (a + 0.021, k),
            ]
            face = [(x, y, v) for x, y in bord]
            dos = [(x, y, origine - 0.015) for x, y in bord]
            m.face(face, ton, GRÈS)
            for p in range(len(bord)):
                q = (p + 1) % len(bord)
                m.face([dos[p], dos[q], face[q], face[p]], melange(ton, 1.017 if p == 4 else 0.776), GRÈS)


def reliefs(m, i):
    """Des roses de cuivre ponctuent le pied du cylindre sans ajouter d'entrée."""
    if m.pres:
        assises(m, i)
    if i % 18 == 0 or i in (1, 71, 7, 23, 47, 63):
        haut = 15.219 if not i % 18 else 18.739 if i not in (1, 71) else 12.134
        m.bloc((0, haut - 0.616, 149.984), (4.951, 1.177, 0.724), "9ca7b4", FER)
        m.bloc((0, haut - 1.183, 149.966), (5.428, 0.236, 0.708), BRONZE, CUIVRE)
        for s in (-1, 1):
            m.bloc((s * 2.091, (haut + 1.977) * 0.5, 149.928), (0.291, haut - 4.117, 0.414), PIERRE, GRÈS)
            m.poutre(
                (s * 2.153, haut - 1.346, 150.146), (s * 0.165, haut - 3.44, 150.146), 0.164, BRONZE, CUIVRE
            )
        h = haut - 5.221
        m.disque(0, h, 150.005, 1.939, "839398", FER, 20, 0.477)
        rosace(m, 0, h, 150.284, 1.683, i * pi / 18, JASPE)
    elif i % 5 == 1 or i % 7 == 3:
        # Les incrustations étaient à quelques centimètres devant le parement.
        # La tranche postérieure pénètre maintenant jusqu'au fond minéral.
        for s in (-1, 1):
            m.poutre((s * 0.115, 4.501, 149.896), (s * 4.974, 5.935, 149.896), 0.167, FER_FROID, FER)
            m.poutre((s * 0.102, 4.157, 149.886), (s * 3.419, 5.127, 149.886), 0.077, BRONZE, CUIVRE)
        relief(
            m, (0, 4.353, 149.917), [(0, -0.485), (0.317, 0), (0, 0.514), (-0.317, 0)], 0.258, BRONZE, CUIVRE
        )


def nervure(m, biais):
    """Profil étroit au contact du promeneur, renforcé au-dessus des assises."""
    m.bloc((biais, -0.661, 149.74), (0.731, 6.482, 0.643), "a1acb9", FER)
    m.bloc((0, 51.271, 149.792), (0.732, 97.448, 1.384), "a1acb9", FER)
    if m.lisible:
        m.bloc((0, 2.571, 149.786), (1.048, 0.297, 1.328), BRONZE, CUIVRE)
    if m.lisible:
        m.bloc((0, 51.289, 150.479), (0.212, 97.311, 0.132), "d8dfe2", GRÈS)
    if m.pres:
        m.bloc((biais, -0.637, 150.051), (0.212, 6.184, 0.152), "d8dfe2", GRÈS)
    for y in (8, 36, 64, 92):
        if m.lisible:
            m.bloc((0, y, 150.413), (1.282, 2.127, 0.562), BRONZE, CUIVRE)
        else:
            # À cette distance, conserver la face de la plaque et son
            # crochet supérieur pour ne jamais perdre le motif rythmé.
            a, b = y - 1.0635, y + 1.0635
            m.face(
                [(-0.641, a, 150.694), (0.641, a, 150.694), (0.641, b, 150.694), (-0.641, b, 150.694)],
                BRONZE,
                CUIVRE,
            )
            m.face(
                [(-0.641, b, 150.694), (0.641, b, 150.694), (0.641, b, 150.132), (-0.641, b, 150.132)],
                BRONZE,
                CUIVRE,
            )
        if m.pres:
            m.disque(0, y, 150.747, 0.426, OR, LAITON, 8, 0.117)
        elif m.lisible:
            clou = [
                (0, y - 0.533, 150.678),
                (0.533, y, 150.678),
                (0, y + 0.533, 150.678),
                (-0.533, y, 150.678),
            ]
            for i, p in enumerate(clou):
                m.face([clou[i - 1], p, (0, y, 150.806)], OR, LAITON)


def pilier(m):
    """Les douze grands médaillons gardent leur portée jusque dans la brume."""
    m.bloc((0, 61.619, 149.791), (1.791, 76.754, 2.21), "c2cad0", FER)
    m.bloc((0, 36.178, 150.261), (3.802, 18.127, 1.98), "c9ced7", GRÈS)
    for s in (-1, 1):
        m.poutre((s * 0.429, 23.819, 150.741), (s * 1.458, 27.846, 150.741), 0.718, BRONZE, CUIVRE)
    m.disque(0, 35.821, 151.496, 1.505, BRONZE, CUIVRE, 12, 0.649)
    if not m.lisible:
        m.disque(0, 35.821, 151.857, 1.146, "5b9294", ÉMAIL, 12, 0.139)
        return
    for y in (27.298, 45.063):
        m.bloc((0, y, 150.144), (4.132, 0.459, 2.416), PIERRE, GRÈS)
    m.disque(0, 35.821, 151.811, 1.101, "5b9294", ÉMAIL, 12, 0.095)
    anneau(m, (0, 35.821, 151.876), 1.146, 0.131, 0.101, OR, LAITON, 12)
    relief(m, (0, 35.821, 151.879), [(0, -0.891), (0.417, 0), (0, 0.891), (-0.417, 0)], 0.061, OR, LAITON)
    if m.pres:
        for s in (-1, 1):
            relief(
                m,
                (s * 0.683, 35.821, 151.88),
                [(0, -0.266), (0.199, 0), (0, 0.266), (-0.199, 0)],
                0.059,
                IVOIRE,
                GRÈS,
            )


def parement(m, i, a, b, point):
    """Conserver le veinage de chaque assise quand les ferrures s'effacent."""
    largeur = 300.0 * sin(PAN)
    teinte = melange(ARGENT, 1 + 0.056 * cos(4.022 * i))
    for j, (bas, haut) in enumerate(zip(ASSISES_HAUTES, ASSISES_HAUTES[1:])):
        if i == 0 and bas < 21.269:
            continue
        # Déplacer et tourner la pierre dans les UV du modèle, sans dépendre
        # de l'ordre des détails propres à chaque distance de lecture.
        m.fibres((i, j, 2.71))
        angle = 1.846 * j + 2.813 * i + 0.27 * sin(1.47 * j + 0.57 * i)
        taille = 6.23 + 0.47 * sin(2.31 * i + 4.712 * j)
        u, v = cos(angle) / taille, sin(angle) / taille
        c, d = largeur * u, largeur * v
        e, f = (bas - haut) * v, (haut - bas) * u
        m.face(
            [point(a, bas), point(b, bas), point(b, haut), point(a, haut)],
            melange(teinte, 1 + 0.023 * cos(i * 3.148 + j * 2.554 + i * j * 0.877)),
            GRÈS,
            [(0, 0), (c, d), (c + e, d + f), (e, f)],
        )


def tour(m):
    """Fût d'argent monumental posé sur le sol, interrompu par une seule entrée."""
    for i in range(72):
        a, b = (2 * i - 1) * PAN, (2 * i + 1) * PAN

        def p(angle, h, r=150.0):
            return sin(angle) * r, h, cos(angle) * r

        parement(m, i, a, b, p)
        with m.repere(a=-a):
            # Les deux demi-joints de l'entrée laissent le passage aux battants.
            nervure(m, (2 * i - 1) * 0.281 if i < 2 else 0.0)
        if i:
            if m.lisible:
                with m.repere(a=-2 * PAN * i):
                    reliefs(m, i)
            profils = [
                (-3.72, 6.45, SOCLE, "a7b3bd"),
                (2.633, 0.551, 150.69, "d2c4ac"),
                (6.216, 0.369, 150.45, "ad9779"),
            ]
            for y, h, r, col in profils if m.lisible else profils[:1]:
                m.face([p(a, y, r), p(b, y, r), p(b, y + h, r), p(a, y + h, r)], col, GRÈS)
                for hh in (y, y + h):
                    m.face(
                        [p(a, hh, 149.98), p(b, hh, 149.98), p(b, hh, r), p(a, hh, r)][
                            :: 1 if hh == y else -1
                        ],
                        col,
                        GRÈS,
                    )
        if i % 6 == 0:
            with m.repere(a=-2 * PAN * i):
                pilier(m)
    for y, h, r in (
        (22.416, 1.956, 151.08),
        (51.147, 1.772, 150.84),
        (77.384, 1.197, 150.93),
        (98.317, 3.346, 151.268),
    ):
        m.couronne(0, y, 0, r, h, "a2b3c2", FER, 72)
        # Le liseré des quatre cerclages reste lisible au-dessus de la forêt.
        m.couronne(0, y + 0.371 * h, 0, r + 0.241, 0.261, "d8b986", LAITON, 72)


def penture(m, s, y):
    """Trois pentures traversantes par battant, chacune avec un pivot côté pierre."""
    x = s * 6.341
    chanfrein(m, (s * 3.674, y, 0.067), (5.424, 0.367, 0.184), FER_NOIR, FER, 0, 0.041)
    m.couronne(x, y, 0.082, 0.153, 0.881, BRONZE, CUIVRE, 8)
    # La bride rejoint le scellement du gond derrière le retour de pierre.
    for k in (-1, 1):
        m.bloc((s * 6.636, y + k * 0.332, 0.081), (0.421, 0.155, 0.161), FER_NOIR, FER)
    relief(m, (s * 0.938, y, 0.097), [(0, -0.394), (0.623, 0), (0, 0.394), (-0.623, 0)], 0.236, FER_NOIR, FER)
    if not m.pres:
        return
    relief(m, (s * 0.938, y, 0.203), [(0, -0.191), (0.392, 0), (0, 0.191), (-0.392, 0)], 0.105, OR, LAITON)
    for k in (-1, 1):
        m.couronne(x, y + k * 0.388, 0.081, 0.177, 0.127, OR, LAITON, 10)
        m.bloc((s * 3.78, y + k * 0.143, 0.138), (5.024, 0.042, 0.111), BRONZE, CUIVRE)
        # Les deux feuilles reviennent du gond vers le clou, en miroir
        # au-dessus et au-dessous de la sangle de fer.
        a = s * (1.106 if k == 1 else pi - 1.106)
        palmette(m, (s * 5.96, y + 0.112 * k, 0.021), 0.72, 0.291, 0.083, a, BRONZE, CUIVRE)
        cabochon(m, (s * 5.6, y + 0.293 * k, 0.058), 0.089, OR, n=6)
    for i in range(6):
        cabochon(m, (s * (1.598 + 0.867 * i), y, 0.156), 0.103, OR, n=7)


def poignee(m, s):
    """Un battant d'anneau à hauteur de main sur sa platine vissée au bois."""
    with m.repere(s * 0.706, 1.467, 0):
        ecusson(m, (0, 0, 0.065), 0.682, 1.137, 0.132, FER_NOIR, FER, 0.248)
        m.disque(0, 0.172, 0.143, 0.162, BRONZE, CUIVRE, 12, 0.101)
        # L'anneau descend sur le renflement du tenon.
        anneau(m, (0, -0.047, 0.204), 0.258, 0.054, 0.044, OR, n=18, libre=True)
        cabochon(m, (0, 0.172, 0.175), 0.096, OR, n=8)
        cabochon(m, (0, -0.408, 0.123), 0.048, OR, n=6)
        for k in (-1, 1):
            cabochon(m, (k * 0.189, 0.344, 0.127), 0.044, OR, n=6)


def losange(m, s, y):
    """Écusson à quatre pointes et cadre brisé sur le bois brun."""
    with m.repere(s * 3.324, y):
        contour = [(0, -2.116), (1.922, 0), (0, 2.116), (-1.922, 0)]
        relief(m, (0, 0, 0.032), contour, 0.129, NOYER, BOIS, 0.123)
        relief(m, (0, 0, 0.116), [(x * 0.885, h * 0.885) for x, h in contour], 0.129, "bc7652", BOIS)
        if not m.lisible:
            m.disque(0, 0, 0.223, 0.876, BRONZE, CUIVRE, 8, 0.226)
            relief(m, (0, 0, 0.331), [(0, -0.61), (0.61, 0), (0, 0.61), (-0.61, 0)], 0.083, OR, LAITON)
            return
        for t in range(4):
            x, h = contour[t]
            u, v = contour[(t + 1) % 4]
            m.poutre(
                (x * 0.951 + u * 0.049, h * 0.951 + v * 0.049, 0.072),
                (x * 0.049 + u * 0.951, h * 0.049 + v * 0.951, 0.072),
                0.193,
                BRONZE,
                CUIVRE,
                0.154,
            )
            if m.pres:
                relief(
                    m,
                    (x * 0.923, h * 0.923, 0.113),
                    [(0, -0.284), (0.261, 0), (0, 0.284), (-0.261, 0)],
                    0.202,
                    FER_NOIR,
                    FER,
                )
                cabochon(m, (x * 0.923, h * 0.923, 0.197), 0.122, OR, n=8)
                for k in (0.27, 0.73):
                    cabochon(m, (k * x + (1 - k) * u, k * h + (1 - k) * v, 0.128), 0.076, OR, n=6)
        rosace(m, 0, 0, 0.223, 0.876, 0.0, JASPE)


def bas_ouvrant(m, s):
    """Petits panneaux plus sombres dans le soubassement des grands vantaux."""
    chanfrein(m, (s * 3.251, 0.336, 0.054), (6.341, 0.364, 0.194), NOYER, BOIS)
    for i in range(3):
        x = s * (2.008 + i * 1.565)
        ecusson(m, (x, 1.294, 0.037), 1.484, 1.302, 0.144, NOYER, BOIS, 0.081)
        ecusson(
            m,
            (x, 1.294, 0.097),
            1.241,
            1.092,
            0.099,
            melange(CHENE, 0.937 + 0.049 * cos(3.41 * i)),
            BOIS,
            0.132,
        )
        for k in (-1, 1):
            cabochon(m, (x - 0.592, 1.297 + k * 0.512, 0.112), 0.047, BRONZE, n=5)
            cabochon(m, (x + 0.592, 1.297 + k * 0.512, 0.112), 0.047, BRONZE, n=5)
            m.bloc((x, 1.298 + k * 0.467, 0.133), (0.747, 0.044, 0.043), BRONZE, CUIVRE)
        relief(
            m, (x, 1.292, 0.143), [(0, -0.376), (0.395, 0), (0, 0.376), (-0.395, 0)], 0.072, BRONZE, CUIVRE
        )
        relief(m, (x, 1.292, 0.187), [(0, -0.231), (0.253, 0), (0, 0.231), (-0.253, 0)], 0.061, JASPE, ÉMAIL)
        cabochon(m, (x, 1.293, 0.209), 0.058, OR, n=6)


def battant(m, s):
    """Vantail de 6,47 m de large. Recul de 4 m sur l'axe de la tour."""
    with m.repere(0, 0, -4):
        # Le dos du châssis rejoint la masse du seuil, y compris au dernier relais.
        m.bloc((s * 3.291, 7.47, -0.172), (6.569, 15.872, 0.302), "3e312b", BOIS)
        if m.pres:
            pas = 6.441 / 15
            for i in range(15):
                teinte = melange(CHENE, 0.978 + 0.106 * sin(i * 1.763))
                m.bloc(
                    (s * (0.026 + (i + 0.5) * pas), 7.596, -0.044), (0.979 * pas, 15.731, 0.147), teinte, BOIS
                )
        else:
            m.bloc((s * 3.265, 7.591, -0.028), (6.409, 15.654, 0.119), CHENE, BOIS)
        m.bloc((s * 0.19, 7.615, 0.059), (0.293, 15.844, 0.164), BRONZE, CUIVRE)
        m.bloc((s * 5.949, 7.579, 0.052), (0.251, 15.821, 0.15), BRONZE, CUIVRE)
        if not m.pres:
            m.bloc((s * 3.251, 0.336, 0.062), (6.341, 0.364, 0.095), NOYER, BOIS)
            for i in range(3):
                x = s * (2.008 + i * 1.565)
                m.bloc((x, 1.294, 0.063), (1.484, 1.302, 0.101), NOYER, BOIS)
                if m.lisible:
                    relief(
                        m,
                        (x, 1.294, 0.129),
                        [(0, -0.353), (0.38, 0), (0, 0.353), (-0.38, 0)],
                        0.091,
                        BRONZE,
                        CUIVRE,
                    )
        for y in (2.43, 7.943, 13.835):
            if m.lisible:
                penture(m, s, y)
            else:
                m.bloc((s * 3.422, y, 0.064), (6.027, 0.426, 0.198), FER_NOIR, FER)
        for y in (5.232, 10.829):
            losange(m, s, y)
        if not m.lisible:
            m.disque(s * 1.243, 4.287, 0.094, 0.637, BRONZE, CUIVRE, 8, 0.211)
            return
        # La paire de disques à mi-hauteur reprend les battants de la vue depuis le bois.
        m.disque(s * 1.243, 4.287, 0.142, 0.637, FER_NOIR, FER, 12, 0.352)
        m.disque(s * 1.243, 4.287, 0.325, 0.432, OR, LAITON, 12, 0.193)
        if m.pres:
            cabochon(m, (s * 1.243, 4.287, 0.411), 0.214, BRONZE, n=10)
            anneau(m, (s * 1.243, 3.813, 0.469), 0.532, 0.107, 0.099, BRONZE, n=18, libre=True)
            poignee(m, s)
            bas_ouvrant(m, s)
            for k in (-1, 1):
                m.bloc((s * 0.19 + k * 0.109, 7.943, 0.141), (0.034, 15.085, 0.053), OR, LAITON)
            for i in range(13):
                cabochon(m, (s * 0.196, 0.737 + i * 1.136, 0.135), 0.069, OR, n=6)
            chanfrein(m, (s * 3.172, 14.933, 0.056), (5.528, 0.27, 0.11), NOYER, BOIS)
            for i in range(5):
                x = s * (1.166 + 1.079 * i)
                relief(
                    m,
                    (x, 14.763, 0.084),
                    [(0, -0.471), (0.427, 0), (0, 0.473), (-0.427, 0)],
                    0.202,
                    BRONZE,
                    CUIVRE,
                )
                cabochon(m, (x, 14.762, 0.171), 0.101, OR, n=8)


def jambage(m, s):
    """Le profil monte en encorbellement au-dessus du passant."""
    x = s * 7.334
    m.bloc((s * 9.684, 9.156, -4.84), (5.767, 24.241, 8.48), "bdc6c7", GRÈS)
    m.bloc((x, 0.035, -2.38), (1.447, 4.709, 4.351), "dde1dc", GRÈS)
    m.bloc((x, 11.772, -2.131), (1.481, 18.958, 4.729), "dde1dc", GRÈS)
    m.bloc((x, 11.715, 0.259), (0.612, 18.877, 0.445), BRONZE, CUIVRE)
    m.bloc((x, 0.43, -0.154), (0.617, 3.911, 0.199), BRONZE, CUIVRE)
    m.bloc((x, 0.995, -2.506), (1.681, 0.384, 4.619), PIERRE, GRÈS)
    for y in (2.49, 16.582, 19.812):
        m.bloc((x, y, -2.186), (1.681, 0.384, 5.646), PIERRE, GRÈS)
    if not m.lisible:
        return
    m.bloc((x, 14.861, 0.372), (1.922, 0.573, 1.127), CALCAIRE, GRÈS)
    m.bloc((x, 15.383, 0.459), (2.316, 0.533, 1.317), PIERRE, GRÈS)
    for h in (5.223, 10.835):
        m.disque(x, h, 0.356, 0.649, FER_NOIR, FER, 10, 0.504)
        relief(m, (x, h, 0.561), [(0, -0.449), (0.436, 0), (0, 0.449), (-0.436, 0)], 0.306, OR, LAITON)
        if m.pres:
            cabochon(m, (x, h, 0.694), 0.146, BRONZE)
    if not m.pres:
        return
    # Appareil des retours dans la feuillure des deux battants.
    with m.repere(s * 6.61, 0, 0, s * pi / 2):
        for i in range(10):
            y = 0.838 + 1.512 * i
            for j in range(2):
                t = 1.739 + j * 1.783
                m.bloc(
                    (-s * t, y, 0.017),
                    (1.745, 1.478, 0.197),
                    melange(CALCAIRE, 0.95 + 0.095 * sin(i * 3.481 + j)),
                    GRÈS,
                )
        for h in (0.41, 2.426, 7.915, 13.835):
            m.bloc((-s * 2.206, h, 0.031), (3.077, 0.238, 0.267), PIERRE, GRÈS)
    for k in (-1, 1):
        m.bloc((x + k * 0.344, 8.088, 0.247), (0.097, 11.017, 0.652), PIERRE, GRÈS)
        m.bloc((x + k * 0.191, 0.778, -0.156), (0.077, 2.953, 0.234), OR, LAITON)
    for y in (0.478, 1.61, 3.295, 7.908, 13.327):
        if y < 2:
            cabochon(m, (x, y, -0.087), 0.084, OR, n=7)
        else:
            cabochon(m, (x, y, 0.46), 0.174, OR, n=8)


def tympan(m):
    """Rose de cuivre sur un fond pâle taillé en retrait."""
    m.bloc((0, 18.922, -1.542), (13.477, 6.796, 3.222), "c1c6c4", GRÈS)
    m.bloc((0, 15.963, 0.082), (15.743, 0.757, 1.261), BRONZE, CUIVRE)
    # Continuité du plafond jusqu'aux deux feuillures en fond de niche.
    m.bloc((0, 15.625, -2.412), (13.747, 0.677, 4.676), PIERRE, GRÈS)
    m.arc(0, 16.362, 0.422, 6.471, 0.978, 0.832, CALCAIRE, GRÈS, 0.623)
    if m.lisible:
        m.arc(0, 16.387, 0.427, 6.327, 0.237, 0.964, BRONZE, CUIVRE, 0.623)
        m.bloc((0, 15.483, -0.356), (13.614, 0.385, 1.733), CALCAIRE, GRÈS)
        m.bloc((0, 16.328, 0.382), (16.385, 0.145, 0.997), OR, LAITON)
        for s in (-1, 1):
            m.bloc((s * 4.872, 18.002, 0.048), (3.903, 0.231, 0.358), PIERRE, GRÈS)
    m.disque(0, 18.397, 0.189, 1.632, "839398", FER, 16, 0.468)
    rosace(m, 0, 18.397, 0.477, 1.521)
    if m.lisible:
        for i in range(21):
            if not m.pres and i % 5:
                continue
            a, b = pi * (i + 0.025) / 21, pi * (i + 0.975) / 21
            contour = [
                (r * cos(t), r * 0.623 * sin(t)) for r, t in ((6.457, a), (7.633, a), (7.633, b), (6.457, b))
            ]
            # Tailler le chanfrein vers le centre de chaque pierre pour que
            # son bord intérieur laisse visible le jonc de bronze de l'arc.
            u = sum(x for x, _ in contour) * 0.25
            v = sum(y for _, y in contour) * 0.25
            relief(
                m,
                (u, 16.354 + v, 0.846),
                [(x - u, y - v) for x, y in contour],
                0.684 if i % 5 == 0 else 0.367,
                IVOIRE if i % 5 == 0 else PIERRE,
                GRÈS,
            )
        for s in (-1, 1):
            palmette(m, (s * 1.663, 18.225, 0.067), 2.633, 0.615, 0.374, -s * 1.371, OR)
            palmette(m, (s * 1.937, 18.186, 0.066), 2.478, 0.464, 0.281, -s * 1.812, BRONZE)
    if m.pres:
        for j in range(9):
            m.bloc(((j - 4) * 1.51, 15.319, -2.398), (0.272, 0.365, 3.317), BRONZE, CUIVRE)


def cerclages(m, x):
    """Les bandes de bronze reprennent les losanges des pentures de la porte."""
    for y, r, h, c, mat in [
        (0.699, 1.77, 0.136, FER_NOIR, FER),
        (0.773, 1.81, 0.061, OR, LAITON),
        (2.861, 1.801, 0.098, FER_NOIR, FER),
        (2.954, 1.792, 0.074, JASPE, ÉMAIL),
        (3.502, 1.791, 0.117, FER_NOIR, FER),
        (3.923, 1.42, 0.079, OR, LAITON),
        (4.265, 1.391, 0.209, JASPE, ÉMAIL),
        (4.398, 1.393, 0.065, OR, LAITON),
        (7.336, 1.011, 0.092, OR, LAITON),
        (7.496, 1.019, 0.208, JASPE, ÉMAIL),
        (7.61, 1.021, 0.067, OR, LAITON),
        (8.669, 1.587, 0.114, FER_NOIR, FER),
        (9.187, 1.964, 0.074, FER_NOIR, FER),
        (9.285, 1.866, 0.137, BRONZE, CUIVRE),
    ]:
        m.couronne(x, y, -0.4, r, h, c, mat, 24)
    m.fut((x, 9.288, -0.4), (x, 9.724, -0.4), 1.552, 1.818, FER_NOIR, FER, 24)
    m.moulure(x, 9.716, -0.4, 1.894, 0.163, OR, LAITON)
    m.couronne(x, 9.793, -0.4, 1.639, 0.066, "de4f18", FEU, 24)
    for k in range(12):
        with m.repere(x, 0.0, -0.4, tau * (k + 0.5) / 12):
            for y, r in [(3.287, 1.824), (8.996, 1.854)]:
                anneau(m, (0, y, r), 0.142, 0.042, 0.076, BRONZE, CUIVRE, 10)
                cabochon(m, (0, y, r + 0.036), 0.093, JASPE, ÉMAIL, 8)
            for s in (-1, 1):
                m.poutre((s * 0.275, 0.669, 1.785), (s * 0.275, 2.899, 1.785), 0.04, BRONZE, CUIVRE)
                m.poutre((s * 0.145, 4.291, 1.281), (s * 0.108, 7.503, 0.924), 0.041, OR, LAITON)
                m.poutre((s * 0.423, 9.69, 1.794), (0.0, 9.307, 1.591), 0.068, OR, LAITON)
            if k % 2 == 0:
                relief(
                    m,
                    (0, 1.813, 1.821),
                    [(0, -0.477), (0.157, 0), (0, 0.477), (-0.157, 0)],
                    0.076,
                    BRONZE,
                    CUIVRE,
                )
                cabochon(m, (0, 1.813, 1.877), 0.087, JASPE, ÉMAIL, 8)
            else:
                relief(
                    m,
                    (0, 1.803, 1.827),
                    [(0, -0.573), (0.154, 0), (0, 0.573), (-0.154, 0)],
                    0.067,
                    JASPE,
                    ÉMAIL,
                )
                cabochon(m, (0, 1.803, 1.856), 0.092, OR, LAITON)
            for y, r in [(4.28, 1.348), (7.49, 0.991)]:
                cabochon(m, (0, y, r), 0.108, OR, LAITON)
            m.poutre((0, 8.339, 1.119), (0, 8.978, 1.792), 0.077, OR, LAITON)
            m.poutre((0, 9.714, 1.82), (0, 9.962, 1.843), 0.115, FER_NOIR, FER)
            cabochon(m, (0, 9.961, 1.842), 0.087, OR, LAITON)


def flammes(m, x, s):
    """Le blanc du foyer s'atténue au sommet de chaque langue de feu."""
    for i in range(17):
        a = tau * i / 11
        rayon = 0.016 if not i else (1.161 if i < 12 else 0.642)
        r = 0.726 if not i else (0.361 if i < 12 else 0.514)
        h = 2.847 if not i else (1.031 if i < 12 else 1.947) + 0.469 * sin(7.23 * i + 1.57 * s)
        w = x + rayon * cos(a)
        z = -0.4 + rayon * sin(a)
        sections = []
        for j, (dy, k, c) in enumerate(
            [
                (0, 0.71, "e96323"),
                (0.146, 1.0, "ffce56"),
                (0.432, 0.741, "ffab35"),
                (0.724, 0.373, "ef7731"),
                (1.0, 0.017, "d04616"),
            ]
        ):
            phi = i * 1.719 + s * 1.11 + j * 1.54
            u = w + h * dy * (0.112 + 0.089 * sin(phi))
            v = z + dy * 0.247 * cos(phi)
            ring = [
                (u + cos(tau * t / 7) * r * k, 9.774 + dy * h, v + sin(tau * t / 7) * r * k) for t in range(7)
            ]
            if sections:
                points, ton = sections[-1]
                for k in range(7):
                    m.face([points[k - 1], points[k], ring[k], ring[k - 1]], mat=FEU, tons=[ton, ton, c, c])
            sections.append((ring, c))


def brasier(m, s):
    """Les deux bornes gardent leur portée et leurs feux sans lumière supplémentaire."""
    x = s * 14.0
    n = m.echelle(24, 16, 12)
    m.couronne(x, 1.116, -0.4, 1.741, 4.451, SCHISTE, GRÈS, n)
    m.moulure(x, 3.284, -0.4, 1.832, 0.446, OR, LAITON)
    m.fut((x, 3.385, -0.4), (x, 8.141, -0.4), 1.357, 0.801, "666875", FER, 12)
    m.fut((x, 8.114, -0.4), (x, 8.959, -0.4), 0.836, 1.774, BRONZE, CUIVRE, 12)
    m.moulure(x, 9.005, -0.4, 1.852, 0.439, OR, LAITON)
    if m.lisible:
        m.moulure(x, 0.367, -0.4, 1.814, 0.524, BRONZE, CUIVRE, n)
        m.couronne(x, 3.668, -0.4, 1.488, 0.297, BRONZE, CUIVRE, 12)
        m.couronne(x, 7.966, -0.4, 1.042, 0.413, FER_NOIR, FER, 12)
        if not m.pres:
            for i in range(6):
                with m.repere(x, 0, -0.4, tau * (i + 0.25) / 6):
                    m.poutre((0, 3.749, 1.254), (0, 7.904, 0.802), 0.166, BRONZE, CUIVRE)
                    m.bloc((0, 1.876, 1.709), (0.363, 1.893, 0.139), FER_NOIR, FER)
    if m.pres:
        m.couronne(x, 7.837, -0.4, 1.112, 0.144, OR, LAITON, 12)
        m.couronne(x, 8.24, -0.4, 1.124, 0.197, OR, LAITON, 12)
        for i in range(12):
            with m.repere(x, 0, -0.4, tau * (i + 0.5) / 12):
                m.poutre((0, 3.749, 1.254), (0, 7.904, 0.802), 0.166, BRONZE, CUIVRE)
                # Retombée à trois pans, incrustée dans le cône de la coupe.
                m.poutre((0, 8.272, 0.986), (0, 8.991, 1.713), 0.229, FER_NOIR, FER)
                m.bloc(
                    (0, 1.815, 1.675),
                    (0.588, 2.419, 0.214),
                    melange(PIERRE, 0.883 + 0.078 * cos(3.76 * i)),
                    GRÈS,
                )
                if i % 2 == 0:
                    m.bloc((0, 1.876, 1.76), (0.363, 1.893, 0.087), FER_NOIR, FER)
                    for h in (1.107, 2.639):
                        cabochon(m, (0, h, 1.794), 0.071, OR)
                else:
                    relief(
                        m,
                        (0, 1.802, 1.764),
                        [(0, -0.906), (0.263, 0), (0, 0.906), (-0.263, 0)],
                        0.096,
                        BRONZE,
                        CUIVRE,
                    )
                    cabochon(m, (0, 1.802, 1.793), 0.072, FER_NOIR, FER)
        cerclages(m, x)
        flammes(m, x, s)
        return
    # À distance, le brasier tient en six flammes.
    for j in range(6):
        t = tau * j / 5
        z = -0.4 if j == 0 else -0.28 + 0.729 * sin(t)
        u = x if j == 0 else x + 0.772 * cos(t)
        m.fut(
            (u, 9.13, z),
            (u + 0.492 * sin(9 * t), 12.52 if not j else 10.086 + 0.719 * (j % 3), z + 0.235),
            0.774 if j == 0 else 0.498,
            0.036,
            "ffb43d" if j % 2 else "fc7221",
            FEU,
            7,
        )


def portail_tour(m):
    """Seuil méridional du premier niveau. L’entrée en jeu se fait à proximité."""
    m.bloc((0, 9.0, -7.792), (17.912, 24.68, 7.044), "66514a", BOIS)
    for s in (-1, 1):
        jambage(m, s)
        battant(m, s)
        brasier(m, s)
    tympan(m)
    if m.pres:
        for s in (-1, 1):
            # Joncs et frise minérale au droit du seuil.
            for x in (6.48, 7.236):
                chanfrein(m, (s * x, 7.82, 0.313), (0.256, 15.46, 0.332), JASPE, ÉMAIL, 1, 0.048)
                chanfrein(m, (s * x, 7.82, 0.504), (0.079, 15.46, 0.113), OR, LAITON, 1, 0.017)
            for i in range(10):
                y = 1.354 + i * 1.418
                relief(
                    m,
                    (s * 6.86, y, 0.386),
                    [(0, -0.469), (0.326, 0), (0, 0.469), (-0.326, 0)],
                    0.289,
                    BRONZE,
                    CUIVRE,
                )
                cabochon(m, (s * 6.86, y, 0.561), 0.147, JASPE, ÉMAIL, 8)
