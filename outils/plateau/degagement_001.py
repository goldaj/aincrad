"""Repérer sur les plans du 001 les segments horizontaux qui frôlent le mobilier.

Les volumes du plan ne décrivent pas tous les contacts du GLB. Le relevé
indique où regarder en jeu et ne prononce aucun verdict de recette.
"""

from argparse import ArgumentParser
import json
from math import hypot, isfinite
from pathlib import Path
import sys

# jeu/marche.gd. Les points des plans sont donnés en X, Z, hauteur.
RAYON = .31
HAUTEUR = 1.79


def minimum(x, z, dx, dz, w, d):
    """Distance d'un segment au rectangle centré de demi-côtés w, d et paramètre t."""
    l2 = dx*dx + dz*dz

    def valeur(t):
        return hypot(max(abs(x+t*dx)-w, 0), max(abs(z+t*dz)-d, 0)), t

    if not l2:
        return valeur(0.)
    # Sur chaque intervalle délimité par les quatre droites des bords,
    # le minimum est à une borne ou à la projection d'un coin.
    temps = [0., 1.]
    for a in (-w, w):
        if dx:
            temps.append((a-x)/dx)
        for b in (-d, d):
            temps.append(((a-x)*dx+(b-z)*dz)/l2)
    if dz:
        temps.extend([(-d-z)/dz, (d-z)/dz])
    return min(valeur(t) for t in temps if 0. <= t <= 1.)


def nombres(v, tailles):
    if (not isinstance(v, (tuple, list)) or len(v) not in tailles or
            not all(type(a) in (float, int) and isfinite(a) for a in v)):
        raise ValueError(f"coordonnées invalides, dimensions acceptées {tailles}")
    return tuple(v)


def obstacles(plan):
    for i, mur in enumerate(plan["murs"]):
        x, z, w, d, y, h = nombres(mur, (6,))
        if min(w, d, h) <= 0:
            raise ValueError(f"volume invalide dans murs[{i}]")
        yield "murs", i, x, z, w/2, d/2, 0., y, h
    for i, pilier in enumerate(plan.get("piliers", [])):
        x, z, r, y, h = nombres(pilier, (5,))
        if min(r, h) <= 0:
            raise ValueError(f"volume invalide dans piliers[{i}]")
        yield "piliers", i, x, z, 0., 0., r, y, h


def diagnostic(plan):
    """Distance exacte de l'axe vertical de la capsule au volume du plan."""
    if plan.get("format") != "aincrad.interieur/1" or not plan.get("parcours"):
        raise ValueError("plan d'intérieur 001 avec parcours attendu")
    accueil, = nombres([plan["accueil"]], (1,))
    route = [(0., -accueil, 0.)]
    for v in plan["parcours"]:
        point = nombres(v, (2, 3))
        route.append(point if len(point) == 3 else (*point, 0.))
    objets = list(obstacles(plan))
    alertes = []
    transitions = plats = immobiles = 0
    for i, ((x, z, y), (x1, z1, y1)) in enumerate(zip(route, route[1:])):
        if y != y1:
            transitions += 1
            continue
        if x == x1 and z == z1:
            immobiles += 1
            continue
        plats += 1
        dx, dz = x1-x, z1-z
        xl, xh = min(x, x1)-RAYON, max(x, x1)+RAYON
        zl, zh = min(z, z1)-RAYON, max(z, z1)+RAYON
        for famille, num, u, v, w, d, r, bas, h in objets:
            if u+w+r <= xl or u-w-r >= xh or v+d+r <= zl or v-d-r >= zh:
                continue
            # L'axe va du centre de la demi-sphère du pied à celui de la tête.
            vertical = max(y+RAYON-bas-h, bas-y-HAUTEUR+RAYON, 0.)
            if vertical >= RAYON:
                continue
            dist, t = minimum(x-u, z-v, dx, dz, w, d)
            distance = hypot(max(dist-r, 0.), vertical)
            if distance < RAYON-1e-8:
                alertes.append(dict(segment=i, famille=famille, indice=num,
                                    distance_m=round(distance, 6),
                                    pied=[round(x+dx*t, 5), round(z+dz*t, 5), y]))
    return dict(plats=plats, transitions=transitions, immobiles=immobiles, alertes=alertes)


def main(argv=None):
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("plans", nargs="+", type=Path, help="Fichier JSON ou dossier de plans")
    parser.add_argument("--json", action="store_true", help="Détails par plan, y compris les témoins sans alerte")
    args = parser.parse_args(argv)
    fichiers = sorted({f for p in args.plans for f in (p.glob("*.json") if p.is_dir() else [p])})
    if not fichiers:
        parser.error("aucun plan trouvé")
    resultats = {}
    for f in fichiers:
        try:
            plan = json.loads(f.read_bytes())
            if not isinstance(plan, dict):
                raise ValueError("objet JSON attendu")
            resultats[str(f)] = diagnostic(plan)
        except (OSError, KeyError, TypeError, ValueError, OverflowError) as err:
            print(f"{f} · {err}", file=sys.stderr)
            return 2
    if args.json:
        print(json.dumps(resultats, ensure_ascii=False, allow_nan=False, separators=(",", ":")))
    else:
        for f, r in resultats.items():
            for a in r["alertes"]:
                print(f"{f} · segment {a['segment']} · {a['famille']}[{a['indice']}] · "
                      f"axe à {a['distance_m']:.4f} m · pied {a['pied']}")
        total = sum(v["plats"] for v in resultats.values())
        ecartes = sum(v["transitions"] for v in resultats.values())
        revoir = sum(bool(v["alertes"]) for v in resultats.values())
        print(f"{len(fichiers)} plans · {total} segments à plat · {ecartes} changements de niveau "
              f"hors mesure · {revoir} plans à regarder en priorité")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
