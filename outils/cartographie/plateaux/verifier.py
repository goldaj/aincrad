"""Comparer la lecture compacte du navigateur aux cadres issus du CSV et du R16."""
import argparse
import collections
import heapq
import json
import math
import re
import subprocess
import sys
from urllib.parse import unquote
from choix import INDICES, INVENTES, PROPOSITIONS, CARTES, ICI, RACINE, ORIGINES, dossier, editions, json_court, lire, ouvrir, table

sys.path.insert(0, str(RACINE / "outils"))
from atelier.plateau import Plateau, lire_json


def xy(p):
    return [p["x"], p["y"]]


def longueur(v):
    return sum(math.dist(x, y) for x, y in zip(v["trace"], v["trace"][1:]))


def diagnostic(n, message):
    raise ValueError(f"{n:03} · {message}")


def couverture():
    """Relire les cent rangs. Un nouvel appui invite à reprendre la décision d’édition."""
    fiches = table("etages")
    if sorted(int(f["etage"]) for f in fiches) != list(range(1, 101)):
        raise ValueError("Le tableau des étages ne couvre pas une seule fois les cent rangs")
    disponibles = set(editions()) | {1, 2}
    candidats = set()
    locaux = []
    for fiche in fiches:
        n = int(fiche["etage"])
        for champ in ("fiche", "schema"):
            if champ == "schema" and not fiche[champ] and not int(fiche["connaissance_pct"]):
                continue
            if not (RACINE / fiche[champ]).is_file():
                diagnostic(n, "Renvoi à revoir " + fiche[champ])
        if int(fiche["confiance_pct"]) >= 50:
            candidats.add(n)
        elif int(fiche["connaissance_pct"]):
            candidats.add(n)
            locaux.append(n)
    if disponibles != set(range(1, 101)):
        raise ValueError(f"Disques manquants {sorted(set(range(1, 101))-disponibles)}")
    if (disponibles - candidats) | {58} != set(INVENTES) or sorted(locaux) != list(INDICES):
        raise ValueError("Évolution du corpus depuis les propositions de l’édition. Revoir la sélection.")
    if not (CARTES/"058-v1/atelier.json").is_file() or dossier(58).name != "058-v2":
        raise ValueError("Préserver les deux lectures du 058")
    print(f"100 fiches · 37 cartes antérieures · {len(INVENTES)} créations · archive 058-v1 distincte", flush=True)


def reseau(p, a):
    """Les sommets communs, y compris au milieu d'un parcours, font jonction."""
    n = a["etage"]
    graphe = collections.defaultdict(set)
    liste = p.plan["voies"]
    for v in liste:
        points = v["trace"]
        if not 2 <= len(points) or not longueur(v):
            diagnostic(n, "Tronçon vide " + v["titre"])
        for x, y in points:
            if math.hypot(x, y) > p.rayon:
                diagnostic(n, f"Sortie du disque {(x, y)} sur {v['titre']}")
        for u, w in zip(points, points[1:]):
            graphe[tuple(u)].add(tuple(w))
            graphe[tuple(w)].add(tuple(u))
        for k in v["etapes"]:
            q = next(q for q in a["sites"] if q["id"] == k)
            ecart = min(math.dist(xy(q), pt) for pt in v["points"])
            if ecart > q["rayon"] * 2.7 + max(8, v["largeur"]):
                diagnostic(n, f"Accès à {k} trop éloigné sur {v['titre']}")
        if any(pt not in points for pt in v["points"]):
            diagnostic(n, "Sommet perdu sur " + v["titre"])
    debut = xy(p.sites["seuil"])
    vers = a["voies"][0]
    if n < 100:
        fin = xy(p.sites["tour"])
    else:
        # La voie du palais s'arrête sur le parvis, à 8 m du cercle enveloppe.
        tour = next(x for x in a["sites"] if x["id"] == "sommet")
        fin = [tour["x"], tour["y"] + tour["rayon"] + 8]
        if vers["etapes"][-1] != "sommet":
            diagnostic(n, "La flèche doit rester la dernière destination")
    if vers["trace"][0] != debut or vers["trace"][-1] != fin:
        diagnostic(n, "La traversée ne relie pas les deux seuils")
    vus, reste = set(), [tuple(debut)]
    while reste:
        x = reste.pop()
        if x not in vus:
            vus.add(x)
            reste.extend(graphe[x] - vus)
    separes = [v["titre"] for v in liste if tuple(v["trace"][0]) not in vus]
    if separes:
        diagnostic(n, f"Tronçons isolés {separes}")
    grands = [x["longueur"] for x in p.plan["ponts"] if x["longueur"] > 160]
    if grands and n != 8:
        diagnostic(n, f"Tabliers à revoir {grands}")
    if n == 7 and (len(p.plan["ponts"]) != 3 or abs(5000 - longueur(liste[1])) > 150):
        diagnostic(n, "Contrôler les trois traversées et les 5 km de Lexio à Volupta")
    if n == 8 and (len(grands) != 2 or len(p.plan["ponts"]) != 2):
        diagnostic(n, "Il faut exactement deux ponts sur le lac")
    if n == 22:
        if abs(longueur(liste[3]) - math.pi * 500) > 85 or math.dist(xy(p.sites["bois"]), xy(p.sites["chalet"])) > 2100:
            diagnostic(n, "Contrôler la demi-rive et la distance au bois")
        if any(math.dist(q, xy(p.sites["falaises"])) < 550 for q in vus):
            diagnostic(n, "Une route entre sur le site isolé")
    if n == 6 and (len(p.plan["ponts"]) != 1 or abs(p.plan["ponts"][0]["trace"][0][1] + 2760) > 5):
        diagnostic(n, "Pont inattendu entre les cinq secteurs")
    return len(liste)


def liaison(p, n):
    if n != 3 and n-1 not in editions():
        return
    precedent = (CARTES / "002-v1") if n == 3 else dossier(n-1)
    sortie = lire_json(precedent / "atelier.json")["raccords"]["sortie"]["aplomb_m"]
    entree = p.cfg["raccords"]["entree"]
    matrice = entree.get("depuis_plan_precedent", [[1, 0], [0, 1]])
    x, y = sortie
    (r, s), (t, u) = matrice
    if abs(r*u-s*t-1) > 1e-8 or abs(r*r+s*s-1) > 1e-8 or abs(t*t+u*u-1) > 1e-8:
        diagnostic(n, "Le changement de repère doit conserver les longueurs et l’orientation")
    if math.dist([r*x+s*y, t*x+u*y], entree["aplomb_m"]) > 0.001:
        diagnostic(n, f"Seuil {entree['aplomb_m']} différent de la sortie {sortie}")


def distances(n, a, controles):
    """Recalcul indépendant du chemin sur tous les couples du disque."""
    graphe = collections.defaultdict(list)
    for v in a["voies"]:
        if v["mode"] == "combiné":
            continue
        for p, q in zip(v["trace"], v["trace"][1:]):
            p, q = tuple(p), tuple(q)
            l = math.dist(p, q)
            graphe[p].append((l, q))
            graphe[q].append((l, p))
    acces = [tuple(x) for x in controles["acces"]]
    if len(acces) != len(a["sites"]):
        diagnostic(n, "Nombre de départs")
    mesures = []
    for i, origine in enumerate(acces):
        site = a["sites"][i]
        portes = [q for v in a["voies"] if v["mode"] != "combiné" and site["id"] in v["etapes"] for q in v["points"]]
        d0 = min(math.dist(xy(site), q) for q in portes or graphe)
        if abs(d0 - math.dist(xy(site), origine)) > .00001:
            diagnostic(n, "Point du tracé pour " + site["id"])
        todo = [(0., origine)]
        connus = {}
        while todo:
            l, u = heapq.heappop(todo)
            if u in connus:
                continue
            connus[u] = l
            for dl, v in graphe[u]:
                if v not in connus:
                    heapq.heappush(todo, (l + dl, v))
        mesures.extend(connus[q] for q in acces[i+1:])
    if len(mesures) != len(controles["liaisons"]) or any(
            abs(l - t) > 1e-5 for l, t in zip(mesures, controles["liaisons"])):
        diagnostic(n, "Longueur minimale différente entre les lecteurs")
    return len(mesures)


def verifier(n, bilan):
    a = ouvrir(n)
    rep = dossier(n)
    p = Plateau(rep)
    if a["etage"] != n or a["edition"] != rep.name:
        diagnostic(n, "Édition incorrecte")
    source = next(x for x in table("etages") if int(x["etage"]) == n)
    if (a["K"], a["E"]) != (int(source["connaissance_pct"]), int(source["confiance_pct"])):
        diagnostic(n, "Les notes du lecteur ne correspondent plus à la fiche")
    if bool(a.get("proposition")) != (n in PROPOSITIONS):
        diagnostic(n, "Périmètre des cartes avec inventions isolées")
    if n in INDICES:
        attendus = {10: {"ville", "etal"}, 36: {"place", "portail"}, 65: {"chateau"}, 66: {"chateau"}}
        if {s["id"] for s in a["sites"] if s["origine"] == "œuvre"} != attendus[n]:
            diagnostic(n, "Revoir les motifs officiels de la carte libre")
    if bool(a.get("esquisse")) != (n in INVENTES) or a.get("horsSerie"):
        diagnostic(n, "Sélection des propositions, hors série exclu")
    if n in INVENTES:
        ids = {s["id"] for s in a["sites"]}
        reliés = {s for v in a["voies"] for s in v["etapes"]}
        if any(s["origine"] == "œuvre" for s in a["sites"]) or a["esquisse"]["image"] not in table("ambiances"):
            diagnostic(n, "Contrôler la provenance du dessin et de son éclairage")
        if ids != reliés or len(ids) < 12:
            diagnostic(n, f"Contrôler les haltes et les accès {ids - reliés}")
    for cle, voisin in (("entree", n-1), ("sortie", n+1)):
        if 58 in (n, voisin) and "Hors série" in p.cfg["raccords"][cle].get("statut", ""):
            diagnostic(n, "La jonction du 058 doit relier le plan actuel")
    if sorted(v["id"] for v in a["haltes"]) != sorted(a["vues"]):
        diagnostic(n, "Haltes et feuille de peintures")
    if len(set(a["vues"])) != 4 or not set(a["vues"]) <= p.sites.keys():
        diagnostic(n, "Adresses des études d’ambiance")
    for nom in ("plan.webp", "lecteur.jpg", "apercu.webp", "ambiances.webp"):
        if (rep / nom).stat().st_size < 2000:
            diagnostic(n, nom + " incomplet")
    geo = next(x for x in table("superficies") if int(x["etage"]) == n)
    if abs(float(geo["diametre_equivalent_m"]) - 2 * p.rayon) > 10:
        diagnostic(n, "Le diamètre ne correspond pas au tableau des superficies")
    if p.rayon != a["rayon"] or len(a["sites"]) != len(p.sites):
        diagnostic(n, "Nombre de lieux ou rayon différent")
    fiche = lire(RACINE / f"etages/{n:03}.md")
    motif = (r"https://github\.com/goldaj/aincrad-visual-references/blob/"
             r"[a-f0-9]{40}/etages/" + f"{n:03}" + r"/(?:light-novel|anime)/[\w.-]+\.jpg")
    for site in a["sites"]:
        for legende, url in site.get("images", []):
            if (not re.fullmatch(motif, unquote(url, errors='strict')) or f"]({url})" not in fiche or
                    not re.match(r"(AJ\d{2} \d\d:\d\d|F\d+ p\. \d+) · .+", legende)):
                diagnostic(n, "Consulter la référence de " + site["id"] + " · " + legende)
            bilan["images"] += 1
        if site.get("images"):
            bilan["lieux_illustres"] += 1
        ids = site["lectures"] + site["cotes"] + site["fans"]
        if not set(ids) <= a["refs"].keys():
            diagnostic(n, "Renvoi manquant pour " + site["id"])
        if not ids and site["origine"] not in {"projet", "invention"}:
            diagnostic(n, "Attribution sans référence " + site["id"])
        if n in PROPOSITIONS:
            creation = site["origine"] == "invention"
            if not site.get("invention") or any(bool(site.get(k)) == creation for k in ("pointDepart", "extrapolation")):
                diagnostic(n, f"Part de création mal qualifiée pour {site['id']}")
            if creation and (ids or site["position"] or site["aspect"]):
                diagnostic(n, f"Appui documentaire affecté à une invention pour {site['id']}")
        if not site["interpretation"] or site["origine"] not in ORIGINES:
            diagnostic(n, "Interprétation manquante")
    for k, appui in a["refs"].items():
        if not appui["sources"] or not set(appui["sources"].split()) <= a["sources"].keys():
            diagnostic(n, f"Contrôler {k}")
    liaison(p, n)
    nb = reseau(p, a)
    if a["objets"] != [[r[k] for k in ("type", "x", "y", "largeur", "profondeur", "rotation")]
                        for r in p.objets.values()]:
        diagnostic(n, "Répertoire d’emprises différent")
    if a["voies"][-nb:] != p.plan["voies"] or any(
            a[cle] != p.plan[cle] for cle in ("rues", "villes", "ponts", "formes", "lacs", "rivieres")):
        diagnostic(n, "Tracés différents")
    cadres = [p.cadrer(lieu=k, cote=100) for k in p.sites]
    cadres += [p.cadrer(lieu=k, cote=250) for k in a["vues"]]
    cadres.extend([p.cadrer(objet=next(iter(p.objets))), p.cadrer(xy=(p.rayon-1.25, 0), cote=500),
                   p.cadrer(xy=(-4.63, 23.27), cote=500), p.cadrer(xy=(0, -p.rayon), cote=250)])
    b = json.loads(subprocess.run(["node", str(ICI / "verifier.cjs"), str(n)], check=True,
        input=json_court([vars(c) for c in cadres]).encode(), capture_output=True).stdout)
    bilan["paires"] += distances(n, a, b["reseau"])
    bilan.update(b["ruelles"])
    bilan.update(b["assises"])
    bilan.update(b["coupes"])
    if len(b["zones"]) != len(cadres) or (n < 100 and b["max"] >= 100):
        diagnostic(n, "Cadres ou plage d’altitude de projet à contrôler")
    for zone, c in zip(b["zones"], cadres):
        temoin = p.extraire(c)
        if zone != temoin:
            diagnostic(n, f"Écart dans {c} · " + ", ".join(k for k in temoin if temoin[k] != zone.get(k)))
        bilan["altitudes"] += zone["terrain"]["colonnes"] * zone["terrain"]["lignes"]
    bilan.update(cartes=1, lieux=len(p.sites), emprises=len(p.objets), voies=nb, cadres=len(cadres),
                 parcours=len(a["voies"]), sols=b["sols"], hors=p.relief.n**2-b["sols"], ponts=len(p.plan["ponts"]))
    bilan.update(s["origine"] for s in a["sites"])
    bilan.update(renvois=len(a["refs"]), haltes=len(a["haltes"]),
                 eau=sum(v["mode"] in ("canal","barque","nage") for v in a["voies"]))
    print(f"{n:03} · {len(p.sites)} lieux · {nb} voies · {len(p.objets)} emprises · "
          f"{b['min']} à {b['max']} m · {len(cadres)} cadres", flush=True)


if __name__ == "__main__":
    q = argparse.ArgumentParser(description=__doc__)
    q.add_argument("etages", type=int, nargs="*")
    selection = q.parse_args().etages
    if not selection:
        couverture()
        selection = editions()
    totaux = collections.Counter()
    erreurs = []
    for n in selection:
        try:
            verifier(n, totaux)
        except (ValueError, KeyError, FileNotFoundError, subprocess.CalledProcessError) as e:
            erreurs.append(str(e))
            print("ÉCHEC", str(e), flush=True)
            if getattr(e, "stderr", None):
                print(e.stderr.decode("utf-8", "replace")[:800])
    print("Bilan des disques vérifiés", dict(totaux))
    if erreurs:
        raise SystemExit(1)
