"""Les Nacres du lac, propositions de volumes au nord du plateau 008."""

from argparse import ArgumentParser
from itertools import pairwise
import csv
import json
from pathlib import Path

from tours_plan import convertir, enveloppe, registre as format_tour, reserver, tracer

CENTRE = (0.0, -4140.0)
BAS = (0.0, 51.5)
SOL = 13.0
PARVIS = 924
RAYON = 52.0
CARTE = Path(__file__).resolve().parents[2] / "docs/cartes/008-v1"
# Quatre temps de l'eau. Le passage change de matière tous les cinq paliers.
TONS = (
    ("d0c8b3", "ffdd9c", "aa6a36"),
    ("91bbb3", "a4ffea", "35716e"),
    ("7898b3", "a7daff", "658ab3"),
    ("716685", "fde8bc", "deac5b"),
)
# Dessins autonomes. La première coordonnée est toujours le haut du palier précédent.
# Nom de l'étape, pièce à retrouver, nœud de celle-ci, itinéraire, crochets et boucles.
DESSINS = (
    (
        "La grève haute",
        "La conque des marées",
        1,
        [(0, 32), (0, 17), (-18, 17), (-18, 0), (-33, 0), (-33, -17)],
        [
            [(0, 32), (14, 32), (14, 17), (0, 17)],
            [(-18, 17), (-30, 25), (-38, 17)],
            [(-18, 0), (-5, -13), (16, -13)],
        ],
    ),
    (
        "Les claies à sel",
        "Les bassins jumeaux",
        2,
        [(-21, -17), (-8, -30), (8, -30), (23, -15), (23, 3), (36, 3)],
        [
            [(-21, -17), (-21, 2), (-6, 2), (-6, 16)],
            [(-8, -30), (0, -18), (13, -18), (23, -15)],
            [(23, 3), (13, 15), (13, 33)],
        ],
    ),
    (
        "Le chemin des jarres",
        "L'alambic",
        1,
        [(29, 15), (15, 29), (-6, 29), (-18, 17), (-18, -1), (-6, -1)],
        [
            [(29, 15), (13, 15), (4, 6), (-3, 13), (-18, 17)],
            [(-6, 29), (-18, 36), (-29, 29)],
            [(-18, -1), (-30, -13), (-30, -26)],
        ],
    ),
    (
        "Les coraux de craie",
        "La cépée de sel",
        2,
        [(-6, 13), (9, 13), (22, 0), (22, -19), (6, -19), (6, -35)],
        [
            [(-6, 13), (-21, 13), (-27, 22), (-14, 33)],
            [(9, 13), (9, 30), (25, 30)],
            [(22, 0), (5, 0), (-6, -11), (-6, -24), (6, -19)],
        ],
    ),
    (
        "La lame d'écume",
        "La vague arrêtée",
        2,
        [(-12, -35), (-23, -24), (-23, -6), (-10, 7), (9, 7), (20, 18), (9, 29)],
        [
            [(-12, -35), (-12, -21), (6, -21), (21, -6)],
            [(-23, -6), (-36, 7), (-36, 21)],
            [(-10, 7), (-10, 22), (0, 22), (9, 7)],
        ],
    ),
    (
        "Le premier lac",
        "La feuille de lotus",
        1,
        [(-10, 29), (-25, 14), (-25, -8), (-12, -21), (6, -21), (21, -6)],
        [
            [(-10, 29), (6, 12), (24, 12), (33, 22)],
            [(-25, 14), (-9, 0), (-12, -21)],
            [(-12, -21), (-12, -36), (4, -36)],
        ],
    ),
    (
        "Le clos des joncs",
        "L'orgue d'eau",
        2,
        [(35, -6), (35, 11), (22, 24), (5, 24), (-11, 8), (-28, 8), (-28, -10)],
        [
            [(35, -6), (24, -17), (24, -31), (9, -31)],
            [(22, 24), (22, 6), (4, 6), (4, -10)],
            [(5, 24), (-11, 33), (-24, 20), (-28, 8)],
        ],
    ),
    (
        "Les rives inversées",
        "Les écailles",
        2,
        [(-11, -10), (4, 5), (21, 5), (32, -6), (19, -19), (2, -19), (2, -35)],
        [
            [(-11, -10), (-27, -26), (-10, -26), (2, -19)],
            [(4, 5), (-11, 20), (-28, 20)],
            [(21, 5), (21, 20), (7, 34), (-6, 34)],
        ],
    ),
    (
        "Le jardin lent",
        "Le saule des berges",
        2,
        [(17, -35), (30, -22), (18, -10), (0, -10), (-17, 7), (-17, 24), (0, 24)],
        [
            [(17, -35), (4, -22), (-15, -22), (-29, -8)],
            [(30, -22), (37, -2), (24, 11), (8, 11), (0, -10)],
            [(-17, 7), (-35, 7), (-35, 21)],
        ],
    ),
    (
        "Le passage des barques",
        "La coque de roseau",
        1,
        [(17, 24), (29, 12), (29, -7), (12, -7), (-3, -22), (-19, -22), (-19, -38)],
        [
            [(17, 24), (4, 11), (-14, 11), (-27, 24)],
            [(29, -7), (36, -19), (23, -32), (8, -32), (-3, -22)],
            [(12, -7), (-6, -7), (-24, -7), (-36, 5)],
        ],
    ),
    (
        "La nuit tombée",
        "Le fanal noyé",
        2,
        [(-3, -38), (10, -25), (10, -9), (-7, 8), (-25, 8), (-25, 25), (-9, 25)],
        [
            [(-3, -38), (-16, -25), (-16, -10), (-29, -10)],
            [(10, -25), (25, -25), (36, -14), (36, 4)],
            [(10, -9), (21, 2), (21, 19), (5, 19), (-7, 8)],
        ],
    ),
    (
        "Le déversoir",
        "La roue à augets",
        2,
        [(5, 25), (19, 11), (19, -8), (5, -22), (-12, -22), (-25, -9), (-25, 6)],
        [
            [(5, 25), (-10, 39), (-24, 32), (-36, 13)],
            [(19, 11), (34, 11), (34, -8), (19, -8)],
            [(5, -22), (5, -37), (-12, -37), (-12, -22)],
            [(-12, -22), (-12, -2), (0, 10)],
        ],
    ),
    (
        "Les siphons",
        "Le collier d'air",
        1,
        [(-25, -11), (-10, -26), (6, -26), (22, -10), (22, 10), (7, 25), (-10, 25)],
        [
            [(-25, -11), (-38, -11), (-38, 9)],
            [(-10, -26), (-10, -9), (5, -9), (22, -10)],
            [(22, 10), (5, 10), (-9, -1), (-20, 10)],
        ],
    ),
    (
        "La chambre des pluies",
        "Le cadran d'averse",
        2,
        [(-24, 11), (-24, -5), (-9, -20), (9, -20), (25, -4), (37, 8), (23, 22)],
        [
            [(-24, 11), (-38, 11), (-38, -5), (-24, -5)],
            [(-9, -20), (-9, -36), (9, -36), (9, -20)],
            [(-9, -20), (-9, 0), (6, 15), (6, 33)],
        ],
    ),
    (
        "La mémoire du fond",
        "Le remous",
        2,
        [(7, 22), (-9, 6), (-9, -12), (-24, -27), (-36, -15), (-36, 1)],
        [
            [(7, 22), (7, 8), (22, 8), (34, -4), (20, -18)],
            [(7, 22), (-7, 34), (-22, 19), (-9, 6)],
            [(-9, -12), (6, -12), (18, -24), (4, -38)],
        ],
    ),
    (
        "Le chenal de verre",
        "L'ouverture du ciel",
        2,
        [(-20, 1), (-7, -12), (10, -12), (25, 3), (25, 21), (9, 21), (9, 36)],
        [
            [(-20, 1), (-20, 18), (-6, 18), (9, 21)],
            [(-7, -12), (-7, -29), (-21, -29), (-34, -16)],
            [(10, -12), (25, -27), (36, -16)],
        ],
    ),
    (
        "Les eaux parallèles",
        "Le soleil double",
        2,
        [(22, 23), (22, 6), (6, -10), (-11, -10), (-26, 5), (-26, 21), (-10, 21)],
        [
            [(22, 23), (36, 9), (36, -7), (22, 6)],
            [(6, -10), (21, -25), (7, -39), (-7, -25), (-11, -10)],
            [(-26, 5), (-39, -8), (-25, -22)],
        ],
    ),
    (
        "L'estuaire d'or",
        "La boussole du lac",
        2,
        [(4, 21), (19, 6), (19, -11), (4, -26), (-13, -26), (-28, -11), (-13, 4)],
        [
            [(4, 21), (-10, 35), (-26, 27), (-37, 10)],
            [(19, 6), (33, 6), (33, -11), (19, -11)],
            [(4, -26), (4, -11), (4, 5), (-1, 5)],
        ],
    ),
    (
        "L'heure d'ambre",
        "Le nacrier",
        3,
        [(-27, 18), (-13, 32), (5, 32), (20, 17), (20, 0), (4, -16), (-12, -16), (-12, -31)],
        [
            [(-27, 18), (-38, 7), (-38, -10), (-23, -25)],
            [(5, 32), (5, 16), (-9, 2), (-9, -12)],
            [(20, 0), (35, -15), (22, -28), (4, -16)],
        ],
    ),
    (
        "Le grand anneau",
        "Les perles de l'aube",
        2,
        [
            (6, -31),
            (22, -15),
            (22, 5),
            (6, 21),
            (-12, 21),
            (-26, 7),
            (-26, -8),
            (-10, -8),
            (-10, 0),
            (0, 0),
        ],
        [
            [(6, -31), (-6, -19), (-26, -17), (-26, -8)],
            [(22, 5), (36, -9), (36, 10), (21, 25)],
            [(6, 21), (-6, 33), (-22, 33), (-32, 23)],
        ],
    ),
)


def registre(plans):
    return format_tour(plans, "aincrad.nacres/1")


def verifier_carte(carte):
    d = carte / "donnees"
    with (d / "reperes.csv").open(newline="", encoding="utf-8-sig") as src:
        rep = list(csv.DictReader(src))[23]
    if (
        rep["id"] != "tour"
        or (float(rep["x_est_m"]), float(rep["y_sud_m"])) != CENTRE
        or float(rep["rayon_indicatif_m"]) != RAYON
    ):
        raise ValueError("Revoir le fût du nord")
    atlas = json.loads((carte / "atelier.json").read_text(encoding="utf-8-sig"))
    passage = atlas["raccords"]["sortie"]
    if tuple(passage["aplomb_m"]) != CENTRE or passage["vers_etage"] != 9:
        raise ValueError("Aplomb de sortie déplacé")
    voie = json.loads((d / "traces.json").read_text(encoding="utf-8-sig"))["voies"][3]
    if (
        voie["largeur"] != 8
        or tuple(voie["trace"][-1]) != CENTRE
        or not all(x == 0.0 for x, z in voie["trace"] if z < -4040)
    ):
        raise ValueError("Réserver l'axe du pont au nord")
    return voie


def plans(carte=CARTE, parvis=PARVIS):
    verifier_carte(carte)
    liste = []
    bas = BAS
    for i, ligne in enumerate(DESSINS):
        lettre = tracer(
            i,
            bas,
            DESSINS,
            CENTRE,
            seuil="Le glacis clair du nord.",
            sortie="Palier terminal de la tour.",
            largeur=(4.32, 3.98, 3.78, 4.21)[i % 4],
        )
        bas = ligne[3][-1]
        liste.append(convertir(lettre, SOL, parvis, "nacres", TONS[i // 5], titre="Les Nacres du lac"))
    for a, b in pairwise(liste):
        if a["haut"] != b["bas"] or a["centre"][1] + a["cotes"][-1] != b["centre"][1]:
            raise ValueError(f"{a['cle']} · palier discontinu")
    if liste[-1]["haut"] != [0.0, 0.0] or liste[-1]["centre"][1] + liste[-1]["cotes"][-1] != 113.0:
        raise ValueError("Raccord supérieur déplacé")
    return liste


def preparer(carte=CARTE, parvis=PARVIS):
    resultat = []
    for plan in plans(carte, parvis):
        n = plan["numero"]
        b = enveloppe(plan, 51.47, 96, entree=n == 1)
        b["ecrin"] = reserver(b, plan["stations"][1][1:3], 1.543, retrait=1.69, angulation=n * 1.127)
        resultat.append(b)
    return resultat


if __name__ == "__main__":
    cmd = ArgumentParser(description=__doc__)
    cmd.add_argument("sortie", type=Path)
    cmd.add_argument("--carte", type=Path, default=CARTE)
    cmd.add_argument("--parvis", type=int, default=PARVIS)
    args = cmd.parse_args()
    lot = preparer(args.carte, args.parvis)
    args.sortie.parent.mkdir(exist_ok=True, parents=True)
    args.sortie.write_text(
        json.dumps(lot, separators=(",", ":"), ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf8",
        newline="\n",
    )
    print(len(lot), "paliers,", sum(len(b["plan"]["annexes"]) for b in lot), "embranchements")
