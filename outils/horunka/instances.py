"""Répétition des pièces Blender sans recopier de maillages dans le GLB.

Un lot partage un prototype, un voisinage et une distance de visibilité. Repère X est,
Y haut, Z sud. Chaque ligne suit le tampon MultiMesh, en petits-boutistes de 32 bits.
"""

from array import array
import json
import sys
from maillage import rgb, rotation, V


class Serie:
    def __init__(self, depot, modele, lieu, famille, centre=(0, 0, 0), angle=0):
        self.centre = V(centre)
        self.x, self.y, self.z = rotation(angle)
        self.valeurs = array("f")
        self.info = {"modele": modele, "lieu": lieu, "famille": famille}
        depot.append(self)

    def axe(self, d):
        return self.x * d[0] + self.y * d[1] + self.z * d[2]

    def poser(self, p, a, b, c, ton, uv=(0.0, 0.0, 0.0, 0.0)):
        # Les colonnes a, b, c incluent la dimension réelle de la pièce.
        x, y, z = (self.axe(v) for v in (a, b, c))
        o = self.centre + self.axe(p)
        self.valeurs.extend(
            (
                x.x,
                y.x,
                z.x,
                o.x,
                x.y,
                y.y,
                z.y,
                o.y,
                x.z,
                y.z,
                z.z,
                o.z,
                *rgb(ton),
                1.0,
                *uv,
            )
        )


def enregistrer(depot, monde):
    lots = []
    with (monde / "pieces.bin").open("wb") as f:
        for serie in depot:
            taille = len(serie.valeurs)
            if taille:
                assert taille % 20 == 0 and serie.valeurs.itemsize == 4
                lots.append({**serie.info, "debut": f.tell(), "nombre": taille // 20})
                if sys.byteorder != "little":
                    serie.valeurs.byteswap()
                serie.valeurs.tofile(f)
    (monde / "pieces.json").write_text(
        json.dumps(lots, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
