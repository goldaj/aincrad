"""Amphithéâtre de Tolbana. Cotes communes à la rue, aux baies et aux appuis, en mètres."""

from math import pi, sin

# Un même axe pour les galeries octogonales et leurs cylindres de marche.
TOURELLES = ((-3.746, 3.543, 0.0), (2.607, 3.975, 0.252))
RAYON_SOCLE = 1.623
# Les demi-allées mesurent 57 cm au rang le plus bas.
AXES = (-80.412, -46.581, 12.053, 52.537, 70.577)
DEMI_ALLEE = 0.064
# Les lits du soubassement se décalent vers la loge, la colonnade reste fixe.
DECALAGE = 1.08
DERIVE = DECALAGE / (21.12 - 8.94)


def abscisse(t, r):
    return r * sin(t) + DERIVE * (21.12 - r)


# Aile ouest. Abscisse et profondeur des faces extérieures. Les deux baies
# s'ouvrent vers la rue du fond et le chemin qui longe la tranche des sièges.
OUEST, EST = -15.78, -8.077
SUD, NORD = 0.095, 5.277
MUR, HAUT = 0.426, 4.87
HUIS = (
    ((OUEST + EST) / 2, NORD - MUR / 2, 0.0, EST - OUEST, 1.043, 2.094, 0.923),
    (OUEST + MUR / 2, 2.686, pi / 2, NORD - SUD - 2 * MUR, 0.856, 2.016, 0.837),
)
OCULUS = (-13.395, 2.17, 1.087)
# Empreintes du castelet, des deux prismes à trois scènes, du banc des pigments
# et des paniers du fond. Les deux entrées communiquent librement.
TRETEAUX = (
    (-12.077, 1.374, 2.791, 1.193, 2.132, 0.0),
    (-14.484, 1.337, 1.453, 0.0, 3.509, -0.216),
    (-9.714, 1.334, 1.551, 0.0, 3.509, 0.158),
    (-8.962, 3.475, 2.378, 0.813, 1.25, pi / 2),
    (-14.641, 4.398, 1.216, 0.752, 1.185, 0.07),
)


def porteurs(p):
    def mur(x0, x1, z0, z1):
        p.appui((x0 + x1) / 2, (z0 + z1) / 2, x1 - x0, z1 - z0, HAUT)

    mur(OUEST, EST, SUD, SUD + MUR)
    mur(EST - MUR, EST, SUD + MUR, NORD - MUR)
    for x, z, angle, largeur, r, base, fleche in HUIS:
        for s in (-1, 1):
            u = s * (largeur * 0.25 + 0.5 * r)
            p.appui(x + (0 if angle else u), z + (u if angle else 0), largeur * 0.5 - r, MUR, HAUT, angle)
        p.appui(x, z, 2 * r, MUR, HAUT, angle, bas=base + fleche * 0.87)
    for x, z, w, d, h, a in TRETEAUX:
        p.appui(x, z, w, d, h, a)
    # Retour plein des gradins, en dehors du passage voûté. Il évite d'entrer
    # sous les dernières assises depuis les deux rues.
    p.appui(-18.478, -0.142, 5.374, 0.295, 1.625)
    p.appui(19.822, -0.127, 2.568, 0.307, 2.62)
