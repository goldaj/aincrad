"""Audit hors moteur des cellules, chantiers, modèles, appuis et paliers du 004.

Ne demande ni Blender ni GPU. Les résultats signalent un oubli d'export ou un
désaccord de données. Le contrôle de marche et la relecture restent séparés.
"""
from collections import Counter
import json
from math import dist, fsum, hypot, isclose, isfinite
from pathlib import Path
import struct
import zlib

from ateliers_004 import SCENES_004


def lire(nom):
    return json.loads(nom.read_text(encoding="utf-8"))


def verifier_bloc(f,position,taille,brut,etiquette):
    if f.tell()!=position or taille<=0 or brut<=0:
        raise ValueError(f"{etiquette} · enchaînement des blocs")
    bloc=zlib.decompress(f.read(taille))
    if len(bloc)!=brut:
        raise ValueError(f"{etiquette} · {len(bloc)} octets au lieu de {brut}")
    return bloc


def relever_modeles(fichier):
    """Comme le jeu, vérifier les noms des nœuds, indépendants des matériaux."""
    with fichier.open("rb") as f:
        magie,num,taille,longueur,code=struct.unpack("<4sIII4s",f.read(20))
        if (magie,num,taille,code)!=(b"glTF",2,fichier.stat().st_size,b"JSON"):
            raise ValueError(f"En-tête de modèle invalide · {fichier.name}")
        doc=json.loads(f.read(longueur))
    noms=[n["name"] for n in doc["nodes"] if "mesh" in n]
    if not noms or len(set(noms))!=len(noms):
        raise ValueError(f"Maillages absents ou répétés · {fichier.name}")
    return set(noms)


def verifier_poses(cellule,banque,poses,modeles):
    total=0
    for motif,series in poses.items():
        if motif not in modeles.get(banque,()):
            raise ValueError(f"{cellule} · modèle absent {banque}/{motif}")
        for distance,ligne in series.items():
            if float(distance)<0 or not ligne or len(ligne)%7 or not all(map(isfinite,ligne)):
                raise ValueError(f"{cellule} · transformation invalide de {motif}")
            for j in range(0,len(ligne),7):
                x,y,z,a,w,h,d=ligne[j:j+7]
                if min(w,h,d)<=0:
                    raise ValueError(f"{cellule} · taille invalide de {motif}")
                i,k=map(int,cellule.split("_"))
                if not (-.001<=x-76*i<=76.001 and -.001<=z-76*k<=76.001):
                    raise ValueError(f"{cellule} · {motif} hors cellule, en {x}, {z}")
                total+=1
    return total


def verifier_chantiers(art,monde,nom):
    d=lire(monde/f"quartiers_{nom}.json")
    if d["format"]!="aincrad.quartiers/1": raise ValueError("Format des quartiers")
    modeles={a.stem:relever_modeles(a) for a in (art/nom).glob("*.glb")}
    if nom=="rovia" and set(d["chantiers"])!=set(SCENES_004.values()):
        raise ValueError(f"Sources de Rovia non raccordées · {sorted(set(d['chantiers'])^set(SCENES_004.values()))}")
    pris=set()
    limites=set()
    poses=0
    for chantier,fiche in d["chantiers"].items():
        source=art.parent.parent/"sources/plateau"/f"{chantier}.blend"
        if not source.is_file(): raise ValueError(f"Source éditable absente · {chantier}")
        for f,rect in fiche["lots"].items():
            if f in limites or f not in modeles or rect[0]>=rect[2] or rect[1]>=rect[3]:
                raise ValueError(f"{chantier} · lot absent, répété ou rectangle inversé · {f}")
            limites.add(f)
            pris.add(f)
        for f,(banque,modele,*position) in fiche.get("roues",{}).items():
            if f not in fiche["lots"] or modele not in modeles[banque] or len(position)!=5:
                raise ValueError(f"Pivot mal raccordé · {chantier}")
            pris.add(banque)
        for f,places in fiche["instances"].items():
            pris.add(f)
            for k,ligne in places.items():
                poses+=verifier_poses(k,f,ligne,modeles)
    with (monde/f"{nom}_berges.bin").open("rb") as f:
        magie,pas,taille=struct.unpack("<4sII",f.read(12))
        if magie!=b"RP01" or pas!=76: raise ValueError("En-tête des berges")
        index=json.loads(f.read(taille))
        base=f.tell()
        for k,(offset,n,brut) in sorted(index.items(),key=lambda ligne:ligne[1][0]):
            cellule=json.loads(verifier_bloc(f,base+offset,n,brut,k))
            for banque,ligne in cellule.items():
                pris.add(banque)
                poses+=verifier_poses(k,banque,ligne,modeles)
        if f.read(1): raise ValueError("Cellule non référencée en fin de fichier")
    if pris!=set(modeles): raise ValueError(f"Banques orphelines · {sorted(set(modeles)^pris)}")
    if "Barque" not in modeles["gondoles"]: raise ValueError("Embarcation absente")
    print(f"{nom} · {len(d['chantiers'])} chantiers · {len(pris)} banques · {len(index)} cellules de berge · {poses} poses")
    return [f"{nom}/{f}" for f in sorted(modeles)]


def verifier_maillage(monde,nom,plan):
    semis=Counter()
    raccords={}
    with (monde/f"{nom}.bin").open("rb") as f:
        if struct.unpack("<4sIII",f.read(16))!=(b"RV4N",plan["taille"],plan["cote"],plan["rayon"]):
            raise ValueError("En-tête du quatrième plateau")
        for k,(adresse,n,brut,sommets,indices,eau,lots) in sorted(plan["secteurs"].items(),key=lambda x:x[1][0]):
            if not 0<=int(k)<plan["cote"]**2 or indices%3 or len(lots)%3 or eau not in (True,False):
                raise ValueError(f"Index de la tuile {k}")
            bloc=verifier_bloc(f,adresse,n,brut,k)
            if brut!=sommets*32+indices*4+sum(lots[2::3])*64:
                raise ValueError(f"Décompte des triangles ou du semis de {k}")
            # La couleur des aplombs dépend de la pente. Vérifier aussi la
            # continuité de la lumière aux raccords de deux secteurs.
            points=struct.iter_unpack("<3f",memoryview(bloc)[:sommets*12])
            normales=struct.iter_unpack("<3f",memoryview(bloc)[-sommets*12:])
            cote=plan["taille"]
            for (x,y,z),nrm in zip(points,normales,strict=True):
                a,b,c=nrm
                if b<0 or not .9981<=a*a+b*b+c*c<=1.0019:
                    raise ValueError(f"{k} · normale invalide en {x},{z}")
                if (x+cote*.5)%cote==0. or (z+cote*.5)%cote==0.:
                    if raccords.setdefault((x,z),(y,nrm))!=(y,nrm):
                        raise ValueError(f"{k} · raccord en {x},{z}")
            debut=20*sommets
            if max(struct.unpack_from(f"<{indices}I",bloc,debut))>=sommets:
                raise ValueError(f"Sommet hors tuile {k}")
            for j in range(0,len(lots),3):
                case,genre,quantite=lots[j:j+3]
                if case not in range(25) or quantite<1:
                    raise ValueError(f"Semis de la tuile {k}")
                semis[plan["especes"][genre]]+=quantite
        if f.read(1) or dict(semis)!=plan["semis"]:
            raise ValueError("Semis global incomplet")
    return sum(semis.values())


def verifier_paliers(monde,plan):
    tour=lire(monde/"granit.json")
    if tour["format"]!="aincrad.granit/1" or set(tour["niveaux"])!={str(i) for i in range(1,21)}:
        raise ValueError("Registre de la tour du quatrième incomplet")
    ancien=lire(monde/"sombre.json")["niveaux"]["20"]
    x,y,z=ancien["centre"]
    a,b=ancien["haut"]
    if [x+a,z+b]!=plan["stations"][0][1:3] or not isclose(y+ancien["cotes"][-1],100.):
        raise ValueError("La spirale du 003 ne débouche plus sur l'îlot")
    if plan["voies"][0][0]!=plan["poses"][0][0:3:2] or plan["voies"][12][-1]!=plan["poses"][29][0:3:2]:
        raise ValueError("Raccord des deux parvis")
    total=0.
    precedent=None
    for i in range(1,21):
        niveau=tour["niveaux"][str(i)]
        x,y,z=niveau["centre"]
        axe=niveau["axe"]
        h=niveau["cotes"]
        longueur=fsum(hypot(dist(a,b),y1-y0) for a,b,y0,y1 in zip(axe,axe[1:],h,h[1:]))
        if (niveau["numero"]!=i or niveau["reperes"]!=[530] or niveau["cle"]!=f"granit{i:02}"
                or [x,z]!=plan["stations"][29][1:3] or not isclose(y,4.6*(i-1))
                or axe[0]!=niveau["bas"] or axe[-1]!=niveau["haut"]
                or (precedent and axe[0]!=precedent) or len(axe)!=len(h) or h[0]!=0
                or not isclose(h[-1],4.6 if i<20 else 12.6)
                or abs(longueur-niveau["longueur"])>.00051):
            raise ValueError(f"Palier de la tour du sud à vérifier · {i}")
        precedent=axe[-1]
        total+=longueur
    if not isclose(y+h[-1],100.): raise ValueError("Hauteur de sortie du 004")
    print(f"Tour du sud · 20 volumes · 19 paliers · {total:.3f} m sur les axes en 3D")
    return [f"granit/granit{i:02}" for i in range(1,21)]+["granit/granit_parures"]


def verifier_galerie(monde,d):
    fiche=lire(monde/"quartiers_rovia.json")["chantiers"]["Conduit004"]
    if len(fiche["pertuis"])!=2 or set(fiche["coupes"])!=set(fiche["lots"]):
        raise ValueError("Les deux entrées et les tronçons doivent correspondre à la carte")
    for x,z,u,v in fiche["pertuis"]:
        if abs(hypot(u,v)-1.)>.001 or min(dist((x,z),p) for p in d["voies"][11])>7.5:
            raise ValueError("Le seuil du canal n'est plus sur l'axe du passage")
    def rang(cle):
        return int(cle.rsplit("_",1)[1])
    precedent=None
    for cle,sections in sorted(fiche["coupes"].items(),key=lambda ligne:rang(ligne[0])):
        if precedent and sections[0]!=precedent: raise ValueError(f"Raccord de voûte ouvert · {cle}")
        for a,b in zip(sections,sections[1:]):
            if dist(a[:2],a[2:])<5.4 or max(dist(a[:2],b[:2]),dist(a[2:],b[2:]))>7.:
                raise ValueError(f"Rupture sur le canal · {cle} · {a} puis {b}")
        precedent=sections[-1]
    if (len(set(d["sous_roche"]))!=len(d["sous_roche"]) or not d["sous_roche"]
            or not set(d["sous_roche"])<=set(range(501,501+len(d["poses"])))
            or not set(d["detours_couverts"])<=set(d["detours"])):
        raise ValueError("Point souterrain absent ou en double")
    zones=lire(monde/"emprises_rovia.json")
    eau=0
    for bas,(_,_,_,_),figures in zones:
        for teinte,contours in figures:
            if teinte==3 and bas: eau+=1
            if not contours or any(len(c)<8 or len(c)%2 or c[:2]!=c[-2:] for c in contours):
                raise ValueError("Contour incomplet sur le plan des quartiers")
    if eau<len(fiche["coupes"]): raise ValueError("Des tronçons manquent sur la carte")
    print(f"Plan local · {sum(len(z[2]) for z in zones)} emprises · {len(fiche['coupes'])} tronçons souterrains")


def verifier_004(art):
    monde=art.parent/"monde"
    d=lire(monde/"rovia.json")
    if (d["format"]!="aincrad.rovia/1" or d["rayon"]!=4850 or len(d["voies"])!=21
            or len(d["stations"])<35 or len(d["stations"])!=len(d["poses"])
            or len({p[4] for p in d["stations"]})!=len(d["poses"])):
        raise ValueError("Carte du quatrième, voies ou identifiants")
    for i,(x,y,z,u,v,inclinaison) in enumerate(d["poses"],501):
        if hypot(x,z)>d["rayon"] or hypot(x-u,z-v)<.1 or not 1.<=y<=99. or abs(inclinaison)>1.53:
            raise ValueError(f"Regard incorrect · {i}")
    # Un mélange d'abscisse locale et de coordonnée du monde expédie
    # la barque de l'autre côté du lac au milieu d'un parcours intérieur.
    for nom,voie in d["detours"].items():
        if len(voie)<2 or any(not isfinite(hypot(*p)) or hypot(*p)>d["rayon"] for p in voie):
            raise ValueError(f"{nom} · détour incomplet ou sortie du disque")
        for i,(a,b) in enumerate(zip(voie,voie[1:])):
            if dist(a,b)>100.:
                raise ValueError(f"{nom} · contrôler la portée de {i} à {i+1} ou ajouter un point intermédiaire")
    chemins=d["voies"]+list(d["detours"].values())
    for i,cotes in d["cotes_marche"].items():
        if not 0<=int(i)<len(chemins) or any(not isfinite(y) or not 0<=int(j)<len(chemins[int(i)])
                                             for j,y in cotes.items()):
            raise ValueError(f"{i} · cote de passage sans appui associé")
    coupes=lire(monde/"niveaux_rovia.json")
    for x,y,z,*_ in d["poses"][72:74]:
        niveaux=[n for fiche in coupes
                 if fiche["cadre"][0]<=x<=fiche["cadre"][2] and fiche["cadre"][1]<=z<=fiche["cadre"][3]
                 for n in fiche["coupes"] if abs(n["hauteur"]-y)<.12]
        if len(niveaux)!=1 or not niveaux[0]["formes"][0] or not niveaux[0]["escaliers"]:
            raise ValueError(f"Plan de palier manquant à {y}")
    verifier_galerie(monde,d)
    n=verifier_maillage(monde,"rovia",d)
    print(f"Rovia · {len(d['secteurs'])} secteurs · {n} plantations et roches · {len(d['poses'])} départs")
    return verifier_chantiers(art,monde,"rovia")+verifier_paliers(monde,d)


if __name__=="__main__":
    verifier_004(Path(__file__).resolve().parents[2]/"jeu/art")
