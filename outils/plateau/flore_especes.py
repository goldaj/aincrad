"""Paramètres de croissance du premier plateau, partagés entre Blender et le semis.

Les noms, les palettes et les essences sont des choix de conception. Les motifs
documentés (fruit jaune, mousse dorée, clairière...) sont reliés dans la fiche.
Le rayon d'un houppier du plan vaut une unité locale pour le modèle de référence.
"""

from typing import NamedTuple


class Arbre(NamedTuple):
    nom: str
    graine: int
    port: str
    hauteur: float
    envergure: float
    tronc: float
    etage: float
    courbure: float
    ecorce: str
    fronde: str
    revers: str


# Les générations conservent le même identifiant lors d'un ajout en fin de liste.
# port, hauteur, envergure, collet, départ des branches, courbure, tronc, limbe, bourgeon
ARBRES = [
    Arbre("Hetre", 133, "haut", 3.04, .98, .083, .41, .063, "e0d9c3", "7ab044", "b3da64"),
    Arbre("Tremble", 281, "fuseau", 3.41, .86, .071, .34, .12, "fbf2da", "6bac54", "bed574"),
    Arbre("Chene", 819, "etale", 2.48, 1.16, .116, .33, .29, "998574", "518647", "95ba57"),
    Arbre("Charme", 1172, "tordu", 2.87, 1.08, .104, .29, .263, "8c7d6a", "447653", "7eb252"),
    Arbre("Orme", 657, "haut", 3.17, 1.01, .114, .31, .213, "a58e78", "397653", "83ac40"),
    Arbre("Erable", 323, "etale", 2.34, 1.07, .081, .263, .17, "caaf8c", "749f38", "bdcb56"),
    Arbre("FreneOr", 362, "vieux", 3.67, 1.08, .143, .46, .126, "756240", "699c37", "c6cf46"),
    Arbre("RouvreOr", 600, "vieux", 3.13, 1.15, .164, .38, .214, "625031", "447942", "acbe41"),
    Arbre("Sapin", 426, "fleche", 3.56, .86, .17/2, .213, .047, "ad8365", "2a6d59", "689b76"),
    Arbre("Pin", 827, "plateaux", 2.91, 1.04, .074, .483, .274, "ba7758", "386d50", "87ac5d"),
    Arbre("Meleze", 923, "fleche", 3.48, .73, .072, .243, .1, "ae8268", "60864b", "c1c462"),
    Arbre("Saule", 1894, "rideau", 2.52, 1.13, .102, .295, .257, "928874", "64995b", "bbd976"),
    Arbre("Aulne", 968, "haut", 2.82, .93, .081, .34, .094, "956552", "3d805d", "92bd59"),
    Arbre("Bouleau", 941, "retombant", 3.22, .82, .065, .29, .177, "fdf9dc", "6baf5c", "bede57"),
    Arbre("Tilleul", 1155, "coeur", 2.41, 1.02, .10, .318, .134, "b69f81", "7cad47", "c9d372"),
    Arbre("Aubepine", 1127, "floraison", 2.12, .98, .083, .28, .236, "ae8c7b", "72964a", "abb657"),
    Arbre("Mirabellier", 1157, "fruit", 2.22, 1.03, .088, .31, .154, "bc956d", "af7340", "b79046"),
    Arbre("Poirier", 113, "fruit", 2.26, .886, .089, .29, .19, "856c5b", "65943f", "b9c84e"),
    Arbre("Peuplier", 432, "fuseau", 3.46, .65, .072, .241, .088, "c7c1aa", "6e9954", "bbcd69"),
    Arbre("Noisetier", 879, "cepee", 1.76, 1.0, .051, .114, .332, "c0ad85", "6f9854", "a6ca55"),
]

# À gauche, la dominante d'un peuplement. À droite, ses mélanges.
PEUPLEMENTS = {
    "ouest": (0, 0, 1, 2, 0, 5, 1, 13, 4, 2),
    "racines": (3, 4, 4, 2, 3, 19, 3, 8, 0, 3),
    "sylve": (6, 6, 7, 7, 6, 7, 4, 7, 6, 6),
    "hauts": (8, 10, 8, 9, 8, 13, 10, 8, 9, 13),
    "coteaux": (9, 9, 2, 0, 13, 15, 5, 5, 13, 1),
    "lacs": (12, 12, 11, 12, 1, 13, 18, 12, 13, 11),
    "rata": (13, 5, 1, 9, 18, 4, 13, 14, 12, 9),
    "canyon": (9, 13, 9, 12, 5, 10, 9, 8),
    "vallee": (15, 1, 0, 5, 3, 10, 13, 17, 12, 14),
    "plaine": (2, 14, 5, 0, 19, 2, 15, 13, 1, 5),
    "cite": (14, 14, 15, 17, 18, 13, 15, 5, 0, 14),
    "parc": (2, 14, 14, 13, 15, 12, 5, 0, 2, 14),
    "ripisylve": (11, 12, 12, 18, 13, 11, 1, 12, 13, 11),
}

# Leurs indices suivent les arbres. Les petites plantes n'ont pas de collision.
SOL = [
    "Schiste", "Calcaire", "Galet", "Granite", "Fougere", "Digitale",
    "Ronce", "Massettes", "Iris", "Genet", "Anemone", "Pavot",
    "Aster", "Doree", "Bruyere", "Trefle", "Fragon", "Tronc", "PlateBande", "Ilot",
    "Achillee", "Avoine", "Linaigrette", "Epilobe", "Treille",
    "Myrtille", "Troene", "Scolopendre",
]
RAYONS = [.68, .68, .76, .78]
HAUTEURS = [.88, 1.09, .61, .94]
