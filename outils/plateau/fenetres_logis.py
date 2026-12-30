"""Amener les abords existants à l'échelle réelle derrière des baies ouvertes.

Lire les mêmes poses de rues que le jeu. Aucun collage d'une capture ou du
plan d'un autre étage. Les ressources et leurs matrices restent partagées.
"""

from pathlib import Path
from math import hypot, atan2, sin, cos
import json
import struct
from functools import lru_cache

ICI = Path(__file__).resolve().parents[2] / "jeu" / "monde"


@lru_cache(maxsize=1)
def _registre():
    index = json.loads((ICI / "bati.json").read_text("utf-8"))
    data = (ICI / "bati.bin").read_bytes()
    if index["plateau"] != 1 or len(data) != index["octets"]:
        raise ValueError("Données de rue du plateau 001 à resynchroniser")
    return index, data


def poses(x, z, r, niveau=0):
    """Trame de 16 flottants identique à Bati._monter. Les quatre derniers sont la couleur de l'instance."""
    index, data = _registre()
    for _, a, ph, _ in index["secteurs"]:
        if not (a[0] - r <= x <= a[3] + r and a[2] - r <= z <= a[5] + r):
            continue
        k, l, n = ph[niveau]
        fin = k + l
        for _ in range(n):
            i, nb = struct.unpack_from("<II", data, k)
            k += 8
            for _ in range(nb):
                g = struct.unpack_from("<16f", data, k)
                k += 64
                if hypot(g[3] - x, g[11] - z) <= r:
                    yield index["noms"][i], index["banques"][i], g
        if k != fin:
            raise ValueError("Bornes de trame de rue incohérentes")


def position(modele, x, z, r=3.0):
    candidats = [g for nom, _, g in poses(x, z, r) if nom == modele]
    if len(candidats) != 1:
        raise ValueError(f"{modele} · {len(candidats)} poses près de {x}, {z}")
    return candidats[0]


def repere(g, x=0.0, z=0.0):
    return g[3] + g[0] * x + g[2] * z, g[11] + g[8] * x + g[10] * z


def cap(g):
    return atan2(g[8], g[0])


def dehors(g):
    a = cap(g)
    return (-sin(a), cos(a))


def cour(d, g, *, rayon, banques, attendus=(), exceptions=(), ouvrages=(), niveau=0, proche=0.0):
    """Ouvrages de seuil déjà construits et voisins visibles. Ignorer l'enveloppe opaque de la maison."""
    lots = {}
    vus = set()

    def variations():
        if proche:
            yield from poses(g[3], g[11], proche, 0)
        for nom, banque, t in poses(g[3], g[11], rayon, niveau):
            if proche and hypot(t[3] - g[3], t[11] - g[11]) <= proche:
                continue
            yield nom, banque, t

    for nom, banque, t in variations():
        if banque not in banques or nom.startswith(tuple(exceptions)):
            continue
        if hypot(t[3] - g[3], t[11] - g[11]) < 0.17:
            continue
        lots.setdefault("bati-" + banque, {}).setdefault(nom, []).append(list(t[:12]))
        vus.add(nom)
    for cle, maison, x, z in ouvrages:
        a, b = repere(maison, x, z)
        t = list(maison[:12])
        t[3] = a
        t[11] = b
        lots["seuils_001/" + cle] = {"Rue_" + cle + "_0": [t]}
    if not set(attendus).issubset(vus):
        raise ValueError(f"Vue incomplète en {d.plan['nom']}, manque {set(attendus) - vus}")
    d.plan["abords"] = {"sol": g[7], "lots": lots}
