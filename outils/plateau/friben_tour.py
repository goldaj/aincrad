"""Le glacis clair du nord et le cylindre de Friben. Le donjon est une scène distincte."""

from math import sin, cos, pi, tau
from fabrique_blender import (
    Fabrique,
    X,
    Y,
    Z,
    point as p,
    radial as d,
    anneau,
    disque,
    melange,
    cintre,
    GRÈS,
    FER,
    BLOC,
    LAITON,
    ÉMAIL,
    LAMPE,
    ROC,
)
from ensembles_blender import SCENES
from granit_blender import cap
from tours_blender import dalle
from nacres_plan import CENTRE, SOL, RAYON
from nacres_parures import ENCRE, BLEU, JADE, OR, LAIT, PERLE, ROUGE, ETAIN, TUILE, conque
import friben_tour_glacis as glacis

BASE = p(CENTRE[0], SOL, CENTRE[1])
CORPS = "nord_cylindre"
HALL = "nord_peristyle"
DECORS = "nord_baies"
PANS = 48
ARC = tau / PANS
ANGLE = pi / 2.0
PIERRE, CRAIE, GRIS = "d9ceb7", "e9e4d7", "8ea4a3"


def banque(g):
    for i, ton in enumerate((JADE, BLEU, ROUGE)):
        o = g.lot(DECORS, f"Baie{i}", modele=True)
        w, h = 2.511, 4.377
        o.bloc(Y * h * 0.5, (w, h, 0.21), ENCRE, BLOC)
        for s in (-1, 1):
            m = X * w * 0.497 * s
            o.bloc(m + Y * h * 0.5, (0.247, h, 0.534), LAIT, GRÈS)
            o.poutre(m + Z * 0.281, m + Z * 0.281 + Y * h, 0.084, OR, LAITON)
            o.bloc(X * w * 0.251 * s + Y * h * 0.5 + Z * 0.131, (w * 0.354, h - 0.257, 0.096), ton, ÉMAIL)
        for h1 in (0.062, h):
            o.bloc(Y * h1, (w + 0.438, 0.174, 0.618), OR, LAITON)
        coude = Y * (h + 0.079)
        cintre(o, coude, X, Z, w * 0.529, w * 0.487, 0.217, 0.43, CRAIE, GRÈS, 9)
        conque(o, coude + Y * w * 0.194 + Z * 0.071, X, Y, w * 0.397, OR, ton, PERLE, 7)
        for j in (-1, 0, 1):
            t = Y * (h * 0.5 + j * h * 0.274) + Z * 0.189
            o.poutre(t - X * w * 0.451, t + X * w * 0.451, 0.064, OR, FER)
            disque(o, t, Z, 0.179, 0.153, PERLE, LAMPE, 8)
        o.bloc(-Y * 0.121, (w + 0.776, 0.337, 0.842), GRIS, GRÈS)
        g.ajouter(DECORS, o)
    o = g.lot(DECORS, "Ailette", modele=True)
    o.bloc(Y * 6.28, (1.423, 12.56, 0.747), CRAIE, GRÈS)
    for s in (-1, 1):
        t = X * s * 0.711
        o.fut(t, t + Y * 12.768, 0.398, 0.281, LAIT, GRÈS, 8)
        o.poutre(t + Z * 0.41 + Y * 0.647, t + Z * 0.297 + Y * 12.576, 0.113, OR, LAITON)
    for y, h, ton in (
        (0.271, 0.542, GRIS),
        (0.686, 0.134, JADE),
        (12.0, 0.641, CRAIE),
        (12.531, 0.321, JADE),
    ):
        o.bloc(Y * y, (2.474, h, 1.126), ton, GRÈS)
    for j in range(5):
        a = Y * (1.24 + j * 2.166) + Z * 0.394
        b = a + Y * 1.756
        for sign in (-1, 1):
            o.face([a, a + Y * 0.855 + X * 0.477 * sign, b], TUILE if j % 2 else BLEU, ÉMAIL)
    g.ajouter(DECORS, o)
    o = g.lot(DECORS, "Pavois", modele=True)
    conque(o, Z * 0.281, X, Y, 1.753, OR, JADE, PERLE, 10)
    for s in (-1, 1):
        q = Y * 0.216 + X * 1.941 * s
        o.poutre(q - X * 0.527 * s - Y * 1.327, q + X * 1.136 * s + Y * 1.083, 0.277, OR, LAITON)
    g.ajouter(DECORS, o)

    # Grand ordre du lac. Les montants redescendent en pointe vers la porte.
    o = g.lot(DECORS, "Blason", modele=True)
    disque(o, Z * 0.25, Z, 9.296, 0.556, ENCRE, GRÈS, 38)
    anneau(o, Z * 0.575, X, Y, 9.036, 0.227, OR, LAITON, 38)
    for i in range(24):
        a = tau * i / 24.0
        r = X * cos(a) + Y * sin(a)
        o.poutre(r * 6.858 + Z * 0.589, r * 8.796 + Z * 0.589, 0.161, OR, LAITON)
        disque(o, r * 8.277 + Z * 0.597, Z, 0.343, 0.239, PERLE, LAMPE, 8)
    conque(o, Y * 0.329 + Z * 0.151, X, Y, 5.1, OR, JADE, PERLE, 14)
    for i in (-1, 1):
        for j in (-1, 1):
            o.courbe(
                [X * 9.163 * i, X * 10.267 * i + Y * 8.0 * j, X * 5.79 * i + Y * 13.72 * j, Y * 22.08 * j],
                (0.248, 0.572, 0.35, 0.148),
                OR,
                LAITON,
                7,
            )
            o.face(
                [X * 5.34 * i + Y * 8.31 * j, Y * 20.921 * j, X * 1.611 * i + Y * 8.774 * j], BLEU, ÉMAIL
            )
        disque(o, Y * 14.351 * i + Z * 0.251, Z, 1.187, 0.886, OR, LAITON, 9)
        disque(o, Y * 14.351 * i + Z * 0.822, Z, 0.849, 0.341, PERLE, LAMPE, 9)
    g.ajouter(DECORS, o)


def cylindre(g):
    """Révolution du profil autour d'Y et embrasure en deux travées comme au 007."""
    o = g.lot(CORPS, "Conche")
    c = g.contact(CORPS, "Conche")
    anneaux = [
        (-0.494, 50.4),
        (0.714, 50.4),
        (1.691, 49.12),
        (12.681, 49.12),
        (14.198, 50.49),
        (15.247, 50.49),
        (16.15, 49.12),
        (30.07, 49.12),
        (30.576, 49.94),
        (31.626, 49.94),
        (32.421, 49.12),
        (44.99, 49.12),
        (46.247, 50.281),
        (48.597, 50.281),
        (49.377, 49.12),
        (63.561, 49.12),
        (64.943, 50.173),
        (66.128, 50.173),
        (67.216, 49.12),
        (81.46, 49.12),
        (82.453, 49.874),
        (83.183, 49.874),
        (83.916, 49.12),
        (94.261, 49.12),
        (96.442, 50.531),
        (97.274, 50.531),
        (98.816, RAYON),
        (100.0, RAYON),
    ]
    for i in range(PANS):
        a, b = d(ANGLE + i * ARC), d(ANGLE + (i + 1) * ARC)
        seuil = i in (0, PANS - 1)
        for k, ((y, r), (h, t)) in enumerate(zip(anneaux, anneaux[1:])):
            if seuil and h <= 10.382:
                continue
            y = max(y, 10.382) if seuil else y
            haut = BASE + Y * h
            bas = BASE + Y * y
            facette = [bas + a * r, haut + a * t, haut + b * t, bas + b * r]
            mat, ton = (BLOC, PIERRE) if h - y > 3.0 else (GRÈS, GRIS)
            if k in (3, 8, 11, 16, 19, 24):
                mat, ton = FER, JADE
            o.face(facette, melange(ton, 1.0 + 0.083 * cos(i * 2.411 + k)), mat)
            c.face(facette, GRIS, ROC)
        if not seuil:
            face = [
                BASE + b * 45.82 - Y,
                BASE + b * 45.82 + Y * 12.0,
                BASE + a * 45.82 + Y * 12.0,
                BASE + a * 45.82 - Y,
            ]
            o.face(face, GRIS, BLOC)
            c.face(face, GRIS, ROC)
        else:
            dessous = [
                BASE + b * 45.82 + Y * 10.382,
                BASE + b * 49.12 + Y * 10.382,
                BASE + a * 49.12 + Y * 10.382,
                BASE + a * 45.82 + Y * 10.382,
            ]
            bande = [
                BASE + b * 45.82 + Y * 10.382,
                BASE + b * 45.82 + Y * 12.0,
                BASE + a * 45.82 + Y * 12.0,
                BASE + a * 45.82 + Y * 10.382,
            ]
            for panneau in (dessous, bande):
                o.face(panneau, GRIS, BLOC)
                c.face(panneau, GRIS, ROC)
            u = a if i == PANS - 1 else b
            face = [
                BASE + u * 45.82 - Y,
                BASE + u * 50.4 - Y,
                BASE + u * 50.4 + Y * 10.382,
                BASE + u * 45.82 + Y * 10.382,
            ]
            if i == 0:
                face.reverse()
            o.face(face, GRIS, BLOC)
            c.face(face, GRIS, ROC)
        # Dôme à trois portées couronnant le vestibule.
        for r, y, t, h in ((45.82, 12.0, 31.0, 14.2), (31.0, 14.2, 13.4, 18.0), (13.4, 18.0, 6.37, 21.0)):
            u = BASE + Y * y
            v = BASE + Y * h
            face = [u + b * r, v + b * t, v + a * t, u + a * r]
            o.face(face, BLEU if i % 2 else GRIS, BLOC)
            c.face(face, GRIS, ROC)
            if i % 3 == 0:
                o.poutre(u + a * r - Y * 0.189, v + a * t - Y * 0.227, 0.33, ETAIN, FER)
        v = d(ANGLE + (i + 0.5) * ARC)

        angle = cap(Y.cross(v))
        if not seuil and i not in (1, 46):
            g.pose(DECORS, "Baie0", BASE + v * 49.049 + Y * 4.116, angle)
        for j, h in enumerate((18.93, 34.781, 52.391, 70.591, 86.67)):
            if i % 12 in (0, 1, 10, 11) and j in (1, 2, 3):
                continue
            if (i + j) % 3 != 0:
                g.pose(
                    DECORS,
                    f"Baie{(j + i // 8) % 3}",
                    BASE + v * 49.049 + Y * h,
                    angle,
                    (1.0, 1.0 + 0.101 * (j % 3), 1.0),
                )
            else:
                g.pose(DECORS, "Pavois", BASE + v * 49.085 + Y * (h + 2.55), angle)
            if i % 2 == 0:
                g.pose(
                    DECORS,
                    "Ailette",
                    BASE + a * 49.131 + Y * (16.19, 32.42, 49.37, 67.17, 83.96)[j],
                    cap(Y.cross(a)),
                    (1.0, (1.09, 0.987, 1.117, 1.126, 0.816)[j], 1.0),
                )
        if i % 12 == 0:
            g.pose(DECORS, "Blason", BASE + a * 49.61 + Y * 54.111, cap(Y.cross(a)))
        if i % 2 == 1 and i % 12 not in (1, 11):
            g.pose(DECORS, "Pavois", BASE + v * 50.208 + Y * 47.041, angle)
    disque(o, BASE + Y * 21.0, Y, 6.431, 0.14, PERLE, LAMPE, 48)
    disque(c, BASE + Y * 21.04, Y, 6.415, 0.14, GRIS, ROC, 48)
    for lot in o, c:
        disque(lot, BASE + Y * 99.718, Y, RAYON, 0.564, PIERRE, GRÈS, 48)
    g.ajouter(CORPS, o, c)


def portail(g):
    o = g.lot(CORPS, "Portail")
    c = g.contact(CORPS, "Portail")
    p0 = BASE + Z * 49.181
    for s in (-1, 1):
        pied = p0 + X * 7.457 * s
        for k in (-1, 0, 1):
            q = pied + X * 1.147 * k + Z * (0.186 if k else 0.71)
            o.fut(q, q + Y * 12.181, 0.857, 0.613, CRAIE, GRÈS, 11)
            c.fut(q, q + Y * 12.111, 0.876, 0.647, PIERRE, ROC, 9)
            for y in (0.63, 1.122, 3.737, 10.312, 11.419):
                disque(o, q + Y * y, Y, 0.817, 0.189, OR if k else JADE, LAITON, 11)
            o.poutre(q + Y * 1.317 + Z * 0.826, q + Y * 11.41 + Z * 0.614, 0.083, OR, LAITON)
        q = pied + Z * 1.493 + Y * 3.175
        conque(o, q, X, Y, 0.879, OR, BLEU, PERLE)
        g.eclairer(q + Z * 0.876, PERLE, 8.314, 1.961)
    t = p0 + Y * 8.116
    for r, e, f, ton in (
        (5.744, 0.427, 0.389, OR),
        (6.182, 0.789, 0.432, JADE),
        (7.086, 0.364, 0.721, CRAIE),
    ):
        cintre(o, t + Z * f, X, Z, r, r * 0.742, e, 0.669, ton, GRÈS, 24, claveaux=True, cle=0.159)
    conque(o, t + Y * 6.864 + Z * 0.821, X, Y, 3.193, OR, BLEU, PERLE, 15)
    for i in range(-4, 5):
        x = i * 1.157
        y = 2.077 + 1.702 * (1 - (x / 5.56) ** 2) ** 0.5
        a = t + X * x + Y * y + Z * 0.221
        b = t + X * x + Z * 0.237 + Y * (0.772 + 0.517 * cos(i * 0.716))
        o.poutre(a, b, 0.072, OR, LAITON)
        o.boule(b, (0.189, 0.331, 0.192), PERLE, LAMPE, 8, 4)
    for z in (44.419, 49.661):
        for s in (-1, 1):
            q = BASE + Z * z + X * s * 5.237
            o.bloc(q + Y * 4.714, (0.521, 9.428, 0.539), ENCRE, BLOC)
            c.bloc(q + Y * 4.714, (0.523, 9.428, 0.539), PIERRE, ROC)
            for k in range(11):
                u = q + Y * (0.481 + k * 0.793)
                disque(o, u, Y, 0.36, 0.127, OR, LAITON, 7)
            g.eclairer(q + Y * 3.091 - X * 1.137 * s, PERLE, 9.752, 1.631)
    g.ajouter(CORPS, o, c)


def vestibule(g):
    o = g.lot(HALL, "LaLanterne")
    c = g.contact(HALL, "LaLanterne")
    # Les deux couronnes de l'île se lisent depuis le sol sous une lampe en nacre.
    for i in range(16):
        a = (i + 0.5) * tau / 16.0
        v = d(a)
        u = Y.cross(v)
        q = BASE + v * 34.144
        for lot in o, c:
            lot.fut(q - Y * 0.144, q + Y * 14.43, 1.416, 0.916, PIERRE, GRÈS, 10)
        for h, e in ((0.33, 1.673), (0.85, 1.571), (3.79, 1.379), (11.81, 1.278), (13.886, 1.468)):
            disque(o, q + Y * h, Y, e, 0.287, JADE if h > 2.91 else BLEU, GRÈS, 11)
            disque(o, q + Y * (h + 0.17), Y, e + 0.021, 0.072, OR, LAITON, 11)
        conque(o, q - v * 1.274 + Y * 2.731, -u, Y, 0.781, OR, JADE, PERLE)
        b = d(a + tau / 16.0)
        w = (b - v).normalized()
        cintre(
            o,
            BASE + (v + b) * 17.072 + Y * 8.376,
            w,
            w.cross(Y),
            (b - v).length * 17.072,
            4.14,
            0.431,
            0.774,
            CRAIE,
            GRÈS,
            17,
        )
        g.eclairer(q - v * 2.88 + Y * 4.32, PERLE, 17.481, 4.584)
        # Tiges de la coquille haute, puis bandeau réfléchissant au sol.
        o.courbe(
            [
                BASE + Y * 5.941,
                BASE + v * 5.714 + Y * 7.346,
                BASE + v * 9.39 + Y * 12.457,
                BASE + v * 6.47 + Y * 20.924,
            ],
            (0.182, 0.372, 0.248, 0.099),
            OR,
            LAITON,
            7,
        )
        t = BASE + v * 7.642 + Y * 9.657
        o.boule(t, (0.272, 0.479, 0.278), PERLE, LAMPE, 8, 4)
        for r in (4.791, 15.2):
            t = BASE + v * r + Y * 0.018
            dalle(
                o,
                [t, t + v * 3.06 + u * 0.739, t + v * 5.618, t + v * 3.06 - u * 0.739],
                BLEU if i % 2 else JADE,
                ÉMAIL,
            )
        if i % 4 == 0:
            g.eclairer(BASE + v * 4.986 + Y * 7.116, PERLE, 16.474, 4.424)
    for i in range(4):
        anneau(
            o,
            BASE + Y * (6.024 + 1.442 * i),
            X,
            Z,
            (1.187, 5.896, 6.943, 8.09)[i],
            0.131,
            ETAIN if i % 2 else OR,
            FER,
            44,
        )
    o.boule(BASE + Y * 11.344, (3.481, 3.481, 3.481), PERLE, LAMPE, 18, 10)
    for r in (1.29, 3.23, 4.29, 10.78, 14.73, 21.32, 27.1, 33.487, 40.44):
        anneau(o, BASE + Y * 0.018, X, Z, r, 0.037, OR, LAITON, 85)
    # Les clés de la voûte renvoient le regard vers l'axe du passage.
    for j in range(24):
        v = d(tau * (j + 0.5) / 24.0)
        g.pose(DECORS, "Baie2", BASE + v * 45.62 + Y * 3.693, cap(Y.cross(-v)), (1.741, 1.394, 1.0))
    g.ajouter(HALL, o, c)


def construire(racine, nom="TourFriben"):
    SCENES[nom] = "friben"
    g = Fabrique(nom, "friben", racine)
    banque(g)
    cylindre(g)
    portail(g)
    vestibule(g)
    glacis.construire(g, BASE)
    cases = {}
    for cle in sorted(g.banques):
        for objet in g.lots[cle]:
            base = objet.name.removeprefix("Appuis")
            i = cases.setdefault(base, len(cases))
            objet.location = (119.0 + 12.0 * (i % 8), 4212.0 - 13.0 * (i // 8), 0.0)
    g.finir(BASE + Y * 43.0, 145.0, appuis=glacis.APPUIS)
