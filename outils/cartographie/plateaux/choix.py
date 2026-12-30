"""Éditions 2D de l’atlas. Compiler les choix éditoriaux avant de dessiner."""
import argparse
import base64
import csv
import gzip
import hashlib
import json
import math
import os
import re
import subprocess
from pathlib import Path
from functools import lru_cache

from interieurs import compiler as niveaux_tour, lire_specification

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
CARTES = RACINE / "docs" / "cartes"
WEB = "https://github.com/goldaj/aincrad"
REGISTRE = WEB + "/tree/main/docs/cartes/"
ORIGINES = {"œuvre": "Œuvre officielle", "fans": "Proposition de fans", "projet": "Extrapolation", "invention": "Invention"}
# Ces quatre cartes publient aussi le raisonnement par lieu, y compris les motifs non localisables.
INDICES = (10, 36, 65, 66)
# Liste d’édition fixe. Une découverte ultérieure demande une relecture.
INVENTES = (
    12, 13, 14, 15, 16, 17, 18, 21, 23, 24, 26, 29, 30, 31, 32, 33, 34, 37,
    38, 41, 42, 43, 44, 45, 51, 52, 53, 54, 58, 60, 62, 63, 64, 67, 68, 69,
    70, 71, 73, *range(76, 100),
)
PROPOSITIONS = INDICES + INVENTES
CERCLES = "arbre tronc tour roche moulin fontaine dome puits tente vasque kiosque statue pilier".split()


def lire(path):
    return path.read_text(encoding="utf-8-sig")


def ecrire(path, texte):
    path.write_text(texte.rstrip() + "\n", encoding="utf-8", newline="\n")


def json_court(obj):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def json_long(path, obj):
    ecrire(path, json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2))


@lru_cache(None)
def table(nom):
    with (RACINE / "donnees" / (nom + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, strict=True))


def sauver(path, lignes):
    with path.open("w", encoding="utf-8", newline="") as f:
        doc = csv.DictWriter(f, fieldnames=lignes[0], lineterminator="\n")
        doc.writeheader()
        doc.writerows(lignes)


def editions():
    return [n for n in range(3, 101) if (dossier(n) / "composition.txt").is_file()]


def dossier(n):
    return CARTES / ("058-v2" if n == 58 else f"{n:03}-v1")


def lectures(n, rep):
    # Un rang L est propre à son édition. Une ligne nouvelle ne déplace aucune ancienne.
    ordre = rep / "ordre-lectures.txt"
    memoire = lire(ordre).splitlines() if ordre.exists() else []
    groupes = {}
    rangs = ["Description ou localisation", "Scène recoupée avec le roman", "Indice conditionnel"]
    if n == 10:
        # L'annonce d'AJ03 indique une activité, sans montrer la ferme ni son paysage.
        rangs.append("Contexte sans paysage")
    for ligne in sorted((r for r in table("priorite_jp") if r["usage"] in rangs),
                        key=lambda r: rangs.index(r["usage"])):
        if ligne["etage"] != f"{n:03}":
            continue
        cle = hashlib.sha256((ligne["repere"] + "|" + ligne["sources"]).encode()).hexdigest()[:20]
        if cle in groupes:
            raise ValueError(f"{n} · repère répété {ligne['repere']}")
        groupes[cle] = ligne
    absents = set(memoire) - groupes.keys()
    if absents or len(set(memoire)) != len(memoire):
        raise ValueError(f"{n} · consulter les renvois L avant de changer {absents}")
    memoire.extend(k for k in groupes if k not in memoire)
    ecrire(ordre, "\n".join(memoire))
    return {f"L{i:03}": groupes[k] for i, k in enumerate(memoire, 1)}


def appuis(n, rep):
    cle = f"{n:03}"
    ls = {} if n in INVENTES else lectures(n, rep)
    if ls:
        sauver(rep / "donnees/lectures.csv", [dict(id=k, **r) for k, r in ls.items()])
    else:
        ecrire(rep / "donnees/lectures.csv", "id," + lire(RACINE / "donnees/priorite_jp.csv").splitlines()[0])
    refs = {k: dict(type=r["niveau_de_verification"], support=("Indice conditionnel · " if r["usage"] == "Indice conditionnel" else "") + r["support"], texte=r["constat"],
                    passage=r["repere"], sources=r["sources"]) for k, r in ls.items()}
    for k, r in ls.items():
        if r["usage"] == "Contexte sans paysage":
            refs[k]["support"] = "Contexte sans paysage · " + r["support"]
    for c in table("cotes"):
        if c["etage_ou_portee"] in (cle, "Château"):
            refs[c["id"]] = dict(type=c["origine"], support=c["statut"],
                                 texte=c["lieu"] + " · " + c["dimension"] + " · " + c["lecture"],
                                 passage=c["passage"], sources=c["sources"])
    for f in table("propositions_fans"):
        if f["etage"] == cle and f["usage_propose"] in ("Raccord", "Détail", "Ambiance", "Implantation", "Libre"):
            refs[f["id"]] = dict(type=f["auteur_ou_collectif"], support=f["support"],
                                 texte=f["proposition"], passage=f["secteur"], sources=f["sources_fans"])
    return refs


def lecture_ids(cles):
    if cles == "-":
        return []
    return [f"L{int(k):03}" if k.isdecimal() else k for k in cles.split(",")]


def visuels(n):
    """Réutiliser exclusivement les liens directs déjà documentés dans la fiche."""
    fiche = lire(RACINE / f"etages/{n:03}.md")
    motifs = (r"\[([^\]]+)\]\((https://github.com/goldaj/aincrad-visual-references/blob/"
              r"[0-9a-f]{40}/etages/" + f"{n:03}" +
              r"/(?:anime|light-novel)/((?:AJ\d\d|F\d+)-(?:\d{7}|p\d{3}))-[^()\s]+\.jpg)\)")
    choix = {}
    for legende, url, cle in re.findall(motifs, fiche):
        oeuvre, instant = cle.split("-")
        if oeuvre.startswith("AJ"):
            minutes, secondes = divmod(int(instant)//1000, 60)
            mention = f"{oeuvre} {minutes:02}:{secondes:02}"
        else:
            mention = f"{oeuvre} p. {int(instant[1:])}"
        legende = re.sub(r"^(?:(?:AJ\d\d|F\d+) )?(?:\d+:\d+|p\. \d+)\s*[·—-]\s*", "", legende)
        legende = legende.removeprefix(cle).lstrip(" ·—-").replace(" (privé)", "")
        legende = legende.replace(" ; ", " · ").replace(" : ", " · ")
        if cle in choix and choix[cle][1] != url:
            raise ValueError(f"{n} · plusieurs images pour {cle}")
        choix[cle] = [mention + " · " + legende, url]
    return choix


def compiler(n):
    rep = dossier(n)
    out = rep / "donnees"
    out.mkdir(exist_ok=True)
    ref = appuis(n, rep)
    images = visuels(n)
    officiel = next(x for x in table("etages") if int(x["etage"]) == n)
    geo = next(x for x in table("superficies") if int(x["etage"]) == n)
    rayon = round(float(geo["diametre_equivalent_m"]) / 20) * 10
    ident = f"{n:03}"
    a = dict(etage=n, edition=rep.name, registre=REGISTRE + rep.name + "/donnees",
             rayon=rayon, aireSource=float(geo["minimum_km2"]), K=int(officiel["connaissance_pct"]),
             E=int(officiel["confiance_pct"]), synthese=officiel["synthese"],
             noms={x["lieu"]: x["japonais"] for x in table("lieux") if x["etage"] == ident and x["japonais"]},
             sites=[], haltes=[], voies=[], parcours=[], paliers=[], rampes=[], massifs=[], zones=[], lacs=[], rivieres=[], formes=[])
    if n == 58:
        # La synthèse de l'ancien témoin qualifie la V1 archivée. La V2 est une création.
        a["synthese"] = ("Le récit japonais réédité et le manga placent la montagne au 55ᵉ. "
                         "La forme du lac vient d’Integral Factor. Aucun lieu n’est retenu comme établi au 58ᵉ.")
    points = {}
    noms_lies = {}
    ecartes = {}
    if n in PROPOSITIONS:
        a["proposition"] = True
    vues = rep / "ambiances.txt"
    a["vues"] = lire(vues).splitlines()[0].split() if vues.exists() else []
    def xy(s):
        if s in points:
            return points[s]
        u, v = map(float, s.split(","))
        return [u, v]
    for num, ligne in enumerate(lire(rep / "composition.txt").splitlines(), 1):
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        cmd, *notes = [t.strip() for t in ligne.split("|")]
        op, *t = cmd.split()
        try:
            if op in ("titre", "accroche", "choix", "reserve"):
                a[op], = notes
            elif op == "climat":
                famille, episode, instant, *encres = t
                if n not in INVENTES or len(encres) != 6 or not all(re.fullmatch("[0-9a-f]{6}", s) for s in encres):
                    raise ValueError("Jeu de couleurs du dessin à vérifier")
                extrait, = (r for r in table("ambiances") if r["episode"] == episode and r["minutage"] == instant)
                a["esquisse"] = dict(famille=famille, palette=encres, image=extrait, parti=notes[0])
            elif op == "v":
                cle, = t
                titre, description = notes
                a["haltes"].append(dict(id=cle, titre=titre, texte=description))
            elif op == "n":
                nom, = notes
                if nom in noms_lies:
                    raise ValueError(f"{nom} · nom déjà lié")
                noms_lies[nom], = t
            elif op == "ecarter":
                nom, motif = notes
                if not nom or not motif or nom in ecartes:
                    raise ValueError("Écart de graphie à expliciter")
                ecartes[nom] = motif
            elif op == "q":
                cle, = t
                appui, prolongement = notes
                site = next((p for p in a["sites"] if p["id"] == cle), None)
                if (not site or site["origine"] == "invention" or "pointDepart" in site
                        or not appui or not prolongement):
                    raise ValueError("Séparer le point de départ de son prolongement")
                site.update(pointDepart=appui, extrapolation=prolongement)
            elif op == "sol":
                biome, niveau, force, bois, toits = t
                a["sol"] = dict(biome=biome, niveau=float(niveau), force=float(force),
                                bois=int(bois), toits=toits)
            elif op == "p":
                id_, x, y, dessin, r, rang, taux, sources = t
                if id_ == "plateau":
                    raise ValueError("Identifiant réservé au centre du disque dans le lecteur de l’atelier")
                if id_ in points or not re.fullmatch(r"[a-z0-9-]+", id_):
                    raise ValueError("Identifiant répété ou mal formé")
                x, y, r = map(float, (x, y, r))
                if math.hypot(x, y) > rayon or r <= 0:
                    raise ValueError("Repère hors disque ou rayon invalide")
                points[id_] = [x, y]
                nom, parti = notes
                pos, aspect = map(int, taux.split("/"))
                if not 0 <= min(pos, aspect) <= max(pos, aspect) <= 100:
                    raise ValueError("Confiance hors limites")
                # Une lecture peut inspirer un motif sans en établir l'existence.
                extrapole = sources.startswith("~")
                ids = [] if sources == "!" else lecture_ids(sources.removeprefix("~"))
                for k in ids:
                    if k not in ref:
                        raise ValueError("Renvoi à contrôler " + k)
                certain = n != 58 and any(k.startswith("L") and not ref[k]["support"].startswith(("Indice conditionnel", "Contexte sans paysage")) for k in ids)
                if n != 58 and not any(k.startswith("L") for k in ids):
                    certain = any(k.startswith("C") and ref[k]["support"] not in ("Variante", "À vérifier") for k in ids)
                orig = "œuvre" if certain and not extrapole else ("fans" if any(k[0] == "F" for k in ids) else "projet")
                if sources == "!":
                    orig = "invention"
                a["sites"].append(dict(id=id_, titre=nom, x=x, y=y, dessin=dessin, rayon=r,
                                       rang=int(rang), position=pos, aspect=aspect,
                                       origine=orig, interpretation=parti,
                                       lectures=[k for k in ids if k.startswith("L")],
                                       cotes=[k for k in ids if k.startswith("C")],
                                       fans=[k for k in ids if k.startswith("F")]))
            elif op == "j":
                lieu, *cles = t
                if lieu not in points or not cles or len(set(cles)) != len(cles):
                    raise ValueError("Affectation des visuels à revoir")
                site = next(p for p in a["sites"] if p["id"] == lieu)
                if "images" in site:
                    raise ValueError(f"{lieu} · grouper les liens d’un lieu")
                site["images"] = [images[k] for k in cles]
            elif op == "r":
                mode, largeur, *noeuds = t
                titre, = notes
                def ancre(noeud):
                    if "@" not in noeud:
                        return xy(noeud)
                    identifiant, position = noeud.split("@")
                    if identifiant not in points:
                        raise ValueError("Étape inconnue " + identifiant)
                    return xy(position)
                a["voies"].append(dict(mode=mode, largeur=float(largeur), titre=titre,
                                       points=[ancre(p) for p in noeuds],
                                       etapes=[p.split("@")[0] for p in noeuds if p.split("@")[0] in points]))
            elif op == "t":
                titre, = notes
                a["parcours"].append(dict(mode="combiné", titre=titre, troncons=list(map(int, t))))
            elif op == "e":
                a["rivieres"].append([float(t[0]), [xy(p) for p in t[1:]]])
            elif op == "h":
                point, cible, plat, raccord = t
                a["paliers"].append([*xy(point), float(cible), float(plat), float(raccord)])
            elif op == "i":
                troncon, portee, *z = t
                v = a["voies"][int(troncon)-1]
                if not 1 <= int(troncon) <= len(a["voies"]) or float(portee) < 20 or len(z) != len(v["points"]):
                    raise ValueError(f"{n} · vérifier la rampe {troncon}")
                a["rampes"].append(dict(troncon=int(troncon), portee=float(portee), z=list(map(float, z))))
            elif op == "m":
                mode, largeur, haut, *noeuds = t
                a["massifs"].append([mode, float(largeur), float(haut), [xy(p) for p in noeuds]])
            elif op in ("z", "l"):
                mode, x, y, rx, ry, angle = t
                a["zones" if op == "z" else "lacs"].append([mode, *map(float, (x, y, rx, ry, angle))])
            elif op == "f":
                mode, largeur, *points_ = t
                a["formes"].append([mode, float(largeur), [xy(p) for p in points_]])
            else:
                raise ValueError(f"Instruction inconnue {op}")
        except (ValueError, KeyError) as err:
            raise ValueError(f"Étage {n} · ligne {num} · {ligne[:90]} · {err}") from err
    a["graphies"] = {}
    par_titre = {q["titre"]: q["id"] for q in a["sites"]}
    for v in table("lieux"):
        if v["etage"] != ident:
            continue
        nom = v["lieu"]
        if nom in ecartes:
            a.setdefault("horsPlan", []).append(dict(nom=nom, japonais=v["japonais"], motif=ecartes.pop(nom)))
            continue
        cle = noms_lies.pop(nom, par_titre.get(nom))
        if cle not in points or cle in a["graphies"]:
            raise ValueError(f"{ident} · rattacher la graphie de {nom} à un lieu")
        a["graphies"][cle] = dict(nom=nom, japonais=v["japonais"], statut=v["appui_graphie"],
                                    variantes=v["autres_formes"], sousTitre=v["sous_titres_en"],
                                    limite=v["situation_et_limite"], sources=v["sources"], ecarts=v["ecarts"])
    if noms_lies or ecartes:
        raise ValueError(f"{ident} · lieu absent du registre {noms_lies} {ecartes}")
    if n in PROPOSITIONS:
        for p in a["sites"]:
            libre = p["origine"] == "invention"
            if libre and (p["position"] or p["aspect"]):
                raise ValueError(f"{ident} · pas de confiance documentaire pour {p['id']}")
            if libre == bool(p.get("pointDepart")):
                raise ValueError(f"{ident} · qualifier la part de création de {p['id']}")
    if len(a["haltes"]) != 4 or len(set(a["vues"])) != 4 or len(a["vues"]) != 4 or \
            {v["id"] for v in a["haltes"]} != set(a["vues"]):
        raise ValueError(f"{n} · quatre haltes distinctes attendues pour la peinture")
    for cle in a["vues"]:
        if cle not in points:
            raise ValueError(f"{n} · vue inconnue {cle}")
    for cle in ("titre", "accroche", "choix", "reserve", "sol"):
        if not a.get(cle):
            raise ValueError(cle)
    if a.get("proposition"):
        for p in a["sites"]:
            p["invention"] = p["interpretation"]
            p.setdefault("pointDepart", "")
            p.setdefault("extrapolation", "")
            p["interpretation"] = " ".join(s for s in (p["extrapolation"], p["invention"]) if s)
    utilises = {k for p in a["sites"] for k in p["lectures"] + p["cotes"] + p["fans"]}
    a["refs"] = {k: v for k, v in ref.items() if k in utilises}
    codes = {s for r in a["refs"].values() for s in r["sources"].split()}
    codes.update(s for v in a["graphies"].values() for s in v["sources"].split())
    a["sources"] = {r["id"]: [r["famille"], r["consultation"], r["langue"], r["lien_ou_concordance"]]
                    for r in table("sources") if r["id"] in codes}
    if codes - a["sources"].keys():
        raise ValueError(f"Codes de source absents · {codes - a['sources'].keys()}")
    def texte(p, cle):
        return " ".join(ref[k]["texte"] for k in p[cle])
    sauver(out / "reperes.csv", [dict(id=p["id"], nom=p["titre"], motif=p["dessin"],
            appui_principal=ORIGINES[p["origine"]], x_est_m=p["x"], y_sud_m=p["y"],
            rayon_indicatif_m=p["rayon"], confiance_implantation_pct=p["position"],
            confiance_detail_pct=p["aspect"], statut_coordonnees="interprétation",
            oeuvres=texte(p, "lectures"), lecteurs=texte(p, "fans"), interpretation=p["interpretation"],
            lectures=" ".join(p["lectures"]), cotes=" ".join(p["cotes"]), propositions=" ".join(p["fans"]),
            **(dict(point_depart=p.get("pointDepart", ""), extrapolation=p.get("extrapolation", ""),
                    invention=p["invention"]) if n in PROPOSITIONS else {}))
            for p in a["sites"]])
    if n in INVENTES and ("esquisse" not in a or any(p["origine"] == "œuvre" for p in a["sites"])):
        raise ValueError(f"{n} · une proposition ne prouve aucun lieu")
    a["disques"] = CERCLES + {10: ["cuve"], 36: ["tuyau"], 38: ["colombier"], 65: ["soupirail", "poivriere"],
                              66: ["pinacle"], 100: ["fleche"]}.get(n, [])
    def seuil(k):
        x, y = points[k]
        return dict(id=k, aplomb_m=[x, y], passage_dans_la_dalle_m=None)
    raccords = dict(statut="Aplombs de conception. Les altitudes de deux plateaux ont des zéros distincts.",
                    entree=dict(**seuil("seuil"), depuis_etage=n-1))
    if n in (7, 8):
        # Rotation de repère sans déplacer le puits, ni changer l'échelle.
        raccords["entree"]["depuis_plan_precedent"] = [[0.6, 0.8], [-0.8, 0.6]]
    if n < 100:
        raccords["sortie"] = dict(**seuil("tour"), vers_etage=n+1)
    atelier = dict(format="aincrad.plateau/1", edition=rep.name, etage=n,
                   disques=a["disques"], registre=a["registre"], relief=dict(pas=10, zero_cm=6400),
                   mosaique=dict(colonnes=1, colonnes_details=1), raccords=raccords)
    spec = lire_specification(rep)
    if spec:
        tour = next(p for p in a["sites"] if p["id"] == spec["lieu"])
        serie = [f"tour-{j:02}" for j in range(1, len(spec["niveaux"])+1)]
        atelier["series"] = dict(tour=dict(titre=spec["titre"], diametre=2*tour["rayon"], niveaux=serie))
        raccords["sortie"].update(niveau=serie[-1], z_dans_tour_m=spec["hauteur"])
    json_long(rep / "atelier.json", atelier)
    return a


def dessiner(n, rapide=False):
    a = compiler(n)
    out = dossier(n) / "donnees"
    subprocess.run(["node", str(ICI / "dessiner.cjs"), str(out), "texte" if rapide else "disque"],
                   input=json_court(a).encode(), check=True)
    # La grille commune du 001 renvoie par défaut à sa propre fabrication.
    fichier = out / "hauteurs.js"
    corps = lire(fichier).split("window.MNT=", 1)[1]
    ecrire(fichier, "// Terrain interprété. Encodage dans outils/cartographie/grille.cjs.\nwindow.MNT=" + corps)
    traces = json.loads(lire(out / "traces.json"))
    a.update({k: traces[k] for k in ("villes", "voies", "ponts", "rues")})
    for v in a["parcours"]:
        it = []
        noms = []
        for i in v["troncons"]:
            etape = a["voies"][i - 1]
            if it and it[-1] != etape["trace"][0]:
                raise ValueError(f"{n} · jonction du tronçon {i} à revoir")
            it.extend(etape["trace"][1 if it else 0:])
            for k in etape["etapes"]:
                if not noms or noms[-1] != k:
                    noms.append(k)
        v.update(trace=it, etapes=noms)
    a["voies"] = a.pop("parcours") + a["voies"]
    spec = lire_specification(dossier(n))
    if spec:
        tour = next(p for p in a["sites"] if p["id"] == spec["lieu"])
        a["interieurs"] = niveaux_tour(dict(spec, destination=n+1), [tour["x"], tour["y"]], tour["rayon"], a["voies"][0]["trace"])
        dims = {k for q in a["interieurs"].values() for k in q["dims"]}
        a["cotes_interieures"] = {c["id"]: {k: c[k] for k in ("dimension", "lecture", "origine", "statut", "passage")}
                                  for c in table("cotes") if c["id"] in dims}
        json_long(out / "interieurs.json", dict(
            repere="Mètres du dessin. X vers l’est, Y vers le sud, Z depuis le premier sol de la tour. "
                   "L’aplomb de la sortie est commun aux deux disques. Leurs altitudes locales diffèrent.",
            interiors=a["interieurs"]))
    with (out / "implantations.csv").open(encoding="utf-8") as f:
        a["objets"] = [[r[0], *map(float, r[1:6])] for r in list(csv.reader(f))[1:]]
    charge = base64.b64encode(gzip.compress(json_court(a).encode(), mtime=0)).decode()
    ecrire(out / "atlas.js", f'window.EDITION="{charge}";')
    ambiances = base64.b64encode((dossier(n) / "ambiances.webp").read_bytes()).decode()
    ecrire(out / "ambiances.js", f'window.AMBIANCES="data:image/webp;base64,{ambiances}";')
    return a


def premiers():
    # Relier le nom de la fiche au repère déjà choisi dans chaque ancienne
    # édition. Ces données servent à la recherche, sans réécrire leurs lecteurs.
    correspondance = {"Champ ouest": "prairie", "Place du portail de la Cité": "place",
                      "Église du district est 7": "eglise", "Escarpement de Dalhari": "dalhari",
                      "Village isolé du livret": "rezeru", "Forêt avant la tour": "sylve"}
    anciens = []
    for n, (edition, titre, version) in enumerate((
        ("001-v2", "La Cité du Départ", "V2"), ("002-v1", "Les terres en table", "V1")
    ), 1):
        with (CARTES / edition / "donnees/reperes.csv").open(encoding="utf-8-sig", newline="") as f:
            noms = [[r["id"], r["nom"]] for r in csv.DictReader(f, strict=True)]
        ids = {k for k, _ in noms}
        if len(noms) != len(ids) or any(not re.fullmatch(r"[a-z0-9-]+", k) for k in ids):
            raise ValueError(f"{edition} · identifiant de lieu")
        titres = {t: k for k, t in noms}
        alias = {}
        for r in table("lieux"):
            if r["etage"] != edition[:3]:
                continue
            nom = r["lieu"]
            cle = titres.get(nom) or correspondance.get(nom)
            if cle not in ids or cle in alias:
                raise ValueError(f"{edition} · rattacher {nom} à sa carte")
            alias[cle] = " ".join(dict.fromkeys(r[k] for k in
                ("lieu", "japonais", "autres_formes", "sous_titres_en") if r[k]))
        anciens.append(dict(n=n, titre=titre, nom=edition, v=version, noms=noms, alias=alias))
    return anciens


def sommaire():
    pinceaux = lire(ICI.parent / "pinceaux.cjs").replace("module.exports = function", "const Pinceaux = function")
    ecrire(CARTES / "lecteur/pinceaux.js", pinceaux)
    ciel = base64.b64encode((CARTES / "002-v1/vues/ciel.webp").read_bytes()).decode()
    entrees = []
    for n in editions():
        out = dossier(n) / "donnees"
        if not (out / "atlas.js").exists():
            continue
        obj = ouvrir(n)
        entrees.append(dict(n=n, creation=bool(obj.get("esquisse")), horsSerie=bool(obj.get("horsSerie")), titre=obj["titre"], nom=obj["edition"], rayon=obj["rayon"],
                             noms=[[p["id"], p["titre"]] for p in obj["sites"]],
                             alias={cle: " ".join(dict.fromkeys(t[k] for k in ("nom", "japonais", "variantes", "sousTitre") if t[k]))
                                    for cle, t in obj["graphies"].items()},
                             cotes={k: v["texte"] for k, v in obj["refs"].items() if k.startswith("C")}))
    ancien = CARTES / "058-v1/donnees/atlas.js"
    obj = json.loads(gzip.decompress(base64.b64decode(lire(ancien).split('"')[1])))
    archive = dict(n=58, horsSerie=True, titre=obj["titre"], nom="058-v1", rayon=obj["rayon"],
                   noms=[[p["id"], p["titre"]] for p in obj["sites"]], alias={}, cotes={})
    diametres = [round(float(r["diametre_equivalent_m"])) for r in table("superficies")]
    ecrire(CARTES / "plateaux.js", "window.PLATEAUX=" + json_court(entrees) +
           ";\nwindow.ARCHIVE58=" + json_court(archive) + ";\nwindow.PREMIERS=" + json_court(premiers()) + ";\nwindow.FORME=" + json_court(diametres) + ';\nwindow.CIEL="data:image/webp;base64,' + ciel + '";')


def ouvrir(n):
    data = lire(dossier(n) / "donnees/atlas.js").split('"')[1]
    return json.loads(gzip.decompress(base64.b64decode(data)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("etages", type=int, nargs="*")
    parser.add_argument("--texte", action="store_true", help="Conserver le terrain et le semis")
    parser.add_argument("--lire", action="store_true", help="Vérifier le catalogue avant le dessin")
    args = parser.parse_args()
    for etage in args.etages or editions():
        print(f"Plateau {etage:03}", flush=True)
        if args.lire:
            compiler(etage)
        else:
            dessiner(etage, args.texte)
    if not args.lire:
        sommaire()
