"""Semis au contact du sol pour les premiers plans des prairies.

Chaque case contient le tampon de MultiMesh de Godot. L'ordre des pieds
d'une case reste stable entre profils pour n'éclaircir que la densité.
Les graines sont locales, on peut réemployer le semeur sur un autre terrain.
"""

from pathlib import Path
import argparse
from dataclasses import dataclass
import struct
import zlib
import numpy as np
from terrain import Terrain, MONDE, lisse


@dataclass(frozen=True)
class Pre:
    n: int
    x: float
    z: float
    rayon: float
    pieds: float
    haut: float
    style: int


PRES = (
    Pre(1923, -203.76, 1694.46, 13.43, 174.0, 0.132, 0),
    Pre(7253, -132.79, 1846.633, 22.07, 146.0, 0.359, 1),
    Pre(8131, 3029.21, -3285.845, 23.01, 118.0, 0.152, 3),
    Pre(1175, 2863.06, -3916.325, 10.77, 132.0, 0.192, 2),
)
PAS = 6.0
FORMAT = struct.Struct("<ffffII")
PREFIXE = struct.Struct("<4sI")


def planter(sol, pre):
    r = np.random.Generator(np.random.PCG64(pre.n))
    n = round(np.pi * pre.rayon**2 * pre.pieds)
    t = r.uniform(0.0, 2 * np.pi, n)
    d = np.sqrt(r.random(n))
    x = pre.x + np.cos(t) * d * pre.rayon
    z = pre.z + np.sin(t) * d * pre.rayon
    # Une répartition continue des pieds fait disparaître les coutures
    # des cases. La périphérie se fond dans l'herbe commune.
    surface = sol.surface(x, z)
    if pre.style == 2:
        # Le canal du couvert indique précisément où semer les laîches.
        # Conserver les exclusions des voies, des dalles et de l'eau.
        surface = surface[:, [0, 1, 3]]
    libre = 1.0 - lisse((surface.max(axis=1) - 0.047) / 0.33)
    densite = (1.0 - lisse((d - 0.407) / 0.59)) * (1.0 - 0.72 * lisse((d - 0.287) / 0.347))
    garde = r.random(n) < libre * densite
    if pre.style == 3:
        # Le gazon de la place est porté par deux dalles de hauteurs différentes.
        from gazon_tilleul import lits

        dessus = lits(x.astype("f").astype(float) - 2834.0, z.astype("f").astype(float) + 218.0)
        garde = dessus > 0.0
    x, z, d = x[garde], z[garde], d[garde]
    n = len(x)
    hauteur = sol.altitude(x, z)
    if pre.style == 3:
        hauteur = 13.4 + dessus[garde]
    phase = r.random(n)
    v = 1.41 * x + 0.58 * z + 0.42 * np.sin(x * 0.93 - z)
    q = 1.23 * z - 0.166 * x
    bouquets = 0.472 + 0.236 * np.sin(v) + 0.171 * np.sin(3.43 * q + v) + 0.133 * np.cos(5.71 * v - q)
    varie = 0.678 + 0.478 * r.random(n) + 0.462 * (bouquets - 0.51)
    bord = np.ones(n)
    if pre.style == 0:
        # Deux langues de trèfle dans une dépression fauchée. L'ellipse
        # est celle du sol, elle se lit depuis les deux rives de la sente.
        u, v = (x + 203.48 + (z - 1693.617) * 0.09) / 2.79, (z - 1694.453) / 6.393
        ellipse = np.hypot(u, v) + 0.071 * np.sin(3.886 * z)
        bord = lisse((ellipse - 0.47) / 0.47)
        varie *= 0.486 + 1.123 * bord
    else:
        varie *= 0.917 + 0.459 * r.random(n)
    if pre.style == 2:
        # Houppes discontinues en chapelet dans les trous de la canopée.
        u = 0.6756 * (x - 2867.0) - 0.7373 * (z + 3913.0)
        q = -0.7373 * (x - 2867.0) - 0.6756 * (z + 3913.0)
        bande = np.abs(u + 0.37 * np.sin(1.32 * q) - 0.153 * q)
        bord = lisse((bande - 0.36) / 0.73)
        nappe = 0.41 + 0.41 * np.sin(q * 3.63 + 1.33 * u + 2.98 * bouquets)
        varie *= 0.31 + 0.54 * bord + 0.563 * nappe
    e = pre.haut * varie * (1.0 - 0.327 * lisse((d - 0.673) / 0.251))
    w = (0.413 + 0.314 * r.random(n)) * (0.239 if pre.style else 0.158)
    if pre.style >= 2:
        w *= 0.626
    if not pre.style:
        w *= 0.714 + 0.317 * bord
    # Trois lignes de la matrice affine, puis énergie, lisière,
    # variété et phase de vent, sans lecture d'un atlas à chaque brin.
    a = r.uniform(-np.pi, np.pi, n)
    c = w * np.cos(a)
    s = w * np.sin(a)
    data = np.zeros((n, 16), dtype="<f4")
    data[:, 0] = c
    data[:, 2] = -s
    data[:, 3] = x
    data[:, 5] = e
    data[:, 7] = hauteur - 0.006
    data[:, 8] = s
    data[:, 10] = c
    data[:, 11] = z
    data[:, 12] = np.clip(0.751 * bouquets + 0.249 * r.random(n), 0, 1)
    data[:, 13] = bord
    data[:, 14] = pre.style
    data[:, 15] = phase
    return data


def emettre(sol, pres=PRES):
    total = np.vstack([planter(sol, p) for p in pres])
    if not np.isfinite(total).all():
        raise ValueError("pied non fini")
    cle = np.floor(total[:, [3, 11]] / PAS).astype("i4")
    ij, inverse = np.unique(cle, axis=0, return_inverse=True)
    entetes = []
    blocs = []
    f = PREFIXE.size + len(ij) * FORMAT.size
    for i, (u, v) in enumerate(ij):
        a = total[inverse.reshape(-1) == i]
        centre = (u + 0.5) * PAS, (v + 0.5) * PAS
        bloc = zlib.compress(a.tobytes(), 4)
        entetes.append(FORMAT.pack(*centre, a[:, 7].min(), (a[:, 7] + 1.5 * a[:, 5]).max(), len(a), len(bloc)))
        blocs.append(bloc)
        f += len(bloc)
    b = PREFIXE.pack(b"PRE1", len(ij)) + b"".join(entetes + blocs)
    if len(b) != f:
        raise ValueError("dimensions du semis")
    return b


def verifier(sol, donnees):
    magic, n = PREFIXE.unpack_from(donnees)
    if magic != b"PRE1":
        raise ValueError(magic)
    position = PREFIXE.size + n * FORMAT.size
    effectif = 0
    ecart = 0.0
    for i in range(n):
        x, z, bas, haut, nb, taille = FORMAT.unpack_from(donnees, PREFIXE.size + i * FORMAT.size)
        a = np.frombuffer(zlib.decompress(donnees[position : position + taille]), "<f4").reshape(nb, 16)
        position += taille
        if (
            not np.isfinite(a).all()
            or np.max(np.abs(a[:, [3, 11]] - [x, z])) > PAS * 0.501
            or np.any(a[:, 5] <= 0)
            or not np.all((a[:, 7] >= bas) & (a[:, 7] < haut))
        ):
            raise ValueError(f"Case {x}, {z}")
        contact = sol.altitude(a[:, 3], a[:, 11])
        place = a[:, 14] == 3
        if place.any():
            from gazon_tilleul import lits

            appui = lits(a[place, 3].astype(float) - 2834.0, a[place, 11].astype(float) + 218.0)
            if not np.all(appui > 0):
                raise ValueError(f"Touffe au-delà de la bordure {x}, {z}")
            contact[place] = 13.4 + appui
        ecart = max(ecart, np.max(abs(contact - a[:, 7] - 0.006)))
        effectif += nb
    if ecart > 0.001 or position != len(donnees):
        raise ValueError("contact ou fin de fichier")
    print(
        f"{effectif} touffes · {n} cases · {len(donnees)} octets · écart maximum du pied {ecart * 1000:.3f} mm"
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--monde", type=Path, default=MONDE)
    p.add_argument("--verifier", action="store_true")
    a = p.parse_args()
    sol = Terrain(a.monde)
    nom = a.monde / "fetuques.bin"
    b = emettre(sol)
    verifier(sol, b)
    if a.verifier:
        if nom.read_bytes() != b:
            raise ValueError("semis à refaire")
    else:
        nom.write_bytes(b)
