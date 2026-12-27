"""Plantations du plateau 001 en secteurs indépendants, pour rendu/couvert.gd.

Un bloc associe un usage et une cellule du plan. Les trois lignes de vue des
arbres ont des groupes distincts, mais partagent leurs pieds et leurs directions.
La collision du rayon de marche reste disponible en vol et lors d'un retour.
"""

from array import array
from collections import defaultdict
import math
import struct
import zlib

import numpy as np
from atelier3d.commun import scene_assets

ETAGE = 1
ENTETE = struct.Struct("<4s7I")
INDEX = struct.Struct("<3i3I")
LOT = struct.Struct("<II")
RAYON_SOLIDE = 335
HAUTEURS = (2.525, 2.887, 2.061, 2.458, 2.91, 2.51)
ECORCE, BOIS, LOIN, ROCHES, TALUS, HERBES, EPIS, POTAGER = range(8)
MAILLES = (40, 40, 80, 32, 32, 32, 32, 8)


def matrice(p, cap, r, h, large):
    u, v = math.cos(cap), math.sin(cap)
    return scene_assets.transform_row(p, (r * u, 0, -r * v), (0, h, 0), (large * v, 0, large * u))


def talus_penche(sol, hauteur, talus):
    """Aligner silex et plaques d'humus sur la pente physique de la parcelle."""
    x, z, *_ = np.asarray(talus).T
    d = 0.128
    dx = hauteur(sol, x - d, z) - hauteur(sol, x + d, z)
    dz = hauteur(sol, x, z - d) - hauteur(sol, x, z + d)
    inv = 1 / np.sqrt(dx * dx + dz * dz + 4 * d * d)
    return np.stack((dx * inv, 2 * d * inv, dz * inv), axis=1)


def poser_talus(sac, solides, talus, sol, hauteur):
    normales = talus_penche(sol, hauteur, talus)
    for (x, z, r, a, type_, y), normale in zip(talus, normales):
        if type_ == 0:
            r *= 1.178
        if 1 <= type_ <= 6 and r > 0.635 and x * x + z * z < RAYON_SOLIDE**2:
            h = (0, 0.61, 0.511, 0.57, 0.67, 0.734, 0.956)[type_] * r
            largeur = (0, 0.87, 0.45, 0.516, 0.704, 0.82, 0.836)[type_] * r
            solides.extend((x, y + h * 0.48, z, largeur, h))
        p = x, y, z
        if type_ < 42:
            tr = matrice(p, a, r, r, r)
        else:
            # Rotation minimale de la verticale vers la normale du terrain.
            nx, ny, nz = normale
            f = 1.0 / (1.0 + ny)
            i = np.array([1 - f * nx * nx, -nx, -f * nx * nz])
            k = np.array([-f * nx * nz, -nz, 1 - f * nz * nz])
            u, v = math.cos(a), math.sin(a)
            sy = 0.876 + 0.316 * math.cos(z * 17.61) if type_ == 42 else 1
            sz = 0.907 + 0.304 * math.sin(x * 19.711) if type_ == 42 else 1
            tr = scene_assets.transform_row(
                p, (u * i - v * k) * r, normale * (r * sy), (v * i + u * k) * (r * sz)
            )
        bande = ROCHES if type_ <= 6 else TALUS
        cle = (bande, math.floor(x / MAILLES[bande]), math.floor(z / MAILLES[bande]))
        sac[cle][type_].extend(tr)


def poser_arbres(sac, solides, arbres):
    for x, z, r, variete, pomme, y in arbres:
        jeune = variete >= 256
        famille = 2 if pomme else 5 if jeune else (0, 1, 3, 4)[variete % 4]
        h = (0.947 + 0.0133 * (variete % 13) + 0.169 * math.sin(x * 3.153 + z * 1.217)) * r
        large = r * (0.916 + 0.187 * math.cos(x * 0.357 - z * 0.173))
        angle = variete * 2.39996323 + 0.26 * math.sin(x * 2.48 + z * 0.411)
        if pomme:
            h, large, angle = r * 0.943, r, variete * 0.3941
        t = matrice((x, y, z), angle, r, h, large)
        cime = matrice((x, y, z), angle, r, h * HAUTEURS[famille] / 2.591, large)
        for bande in (ECORCE, BOIS, LOIN):
            pas = MAILLES[bande]
            cle = bande, math.floor(x / pas), math.floor(z / pas)
            if bande == ECORCE:
                sac[cle][famille].extend(t)
            else:
                sac[cle][0].extend(cime)
        if x * x + y * y + z * z < RAYON_SOLIDE**2:
            tronc = min(6.1, h * HAUTEURS[famille] * 0.872)
            rayon = max(0.095, r * 0.053) if jeune else max(0.19, 0.102 * r)
            solides.extend((x, y + tronc * 0.5 - 0.093, z, rayon, tronc))


def ecrire(path, arbres, talus, semis, sol, hauteur):
    sac = defaultdict(lambda: defaultdict(lambda: array("f")))
    solides = []
    poser_arbres(sac, solides, arbres)
    troncs = len(solides) // 5
    poser_talus(sac, solides, talus, sol, hauteur)
    touffes = 0
    for i, j, espece, coord in semis:
        bande = (HERBES, HERBES, EPIS, POTAGER)[espece]
        lot = sac[bande, i, j][espece]
        for x, y, z, a, s in coord.tolist():
            lot.extend(matrice((x, y, z), a, s, s, s))
        touffes += len(coord)
    # Les premières cellules lues à la marche sont voisines sur disque.
    index = bytearray()
    contenu = bytearray()
    collisions = np.asarray(solides, dtype="<f4").tobytes()
    origine = ENTETE.size + INDEX.size * len(sac) + len(collisions)
    nombres = [0] * len(MAILLES)
    for cle, lots in sorted(sac.items()):
        bloc = bytearray()
        for modele, valeurs in sorted(lots.items()):
            n = len(valeurs) // 12
            nombres[cle[0]] += n
            bloc += LOT.pack(modele, n)
            bloc += scene_assets.encode_rows(valeurs, floats=12)
        paquet = zlib.compress(bloc, 3)
        if len(paquet) >= len(bloc):
            paquet = bloc
        index += INDEX.pack(*cle, origine + len(contenu), len(paquet), len(bloc))
        contenu += paquet
    assert nombres[:3] == [len(arbres)] * 3
    assert sum(nombres[3:5]) == len(talus) and sum(nombres[5:]) == touffes
    entete = ENTETE.pack(
        b"HC01", ETAGE, len(sac), len(solides) // 5, troncs, len(arbres), len(talus), touffes
    )
    path.write_bytes(entete + index + collisions + contenu)
    print(f"{len(sac)} secteurs, {len(contenu)} octets de végétation à la demande")
    return dict(etage=ETAGE, fichier=path.name, mailles=MAILLES, secteurs=len(sac), instances=nombres)
