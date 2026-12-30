"""Petits métiers du cuir. Cordonnerie, teinture, couture et matière en cours de séchage."""

from math import sin, cos, pi
from maillage import BOIS, FER, LAITON, ÉTOFFE, ÉMAIL, melange
from mobilier_interieur import CHENE, NOYER, OR, BRONZE
from profils import tour

TEINTES = ("385a65", "9c4432", "b58639", "603349", "4e6553")
FERME = "3b4042"


def fuseau(m, ton, r=0.061, h=0.183):
    for y in (0, h - 0.024):
        m.couronne(0, y + 0.012, 0, r, 0.024, CHENE, BOIS, 14)
    m.couronne(0, h * 0.5, 0, r * 0.78, h - 0.025, ton, ÉTOFFE, 15)
    for i in range(7):
        m.couronne(
            0, 0.026 + (h - 0.053) * i / 6, 0, r * 0.813, 0.009, melange(ton, 1.071 + 0.18 * sin(i)), ÉTOFFE, 15
        )
    m.couronne(0, h + 0.002, 0, r * 0.28, 0.009, NOYER, BOIS, 10)


def teinture(m, ton, n=12):
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.073),
            (0.023, 0.1),
            (0.141, 0.117),
            (0.188, 0.09),
            (0.205, 0.083),
            (0.222, 0.098),
            (0.234, 0.084),
            (0.225, 0.067),
            (0.16, 0.069),
        ],
        "956043",
        ÉMAIL,
        n,
    )
    for v, w in ((0.046, 0.102), (0.172, 0.103)):
        m.couronne(0, v, 0, w, 0.014, ton, ÉMAIL, n)
    m.couronne(0, 0.18, 0, 0.071, 0.016, ton, ÉMAIL, n)


def alenes(m):
    """Le dernier outil repose en biais dans son encoche."""
    m.taille_douce((0, 0.026, 0), (0.72, 0.052, 0.273), NOYER, BOIS)
    m.bloc((0, 0.134, -0.026), (0.707, 0.039, 0.159), CHENE, BOIS)
    for s in (-1, 1):
        m.bloc((s * 0.324, 0.098, 0), (0.03, 0.134, 0.227), CHENE, BOIS)
    for i in range(5):
        x, z = (i - 2) * 0.122, -0.026
        d = 0.069 if i == 4 else 0.012 * sin(i * 1.94)
        h = 0.31 + 0.026 * sin(2 * i)
        m.fut((x, 0.045, z), (x + d, h - 0.123, z), 0.004, 0.012, FERME, FER, 6)
        for a, b, r1, r2, ton, mat in (
            (-0.137, -0.116, 0.018, 0.021, BRONZE, LAITON),
            (-0.116, -0.032, 0.021, 0.037, "984124", BOIS),
            (-0.032, 0, 0.037, 0.024, "b5633b", BOIS),
        ):
            m.fut(
                (x + d * (1 + (a + 0.123) * 6), h + a, z),
                (x + d * (1 + (b + 0.123) * 6), h + b, z),
                r1,
                r2,
                ton,
                mat,
                9,
            )


def claie(m, largeur=3.037):
    for s in (-1, 1):
        x = s * (largeur * 0.5 - 0.146)
        m.bloc((x, 0.971, 0), (0.117, 1.959, 0.129), CHENE, BOIS)
        m.bloc((x, 0.094, 0), (0.183, 0.168, 0.714), NOYER, BOIS)
        m.poutre((x, 0.433, 0), (x, 0.16, s * 0.294), 0.077, NOYER)
        m.poutre((x, 0.433, 0), (x, 0.16, -s * 0.294), 0.077, NOYER)
        m.boule((x, 1.964, 0), (0.091, 0.071, 0.091), BRONZE, LAITON)
    for v in (0.543, 1.732):
        m.bloc((0, v, 0), (largeur - 0.123, 0.103, 0.111), CHENE, BOIS)
    for k, ton in enumerate(("a27148", "64362f", "90593a", "b98145", "613531")):
        with m.repere((k - 2) * (largeur - 0.529) / 5, 0, 0):

            def p(i, j):
                u = i / 14.0
                t = (j - 4) * 0.1
                bord = 0.171 * cos(6.283 * u) + 0.083 * sin(u * 13.4 + k)
                longueur = 1.311 + bord + 0.059 * cos(25 * u + 3.26 * k)
                x = 0.431 * (u - 0.5) * (1 + 0.051 * sin(u * 12.0 + j + k) + 0.045 * sin(j * 1.7))
                if j <= 4:
                    a = pi * (1.0 - j * 0.25)
                    return x, 1.753 + 0.081 * sin(a), 0.101 * cos(a) + 0.008 * sin(12 * u)
                return (
                    x,
                    1.749 - t * longueur,
                    0.099 + (0.013 + t * 0.043) * sin(14 * u + 0.51 * k + 1.033 * t) + 0.028 * t * t,
                )

            for i in range(14):
                for j in range(14):
                    q = [p(i, j), p(i, j + 1), p(i + 1, j + 1), p(i + 1, j)]
                    m.face(q, melange(ton, 1 + 0.065 * cos(i * 1.13 + k)), ÉTOFFE)
                    m.face(q[::-1], melange(ton, 0.734), ÉTOFFE)
            for x in (-0.126, 0.126):
                m.taille_douce((x, 1.835, 0), (0.041, 0.045, 0.24), BRONZE, LAITON, coupe=0.012)
                m.bloc((x, 1.778, 0.13), (0.035, 0.12, 0.028), BRONZE, LAITON)
                m.disque(x, 1.752, 0.15, 0.014, OR, LAITON, 7, 0.01)


def tabletier(m):
    """Râtelier à poser sur une table de teinture, face vers l'allée."""
    for x in (-1.396, 1.396):
        m.taille_douce((x, 0.523, -0.189), (0.1, 1.043, 0.381), NOYER, BOIS)
        m.couronne(x, 1.083, -0.18, 0.047, 0.101, BRONZE, LAITON, 9)
    for v in (0.411, 0.96):
        m.taille_douce((0, v, -0.189), (2.842, 0.059, 0.391), CHENE, BOIS)
    m.bloc((0, 0.251, -0.347), (2.819, 0.5, 0.047), NOYER, BOIS)
    for i in range(5):
        with m.repere((i - 2) * 0.512, 0.447, -0.18):
            teinture(m, TEINTES[i])
        with m.repere((i - 2) * 0.293 - 0.616, 0.997, -0.16):
            fuseau(m, TEINTES[(i + 2) % 5], 0.095, 0.248)
        with m.repere(1.026 - i * 0.234, 0, 0.056):
            fuseau(m, TEINTES[(i + 1) % 5])
    with m.repere(-0.783, 0.0, 0.133):
        alenes(m)
    for j in range(4):
        x = 0.319 + 0.294 * j
        for y in (1.016, 1.068, 1.12):
            m.taille_douce(
                (x, y, -0.211), (0.206, 0.05, 0.249), ("85422a", "bb7441", "64333a")[j % 3], ÉTOFFE, coupe=0.027
            )
        m.bloc((x, 1.15, -0.211), (0.035, 0.015, 0.248), NOYER, BOIS)
    for i, ton in enumerate(TEINTES):
        x = 0.373 + 0.21 * i
        with m.repere(x, 0, -0.214):
            teinture(m, ton)
        if i % 2 == 0:
            for j in range(2):
                v = 0.341 + 0.097 * sin(i + 2 * j)
                dx = 0.085 * cos(i * 0.329 + j * 3.14)
                m.fut((x, 0.173, -0.214), (x + dx, v, -0.196), 0.012, 0.013, CHENE, BOIS, 6)
                m.fut((x + dx, v, -0.196), (x + dx * 1.15, v + 0.066, -0.196), 0.023, 0.008, ton, ÉTOFFE, 7)
