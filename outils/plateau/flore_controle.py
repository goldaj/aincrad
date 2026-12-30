"""Audit indépendant des modèles importés et relecture intégrale du semis FL01."""

import argparse
from collections import Counter
import json
from pathlib import Path
import struct
import zlib

import numpy as np

from flore import (ARBRES, NOMS, SOL0, MONDE, RAYONS, HAUTEURS, Emprises,
                   PAS, PIEDS, INDEX, ENTETE, GROUPE, Terrain, scene_assets)
from escales import BASSIN
from eaux import RUISSEAUX
from terrain import CULEES, HORUNKA
import flore_col

LOTS = ("bocage", "sylve", "rives", "parcs", "sol")
MOTTES = ("Fetuque", "Canche", "Laiche", "Fleurette")


def exige(condition, motif):
    if not condition:
        raise ValueError(motif)


def verifier_maillages(jeu):
    profil = {
        "schema": "scene-3d/1",
        "glb": [f"art/flore_{famille}.glb" for famille in LOTS],
        "godot_import": True,
        "attributes": ["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"],
    }
    resultat = scene_assets.audit(jeu, profil)
    noms = set()
    for nom in profil["glb"]:
        b = (jeu / nom).read_bytes()
        fin = 20 + struct.unpack_from("<I", b, 12)[0]
        doc = json.loads(b[20:fin])
        for noeud in doc["nodes"]:
            exige(not {"rotation", "matrix", "scale", "translation"} & noeud.keys(),
                  f"Origine de plantation déplacée dans {nom}")
            piece = doc["meshes"][noeud["mesh"]]
            exige(piece["name"] == noeud["name"] and len(piece["primitives"]) == 1, nom)
            noms.add(piece["name"])
            if piece["name"].startswith("Modele_Place"):
                # La garde du contrôle Godot se mesure sur la projection du
                # bouquet avant le vent. Inclure les pétales, même en retrait.
                a = doc["accessors"][piece["primitives"][0]["attributes"]["POSITION"]]
                vue = doc["bufferViews"][a["bufferView"]]
                exige((a["type"], a["componentType"]) == ("VEC3", 5126), piece["name"])
                debut = fin + 8 + vue.get("byteOffset", 0) + a.get("byteOffset", 0)
                xyz = np.ndarray((a["count"], 3), "<f4", buffer=b, offset=debut,
                                 strides=(vue.get("byteStride", 12), 4))
                exige(np.hypot(xyz[:, 0], xyz[:, 2]).max() <= .48,
                      f"Enveloppe du bouquet dépassée dans {piece['name']}")
    attendus = {f"Modele_{nom}_{profil}" for nom in [*NOMS, *MOTTES] for profil in ("Pres", "Moyen")}
    attendus.update(f"Modele_{a.nom}_Loin" for a in ARBRES)
    attendus.update(f"Modele_{flore_col.SORBIER.nom}_{profil}" for profil in ("Pres", "Moyen", "Loin"))
    attendus.update(f"Modele_Place{nom}_{profil}" for nom in ("Anemone", "Pavot", "Doree")
                    for profil in ("Pres", "Moyen"))
    attendus.update(("Modele_Bocage_Cime", "Modele_Epicea_Cime", "Modele_Prairie_Loin",
                     "Modele_Bocage_Horizon", "Modele_Epicea_Horizon"))
    exige(noms == attendus, f"Contrat incomplet des gabarits {attendus ^ noms}")
    print(f"{len(noms)} géométries, {resultat['triangles']} triangles source en 5 collections.")


def ouvrir(jeu, historique=False):
    racine = jeu/"monde"
    info = json.loads((racine/"flore.json").read_text(encoding="utf-8"))
    data = (racine/"flore.bin").read_bytes()
    signature, etage, nb, cote, types, arbres, rocs, fleurs = ENTETE.unpack_from(data)
    # Une extension en fin de registre préserve les numéros antérieurs.
    noms = NOMS[:types] if historique else NOMS
    exige((signature, etage, cote, types) == (b"FL01", 1, PAS, len(noms)), "En-tête incompatible")
    exige((nb, len(data), noms) == (info["secteurs"], info["octets"], info["noms"]), "Registre périmé")
    exige(info["troncs"] == [a.tronc for a in ARBRES], "Rayons de troncs périmés")
    exige((info["rochers"], info["hauteurs_rochers"]) == (RAYONS, HAUTEURS), "Volumes de pierre périmés")
    effectif = arbres + rocs + fleurs
    exige(effectif == sum(info["quantites"].values()), "Effectif incompatible avec le registre")
    lignes = np.empty((effectif, 16), dtype="<f4")
    genres = np.empty(effectif, dtype="u1")
    cases = np.empty((effectif, 2), dtype="<i2")
    adresse = ENTETE.size + INDEX.size * nb
    curseur = 0
    precedent = (-1, 0, 0)
    for i in range(nb):
        bande, x, z, position, taille, brut = INDEX.unpack_from(data, ENTETE.size + i*INDEX.size)
        cle = (bande, x, z)
        exige(bande in (0, 1) and cle > precedent and position == adresse, f"Index invalide {cle}")
        exige(0 < taille <= brut <= 393216, f"Taille de bloc invalide {cle}")
        precedent = cle
        bloc = data[adresse:adresse+taille]
        if taille < brut:
            bloc = zlib.decompress(bloc)
        exige(len(bloc) == brut, f"Bloc incomplet {cle}")
        debut = 0
        dernier = -1
        while debut + GROUPE.size <= brut:
            genre, n = GROUPE.unpack_from(bloc, debut)
            debut += GROUPE.size
            exige(dernier < genre < types and (genre >= SOL0) == bande and n > 0, f"Série invalide {cle}")
            ligne = slice(curseur, curseur+n)
            lignes[ligne] = np.frombuffer(bloc, "<f4", n*16, debut).reshape(-1, 16)
            genres[ligne] = genre
            cases[ligne] = (x, z)
            curseur += n
            debut += n*64
            dernier = genre
        exige(debut == brut, f"Fin de bloc inexpliquée {cle}")
        adresse += taille
    exige(adresse == len(data) and curseur == effectif, "Fin du semis incohérente")
    compte = np.bincount(genres, minlength=types)
    # L'ancienne demi-pelouse garde son identifiant sur les maquettes
    # antérieures. Le nouvel îlot est fourni par la banque fontainiers.
    releve = dict(zip(noms, compte.tolist()))
    if releve.get("Ilot") == 0:
        del releve["Ilot"]
    exige(releve == info["quantites"], "Inventaire des espèces incomplet")
    exige(arbres == compte[:SOL0].sum() and rocs == compte[SOL0:SOL0+len(RAYONS)].sum(),
          "Inventaire des obstacles incomplet")
    regions = sum((Counter(r) for r in info["regions"].values()), Counter())
    exige(regions == info["quantites"], "Inventaires locaux incomplets")
    for axe, colonne in enumerate((3, 11)):
        local = lignes[:, colonne] - cases[:, axe].astype(float)*PAS
        exige(local.min() >= -.001 and local.max() <= PAS+.001, "Pied hors de sa maille")
    print(f"{nb} cellules, {arbres} arbres, {rocs} pierres et {fleurs} autres poses relues.")
    return lignes, genres


def verifier_parcs(jeu, lignes, genres, x, z, exception, meta):
    """Appuis du seuil et candidatures des quatorze jardins dans le repère V2."""
    from flore_prairies import carte_parvis, densite_parvis
    from parcs import plantations, plan
    carte = carte_parvis(jeu/"monde")
    masque = np.zeros(len(x), dtype=bool)
    for k in range(0,len(x),50000):
        i = slice(k,k+50000)
        masque[i] = densite_parvis(carte,x[i],z[i]) >= .17
    problemes = np.flatnonzero(masque & ~exception)
    exige(not len(problemes), f"Plants sur un seuil {lignes[problemes[:4]][:, [3,11]]}")
    print(f"Seuils · {masque.sum()} contacts réservés à la margelle et aux parterres de Tolbana.")

    # Relire les poses avec le même arrondi float32 que les lignes du jeu.
    # Le tableau de synthèse seul ne permet pas de retrouver une petite fleur
    # masquée par un retrait de la route au sein d'un groupe de vingt.
    urbain = np.flatnonzero(z > 1400.)
    poses = set(zip(lignes[urbain,3].tolist(),lignes[urbain,11].tolist(),genres[urbain].tolist()))
    arbres, tapis = map(np.asarray, plantations())
    total, rejets = Counter(), Counter()
    for i, (cx, cz, d, _) in enumerate(plan()):
        lieu = f"parc-{i:02d}"
        presents, demandes = Counter(), Counter()
        for table, base in ((arbres,0),(tapis,SOL0)):
            selection = np.hypot(table[:,0]-cx,table[:,1]-cz)<d
            for u, v, _, g, *_ in table[selection].tolist():
                genre = int(g)+base
                nom = NOMS[genre]
                demandes[nom] += 1
                if (float(np.float32(u+2834.)),float(np.float32(v-218.)),genre) in poses:
                    presents[nom] += 1
        raisons = Counter({k[len(lieu)+1:]:v for k,v in meta["exclusions"].items() if k.startswith(lieu+"_")})
        exige(presents==meta["regions"][lieu], f"Inventaire au sol incorrect dans {lieu}")
        exige(presents.total()+raisons.total()==demandes.total(),f"Candidatures sans suite dans {lieu}")
        essence = {k:v for k,v in presents.items() if k in NOMS[:SOL0]}
        accepte = sum(essence.values())
        fleurs = presents.total()-accepte
        exige(accepte>0 and fleurs>0,f"Square vide {lieu}")
        total.update(presents)
        rejets.update(raisons)
        print(f"{lieu} · {accepte} arbres {essence}, {fleurs} bouquets, refus {dict(raisons)}.")
    exige(total.total()+rejets.total()==len(arbres)+len(tapis), "Jardins superposés ou plante hors parc")
    print(f"Parcs · {total.total()} poses et {rejets.total()} refus {dict(rejets)}.")


def verifier_traversees(x, z, rayon, detour):
    """Distance en plan entre chaque segment et le bord des cylindres au sol."""
    from bati_controle import trajets
    from flore_prairies import passages_bati
    ordre = np.argsort(x)
    x,z,rayon = x[ordre],z[ordre],rayon[ordre]
    routes = [(nom,pts) for nom,_,pts in trajets()]
    routes.extend(passages_bati())
    routes.append(("vue-moulin", detour))
    coffre = float(rayon.max()) + 6.
    passages, erreurs = 0, []
    minimum = coffre
    for nom, points in routes:
        libre = coffre
        for (u,v), (a,b) in zip(points,points[1:]):
            dx, dz = a-u, b-v
            longueur2 = dx*dx+dz*dz
            if longueur2<.00001:
                continue
            debut, fin = np.searchsorted(x, [min(u,a)-coffre, max(u,a)+coffre])
            indices = np.flatnonzero((z[debut:fin] >= min(v,b)-coffre) & (z[debut:fin] <= max(v,b)+coffre))
            if not len(indices):
                continue
            indices += debut
            px, pz = x[indices]-u,z[indices]-v
            t = np.clip((px*dx+pz*dz)/longueur2, 0., 1.)
            distance = np.hypot(px-t*dx,pz-t*dz)-rayon[indices]
            j = distance.argmin()
            if distance[j]<libre:
                libre = float(distance[j])
                pied = (round(float(x[indices[j]]),3), round(float(z[indices[j]]),3))
        passages += 1
        if nom == "vue-moulin":
            print(f"Crête du col · passage libre de {libre:.3f} m à la première enveloppe.")
        minimum = min(minimum,libre)
        if libre<.31:
            erreurs.append((nom, pied, round(libre,3)))
    print(f"Architecture · {passages} tracés et passages transversaux, minimum latéral {minimum:.3f} m.")
    exige(not erreurs, f"Cylindre de plantation à moins de 31 cm d'une traversée {erreurs[:12]}")


def verifier_bois(x, z, genres):
    """Relire les troncs autour des poses de promenade, indépendamment de l’inventaire."""
    # Rayon en plan du deuxième niveau en Équilibré. Le cadrage réel dépend
    # encore du relief, de l’orientation du regard et des premiers plans.
    arbre = genres < SOL0
    x, z, genres = x[arbre], z[arbre], genres[arbre]
    palettes = set()
    for nom, u, v, reperes in (
            ("sud", -2999., 568., {"Hetre", "Tremble"}),
            ("grotte", -3275., -1112., {"Charme", "Orme"}),
            ("tour", 25., -4058., {"FreneOr", "RouvreOr"}),
            ("bassin", BASSIN[0], BASSIN[1], {"Aulne", "Saule"})):
        proches = (x-u)**2 + (z-v)**2 <= 67.**2
        essences = frozenset(NOMS[i] for i in np.unique(genres[proches]))
        exige(reperes <= essences, f"Essence repère absente au site {nom}")
        exige(essences not in palettes, f"Même assortiment d’arbres au site {nom}")
        palettes.add(essences)
        print(f"Bois à 67 m · {nom} · {proches.sum()} arbres de {len(essences)} essences.")
    for nom, u, v, rx, rz in (("Mirabellier", 548., 3847., 115., 74.),
                              ("Poirier", 825., -450., 113., 113.)):
        verger = ((x-u)/rx)**2 + ((z-v)/rz)**2 <= 1.
        exige((genres[verger] == NOMS.index(nom)).any(), f"Verger absent · {nom}")


def terrain_du_jeu(jeu):
    # Une copie complète porte ses propres grilles. Une sortie partielle
    # du générateur s'appuie sur le terrain du dépôt qui l'a produite.
    dossier = jeu/"monde"
    return Terrain(dossier if (dossier/"plateau_sol.bin").is_file() else MONDE)


def pied_rendu(grille, x, z):
    """Relire les deux triangles en simple précision comme flore_relief.gdshaderinc."""
    # Reproduire le décalage d'origine et la multiplication du shader,
    # sensibles aux arrondis aux extrémités du plateau et sur la diagonale.
    u = (x.astype("f4") + np.float32(2240.)) * np.float32(.4)
    v = (z.astype("f4") + np.float32(5280.)) * np.float32(.4)
    i, j = u.astype("i4"), v.astype("i4")
    exige((i >= 0).all() and (j >= 0).all() and (i+1 < grille.shape[1]).all() and
          (j+1 < grille.shape[0]).all(), "Pied hors de la texture des hauteurs")
    u, v = u-i.astype("f4"), v-j.astype("f4")
    no, ne = grille[j, i], grille[j, i+1]
    so, se = grille[j+1, i], grille[j+1, i+1]
    return np.where(u+v <= 1., no+(ne-no)*u+(so-no)*v,
                    se+(so-se)*(1.-u)+(ne-se)*(1.-v))


def verifier_parterres(meta, lignes, genres):
    """Relire les emprises FL01 et les lots individuels des fleurs de la place."""
    def arcs(selection):
        a = np.arctan2(lignes[selection, 11].astype(float)-3062.,
                       lignes[selection, 3].astype(float)-2834.) % (2*np.pi)
        secteur = np.floor(a/(np.pi/6)).astype(int)
        rang = np.floor((a-secteur*(np.pi/6)-.08)/(.35/16)).astype(int)
        exige(((rang>=0) & (rang<16)).all(), "Segment planté hors des couronnes")
        return (secteur*16+rang).tolist()

    indices = sorted(arcs(genres==NOMS.index("PlateBande")))
    exige(indices==meta["arcs_fleuris"] and len(indices)==len(set(indices)), "Registre d’arcs périmé")
    ensemble = set(indices)
    bouts = sum(i%16==0 or i-1 not in ensemble for i in indices)
    familles = np.isin(genres, [NOMS.index(n) for n in ("Anemone", "Pavot", "Doree")])
    pieds = np.flatnonzero(familles)
    r = np.hypot(lignes[pieds, 3]-2834., lignes[pieds, 11]-3062.)
    lit = abs(r-141.)<5.67
    exige(Counter(arcs(pieds[lit]))==Counter({i:35 for i in indices}), "Couronne discontinue")
    # Les mailles inférieures sont des subdivisions du même carré de 192 m.
    # Les fleurs des prés restent sur leurs propres modèles à chaque portée.
    cellules = ((lignes[pieds, 3]//192).astype(int)*256+
                (lignes[pieds, 11]//192).astype(int))*64 + genres[pieds]
    exige(not np.intersect1d(cellules[lit], cellules[~lit]).size, "Bouquets de prairie et de place mêlés")
    print(f"Couronnes · {len(indices)} segments, {2*bouts} traverses, {lit.sum()} bouquets.")


def verifier_appuis(jeu, lignes, genres, obstacles):
    sol = terrain_du_jeu(jeu)
    emprises = Emprises(obstacles)
    zone = emprises.gazon()
    meta = json.loads((jeu/"monde"/"flore.json").read_text(encoding="utf-8"))
    exige(meta["gazon"] == {"cote": zone.shape[0], "format": "R8"}, "Masque du gazon incompatible")
    gazon = zlib.decompress((jeu/"monde"/"flore_gazon.bin").read_bytes())
    exige(zone.tobytes() == gazon, "Exclusions de la prairie périmées")
    exige(np.isfinite(lignes).all(), "Coordonnée non finie")
    sx = np.hypot(lignes[:, 0], lignes[:, 8])
    sz = np.hypot(lignes[:, 2], lignes[:, 10])
    determinant = lignes[:, 0]*lignes[:, 10] - lignes[:, 2]*lignes[:, 8]
    exige((determinant > 0.).all() and (lignes[:, 5] > 0.).all(), "Échelle nulle ou inversée")
    exige(abs(determinant / (sx*sz) - 1.).max() < .00001, "Axes non perpendiculaires")
    exige((lignes[:, (1, 4, 6, 9)] == 0.).all(), "Pied incliné")
    hauteurs = np.array([a.hauteur for a in ARBRES] + [1.]*(len(NOMS)-SOL0))
    greffe = genres == NOMS.index("Treille")
    delta = abs(lignes[:, 5]*hauteurs[genres] - lignes[:, 15])
    exige(delta[~greffe].max() < .00014, "Cime déplacée")
    exige((greffe == (lignes[:,12] < -.5)).all(), "Greffe sans hauteur parente")
    fruitiers = genres == NOMS.index("Mirabellier")
    exige(greffe.sum() >= 6, "Voûte ouverte")
    for ancre in lignes[greffe]:
        identique = lignes[fruitiers][:,[3,7,11,15]] == ancre[[3,7,11,15]]
        exige(identique.all(axis=1).sum() == 1, "Greffe sans pied ni houppier")
    x, h, z = (lignes[:, k].astype(float) for k in (3, 7, 11))
    arbre = genres < SOL0
    pierre = (genres >= SOL0) & (genres < SOL0 + len(RAYONS))
    exige((np.sqrt(x*x + z*z + h*h*arbre) >= PIEDS-.001).all(), "Raccord d'Horunka dépassé")
    ecart = np.empty(len(lignes))
    rendu = np.empty(len(lignes))
    for k in range(0, len(lignes), 50000):
        i = slice(k, k+50000)
        cote = sol.altitude(x[i], z[i])
        ecart[i] = h[i] - cote
        rendu[i] = cote - pied_rendu(sol.grille, x[i], z[i])
        eau = sol.surface(x[i], z[i])[:, 3]
        # Seules les pointes des éboulis du bassin mordent sur l'eau.
        bassin = np.hypot(x[i]-2834.-BASSIN[0], z[i]+218.-BASSIN[1]) < BASSIN[2]+3.
        seuil = np.where(pierre[i] & bassin, .864, .241)
        exige((eau < seuil).all(), "Plant dans le lit de l'eau")
    x -= 2834.
    z += 218.
    for nom, (niveau, pente, du, dv) in RUISSEAUX.items():
        cx, cz, az = CULEES[nom][:3]
        u = (x-cx)*np.cos(az) + (z-cz)*np.sin(az)
        v = (z-cz)*np.cos(az) - (x-cx)*np.sin(az)
        sous_pont = (abs(u) < du) & (abs(v) < dv)
        exige((h[sous_pont] > niveau + pente*v[sous_pont] + .04).all(),
              f"Pied dans le ruisseau des {nom}")
    place = np.hypot(x, z-3280.)
    verifier_parterres(meta, lignes, genres)
    parterre = (abs(place - 141.) < 5.67) & np.isin(genres, [NOMS.index(n) for n in ("Anemone", "Pavot", "Doree")])
    ecart[parterre] -= .061
    ilot = (((x > 188.85) & (x < 194.72)) | ((x > 200.28) & (x < 211.43))) & (z > -3080.25) & (z < -3065.16)
    plantes = ilot & np.isin(genres, [SOL0+k for k in (6, 9, 10, 11, 12, 13, 14, 15, 16)])
    from gazon_tilleul import lits as appuis_gazon
    lits = genres == NOMS.index("Ilot")
    exige(not lits.any(), "Anciennes mottes sur le pavage de la place")
    dessus = appuis_gazon(x[plantes], z[plantes])
    exige((dessus > 0.).all(), "Pelouse absente sous les fleurs du bassin")
    ecart[plantes] -= dessus
    ouest, est = x[plantes & (x < 196.)], x[plantes & (x >= 196.)]
    exige(len(ouest) > 0 and len(est) > 0 and est.min()-ouest.max() > 4.79,
          "Axe entre les massifs de la place rétréci")
    exige(est.max() < 212., "Bouquet dans le dégagement du pont")
    exige((np.hypot(x[plantes]-204., z[plantes]+3073.) > 4.659).all(), "Plant dans la fontaine")
    exige(((abs(x[plantes]-202.7) > 2.709) | (abs(z[plantes]+3066.) > 1.089)).all(),
          "Plant à travers le banc")
    for a, b in ((191., -3068.), (193.58, -3069.), (210.1, -3078.54), (210.08, -3067.)):
        ici = np.hypot(x[plantes]-a, z[plantes]-b) < 1.34
        exige(ici.sum() > 19 and len(np.unique(genres[plantes][ici])) >= 4, "Massif incomplet")
    exige(np.count_nonzero((np.hypot(x-193.2, z+3074.65) < .015) & (genres == NOMS.index("Tilleul"))) == 1,
          "Tilleul de la fontaine absent ou doublé")
    exige(plantes.sum() == sum(meta["regions"]["fontaine-tolbana"].values()),
          "Bouquets de Tolbana hors du gazon")
    margelle = (np.hypot(x-193.2,z+3074.65)<.02) & (genres==NOMS.index("Tilleul"))
    verifier_parcs(jeu,lignes,genres,x,z,margelle|plantes,meta)
    exige(abs(ecart).max() < .002, f"Écart d'appui supérieur à 2 mm {abs(ecart).max()}")
    # Appliquer également aux pieds du rendu les corrections des plates-bandes.
    rendu = abs(rendu + ecart)
    exige(rendu.max() < .002, f"Écart d'appui au rendu supérieur à 2 mm {rendu.max()}")
    print(f"Écart maximal avec le calcul des racines en simple précision {rendu.max()*1000:.4f} mm.")
    for axe, colonne in (("X", 3), ("Z", 11)):
        d = lignes[:, colonne].astype(float) % PAS
        avant, apres = d > PAS-.05, (d > 0.) & (d < .05)
        exige(avant.any() and apres.any(), f"Aucun appui d'un côté des limites {axe}")
        print(f"Limites {axe} à moins de 5 cm · {avant.sum()} et {apres.sum()} pieds, "
              f"écart maximal {rendu[avant | apres].max()*1000:.4f} mm.")
    exige(np.hypot(x-25., z+4058.).min() >= 3.75, "Clairière de la tour obstruée")
    exige(np.hypot(x+4072., z-2726.).min() >= 147.99, "Parvis de Rēzeru obstrué")
    verifier_bois(x, z, genres)
    repere = (genres == NOMS.index("Hetre")) & (np.hypot(x+3007.61, z-558.15) < .02)
    exige(repere.sum() == 1, "Hêtre de la lisière sud introuvable")
    bassin = np.hypot(x-BASSIN[0], z-BASSIN[1]) < BASSIN[2]+18.
    for genre in ("Bouleau", "Aulne", "Saule", "Massettes", "Iris"):
        exige((bassin & (genres == NOMS.index(genre))).any(), f"Rive des Sources sans {genre}")
    vue = (-.285*(z-BASSIN[1]) + x-BASSIN[0])
    exige(not (bassin & arbre & (abs(vue)<10.)).any(), "Chute irisée masquée par un arbre")
    # Les quatre rives du pont suspendu doivent garder leur sol planté
    # même si le bâti évolue. L'axe et la zone des câbles restent libres.
    dz = z + 3083.
    dx = x - 240. - .00136*dz*dz
    for rive in (-1, 1):
        for cote in (-1, 1):
            pied = (dx*rive > 6.) & (dx*rive < 20.) & (dz*cote > 7.7) & (dz*cote < 22.)
            exige((pied & arbre).any() and (pied & pierre).any(), "Talus de Tolbana incomplet")
            exige(len(np.unique(genres[pied])) >= 5, "Sous-bois du pont appauvri")
    gorge = arbre & (abs(x+3275.) < 7.19) & (z > -1142.) & (z < -1123.)
    exige(not gorge.any(), "Trouée de la grotte encombrée")
    for dx, dz in ((-9., 19.), (9., 19.), (-14., 22.), (14., 22.)):
        rang = ((np.hypot(x+3275.-dx, z+1142.-dz) < .02) & arbre & (sx >= 4.))
        exige(rang.sum() == 1, "Feuillu de l'entrée sud introuvable")
    rayon = sx*np.array([a.tronc for a in ARBRES] + RAYONS + [0.]*(len(NOMS)-SOL0-len(RAYONS)))[genres]
    solides = arbre | (pierre & (sx >= .51))
    chemins = jeu/"monde"/"chemins.json"
    if not chemins.exists():
        chemins = MONDE/"chemins.json"
    detour = np.asarray(json.loads(chemins.read_text(encoding="utf-8"))["routes"]["vue-moulin"])
    verifier_col(meta, lignes, genres, detour[-1])
    verifier_traversees(x[solides], z[solides], rayon[solides], detour + HORUNKA)
    for i in np.flatnonzero(solides):
        marge = float(rayon[i]) + .367
        exige(not emprises.sur_voie(x[i], z[i], marge), f"Obstacle sur la voie en {x[i]} {z[i]}")
        exige(not emprises.sous_toit(x[i], z[i], float(rayon[i])-.001),
              f"Obstacle dans le bâti en {x[i]} {z[i]}")
        exige(not emprises.sous_bloc(x[i], z[i], float(rayon[i])-.001),
              f"Obstacle dans le relief en {x[i]} {z[i]}")
    for pont in emprises.tabliers:
        dx = x - (pont["x"] - 2834.)
        dz = z - (pont["z"] + 218.)
        s, c = np.sin(pont["a"]), np.cos(pont["a"])
        proche = (abs(dx) < pont["longueur"] + 10.) & (abs(dz) < pont["longueur"] + 10.)
        a, b = dx[proche], dz[proche]
        interdit = ((abs(a*c + b*s) < pont["longueur"]*.5 + 5.) &
                    (abs(b*c - a*s) < pont["largeur"]*.5 + 5.))
        exige(not interdit.any(), f"Emprise du tablier encombrée {pont['nom']}")
    print(f"{solides.sum()} obstacles, {len(emprises.tabliers)} tabliers, "
          f"{len(emprises.ellipses)} volumes de relief et masque d'herbe contrôlés.")
    print(f"Écart d'appui maximal {1000*abs(ecart).max():.4f} mm, hors flexion des racines.")


def verifier_col(meta, lignes, genres, regard):
    """Localiser les ajouts sans dépendre de l'ordre des cellules dans le fichier."""
    formes = meta["variantes"]
    x, z = np.subtract(flore_col.CRETE, HORUNKA)
    parent = flore_col.PARENT
    exige({"nom": "Sorbier", "parent": parent, "x": x, "z": z} in formes,
          "Forme du sorbier absente du registre")
    for forme in formes:
        u, v = forme["x"], forme["z"]
        pieds = lignes[genres == forme["parent"]]
        # 24, 48, 96 et 192 m. Les regroupements ne doivent jamais attribuer
        # une variante locale au voisin ou la perdre en plein détail.
        for cote in (24, 48, 96, 192):
            cellules = (pieds[:, 3]//cote == u//cote) & (pieds[:, 11]//cote == v//cote)
            exige(cellules.sum() == 1, f"Variante sans lot individuel à {cote} m")
            p = pieds[cellules][0]
            exige(np.hypot(p[3]-u, p[11]-v)<.001, "Variante appliquée à un autre pied")
    candidats = [(x, z, parent)]
    candidats.extend((u-HORUNKA[0], v-HORUNKA[1], SOL0+k)
                      for u, v, _, k, _ in flore_col.accotements())
    exige(Counter(NOMS[k] for _, _, k in candidats) == meta["regions"][flore_col.COL],
          "Inventaire et composition du col différents")
    zone = (abs(lignes[:, 3]-2997) < 14.) & (abs(lignes[:, 11]+2580) < 41.)
    presents = set(zip(lignes[zone, 3], lignes[zone, 11], genres[zone]))
    for u, v, k in candidats:
        exige((np.float32(u), np.float32(v), k) in presents, f"Pied du col absent en {u}, {v}")
        marge = 4.9 if k == parent else 2.
        exige(v-regard[1] > marge, f"Fenêtre du moulin entamée en {u}, {v}")
    print(f"Col · {len(candidats)} poses derrière le regard du moulin, variante isolée à quatre échelles.")


def comparer_semis(jeu, avant, lignes, genres):
    """Contrôler la localité des interventions et les deux rotations isolées."""
    from terrain import NX, NZ, PAS as pas

    def zones(poses):
        x = poses[:, 3].astype(float) - 2834.
        z = poses[:, 11].astype(float) + 218.
        t = z + 3083.
        vallon = (abs(t) < 123.) & (abs(x - 240. - .00136*t*t) < 22.)
        bassin = np.hypot(x-BASSIN[0], z-BASSIN[1]) < BASSIN[2]+18.
        fontaine = (x > 188.) & (x < 212.) & (z > -3081.) & (z < -3056.)
        tremble = (abs(x+2964.5) < .02) & (abs(z-610.3) < .02)
        schiste = (abs(x-1158.46) < .01) & (abs(z+887.25) < .01)
        col = (abs(x-163.) < 14.) & (abs(z+2362.) < 41.)
        return {"vallon-tolbana": vallon, "rive-iris": bassin, "fontaine-tolbana": fontaine,
                "tremble": tremble, "schiste": schiste, flore_col.COL: col}

    def points(poses, especes, zone):
        return Counter((g, p.tobytes()) for p, g in zip(poses[zone], especes[zone]))

    ancien, types = ouvrir(avant, historique=True)
    info = json.loads((jeu/"monde"/"flore.json").read_text(encoding="utf-8"))
    origine = json.loads((avant/"monde"/"flore.json").read_text(encoding="utf-8"))
    # Ne retirer des témoins antérieurs que les pieds recouverts par les
    # affluents ajoutés à la fin du chantier. Recalcul indépendant sur la grille.
    sol = terrain_du_jeu(jeu)
    conserver = np.ones(len(ancien), dtype=bool)
    for nom, (_, _, du, dv) in RUISSEAUX.items():
        cx, cz = CULEES[nom][:2]
        x, z = ancien[:, 3], ancien[:, 11]
        proche = np.hypot(x + HORUNKA[0] - cx, z + HORUNKA[1] - cz) < np.hypot(du, dv) + 10.
        eau = sol.surface(x[proche].astype(float), z[proche].astype(float))[:, 3]
        occupation = eau > .24
        cle = "ruisseau_" + nom
        attendu = info["exclusions"].get(cle, 0) - origine["exclusions"].get(cle, 0)
        exige(occupation.sum() == attendu, f"Retraits de rive incorrects · {nom}")
        conserver[proche] &= ~occupation
        print(f"Ruisseau des {nom} · {attendu} anciens pieds écartés.")
    ancien, types = ancien[conserver], types[conserver]
    # Pour les grèves, isoler les seuls pieds supplémentaires. Les poses
    # antérieures du même vallon restent dans la comparaison des raccords.
    ajoutes = np.zeros(len(lignes), dtype=bool)
    for nom, (niveau, pente, du, dv) in RUISSEAUX.items():
        cle = "greve-" + nom
        if cle in origine["regions"]:
            continue
        cx, cz, angle, _, largeur, _ = CULEES[nom]

        def dans_le_lit(poses):
            x = poses[:, 3].astype(float) + HORUNKA[0] - cx
            z = poses[:, 11].astype(float) + HORUNKA[1] - cz
            u = x*np.cos(angle) + z*np.sin(angle)
            v = z*np.cos(angle) - x*np.sin(angle)
            indices = np.flatnonzero((abs(u) < du+2.01) & (abs(v) < dv+3.01) &
                                     (abs(v) > largeur*.5+5.24))
            pieds = np.ascontiguousarray(poses[indices][:, (3, 11)]).view("<u8").ravel()
            return indices, pieds, v[indices]

        _, base, _ = dans_le_lit(ancien)
        indices, pieds, v = dans_le_lit(lignes)
        nouveaux = ~np.isin(pieds, base)
        ids = indices[nouveaux]
        exige(Counter(NOMS[g] for g in genres[ids]) == info["regions"][cle],
              f"Ajouts de rive incorrects · {nom}")
        exige((lignes[ids, 7] >= niveau + pente*v[nouveaux] + .054).all(),
              f"Pied submergé sur la grève des {nom}")
        ajoutes[ids] = True
        print(f"Grève des {nom} · {len(ids)} placements supplémentaires.")
    lignes, genres = lignes[~ajoutes], genres[~ajoutes]
    depart, arrivee = zones(ancien), zones(lignes)
    # Un site déjà construit est contrôlé ligne à ligne, au même titre que
    # le reste de la carte. Seuls les nouveaux groupes changent l’ordre.
    for nom in tuple(depart):
        if nom in origine["regions"]:
            del depart[nom], arrivee[nom]
    a = ~np.logical_or.reduce(list(depart.values()))
    b = ~np.logical_or.reduce(list(arrivee.values()))
    exige(np.array_equal(genres[b], types[a]), "Espèce modifiée hors site")
    # Les cinq raccords d’eaux.asseoir ne changent que l’altitude du pied.
    # La nouvelle cote a déjà été comparée au triangle dans verifier_appuis.
    temoin, reprise = ancien[a], lignes[b]
    decalage = temoin[:, 7] != reprise[:, 7]
    if decalage.any():
        x = reprise[decalage, 3].astype(float) + HORUNKA[0]
        z = reprise[decalage, 11].astype(float) + HORUNKA[1]
        en_rive = np.zeros(len(x), bool)
        marge = np.sqrt(2.) * pas
        for u, v, angle, longueur, largeur, _ in CULEES.values():
            c, s = np.cos(angle), np.sin(angle)
            d = abs((x-u)*c + (z-v)*s) - longueur*.5
            t = abs((z-v)*c - (x-u)*s) - largeur*.5
            en_rive |= (d >= -10.4-marge) & (d <= 6.4+marge) & (t <= 5.5+marge)
        exige(en_rive.all(), "Appui modifié hors des raccords de ponts")
        temoin[decalage, 7] = reprise[decalage, 7]
        print(f"Raccords des ponts · {decalage.sum()} altitudes de pieds ajustées.")
    exige(np.array_equal(reprise.view("<u4"), temoin.view("<u4")), "Matrice modifiée hors site")
    del temoin, reprise
    conserves = int(a.sum() - decalage.sum())
    for nom in arrivee:
        if nom in ("tremble", "schiste"):
            sujet, degres = ("Tremble", 75.) if nom == "tremble" else ("Schiste", 73.)
            ancien_pied, pied = depart[nom], arrivee[nom]
            exige(ancien_pied.sum() == pied.sum() == 1, f"{sujet} isolé introuvable")
            exige(types[ancien_pied][0] == genres[pied][0] == NOMS.index(sujet), f"{sujet} remplacé")
            v, w = ancien[ancien_pied][0], lignes[pied][0]
            if np.array_equal(v, w):
                conserves += 1
                continue
            angle = np.deg2rad(degres)
            rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
            attendu = v.copy()
            attendu[[0, 8]] = rotation @ v[[0, 8]]
            attendu[[2, 10]] = rotation @ v[[2, 10]]
            exige(abs(attendu-w).max() < .00031, f"{sujet} déplacé")
            exige(np.array_equal(np.delete(v, [0, 8, 2, 10]), np.delete(w, [0, 8, 2, 10])),
                  f"{sujet} · appui ou autre valeur modifiée")
            print(f"{sujet} · orientation seule modifiée de {degres:g}°.")
            continue
        base = points(ancien, types, depart[nom])
        actuel = points(lignes, genres, arrivee[nom])
        conserves += (base & actuel).total()
        ajouts = Counter(NOMS[g] for g, _ in (actuel - base).elements())
        retraits = Counter(NOMS[g] for g, _ in (base - actuel).elements())
        attendu = Counter(info["regions"][nom]) - Counter(origine["regions"].get(nom, {}))
        if nom == "fontaine-tolbana":
            # Le bord des sièges a déplacé un galet et dégagé cinq petits plants.
            attendu.update({"Tilleul": 1, "Galet": 1})
            exige(retraits == {"Galet": 1, "Fougere": 4, "Ronce": 1}, "Abords des tables modifiés")
        else:
            exige(not retraits, f"Ancien sujet déplacé dans {nom}")
        exige(ajouts == attendu, f"Inventaire incorrect dans {nom}")
        print(f"{nom} · {ajouts.total()} ajouts et {retraits.total()} retraits.")

    def gazon(dossier):
        donnees = zlib.decompress((dossier/"monde"/"flore_gazon.bin").read_bytes())
        return np.frombuffer(donnees, "u1").reshape(4096, 4096)

    j, i = np.nonzero(gazon(jeu) != gazon(avant))
    x, z = NX + (i+.5)*pas, NZ + (j+.5)*pas
    autorise = (np.hypot(x-202., z+3074.) < 40.) | (np.hypot(x+4072., z-2726.) < 151.)
    exige(autorise.all(), "Masque du gazon modifié hors des cours")
    print(f"{conserves} matrices antérieures identiques et {len(i)} texels de gazon modifiés.")


if __name__ == "__main__":
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("--jeu", type=Path, default=MONDE.parent)
    arguments.add_argument("--obstacles", type=Path)
    arguments.add_argument("--toits", action="store_true", help="Tester troncs et auvents aux trois niveaux du bâti")
    arguments.add_argument("--avant", "--avant-vallon", type=Path,
                           help="Jeu antérieur aux reprises du col, du schiste, de Tolbana, du bassin, du tremble ou des culées")
    choix = arguments.parse_args()
    verifier_maillages(choix.jeu)
    donnees, sujets = ouvrir(choix.jeu)
    if choix.obstacles:
        bati = json.loads(choix.obstacles.read_text(encoding="utf-8"))["obstacles"]
    else:
        import bati as architecture
        bati = architecture.exclusions(architecture.plan())["obstacles"]
    verifier_appuis(choix.jeu, donnees, sujets, bati)
    if choix.toits:
        from flore_toits import verifier_toits
        erreurs = verifier_toits(choix.jeu, donnees, sujets)
        exige(not erreurs, f"Contacts des troncs avec la charpente {erreurs[:8]}")
    if choix.avant:
        comparer_semis(choix.jeu, choix.avant, donnees, sujets)
