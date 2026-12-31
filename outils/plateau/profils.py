"""Profils d'atelier en mètres. Même dessin de base à chaque portée.

La révolution sert aux bronzes, coupoles, cadres et céramiques. L'arc est
tracé *en creux*. Les tableaux, lits et douelles ont une épaisseur réelle.
"""

from math import cos, sin, tau, pi, hypot, acos

from maillage import V, TAILLE, melange, GRÈS, LAITON


def lame_pliee(m, pied, pointe, bord, dos, ton, mat, sens):
    """Une moitié d’un motif à nervure. Toujours couper du bord vers la crête.

    L’autre diagonale passerait du pied à la pointe. Elle peut superposer
    les deux pans sur la nervure à la triangulation d’une feuille ou d’une aiguille.
    """
    for pan in ([pied, bord, dos], [dos, bord, pointe]):
        m.face(pan if sens > 0 else pan[::-1], ton, mat)


def tour(m, centre, profil, ton, mat, n, *, frontal=False, boucher=False, nuance=0.0, doux=0.68):
    """Section (hauteur, rayon) du bas au haut, ou du fond vers la rue (+Z).

    Les lèvres peuvent revenir à l'intérieur du vase. Dans ce cas fermer
    le culot séparément. Éviter les sommets sur l'axe. Les changements de
    pente francs donnent une cassure, les autres une normale commune.
    """
    if n < 3 or len(profil) < 2 or min(r for _, r in profil) <= 0:
        raise ValueError("Section dégénérée")
    o = V(centre)
    axe = V((0, 0, 1) if frontal else (0, 1, 0))
    cercles = [
        V((-sin(a), cos(a), 0) if frontal else (sin(a), 0, cos(a))) for a in (i * tau / n for i in range(n))
    ]
    l, h = TAILLE.get(mat, (2.7, 2.7))
    plis = []
    for (y, r), (b, q) in zip(profil, profil[1:]):
        d = hypot(b - y, q - r)
        if d < 1.0e-6:
            raise ValueError("Nœud doublé dans le profil")
        plis.append(V(((b - y) / d, (r - q) / d)))

    def normale(i, j):
        a, b = plis[i], plis[j]
        return (a + b).normalized() if a.dot(b) > doux else a

    def cercle(k):
        y, r = profil[k]
        return [o + axe * y + p * r for p in cercles]

    debut = cercle(0)
    if boucher:
        m.face(debut[::-1], ton, mat)
    v = 0.0
    for i, ((y, r), (b, q)) in enumerate(zip(profil, profil[1:])):
        fin = cercle(i + 1)
        p0 = normale(i, max(i - 1, 0))
        p1 = normale(i, min(i + 1, len(plis) - 1))
        n0 = [p0.x * u + p0.y * axe for u in cercles]
        n1 = [p1.x * u + p1.y * axe for u in cercles]
        pas = pi * (r + q) / (n * l)
        t = v - hypot(b - y, q - r) / h
        for a in range(n):
            j = (a + 1) % n
            col = melange(ton, 1.0 + nuance * cos(71 * a)) if nuance else ton
            m.face(
                [debut[a], debut[j], fin[j], fin[a]],
                col,
                mat,
                [(a * pas, v), ((a + 1) * pas, v), ((a + 1) * pas, t), (a * pas, t)],
                normales=[n0[a], n0[j], n1[j], n1[a]],
            )
        debut = fin
        v = t
    if boucher:
        m.face(debut, ton, mat)


def cercle(m, centre, rayon, ep, ton, mat=LAITON, n=32, *, frontal=True, pans=6):
    """Tore. Ne double pas les couvercles à la couture."""
    profil = [(ep * sin(tau * i / pans), rayon + ep * cos(tau * i / pans)) for i in range(pans + 1)]
    tour(m, centre, profil, ton, mat, n, frontal=frontal, doux=-1.0)


def ogive(demi, montee, n):
    """Demi-profil du piédroit à la clef, par deux arcs tangents aux montants."""
    recul = (montee**2 - demi**2) / (2 * demi)
    r = demi + recul
    a = acos(recul / r)
    return [(r * cos(i * a / n) - recul, r * sin(i * a / n)) for i in range(n)] + [(0.0, montee)]


def cintre(m, profil, largeur, haut, avant, arriere, ton, mat=GRÈS, *, voute=None):
    """Mur ajouré symétrique, du premier point du profil à la corniche.

    Le demi-profil est donné en (demi-ouverture, altitude) dans le plan XY.
    Le raccord au voisin est à largeur/2. Les murs peuvent être mitoyens.
    """
    w = largeur / 2
    if (
        min(avant - arriere, w - max(x for x, _ in profil), haut - profil[-1][1]) <= 0
        or abs(profil[-1][0]) > 1.0e-6
    ):
        raise ValueError("Vérifier l'épaisseur des écoinçons et la clef")
    if any(d <= b for (_, b), (_, d) in zip(profil, profil[1:])):
        raise ValueError("Le profil doit monter sans rebrousser chemin")
    l, h = TAILLE.get(mat, (2.7, 2.7))
    for s in (-1, 1):
        for (u, y), (v, t) in zip(profil, profil[1:]):
            for z, k in ((avant, 1), (arriere, -1)):
                pts = [(s * u, y, z), (s * w, y, z), (s * w, t, z), (s * v, t, z)]
                if s * k < 0:
                    pts.reverse()
                m.face(pts, ton, mat, [(x / l, -b / h) for x, b, _ in pts])
            pts = [(s * u, y, arriere), (s * u, y, avant), (s * v, t, avant), (s * v, t, arriere)]
            m.face(pts if s == 1 else pts[::-1], voute or melange(ton, 0.79), mat)
    y = profil[-1][1]
    m.bloc((0, (y + haut) / 2, (avant + arriere) / 2), (largeur, haut - y, avant - arriere), ton, mat)
    r, y = profil[0]
    for s in (-1, 1):
        pts = [(s * r, y, arriere), (s * w, y, arriere), (s * w, y, avant), (s * r, y, avant)]
        m.face(pts if s == 1 else pts[::-1], ton, mat)


def voussure(m, profil, z, ep, ton, mat=GRÈS, *, n=6):
    """Baguette tout autour de l'ouverture, reprise sur les deux montants."""
    m.courbe(
        [(-x, y, z) for x, y in profil[:-1]] + [(x, y, z) for x, y in reversed(profil)],
        ep,
        ton,
        mat,
        n=n,
        lisser=True,
    )


def rinceau(m, points, ep, ton, mat=LAITON, *, n=5, pas=5):
    """Filet en bas-relief décrit par une suite de cubiques de Bézier.

    Le diamètre varie le long du dessin. Les raccords ont un seul anneau,
    même lorsqu'une branche se retourne sur elle-même.
    """
    if len(points) < 4 or (len(points) - 1) % 3:
        raise ValueError("Courbe cubique incomplète")
    ligne = [V(points[0])]
    for k in range(0, len(points) - 1, 3):
        a, b, c, d = map(V, points[k : k + 4])
        for i in range(1, pas + 1):
            t = i / pas
            u = 1 - t
            ligne.append(a * u**3 + b * 3 * t * u * u + c * 3 * t * t * u + d * t**3)
    rayons = [ep * (0.24 + 0.76 * sin(pi * i / (len(ligne) - 1)) ** 0.61) for i in range(len(ligne))]
    m.courbe(ligne, rayons, ton, mat, n=n, lisser=True)


def proportionner(m, debut, echelles, pivot=(0.0, 0.0, 0.0)):
    """Reprendre un sous-ensemble après pose, avec sa normale inverse transposée.

    Les coordonnées du pivot et les facteurs suivent les axes du jeu.
    m.sommets est déjà dans le repère Blender. Les faces sont indépendantes.
    """
    sx, sy, sz = echelles
    ox, oy, oz = pivot
    if min(echelles) <= 0 or not 0 <= debut < len(m.sommets):
        raise ValueError("Échelle ou point de départ du groupe incorrect")
    m.sommets[debut:] = [
        (ox + (x - ox) * sx, -oz + (y + oz) * sz, oy + (z - oy) * sy) for x, y, z in m.sommets[debut:]
    ]
    for i, directions in m.normales.items():
        if i >= debut:
            m.normales[i] = [tuple(V((x / sx, y / sz, z / sy)).normalized()) for x, y, z in directions]


def relever_linteau(m, pied, hauteur, couronne, levee):
    """Répartir la levée d'un linteau entre deux assises fixes.

    Le raccord a une tangente commune aux trois niveaux. La dérivée du
    polynôme 3t² − 2t³ est comprise entre 0 et 1,5. Le contrôle initial
    interdit donc le retournement des normales, même dans une corniche.
    """
    if not pied < hauteur < couronne or 1.5 * abs(levee) >= min(hauteur - pied, couronne - hauteur):
        raise ValueError("Levée incompatible avec les assises")

    def courbe(z):
        span = hauteur - (pied if z <= hauteur else couronne)
        t = 1.0 + (z - hauteur) / span
        if t <= 0.0:
            return z, 1.0
        return z + levee * t * t * (3 - 2 * t), 1.0 + levee * 6 * t * (1 - t) / span

    for i, directions in m.normales.items():
        for j, (x, y, z) in enumerate(directions):
            _, pente = courbe(m.sommets[i + j][2])
            directions[j] = tuple(V((x, y, z / pente)).normalized())
    m.sommets[:] = [(x, y, courbe(z)[0]) for x, y, z in m.sommets]
