"""Secteurs de jeu communs aux cartes de l'atelier. Est et sud sont en mètres."""
from math import ceil, hypot
from pathlib import Path
import struct
import tempfile

import numpy as np
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree

from secteurs_plan import Atlas, Tuile, decouper, lisse, meler, verifier_joint
from nappes_plan import emprise
from rovia_normales import lisser


def publier_secteurs(pays, destination, taille, cote, niveau, signature, *, amont=None):
    """Le terrain et la surface d'eau proviennent du même ensemble de triangles."""
    rayon = pays.a.rayon
    if len(signature) != 4 or cote*taille < 2*rayon or cote % 2:
        raise ValueError("Grille ou signature de secteur invalide")
    demi = taille*cote//2
    secteurs, nappes, bords = {}, {}, {}
    destination = Path(destination)
    destination.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(prefix="secteurs-", dir=destination.parent) as tmp:
        chemin = Path(tmp)/"relief.tmp"
        with chemin.open("wb") as f:
            # La signature temporaire assure la compatibilité avec le lecteur
            # de normales qui assemble les deux éventails de chaque bord.
            f.write(struct.pack("<4sIII",b"RV04",taille,cote,int(rayon)))
            for j in range(cote):
                for i in range(cote):
                    if hypot((i+.5)*taille-demi,(j+.5)*taille-demi)>rayon+taille*.708:
                        continue
                    tuile = pays.tuile(i,j)
                    limite = amont(i,j) if amont else None
                    surface = emprise(tuile,niveau,rayon-80.,limite)
                    if surface:
                        nappes[str(j*cote+i)] = surface
                    verifier_joint(tuile,taille,i,j,bords)
                    secteurs[str(j*cote+i)] = tuile.ecrire(f,tuile.masques,[])+[False,[]]
                if j%8==7:
                    print(j+1,"rangées",f.tell(),"octets",flush=True)
        fichier = Path(tmp)/"joint.bin"
        lisser(chemin,fichier,secteurs)
        with fichier.open("r+b") as f:
            f.write(signature)
        fichier.replace(destination)
    return secteurs, nappes


def prolonger(a):
    """La dernière altitude mesurée reste disponible jusqu'à la découpe du disque."""
    vide = a.h == -64.
    if vide.all():
        raise ValueError("Aucune cote dans le disque")
    if vide.any():
        ids = distance_transform_edt(vide, return_distances=False, return_indices=True)
        a.h[vide] = a.h[tuple(ids[:, vide])]


def indexer(voies, pas=.85):
    if not voies:
        return None
    traces = [decouper(v["trace"], pas) for v in voies]
    rayons = np.repeat([v["largeur"]*.5 for v in voies], [len(v) for v in traces])
    if not len(rayons) or np.any(rayons<=0):
        raise ValueError("Tracé absent ou largeur nulle")
    return cKDTree(np.concatenate(traces)), rayons


def ecart(reseau, q, limite=100.):
    if reseau is None:
        return np.full(len(q),limite,dtype=float)
    arbre, largeurs = reseau
    d, k = arbre.query(q, distance_upper_bound=limite+float(largeurs.max()))
    return np.minimum(limite, d-largeurs[np.minimum(k, len(largeurs)-1)])


class ReliefAtlas:
    """Le profil d'un étage précise les terrassements et ses exceptions hydrauliques."""

    TAILLE = 320
    NIVEAU = .55
    PAS = (20, 10, 5, 2.5, 1.25)
    BANDES = {10: 71., 5: 31., 2.5: 11., 1.25: 3.9}

    def __init__(self, numero):
        a = self.a = Atlas(numero)
        self.numero = numero
        self.rayon = a.rayon
        self.cote = 2*ceil((self.rayon+4.)/self.TAILLE)
        self.demi = self.cote*self.TAILLE//2
        if a.pas != 10:
            raise ValueError("Vérifier le pas d'échantillonnage de la nouvelle carte")
        self.entree = a.raccord("entree", numero-1) if numero>1 else None
        self.sortie = a.raccord("sortie", numero+1) if numero<100 else None
        prolonger(a)
        self.voies = [v["trace"] for v in a.voies]
        self.rues = [r["trace"] for r in a.traces["rues"]]
        self.villes = [v for v in a.traces["villes"] if not v["couvert"]]
        self.voirie = indexer([v for v in a.voies+a.traces["rues"] if self.routiere(v)])
        self.eau = indexer([{"trace": t, "largeur": w} for w,t in a.traces["rivieres"]], 1.25)
        self.ponts = indexer(a.traces["ponts"])
        self.bassins = a.traces["lacs"]

    def routiere(self, v):
        return v.get("mode") not in {"barque", "souterrain", "variable"}

    def affiner(self, q, pas):
        x,z = q.T
        limite = self.BANDES[pas]
        seuil = ecart(self.voirie,q,limite) < limite
        seuil |= np.abs(np.hypot(x,z)-self.rayon) < pas*3.4
        seuil |= np.abs(ecart(self.eau,q,limite+4)) < limite+2.
        if pas>=5:
            for v in self.villes:
                seuil |= np.hypot(x-v["x"],z-v["y"]) < v["r"]*1.41
        for _, u, v, a, b, _ in self.bassins:
            r = max(a,b)
            proche = max(31., pas*6.)
            if u-r-proche<=x.max() and x.min()<=u+r+proche and v-r-proche<=z.max() and z.min()<=v+r+proche:
                seuil |= (np.hypot(x-u,z-v)<r+proche) & (np.abs(self.a.hauteur(q)-1.)<pas*.9)
        return seuil

    def hauteur(self, q):
        x,z = q.T
        d = ecart(self.voirie,q)
        h = self.a.hauteur(q)
        # La valeur +1 m des cartes est le plan d'eau de dessin. Ne pas
        # abaisser les confins secs du disque en l'absence de bassin.
        cuvette = np.zeros_like(h)
        for genre, u, v, a, b, angle in self.bassins:
            r = max(a,b)
            if u-1.42*r<=x.max() and x.min()<=u+1.42*r and v-1.42*r<=z.max() and z.min()<=v+1.42*r:
                cuvette = np.maximum(cuvette,lisse(1.42,1.12,np.hypot(x-u,z-v)/r))
        eau = ecart(self.eau,q)
        cuvette = np.maximum(cuvette,lisse(14.,.0,eau))
        h -= .93*cuvette*lisse(2.8,1.,h)
        h = meler(h,np.minimum(.14,h),lisse(1.,-2.,eau))
        return h,d

    def quartiers(self,q):
        ville = np.zeros(len(q))
        for v in self.villes:
            r = v["r"]
            ville = np.maximum(ville,lisse(r*1.15,r*.88,np.linalg.norm(q-[v["x"],v["y"]],axis=1)))
        return ville

    def tuile(self, i, j):
        b = self.TAILLE
        t = Tuile([i*b-self.demi,j*b-self.demi],b,self.PAS,self.affiner)
        h,d = self.hauteur(t.q)
        fin = lisse(self.rayon-.76,self.rayon+3.1,np.linalg.norm(t.q,axis=1))
        t.xyz[:,1] = np.round(meler(h,-58.,fin),3)
        t.masques = np.column_stack((d.clip(-9.,51.),self.quartiers(t.q)))
        return t

    def ecrire(self,dossier,nom):
        code = f"P{self.numero:03d}".encode("ascii")
        secteurs, nappes = publier_secteurs(self,dossier/(nom+".bin"),self.TAILLE,
                                            self.cote,self.NIVEAU,code)
        return dict(centre=[0,0,0], rayon=self.rayon, taille=self.TAILLE, cote=self.cote,
                    secteurs=secteurs, nappes=nappes, niveau_eau=self.NIVEAU, voies=self.voies,
                    annexes=self.rues, titres=[v["titre"] for v in self.a.voies],
                    largeurs=[v["largeur"] for v in self.a.voies],
                    modes=[v["mode"] for v in self.a.voies], batiments=self.a.bati,
                    rivieres=self.a.traces["rivieres"], ponts=self.a.traces["ponts"],
                    lacs=self.bassins,massifs=self.a.traces["massifs"])
