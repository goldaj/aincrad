"""Audit des raccords du plateau. --refaire utilise un nouveau dossier isolé."""
from __future__ import annotations

import argparse
from collections import defaultdict
from hashlib import sha256
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import zlib

import numpy as np

from terrain import CARTE, CULEES, HORUNKA, INTERIEURS, MONDE, N, ORIGINE, PAS, ROOT, TUILE, Terrain, triangle

ICI = Path(__file__).resolve().parent
JEU = ROOT / "jeu"
sys.path.insert(0, str(ROOT / "outils"))
from atelier3d.commun import scene_assets  # noqa: E402

RECETTE = ("terrain", "ouvrages", "chemins", "dalhari", "terrasses", "parvis", "parcs", "usure", "nuees", "hauts", "rocailles")
SORTIES = ("plateau.json", "plateau_eau.bin", "plateau_sol.bin", "plateau_sol_rgba.bin",
           "ouvrages.json", "chemins.json", "dalhari.json", "tables.json", "parvis.bin", "parcs.json", "usure.bin", "nuees.bin",
           "hauts.json", "hauts.bin", "rocailles.json")


def exiger(valide, message):
    if not valide:
        raise ValueError(message)


def lire(nom, format_):
    d = json.loads((MONDE / f"{nom}.json").read_text(encoding="utf-8"))
    exiger(d["format"] == f"aincrad.{format_}/1", f"Version inattendue dans {nom}")
    return d


def produire(dest):
    """Garder les sorties à part, y compris si une différence est décelée."""
    dest = dest.resolve()
    dest.mkdir(parents=True, exist_ok=False)
    entrees = [*ICI.glob("*.py"), MONDE / "terroir.bin", MONDE / "relief.bin"]
    entrees += [MONDE / "balcons.json", JEU / "art/horizons.glb"]
    entrees += [CARTE / f for f in ("foret.csv.gz", "hauteurs.r16.gz", "implantations.csv",
                                    "itineraires.json", "traces.json", "reperes.csv")]
    entrees += [CARTE.parent / "fabrication" / f for f in ("relief.cjs", "geographie.cjs", "cite.cjs")]
    for f in entrees:
        copie = dest / f.relative_to(ROOT)
        copie.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(f, copie)
    for nom in RECETTE:
        subprocess.run([sys.executable, "-B", "-X", "utf8", f"outils/plateau/{nom}.py"],
                       cwd=dest, check=True)
    return dest


def refaire(dest):
    dest = produire(dest)
    differentes = []
    for nom in SORTIES:
        def empreinte(racine):
            data = (racine / "jeu/monde" / nom).read_bytes()
            # Les postes peuvent employer des fins de ligne et des zlib différents.
            data = zlib.decompress(data) if nom.endswith(".bin") else data.replace(b"\r\n", b"\n")
            return sha256(data).digest()
        if empreinte(ROOT) != empreinte(dest):
            differentes.append(nom)
    exiger(not differentes, f"Sorties différentes, examiner {', '.join(differentes)}")
    print(len(SORTIES), "sorties reproduites, hors compression et fins de ligne")


def relief():
    d = lire("plateau", "plateau")
    exiger((d["etage"], d["pas"], d["n"], d["tuile"], tuple(d["origine"]), tuple(d["horunka"]))
           == (1, PAS, N, TUILE, ORIGINE, HORUNKA), "Repère incompatible")
    t = Terrain()
    eau = np.frombuffer(zlib.decompress((MONDE / "plateau_eau.bin").read_bytes()),
                        "<f4").reshape(t.grille.shape)
    profond = set(map(tuple, d["plein_lac"]))
    rives = set(map(tuple, d["eau"]))
    attendu = {(a,b) for a in range(N//TUILE) for b in range(N//TUILE)
               if math.hypot(*(v + u + (i+.5)*TUILE*PAS
                               for v,u,i in zip(ORIGINE, HORUNKA, (a,b)))) <= 5114}
    exiger(profond <= rives <= attendu and len(rives) == len(d["eau"])
           and len(profond) == len(d["plein_lac"]), "Emprise des lacs")
    for a,b,lo,hi in d["tuiles"]:
        exiger((a,b) in attendu, f"Case en double ou hors du disque en {a},{b}")
        attendu.remove((a,b))
        zone = np.s_[b*TUILE:(b+1)*TUILE+1, a*TUILE:(a+1)*TUILE+1]
        h, v = t.grille[zone], eau[zone]
        exiger(lo <= h.min() <= h.max() <= hi and np.isfinite(v).all(), f"Bornes en {a},{b}")
        if (a,b) in profond:
            exiger(np.ptp(v) == 0 and np.min(v-h) >= 2, f"Rive classée en eau profonde en {a},{b}")
    exiger(not attendu, "Trou dans la couverture du plateau")
    seuils_eau(t, eau)
    # Lignes de vue au ras de la prairie. Le test vérifie l'ouverture du
    # relief seul. Vérifier les arbres, la portée et l'éclairage dans le jeu.
    oeil = t.altitude(-702., 2235.) + 1.67
    lac = float(triangle(eau, (-761.-ORIGINE[0])/PAS, (2812.-ORIGINE[1])/PAS))
    exiger(lac > t.altitude(-761., 2812.), "Cible de la prairie hors du lac")
    for x,z,h in ((-761.,2812.,lac), (728.,2059.,28.89)):
        u = np.linspace(0., 1., 7001)
        coupe = t.altitude(-702.+u*(x+702.), 2235.+u*(z-2235.))
        exiger(np.min(oeil + (h-oeil)*u - coupe) > 1., f"Vue de la prairie fermée vers {x},{z}")
    # Les appuis d'origine doivent demeurer strictement ceux du pilote.
    z,x = np.mgrid[-342.5:343:PAS, -342.5:343:PAS]
    proche = np.hypot(x,z) <= 343.
    h = t.grille[((z-ORIGINE[1])/PAS).astype(int), ((x-ORIGINE[0])/PAS).astype(int)]
    pilote = np.fromfile(MONDE / "relief.bin", "<f4").reshape(385,385)
    delta = abs(h-triangle(pilote,x/10+192,z/10+192))[proche].max()
    exiger(delta < .0001, f"Horunka désaccordé de {delta:.5f} m")
    print(len(d["tuiles"]), "tuiles,", len(rives), "tuiles d'eau,", int(proche.sum()), "nœuds communs")
    return t


def seuils_eau(terrain, eau):
    """Recouper les triangles de la nappe et la parabole de chaque déversoir."""
    from terrain import lisse
    chutes = lire("tables", "tables")["chutes"]
    for nom in ("Lac", "Ravin"):
        d = chutes[nom]
        x, z = d["origine"]
        dx, dz = np.subtract(d["contact"], [x, z])
        vol = math.hypot(dx, dz)
        erreur = abs(d["y"] - 4.905*(vol/d["vitesse"])**2 - d["bas"])
        exiger(erreur < .001, f"{nom} · impact du jet à {erreur:.4f} m de la nappe basse")
        i0, j0 = (x-ORIGINE[0])/PAS, (z-ORIGINE[1])/PAS
        i1, j1 = int(i0)-14, int(j0)-14
        zone = np.s_[j1:j1+29, i1:i1+29]
        u, v = np.meshgrid((np.arange(29)+i1-i0)*PAS, (np.arange(29)+j1-j0)*PAS)
        h = terrain.grille[zone].astype(float)
        e = np.maximum(eau[zone], h-.6)
        # Refaire le rabattement du vertex de rives.gdshader, puis lire sur
        # les deux triangles de la grille, jamais sur une surface bilinéaire.
        f = np.clip((dx*u+dz*v)/(vol*vol), 0., 1.)
        ecart = np.abs(dz*u-dx*v)/vol
        versant = d["y"]-(d["y"]-d["bas"])*f*f-.137
        reprise = lisse((.609-ecart/d["largeur"])/.096)*lisse(f/.126)
        profil = e + reprise*(np.minimum(e, np.maximum(versant, h+.059))-e)
        # Cœur du jet avant dispersion. La lame d'eau au plus haut du clapot
        # (+53 mm) doit rester en dessous du rideau théorique central.
        bande = np.linspace(-.34, .34, 137)[None, :]*d["largeur"]
        aval = np.linspace(.0, 6.5, 651)[:, None]
        i = i0-i1 + (dz*bande+dx*aval)/(vol*PAS)
        j = j0-j1 + (dz*aval-dx*bande)/(vol*PAS)
        jet = d["y"] - 4.905*(aval/d["vitesse"])**2
        garde = float(np.min(jet-triangle(profil, i, j)))-.053
        exiger(garde>.025, f"{nom} · nappe trop proche du rideau, garde {garde:.4f} m")
        print(f"{nom} · {i.size} sondes, garde sous le jet central {garde*100:.1f} cm au clapot haut")


def seuils(t, p):
    nom=p["nom"]
    a=p["a"]
    c,s=math.cos(a),math.sin(a)
    def coord(u,v):
        return p["x"]+u*c-v*s, p["z"]+u*s+v*c
    if nom in CULEES:
        l,w=p["longueur"]*.5,p["largeur"]*.5
        v=np.linspace(-w,w,41)
        for k in (-1,1):
            appui=t.altitude(*coord(l*k,v))
            exiger(np.ptp(appui)<.002, f"{nom} incliné en travers")
        # Examiner toute la largeur du franchissement. Un passage au
        # centre seul n'aurait pas vu l'intrusion à gauche des Chenaux.
        x,z=np.meshgrid(np.linspace(-l+.51,l-.51,371),v)
        sol=t.altitude(*coord(x,z))
        profil=np.interp(x,np.linspace(-l,l,len(p["profil"])),p["profil"])
        exiger(np.min(profil-sol)>.003, f"Terre à travers le pont {nom}")
    if p["genre"]=="jetee":
        l,w=p["longueur"]*.5,p["largeur"]*.5
        x=np.linspace(0.,2*l,1+round(2*l/.01))[:,None]-l
        v=np.linspace(-w,w,71)[None,:]
        ecart=np.interp(x,np.linspace(-l,l,len(p["profil"])),p["profil"])-t.altitude(*coord(x,v))
        exiger(np.max(np.abs(ecart[0]))<.006, f"{nom} · ressaut au bord du quai")
        exiger(np.min(ecart[30:])>.002, f"{nom} · planches enterrées après la première lame")
        print(f"{nom} · {ecart.size} sondes, dernier contact de rive à "
              f"{np.max(np.where(ecart<=0.,x+l,0.)):.2f} m")
    if "marches" in p:
        exiger(len(p["marches"])==19, "Nombre de marches à Rēzeru")
        for bord,pas,w,h in p["marches"]:
            exiger(h>t.altitude(*coord(bord+pas*.5,0)), "Dalle enterrée")
    if "flotteurs" in p:
        plants = np.array(p["flotteurs"])
        u,v,h,rayon,fleur = plants.T
        x,z=coord(u,v)
        exiger(np.min(abs(v)-rayon) > p["largeur"]*.5, "Feuille sous un pont")
        exiger(np.any(fleur>=0), f"Floraison absente sur {nom}")
        exiger(np.all(h-t.altitude(x,z)>.68), "Nénuphar sur la berge")


def profils(t, lignes):
    """Les fortes ruptures de dévers en bord de chemin échappent à l'essai sur l'axe."""
    for nom in ("ouest", "nord-bois", "direct", "tour", "est", "traverse", "pente", "ferme"):
        axe = np.asarray(lignes[nom])
        normale = np.gradient(axe, axis=0)[:, [1, 0]] * [1, -1]
        normale /= np.maximum(np.linalg.norm(normale, axis=1), .1)[:, None]
        bandes = axe[:, None, :] + normale[:, None, :] * np.linspace(-8., 8., 33)[None, :, None]
        hauteurs = t.altitude(*bandes.transpose(2, 0, 1))
        pentes = np.abs(np.diff(hauteurs, axis=1)) / .5
        p95 = np.percentile(pentes, 95)
        taille = np.mean(np.max(pentes[:, 6:26], axis=1) > .25)
        print(f"{nom} · {len(axe)} coupes · dévers P95 {p95:.2%} · accotements > 25 % sur {taille:.2%}")
        if nom == "ouest":
            exiger(p95 < .17 and taille < .06, "Revoir le talus entre le bois et la prairie")


def voies(t):
    reseau = lire("chemins", "voies")
    lignes = reseau["routes"]
    profils(t, lignes)
    exiger(not INTERIEURS.intersection(lignes), "Tracé intérieur dans les routes jouables")
    for nom, points in lignes.items():
        for a,b,c in zip(points, points[1:], points[2:]):
            u, v = math.dist(a,b), math.dist(b,c)
            exiger(u*v > 0 and math.dist(a,c)**2 > (u-v)**2 + .02*u*v,
                   f"Demi-tour sur place ou doublon sur {nom} en {b}")
    exiger(len(reseau["rues"]) == 42, "Couverture incomplète du plan urbain")
    for points in reseau["rues"]:
        exiger(len(points)>=2 and all(math.hypot(x+HORUNKA[0],z+HORUNKA[1])<=4998.01 for x,z in points),
               "Rue hors du plateau")
        exiger(all(math.hypot(x+HORUNKA[0],z+HORUNKA[1]-4200.)<=2852.07 for x,z in points),
               "Rue au-delà de l'enceinte")
        exiger(max(math.dist(p,q) for p,q in zip(points,points[1:]))<40.01, "Rue discontinue")
    exiger(len(set(reseau["jardins"])) == 22, "Vérifier la couverture des jardins")
    quartiers = [f"rue-{i:02}" for i in range(44)] + ["rue-04-bis","rue-05-bis","rue-21-bis"]
    exiger(sorted(quartiers) == sorted(reseau["quartiers"]), "Couverture incomplète des rues de la Cité")
    extraits = ["parvis-marche", "marche-oratoire", "entre-quais", "vers-transept",
                "eperon", "chataigniers", "deux-mares", "defile", "greve-est", "vue-moulin", "couchant",
                "quai-tolbana"]
    for nom in reseau["public"] + reseau["ouvrages"] + reseau["jardins"] + quartiers + extraits:
        pts = lignes[nom]
        exiger(len(pts) >= 2 and max(math.dist(a,b) for a,b in zip(pts,pts[1:])) < 5.02,
               f"Saut sur {nom}")
        exiger(all(math.hypot(x+HORUNKA[0],z+HORUNKA[1]) <= 4999.56 for x,z in pts),
               f"Sortie du disque sur {nom}")
    for nom in ("voie-haute", "chemin-est", "vallon", "passage-est", "reflet"):
        v = lignes[nom]
        exiger(max(math.dist(a,b) for a,b in zip(v,v[1:])) < 5.02, f"Discontinuité de {nom}")
    # Depuis la croupe à l'écart de la piste, la première silhouette
    # est le grand moulin. Viser le moyeu, avancé de 7,20 m sur le fût.
    from bati_plan import bourgs
    m = next(p for p in bourgs() if p.nom == "Eolienne0")
    x,z = np.subtract(m.local(0.,7.2), HORUNKA)
    h = t.altitude(m.x-HORUNKA[0],m.z-HORUNKA[1])+18.55*m.echelle[1]
    chemin = lignes["vue-moulin"]
    exiger(chemin[0] == lignes["col"][0] and
           all(chemin[0] == lignes[n][-1] for n in ("fin-est","sortie","nord-raccord")),
           "Le détour se détache du carrefour")
    x0,z0 = chemin[-1]
    oeil = t.altitude(x0,z0)+1.67
    u = np.linspace(0.,1.,7001)
    profil = t.altitude(x0+(x-x0)*u,z0+(z-z0)*u)
    exiger(np.hypot(x0-x,z0-z)<720 and np.min(oeil + (h-oeil)*u - profil)>1.,
           "Vue du col fermée vers le grand moulin")
    for p in lire("ouvrages", "ouvrages")["tabliers"]:
        nom = p["nom"]
        seuils(t,p)
        exiger("pont-"+nom.lower() in reseau["ouvrages"], f"Essai manquant pour {nom}")
        if p["genre"] not in ("jetee","amarre"):
            for i, signe in ((0,-1), (-1,1)):
                l = signe * p["longueur"]/2
                h = t.altitude(p["x"]+l*math.cos(p["a"]), p["z"]+l*math.sin(p["a"]))
                exiger(abs(p["profil"][i]+.014-h) < .001, f"Appui de {nom} à reprendre")
    for f in ("vues", "cotes"):
        poses = json.loads((ICI / f"{f}.json").read_text(encoding="utf-8"))
        for k, pose in poses.items():
            exiger(len(pose)==6 and all(map(math.isfinite, pose)), f"Cadrage {k} invalide")
    print(len(reseau["public"]), "axes et", len(reseau["ouvrages"]), "franchissements,",
          len(reseau["jardins"]), "passages dans les jardins et", len(quartiers), "rues de la Cité")


def sente_de_dalhari(t):
    """Mesurer la sente jouable, y compris les petites courbes entre deux jalons."""
    from eperon import CENTRE, sente
    from parvis import HAUTEUR, LARGEUR, METRE
    trace=np.array(lire("chemins","voies")["routes"]["eperon"])
    exiger(np.array_equal(trace[[0,-1]],np.asarray(sente())[[0,-1]]), "Arrêts de l'éperon déplacés")
    u=np.vstack([np.linspace(p,q,1+math.ceil(math.dist(p,q)*20),endpoint=False)
                 for p,q in zip(trace,trace[1:])]+[trace[-1:]])
    x,z=u.T
    h=t.altitude(x,z)
    pente=np.abs(np.diff(h))/np.hypot(*np.diff(u,axis=0).T)
    exiger(pente.max()<.33, "Rupture de pente au sortir du bois")
    # Lecture ponctuelle de la semelle et bilinéaire de la terre. La sente
    # reste continue au centre sans passer en marche sur dalle.
    i,j=((u-CENTRE+[1344.,4032.])/METRE).T
    carte=np.frombuffer(zlib.decompress((MONDE/"parvis.bin").read_bytes()),
                        "u1").reshape(HAUTEUR,LARGEUR)
    pas=carte[j.astype(int),i.astype(int)]
    a,b=(i-.5).astype(int),(j-.5).astype(int)
    r,s=i-.5-a,j-.5-b
    filtre=((1-s)*((1-r)*carte[b,a]+r*carte[b,a+1])+
            s*((1-r)*carte[b+1,a]+r*carte[b+1,a+1]))
    exiger(pas.min()>68 and pas.max()<105 and filtre.min()>71, "Coupure de la terre sur la sente")
    # Plaine vue au sud, à travers un éventail de 57 degrés. Ne tester que
    # le relief ici. Les houppiers et les roches demandent une visite du jeu.
    v=np.linspace(0.,1.,2049)
    a=np.deg2rad(np.linspace(-28.,29.,17))[:,None]
    x,z=x[-1]+232.*v*np.sin(a),z[-1]+232.*v*np.cos(a)
    h=t.altitude(x,z)
    visee=h[:,0:1]+1.67+(h[:,-1:]-h[:,0:1])*v
    exiger(h[:,0].min()-h[:,-1].max()>20. and np.min(visee-h)>.54, "Ressaut masqué depuis l'éperon")
    print(f"Éperon · {len(u)} sondes, pente {pente.max():.1%}, terre {pas.min()} et filtre "
          f"{filtre.min():.1f}/255, {h.size} sondes sur la plaine")


def galerie_est():
    """Contrôler la pierre sous l'intrados, pas seulement sur l'axe du passage."""
    from bati_plan import enceinte
    from parvis import HAUTEUR, LARGEUR, METRE, X0, Z0
    porte = next(p for p in enceinte() if p.nom == "Porte2")
    dalles = np.frombuffer(zlib.decompress((MONDE/"parvis.bin").read_bytes()),
                           "u1").reshape(HAUTEUR, LARGEUR)
    c, s = math.cos(porte.angle), math.sin(porte.angle)
    u = np.linspace(-38.51, -16.69, 101)[None, :]
    v = np.linspace(-15.69, -.19, 73)[:, None]
    i = (porte.x + u*c - v*s - X0)/METRE
    j = (porte.z + u*s + v*c - Z0)/METRE
    # La semelle lit le texel courant. Les touffes et l'allée, elles,
    # interpolent depuis les centres des quatre cellules adjacentes.
    valeur = dalles[j.astype(int),i.astype(int)]
    x, y = (i-.5).astype(int), (j-.5).astype(int)
    a, b = i-.5-x, j-.5-y
    filtre = ((1-b)*((1-a)*dalles[y,x]+a*dalles[y,x+1])+
              b*((1-a)*dalles[y+1,x]+a*dalles[y+1,x+1]))
    exiger(valeur.min()>68 and filtre.min()>104.5, "Galerie est · trou dans le pavement")
    print(f"Galerie est · {i.size} sondes, pavé {valeur.min()} et filtre {filtre.min():.1f}/255 au moins")


def maillages():
    from surfaces import verifier_surfaces
    banques = defaultdict(set)
    for p in lire("ouvrages", "ouvrages")["tabliers"]:
        cle = p["genre"]
        if cle == "ville":
            cle = f"pierre_{p['variante']//3}"
        if cle in ("jetee","amarre"):
            cle = "amarrages"
        banques["ouvrages",cle].add(p["nom"])
    for famille in ("dalhari","rocailles"):
        for k, p in lire(famille, famille)["lots"].items():
            banques[famille,p["banque"]].add(k)
    for k, p in lire("tables", "tables")["sites"].items():
        cle = k.lower() if p["genre"] == "table" else "ressauts"
        banques["tables",cle].add(k)
    for k, p in lire("parcs", "parcs")["sites"].items():
        banques["parcs",p["banque"]].add(k)
    for k in lire("hauts", "hauts")["sites"]:
        banques["balcons",k.lower()].add(k)
    for (famille,_), noms in list(banques.items()):
        banques[famille,"silhouettes"].update("Loin_"+n for n in noms)
    banques["dalhari","silhouettes"].update(("Pas_Belvedere","Pas_Ruines","Pas_Sortie"))
    banques["tables","silhouettes"].update(("Sol_Sources","Sol_Astronome","Sol_Verger"))
    for famille in ("ouvrages", "dalhari", "tables", "parcs", "balcons", "rocailles"):
        glb = []
        for (f,cle), noms in banques.items():
            if f != famille:
                continue
            chemin = f"art/{famille}/{cle}.glb"
            glb.append(chemin)
            # Attacher les bons modèles à chaque banque de secteurs du jeu.
            with (JEU / chemin).open("rb") as fichier:
                taille = struct.unpack_from("<I", fichier.read(20), 12)[0]
                doc = json.loads(fichier.read(taille))
            objets = {o["name"] for o in doc["nodes"] if "mesh" in o}
            exiger(objets == noms, f"{chemin} · écart sur {noms ^ objets}")
            verifier_surfaces(JEU / chemin)
        bilan = scene_assets.audit(JEU, {
            "schema": "scene-3d/1", "glb": glb, "godot_import": True,
            "attributes": ["POSITION","NORMAL","COLOR_0","TEXCOORD_0","TEXCOORD_1"],
        })
        print(famille, len(glb), "GLB,", bilan["meshes"], "maillages,", bilan["triangles"], "triangles")


def niveau_du_tablier(pts, tri, d):
    """Sonder la peau réellement dessinée, y compris au ras des deux culées."""
    demi = d["longueur"]/2
    profil = np.asarray(d["profil"])
    abscisse = np.linspace(-demi,demi,len(profil))
    # Les platelages en bois ont un joint d'air et une sous-face continue.
    # Inclure les deux bouts à 12 mm près, sans tomber dans un joint extérieur.
    x = np.linspace(-demi+.012,demi-.012,1+math.ceil(2*demi/.05))
    y = np.interp(x,abscisse,profil)-profil[0]
    # Sur les deux jetées, les casiers, les glènes et les séchoirs
    # occupent les rives. Conserver la bande libre entre les casiers.
    bord = d["largeur"]*.18 if d["genre"]=="jetee" else d["largeur"]*.5-.963
    lignes = [0.,-.357,.357,-bord,bord]
    if bord > 1.45:
        lignes.extend([-.59*bord,.59*bord])
    return ecarts_pose(pts,tri,x,y,lignes)


def ecarts_pose(pts,tri,x,y,lignes):
    """Mesurer la peau au-dessus des cotes y le long des axes parallèles x."""
    a,b,c = pts[tri].astype(float).transpose(1,0,2)
    u,v = b-a,c-a
    det = u[:,0]*v[:,2]-u[:,2]*v[:,0]
    haut = np.maximum(np.maximum(a,b),c)
    bas = np.minimum(np.minimum(a,b),c)
    valides = (abs(det)>1.e-10)&(haut[:,0]>=x[0])&(bas[:,0]<=x[-1])
    erreurs = []
    for z in lignes:
        faces = np.flatnonzero(valides&(bas[:,2]<=z)&(haut[:,2]>=z))
        debut = np.searchsorted(x,bas[faces,0])
        fin = np.searchsorted(x,haut[faces,0],side="right")
        # Évaluer seulement les points inclus dans la boîte de chaque face.
        n = fin-debut
        f = np.repeat(faces,n)
        i = np.arange(len(f))+np.repeat(fin-np.cumsum(n),n)
        dx,dz = x[i]-a[f,0],z-a[f,2]
        s = (dx*v[f,2]-dz*v[f,0])/det[f]
        r = (dz*u[f,0]-dx*u[f,2])/det[f]
        ecart = a[f,1]+s*u[f,1]+r*v[f,1]-y[i]
        dedans = (s>=-1.e-8)&(r>=-1.e-8)&(s+r<=1.+1.e-8)&(ecart<2.10)
        cote = np.full(len(x),-np.inf)
        np.maximum.at(cote,i[dedans],ecart[dedans])
        erreurs.append(cote)
    return np.stack(erreurs)


def assises(racine=JEU):
    from surfaces import surfaces
    modeles = {d["nom"]:d for d in lire("ouvrages","ouvrages")["tabliers"]}
    comptage = defaultdict(list)
    for chemin in sorted((racine / "art/ouvrages").glob("*.glb")):
        for nom,pts,tri,_ in surfaces(chemin):
            d = modeles[nom.removeprefix("Loin_")]
            loin = nom.startswith("Loin_")
            pierre = d["genre"] in ("ville","jardin","arche")
            mesures = niveau_du_tablier(pts,tri,d)
            creux = -.058 if not pierre else -.041 if loin else -.016
            exiger(np.all((mesures>=creux)&(mesures<=.016)),
                   f"{nom} · écart dessin/appui {mesures.min():+.4f} à {mesures.max():+.4f} m")
            comptage["pierre" if pierre else "bois",loin].append(mesures.reshape(-1))
    for (matiere,loin),lignes in sorted(comptage.items()):
        valeurs = np.concatenate(lignes)
        print(f"Tabliers {matiere} {'loin' if loin else 'près'} · {len(lignes)} modèles, "
              f"{len(valeurs)} sondes, écarts {valeurs.min()*1000:+.1f} à {valeurs.max()*1000:+.1f} mm")
    exiger(sum(map(len,comptage.values()))==2*len(modeles), "Portées des tabliers incomplètes")


def escaliers_est(t, racine=JEU):
    """Grille commune, nez de marche et appuis sous les deux arcs."""
    from surfaces import surfaces
    from vestiges import SEUILS
    from terrain import local
    quartier=lire("dalhari","dalhari")
    dalles=racine/"art/dalhari"
    for id,seuil in SEUILS.items():
        d=quartier["assises"][id]
        exiger(d==seuil.assise(local),f"{id} · implantation des marches")
        c,s=d["axe"]
        px,pz=d["pivot"]
        rangs=d["rangs"]
        u=np.linspace(-5.123,5.123,257)[None,:]
        v=np.concatenate([np.linspace(b+.011,e-.011,47) for b,e,_ in rangs])[:,None]
        h=np.repeat([y for _,_,y in rangs],47)[:,None]
        marge=h-t.altitude(px+c*u-s*v,pz+s*u+c*v)
        exiger(marge.min()>.012 and marge.max()<.59,
               f"{id} · le terrain sort des marches ou ne les touche plus")
        x,z=quartier["lots"][id]["centre"]
        for nom,chemin in [(id,dalles/(id.lower()+".glb")),("Pas_"+id,dalles/"silhouettes.glb")]:
            _,points,tri,_=next(surfaces(chemin,nom))
            # Abscisse suivant la marche. La collision dessert aussi les
            # rangs du fond que le ressaut rocheux interdit de traverser.
            a,b=points[:,[0,2]].astype(float).T
            a+=x-px
            b+=z-pz
            p=np.stack([b*c-a*s,points[:,1],a*c+b*s],axis=1)
            tab=np.array([(z,y) for b,e,y in reversed(rangs)
                          for z in np.linspace(b+.033,e-.033,29) if id!=nom or z>=-3.156])
            if id!=nom:
                points_appui=sorted({(v,h) for b,e,y,z in d["appuis"] for v,h in ((b,y),(e,z))})
                tab[:,1]=np.interp(tab[:,0],*np.array(points_appui).T)
            limites=(-.034,.009) if id==nom else (-.001,.001)
            valeurs=ecarts_pose(p,tri,*tab.T,np.linspace(-1.681,1.681,13))
            exiger(valeurs.min()>=limites[0] and valeurs.max()<=limites[1],
                   f"{nom} · nez de marche {valeurs.min():+.4f} à {valeurs.max():+.4f} m")
            print(f"{nom} · {valeurs.size} sondes, écarts entre {valeurs.min()*1000:+.1f} et {valeurs.max()*1000:+.1f} mm")
        print(f"{id} · {marge.size} sondes au sol, pierre entre {marge.min()*100:.1f} et {marge.max()*100:.1f} cm au-dessus du terrain")


def usure_des_pistes():
    from usure import ecart, GRILLE, INTENSITES
    carte = np.frombuffer(zlib.decompress((MONDE / "usure.bin").read_bytes()), "u1")
    carte = carte.reshape(GRILLE, GRILLE, 2)
    profils = list(ecart(carte))
    exiger(len(profils) == len(INTENSITES), "Certaines pistes ne sont pas couvertes")
    for cle, (_, p95, maxi), n in profils:
        exiger(n and p95 <= .08 and maxi <= .30, f"Usure latérale à revoir pour {cle}")
    print(len(profils), "pistes,", sum(n for _, _, n in profils),
          "lectures signées, écart maximal %.3f m" % max(q[2] for _, q, _ in profils))


def nuees():
    from nuees import COUPES, COTE
    brut = zlib.decompress((MONDE / "nuees.bin").read_bytes())
    volume = np.frombuffer(brut, "u1").reshape(COUPES, COTE, COTE, 4)
    exiger(not volume[[0, -1]].any(), "Une limite verticale de la nappe est visible")
    relief = volume[..., 0].astype("f4")
    masque = relief > 16
    exiger(.2 < masque.mean() < .8, "Couverture des nuées à revoir")
    # Une couture doit rester du même ordre que le pas entre deux cellules
    # voisines. Un décalage d'un axe complet donne une discontinuité franche.
    for axe in (1, 2):
        interieur = np.abs(np.diff(relief, axis=axe)).mean()
        raccord = np.abs(relief.take(0, axis=axe) - relief.take(-1, axis=axe)).mean()
        exiger(0 < raccord < 1.5 * interieur, f"Couture des nuées sur l'axe {axe}")
    jour, soir, ciel = volume[masque, 1], volume[masque, 2], volume[masque, 3]
    exiger((jour != soir).mean() > .5 and ciel.min() < 12 and ciel.max() > 248,
           "Canaux d'éclairage incomplets")
    print(COUPES, "coupes de nuées, %.1f %% du volume au-dessus de 16/255" % (100 * masque.mean()))


def sommets():
    """Contrôler le repère du quadrillage indépendamment de celui du jeu."""
    from hauts import BASE, COTE, ECHELLE, LIEUX, PAS as maille, POSES, serie, transfo
    data = lire("hauts","hauts")["sites"]
    exiger(len(data)==4, "Boisements absents des hauteurs")
    brut = zlib.decompress((MONDE / "hauts.bin").read_bytes())
    grille = np.frombuffer(brut,"u1").reshape(2*COTE,2*COTE,4)
    essences = set()
    erreurs, plantes, axes = [],0,0
    quadrants = set()
    for i,(surface,tours,piliers) in serie():
        nom = LIEUX[i][0]
        j = data[nom]
        exiger((j["indice"],j["centre"],j["axes"]) == (i,*POSES[i]), f"Repère de {nom}")
        exiger(len(surface.tri)==4592 and j["cloches"]==tours and j["piliers"]==piliers,
               f"Assises de {nom}")
        x,y,z = j["centre"]
        cx,cz = COTE*int(x<0),COTE*int(z>0)
        quadrants.add((cx,cz))
        q = grille[cz:cz+COTE,cx:cx+COTE,:].astype("f8")
        sol = BASE+(q[:,:,0]*256+q[:,:,1])/ECHELLE
        exiger((sol>BASE).sum()>99000 and (q[:,:,2]>245).sum()>350 and
               (q[:,:,3]>219).sum()>50 and not q[[0,-1]].any() and not q[:,[0,-1]].any(),
               f"Emprise des canaux de {nom}")
        essences.add(tuple(sorted({a[6] for a in j["arbres"]})))
        points = []
        for a in j["arbres"]:
            u,h,v = np.array(a[:3])@transfo(i)
            hauteur = min(1.62,np.linalg.norm(transfo(i)[0])/j["axes"][2])*j["axes"][2]*a[3]*a[5]
            points.append((u,v,h+.028*hauteur))
        points.extend((a[1],a[2],a[7]+.011) for a in j["fleurs"])
        plantes+=len(points)
        for u,v,h in points:
            repere=surface.hauteur(u,v)
            exiger(repere is not None and abs(repere-h)<.001, f"Pied en l'air à {nom}")
        points.extend((u-x,v-z,h-y) for u,v,h in j["chemin"])
        for u,v,h in points:
            px,pz = u/maille+COTE*.5-.5,v/maille+COTE*.5-.5
            m,n = math.floor(px),math.floor(pz)
            fx,fz = px-m,pz-n
            # Le GPU interpole les deux octets ensemble avant de décoder.
            lecture = ((1-fz)*((1-fx)*sol[n,m]+fx*sol[n,m+1])+
                       fz*((1-fx)*sol[n+1,m]+fx*sol[n+1,m+1]))
            erreurs.append(abs(h+y-lecture))
        for u,v,h in j["chemin"]:
            m,n=math.floor((u-x)/maille+COTE/2),math.floor((v-z)/maille+COTE/2)
            exiger(q[n,m,3]>113 and abs(surface.hauteur(u-x,v-z)+y-h)<.001, f"Sentier à {nom}")
            axes+=1
    exiger(len(quadrants)==len(essences)==4, "Répétition des essences ou des quadrants")
    print(plantes, "pieds et", axes, "jalons sur les balcons, altitude des touffes en mm (P95 et max)",
          np.round(np.percentile(erreurs,[95,100])*1000,3))
    exiger(max(erreurs)<.05, "Herbes trop éloignées du sol triangulé")


def plis(jeu=JEU):
    """Contrôler les vraies feuilles de près, après transport de Blender au GLB."""
    from surfaces import surfaces
    compte = defaultdict(int)
    for famille in ("dalhari", "tables", "parcs", "ouvrages"):
        for chemin in sorted((jeu/"art"/famille).glob("*.glb")):
            if chemin.stem=="silhouettes":
                continue
            for nom, pts, tri, nature in surfaces(chemin):
                for mat in (46,47):
                    faces = tri[nature[tri[:,0]]==mat]
                    if not len(faces):
                        continue
                    compte[famille,mat] += len(faces)
                    # Rabattre les sommets dupliqués pour les normales, la
                    # couleur et les coutures. Garder la position exacte.
                    unique, coins = np.unique(pts[faces.flatten()], axis=0, return_inverse=True)
                    ids = coins.astype(np.int64).reshape(-1, 3)
                    n = len(unique)
                    ordre = np.sort(ids, axis=1)
                    code = (ordre[:,0]*n+ordre[:,1])*n+ordre[:,2]
                    exiger(len(np.unique(code))==len(code), f"{nom} · recto et verso confondus")
                    suivant = np.roll(ids, 1, axis=1)
                    avant = np.sort((ids*n+suivant).flatten())
                    arriere = np.sort((suivant*n+ids).flatten())
                    exiger(np.array_equal(avant,arriere), f"{nom} · bord végétal ouvert")
                    a,b,c = unique[ids].transpose(1,0,2).astype(float)
                    surface = np.linalg.norm(np.cross(b-a,c-a),axis=1)
                    exiger(float(surface.min())>1e-10, f"{nom} · bord végétal écrasé")
    exiger(compte["dalhari",46] and compte["tables",46] and compte["tables",47] and compte["parcs",46], "Feuillage de près manquant")
    exiger(compte["ouvrages",46] and compte["ouvrages",47], "Couronnes du pont des Jardins manquantes")
    print("Limbes et pétales des parois, terrasses, chutes, corbeilles et murs ·",sum(compte.values()),"triangles fermés")


def passages_rezeru(t):
    """Mesurer les pierres des deux familles, aux deux niveaux, face aux huit seuils."""
    from surfaces import surfaces
    from dalhari import abords_rezeru
    from terrain import local

    # Un axe peut monter doucement tout en restant en fort dévers.
    # Contrôler les deux composantes sur toute la largeur de l'approche.
    from bati_plan import PIERRES, maisons
    p=next(q for q in maisons() if q.nom=="Reze6")
    _,u,h,n=PIERRES[p.x]
    nez=5.32+.292+.281*(n-1)-.003+.267
    cote=t.altitude(*local(p.x,p.z))+(h-.137*(n-1)+.003)*p.echelle[1]
    large=np.linspace(-1.,1.,41)[:,None]
    long=np.linspace(nez,11.35,100)[None,:]
    x,z=local(*p.local(u+large/p.echelle[0],long))
    nu=t.altitude(x,z)
    delta=cote-nu[:,0]
    gx=(t.altitude(x+.01,z)-t.altitude(x-.01,z))/.02
    gz=(t.altitude(x,z+.01)-t.altitude(x,z-.01))/.02
    pente=float(np.degrees(np.arctan(np.hypot(gx,gz))).max())
    exiger(.086<=delta.min()<=delta.max()<=.184, "Première marche noyée ou trop haute à Rēzeru")
    exiger(pente<26.,f"Dévers au perron de la faille de Rēzeru · {pente:.1f}°")
    print(f"Perron de la faille · {nu.size} hauteurs, {pente:.2f}°, "
          f"nez à {delta.min()*100:.1f}–{delta.max()*100:.1f} cm")

    _,acces=abords_rezeru()
    exiger(len(acces)==8, "Nombre de perrons à Rēzeru")
    # Le simple aller-retour sur les quatre derniers mètres ne vérifie
    # ni la liaison à la rue ni le dégagement devant les piles de bois.
    rue = np.array(lire("chemins", "voies")["routes"]["parvis-r"])
    perrons = lire("rocailles", "rocailles")["portes"]
    exiger(len(perrons)==len(acces), "Accès incomplets à Rēzeru")
    approche = []
    for i, trace in enumerate(perrons):
        x, z, _, _, c, s = acces[i]
        but = np.array([x+1.5*s, z-1.5*c])
        exiger(np.min(np.linalg.norm(rue-trace[0], axis=1))<.003 and
               np.linalg.norm(but-trace[-1])<.003, f"Raccord de la ruelle {i} à Rēzeru")
        origine = np.array(trace[:-1])
        delta = np.diff(trace, axis=0)
        long = np.linalg.norm(delta, axis=1)
        exiger(long.min()>.4 and long.max()<10., f"Jalonnement de la ruelle {i} à Rēzeru")
        normale = delta[:, [1, 0]]*[1, -1]/long[:, None]
        sondes = origine[:, None, :] + np.linspace(0., 1., 101)[None, :, None]*delta[:, None, :]
        points = sondes[:, :, None, :] + normale[:, None, None, :]*np.linspace(-.48, .48, 9)[None, None, :, None]
        x, z = points.reshape(-1, 2).T
        gx = (t.altitude(x+.01, z)-t.altitude(x-.01, z))/.02
        gz = (t.altitude(x, z+.01)-t.altitude(x, z-.01))/.02
        devers = float(np.degrees(np.arctan(np.hypot(gx, gz))).max())
        approche.append(devers)
        exiger(devers<26., f"Dévers sur la ruelle {i} à Rēzeru · {devers:.2f}°")
    print("Rēzeru · dévers dans les huit ruelles", *(round(a, 2) for a in approche))
    triangles=0
    for famille in ("dalhari","rocailles"):
        registre=lire(famille,famille)["lots"]
        base=JEU/"art"/famille
        # Réserver au moins la largeur des marches et 6 m d'approche.
        actifs={nom for nom,d in registre.items()
                if math.hypot(d["centre"][0]+1238.,d["centre"][1]-2508.)<d["rayon"]+186.}
        fichiers={"silhouettes"}|{registre[nom]["banque"] for nom in actifs}
        compte=defaultdict(int)
        for banque in fichiers:
            for nom,pts,tri,_ in surfaces(base/(banque+".glb")):
                cle=nom.removeprefix("Loin_")
                if cle not in actifs:
                    continue
                compte[cle]+=1
                x0,z0=registre[cle]["centre"]
                x,z=pts[:,0].astype(float)+x0,pts[:,2].astype(float)+z0
                triangles+=len(tri)
                for u,v,w,d,c,s in acces:
                    a,b=x-u,z-v
                    # Rejeter les boîtes de triangles qui empiètent sur le
                    # couloir, y compris si aucun sommet ne tombe dedans.
                    q=(a*c+b*s)[tri]
                    face=(q.min(axis=1)<=w)&(q.max(axis=1)>=-w)
                    if not np.any(face): continue
                    profondeur=(b*c-a*s)[tri[face]]
                    conflit=(profondeur.min(axis=1)<=d)&(profondeur.max(axis=1)>=-d)
                    exiger(not np.any(conflit),f"{nom} · accès obstrué en {u:.2f} {v:.2f}")
        exiger(actifs and all(compte[k]==2 for k in actifs),f"{famille} · couverture de Rēzeru")
    print("Rēzeru,",len(acces),"portes libres dans les deux banques,",triangles,"triangles examinés")


def fragments(pts,faces):
    """Composantes connexes après soudure des coutures de normales et d'UV."""
    coord,index=np.unique(pts[faces.flatten()],axis=0,return_inverse=True)
    tri=index.reshape(-1,3)
    liens=np.arange(len(coord),dtype="<i4")
    while True:
        ancien=liens.copy()
        np.minimum.at(liens,tri,np.min(liens[tri],axis=1)[:,None])
        liens[:]=liens[liens]
        if np.array_equal(ancien,liens):
            break
    ordre=np.argsort(liens)
    return np.split(coord[ordre],np.flatnonzero(np.diff(liens[ordre]))+1)


def greves(t):
    """Lire les vraies racines et les graviers des jetées dans le repère du relief."""
    from surfaces import surfaces
    quais={d["nom"]:d for d in lire("ouvrages","ouvrages")["tabliers"] if d["genre"]=="jetee"}
    for nom,pts,tri,mat in surfaces(JEU/"art"/"ouvrages"/"amarrages.glb"):
        if nom not in quais:
            continue
        p=quais.pop(nom)
        c,s=math.cos(p["a"]),math.sin(p["a"])
        rayon=math.hypot(p["longueur"],p["largeur"])*.5+14.
        exiger(np.hypot(pts[:,0],pts[:,2]).max()<rayon, f"{nom} · emprise de rive dépassée")
        for code,titre in [(20,"galets"),(46,"feuilles")]:
            faces=tri[mat[tri[:,0]]==code]
            if code==20:
                # Même matériau pour les onze flotteurs du filet suspendu.
                attaches=np.min(pts[faces,1],axis=1)>1.
                exiger(len(fragments(pts,faces[attaches]))==11,f"{nom} · flotteurs du filet")
                faces=faces[~attaches]
            exiger(len(faces)>0,f"{nom} · {titre} manquants")
            morceaux=fragments(pts,faces)
            x,y,z=np.vstack(morceaux).T.astype(float)
            ecart=p["profil"][0]+y-t.altitude(p["x"]+x*c-z*s,p["z"]+x*s+z*c)
            debut=np.cumsum([0]+[len(m) for m in morceaux[:-1]])
            pieds=np.minimum.reduceat(ecart,debut)
            cimes=np.maximum.reduceat(ecart,debut)
            print(f"{nom} · {len(morceaux)} {titre}, pied le plus haut {max(pieds)*1000:.2f} mm, "
                  f"sommet le plus bas {min(cimes)*1000:.2f} mm")
            exiger(max(pieds)<-.001,f"{nom} · {titre} en l'air")
            exiger(min(cimes)>.0005,f"{nom} · {titre} sous terre")
    exiger(not quais,"Banque de rive incomplète")


def marais(t, jeu=JEU):
    """Les feuilles des rives et les hampes doivent partir du sol, hors des planches."""
    from surfaces import surfaces
    fichier=jeu/"art"/"ouvrages"/"pilotis.glb"
    ponts={p["nom"]:p for p in lire("ouvrages","ouvrages")["tabliers"] if p["genre"]=="pilotis"}
    second={nom:canal for nom,_,_,canal in surfaces(fichier,canal=1)}
    for nom,pts,tri,mat in surfaces(fichier):
        p=ponts.pop(nom)
        rayon=math.hypot(p["longueur"],p["largeur"])*.5+8.
        emprise=np.hypot(pts[:,0],pts[:,2]).max()
        exiger(emprise<rayon, f"{nom} · emprise de rive dépassée")
        c,s=math.cos(p["a"]),math.sin(p["a"])
        x,y,z=pts.T.astype(float)
        cote=p["profil"][0]+y-t.altitude(p["x"]+x*c-z*s,p["z"]+x*s+z*c)
        feuilles=mat==46
        hampes=(mat==0)&(second[nom]>=31.5)
        exiger(np.any(feuilles) and np.any(hampes), f"{nom} · plantation absente")
        exiger(np.min(abs(z[feuilles | hampes]))>p["largeur"]*.5+.147, f"{nom} · empiètement sur le tablier")
        exiger(np.all(hampes[tri].all(1)==hampes[tri].any(1)), f"{nom} · prise au vent partielle")
        morceaux=fragments(pts,tri[feuilles[tri[:,0]]])
        u,h,v=np.vstack(morceaux).T.astype(float)
        ecart=p["profil"][0]+h-t.altitude(p["x"]+u*c-v*s,p["z"]+u*s+v*c)
        debut=np.cumsum([0]+[len(m) for m in morceaux[:-1]])
        pieds=np.minimum.reduceat(ecart,debut)
        cimes=np.maximum.reduceat(ecart,debut)
        exiger(max(pieds)<-.001 and min(cimes)>.001, f"{nom} · limbes détachés de la berge")
        galets=fragments(pts,tri[mat[tri[:,0]]==20])
        exiger(len(galets)>0,f"{nom} · cailloux absents")
        u,h,v=np.vstack(galets).T.astype(float)
        ecart=p["profil"][0]+h-t.altitude(p["x"]+u*c-v*s,p["z"]+u*s+v*c)
        debut=np.cumsum([0]+[len(m) for m in galets[:-1]])
        exiger(max(np.minimum.reduceat(ecart,debut))<-.001 and min(np.maximum.reduceat(ecart,debut))>.001,
               f"{nom} · caillou hors du sol")
        # Lire les cinq points de la section basse de chaque hampe.
        racines=hampes & (second[nom]<32.003)
        base=np.unique(pts[racines],axis=0)
        exiger(len(base)>0 and len(base)%5==0, f"{nom} · anneau inférieur de tige incomplet")
        exiger(max(cote[racines])<-.001 and min(cote[racines])>-.022, f"{nom} · déchaussement de tige")
        print(f"{nom} · {len(morceaux)} feuilles, {len(galets)} galets, {len(base)//5} hampes, pied le plus haut "
              f"{max(max(pieds),max(cote[racines]))*1000:.2f} mm, rayon {emprise:.3f} m")
    exiger(not ponts, "Pont manquant dans le marais")


def niveau_du_front(sonde, faces):
    """Plus haute intersection verticale avec les faces de roche."""
    limite=sonde[:,::2]
    base,haut=faces.min(axis=1)[:,::2],faces.max(axis=1)[:,::2]
    utiles=((base<=limite.max(axis=0))&(haut>=limite.min(axis=0))).all(axis=1)
    if not utiles.any():
        return np.full(len(sonde),-np.inf)
    a,b,c=faces[utiles].transpose(1,0,2)
    u,v=b-a,c-a
    den=u[:,0]*v[:,2]-v[:,0]*u[:,2]
    intervalles=[]
    for q in np.array_split(sonde,len(sonde)//512+1):
        dx=q[:,None,0]-a[:,0]
        dz=q[:,None,2]-a[:,2]
        with np.errstate(divide="ignore",invalid="ignore"):
            s=(dx*v[:,2]-dz*v[:,0])/den
            t=(dz*u[:,0]-dx*u[:,2])/den
            y=np.where((s>=0)&(t>=0)&(s+t<=1)&(np.abs(den)>1e-10),a[:,1]+u[:,1]*s+v[:,1]*t,-np.inf)
        intervalles.append(y.max(axis=1))
    return np.hstack(intervalles)


def attache_feuillet(poly, faces):
    """Vérifier la pénétration des lames secondaires dans les gros bancs."""
    bas=poly[np.argsort(poly[:,1])[:6]]
    sonde=np.vstack([bas,bas.mean(axis=0)])
    return np.min(sonde[:,1]-niveau_du_front(sonde,faces))


def genevriers(base, lots):
    """Toucher la pierre avec le tronc, garder les éventails au-dessus."""
    from surfaces import surfaces
    for fichier,n in [("front3",9),("silhouettes",5)]:
        chemin=base/(fichier+".glb")
        cibles={k for k,p in lots.items() if {s[1] for s in p["pieces"]}&
                 {189209828,544763205,620359343,395019303}}
        pierre=[]
        sujets=[]
        feuilles=[]
        for nom,pts,tri,canal in surfaces(chemin,canal=1):
            k=nom.removeprefix("Loin_")
            if k not in cibles:
                continue
            x,z=lots[k]["centre"]
            appui=pts.astype(float)+[x,0.,z]
            pierre.append(appui[tri[canal[tri[:,0]]==22.]])
            arbres=fragments(pts,tri[canal[tri[:,0]]==25.])
            sujets.extend(p.astype(float)+[x,0.,z] for p in arbres if len(p)==9*n)
            feuilles.append(np.unique(appui[(canal>=24.)&(canal<24.5)],axis=0))
        exiger(len(sujets)==6, f"{fichier} · souches de la corniche incomplètes")
        relief=np.vstack(pierre)
        voisins=[np.min(q[:,1]-niveau_du_front(q,relief)) for q in sujets]
        sonde=np.vstack(feuilles)
        garde=min((q[:,1]-niveau_du_front(q,relief)).min() for q in feuilles)
        print(f"{fichier} · {len(sujets)} genévriers, maximum des bases {max(voisins):.4f} m, "
              f"{len(sonde)} sommets du feuillage, garde au repos {garde:.4f} m")
        exiger(max(voisins)<-.012 and garde>.08, f"{fichier} · reprendre les genévriers")


def cretes(t):
    """Profil et distance aux sols des bancs devant les deux versants."""
    from surfaces import surfaces
    base=JEU/"art"/"dalhari"
    lots=lire("dalhari","dalhari")["lots"]
    genevriers(base,lots)
    attendus={k:sum(p[0]=="levre" for p in v["pieces"]) for k,v in lots.items()}
    proche={}
    for banque in sorted({v["banque"] for v in lots.values() if v["banque"].startswith("front")}):
        for nom,pts,tri,canal in surfaces(base/(banque+".glb"),canal=1):
            if attendus[nom]:
                faces=tri[canal[tri[:,0]]==22.]
                proche[nom]=pts[faces]
    total=0
    plaques=0
    cotes=[]
    ajoutes=[]
    for nom,pts,tri,canal in surfaces(base/"silhouettes.glb","Loin_Plaque_",canal=1):
        id=nom.removeprefix("Loin_")
        if not attendus[id]:
            continue
        faces=tri[canal[tri[:,0]]==22.]
        exiger(len(faces)>0 and np.array_equal(pts[faces],proche.pop(id)),
               f"{id} · le front de roche change à distance")
        groupe=lots[id]
        ox,oz=groupe["centre"]
        pieces=fragments(pts,faces)
        bancs=[q for q in pieces if len(q)>12]
        ecailles=[q for q in pieces if len(q)==12]
        exiger(len(bancs)==attendus[id] and len(bancs)+len(ecailles)==len(pieces),f"{id} · nombre de pierres")
        total+=len(bancs)
        plaques+=len(ecailles)
        # Filtrer les 12 sommets des lames, conserver les faces de la roche.
        if ecailles:
            a=np.unique(np.vstack(bancs),axis=0)
            b=np.ascontiguousarray(pts)
            code=np.dtype((np.void,b.dtype.itemsize*3))
            axe=np.isin(b.view(code).ravel(),a.view(code).ravel())
            relief=pts[faces[axe[faces[:,0]]]].astype(float)
            for q in ecailles:ajoutes.append((attache_feuillet(q.astype(float),relief),id))
        for q in bancs:
            x,y,z=q.astype(float).T
            dy=y-t.altitude(x+ox,z+oz)
            cotes.append((dy.min(),dy.max(),np.hypot(x,z).max()-groupe["rayon"],id))
    exiger(not proche,"Silhouette manquante sur la lèvre")
    ancrage=max(q[0] for q in ajoutes)
    exiger(total==482 and plaques>500 and ancrage<-.012, "Lèvre incomplète ou écaille suspendue")
    exiger(max(q[0] for q in cotes)<-.02 and min(q[1] for q in cotes)>.11,
           "Une des grandes dalles ne traverse pas le sol")
    exiger(max(q[2] for q in cotes)<0., "Débordement sur un secteur voisin de la lèvre")
    print(f"Crêtes · {total} bancs solidaires du terrain, {plaques} feuillets, prise minimale "
          f"{-ancrage:.3f} m à la base")


def affleurements(t):
    """Lire les pierres du GLB. Une composante est un éclat ou un appui."""
    from surfaces import surfaces
    from dalhari import Parcours
    axes=Parcours()
    registre=lire("rocailles","rocailles")["lots"]

    base=JEU/"art"/"rocailles"
    for banque in ["silhouettes",*[lot["banque"] for lot in registre.values()]]:
        for nom,pts,tri,_ in surfaces(base/(banque+".glb")):
            lot=registre[nom.removeprefix("Loin_")]
            x0,z0=lot["centre"]
            sous_les_pieds=banque=="silhouettes"
            pieces=fragments(pts,tri)
            attendu=lot["appuis"] if sous_les_pieds else len(lot["pieces"])
            exiger(len(pieces)==attendu, f"{nom} · {len(pieces)} assises, besoin de {attendu}")
            # Hauteurs réelles des appuis et des éclats aux cassures.
            monde=np.vstack(pieces).astype(float)+[x0,0.,z0]
            x,y,z=monde.T
            ecart=y-t.altitude(x,z)
            debut=np.cumsum([0]+[len(p) for p in pieces[:-1]])
            lo,hi=np.minimum.reduceat(ecart,debut),np.maximum.reduceat(ecart,debut)
            exiger(max(lo)<-.002 and min(hi)>.0005, f"{nom} · pied {max(lo):.4f}, crête {min(hi):.4f}")
            exiger(np.hypot(x-x0,z-z0).max()<=lot["rayon"], f"Emprise dépassée à {nom}")
            if sous_les_pieds:
                # Rayon horizontal réel, enveloppant les sommets et les faces.
                for p in pieces:
                    q=p[:,::2].astype(float)
                    milieu=(q.max(axis=0)+q.min(axis=0))*.5
                    u,v=milieu+[x0,z0]+HORUNKA
                    r=float(np.linalg.norm(q-milieu,axis=1).max())
                    exiger(axes.libre(u,v,r,r,0.,2.46),f"{nom} · emprise sur le passage en {u:.2f} {v:.2f}")
                if nom=="Loin_Eperon":
                    from eperon import distance
                    # Réduire chaque composante à son cercle englobant réel
                    # avant de chercher le segment le plus proche.
                    centres=np.array([.5*(p.max(axis=0)+p.min(axis=0)) for p in pieces])[:,::2]
                    rayons=np.array([np.linalg.norm(p[:,::2]-c,axis=1).max() for p,c in zip(pieces,centres)])
                    marge=distance(*(centres.astype(float)+[x0,z0]).T)-rayons
                    exiger(marge.min()>1.62, "Rocher sur le bord de la sente")
                    print(f"Assises de la sente · {len(marge)} cercles, marge {marge.min():.3f} m")
            print(nom,len(pieces),"pierres, pied le plus haut",round(max(lo),4),"m, plus petite saillie",
                  round(min(hi),4),"m")


def verifier():
    maillages()
    assises()
    plis()
    usure_des_pistes()
    nuees()
    sommets()
    terrain=relief()
    greves(terrain)
    marais(terrain)
    cretes(terrain)
    affleurements(terrain)
    passages_rezeru(terrain)
    escaliers_est(terrain)
    galerie_est()
    sente_de_dalhari(terrain)
    voies(terrain)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--refaire", type=Path, help="Nouvelle racine de travail pour vérifier les sorties")
    args = cli.parse_args()
    if args.refaire:
        refaire(args.refaire)
    verifier()
