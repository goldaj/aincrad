"""Les vingt propositions de la tour occidentale, en X,Z locaux à chaque palier.

La carte 007 décrit le cylindre et un couloir, sans numéroter ses niveaux.
Le lecteur froid donne l'ordre et les proportions de lecture, la marche au coude donne l'échelle.
"""

from argparse import ArgumentParser
from itertools import pairwise
from math import cos, dist, pi, sin, tau
from pathlib import Path
import json

from tours_plan import reserver, convertir, enveloppe, registre as registre_tour, vecteur

CENTRE = (-4440.0, 120.0)
BAS = (50.57, -10.31)
HAUTEUR = 5.0
DEGRES = 32
RAYON = 2.69
PARVIS = 831
FROID = 18
COTES = (
    "8597a8",
    "879592",
    "a18b79",
    "809691",
    "a2a3a6",
    "9f937c",
    "647d91",
    "7794a7",
    "667988",
    "857184",
    "889493",
    "778689",
    "6c879d",
    "66898b",
    "6d8388",
    "65788d",
    "667987",
    "536577",
    "547688",
    "374862",
)
VERRES = (
    "ffdb8d",
    "d7ffec",
    "ffcb81",
    "adeece",
    "f3bc79",
    "fff69a",
    "83dfe9",
    "82d2ff",
    "9ebeed",
    "efb7e0",
    "b3e4be",
    "ceeff1",
    "acdcff",
    "79eddf",
    "b1eff3",
    "b2b6f9",
    "aaa5e3",
    "86d9ff",
    "9af4ff",
    "bfeeff",
)
METAUX = (
    "ad7648",
    "8e7155",
    "a16d42",
    "627761",
    "845e51",
    "907d4b",
    "48777a",
    "516e87",
    "595578",
    "8a546d",
    "687763",
    "656579",
    "55767a",
    "4b756e",
    "609592",
    "817da0",
    "686797",
    "7298ad",
    "427184",
    "b28a57",
)

# Titre, halte et sa position dans le tracé (bas à part), axe et détours.
# Chaque sortie devient exactement l'entrée suivante.
PLANS = (
    (
        "Au débouché du défilé",
        "La boussole",
        1,
        [(34, -7), (18, -7), (18, 13), (0, 13), (0, 28), (-20, 28)],
        [
            [(34, -7), (32, 12), (18, 13)],
            [(18, -7), (18, -23), (-3, -23), (-3, -11)],
            [(0, 13), (-22, 13), (-31, 5), (-31, -7)],
        ],
    ),
    (
        "Les fuseaux",
        "Métier de pierre",
        2,
        [(-20, 9), (-32, -3), (-17, -18), (0, -18), (0, -33), (20, -33)],
        [
            [(-20, 9), (-7, 9), (-7, -8), (-17, -18)],
            [(-32, -3), (-39, 4), (-39, 14)],
            [(0, -18), (19, -18), (27, -10), (21, 4)],
        ],
    ),
    (
        "L'os poli",
        "La grande vertèbre",
        2,
        [(20, -16), (30, -6), (10, 14), (-10, 14), (-10, 28), (13, 28)],
        [
            [(20, -16), (2, -16), (-7, -7), (-7, 4)],
            [(30, -6), (39, 3), (39, 14)],
            [(10, 14), (25, 14), (25, 25)],
        ],
    ),
    (
        "Herbier de cuivre",
        "Les tiges",
        1,
        [(13, 13), (-3, 13), (-3, -1), (-23, -1), (-23, -22), (-6, -22)],
        [
            [(13, 13), (28, 13), (28, -1), (-3, -1)],
            [(-23, -1), (-35, 10), (-27, 18), (-17, 18)],
            [(-23, -22), (-32, -22)],
        ],
    ),
    (
        "Les cadrans",
        "Le temps au repos",
        2,
        [(-6, -8), (9, -8), (22, 5), (22, 23), (-5, 23), (-25, 23)],
        [
            [(-6, -8), (-20, -8), (-20, 5), (-8, 5)],
            [(9, -8), (9, -30), (25, -30), (25, -18)],
            [(22, 5), (36, 5), (36, -7)],
        ],
    ),
    (
        "Le banc des vanniers",
        "Les osiers",
        1,
        [(-25, 6), (-11, -8), (-11, -23), (8, -23), (29, -23), (29, -4)],
        [
            [(-25, 6), (-11, 6), (0, 17), (12, 17)],
            [(-11, -8), (8, -8), (8, -23)],
            [(29, -23), (36, -18), (37, -9)],
        ],
    ),
    (
        "Le moulin à givre",
        "La roue silencieuse",
        2,
        [(13, -4), (13, 12), (-7, 12), (-7, 29), (9, 29)],
        [
            [(13, -4), (13, -25), (-3, -25), (-3, -8)],
            [(13, 12), (28, 12), (36, 3)],
            [(-7, 12), (-24, 12), (-24, -8), (-37, -8)],
        ],
    ),
    (
        "Le souffle des flûtes",
        "L'orgue",
        1,
        [(9, 11), (23, -3), (23, -18), (-3, -18), (-24, -18), (-24, -3)],
        [[(9, 11), (-14, 11), (-24, 21)], [(23, -3), (36, -3), (36, 6)], [(-3, -18), (-3, -34), (13, -34)]],
    ),
    (
        "La réserve de verre",
        "Les ampoules",
        2,
        [(-24, 11), (-8, 11), (-8, -5), (8, -5), (8, -22), (24, -22)],
        [
            [(-24, 11), (-32, 19)],
            [(-8, 11), (8, 11), (18, 21), (11, 28)],
            [(8, -5), (23, -5), (30, 2), (39, 2)],
            [(8, -22), (-9, -22), (-19, -32)],
        ],
    ),
    (
        "Salle du crépuscule",
        "Les écailles",
        2,
        [(24, -4), (9, -4), (9, 17), (-15, 17), (-15, 32)],
        [
            [(24, -4), (35, 7), (27, 15), (18, 15)],
            [(9, -4), (-6, -19), (-24, -19), (-24, -2)],
            [(-15, 17), (-31, 17), (-31, 5)],
        ],
    ),
    (
        "Le dernier jardin",
        "Les couronnes de lierre",
        1,
        [(-15, 14), (0, 0), (0, -22), (19, -22), (19, -5), (32, -5)],
        [
            [(-15, 14), (-32, 14), (-32, 3)],
            [(0, 0), (-17, 0), (-17, -22), (0, -22)],
            [(0, 0), (17, 17), (17, 30)],
        ],
    ),
    (
        "La carrière blanche",
        "Le chariot d'albâtre",
        2,
        [(32, 10), (14, 10), (3, 21), (-12, 21), (-12, -7), (-32, -7)],
        [
            [(14, 10), (14, -11), (4, -11), (4, -21)],
            [(3, 21), (12, 30), (23, 30)],
            [(-12, -7), (-12, -25), (-24, -25)],
        ],
    ),
    (
        "La rosée captive",
        "Gouttes de lune",
        2,
        [(-32, 9), (-14, 9), (-14, -9), (6, -9), (6, -31), (-12, -31)],
        [
            [(-32, 9), (-23, 23), (-14, 23), (-14, 9)],
            [(-14, -9), (-24, -19)],
            [(6, -9), (22, -9), (33, 2), (23, 12), (6, 12)],
        ],
    ),
    (
        "Les quatre soufflets",
        "Les jets de verre",
        2,
        [(-12, -15), (-25, -15), (-25, 6), (4, 6), (4, 22), (24, 22)],
        [
            [(-12, -15), (8, -15), (8, -32), (23, -32)],
            [(-25, 6), (-35, 16)],
            [(4, 6), (17, -7), (32, -7), (32, 6)],
        ],
    ),
    (
        "La nacre en sommeil",
        "Le grand coquillage",
        1,
        [(24, 6), (4, 6), (4, -11), (-17, -11), (-17, -27), (-33, -27)],
        [
            [(24, 6), (35, -5), (31, -18), (20, -18)],
            [(4, 6), (-9, 19), (-17, 19), (-17, 8)],
            [(4, -11), (4, -32)],
        ],
    ),
    (
        "Les diapasons",
        "L'aile du nord",
        2,
        [(-33, -9), (-16, 8), (-1, 8), (-1, -18), (16, -18), (33, -18)],
        [[(-33, -9), (-14, -9), (-14, -33)], [(-16, 8), (-16, 31), (-5, 31)], [(-1, 8), (20, 8), (29, -1)]],
    ),
    (
        "La salle des prismes",
        "Les losanges d'azur",
        2,
        [(33, -1), (15, -1), (15, 13), (-4, 13), (-4, 24), (-17, 24)],
        [
            [(15, -1), (1, -15), (-11, -15), (-11, -31)],
            [(15, 13), (27, 25)],
            [(-4, 13), (-27, -10), (-27, -24)],
        ],
    ),
    (
        "La porte froide",
        "Les deux traverses",
        1,
        [(-17, 12), (1, 12), (15, 26), (30, 26), (30, 10)],
        [[(1, 12), (1, 30), (-7, 38)]],
    ),
    (
        "L'observatoire scellé",
        "Les lentilles",
        2,
        [(30, -10), (13, -10), (13, -27), (-9, -27), (-9, -9), (-28, -9)],
        [
            [(30, -10), (38, -18)],
            [(13, -10), (13, 14), (0, 27), (-10, 27)],
            [(-9, -9), (-9, 6), (-30, 6), (-30, 18)],
        ],
    ),
    (
        "La dernière aiguille",
        "L'œil du ciel",
        1,
        [(-28, 17), (0, 17), (0, 0)],
        [
            [
                (-28, 17),
                (-17, 28),
                (17, 28),
                (28, 17),
                (28, -17),
                (0, -31),
                (-28, -17),
                (-16, -11),
                (-28, 3),
            ],
            [(0, 17), (28, 17)],
            [(0, -31), (0, -15), (-14, -15)],
        ],
    ),
)


def froid():
    """Lecteur plans.js, 007/froid. Caler les 50 m depuis la sortie de la salle protégée."""
    facteur = 50.0 / (44.0 + 180.0 * pi + 22.0)

    def point(x, z):
        return tuple(round(t, 5) for t in (-28.0 + (x - 68) * facteur, -7.7 + (z - 312) * facteur))

    arc = [point(248.0 - 180 * cos(i * pi / 60.0), 268.0 - 180 * sin(i * pi / 60.0)) for i in range(61)]
    refuge = point(125.5, 381.5)
    porte = point(549, 290)
    salle = point(660.5, 286.5)
    disque = point(675, 286.5)
    entree = point(68, 312)
    courbe = [entree, *arc, point(428, 290)]
    erreur = abs(sum(dist(a, b) for a, b in pairwise(courbe)) - 50.0)
    if erreur > 0.006:
        raise ValueError(f"Arc froid à reprendre · {erreur:.4f} m")
    detour = [
        (-17, 12),
        (-17, refuge[1]),
        refuge,
        point(68, 381.5),
        *courbe,
        porte,
        point(599, 290),
        disque,
    ]
    pieces = [
        (*refuge, 169 * facteur, 139 * facteur, "salle"),
        (*salle, 177 * facteur, 177 * facteur, "salle"),
    ]
    stations = [
        ("Refuge", refuge, "La pierre sèche s'ouvre sur le froid."),
        ("Coude", courbe[-1], "Environ cinquante mètres depuis la sortie du refuge."),
        ("Joint de pierre", porte, "Les deux panneaux se confondent avec l'appareil du mur."),
        ("Disque de la salle cachée", disque, "L'autre extrémité est dans la tour du quatrième."),
    ]
    return detour, pieces, stations


def registre(liste):
    return registre_tour(liste, "aincrad.aiguilles/1")


def dessiner(index, bas):
    """Le dernier point coté est réutilisé sans changement pour le palier supérieur."""
    nom, halte, indice, etapes, annexes = PLANS[index]
    n = index + 1
    hauteur = index * HAUTEUR

    def monde(q):
        return [round(a + b, 5) for a, b in zip(CENTRE, q)]

    principal = [bas, *etapes]
    haut = etapes[-1]
    u, v = vecteur(*principal[-2:])
    centre = haut[0] - v * RAYON, haut[1] + u * RAYON
    spine = [[*monde(p), hauteur] for p in principal]
    debut = len(spine) - 1
    for i in range(1, DEGRES + 1):
        a = tau * i / DEGRES
        p = centre[0] + RAYON * (v * cos(a) + u * sin(a)), centre[1] + RAYON * (v * sin(a) - u * cos(a))
        spine.append([*monde(p), hauteur + HAUTEUR * i / DEGRES])
    diam = 14.0 + 2.0 * (index % 3)
    salon = etapes[indice]
    pieces = [
        (*centre, 9.82, 9.82, "spirale" if n == 20 else "up"),
        (*salon, diam, diam - 1.11, "rot" if n % 3 else "salle"),
    ]
    if n > 1:
        pieces.append((*bas, 7.44, 7.44, "down"))
    autres = list(annexes)
    for k, ligne in enumerate(annexes):
        q = ligne[-1]
        if q not in principal:
            pieces.append((*q, 6.51 + 1.41 * k, 7.21, "rot" if k % 2 else "salle"))
    stations = [
        ("Seuil", bas, "Portail de la vallée." if n == 1 else f"Retour au niveau {n - 1}."),
        (halte, salon, nom),
    ]
    if n == FROID:
        detour, salles, notes = froid()
        autres.append(detour)
        pieces.extend(salles)
        stations.extend(notes)
    stations.append(
        ("Palier supérieur", haut, "Sortie vers le huitième." if n == 20 else "Reprendre la montée.")
    )
    return dict(
        level=n,
        fit=CENTRE,
        name=nom,
        width=3.04 if n == FROID else 3.78 + 0.21 * (n % 4),
        h=hauteur,
        height=HAUTEUR,
        spine=spine,
        stairs=[dict(debut=debut, fin=debut + DEGRES, marches=DEGRES, largeur=2.14, tours=1.0)],
        pieces=[[*monde((x, z)), largeur, h, k] for x, z, largeur, h, k in pieces],
        annexes=[[monde(q) for q in ligne] for ligne in autres],
        stations=[dict(name=titre, point=monde(q), txt=txt) for titre, q, txt in stations],
    )


def plans(carte, parvis=PARVIS):
    atlas = json.loads((carte / "atelier.json").read_text(encoding="utf-8-sig"))
    empreintes = json.loads((carte / "donnees/traces.json").read_text(encoding="utf-8-sig"))
    if tuple(atlas["raccords"]["sortie"]["aplomb_m"]) != CENTRE:
        raise ValueError("Aplomb du 008 déplacé")
    if not any(
        dist(m, (CENTRE[0] + BAS[0], CENTRE[1] + BAS[1])) < 0.001 for m in empreintes["voies"][3]["trace"]
    ):
        raise ValueError("Seuil déplacé")
    source = [dessiner(i, PLANS[i - 1][3][-1] if i else BAS) for i in range(len(PLANS))]
    if source[-1]["spine"][-1] != [*CENTRE, 100.0] or any(
        a["spine"][-1] != b["spine"][0] for a, b in pairwise(source)
    ):
        raise ValueError("Palier discontinu")
    return [
        convertir(b, 11.0, parvis, "aiguilles", palette, titre="Tour de l'ouest")
        for b, palette in zip(source, zip(COTES, VERRES, METAUX, strict=True), strict=True)
    ]


def preparer(carte, parvis=PARVIS):
    salles = []
    for p in plans(carte, parvis):
        b = enveloppe(p, 51.47, 96, entree=p["numero"] == 1)
        if p["numero"] != FROID:
            b["presentoir"] = reserver(b, p["stations"][1][1:3], 1.61, angulation=p["numero"] * 0.541)
        salles.append(b)
    return salles


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sortie", type=Path)
    parser.add_argument("--parvis", type=int, default=PARVIS)
    parser.add_argument(
        "--carte", type=Path, default=Path(__file__).resolve().parents[2] / "docs/cartes/007-v1"
    )
    args = parser.parse_args()
    lots = preparer(args.carte, args.parvis)
    args.sortie.parent.mkdir(parents=True, exist_ok=True)
    args.sortie.write_text(
        json.dumps(lots, separators=(",", ":"), allow_nan=False, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(
        len(lots),
        "dessins,",
        sum(len(t["plan"]["annexes"]) for t in lots),
        "embranchements,",
        sum(t["plan"]["spirale"]["marches"] for t in lots),
        "marches",
    )
