"""Grès du premier palier du 002. Repère d’Urbus, en mètres.

Le seuil reste à mi-hauteur de la table. Le détail des bancs, les fractures
et la distribution des plantes sont des choix de sculpture du projet.
Dans le jeu, les contacts de la masse sont les faces du lot Roches.
"""

from math import atan2, cos, floor, hypot, pi, sin, tau
from random import Random

from maillage import V, X, Y, Z, ROC, MOUSSE, melange


# De gauche à droite en remontant le regard depuis le pied des volées.
# X, Z du front de taille, hauteur de la table. Aux deux extrémités, la
# section rentre dans le terrain de la V1. Deux échancrures dégagent le
# haut des contreforts du vallon et encadrent la sortie de la tour.
COUPE = (
    (790, -439, 31),
    (806, -425, 51),
    (823, -421, 57),
    (839, -414, 61),
    (853, -419, 62),
    (865, -414, 63.8),
    (876, -411, 63.7),
    (883, -408.2, 61.6),
    (890, -409.3, 63.8),
    (900, -407.5, 64),
    (908, -409.5, 64),
    (915, -408.7, 64),
    (922, -409.4, 64),
    (928, -408.6, 64),
    (938, -410.8, 63.4),
    (944, -410.3, 63.9),
    (953, -407.9, 64),
    (960, -409.5, 63.5),
    (972, -414.5, 61.1),
    (983, -416, 62.9),
    (995, -414.8, 62.3),
    (1007, -423, 59.8),
    (1025, -418, 58.2),
    (1043, -425, 52),
    (1065, -440, 44),
)

# Un même lit se poursuit de part et d’autre des failles. Sa hauteur et
# son débord varient le long du front. Les fins lits clairs soulignent le
# grès plus dur et les replis bruns creusent l’ombre sous les ressauts.
# (niveau sur la coupe médiane, avancée du banc, ton du pan en dessous).
BANCS = (
    (-6.0, 3.8, "715448"),
    (1.7, 2.8, "8c634b"),
    (4.4, 1.7, "9e7155"),
    (6.6, 1.2, "ae805d"),
    (7.2, 0.6, "bb906b"),
    (8.5, -0.5, "946246"),
    (8.9, -0.7, "764632"),
    (9.5, 0.6, "926449"),
    (11.4, 1.4, "ae7859"),
    (11.9, 1.2, "c8976a"),
    (12.45, -0.6, "b78d64"),
    (16.5, -0.85, "af7752"),
    (19.8, -0.1, "b27c5a"),
    (20.2, 0.1, "c08b62"),
    (20.6, -0.9, "c18d65"),
    (21.35, -1.3, "895942"),
    (21.85, -0.2, "865a44"),
    (23.3, 1.1, "ae7e5c"),
    (24.3, 1.25, "bd8c68"),
    (24.85, -0.55, "c19464"),
    (27.8, -1.1, "b58361"),
    (31.8, -0.8, "ae7958"),
    (33.4, -0.4, "ac7153"),
    (35.4, -1.35, "ab7451"),
    (35.7, -1.55, "704833"),
    (36.0, -0.45, "8b5b40"),
    (36.8, -0.15, "bc8459"),
    (37.6, -1.1, "ca965f"),
    (40.25, -0.7, "b88156"),
    (41.3, 0.3, "9b664a"),
    (44.1, 1.6, "b8835c"),
    (44.9, 1.25, "d29c71"),
    (45.55, -0.85, "c69870"),
    (49.5, -0.9, "ba8964"),
    (52.0, 0.0, "b68568"),
    (52.7, -1.0, "bb835c"),
    (54.1, -1.3, "88583f"),
    (54.4, -1.5, "6e4436"),
    (55.0, 0.0, "875a46"),
    (58.2, 0.6, "b07a56"),
    (60.4, 1.28, "bd8961"),
    (61.2, 1.1, "c59268"),
    (61.9, 0.0, "d2a479"),
    (62.9, -0.25, "bc8655"),
    (63.7, -0.2, "957044"),
    (64.0, -0.58, "7f8e3f"),
)


def _axe(r):
    """Les fractures franches sont bordées de deux joues dissymétriques."""
    for numero, (gauche, droite) in enumerate(zip(COUPE, COUPE[1:])):
        x, z, haut = gauche
        largeur = droite[0] - x
        niveaux = [(0.0, 0.0)]
        if numero % 3 != 1 and largeur > 6.5:
            f = r.uniform(0.26, 0.73)
            niveaux += [
                (f - 0.13, 0.42),
                (f - 0.044, -r.uniform(0.47, 1.37)),
                (f, -r.uniform(1.48, 2.51)),
                (f + 0.067, -0.14),
                (f + 0.18, 0.26),
            ]
        else:
            niveaux += [(0.27, 0.23), (0.63, -0.36)]
        for t, avance in niveaux:
            yield x + largeur * t, z + (droite[1] - z) * t + avance, haut + (droite[2] - haut) * t
    yield COUPE[-1]


def _profil(g, x, front, hauteur):
    """Section du pied au sommet. Les couches sont plissées ensemble."""
    c = x - 915.07
    coupe = []
    for h, ressaut, _ in BANCS:
        f = max(0.0, h / 64)
        pli = sin(pi * f) * min(1.0, (x - COUPE[0][0]) / 14, (COUPE[-1][0] - x) / 14)
        # Diaclases inclinées et encoches. Le centre du bloc reste dans
        # l’épaisseur du porche, entre son parement et le fond de sa niche.
        u = x + pli * (1.12 * sin(c * 0.108 + h * 0.146) + 0.49 * sin(c * 0.29 - h * 0.24))
        y = (
            h
            if h < 0
            else hauteur * f
            + pli
            * (
                1.74 * sin(c * 0.086 - 0.072 * h)
                + 0.74 * sin(c * 0.27 + 0.109 * h)
                + 0.16 * sin(c * 0.59 - h * 0.33)
            )
        )
        variation = 0.86 * sin(c * 0.21 + h * 0.168) + 0.65 * sin(c * 0.38 - h * 0.11)
        saillie = 1.04 + 0.48 * sin(c * 0.16 + h * 0.19) + 0.23 * cos(c * 0.43)
        z = front + variation + ressaut * saillie - f * 0.91
        if 906 < u < 924 and 26 < y < 46:
            z = -407.75 + 0.38 * sin(c * 0.57 + 0.28 * h) + 0.18 * cos(0.76 * h)
        if 901 < u < 947 and y < 41:
            z = min(z, -407.04 + 0.133 * sin(c * 0.71 - h * 0.49))
        coupe.append(V((u, y, z)))
    # Le revers rejoint la prairie haute, puis rentre sous sa surface.
    bord = coupe[-1]
    levre = V((x, hauteur - 0.039 * (1 + sin(c * 0.314)), bord.z - 1.09))
    milieu = V((x, hauteur - 0.09, (bord.z - 446) * 0.5))
    revers = g.sol(x, -446, -0.69)
    coupe.append(levre)
    for i in range(1, 12):
        t = i / 12
        q = levre.lerp(milieu, t * 2) if i < 6 else milieu.lerp(revers, t * 2 - 1)
        # Replis bas sous le vent. Le sol conserve son aplomb aux deux
        # haltes de contrôle, et sa cote aux raccords avant et arrière.
        marge = min(1.0, max(0.0, (_degagement(x, q.z) - 5) / 5))
        vague = 0.36 + 0.14 * sin(c * 0.182 + q.z * 0.247) + 0.11 * cos(c * 0.431 - q.z * 0.218)
        vague += 0.084 * sin(c * 0.125 + q.z * 0.62)
        coupe.append(q - Y * (marge * sin(pi * t) * vague * min(1, (levre.z + 446) / 23)))
    coupe.extend([revers, V((x, -6.0, -446))])
    return coupe


def _lame(o, r, p, taille, teinte):
    """Éclat en biseau. Le talon s’enfonce dans la masse de roche."""
    largeur, hauteur, profondeur = taille
    contour = [
        (-0.94, -0.5),
        (-0.33, -0.982),
        (0.44, -0.794),
        (0.976, -0.119),
        (0.83, 0.618),
        (0.352, 0.935),
        (-0.672, 0.789),
        (-1.0, 0.38),
    ]
    pente = r.uniform(-0.19, 0.21)
    angle = r.uniform(-0.23, 0.23)
    coins = []
    for u, v in contour:
        dx = (u + r.uniform(-0.072, 0.072)) * largeur
        dy = (v + r.uniform(-0.104, 0.087)) * hauteur + pente * dx
        coins.append((X * dx + Y * dy, angle * dx + r.uniform(-0.18, 0.18) * profondeur))
    depart = [p + coin * 0.84 - Z * (2.1 + 0.6 * profondeur) for coin, _ in coins]
    o.face(depart[::-1], teinte, ROC)
    for k, z, facteur in ((1.0, 0.57, 0.78), (0.86, 0.936, 1.16)):
        bord = [p + coin * k + Z * (z * profondeur + biais) for coin, biais in coins]
        for j in range(len(coins)):
            a, b = depart[j - 1], depart[j]
            col = melange(teinte, facteur * (0.962 + 0.141 * sin(j * 3.14 + angle * 9)))
            o.face([a, b, bord[j], bord[j - 1]], col, ROC)
        depart = bord
    centre = p + Z * profondeur
    for j in range(len(coins)):
        o.face([centre, bord[j - 1], bord[j]], melange(teinte, 0.99 + 0.084 * sin(j * 1.91)), ROC)


def _fractures(g, o, r, lignes):
    """Lames en saillie, groupées sur les failles plus tendres du front."""
    for a, b in zip(lignes, lignes[1:]):
        if not 847 < a[0].x < 1000:
            continue
        if b[0].x - a[0].x < 1.04:
            continue
        for j in (3, 5, 11, 12, 17, 20, 22, 28, 30, 33, 35, 39, 43):
            if r.random() > (0.57 if j in (3, 11, 17, 28, 33, 39) else 0.232):
                continue
            p = a[j].lerp(b[j], r.uniform(0.13, 0.86))
            if p.y < g.sol(p.x, p.z).y + 0.297 or (902 < p.x < 946 and 24 < p.y < 46):
                continue
            denivele = r.uniform(0.41, 2.26)
            largeur = min(r.uniform(0.773, 4.31), 0.71 * (b[j].x - a[j].x) + 0.642)
            denivele = min(denivele, max(0.225, (63.93 - p.y - largeur * 0.23) * 0.89))
            profondeur = r.uniform(0.136, 0.357) * largeur + 0.305
            if 898 < p.x < 950 and p.y < 41:
                # Ne rien laisser déborder derrière le garde-corps.
                if p.z + profondeur * 1.37 + largeur * 0.29 > -406.79:
                    continue
            _lame(
                o, r, p, (largeur, denivele, profondeur), r.choice(["956441", "aa7558", "b8845b", "c08f6b"])
            )


def sculpter(g, o):
    """Former un seul front fermé sur le dessous et le revers de la table."""
    # Préserver la suite des tirages des marches, maisons et plantations
    # pour la graine 45803. La paroi 0.6.2 consommait 2 327 mots MT19937.
    g.r.getrandbits(2327 * 32)
    r = Random(290483)
    lignes = [_profil(g, *p) for p in _axe(r)]
    # Reporter sur le plan le bord de la prairie haute et le pied des bancs.
    g.plan["front"] = [
        [round(q[0].x, 2), round(q[len(BANCS)-1].z, 2), round(max(p.z for p in q[:len(BANCS)]), 2)]
        for q in lignes
    ]
    o.face(lignes[0], "926745", ROC)
    o.face(lignes[-1][::-1], "956c43", ROC)
    levres = []
    g.plateau_falaise = []
    n = len(BANCS)
    for a, b in zip(lignes, lignes[1:]):
        for j in range(1, n):
            h, _, ton = BANCS[j]
            x = 0.5 * (a[j].x + b[j].x)
            k = 1.0 + 0.057 * sin(x * 0.233 + h * 0.192) + 0.049 * sin(x * 0.611 - h * 0.12)
            k *= r.uniform(0.962, 1.038)
            # Une cassure serrée dans la roche donne une teinte plus foncée.
            dx = abs(a[j].x - b[j].x)
            dz = abs(a[j].z - b[j].z)
            k *= 1.0 - 0.285 * max(0.0, (dz - dx) / (dx + dz))
            # Conserver des îlots verts, avec des interruptions minérales.
            ouverture = (a[j - 1].z - a[j].z + b[j - 1].z - b[j].z) * 0.5
            humidite = sin(x * 0.148 + h * 0.277) + sin(x * 0.336 - h * 0.717)
            gazon = h == 64 or (ouverture > 0.652 and humidite > 0.067 and h > 4)
            if gazon:
                ton = r.choice(["7c8b3c", "87943e", "77853e", "738947", "7c9149"])
            o.face([a[j - 1], b[j - 1], b[j], a[j]], melange(ton, k), MOUSSE if gazon else ROC)
            if gazon and dx > 0.994 and dz < dx * 0.76:
                levres.append((a[j - 1], b[j - 1], a[j], b[j]))
        for j in range(n, len(a) - 1):
            # La diagonale utilisée pour les poses doit survivre à l’export.
            p, q, u, v = a[j - 1], b[j - 1], b[j], a[j]
            for triangle in ((p, q, u), (p, u, v)):
                o.face(triangle, mat=MOUSSE, tons=[_herbage(t) for t in triangle])
                g.plateau_falaise.append(triangle)
        o.face([a[-2], b[-2], b[-1], a[-1]], "976946", ROC)
        o.face([a[-1], b[-1], b[0], a[0]], "815138", ROC)
    _fractures(g, o, Random(866194), lignes)
    g.replats_falaise = levres


def _coussinet(o, r, p, angle, largeur, pente):
    """Le lichen suit l'oblique du rocher, même vu du pied des piles."""
    n = X * cos(angle) + Z * sin(angle)
    u = X * sin(angle) - Z * cos(angle) + Y * pente
    ton = r.choice(["717c35", "637932", "758437"])
    profondeur = r.uniform(0.209, 0.39)
    avant = []
    for t in (-1.0, -0.74, 0.15, 0.78, 1.0):
        a = p + u * largeur * t
        d = profondeur * (1 - 0.54 * abs(t) ** 3)
        face = [
            a - n * 0.53 - Y * 0.14,
            a + n * d - Y * d * 0.55,
            a + n * d * 0.83 + Y * d * 0.68,
            a - n * 0.59 + Y * 0.09,
        ]
        if avant:
            for j in range(4):
                o.face([avant[j - 1], face[j - 1], face[j], avant[j]], melange(ton, 0.85 + j * 0.09), MOUSSE)
        else:
            o.face(face, ton, MOUSSE)
        avant = face
    o.face(avant[::-1], ton, MOUSSE)


def placer_lianes(g):
    """Enraciner chaque rideau sur une lèvre mesurée de la pierre."""
    r = Random(7743)
    o = g.lot("Strates", "Couronne")
    for a, b, d, e in g.replats_falaise:
        p = a.lerp(b, 0.5)
        if p.y < g.sol(p.x, p.z).y + 1.52:
            continue
        if 903 < p.x < 947 and 19 < p.y < 48:
            continue
        if 906 < p.x < 924 and p.y < 57:
            continue
        if r.random() < 0.403 + 0.195 * sin(p.x * 0.237 - p.y * 0.26):
            continue
        longueur = (b - a).length
        direction = pi / 2 + atan2(b.z - a.z, b.x - a.x)
        largeur = r.uniform(1.05, 1.67)
        nombre = max(1, int(longueur / largeur + 0.42))
        pente = r.uniform(-0.233, 0.217)
        chute = r.uniform(0.62, 1.64)
        for j in range(nombre):
            t = (j + r.uniform(0.38, 0.62)) / nombre
            coin = a.lerp(b, t)
            dos = d.lerp(e, t)
            if r.random() < 0.567:
                q = coin.lerp(dos, r.uniform(0.07, 0.29)) - Y * 0.018
                g.poser("HerbesRive" + str(r.randrange(3)), q, r.uniform(0, 2 * pi), r.uniform(0.59, 1.34))
            if r.random() > 0.756 or coin.y < g.sol(coin.x, coin.z).y + 2.1:
                continue
            if 901 < coin.x < 946 and 24 < coin.y < 47:
                continue
            echelle = min(1.81, chute + pente * (2 * t - 1) + r.uniform(-0.206, 0.241))
            # Les sept tiges démarrent sur un même coussinet de mousse.
            w = min(1.24, longueur / nombre * 0.779)
            echelle = max(0.44, min(echelle, (coin.y - g.sol(coin.x, coin.z).y - 0.27) / 4.77))
            _coussinet(o, r, coin, direction, w, (b.y - a.y) / longueur)
            g.poser("Retombee" + str(r.randrange(3)), coin - Z * 0.018, direction, (0.985, echelle, w))
    del g.replats_falaise
    _prairie(g)


def _degagement(x, z):
    return min(hypot(x - 915, z + 417), hypot(x - 925, z + 412))


def _herbage(p):
    """Ondes d’herbes sèches et de végétation plus fraîche, sans joint de face."""
    x, z = p.x, p.z
    t = 0.48 + 0.23 * sin(0.17 * x + 0.16 * z) + 0.17 * cos(0.064 * x - 0.307 * z)
    t += 0.09 * cos(0.47 * x + 0.62 * z)
    a, b = melange("578342", 0.92), melange("a6ae4b", 1.05)
    return tuple(u + (v - u) * t for u, v in zip(a, b))


def _sonde(g):
    """Le terrain et la table se recouvrent vers le nord. Garder le plus haut."""
    from mathutils.bvhtree import BVHTree

    triangles = g.plateau_falaise
    sommets = [q for face in triangles for q in face]
    faces = [(i, i + 1, i + 2) for i in range(0, len(sommets), 3)]
    recherche = BVHTree.FromPolygons(sommets, faces, all_triangles=True)
    del g.plateau_falaise

    def hauteur(x, z):
        h = g.carte.mesure(x, z)
        q, _, _, _ = recherche.ray_cast(V((x, 74, z)), -Y, 35.0)
        return max(q.y, h) if q is not None else h

    return hauteur


def _banc(o, r, p, a, taille, hauteur):
    """Un affleurement court, échancré et enfoncé dans le sol à chaque extrémité."""
    u, v = X * cos(a) + Z * sin(a), Z * cos(a) - X * sin(a)
    direction = r.uniform(-0.15, 0.18)
    coins = []
    for j in range(9):
        angle = tau * (j + r.uniform(-0.166, 0.15)) / 9
        d = (u * cos(angle) + v * (0.418 * sin(angle))) * taille * r.uniform(0.86, 1.18)
        coins.append((d, r.uniform(-0.04, 0.04) + direction * cos(angle)))
    prof = min(hauteur(p.x + d.x, p.z + d.z) for d, _ in coins)
    precedent = [p + d + Y * (min(p.y, prof) - p.y - 0.49) for d, _ in coins]
    o.face(precedent, "71564b", ROC)
    for e, h, ton in [(0.92, 0.108, "a97354"), (0.96, 0.166, "c49668"), (0.71, 0.245, "a97b58")]:
        bord = [p + d * e + Y * ((h + pente) * taille) for d, pente in coins]
        for j in range(len(coins)):
            o.face(
                [precedent[j], precedent[j - 1], bord[j - 1], bord[j]],
                melange(ton, r.uniform(0.88, 1.14)),
                ROC,
            )
        precedent = bord
    centre = p + Y * (0.268 * taille)
    for j in range(len(coins)):
        o.face([centre, bord[j], bord[j - 1]], melange("c89e72", r.uniform(0.891, 1.092)), ROC)


def _prairie(g):
    """Des groupes épars sur les hauts. Les trouées gardent la vue vers le sud."""
    hauteur = _sonde(g)
    o = g.lot("Roches", "Falaise")
    obstacles = []
    r = Random(6062402)

    def pied(x, z, rayon, tolerance):
        # Vérifier les quatre côtés du pied pour écarter les tiges en surplomb.
        if z < -460 or z > -410 or _degagement(x, z) < 3.21 + rayon:
            return None
        h = hauteur(x, z)
        if h < 56.0:
            return None
        for dx, dz in ((rayon, 0), (0, rayon), (-rayon, 0), (0, -rayon)):
            if abs(hauteur(x + dx, z + dz) - h) > tolerance:
                return None
        return V((x, h, z))

    def libre(x, z, d):
        return all(hypot(a - x, b - z) > d + rayon for a, b, rayon in obstacles)

    # Couloirs de roche parallèles à la cassure, avant les bouquets.
    for x, z, taille, a in (
        (852, -429, 2.74, 0.55),
        (878, -419, 2.27, -0.21),
        (883, -441, 2.03, -0.27),
        (904, -430, 2.28, 0.42),
        (928, -423, 1.94, -0.71),
        (937, -450, 1.28, 0.6),
        (950, -424, 3.15, -0.36),
        (964, -445, 1.98, 0.16),
        (977, -433, 2.72, -0.17),
        (993, -453, 2.06, 0.28),
    ):
        for k in range(3):
            d = (0, -1.32, 1.49)[k] * taille
            e = taille if not k else taille * r.uniform(0.39, 0.68)
            q = pied(x + d * cos(a), z + d * sin(a) + r.uniform(-0.49, 0.61), e, 0.24 * e)
            if q is None:
                continue
            _banc(o, r, q, a + r.uniform(-0.183, 0.206), e, hauteur)
            obstacles.append((q.x, q.z, e * 1.14))

    # Un vieux chêne se détache du bord est. Les petits groupes d’arbres
    # à l’arrière laissent une grande échappée sur la plaine.
    arbres = []
    for x, z, groupe, e in (
        (845, -444, (4, 2, 0), 0.93),
        (866, -422, (0, 3), 1.15),
        (882, -450, (2, 2, 4), 1.04),
        (893, -415, (3,), 1.03),
        (906, -439, (0, 1, 0), 1.12),
        (923, -452, (4, 2), 0.96),
        (939, -416, (0,), 1.46),
        (957, -434, (2, 0, 1), 0.98),
        (966, -419, (3, 0), 1.09),
        (984, -443, (4, 2, 2), 1.06),
        (1002, -452, (2, 4), 0.85),
    ):
        for i, espece in enumerate(groupe):
            t = e if not i else e * r.uniform(0.68, 0.93)
            for _ in range(11):
                a, d = r.uniform(0, tau), r.uniform(4.21, 7.68) if i else 0
                u, v = x + d * cos(a), z + d * sin(a)
                if not libre(u, v, 1.89) or any(hypot(u - p.x, v - p.z) < 4.12 for p in arbres):
                    continue
                q = pied(u, v, 1.12 * t, 0.194 * t)
                if q is None:
                    continue
                arbres.append(q)
                obstacles.append((q.x, q.z, 0.49 * t))
                g.poser("Bosquet" + str(espece), q - Y * 0.069, r.uniform(0, tau), t)
                g.appuis.fut(q - Y * 0.46, q + Y * 2.11, 0.34 * t, 0.226 * t, "ffffff", n=6)
                break

    # Les tons de l’épi et des fleurs restent proches dans la même poche.
    # Espacer les racines entre poches par voisinage sur une grille locale.
    cellules = {}

    def reserver(x, z):
        i, j = floor(x), floor(z)
        for u in range(i - 1, i + 2):
            for v in range(j - 1, j + 2):
                if any(hypot(x - a, z - b) < 0.61 for a, b in cellules.get((u, v), ())):
                    return False
        cellules.setdefault((i, j), []).append((x, z))
        return True

    r = Random(283293)
    foyers = [(p.x, p.z) for p in arbres]
    foyers += [(x, z) for x, z, rayon in obstacles if rayon > 1.8]
    foyers += [(r.uniform(839, 1000), r.uniform(-458, -414)) for _ in range(111)]
    foyers += [(914.4 + 0.91 * j, -432.9 + 1.24 * sin(0.339 * j) - 0.224 * j) for j in range(24)]
    for i, (x, z) in enumerate(foyers):
        a = r.uniform(0, tau)
        couleur = r.randrange(4)
        teinte = 0 if i % 4 else 3
        sous_arbre = i < len(arbres)
        epis = (i % 5 in (0, 3) or i >= len(foyers) - 24) and not sous_arbre
        for k in range(r.randrange(10, 21)):
            theta = k * 2.39996 + a
            d = r.uniform(0.46, 1.32) * (k + 1) ** 0.52
            u = x + d * (cos(theta) * cos(a) - 0.627 * sin(theta) * sin(a))
            v = z + d * (cos(theta) * sin(a) + 0.627 * sin(theta) * cos(a))
            if not libre(u, v, 0.28):
                continue
            e = r.uniform(0.722, 1.352)
            if epis and k % 3:
                modele = "Chaume" + str(teinte)
                e *= 0.647
            elif sous_arbre:
                modele = "HerbesRive" + str(couleur % 3)
            else:
                modele = "Herbes" + str(couleur if k % 4 == 0 else 6)
            q = pied(u, v, 0.917 * e, 0.083 * e)
            if q is not None and reserver(u, v):
                g.poser(modele, q - Y * (0.024 * e), r.uniform(0, tau), e)

    # Sur les pans peu inclinés, les éclats de chaque affleurement sont
    # posés à leur hauteur propre, sans jamais gêner le pas.
    for x, z, rayon in obstacles:
        if rayon < 0.68:
            continue
        for k in range(6):
            a = r.uniform(0, tau)
            d = rayon + r.uniform(0.16, 1.89)
            u, v = x + d * cos(a), z + d * sin(a)
            if not libre(u, v, 0.12):
                continue
            e = r.uniform(0.63, 1.31)
            q = pied(u, v, 0.7 * e, 0.025 * e)
            if q is not None and reserver(u, v):
                g.poser("GresEclats" + str(k % 3), q - Y * 0.014, r.uniform(0, tau), e)
