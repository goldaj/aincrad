"""Marome, halle de chaume et étal d'outils. Emprises de la carte 002 V1.

L010 mentionne la rareté des boutiques. L'auvent et le comptoir illustrent le
point « echoppe » (bâti « outils »). La halle au sud et son activité sont des
hypothèses de la carte. Les deux abris sont ouverts, sans intérieur séparé.
"""

import csv
from math import cos, sin, tau, pi, radians
from random import Random

from maillage import (
    Y,
    BOIS,
    CHAUME,
    CUIVRE,
    FER,
    FRUIT,
    GRÈS,
    LAITON,
    LAMPE,
    PLEIN,
    TERRE,
    ÉMAIL,
    ÉTOFFE,
    rotation,
    melange,
)
from urbus_plan import DOSSIER, local

BOIS_BRUN = "71402d"
CHENE = "995f3e"
MIEL = "ce955d"
PAILLE = "d2a257"
SOMBRE = "463738"
ACIER = "7e8d92"
LAIT = "f1d7a2"
BRONZE = "b67040"
OR = "e3af5a"
LIN = "ead3a2"
VERT = "30716b"


class _Etal:
    def __init__(self, g, ligne):
        x, z = local(float(ligne["x_est_m"]), float(ligne["y_sud_m"]))
        w, d, angle = (float(ligne[k]) for k in ("largeur_m", "profondeur_m", "angle_horaire_deg"))
        attendu = {"halle": (2112, 2139, 14, 8, 90), "outils": (2135, 2110, 12, 8, 0)}
        assert (x, z, w, d, angle) == attendu[ligne["type"]]
        self.p = g.sol(x, z)
        assert abs(self.p.y - 4) < 0.01
        self.axes = rotation(radians(angle))
        self.u, _, self.v = self.axes
        self.g = g
        self.appuis = g.appuis

    def lot(self, nom):
        return self.g.lot("Bazar" + nom, "Marome")

    def __call__(self, x, h, z):
        return self.p + self.u * x + Y * h + self.v * z

    def contact(self, p, taille):
        self.appuis.bloc(self(*p), taille, "ffffff", PLEIN, self.axes)

    def bloc(self, o, p, taille, ton, mat=BOIS, solide=False):
        o.bloc(self(*p), taille, ton, mat, self.axes)
        if solide:
            self.contact(p, taille)


def _poteau(a, o, x, z, h):
    a.bloc(o, (x, 0.171, z), (0.512, 0.401, 0.507), "977352", GRÈS, True)
    a.bloc(o, (x, 0.418, z), (0.547, 0.113, 0.536), "dcb680", GRÈS, True)
    a.bloc(o, (x, (h + 0.425) * 0.5, z), (0.254, h - 0.425, 0.258), CHENE, BOIS, True)
    for y in (0.573, h - 0.267):
        a.bloc(o, (x, y, z), (0.275, 0.116, 0.279), SOMBRE, FER)
        for u in (-a.u, a.u, -a.v, a.v):
            p = a(x, y, z) + u * 0.129
            o.fut(p, p + u * 0.031, 0.035, 0.024, BRONZE, CUIVRE, 6)
    a.bloc(o, (x, h - 0.095, z), (0.379, 0.142, 0.371), MIEL, BOIS)


def _jambe(a, o, p, q):
    o.poutre(p, q, 0.136, MIEL, BOIS, 0.158)
    a.appuis.poutre(p, q, 0.13, "ffffff", PLEIN, 0.152)


def _lanterne(a, o, x, y, z, haut):
    p = a(x, y, z)
    o.fut(p + Y * 0.293, a(x, haut, z), 0.018, 0.014, SOMBRE, FER, 6)
    o.fut(p - Y * 0.185, p + Y * 0.184, 0.142, 0.167, "ffde99", LAMPE, 8)
    o.fut(p + Y * 0.172, p + Y * 0.338, 0.238, 0.059, VERT, ÉMAIL, 8)
    o.fut(p - Y * 0.297, p - Y * 0.171, 0.051, 0.19, BRONZE, CUIVRE, 8)
    for i in range(8):
        d = a.u * cos(i * pi / 4) + a.v * sin(i * pi / 4)
        o.fut(p + d * 0.145 - Y * 0.178, p + d * 0.175 + Y * 0.189, 0.014, 0.013, OR, LAITON, 5)
    a.appuis.fut(p - Y * 0.291, p + Y * 0.319, 0.138, 0.179, "ffffff", n=8)
    a.g.plan["lumieres"].append([round(float(i), 4) for i in p] + ["ffda97", 4.213, 1.254, 0.0])


def _charpente(a):
    o = a.lot("Halle")
    for x in (-6.257, -2.14, 2.14, 6.257):
        a.bloc(o, (x, 3.124, 0), (0.225, 0.213, 7.525), BOIS_BRUN, BOIS, True)
        a.bloc(o, (x, 4.489, 0), (0.176, 2.745, 0.196), CHENE, BOIS, True)
        for s in (-1, 1):
            z = s * 3.314
            _poteau(a, o, x, z, 3.135)
            _jambe(a, o, a(x, 2.105, z), a(x, 3.112, s * 2.35))
            for j in (-1, 1):
                if abs(x + j * 1.013) < 6.4:
                    _jambe(a, o, a(x, 2.183, z), a(x + j * 1.013, 3.212, z))
            p, q = a(x, 2.974, s * 3.767), a(x, 5.789, 0)
            o.poutre(p, q, 0.177, MIEL, BOIS, 0.193)
            a.appuis.poutre(p, q, 0.174, "ffffff", PLEIN, 0.19)
            _jambe(a, o, a(x, 3.194, 2.391 * s), a(x, 5.261, 0.079 * s))
            a.bloc(o, (x, 3.859, 1.417 * s), (0.119, 1.42, 0.117), CHENE)
            for k in range(3):
                a.bloc(o, (x, 3.124, s * (0.541 + 1.236 * k)), (0.237, 0.228, 0.092), SOMBRE, FER)
    a.bloc(o, (0, 5.731, 0), (13.847, 0.225, 0.257), BOIS_BRUN, BOIS, True)
    for s in (-1, 1):
        for i in range(3):
            z = (3.303 - 1.144 * i) * s
            a.bloc(o, (0, 3.202 + 0.849 * i, z), (13.81, 0.15, 0.149), BOIS_BRUN)
        # Goussets d'assemblage et chevilles, bien visibles de la place.
        for j in (-1, 1):
            p = a(6.383 * s, 3.131, 2.271 * j)
            o.bloc(p, (0.063, 0.306, 0.311), SOMBRE, FER, a.axes)
            for k in (-1, 0, 1):
                t = p + a.v * (k * 0.093)
                o.fut(t, t + a.u * (0.058 * s), 0.024, 0.016, OR, LAITON, 6)
        _lanterne(a, o, s * 2.141, 2.553, -1.207, 3.099)


def _chaume(a):
    o = a.lot("Chaume")
    rng = Random(31121)
    # Couverture en lits de bottes. Une âme continue en dessous, la fibre
    # et les petits décrochements sont réservés aux parties visibles.
    for s in (-1, 1):
        direction = (a.v * 3.681 - Y * (2.825 * s)).normalized()
        normale = direction.cross(a.u)
        longueur = (a.v * 3.681 - Y * 2.825).length
        p = a(0, 4.487, s * 1.8405)
        axes = (a.u, normale, direction)
        o.bloc(p, (13.819, 0.229, longueur), "a6733d", CHAUME, axes)
        a.appuis.bloc(p + normale * 0.061, (13.819, 0.347, longueur), "ffffff", PLEIN, axes)
        for j in range(6):
            # Axe croissant pour la pente sud, décroissant pour la pente nord.
            base = a(0, 5.899, 0) + direction * (s * j * longueur / 6)
            for i in range(26 + j % 2):
                gauche = max(0, i - 0.5 * (j % 2))
                droite = min(26, i + 1 - 0.5 * (j % 2))
                cote = a.u * ((droite - gauche) * 0.266)
                t = base + a.u * ((gauche + droite - 26) * 0.266) + normale * 0.109
                b = t + direction * s * (longueur / 6 + rng.uniform(0.004, 0.067)) + normale * rng.uniform(0.101, 0.138)
                ton = melange(PAILLE, rng.uniform(0.78, 1.148))
                o.face([t - cote, b - cote, b + normale * 0.028, t + normale * 0.022][::s], ton, CHAUME)
                o.face([t + normale * 0.022, b + normale * 0.028, b + cote, t + cote][::s], melange(ton, 1.035), CHAUME)
                o.face(
                    [b - cote, b - cote - normale * 0.161, b + cote - normale * 0.161, b + cote, b + normale * 0.028][
                        ::s
                    ],
                    melange(ton, 0.69),
                    CHAUME,
                )
                if j == 5:
                    for m in range(8):
                        q = b + cote * (m * 0.247 - 0.856)
                        pointe = q + direction * s * rng.uniform(0.022, 0.102) - Y * rng.uniform(0.061, 0.164)
                        o.face(
                            [q - a.u * 0.047, pointe, q + a.u * 0.046][::s],
                            melange(ton, rng.uniform(0.78, 1.11)),
                            CHAUME,
                        )
        for x in (-6.765, 6.765):
            o.poutre(a(x, 3.012, 3.722 * s), a(x, 6.331, -0.483 * s), 0.111, CHENE, BOIS)
        for x in (-5.069, -2.545, 0, 2.545, 5.069):
            o.poutre(a(x, 6.216, 0), a(x, 5.261, 1.343 * s), 0.067, BOIS_BRUN, BOIS)
    o.fut(a(-6.928, 6.042, 0), a(6.928, 6.042, 0), 0.235, 0.235, "dcb065", CHAUME, 12, nuance=0.11)
    a.appuis.fut(a(-6.928, 6.042, 0), a(6.928, 6.042, 0), 0.235, 0.235, "ffffff", n=10)
    for k in range(15):
        p = a((k - 7) * 0.96, 6.042, 0)
        o.fut(p - a.u * 0.057, p + a.u * 0.057, 0.249, 0.249, "8b6037", BOIS, 10)


def _comptoir(a, o, x, z, largeur, h=0.863):
    a.contact((x, h / 2, z), (largeur, h, 0.939))
    for j in (-1, 1):
        for s in (-1, 1):
            a.bloc(o, (x + s * (largeur / 2 - 0.123), h / 2, z + 0.367 * j), (0.132, h, 0.132), BOIS_BRUN)
        a.bloc(o, (x, h - 0.179, z + 0.378 * j), (largeur - 0.051, 0.194, 0.073), CHENE)
        a.bloc(o, (x, 0.174, z + 0.339 * j), (largeur - 0.19, 0.105, 0.098), CHENE)
    for k in range(5):
        a.bloc(o, (x, h - 0.053, z + (k - 2) * 0.188), (largeur, 0.106, 0.181), MIEL if k % 2 else "b6804a")
    a.bloc(o, (x, h - 0.129, z + 0.462), (largeur + 0.034, 0.046, 0.041), BRONZE, CUIVRE)
    for s in (-1, 1):
        a.bloc(o, (x + s * (largeur / 2 - 0.107), h * 0.49, z), (0.091, 0.168, 0.723), CHENE)


def _caisse(a, o, x, y, z, largeur, p, h):
    a.contact((x, y + h * 0.5, z), (largeur, h, p))
    a.bloc(o, (x, y + 0.047, z), (largeur, 0.084, p), BOIS_BRUN)
    for s in (-1, 1):
        for k in range(3):
            t = y + (k + 0.5) * h / 3
            a.bloc(
                o, (x, t, z + s * (p / 2 - 0.029)), (largeur - 0.016, h / 3 - 0.017, 0.058), CHENE if k != 1 else MIEL
            )
            a.bloc(o, (x + s * (largeur / 2 - 0.032), t, z), (0.064, h / 3 - 0.017, p - 0.095), MIEL)
        for j in (-1, 1):
            q = a(x + s * (largeur / 2 - 0.066), y + h / 2, z + j * (p / 2 - 0.066))
            o.bloc(q, (0.103, h + 0.017, 0.104), BOIS_BRUN, BOIS, a.axes)
            r = q + a.v * (j * 0.093)
            o.fut(r - a.v * (0.039 * j), r, 0.018, 0.016, ACIER, FER, 6)


def _sac(a, o, x, z, e, ton):
    p = a(x, 0, z)
    a.appuis.fut(p, p + Y * (e * 0.861), 0.286 * e, 0.229 * e, "ffffff", n=8)
    # Couture verticale et bouche froncée autour de la corde.
    precedent = []
    for h, r in ((0, 0.236), (0.173, 0.316), (0.515, 0.299), (0.669, 0.228), (0.802, 0.105), (0.913, 0.163)):
        haut = []
        for i in range(12):
            t = tau * i / 12
            haut.append(
                p
                + e
                * (
                    Y * (h + (0.027 * sin(3 * t) if h > 0.85 else 0))
                    + a.u * (cos(t) * r + 0.048 * h**2)
                    + a.v * sin(t) * (r + 0.022 * sin(3 * t))
                )
            )
        if precedent:
            for i in range(12):
                o.face(
                    [precedent[i - 1], haut[i - 1], haut[i], precedent[i]], melange(ton, 1 + 0.057 * cos(4 * i)), ÉTOFFE
                )
            if h < 0.72:
                o.poutre(precedent[3], haut[3], 0.017, BOIS_BRUN, ÉTOFFE)
        precedent = haut
    o.face(haut[::-1], "866347", ÉTOFFE)
    q = p + a.u * (0.031 * e) + Y * (0.784 * e)
    o.fut(q, q + Y * 0.044, 0.122 * e, 0.12 * e, BOIS_BRUN, BOIS, 10)


def _panier(a, o, x, z, couleur, rng):
    p = a(x, 0.864, z)
    o.fut(p, p + Y * 0.222, 0.249, 0.332, "9c6842", BOIS, 13, nuance=0.127)
    a.appuis.fut(p, p + Y * 0.339, 0.272, 0.299, "ffffff", n=8)
    for h in (0.034, 0.089, 0.143, 0.198):
        o.fut(p + Y * h, p + Y * (h + 0.025), 0.27 + h * 0.349, 0.277 + h * 0.349, PAILLE, CHAUME, 13)
    for i in range(8):
        d = a.u * cos(i * pi / 4) + a.v * sin(i * pi / 4)
        o.poutre(p + d * 0.255, p + Y * 0.244 + d * 0.344, 0.025, MIEL, BOIS)
        for k in (0, 1) if i % 2 else (0,):
            q = p + d * (0.206 if not k else 0.091) + Y * (0.267 + 0.075 * k + rng.uniform(-0.012, 0.014))
            o.boule(q, (0.081, 0.086, 0.082), melange(couleur, rng.uniform(0.79, 1.14)), FRUIT, 6, 3)
            if k:
                o.fut(q + Y * 0.074, q + Y * 0.111 + d * 0.013, 0.008, 0.005, BOIS_BRUN, BOIS, 5)


def _vivres(a):
    o = a.lot("Provisions")
    rng = Random(89201)
    _comptoir(a, o, -4.034, -2.433, 3.396)
    # Les bottes sèchent sous l'avant-toit. Une corde suspendue aux deux
    # entraits garde les poignées à hauteur de bras, au-dessus des paniers.
    fil = [a(-6.257 + 4.117 * i / 12, 3.055 - 0.321 * sin(pi * i / 12), -2.441) for i in range(13)]
    o.courbe(fil, 0.022, PAILLE, CHAUME, 6)
    for i in (2, 4, 5, 7, 9, 10):
        p = fil[i]
        q = p - Y * (0.262 + 0.091 * sin(i * 1.442))
        o.fut(p, q, 0.018, 0.017, PAILLE, CHAUME, 6)
        for k in range(5):
            n = a.u * cos(tau * k / 5) + a.v * sin(tau * k / 5)
            t = q + n * 0.091 - Y * (0.143 + 0.033 * cos(k + i))
            o.fut(q + Y * 0.057, t, 0.012, 0.02, "999340", CHAUME, 5)
            o.boule(t, (0.067, 0.102, 0.069), ("edb24d", "9c5437", "dddbad")[i % 3], FRUIT, 6, 3)
        o.fut(q - Y * 0.027, q + Y * 0.024, 0.043, 0.039, BOIS_BRUN, BOIS, 7)
        a.appuis.fut(q + Y * 0.016, q - Y * 0.254, 0.041, 0.144, "ffffff", n=7)
    for i, couleur in enumerate(("b64b31", "de9e36", "8b9b45")):
        _panier(a, o, -5.078 + i * 1.044, -2.433, couleur, rng)
    for x, z, e, ton in (
        (-5.31, 2.52, 1.042, LIN),
        (-4.688, 2.632, 1.166, "c59566"),
        (-4.94, 1.97, 0.89, "dbb37a"),
        (3.022, -2.6, 1.149, LIN),
        (3.685, -2.46, 0.847, "ceae76"),
    ):
        _sac(a, o, x, z, e, ton)
    for x, z in ((-3.372, 2.427), (4.826, -2.544), (5.442, 2.493)):
        _caisse(a, o, x, 0, z, 1.239, 0.888, 0.641)
        if z > 0:
            _caisse(a, o, x + 0.16, 0.643, z - 0.031, 0.824, 0.707, 0.439)
    _comptoir(a, o, 3.396, 2.488, 2.446, 0.694)
    for x, k in ((-0.759, 1.0), (-0.168, 0.804), (0.525, 1.194)):
        p = a(x + 3.396, 0.694, 2.493)
        for h, t, r, b in (
            (0, 0.087, 0.139, 0.176),
            (0.087, 0.29, 0.176, 0.198),
            (0.29, 0.425, 0.198, 0.095),
            (0.425, 0.544, 0.095, 0.068),
            (0.544, 0.578, 0.09, 0.09),
        ):
            ton = VERT if h >= 0.29 else "ac623e"
            o.fut(p + Y * (h * k), p + Y * (t * k), r * k, b * k, ton, TERRE, 11)
        o.fut(p + Y * (0.578 * k), p + Y * (0.581 * k), 0.071 * k, 0.071 * k, SOMBRE, TERRE, 11)
        o.courbe(
            [
                p + Y * (k * h) + a.u * (k * u)
                for u, h in ((0.082, 0.466), (0.203, 0.484), (0.266, 0.381), (0.172, 0.245))
            ],
            0.023,
            VERT,
            TERRE,
            6,
        )
        a.appuis.fut(p, p + Y * (0.559 * k), 0.178 * k, 0.128 * k, "ffffff", n=8)


def _auvent(a):
    """Côté sud vers le bazar. Les deux passages latéraux restent ouverts."""
    o = a.lot("Auvent")
    # Charpente indépendante, dos ajouré et demi-toit de bardeaux vers le nord.
    for x in (-5.346, -1.473, 1.473, 5.346):
        _poteau(a, o, x, -3.369, 2.947)
        _poteau(a, o, x, 3.273, 2.795)
        for z, h, d in ((-3.369, 2.911, 1), (3.273, 2.778, -1)):
            _jambe(a, o, a(x, h - 0.639, z), a(x, h + 0.013, z + d * 0.762))
        a.bloc(o, (x, 2.887, 0), (0.139, 0.172, 6.897), BOIS_BRUN, BOIS, True)
        a.bloc(o, (x, 3.451, -0.694), (0.164, 1.169, 0.17), CHENE, BOIS, True)
        for z, h in ((-3.859, 2.834), (3.687, 2.708)):
            p = a(x, 4.087, -0.685)
            q = a(x, h, z)
            o.poutre(p, q, 0.157, CHENE, BOIS)
            a.appuis.poutre(p, q, 0.151, "ffffff", PLEIN)
    for z, h in ((-3.374, 2.984), (-0.688, 4.092), (3.303, 2.804)):
        a.bloc(o, (0, h, z), (11.826, 0.194, 0.195), CHENE, BOIS, True)
    tangente = (a.v * 3.251 + Y * 1.269).normalized()
    axes = (a.u, tangente.cross(a.u), tangente)
    o.bloc(a(0, 3.582, -2.301), (11.899, 0.171, 3.489), BOIS_BRUN, BOIS, axes)
    a.appuis.bloc(a(0, 3.653, -2.301), (11.899, 0.211, 3.489), "ffffff", PLEIN, axes)
    for j in range(7):
        p = a(0, 3.582, -2.301) + tangente * (1.482 - 0.494 * j) + axes[1] * 0.128
        o.bloc(p, (11.892, 0.087, 0.512), MIEL if j % 3 == 0 else CHENE, BOIS, axes)
        for i in range(-9, 10):
            t = p + a.u * (0.597 * i + (j % 2 - 0.5) * 0.263) + axes[1] * 0.046
            o.poutre(t - tangente * 0.24, t + tangente * 0.24, 0.017, BOIS_BRUN, BOIS)
    a.bloc(o, (0, 4.274, -0.671), (11.951, 0.158, 0.215), VERT, ÉMAIL, True)

    # Toile festonnée. Le creux de chaque travée et les petites ondulations
    # de l'ourlet sont distincts, y compris au revers vu depuis le comptoir.
    def point(t, f):
        x = (t - 0.5) * 11.854
        z = -0.647 + 4.398 * f
        onde = sin(pi * f)
        h = (
            4.275
            - 1.446 * f
            - 0.129 * onde
            - 0.085 * onde * cos(t * tau * 3)
            - 0.036 * sin(t * tau * 22) * (0.4 + 0.6 * f)
        )
        return a(x, h, z)

    tons = ("a8442b", "bf603a", "f1d197", "e8c287", "34716d", "3c827a", "efcf94", "f6db9d")
    for j in range(44):
        t, b = j / 44, (j + 1) / 44
        ton = tons[j % len(tons)]
        for k in range(5):
            f = [point(t, k / 5), point(t, (k + 1) / 5), point(b, (k + 1) / 5), point(b, k / 5)]
            o.face(f, ton, ÉTOFFE)
            a.appuis.face(f)
            if j % 4 == 0:
                o.poutre(f[0], f[1], 0.017, OR, ÉTOFFE)
        p, q = point(t, 1), point(b, 1)
        chute = 0.251 if j % 2 == 0 else 0.339
        r, s = p - Y * chute, q - Y * (0.59 - chute)
        bord = [p, r, s, q]
        o.face(bord, ton, ÉTOFFE)
        a.appuis.face(bord)
        o.poutre(r, s, 0.029, OR, ÉTOFFE)
        if j % 2 == 0:
            o.fut(s, s - Y * 0.102, 0.016, 0.031, PAILLE, ÉTOFFE, 6)
    a.bloc(o, (0, 2.812, 3.679), (11.866, 0.087, 0.087), SOMBRE, FER, True)
    for x in (-3.421, 3.421):
        _lanterne(a, o, x, 2.241, 3.303, 2.819)


def _maillet(a, o, x, z, s, angle):
    u = a.u * cos(angle) + a.v * sin(angle)
    v = u.cross(Y)
    p = a(x, 0.883 + s * 0.078, z)
    o.bloc(p, (0.276 * s, 0.154 * s, 0.155 * s), MIEL, BOIS, (u, Y, v))
    for k in (-1, 1):
        o.bloc(p + u * (0.096 * s * k), (0.022 * s, 0.158 * s, 0.158 * s), SOMBRE, FER, (u, Y, v))
    o.fut(p - v * 0.103, p + v * (0.433 * s) - Y * (0.051 * s), 0.025 * s, 0.028 * s, CHENE, BOIS, 8)


def _outils(a):
    o = a.lot("Comptoir")
    u = a.u
    for s in (-1, 1):
        _comptoir(a, o, 3.273 * s, 2.114, 3.673, 0.883)
        # Râtelier bas derrière l'étal. Pas de mur fermé.
        for j in (-1, 1):
            a.bloc(o, (3.273 * s + 1.609 * j, 1.273, -2.796), (0.141, 2.589, 0.15), CHENE, BOIS, True)
        for h in (0.141, 1.588, 2.389):
            a.bloc(o, (s * 3.273, h, -2.814), (3.59, 0.157, 0.139), BOIS_BRUN, BOIS, True)
            a.bloc(o, (s * 3.273, h, -2.718), (3.53, 0.032, 0.067), BRONZE, CUIVRE)
        for i in range(5):
            x = s * (2.077 + 0.597 * i)
            hauteur = 1.675 + 0.143 * cos(i * 2.881)
            p = a(x, 0.014, -2.409)
            q = a(x, hauteur, -2.674)
            o.fut(p, q, 0.04, 0.035, CHENE if i % 2 else MIEL, BOIS, 8)
            a.appuis.fut(p, q, 0.049, 0.057, "ffffff", n=6)
            if s < 0 and i in (0, 3):
                # Les deux pioches se lisent par la courbure du fer.
                o.courbe(
                    [
                        q - u * 0.289 - Y * 0.119,
                        q - u * 0.13 - Y * 0.018,
                        q,
                        q + u * 0.17 - Y * 0.029,
                        q + u * 0.284 - Y * 0.103,
                    ],
                    [0.012, 0.042, 0.064, 0.043, 0.018],
                    ACIER,
                    FER,
                    7,
                )
                o.fut(q - Y * 0.076, q + Y * 0.049, 0.074, 0.057, SOMBRE, FER, 7)
            elif i % 2:
                for j in range(6):
                    k = q + u * (j - 2.5) * 0.081
                    o.fut(k + Y * 0.023, k - Y * 0.189, 0.016, 0.011, MIEL, BOIS, 6)
                o.bloc(q, (0.49, 0.065, 0.084), CHENE, BOIS, a.axes)
            else:
                o.bloc(q, (0.292, 0.177, 0.153), MIEL, BOIS, a.axes)
                for k in (-1, 1):
                    o.bloc(q + u * (0.109 * k), (0.027, 0.185, 0.16), SOMBRE, FER, a.axes)
        a.contact((s * 3.273, 1.662, -2.644), (3.06, 0.477, 0.18))
        # Deux caisses de retour, des traverses et des manches de rechange.
        _caisse(a, o, s * 4.017, 0, -1.778, 1.315, 0.932, 0.637)
        _caisse(a, o, s * 4.234, 0.638, -1.791, 0.711, 0.737, 0.437)
        _caisse(a, o, s * 2.283, 0, -1.735, 1.453, 0.906, 0.594)
        for j in range(7):
            p = a(s * 2.271, 0.593, -1.433 - j * 0.101)
            o.fut(p - u * 0.641, p + u * (0.653 - 0.053 * (j % 3)), 0.052, 0.048, MIEL if j % 2 else CHENE, BOIS, 7)
        for k in range(2):
            _maillet(a, o, s * (3.897 + 0.561 * k), 1.977, 0.936 - 0.102 * k, s * (0.318 + k * 0.231))
    # Petite balance de comptoir, plateaux suspendus aux trois attaches.
    p = a(-2.39, 0.882, 2.167)
    o.fut(p, p + Y * 0.097, 0.247, 0.166, BRONZE, CUIVRE, 9)
    o.fut(p, p + Y * 0.966, 0.047, 0.03, SOMBRE, FER, 8)
    o.fut(p + Y * 0.89, p + Y * 1.054, 0.072, 0.011, OR, LAITON, 7)
    a.appuis.fut(p, p + Y * 1.029, 0.078, 0.036, "ffffff", n=7)
    q = p + Y * 0.866
    d = (a.u + Y * 0.107).normalized() * 0.569
    o.poutre(q - d, q + d, 0.053, BRONZE, CUIVRE)
    a.appuis.poutre(q - d, q + d, 0.055, "ffffff", PLEIN)
    for s in (-1, 1):
        b = q + d * s
        r = b - Y * 0.461
        o.fut(r - Y * 0.044, r, 0.112, 0.178, OR, LAITON, 12)
        for j in range(3):
            n = u * cos(tau * j / 3) + a.v * sin(tau * j / 3)
            o.fut(r + n * 0.165, b, 0.009, 0.009, SOMBRE, FER, 5)
    # Dévidoirs et corde brute, à l'écart de la traverse centrale.
    for i in range(3):
        t = a(1.946 + 0.391 * i, 0.883, 2.085 + (i % 2) * 0.137)
        h = 0.192 + 0.039 * i
        for y in (0, h):
            o.fut(t + Y * y, t + Y * (y + 0.026), 0.148, 0.148, CHENE, BOIS, 10)
        for k in range(6):
            o.fut(t + Y * (k * h / 6 + 0.023), t + Y * ((k + 1) * h / 6 + 0.021), 0.113, 0.118, PAILLE, CHAUME, 10)
        a.appuis.fut(t, t + Y * (h + 0.026), 0.135, 0.135, "ffffff", n=8)


def installer(g):
    """Conserver le sol porteur du village, y compris sous les étals."""
    with (DOSSIER / "implantations.csv").open(encoding="utf-8-sig", newline="") as entree:
        lignes = [r for r in csv.DictReader(entree) if r["type"] in ("outils", "halle")]
    assert sorted(t["type"] for t in lignes) == ["halle", "outils"]
    for ligne in lignes:
        a = _Etal(g, ligne)
        if ligne["type"] == "halle":
            _charpente(a)
            _chaume(a)
            _vivres(a)
        else:
            _auvent(a)
            _outils(a)
