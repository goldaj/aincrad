"""Graver 10 000 pseudonymes de décor, déterministes et indépendants de tout fichier de comptes.

Une planche monochrome commune aux vingt feuilles du monument. Les sept lignes des
capitales sont dessinées ici pour la taille à laquelle les joueurs les lisent.
"""

from pathlib import Path
from struct import pack
from zlib import compress, crc32

CAPITALES = {
    "A": [14, 17, 17, 31, 17, 17, 17],
    "B": [30, 17, 17, 30, 17, 17, 30],
    "C": [15, 16, 16, 16, 16, 16, 15],
    "D": [30, 17, 17, 17, 17, 17, 30],
    "E": [31, 16, 16, 30, 16, 16, 31],
    "F": [31, 16, 16, 30, 16, 16, 16],
    "G": [15, 16, 16, 23, 17, 17, 14],
    "H": [17, 17, 17, 31, 17, 17, 17],
    "I": [14, 4, 4, 4, 4, 4, 14],
    "J": [7, 2, 2, 2, 2, 18, 12],
    "K": [17, 18, 20, 24, 20, 18, 17],
    "L": [16, 16, 16, 16, 16, 16, 31],
    "M": [17, 27, 21, 21, 17, 17, 17],
    "N": [17, 25, 25, 21, 19, 19, 17],
    "O": [14, 17, 17, 17, 17, 17, 14],
    "P": [30, 17, 17, 30, 16, 16, 16],
    "Q": [14, 17, 17, 17, 21, 18, 13],
    "R": [30, 17, 17, 30, 20, 18, 17],
    "S": [15, 16, 16, 14, 1, 1, 30],
    "T": [31, 4, 4, 4, 4, 4, 4],
    "U": [17, 17, 17, 17, 17, 17, 14],
    "V": [17, 17, 17, 17, 17, 10, 4],
    "W": [17, 17, 17, 21, 21, 21, 10],
    "X": [17, 17, 10, 4, 10, 17, 17],
    "Y": [17, 17, 10, 4, 4, 4, 4],
    "Z": [31, 1, 2, 4, 8, 16, 31],
}


def registre():
    from random import Random

    syllabes = [c + v for c in "BCDFGHJKLMNPRSTVWXZ" for v in "AEIOU"]
    r = Random("001-pierre-registre-v1")
    n = len(syllabes)
    choix = r.sample(range(n**3), 10000)
    return sorted(syllabes[i // (n * n)] + syllabes[i // n % n] + syllabes[i % n] for i in choix)


def bloc(cle, donnees):
    return pack(">I", len(donnees)) + cle + donnees + pack(">I", crc32(cle + donnees))


def graver(racine):
    # 100 colonnes et 100 lignes. Chaque cartouche a sa marge et ses filets.
    noms = registre()
    largeur, hauteur = 4000, 1200
    grille = bytearray((largeur + 1) * hauteur)
    for n, nom in enumerate(noms):
        col, ligne = divmod(n, 100)
        offset = 1 + col * 40 + (ligne * 12 + 2) * (largeur + 1)
        for k, lettre in enumerate(nom):
            for i, masque in enumerate(CAPITALES[lettre]):
                u = offset + 2 + k * 6 + i * (largeur + 1)
                for j in range(5):
                    if (16 >> j) & masque:
                        grille[u + j] = 255
        if ligne % 10 == 9:
            i = offset + 9 * (largeur + 1) + 2
            grille[i : i + 35] = bytes([154]) * 35
    table = racine / "jeu/art/interieurs_001/inscriptions.png"
    table.parent.mkdir(exist_ok=True, parents=True)
    table.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + bloc(b"IHDR", pack(">IIBBBBB", largeur, hauteur, 8, 0, 0, 0, 0))
        + bloc(b"IDAT", compress(grille, 9))
        + bloc(b"IEND", b"")
    )
    return table


if __name__ == "__main__":
    print(graver(Path(__file__).resolve().parents[2]))
