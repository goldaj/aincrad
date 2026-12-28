"""L'oratoire et la serre. Montrer les embrasures en profondeur sans ouvrir les bâtiments."""

from math import cos, sin, pi, tau
from bati_galerie import soleil, vitrail_ouest, ramure
from maillage import BOIS, BLOC, GRÈS, PLEIN, FER, LAITON, ÉMAIL, FEU, ÉTOFFE, melange
from bati_formes import CALCAIRE, IVOIRE, ASSISE, BLEU, FER_NOIR, OR, BRONZE, CHENE, NOYER, EAU

BLEU_NUIT = "203949"
PATINE = "427e78"


def ogive(m, x, y, z, r, h, section, ton):
    """Deux arcs, une pointe et une section constante de part et d'autre de l'axe."""
    n = m.echelle(12, 7, 5)
    for k in (-1, 1):
        m.courbe(
            [
                (
                    x + k * r * cos(pi * j / (2 * n)),
                    y + h * (0.754 * sin(pi * j / (2 * n)) + 0.246 * (j / n) ** 3),
                    z,
                )
                for j in range(n + 1)
            ],
            section,
            ton,
            GRÈS,
            n=6,
        )


def verre(m, x, y, z, w, h, mode=0):
    """Des morceaux de verre au plomb. Pas d'intérieur domestique projeté."""
    bleu = ["628aa4", "4d838e", "536f93"][mode % 3]
    m.bloc((x, y, z), (w, h, 0.109), bleu, ÉMAIL)
    if not m.lisible:
        return
    m.bloc((x, y + 0.064 * h, z + 0.085), (w, 0.087, 0.114), FER_NOIR, FER)
    for i in (-1, 1):
        m.bloc((x + i * w * 0.236, y, z + 0.085), (0.077, h, 0.105), BRONZE, LAITON)
    if m.pres:
        for i in range(-1, 2):
            u = x + i * w * 0.317
            m.face(
                [
                    (u, y + h * 0.251, z + 0.074),
                    (u + w * 0.136, y + h * 0.319, z + 0.074),
                    (u, y + h * 0.401, z + 0.074),
                    (u - w * 0.136, y + h * 0.319, z + 0.074),
                ],
                ["c4795d", "61aac1", "d1b869"][(i + mode) % 3],
                ÉMAIL,
            )


def chambre(m):
    """Grande table visible depuis la rue par la baie de droite, à une seule adresse."""
    with m.repere(7.352, 0, 20.834):
        # Fond à contre-jour et trumeaux, visibles aussi en longeant la rue.
        m.bloc((0, 2.369, 0.196), (5.596, 4.34, 0.264), "593d32", BOIS)
        for i in (-1, 0, 1):
            x = 1.589 * i
            m.bloc((x, 2.274, 0.418), (1.376, 2.926, 0.129), "578aa0" if i else "bb8550", FEU)
            for s in (-1, 1):
                m.bloc((x + s * 0.703, 2.221, 0.503), (0.096, 3.225, 0.17), NOYER, BOIS)
            m.bloc((x, 2.81, 0.531), (1.4, 0.11, 0.217), NOYER, BOIS)
            m.bloc((x, 2.186, 0.502), (0.067, 2.841, 0.162), NOYER, BOIS)
        m.bloc((0, 3.958, 1.719), (5.498, 0.266, 3.056), NOYER, BOIS)
        m.bloc((0, 0.185, 2.149), (5.596, 0.579, 4.216), "745337", BOIS)
        # L'appui masque la base des pieds, on distingue encore l'entretoise.
        with m.repere(0.009, 0, 2.748, -0.083):
            m.bloc((0, 0.989, 0), (4.451, 0.185, 1.573), CHENE, BOIS)
            m.bloc((0, 0.836, 0), (4.144, 0.227, 1.304), NOYER, BOIS)
            for s in (-1, 1):
                for k in (-1, 1):
                    m.fut(
                        (s * 1.847, 0.327, k * 0.517),
                        (s * 1.847, 0.877, k * 0.517),
                        0.126,
                        0.164,
                        CHENE,
                        BOIS,
                        8,
                    )
                m.bloc((0, 0.602, s * 0.525), (3.816, 0.099, 0.098), CHENE, BOIS)
            if m.lisible:
                for j in range(5):
                    m.bloc(
                        (0, 1.097, (j - 2) * 0.313),
                        (4.477, 0.051, 0.301),
                        melange(CHENE, 0.89 + 0.064 * j),
                        BOIS,
                    )
                # Chemin de table, bord cousu et retombée sur le chant extérieur.
                m.bloc((-0.173, 1.141, 0), (0.807, 0.026, 1.667), "a24148", ÉTOFFE)
                m.bloc((-0.173, 0.89, 0.816), (0.812, 0.509, 0.032), "9c3e45", ÉTOFFE)
                m.bloc((-0.173, 0.735, 0.837), (0.824, 0.047, 0.018), OR, ÉTOFFE)
                for k in (-1, 1):
                    m.couronne(k * 1.538, 1.185, 0, 0.151, 0.117, BRONZE, LAITON, 10)
                    m.fut((k * 1.538, 1.221, 0), (k * 1.538, 1.63, 0), 0.057, 0.069, OR, LAITON, 8)
                    m.couronne(k * 1.538, 1.631, 0, 0.113, 0.087, BRONZE, LAITON, 10)
                    m.couronne(k * 1.538, 1.797, 0, 0.061, 0.282, IVOIRE, GRÈS, 8)
                    m.boule((k * 1.538, 2.016, 0), (0.046, 0.089, 0.046), "ffba58", FEU, 7, 4)


def oratoire(m):
    # Le retour de maçonnerie forme réellement la baie, sans cloison dans l'ouverture.
    m.bloc((0, 6.077, -2.548), (26.0, 14.137, 46.904), CALCAIRE, BLOC)
    for a, b, y, h in [
        (-13, -10.114, 6.077, 14.137),
        (-10.114, -4.59, -0.286, 1.595),
        (-10.114, -4.59, 8.739, 8.807),
        (-4.59, 4.59, 6.077, 14.137),
        (10.114, 13, 6.077, 14.137),
        (4.59, 10.114, -0.286, 1.595),
        (4.59, 10.114, 8.739, 8.807),
    ]:
        m.bloc(((a + b) * 0.5, y, 23.149), (b - a, h, 4.638), CALCAIRE, BLOC)
    chambre(m)
    with m.repere(a=pi / 2):
        m.toit(54.0, 28.0, 13.0, 8.96, "pale", 6.13)
    m.couronne(0, 18.0, -13.0, 7.422, 10.88, IVOIRE, BLOC)
    m.fleche(0, 23.31, -13.0, 8.676, 10.116, "ardoise")
    m.rosace(0, 9.239, 25.534, 2.824)
    m.vantaux(0, 25.454, 4.0, 4.429, NOYER)
    ogive(m, 0, 4.354, 25.645, 2.566, 1.661, 0.271, IVOIRE)
    if m.lisible:
        ogive(m, 0, 4.379, 25.776, 2.822, 1.939, 0.104, ASSISE)
    m.bloc((0, 12.875, 25.782), (26.712, 0.442, 0.945), ASSISE, GRÈS)
    m.bloc((0, 12.548, 25.603), (26.471, 0.236, 0.818), IVOIRE, GRÈS)
    # Le fronton avance devant la croupe, ses arêtiers rejoignent la ligne d'égout.
    m.face([(-12.658, 12.884, 26.236), (12.658, 12.884, 26.236), (0, 19.365, 26.236)], CALCAIRE, BLOC)
    for k in (-1, 1):
        m.poutre((k * 12.934, 12.89, 26.304), (0, 19.56, 26.304), 0.464, ASSISE, GRÈS)
        m.poutre((k * 11.426, 13.114, 26.349), (0, 19.019, 26.349), 0.148, IVOIRE, GRÈS)
        # Remplir aussi les joues, afin que le fronton se lise en vue oblique.
        m.face(
            [
                (k * 12.672, 12.884, 26.227),
                (0, 19.354, 26.227),
                (0, 19.354, 22.406),
                (k * 12.672, 12.884, 25.328),
            ],
            ASSISE,
            GRÈS,
        )
        with m.repere(k * 13.0, 0, 0, -k * pi / 2):
            for i in range(-3, 4):
                m.baie(i * 6.977, 4.11, 0, 2.965, 4.238, barres=True, arc=True)
                if m.lisible:
                    ogive(m, i * 6.977, 6.369, 0.107, 1.747, 2.236, 0.151, IVOIRE)
                    m.disque(i * 6.977, 7.221, 0.175, 0.589, BLEU, ÉMAIL, 12, 0.314)
            m.bloc((0, 0.035, 0.038), (51.981, 1.933, 0.301), ASSISE, BLOC)
            m.bloc((0, 1.025, 0.091), (52.0, 0.264, 0.348), IVOIRE, GRÈS)
        # Sur le pignon, une seule baie ouvre sur la table. Le pendant est un vitrail.
        x = k * 7.352
        if k < 0:
            vitrail_ouest(m)
        m.bloc((x, 0.532, 25.692), (6.328, 0.261, 0.662), IVOIRE, GRÈS)
        m.bloc((x, 4.373, 25.702), (6.129, 0.348, 0.43), ASSISE, GRÈS)
        for s in (-1, 1):
            m.bloc((x + s * 2.821, 2.416, 25.684), (0.302, 4.073, 0.448), IVOIRE, GRÈS)
            m.bloc((x + s * 1.416, 2.422, 25.717), (0.12, 3.743, 0.13), BRONZE, LAITON)
        m.bloc((x, 3.259, 25.723), (5.349, 0.122, 0.179), BRONZE, LAITON)
        ogive(m, x, 4.412, 25.722, 2.872, 2.112, 0.185, CALCAIRE)
        m.disque(x, 5.347, 25.549, 0.793, ASSISE, GRÈS, 16, 0.397)
        m.disque(x, 5.347, 25.803, 0.597, BLEU, ÉMAIL, 16, 0.217)
        if m.lisible:
            soleil(m, x, 5.347, 25.951, .568)
        for u, w, h in [(k * 12.262, 1.516, 12.85), (k * 3.554, 1.151, 11.347)]:
            m.bloc((u, h * 0.5 - 0.413, 25.476), (w, h + 1.14, 0.718), ASSISE, BLOC)
            m.bloc((u, h * 0.5, 25.737), (w * 0.71, h, 0.428), IVOIRE, GRÈS)
            for y in (0.774, h - 0.351):
                m.bloc((u, y, 25.679), (w + 0.25, 0.346, 0.702), CALCAIRE, GRÈS)
        m.colonne(k * 2.615, 25.716, -0.361, 4.373, 0.254, IVOIRE, GRÈS)
        if m.lisible:
            m.lanterne(k * 3.557, 3.134, 25.917, 1.704)
            for j in (-1, 0, 1):
                u = x + 1.195 * j
                verre(m, u, 8.941, 25.566, 0.851, 2.936, j + 1)
                ogive(m, u, 10.374, 25.679, 0.491, 0.638, 0.092, IVOIRE)
                m.bloc((u, 7.439, 25.653), (1.103, 0.199, 0.256), ASSISE, GRÈS)
            m.bloc((x, 11.562, 25.536), (6.359, 0.181, 0.393), ASSISE, GRÈS)
            for j in range(8):
                m.bloc((x + (j - 3.5) * 0.732, 12.125, 25.742), (0.297, 0.783, 0.489), IVOIRE, GRÈS)
            if m.pres:
                for u in (-2.133, 2.133):
                    m.bloc((x + u, 2.419, 25.765), (0.069, 3.739, 0.103), FER_NOIR, FER)
                for a in range(10):
                    m.bloc(
                        (k * 12.262, 1.418 + a * 1.043, 25.881),
                        (1.141, 0.968, 0.269),
                        melange(IVOIRE, 0.927 + 0.068 * cos(7.78 * a)),
                        GRÈS,
                    )
    m.disque(0, 15.462, 26.385, 1.572, ASSISE, GRÈS, 18, 0.271)
    m.disque(0, 15.462, 26.628, 1.211, "4b7f9b", ÉMAIL, 18, 0.236)
    if m.lisible:
        for j in range(8):
            a = tau * j / 8
            m.poutre(
                (0, 15.462, 26.779), (1.244 * cos(a), 15.462 + 1.244 * sin(a), 26.779), 0.093, BRONZE, LAITON
            )
    with m.repere(0, 0, -26.0, pi):
        for i in range(-2, 3):
            m.baie(i * 4.161, 4.179, 0, 1.982, 4.138, barres=True, arc=True)
        m.bloc((0, 0.087, 0.052), (26.047, 2.236, 0.215), ASSISE, BLOC)
        m.bloc((0, 1.153, 0.111), (26.11, 0.261, 0.316), IVOIRE, GRÈS)
        m.rosace(0, 9.537, 0.084, 2.287)


def feuillage(m, base, h, large, ton, n):
    """Chaque feuille est pliée autour de sa nervure et penche vers le jour."""
    x, y, z = base
    for j in range(n):
        a = j * 2.39996 + h * 1.72
        r = large * (0.733 + 0.249 * sin(j * 6.79))
        hauteur = h * (0.375 + 0.726 * j / n)
        avec_jour = melange(ton, 0.904 + 0.317 * cos(j * 14.234))
        with m.repere(x, y, z, -a):
            p = (0, 0, 0)
            q = (0, hauteur * 0.729, r * 0.414)
            v = (0, hauteur, r)
            for s in (-1, 1):
                u = (s * large * 0.283, hauteur * 0.584, r * 0.574)
                points = [p, q, u][::s]
                m.face(points, avec_jour, PLEIN)
                if m.pres and j % 2:
                    u2 = (s * large * 0.202, hauteur * 0.847, r * 0.811)
                    m.face([q, u2, u][::s], melange(avec_jour, 1.08), PLEIN)
                    m.face([q, v, u2][::s], melange(avec_jour, 1.163), PLEIN)
                else:
                    m.face([q, v, u][::s], melange(avec_jour, 1.129), PLEIN)


def corolle(m, x, y, z, r, ton, n):
    def p(t, b, d):
        return x + r * b * cos(t), y + r * b * sin(t), z + r * d

    for j in range(n):
        a = tau * j / n

        q = p(a, 1.0, 0.317)
        m.face(
            [(x, y, z), p(a - 0.482, 0.614, 0.051), q, p(a + 0.482, 0.705, 0.068)],
            melange(ton, 0.973 + 0.131 * sin(5.43 * j)),
            PLEIN,
        )
    if m.pres:
        m.face([p(j * tau / 6, 0.285, 0.128) for j in range(6)], "ffca62", PLEIN)


def pot(m, i, x, y, z, k):
    argile = ["b05236", "bf8763", "bc9375", "5b8c81", "738993"][i % 5]
    ton = ["449069", "799858", "527c49", "489569"][i % 4]
    teinte = ["e96033", "ffba48", "fd7243", "c23742", "ffd173"][i % 5]
    n = m.echelle(10, 6, 5)
    with m.repere(x, y, z):
        m.fut((0, -0.012, 0), (0, 0.433 * k, 0), 0.212 * k, 0.326 * k, argile, GRÈS, n, cap=False)
        if m.pres:
            m.couronne(0, 0.388 * k, 0, 0.346 * k, 0.112 * k, melange(argile, 1.127), ÉMAIL, n)
        m.face(
            [(0.308 * k * sin(j * tau / n), 0.447 * k, 0.308 * k * cos(j * tau / n)) for j in range(n)],
            "493628",
            GRÈS,
        )
        if i % 4 == 2:
            ramure(m, 0, .443*k, 0, k, "48816b")
        else:
            h, r = ((1.443,.417),(.718,.693),(1.,.51),(1.149,.569))[i%4]
            feuillage(m, (0, .443*k, 0), h*k, r*k, ton, m.echelle(17, 7, 5))
        if i % 7 == 3:
            return
        for j in range(m.echelle(3, 1, 1)):
            a = j * 2.39 + i * 0.68
            c = (0.359 * k * cos(a), (1.32 + 0.369 * sin(a) + 0.21 * j) * k, 0.194 * k * sin(a))
            m.fut((0, 0.454 * k, 0), c, 0.021 * k, 0.013 * k, ton, PLEIN, 4, cap=False)
            corolle(m, *c, k * (0.176 if i % 3 else 0.198), teinte, 5 + i % 4 if m.pres else 5)


def chassis(m, i, pas, entree, angle):
    """Arrière-plan émaillé, tablettes garnies, puis trois niveaux de croisillons."""
    bleu = ["297781", "307684", "488892", "428787"][i % 4]
    m.bloc((0, 3.126, -1.726), (pas + 0.015, 5.573, 0.109), bleu, ÉMAIL)
    if entree:
        m.bloc((0, 2.759, -0.211), (pas + 0.014, 5.694, 0.344), PATINE, FER)
        return
    if not m.lisible:
        m.bloc((0, 3.129, -0.082), (pas + 0.019, 5.041, 0.127), bleu, ÉMAIL)
        m.bloc((0, 1.649, 0.009), (pas - 0.129, 1.235, 0.117), "509973", ÉMAIL)
        return
    if angle:
        # Un fond de verre opalin ferme le coin sans superposer les deux séries de pots.
        m.bloc((0, 3.177, -0.191), (pas - 0.018, 4.97, 0.181), EAU, ÉMAIL)
        m.disque(0, 3.04, -0.093, 0.762, BRONZE, LAITON, 14, 0.113)
        m.disque(0, 3.04, -0.028, 0.667, BLEU, ÉMAIL, 14, 0.066)
        m.disque(0, 3.04, 0.026, 0.338, EAU, ÉMAIL, 10, 0.052)
    else:
        hauteur = 0.987 if i % 3 else 1.421
        m.bloc((0, hauteur - 0.071, -0.806), (pas, 0.143, 1.438), NOYER, BOIS)
        for k in (-1, 1):
            m.bloc((k * 1.136, (hauteur + 0.51) * 0.5, -0.427), (0.143, hauteur - 0.411, 0.169), BRONZE, LAITON)
        if i % 4 == 0:
            pot(m, i, 0.094, hauteur, -0.849, 1.452)
        else:
            pot(m, i, -0.621, hauteur, -0.893, 1.101 if i % 2 else 0.837)
            pot(m, i + 3, 0.678, hauteur, -0.746, 0.814 if i % 2 else 1.217)
        if m.pres:
            # Deux rangs décalés. La tablette haute est suspendue à la charpente.
            if i % 3 == 1:
                m.bloc((0, 3.313, -0.899), (2.101, 0.102, 0.727), CHENE, BOIS)
                for k in (-1, 1):
                    m.fut(
                        (k * 0.925, 3.345, -0.937), (k * 0.925, 5.719, -0.937), 0.021, 0.021, BRONZE, LAITON, 6
                    )
                    pot(m, i + 4 + k, k * 0.48, 3.364, -0.898, 0.709)
            else:
                # La plante grimpante part de la tablette basse, au dos des pots.
                m.fut(
                    (0.06, hauteur, -1.333), (0.06, 2.447, -1.293), 0.045, 0.032, "325443", PLEIN, 6, cap=False
                )
                feuillage(m, (0.06, 2.331, -1.293), 2.394, 0.664, "42876f", 9)
            m.bloc((0, hauteur - 0.086, -0.091), (pas, 0.103, 0.119), OR, LAITON)
    for k in (-1, 1):
        m.bloc((k * pas * 0.251, 3.112, -0.013), (0.068, 4.984, 0.115), PATINE, FER)
    for y in (1.51, 3.338, 4.712):
        m.bloc((0, y, 0.041), (pas, 0.069, 0.094), BRONZE, LAITON)
    if m.pres:
        for j in range(3):
            x = (j - 1) * 0.92
            for k in (-1, 1):
                m.poutre((x + k * 0.464, 4.724, 0.061), (x, 5.658, 0.061), 0.065, OR, LAITON)
        for y in (1.492, 3.328):
            for k in (-1, 1):
                m.disque(k * pas * 0.251, y, 0.094, 0.069, OR, LAITON, 7, 0.053)


def serre(m):
    """Nervures de laiton sur le volume V2. Des potées, jamais une chambre derrière le verre."""
    # La plinthe haute des pots est interrompue au seuil. Les battants
    # descendent au niveau de la chaussée, sans marche de 84 cm devant eux.
    m.bloc((0, 0.033, -0.918), (35.0, 1.372, 15.164), ASSISE, BLOC)
    m.bloc((0, 0.736, -0.949), (35.143, 0.211, 15.224), CALCAIRE, GRÈS)
    for k in (-1, 1):
        m.bloc((k * 9.728, 0.035, 7.579), (15.544, 1.376, 1.842), ASSISE, BLOC)
        m.bloc((k * 9.759, 0.739, 7.608), (15.625, 0.211, 1.906), CALCAIRE, GRÈS)
    m.bloc((0, -0.153, 8.361), (3.988, 0.492, 0.492), ASSISE, GRÈS)
    m.bloc((0, 0.112, 8.399), (3.927, 0.091, 0.491), CALCAIRE, GRÈS)
    for k in (-1, 1):
        for long, cote, a, n, facade in [
            (34.68, k * 8.373, 0 if k > 0 else pi, 12, True),
            (16.88, k * 17.314, -k * pi / 2, 6, False),
        ]:
            p = long / n
            with m.repere(0 if facade else cote, 0, cote if facade else 0, a):
                for i in range(n):
                    with m.repere((i + 0.5 - n * 0.5) * p, 0, 0):
                        chassis(
                            m,
                            i + (0 if k > 0 else 12) + (0 if facade else 19),
                            p,
                            facade and k == 1 and i in (5, 6),
                            not facade and i in (0, n - 1),
                        )
                for i in range(n + 1):
                    x = (i - n * 0.5) * p
                    m.bloc((x, 3.162, 0.017), (0.142, 5.521, 0.235), BRONZE, LAITON)
                    if m.lisible:
                        m.bloc((x, 0.96, 0.035), (0.224, 0.333, 0.274), PATINE, FER)
                        m.bloc((x, 5.562, 0.028), (0.261, 0.294, 0.289), OR, LAITON)
                        if m.pres:
                            m.bloc((x, 3.32, 0.161), (0.032, 4.761, 0.063), OR, LAITON)
                m.bloc((0, 5.801, 0.029), (long + 0.37, 0.434, 0.499), OR, LAITON)
                m.bloc((0, 5.534, 0.038), (long + 0.28, 0.069, 0.448), PATINE, FER)
                if not facade and m.lisible:
                    for j in range(11):
                        a = pi * (j + 1) / 12
                        m.poutre(
                            (0, 5.814, 0.219),
                            (8.542 * cos(a), 5.829 + 7.976 * sin(a), 0.219),
                            0.131,
                            OR,
                            LAITON,
                        )
                    m.disque(0, 6.259, 0.307, 1.177, BRONZE, LAITON, 16, 0.146)
                    m.disque(0, 6.259, 0.433, 0.958, BLEU, ÉMAIL, 16, 0.112)
                    m.disque(0, 6.259, 0.512, 0.653, EAU, ÉMAIL, 14, 0.093)
                if facade and k == 1:
                    m.vantaux(0, -0.176, 3.153, 4.511, "437972", BRONZE)
                    for s in (-1, 1):
                        m.bloc((s * 2.084, 2.562, -0.036), (0.237, 5.268, 0.372), OR, LAITON)
                        m.lanterne(s * 2.092, 2.996, 0.072, 1.277)
                    m.bloc((0, 4.871, 0.075), (4.551, 0.289, 0.541), BRONZE, LAITON)
                    m.disque(0, 5.073, 0.245, 0.611, OR, LAITON, 14, 0.211)
                    m.disque(0, 5.073, 0.375, 0.457, PATINE, ÉMAIL, 14, 0.177)
                    if m.lisible:
                        for j in range(6):
                            a = j * tau / 6
                            m.disque(0.233 * cos(a), 5.073 + 0.233 * sin(a), 0.479, 0.092, OR, LAITON, 7, 0.046)
                        m.disque(0, 5.073, 0.484, 0.125, OR, LAITON, 9, 0.057)
    divisions = m.echelle(60, 36, 18)
    for i in range(divisions):
        a = pi * i / divisions
        b = pi * (i + 1) / divisions
        m.face(
            [
                (x, 5.81 + 7.928 * sin(t), 8.533 * cos(t))
                for x, t in ((-17.443, a), (17.443, a), (17.443, b), (-17.443, b))
            ],
            melange("579bad", .875+.144*sin(a)),
            ÉMAIL,
        )
        if m.lisible and i % (divisions//6) == 0:
            m.bloc((0,5.81+7.932*sin(a),8.545*cos(a)),(34.918,.083,.084),PATINE,FER)
        for k in (-1, 1):
            m.face(
                [
                    (k * 17.443, 5.81, 0),
                    (k * 17.443, 5.81 + 7.928 * sin(a), 8.533 * cos(a)),
                    (k * 17.443, 5.81 + 7.928 * sin(b), 8.533 * cos(b)),
                ],
                EAU,
                ÉMAIL,
            )
    for i in range(-6, 7, 1 if m.lisible else 2):
        m.courbe(
            [(i * 2.897, 5.821 + 7.942 * sin(pi * j / divisions), 8.565 * cos(pi * j / divisions)) for j in range(divisions+1)],
            0.148,
            OR,
            LAITON,
            n=6,
        )
    m.bloc((0, 13.788, 0), (36.12, 0.261, 0.436), BRONZE, LAITON)
