"""Squares, allées et jardins de la Cité, dans le repère du plan V2."""
from math import cos, sin, sqrt, pi, tau, hypot
import ast
from pathlib import Path
import random
import re


# La carte fournit l'emprise de chaque jardin, le nombre de bras et
# le motif des centres. Aucun nom de variété botanique n'en est déduit.
def plan():
    chemin = Path(__file__).resolve().parents[2] / "docs/cartes/001-v2/fabrication/cite.cjs"
    texte = chemin.read_text(encoding="utf-8")
    liste = ast.literal_eval(re.search(r"const parks = (\[.*?\]);", texte, re.S)[1])
    assert len(liste) == 14 and liste[6] == [810, 2290, 124]
    return [(*p, .73*i) for i, p in enumerate(liste)]


ANSE, SERRE = 6, 8
RAYON, DEMI_LIT = 53., 7.85
ARC = (-.43, pi/2+.49)
# À l'ouest, le boulevard coupe le centre du square 10. À l'est, la
# diagonale mord sur sa toiture jumelle. Les abris se décalent côté parc.
DECALAGES = {10: (15.8, 2.8), 13: (-10.9, 3.1)}


def passerelles():
    x, z, _, a = plan()[ANSE]
    return {f"Anse{i+1}": (x+RAYON*cos(b), z+RAYON*sin(b), b, 26., 4.65+i*.37, .56-i*.17)
            for i, b in enumerate((a, a+pi/2))}


def polar(x, z, angle, r):
    return x+r*cos(angle), z+r*sin(angle)


def rond(i, d):
    # La rue d'eau de la rive droite coupe le bord du petit square.
    return (.405 if i == 11 else .63)*d


def parterre(i, x, z, d, a):
    """Coordonnées de l'abri ou du bassin. Pas de second abri à la serre."""
    u, v = DECALAGES.get(i, (0., 0.))
    return x+u, z+v, d*.32, d*.20, a


def allees():
    """Lignes et largeurs pavées. Canal, deux passages et quatre placettes."""
    for i, (x, z, d, a) in enumerate(plan()):
        r = rond(i, d)
        yield [polar(x, z, a+k*tau/144, r) for k in range(145)], 3.8 if i == 11 else 5.
        for j in range(4):
            angle = a+j*pi/2
            # Interrompre les dalles sur le lit du canal, et rester en
            # retrait du chenal extérieur lorsque le jardin touche la rive.
            limites = [(0., d+7.)] if i != 11 else [(0., 29.)]
            if i == ANSE and j < 2:
                limites = [(0., RAYON-12.), (RAYON+12., d+7.)]
            for bas, haut in limites:
                yield [polar(x, z, angle, bas), polar(x, z, angle, haut)], 6.
        if i%3 == 0:
            yield [polar(x, z, a+k*tau/120, d*.2+3.45) for k in range(121)], 8.75
        if i == ANSE:
            yield [polar(x, z, a+k*tau/120, 34.) for k in range(121)], 6.7


def promenade():
    """Relier les deux passages, en longeant la fontaine du côté du canal."""
    x, z, d, a = plan()[ANSE]
    return ([polar(x, z, a, r) for r in (d-11, RAYON+13, RAYON, RAYON-13)] +
            [polar(x, z, a+k*pi/72, 34.) for k in range(37)] +
            [polar(x, z, a+pi/2, r) for r in (RAYON-13, RAYON, RAYON+13, d-11)])


# Trois essences regroupées par bosquets et deux massifs dominants par
# square. Les indices viennent d'ARBRES et de SOL dans flore_especes.py.
PALETTES = [
    ((14, 3, 5), (10, 23, 15)),     # tilleuls, épilobes et anémones
    ((17, 15, 16), (20, 12, 15)),   # fruitiers et ombelles claires
    ((4, 2, 0), (4, 5, 16)),        # ombre des ormes
    ((9, 3, 15), (9, 14, 13)),      # pins, genêts et bruyères
    ((13, 1, 0), (12, 10, 4)),      # troncs blancs proches de la rive
    ((8, 10, 13), (14, 4, 21)),     # aiguilles et herbes fines au nord
    ((11, 12, 18), (8, 23, 10)),    # rideaux de saules de l'Anse
    ((0, 2, 19), (16, 5, 4)),
    ((16, 17, 19), (11, 20, 15)),   # verger de la serre
    ((15, 5, 14), (11, 21, 20)),
    ((18, 3, 4), (13, 10, 15)),     # fuseaux du boulevard
    ((12, 11, 13), (23, 8, 10)),    # aulnes du chenal
    ((5, 14, 1), (12, 23, 13)),
    ((2, 19, 9), (20, 11, 9)),
]


def plantations():
    """Produire des candidats. Le semeur arbitre ensuite routes, eau et bâti."""
    arbres, plantes = [], []
    for i, (x, z, d, a) in enumerate(plan()):
        essences, tapis = PALETTES[i]
        tirage = random.Random(397 + 443*i)
        c, s = cos(a), sin(a)
        r = rond(i, d)
        cx, cz, w, h, _ = parterre(i, x, z, d, a)

        def libre(u, v, marge):
            # Bras de la croix, ronds des allées et parvis. Réserver les
            # quatre placettes de l'Anse au croisement des axes et du cercle.
            dx, dz = u-x, v-z
            l = hypot(dx, dz)
            ep = min(abs(dx*c+dz*s), abs(dz*c-dx*s))
            if l > d-3. or ep < 4.45+marge or abs(l-r) < 3.8+marge:
                return False
            if i%3 == 0:
                if l < d*.2+9.4+marge: return False
            else:
                px, pz = u-cx, v-cz
                if abs(px*c+pz*s) < w*.5+3.+marge and abs(pz*c-px*s) < h*.5+3.+marge:
                    return False
            if i == ANSE and (l < 39.+marge or (ep < 9.+marge and abs(l-r) < 9.+marge)):
                return False
            return True

        # Respecter les bandes vides de cite.cjs. Mélanger deux espèces
        # voisines, puis laisser une essence minoritaire changer d'un secteur à l'autre.
        retenus = []
        for j in range(110):
            b = tirage.uniform(0., tau)
            rayon = d*sqrt(tirage.uniform(.07, 1.))
            if abs(rayon-.62*d)<10. or min(abs(cos(b)),abs(sin(b)))*rayon < 9.:
                continue
            u, v = polar(x, z, a+b, rayon)
            famille = int(b/pi*2)
            if j%2 == 0:
                volume = min(10.15, tirage.uniform(4., 13.))
                if not libre(u, v, volume*.61):
                    continue
                if any(hypot(u-x0, v-z0)<.58*(volume+m) for x0,z0,m in retenus):
                    continue
                variante = essences[0 if tirage.random()<.54 else 1+famille%2]
                arbres.append((u, v, volume, variante))
                retenus.append((u,v,volume))
            else:
                # Cloche aplatie en bordure, avec quelques fleurs isolées
                # au-delà du cœur. Le massif suit les courbes de l'allée.
                e = tirage.uniform(3., 8.)
                for _ in range(18):
                    t = tirage.uniform(0.,tau)
                    f = tirage.random()**.59*e
                    p, q = polar(u, v, a+b+t, f)
                    if libre(p, q, .69):
                        typ = tapis[famille%2 if tirage.random()<.73 else 2]
                        plantes.append((p, q, tirage.uniform(.63,1.32), typ, tirage.uniform(0.,tau)))
        if i == ANSE:
            # Roselières et linaigrettes discontinues, deux bandes sur les
            # bords opposés du canal. Ni écran de tiges ni jetée obstruée.
            for j, b in enumerate((-.29, .26, .49, .85, 1.26, 1.86)):
                for k in range(35):
                    t = b+tirage.gauss(0.,.068)
                    m = tirage.uniform(8.65,11.9) * (1 if j%2 else -1)
                    u, v = polar(x, z, a+t, RAYON+m)
                    if libre(u,v,.63):
                        typ = (7,8,22)[j%3 if k%4 else (j+1)%3]
                        plantes.append((u, v, tirage.uniform(.71,1.26), typ, tirage.uniform(0.,tau)))
    return arbres, plantes


# Ces noms d'atelier servent à identifier les objets dans Blender.
NOMS = ("Tilleuls", "Fruits", "Ormes", "Pins", "Trembles", "Aiguilles", "Anse",
        "Hetres", "Serre", "Epines", "Fuseaux", "Aulnes", "Erables", "Rouvres")


def compiler(source):
    from terrain import Terrain, local

    sol = Terrain(source)
    sites = {}
    for i, t in enumerate(plan()):
        if i == SERRE:
            continue
        x, z, w, h, cap = parterre(i, *t)
        d = t[2]
        u, v = local(x, z)
        y = sol.altitude(u, v)
        bassin = i%3 == 0
        # La distribution des toitures accompagne les essences principales.
        toit = {1: 1, 2: 0, 4: 2, 5: 1, 7: 2, 10: 0, 11: 2, 13: 1}
        site = {"centre": [u, v], "y": round(y, 4), "cap": cap,
                "genre": "vasque" if bassin else "abri",
                "rayon": round(d*.2+1.25 if bassin else hypot(w,h)*.5+1., 3),
                "banque": "fontaines" if bassin else "abris"+str(int(z>3100.)),
                "variante": i//3 if bassin else toit[i]}
        if bassin:
            k = i//3
            # Couronne des buses. Rayon, cote de sortie, rayon d'arrivée,
            # effectif, vitesse verticale, demi-épaisseur du jet et phase.
            r = d*.2
            n = (8, 6, 12, 6, 8)[k]
            f = min(1., r/22.)
            site["bassin"] = round(r, 3)
            site["jets"] = [
                [r*.148, .46+f*(3.25+k*.23), r*.43, n, 3.64*f, .107, pi/n],
                [r*.43+.35, .97, r*.78, n*2, 4.564*sqrt(f), .081, pi/(n*2)],
            ]
            if i==ANSE:
                site["rayon"] = 89.
                bancs = []
                for j in range(4):
                    bx, bz = polar(u, v, cap+j*pi/2, d*.63)
                    for k in range(4):
                        a = cap+pi/4+k*pi/2
                        px, pz = polar(bx, bz, a, 7.18)
                        bancs.append([round(px-u,4), round(sol.altitude(px,pz)-y,4), round(pz-v,4),
                                      a, (j+k)%2])
                site["assises"] = bancs
        else:
            site.update(w=round(w,3), h=round(h,3))
        sites[NOMS[i]] = site
    import cour_est, placette
    sites["TerrainVague"] = cour_est.site(sol)
    sites["Jardinieres"] = placette.site(sol)
    return {"format": "aincrad.parcs/1", "sites": sites}


if __name__ == "__main__":
    from argparse import ArgumentParser
    from terrain import MONDE
    from ouvrages import sauvegarder
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--sol", type=Path, default=MONDE)
    cli.add_argument("--sortie", type=Path, default=MONDE/"parcs.json")
    args = cli.parse_args()
    guide = compiler(args.sol)
    sauvegarder(args.sortie, guide)
    print(len(guide["sites"])-2, "centres de jardin en plus de la serre, le terrain vague et la placette sud")
