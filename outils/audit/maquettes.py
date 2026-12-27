"""Vérifier la transformation du relief de tous les secteurs de l’atlas sans produire les fichiers."""

import math
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atelier.maquette import construire  # noqa: E402
from atelier.plateau import Plateau, TAILLES  # noqa: E402


def verifier(scene, c, zone, p):
    objets = {e["id"]: e for e in zone["objets"]}
    for m in scene.mailles:
        if m.extras["role"] == "socle" and not m.indices:
            continue
        if m.extras["role"] == "emprise":
            assert objets.pop(m.extras["emprise"]["id"]) == m.extras["emprise"]
            assert m.indices, m.nom
        dx, _, dz = m.position
        co, si = math.cos(m.angle), math.sin(m.angle)
        pts = []
        for x, y, z, _nx, ny, _nz, *_ in struct.iter_unpack("<6f4B", m.sommets):
            u, v = dx + x * co - z * si, dz + x * si + z * co
            assert (
                -c.cote / 2 - 0.0001 <= u <= c.cote / 2 + 0.0001
                and -c.cote / 2 - 0.0001 <= v <= c.cote / 2 + 0.0001
            ), (m.nom, u, v)
            assert math.hypot(u + c.x, v + c.y) <= p.rayon + 0.0001, (m.nom, u, v)
            assert ny > 0 and math.isfinite(y), (m.nom, ny)
            pts.append((x, z))
        for j in range(0, len(m.indices), 3):
            (ax, az), (bx, bz), (cx, cz) = (pts[k] for k in m.indices[j : j + 3])
            assert (bz - az) * (cx - ax) - (bx - ax) * (cz - az) > 0, (m.nom, ax, az, bx, bz, cx, cz)
    assert not objets
    scene.octets()
    return scene.extras["triangles"]


def secteurs(p):
    for lieu in p.sites:
        for cote in TAILLES:
            yield lieu, p.cadrer(lieu=lieu, cote=cote)
    for i in range(48):
        a = i * math.tau / 48
        xy = p.rayon * math.cos(a), p.rayon * math.sin(a)
        yield "bord" + str(i), p.cadrer(xy=xy, cote=250)


def run():
    p = Plateau()
    stats = Counter()
    if not __debug__:
        raise RuntimeError("Retirer l’option -O pour exécuter les contrôles")
    for nom, c in secteurs(p):
        try:
            z = p.extraire(c)
            volume = construire(p, z)
            n = verifier(volume, c, z, p)
            stats.update(cadres=1, triangles=n, emprises=len(z["objets"]))
        except (AssertionError, KeyError, ValueError, ArithmeticError, struct.error) as e:
            stats.update(erreurs=1)
            print(nom, c, repr(e), flush=True)
    print(dict(stats), flush=True)
    return 1 if stats["erreurs"] else 0


if __name__ == "__main__":
    sys.exit(run())
