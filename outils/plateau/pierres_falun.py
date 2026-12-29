"""Grès des trois étapes du levant. XZ, orientations et motifs de sites.cjs (002-v1).

Les lits de pierre, le pendage, les hauteurs et les traces de taille sont
des choix de volume. Les faces porteuses gardent les triangles du décor.
"""

from math import cos, sin, tau
from random import Random

from balcon_levant import _empreintes, _ecart, _panicule
from maillage import BOIS, FER, GRÈS, MOUSSE, ROC, V, X, Y, Z, melange, rotation


PENDAGE = 0.50
CORNICHE = (3460.0, 1180.0, 0.84, 27, (3.17, 4.86, 2.45, 3.03, 1.91, 5.18, 3.86, 2.95))


def _pierre(o, c, base, haut, lits, ton, mat=ROC):
    """Relier des couronnes orientées de X vers Z. Retourner les mêmes appuis."""

    def facette(a, b, d, teinte, support=ROC):
        o.face([a, b, d], teinte, support)
        c.face([a, b, d])

    precedent = None
    for ligne, couleur in lits:
        for i, t in enumerate(ligne):
            s = ligne[i - 1]
            if precedent is None:
                facette(base, s, t, "674534")
            else:
                u, v = precedent[i - 1], precedent[i]
                nuance = melange(couleur, 0.92 + 0.12 * cos(4.3 * i + base.x))
                facette(v, u, s, nuance, mat)
                facette(s, t, v, melange(nuance, 1.049), mat)
        precedent = ligne
    for i, v in enumerate(precedent):
        facette(
            haut, v, precedent[i - 1], melange(ton, 0.98 + 0.04 * cos(5.2 * i)), mat
        )


def _coquille(o, sommet):
    """Deux tours et 40 côtes sur les 120 intervalles du trait V1."""
    precedente = None
    profil = (
        (-1.0, 0.0),
        (-0.81, 0.018),
        (-0.50, 0.031),
        (0.0, 0.045),
        (0.62, 0.025),
        (0.83, 0.013),
        (1.0, 0.0),
    )
    for i in range(121):
        d = 5.0 * i / 120.0
        a = 0.34 + i * tau / 60.0
        u = X * cos(a) + Z * sin(a)
        v = u.cross(Y)
        # Normale de la spirale dans le plan de la carte. La nervure
        # garde son axe exact et se resserre côté piste au dernier tour.
        n = (v * (5.0 / (2.0 * tau)) - u * d).normalized()
        largeur = min(0.08 + 0.21 * d, 0.86 * (4.60 + d * (u.z - 0.12 * u.x)))
        ligne = []
        for f, h in profil:
            p = u * d + n * (f * largeur)
            ligne.append(sommet + p + Y * (PENDAGE * p.x + h + 0.009))
        if precedente:
            tons = ("683e2a", "bf8053", "ffdf9a", "f7c37a", "b77851", "603933")
            for j, ton in enumerate(tons):
                relief = 1.17 if i % 3 == 0 else 0.78 if i % 3 == 1 else 1.0
                o.face(
                    [precedente[j], precedente[j + 1], ligne[j + 1], ligne[j]],
                    melange(ton, relief),
                    GRÈS,
                )
            if not i % 3:
                for p, q in zip(ligne[1:5], ligne[2:6]):
                    o.poutre(
                        p + Y * 0.006, q + Y * 0.006, 0.012 + 0.008 * d, "936044", GRÈS
                    )
        precedente = ligne


def _fossiles(g):
    o = g.lot("SpiraleDuFalun", "Terrasses")
    p = g.sol(2041.0, 228.0)
    # Le repère est au sud de la piste tracée. Réduire uniquement le bord
    # nord du banc de 9 m, puis relever la lèvre est face au point d'arrêt.
    sommet = p + Y * 2.92
    base = p - Y * 0.48
    lits = []
    for h, s, ton in (
        (0.0, 1.0, "76503b"),
        (0.19, 0.98, "9e6142"),
        (0.32, 0.94, "c29062"),
        (0.39, 1.0, "956345"),
        (0.68, 0.958, "d99759"),
        (0.74, 0.96, "f0b976"),
        (0.81, 1.01, "88573a"),
        (0.95, 0.976, "d29c62"),
        (1.0, 0.944, "efc27f"),
    ):
        ligne = []
        for i in range(40):
            a = 0.53 + tau * i / 40
            r = 9.0 * s * (0.94 + 0.029 * cos(5 * a) + 0.026 * sin(13 * a))
            x, z = r * cos(a), 0.91 * r * sin(a)
            # Le bord proche s’amincit à l’ouest pour ouvrir la vue de
            # la coquille depuis l’arrêt à hauteur d’œil.
            x = max(x, 0.18 * x - 4.1)
            z = max(z, 0.12 * x - 4.6)
            y = h * (3.4 + PENDAGE * x) + 0.045 * sin(5 * a + 4 * h) * sin(
                h * tau / 2.0
            )
            ligne.append(base + V((x, y, z)))
        lits.append((ligne, ton))
    _pierre(o, g.appuis, base, sommet, lits, "d7a367", GRÈS)
    _coquille(o, sommet)

    # Cinq éclats qui affleurent juste après le motif en allant vers l’est.
    p = g.sol(2059.0, 225.0) - Y * 0.18
    lits = []
    for j in range(5):
        d = 3.8 - 0.65 * j
        for dl, h, ton in (
            (1.0, 0.15 * j, "996d49"),
            (0.91, 0.15 * j + 0.11, "dcb179"),
        ):
            ligne = []
            for i in range(13):
                a = tau * i / 13
                x = 0.35 * j + d * dl * cos(a)
                z = d * dl * (0.35 + 0.61 * sin(a))
                ligne.append(p + V((x, h, max(0.055 * x - 0.1, z))))
            lits.append((ligne, ton))
    _pierre(o, g.appuis, p, p + 1.4 * X + 0.71 * Y, lits, "e3bb84")


def _corniche(g):
    o = g.lot("CornicheArbresClairs", "Terrasses")
    herbes = g.lot("CornicheOrpins", "Terrasses")
    voie = []
    for axe in ("falun", "vergers"):
        ruban = g.carte.routes[axe]
        for (x, z, _), (a, b, _) in zip(ruban, ruban[1:]):
            if abs(x - 3460.0) < 80.0 and abs(z - 1180.0) < 80.0:
                voie.append((x, z, a - x, b - z))
    r = Random(41893)
    for j, k, x, z, a, rayon, contour in _empreintes(CORNICHE):
        p = g.sol(x, z)
        u, _, w = rotation(a)
        h = CORNICHE[4][j] * (0.39, 0.70, 1.0)[k]
        base = p - Y * (0.39 + 0.05 * k)
        # Chaque centre reste en place. Rentrer les pans exposés aux deux
        # pistes et au tronc du bosquet que surplombent les pierres 6 et 8.
        retraits = (_ecart(p, voie), p - V((3493.5, p.y, 1170.8)))
        rayons = []
        for dx, dz in contour:
            v = (u * dx + w * dz) * rayon
            for ecart, minimum in zip(retraits, (2.96, 1.37)):
                n = ecart.normalized()
                if v.dot(n) < 0.0:
                    v *= min(1.0, (ecart.length - minimum) / -v.dot(n))
            rayons.append(v)
        lits = []
        for s, ep, ton in (
            (0.0, 1.0, "835838"),
            (0.27, 0.93, "ad7c46"),
            (0.38, 0.82, "815131"),
            (0.43, 0.95, "c08850"),
            (0.78, 0.97, "dda859"),
            (0.84, 0.93, "f3cc78"),
            (0.92, 0.99, "a77b41"),
            (1.0, 0.78, "e6bf78"),
        ):
            ligne = []
            for i, v in enumerate(rayons):
                y = (h + 0.39 + 0.05 * k) * s
                y += min(0.072, 0.057 * h) * sin(1.63 * i - j) * sin(tau * s * 0.5)
                ligne.append(
                    base + Y * y + v * (ep - 0.053 * sin(2.1 * i + 8.3 * s + j) ** 2)
                )
            lits.append((ligne, ton))
        sommet = p + Y * h
        _pierre(
            o,
            g.appuis,
            base,
            sommet,
            lits,
            "adc15e" if j % 3 else "dad165",
            MOUSSE if k == 2 and j % 2 else ROC,
        )
        if k == 2:
            for i in (0, 4, 9):
                _panicule(
                    herbes,
                    sommet.lerp(ligne[(j + i) % 17], 0.72),
                    r,
                    r.uniform(0.37, 0.82),
                    i == 0,
                )


def _outils(o, sommet):
    """Sur la face accessible, une massette cerclée et la pige graduée."""
    u, _, w = axes = rotation(-0.31)
    q = sommet + V((-0.58, 0.0, 1.18))
    o.taille_douce(q + Y * 0.019, (1.66, 0.038, 0.074), "c79659", BOIS, axes, 0, 0.006)
    for k in range(-8, 9):
        o.bloc(
            q + u * (k * 0.10) + Y * 0.039,
            (0.011, 0.004, 0.071 if k % 5 == 0 else 0.04),
            "603522",
            BOIS,
            axes,
        )
    a, _, b = cadre = rotation(0.39)
    p = sommet + a * 0.43 + b * 0.38 + Y * 0.093
    o.taille_douce(p, (0.21, 0.187, 0.384), "5d5351", FER, cadre, 2, 0.032)
    for signe in (-1, 1):
        o.taille_douce(
            p + signe * 0.195 * b, (0.174, 0.148, 0.021), "a09485", FER, cadre, 2, 0.015
        )
    talon = p - a * 0.93 - Y * 0.059
    o.fut(talon, p + a * 0.117, 0.034, 0.026, "a4673c", BOIS, 8)
    for d in (0.02, 0.05, 0.24):
        t = talon + a * d + 0.067 * d * Y
        o.fut(t, t + a * 0.018, 0.036, 0.036, "643421", BOIS, 8)


def _carriere(g):
    o = g.lot("GresRougeDebite", "Terrasses")
    taille = g.lot("CoinsDesTailleurs", "Terrasses")
    axes = rotation(0.21)
    u, _, w = axes
    r = Random(4735)
    for j in range(4):
        for i in range(11):
            # V.stone(-2, -2, 5.8, 4.5) donne le coin, pas le centre.
            p = g.sol(3170.0 + 7 * i, 2141.0 + 6 * j) + 0.9 * u + 0.25 * w
            base = p - Y * 0.24
            h = (
                0.98
                + (3 - j) * 0.63
                + 0.29 * cos(i * 1.82 + j)
                + r.uniform(-0.11, 0.26)
            )
            if (i, j) == (5, 3):
                h = 0.82
            rouge = r.choice(("cf704e", "bd6048", "d4805b", "c86945", "bf694c"))
            a, b, c, d = (r.uniform(0.12, 0.55) for _ in range(4))
            lits = []
            # Les coups de coin font éclater deux arêtes sans rompre les
            # quatre lits de pose. Une inclusion blonde traverse chaque banc.
            for s, biais, ton in (
                (0.0, 0.054, "793d30"),
                (0.26, 0.0, rouge),
                (0.34, 0.018, "ad533c"),
                (0.38, 0.021, "ec9e70"),
                (0.395, 0.016, "b95940"),
                (0.67, 0.005, rouge),
                (0.92, 0.012, rouge),
                (1.0, 0.123, "f3a974"),
            ):
                x, z = 2.9 - biais, 2.25 - biais
                section = (
                    (x, -z + a),
                    (x, z - b),
                    (x - b, z),
                    (-x + c, z),
                    (-x, z - c),
                    (-x, -z + d),
                    (-x + d, -z),
                    (x - a, -z),
                )
                ligne = []
                for dx, dz in section:
                    pendage = (0.025 * dx - 0.014 * dz) * sin(tau * s * 0.5)
                    ligne.append(
                        base + u * dx + w * dz + Y * ((h + 0.24) * s + pendage)
                    )
                lits.append((ligne, ton))
            sommet = p + h * Y
            _pierre(o, g.appuis, base, sommet, lits, melange(rouge, 1.27), GRÈS)
            if (i, j) == (5, 3):
                _outils(taille, sommet)
            # Piste de fendage en haut de la dalle, puis logements de coins.
            ruban = sommet - w * 1.58 - u * 0.10
            taille.bloc(ruban, (4.8, 0.011, 0.54), "984b40", GRÈS, axes, False)
            for k in range(6):
                q = ruban + (k - 2.5) * 0.82 * u + w * r.uniform(-0.058, 0.058)
                taille.bloc(
                    q + Y * 0.006, (0.225, 0.014, 0.113), "713e35", GRÈS, axes, False
                )
                if (7 * i + j + k) % 8 == 3:
                    taille.taille_douce(
                        q + Y * 0.034,
                        (0.169, 0.079, 0.062),
                        "615554",
                        FER,
                        axes,
                        1,
                        0.013,
                    )
            # Stries obliques sur la face de taille exposée au sud. La
            # largeur et la profondeur s’adaptent à chaque éclat du coin.
            if j == 3 or (i + j) % 3 == 0:
                bas, haut = lits[5][0], lits[6][0]
                for k in range(7 + (i % 5)):
                    t = 0.19 + k * 0.049
                    q = bas[2].lerp(bas[3], t)
                    v = haut[2].lerp(haut[3], t + 0.027)
                    a = q.lerp(v, r.uniform(0.04, 0.32)) + w * 0.005
                    b = q.lerp(v, r.uniform(0.54, 0.96)) + w * 0.005
                    taille.face([a, a + u * 0.026, b + u * 0.012, b], "8a4536", GRÈS)


def installer(g):
    _fossiles(g)
    _corniche(g)
    _carriere(g)
    _affleurement(g)


def _affleurement(g):
    """Le dernier banc est encore brut, derrière les quatre rangées de débit."""
    o = g.lot("GrèsEnPlace", "Terrasses")
    r = Random(471935)
    for i in range(10):
        x, z = 3165.0 + 8.69 * i, 2131.4 + 1.422 * sin(i * 1.584)
        h = 4.88 + 1.016 * sin(0.854 * i) + 4.115 * sin(i * 0.88) ** 2
        p = g.sol(x, z)
        total = h + 2.42
        base = p - Y * 2.42
        front = [
            (cos(j * tau / 15), sin(j * tau / 15), r.uniform(0.92, 1.09))
            for j in range(15)
        ]
        lits = []
        for t, e, c in (
            (0.0, 1.16, "9c5940"),
            (0.26, 1.083, "cc744d"),
            (0.334, 1.096, "e8ae73"),
            (0.36, 1.087, "9e6142"),
            (0.564, 1.015, "bd6740"),
            (0.612, 0.926, "9b523a"),
            (0.637, 0.941, "e28a50"),
            (0.854, 0.892, "c56e48"),
            (0.931, 0.925, "d59968"),
            (1.0, 0.823, "df9b61"),
        ):
            ligne = [
                base
                + X * (a * 6.61 * e * r0 + 0.19 * t)
                + Z * (b * 4.102 * e * r0 - 0.34 * t)
                + Y * (t * total + 0.561 * a - 0.275 * b + 0.173 * sin(a * 22 + i))
                for a, b, r0 in front
            ]
            lits.append((ligne, c))
        _pierre(o, g.appuis, base - Y, p + Y * h, lits, "dbad74", ROC)
        for k in range(38):
            t = r.uniform(-4.3, 4.3)
            q = g.sol(x + t, z + r.uniform(4.41, 6.37), -0.036)
            e = r.uniform(0.09, 0.471)
            o.boule(
                q,
                (e, e * 0.632, e * 0.951),
                r.choice(("dc9964", "c36443", "b96c45")),
                ROC,
                5,
                3,
            )

    # Semis discontinus le long des dessertes. Les sentes restent praticables.
    for nom, (x, z) in {
        "clocher": (3130, 808),
        "corniche": (3460, 1180),
        "pigeonnier": (3781, 1625),
        "refuge": (2699, 718),
        "carriere": (3205, 2151),
    }.items():
        axe = g.plan["falun"][nom]
        voie = [
            (a, b, c - a, d - b)
            for (a, b, _), (c, d, _) in zip(axe, axe[1:])
            if (a, b) != (c, d)
        ]
        for i in range(114):
            a = r.random() * tau
            d = r.uniform(7.7, 64.0)
            b = x + cos(a) * d
            c = z + sin(a) * d
            for j in range(11):
                u = b + r.gauss(0.0, 2.105)
                v = c + r.gauss(0.0, 1.678)
                if (u - x) ** 2 + (v - z) ** 2 < 7.53**2 or g.carte.mesure(
                    u, v, g.carte.v
                ) < 3.35:
                    continue
                q = g.sol(u, v, -0.044)
                if _ecart(q, voie).length < 1.516:
                    continue
                if nom == "carriere":
                    if abs(u - x) < 45 and abs(v - z) < 17:
                        continue
                    genre = r.choice(("GresEclats1", "GresEclats2", "Herbes6"))
                else:
                    genre = r.choice(
                        (
                            "HerbesFolles",
                            "Herbes0",
                            "Herbes4",
                            "HerbesLupin0",
                            "HerbesLupin1",
                            "HerbesRonces",
                        )
                    )
                g.poser(genre, q, r.random() * tau, r.uniform(0.501, 1.021))
