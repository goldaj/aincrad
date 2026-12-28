"""Modénature des petites pièces en pierre, en bois et en métal, à l'échelle de la marche."""

from math import cos, sin, tau

from maillage import AXES, GRÈS, FER, LAITON, melange
from bati_formes import CALCAIRE, OR, BRONZE


def chanfrein(m, centre, taille, teinte=CALCAIRE, mat=GRÈS, axe=0, coupe=0.031):
    """Le fil ou l'arête suit l'axe long. Réserver les retours biseautés à la proximité."""
    if m.pres:
        m.taille_douce(centre, taille, teinte, mat, AXES, axe, coupe)
    else:
        m.bloc(centre, taille, teinte, mat)


def relief(m, centre, contour, profondeur, teinte, mat, retrait=0.075, fond=False):
    """Plaque polygonale convexe, vue de face dans le plan XY.

    La cote Z est au milieu de l'épaisseur. Le chanfrein, taillé en saillie,
    suit la forme de la plaque. Le dos ouvert doit rentrer dans son support.
    """
    x, y, z = centre
    m.fibres(centre)
    bas = z - profondeur * 0.5
    haut = z + profondeur * 0.5
    couronne = haut - profondeur * 0.347 if m.pres else haut
    dos = [(x + u, y + v, bas) for u, v in contour]
    rive = [(x + u, y + v, couronne) for u, v in contour]
    if m.pres:
        face = [(x + u * (1 - retrait), y + v * (1 - retrait), haut) for u, v in contour]
    else:
        face = rive
    m.face(face, teinte, mat)
    if fond:
        m.face(dos[::-1], teinte, mat)
    for i in range(len(contour)):
        j = (i + 1) % len(contour)
        m.face([dos[i], dos[j], rive[j], rive[i]], melange(teinte, 0.84), mat)
        if m.pres:
            m.face([rive[i], rive[j], face[j], face[i]], melange(teinte, 1.127), mat)


def ecusson(m, centre, largeur, hauteur, profondeur, teinte, mat=FER, coin=0.13):
    """Plat à pans coupés. La hauteur du biseau reste limitée sur les pièces allongées."""
    x, y = largeur / 2, hauteur / 2
    d = min(x, y) * coin * 2
    bord = [
        (-x + d, -y),
        (x - d, -y),
        (x, -y + d),
        (x, y - d),
        (x - d, y),
        (-x + d, y),
        (-x, y - d),
        (-x, -y + d),
    ]
    relief(m, centre, bord, profondeur, teinte, mat, min(0.083, profondeur / max(x, y) * 0.56))


def cabochon(m, centre, rayon, ton=OR, mat=LAITON, n=6, saillie=0.78):
    """Tête de clou forgée, posée en surface, dont la table capte la lumière."""
    x, y, z = centre
    base = z - 0.113 * rayon
    haut = z + rayon * saillie
    angle = tau / n
    b = [(x + rayon * cos(i * angle), y + rayon * sin(i * angle), base) for i in range(n)]
    t = [(x + rayon * 0.648 * cos(i * angle), y + rayon * 0.648 * sin(i * angle), haut) for i in range(n)]
    for i in range(n):
        k = (i + 1) % n
        m.face([b[i], b[k], t[k], t[i]], ton, mat)
    m.face(t, melange(ton, 1.121), mat)


def anneau(m, centre, rayon, largeur, profondeur, ton=BRONZE, mat=LAITON, n=16, libre=False):
    """Cercle évidé. Fermer le revers des poignées et des anneaux en suspension."""
    x, y, z = centre

    def cercle(r, h):
        return [(x + cos(tau * i / n) * r, y + sin(tau * i / n) * r, z + h) for i in range(n)]

    a = cercle(rayon - largeur, -profondeur / 2)
    b = cercle(rayon, -profondeur / 2)
    c = cercle(rayon, profondeur / 2)
    d = cercle(rayon - largeur, profondeur / 2)
    for i in range(n):
        j = (i + 1) % n
        m.face([b[i], b[j], c[j], c[i]], ton, mat)
        m.face([c[i], c[j], d[j], d[i]], melange(ton, 1.12), mat)
        m.face([a[j], a[i], d[i], d[j]], melange(ton, 0.78), mat)
        if libre:
            m.face([b[j], b[i], a[i], a[j]], ton, mat)


def palmette(m, centre, hauteur, largeur, profondeur, angle, ton, mat=LAITON):
    """Quatre facettes autour d'une nervure courbe, sur le nu d'un parement."""
    x, y, z = centre
    c, s = cos(angle), sin(angle)

    def pt(u, v, h):
        return (
            x + u * largeur * c - v * hauteur * s,
            y + v * hauteur * c + u * largeur * s,
            z + h * profondeur,
        )

    bord = [pt(0, 0, -0.077), pt(0.5, 0.449, 0.087), pt(0, 1, -0.068), pt(-0.5, 0.449, 0.087)]
    pointe = pt(0, 0.419, 1.0)
    for i in range(4):
        m.face([bord[i], bord[(i + 1) % 4], pointe], ton, mat)
