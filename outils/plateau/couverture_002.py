"""Comparer la projection des contours jouables au tracé métrique 002 V1.

Les longueurs sont les abscisses horizontales de la carte, au prorata de
la corde entre deux échantillons lors d’une coupure. On compte le bord,
les tronçons une fois par identifiant et les contours par union. Aucun
jugement sur la présence du décor, les collisions ou la qualité artistique.
"""

import argparse
import csv
from itertools import pairwise
import json
from math import atan2, dist, fsum, hypot, isfinite, pi, sqrt
from pathlib import Path
import sys

EPS = 1e-8


def verifier(ok, raison):
    if not ok:
        raise ValueError(raison)


def lire(chemin):
    return json.loads(chemin.read_text(encoding="utf-8-sig"))


def ecart(p, q):
    return p[0] - q[0], p[1] - q[1]


def determinant(u, v):
    return u[0] * v[1] - u[1] * v[0]


def coupes(a, b, c, d):
    """Paramètres sur [a, b] des intersections avec [c, d], y compris en superposition."""
    u, v, w = ecart(b, a), ecart(d, c), ecart(c, a)
    det = determinant(u, v)
    if abs(det) > EPS:
        t, s = determinant(w, v) / det, determinant(w, u) / det
        if -EPS <= t <= 1 + EPS and -EPS <= s <= 1 + EPS:
            return [max(0.0, min(1.0, t))]
    elif abs(determinant(u, w)) < EPS:
        k = int(abs(u[1]) > abs(u[0]))
        lo, hi = sorted((w[k] / u[k], (d[k] - a[k]) / u[k]))
        if hi >= 0 and lo <= 1:
            return [max(0.0, lo), min(1.0, hi)]
    return []


class Enveloppe(list):
    """Le disque centré en zéro et inscrit dans une zone validée est convexe."""

    rayon_sur=0.


def contour(scene):
    x, _, z = scene["centre"]
    points = [(x + a, z + b) for a, b in scene["contour"]]
    n = len(points)
    verifier(n >= 3 and len(set(points)) == n, "Contour incomplet ou sommet répété")
    verifier(all(isfinite(a) and isfinite(b) for a, b in points), "Coordonnées de contour invalides")
    bords = list(pairwise(points + points[:1]))
    for i, (a, b) in enumerate(bords):
        for j in range(i + 1, n):
            t = coupes(a, b, *bords[j])
            voisin = j == i + 1 or (i == 0 and j == n - 1)
            verifier(
                not t or (voisin and max(t) - min(t) < EPS), f"Contour croisé aux côtés {i + 1}, {j + 1}"
            )
    zone=Enveloppe(bords)
    # Si le centre est dedans, aucune arête ne coupe le disque ouvert
    # de rayon égal à la distance minimale à une droite de bord.
    # Cela suffit même pour un ancien contour non convexe du chantier.
    if contient((0.,0.),zone):
        zone.rayon_sur=min(abs(determinant(a,b))/dist(a,b) for a,b in zone)-EPS
    return zone


def emprise(bords, rayon):
    """Aire du contour du jeu à l’intérieur du disque, sans le fond visible.

    Une arête est découpée aux intersections avec le cercle. À l'intérieur,
    le triangle signé donne sa contribution. À l'extérieur, compter le
    secteur circulaire correspondant. Le résultat ne mesure pas la pente.
    """
    verifier(isfinite(rayon) and rayon > 0, "Rayon de plateau inattendu")
    contributions = []
    for (x, y), (a, b) in bords:
        u, v = a - x, b - y
        norme = u*u + v*v
        projection = x*u + y*v
        delta = projection**2 - norme*(x*x + y*y - rayon**2)
        parametres = [0., 1.]
        if delta >= 0:
            for t in ((-projection - sqrt(delta))/norme, (-projection + sqrt(delta))/norme):
                if EPS < t < 1.-EPS:
                    parametres.append(t)
        for t, w in pairwise(sorted(set(parametres))):
            i, j = x + t*u, y + t*v
            k, l = x + w*u, y + w*v
            croix = i*l - j*k
            if (i+k)**2 + (j+l)**2 <= 4*rayon**2:
                contributions.append(croix)
            else:
                contributions.append(rayon**2 * atan2(croix, i*k+j*l))
    return abs(fsum(contributions))*.5


def contient(p, bords):
    x, y = p
    dedans = False
    for a, b in bords:
        if min(a[1], b[1]) - EPS <= y <= max(a[1], b[1]) + EPS:
            if min(a[0], b[0]) - EPS <= x <= max(a[0], b[0]) + EPS:
                if abs(determinant(ecart(b, a), ecart(p, a))) <= EPS:
                    return True
            if (a[1] > y) != (b[1] > y):
                if x < a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]):
                    dedans = not dedans
    return dedans


def fraction(a, b, zones):
    """Découper à toutes les intersections, pour les creux et les secteurs superposés."""
    if any(max(a[0]**2+a[1]**2,b[0]**2+b[1]**2)<max(0.,getattr(z,"rayon_sur",0.))**2 for z in zones):
        return 1.
    if a == b:
        return float(any(contient(a, zone) for zone in zones))
    bornes = {0.0, 1.0}
    for zone in zones:
        for c, d in zone:
            bornes.update(coupes(a, b, c, d))
    dx, dy = ecart(b, a)
    total = 0.0
    for debut, fin in pairwise(sorted(bornes)):
        t = 0.5 * (debut + fin)
        p = a[0] + t * dx, a[1] + t * dy
        if any(contient(p, zone) for zone in zones):
            total += fin - debut
    return total


def proches(a, b, lieu, tolerance=0.001):
    verifier(dist(a, b) <= tolerance, f"Raccord décalé à {lieu} · {a} / {b}")


def controler_voies(voies, reperes, plans, edition):
    verifier(voies["axes"] == ["distance_m", "est_m", "sud_m", "haut_m"], "Axes V1 inattendus")
    troncons = voies["troncons"]
    for nom, ligne in troncons.items():
        p = ligne["points"]
        verifier(len(p) >= 2 and p[0][0] == 0 and p[-1][0] == ligne["longueur_m"] > 0, nom)
        for a, b in pairwise(p):
            pas = b[0] - a[0]
            verifier(len(a) == len(b) == 4 and all(map(isfinite, a + b)), f"Échantillon invalide · {nom}")
            # L’arrondi au millimètre des quatre coordonnées autorise 2,42 mm d’écart.
            verifier(0 <= pas <= 5.001 and dist(a[1:3], b[1:3]) <= pas + 0.0025, f"Pas invalide · {nom}")
        if ligne["interieur"]:
            axe = plans[ligne["interieur"]]["spine"]
            for i in (0, -1):
                proches(p[i][1:], axe[i], nom)

    empruntes = {k for ligne in voies["circuits"].values() for k in ligne["troncons"]}
    verifier(empruntes == troncons.keys(), "Tronçon absent ou non rattaché à un circuit")
    for nom, circuit in voies["circuits"].items():
        ids = circuit["troncons"]
        longueur = fsum(troncons[k]["longueur_m"] for k in ids)
        verifier(abs(longueur - circuit["longueur_m"]) <= 0.0005 * (len(ids) + 1) + EPS, nom)
        for a, b in pairwise(ids):
            proches(troncons[a]["points"][-1][1:], troncons[b]["points"][0][1:], f"{a} → {b}")

    entree = edition["raccords"]["entree"]
    sortie = edition["raccords"]["sortie"]
    for seuil in (entree, sortie):
        proches(reperes[seuil["id"]], seuil["aplomb_m"], seuil["id"])
    arrivee = troncons[entree["voie"]]["points"]
    proches(arrivee[0][1:], [*entree["aplomb_m"], entree["z_local_m"]], "arrivée du 001")
    proches(arrivee[-1][1:3], reperes[entree["vers"]], "pied des lacets")
    niveaux = edition["series"]["tour"]["niveaux"]
    verifier(len(niveaux) == 20 and niveaux[-1] == sortie["niveau"], "Série de la tour du 002")
    parvis = troncons[voies["circuits"]["traversee"]["troncons"][-1]]["points"][-1]
    proches(parvis[1:], plans[niveaux[0]]["spine"][0], "tour du 002")
    proches(parvis[1:3], reperes["seuil-tour"], "seuil de la tour du 002")
    for a, b in pairwise(niveaux):
        bas, haut = plans[a], plans[b]
        verifier(bas["next"] == b and haut["prev"] == a, f"Paliers {a} et {b}")
        x, y, h = bas["spine"][-1]
        proches([x, y, h + bas["height"]], haut["spine"][0], f"{a} → {b}")
    proches(plans[niveaux[-1]]["spine"][-1], [*sortie["aplomb_m"], sortie["z_local_m"]], "aplomb du 003")


def controler_scene(jeu, voies, reperes, plans, enveloppe):
    """Correspondance des axes d’Urbus, avec leurs éventuels contournements à pied."""
    x0, h0, z0 = jeu["centre"]
    proches([x0, z0], reperes["urbus"], "origine du jeu")
    lignes = voies["troncons"]

    def controler(nom, donnees, prevus):
        verifier(len(donnees) == len(prevus) >= 2, f"Nombre de points · {nom}")
        avant = None
        for i, (q, p) in enumerate(zip(donnees, prevus)):
            monde = [q[0] + x0, q[1] + z0]
            if len(q) == 3:
                monde.append(q[2] + h0)
            proches(monde, p, f"{nom} point {i + 1}")
            if avant is not None:
                verifier(
                    fraction(avant, monde[:2], [enveloppe]) >= 1 - EPS, f"Hors contour · {nom} point {i + 1}"
                )
            avant = monde[:2]

    axe = []
    for nom in voies["circuits"]["accueil"]["troncons"]:
        axe.extend(p[1:] for p in lignes[nom]["points"][int(bool(axe)) :])
    controler("accueil", [[*p, h] for p, h in zip(jeu["axe"], jeu["cotes"], strict=True)], axe)
    longueur = fsum(dist(a, b) for a, b in pairwise(jeu["axe"]))
    verifier(abs(longueur - jeu["longueur"]) <= 0.005 + EPS, "Longueur de l’axe d’accueil")
    verifier({"herbes", "croix", "ravin", "marome"} <= jeu["pistes"].keys(), "Piste d’Urbus absente")
    for nom, piste in jeu["pistes"].items():
        ligne = lignes[nom]
        verifier(jeu["largeurs"][nom] == ligne["largeur_m"], f"Largeur · {nom}")
        points = ligne["points"][::-1] if nom in ("bambou","brume","flanc","vergers","rouge") else ligne["points"]
        controler(nom, piste, [p[1:] for p in points[: len(piste)]])
    for nom in ("ravin", "marome"):
        proches(jeu["pistes"][nom][0], jeu["pistes"]["croix"][-1], "carrefour")

    from belvedere_002 import PASSAGE
    jalons = [list(p) for p in PASSAGE]
    axe = jeu.get("belvedere", [])
    verifier(len(jalons)==35 and [p for p in axe[1:] if p in jalons]==jalons, "Les 36 jalons du balcon sont nécessaires")
    verifier(all(hypot(b[0]-a[0],b[1]-a[1])<=1.00002 for a,b in pairwise(axe)), "Profil du balcon trop espacé")
    sentier=jeu["belvedere"]
    x,z,h=sentier[0]
    proches([x+x0,z+z0,h+h0],lignes["prairie"]["points"][51][1:],"départ du balcon")
    x,z,h=sentier[-1]
    proches([x+x0,z+z0],reperes["belvedere"],"balcon des tables")
    for a,b in pairwise(sentier):
        verifier(fraction((a[0]+x0,a[1]+z0),(b[0]+x0,b[1]+z0),[enveloppe])>=1-EPS,"Balcon hors du disque")
    for nom, (x, h, z, dx, dz) in jeu["departs"].items():
        if nom in ("rampe","grotte"):
            i=296 if nom=="rampe" else 385
            proches(jeu["pistes"]["mont"][i][:2],[x,z],"montée au sud")
            proches(jeu["pistes"]["mont"][i+3][:2],[x+dx,z+dz],"visée du courant")
            if nom=="grotte":
                proches([x+x0+dx,z+z0+dz],reperes["grotte"],"entrée du courant")
                proches(jeu["pistes"]["mont"][-1],jeu["pistes"]["eau"][0],"seuil de la grotte")
                proches(jeu["pistes"]["eau"][-1],jeu["pistes"]["jardin"][0],"issue vers la source")
            continue
        if nom in jeu["oued"]:
            chemin=jeu["oued"][nom]
            proches(chemin[0][:2],[x,z],"desserte du couchant")
            axe,indice={"aiguilles":("desert",167),"citerne":("desert",277),"puits":("oued",132),
                        "aqueduc":("oued",725)}[nom]
            proches(jeu["pistes"][axe][indice],chemin[0],"raccord à "+nom)
            if nom=="citerne":
                proches([x+dx,z+dz],[-2621.,1581.],"margelle")
                proches([x0+x,z0+z],reperes[nom],"carrefour des pistes du désert")
            if nom=="aqueduc":
                proches([x+dx,z+dz],[-3382.,4798.],"pile médiane")
                proches([x0+x,z0+z],reperes["oued"],"piste de l’oued")
            continue
        if nom in jeu["confins"]:
            chemin=jeu["confins"][nom]
            axe,indice={"selle":("traverse",331),"arc":("ocre",330),
                    "rebord":("balcon",67),"falaises":("balcon",262),
                    "vasques":("ocre",117),"clochettes":("balcon",524)}[nom]
            proches(chemin[0][:2],[x,z],"accès des confins")
            proches(jeu["pistes"][axe][indice],chemin[0],"raccord de "+nom)
            if nom in ("clochettes","selle"):
                proches([x+x0,z+z0],reperes["col" if nom=="clochettes" else nom],"jonction de "+nom)
            if nom=="vasques":
                proches([x+x0+dx,z+z0+dz],reperes["ocres"],"vasques des ocres")
            if nom in ("rebord","falaises","arc"):
                point=chemin[4 if nom=="arc" else -1]
                proches([x0+point[0],z0+point[1]],reperes[nom],"halte des confins "+nom)
            for a,b in pairwise(chemin):
                u,v=((x0+p[0],z0+p[1]) for p in (a,b))
                verifier(fraction(u,v,[enveloppe])>=1-EPS,"Approche des confins · "+nom)
            continue
        if nom in jeu["falun"]:
            chemin=jeu["falun"][nom]
            proches(chemin[0][:2],[x,z],"accès des faluns")
            axe,indice={"fossiles":("falun",317),"clocher":("falun",612),"refuge":("falun",510),
                        "corniche":("falun",710),"pigeonnier":("vergers",141),"carriere":("rouge",244)}[nom]
            proches(jeu["pistes"][axe][indice],chemin[0],"raccord de "+nom)
            if nom in ("refuge","corniche"):
                proches([x+dx,z+dz],chemin[4][:2],"visée de "+nom)
            else:
                proches([x+x0+dx,z+z0+dz],reperes[nom],"visée de "+nom)
            for a,b in pairwise(chemin):
                u,v=((x0+p[0],z0+p[1]) for p in (a,b))
                verifier(fraction(u,v,[enveloppe])>=1-EPS,"Approche hors contour · "+nom)
            continue
        if nom == "brume":
            proches(jeu["mare"]["ponton"][0], [x,z], "platelage nord")
            proches(jeu["mare"]["sentes"]["sud"][-1],jeu["mare"]["ponton"][-1],"platelage sud")
            proches(jeu["pistes"]["bambou"][-1],jeu["pistes"]["brume"][0],"piste des roseaux")
            continue
        if nom in ("sources","saillie","levre"):
            indice={"sources":177,"saillie":354,"levre":622}[nom]
            proches(jeu["pistes"]["flanc"][indice][:2],[x,z],"flanc du levant")
            if nom=="sources":
                proches(jeu["sources"]["voie"][0][:2],[x,z],"sente des sources")
                proches([x+dx,z+dz],jeu["sources"]["voie"][7][:2],"visée de la sente")
            else:
                proches([x0+x+dx,z0+z+dz],reperes["flanc" if nom=="levre" else "saillie"],nom)
            continue
        if nom=="cascade":
            proches(jeu["pistes"]["brume"][214][:2],[x,z],"pied des filets")
            proches([x+dx,z+dz],[3886.,6084.],"visée de la chute")
            continue
        if nom=="roseaux":
            proches(jeu["pistes"]["bambou"][233][:2],[x,z],"sente des roseaux")
            proches([x0+x+dx,z0+z+dz],reperes["roseaux"],"vue des roseaux")
            continue
        chemin = jeu["montee"] if nom == "mesa" else jeu["pistes"][nom]
        verifier(any(p[:2] == [x, z] for p in chemin), f"Départ hors chemin · {nom}")
        if nom == "mesa":
            proches([x0 + x, z0 + z], reperes["point-vue"], "mesa d’observation")
            proches(chemin[-1][:2], [x, z], "bout du sentier de la mesa")
            proches(chemin[0][:2], jeu["pistes"]["bassin"][499][:2], "pied de la mesa")
            # Les lacets de cet accès hors piste n’ajoutent rien aux mètres V1.
            for a, b in pairwise(chemin):
                u, v = ((x0 + p[0], z0 + p[1]) for p in (a, b))
                verifier(
                    fraction(u, v, [enveloppe]) >= 1 - EPS,
                    "Accès à la mesa hors contour",
                )
            aim = [x0 + x + dx, z0 + z + dz]
            verifier(
                abs(aim[0] - reperes["cuvette"][0]) < 0.001
                and reperes["cuvette"][1] <= aim[1] <= reperes["gorge"][1],
                "Visée de la cuvette",
            )
        elif nom == "paves":
            proches([x0 + x, z0 + z], reperes["lisiere"], "éclaircie des cornes")
            proches([x0 + x + dx, z0 + z + dz], reperes["tour"], "visée de la tour du 002")
        elif nom == "rouge":
            proches(jeu["pistes"]["falun"][-1],jeu["pistes"]["vergers"][-1],"corniche")
            proches(jeu["pistes"]["mine"][-1],jeu["pistes"]["rouge"][-1],"filon rouge")
            proches(jeu["pistes"]["flanc"][-1],jeu["pistes"]["rouge"][0],"carrefour du verger")
            proches(jeu["pistes"]["flanc"][-1],jeu["pistes"]["vergers"][0],"accès des vergers")
            proches([x0+x,z0+z],reperes["verger"],"verger")
            proches([x0+x+dx,z0+z+dz],reperes["pressoir"],"visée du pressoir")
        elif nom == "flanc":
            proches(jeu["pistes"]["brume"][-1],jeu["pistes"]["flanc"][0],"arche du flanc")
            proches([x0+x,z0+z],reperes["spire"],"spire orientale")
        elif nom == "bambou":
            proches([x0 + x, z0 + z], reperes["rotonde"], "rosace de la forêt")
            proches([x0 + x + dx, z0 + z + dz], reperes["seuil-tour"], "visée du parvis")
        elif nom == "t-est":
            proches([x0 + x, z0 + z], reperes["place-t"], "place de Taran")
            proches([x0 + x + dx, z0 + z + dz], reperes["tapis"], "atelier sur tapis")
        elif nom == "falun":
            proches([x0 + x, z0 + z], reperes["pature-ne"], "bifurcation des fossiles")
            proches([x0 + x + dx, z0 + z + dz], reperes["borne"], "visée de la rose")
            a, _, b = jeu["rose"]
            proches([x0 + a, z0 + b], reperes["borne"], "pierre de la rose")
        elif nom == "couloir":
            fond = jeu["faille"]["lit"]
            verifier(dist(fond[-13][:2], [x + dx, z + dz]) <= 0.001, "Visée de la remontée")
            proches([x0 + fond[-1][0], z0 + fond[-1][1]], reperes["remontee"], "sortie de la faille")
        else:
            verifier(
                any(dist(p[:2], [x + dx, z + dz]) <= 0.001 for p in jeu["pistes"][nom]),
                f"Direction hors piste · {nom}",
            )
        verifier((dx or dz) and isfinite(h), f"Départ ou visée invalide · {nom}")

    for i, nom in enumerate(("ouest", "est", "eglise", "nord", "sucre", "cour")):
        rue = [p[1:3] for p in lignes[nom]["points"]]
        if nom in ("ouest", "eglise"):
            # L’axe de marche évite les piédroits côté marché, comme dans urbus_plan.py.
            sens = -1 if nom == "ouest" else 1
            rue[1:1] = [[x0 + sens * dx, z0 + 1.85] for dx in (1.4, 4.12)]
        controler(nom, jeu["annexes"][i], rue)

    crete = plans["couronne"]
    ponts = [v[0][:2] for v in [crete["spine"], *crete["annexes"][1:]]]
    verifier(len(ponts) == len(jeu["ponts"]) == 7, "Nombre de ponts à Urbus")
    for (x, z), p in zip(jeu["ponts"], ponts):
        proches([x0 + x, z0 + z], p, "appui du pont")


def bilan(racine, secteurs, detail):
    carte = racine / "docs/cartes/002-v1"
    dossier = carte / "donnees"
    edition = lire(carte / "atelier.json")
    voies = lire(dossier / "itineraires.json")
    plans = lire(dossier / "interieurs.json")["interiors"]
    jeu = lire(racine / "jeu/monde/urbus.json")
    zones = [contour(jeu)] + [contour(lire(racine / chemin)) for chemin in secteurs]
    for fiche in (edition, voies):
        verifier(fiche["etage"] == 2 and fiche["edition"] == "002-v1", "Plateau ou édition inattendue")
    verifier(voies["unite"] == "m", "Unité de longueur inattendue")
    reperes = {}
    with (dossier / "reperes.csv").open(encoding="utf-8-sig", newline="") as entree:
        for ligne in csv.DictReader(entree):
            cle = ligne["id"]
            point = [float(ligne["x_est_m"]), float(ligne["y_sud_m"])]
            verifier(cle and cle not in reperes and all(map(isfinite, point)), f"Repère invalide · {cle}")
            reperes[cle] = point

    controler_voies(voies, reperes, plans, edition)
    controler_scene(jeu, voies, reperes, plans, zones[0])
    dedans = {k for k, p in reperes.items() if any(contient(p, zone) for zone in zones)}
    print(f"002 V1 · {len(zones)} contour(s) en plan, bords inclus · qualité et accessibilité non évaluées")
    rayon = float(lire(dossier / "traces.json")["rayon"])
    aire = emprise(zones[0], rayon)
    disque = pi * rayon**2
    print(
        f"Sol · contour du jeu seul · {aire/1e6:.4f} / {disque/1e6:.4f} km² "
        f"· {100*aire/disque:.2f} % du disque en projection horizontale"
    )
    print(
        f"Repères par centre · {len(dedans)} dedans et {len(reperes) - len(dedans)} dehors sur {len(reperes)} · {100*len(dedans)/len(reperes):.2f} %"
    )
    if detail:
        print("Dans le contour ·", ", ".join(sorted(dedans)))
        print("Hors contour ·", ", ".join(sorted(reperes.keys() - dedans)))
    print("Raccords V1 · arrivée, circuits, passages et paliers du 002 jusqu’à l’aplomb du 003 conformes")
    def parcouru(nom, piste):
        points = voies["troncons"][nom]["points"]
        if nom in ("bambou","brume","flanc","vergers","rouge"):
            return points[-1][0] - points[-len(piste)][0]
        return points[len(piste) - 1][0]
    print("Axes du jeu · accueil, pistes, six rues et sept départs de pont conformes au plan")
    print(
        "Accès relevés sur les abscisses V1 ·",
        " · ".join(
            ["accueil %.3f m" % voies["circuits"]["accueil"]["longueur_m"]]
            + [
                f"{nom} {parcouru(nom, piste):.3f} m"
                for nom, piste in jeu["pistes"].items()
            ]
        ),
    )
    print("Longueurs à plat, une fois par identifiant, parties communes possibles")
    for interieur, titre in [(False, "Surface"), (True, "En coupe")]:
        longueurs = []
        for nom, ligne in voies["troncons"].items():
            if bool(ligne["interieur"]) != interieur:
                continue
            mesure = fsum(
                (b[0] - a[0]) * fraction(a[1:3], b[1:3], zones) for a, b in pairwise(ligne["points"])
            )
            total = ligne["longueur_m"]
            longueurs.append((mesure, total))
            if detail:
                print(f"  {nom:<15} {mesure:10.2f} / {total:10.2f} m")
        plein = sum(total - m < EPS for m, total in longueurs)
        vide = sum(m < EPS for m, _ in longueurs)
        print(
            f"{titre} · {sum(m for m, _ in longueurs):.2f} / {sum(t for _, t in longueurs):.2f} m "
            f"· {100*fsum(m for m, _ in longueurs)/fsum(t for _, t in longueurs):.2f} % "
            f"· {plein} entiers, {len(longueurs) - plein - vide} partiels, {vide} hors contour"
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--racine", type=Path, default=Path(__file__).resolve().parents[2], help="Racine du dépôt"
    )
    parser.add_argument(
        "--secteur",
        type=Path,
        action="append",
        default=[],
        help="JSON de contour et centre du jeu, relatif à la racine. Répétable, projection seule.",
    )
    parser.add_argument(
        "--detail", action="store_true", help="Afficher les identifiants et la mesure de chaque tronçon"
    )
    args = parser.parse_args()
    try:
        bilan(args.racine, args.secteur, args.detail)
    except (OSError, KeyError, TypeError, IndexError, ValueError, csv.Error) as erreur:
        print(f"Contrôle 002 interrompu · {erreur}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
