
"""Répartir des modules dans les interstices d'une trame urbaine.

Le moteur Reserve travaille en mètres avec des emprises rectangulaires
tournées par quarts de tour. Les segments de voie peuvent être obliques.
Il ne dépend ni de Blender, ni du plateau, ni d'une bibliothèque externe.
"""
from math import cos, sin, pi
import json
from random import Random

import stachion_parcelles as plan


def emprise(x, z, l, e, angle=0):
    a, b = l * .5, e * .5
    if angle % 2:
        a, b = b, a
    return (x - a, z - b, x + a, z + b)


def coupe(a, b, marge=0.):
    return not (a[2] + marge <= b[0] or a[0] >= b[2] + marge or
                a[3] + marge <= b[1] or a[1] >= b[3] + marge)


def traverse(rect, segment):
    """Intervalle paramétrique du segment dans une boîte élargie.

    Les coins carrés sont conservateurs par rapport à la distance circulaire.
    """
    x, z, dx, dz, m, enveloppe = segment
    if not coupe(rect, enveloppe):
        return False
    a, b = 0., 1.
    for q, v, p0, p1 in ((x, dx, rect[0], rect[2]), (z, dz, rect[1], rect[3])):
        if abs(v) < 1.e-6:
            if q < p0 - m or q > p1 + m:
                return False
        else:
            c, d = (p0 - q - m) / v, (p1 - q + m) / v
            a, b = max(a, min(c, d)), min(b, max(c, d))
            if a > b:
                return False
    return True


class Reserve:
    def __init__(self, cadre):
        self.cadre = cadre
        self.voies = []
        self.occupe = []
        self.places = []

    def voie(self, chemin, largeur, marge=.17):
        m = largeur * .5 + marge
        for (x, z), (x1, z1) in zip(chemin, chemin[1:]):
            b = (min(x, x1) - m, min(z, z1) - m, max(x, x1) + m, max(z, z1) + m)
            if coupe(self.cadre, b):
                self.voies.append((x, z, x1 - x, z1 - z, m, b))

    def libre(self, b, marge):
        if any(b[i] < self.cadre[i] or b[i+2] > self.cadre[i+2] for i in (0, 1)):
            return False
        if any(coupe(b, rect, marge) for rect in self.occupe):
            return False
        return not any(traverse(b, seg) for seg in self.voies)

    def proposer(self, x, z, angle, longueurs, marge, decalages=(0.,), profondeur=(0.,)):
        """Essayer le plus grand gabarit puis ses variantes en retrait."""
        a = angle * pi / 2
        u, v = round(cos(a)), round(sin(a))
        for nom, (l, e) in longueurs:
            for d in profondeur:
                for k in decalages:
                    h, j = x + k*u - d*v, z + k*v + d*u
                    rect = emprise(h, j, l, e, angle)
                    if self.libre(rect, marge):
                        self.occupe.append(rect)
                        self.places.append((nom, h, j, angle))
                        return True
        return False


# Les cotes incluent le débord de la couverture, les feuillages de premier
# plan et le dernier filet de la frise. Face de référence vers le sud.
TAILLES = {"Halle": (10.4, 6.8), "Loge": (7.82, 4.54), "Rosace": (6.28, 6.28),
           "Bosquet": (5.92, 5.68), "Repos": (5.28, 2.26), "Vase": (2.24, 2.24),
           "Aiguille": (2.12, 2.12), "Bord": (3.594, .764),
           "Fontaine": (5.78, 5.78), "Cypres": (2.361, 2.361)}
VARIANTES = {"Halle": 3, "Loge": 3, "Rosace": 3, "Bosquet": 4,
             "Repos": 4, "Vase": 3, "Aiguille": 2, "Bord": 3, "Fontaine": 2, "Cypres": 3}


def implantation(racine):
    dessin = json.loads((racine / "docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    r = Reserve((-149., -67., 297., 85.))
    for rue in dessin["voies"] + dessin["rues"]:
        r.voie([(x - plan.X0, z - plan.Z0) for x, z in rue["trace"]], rue["largeur"])
    # Le damier, ses loges, l'arcade, les neuf passages et les jardins existants.
    r.occupe.append((-43.16, -43.16, 43.16, 43.16))
    r.occupe.append((231., -21.4, 246., -14.6))
    # Ménager des vues franches de part et d'autre de la chambre 201.
    r.occupe.append((226., -12., 233., -5.51))
    r.occupe.append((231.95, -14.61, 237.8, -9.33))
    couverts = []
    for parcelle in plan.parcelles(racine):
        i, typ, x0, z0, l, e = parcelle
        x, z = x0 - plan.X0, z0 - plan.Z0
        if not coupe(r.cadre, emprise(x, z, l, e), 6.):
            continue
        cle, q, angle, sx, sz, profil, porte = plan.implantation(parcelle)
        r.occupe.append(emprise(x, z, l + 3.45, e + 3.45))
        if typ == "toit":
            # Les vitrines, les auvents, les enseignes et l'approche du seuil.
            t = sz*plan.LARGEUR/2
            r.occupe.append(emprise(x - (t+1.48)*sin(angle), z + (t+1.48)*cos(angle),
                                    6.25, 4.76, round(2*angle/pi)))
            if -117. < x < 292. and -68. < z < 79.:
                couverts.append((x, q[1], z, l, e, profil[0], i))
    def choix(x, z, a, *noms, jeu=(0., 1.2, -1.2, 2.7, -2.7), d=(0., -1.2), marge=.84):
        return r.proposer(x, z, a, [(k, TAILLES[k]) for k in noms], marge, jeu, d)

    # Face à l'auberge, le cadrage en retour regarde entre ces deux arbres.
    for x, z, a, n in (
        (237.54, -24.21, 3, "Vase"), (233.812, -6.541, 0, "Aiguille"),
        (249.14, -17.43, 1, "Loge"), (248.8, -7.69, 1, "Vase"),
        (264.9, -17.56, 1, "Bosquet"), (260.21, -16.65, 1, "Bosquet"),
        (235.793, 12.67, 2, "Fontaine"), (247.4, 11., 2, "Vase"),
        (235.733, -33.686, 3, "Rosace"), (246.359, -34.51, 3, "Cypres"),
        (246.52, -40.05, 3, "Vase"), (235.898, -57.04, 0, "Loge"), (255.1, -51.8, 0, "Repos"),
        (218.41, -6.73, 0, "Repos"), (206.19, -7.21, 0, "Vase"),
    ):
        choix(x, z, a, n, "Vase", jeu=(0., 1., -1.), d=(0.,), marge=.477)

    # Quatre échappées autour de la place. Son premier plan reste intact.
    for x, z, a, nom in (
        (53.5, -12.56, 0, "Bosquet"), (43.8, -8.51, 0, "Aiguille"),
        (52.85, 7.8, 2, "Vase"), (-54.5, -9.25, 0, "Bosquet"),
        (-53.21, 7.53, 2, "Vase"), (12.57, -52.38, 0, "Repos"),
        (-28.63, -55.32, 0, "Loge"), (-7.92, 53.8, 2, "Bosquet"),
        (-24., 52.13, 2, "Vase"), (14.84, 55.26, 2, "Halle"),
        (54.79, 33.25, 1, "Rosace"), (-52.717, 28.19, 3, "Vase"),
        (-57.636, -27.54, 3, "Loge"), (38.587, 54.83, 2, "Aiguille"),
    ):
        choix(x, z, a, nom, "Vase", jeu=(0., 1.42, -1.42, 3., -3.), d=(0., -1.81))

    # Alternance de jardins, de grandes ombrières et de boutiques basses.
    for x, z, nom in (
        (64.63,-11.46,"Halle"), (77.37,-9.376,"Bosquet"), (88.33,-16.389,"Rosace"),
        (84.275,10.384,"Loge"), (75.026,9.33,"Vase"), (103.644,-12.813,"Bosquet"),
        (118.34,-10.835,"Loge"), (134.583,-12.633,"Rosace"), (129.,11.64,"Halle"),
        (118.745,16.788,"Vase"), (151.9,12.4,"Bosquet"), (163.82,10.842,"Rosace"),
        (178.44,11.38,"Loge"), (82.52, -29., "Fontaine"), (-64.98, 36., "Fontaine"), (160.265,-12.58,"Halle"), (182.92,-11.85,"Bosquet"),
        (201.57,-13.251,"Loge"), (228.,12.013,"Bosquet"), (280.,-33.44,"Loge"),
        (-73.,-11.216,"Rosace"),(-82.,12.824,"Bosquet"),(-94.,-15.15,"Vase"),
        (-109.,11.7,"Loge"),(-127.,-11.27,"Bosquet"),(-137.,13.31,"Rosace"),
    ):
        choix(x, z, 0 if z < 0 else 2, nom, "Repos", "Vase", marge=1.27)

    # Dresser des cyprès au revers de certains îlots et à la naissance des passages.
    for x, z in ((53.71, 21.673), (53.29, -23.17), (-54.73, 36.547), (-51.996, -32.73),
                 (16.337, -53.06), (-6.77, -53.413), (-13.65, 53.37), (25.55, 53.71),
                 (26.325, -58.91), (91., -29.72), (103.86, 22.54), (130.87, -27.13),
                 (138.11, 26.84), (154.13, -21.227), (186.67, 23.561), (201.87, 28.36),
                 (224.11, 19.63), (270.11, -32.51), (233.638, -41.545), (261.57, 24.12),
                 (-79.22, 23.34), (-96., -31.43), (-126.82, 21.76)):
        choix(x, z, 0, "Cypres", marge=.81, d=(0., -1.3, 1.3))
    # À l'arrière seulement, privilégier un seul repère par maille libre.
    rng = Random(6060104)
    for i in range(-3, 6):
        for j in (-1, 0):
            x0, z0 = (i+.5)*plan.PAS, (j+.5)*plan.PAS
            for m in (-1, 1):
                x = x0 + m * 9.2
                n = rng.choice(("Repos","Loge","Bosquet","Vase"))
                choix(x, z0 + (10.3 if j == 0 else -10.), rng.choice((1,3)), n, "Vase", marge=2.61)
    for i in range(-2, 6):
        for z in (-55.2, 55.21):
            x = (i+.5)*plan.PAS
            choix(x, z, 0 if z < 0 else 2, rng.choice(("Bosquet","Rosace","Repos")), "Vase", marge=2.9)
    # À la sortie des loges, hors du carré de 50 m, seuls les accotements
    # de l'axe est-ouest reçoivent une frise. De gros pots marquent l'entrée
    # du quartier. À l'ouest, la diagonale du sentier exclut le côté nord.
    r.occupe[0:1] = [(-43.16, -43.16, 43.16, -8.063),
                     (-43.16, 7.606, 43.16, 43.16),
                     (-25.718, -25.718, 25.718, 25.718)]
    for x, z, a, nom in ((27.714, -6.727, 0, "Vase"), (40.172, -6.749, 0, "Aiguille"),
                         (39.348, 6.413, 2, "Vase"), (-40.896, 6.372, 2, "Vase")):
        choix(x, z, a, nom, jeu=(0.,), d=(0.,), marge=.044)
    # La frise suit les grandes voies en respectant les emprises réservées.
    for a in range(4):
        for s in (-1, 1):
            for i in range(8 if a % 2 == 0 else 12, 80 if a == 0 else 35 if a == 2 else 21):
                u, v = round(cos(a*pi/2)), round(sin(a*pi/2))
                x = (3.6*i+1.8)*u - s*4.74*v
                z = (3.6*i+1.8)*v + s*4.74*u
                choix(x, z, a, "Bord", jeu=(0.,), d=(0.,), marge=.001)
    # Retours des seuils à la sortie de l'auberge. La voie 8 s'infléchit ici.
    for x in (238.314, 245.681):
        for j in range(1, 13):
            choix(x, -3.49 - 3.6 * j, 1, "Bord", jeu=(0.,), d=(0.,), marge=.001)
            choix(x, 3.49 + 3.6 * j, 1, "Bord", jeu=(0.,), d=(0.,), marge=.001)
    teintes = {}
    poses = []
    for nom, x, z, a in r.places:
        j = teintes.get(nom, rng.randrange(VARIANTES[nom]))
        if nom == "Bord":
            j = (abs(round(x/24)) + abs(round(z/24))) % 3
        teintes[nom] = (j + 1) % VARIANTES[nom]
        poses.append((nom, j, x, z, a))
    return poses, couverts
