"""Coordonnées communes aux constructions et aux vérifications du domaine royal."""

from math import cos, sin, radians, tau

CENTRE = (0.0, -320.0)
BASSIN = (-282.0, -304.0)
RAYON = 450.0
SOL = 24.0
EAU = 23.56
RIVE = 24.034
BALCON = 28.834
AILE = 20.0
TABLEAU = (-381.0, -181.0, -310.0)
DEMARCHE = 36
SUD, NORD = -224.0, -387.0
XNEF = 26.0
OUEST, EST = -114.0, 114.0


def bord(a, marge=0.0):
    b = radians(-8.0)
    x, z = (77.0 + marge) * cos(a), (103.0 + marge) * sin(a)
    return BASSIN[0] + x * cos(b) - z * sin(b), BASSIN[1] + x * sin(b) + z * cos(b)


def hauteur(sol, x, z):
    return sol.hauteur(round(x, 7), round(z, 7))


def controle_plan(sol, carte=None):
    doc = sol.plan
    for i, nom, p in ((16, "barbacane", (0.0, 130.0)), (17, "chateau", CENTRE), (18, "bassin", BASSIN)):
        ligne = doc["stations"][i]
        if ligne[4] != nom or tuple(ligne[1:3]) != p:
            raise ValueError(f"{nom} déplacé")
    if ["bassin", *BASSIN, 77, 103, -8] not in doc["lacs"]:
        raise ValueError("Relever le bassin sur le nouveau plan")
    if (
        carte
        and ["passerelle", 4, [[TABLEAU[0], TABLEAU[2]], [TABLEAU[1], TABLEAU[2]]]] not in carte["formes"]
    ):
        raise ValueError("Axe de la passerelle modifié")
    for x, z in ((0, 130), (0, -320), (-174, -310), (174, -310)):
        if abs(hauteur(sol, x, z) - (10.0 if z > 0 else SOL)) > 0.002:
            raise ValueError(f"Vérifier l'assise du château en {(x, z)}")


def volee(s):
    return [(s * AILE, RIVE, -318.0), (s * AILE, BALCON, -348.0)]


def pont(sol):
    a, b, z = TABLEAU
    return [(-420.0, hauteur(sol, -420.0, z) + 0.025, z), (a, RIVE, z), (b, RIVE, z)]


def couronne():
    return [(x, RIVE, z) for x, z in (bord(tau * i / 96, 3.8) for i in range(97))]


TOUR_DE_COUR = [(-140.0, -158.0), (140.0, -158.0), (140.0, -434.0), (-140.0, -434.0), (-140.0, -158.0)]
