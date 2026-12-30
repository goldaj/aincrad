"""Contrôle du passage des troncs sous les toitures et avancées, en mètres."""
from collections import defaultdict, Counter
import json
from math import sin, cos, floor
import numpy as np
from bati_geometrie import lire, distance2, portion
from bati_plan import modele, plan
from bati import altitudes
from terrain import HORUNKA
from flore import ARBRES, SOL0, NOMS


# Contrôle de présence des couronnes à l'intérieur des enveloppes hautes.
# Les réserves sont conservatrices et prises sur la géométrie des modèles.
# Demi-longueur, demi-profondeur, bas et haut, en mètres du modèle de bâti.
HAUTEURS = {
    "Belvedere": (5.41, 4.16, 5.25, 9.98),
    "Pavillon": (24.6, 11.1, 6.51, 32.55),
    "Serre": (18., 9., 5.46, 14.),
    "Aqueduc": (10.03, 2.38, 5.22, 14.4),
    "Vestige": (10.03, 2.38, 5.22, 14.4),
}


def verifier_rameaux(jeu, lignes, genres, poses, niveaux):
    """Sommets des seuls modèles proches au repos, sans le mouvement des feuilles."""
    meta = json.loads((jeu / "monde" / "flore.json").read_text(encoding="utf-8"))
    variantes = {(round(v["x"]*100), round(v["z"]*100), v["parent"]): v["nom"]
                 for v in meta.get("variantes", [])}
    modeles = set(NOMS[:SOL0]) | set(variantes.values())
    bois = {}
    for path in (jeu / "art").glob("flore_*.glb"):
        for nom, (_, _, tri) in lire(path):
            if nom.startswith("Modele_") and nom.endswith("_Pres"):
                espece = nom.removeprefix("Modele_").removesuffix("_Pres")
                if espece in modeles:
                    bois[espece] = tri.reshape(-1,3)
    arbres = np.flatnonzero(genres < SOL0)
    x = lignes[arbres,3].astype(float) + HORUNKA[0]
    z = lignes[arbres,11].astype(float) + HORUNKA[1]
    ecarts = []
    vus = Counter()
    for b, niveau in zip(poses, niveaux):
        if b.nom not in HAUTEURS:
            continue
        sx, sz, bas, haut = HAUTEURS[b.nom]
        candidats = np.flatnonzero((x-b.x)**2 + (z-b.z)**2 < (b.rayon+19.)**2)
        c,s = cos(b.angle), sin(b.angle)
        for k in candidats:
            j = arbres[k]
            vus[b.nom] += 1
            cle = (round(lignes[j, 3]*100), round(lignes[j, 11]*100), genres[j])
            nom = variantes.get(cle, NOMS[genres[j]])
            matrice = lignes[j].reshape(4,4).astype(float)
            t = bois[nom] @ matrice[:3,:3].T
            t += (x[k]-b.x, matrice[1,3]-niveau, z[k]-b.z)
            u = t[:,0]*c+t[:,2]*s
            v = t[:,2]*c-t[:,0]*s
            ici = ((abs(u)<sx+.25) & (abs(v)<sz+.25) & (t[:,1]>bas) & (t[:,1]<haut))
            if b.nom=="Vestige":
                ici &= u<3.72
            if ici.any():
                ecarts.append(("feuillage",b.nom,nom,round(x[k],2),round(z[k],2)))
    print(f"Couronnes · {vus.total()} couples autour des cinq ouvrages ouverts, {len(ecarts)} contacts.")
    return ecarts


def verifier_greffe(nom, tri, mat, axe, r):
    """Un tronc inclus dans la banque du lieu remplace la forme du semis.
    Exiger du bois à son pied et une couronne. Une traverse de toiture,
    même prise dedans, reste candidate comme pour tout autre sujet.
    """
    if mat is None or mat.shape != tri.shape[:2]:
        raise ValueError(f"{nom} · table de matières absente")
    bois = np.all(np.isclose(mat, 5.), axis=1)
    feuilles = np.all(np.isclose(mat, 10.), axis=1)
    bas = tri[bois].reshape(-1, 3)
    proches = bas[(bas[:,1] > .06) & (bas[:,1] < 1.36)]
    pieds = np.linalg.norm(proches[:,[0,2]]-axe, axis=1)
    if (not len(pieds) or pieds.min() > r or bas[:,1].max() < 7. or not feuilles.any() or
            tri[feuilles,:,1].max() < 9.):
        raise ValueError(f"{nom} · greffe non raccordée au pied du semis")
    return bois | feuilles


def verifier_toits(jeu, lignes, genres):
    """Le rectangle des piliers laisse passer la marche. Le toit reste plein."""
    prototypes = {}
    matieres = {modele("Verger", j): None for j in range(3)}
    greffes = Counter()
    for path in (jeu / "art").glob("bati-*.glb"):
        prototypes.update(lire(path, matieres=matieres))
    poses = plan()
    niveaux = altitudes(poses)
    arbres = np.flatnonzero(genres < SOL0)
    x = lignes[arbres, 3].astype(float) + HORUNKA[0]
    z = lignes[arbres, 11].astype(float) + HORUNKA[1]
    y = lignes[arbres, 7].astype(float)
    hauteur = lignes[arbres, 15].astype(float)
    rayon = (np.array([a.tronc for a in ARBRES])[genres[arbres]] *
             np.hypot(lignes[arbres, 0], lignes[arbres, 8]))
    casiers = defaultdict(list)
    pas = 28
    for i, (a, b) in enumerate(np.floor(np.c_[x, z]/pas).astype(int).tolist()):
        casiers[a, b].append(i)
    geometrie = {}
    for nom, (bas, haut, _) in prototypes.items():
        geometrie[nom] = bas.min(axis=0), haut.max(axis=0)
    marge = rayon.max() + .2
    contacts = []
    tests = 0
    for k, p in enumerate(poses):
        sx, sy, sz = p.echelle
        variantes = [modele(p.nom, j) for j in range(3)]
        ext = np.maximum.reduce([np.maximum(abs(geometrie[n][0]), abs(geometrie[n][1])) for n in variantes])
        c, s = cos(p.angle), sin(p.angle)
        dx = ext[0]*sx*abs(c) + ext[2]*sz*abs(s) + marge
        dz = ext[0]*sx*abs(s) + ext[2]*sz*abs(c) + marge
        voisins = []
        for a in range(floor((p.x-dx)/pas), floor((p.x+dx)/pas)+1):
            for b in range(floor((p.z-dz)/pas), floor((p.z+dz)/pas)+1):
                voisins.extend(casiers.get((a,b), ()))
        if not voisins:
            continue
        t = np.asarray(voisins, dtype=int)
        u = (x[t]-p.x)*c+(z[t]-p.z)*s
        v = (z[t]-p.z)*c-(x[t]-p.x)*s
        r = rayon[t]
        proche = np.flatnonzero((abs(u) <= ext[0]*sx + r) & (abs(v) <= ext[2]*sz + r))
        for index in proche:
            i = t[index]
            a, b = u[index], v[index]
            rayon0 = rayon[i]
            bas, haut = y[i]-niveaux[k]+.08, y[i]-niveaux[k]+hauteur[i]
            for nom in variantes:
                borne0, borne1, tri = prototypes[nom]
                tests += 1
                candidat = ((borne1[:,0] >= (a-rayon0)/sx) & (borne0[:,0] <= (a+rayon0)/sx) &
                            (borne1[:,2] >= (b-rayon0)/sz) & (borne0[:,2] <= (b+rayon0)/sz) &
                            (borne1[:,1] >= bas/sy) & (borne0[:,1] <= haut/sy))
                if (nom in matieres and NOMS[genres[arbres[i]]] == "Tilleul" and
                        abs(x[i]-193.2) < .015 and abs(z[i]+3074.65) < .015):
                    candidat &= ~verifier_greffe(nom, tri, matieres[nom], (a/sx, b/sz), rayon0)
                    greffes[nom] += 1
                if not candidat.any():
                    continue
                faces = tri[candidat] * p.echelle
                q = np.tile([a,b],(len(faces),1))
                large = distance2(q, faces[:,:,[0,2]]) <= rayon0*rayon0
                formes = [coupe for f in faces[large] for coupe in portion(f,bas,haut)]
                if not formes:
                    continue
                d = np.sqrt(distance2(np.tile([a,b],(len(formes),1)), np.asarray(formes)).min())
                if d <= rayon0:
                    contacts.append((nom, p.nom, float(p.x), float(p.z), int(arbres[i]),
                                     NOMS[genres[arbres[i]]], float(x[i]), float(z[i]), float(d), float(rayon0)))
    if greffes != Counter(matieres.keys()):
        raise ValueError(f"Greffe du tilleul attendue une fois par niveau de détail, obtenu {greffes}")
    print(f"{len(greffes)} raccords tronc-semis, {len(arbres)} axes, {len(poses)} implantations, {tests} couples de proximité, {len(contacts)} contacts.")
    return contacts + verifier_rameaux(jeu, lignes, genres, poses, niveaux)
