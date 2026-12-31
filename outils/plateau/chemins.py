"""Jalons du plan de promenade et sondes des trajets continus du plateau 001."""
from __future__ import annotations

import csv
import json
import math
import parcs
from terrain import CARTE, INTERIEURS, MONDE, lignes, lire, local
from voirie import parcours
from eperon import sente

# Écarter les galeries et les repères souterrains de la carte des extérieurs.
HORS_SOL = {"plateau", "hall", "prison", "souterrain", "salle", "cave", "chambre", "bain", "salle-tour", "spirale", "nef"}
ETENDUES = {
    "cite": 1550, "prairie": 475, "lac-so": 440, "table": 210, "foret": 360,
    "rata": 480, "marais": 320, "dalhari": 320, "canyon": 152, "lacs": 980, "montagne": 275,
    "medai": 90, "ruines": 68, "hauts-no": 660, "hauts-ne": 660, "vallee": 386, "sylve": 445,
    "pno": 52, "pn": 68, "pne": 55, "place": 167, "palais": 212, "bassin": 164, "sept": 233,
    "six": 164, "riviere": 56, "sous-bois": 38, "racines": 74, "grotte": 34, "rezeru": 71,
    "tolbana": 99, "pont-tol": 22, "ferme": 66, "tour": 191, "port": 52, "col": 80, "cascade": 89,
}


# Par ordre de Marche.POINTS. Un tiret indique un ajout propre à la promenade.
# Le motif et la pose sont deux renseignements différents. Un lieu inventé
# dans un cadre attesté ne change jamais de statut du fait de sa proximité.
MOTIFS = [
    "horunka", "-", "restaurant", "auberge-h", "porte-bois", "verger", "champs", "pature", "sous-bois",
    "foret", "-", "prairie", "table", "-", "cabane", "porte-r", "arche-r", "grotte",
    "pno", "horloge", "palais", "bassin", "bord", "pont-est", "pn", "pne", "armes",
    "racines", "rata", "-", "marais", "canyon", "hauts", "belvedere", "col",
    "vallee", "tolbana", "pont-tol", "ferme", "moulins", "sylve", "clairiere", "tour",
    "-", "passerelle", "port", "medai", "-", "lacs", "ruines", "ruines-haut",
    "table", "-", "-", "-", "-", "-", "cascade", "-",
    "arcades", "margelle", "fruits", "oratoire", "fruitiers", "eglise", "occasion", "pavillon", "balcon",
    "anse", "cadran", "aqueduc", "parvis-r", "theatre", "etang-n", "promenade", "-", "terrain", "prairie",
    "-", "-", "-", "-",
    "objets-h", "-",  # Maison de l'est, proposition du projet.
    "armes-h", "etable", "logement", "-", "-", "-",  # Ouest, sud et verger sont proposés.
]


def ancrages():
    with (CARTE / "reperes.csv").open(encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f) if r["id"] not in HORS_SOL}


def poses(lieux):
    for nom, r in lieux.items():
        x, z = local(float(r["x_est_m"]), float(r["y_sud_m"]))
        yield [nom, r["nom"], x, z, ETENDUES.get(nom, 17)]


def appuis(lieux):
    for index, nom in enumerate(MOTIFS):
        if nom == "-":
            yield ["", "Création du projet", "", "", ""]
            continue
        r = lieux[nom]
        source = {"Œuvre officielle": "Motif officiel", "Extrapolation": "Création du projet",
                  "Proposition de fans": "Proposition de fans"}[r["appui_principal"]]
        yield [nom, source, r["nom"], r["lectures"], r["propositions"]]


def arc(p, q):
    """Liaison sur le parvis, à distance du socle de l'horloge."""
    a = math.atan2(p[1] - 3280, p[0])
    b = math.atan2(q[1] - 3280, q[0])
    t = math.remainder(b-a, math.tau)
    return [(35 * math.cos(a + t * i / 17), 3280 + 35 * math.sin(a + t * i / 17)) for i in range(18)]


def route(pts, pas=5):
    """Une seule liste locale. Ne pas dupliquer une jonction."""
    resultat = []
    for p, q in zip(pts, pts[1:]):
        n = math.ceil(math.dist(p, q) / pas)
        for i in range(n):
            t = i / n
            r = [round(v, 3) for v in local(p[0] + (q[0]-p[0])*t, p[1] + (q[1]-p[1])*t)]
            # Garder les 5 cm entre le boulevard et le départ de direct.
            if not resultat or resultat[-1] != r:
                resultat.append(r)
    resultat.append([round(v, 3) for v in local(*pts[-1])])
    return resultat


# Une place à l'autre. Le dernier coude prend le passage de 4 m environ
# entre le fond de scène et les colonnes, sur le côté est de l'orchestre.
THEATRE = [(197., -3073.), (192., -3081.), (184., -3091.), (167., -3095.25),
           (163.82, -3098.), (157., -3101.), (154., -3104.), (155., -3107.),
           (161., -3110.), (165.32, -3115.), (165.35, -3122.89),
           (152.503, -3122.03), (152.258, -3124.753), (152.121, -3126.3), (152, -3131)]


def axes_jardins():
    """Éprouver les deux passages des préaux, le tour des vasques et la serre."""
    for i, t in enumerate(parcs.plan()):
        x, z, w, h, cap = parcs.parterre(i, *t)
        nom = parcs.NOMS[i].lower()
        if i == parcs.SERRE or i%3 == 0:
            rayon = parcs.rond(i, t[2]) if i == parcs.SERRE else h+3.45
            n = math.ceil(math.tau*rayon/3.6)
            yield "tour-"+nom, [parcs.polar(x, z, cap+math.tau*j/n, rayon) for j in range(n+1)]
        else:
            for a, distance, cle in ((cap, w, "allee-"), (cap+math.pi/2, h, "traversee-")):
                yield cle+nom, [parcs.polar(x, z, a, s*(.5*distance+4.)) for s in (-1, 1)]


def desserte_place(axes):
    """Les extrémités et les tracés V2 restent les repères géographiques.
    À l'échelle de la marche, longer les buis et laisser le débord de la
    reliure sur la gauche. Refuser un raccord si le plan d'édition a changé.
    """
    col = [
        (199.405, -3053.734), (198.881, -3058.665), (195.89, -3063.589), (196.129, -3068.522),
        (197.307, -3073.484), (197.43, -3078.39), (198.26, -3081), (200, -3083),
    ]
    tour = [
        (200, -3083), (200.432, -3087.979), (201.291, -3092.959), (201.294, -3097.939),
        (201.322, -3102.918), (200.965, -3107.898), (200, -3112.877),
    ]
    for cle, ligne, depart, arrivee in (("col", col, -7, -1), ("tour", tour, 0, 6)):
        trace = axes[cle]
        if math.dist(trace[depart], ligne[0]) > .01 or math.dist(trace[arrivee], ligne[-1]) > .01:
            raise ValueError(f"{cle} · reprendre le raccord de Tolbana sur le tracé courant")
        trace[depart:arrivee] = ligne[:-1]


def compiler():
    contexte = lire("traces.json")
    troncons = lire("itineraires.json")["troncons"]
    axes = {}
    for nom, troncon in troncons.items():
        if nom in INTERIEURS:
            continue
        coords = [p[1:3] for p in troncon["points"]]
        axes[nom] = coords[::-1] if nom == "ouest" else coords
    rues = [next(lignes(r["d"])) for r in contexte["rues"]]
    pno, pne = axes["ouest"][-1], axes["est"][0]
    entree = (-15, 3260)
    axes["vers-place"] = [pno, *arc(pno, entree), entree]
    axes["vers-nord"] = [entree, *rues[19][::-1]]
    axes["vers-est"] = [entree, *arc(entree, pne), pne]
    axes["sud-cite"] = [(0,3305), (0,3820), *rues[22][1:], (0,4992)]
    axes["parvis-r"] = [axes["pente"][-1], (-4072, 2726), (-4099,2745), (-4114,2755), (-4145,2775)]
    axes["boutique"] = [(825,-450), (841,-452), (849,-453)]
    axes["theatre"] = THEATRE
    desserte_place(axes)
    # La desserte du quartier finit dans une impasse de 35 m que l'itinéraire
    # suivant retraverse. Garder les deux visites et aussi la liaison directe.
    carrefour = (998,4081)
    def joindre(nom):
        return min(range(len(axes[nom])), key=lambda i: math.dist(axes[nom][i], carrefour))
    i, j = joindre("districts"), joindre("venelles")
    assert math.dist(axes["districts"][i], axes["venelles"][j]) < 1.1
    # L'entrée de la place est 10 m après la rencontre avec l'avenue nord.
    # Sur la traversée, bifurquer au bord de l'anneau. Les deux promenades
    # qui ont la place pour terminus gardent leur accès à l'intérieur.
    anneau = axes["vers-place"][-2]
    depart_nord = axes["vers-nord"][1]
    assert abs(math.dist(anneau, entree) + math.dist(anneau, depart_nord)
               - math.dist(entree, depart_nord)) < .001
    liaisons = {
        "raccord": axes["ouest"][:83],
        "voyage": axes["ouest"],
        "voie-haute": [*axes["vers-place"][:-1], *axes["vers-nord"][1:], *axes["direct"], *axes["nord-raccord"], *axes["col"]],
        "chemin-est": [*axes["vers-est"], *axes["est"]],
        "passage-est": [*axes["districts"][:i+1], *axes["venelles"][j:]],
        "vallon": [*axes["pente"], *axes["parvis-r"]],
    }
    assert abs(math.dist(liaisons["raccord"][-1], (-2999.035,567.652))) < .01
    plan = {nom: route(pts, 5.01) for nom, pts in (axes | liaisons).items()}
    # Un écart latéral en douceur, à l'extérieur de l'ancien disque.
    detour = []
    for x, z in plan["raccord"]:
        t = max(0., 1-abs(math.hypot(x,z)-355)/22)
        detour.append([round(x+1.6*math.sin(math.pi*t*.5)**2,3), z])
    plan["detour"] = detour
    # Les contrôles transversaux restent distincts des itinéraires d'édition.
    # Traverser les emmarchements et chaque rive, y compris les petites jetées.
    ouvrages = []
    for d in json.loads((MONDE / "ouvrages.json").read_text(encoding="utf-8"))["tabliers"]:
        ident = "pont-" + d["nom"].lower()
        x,z = d["x"] - 2834, d["z"] + 218
        s,c = math.sin(d["a"]), math.cos(d["a"])
        debut, fin = -d["longueur"]/2-2.8, d["longueur"]/2+2.8
        if d["genre"] in {"jetee","amarre"}:
            fin -= 3.6
        if d["genre"]=="amarre":
            debut += .1
        plan[ident] = route([(x+c*p, z+s*p) for p in (debut,fin)])
        ouvrages.append(ident)
    plan["ilot"] = route([(215,3995),(135,4048.15),(114,4062),(2,4058),(-138,4063)])
    plan["port-est"] = route([(1775,600),(1830,600)])
    plan["jetee-peche"] = route([(-3348,2898),(-3348,2935)])
    plan["anse"] = route(parcs.promenade())
    jardins = {k: route(pts) for k, pts in axes_jardins()}
    plan.update(jardins)
    plan["reflet"] = plan["peche"]+plan["jetee-peche"][1:]
    ouvrages.extend(["ilot","port-est","jetee-peche","anse"])
    # Les promenades empruntent les mêmes tronçons que le relevé des rues.
    # Garder les 44 entrées V2, y compris les rues du plan déjà desservies
    # par un itinéraire. Le rempart et le vide séparent trois portions.
    urbain = list(parcours(contexte["rues"], lignes))
    for nom, _, pts in urbain:
        plan[nom] = route(pts, 5.01)
    def voisin(nom, point):
        return min(range(len(plan[nom])), key=lambda j: math.dist(plan[nom][j], local(*point)))
    def portion(nom, a, b):
        i, j = voisin(nom, a), voisin(nom, b)
        return plan[nom][i:j+1] if i<=j else plan[nom][i:] + plan[nom][1:j+1]
    # Détour libre, sans piste peinte dans l'herbe, depuis la voie de pêche.
    arrivee = [(-3640.,2462.), (-3610.,2464.), (-3585.,2467.),
               (-3560.,2461.), (-3546.,2460.), (-3536.,2453.)]
    pied = plan["peche"][voisin("peche", (-3661.,2460.))]
    plan["couchant"] = route([(pied[0]-2834., pied[1]+218.), *arrivee], 5.01)
    # Même principe sur la croupe du col. Les trois parcours convergent déjà
    # au même point avant de suivre la vallée. On peut les quitter vers le nord.
    plan["vue-moulin"] = route([(158.,-2325.), (158.4,-2336.), (161.,-2354.),
                                 (162.,-2367.), (167.,-2384.), (169.,-2402.)], 5.01)
    # La route haute garde son axe V2. Une sente de sous-bois la
    # quitte vers le sud et finit sur la lèvre, hors de la chaussée.
    plan["eperon"] = route([(x-2834.,z+218.) for x,z in sente()],4.9)
    # Trois lectures courtes d'itinéraires plus longs, y compris les
    # deux franchissements du marais. Conserver les points de la route.
    plan["deux-mares"] = portion("direct", (-278.,-73.), (-414.,-368.))
    plan["defile"] = portion("direct", (-471.,-958.), (-416.,-1385.))
    plan["chataigniers"] = portion("ouest", (-2797.,905.), (-2718.,1124.))
    # Promenade libre sur la grève des lacs. Elle évite les aulnes
    # proches du belvédère et rejoint le pied de la chute.
    plage=[(5367.,890.),(5376.,887.),(5380.,886.9),(5396.,891.5),(5403.,891.9),
           (5428.,890.9),(5450.,889.8),(5467.,889.4),(5487.,887.4),(5511.,886.),
           (5522.,884.3),(5534.,879.73),(5541.,877.45),(5547.,877.05),(5558.,879.4)]
    plan["greve-est"] = route([(x-2834.,z+218.) for x,z in plage],4.6)
    # Retour par la rive occidentale à Tolbana, entre E22597 et le quai.
    plan["quai-tolbana"] = route([
        (214.2, -3083), (214.32, -3085.3), (211.682, -3087.716), (211.022, -3091.41),
        (211.793, -3093.48), (213.504, -3094.991), (216.184, -3095.149), (217.633, -3095.971),
        (217.911, -3098.5), (218.06, -3102.81), (218.34, -3105.88), (217.76, -3108.36),
        (215.43, -3110.25), (211.85, -3112.77), (207.81, -3113.36), (203.65, -3113.44),
        (200, -3112.9),
    ])
    plan["parvis-marche"] = portion("rue-00", (0,3038), (0,3650))
    plan["marche-oratoire"] = portion("rue-00", (0,3650), (-421,3178))
    plan["entre-quais"] = portion("rue-03", (1582,2787), (1390,4160))
    plan["vers-transept"] = plan["rue-12"][:voisin("rue-12", (471,3351))+1]
    lieux = ancrages()
    donnees = {
        "format": "aincrad.voies/1", "sites": list(poses(lieux)), "routes": plan, "appuis": list(appuis(lieux)),
        "public": list(axes), "ouvrages": ouvrages, "jardins": list(jardins), "titres": {n: v["titre"] for n,v in troncons.items() if n not in INTERIEURS},
        "rues": [route(p,40) for _, voie, p in urbain if not voie["short"]],
        "quartiers": [nom for nom, _, _ in urbain],
    }
    (MONDE / "chemins.json").write_text(json.dumps(donnees, ensure_ascii=False, separators=(",",":"))+"\n", encoding="utf-8")
    print(f"{len(donnees['sites'])} repères de surface, {len(axes)} axes, {len(plan)} parcours de contrôle")


if __name__ == "__main__":
    compiler()
