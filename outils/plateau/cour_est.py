"""Le terrain derrière la boutique d'occasion, dans les coordonnées de la V2."""
from math import atan2, cos, sin, tau, hypot

PUITS = (1117., 3635.)
# Deux passages bordés de murs clairs. De part et d'autre du porche,
# longueur libre au nord et au sud, demi-largeur d'axe à axe et hauteur.
PORTES = ((1128., 3565., 0., 8.95, 29.36, 4.18, 4.62),
          (1121.15, 3652., .238, 1.48, 13.77, 3.85, 3.96))
CAISSES = ((1109., 3591., -.085, 2.8, 2.7, 1.86),
           (1112., 3594., .121, 2.8, 2.7, 1.312),
           (1115., 3591., -.033, 2.8, 2.7, 2.14))
# Le tronc dessiné au centre de la voie courbe rejoint la limite ouest
# de sa couronne. Son rayon de dessin était de dix mètres.
ORME = (1135., 3601., 10., 4)


def retours():
    """Les murs s'abaissent vers la cour. Préserver la porte et l'orme du boulevard."""
    def depart(i, k, v):
        x, z, a, _, _, r, _ = PORTES[i]
        return x+k*r*cos(a)-v*sin(a), z+k*r*sin(a)+v*cos(a)

    def tracer(p, q, hauteur, grille=False):
        dx, dz = q[0]-p[0], q[1]-p[1]
        return *p, atan2(-dx, dz), hypot(dx, dz), hauteur, grille

    # Les décrochements laissent quatre mètres libres sur le flanc oriental
    # de la maison et plus de six autour de la ramure la plus basse.
    yield tracer(depart(0, -1, 29.36*.8), (1106.74, 3588.48), 2.814)
    yield tracer(depart(0, 1, 29.36), (1136.91, 3594.36), 2.532)
    yield tracer(depart(1, -1, 0.), (1106.86, 3648.53), 2.638)
    yield tracer((1106.86, 3648.53), (1106.86, 3638.862), 1.64, True)
    chemin = [(1136.34, 3608.16), (1136.02, 3621.65), (1131.613, 3638.19),
              (1131.433, 3646.883)]
    for p, q in zip(chemin, chemin[1:]):
        yield tracer(p, q, 1.273, True)


def obstacles():
    """Réserver les seuls volumes pleins. L'intervalle de l'arc demeure libre."""
    yield *PUITS, 7.84, 7.84, 0.
    for x, z, a, l, p, _ in CAISSES:
        yield x, z, l+.139, p+.139, a
    for x, z, a, nord, sud, r, _ in PORTES:
        c, s, h = cos(a), sin(a), (sud-nord)*.5
        for k in (-r, r):
            yield x+c*k-s*h, z+s*k+c*h, 1.371, nord+sud+1.371, a

    for x, z, a, l, _, _ in retours():
        yield x-.5*l*sin(a), z+.5*l*cos(a), 1.38, l+1.38, a


def herbes():
    """Une frange discontinue le long des murs et sous l'orme."""
    from random import Random
    tirage = Random(11283624)
    for x, z, largeur, ep, genre in (
            (1122.058, 3574., .47, 4., 4), (1122.34, 3593., .38, 1.08, 16),
            (1112.89, 3597.11, 1.53, .58, 12), (1135., 3603.55, .96, .31, 5),
            (1135.156, 3606., 1.35, 1.84, 4), (1119.146, 3639.76, 1.23, .216, 16),
            (1116.18, 3630.56, 1.43, .113, 4), (1114.228, 3652., .385, 1.595, 12)):
        for _ in range(13):
            yield (x+tirage.gauss(0., largeur), z+tirage.gauss(0., ep),
                   tirage.uniform(.4, .807), genre, tirage.uniform(0., tau))


def site(sol):
    from terrain import local

    x, z = PUITS
    u, v = local(x, z)
    y = sol.altitude(u, v)

    def decalages(liste):
        for a, b, *forme in liste:
            yield [round(a-x, 4), round(sol.altitude(*local(a, b))-y, 4), round(b-z, 4), *forme]

    return {"centre": [u, v], "y": round(y, 4), "genre": "cour",
            "rayon": 86., "banque": "arriere", "caisses": list(decalages(CAISSES)),
            "passages": list(decalages(PORTES)), "retours": list(decalages(retours()))}
