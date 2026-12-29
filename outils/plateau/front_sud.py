"""Galerie sud du jardin et retour vers le promontoire. Repère de plan en mètres."""

from math import atan2, cos, sin, hypot

AXE = 4929.4
DEMI = 54.31
PORTEE = 16.83
RAYON = 4978.07
PREMIER = 0.0296
PAS = 0.01868
NOMBRE = 6
# L'épi de la vigie passe sous le retour de la voûte, au rayon de
# 4 930 m. Les courtines extérieures ne rejoignent le niveau haut
# qu'au premier éperon. Même la dernière échauguette reste sous 90 m.
HAUSSE = 1.083


# Les arcs de rive libèrent le pied des ailes et les trois accès depuis la ville.
# Le chemin sur la crête, les bancs et la rampe basse restent devant l'ouvrage.
def rive(Pose):
    p = Pose("Vigie", 0, AXE, rayon=70.2, haut=90.0)
    for s in (-1, 1):
        p.appui(s * DEMI, 0, 23.91, 0, 68.12, bas=-2.9)
        p.appui(s * (PORTEE + DEMI) / 2, 0, DEMI - PORTEE, 18.483, 41.28, bas=-2.9)
        p.appui(s * 23.373, 0, 3.718, 21.08, 23.2, bas=-2.9)
        p.appui(s * 34.54, 0, 4.812, 21.84, 25.9, bas=-2.9)
        p.appui(s * 17.826, 0, 3.151, 20.452, 19.41, bas=-2.9)
    yield p

    def segment(nom, g, d):
        x, z = g
        v, b = d
        l = hypot(v - x, b - z)
        sy = 1. if nom == "Retrait" else HAUSSE
        angle = atan2(b - z, v - x)
        p = Pose(
            nom, (x + v) / 2, (b + z) / 2, angle, echelle=(l / 93.0, sy, 1.0), rayon=l * 0.5 + 9.7, haut=71.4 * sy
        )
        if nom in ("Retrait", "FaussePorte"):
            for s in (-1, 1):
                p.appui(s * 26.057, 0.0, 40.905, 8.29, 67.1, bas=-2.3)
                p.appui(s * 6.082, 0.0, 1.028, 9.914, 7.92, bas=-2.3)
        else:
            p.appui(0, 0, 93.04, 8.28, 67.1, bas=-2.3)
        return p

    def etape(s, i):
        a = PREMIER + i * PAS
        return s * RAYON * sin(a), RAYON * cos(a)

    for s in (-1, 1):
        a = (s * 60.0, AXE)
        b = etape(s, 0)
        yield segment("Retrait", *((a, b) if s > 0 else (b, a)))
        for j in range(NOMBRE):
            a, b = etape(s, j), etape(s, j + 1)
            nom = "FaussePorte" if j in (1, 4) else "Talus" + str((j + int(s > 0)) % 2)
            yield segment(nom, *((a, b) if s > 0 else (b, a)))
        for j in range(NOMBRE + 1):
            x, z = etape(s, j)
            p = Pose(
                "Echauguette" if j == NOMBRE else "Eperon",
                x,
                z,
                -s * (PREMIER + j * PAS),
                rayon=16.48,
                haut=82.0 * HAUSSE,
                echelle=(1., HAUSSE, 1.),
            )
            if j == NOMBRE:
                p.appui(0, 0, 14.67, 0, 68.4, bas=-2.68)
            else:
                p.appui(0.0, 1.157, 18.618, 15.791, 68.4, bas=-2.68)
            yield p
