"""Validation des lots Blender et des ressources CC0, production de la notice livrée."""

from pathlib import Path
import hashlib
import json
import math
import re
import sys
import struct
import zlib

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "outils"))
from atelier3d.commun import scene_assets  # noqa: E402
sys.path.insert(0, str(RACINE / "outils/plateau"))
from contacts_002 import produire as controler_sol_002  # noqa: E402
from pavage_002 import Plan as Pavage  # noqa: E402
from verifier_quartiers import verifier_004  # noqa: E402

SOURCES = RACINE / "sources/horunka"
ART = RACINE / "jeu/art"


def catalogue():
    for index, nom in enumerate(("surfaces", "nature")):
        fichier = SOURCES / (nom + ".json")
        for i, element in enumerate(json.loads(fichier.read_text(encoding="utf-8"))):
            if index:
                identifiant, titre = element["id"], element["nom"]
                chemins = element["fichiers"]
                lieu = ART / nom / identifiant
            else:
                if element["couche"] != i or set(element["textures"]) != {
                    "albedo",
                    "normal",
                    "arm",
                    "hauteur",
                }:
                    raise ValueError(f"{nom} · couche incohérente {i}")
                identifiant, titre = element["asset"], element["titre"]
                chemins = {k + ".jpg": v for k, v in element["textures"].items()}
                lieu = ART / nom / element["matiere"]
            if (
                not re.fullmatch(r"[a-z0-9_]+", identifiant)
                or element["source"] != "https://polyhaven.com/a/" + identifiant
            ):
                raise ValueError(f"{nom} · source à contrôler {i}")
            if element["licence"] not in ("CC0-1.0", "https://polyhaven.com/license"):
                raise ValueError(f"{nom} · vérifier la licence de {identifiant}")
            yield lieu, chemins, titre, ", ".join(element["auteurs"]), element["source"]


def verifier_geometrie(art=ART):
    """Le profil précise les groupes Blender, les canaux et le format du jeu."""
    contrat = json.loads(Path(__file__).with_name("contrat.json").read_text(encoding="utf-8"))
    resultat = scene_assets.audit(art.parent, contrat)
    nombre, faces, pieces = (resultat[k] for k in ("meshes", "triangles", "instances"))
    print(f"{nombre} maillages · {faces} triangles de base · {pieces} pièces placées.")
    return nombre, faces, pieces


def verifier_labyrinthe(registre, vallee):
    """Le dernier tour revient sur le même aplomb, douze mètres plus haut."""
    etages = registre["niveaux"]
    if registre["format"] != "aincrad.labyrinthe/1" or set(etages) != {str(i) for i in range(1,21)}:
        raise ValueError("Registre du labyrinthe du 002 incomplet")
    total = 0.
    for i in range(1,21):
        d = etages[str(i)]
        x,y,z = d["centre"]
        axe, cotes = d["axe"], d["cotes"]
        longueur = math.fsum(math.dist(a,b) for a,b in zip(axe,axe[1:]))
        if (d["numero"] != i or [x,z] != [1320,4270] or not math.isclose(y,(i-1)*4.6)
                or d["reperes"] != [222] or len(axe) != len(cotes)
                or len(axe)<4 or cotes[0]!=0 or abs(longueur-d["longueur"])>.00051
                or axe[0]!=d["bas"] or axe[-1]!=d["haut"]
                or (i<20 and cotes[-1]!=4.6)):
            raise ValueError(f"Géométrie des paliers du 002, niveau {i}")
        total += longueur
        if i==1:
            a,b=d["seuil"]
            u,_,v=vallee["centre"]
            if ([x+a-u,z+b-v,0]!=vallee["pistes"]["corne"][-1]
                    or [a,b]!=[-75,-100] or d["bas"]!=[-72.6,-96.8]):
                raise ValueError("Le vestibule du 002 ne rejoint plus le parvis")
        elif etages[str(i-1)]["haut"] != d["bas"]:
            raise ValueError(f"Rupture entre les niveaux {i-1} et {i} du 002")
    sommet=etages["20"]
    j=sommet["depart_spirale"]
    if (j!=6 or len(axe)!=j+289 or axe[j]!=[0,-116] or axe[-1]!=axe[j]
            or not math.isclose(y+cotes[-1],100.) or sommet["escaliers"] or sommet["volees"]):
        raise ValueError("Les deux aplombs de la galerie des racines divergent")
    for k in range(289):
        t = math.tau*k/288
        if (abs(cotes[j+k]-.04375*k)>.00001
                or math.dist(axe[j+k],(116*math.sin(t),-116*math.cos(t)))>.0001):
            raise ValueError(f"Galerie des racines, cote ou orientation du point {k}")
    print(f"Labyrinthe 002 · 20 volumes · 19 paliers · {total:.3f} m en plan · 72 seuils de la galerie")


def verifier_sombre(registre, foret):
    """Le dernier escalier du 003 débouche sur le seuil de l’îlot du 004."""
    etages = registre["niveaux"]
    if registre["format"] != "aincrad.sombre/1" or set(etages) != {str(i) for i in range(1,21)}:
        raise ValueError("Registre de la tour du 003 incomplet")
    total = 0.
    for i in range(1,21):
        d = etages[str(i)]
        x,y,z = d["centre"]
        axe, cotes = d["axe"], d["cotes"]
        longueur = math.fsum(math.dist(a,b) for a,b in zip(axe,axe[1:]))
        if (d["numero"] != i or [x,z] != foret["stations"][34][1:3] or not math.isclose(y,(i-1)*4.6)
                or d["reperes"] != [435] or len(axe) != len(cotes)
                or len(axe)<4 or cotes[0]!=0 or abs(longueur-d["longueur"])>.00051
                or axe[0]!=d["bas"] or axe[-1]!=d["haut"]
                or (i<20 and cotes[-1]!=4.6)):
            raise ValueError(f"Géométrie des paliers du 003, niveau {i}")
        total += longueur
        if i==1:
            a,b=d["seuil"]
            if ([x+a,z+b+3.5]!=foret["axe"][-1] or [a,b]!=[-10,107.5]
                    or d["bas"]!=[-10,106.23] or foret["poses"][34][:3]!=[-1090,14,-4029]):
                raise ValueError("Le vestibule du 003 ne rejoint plus le parvis")
        elif etages[str(i-1)]["haut"] != d["bas"]:
            raise ValueError(f"Rupture entre les niveaux {i-1} et {i} du 003")
    j=etages["20"]["depart_spirale"]
    if (len(axe)!=j+99 or axe[j]!=[0,6.69] or axe[-1]!=[0,0]
            or [x,z]!=[-1080,-4140] or not math.isclose(y+cotes[-1],100.)):
        raise ValueError("Passerelle vers la porte à la barque")
    for k in range(97):
        t = math.tau*k/48
        if (abs(cotes[j+k]-.13125*k)>.00001
                or math.dist(axe[j+k],(4.83*(math.cos(t)-1),6.69-4.83*math.sin(t)))>.0001):
            raise ValueError(f"Spirale du 003, cote ou orientation du point {k}")
    print(f"Tour du 003 · 20 volumes · 19 paliers · {total:.3f} m en plan · 96 marches de la spirale")


def verifier_foret(monde, plan, haut):
    """Les deux seuils et le chargement partiel de la forêt du 003."""
    x,y,z = haut["centre"]
    a,b = haut["haut"]
    if ([x+a,z+b] != [1320,4154] or abs(y+haut["cotes"][-1]-100.)>.001
            or plan["stations"][0][1:3]!=[1320,4154] or plan["poses"][0][:3]!=[1320,14,4151.6]
            or plan["axe"][-1]!=[-1090,-4029] or plan["stations"][34][1:3]!=[-1080,-4140]):
        raise ValueError("Aplombs du 002 vers le 003 ou arrivée à la tour sombre")
    if (len(plan["poses"])!=len(plan["stations"]) or len(plan["poses"])!=41
            or len(plan["departs"])!=1+len(plan["annexes"]) or len(plan["pontons"])!=4):
        raise ValueError("Registre de la forêt incomplet")
    nombres = [0]*5
    with (monde/"zumfut.bin").open("rb") as f:
        if struct.unpack("<4sIII", f.read(16))!=(b"ZF03",24,10,4920):
            raise ValueError("En-tête de la forêt du 003")
        for cle,(debut,n,plein,eau,*semis) in plan["secteurs"].items():
            if (f.tell()!=debut or not 0<=int(cle)<41**2 or len(semis)!=5 or eau not in (0,1)
                    or plein!=25*25*24+sum(semis)*48 or len(zlib.decompress(f.read(n)))!=plein):
                raise ValueError("Secteur de forêt illisible "+cle)
            nombres = [a+b for a,b in zip(nombres,semis)]
        if f.read(1) or nombres!=plan["semis"]:
            raise ValueError("Inventaire du semis du 003")
    if len(zlib.decompress((monde/"herbes_zumfut.bin").read_bytes()))!=985*985*3:
        raise ValueError("Appuis de la strate herbacée")
    print(f"Forêt 003 · {len(plan['secteurs'])} secteurs · {sum(nombres[:3])} arbres · 41 arrivées")


def verifier_traversee(art=ART):
    """Le dernier pas d'un niveau donne l'origine du suivant, même en descente."""
    chemins = ["ascension/parures", "urbus/vallee", "urbus/quartiers", "urbus/ouest", "urbus/sud", "urbus/levant", "urbus/marome", "urbus/bassin", "urbus/cuvette", "urbus/defile", "urbus/foret", "urbus/chaussee", "urbus/taran", "urbus/mare", "urbus/brume", "urbus/craie", "urbus/falun", "urbus/centre", "urbus/flanc", "urbus/terrasses", "urbus/dunes", "urbus/sables", "urbus/talweg", "urbus/oued", "urbus/jardin", "urbus/tranche"]
    chemins.extend(f"ascension/tour{i:02}" for i in range(2, 21))
    chemins.extend(f"labyrinthe/lab{i:02}" for i in range(1, 21))
    chemins.extend(f"sombre/sombre{i:02}" for i in range(1, 21))
    chemins.extend(verifier_004(art))
    chemins.extend("zumfut/"+nom for nom in ("sylve","entree","marche","septentrion","atelier","echoppes","camp_sud","camp_rive","camp_nord","borne","grotte","auges","dedale","levant_vert","couchant","chaumes","lauzes","dessell","rives","arete","passe","cuvette_verte","voile","galets","moulin","colliers","sureau","basalte"))
    profil = {
        "schema": "scene-3d/1",
        "glb": [f"art/{nom}.glb" for nom in chemins],
        "attributes": ["POSITION", "NORMAL", "COLOR_0", "TEXCOORD_0", "TEXCOORD_1"],
        "godot_import": True,
    }
    resultat = scene_assets.audit(art.parent, profil)

    def plan(nom):
        return json.loads((art.parent / "monde" / f"{nom}.json").read_text(encoding="utf-8"))

    tour = plan("passages")["lieux"]["Tour"]
    registre = plan("ascension")
    niveaux = registre["niveaux"]
    if registre["format"] != "aincrad.ascension/1" or set(niveaux) != {str(i) for i in range(2, 21)}:
        raise ValueError("Registre d’ascension incomplet")
    for n in range(2, 21):
        suivant = niveaux[str(n)]
        x, h, z = suivant["centre"]
        if (suivant["numero"] != n or [x, z] != [2751, -4501]
                or not math.isclose(h, 4.6*(n-1))
                or tour["axe"][-1] != suivant["axe"][0] or suivant["cotes"][0] != 0
                or len(suivant["axe"]) != len(suivant["cotes"])
                or (n < 20 and suivant["cotes"][-1] != 4.6)):
            raise ValueError(f"Tour, raccord du niveau {n} à contrôler")
        tour = suivant
    # Revenir en coordonnées de carte avant de comparer les deux plateaux.
    # Les origines de hauteur diffèrent de part et d'autre de la porte.
    x, h, z = tour["centre"]
    a, b = tour["axe"][-1]
    vallee = plan("urbus")
    u, _, v = vallee["centre"]
    i, j = vallee["axe"][0]
    if (not math.isclose(h + tour["cotes"][-1], 100.)
            or [x+a-2834, z+b+218] != [u+i, v+j] or [u+i, v+j] != [-83, -4353]
            or vallee["cotes"][0] != 32 or vallee["axe"][1][0] <= i
            or vallee["axe"][-1] != [0, 0] or vallee["cotes"][-1] != 3):
        raise ValueError("Raccord entre le colimaçon, le lacet est et la place d’Urbus")
    verifier_labyrinthe(plan("labyrinthe"), vallee)
    verifier_foret(art.parent / "monde", plan("zumfut"), plan("labyrinthe")["niveaux"]["20"])
    verifier_sombre(plan("sombre"), plan("zumfut"))
    verifier_abords(art, vallee)
    verifier_pistes(art.parent / "monde/chemins_urbus.bin", vallee)
    print(f"Tour et vallée · {len(chemins)} banques · {resultat['meshes']} maillages · 19 paliers et seuil 002.")


def verifier_pistes(chemin, vallee):
    """Le champ R8 garde un centre lisible dans les quatre directions des croisements."""
    atlas = Pavage(chemin.read_bytes())
    x0, z0, w, h = atlas.x, atlas.z, atlas.w, atlas.h
    n = 0
    for cle in vallee["pistes"]:
        for x, z, _ in vallee["pistes"][cle]:
            i, j = math.floor((x - x0) * 2), math.floor((z - z0) * 2)
            # Demi-mètre par texel. La valeur stockée est une distance au
            # centre du texel, ramenée à la largeur du chemin et arrondie en R8.
            dx, dz = x - (x0 + .5*i + .25), z - (z0 + .5*j + .25)
            limite = math.hypot(dx, dz) * 4.76 / vallee["largeurs"][cle] + 6 / 255
            if not (0 <= i < w and 0 <= j < h) or atlas.valeur(i, j) * 12 / 255 > limite + 1e-6:
                raise ValueError(f"Axe hors de la chaussée {cle} en {x}, {z}")
            n += 1
    for voie in vallee["marome"]["acces"] + vallee["marome"]["rues"] + vallee["taran"]["rues"]:
        for (x,z),(a,b) in zip(voie, voie[1:]):
            pas = math.ceil(math.hypot(a-x, b-z)*4)
            if pas <= 0:
                raise ValueError("Segment de rue vide")
            for k in range(pas+1):
                i, j = math.floor((x-x0+(a-x)*k/pas)*2), math.floor((z-z0+(b-z)*k/pas)*2)
                if not (0 <= i < w and 0 <= j < h) or atlas.valeur(i, j) * 12 / 255 > 1.14:
                    raise ValueError("Sentier interrompu dans le champ des chemins")
                n += 1
    print(n, "points du champ des chemins d’Urbus vérifiés.")


def verifier_abords(art, vallee):
    """Contrôle léger lors de la livraison, sans dépendance de dessin."""
    pistes = vallee["pistes"]
    nord = vallee["galerie"]["axe"]
    plans = vallee["plans_urbus"]
    if (len(nord) != 12 or nord[0] != [-44, 3, -92] or nord[2] != [-50, 3, -95]
            or nord[3] != [-50, -1, -101] or nord[-2:] != [[-50, -1, -139], [-50, 40, -139]]
            or vallee["ponts"][0] != [-50, -139]
            or plans["galerie"]["ligne"] != [[x, z] for x, _, z in nord]
            or plans["galerie"]["escaliers"] != [[2, 3, 20]]
            or plans["nef"]["escaliers"] != [[2, 3, 23], [4, 5, 23]]
            or plans["nef"]["ligne"][-1] != [34, 0]
            or vallee["annexes"][5][-1] != plans["galerie"]["ligne"][0]):
        raise ValueError("Urbus, vérifier les deux plans intérieurs, le puits et la crête")
    if (len(vallee["ponts"]) != 7 or len(vallee["stations"]) < 132
            or len(vallee["marome"]["acces"]) != 22
            or len(vallee["marome"]["batiments"]) != 25 or len(vallee["marome"]["rues"]) != 3
            or any(pistes[cle][0] != pistes["marome"][-1] for cle in ("mine", "bazar", "relais"))
            or pistes["dorsale"][0][:2] != vallee["annexes"][1][-1]
            or pistes["dorsale"][-1] != [1095, 950, 2.46]
            or vallee["rose"][::2] != [672, 695] or pistes["falun"][0][:2] != [673, 670]
            or set(pistes) != {"herbes", "croix", "marome", "ravin", "vallon", "desert", "pont", "creux", "liaison", "falun", "dorsale", "mine", "bazar", "relais", "couloir", "bassin", "defile", "traverse", "paves", "taran", "t-est", "corne", "bambou", "brume", "flanc", "rouge", "vergers", "ouest-haut", "oued", "balcon", "ocre", "mont", "eau", "jardin"}
            or pistes["ravin"][-1] != pistes["pont"][0]
            or pistes["pont"][-1] != pistes["creux"][0]
            or pistes["creux"][-1] != pistes["liaison"][0]
            or pistes["couloir"][0] != pistes["pont"][0]
            or pistes["ouest-haut"][0] != pistes["liaison"][0]
            or pistes["liaison"][-1] != pistes["relais"][-1]
            or pistes["bassin"][-1] != pistes["defile"][0]
            or vallee["montee"][0][:2] != pistes["bassin"][499][:2]
            or vallee["montee"][-1][:2] != [66,4179]
            or any(pistes[a][-1] != pistes[b][0] for a,b in (("paves","taran"),("taran","t-est"),("t-est","corne")))
            or pistes["corne"][-1] != [2245,8120,0] or pistes["bambou"][0] != [2140,8060,4.39]
            or pistes["bambou"][-1] != pistes["brume"][0] or len(pistes["bambou"])!=382
            or len(pistes["brume"])!=467 or pistes["flanc"][0]!=pistes["brume"][-1]
            or [len(pistes[k]) for k in ("falun","rouge","vergers")] != [711,407,260]
            or pistes["rouge"][-1]!=pistes["mine"][-1] or pistes["vergers"][-1]!=pistes["falun"][-1]
            or [len(pistes[k]) for k in ("desert","ouest-haut","oued","balcon")] != [278,336,726,525]
            or [len(pistes[k]) for k in ("traverse","ocre","mont")]!=[332,531,389]
            or len(vallee["belvedere"])!=421 or vallee["belvedere"][230]!=[735,-385,28.912]
            or vallee["belvedere"][-1]!=[705,-550,48.61]
            or len(pistes["eau"])!=108 or len(pistes["jardin"])!=17
            or pistes["mont"][-1]!=pistes["eau"][0] or pistes["eau"][-1]!=pistes["jardin"][0]
            or len(plans["grotte"]["salles"])!=9 or len(plans["grotte"]["branches"])!=5
            or len(plans["grotte"]["jalons"])!=6 or plans["grotte"]["largeur"]!=6.4
            or not all(p in [v[:2]for v in pistes["eau"]] for p in plans["grotte"]["ligne"])
            or pistes["traverse"][-1]!=pistes["ocre"][0]
            or not pistes["balcon"][-1]==pistes["ocre"][-1]==pistes["mont"][0]
            or not pistes["desert"][-1]==pistes["ouest-haut"][-1]==pistes["oued"][0]
            or pistes["oued"][-1]!=pistes["balcon"][0]
            or len(pistes["flanc"])!=824 or pistes["flanc"][-1]!=pistes["vergers"][0] or pistes["vergers"][0]!=pistes["rouge"][0]
            or len(vallee["verger"])!=102 or len(vallee["sources"]["arbres"])!=90
            or len(vallee["sources"]["eaux"])!=3 or len(vallee["balcons"])!=6
            or vallee["sources"]["voie"][0]!=pistes["flanc"][177]
            or len(vallee["craie"])!=8 or len(vallee["cimes_spire"])!=8
            or any(len(b["bord"])!=72 for b in vallee["craie"])
            or len(vallee["mare"]["ponton"])!=170 or len(vallee["mare"]["lampes"])!=3
            or vallee["mare"]["sentes"]["nord"][-1]!=vallee["mare"]["ponton"][0]
            or vallee["mare"]["sentes"]["sud"][-1]!=vallee["mare"]["ponton"][-1]
            or vallee["mare"]["sentes"]["joncs"][-1]!=[2950,7353]
            or len(vallee["taran"]["portes"]) != 46 or len(vallee["taran"]["lanternes"]) != 10
            or vallee["taran"]["lieux"]["chambre"][-1] != [1167,7922.75]
            or pistes["defile"][-1] != pistes["paves"][0]
            or math.dist(pistes["traverse"][0],pistes["defile"][154]) > .005
            or pistes["bassin"][0] != pistes["relais"][-1]
            or math.dist(pistes["couloir"][-1], pistes["liaison"][219]) > .46
            or vallee["faille"]["lit"][32] != [-830, 1130, -4]
            or vallee["faille"]["lit"][-1][:2] != [-390, 1590]
            or any(t[2] != 6 for t in pistes["pont"])
            or pistes["herbes"][-1] != pistes["vallon"][0]
            or pistes["vallon"][-1] != pistes["desert"][0]
            or pistes["vallon"][-1] != [-1640, 750, 3]
            or set(pistes) != set(vallee["largeurs"])
            or set(vallee["departs"]) != {"croix", "herbes", "vallon", "desert", "pont", "liaison", "falun", "dorsale", "mine", "bazar", "bassin", "couloir", "defile", "mesa", "traverse", "paves", "taran", "t-est", "corne", "bambou", "roseaux", "brume", "cascade", "flanc", "sources", "levre", "saillie", "rouge", "fossiles", "refuge", "clocher", "corniche", "pigeonnier", "carriere", "aiguilles", "citerne", "puits", "aqueduc", "selle", "vasques", "arc", "rebord", "falaises", "clochettes", "rampe", "grotte"}
            or any(not math.isfinite(largeur) or largeur <= 0 for largeur in vallee["largeurs"].values())
            or pistes["herbes"][0][:2] != vallee["annexes"][0][-1]
            or pistes["croix"][0][:2] != [0, 150]
            or pistes["croix"][-1] != pistes["marome"][0]
            or pistes["croix"][-1] != pistes["ravin"][0]):
        raise ValueError("Urbus, vérifier les deux portes, la fourche et les sept ponts")
    for cle, depart in vallee["departs"].items():
        # Les points du plan sont en x, z, hauteur. Le départ est en x, hauteur, z.
        if len(depart) != 5 or not all(math.isfinite(v) for v in depart):
            raise ValueError("Départ incomplet à Urbus — " + cle)
        position = [depart[0], depart[2]]
        if cle=="roseaux":
            ligne=[pistes["bambou"][233]]
        elif cle in ("rampe","grotte"):
            ligne=[pistes["mont"][296 if cle=="rampe" else 385]]
        elif cle in vallee["confins"]:
            ligne=vallee["confins"][cle][:1]
        elif cle in vallee["oued"]:
            ligne=vallee["oued"][cle][:1]
        elif cle in vallee["falun"]:
            ligne=vallee["falun"][cle][:1]
        elif cle in ("sources","saillie","levre"):
            ligne=[pistes["flanc"][{"sources":177,"saillie":354,"levre":622}[cle]]]
        elif cle=="cascade":
            ligne=[pistes["brume"][214]]
        elif cle=="brume":
            ligne=[[*vallee["mare"]["ponton"][0],1.30]]
        else:
            ligne = vallee["montee"] if cle == "mesa" else pistes[cle]
        if (not any(point[:2] == position and abs(point[2] - depart[1]) < .08 for point in ligne)
                or math.hypot(*depart[3:5]) == 0):
            raise ValueError("Départ ou orientation à vérifier à Urbus — " + cle)
    # Les semis de deux régions voisines peuvent viser la même ligne
    # de la V1. Garder un seul tronc et son appui à chaque centre.
    centres = {}
    for nom, lot in vallee["motifs"].items():
        if not nom.startswith("Bosquet"):
            continue
        for u, _, v, *_ in lot:
            if (u, v) in centres:
                raise ValueError(f"Troncs superposés {nom} et {centres[u, v]} en {u}, {v}")
            centres[u, v] = nom
    print(len(centres), "centres d’arbres distincts sur le 002.")
    x, z = zip(*vallee["contour"])
    if len(x)!=1520 or any(abs(math.hypot(u-1000,v-3950)-4939.3)>1.e-5 for u,v in zip(x,z)):
        raise ValueError("Le garde-fou du 002 doit suivre la tranche")
    x=(math.floor(min(x)),math.ceil(max(x)))
    z=(math.floor(min(z)),math.ceil(max(z)))
    attendus = []
    pas = 4094
    for j,b in enumerate(range(min(z), max(z), pas)):
        for i,a in enumerate(range(min(x), max(x), pas)):
            nom = f"vallee_plan_{i}_{j}" if i or j else "vallee_plan"
            w, h = min(max(x)-a,pas), min(max(z)-b,pas)
            u,v,r,s = int(i>0),int(j>0),int(a+w<max(x)),int(b+h<max(z))
            attendus.append([nom,a,b,w,h,u,v,r,s])
            fond = art / "urbus" / (nom+".png")
            with fond.open("rb") as f:
                entete = f.read(24)
            if (entete[:8] != b"\x89PNG\r\n\x1a\n" or len(entete) != 24
                    or struct.unpack_from(">II", entete, 16) != (w+u+r,h+v+s)
                    or not fond.with_suffix(".png.import").is_file()):
                raise ValueError(f"Taille ou import du fond à vérifier · {nom}")
    if attendus != vallee["fonds"]:
        raise ValueError("Découpage du fond incomplet")


def verifier_couvert(monde=ART.parent / "monde"):
    """Vérifier le plateau, les intervalles lisibles et les comptes de chaque couche."""
    profil = json.loads((monde / "quartier.json").read_text(encoding="utf-8"))
    carte = profil["couvert"]
    if carte["etage"] != 1 or carte["fichier"] != "horunka-001.bin":
        raise ValueError("Le quartier doit référencer le plateau 001")
    donnees = (monde / carte["fichier"]).read_bytes()
    sig, etage, n, solides, troncs, arbres, detail, touffes = struct.unpack_from("<4s7I", donnees)
    if sig != b"HC01" or etage != 1 or n != carte["secteurs"] or not 0 < troncs <= solides:
        raise ValueError("En-tête de végétation incohérent")
    if detail != profil["details"] or touffes != sum(profil["semis"]):
        raise ValueError("Végétation en désaccord avec le quartier")
    # Même cylindre que la capsule du promeneur rencontrera dans Godot.
    # Vérifier la dernière étape, après conversion des positions en 32 bits.
    cases = {}
    for i in range(troncs):
        x, _, z, r, h = struct.unpack_from("<5f", donnees, 32 + 24 * n + 20 * i)
        if not (0 < r <= 4 and 0 < h <= 6.1 and abs(x) <= 335 and abs(z) <= 335):
            raise ValueError(f"Tronc hors de la zone physique à la ligne {i}")
        u, v = math.floor(x / 8), math.floor(z / 8)
        for a in range(u - 1, u + 2):
            for b in range(v - 1, v + 2):
                for p, q, s in cases.get((a, b), ()):
                    if math.hypot(p - x, q - z) < r + s:
                        raise ValueError(f"Troncs confondus au voisinage de {x:.2f} {z:.2f}")
        cases.setdefault((u, v), []).append((x, z, r))
    plages = [range(6), [0], [0], range(7), range(7, 44), [0, 1], [2], [3]]
    totaux = [0] * len(plages)
    cles = set()
    adresse = 32 + 24 * n + 20 * solides
    for i in range(n):
        b, x, z, offset, taille, brut = struct.unpack_from("<3i3I", donnees, 32 + 24 * i)
        if (
            not 0 <= b < len(plages)
            or (b, x, z) in cles
            or adresse != offset
            or not 0 < taille <= brut <= 393216
        ):
            raise ValueError(f"Secteur incompatible à la ligne {i}")
        cles.add((b, x, z))
        adresse += taille
        bloc = donnees[offset:adresse]
        if taille < brut:
            bloc = zlib.decompress(bloc)
        if len(bloc) != brut:
            raise ValueError(f"Lecture incomplète du secteur {i}")
        pos = 0
        while pos + 8 <= brut:
            espece, nombre = struct.unpack_from("<II", bloc, pos)
            if not nombre or espece not in plages[b]:
                raise ValueError(f"Lot de végétation incompatible dans le secteur {i}")
            totaux[b] += nombre
            pos += 8 + 48 * nombre
        if pos != brut:
            raise ValueError(f"Alignement invalide du secteur {i}")
    if (
        adresse != len(donnees)
        or totaux != carte["instances"]
        or totaux[:3] != [arbres] * 3
        or sum(totaux[3:5]) != detail
        or sum(totaux[5:]) != touffes
    ):
        raise ValueError("Nombre de transformations incompatible avec les secteurs")
    print(f"{n} secteurs de végétation vérifiés sur le plateau {etage:03}.")
    return n


def verifier():
    verifier_geometrie()
    verifier_traversee()
    verifier_couvert()
    controler_sol_002(RACINE, verifier=True)
    nombre = 0
    notices = ["Ressources de Poly Haven", "CC0 1.0 · https://polyhaven.com/license", ""]
    for lieu, chemins, titre, auteurs, lien in catalogue():
        for nom, fiche in chemins.items():
            f = (lieu / nom).resolve()
            if not f.is_relative_to(ART.resolve()):
                raise ValueError("Chemin de ressource invalide")
            with f.open("rb") as entree:
                if hashlib.file_digest(entree, "sha256").hexdigest() != fiche["sha256"]:
                    raise ValueError("Fichier à contrôler — " + nom)
            if f.suffix in (".jpg", ".gltf") and not Path(str(f) + ".import").is_file():
                raise FileNotFoundError("Import Godot absent — " + nom)
            nombre += 1
        notices.extend([f"{titre} · {auteurs}", lien, ""])
    print(nombre, "fichiers vérifiés par SHA-256.")
    return "\n".join(notices)


if __name__ == "__main__":
    print(verifier())
