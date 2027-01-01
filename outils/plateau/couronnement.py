"""Interprétation du dernier niveau. Les géométries, entrelacs et vitraux sont originaux."""

from math import cos, sin, tau, pi

from ensembles_blender import anneau, radial
from maillage import (
    V,
    X,
    Y,
    Z,
    rotation,
    GRÈS,
    FER,
    BOIS,
    CUIVRE,
    ÉMAIL,
    ÉTOFFE,
    LAITON,
    LAMPE,
    ARDOISE,
    BLOC,
    FEU,
    PLEIN,
)
from ascension_plan import RAYON, MARCHES

NUIT = "363651"
ARGENT = "aaaed4"
OR = "dfb476"
ACIER = "636885"
BRONZE = "b57b45"


def v(x, y, z):
    return V((x, y, z))


def battants(g, o, z, large, hauteur, base):
    origine = v(0, base, z)
    q = origine + Y * hauteur
    rayon = large * 0.5
    # Les battants sont livrés ouverts. Ils pivoteront vers la salle
    # à l'approche du marcheur et seront au repos avant le premier appui.
    from vantaux_tour import archivolte, vantail

    archivolte(o, origine, rayon)
    for s in (-1, 1):
        a = -1.953 * s
        u, _, n = rotation(a)
        u *= s
        pied = origine + X * rayon * s
        angle = rotation(a)
        centre = pied + u * rayon * 0.5 + Y * hauteur * 0.5
        vantail(o, pied, u, -n, s, rayon - 0.014, hauteur - 0.033)
        t = pied + X * s * 0.315
        o.fut(t, t + Y * hauteur, 0.274, 0.247, ACIER, GRÈS, 12)
        for k in range(5):
            r = t + Y * hauteur * k / 4
            o.fut(r, r + Y * 0.119, 0.365, 0.36, OR, LAITON, 12)
        g.contact.bloc(centre, (rayon, hauteur, 0.28), "ffffff", PLEIN, angle)
        # Les foyers hauts, en avant des claveaux, éclairent le vantail
        # sans faire disparaître les paumelles. Le passage garde 3,30 m.
        t = origine + X * s * 2.235 + Z * 5.061
        o.fut(t, t + Y * 0.172, 0.493, 0.463, NUIT, GRÈS, n=10)
        o.fut(t + Y * 0.161, t + Y * 1.979, 0.384, 0.208, NUIT, FER, 10)
        for h in (0.298, 0.438, 1.421, 1.549, 1.788):
            o.fut(t + Y * h, t + Y * (h + 0.079), 0.382 - 0.067 * h, 0.366 - 0.064 * h, BRONZE, LAITON, n=10)
        o.fut(t + Y * 1.827, t + Y * 2.747, 0.319, 0.404, "483831", FER, 14)
        for i in range(8):
            u, suivant = radial(i * pi / 4), radial((i + 1) * pi / 4)
            for d in (u, suivant):
                o.poutre(t + Y * 2.046 + (u + suivant) * 0.172, t + Y * 2.688 + d * 0.4, 0.042, BRONZE, LAITON)
        anneau(o, t + Y * 2.721, X, Z, 0.426, 0.039, OR, LAITON, 18)
        # Selle de fer adossée au mur. Le foyer garde un revers plein vu de la nef.
        pied = t - X * s * 0.026
        o.taille_douce(pied + Y * 1.681, (0.773, 2.038, 0.676), "45302f", FER, k=2, coupe=0.071)
        for h in (0.701, 1.743, 2.482):
            o.bloc(pied + Y * h, (0.791, 0.051, 0.723), BRONZE, LAITON)
        for d in (-1, 1):
            o.poutre(pied + Z * 0.358 + X * 0.276 * d + Y * 2.39, pied + Z * 0.358 + Y * 1.96, 0.053, OR, LAITON)
            for h in (0.911, 1.573, 2.356):
                o.boule(pied + Z * 0.349 + X * 0.286 * d + Y * h, (0.054, 0.054, 0.04), BRONZE, LAITON, n=8)
        o.fut(pied + Z * 0.337 + Y * 2.228, pied + Z * 0.38 + Y * 2.228, 0.115, 0.057, OR, LAITON, n=4)
        for i in range(11):
            m = t + Y * 2.692 + radial(i * 2.39) * 0.154
            premier = len(o.sommets)
            o.courbe(
                [m, m + Y * 0.409, m + Y * g.r.uniform(0.611, 0.912) + Z * 0.08 + X * (0.079 * sin(1.71 * i))],
                [0.168, 0.147, 0.017],
                "ff8625" if i % 2 else "ffeb7a",
                FEU,
                n=7,
            )
            for j in range(premier, len(o.sommets)):
                o.uv2[j] = (FEU, 1.0 - max(0.0, min(1.0, o.sommets[j][2] - m.y)))
        g.contact.fut(t - Y * 0.09, t + Y * 2.711, 0.529, 0.502, "ffffff", n=10)
        g.eclairer(t + Y * 3.14 - X * s * 0.162, "ffab54", 9.68, 2.187, 2.1)
    o.bloc(q + Y * 0.183, (large + 1.66, 0.541, 1.03), ACIER, GRÈS)
    o.bloc(q + Y * 0.517, (large + 1.88, 0.166, 1.23), OR, LAITON)
    g.decor.bloc(q + Y * 3.1, (19.94, 5.86, 0.391), NUIT, BLOC)
    portail(o, origine)
    for i in range(9):
        x = (i - 4) * (large + 0.48) * 0.103
        o.boule(q + Y * 0.168 + X * x + Z * 0.557, (0.062, 0.121, 0.076), "e8ce93", LAITON, 6, 3)


def portail(o, p):
    """Intrados lisible depuis le seuil, en retrait des deux braseros."""
    for s in (-1, 1):
        biais = X * s
        # Nef au sud des piliers. Les membrures s'arrêtent aux deux
        # piédroits de la porte, sans entrer dans le passage central.
        for i in range(3):
            t = p + Z * (0.25 + 5.86 * i)
            q = t + biais * 2.757
            o.bloc(q + Y * 3.625, (0.29, 7.36, 0.497), "48506b", GRÈS)
            for h in (0.279, 1.21, 4.013, 5.626, 7.24):
                o.taille_douce(q + Y * h, (0.471, 0.235, 0.651), ARGENT, GRÈS, coupe=0.055)
                o.bloc(q + Y * (h + 0.092), (0.488, 0.031, 0.675), OR, LAITON)
            o.bloc(q - biais * 0.153 + Y * 3.437, (0.059, 4.167, 0.167), NUIT, ARDOISE)
            a = q - biais * 0.163 + Y * 5.614
            b = t + Y * 7.42 + biais * 0.946
            o.poutre(a, b, 0.344, ACIER, GRÈS, 0.414)
            o.poutre(a - Y * 0.179, b - Y * 0.176, 0.083, OR, LAITON)
            for d in (-1, 1):
                u = a + (b - a) * 0.53 + Z * 0.216 * d
                o.fut(u, u + Z * 0.047 * d, 0.183, 0.131, OR, LAITON, 8)
            if s == 1:
                o.bloc(t + Y * 7.511, (5.83, 0.354, 0.444), NUIT, GRÈS)
                o.bloc(t + Y * 7.32, (5.83, 0.039, 0.488), OR, LAITON)
        for k in range(2):
            q = p + Z * (3.174 + 5.86 * k) + biais * 2.866
            o.bloc(q + Y * 3.59, (0.143, 6.99, 5.177), "383f62", ARDOISE)
            for j in range(5):
                u = q + Z * ((j - 2) * 1.021) - biais * 0.074
                for l in range(7):
                    c = "594a3e" if (l + 3 * j) % 7 else "4a3e37"
                    o.taille_douce(u + Y * (0.498 + l * 0.99), (0.081, 0.984, 1.016), c, GRÈS, k=0, coupe=0.019)
            for h in (0.18, 0.287, 4.873, 4.987):
                o.bloc(q - biais * 0.098 + Y * h, (0.116, 0.074, 5.144), "815c49", ARDOISE)


def ciselure(o, t):
    """Le fauteuil se lit aussi de profil et de dos en prenant la petite porte."""
    # Velours bombé au-dessus du seuil en pierre et bourrelet de passementerie.
    o.taille_douce(t + Y * 1.381 + Z * 0.218, (2.12, 0.302, 1.936), "823650", ÉTOFFE, k=0, coupe=0.129)
    for s in (-1, 1):
        p = t + X * 0.997 * s + Y * 1.417
        o.fut(p - Z * 0.771, p + Z * 1.27, 0.025, 0.026, "edb667", LAITON, 6)
        for k in range(8):
            b = t + X * s * (0.124 + 0.244 * k) + Y * 0.259 + Z * 1.73
            o.bloc(b, (0.111, 0.044, 0.036), OR, LAITON)
        for d in (-1, 1):
            q = t + X * s * 1.693 + Y * 1.162 + Z * 0.574 * d
            o.taille_douce(q, (0.081, 1.402, 0.927), "28304b", ARDOISE, k=2, coupe=0.027)
            a = q + X * s * 0.051
            anneau(o, a, Y, Z, 0.551, 0.03, OR, LAITON, 24, rayon_v=0.377)
            for x in (-1, 1):
                for y in (-1, 1):
                    o.poutre(a + Y * x * 0.396, a + Z * y * 0.268, 0.048, OR, LAITON)
            o.boule(a, (0.087, 0.266, 0.144), "416473", ÉMAIL, 9, 5)
        for j in range(4):
            q = t + X * (0.417 + 0.477 * j) * s - Z * 1.345
            h = 6.01 - j * 0.541
            for z in (-1, 1):
                p = q + Z * z * 0.262
                o.bloc(p + Y * h * 0.556, (0.197, h * 0.851, 0.041), "434667", GRÈS)
                for k in (-1, 1):
                    o.bloc(p + X * k * 0.164 + Y * h * 0.553, (0.04, h * 0.856, 0.063), "b79361", LAITON)
            for y in (0.63, h - 0.147, h + 0.059):
                o.bloc(q + Y * y, (0.56, 0.087, 0.58), OR, LAITON)
        # Nervures de feuille sous les cabochons des accoudoirs.
        c = t + X * 1.371 * s + Z * 1.219 + Y * 2.087
        for j in range(7):
            u = radial(j * tau / 7)
            o.courbe(
                [c + u * 0.121, c + u * 0.346 + Y * 0.151, c + u * 0.263 + Y * 0.437],
                [0.093, 0.052, 0.009],
                OR,
                LAITON,
                5,
            )
        for z in (-0.717, -1.689):
            q = t + Z * z + Y * 2.612 + X * s * 1.084
            o.bloc(q, (0.082, 4.418, 0.099), OR, LAITON)
    u = t - Z * 1.69 + Y * 3.47
    o.bloc(u, (2.18, 3.892, 0.055), "492d49", ÉMAIL)
    for k in (0, 1, 2):
        anneau(
            o,
            u - Z * 0.037,
            X,
            Y,
            0.672 + k * 0.108,
            0.039,
            "d1b37c" if k != 1 else "495173",
            LAITON,
            32,
            rayon_v=1.29 + k * 0.161,
        )
    for k in range(8):
        a = tau * k / 8
        d = X * cos(a) + Y * 1.75 * sin(a)
        n = X * sin(a) - Y * 1.75 * cos(a)
        p = u - Z * 0.047
        o.face(
            [p + d * 0.078, p + d * 0.366 + n * 0.123, p + d * 0.642, p + d * 0.366 - n * 0.123],
            "ddb574" if k % 2 else "91acc9",
            ÉMAIL,
        )
    o.boule(u - Z * 0.058, (0.196, 0.293, 0.123), "72aeeb", LAMPE, 9, 4)


def fut_helicoidal(o, axe):
    # Le noyau se couvre d'un filet qui monte parallèlement à l'escalier.
    for j in range(2):
        ligne = []
        for i in range(121):
            a = tau * i / 60
            h = i * 0.09 + 0.886 + j * 0.291
            if h > 10.39:
                break
            r = 1.46 - h * 0.006
            ligne.append(axe + Y * h + (X * sin(a) + Z * cos(a)) * r)
        o.courbe(ligne, 0.028 if j else 0.049, "ddbc83", LAITON, 6)
    for j in range(12):
        n, _, u = rotation(j * pi / 6)
        for k in range(6):
            h = 1.57 + 1.46 * k
            r = 1.449 - 0.006 * h
            p = axe + n * r + Y * h
            o.bloc(
                p - n * 0.047, (0.433, 1.262, 0.103), "334269" if (k + j) % 3 else "526083", ARDOISE, (u, Y, -n)
            )
            for s in (-1, 1):
                for t in (-1, 1):
                    o.poutre(
                        p + u * s * 0.18 + n * 0.022, p + Y * t * 0.496 + n * 0.022, 0.041, "ab9e8c", LAITON
                    )
            if (k + j) % 4 == 0:
                o.boule(p + n * 0.018, (0.083, 0.179, 0.083), "8ec4ec", LAMPE, 8, 4)


def estrade(g, o):
    from nef import eventails

    from chapelle_tour import galerie

    eventails(g, o)
    galerie(g, o)
    # Le couloir de service est sur le même palier que le trône.
    for q, taille in [
        (v(0, 0.897, -60.75), (5.797, 1.806, 7.5)),
        (v(0, 0.897, -70), (10.995, 1.806, 11.0)),
    ]:
        o.bloc(q, taille, "7b819a", BLOC)
        g.contact.bloc(q, taille, "ffffff")
    t = v(0, 1.8, -48.3)
    ciselure(o, t)
    g.contact.bloc(t + Y * 1.73, (3.574, 3.61, 3.379), "ffffff")
    for h, w, d, k, col in (
        (0.112, 4.353, 3.88, 0.224, ACIER),
        (0.297, 3.845, 3.461, 0.151, ARGENT),
        (0.571, 3.444, 3.058, 0.44, NUIT),
        (1.03, 3.114, 2.88, 0.697, "714352"),
    ):
        o.bloc(t + Y * h, (w, k, d), col, GRÈS if h < 0.7 else ÉMAIL)
    for s in (-1, 1):
        q = t + X * 1.371 * s
        o.bloc(q + Y * 1.28, (0.598, 1.465, 2.989), ACIER, ARDOISE)
        o.bloc(q + Y * 2.06, (0.699, 0.213, 3.131), OR, LAITON)
        o.boule(q + Y * 2.274 + Z * 1.219, (0.316, 0.432, 0.341), "80b4d7", ÉMAIL, 12, 6)
        for j in range(4):
            q = t + X * (0.417 + 0.477 * j) * s
            o.bloc(q + Y * (3.46 - j * 0.27) - Z * 1.345, (0.495, 5.29 - 0.539 * j, 0.497), NUIT, ARDOISE)
            o.fut(
                q + Y * (5.904 - 0.541 * j) - Z * 1.343,
                q + Y * (7.03 - 0.715 * j) - Z * 1.343,
                0.285,
                0.019,
                OR,
                LAITON,
                7,
            )
    o.bloc(t + Y * 3.086 - Z * 1.014, (2.435, 4.045, 0.479), "713650", ÉMAIL)
    for rx, ry, col in [(1.031, 1.717, OR), (0.838, 1.397, "ba987a")]:
        anneau(o, t + Y * 3.47 - Z * 0.738, X, Y, rx, 0.053, col, LAITON, 38, rayon_v=ry)
    for j in range(8):
        a = tau * j / 8
        u = X * cos(a) + Y * sin(a)
        q = t + Y * 3.47 - Z * 0.689
        o.poutre(q + u * 0.155, q + u * 0.72, 0.112, OR, LAITON)
    o.boule(t + Y * 3.47 - Z * 0.596, (0.297, 0.338, 0.238), "7bd4ff", LAMPE, 12, 6)
    g.eclairer(t + Z * 3.997 + Y * 4.72, "ffe3a0", 11.0, 4.02)
    g.eclairer(t - Z * 4.084 + Y * 4.8, "949dfa", 9.0, 2.79)
    for s in (-1, 1):
        a = t + X * s * 1.367
        for z in (-1, 1):
            q = a + Z * 1.221 * z
            o.fut(q + Y * 0.354, q + Y * 1.965, 0.267, 0.194, "626782", GRÈS, 9)
            for h in (0.611, 1.66, 1.838):
                o.fut(q + Y * h, q + Y * (h + 0.104), 0.267, 0.29, OR, LAITON, 12)
        for i in range(6):
            q = a + Z * 1.516 + Y * (0.796 + i * 0.177)
            for k in (-1, 1):
                o.poutre(q - X * 0.156 * k, q + X * 0.021 * k + Y * 0.187, 0.049, OR, LAITON)
        for j in range(3):
            q = t + X * (0.533 + j * 0.392) * s + Z * 1.477 + Y * 0.954
            o.boule(q, (0.122, 0.145, 0.074), OR, LAITON, 9, 5)
        for j in range(7):
            a = pi * 0.17 + j * 0.342
            q = t + Y * 3.47 - Z * 0.761 + X * (1.142 * sin(a) * s) + Y * 1.88 * cos(a)
            o.boule(q, (0.084, 0.093, 0.076), OR, LAITON)
    # Repère discret à droite de l'estrade et chemin de retour par le même côté.
    for q, u in ((v(3.43, 1.805, -43.1), -Z), (v(3.43, 1.805, -50.6), -Z), (v(2.23, 1.805, -54.4), -X)):
        g.chevron(q, u)
    g.eclairer(v(3.74, 4.91, -49.0), "a5baff", 10.0, 3.12)


def dernier_seuil(o, p):
    """Le soleil levant, au niveau des mains, puis les deux cornes vers la vallée."""
    for s in (-1, 1):
        u = X * s
        # Panneaux embrevés, moulures et cabochon de l'anneau.
        for h, haut in ((0.809, 0.727), (2.768, 0.267)):
            a = p + Y * h + u * 0.749 + Z * 0.219
            o.taille_douce(a, (1.107, haut, 0.061), "754433", BOIS, k=2, coupe=0.047)
            for k in (-1, 1):
                o.bloc(a + X * 0.561 * k, (0.043, haut + 0.042, 0.082), BRONZE, CUIVRE)
                o.bloc(a + Y * (haut * 0.5 * k), (1.136, 0.043, 0.081), BRONZE, CUIVRE)
            o.bloc(
                a + Z * 0.051,
                (haut * 0.42, haut * 0.42, 0.071),
                "386f79",
                ÉMAIL,
                ((X + Y).normalized(), (Y - X).normalized(), Z),
            )
            o.fut(a + Z * 0.083, a + Z * 0.121, haut * 0.138, haut * 0.076, OR, LAITON, 8)
        b = p + u * 0.352 + Y * 1.259 + Z * 0.237
        o.fut(b, b + Z * 0.051, 0.194, 0.169, NUIT, FER, 12)
        anneau(o, b + Z * 0.073, X, Y, 0.166, 0.019, OR, LAITON, 14)
        o.fut(b + Z * 0.099, b + Z * 0.169, 0.069, 0.056, OR, LAITON, 9)
        for h in (0.48, 2.369, 2.814):
            a = p + u * 1.346 + Y * h + Z * 0.254
            o.fut(a - Y * 0.128, a + Y * 0.126, 0.058, 0.056, ACIER, FER, 8)
            o.bloc(a - u * 0.082, (0.227, 0.061, 0.034), BRONZE, CUIVRE)
        # Socles et cannelures. Le fanal est fixé au fût, en retrait du chemin.
        a = p + u * 1.616
        for h in (0.166, 0.881, 2.661, 2.979):
            o.fut(a + Y * (h - 0.083), a + Y * (h + 0.081), 0.261, 0.254, "bb8847", LAITON, 10)
        o.fut(a - Y * 0.037, a + Y * 0.49, 0.301, 0.238, NUIT, BLOC, 10)
        for k in (-1, 0, 1):
            t = a + X * 0.107 * k + Z * (0.191 - 0.036 * abs(k))
            o.fut(t + Y * 0.511, t + Y * 2.613, 0.028, 0.026, ACIER, FER, 5)
        t = a + Z * 0.305 + Y * 1.933
        o.bloc(t - Z * 0.116, (0.185, 0.196, 0.24), ACIER, FER)
        o.fut(t - Y * 0.219, t + Y * 0.227, 0.101, 0.142, "a5ecea", LAMPE, 7)
        o.fut(t - Y * 0.346, t - Y * 0.204, 0.061, 0.172, OR, LAITON, 7)
        o.fut(t + Y * 0.223, t + Y * 0.37, 0.186, 0.018, OR, LAITON, 7)
        for j in range(5):
            n = radial(j * tau / 5)
            o.fut(t - Y * 0.207 + n * 0.114, t + Y * 0.241 + n * 0.15, 0.013, 0.012, "70472c", FER, 4)
        # Demi-soleil par battant, aucun relief ne traverse la feuillure.
        t = p + Y * 1.989 + Z * 0.276 + u * 0.057
        for j in range(7):
            a = pi * (j + 0.5) / 7
            d = Y * cos(a) + u * sin(a)
            b = t + d * (0.411 if j % 2 else 0.323)
            f = d.cross(Z)
            o.face([t + d * 0.181 + f * 0.044, b, t + d * 0.181 - f * 0.044], OR, LAITON)
        for r in (0.135, 0.179):
            anneau(o, t, Y, u, r, 0.026, OR, LAITON, 12, 0, pi)
        for j in range(12):
            a, b = j * pi / 12, (j + 1) * pi / 12
            o.face(
                [t, t + (Y * cos(a) + u * sin(a)) * 0.149, t + (Y * cos(b) + u * sin(b)) * 0.149],
                "ffcb70",
                LAMPE,
            )
        # Bordures du palier et entretoises sous les deux mains courantes.
        o.bloc(p + Z * 1.607 + u * 1.374 + Y * 0.004, (0.116, 0.012, 2.491), "345476", ÉMAIL)
        o.bloc(p + Z * 1.607 + u * 1.474 + Y * 0.008, (0.029, 0.012, 2.491), OR, LAITON)
        for k in range(4):
            q = p + u * 1.72 + Z * (0.294 + 0.681 * k) + Y * 0.716
            for z in (-1, 1):
                e = q + Y * 0.34 * z
                o.poutre(e, q + Z * 0.234, 0.044, OR, LAITON)
                o.poutre(e, q - Z * 0.234, 0.044, OR, LAITON)
    # Rose de seuil en retrait des anneaux. Les filets affleurent sans relief de marche.
    q = p + Z * 1.539 + Y * 0.011
    for r in (0.323, 0.904, 1.04):
        anneau(o, q, X, Z, r, 0.013, OR, LAITON, 40)
    for k in range(12):
        u, _, n = rotation(k * tau / 12)
        a = q + u * 0.349
        b = q + u * 0.852
        c = q + u * 0.552
        o.face([a, c + n * 0.13, b, c - n * 0.13], "365476" if k % 2 else "8a4037", ÉMAIL)
        o.face([a + Y * 0.003, c + n * 0.036 + Y * 0.002, b + Y * 0.002, c - n * 0.036 + Y * 0.002], OR, LAITON)
    o.fut(q - Y * 0.006, q + Y * 0.003, 0.262, 0.256, "4e7683", ÉMAIL, n=20)


def spirale(g, o):
    axe = v(0, 1.8, -70)
    fut_helicoidal(o, axe)

    # Deux tours de trente marches. La ligne de foulée suit le même rayon
    # dans le plan, dans le maillage de marche et dans le contrôle du moteur.
    def marche(i, r):
        a = tau * i / 30
        return axe + v(r * sin(a), 10.8 * i / MARCHES, r * cos(a))

    o.fut(axe, axe + Y * 10.47, 1.452, 1.389, ACIER, BLOC, 24)
    g.contact.fut(axe, axe + Y * 10.467, 1.51, 1.47, "ffffff", n=20)
    for j in range(7):
        anneau(o, axe + Y * (1.46 * j + 0.843), X, Z, 1.443, 0.132, OR, LAITON, 28)
    for i in range(4):
        u, _, n = rotation(pi * 0.5 * i)
        t = axe - n * 5.396
        for h in (0.82, 5.336, 10.736, 13.964):
            if i == 2 and h < 4.56:
                continue
            o.bloc(t + Y * h, (10.898, 0.208, 0.276), ACIER, GRÈS, (u, Y, n))
            o.bloc(t + Y * (h - 0.139), (10.921, 0.061, 0.274), OR, LAITON, (u, Y, n))
        for s in (-1, 1):
            b = t + u * 2.894 * s
            for j in range(2 if i or s > 0 else 1):
                q = b + Y * (2.936 + j * 5.4)
                for r in (0.711, 0.939):
                    anneau(o, q + n * 0.119, u, Y, r, 0.054, ARGENT if r > 0.9 else OR, LAITON, 20)
                for a in range(4):
                    direction = u * cos(pi * 0.5 * a) + Y * sin(pi * 0.5 * a)
                    o.poutre(q + direction * 0.149, q + direction * 0.992, 0.071, OR, LAITON)
                o.boule(q, (0.181, 0.181, 0.181), "83abc9", LAMPE, 9, 4)
        g.eclairer(t + n * 1.721 + Y * (8.799 if i % 2 else 4.93), "89b2ea", 9.113, 2.339)
    for i in range(MARCHES):
        passe = [marche(i, 1.482), marche(i, 4.633), marche(i + 1, 4.633), marche(i + 1, 1.482)]
        g.contact.face(passe)
        h = axe.y + (i + 0.73) * 0.18
        haut = [v(t.x, h, t.z) for t in passe]
        bas = [t - Y * 0.368 for t in haut]
        o.face(haut, "9daccb", GRÈS)
        o.face(list(reversed(bas)), NUIT, GRÈS)
        for k in range(4):
            o.face([haut[k - 1], haut[k], bas[k], bas[k - 1]], "63708a", GRÈS)
        o.poutre(haut[0] - Y * 0.032, haut[1] - Y * 0.032, 0.079, OR if i % 5 == 0 else ARGENT, LAITON)
        if i % 5 == 1:
            centre = (haut[0] + haut[1] + haut[2] + haut[3]) * 0.25 + Y * 0.019
            u = (haut[2] - haut[1]).normalized()
            n = u.cross(Y)
            for s in (-1, 1):
                a = centre + u * 0.124
                b = centre - u * 0.131 + n * 0.273 * s
                o.face([a, b, b - u * 0.084, a - u * 0.084], "f3cf96", LAITON)
        for r in (RAYON - 1.33, RAYON + 1.289):
            if (r < 2 and i >= 57) or (r > 4 and i < 3):
                continue
            t = marche(i, r)
            b = marche(i + 1, r)
            o.fut(t - Y * 0.09, t + Y * 1.058, 0.064, 0.043, NUIT, FER, 8)
            o.poutre(t + Y * 1.01, b + Y * 1.01, 0.108, OR, LAITON)
            o.poutre(t + Y * 0.42, b + Y * 0.42, 0.068, ACIER, FER)
            g.contact.face([t - Y * 0.171, b - Y * 0.171, b + Y * 1.08, t + Y * 1.08])
            if i % 4 == 0:
                o.boule(t + Y * 1.12, (0.115, 0.165, 0.117), "89d7ee", LAMPE)
        if i % 8 == 4:
            g.eclairer(marche(i, 3.98) + Y * 2.166, "ffcb81" if i % 16 == 4 else "8ecafa", 6.73, 2.18)
    # Le repère épouse la première marche et l'ouverture du garde-corps.
    g.chevron(axe + Z * 3.189 + X * 0.063, X)
    t = axe + Y * 10.8
    for q, taille in [
        (t + Z * 1.606 + X * 1.065 - Y * 0.186, (2.142, 0.372, 5.992)),
        (t - Y * 0.186, (3.587, 0.372, 3.258)),
    ]:
        o.bloc(q, taille, "c0bea8", BLOC)
        g.contact.bloc(q, taille, "ffffff")
    # Vue de sortie dans l'axe du passage nord. Le plan du 002 rétablit le sud.
    # Les six segments du parapet s'appuient sur les mêmes potelets aux angles.
    potelets = set()
    for a, b in [
        (v(-1.72, 0, -1.34), v(-1.72, 0, 1.536)),
        (v(-1.72, 0, 1.536), v(-0.736, 0, 1.536)),
        (v(1.727, 0, -1.34), v(1.727, 0, 1.512)),
        (v(1.727, 0, 1.512), v(2.058, 0, 1.512)),
        (v(2.058, 0, 1.512), v(2.058, 0, 4.422)),
        (v(0.017, 0, 4.422), v(2.058, 0, 4.422)),
    ]:
        a += t
        b += t
        g.contact.face([a - Y * 0.257, b - Y * 0.257, b + Y * 1.137, a + Y * 1.137])
        for h in (0.338, 1.087):
            o.poutre(a + Y * h, b + Y * h, 0.129, OR, LAITON)
        for p in (a, b, (a + b) * 0.5):
            if tuple(p) in potelets:
                continue
            potelets.add(tuple(p))
            o.fut(p, p + Y * 1.148, 0.082, 0.069, ACIER, FER, 8)
            o.boule(p + Y * 1.184, (0.078, 0.101, 0.079), "92cee4", LAMPE, 7, 3)
    g.chevron(t + Z * 1.703 + X * 0.413, -Z)
    t -= Z * 1.215
    o.bloc(t + Y * 1.527, (3.234, 3.114, 0.213), "485870", BLOC)
    g.contact.bloc(t + Y * 1.527, (3.234, 3.114, 0.213), "ffffff")
    for s in (-1, 1):
        for i in range(5):
            o.bloc(
                t + X * s * (0.163 + 0.288 * i) + Y * 1.499 + Z * 0.141,
                (0.269, 2.971, 0.108),
                "8f5536" if i % 2 else "814831",
                BOIS,
            )
        for j in range(3):
            o.bloc(t + X * s * 0.78 + Y * (0.318 + 1.106 * j) + Z * 0.197, (1.542, 0.099, 0.098), OR, LAITON)
        o.fut(t + X * 1.62 * s, t + X * 1.62 * s + Y * 3.397, 0.23, 0.184, ARGENT, GRÈS, 10)
        o.courbe(
            [
                t + Y * 1.874 + Z * 0.266 + X * s * 0.251,
                t + Y * 1.781 + Z * 0.289 + X * s * 0.439,
                t + Y * 1.736 + Z * 0.313 + X * s * 0.592,
                t + Y * 1.791 + Z * 0.333 + X * s * 0.781,
                t + Y * 1.958 + Z * 0.363 + X * s * 1.026,
                t + Y * 2.252 + Z * 0.39 + X * s * 1.15,
            ],
            [0.043, 0.103, 0.128, 0.089, 0.064, 0.011],
            OR,
            LAITON,
            n=9,
        )
    for s in (-1, 1):
        for h in (0.319, 1.426, 2.534):
            for j in range(5):
                o.boule(
                    t + Z * 0.255 + Y * h + X * s * (0.161 + 0.298 * j),
                    (0.047, 0.048, 0.048),
                    "eac68c",
                    LAITON,
                    6,
                    3,
                )
        c = t + Z * 0.312 + X * 0.352 * s + Y * 1.256
        o.boule(c, (0.144, 0.128, 0.077), NUIT, FER, 8, 4)
        anneau(o, c + Z * 0.092 - Y * 0.112, X, Y, 0.123, 0.032, OR, LAITON, 15)
    o.bloc(t + Y * 3.273, (3.756, 0.316, 0.514), ACIER, GRÈS)
    for h in (3.119, 3.456):
        o.bloc(t + Y * h, (3.934, 0.069, 0.624), OR, LAITON)
    for j in range(12):
        b = t + Y * 3.289 + X * (j - 5.5) * 0.274 + Z * 0.27
        o.boule(b, (0.062, 0.088, 0.043), OR, LAITON, 6, 3)
    o.bloc(t + Z * 0.226 + Y * 1.483, (0.019, 2.928, 0.076), "fff0a3", LAMPE)
    o.bloc(t + Z * 0.187 + Y * 3.0, (3.045, 0.046, 0.112), "ffe798", LAMPE)
    dernier_seuil(o, t)
    g.eclairer(t + Z * 0.863 + Y * 2.852 - X * 0.855, "ffe0ac", 5.84, 1.097)
    g.eclairer(t + Z * 1.211 + Y * 1.841 + X * 1.36, "ace5ff", 4.643, 0.84)


def grande_salle(g):
    from nef import colonnade, porte_haute

    o = g.lot("Sanctuaire")
    vitrail = g.lot("Vitraux")
    battants(g, o, 43.0, 5.42, 6.51, 0.0)
    colonnade(g, o, vitrail)
    estrade(g, o)
    porte_haute(g, o)
    spirale(g, o)
