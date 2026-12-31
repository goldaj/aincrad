"""Premier plateau, poses en mètres du plan V2 et gestes propres à chaque lieu.

Le plan est au centre du disque, x vers l'est et z vers le sud. La conversion
vers le repère du jeu intervient seulement lors de l'écriture des lots.
Les enveloppes de toiture ne tiennent pas lieu d'obstacles : chaque décor
décrit les appuis réellement présents au niveau de la marche.
"""

import csv
import json
from collections import defaultdict
from dataclasses import dataclass, field
from math import atan2, acos, cos, sin, tau, pi, hypot, radians, tan
from pathlib import Path
from random import Random

if __package__:
    from .coulisses_plan import AXES, DEMI_ALLEE, RAYON_SOCLE, TOURELLES, abscisse, porteurs
else:
    from coulisses_plan import AXES, DEMI_ALLEE, RAYON_SOCLE, TOURELLES, abscisse, porteurs

RACINE = Path(__file__).resolve().parents[2]
DONNEES = RACINE / "docs/cartes/001-v2/donnees"
RAYON = 5000.0
CY, CR = 4200.0, 2852.05096  # geographie.cjs
ANGLE = acos((CY - (RAYON**2 + CY**2 - CR**2) / (2 * CY)) / CR)
OFF = (2834.0, -218.0)
# Coins de parcelles extrapolées de la V2 qui empiètent sur les tabliers
# élargis et leurs accès, ou sur le quai. Les dimensions, la variante et l’angle
# restent liés à la pose d'origine. Les translations sont en mètres.
QUAIS = {
    (1669.16, 3360.90): (-8.0, 18.0),  # E10038 · boulevard 04
    (1507.05, 3792.54): (2.0, 2.0),  # E12656 · boulevard 06
    (1524.75, 4439.50): (3.0, -3.0),  # E16726 · boulevard 09
    (1397.18, 4471.87): (-5.0, 2.0),  # E16931
    (1557.17, 4577.69): (2.0, 0.0),  # E17570 · boulevard 10
    (1547.36, 4592.77): (2.0, 18.0),  # E17641
    (1426.51, 4605.89): (0.0, 4.0),  # E17718
    (212, -3102): (-2.0, 0.0),  # E22597 · second passage à l’ouest du pont de Tolbana
}
UN = (1.0, 1.0, 1.0)
BLANC = (1.0, 1.0, 1.0, 1.0)
# Différences de teinte en linéaire apportées par le matériau de chaque lot.
COULEURS = (
    (1.0, 0.974, 0.921, 1.0),
    (0.944, 0.921, 0.873, 1.0),
    (0.898, 0.932, 1.0, 1.0),
    (0.932, 0.811, 0.772, 1.0),
    (0.819, 0.854, 0.792, 1.0),
    (1.0, 0.903, 0.774, 1.0),
    (0.925, 0.886, 0.952, 1.0),
    (0.832, 0.758, 0.697, 1.0),
    BLANC,
)
# Les suffixes diffèrent selon les régions. Le pivot est au pied et au centre
# de l'emprise. Les maisons de fond gardent leur silhouette de toit aux relais.
HABITAT = {
    "Cite": (18.0, 11.6, 12),
    "Rue": (18.0, 11.6, 8),
    "Tol": (14.0, 10.0, 11),
    "Med": (17.0, 11.0, 7),
    "Reze": (19.0, 12.0, 8),
}
# La pente devant la porte est différente dans chaque maison de pierre.
# X de la parcelle, profil, abscisse et altitude locale du seuil, nombre
# de girons. Aucun garde-corps ne clôt le parvis du rebord.
PIERRES = {
    -4055.86: (0, -3.85, -0.317, 2),
    -4037.50: (1, 4.20, -0.209, 2),
    -4087.47: (2, -2.14, 0.219, 2),
    -4050.48: (3, 0.0, 0.509, 2),
    -4104.62: (4, 3.80, 0.614, 1),
    -4082.92: (5, -4.24, 0.548, 1),
    -4102.01: (6, 2.10, -0.39, 3),
    -4136.76: (7, -3.36, 0.153, 2),
}
# (x, z, angle) des chaises et petits sièges du café. Les chaises
# regardent vers -Z en position de référence. Les angles sont en radians.
SIEGES = [
    [(-0.967, -0.977, pi - 0.18), (0.32, -1.137, pi + 0.07), (-0.364, 1.083, 0.12), (1.041, 1.023, -0.271)],
    [(-0.938, 0.063, -1.4), (0.059, 0.998, -0.12), (0.955, -0.116, 1.469), (-0.239, -1.061, pi - 0.09)],
    [(-1.593, 0.021, -1.42), (-0.583, -1.128, pi + 0.221), (0.656, -1.061, pi - 0.169), (0.514, 1.067, -0.376)],
]
# Le signe tourne la façade vers sa cour. Les parcelles de part et d'autre
# du pont sont distribuées une à une, y compris les silhouettes au second rang.
# Les valeurs absolues sont les numéros de patron + 1.
JARDINS = {
    (130, -3154): 8,
    (115, -3133): 6,
    (186, -3163): 2,
    (213, -3156): 3,
    (187, -3136): -7,
    (211, -3125): 10,
    (133, -3098): -2,
    (155, -3092): 8,
    (120, -3077): -3,
    (148, -3070): 11,
    (171, -3080): 1,
    (157, -3055): -6,
    (150, -3030): -7,
    (167, -3030): 2,
    (179, -3053): -10,
    (175, -3005): -1,
    (135, -3004): -4,
    (212, -3102): 9,
    (216, -3031): -1,
    (212, -3010): -6,
    (188, -3018): 3,
    (289, -3135): 2,
    (284, -3114): 6,
    (269, -3100): 5,
    (295, -3095): 10,
    (273, -3072): -4,
    (294, -3063): -11,
    (264, -3054): -3,
    (296, -3037): -8,
    (269, -3025): -7,
    (817, -472): 3,
    (820, -424): -6,
    (798, -448): -1,
    (780, -466): 4,
    (796, -492): 2,
    (784, -404): -5,
    (812, -399): -2,
    (875, -418): -3,
    (857, -484): 7,
    (833, -517): 5,
}
# Limites des rangées de grès en mètres par rapport à chaque porte d'entrée.
# Les paliers sont mesurés. Pas d'extension de dallage sur les pentes naturelles.
SOLS = {
    "Eglise": [(-30.4, -11.2, 11.2), (-15.797, -11.2, 11.2), (-15.796, -21.659, 22.209), (24.714, -21.659, 22.209)],
    "Cypres": [(24.713, -20.992, 20.992), (54.235, -19.226, 19.226), (64.813, -4.722, 4.722)],
    "Passants": [(-23.984, -8.97, 8.69), (20.639, -8.97, 8.69)],
    "Traverse": [(-41.268, -16.31, 1.563), (-8.051, -16.31, 1.563)],
    "CourHaute": [(-8.234, -12.005, 13.919), (8.018, -12.005, 13.919)],
    "Arche": [(-18.751, -12.723, 12.42), (22.94, -12.723, 12.42)],
    "Court0": [
        (-17, -9, -8),
        (-15, -11, 6),
        (-10, -13, 8),
        (-6, -14, 14.4),
        (-2, -13, 14.4),
        (1, -8, 11),
        (7, -8, 10),
        (16, -11, 11),
        (20, -11, 10),
        (21, -4, 4),
    ],
    "Court1": [
        (-13, -17.72, -6),
        (-10, -17.74, -3),
        (-7, -17.76, 3),
        (-4, -17.74, 9),
        (-2, -16.13, 18),
        (4, -16.13, 18),
        (6, -17.72, 7),
        (9, -17.72, 1),
        (14, -17.72, -5),
        (17, -17.72, -10),
        (19, -14, -13),
    ],
    "Court2": [
        (-19, -18, -8),
        (-15, -18, -6),
        (-9, -16, -4),
        (-6, -15, 19),
        (-2, -20, 19),
        (1, -21, 17),
        (5, -18, 8),
        (9, -8, 1),
        (10, -7, -4),
    ],
    "Court3": [(-10, -2, 3), (-7, -5, 7), (0, -9, 8), (6, -3, 6), (8, 2, 4)],
    "Venelle": [
        (-11, -1, 7),
        (-8, -2, 18),
        (-6, -4, 26),
        (-3, -8, 26),
        (0, -18, 16),
        (4, -18, 9),
        (8, -16, 8),
        (11, -13, 6),
        (14, -6, 3),
    ],
}

# Les pavés du pont prolongent les grands carreaux des deux places.
# Les approches conservent la même exclusion de semis jusqu’aux murs des quais.
RANGS_CULEES = {
    "Court0": [
        (-17, -9, -8),
        (-15, -11, 6),
        (-10, -13, 8),
        (-6, -14, 9.85),
        (-2, -13, 9.85),
        (1, -8, 9.67),
        (5, -8, 9.88),
        (7, -8, 10),
        (16, -11, 11),
        (20, -11, 10),
        (21, -4, 4),
    ],
    "Court1": [
        (-13, -17.72, -6),
        (-10, -17.74, -3),
        (-7, -17.76, 3),
        (-4, -17.74, 9),
        (-2, -16.13, 18),
        (-1.05, -16.13, 18),
        (-1.05, -8.13, 18),
        (3.05, -8.13, 18),
        (3.05, -16.13, 18),
        (4, -16.13, 18),
        (6, -17.72, 7),
        (9, -17.72, 1),
        (14, -17.72, -5),
        (17, -17.72, -10),
        (19, -14, -13),
    ],
}


ENSEMBLES = {
    # Un banc à Tolbana ne doit pas charger les maisons de la Cité, ni
    # un fanal de la porte ouest l'ensemble des voûtes du palais.
    "commun": ["Fanal", "Dais", "Banc", "Puits", "PuitsClair"],
    "tour": ["Tour", "Seuil"],
    "ville": [
        "Cite",
        "Rue",
        "Etal",
        "Baril",
        "Chariot",
        "Armes",
        "Occasion",
        "Auberge",
        "Blanc",
        "Echoppe",
        "Clos",
    ],
    "bazar": ["Arche", "Primeurs", "Bannes"],
    "ferrures": ["Passants", "Grilles"],
    "margelle": ["CourHaute", "Traverse", "Frondaison"],
    "enceinte": [
        "Porte",
        "Courtine",
        "Encoche",
        "Bastion",
        "Rampe",
        "Vestibule",
        "Vigie", "Retrait", "FaussePorte", "Talus", "Eperon", "Echauguette",
        "Exedre",
        "Balise",
        "Rose",
        "Lanterneau",
    ],
    # La masse du palais est chargée sur son propre rayon de présence.
    "palais": ["Palais"],
    "monuments": [
        "Parvis",
        "Terrasse",
        "Ajour",
        "AjourEst",
        "AjourOuest",
        "Memorial",
        "Horloge",
        "Torche",
        "Arcade",
        "Voute",
        "Rosace",
        "Corbeille",
        "Porche",
    ],
    # L'église, l'oratoire et la serre sont visibles depuis les rues
    # périphériques, bien avant le dôme et les galeries de la place.
    "rosaces": ["Eglise", "Rosaces"],
    "cypres": ["Cypres"],
    "pension": ["Pension"],
    "verrieres": [
        "Oratoire",
        "Basilique",
        "Pavillon",
        "Serre",
    ],
    "logettes": ["Logette","Saillie"],
    "fontainiers": [
        "TolPignon", "TolBeffroi", "FontaineTilleul", "ToileCarmin",
        "Verger", "LogisTerrasse", "Cantons", "PainChaud", "LogeHaute",
    ],
    "theatre": ["Gradins", "Scene"],
    "vallee": [
        "Tol",
        "Eolienne",
        "Ailes",


        "Fontaine",
        "Table",
        "Grange",
        "Ecurie",
        "Ferme",
        "Enclos",
        "Portique",
        "Quai",
        "Court",
        "Muret",
        "Huche",
        "Abreuvoir",
        "Meule",
        "Roulotte",
        "Bac",
    ],
    "medai": ["Med", "Boutique", "Venelle", "Claie", "Pilastre"],
    "rezeru": ["Reze", "SeuilBois", "MuretSec", "Tombereau", "Treuil", "Etabli", "Buches"],
    "confins": [
        "Soutien",
        "Cabane",
        "Aqueduc",
        "Vestige",
        "Remise",
        "Belvedere",
        "Cadran",
    ],
}


def famille(code):
    return next(nom for nom, types in ENSEMBLES.items() if code.rstrip("0123456789") in types)


def modele(code, lod):
    """Les prototypes lointains se partagent les mêmes grandes silhouettes."""
    souche = code.rstrip("0123456789")
    if souche == "Cite":
        n = int(code[len(souche) :])
        code = souche + str(n if lod == 0 else n % 4)
    return code + "_" + str(lod)


def produits():
    """Liste des maillages à intégrer, identique au contrat du jeu."""
    return sorted({modele(p.nom, niveau) for p in plan() for niveau in range(3)})


@dataclass
class Pose:
    nom: str
    x: float
    z: float
    angle: float = 0.0
    echelle: tuple = UN
    couleur: tuple = BLANC
    # Rayon de présence et hauteur de la pièce pour la sélection des lots.
    rayon: float = 20.0
    haut: float = 22.0
    # Les obstacles sont conservés dans le repère du plan, aux dimensions posées.
    obstacles: list = field(default_factory=list)
    origine: str = ""

    def local(self, u, v):
        sx, _, sz = self.echelle
        c, s = cos(self.angle), sin(self.angle)
        return self.x + sx * u * c - sz * v * s, self.z + sx * u * s + sz * v * c

    def appui(self, x, z, largeur, profondeur, hauteur, angle=0.0, bas=-1.2):
        """Profondeur nulle pour un appui rond, largeur = diamètre."""
        sx, sy, sz = self.echelle
        if angle and abs(sx - sz) > 1e-6:
            raise ValueError(f"{self.nom}: angle sur un appui déformé")
        if not profondeur and abs(sx - sz) > 1e-6:
            raise ValueError(f"{self.nom}: ellipse physique non prévue")
        self.obstacles.append(
            (*self.local(x, z), largeur * sx, profondeur * sz, self.angle + angle, hauteur * sy, bas * sy)
        )
        return self


def _parcelles():
    """Lecture des toitures ordinaires et propres aux trois bourgs hors Horunka."""
    with (DONNEES / "implantations.csv").open(encoding="utf-8-sig") as f:
        for index, ligne in enumerate(csv.reader(f), 0):
            categorie = ligne[0]
            if categorie not in ("toit", "tolbana-maison", "medai-maison"):
                continue
            x, z, largeur, d, a = map(float, ligne[1:6])
            if largeur > 45:
                # Quatre toits des deux basiliques, pavillon et deux arches vides.
                continue
            if (x, z) in [(379, 3009), (311, 3055)]:
                # Deux toits du dessin de la margelle recouvrent le rayon nord-est.
                # Le passage traverse en diagonale un rez-de-chaussée ouvert.
                p = Pose(
                    "Echoppe0" if largeur < 30 else "Echoppe1", x, z, rayon=21, haut=16, origine=f"E{index:05d}"
                )
                for s in (-1, 1):
                    p.appui(s * (largeur * 0.5 - 5), s * 6, 7.8, 3.8, 6.3)
                    p.appui(s * (largeur * 0.5 - 2), s * 2.35, 1.9, 5.3, 6.3)
                yield p
                continue
            code = (
                "Reze"
                if x < -3800
                else "Tol"
                if categorie == "tolbana-maison"
                else "Med"
                if categorie == "medai-maison"
                else "Cite"
            )
            # Le rang E de l'édition ne décide jamais de la variante.
            alea = Random(f"parcelle-001|{code}|{x:.2f}|{z:.2f}")
            w, h, quantite = HABITAT[code]
            # Préserver l'échelle et la teinte initiales des parcelles de Rēzeru.
            style = alea.randrange(5 if code == "Reze" else quantite)
            a = radians(a)
            if code in ("Tol", "Med"):
                lot = JARDINS[x, z]
                style = abs(lot) - 1
                if lot < 0:
                    a += pi
            elif code == "Reze":
                # L'entrée de chaque maison donne vers la ruelle centrale.
                style = PIERRES[x][0]
                if (x + 4072) * -sin(a) + (z - 2726) * cos(a) > 0:
                    a += pi
            elif alea.randrange(2):
                a += pi
            sy = alea.uniform(0.939, 1.12)
            if code == "Cite":
                sy *= alea.uniform(0.972, 1.102)
            dx, dz = QUAIS.get((x, z), (0, 0))
            p = Pose(
                code + str(style),
                x + dx,
                z + dz,
                a,
                (largeur / w, sy, d / h),
                alea.choice(COULEURS),
                hypot(largeur, d) * 0.5 + 1,
                16.0,
                origine=f"E{index:05d}",
            )
            p.appui(0, 0, w - 1.36, h - 1.36, 5.85, bas=-3.0 if code == "Reze" else -1.2)
            if code == "Reze":
                _, porte, seuil, n = PIERRES[x]
                marche = 0.281 * n + 0.203
                p.appui(porte, 5.32 + 0.5 * marche, 2.4, marche, seuil + 0.001, bas=-2.6)
                p.rayon += 2
                p.haut = 19
            if code in ("Tol", "Med"):
                p.rayon += 4
                p.haut = 19
                if p.nom == "Tol4":
                    # Palier d'étage, lisses latérales et rampe continue sous
                    # les 18 marches. La pente même est préparée dans bati.py.
                    p.appui(-7.51, -1.98, 2.38, 4.68, 3.24)
                    p.appui(-8.66, 0.86, 0.143, 10.36, 4.20)
                    p.appui(-7.51, -4.24, 2.34, 0.157, 4.20)
                    p.appui(-6.40, 5.17, 0.145, 1.71, 2.08)
                if p.nom in ("Tol3", "Med3"):
                    p.appui(w * 0.5 - 1.42, h * 0.5 - 1.525, 3.23, 3.19, 7.1)
                if p.nom in ("Tol9", "Med0"):
                    p.appui(-w * 0.207, h * 0.5 - 0.307, 2.46, 0.92, 1.03)
                if p.nom == "Tol0" and (x, z) == (171, -3080):
                    p.nom = "TolPignon"
                if p.nom == "Tol8" and (x, z) == (212, -3102):
                    p.nom = "TolBeffroi"
                    # Petit corps de garde du quai dans le même repère que l'auberge.
                    p.appui(6.874, 9.301, 3.682, 4.37, 7.286)
                    p.rayon = max(p.rayon, 15.2)
                if p.nom == "Tol7":
                    p.appui(-w * 0.5 + 0.488, -2.147, 1.616, 2.776, 7.53)
            yield p


# Têtes de prise et d'émissaire en coordonnées locales du seuil est.
# Abscisse, côté, longueur hors tout, nombre de baies.
VANNES = [(-18.7, -1, 27.6, 3), (17.7, 1, 20.7, 2)]
TAMBOURS = [(-20.0, -16.20, 5.93), (16.6, 16.36, 5.37)]


def enceinte():
    """Trois baies ouvertes. Chaque portion du rempart est coupée au pied de la tour voisine."""
    deb = -ANGLE
    pas = ANGLE * CR / 127
    for angle, facteur in ((-47.6, 1.0), (0.0, 1.62), (39.4, 1.0), (None, 0.0)):
        axe = ANGLE if angle is None else radians(angle)
        fin = axe - 56.0 * facteur / CR
        n = round((fin - deb) * CR / pas)
        demi = (fin - deb) / (2 * n)
        longueur = 2 * CR * sin(demi) + 0.61
        for j in range(n):
            a = deb + (j * 2 + 1) * demi
            code = "Bastion" if j % 6 == 3 else "Courtine"
            if angle == 39.4 and j == n - 1:
                code = "Encoche"
            p = Pose(
                code,
                CR * sin(a),
                CY - CR * cos(a),
                a,
                (longueur / 34, 1.0, 1.0),
                COULEURS[(j * 19 + j // 9) % 3],
                31.0,
                46.0,
            )
            if code == "Encoche":
                p.appui(0, 3.325, 34, 22.65, 21.0, bas=-3.0)
            else:
                p.appui(0, 0, 34, 29.3, 21.0, bas=-3.0)
                p.appui(0, -0.55, 7.9, 36.0, 17.0, bas=-3.0)
            yield p
        if angle is not None:
            code = {-47.6: "Porte0", 0.0: "Porte1", 39.4: "Porte2"}[angle]
            p = Pose(
                code,
                CR * sin(axe),
                CY - CR * cos(axe),
                axe,
                (facteur, 1.24 if not angle else 1.0, facteur),
                BLANC,
                74.0 * facteur,
                86.0,
            )
            for signe in (-1, 1):
                if code == "Porte2" and signe == -1:
                    # Départ tangent du tronçon est. Une seconde voûte,
                    # perpendiculaire à la première, ouvre ce passage dans la pile.
                    p.appui(-43.0, 8.0, 24.0, 0, 39.0, bas=-2.3)
                    p.appui(-31.0, 11.5, 27.0, 20.0, 27.0, bas=-2.3)
                    p.appui(-20.8, 11.0, 5.8, 23.0, 19.0, bas=-2.3)
                    for v in (-17.23, 1.35):
                        p.appui(-27.6, v, 20.48, 3.06, 7.5, bas=-2.3)
                    # Les deux têtes du conduit masquent les pointes obliques
                    # du chenal, jusque derrière le seuil, sans boucher la voie.
                    for u, v, r in TAMBOURS:
                        p.appui(u, v, 2 * r, 0, 4.78, bas=-2.65)
                    for u, s, w, n in VANNES:
                        p.appui(u, s * 22.48, w, 9.3, 4.52, bas=-2.65)
                        for k in range(n + 1):
                            p.appui(u + (k - n * 0.5) * (w - 2.28) / n, s * 27.37, 2.19, 1.66, 4.67, bas=-2.65)
                    continue
                p.appui(signe * 43.0, 0, 38.8, 0, 39.0, bas=-2.3)
                p.appui(signe * 31.0, 0.0, 27.0, 39.0, 27.0, bas=-2.3)
                p.appui(signe * 20.8, 0, 5.8, 46.0, 19.0, bas=-2.3)
            yield p
        deb = axe + 56.0 * facteur / CR
    # Rupture volontaire au rebord de Rēzeru. Le garde-corps du sud ne longe que la promenade.
    for j in range(-18, 19):
        a = j * 7.25 / 4996
        yield Pose("Rampe", 4996 * sin(a), 4996 * cos(a), -a, rayon=4.2, haut=1.6).appui(0, 0, 7.27, 0.33, 1.03)
    # La rue se termine devant la rampe basse, sans masquer le vide sous la main courante.
    for s in (-1, 1):
        for u, v, a, modele_siege in [
            (9.44, 4964.42, 0.84, 0),
            (15.92, 4974.55, 0.405, 1),
            (24.65, 4963.02, 1.43, 1),
        ]:
            p = Pose("Exedre" + str(modele_siege), s * u, v, s * a, rayon=3.7, haut=1.9)
            for i in (-1, 0, 1):
                p.appui(i * 1.593, 0.158 * i * i, 1.646, 0.9, 1.116, i * 0.212)
            yield p
        yield Pose("Balise", s * 5.82, 4990.42, s * 0.126, rayon=1.7, haut=1.7).appui(0, 0, 1.56, 0, 1.12)
        for u, v, a in [(21.74, 4948.38, 1.04), (8.58, 4978.37, 0.245)]:
            yield Pose("Lanterneau", s * u, v, s * a, rayon=2.7, haut=6.56).appui(0, 0, 1.46, 0, 5.9)
    yield Pose("Rose", 0, 4971, rayon=5.71, haut=0.06)


def biseau_portique(signe):
    """Profil commun à la bordure de pierre et au volume parcouru depuis la rue.

    La première arête entre de 11 cm dans le seuil horizontal.
    Les extrémités suivent les coupes rayonnantes des deux galeries.
    """
    for surplus, hauteur in ((-.111, .1499), (0., .1499), (.734, -.069), (.734, -.487), (-.111, -.487)):
        for z in (-11.921, 14.181):
            yield signe * ((217. - z) * tan(pi / 100) + surplus), hauteur, z


# Demi-écartement des deux appuis côté place devant le dôme de Fer Noir.
AXE_AIGUILLE = 41.68
PIED_STELE = 3.54  # axe local des deux pinacles sur la deuxième marche


def citadins():
    """Rythme de la place, venelles, marché et monuments du plan."""
    palais = (
        Pose("Palais", 0, 2887, rayon=215, haut=89.55)
        .appui(0, -14, 304, 210, 26)
        .appui(0, 45.5, 326, 89, 23)
        .appui(0, 92.435, 29.956, 5.082, 24)
        .appui(0, 156.82, 12.06, 5.194, 3.54)
    )
    for s in (-1, 1):
        for x, z, r in [(106, -76, 45), (124, 62, 47), (88, 93, 22), (145, 90, 17.245)]:
            palais.appui(s * x, z, 2 * r, 0, 26)
        palais.appui(s * 19.162, 134.478, 16.68, 0, 20)
        # La galerie est ouverte jusqu'à la double porte. La balustrade
        # marque la limite des deux files de colonnes.
        palais.appui(s * 25.636, 106, 21.73, 51, 24)
        palais.appui(s * 11.077, 112.24, 7.571, 34.93, 1.352)
        palais.appui(s * 13.135, 134.275, 11.31, 9.47, 19.65)
        palais.appui(s * 7.933, 139.366, 1.434, 0, 19.55)
        palais.appui(s * AXE_AIGUILLE, 141.54, 12.62, 0, 29)
        for x,z,w in ((19.284,145.78,4.59),(19.32,152.26,4.136),
                      (19.488,161.412,3.376),(19.112,166.137,4.966)):
            palais.appui(s*x,z,w,0,20)
    yield palais
    yield Pose("Horloge", 0, 3280, rayon=20, haut=84).appui(0, 0, 21.3, 21.3, 42.0)
    # La file méridionale longe le bord extérieur des plates-bandes.
    for s in (-1, 1):
        for deg in (17.04, 35.681, 54.79):
            a=s*radians(deg)
            yield Pose("Torche", 151.61*sin(a), 3280+151.61*cos(a), pi-a,
                       echelle=(1.376,1.568,1.376), rayon=5.03, haut=53.72).appui(
                0,0,4.552,0,29)
    # Le socle gravé est en retrait de la seconde ligne de plantations.
    memorial = Pose("Memorial", 22.24, 3163.86, -.591, rayon=7.1, haut=14.75)
    memorial.appui(0, -1.767, 3.461, 3.004, 12.89)
    for s in (-1, 1):
        memorial.appui(s * 2.504, PIED_STELE, .508, .51, 2.846)
        memorial.appui(s * 2.504, -2.656, .50, .49, 2.536)
    yield memorial
    # Les grandes voies interrompent les travées du portique en hémicycle.
    axes = [
        atan2(4200 - CR * cos(radians(a)) - 3280, CR * sin(radians(a)))
        for a in (-77, -47.6, -22, 18, 39.4, 64, 80)
    ]
    axes += [
        atan2(z - 3280, x)
        for x, z in [
            (2400, 4386),
            (1640, 4724),
            (750, 4943),
            (0, 5000),
            (-840, 4930),
            (-1990, 4590),
            (-2620, 4260),
            (-120, 3120),
            (120, 3120),
            (0, 3040),
        ]
    ]
    traves = []
    for j in range(100):
        a = tau * (j + 0.5) / 100
        if any(cos(a - u) > cos(0.116 if i in (1, 4, 10, 14, 15) else 0.078) for i, u in enumerate(axes)):
            continue
        # Quatre travées libres de plus devant les alignements du marché.
        if 21 <= j <= 28:
            continue
        traves.append(j)
    # Les arcades se rejoignent en hauteur sans rétrécir les voies.
    # L'échancrure du palais et celle du jardin restent à ciel ouvert.
    # Le chemin de ronde monte au droit des deux arcs rampants. Le
    # portique du palais conserve sa hauteur, le front du lac s'élève.
    def elevation(indice):
        return 1.618 if indice % 100 >= 92 or indice % 100 < 55 else 1.

    for a, b in zip(traves,traves[1:]+[traves[0]+100]):
        interruption = b-a-1
        if not interruption or a in (20, 73):
            continue
        angle = pi*(a+b+1)/100
        rive = "Est" if a == 87 else "Ouest" if a == 54 else ""
        sy = 1. if rive else elevation(a)
        if bool(rive) != (elevation(a) != elevation(b)):
            raise ValueError(f"Vérifier la montée entre les travées {a} et {b}")
        yield Pose("Ajour"+rive+str(interruption),217*cos(angle),3280+217*sin(angle),
                   angle+pi/2, echelle=(1.,sy,1.), rayon=16.+interruption*7.31,
                   haut=32.*max(elevation(a),elevation(b)))
    for j in traves:
        a = tau * (j + 0.5) / 100
        limite = int((j - 1) % 100 not in traves) + 2 * int((j + 1) % 100 not in traves)
        # La paroi en retrait se termine aux deux voies. À l’est, son
        # retour laisse l’accès de la galerie derrière le gros pilier.
        nom = ("Parvis" if j in (73, 76) else "Terrasse" if 67 <= j <= 80
               else "Voute" if j % 8 == 1 else "Arcade")
        p = Pose(
            nom + str(limite),
            217 * cos(a),
            3280 + 217 * sin(a),
            a + pi / 2,
            rayon=19.0,
            haut=31.5*elevation(j),
            echelle=(1., elevation(j), 1.),
        )
        for k in (-1, 1):
            p.appui(0, 12.1 * k, (4.471 if k < 0 else 4.342) if j in (73, 76) else 2.938, 0, 17)
            if j in (73, 76):
                continue
            for s in (-1, 1):
                if limite & (1 if s < 0 else 2):
                    p.appui(5.246 * s, 12.1 * k, 2.079, 0, 17)
        if nom == "Terrasse":
            p.appui(0, -12.141, 14.394, 1.275, 12)
            p.appui(0, 2.908, 2.927, 0, 13.42)
            if limite & 2:
                p.appui(5.246, 5.761, 1.606, 12.678, 12.5)
        if nom == "Parvis":
            p.appui(-3.13 if j == 73 else 3.13, -12.141, 8.115, 1.275, 12)
            p.appui((-.398 if j == 73 else .398), 2.908, 4.471, 0, 12)
            p.appui(-1.122 if j == 73 else 1.122, 6.712, 1.528, 11.221, 12)
        yield p
    for j in range(12):
        for k in range(4):
            a = j * pi / 6 + 0.13 + 0.08 * k
            if any(cos(a - u) > cos(0.108) for u in axes):
                continue
            yield Pose("Blanc", 110 * cos(a), 3280 + 110 * sin(a), a + pi / 2, rayon=4.0, haut=1.8).appui(
                0, 0, 4.6, 0.79, 0.93
            )
    for x, z, a in [(-485, 2800, 0.12), (548, 3370, -0.08)]:
        p = Pose("Basilique", x, z, a, rayon=90.0, haut=71.0)
        p.appui(0, 0, 45, 119, 24).appui(0, -18, 91, 27, 19)
        for k in (-1, 1):
            p.appui(k * 29, 44, 22.0, 0, 39.0)
        yield p
    from eglise_plan import poses as accueil

    yield from accueil(Pose)
    yield Pose("Oratoire", -400, 3179, rayon=33, haut=30).appui(0, 0, 26, 52, 16)
    yield Pose("Auberge", -139, 3506, rayon=31, haut=20).appui(0, 0, 46.6, 20.6, 10.0)
    yield Pose("Occasion", 1095, 3613, pi / 2, rayon=26, haut=16).appui(0, 0, 42.6, 15.6, 8.0)
    yield Pose("Armes", -202, 3621, rayon=21, haut=15).appui(0, 0, 29.6, 14.6, 7.0)
    from venelles_plan import lieux

    yield from lieux(Pose)
    yield Pose("PuitsClair", 345, 3021, rayon=7, haut=3).appui(0, 0, 10.814, 0, 0.716)
    # L'anse (810, 2290), ses deux passerelles et son bassin sont
    # portés ensemble par le lot des ouvrages. Pas de second puits ici.
    # Quatre murets avec une brèche libre dans le côté est.
    for x, z, w, a in [
        (-516.5, 3116, 83, 0),
        (-522, 3190, 72, 0),
        (-558, 3153, 74, pi / 2),
        (-475, 3131.5, 31, pi / 2),
        (-475, 3177, 26, pi / 2),
    ]:
        yield Pose("Clos", x, z, a, (w / 20, 1, 1), rayon=w * 0.5 + 2, haut=4).appui(0, 0, 20, 0.72, 3.55)
    for signe in (-1, 1):
        for i in range(21):
            z = 3543 + i * 13.5
            if signe > 0 and 3714.0 < z < 3768.0:
                continue
            if abs(z - 3579) < 10 or abs(z - 3621) < 12 or abs(z - 3696) < 6:
                continue
            p = Pose(
                "Etal" + str((i + signe) % 4),
                signe * (38 + sin(i * 4.32)),
                z,
                signe * pi / 2,
                couleur=COULEURS[(i + signe) % len(COULEURS)],
                rayon=7,
                haut=5,
            )
            yield p.appui(0, 0, 8.6, 4.2, 2.4)
        for i in range(5):
            yield Pose(
                "Baril" + (str(i) if i else ""), signe * 31, 3678 + i * 2.35, i * 0.774, couleur=COULEURS[i + 1], rayon=1, haut=2
            ).appui(0, 0, 1.2, 0, 1.04)
    yield Pose("Chariot", 119, 3693, 0.45, rayon=5, haut=3).appui(0, 0, 5.9, 3.15, 2.0)
    yield Pose("Banc", -330, 3539, 0.02, rayon=3, haut=1.6).appui(0, 0, 4, 0.65, 1.1)
    yield Pose("Blanc", -250, 4728, pi, rayon=3, haut=1.6).appui(0, 0, 4.6, 0.79, 0.93)
    for s in (-1, 1):
        for j in range(1, 16, 2):
            yield Pose("Blanc", 23 * s, 4381 + j * 27, s * pi / 2, rayon=3, haut=1.6).appui(
                0, 0, 4.6, 0.79, 0.93
            )
    from halle_plan import passage

    yield from passage(Pose)
    p = Pose("Vestibule", 0, 4350, rayon=70, haut=28)
    for s in (-1, 1):
        p.appui(s * 49, 0, 17.89, 0, 14)
    yield p
    p = Pose("Pavillon", -140, 4061, rayon=29, haut=34)
    for j in range(-2, 3):
        for s in (-1, 1):
            p.appui(j * 8, s * 8, 1.05, 0, 8.5)
    yield p
    yield Pose("Serre", 360, 4350, 0.18, rayon=26, haut=17).appui(0, 0, 35, 17, 8)


def mobilier(poses):
    """Aménager les abords de la place et les axes d'entrée de ville.

    La répartition s'appuie sur les rayons du dessin et les courbures V2.
    Une réserve de place autour de chaque tronc, maison, banc et jonction
    est calculée avant d'ajouter un luminaire sur une rive de boulevard.
    """
    trac = json.loads((DONNEES / "traces.json").read_text(encoding="utf-8"))
    cases = defaultdict(list)

    def reserver(x, z, r):
        for i in range(int((x - r) // 32), int((x + r) // 32) + 1):
            for j in range(int((z - r) // 32), int((z + r) // 32) + 1):
                cases[i, j].append((x, z, r))

    def ouvert(x, z, r):
        return all(
            (a - x) ** 2 + (b - z) ** 2 >= (rayon + r) ** 2 for a, b, rayon in cases[int(x // 32), int(z // 32)]
        )

    for p in poses:
        if p.z < 1200:
            continue
        for x, z, w, d, a, _, _ in p.obstacles:
            reserver(x, z, hypot(w, d) * 0.51 + 3.32)
    with (DONNEES / "implantations.csv").open(encoding="utf-8-sig") as f:
        for r in csv.reader(f):
            if r[0] == "arbre":
                reserver(float(r[1]), float(r[2]), float(r[3]) * 0.384 + 3.968)
    for x, z, a, w in trac["ponts"]:
        reserver(x, z, w * 0.5 + 19)
    # Les anneaux courbes du dessin permettent d'éviter les croisements.
    for voie in trac["rues"][:6]:
        for point in voie["d"].split("L")[::2]:
            x, z = map(float, point.strip(" MZ").split())
            reserver(x, z, voie["width"] * 0.5 + 7)
    yield Pose("Rosace", 0, 3280, rayon=98, haut=1.0)
    yield Pose("Porche", 0, 3044, rayon=37, haut=1.0)
    axes = []
    for voie in trac["rues"][6:19]:
        x, z = map(float, voie["d"].split("L")[1].split())
        axes.append(atan2(z - 3280, x))
    axes.extend([atan2(-160, -120), atan2(-160, 120), pi / 2, -pi / 2])
    for r, n, nom, limite in [
        (55, 12, "Dais", 0.125),
        (90, 32, "Corbeille", 0.125),
        (173, 48, "Fanal0", 0.075),
    ]:
        for i in range(n):
            a = tau * (i + 0.5) / n
            if any(cos(a - u) > cos(limite) for u in axes):
                continue
            x, z = r * cos(a), 3280 + r * sin(a)
            if not ouvert(x, z, 5):
                continue
            p = Pose(nom, x, z, a + pi / 2, rayon=6, haut=11)
            if nom == "Dais":
                p.appui(0, 0, 2.52, 0, 9.12)
            elif nom == "Corbeille":
                p.appui(0, 0, 7.128, 2.432, 1.219)
            else:
                p.appui(0, 0, 1.013, 0, 5.25)
            yield p
            reserver(x, z, 8)
    # L'accès au portail depuis la prairie du palais reste libre.
    for s in (-1, 1):
        for z in (3027, 3040, 3052):
            yield Pose("Fanal3", s * 19.7, z, s * pi * 0.5, rayon=3, haut=8).appui(0, 0, 1.013, 0, 5.25)
    # Le rythme s'interrompt au droit des arbres et des intersections.
    for i, angle in [(7, axes[1]), (10, axes[4])]:
        points = []
        for j in range(72):
            r = 278.0 + j * 28.178 + 3.632 * sin(j * 0.7854)
            if i == 10 and r > 2030:
                break
            points.append((r * cos(angle), 3280 + r * sin(angle), angle, 13.191))
        for j, (x, z, a, d) in enumerate(points):
            for s in (-1, 1):
                xx, zz = x - s * d * sin(a), z + s * d * cos(a)
                if ouvert(xx, zz, 3.8):
                    # Les deux rives se répondent, même là où un tronc ou un
                    # croisement interrompt une moitié de la paire.
                    nom = (
                        "Dais" if j % 12 == 1 else "Fanal2" if j % 4 == 3 else "Fanal1" if i == 7 else "Fanal0"
                    )
                    p = Pose(nom, xx, zz, a + (pi if s > 0 else 0), rayon=4, haut=11)
                    yield p.appui(0, 0, 2.52 if nom == "Dais" else 1.013, 0, 5.25)
                    reserver(xx, zz, 7)
    for x, z0, n, d in [
        (0, 1440, 18, 12.77),
        (-268, 2446, 15, 12.61),
        (268, 2442, 15, 11.67),
        (0, 3533, 9, 23.41),
        (0, 4388, 16, 19.132),
    ]:
        for i in range(n):
            z = z0 + 31.48 * i + 3.368 * sin(i * 1.633)
            if abs(z - 2660) < 17 or abs(z - 3578) < 7 or abs(z - 3621) < 10:
                continue
            for s in (-1, 1):
                if ouvert(x + s * d, z, 3.8):
                    profil = 2 if i % 4 == 2 else 1 if x else 0 if z < 3200 else 3
                    yield Pose("Fanal" + str(profil), x + s * d, z, s * pi / 2, rayon=3, haut=7).appui(
                        0, 0, 1.013, 0, 5.25
                    )
                    reserver(x + s * d, z, 7)


# Scène de Tolbana. Axes locaux vers les coulisses (+Z) et la cour (+X).
SCENE = 0.747
RIVE = -0.594
PASSAGE = 1.03
ACCÈS = ((RIVE - 0.413, 0.917), (6.724, 4.694))
LIMITE = 9.63
# Retour de la scène, encastré dans le mur sud de l’atelier.
COIN_SCENE = (-8.228, 0.254)
LINTEAU = 2.92
LOGE = 10.731
PORTE = 0.708
# Des hauteurs indépendantes des divisions d'arc et des allées.
RANGS = 14
PAS_GRADIN = 2
HAUT_COLONNADE = 4.32


def hauteur_degre(voie):
    return HAUT_COLONNADE / (RANGS * (PAS_GRADIN if voie else 1))


LISIERE = pi * .4224


def tribune_laterale():
    """Terrasse et retour des bancs en éventail au-dessus de la loge.

    L'entrée sous voûte a besoin de 2,71 m libres. Au lieu d'une joue verticale
    contre les derniers bancs, décaler les assises d'un rang par travée jusqu'à
    la clé. Les mêmes polygones servent à la sculpture, à la marche et au plan.
    """
    from math import acos

    def dalle(a, b, ri, re, glisse=0.):
        points = []
        for t, r in ((a, ri), (a, re), (b, re-glisse), (b, ri-glisse)):
            if glisse:
                r = round(min(21.12, max(12.42, r)), 8)
            pt = (abscisse(t, r), -r*cos(t))
            if not points or pt != points[-1]:
                points.append(pt)
        if points[0] == points[-1]:
            points.pop()
        return points

    def hauteur(rang):
        return min(rang, RANGS)*hauteur_degre(False) + max(0, rang-RANGS)*.158

    for k in range(5):
        a = 1.493 + k * .044
        yield dalle(a, a+.044, 8.084, 12.42), 2.71, 3.361
    largeur = 12.18/RANGS
    # Raccord à tangente continue, échantillonné aux changements de rang.
    # Placer les subdivisions dans le sens du rayon conserve un bord complet
    # sur chaque triangle d'extrémité, même au sommet du virage.
    for k in range(18):
        a = LISIERE+(1.493-LISIERE)*acos(1-k/9)/pi
        b = LISIERE+(1.493-LISIERE)*acos(1-(k+1)/9)/pi
        for j in range(4, RANGS+1):
            ri = 8.94+largeur*(j-k%3/3)
            yield dalle(a, b, ri, ri+largeur, largeur/3), -.18, hauteur(j+k//3+1)
    for j in range(4, RANGS):
        ri = 8.94+largeur*j
        re = ri+largeur
        haut = hauteur(j+7)
        if ri>18.47:
            yield dalle(1.493, pi*.5, ri, re), -.18, haut
            continue
        for k in range(5):
            a = 1.493 + k * .044
            yield dalle(a, a+.044, ri, re), 2.71, haut


def degres():
    """Anneaux de pierre des gradins, en commun entre Blender et les collisions.

    Les cinq escaliers font chacun 1,14 m au premier giron. Deux marches de
    15,43 cm rattrapent un rang de sièges. Le sommet reste une galerie libre.
    """
    a = -pi / 2
    # Les vomitoires, l’axe d’entrée et les décrochements entre les sièges
    # donnent les cinq axes. Les deux demi-couronnes sont asymétriques.
    bornes = [t * pi / 180 - DEMI_ALLEE for t in AXES] + [LISIERE]
    galerie = 0
    for i in range(29):
        voie = i % 6 == 2
        if voie:
            b = a + 2 * DEMI_ALLEE
            galerie += 1
        else:
            restant = (galerie * 6 + 2 if galerie < 5 else 29) - i
            b = a + (bornes[galerie] - a) / restant
        n = RANGS * PAS_GRADIN if voie else RANGS
        for j in range(n):
            ri = 8.94 + 12.18 * j / n
            re = 8.94 + 12.18 * (j + 1) / n
            h = HAUT_COLONNADE * (j + 1) / n
            yield ri, re, h, a, b, i, j, voie
        a = b


def bourgs():
    """Deux noyaux de Tolbana, ferme, Medai et Rēzeru."""
    p = Pose("Portique", 200, -3177, rayon=26, haut=17)
    for s in (-1, 1):
        p.appui(7 * s, 0, 7.2, 0, 8).appui(15 * s, 0, 16, 2.4, 3.5)
    yield p
    for i, (x, z, r, a) in enumerate(
        [(177, -3105, 6.7, 0.67), (262, -3138, 5.9, 0.13), (123, -3036, 6.4, 0.51)]
    ):
        p = Pose("Eolienne" + str(i), x, z, a, (r / 6.7,) * 3, rayon=20, haut=35)
        p.appui(0, 0, 12.85, 0, 18)
        yield p
    # La rue menant à la tour passe entre ces deux fronts de maisons.
    # Trois vitrines ouvertes sur le fournil et le retour étroit d'une réserve.
    pain = Pose("PainChaud", 173.15, -3100.026, rayon=8, haut=7.68)
    pain.appui(0, 0, 8.44, 5.156, 6.22)
    pain.appui(5.41, 1.698, 2.38, 1.921, 6.06)
    yield pain
    # La baie bleue fait face à la place, à plus d'un mètre du cadre ouest de l'auberge.
    yield Pose("LogisTerrasse", 190.1, -3101, rayon=12, haut=12).appui(1.3185, 0, 16.431, 7.71, 7.6)
    yield Pose("LogeHaute", 200, -3125, rayon=17, haut=18)
    yield Pose("Cantons", 190, -3125, rayon=13, haut=18).appui(0, 0, 13.8, 8.6, 11)
    yield Pose("Cantons", 177.9, -3117.35, -.115, (.717, .896, .762), rayon=10, haut=16).appui(0, 0, 13.8, 8.6, 11)
    from gazon_tilleul import BORD_DROIT, BUIS, CAISSE

    jardin = Pose("Verger", 204, -3073, rayon=41, haut=17)
    jardin.appui(BORD_DROIT[0]-204, BORD_DROIT[1]+3073, 1.224, .743, .979)
    jardin.appui(CAISSE[0]-204, CAISSE[1]+3073, .638, .619, .614, .227)
    for x, z, h, r in BUIS:
        if h >= 1.0:
            jardin.appui(x-204, z+3073, r*1.52, 0, h*.884)
    yield jardin
    yield Pose("FontaineTilleul", 204, -3073, rayon=5.0, haut=6.9).appui(0, 0, 8.35, 0, 1.2)
    yield Pose("Fontaine", 149, -3102, 0.0, (0.63,) * 3, rayon=3.0, haut=4.0).appui(0, 0, 8.35, 0, 1.2)
    yield Pose("Banc", 214.22, -3062.3, pi / 2, rayon=3.0, haut=1.4).appui(0, 0, 4, 0.65, 1.1)
    for k, (x, z, a) in enumerate(
        [(193.836, -3058.511, .221), (210.94, -3064.02, .613), (211.4, -3059.88, -.212)]
    ):
        if k == 0:
            yield Pose("ToileCarmin", x, z, a, (1.749, 1., 1.), rayon=3.79, haut=1.36).appui(0, 0, 4.12, 1.18, 1.045)
            continue
        p = Pose("Table" + str(k), x, z, a, rayon=3.2, haut=3.75)
        p.appui(0, 0, (3.023, 1.526, 2.454)[k], (1.278, 0, 1.339)[k], 1.017)
        for u, v, angle in SIEGES[k]:
            p.appui(u, v, 0.529, 0.493, 0.878, angle)
        yield p
    # Enveloppe pour les végétaux et contrôles de passage extérieurs. Le jeu
    # emploie la géométrie des degrés, et non ce raccourci de plan.
    p = Pose("Gradins", 152, -3129, -0.08, rayon=23, haut=11)
    for j in range(20):
        a = (j + 0.5) * pi / 20 - pi * 0.5
        p.appui(15 * sin(a), -15 * cos(a), 2.55, 12.3, 4.4, a)
    yield p
    p = Pose("Scene", 152, -3129, -0.08, rayon=24, haut=14)
    # La route d'arrivée passe au travers du mur puis descend devant la scène.
    for a, b in ((COIN_SCENE[0], -1.105), (1.291, 6.93)):
        p.appui((a + b) / 2, 4.52, b - a, 1.49, 8.36)
    # Le linteau au-dessus de la baie et la scène surélevée sont portés
    # par les triangles de marches(), avec les girons de l'hémicycle.
    for x, z, _ in TOURELLES:
        p.appui(x, z, 2 * RAYON_SOCLE, 0, 7.61)
    porteurs(p)
    for a, b, z, h in ((6.861, LOGE-PORTE, .725, 6.3), (LOGE+PORTE, 14.11, .725, 6.3)):
        p.appui((a + b) / 2, (5.27 + z) / 2, b - a, 5.27 - z, h)
    for s in (-1, 1):
        p.appui(LOGE + s * (1.616+PORTE)/2, -.077, 1.616-PORTE, 1.59, 3.426)
    p.appui(1.195, 8.944, 9.018, .741, 3.56)
    p.appui(16.34, .94, 4.472, 4.652, 3.686)
    p.appui(16.34, 3.824, 3.764, 1.113, .728)
    p.appui(-7.71, 2.01, .82, 3.891, 6.03, -.391)
    yield p
    ferme = Pose("Ferme", 429, -3117, rayon=18, haut=16).appui(0, 0, 24.6, 13.6, 7.5)
    for i in (-1, 1):
        ferme.appui(i * 9.784, 9.19, 0.25, 0.25, 3.55)
        ferme.appui(i * 2.613, 9.19, 0.25, 0.25, 3.55)
    yield ferme
    ecurie = Pose("Ecurie", 407, -3086, pi / 2, rayon=14, haut=9).appui(0, 0, 17.6, 8.6, 4)
    for k in range(-2, 3):
        ecurie.appui(k * 4.161, 7.212, 0.23, 0.23, 3.42)
    yield ecurie
    grange = Pose("Grange", 408, -3127, 0.02, rayon=13, haut=11).appui(0, 0, 14.6, 7.6, 5)
    for i in (-1, 1):
        grange.appui(i * 6.341, 6.897, 0.286, 0.28, 4.23)
    yield grange
    for i in range(8):
        yield Pose("Enclos", 413.75 + 11.5 * i, -3066, rayon=7, haut=2).appui(0, 0, 11.5, 0.18, 1.15)
    yield (
        Pose("Boutique", 849, -459, rayon=13, haut=14)
        .appui(0, 0, 14.6, 7.6, 7)
        .appui(-4.714, 4.343, 4.129, 1.024, 1.248)
        .appui(4.713, 4.394, 3.71, 1.075, 1.334)
    )
    yield Pose("Puits", 819, -446, 0.0, (0.64,) * 3, rayon=5, haut=3).appui(0, 0, 10.6, 0, 1.3)
    a = pi * 0.5 - 0.59
    p = Pose("SeuilBois", -4845 * cos(0.59), 4845 * sin(0.59), a, rayon=12, haut=10)
    p.appui(7, 0, 1.6, 2.8, 5.8).appui(-7, 0, 1.6, 2.8, 5.8)
    yield p
    yield from venelle()


def venelle():
    """Petits fronts interrompus, le long de la pente nue de Rēzeru."""

    def lieu(code, r, s, a):
        x, z = -r * cos(0.59) + s * sin(0.59), r * sin(0.59) + s * cos(0.59)
        return Pose(code, x, z, pi / 2 - 0.59 + a, rayon=3.65, haut=4.8)

    # Les joints suivent la pente du terrain, les travées s'arrêtent aux
    # venelles. Le dernier dégagement et la sortie au vide restent ouverts.
    for r, s, angle, profils in [
        (4852.4, -5.762, -0.092, (2, 0)),
        (4861.78, -4.854, -0.047, (1, 0, 2)),
        (4874.33, -5.062, 0.081, (3, 0)),
        (4859.65, 5.588, 0.064, (2, 1, 1)),
        (4872.72, 4.237, -0.043, (0, 3)),
        (4914.06, -4.588, -0.088, (2, 0, 0)),
        (4926.43, -3.882, -0.03, (1, 3, 0)),
        (4918.39, 4.495, 0.056, (2, 0, 3, 1)),
        (4934.71, 3.825, -0.023, (0, 2)),
    ]:
        for i, k in enumerate(profils):
            d = i * 3.27
            p = lieu("MuretSec" + str(k), r + d * cos(angle), s - d * sin(angle), pi / 2 + angle)
            p.appui(0, 0, 3.29, 0.633, [0.923, 1.083, 0.886, 0.672][k], bas=-0.787)
            if k == 2:
                p.appui(-1.236, 0, 0.512, 0.571, 2.967, bas=-0.711)
            yield p

    for r, s, t in [(4854.66, 6.69, 0.794), (4905.64, -11.63, 0.197)]:
        yield (
            lieu("Tombereau", r, s, t).appui(-0.279, 0, 2.644, 2.109, 1.547).appui(1.686, 0, 1.38, 1.36, 0.812)
        )
    yield lieu("Treuil", 4897.82, 10.664, -0.278).appui(0, 0, 3.655, 0, 3.77)
    for r, s, t in [(4879.87, 6.81, 1.721), (4896.74, -17.29, -1.423), (4926.348, -8.213, -0.928)]:
        yield lieu("Etabli", r, s, t).appui(-0.127, 0, 3.376, 1.572, 1.244)
    for r, s, t in [
        (4871.02, -5.623, -1.458),
        (4885.87, -14.116, 0.333),
        (4907.836, 17.119, 1.011),
        (4933.877, 7.281, -0.128),
        (4966.59, 13.421, 1.367),
        (4964.427, -10.542, -0.281),
    ]:
        yield lieu("Buches", r, s, t).appui(0, 0, 2.737, 1.285, 1.326)


def abords():
    """Les cours suivent les plateaux du sol à 13,40 m et 12,30 m. Les
    murets préservent les virages, les accès aux puits et les seuils."""
    for i, x, z, r in [(0, 203, -3079, 29), (1, 279, -3084, 25), (2, 421, -3104, 27), (3, 150, -3101, 14)]:
        yield Pose("Court" + str(i), x, z, rayon=r, haut=0.19)
    yield Pose("Venelle", 829, -448, rayon=27, haut=0.17)

    def mur(nom, x, z, u, v, haut=1.124):
        long = hypot(u - x, v - z)
        p = Pose(
            nom,
            (x + u) * 0.5,
            (z + v) * 0.5,
            atan2(v - z, u - x),
            (long / 8.0, 1.0, 1.0),
            rayon=long * 0.5 + 2,
            haut=4,
        )
        return p.appui(0, 0, 8.0, 0.63, haut, bas=-2.64)

    for rive, x in [(1, 219.87), (-1, 259.31)]:
        for cote in (-1, 1):
            zb = -3083 + 3.718 * cote
            # Murets en retour et massif de la lanterne d'entrée.
            tete = 217.67 if rive == 1 else 262.349
            yield mur("Quai1", tete, zb, x, zb + 1.092 * cote)
            yield Pose("Quai2", tete, zb, rayon=2, haut=5).appui(0, 0, 1.055, 0, 3.46, bas=-2.17)
            debut = zb + 1.092 * cote
            for i in range(3):
                fin = debut + cote * 6.34
                a, b = (debut, fin) if rive == cote else (fin, debut)
                yield mur("Quai0" if i != 1 else "Quai3", x, a, x, b)
                debut = fin
    for x, z, u, v, style in [
        # Deux retours bas en bord de rue. Faces dégagées aux trois porches.
        (203.82, -3109.26, 209.56, -3109.26, 1),
        (209.56, -3109.26, 209.56, -3111.13, 0),
        (184.21, -3094.24, 187.85, -3094.24, 1),
        (187.85, -3094.24, 187.86, -3090.19, 0),
        (173.56, -3072.79, 173.56, -3063.19, 1),
        (215.25, -3075, 215.57, -3065.9, 0),
        (215.57, -3065.9, 216.76, -3055.9, 1),
        (267.91, -3087.35, 276.15, -3088.93, 0),
        (276.15, -3088.93, 280.78, -3094.52, 1),
        (280.12, -3078.1, 287.3, -3077.12, 1),
        (287.3, -3077.12, 287.41, -3071.33, 0),
        (279.3, -3056.1, 279.19, -3047.7, 1),
        (279.19, -3047.7, 271.74, -3046.29, 0),
        (402.81, -3110.5, 395.82, -3109.85, 0),
        (395.82, -3109.85, 395.34, -3119.46, 1),
        (445, -3092.9, 444.81, -3102.5, 1),
        (444.81, -3102.5, 444.29, -3111.54, 0),
    ]:
        yield mur("Muret" + str(style), x, z, u, v, 1.015)
    for x, z, u, v in [
        (836.54, -456.8, 837.6, -464.6),
        (837.6, -464.6, 842.1, -467.65),
        (855.5, -449.67, 847.3, -447.6),
        (847.3, -447.6, 844.1, -442.3),
        (819.5, -457.9, 811.6, -460),
        (811.6, -460, 807.85, -467.91),
        (819.45, -434.86, 811.1, -435.34),
        (811.1, -435.34, 805.55, -439.75),
    ]:
        yield mur("Claie", x, z, u, v, 1.217)
    for x, z, k in [(836.54, -456.8, 1), (855.5, -449.67, -1), (819.5, -457.9, 1), (819.45, -434.86, 1)]:
        yield Pose("Pilastre", x, z, k * pi / 2, rayon=2, haut=5).appui(0, 0, 0.785, 0.785, 2.77)
    for x, z, a in [
        (207.379, -3110.768, 0.163),
        (286.04, -3075.1, -0.28),
        (412, -3121.43, 0.22),
        (437.68, -3108.79, -0.08),
        (419.29, -3108.91, 0.15),
    ]:
        yield Pose("Huche", x, z, a, rayon=3, haut=2.4).appui(0, 0, 2.78, 1.631, 1.342)
    for x, z, a in [(265.37, -3071.89, pi / 2), (186.982, -3091.983, pi / 2), (214.28, -3065.97, pi / 2)]:
        yield Pose("Bac", x, z, a, rayon=3, haut=2).appui(0, 0, 3.63, 0.892, 0.958)
    for i, (x, z) in enumerate(
        [(402.31, -3116.47), (399.7, -3114.69), (418.38, -3088.19), (422.47, -3086.91), (434.39, -3099.89)]
    ):
        f = (1.0, 0.693, 1.28, 0.815, 0.751)[i]
        yield Pose("Meule", x, z, 0.714 * i, (f,) * 3, rayon=3, haut=5).appui(0, 0, 3.531, 0, 2.12)
    yield Pose("Roulotte", 414.27, -3097.42, 0.552, rayon=5.24, haut=4).appui(0, 0, 5.91, 3.174, 2.485)
    yield Pose("Abreuvoir", 397.31, -3089.23, pi / 2, rayon=3, haut=2).appui(0, 0, 4.257, 1.44, 0.925)


def confins():
    """Fût et seuil du labyrinthe, inventions et références de fans identifiées dans la V2."""
    # Le tronçon axial de 13,09 m est remplacé au sol par le porche en retrait.
    p = Pose("Tour", -83, -4283, rayon=152, haut=100)
    for j in range(1, 72):
        a = tau * j / 72
        p.appui(143 * sin(a), 143 * cos(a), 13.1, 13.6, 100, -a)
    p.appui(0, 0, 271, 0, 100)
    yield p
    p = Pose("Seuil", -83, -4133, rayon=26, haut=29)
    p.appui(0, -8, 18, 8, 21)
    for s in (-1, 1):
        p.appui(s * 14, -0.4, 3.45, 0, 16)
        p.appui(s * 9.65, -4.8, 5.5, 8, 23)
    yield p
    for j in range(-6, 7):
        a = -0.239
        x = -1605 + j * 20 * cos(a)
        z = -1853 + j * 20 * sin(a)
        if j in (-4, 3):
            continue
        nom = "Vestige" if j in (-6, 2, 6) else "Aqueduc"
        yield Pose(nom, x, z, a, rayon=17, haut=17).appui(0, 0, 3.4, 4.5, 13, bas=-4)
    yield Pose("Cadran", -1763, 1443, 0.25, rayon=8, haut=4).appui(0, 0, 0.68, 0, 2.7)
    yield Pose("Cabane", -3349, 2892, -0.12, (0.78, 0.96, 0.78), rayon=10, haut=8).appui(0, 0, 10.6, 6.6, 4)
    for i, (x, z, a) in enumerate([(1770, 592.5, -0.35), (1782, 605.5, pi * 0.49)]):
        yield Pose("Remise1" if i else "Remise", x, z, a, (0.65, 0.91, 0.65), COULEURS[i + 1], rayon=9, haut=8).appui(
            0, 0, 10.6, 6.6, 4
        )
    p = Pose("Belvedere", 2535, 1098, 0.1, rayon=12, haut=10)
    for x in (-4, 4):
        for z in (-3, 3):
            p.appui(x, z, 0.41, 0.41, 7.0)
    yield p


def rues(poses):
    """Seuils tournés vers les grandes voies, emprises et angles de plan inchangés."""
    guide = json.loads((DONNEES / "traces.json").read_text(encoding="utf-8"))
    axes = []
    for i, voie in enumerate(guide["rues"][6:19], 6):
        x, z = map(float, voie["d"].split("L")[1].split())
        r = hypot(x, z - 3280)
        axes.append((x / r, (z - 3280) / r, r, voie["width"] * 0.5, i))
    # Repères de cadrage du retour de la porte nord-ouest. L'atelier central,
    # le comptoir sous pignon et la soierie n'ont pas la même silhouette.
    cadrage = {
        (-1847.38, 2357.6): 0,
        (-1810.0, 2377.9): 1,
        (-1747.02, 2413.83): 2,
        (-1801.86, 2473.82): 3,
        (-1755.09, 2481.04): 4,
    }
    voisins = defaultdict(list)
    for p in poses:
        if not p.nom.startswith("Cite"):
            continue
        x, z = p.x, p.z
        n = 10000.0
        axe = None
        for dx, dz, long, w, indice in axes:
            t = x * dx + (z - 3280) * dz
            cote = x * dz - (z - 3280) * dx
            if 211 < t < long - 120 and abs(cote) < n:
                n = abs(cote)
                axe = (-dz * cote, dx * cote, w, indice)
        for u, depart, fin, w, indice in [
            (0, 1460, 2050, 16.5, 19),
            (-268, 2410, 2920, 16, 19),
            (268, 2420, 2920, 15, 20),
            (0, 3512, 3879, 29.5, 21),
            (0, 4240, 4960, 29.5, 21),
        ]:
            if depart < z < fin and abs(x - u) < n:
                n = abs(x - u)
                axe = (u - x, 0, w, indice)
        if not axe:
            continue
        vers_x, vers_z, largeur, voie = axe
        if n > largeur + 35 or n < largeur + 4:
            continue
        face = (vers_z * cos(p.angle) - vers_x * sin(p.angle)) / n
        if abs(face) < 0.33:
            continue
        # Le commerce s'interrompt dans les longues rangées de maisons.
        rng = Random(f"comptoir|{x:.2f}|{z:.2f}")
        if (x, z) not in cadrage and rng.random() > (0.706 if voie in (7, 10, 19, 20, 21) else 0.432):
            continue
        if face < 0:
            p.angle += pi
        case = (int(x // 72), int(z // 72))
        libres = [
            v
            for v in range(8)
            if all(
                (x - u) ** 2 + (z - w) ** 2 > 65**2 or v != choix
                for a in range(case[0] - 1, case[0] + 2)
                for b in range(case[1] - 1, case[1] + 2)
                for u, w, choix in voisins[a, b]
            )
        ]
        motif = cadrage.get((x, z), rng.choice(libres or list(range(8))))
        voisins[case].append((x, z, motif))
        p.nom = "Rue" + str(motif)
        p.haut = 19.0


def maisons():
    """Les parvis et les modèles partagent les mêmes axes d'entrée."""
    poses = list(_parcelles())
    rues(poses)
    # E15194 et E15294. Deux couvertures distinctes sur les mêmes parcelles
    # entre les deux autres Cite1, après le choix des fronts de boutiques.
    couvertures = {(-865.82, 4177.21): "Cite8", (-843.47, 4194.08): "Cite3"}
    for p in poses:
        if p.nom == "Cite1":
            p.nom = couvertures.get((p.x, p.z), p.nom)
    yield from poses


def rives_baties():
    """Ajouts du panorama 3D, séparés des rangs E de la V2."""
    with Path(__file__).with_name("rives_baties.csv").open(encoding="utf-8") as f:
        for i, ligne in enumerate(csv.DictReader(f)):
            sx = float(ligne["largeur"]) / 18.
            sz = float(ligne["profondeur"]) / 11.6
            sy = float(ligne["haut"])
            p = Pose(
                "Cite" + ligne["modele"], float(ligne["x"]), float(ligne["z"]),
                float(ligne["orientation_rad"]), (sx, sy, sz), COULEURS[int(ligne["ton"])],
                hypot(sx * 9., sz * 5.8) + 1., 16. * sy, origine=f"R{i:04d}"
            )
            p.appui(0, 0, 16.64, 10.24, 5.85, bas=-1.2)
            yield p


def logettes():
    """Petits ateliers d'arrière-cour, sans renuméroter les rives."""
    with Path(__file__).with_name("logettes.csv").open(encoding="utf-8") as f:
        for i, ligne in enumerate(csv.DictReader(f)):
            sx = float(ligne["largeur"]) / 10.
            sz = float(ligne["profondeur"]) / 7.
            sy = float(ligne["haut"])
            p = Pose(
                "Logette" + ligne["modele"], float(ligne["x"]), float(ligne["z"]),
                float(ligne["orientation_rad"]), (sx, sy, sz), COULEURS[int(ligne["ton"])],
                hypot(sx * 5., sz * 3.5) + 1., 14. * sy, origine=f"L{i:04d}"
            )
            p.appui(0, 0, 9.3, 6.3, 8.35, bas=-1.2)
            yield p


def saillies(poses):
    """Le pivot de chaque auvent est exactement celui de la maison porteuse."""
    maisons = {p.origine:p for p in poses if p.nom.startswith("Cite")}
    with Path(__file__).with_name("saillies.csv").open(encoding="utf-8") as f:
        for i, ligne in enumerate(csv.DictReader(f)):
            p = maisons[ligne["maison"]]
            j = int(ligne["face"])
            k = int(ligne["portee"])
            lat = j % 2
            n = k + lat * 3 + int(p.nom[4:]) % 2 * 6
            sx, sy, sz = p.echelle
            u, v = (sz, sx) if lat else (sx, sz)
            yield Pose("Saillie"+str(n), p.x, p.z, p.angle-j*pi/2, (u,sy,v), p.couleur,
                       p.rayon+7., 12.*sy, origine=f"S{i:04d}")


def plan(completer=True):
    poses = [*maisons(), *enceinte(), *citadins(), *bourgs(), *abords(), *confins()]
    poses.extend(mobilier(tuple(poses)))
    # Soutien du panorama ouest. Ajouter après le tirage des rues pour préserver les
    # variantes de mobilier dans les bourgs. Socle plein pris dans le versant.
    poses.append(Pose("Soutien", -4136., 1895.9, rayon=44.6, haut=89.2)
                 .appui(0, 0, 76.7, 0, 88.8, bas=-10.4))
    from front_sud import rive

    poses.extend(rive(Pose))
    if completer:
        poses.extend(rives_baties())
        poses.extend(logettes())
        poses.extend(list(saillies(poses)))
    return poses
