"""Plan métrique des cartes par plateau et maillage adaptatif à joints communs.

Les formes, leur interprétation et les choix de finesse restent dans le
générateur du lieu. Tous les sommets et les lignes du plan sont en mètres.
"""
from __future__ import annotations

import csv
import gzip
import json
import math
from pathlib import Path
import zlib

import numpy as np
from scipy.spatial import cKDTree, Delaunay

if __package__:
    from .raccords_plan import edition, verifier_liaison
else:
    from raccords_plan import edition, verifier_liaison

ROOT = Path(__file__).resolve().parents[2]


def lire(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def registre(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def repere(r):
    return float(r["x_est_m"]), float(r["y_sud_m"])


def lisse(a, b, x):
    t = np.clip((x-a)/(b-a), 0., 1.)
    return t*t*(3.-2.*t)


def meler(a, b, t):
    return a + (b-a)*t


def decouper(points, pas):
    """Rééchantillonner une ligne en gardant chacun de ses coudes."""
    p = np.asarray(points, dtype=float)
    axes = np.diff(p, axis=0)
    n = np.maximum(1, np.ceil(np.linalg.norm(axes, axis=1)/pas).astype(int))
    base = np.cumsum(n)-n
    t = (np.arange(n.sum())-np.repeat(base,n))/np.repeat(n,n)
    q = np.repeat(p[:-1],n,axis=0)+np.repeat(axes,n,axis=0)*t[:,None]
    return np.vstack((q,p[-1]))


class Courbe:
    """Distance à un segment, sur la partie de la courbe proche de la tuile."""
    def __init__(self, points, pas=1.5):
        self.p = decouper(points,pas)
        self.index = cKDTree(self.p)
        self.bas, self.haut = self.p.min(axis=0), self.p.max(axis=0)

    def ecartee(self, bas, haut, rayon):
        return np.any(bas > self.haut+rayon) or np.any(haut < self.bas-rayon)

    def distance(self, q):
        d, k = self.index.query(q)
        d *= d
        a = self.p[k]
        v = q-a
        for delta in (-1,1):
            u = self.p[(k+delta).clip(0,len(self.p)-1)]-a
            t = (np.sum(v*u, axis=1)/np.maximum(np.sum(u*u, axis=1),1.e-10)).clip(0,1)
            w = v-u*t[:,None]
            d = np.minimum(d, np.sum(w*w, axis=1))
        return np.sqrt(d), k


class Atlas:
    def __init__(self, numero):
        self.racine = ROOT/"docs"/"cartes"/edition(numero)
        self.data = self.racine/"donnees"
        self.edition = lire(self.racine/"atelier.json")
        self.traces = lire(self.data/"traces.json")
        self.voies = self.traces["voies"]
        self.lieux = {a["id"]:a for a in registre(self.data/"reperes.csv")}
        self.bati = [[r["type"], *repere(r), float(r["largeur_m"]), float(r["profondeur_m"]),
                      math.radians(float(r["angle_horaire_deg"]))]
                     for r in registre(self.data/"implantations.csv")]
        self.rayon = self.traces["rayon"]
        self.pas = self.edition["relief"]["pas"]
        n = int(2*self.rayon/self.pas)+1
        h = gzip.decompress((self.data/"hauteurs.r16.gz").read_bytes())
        h = np.frombuffer(h,"<u2").reshape(n,n).astype(float)
        self.h = (h-self.edition["relief"]["zero_cm"])/100.
        assert len(self.bati)==self.traces["implantations"]

    def raccord(self, cote, voisin):
        point = self.edition["raccords"][cote]
        d = lire(self.racine.parent/edition(voisin)/"atelier.json")
        if cote == "entree":
            verifier_liaison(d, self.edition)
        else:
            verifier_liaison(self.edition, d)
        # L'appelant pose ses volumes dans son repère, et non dans celui
        # du voisin. La rotation n'intervient que dans la vérification.
        q = repere(self.lieux[point["id"]])
        if list(q) != point["aplomb_m"]:
            raise ValueError(f"Aplomb en défaut · {point['id']}")
        return q

    def hauteur(self, q):
        t = ((q+self.rayon)/self.pas).clip(0,len(self.h)-1.00001)
        i,j = t.astype(int).T
        x,z = t.T
        return meler(meler(self.h[j,i],self.h[j,i+1],x-i),
                     meler(self.h[j+1,i],self.h[j+1,i+1],x-i),z-j)

    def stations(self, poses):
        if set(self.lieux)!=set(poses):
            raise ValueError(set(self.lieux)^set(poses))
        return [[r["nom"],*repere(r),r["interpretation"],cle,r["appui_principal"]]
                for cle,r in self.lieux.items()]


class Tuile:
    """Triangulation locale. Chaque côté est échantillonné dans le sens positif.

    L'appelant détermine la finesse par la seule position dans le plan.
    Deux tuiles adjacentes demandent ainsi exactement les mêmes sommets.
    """
    def __init__(self, bas, cote, niveaux, critere):
        self.bas = np.asarray(bas)
        p = np.empty((0,2))
        pas = cote
        for taille in niveaux:
            if abs(pas/taille-round(pas/taille))>1.e-5:
                raise ValueError((taille,pas))
            if len(p)==0:
                x = np.arange(0,cote+taille*.5,taille)
                p = np.stack(np.meshgrid(x,x),-1).reshape(-1,2)+self.bas
            else:
                prises = p[critere(p,taille)]
                if not len(prises):
                    break
                r = round(pas/taille)
                a = np.arange(1-r,r)*taille
                dx = np.stack(np.meshgrid(a,a),-1).reshape(-1,2)
                candidats = (prises[:,None,:]+dx).reshape(-1,2)
                d = candidats-self.bas
                dedans = np.all((d>=0)&(d<=cote),axis=1)
                # Sur une frontière, seuls les points du même côté engendrent
                # des candidats. L'autre secteur a les mêmes voisins de bord.
                bord = (d==0)|(d==cote)
                valides = ~np.any(bord & (np.tile(dx,(len(prises),1))!=0),axis=1)
                p = np.unique(np.vstack((p,candidats[dedans&valides])),axis=0)
            pas = taille
        self.q = p
        self.tri = Delaunay(p-self.bas)
        self.faces = self.tri.simplices
        self.xyz = np.empty((len(p),3),dtype="<f4")
        self.xyz[:,::2] = p

    def appuis(self, q):
        points = q-self.bas
        k = self.tri.find_simplex(points)
        if np.any(k<0):
            raise ValueError("Appui hors de la tuile")
        a = self.tri.transform[k]
        uv = np.einsum("ijk,ik->ij",a[:,:2],points-a[:,2])
        y = self.xyz[self.faces[k],1]
        return y[:,2]+np.sum(uv*(y[:,:2]-y[:,2:]),axis=1)

    def ecrire(self, f, couches, poses):
        # Tableau 3D, deux masques, indices puis un bloc par espèce.
        brut = b"".join(a.tobytes() for a in (
            self.xyz,np.asarray(couches,dtype="<f4"),self.faces.astype("<i4"),*poses))
        paquet = zlib.compress(brut,3)
        adresse = [f.tell(),len(paquet),len(brut),len(self.q),self.faces.size]
        f.write(paquet)
        return adresse


def verifier_joint(tuile, cote, i, j, bords):
    for axe,voisin in ((0,(i-1,j)),(1,(i,j-1))):
        q = tuile.xyz[:,axe*2]
        courbe = tuile.xyz[q==tuile.bas[axe]]
        cle = (*voisin,axe)
        if cle in bords and not np.array_equal(bords.pop(cle),courbe):
            raise ValueError(f"Rupture du relief en {(i,j)} côté {axe}")
        bords[i,j,axe] = tuile.xyz[q==tuile.bas[axe]+cote]

def intersections(dossier,nom,plan,cote):
    """Couper les triangles déjà exportés. Renvoie les deux extrémités de
    chaque segment et la normale en plan, tournée vers le côté bas.
    """
    with (dossier/(nom+".bin")).open("rb") as f:
        for index,t in plan["secteurs"].items():
            adresse,taille,brut,n,nindices,coupe,*_=t
            if not coupe: continue
            f.seek(adresse)
            b=zlib.decompress(f.read(taille))
            if len(b)!=brut: raise ValueError(f"Taille du secteur {index}")
            p=np.frombuffer(b,dtype="<f4",count=n*3).reshape(n,3)
            faces=np.frombuffer(b,dtype="<i4",offset=20*n,count=nindices).reshape(-1,3)
            eau=p[:,1][faces]<cote
            q=p[faces[eau.any(axis=1)&(~eau).any(axis=1)]].astype(float)
            if not len(q): continue
            r=np.roll(q,-1,axis=1)
            actif=(q[:,:,1]<cote)!=(r[:,:,1]<cote)
            a,b=q[actif],r[actif]
            t=(cote-a[:,1])/(b[:,1]-a[:,1])
            v=(a+(b-a)*t[:,None])[:,::2].reshape(-1,2,2)
            sel=np.linalg.norm(v[:,1]-v[:,0],axis=1)>1.e-6
            gauche,droite=v[sel,0],v[sel,1]
            sous=q[np.arange(len(q)),q[:,:,1].argmin(axis=1)][:,::2][sel]
            normale=(droite-gauche)[:,::-1]*(-1.,1.)
            normale*=np.sign(np.sum((sous-gauche)*normale,axis=1))[:,None]
            normale/=np.linalg.norm(normale,axis=1)[:,None]
            yield int(index),gauche,droite,normale


class Boites:
    """Découpage des poses par métier et zone, lu à la demande dans Godot."""
    def __init__(self,pas=76.):
        self.pas=pas
        self.cellules={}
        self.n=0

    def placer(self,banque,nom,x,y,z,angle,e,limite=0):
        s=(e,e,e) if isinstance(e,(float,int)) else e
        if not (min(s)>0 and max(s)<512): raise ValueError((nom,s))
        k=f"{int(x//self.pas)}_{int(z//self.pas)}"
        table=self.cellules.setdefault(k,{}).setdefault(banque,{}).setdefault(nom,{})
        table.setdefault(str(limite),[]).extend(round(float(v),4) for v in (x,y,z,angle,*s))
        self.n+=1

    def ecrire(self,dest):
        import struct
        def encoder(obj):
            return json.dumps(obj,separators=(",",":"),sort_keys=True,allow_nan=False).encode("utf-8")
        index={}
        flux=bytearray()
        for k,fiche in sorted(self.cellules.items()):
            b=encoder(fiche)
            paquet=zlib.compress(b,5)
            index[k]=[len(flux),len(paquet),len(b)]
            flux+=paquet
        table=encoder(index)
        with dest.open("wb") as f:
            f.write(struct.pack("<4sII",b"RP01",int(self.pas),len(table)))
            f.write(table)
            f.write(flux)
