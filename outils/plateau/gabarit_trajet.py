"""Gabarit de marche entre les pieds et le sommet de la tête.

La ligne de marche, les contacts et les décors utilisent le même repère
en mètres (X, Y vertical, Z). Cisailler le repère du test permet de garder
la normale verticale dans les escaliers. Les côtés sont des plans, pas les
arrondis d'une capsule. Ce contrôle complète la marche réelle dans Godot.
"""
from math import sin,cos
import json
import mmap
import struct
import numpy as np

from couture_002 import triangles


def intersection(t,a,b):
    """Séparation sur les normales de boîte, les faces puis les arêtes croisées."""
    a,b=np.array(a),np.array(b)
    if not (b>a).all(): raise ValueError(f"Gabarit mal orienté {a} {b}")
    selection=(t.max(axis=1)>a).all(axis=1)&(t.min(axis=1)<b).all(axis=1)
    ids=np.flatnonzero(selection)
    if not ids.size: return ids
    p=t[ids]-.5*(a+b)
    demi=.5*(b-a)
    aretes=np.roll(p,1,axis=1)-p
    garder=np.ones(len(p),dtype=bool)
    def axe(n):
        marge=np.abs(n)@demi
        projection=np.einsum("njk,nk->nj",p,n)
        garder[:]&=(projection.max(axis=1)>=-marge-1.e-7)&(projection.min(axis=1)<=marge+1.e-7)
    axe(np.cross(aretes[:,0],aretes[:,1]))
    for j in range(3):
        for v in np.eye(3):
            axe(np.cross(aretes[:,j],v))
    return ids[garder]


def transformations(registre,cle):
    poses={}
    for zone in registre["chantiers"].values():
        for case in zone["instances"].get(cle,{}).values():
            for nom,series in case.items():
                for serie in series.values():
                    if len(serie)%7: raise ValueError(nom)
                    for j in range(0,len(serie),7):
                        x,y,z,a,l,h,p=serie[j:j+7]
                        rot=np.array([[cos(a),0.,sin(a)],[0.,1.,0.],[-sin(a),0.,cos(a)]])
                        poses.setdefault(nom,[]).append((np.diag([l,h,p])@rot,np.array([x,y,z])))
    return poses


def parcourir(glb):
    n=struct.unpack_from("<I",glb,12)[0]
    doc=json.loads(glb[20:20+n])
    for o in doc["nodes"]:
        if "mesh" not in o: continue
        nom=o["name"]
        for bloc in triangles(glb,nom,blocs=True):
            yield nom,bloc


def axes(trajets):
    for nom,pts in trajets.items():
        pts=np.asarray(pts,dtype=float)
        if pts.ndim!=2 or len(pts)<2 or pts.shape[1]!=3 or not np.isfinite(pts).all():
            raise ValueError(f"{nom} · deux points XYZ au moins")
        for i,(a,b) in enumerate(zip(pts,pts[1:])):
            u=b-a
            l=np.hypot(u[0],u[2])
            if l<1.e-6: raise ValueError(f"{nom} · abscisse curviligne nulle au segment {i}")
            x,y,z=u/l
            m=np.array([[-z,-y*x,x],[0.,1.,0.],[x,-y*z,z]])
            yield nom,i,a,b,l,m


class Degagement:
    """Associer à chaque GLB ses poses et les seuls tronçons qui peuvent le toucher."""
    def __init__(self,trajets,contact=(.369,.042),visible=(.542,.245),hauteur=2.079):
        self.axes=list(axes(trajets))
        if not self.axes: raise ValueError("Aucun trajet")
        if not all(0.<l and .0<=p<hauteur for l,p in (contact,visible)):
            raise ValueError("Dimensions de passage")
        self.contact,self.visible=contact,visible
        self.hauteur=hauteur
        self.n=0
        self.sommet=(-np.inf,"")
        self.erreurs={}
        marge=max(contact[0],visible[0])+.016
        def limite(a,b):
            dy=.011*abs(b[1]-a[1])/np.hypot(b[0]-a[0],b[2]-a[2])
            return (np.minimum(a,b)-[marge,dy,marge],
                    np.maximum(a,b)+[marge,hauteur+dy,marge])
        self.bas,self.haut=map(np.asarray,zip(*(limite(a,b) for _,_,a,b,_,_ in self.axes)))

    def objet(self,nom,bloc,poses=None):
        physique=nom.startswith("Appuis")
        largeur,pied=self.contact if physique else self.visible
        if poses is None: poses=[(np.eye(3),np.zeros(3))]
        b=bloc.min(axis=(0,1))
        h=bloc.max(axis=(0,1))
        for rot,p in poses:
            self.n+=len(bloc)
            centre=(h+b)*.5 @ rot+p
            rayon=(h-b)*.5 @ np.abs(rot)
            # Une instance peut dépasser la dalle même très loin du trajet.
            # L'orientation des modèles du registre est autour de Y. Pour
            # les autres axes, ramener la cote aux vrais sommets si besoin.
            if centre[1]+rayon[1]>self.sommet[0]:
                if rot[0,1]==rot[2,1]==0.:
                    y=centre[1]+rayon[1]
                else:
                    y=(bloc @ rot[:,1]).max()+p[1]
                if y>self.sommet[0]: self.sommet=(float(y),nom)
            possibles=np.flatnonzero(((centre+rayon>=self.bas)&(centre-rayon<=self.haut)).all(axis=1))
            if not possibles.size: continue
            t=bloc@rot+p
            mini,maxi=t.min(axis=1),t.max(axis=1)
            index={}
            for j in possibles:
                lib,k,a,_,l,m=self.axes[j]
                # Index vertical par mètre pour les volées superposées.
                couche=(int(np.floor(self.bas[j,1])),int(np.ceil(self.haut[j,1])))
                if couche not in index:
                    index[couche]=np.flatnonzero((maxi[:,1]>=couche[0])&(mini[:,1]<=couche[1]))
                ids=index[couche]
                for i in [0,2]:
                    ids=ids[(maxi[ids,i]>=self.bas[j,i])&(mini[ids,i]<=self.haut[j,i])]
                if not ids.size: continue
                v=(t[ids]-a)@m
                touche=intersection(v,(-largeur,pied,-.009),(largeur,self.hauteur,l+.009))
                if len(touche):
                    self.erreurs.setdefault((lib,nom),(k,len(touche),t[ids[touche[0]]].round(3).tolist()))

    def lire(self,dossier,cles,registre=None):
        for cle in cles:
            poses=transformations(registre,cle) if registre is not None else None
            if registre is not None and not poses: raise ValueError(cle+" sans poses")
            debut=self.n
            with (dossier/(cle+".glb")).open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as glb:
                noms=set()
                for nom,bloc in parcourir(glb):
                    modele=nom.removeprefix("Appuis")
                    noms.add(modele)
                    if poses is not None and modele not in poses: continue
                    self.objet(nom,bloc,poses[modele] if poses is not None else None)
                if poses and poses.keys()-noms:
                    raise ValueError(f"{cle} · modèles absents {sorted(poses.keys()-noms)}")
            if self.n<=debut: raise ValueError(cle+" sans triangles")

    def sous_dalle(self,hauteur):
        """Contrôle facultatif de la cote supérieure des géométries lues."""
        y,nom=self.sommet
        if not self.n or not np.isfinite(hauteur) or not np.isfinite(y): raise ValueError("Mesure de dalle absente")
        if not y<=hauteur:
            raise ValueError(f"{nom} · sommet à {y:.3f} m, limite à {hauteur:.3f} m")
        return y

    def verifier(self,libelle):
        print(libelle,self.n,"triangles examinés sur",len(self.axes),"tronçons")
        if not self.n: raise ValueError("Aucun triangle")
        if self.erreurs:
            for (lib,nom),val in self.erreurs.items(): print(lib,nom,*val)
            raise ValueError(f"{len(self.erreurs)} chevauchements du gabarit de {libelle}")
