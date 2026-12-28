"""Comparer une extraction réelle du lecteur aux lectures indépendantes de l’atelier."""

from pathlib import Path
import sys
import json

CARTE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CARTE.parents[2] / "outils"))
from atelier.plateau import Plateau  # noqa: E402


def comparer(web, local, champ="zone"):
    if isinstance(local, dict):
        if local.keys() != web.keys():
            raise ValueError(f"{champ}, différences de champs {local.keys() ^ web.keys()}")
        for k, v in local.items():
            comparer(web[k], v, f"{champ}.{k}")
    elif isinstance(local, list):
        if len(local) != len(web):
            raise ValueError(f"{champ}, longueurs {len(web)} et {len(local)}")
        for i, v in enumerate(local):
            comparer(web[i], v, f"{champ}[{i}]")
    elif local != web:
        raise ValueError(f"{champ}, lecteur {web!r}, atelier {local!r}")


if __name__ == "__main__":
    p = Plateau(CARTE)
    lots = json.loads(sys.stdin.buffer.read().decode("utf8"))
    controles = objets = abscisses = 0
    for lot in lots:
        c = lot["cadre"]
        controle = p.cadrer(
            cote=c["cote"], **(dict(objet=c["objet"]) if c["objet"] else dict(xy=(c["x"], c["y"])))
        )
        local = p.extraire(controle)
        comparer(lot, local, str(c))
        controles += 1
        objets += len(lot["objets"])
        abscisses += lot["terrain"]["colonnes"] * lot["terrain"]["lignes"]
    if controles < 25 or not any(
        z is None for lot in lots for ligne in lot["terrain"]["z_m"] for z in ligne
    ):
        raise ValueError("Échantillon incomplet au bord du plateau")
    print(
        f"{controles} cadres identiques, {objets} emprises et {abscisses} altitudes ou absences comparées"
    )
