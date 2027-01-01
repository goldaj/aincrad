"""Lire les troncs proches d'un point dans les secteurs FL01 réellement installés.

Utilisable depuis les recettes et le placement de décors. Les largeurs projetées
sont celles de l'appui au pied. Le port du tronc se vérifie dans le jeu.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
import json
from math import floor, hypot, isfinite
from pathlib import Path
from struct import Struct
from zlib import decompress

from cadrage import Cadre
from flore import ENTETE, INDEX, GROUPE, MONDE

POSE = Struct("<16f")


@dataclass(frozen=True)
class Pied:
    nom: str
    x: float
    y: float
    z: float
    rayon: float

    def ecart(self, a, b):
        """Distance signée de la génératrice du tronc à un segment horizontal."""
        dx, dz = b[0] - a[0], b[1] - a[1]
        x, z = self.x - a[0], self.z - a[1]
        d = dx * dx + dz * dz
        k = min(1.0, max(0.0, (x * dx + z * dz) / d)) if d else 0.0
        return hypot(x - k * dx, z - k * dz) - self.rayon


def arbre_proche(tiges, x, z, tolerance=0.025):
    """Résoudre une accroche dans le semis, en refusant le repli sur un voisin au hasard."""
    cibles = [p for p in tiges if hypot(p.x - x, p.z - z) < tolerance]
    if len(cibles) != 1:
        raise ValueError(f"{x} {z} · {len(cibles)} hôtes possibles")
    return cibles[0]


def troncs(x, z, rayon, monde=MONDE):
    """Interroger l'index en place et décompresser uniquement les cellules de la couronne utile."""
    if not all(map(isfinite, (x, z, rayon))) or rayon <= 0:
        raise ValueError("Centre et rayon du relevé à vérifier")
    info = json.loads((monde / "flore.json").read_bytes())
    source = monde / "flore.bin"
    with source.open("rb") as f:
        signature, etage, nb, cote, types, *_ = ENTETE.unpack(f.read(ENTETE.size))
        octets = source.stat().st_size
        if (signature, etage, nb, cote, types, octets) != (
            b"FL01",
            info["plateau"],
            info["secteurs"],
            info["pas"],
            len(info["noms"]),
            info["octets"],
        ) or cote < 1:
            raise ValueError("Le semis et ses métadonnées divergent")
        xmin, xmax = floor((x - rayon) / cote), floor((x + rayon) / cote)
        zmin, zmax = floor((z - rayon) / cote), floor((z + rayon) / cote)

        # L'index de flore.ecrire est trié par bande, puis cellule (X, Z).
        def case(i):
            f.seek(ENTETE.size + INDEX.size * i)
            return INDEX.unpack(f.read(INDEX.size))

        debut, fin = 0, nb
        while debut < fin:
            milieu = (debut + fin) // 2
            if case(milieu)[:3] < (0, xmin, zmin):
                debut = milieu + 1
            else:
                fin = milieu
        for i in range(debut, nb):
            couche, cx, cz, adresse, taille, brut = case(i)
            if couche or cx > xmax:
                break
            if not zmin <= cz <= zmax:
                continue
            if (
                not 0 < taille <= brut <= 393216
                or not ENTETE.size + INDEX.size * nb <= adresse <= octets - taille
            ):
                raise ValueError(f"Bloc de semis invalide en {cx}, {cz}")
            f.seek(adresse)
            bloc = f.read(taille)
            if taille < brut:
                bloc = decompress(bloc)
            if len(bloc) != brut:
                raise ValueError("Cellule incomplète")
            pos = 0
            while pos < brut:
                espece, n = GROUPE.unpack_from(bloc, pos)
                pos += GROUPE.size
                if espece >= len(info["troncs"]) or n == 0 or pos + n * POSE.size > brut:
                    raise ValueError("Groupe d'arbres invalide")
                for _ in range(n):
                    t = POSE.unpack_from(bloc, pos)
                    pos += POSE.size
                    if hypot(t[3] - x, t[11] - z) <= rayon:
                        r = hypot(t[0], t[8]) * info["troncs"][espece]
                        yield Pied(info["noms"][espece], t[3], t[7], t[11], r)


def positions(cadre, rayon, monde=MONDE):
    """Centre en fractions de cadre et diamètre indicatif, par profondeur croissante."""
    x, y, z = cadre.oeil
    resultat = []
    for p in troncs(x, z, rayon, monde):
        if (p.x - x) * cadre.avant[0] + (p.z - z) * cadre.avant[2] <= 0.001:
            continue
        u, _, distance = cadre.projeter((p.x, y, p.z))
        diametre = 2 * p.rayon / (distance * cadre.w)
        if -diametre * 0.5 <= u <= 1 + diametre * 0.5:
            resultat.append((distance, u, diametre, p))
    return sorted(resultat, key=lambda ligne: ligne[0])


def main():
    a = ArgumentParser(description=__doc__)
    a.add_argument("station")
    a.add_argument("--rayon", type=float, default=22.0)
    a.add_argument("--monde", type=Path, default=MONDE)
    opt = a.parse_args()
    from preparer_regards import compiler

    vue = next((v for v in json.loads(compiler()) if v["id"] == opt.station), None)
    if not vue or "passage" in vue:
        a.error("Choisir une station de surface")
    cadre = Cadre(vue["axe"], vue["champ"], decentrement=vue.get("decentrement", 0), roulis=vue.get("roulis", 0))
    for distance, u, d, p in positions(cadre, opt.rayon, opt.monde):
        print(f"{p.nom:14} {p.x:9.3f} {p.z:9.3f} · {distance:5.2f} m · axe {u:6.1%} · Ø {d:5.1%}")


if __name__ == "__main__":
    main()
