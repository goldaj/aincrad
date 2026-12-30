"""Objets de façade des deux maisons sur arche. Même dessin à l'établi et côté rue."""

from math import cos, sin, tau

from maillage import BOIS, FER, LAITON, ÉMAIL, ÉTOFFE
from bati_formes import CHENE, IVOIRE, NOYER, OR, BRONZE
from profils import cercle

SARCELLE = "215957"
VERMILLON = "962e30"


def motif(m, n):
    if n == 0:
        # Deux pinceaux croisés devant une petite couronne en bois peint.
        m.disque(0, 0.026, 0.097, 0.192, OR, LAITON, 21, 0.048)
        m.disque(0, 0.026, 0.125, 0.158, VERMILLON, ÉMAIL, 21, 0.042)
        for k in (-1, 1):
            z = 0.166 + 0.031 * k
            m.fut((-0.19 * k, -0.152, z), (0.124 * k, 0.114, z), 0.015, 0.026, IVOIRE, BOIS, 10)
            m.fut((0.092 * k, 0.082, z), (0.161 * k, 0.146, z), 0.028, 0.028, OR, LAITON, 9)
            m.fut((0.161 * k, 0.146, z), (0.221 * k, 0.212, z), 0.031, 0.011, "dba062", ÉTOFFE, 9)
    elif n == 1:
        # Bol bleu et trois feuilles de thé.
        cercle(m, (0.168, 0.049, 0.112), 0.071, 0.018, IVOIRE, ÉMAIL, 15)
        m.boule((0, 0.024, 0.122), (0.196, 0.118, 0.049), IVOIRE, ÉMAIL, 14, 7)
        m.bloc((0, 0.086, 0.138), (0.421, 0.061, 0.084), SARCELLE, BOIS)
        for y, w in ((0.060, 0.391), (-0.109, 0.239)):
            m.bloc((0, y, 0.166), (w, 0.031, 0.047), OR, LAITON)
        for k in range(-1, 2):
            u = 0.141 * k
            m.fut(
                (u * 0.476, 0.114, 0.137), (u, 0.226 - 0.042 * abs(k), 0.137), 0.026, 0.006, "a4b854", ÉMAIL, 11
            )
    elif n == 2:
        for i in range(8):
            a = tau * i / 8
            m.fut((0, 0, 0.139), (0.201 * cos(a), 0.201 * sin(a), 0.139), 0.031, 0.014, IVOIRE, ÉMAIL, 9)
        m.disque(0, 0, 0.156, 0.101, OR, LAITON, 13, 0.056)
    else:
        for k in (-1, 1):
            cercle(m, (0.108 * k, 0.057, 0.118), 0.076, 0.019, IVOIRE, ÉMAIL, 13)
        m.disque(0, -0.037, 0.126, 0.136, IVOIRE, ÉMAIL, 17, 0.031)
        m.bloc((0, 0.079, 0.119), (0.142, 0.116, 0.047), IVOIRE, ÉMAIL)
        m.bloc((0, 0.148, 0.154), (0.214, 0.046, 0.032), OR, LAITON)
        m.bloc((0, -0.16, 0.154), (0.194, 0.041, 0.032), OR, LAITON)


def panneau(m, n, ton, dore=OR):
    m.taille_douce((0, 0, 0), (1.318, 0.682, 0.129), NOYER, BOIS, coupe=0.109)
    m.taille_douce((0, 0, 0.062), (1.253, 0.619, 0.056), ton, BOIS, coupe=0.089)
    for k in (-1, 1):
        m.disque(k * 0.615, 0, 0, 0.174, NOYER, BOIS, 12, 0.139)
        m.disque(k * 0.615, 0, 0.067, 0.126, dore, LAITON, 12, 0.052)
        m.disque(k * 0.615, 0, 0.102, 0.071, ton, ÉMAIL, 10, 0.042)
        m.bloc((0, 0.289 * k, 0.097), (1.048, 0.019, 0.027), dore, LAITON)
        for s in (-1, 1):
            m.courbe(
                [
                    (k * 0.289, 0.011 * s, 0.111),
                    (k * 0.411, s * 0.101, 0.111),
                    (k * 0.458, s * 0.195, 0.111),
                    (k * 0.418, s * 0.226, 0.111),
                    (k * 0.371, s * 0.187, 0.111),
                ],
                0.013,
                dore,
                LAITON,
                6,
            )
            m.disque(k * 0.348, 0.149 * s, 0.114, 0.021, IVOIRE, ÉMAIL, 8, 0.025)
    motif(m, n)


def applique(m, large):
    ton = VERMILLON if large else SARCELLE
    with m.repere(-1.46, 3.911, 0.269):
        panneau(m, int(not large), ton)
        for s in (-1, 1):
            x = 0.481 * s
            m.bloc((x, 0.412, -0.096), (0.071, 0.061, 0.379), CHENE, BOIS)
            m.bloc((x, 0.394, -0.217), (0.152, 0.192, 0.076), NOYER, FER)
            cercle(m, (x, 0.347, 0.031), 0.067, 0.014, BRONZE, LAITON, 13)
            m.poutre((x, 0.259, -0.217), (x, 0.392, -0.008), 0.047, BRONZE, LAITON)
